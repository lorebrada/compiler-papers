import io
import urllib.error

import verify
from papers import Paper
from verify import (
    Record,
    authors_match,
    check,
    parse_arxiv_feed,
    record_from_crossref,
    same_person,
    titles_match,
)


def paper(**kw):
    base = dict(
        id="x",
        title="Polly: performing polyhedral optimizations on a low-level intermediate representation",
        authors=["Tobias Grosser", "Armin Größlinger", "Christian Lengauer"],
        year=2012,
        venue="PPL",
        topic="loops",
        note="n.",
        doi="10.1142/S0129626412500107",
    )
    base.update(kw)
    return Paper(**base)


def test_titles_ignore_case_punctuation_and_markup():
    assert titles_match("egg: fast and extensible equality saturation", "egg: Fast and Extensible Equality Saturation")
    assert titles_match("Polly: performing polyhedral optimizations", "POLLY — PERFORMING POLYHEDRAL OPTIMIZATIONS")
    assert titles_match("Value numbering", "<i>Value</i> numbering")
    assert not titles_match("Value numbering", "Global value numbers and redundant computations")


def test_names_match_across_transliterations():
    assert same_person("Armin Größlinger", "GROESSLINGER")
    assert same_person("Hanspeter Mössenböck", "Mössenböck")
    assert same_person("Urs Hölzle", "Holzle")
    assert not same_person("Ken Kennedy", "Kildall")


def test_full_author_lists_must_match_exactly():
    rec = Record("t", ["GROSSER", "GROESSLINGER", "LENGAUER"], 2012)
    assert authors_match(paper(), rec) is None
    assert authors_match(paper(authors=["Tobias Grosser", "Christian Lengauer"]), rec)


def test_et_al_needs_more_than_three_authors():
    p = paper(authors=["A. Backus", "B. Stern", "C. Ziller", "et al."])
    assert authors_match(p, Record("t", ["Backus", "Stern", "Ziller", "Hughes"], 1957)) is None
    assert "et al." in authors_match(p, Record("t", ["Backus", "Stern", "Ziller"], 1957))


def test_check_reports_each_problem_and_honours_skip_checks():
    rec = Record("Something else entirely", ["Nobody"], 2006)
    problems = check(paper(), rec)
    assert len(problems) == 3
    assert check(paper(skip_checks=["title", "year", "authors"]), rec) == []
    assert check(paper(), Record(paper().title, ["Grosser", "Grosslinger", "Lengauer"], 2013)) == []


def test_crossref_record():
    msg = {
        "title": ["Simple and Efficient Construction of Static Single Assignment Form"],
        "author": [{"given": "Matthias", "family": "Braun"}, {"name": "A Consortium"}],
        "issued": {"date-parts": [[2013]]},
    }
    rec = record_from_crossref(msg)
    assert rec.year == 2013
    assert rec.families == ["Braun", "A Consortium"]
    assert titles_match("Simple and efficient construction of static single assignment form", rec.title)


ATOM = b"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry>
    <id>http://arxiv.org/abs/2004.03082v2</id>
    <published>2020-04-07T02:01:33Z</published>
    <title>egg: Fast and Extensible
      Equality Saturation</title>
    <author><name>Max Willsey</name></author>
    <author><name>Chandrakana Nandi</name></author>
  </entry>
</feed>"""


def test_arxiv_feed_parsing():
    recs = parse_arxiv_feed(ATOM)
    assert list(recs) == ["2004.03082"]
    rec = recs["2004.03082"]
    assert rec.title == "egg: Fast and Extensible Equality Saturation"
    assert rec.families == ["Max Willsey", "Chandrakana Nandi"]
    assert rec.year == 2020


def test_get_retries_rate_limited_requests(monkeypatch):
    calls = []

    class Response(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

    def fake_urlopen(req, timeout):
        calls.append(req.full_url)
        if len(calls) < 3:
            raise urllib.error.HTTPError(req.full_url, 429, "Too Many Requests", {"Retry-After": "1"}, None)
        return Response(b"ok")

    slept = []
    monkeypatch.setattr(verify.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(verify.time, "sleep", slept.append)
    assert verify.get("https://api.crossref.org/works/x") == b"ok"
    assert len(calls) == 3
    assert slept == [1.0, 1.0]


def test_get_gives_up_on_other_errors(monkeypatch):
    def fake_urlopen(req, timeout):
        raise urllib.error.HTTPError(req.full_url, 404, "Not Found", {}, None)

    monkeypatch.setattr(verify.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(verify.time, "sleep", lambda s: None)
    try:
        verify.get("https://api.crossref.org/works/x")
    except urllib.error.HTTPError as e:
        assert e.code == 404
    else:
        raise AssertionError("expected an HTTPError")
