# About & Methodology

An **unofficial personal study companion** to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* (Chapman & Hall/CRC, 2021; free online at [doing-meta.guide](https://doing-meta.guide/)) — transparency-first.

!!! warning "Read this first"
    These notes are an **AI-written study aid**, synthesized from the book chapter by chapter. They are not a substitute for the book and not an authoritative record. When something matters, trust the original text.

## Scope

The applied core — **Part II (Effect Sizes → Pooling → Heterogeneity → Forest Plots → Subgroups → Meta-Regression → Publication Bias)** — plus the chapters used most in evidence-grading practice (Multilevel, Power, Risk-of-Bias, Effect-Size conversion) and Network Meta-Analysis as a ranking capstone. R setup (Part I) and the SEM / standalone-Bayesian chapters are out of scope.

## How it's built

Each chapter is split into short lessons following the book's own section structure. Every lesson leads with the intuition, then the formula with a term-by-term gloss, a worked example, an annotated real figure where one helps, and the code. It closes with a **▶ Verifying a meta-analysis** checklist — the reviewer's red-flags for that concept. Figures are reproduced from the book and credited in their captions.

## Code (read-only)

Code is **R only** (`meta` / `metafor` / `dmetar`), shown and explained rather than run in the browser. R is the standard tool for meta-analysis — it mirrors the book and the evidence-grading pipeline this guide is meant to help audit.

## Math

Formulas are typeset with MathJax. Where a derivation gets genuinely hairy (e.g. the DerSimonian–Laird τ² estimator) a short *simplify* note gives the plain-words version.
