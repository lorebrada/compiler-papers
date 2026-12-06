"""Load and validate papers.toml."""

from __future__ import annotations

import re
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPERS = ROOT / "papers.toml"

#: Sections, in the order they appear.
TOPICS: dict[str, str] = {
    "parsing": "Parsing and front ends",
    "dataflow": "Data-flow analysis and abstract interpretation",
    "ssa": "SSA form and dominance",
    "scalar": "Scalar optimization",
    "regalloc": "Register allocation",
    "codegen": "Instruction selection and scheduling",
    "loops": "Loops, dependences, vectorization and the polyhedral model",
    "infrastructure": "Compiler infrastructures and IRs",
    "jit": "JIT compilation and dynamic languages",
    "gc": "Garbage collection",
    "correctness": "Verified compilers, translation validation and compiler testing",
    "superopt": "Superoptimization and equality saturation",
    "tensor": "Tensor and machine learning compilers",
    "gpu": "GPUs: compilation, binaries and microbenchmarks",
    "ml4c": "Machine learning for compilers",
}

#: Written as the last author when a paper has more than three.
ET_AL = "et al."

ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DOI = re.compile(r"^10\.\d{4,9}/\S+$")
ARXIV = re.compile(r"^\d{4}\.\d{4,5}$")


@dataclass(frozen=True)
class Paper:
    id: str
    title: str
    authors: list[str]
    year: int
    venue: str
    topic: str
    note: str
    doi: str | None = None
    arxiv: str | None = None
    url: str | None = None
    #: Checks tools/verify.py should skip, when the registry's metadata is wrong.
    skip_checks: list[str] = field(default_factory=list)
    extra: dict = field(default_factory=dict)

    @property
    def link(self) -> str:
        if self.doi:
            return f"https://doi.org/{self.doi}"
        if self.arxiv:
            return f"https://arxiv.org/abs/{self.arxiv}"
        assert self.url
        return self.url

    @property
    def has_more_authors(self) -> bool:
        return bool(self.authors) and self.authors[-1] == ET_AL

    @property
    def named_authors(self) -> list[str]:
        return self.authors[:-1] if self.has_more_authors else list(self.authors)

    @property
    def author_text(self) -> str:
        a = self.named_authors
        if self.has_more_authors or len(a) > 3:
            return ", ".join(a[:3]) + " et al."
        if len(a) <= 2:
            return " and ".join(a)
        return ", ".join(a[:-1]) + " and " + a[-1]


KNOWN = {
    "id",
    "title",
    "authors",
    "year",
    "venue",
    "topic",
    "note",
    "doi",
    "arxiv",
    "url",
    "skip_checks",
}
CHECKS = {"title", "year", "authors"}


def load(path: Path = PAPERS) -> list[Paper]:
    with open(path, "rb") as f:
        data = tomllib.load(f)
    papers = []
    for raw in data.get("paper", []):
        extra = {k: v for k, v in raw.items() if k not in KNOWN}
        papers.append(
            Paper(
                id=raw.get("id", ""),
                title=raw.get("title", ""),
                authors=list(raw.get("authors", [])),
                year=raw.get("year", 0),
                venue=raw.get("venue", ""),
                topic=raw.get("topic", ""),
                note=raw.get("note", ""),
                doi=raw.get("doi"),
                arxiv=raw.get("arxiv"),
                url=raw.get("url"),
                skip_checks=list(raw.get("skip_checks", [])),
                extra=extra,
            )
        )
    return papers


def validate(papers: list[Paper]) -> list[str]:
    """Return a list of problems; empty if the file is valid."""
    errors: list[str] = []
    seen: set[str] = set()
    seen_links: dict[str, str] = {}
    for i, p in enumerate(papers):
        where = p.id or f"entry {i + 1}"
        if not ID.match(p.id):
            errors.append(f"{where}: id must be lowercase words joined by hyphens")
        if p.id in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(p.id)
        if p.extra:
            errors.append(f"{where}: unknown fields {sorted(p.extra)}")
        if not set(p.skip_checks) <= CHECKS:
            errors.append(f"{where}: skip_checks may only contain {sorted(CHECKS)}")
        if not p.title or p.title != p.title.strip() or p.title.endswith("."):
            errors.append(f"{where}: title must be non-empty, trimmed, without a final period")
        if not p.named_authors or any(not a.strip() for a in p.authors):
            errors.append(f"{where}: needs at least one author")
        elif ET_AL in p.named_authors or (p.has_more_authors and len(p.named_authors) != 3):
            errors.append(f"{where}: list every author, or the first three followed by {ET_AL!r}")

        if not isinstance(p.year, int) or not 1950 <= p.year <= 2100:
            errors.append(f"{where}: bad year {p.year!r}")
        if not p.venue:
            errors.append(f"{where}: needs a venue")
        if p.topic not in TOPICS:
            errors.append(f"{where}: unknown topic {p.topic!r}")
        if not p.note.endswith(".") or len(p.note) > 320:
            errors.append(f"{where}: note must be one or two sentences ending with a period")
        if not (p.doi or p.arxiv or p.url):
            errors.append(f"{where}: needs a doi, an arxiv id or a url")
        if p.doi and not DOI.match(p.doi):
            errors.append(f"{where}: malformed doi {p.doi!r}")
        if p.arxiv and not ARXIV.match(p.arxiv):
            errors.append(f"{where}: malformed arxiv id {p.arxiv!r}")
        if p.url and not p.url.startswith("https://"):
            errors.append(f"{where}: url must use https")
        for text in (p.title, p.note, p.venue, *p.authors):
            if "—" in text or "–" in text:
                errors.append(f"{where}: use a hyphen or a colon instead of an em or en dash")
                break
        if p.doi or p.arxiv or p.url:
            link = p.link.lower()
            if link in seen_links:
                errors.append(f"{where}: same link as {seen_links[link]}")
            seen_links[link] = p.id
    return errors


def by_topic(papers: list[Paper]) -> dict[str, list[Paper]]:
    out: dict[str, list[Paper]] = {t: [] for t in TOPICS}
    for p in papers:
        out.setdefault(p.topic, []).append(p)
    for t in out:
        out[t].sort(key=lambda p: (p.year, p.id))
    return out
