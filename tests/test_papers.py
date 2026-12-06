from pathlib import Path

import pytest
from build import render_readme, render_site
from papers import ROOT, TOPICS, Paper, by_topic, load, validate


@pytest.fixture(scope="module")
def papers():
    return load()


def paper(**kw):
    base = dict(
        id="knuth-1965-lr",
        title="On the translation of languages from left to right",
        authors=["Donald E. Knuth"],
        year=1965,
        venue="Information and Control",
        topic="parsing",
        note="LR parsing.",
        doi="10.1016/S0019-9958(65)90426-2",
    )
    base.update(kw)
    return Paper(**base)


def test_the_list_is_valid(papers):
    assert validate(papers) == []
    assert len(papers) >= 100


def test_every_section_has_papers(papers):
    groups = by_topic(papers)
    assert list(groups) == list(TOPICS)
    assert all(groups[t] for t in TOPICS)


def test_sections_are_sorted_by_year(papers):
    for items in by_topic(papers).values():
        years = [p.year for p in items]
        assert years == sorted(years)


def test_readme_is_generated_from_the_list(papers):
    assert (ROOT / "README.md").read_text() == render_readme(papers)


def test_site_embeds_every_paper(papers):
    html = render_site(papers)
    assert "{{" not in html
    for p in papers[:20]:
        assert p.link in html


@pytest.mark.parametrize(
    "change, message",
    [
        (dict(id="Knuth 1965"), "id must be"),
        (dict(title="Trailing period."), "title"),
        (dict(year=1850), "bad year"),
        (dict(topic="astrology"), "unknown topic"),
        (dict(note="no period"), "note"),
        (dict(doi="doi:10.1/x"), "malformed doi"),
        (dict(doi=None), "needs a doi"),
        (dict(doi=None, arxiv="arXiv:1234"), "malformed arxiv"),
        (dict(doi=None, url="http://example.com/x.pdf"), "https"),
        (dict(authors=["A", "B", "et al."]), "first three"),
        (dict(authors=[]), "at least one author"),
        (dict(note="A — B."), "dash"),
        (dict(skip_checks=["everything"]), "skip_checks"),
    ],
)
def test_validation_catches(change, message):
    errors = validate([paper(**change)])
    assert any(message in e for e in errors), errors


def test_duplicates_are_caught():
    errors = validate([paper(), paper()])
    assert any("duplicate id" in e for e in errors)
    errors = validate([paper(), paper(id="other")])
    assert any("same link" in e for e in errors)


def test_author_text():
    assert paper(authors=["A"]).author_text == "A"
    assert paper(authors=["A", "B"]).author_text == "A and B"
    assert paper(authors=["A", "B", "C"]).author_text == "A, B and C"
    assert paper(authors=["A", "B", "C", "et al."]).author_text == "A, B, C et al."
    assert paper(authors=["A", "B", "C", "D"]).author_text == "A, B, C et al."


def test_links():
    assert paper().link == "https://doi.org/10.1016/S0019-9958(65)90426-2"
    assert paper(doi=None, arxiv="2002.11054").link == "https://arxiv.org/abs/2002.11054"
    assert Path(paper(doi=None, url="https://example.com/a.pdf").link).name == "a.pdf"
