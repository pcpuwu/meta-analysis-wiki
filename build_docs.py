#!/usr/bin/env python3
"""Assemble the Doing-Meta-Analysis notes into a MkDocs (pyodide-mkdocs-theme) docs/ tree + nav.

Second book-mode fork (after Art-of-Statistics) of the ML-Spec build_docs.py. This one
is a *reading* wiki: no in-browser IDE exercises — code (R canonical + Python cross-check)
is shown and explained, read-only. Everything else carries over — PMT theme, MathJax, the
right-panel "In a nutshell" summary, optional per-chapter Test-Yourself quizzes, the
prev/next spine, and figures reproduced from the book.

Source of truth stays in poopie/random/doing-meta-analysis (topics.yml + notes/); this
only ever reads it. Re-run any time topics.yml or the notes change, then `mkdocs serve`.
"""
import shutil
from pathlib import Path

import yaml

SRC = Path("/home/purubuntu/projects/poopie/random/doing-meta-analysis")
NOTES = SRC / "notes"
EXERCISES = SRC / "exercises"   # unused in reading mode; kept so the asset-copy loop is a no-op
IMAGES = SRC / "images"
TOPICS_YML = SRC / "topics.yml"
OUT = Path(__file__).parent / "docs"

ATTRIB = "_AI-generated study companion to Harrer, Cuijpers, Furukawa & Ebert's *Doing Meta-Analysis with R* — not authoritative; trust the book._"


def h1_title(md_path, default):
    """First markdown H1 in the note, else the topics.yml title."""
    if md_path.exists():
        for line in md_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    return default


def page_summary(body):
    """A glance 'nutshell' for the right panel: a short descriptor + the page's
    key concepts (its bolded terms) + its major display formula(s).

    Returns an HTML fragment (one line). Formulas are wrapped in
    <span class="arithmatex">\\(…\\)</span> so MathJax typesets them in the
    sidebar. An explicit front-matter `summary:` overrides the descriptor only.
    """
    import re, html

    def clean(s):
        s = re.sub(r"`([^`]*)`", r"\1", s)               # inline code
        s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)         # bold
        s = re.sub(r"\*([^*]+)\*", r"\1", s)             # italic
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)  # links -> text
        s = re.sub(r"\$([^$]*)\$", r"\1", s)             # inline math -> raw
        s = re.sub(r"[\\${}]", "", s)                     # stray tex chars
        return re.sub(r"\s+", " ", s).strip()

    text = body
    override = None
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            fm = text[3:end]
            m = re.search(r"(?m)^summary:\s*(.+)$", fm)
            if m:
                override = m.group(1).strip().strip("\"'")
            text = text[end + 4 :]

    # 1) descriptor — explicit override, else the first real paragraph (≤170 chars)
    if override is not None:
        desc = override
    else:
        lines = [ln for ln in text.splitlines() if not ln.startswith("# ")]
        para = ""
        for ln in lines:
            if ln.strip() == "":
                if para:
                    break
                continue
            if ln.lstrip().startswith(("#", "!", "$$", "```", ">", "|", "{", "_", "-")):
                if para:
                    break
                continue
            para += " " + ln.strip()
        desc = clean(para)
        if len(desc) > 170:
            cut = desc.rfind(". ", 0, 170)
            desc = desc[: cut + 1] if cut > 90 else desc[:167].rstrip() + "…"

    # 2) key concepts — deliberately bolded terms, minus list-step labels
    seen, concepts = set(), []
    for line in body.splitlines():
        lab = re.match(r"\s*(?:\d+\.|[-*])\s+\*\*(.+?)\*\*", line)
        skip = lab.group(1) if lab else None
        for raw in re.findall(r"\*\*(.+?)\*\*", line):
            if raw == skip or "$" in raw:
                continue
            t = clean(raw).rstrip(" .,:;")
            k = t.lower()
            if t and (len(t) >= 5 or " " in t) and len(t) <= 34 and k not in seen:
                seen.add(k)
                concepts.append(t)
    concepts = concepts[:6]

    # 3) major formulae — display $$…$$ blocks, ranked by substance (length proxy)
    all_disp = [re.sub(r"\s+", " ", f).strip().rstrip(" .,") for f in re.findall(r"\$\$(.+?)\$\$", body, re.S)]
    ranked = sorted(all_disp, key=len, reverse=True)[:2]
    formulas = [f for f in all_disp if f in ranked]

    parts = []
    if desc:
        parts.append("<p>" + html.escape(desc) + "</p>")
    if concepts:
        chips = " · ".join(html.escape(c) for c in concepts)
        parts.append('<span class="toc-summary__sub">Key ideas</span>'
                     '<p class="toc-summary__chips">' + chips + "</p>")
    if formulas:
        spans = "".join('<span class="arithmatex">\\(' + html.escape(f) + '\\)</span>'
                        for f in formulas)
        label = "Key formula" + ("s" if len(formulas) > 1 else "")
        parts.append('<span class="toc-summary__sub">' + label + "</span>"
                     '<div class="toc-summary__math">' + spans + "</div>")
    return "".join(parts)


def note_path(ch_id, slug):
    return NOTES / f"ch{ch_id}" / f"{slug}.md"


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    spec = yaml.safe_load(TOPICS_YML.read_text(encoding="utf-8"))

    # flat ordered list of every lesson, for the prev/next chain
    flat = [(ch, lesson) for ch in spec["chapters"] for lesson in ch["lessons"]]

    def link_to(ch, lesson):
        # uniform path relative to a page at chapter-c/slug.md (depth 1)
        return f"../chapter-{ch['id']}/{lesson['slug']}.md"

    def nav_bar(i):
        if i > 0:
            pc, pt = flat[i - 1]
            left = f"[← {h1_title(note_path(pc['id'], pt['slug']), pt['title'])}]({link_to(pc, pt)}){{ .md-button }}"
        else:
            left = "<span></span>"
        if i < len(flat) - 1:
            nc, nt = flat[i + 1]
            right = f"[{h1_title(note_path(nc['id'], nt['slug']), nt['title'])} →]({link_to(nc, nt)}){{ .md-button }}"
        else:
            right = "<span></span>"
        return f'<div class="ep-nav" markdown>\n\n{left}\n\n{right}\n\n</div>'

    index = {(c["id"], t["slug"]): i for i, (c, t) in enumerate(flat)}

    nav = ["  - Home: index.md", "  - About: about.md"]

    for ch in spec["chapters"]:
        c = ch["id"]
        ch_nav = []
        ch_dir = OUT / f"chapter-{c}"
        ch_dir.mkdir(parents=True, exist_ok=True)

        # copy this chapter's exercise files (so {{ IDE('x') }} resolves) and figures
        for asset_dir in (EXERCISES / f"ch{c}", IMAGES / f"ch{c}"):
            if asset_dir.is_dir():
                for f in asset_dir.iterdir():
                    if f.is_file():
                        shutil.copy(f, ch_dir / f.name)

        for lesson in ch["lessons"]:
            slug = lesson["slug"]
            note = note_path(c, slug)
            title = h1_title(note, lesson["title"])
            body = note.read_text(encoding="utf-8") if note.exists() else f"# {title}\n\n_(notes pending)_\n"

            bar = nav_bar(index[(c, slug)])
            label = "Introduction" if c == 0 else f"Chapter {c}"
            header = f"> **{label} · {ch['title']}** · {ATTRIB}\n\n{bar}\n\n"
            summary = page_summary(body)
            fm = f"---\nsummary: '{summary.replace(chr(39), chr(39) * 2)}'\n---\n" if summary else ""
            first, _, rest = body.partition("\n")  # first == "# Title"
            page = f"{fm}{first}\n\n{header}{rest.lstrip(chr(10))}\n\n{bar}\n"

            (ch_dir / f"{slug}.md").write_text(page, encoding="utf-8")
            nav_title = title.replace("\\", "\\\\").replace('"', '\\"')
            ch_nav.append(f'      - "{nav_title}": chapter-{c}/{slug}.md')

        # per-chapter Test Yourself page (not part of the prev/next chain)
        ty = NOTES / f"ch{c}" / "test-yourself.md"
        if ty.exists():
            (ch_dir / "test-yourself.md").write_text(ty.read_text(encoding="utf-8"), encoding="utf-8")
            ch_nav.append(f'      - "Test Yourself": chapter-{c}/test-yourself.md')

        label = "Introduction" if c == 0 else f"Chapter {c}"
        ch_nav_title = f"{label}: {ch['title']}".replace("\\", "\\\\").replace('"', '\\"')
        nav.append(f'  - "{ch_nav_title}":')
        nav.extend(ch_nav)

    write_index(spec)
    write_about()
    write_extra_css()
    write_mathjax()
    write_config(spec, "\n".join(nav))
    print(f"Built {sum(1 for _ in OUT.rglob('*.md'))} pages into {OUT}")


def write_index(spec):
    lines = [
        f"# {spec['title']}: {spec['subtitle']}\n",
        "A verification-first study companion to **Harrer, Cuijpers, Furukawa & Ebert's "
        "_Doing Meta-Analysis with R_** — the applied chapters broken into short lessons, "
        "each leading with the intuition and the formula (with a plain-words gloss), then "
        "the R code, explained line by line.\n",
        "The goal: read enough of the *why* and the *how* to **audit a meta-analysis like "
        "a reviewer would** — spot the wrong pooling model, mis-read heterogeneity, or a "
        "publication-bias blind spot — and say what to change.\n",
        "## How to use this\n",
        "- Pick a chapter → lesson in the left sidebar and read straight through with "
        "**prev/next**.\n"
        "- The right panel carries an *In a nutshell* card — the key ideas and formulas "
        "at a glance.\n"
        "- Every lesson ends with a **▶ Verifying a meta-analysis** checklist — the "
        "concrete red-flags for that concept.\n"
        "- Code is **read-only R** (`meta` / `metafor` / `dmetar`) — the standard tool for "
        "meta-analysis — shown and explained, not run in the browser.\n",
        "## Chapters\n",
    ]
    for ch in spec["chapters"]:
        lines.append(f"{ch['id']}. **{ch['title']}**  ")
    lines.append(
        f"\n---\n\n*Unofficial personal study aid. All teaching credit belongs to "
        f"{spec['author']} — read the book: _{spec['title']}: {spec['subtitle']}_ "
        "(free online at [doing-meta.guide](https://doing-meta.guide/)).*"
    )
    (OUT / "index.md").write_text("\n".join(lines), encoding="utf-8")


def write_about():
    (OUT / "about.md").write_text(
        "# About & Methodology\n\n"
        "An **unofficial personal study companion** to Harrer, Cuijpers, Furukawa & "
        "Ebert's *Doing Meta-Analysis with R* (Chapman & Hall/CRC, 2021; free online at "
        "[doing-meta.guide](https://doing-meta.guide/)) — transparency-first.\n\n"
        '!!! warning "Read this first"\n'
        "    These notes are an **AI-written study aid**, synthesized from the book "
        "chapter by chapter. They are not a substitute for the book and not an "
        "authoritative record. When something matters, trust the original text.\n\n"
        "## Scope\n\n"
        "The applied core — **Part II (Effect Sizes → Pooling → Heterogeneity → Forest "
        "Plots → Subgroups → Meta-Regression → Publication Bias)** — plus the chapters "
        "used most in evidence-grading practice (Multilevel, Power, Risk-of-Bias, "
        "Effect-Size conversion) and Network Meta-Analysis as a ranking capstone. R "
        "setup (Part I) and the SEM / standalone-Bayesian chapters are out of scope.\n\n"
        "## How it's built\n\n"
        "Each chapter is split into short lessons following the book's own section "
        "structure. Every lesson leads with the intuition, then the formula with a "
        "term-by-term gloss, a worked example, an annotated real figure where one helps, "
        "and the code. It closes with a **▶ Verifying a meta-analysis** checklist — the "
        "reviewer's red-flags for that concept. Figures are reproduced from the book and "
        "credited in their captions.\n\n"
        "## Code (read-only)\n\n"
        "Code is **R only** (`meta` / `metafor` / `dmetar`), shown and explained rather "
        "than run in the browser. R is the standard tool for meta-analysis — it mirrors "
        "the book and the evidence-grading pipeline this guide is meant to help audit.\n\n"
        "## Math\n\n"
        "Formulas are typeset with MathJax. Where a derivation gets genuinely hairy (e.g. "
        "the DerSimonian–Laird τ² estimator) a short *simplify* note gives the plain-words "
        "version.\n",
        encoding="utf-8",
    )


def write_extra_css():
    (OUT / "extra.css").write_text(
        ".ep-nav { display:flex; justify-content:space-between; gap:1rem;\n"
        "          align-items:center; margin:1rem 0; }\n"
        ".ep-nav .md-button { margin:0; }\n"
        ".slide { display:block; margin:1.2rem auto; max-width:100%;\n"
        "         border:1px solid var(--md-default-fg-color--lightest);\n"
        "         border-radius:6px; background:#fff; }\n"
        ".slide-cap { display:block; text-align:center; font-size:.8em;\n"
        "             opacity:.7; margin-top:-.6rem; }\n"
        ".toc-summary { margin:1.2rem 0 0; padding:.7rem .8rem;\n"
        "               border-left:3px solid var(--md-accent-fg-color);\n"
        "               background:var(--md-code-bg-color); border-radius:4px; }\n"
        ".toc-summary__label { display:block; font-size:.62rem;\n"
        "               text-transform:uppercase; letter-spacing:.08em;\n"
        "               font-weight:700; opacity:.6; margin-bottom:.25rem; }\n"
        ".toc-summary p { margin:0 0 .5rem; font-size:.72rem; line-height:1.45;\n"
        "               opacity:.85; }\n"
        ".toc-summary p:last-child { margin-bottom:0; }\n"
        ".toc-summary__sub { display:block; font-size:.6rem; font-weight:700;\n"
        "               text-transform:uppercase; letter-spacing:.06em; opacity:.55;\n"
        "               margin:.2rem 0 .15rem; }\n"
        ".toc-summary__chips { opacity:.95 !important; }\n"
        ".toc-summary__math { font-size:.78rem; overflow-x:auto; margin-bottom:.1rem; }\n"
        ".toc-summary__math .arithmatex { display:block; margin:.15rem 0; }\n"
        '[data-md-color-scheme="slate"] { --md-code-bg-color: hsla(232,12%,16%,1); }\n'
        ".md-typeset .highlight { background:var(--md-code-bg-color);\n"
        "         border:1px solid var(--md-default-fg-color--lightest);\n"
        "         border-radius:6px; margin:1rem 0; }\n"
        ".md-typeset .highlight > pre { margin:0; }\n"
        ".md-typeset .highlight > pre > code { background:transparent; }\n",
        encoding="utf-8",
    )


def write_mathjax():
    js = (
        "window.MathJax = {\n"
        '  tex: { inlineMath: [["\\\\(", "\\\\)"]], displayMath: [["\\\\[", "\\\\]"]],\n'
        "         processEscapes: true, processEnvironments: true },\n"
        '  options: { ignoreHtmlClass: ".*|", processHtmlClass: "arithmatex" }\n'
        "};\n"
        "document$.subscribe(() => {\n"
        "  MathJax.startup.output.clearCache(); MathJax.typesetClear();\n"
        "  MathJax.texReset(); MathJax.typesetPromise();\n"
        "});\n"
    )
    js_dir = OUT / "javascripts"
    js_dir.mkdir(parents=True, exist_ok=True)
    (js_dir / "mathjax.js").write_text(js, encoding="utf-8")


def write_config(spec, nav):
    cfg = (
        f'site_name: "{spec["title"]}: {spec["subtitle"]} — Study Companion"\n'
        'site_url: "https://pcpuwu.github.io/meta-analysis-wiki/"\n'
        "docs_dir: docs\n"
        "use_directory_urls: true\n\n"
        "exclude_docs: |\n"
        "  **/*.py\n"
        "  **/*_REM.md\n\n"
        "theme:\n"
        "  name: pyodide-mkdocs-theme\n"
        "  custom_dir: overrides\n"
        "  language: en\n"
        "  palette:\n"
        "    - scheme: slate\n"
        "      primary: indigo\n"
        "      accent: indigo\n"
        "      toggle: { icon: material/weather-night, name: Light mode }\n"
        "    - scheme: default\n"
        "      primary: indigo\n"
        "      accent: indigo\n"
        "      toggle: { icon: material/weather-sunny, name: Dark mode }\n"
        "  features:\n"
        "    - navigation.tracking\n"
        "    - navigation.top\n"
        "    - navigation.indexes\n"
        "    - toc.follow\n"
        "    - search.highlight\n"
        "    - search.suggest\n"
        "    - content.code.copy\n\n"
        "extra_css:\n"
        "  - extra.css\n\n"
        "extra_javascript:\n"
        "  - javascripts/mathjax.js\n"
        "  - https://unpkg.com/mathjax@3/es5/tex-mml-chtml.js\n\n"
        "plugins:\n"
        "  - search\n"
        "  - pyodide_macros:\n"
        "      on_error_fail: true\n"
        "      build:\n"
        "        ides_id_hash_mode: relative\n"
        "      project:\n"
        "        id: doing-meta-analysis\n"
        "      playground:\n"
        "        include: none\n\n"
        "markdown_extensions:\n"
        "  - md_in_html\n"
        "  - admonition\n"
        "  - attr_list\n"
        "  - pymdownx.details\n"
        "  - pymdownx.highlight\n"
        "  - pymdownx.inlinehilite\n"
        "  - pymdownx.snippets\n"
        "  - pymdownx.emoji:\n"
        "      emoji_index: !!python/name:material.extensions.emoji.twemoji\n"
        "      emoji_generator: !!python/name:material.extensions.emoji.to_svg\n"
        "  - pymdownx.superfences:\n"
        "      custom_fences:\n"
        "        - name: mermaid\n"
        "          class: mermaid\n"
        "          format: !!python/name:pymdownx.superfences.fence_code_format\n"
        "  - pymdownx.arithmatex:\n"
        "      generic: true\n"
        "  - pymdownx.striphtml:\n"
        "      strip_js_on_attributes: false\n"
        '      strip_attributes: ""\n'
        "  - toc:\n"
        "      permalink: true\n\n"
        "nav:\n" + nav + "\n"
    )
    (Path(__file__).parent / "mkdocs.yml").write_text(cfg, encoding="utf-8")


if __name__ == "__main__":
    main()
