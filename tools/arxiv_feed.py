"""Collect new compiler papers from arXiv into feed/.

Runs weekly in GitHub Actions. It writes feed/latest.md with the papers
submitted in the last N days, and appends them to a monthly archive,
feed/YYYY-MM.md, skipping papers that are already there. This is a keyword
search, not curation: the curated list is papers.toml.

    python tools/arxiv_feed.py --days 7
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from papers import ROOT  # noqa: E402
from verify import get  # noqa: E402

FEED = ROOT / "feed"
ATOM = "{http://www.w3.org/2005/Atom}"
ARXIV_NS = "{http://arxiv.org/schemas/atom}"

CATEGORIES = ["cs.PL", "cs.AR", "cs.DC", "cs.PF", "cs.SE", "cs.LG"]
TERMS = ["compiler", "compilers", "compilation", "MLIR", "LLVM", "autotuning", "superoptimization"]


def query() -> str:
    cats = " OR ".join(f"cat:{c}" for c in CATEGORIES)
    terms = " OR ".join(f'ti:"{t}" OR abs:"{t}"' for t in TERMS)
    return f"({cats}) AND ({terms})"


@dataclass(frozen=True)
class Entry:
    arxiv: str
    title: str
    authors: list[str]
    published: dt.date
    category: str

    @property
    def link(self) -> str:
        return f"https://arxiv.org/abs/{self.arxiv}"

    @property
    def author_text(self) -> str:
        a = self.authors
        return ", ".join(a[:3]) + (" et al." if len(a) > 3 else "")

    def markdown(self) -> str:
        return (
            f"- [{self.title}]({self.link}) ({self.category})  \n"
            f"  {self.author_text}, {self.published.isoformat()} <!-- arxiv:{self.arxiv} -->"
        )


def parse(xml: bytes) -> list[Entry]:
    out = []
    for e in ET.fromstring(xml).iter(ATOM + "entry"):
        m = re.search(r"abs/([0-9]{4}\.[0-9]{4,5})", e.findtext(ATOM + "id", ""))
        if not m:
            continue
        primary = e.find(ARXIV_NS + "primary_category")
        out.append(
            Entry(
                arxiv=m.group(1),
                title=" ".join(e.findtext(ATOM + "title", "").split()),
                authors=[a.findtext(ATOM + "name", "") for a in e.iter(ATOM + "author")],
                published=dt.date.fromisoformat(e.findtext(ATOM + "published", "")[:10]),
                category=primary.get("term", "") if primary is not None else "",
            )
        )
    return out


def fetch(max_results: int = 300) -> list[Entry]:
    params = {
        "search_query": query(),
        "sortBy": "submittedDate",
        "sortOrder": "descending",
        "max_results": str(max_results),
    }
    url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(params)
    return parse(get(url, "application/atom+xml"))


def recent(entries: list[Entry], today: dt.date, days: int) -> list[Entry]:
    """Entries submitted in the last ``days`` days whose primary category is
    one of CATEGORIES (cross-lists from other fields are mostly noise)."""
    since = today - dt.timedelta(days=days)
    seen: set[str] = set()
    out = []
    for e in sorted(entries, key=lambda e: (e.published, e.arxiv), reverse=True):
        if e.published > since and e.category in CATEGORIES and e.arxiv not in seen:
            seen.add(e.arxiv)
            out.append(e)
    return out


def already_listed(text: str) -> set[str]:
    return set(re.findall(r"<!-- arxiv:([0-9.]+) -->", text))


def update_archive(path: Path, entries: list[Entry], month: str) -> int:
    """Append entries not yet in the archive; return how many were added."""
    text = path.read_text() if path.exists() else f"# New compiler papers on arXiv, {month}\n\n"
    known = already_listed(text)
    new = [e for e in entries if e.arxiv not in known]
    if new:
        if not text.endswith("\n"):
            text += "\n"
        text += "\n".join(e.markdown() for e in new) + "\n"
        path.write_text(text)
    return len(new)


def write_latest(entries: list[Entry], today: dt.date, days: int) -> str:
    lines = [
        f"# New on arXiv: the {days} days before {today.isoformat()}",
        "",
        f"{len(entries)} papers from a keyword search of arXiv ({', '.join(CATEGORIES)}), "
        "newest first. Not curated: the reading list is in the main README.",
        "",
    ]
    lines += [e.markdown() for e in entries] or ["Nothing new this week."]
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--days", type=int, default=7)
    args = ap.parse_args(argv)
    today = dt.datetime.now(dt.UTC).date()
    entries = recent(fetch(), today, args.days)
    FEED.mkdir(exist_ok=True)
    (FEED / "latest.md").write_text(write_latest(entries, today, args.days))
    added = 0
    for month in sorted({e.published.strftime("%Y-%m") for e in entries}):
        batch = [e for e in entries if e.published.strftime("%Y-%m") == month]
        added += update_archive(FEED / f"{month}.md", batch, month)
    print(f"{len(entries)} papers in the last {args.days} days, {added} new in the archive")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
