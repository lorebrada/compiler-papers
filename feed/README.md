# arXiv feed

Every Monday a GitHub Action searches arXiv for new papers about compilers in cs.PL, cs.AR, cs.DC, cs.PF, cs.SE and cs.LG, and commits what it finds:

- [`latest.md`](latest.md): the papers submitted in the previous seven days.
- `YYYY-MM.md`: everything found in that month, newest additions at the bottom.

This is a keyword search (`tools/arxiv_feed.py`), so it has false positives and misses papers that never use the word "compiler". Papers that turn out to matter get a curated entry in [`papers.toml`](../papers.toml).
