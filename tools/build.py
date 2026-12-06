"""Generate README.md and the static site from papers.toml.

python tools/build.py           # write README.md and site/
python tools/build.py --check   # fail if README.md is out of date
"""

from __future__ import annotations

import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from papers import ROOT, TOPICS, Paper, by_topic, load, validate  # noqa: E402

SITE = ROOT / "site"
TEMPLATE = Path(__file__).resolve().parent / "site_template.html"
SITE_URL = "https://lorebrada.github.io/compiler-papers/"

HEADER = """\
# Compiler papers

[![CI](https://github.com/lorebrada/compiler-papers/actions/workflows/ci.yml/badge.svg)](https://github.com/lorebrada/compiler-papers/actions/workflows/ci.yml)

A reading list of {count} papers on compilers, from the first FORTRAN compiler in 1957 to tensor compilers and machine-learned optimization heuristics, each with a one-line note on what it contributes.

Every entry links to the paper's DOI, its arXiv page or, for the few with neither, a stable copy. `tools/verify.py` checks each link against Crossref or arXiv: the title, the year and the authors have to match the entry, so a typo in a DOI or a misattributed paper fails the build. That check runs every month.

There is a searchable version at **[lorebrada.github.io/compiler-papers]({site})**, and new compiler papers on arXiv are collected every week in [`feed/`](feed/) by a script, without curation.

"""

FOOTER = """\
## Adding a paper

Add a `[[paper]]` table to `papers.toml`. The comment at the top of that file lists the fields. Then:

```
python tools/verify.py the-new-id     # check it against Crossref or arXiv
python tools/build.py                 # regenerate this README
python -m pytest                      # schema and build tests
```

A paper belongs here if people still read it to understand how compilers work today, or if it is where an idea that is now standard first appeared.

## License

The list and the tools are MIT licensed. The papers belong to their authors and publishers.
"""


def anchor(topic: str) -> str:
    title = TOPICS[topic].lower()
    return "".join(c if c.isalnum() or c == "-" else "" for c in title.replace(" ", "-"))


def venue_text(p: Paper) -> str:
    """The venue with the year, without repeating it: "PLDI 2013", "ACM TOPLAS 13(4), 1991"."""
    return p.venue if p.venue.endswith(str(p.year)) else f"{p.venue}, {p.year}"


def authors_sentence(p: Paper) -> str:
    text = p.author_text
    return text if text.endswith(".") else text + "."


def render_readme(papers: list[Paper]) -> str:
    groups = by_topic(papers)
    out = [HEADER.format(count=len(papers), site=SITE_URL).rstrip() + "\n"]
    out.append("## Contents\n")
    for topic, items in groups.items():
        out.append(f"- [{TOPICS[topic]}](#{anchor(topic)}) ({len(items)})")
    out.append("")
    for topic, items in groups.items():
        out.append(f"## {TOPICS[topic]}\n")
        for p in items:
            out.append(f"- **[{p.title}]({p.link})**  ")
            out.append(f"  {authors_sentence(p)} *{venue_text(p)}*.  ")
            out.append(f"  {p.note}")
            out.append("")
    out.append(FOOTER)
    return "\n".join(out).rstrip() + "\n"


def site_data(papers: list[Paper]) -> list[dict]:
    rows = []
    for topic, items in by_topic(papers).items():
        for p in items:
            rows.append(
                {
                    "id": p.id,
                    "title": p.title,
                    "authors": p.author_text,
                    "year": p.year,
                    "venue": venue_text(p),
                    "topic": topic,
                    "note": p.note,
                    "link": p.link,
                }
            )
    return rows


def render_site(papers: list[Paper]) -> str:
    template = TEMPLATE.read_text()
    data = json.dumps(site_data(papers), ensure_ascii=False).replace("</", "<\\/")
    topics = json.dumps(TOPICS, ensure_ascii=False)
    return (
        template.replace("{{COUNT}}", str(len(papers)))
        .replace("{{DATA}}", data)
        .replace("{{TOPICS}}", topics)
        .replace("{{TITLE}}", html.escape("Compiler papers"))
    )


def main(argv: list[str]) -> int:
    papers = load()
    errors = validate(papers)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    readme = render_readme(papers)
    if "--check" in argv:
        current = (ROOT / "README.md").read_text()
        if current != readme:
            print("README.md is out of date: run python tools/build.py", file=sys.stderr)
            return 1
        print(f"README.md is up to date ({len(papers)} papers)")
        return 0
    (ROOT / "README.md").write_text(readme)
    SITE.mkdir(exist_ok=True)
    (SITE / "index.html").write_text(render_site(papers))
    (SITE / "papers.json").write_text(json.dumps(site_data(papers), ensure_ascii=False, indent=1))
    print(f"wrote README.md and site/ ({len(papers)} papers)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
