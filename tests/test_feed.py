import datetime as dt

from arxiv_feed import parse, query, recent, update_archive, write_latest

ATOM = b"""<?xml version="1.0" encoding="UTF-8"?>
<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
  <entry>
    <id>http://arxiv.org/abs/2612.00001v1</id>
    <published>2026-12-03T10:00:00Z</published>
    <title>A new register allocator</title>
    <author><name>Ada Lovelace</name></author>
    <arxiv:primary_category term="cs.PL"/>
  </entry>
  <entry>
    <id>http://arxiv.org/abs/2612.00002v1</id>
    <published>2026-12-02T10:00:00Z</published>
    <title>Compiling recommendations</title>
    <author><name>A</name></author><author><name>B</name></author>
    <author><name>C</name></author><author><name>D</name></author>
    <arxiv:primary_category term="cs.IR"/>
  </entry>
  <entry>
    <id>http://arxiv.org/abs/2611.00003v1</id>
    <published>2026-11-20T10:00:00Z</published>
    <title>An old MLIR paper</title>
    <author><name>Grace Hopper</name></author>
    <arxiv:primary_category term="cs.PL"/>
  </entry>
</feed>"""

TODAY = dt.date(2026, 12, 6)


def test_parse():
    entries = parse(ATOM)
    assert [e.arxiv for e in entries] == ["2612.00001", "2612.00002", "2611.00003"]
    assert entries[1].author_text == "A, B, C et al."
    assert entries[0].category == "cs.PL"


def test_recent_keeps_the_window_and_our_categories():
    kept = recent(parse(ATOM), TODAY, 7)
    assert [e.arxiv for e in kept] == ["2612.00001"]


def test_archive_does_not_duplicate(tmp_path):
    path = tmp_path / "2026-12.md"
    entries = recent(parse(ATOM), TODAY, 30)
    assert update_archive(path, entries, "2026-12") == 2
    assert update_archive(path, entries, "2026-12") == 0
    text = path.read_text()
    assert text.count("arxiv:2612.00001") == 1
    assert text.startswith("# New compiler papers on arXiv, 2026-12")


def test_latest_page():
    text = write_latest(recent(parse(ATOM), TODAY, 7), TODAY, 7)
    assert "1 papers" in text and "A new register allocator" in text
    assert "Nothing new" in write_latest([], TODAY, 7)


def test_query_mentions_categories_and_terms():
    q = query()
    assert "cat:cs.PL" in q and 'abs:"compiler"' in q
