"""HTML shell, navigation and reusable page components."""
from __future__ import annotations

import html
import json
from pathlib import Path

SITE_TITLE = "Probability and Stochastic Processes"
SITE_SUBTITLE = "The Complete Digital Textbook"

RESOURCES = [
    ("formula-handbook.html", "Formula handbook", "Master cross-module formula index"),
    ("theorems.html", "Theorem library", "Statements, proofs, cross-references"),
    ("glossary.html", "Glossary", "Searchable mathematical dictionary"),
    ("lab.html", "Interactive laboratory", "Simulators and calculators"),
    ("exam.html", "Practice examination", "Mixed assessment, timed"),
    ("search.html", "Search", "Full-text site search"),
    ("bibliography.html", "Bibliography", "Sources and how they are used"),
    ("about.html", "About &amp; QA", "Coverage matrix, audit, limitations"),
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def sidebar(modules: list[dict], active: str, depth: str = "") -> str:
    out = ['<nav class="sidebar" id="sidebar" aria-label="Textbook navigation">',
           '<div class="sidebar-inner">',
           f'<a class="side-brand" href="{depth}index.html"><span class="side-mark">&Sigma;</span>'
           f'<span><strong>Probability &amp;<br>Stochastic Processes</strong>'
           f'<small>Digital textbook</small></span></a>',
           '<a class="side-home" href="index.html">Home &amp; course map</a>']
    for m in modules:
        open_cls = " open" if active.startswith(f"m{m['n']}-") or active == f"module-{m['n']}.html" else ""
        out.append(f'<details class="side-module{open_cls}"{" open" if open_cls else ""}>')
        out.append(f'<summary><span class="side-num">Module {m["n"]}</span>'
                   f'<span class="side-title">{esc(m["short"])}</span></summary>')
        out.append("<ul>")
        out.append(f'<li><a href="module-{m["n"]}.html" class="{"active" if active == f"module-{m["n"]}.html" else ""}">Module overview</a></li>')
        for t in m["topics"]:
            cls = "active" if active == t["file"] else ""
            out.append(f'<li><a class="{cls}" href="{t["file"]}">{t["num"]}. {esc(t["title"])}</a></li>')
        out.append(f'<li class="side-extra"><a href="formula-sheet-{m["n"]}.html">Formula sheet</a></li>')
        out.append(f'<li class="side-extra"><a href="quiz-{m["n"]}.html">Module quiz</a></li>')
        out.append("</ul></details>")
    out.append('<details class="side-module"><summary><span class="side-num">Reference</span>'
               '<span class="side-title">Library</span></summary><ul>')
    for href, label, _ in RESOURCES:
        cls = "active" if active == href else ""
        out.append(f'<li><a class="{cls}" href="{href}">{label}</a></li>')
    out.append("</ul></details>")
    out.append("</div></nav>")
    return "\n".join(out)


def page(title: str, body: str, modules: list[dict], active: str,
         description: str = "", body_class: str = "", script: str = "") -> str:
    full_title = f"{title} &middot; {SITE_TITLE}" if title else SITE_TITLE
    return f"""<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{esc(description or 'A postgraduate digital textbook on probability theory and stochastic processes.')}">
<link rel="stylesheet" href="assets/katex/katex.min.css">
<link rel="stylesheet" href="assets/css/main.css">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<script>
(function(){{try{{var t=localStorage.getItem('psp.theme');if(t){{document.documentElement.dataset.theme=t;}}}}catch(e){{}}}})();
</script>
</head>
<body class="{body_class}">
<a class="skip-link" href="#main">Skip to content</a>
<header class="topbar">
  <button class="icon-btn" id="menuBtn" aria-label="Open navigation" aria-expanded="false" aria-controls="sidebar">
    <span class="burger"></span>
  </button>
  <a class="brand" href="index.html">
    <span class="brand-mark">&Sigma;</span>
    <span class="brand-text"><strong>Probability &amp; Stochastic Processes</strong><small>The Complete Digital Textbook</small></span>
  </a>
  <div class="topbar-actions">
    <a class="search-btn" href="search.html" aria-label="Search the textbook">
      <span class="search-ico" aria-hidden="true"></span><span class="search-hint">Search</span><kbd>Ctrl K</kbd>
    </a>
    <button class="icon-btn theme-btn" id="themeBtn" aria-label="Switch colour theme" title="Switch light / dark theme">
      <span class="theme-ico" aria-hidden="true"></span>
    </button>
  </div>
</header>
<div class="layout">
{sidebar(modules, active)}
<main id="main" class="content" tabindex="-1">
{body}
</main>
</div>
<button class="to-top" id="toTop" aria-label="Back to top" hidden>&uarr;</button>
<footer class="site-foot">
  <p><strong>{SITE_TITLE}</strong> &mdash; a postgraduate digital textbook. Content written for study use; verify against the cited sources before relying on it in research.</p>
  <p class="foot-links"><a href="about.html">About &amp; quality audit</a> &middot; <a href="bibliography.html">Bibliography</a> &middot; <a href="syllabus.html">Syllabus coverage</a></p>
</footer>
<script src="assets/js/app.js" defer></script>
{script}
</body>
</html>
"""


def crumbs(items: list[tuple[str, str | None]]) -> str:
    parts = []
    for i, (label, href) in enumerate(items):
        if href and i < len(items) - 1:
            parts.append(f'<a href="{href}">{label}</a>')
        else:
            parts.append(f'<span aria-current="page">{label}</span>')
    return '<nav class="crumbs" aria-label="Breadcrumb">' + '<span class="sep">/</span>'.join(parts) + "</nav>"


def topic_nav(prev: dict | None, nxt: dict | None) -> str:
    out = ['<nav class="pager" aria-label="Topic navigation">']
    if prev:
        out.append(f'<a class="pager-prev" href="{prev["file"]}"><span>Previous</span>'
                   f'<strong>{esc(prev["title"])}</strong></a>')
    else:
        out.append('<span class="pager-prev is-empty"></span>')
    if nxt:
        out.append(f'<a class="pager-next" href="{nxt["file"]}"><span>Next</span>'
                   f'<strong>{esc(nxt["title"])}</strong></a>')
    else:
        out.append('<span class="pager-next is-empty"></span>')
    out.append("</nav>")
    return "\n".join(out)


def objectives_list(objectives: list[str], unit: str = "topic") -> str:
    if not objectives:
        return ""
    lis = "".join(f"<li>{o}</li>" for o in objectives)  # already rich-rendered by the caller
    return (f'<div class="objectives"><p class="objectives-title">After this {unit} you should be able to</p>'
            f'<ul>{lis}</ul></div>')


def mathjax_note() -> str:
    return ""
