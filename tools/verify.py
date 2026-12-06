"""Check every entry against the paper its link points to.

For a DOI the metadata comes from Crossref, for an arXiv id from the arXiv API.
An entry passes when the title matches, the year matches (one year of slack,
for papers that appeared online the year before the proceedings), and the
authors match: every author when the entry lists them all, or the first three
and a total of more than three when it ends in "et al.". Entries with only a
URL are checked to resolve.

    python tools/verify.py            # check everything
    python tools/verify.py ID ...     # check some entries
"""

from __future__ import annotations

import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from papers import Paper, load  # noqa: E402

USER_AGENT = "compiler-papers/1.0 (https://github.com/lorebrada/compiler-papers)"
ATOM = "{http://www.w3.org/2005/Atom}"


@dataclass
class Record:
    """What the registry says about a paper."""

    title: str
    families: list[str]
    year: int | None


def normalize(text: str) -> str:
    """Lowercase ASCII words only: accents, punctuation and markup removed."""
    text = re.sub(r"<[^>]+>", " ", text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return " ".join(re.findall(r"[a-z0-9]+", text.lower()))


def titles_match(ours: str, theirs: str) -> bool:
    a, b = normalize(ours), normalize(theirs)
    if not a or not b:
        return False
    if a == b or a.startswith(b) or b.startswith(a):
        return True
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.9


GERMAN = str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue", "ß": "ss"})


def name_forms(name: str) -> set[str]:
    """Ways a family name can be spelled in ASCII: "Größlinger" can appear as
    "Groslinger", "Grosslinger" or "Groesslinger"."""
    forms = set()
    for variant in (name, name.translate(GERMAN), name.replace("ß", "ss")):
        words = normalize(variant).split()
        if words:
            forms.add(words[-1])
    return forms


def same_person(a: str, b: str) -> bool:
    return bool(name_forms(a) & name_forms(b))


def authors_match(paper: Paper, record: Record) -> str | None:
    """None if the authors agree, otherwise a description of the difference."""
    ours = paper.named_authors
    theirs = record.families
    if paper.has_more_authors:
        if len(theirs) <= 3:
            return f"'et al.' but the record lists {len(theirs)} authors: {theirs}"
        if not all(same_person(a, b) for a, b in zip(ours, theirs[:3], strict=True)):
            return f"first authors {ours} != {theirs[:3]}"
        return None
    if len(ours) != len(theirs) or not all(same_person(a, b) for a, b in zip(ours, theirs, strict=False)):
        return f"authors {ours} != {theirs}"
    return None


#: HTTP statuses worth retrying: rate limiting and transient server errors.
RETRY = {429, 500, 502, 503, 504}


def get(url: str, accept: str = "application/json", attempts: int = 5) -> bytes:
    """GET with retries. On a 429 or a 5xx, wait for the server's Retry-After
    (or 1, 2, 4, 8 seconds) and try again."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": accept})
    for attempt in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read()
        except urllib.error.HTTPError as e:
            if e.code not in RETRY or attempt == attempts - 1:
                raise
            retry_after = (e.headers or {}).get("Retry-After", "")
            delay = float(retry_after) if retry_after.isdigit() else 2.0**attempt
            time.sleep(min(delay, 60.0))
    raise AssertionError("unreachable")


def crossref(doi: str) -> Record:
    data = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/")))
    return record_from_crossref(data["message"])


def record_from_crossref(msg: dict) -> Record:
    title = (msg.get("title") or [""])[0]
    subtitle = (msg.get("subtitle") or [""])[0]
    if subtitle and normalize(subtitle) not in normalize(title):
        title = f"{title}: {subtitle}"
    families = [a.get("family") or a.get("name", "") for a in msg.get("author", [])]
    year = None
    for key in ("published-print", "issued", "published-online", "created"):
        parts = msg.get(key, {}).get("date-parts") or [[None]]
        if parts[0] and parts[0][0]:
            year = parts[0][0]
            break
    return Record(title, families, year)


def parse_arxiv_feed(xml: bytes) -> dict[str, Record]:
    out = {}
    for entry in ET.fromstring(xml).iter(ATOM + "entry"):
        ident = entry.findtext(ATOM + "id", "")
        m = re.search(r"abs/([0-9]{4}\.[0-9]{4,5})", ident)
        if not m:
            continue
        title = " ".join(entry.findtext(ATOM + "title", "").split())
        names = [a.findtext(ATOM + "name", "") for a in entry.iter(ATOM + "author")]
        published = entry.findtext(ATOM + "published", "")
        out[m.group(1)] = Record(title, names, int(published[:4]) if published else None)
    return out


def arxiv(ids: list[str]) -> dict[str, Record]:
    out: dict[str, Record] = {}
    for start in range(0, len(ids), 50):
        chunk = ids[start : start + 50]
        query = urllib.parse.urlencode({"id_list": ",".join(chunk), "max_results": len(chunk)})
        out.update(parse_arxiv_feed(get("https://export.arxiv.org/api/query?" + query, "application/atom+xml")))
        time.sleep(3)  # arXiv asks for at most one request every three seconds
    return out


def check(paper: Paper, record: Record, year_slack: int = 1) -> list[str]:
    problems = []
    skip = set(paper.skip_checks)
    if "title" not in skip and not titles_match(paper.title, record.title):
        problems.append(f"title differs: {record.title!r}")
    year_off = record.year is not None and abs(record.year - paper.year) > year_slack
    if "year" not in skip and year_off:
        problems.append(f"year {paper.year} != {record.year}")
    who = authors_match(paper, record)
    if "authors" not in skip and who:
        problems.append(who)
    return problems


def main(argv: list[str]) -> int:
    papers = load()
    if argv:
        wanted = set(argv)
        papers = [p for p in papers if p.id in wanted]
    failures = 0
    arxiv_ids = sorted({p.arxiv for p in papers if p.arxiv and not p.doi})
    arxiv_records = arxiv(arxiv_ids) if arxiv_ids else {}
    for p in papers:
        try:
            if p.doi:
                record = crossref(p.doi)
                time.sleep(0.25)  # stay under Crossref's public rate limit
            elif p.arxiv:
                record = arxiv_records.get(p.arxiv)
                if record is None:
                    raise LookupError("not found on arXiv")
            else:
                get(p.url, "*/*")
                print(f"ok    {p.id} (url resolves)")
                continue
        except (urllib.error.URLError, LookupError, KeyError, ValueError) as e:
            failures += 1
            print(f"FAIL  {p.id}: {p.link}: {e}")
            continue
        problems = check(p, record)
        if problems:
            failures += 1
            print(f"FAIL  {p.id}: " + "; ".join(problems))
            print(f"      record: {record.title!r}, {record.year}, {record.families[:6]}")
        else:
            print(f"ok    {p.id}")
    print(f"{len(papers) - failures} of {len(papers)} entries verified")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
