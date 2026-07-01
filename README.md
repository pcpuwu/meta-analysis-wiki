# Doing Meta-Analysis — Study Companion

An unofficial, personal **study companion** to Harrer, Cuijpers, Furukawa & Ebert's
*Doing Meta-Analysis with R* (Chapman & Hall/CRC, 2021; free online at
[doing-meta.guide](https://doing-meta.guide/)).

A verification-first reading wiki: each applied chapter is broken into short lessons that lead
with the intuition and the formula (plain-words gloss), then the R code, and close with a
**▶ Verifying a meta-analysis** reviewer checklist. Built to help audit a meta-analysis like a
reviewer would. Covers Part II (Effect Sizes → Pooling → Heterogeneity → Forest Plots →
Subgroups → Meta-Regression → Publication Bias) plus Multilevel, Power, Risk-of-Bias,
Effect-Size conversion, and Network Meta-Analysis.

> AI-written study aid, not authoritative — trust the book. Teaching credit belongs to the
> original authors. `noindex` (kept out of search engines).

## Build

```
.venv/bin/python build_docs.py
.venv/bin/mkdocs serve -a 127.0.0.1:8044 --no-livereload
```

`build_docs.py` assembles `docs/` from a local source workspace (kept private) and writes
`mkdocs.yml`. Static site generator: MkDocs + pyodide-mkdocs-theme + MathJax.
