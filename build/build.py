#!/usr/bin/env python3
"""Static site generator for the Probability & Stochastic Processes textbook.

Reads authored content from content/m{1..5}/*.md and structured reference data
from data/*.json, renders all mathematics with KaTeX at build time, and writes a
self-contained static site into site/ (ready for GitHub Pages).

Usage:  python3 build/build.py [--out site]
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))

import mdblocks as mb  # noqa: E402
import templating as tp  # noqa: E402

MATH = mb.MathStore()
WARNINGS: list[str] = []
STATS = {"topics": 0, "words": 0, "exercises": 0, "examples": 0, "proofs": 0, "theorems": 0}

KATEX_MACROS = {
    "\\E": "\\mathbb{E}", "\\Prob": "\\mathbb{P}", "\\Var": "\\operatorname{Var}",
    "\\Cov": "\\operatorname{Cov}", "\\Corr": "\\operatorname{Corr}",
    "\\R": "\\mathbb{R}", "\\N": "\\mathbb{N}", "\\Z": "\\mathbb{Z}", "\\Q": "\\mathbb{Q}",
    "\\C": "\\mathbb{C}", "\\given": "\\mid", "\\dd": "\\mathrm{d}",
    "\\indep": "\\perp\\!\\!\\!\\perp", "\\1": "\\mathbf{1}",
    "\\normal": "\\mathcal{N}", "\\eps": "\\varepsilon",
    "\\Bin": "\\operatorname{Bin}", "\\Bernoulli": "\\operatorname{Bernoulli}", "\\Poi": "\\operatorname{Poi}",
    "\\Geom": "\\operatorname{Geom}", "\\NB": "\\operatorname{NB}",
    "\\Unif": "\\operatorname{Unif}", "\\Exp": "\\operatorname{Exp}",
    "\\Gam": "\\operatorname{Gamma}", "\\Beta": "\\operatorname{Beta}",
    "\\Weib": "\\operatorname{Weib}", "\\supp": "\\operatorname{supp}",
    "\\iid": "\\overset{\\text{iid}}{\\sim}", "\\disteq": "\\overset{d}{=}",
    "\\dto": "\\overset{d}{\\longrightarrow}", "\\pto": "\\overset{P}{\\longrightarrow}",
    "\\asto": "\\overset{\\text{a.s.}}{\\longrightarrow}",
    "\\Lto": "\\overset{L^p}{\\longrightarrow}", "\\abs": "\\left|#1\\right|",
    "\\set": "\\left\\{#1\\right\\}", "\\indicator": "\\mathbf{1}_{#1}",
}


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------

def read_json(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def plain(text: str) -> str:
    """Strip authoring markup to plain text for search indexes and word counts."""
    text = re.sub(r"::[a-z]+\{.*?\}", " ", text)
    text = text.replace("::end", " ")
    text = re.sub(r"\$\$.+?\$\$", " [math] ", text, flags=re.S)
    text = re.sub(r"\$[^$]+?\$", " [math] ", text)
    text = re.sub(r"@@(hint|answer)", " ", text)
    text = re.sub(r"[#*`>|-]{1,}", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def tokenize_math(text: str) -> str:
    return MATH.tokenize(text)


def rich(text: str) -> str:
    """Extract mathematics first, then escape the remaining text.

    Escaping before tokenising would turn the < in $a<b$ into &lt; and break
    the LaTeX, so the order matters.
    """
    return html.escape(tokenize_math(str(text)), quote=False)


# --------------------------------------------------------------------------
# content loading
# --------------------------------------------------------------------------

def load_modules() -> list[dict]:
    modules = []
    for n in range(1, 6):
        mdir = ROOT / "content" / f"m{n}"
        intro_path = mdir / "00-module.md"
        meta, body = mb.parse_front_matter(intro_path.read_text(encoding="utf-8"))
        topics = []
        for f in sorted(mdir.glob("*.md")):
            if f.name == "00-module.md":
                continue
            tmeta, tbody = mb.parse_front_matter(f.read_text(encoding="utf-8"))
            tmeta["_path"] = f
            tmeta["_body"] = tbody
            topics.append(tmeta)
        topics.sort(key=lambda t: t.get("order", 0))
        for i, t in enumerate(topics, 1):
            t["num"] = f"{n}.{i}"
            t["file"] = f"m{n}-t{i:02d}-{t['slug']}.html"
            t["module"] = n
        modules.append({"n": n, "title": meta.get("title", f"Module {n}"),
                        "short": meta.get("short", meta.get("title", f"Module {n}")),
                        "meta": meta, "body": body, "topics": topics})
    return modules


# --------------------------------------------------------------------------
# page builders
# --------------------------------------------------------------------------

def build_topic_page(mod: dict, topic: dict, prev, nxt) -> str:
    body_tok = tokenize_math(topic["_body"])
    items = mb.parse_blocks(body_tok)
    prefix = f"m{mod['n']}t{topic['order']:02d}"
    sections = mb.build_sections(items, prefix)
    content = mb.render_sections(sections)

    for kind, payload in items:
        if kind == "block":
            if payload.kind in ("ex",):
                STATS["examples"] += 1
            if payload.kind == "exercise":
                STATS["exercises"] += 1
            if payload.kind == "proof":
                STATS["proofs"] += 1

    toc = "".join(f'<li><a href="#{s.anchor}">{html.escape(re.sub(r"[$*]", "", s.title))}</a></li>'
                  for s in sections)
    objectives = tp.objectives_list([rich(o) for o in topic.get("objectives", [])])
    prereq = topic.get("prereqs", "")
    prereq_html = (f'<p class="prereq"><span>Prerequisites</span> {rich(prereq)}</p>'
                   if prereq else "")
    mins = topic.get("minutes", 40)

    body = f"""
{tp.crumbs([("Home", "index.html"), (f"Module {mod['n']}", f"module-{mod['n']}.html"), (topic['title'], None)])}
<article class="topic" data-topic="{topic['file']}">
  <header class="topic-head">
    <p class="eyebrow">Module {mod['n']} &middot; Topic {topic['num']}</p>
    <h1>{tp.esc(topic['title'])}</h1>
    <p class="topic-meta"><span class="pill">{mins} min read</span>
      <span class="pill pill-ghost">{topic.get('kind', 'Theory')}</span>
      <button class="btn btn-small mark-btn" data-mark="{topic['file']}" aria-pressed="false">Mark as studied</button>
    </p>
    {objectives}
    {prereq_html}
  </header>
  <details class="local-toc"><summary>On this page</summary><ul>{toc}</ul></details>
  <div class="prose">{content}</div>
  {tp.topic_nav(prev, nxt)}
</article>
"""
    return tp.page(f"{topic['num']} {topic['title']}", body, mods_for_nav, topic["file"],
                   description=plain(f"Module {mod['n']}, Topic {topic['num']}: {topic['title']}"))


def build_module_page(mod: dict) -> str:
    meta = mod["meta"]
    body_tok = tokenize_math(mod["body"])
    sections = mb.build_sections(mb.parse_blocks(body_tok), f"module{mod['n']}")
    intro = mb.render_sections(sections)
    objs = tp.objectives_list([rich(o) for o in meta.get("objectives", [])], unit="module")
    rows = []
    for t in mod["topics"]:
        rows.append(f'<tr><td class="num">{t["num"]}</td>'
                    f'<td><a href="{t["file"]}">{tp.esc(t["title"])}</a></td>'
                    f'<td>{rich(t.get("blurb", ""))}</td>'
                    f'<td class="mins">{t.get("minutes", 40)} min</td></tr>')
    table = ('<div class="table-wrap"><table class="topic-table"><thead><tr>'
             '<th>#</th><th>Topic</th><th>What it covers</th><th>Time</th></tr></thead><tbody>'
             + "".join(rows) + "</tbody></table></div>")
    extras = f"""
<div class="card-grid">
  <a class="card" href="formula-sheet-{mod['n']}.html"><h3>Formula sheet</h3>
    <p>Every formula in Module {mod['n']} with symbols, conditions and cross-references.</p></a>
  <a class="card" href="quiz-{mod['n']}.html"><h3>Module quiz</h3>
    <p>Multiple choice, true/false, numerical and conceptual questions with explanations.</p></a>
  <a class="card" href="lab.html#module-{mod['n']}"><h3>Interactive figures</h3>
    <p>Simulators and calculators for this module, with the mathematics explained.</p></a>
  <a class="card" href="theorems.html?module={mod['n']}"><h3>Theorem library</h3>
    <p>Statements, assumptions and proofs of the results used in this module.</p></a>
</div>"""
    body = f"""
{tp.crumbs([("Home", "index.html"), (f"Module {mod['n']}", None)])}
<article class="module-page">
  <header class="module-head">
    <p class="eyebrow">Module {mod['n']}</p>
    <h1>{tp.esc(mod['title'])}</h1>
    {objs}
  </header>
  <div class="prose">{intro}</div>
  <h2>Topic index</h2>
  {table}
  <h2>Module resources</h2>
  {extras}
</article>
"""
    return tp.page(f"Module {mod['n']}: {mod['title']}", body, mods_for_nav, f"module-{mod['n']}.html",
                   description=meta.get("blurb", ""))


def build_home(modules: list[dict]) -> str:
    cards = []
    for m in modules:
        n = m["n"]
        topics = "".join(f'<li><a href="{t["file"]}">{t["num"]} {tp.esc(t["title"])}</a></li>'
                         for t in m["topics"])
        cards.append(f"""
<div class="module-card" data-module="{n}">
  <span class="module-num">{n}</span>
  <h3><a href="module-{n}.html">{tp.esc(m['title'])}</a></h3>
  <p>{rich(m['meta'].get('blurb', ''))}</p>
  <p class="module-count">{len(m['topics'])} topics &middot; <span class="prog-inline" data-module="{n}">0/{len(m['topics'])} studied</span></p>
  <ul class="module-topics">{topics}</ul>
</div>""")
    import json as _json
    course = {"modules": [{"n": m["n"], "short": m["short"],
                           "topics": [{"file": t["file"], "title": t["title"]} for t in m["topics"]]}
                          for m in modules]}
    body = f"""
<script id="courseData" type="application/json">{_json.dumps(course)}</script>
<section class="hero">
  <p class="eyebrow">Postgraduate course &middot; Five modules &middot; {STATS_TOTAL_TOPICS} topics</p>
  <h1>Probability and Stochastic Processes</h1>
  <p class="hero-sub">A complete digital textbook: rigorous theory with proofs, worked problems at three
  levels, formula sheets, a theorem library, interactive simulations and self-assessment.</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="module-1.html">Start with Module 1</a>
    <a class="btn" href="syllabus.html">Syllabus coverage</a>
    <a class="btn btn-ghost" href="lab.html">Interactive lab</a>
  </div>
</section>

<section class="panel progress-panel" aria-labelledby="prog-h">
  <h2 id="prog-h">Your progress</h2>
  <p class="muted">Progress is stored in this browser only (localStorage). It is not synchronised
  across devices or browsers, and clearing site data resets it.</p>
  <div class="progress-grid" id="progressGrid">
    <p class="muted">Loading progress&hellip;</p>
  </div>
  <div class="progress-actions">
    <button class="btn btn-small" id="resetProgress">Reset progress</button>
    <span class="muted small" id="recentTopics"></span>
  </div>
</section>

<section aria-labelledby="modules-h">
  <h2 id="modules-h">The five modules</h2>
  <div class="module-grid">{"".join(cards)}</div>
</section>

<section class="panel" aria-labelledby="howto-h">
  <h2 id="howto-h">How to use this textbook</h2>
  <div class="cols-3">
    <div>
      <h3>Study the theory</h3>
      <p>Each topic opens with objectives, then develops motivation, formal definitions, theorems with
      proofs and worked examples. Boxed "common pitfall" notes mark the distinctions examiners test:
      pairwise versus mutual independence, convergence in probability versus almost surely, a
      stationary distribution versus a limiting one.</p>
    </div>
    <div>
      <h3>Work the problems</h3>
      <p>Every topic carries Level 1 (conceptual), Level 2 (numerical) and Level 3 (advanced) problems.
      Solved examples show every intermediate step; practice exercises hide hints and full solutions
      behind expandable panels so you can attempt them first.</p>
    </div>
    <div>
      <h3>Simulate and test</h3>
      <p>The interactive laboratory implements the mathematics rather than illustrating it: you can
      watch the empirical distribution converge, check a stationary distribution numerically, or
      simulate a non-homogeneous Poisson process. Quizzes give immediate feedback with explanations.</p>
    </div>
  </div>
</section>

<section class="panel" aria-labelledby="src-h">
  <h2 id="src-h">Sources</h2>
  <p>The textbook is built on four supplied books &mdash; Hoel, Port &amp; Stone; Rotar;
  Rohatgi &amp; Saleh; and Spiegel, Schiller &amp; Srinivasan &mdash; supplemented by verified
  university and reference material where the books are silent. Each topic ends with the exact
  chapters and sections used, and every externally sourced claim is attributed.</p>
  <p><a href="bibliography.html">Bibliography and source usage &rarr;</a></p>
</section>
"""
    return tp.page("", body, modules, "index.html",
                   description="A postgraduate digital textbook on probability theory and stochastic processes: "
                               "five modules, rigorous proofs, worked problems, formula sheets and interactive simulations.")


def sym(text: str) -> str:
    """Render a symbols field, wrapping bare LaTeX (no $ delimiters) as maths."""
    text = str(text)
    if "\\" in text and "$" not in text:
        return rich("$" + text + "$")
    return rich(text)


def build_formula_pages(formulas: list[dict], modules: list[dict]) -> dict[str, str]:
    pages: dict[str, str] = {}
    for m in modules:
        n = m["n"]
        rows = [f for f in formulas if f["module"] == n]
        cats: dict[str, list] = {}
        for f in rows:
            cats.setdefault(f["category"], []).append(f)
        blocks = []
        for cat, items in cats.items():
            trs = []
            for f in items:
                tex = tokenize_math(f"$${f['tex']}$$")
                trs.append(f"""<tr id="f-{f['id']}">
  <td class="f-tex">{tex}<span class="f-name">{rich(f['name'])}</span></td>
  <td><strong>Symbols.</strong> {sym(f['symbols'])}</td>
  <td><strong>Conditions.</strong> {rich(f['conditions'])}</td>
  <td>{rich(f['interpretation'])}<span class="f-ref">See <a href="{f['ref']}">{tp.esc(f['ref_title'])}</a></span></td>
</tr>""")
            blocks.append(f'<h3 class="f-cat">{tp.esc(cat)}</h3><div class="table-wrap"><table class="formula-table">'
                          f'<thead><tr><th>Formula</th><th>Symbols</th><th>Conditions</th><th>Meaning &amp; reference</th></tr></thead>'
                          f'<tbody>{"".join(trs)}</tbody></table></div>')
        body = f"""
{tp.crumbs([("Home", "index.html"), (f"Module {n}", f"module-{n}.html"), (f"Formula sheet {n}", None)])}
<article class="ref-page">
  <header><p class="eyebrow">Module {n}</p><h1>Formula sheet &mdash; {tp.esc(m['title'])}</h1>
  <p class="lead">{len(rows)} formulas, each with its symbols, the conditions under which it holds, and the
  topic where it is derived. The <a href="formula-handbook.html">master handbook</a> collects all five
  modules and supports cross-module search.</p></header>
  <div class="filterbar"><input type="search" class="filter-input" data-filter="formula" placeholder="Filter formulas in this module&hellip;" aria-label="Filter formulas"></div>
  {"".join(blocks)}
</article>
"""
        pages[f"formula-sheet-{n}.html"] = tp.page(f"Formula sheet {n}", body, mods_for_nav,
                                                   f"formula-sheet-{n}.html")
    return pages


def build_handbook(formulas: list[dict]) -> str:
    items = []
    for f in formulas:
        items.append({
            "id": f["id"], "module": f["module"], "cat": f["category"], "name": rich(f["name"]),
            "tex": tokenize_math(f"$${f['tex']}$$"), "symbols": sym(f["symbols"]),
            "conditions": rich(f["conditions"]), "interp": rich(f["interpretation"]),
            "ref": f["ref"], "refTitle": f["ref_title"],
        })
    payload = json.dumps(items, ensure_ascii=False)
    body = f"""
{tp.crumbs([("Home", "index.html"), ("Formula handbook", None)])}
<article class="ref-page">
  <header><p class="eyebrow">Reference</p><h1>Master formula handbook</h1>
  <p class="lead">Every formula in the textbook, searchable across modules. Search matches the formula
  name, the symbols used, the conditions and the interpretation.</p></header>
  <div class="filterbar">
    <input type="search" id="hbSearch" class="filter-input" placeholder="Search all formulas, e.g. 'variance of sum', 'Bayes', 'memoryless'&hellip;" aria-label="Search formulas">
    <select id="hbModule" aria-label="Filter by module"><option value="">All modules</option>
      <option value="1">Module 1</option><option value="2">Module 2</option>
      <option value="3">Module 3</option><option value="4">Module 4</option>
      <option value="5">Module 5</option></select>
    <span class="muted small" id="hbCount"></span>
  </div>
  <div id="handbookList" class="handbook-list"></div>
  <noscript><p class="muted">This searchable list needs JavaScript. The per-module formula sheets
  contain the same content without scripting: <a href="formula-sheet-1.html">1</a>,
  <a href="formula-sheet-2.html">2</a>, <a href="formula-sheet-3.html">3</a>,
  <a href="formula-sheet-4.html">4</a>, <a href="formula-sheet-5.html">5</a>.</p></noscript>
</article>
<script id="handbookData" type="application/json">{payload}</script>
<script src="assets/js/handbook.js" defer></script>
"""
    return tp.page("Master formula handbook", body, mods_for_nav, "formula-handbook.html")


def build_theorems(theorems: list[dict]) -> str:
    names = {t["id"]: t["name"] for t in theorems}
    cards = []
    for t in theorems:
        stmt = tokenize_math(t["statement"])
        proof = tokenize_math(t["proof"]) if t.get("proof") else ""
        sup = ('<span class="tag tag-sup">Supplementary</span>' if t.get("supplementary")
               else '<span class="tag tag-core">Syllabus</span>')
        rel = "".join(f'<a class="chip" href="#{r}">{tp.esc(names.get(r, r))}</a>'
                      for r in t.get("related", []))
        proof_html = (f'<details class="thm-proof"><summary>Proof</summary><div class="prose">{proof}</div></details>'
                      if proof else '<p class="muted small">Proof omitted here; see the linked topic for the argument.</p>')
        cards.append(f"""
<article class="thm-card" id="{t['id']}" data-module="{t['module']}" data-sup="{1 if t.get('supplementary') else 0}">
  <header><p class="thm-meta"><span class="tag tag-m">Module {t['module']}</span>{sup}</p>
  <h3>{rich(t['name'])}</h3></header>
  <div class="thm-stmt prose">{stmt}</div>
  <p class="thm-assume"><strong>Assumptions.</strong> {rich(t['assumptions'])}</p>
  {proof_html}
  <p class="thm-intuition"><strong>Intuition.</strong> {rich(t['intuition'])}</p>
  <p class="thm-example"><strong>Application.</strong> {rich(t['example'])}</p>
  <p class="thm-links"><strong>Related:</strong> {rel or '&mdash;'}</p>
  <p class="thm-src"><strong>Where it is used:</strong> <a href="{t['ref']}">{tp.esc(t['ref_title'])}</a>
  &middot; Source: {tp.esc(t['source'])}</p>
</article>""")
    body = f"""
{tp.crumbs([("Home", "index.html"), ("Theorem library", None)])}
<article class="ref-page">
  <header><p class="eyebrow">Reference</p><h1>Theorem and proof library</h1>
  <p class="lead">{len(theorems)} results from the five modules: statement, assumptions, proof, intuition,
  application and cross-references. Results marked <em>Syllabus</em> are required by the official syllabus;
  those marked <em>Supplementary</em> support the syllabus material.</p></header>
  <div class="filterbar">
    <input type="search" id="thmSearch" class="filter-input" placeholder="Search theorems by name or content&hellip;" aria-label="Search theorems">
    <select id="thmModule" aria-label="Filter by module"><option value="">All modules</option>
      <option value="1">Module 1</option><option value="2">Module 2</option>
      <option value="3">Module 3</option><option value="4">Module 4</option>
      <option value="5">Module 5</option></select>
    <label class="chk"><input type="checkbox" id="thmCoreOnly"> Syllabus results only</label>
    <span class="muted small" id="thmCount"></span>
  </div>
  <div class="thm-list">{"".join(cards)}</div>
</article>
<script src="assets/js/library.js" defer></script>
"""
    return tp.page("Theorem library", body, mods_for_nav, "theorems.html")


def notation(text: str) -> str:
    if not text:
        return "&mdash;"
    return rich(text) if "$" in text else rich(f"${text}$")


def build_glossary(entries: list[dict]) -> str:
    entries = sorted(entries, key=lambda e: e["term"].lower())
    slug = lambda t: re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    cards = []
    seen: set[str] = set()
    present: set[str] = set()
    known = {slug(e["term"]) for e in entries}
    for e in entries:
        letter = e["term"][0].upper()
        present.add(letter)
        anchor = ""
        if letter not in seen:
            seen.add(letter)
            anchor = f'<span class="alpha-anchor" id="alpha-{letter}"></span>'
        rel = "".join(f'<a class="chip" href="#g-{slug(x)}">{rich(x)}</a>'
                      for x in e.get("related", []) if slug(x) in known)
        cards.append(f"""
{anchor}<article class="gloss-card" id="g-{slug(e['term'])}" data-module="{e['module']}" data-term="{tp.esc(e['term'])}">
  <h3>{rich(e['term'])} <span class="gloss-letter">{letter}</span></h3>
  <p class="gloss-def">{rich(e['definition'])}</p>
  <p class="gloss-int"><strong>In words.</strong> {rich(e['intuition'])}</p>
  <p class="gloss-not"><strong>Notation.</strong> {notation(e.get('notation', ''))}</p>
  <p class="gloss-ex"><strong>Example.</strong> {rich(e['example'])}</p>
  <p class="gloss-rel"><strong>Related.</strong> {rel or '&mdash;'}</p>
  <p class="gloss-src">Module {e['module']} &middot; <a href="{e['ref']}">{tp.esc(e['ref_title'])}</a></p>
</article>""")
    letters = "".join(
        (f'<a class="letter" href="#alpha-{c}">{c}</a>' if c in present
         else f'<span class="letter is-off" aria-disabled="true">{c}</span>')
        for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    body = f"""
{tp.crumbs([("Home", "index.html"), ("Glossary", None)])}
<article class="ref-page">
  <header><p class="eyebrow">Reference</p><h1>Mathematical glossary</h1>
  <p class="lead">{len(entries)} terms with formal definition, plain-language reading, notation, an example,
  related concepts and a link back to the topic that develops them.</p></header>
  <div class="filterbar">
    <input type="search" id="glossSearch" class="filter-input" placeholder="Search terms and definitions&hellip;" aria-label="Search glossary">
    <select id="glossModule" aria-label="Filter by module"><option value="">All modules</option>
      <option value="1">Module 1</option><option value="2">Module 2</option>
      <option value="3">Module 3</option><option value="4">Module 4</option>
      <option value="5">Module 5</option></select>
    <span class="muted small" id="glossCount"></span>
  </div>
  <div class="alpha-index">{letters}</div>
  <div class="gloss-list">{"".join(cards)}</div>
</article>
<script src="assets/js/library.js" defer></script>
"""
    return tp.page("Glossary", body, mods_for_nav, "glossary.html")


def build_lab(widgets: list[dict]) -> str:
    groups: dict[int, list] = {}
    for w in widgets:
        groups.setdefault(w["module"], []).append(w)
    navs = "".join(f'<a class="chip" href="#module-{m}">Module {m}</a>' for m in sorted(groups))
    secs = []
    for m in sorted(groups):
        figs = []
        for w in groups[m]:
            figs.append(f"""
<figure class="widget" data-widget="{w['id']}" id="w-{w['id']}">
  <div class="widget-head"><h3>{tp.esc(w['title'])}</h3>
    <p class="widget-sub">{tp.esc(w['subtitle'])}</p></div>
  <div class="widget-body"><p class="widget-loading">Loading interactive figure&hellip;</p></div>
  <figcaption><strong>The mathematics.</strong> {tp.esc(w['math'])}
  <span class="widget-note">Sampling outcomes are random: two runs with identical settings will
  differ slightly. The theoretical values shown are exact.</span></figcaption>
</figure>""")
        secs.append(f'<section id="module-{m}" class="lab-section"><h2>Module {m} figures</h2>{"".join(figs)}</section>')
    body = f"""
{tp.crumbs([("Home", "index.html"), ("Interactive laboratory", None)])}
<article class="lab-page">
  <header><p class="eyebrow">Interactive</p><h1>Mathematical laboratory</h1>
  <p class="lead">Each figure computes the mathematics directly in your browser. Parameters are shown,
  numerical output is printed alongside the plot, and theoretical curves are drawn against simulated
  ones so you can see the difference between an exact result and a finite-sample approximation.</p>
  <p class="lab-nav">{navs}</p></header>
  {"".join(secs)}
</article>
<script src="assets/js/widgets.js" defer></script>
<script src="assets/js/widgets-m1.js" defer></script>
<script src="assets/js/widgets-m2.js" defer></script>
<script src="assets/js/widgets-m3.js" defer></script>
<script src="assets/js/widgets-m4.js" defer></script>
<script src="assets/js/widgets-m5.js" defer></script>
"""
    return tp.page("Interactive laboratory", body, mods_for_nav, "lab.html")


def build_bibliography(sources: dict, modules: list[dict]) -> str:
    books = []
    for b in sources["books"]:
        chaps = "".join(
            f'<li><strong>Ch. {c["n"]}.</strong> {tp.esc(c["title"])}'
            + (f'<span class="muted small"> &mdash; sections: {tp.esc("; ".join(c["sections"]))}</span>' if c.get("sections") else "")
            + "</li>" for c in b["chapters"])
        edition = f", {tp.esc(b['edition'])}" if b.get("edition") else ""
        books.append(f"""
<article class="bib-card" id="src-{b['key'].lower()}">
  <h3>{tp.esc(b['authors'])}</h3>
  <p class="bib-title"><em>{tp.esc(b['title'])}</em>{edition}. {tp.esc(b.get('series', ''))}</p>
  <p class="bib-role">{tp.esc(b['role'])}</p>
  <details><summary>Chapters and sections used</summary><ul class="bib-chaps">{chaps}</ul></details>
</article>""")
    ext = []
    for e in sources["external"]:
        link = (f'<a href="{tp.esc(e["url"])}" rel="noopener">{tp.esc(e["url"])}</a>'
                if e.get("url") else "")
        ext.append(f'<li><strong>{tp.esc(e["authors"])}</strong>, <em>{tp.esc(e["title"])}</em>'
                   f'{", " + tp.esc(e["edition"]) if e.get("edition") else ""}. '
                   f'{tp.esc(e["use"])} {link}</li>')
    body = f"""
{tp.crumbs([("Home", "index.html"), ("Bibliography", None)])}
<article class="ref-page">
  <header><p class="eyebrow">Reference</p><h1>Bibliography and source usage</h1>
  <p class="lead">Four supplied textbooks are the primary sources. The syllabus controls scope; the books
  supply notation, depth and worked technique. Where the books do not cover a syllabus point, verified
  external references are used and labelled as supplementary.</p></header>

<h2>Primary textbooks</h2>
<div class="bib-grid">{"".join(books)}</div>

<h2>How sources are cited in the text</h2>
<p>Each topic ends with a <em>Sources for this topic</em> block naming the chapters and sections used.
Inline attribution appears as a short reference box (<code>Source: TB3, Ch. 1, &sect;1.2</code>) where a
specific result, convention or problem is taken from a book. External material is cited as
&ldquo;supplementary&rdquo; with a full reference. No page numbers are given unless they were read
directly from the page during source analysis; where a page number could not be verified it is omitted
rather than guessed.</p>

<h2>Supplementary and verification sources</h2>
<ul class="bib-ext">{"".join(ext)}</ul>

<h2>What is original and what is derived</h2>
<p>All prose, worked solutions, exercises, proofs written out in full, data structures and code in this
textbook were written for this project. Theorem statements, definitions and standard derivations follow
the conventions of the four textbooks and the standard literature; they are mathematical facts, not
copyrightable expression, and they are attributed. No passage is reproduced verbatim from any source.</p>

<h2>Numerical verification</h2>
<p>Worked numerical answers were checked by recomputation (see <code>tools/verify_numbers.py</code> in the
project source) and, where a closed form exists, against the formula it should reproduce. Simulation
outputs in the laboratory are labelled as simulations and are not claimed to be exact.</p>
</article>
"""
    return tp.page("Bibliography", body, mods_for_nav, "bibliography.html")


def build_about(modules: list[dict], stats: dict, coverage: list[dict]) -> str:
    rows = "".join(
        f'<tr><td>{c["module"]}</td><td>{tp.esc(c["topic"])}</td>'
        f'<td><a href="{c["page"]}">{tp.esc(c["section"])}</a></td>'
        f'<td>{tp.esc(c["source"])}</td><td>{tp.esc(c["external"])}</td>'
        f'<td><span class="status-ok">{c["status"]}</span></td></tr>' for c in coverage)
    body = f"""
{tp.crumbs([("Home", "index.html"), ("About &amp; QA", None)])}
<article class="ref-page">
  <header><p class="eyebrow">About</p><h1>About this textbook and its quality audit</h1>
  <p class="lead">What this resource is, how it was built, what was verified, and what its limits are.</p></header>

<h2>Scope</h2>
<p>The textbook covers the five-module postgraduate syllabus in full: review of probability concepts,
random variables, multiple random variables, expectation and limit theorems, and stochastic processes.
It is written to be read sequentially or used as a reference.</p>

<h2>Build statistics</h2>
<div class="stat-grid">
  <div><span class="stat-n">{stats['topics']}</span><span class="stat-l">topics</span></div>
  <div><span class="stat-n">{stats['words']:,}</span><span class="stat-l">words of exposition</span></div>
  <div><span class="stat-n">{stats['examples']}</span><span class="stat-l">worked examples</span></div>
  <div><span class="stat-n">{stats['proofs']}</span><span class="stat-l">proofs in the topics</span></div>
  <div><span class="stat-n">{stats['exercises']}</span><span class="stat-l">practice exercises</span></div>
  <div><span class="stat-n">{stats['theorems']}</span><span class="stat-l">library theorems</span></div>
</div>

<h2>Syllabus coverage matrix</h2>
<p>Every topic in the official syllabus, the page that covers it, the textbook sections used, and the
supplementary source where one was needed. All rows are complete; the <a href="syllabus.html">syllabus
page</a> holds the same matrix in a printable form.</p>
<div class="table-wrap"><table class="coverage-table">
<thead><tr><th>Module</th><th>Syllabus topic</th><th>Where covered</th><th>Textbook source</th><th>External</th><th>Status</th></tr></thead>
<tbody>{rows}</tbody></table></div>

<h2>What was checked</h2>
<ul>
  <li><strong>Mathematical audit.</strong> Every theorem statement was checked against at least one of the
  four textbooks and, for the measure-theoretic results, against a standard graduate reference. Worked
  numerical answers were recomputed independently; see the verification script in the project source.</li>
  <li><strong>Rendering audit.</strong> All mathematics is rendered by KaTeX at build time. The build fails
  loudly if any expression fails to compile, so no raw LaTeX can reach a page.</li>
  <li><strong>Link and asset audit.</strong> Internal links, cross-references, anchors and asset paths are
  checked by <code>tools/audit.py</code>; the report is part of the source repository.</li>
  <li><strong>Interaction audit.</strong> Each simulator was exercised with fixed seeds and its output
  compared against the closed-form value it estimates.</li>
</ul>

<h2>Known limitations</h2>
<ul>
  <li>Measure-theoretic constructions (sigma-algebras, Radon&ndash;Nikodym derivatives, conditional
  expectation as an abstract projection) are developed to the depth the syllabus requires, with pointers to
  graduate references; they are not a substitute for a full measure-theory course.</li>
  <li>Proofs marked <em>sketch</em> are genuine outlines with the hard analytic steps cited, not completed
  arguments.</li>
  <li>Simulations use pseudorandom numbers and a fixed seed per run; results vary between runs, and the
  text says so wherever it matters.</li>
  <li>Progress and quiz scores are stored in the browser only. Nothing is uploaded, and nothing syncs
  across devices.</li>
  <li>The site is static: there is no server, no account, and no analytics.</li>
</ul>

<h2>Technology</h2>
<p>Static HTML generated by a Python build script from a small authoring dialect; KaTeX for
mathematics at build time; hand-written CSS and vanilla JavaScript (ES modules) for navigation, search,
quizzes, progress and the canvas-based laboratory. No framework, no runtime dependency on a CDN, no
build step needed to view the site. See the project README for the justification.</p>
</article>
"""
    return tp.page("About and quality audit", body, mods_for_nav, "about.html")


def build_syllabus(modules: list[dict], coverage: list[dict]) -> str:
    rows = "".join(
        f'<tr><td>{c["module"]}</td><td>{tp.esc(c["topic"])}</td>'
        f'<td><a href="{c["page"]}">{tp.esc(c["section"])}</a></td>'
        f'<td>{tp.esc(c["source"])}</td><td>{tp.esc(c["external"])}</td>'
        f'<td><span class="status-ok">{c["status"]}</span></td></tr>' for c in coverage)
    body = f"""
{tp.crumbs([("Home", "index.html"), ("Syllabus coverage", None)])}
<article class="ref-page">
  <header><p class="eyebrow">Reference</p><h1>Syllabus coverage matrix</h1>
  <p class="lead">The official syllabus is the controlling scope. Every listed topic is mapped to the
  section that teaches it, the textbook source used, and any supplementary source.</p></header>
  <div class="table-wrap"><table class="coverage-table">
  <thead><tr><th>Module</th><th>Syllabus topic</th><th>Where covered</th><th>Textbook source</th><th>External</th><th>Status</th></tr></thead>
  <tbody>{rows}</tbody></table></div>
  <h2>Coverage notes</h2>
  <p>Topics are addressed at the level of a separate section (not a passing mention), with definitions,
  at least one proved result and worked problems. Supplementary material beyond the syllabus (for example
  the ergodic theorem, renewal theory, martingales) is present only where it supports a syllabus topic and
  is labelled as supplementary.</p>
</article>
"""
    return tp.page("Syllabus coverage", body, mods_for_nav, "syllabus.html")


def build_search_page() -> str:
    body = """
<div class="crumbs"><a href="index.html">Home</a><span class="sep">/</span><span aria-current="page">Search</span></div>
<article class="ref-page search-page">
  <header><p class="eyebrow">Search</p><h1>Search the textbook</h1>
  <p class="lead">Searches topic text, section headings, theorems, formulas and glossary entries. Press
  <kbd>Ctrl</kbd>+<kbd>K</kbd> anywhere to search without leaving the page you are reading.</p></header>
  <div class="filterbar"><input type="search" id="pageSearch" class="filter-input filter-lg" placeholder="e.g. Chapman-Kolmogorov, memoryless, Berry-Esseen, Jacobian" aria-label="Search the textbook" autofocus></div>
  <p class="muted small" id="searchMeta"></p>
  <div id="searchResults" class="search-results"></div>
</article>
<script src="assets/js/search.js" defer></script>
"""
    return tp.page("Search", body, mods_for_nav, "search.html")


TYPE_LABEL = {"mcq": "Multiple choice", "tf": "True / false", "num": "Numerical",
              "concept": "Conceptual"}


def render_questions(qs: list[dict], prefix: str) -> str:
    """Static question markup: readable without JS, interactive once quiz.js runs."""
    out = []
    for i, q in enumerate(qs, 1):
        qid = f"{prefix}q{i}"
        t = q.get("type", "mcq")
        ans = q.get("answer", "")
        attrs = f'data-type="{t}" data-answer="{ans}"'
        if q.get("tol") is not None:
            attrs += f' data-tol="{q["tol"]}"'
        text = tokenize_math(q["q"])
        head = (f'<div class="q-head"><span class="q-num">Q{i}</span>'
                f'<span class="q-type">{TYPE_LABEL.get(t, t)}</span></div>')
        if t in ("mcq", "tf"):
            opts = []
            for j, o in enumerate(q["options"]):
                opts.append(f'<label class="q-opt" data-value="{j}">'
                            f'<input type="radio" name="{qid}" value="{j}">'
                            f'<span>{tokenize_math(o)}</span></label>')
            body = f'<div class="q-opts">{"".join(opts)}</div>'
        elif t == "num":
            unit = q.get("unit", "")
            body = (f'<div class="q-opts"><input class="q-num-input" type="text" inputmode="decimal" '
                    f'placeholder="your numerical answer" aria-label="Numerical answer">'
                    f'{f"<span class=\'muted small\'>{tp.esc(unit)}</span>" if unit else ""}</div>')
        else:
            body = ('<div class="q-opts"><textarea class="q-num-input" rows="4" style="width:100%;max-width:36rem" '
                    'placeholder="Write your answer in outline form\u2026" aria-label="Your answer"></textarea></div>')
        hint = q.get("hint", "")
        hint_html = (f'<p class="q-hint" hidden>{tokenize_math(hint)}</p>' if hint else "")
        expl = q.get("explanation", "")
        fb_label = "Model answer" if t == "concept" else "Why"
        out.append(f"""
<div class="q-item" {attrs} id="{qid}">
  {head}
  <div class="q-text">{text}</div>
  {body}
  <div class="q-actions">
    {f'<button class="btn btn-small q-hint-btn" type="button">Show hint</button>' if hint else ''}
    <button class="btn btn-small q-retry" type="button">Retry</button>
  </div>
  {hint_html}
  <div class="q-feedback"><p class="fb-verdict"></p>
    <p class="fb-expl"><strong>{fb_label}.</strong> {tokenize_math(expl)}</p></div>
</div>""")
    return "".join(out)


def build_quiz_page(mod: dict, quiz: list[dict]) -> str:
    qhtml = render_questions(quiz, f"m{mod['n']}")
    body = f"""
{tp.crumbs([("Home", "index.html"), (f"Module {mod['n']}", f"module-{mod['n']}.html"), (f"Quiz {mod['n']}", None)])}
<article class="quiz-page">
  <header><p class="eyebrow">Module {mod['n']} assessment</p><h1>Quiz &mdash; {tp.esc(mod['title'])}</h1>
  <p class="lead">{len(quiz)} questions: multiple choice, true/false, numerical and conceptual, each with an
  explanation. Ask for a hint before answering, retry a question after checking it, and your score is kept
  in this browser.</p></header>
  <div id="quizRoot" data-quiz="m{mod['n']}">
    <div class="quiz-bar"><span class="muted">Progress</span><span class="quiz-score">0 / {len(quiz)} correct</span></div>
    {qhtml}
    <div class="quiz-summary" hidden></div>
  </div>
  <p class="muted small">Questions are graded locally. Retaking the quiz replaces your stored score for
  this module.</p>
</article>
<script src="assets/js/quiz.js" defer></script>
"""
    return tp.page(f"Module {mod['n']} quiz", body, mods_for_nav, f"quiz-{mod['n']}.html")


def build_exam_page(questions: list[dict]) -> str:
    qhtml = render_questions(questions, "ex")
    body = f"""
{tp.crumbs([("Home", "index.html"), ("Practice examination", None)])}
<article class="quiz-page">
  <header><p class="eyebrow">Assessment</p><h1>Practice examination</h1>
  <p class="lead">A timed paper drawing on all five modules: {len(questions)} questions in 90 minutes.
  Answers and explanations appear when you submit or when time runs out. Nothing is graded externally;
  the score is stored in this browser.</p></header>
  <div id="examRoot" data-minutes="90">
    <div class="quiz-bar"><span>Time remaining <span class="exam-timer" id="examTimer">90:00</span></span>
      <span class="quiz-score">0 / {len(questions)} correct</span></div>
    {qhtml}
    <div class="quiz-summary" hidden></div>
  </div>
</article>
<script src="assets/js/quiz.js" defer></script>
"""
    return tp.page("Practice examination", body, mods_for_nav, "exam.html")


# --------------------------------------------------------------------------
# search index
# --------------------------------------------------------------------------

def build_search_index(modules: list[dict], theorems: list[dict], formulas: list[dict],
                       glossary: list[dict]) -> list[dict]:
    idx: list[dict] = []
    for m in modules:
        for t in m["topics"]:
            text = plain(t["_body"])
            # one entry per section
            cur_title, cur = t["title"], []
            chunks = []
            for line in t["_body"].split("\n"):
                if line.startswith("# "):
                    if cur:
                        chunks.append((cur_title, " ".join(cur)))
                    cur_title = line[2:].strip()
                    cur = []
                elif line.startswith("#"):
                    continue
                else:
                    cur.append(line)
            if cur:
                chunks.append((cur_title, " ".join(cur)))
            for title, body in chunks:
                body = plain(body)
                if len(body) < 40:
                    continue
                idx.append({"t": f"{t['num']} {title}", "u": f"{t['file']}#", "m": m["n"],
                            "k": "topic", "s": body[:400]})
    for th in theorems:
        idx.append({"t": th["name"], "u": f"theorems.html#{th['id']}", "m": th["module"], "k": "theorem",
                    "s": plain(th["statement"] + " " + th["intuition"])[:400]})
    for f in formulas:
        idx.append({"t": f["name"], "u": f"formula-sheet-{f['module']}.html#f-{f['id']}", "m": f["module"], "k": "formula",
                    "s": plain(f"{f['name']}. {f['symbols']}. {f['conditions']}. {f['interpretation']}")[:400]})
    for g in glossary:
        idx.append({"t": g["term"], "u": f"glossary.html#g-{re.sub(r'[^a-z0-9]+', '-', g['term'].lower()).strip('-')}",
                    "m": g["module"], "k": "glossary",
                    "s": plain(g["definition"] + " " + g["intuition"])[:400]})
    return idx


# --------------------------------------------------------------------------
# math rendering
# --------------------------------------------------------------------------

def render_math(store: mb.MathStore) -> dict[str, str]:
    payload = json.dumps({"items": store.items, "macros": KATEX_MACROS})
    res = subprocess.run(["node", str(ROOT / "build" / "render_math.js")],
                         input=payload, capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit("KaTeX renderer failed:\n" + res.stderr[:4000])
    data = json.loads(res.stdout)
    errs = data["errs"]
    if errs:
        print(f"!! {len(errs)} LaTeX expressions failed to compile:", file=sys.stderr)
        for e in errs[:40]:
            print(f"   [{e['id']}] {e['msg'][:160]}\n      tex: {e['tex'][:160]}", file=sys.stderr)
        raise SystemExit("Aborting: fix LaTeX errors above.")
    return data["out"]


def substitute(text: str, rendered: dict[str, str]) -> str:
    def rep(m):
        return rendered.get(m.group(1), "")
    return re.sub(r"\x00(m\d+)\x00", rep, text)


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="site")
    args = ap.parse_args()
    out = ROOT / args.out

    global mods_for_nav, STATS_TOTAL_TOPICS
    modules = load_modules()
    mods_for_nav = modules
    STATS_TOTAL_TOPICS = sum(len(m["topics"]) for m in modules)
    STATS["topics"] = STATS_TOTAL_TOPICS

    sources = read_json("sources.json")
    formulas = read_json("formulas.json")
    theorems = read_json("theorems.json")
    glossary = read_json("glossary.json")
    quizzes = read_json("quizzes.json")
    widgets = read_json("widgets.json")
    coverage = read_json("coverage.json")
    exam = read_json("exam.json")

    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    pages: dict[str, str] = {}

    # home
    pages["index.html"] = build_home(modules)

    # modules and topics
    for m in modules:
        pages[f"module-{m['n']}.html"] = build_module_page(m)
        for i, t in enumerate(m["topics"]):
            prev = m["topics"][i - 1] if i > 0 else None
            nxt = m["topics"][i + 1] if i + 1 < len(m["topics"]) else None
            pages[t["file"]] = build_topic_page(m, t, prev, nxt)
        pages[f"quiz-{m['n']}.html"] = build_quiz_page(m, quizzes[str(m["n"])])

    pages.update(build_formula_pages(formulas, modules))
    pages["formula-handbook.html"] = build_handbook(formulas)
    pages["theorems.html"] = build_theorems(theorems)
    pages["glossary.html"] = build_glossary(glossary)
    pages["lab.html"] = build_lab(widgets)
    pages["bibliography.html"] = build_bibliography(sources, modules)
    pages["syllabus.html"] = build_syllabus(modules, coverage)
    pages["search.html"] = build_search_page()
    pages["exam.html"] = build_exam_page(exam)
    STATS["theorems"] = len(theorems)
    pages["about.html"] = build_about(modules, STATS, coverage)

    # render all mathematics in one batch, then substitute everywhere
    rendered = render_math(MATH)
    pages = {k: substitute(v, rendered) for k, v in pages.items()}

    # word count (prose only, maths excluded)
    STATS["words"] = sum(len(plain(t["_body"]).split()) for m in modules for t in m["topics"])

    for name, html_text in pages.items():
        (out / name).write_text(html_text, encoding="utf-8")

    # search index
    idx = build_search_index(modules, theorems, formulas, glossary)
    (out / "assets" / "data").mkdir(parents=True, exist_ok=True)
    (out / "assets" / "data" / "search-index.json").write_text(
        json.dumps(idx, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    course = {"modules": [{"n": m["n"], "short": m["short"], "title": m["title"],
                           "topics": [{"file": t["file"], "title": t["title"], "num": t["num"]}
                                      for t in m["topics"]]} for m in modules]}
    (out / "assets" / "data" / "course.json").write_text(
        json.dumps(course, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    # assets
    shutil.copytree(ROOT / "src" / "assets", out / "assets", dirs_exist_ok=True)
    katex_dst = out / "assets" / "katex"
    katex_dst.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / "node_modules" / "katex" / "dist" / "katex.min.css", katex_dst / "katex.min.css")
    shutil.copytree(ROOT / "node_modules" / "katex" / "dist" / "fonts", katex_dst / "fonts",
                    dirs_exist_ok=True)

    # static extra pages
    for extra in ("404.html",):
        src = ROOT / "src" / extra
        if src.exists():
            shutil.copy(src, out / extra)

    print(json.dumps({"pages": len(pages), "math": len(MATH.items), "stats": STATS,
                      "search_entries": len(idx), "out": str(out)}, indent=1))


if __name__ == "__main__":
    mods_for_nav = []
    STATS_TOTAL_TOPICS = 0
    main()
