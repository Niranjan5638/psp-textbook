#!/usr/bin/env python3
"""Build the revision handbook as a single print-ready HTML file.

The handbook reuses the textbook's authoring dialect and KaTeX pipeline, and
pulls three of its sections straight from the structured data so that the
handbook can never drift from the site:

  * every definition, taken from the ::def blocks in content/m*/,
  * every theorem statement and hypothesis, from data/theorems.json,
  * every formula, from data/formulas.json,
  * every "common pitfall", from the ::warn blocks in content/m*/.

Written by hand for the handbook: module introductions, one-page cram sheets,
standard methods, worked exam problems, rapid-revision questions.

Usage: python3 build/build_review.py [--out review/build]
"""
from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))

import mdblocks as mb  # noqa: E402
import templating as tp  # noqa: E402
from build import KATEX_MACROS, rich, tokenize_math, plain  # noqa: E402

MATH = mb.MathStore()

MODULES = [
    (1, "Review of Probability Concepts", "Foundations: spaces, measures, counting, conditioning"),
    (2, "Random Variables", "Laws, moments, distribution functions, transformations, families"),
    (3, "Multiple Random Variables", "Joint laws, Jacobians, convolution, generating functions"),
    (4, "Expectation", "Conditional expectation, convergence, laws of large numbers, CLT"),
    (5, "Stochastic Processes", "Stationarity, Markov chains, Poisson processes"),
]


# ---------------------------------------------------------------- extraction

def read_front_matter(path: Path):
    return mb.parse_front_matter(path.read_text(encoding="utf-8"))


def collect_defs(m: int) -> list[dict]:
    """All ::def blocks in module m, in topic order."""
    out = []
    for f in sorted((ROOT / "content" / f"m{m}").glob("[0-9]*.md")):
        meta, body = read_front_matter(f)
        title = meta.get("title", f.stem)
        for kind, payload in mb.parse_blocks(body):
            if kind == "block" and payload.kind == "def":
                out.append({"topic": title, "title": payload.attrs.get("title", "Definition"),
                            "body": tokenize_math(payload.body.strip())})
    return out


def collect_warns(m: int) -> list[dict]:
    out = []
    for f in sorted((ROOT / "content" / f"m{m}").glob("[0-9]*.md")):
        meta, body = read_front_matter(f)
        title = meta.get("title", f.stem)
        for kind, payload in mb.parse_blocks(body):
            if kind == "block" and payload.kind == "warn":
                out.append({"topic": title, "title": payload.attrs.get("title", "Common pitfall"),
                            "body": tokenize_math(payload.body.strip())})
    return out


def load_json(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


# ------------------------------------------------------------------ rendering

def render_block_plain(blk: mb.Block) -> str:
    """Render a block body as compact review prose (no boxes, no numbering)."""
    return mb.render_prose(blk.body)


def definitions_section(defs: list[dict]) -> str:
    if not defs:
        return ""
    rows = []
    for d in defs:
        label = re.sub(r"^(Definition\s*[\d.]*\s*)", "", d["title"]).strip() or "Definition"
        rows.append(f'<div class="rv-def"><p class="rv-def-t">{html.escape(label)}'
                    f'<span class="rv-src">{html.escape(d["topic"])}</span></p>'
                    f'<div class="rv-def-b">{mb.render_prose(d["body"])}</div></div>')
    return ('<section class="rv-sec"><h2>Definitions to be able to state exactly</h2>'
            '<p class="rv-lead">These are the sentences an examiner asks for verbatim. Learn the '
            'hypotheses as part of the statement — a definition quoted without its condition is a '
            'lost mark.</p>' + "".join(rows) + "</section>")


def theorems_section(thms: list[dict]) -> str:
    if not thms:
        return ""
    rows = []
    for t in thms:
        tag = "supplementary" if t.get("supplementary") else "syllabus"
        rows.append(
            f'<div class="rv-thm" id="{t["id"]}">'
            f'<p class="rv-thm-h"><span class="rv-num">{t["id"].upper()}</span>'
            f'<strong>{html.escape(t["name"])}</strong><span class="rv-tag">{tag}</span></p>'
            f'<div class="rv-thm-s">{tokenize_math(t["statement"])}</div>'
            f'<p class="rv-thm-a"><b>Hypotheses.</b> {tokenize_math(t["assumptions"])}</p>'
            f'<p class="rv-thm-w"><b>Why it holds.</b> {tokenize_math(t["intuition"])}</p>'
            f'<p class="rv-thm-u"><b>Used for.</b> {tokenize_math(t["example"])}</p>'
            f"</div>")
    return ('<section class="rv-sec"><h2>Theorem statements and hypotheses</h2>'
            '<p class="rv-lead">Every result you may be asked to state, with the hypotheses that '
            'carry the marks and a one-line reason it is true. Proofs are in the textbook; here the '
            'aim is accurate recall under time pressure.</p>' + "".join(rows) + "</section>")


def formulas_section(forms: list[dict]) -> str:
    if not forms:
        return ""
    cats: dict[str, list] = {}
    for f in forms:
        cats.setdefault(f["category"], []).append(f)
    out = ['<section class="rv-sec"><h2>Formula sheet</h2>',
           '<p class="rv-lead">Every formula in this module with its symbols and the conditions '
           'under which it is valid. A formula used outside its conditions is worth nothing.</p>']
    for cat, items in cats.items():
        out.append(f'<h3 class="rv-fcat">{html.escape(cat)}</h3>')
        out.append('<table class="rv-ftab"><thead><tr><th>Formula</th><th>Symbols · conditions</th></tr></thead><tbody>')
        for f in items:
            out.append(
                f'<tr><td class="rv-fx">{tokenize_math("$$" + f["tex"] + "$$")}'
                f'<span class="rv-fname">{html.escape(f["name"])}</span></td>'
                f'<td>{rich(f["symbols"])}<br><span class="rv-cond">{rich(f["conditions"])}</span></td></tr>')
        out.append("</tbody></table>")
    out.append("</section>")
    return "".join(out)


def traps_section(warns: list[dict]) -> str:
    if not warns:
        return ""
    lis = []
    for w in warns:
        body = mb.render_prose(w["body"]).replace("<p>", "").replace("</p>", " ")
        lis.append(f'<li><b>{html.escape(w["topic"])}.</b> {body}</li>')
    return ('<section class="rv-sec rv-traps"><h2>Traps that cost marks</h2>'
            '<ul class="rv-trap-list">' + "".join(lis) + "</ul></section>")


# ---------------------------------------------------------------------- page

CSS = """
:root{
  --ink:#111; --muted:#555; --rule:#bbb; --accent:#2f3168; --soft:#f2f1ec;
  --serif: "Iowan Old Style", Palatino, Georgia, serif;
  --sans: "Helvetica Neue", Arial, sans-serif;
}
@page { size: A4; margin: 17mm 15mm 16mm 15mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: var(--serif); font-size: 9.6pt; line-height: 1.42; color: var(--ink); margin: 0; }
p { margin: 0 0 .42em; text-align: justify; hyphens: auto; }
h1,h2,h3,h4 { font-family: var(--sans); color: var(--ink); }
h1 { font-size: 15pt; margin: 0 0 .2em; }
h2 { font-size: 11.2pt; letter-spacing:.02em; text-transform:uppercase; margin: 1.5em 0 .45em;
     padding-bottom:.18em; border-bottom: 1.2pt solid var(--accent); break-after: avoid; }
h3 { font-size: 10pt; margin: 1.05em 0 .3em; color: var(--accent); break-after: avoid; }
h4 { font-size: 9.6pt; margin: .8em 0 .2em; break-after: avoid; }
a { color: var(--accent); text-decoration: none; }
strong { font-weight: 700; }
em { font-style: italic; }
code { font-family: "SF Mono", Menlo, monospace; font-size: .9em; }

/* cover */
.cover { height: 258mm; display: flex; flex-direction: column; justify-content: space-between; }
.cover-top { border-top: 3pt solid var(--accent); padding-top: 8mm; }
.cover-kicker { font-family: var(--sans); font-size: 9pt; letter-spacing: .22em; text-transform: uppercase; color: var(--accent); }
.cover h1 { font-size: 30pt; line-height: 1.06; margin: 6mm 0 4mm; letter-spacing: -.01em; }
.cover-sub { font-size: 12.5pt; color: #333; margin-bottom: 6mm; }
.cover-rule { height: 1.2pt; background: var(--rule); margin: 6mm 0; }
.cover-meta { font-family: var(--sans); font-size: 8.6pt; color: var(--muted); line-height: 1.7; }
.cover-meta b { color: var(--ink); }
.cover-box { border: 1pt solid var(--rule); background: var(--soft); padding: 5mm 6mm; font-family: var(--sans); font-size: 8.6pt; }
.cover-box h4 { margin: 0 0 2mm; font-size: 8.6pt; letter-spacing: .1em; text-transform: uppercase; color: var(--accent); }
.cover-box ol { margin: 0; padding-left: 4.5mm; }
.cover-box li { margin: .6mm 0; }

/* contents */
.toc { font-family: var(--sans); font-size: 9pt; }
.toc h2 { border: none; font-size: 12pt; margin-top: 0; }
.toc ol { list-style: none; padding: 0; margin: 0; }
.toc li { display: flex; align-items: baseline; gap: 2mm; padding: .55mm 0; }
.toc .t-num { width: 9mm; color: var(--accent); font-weight: 700; }
.toc .t-name { flex: 1; }
.toc .t-dots { flex: 0 0 auto; border-bottom: .6pt dotted var(--rule); min-width: 8mm; }
.toc .t-pg { width: 8mm; text-align: right; font-variant-numeric: tabular-nums; }
.toc .lvl2 { padding-left: 9mm; font-size: 8.4pt; color: #333; }
.toc .mod { margin-top: 2.4mm; font-weight: 700; }

/* module opener */
.mod-open { break-before: page; }
.mod-band { background: var(--accent); color: #fff; padding: 4.5mm 6mm; margin: 0 0 4mm; }
.mod-band .k { font-family: var(--sans); font-size: 8pt; letter-spacing: .2em; text-transform: uppercase; opacity: .85; }
.mod-band h1 { color: #fff; font-size: 17pt; margin: 1mm 0 0; }
.mod-band p { color: #e6e6f2; font-size: 9pt; margin: 1.5mm 0 0; text-align: left; }

/* sections */
.rv-sec { break-inside: auto; }
.rv-lead { font-size: 8.8pt; color: var(--muted); font-style: italic; margin-bottom: .7em; }
.rv-def { border-left: 2.2pt solid var(--accent); padding: 0 0 0 3.2mm; margin: 0 0 .55em; break-inside: avoid; }
.rv-def-t { font-family: var(--sans); font-size: 8.4pt; font-weight: 700; letter-spacing: .04em;
            text-transform: uppercase; color: var(--accent); margin: 0 0 .12em; }
.rv-src { font-weight: 400; letter-spacing: 0; text-transform: none; color: var(--muted); font-size: 7.8pt; margin-left: 2mm; }
.rv-def-b p:last-child { margin-bottom: 0; }
.rv-def-b .katex-display { margin: .25em 0; }

.rv-thm { border-top: .6pt solid var(--rule); padding-top: .45em; margin-bottom: .55em; break-inside: avoid; }
.rv-thm-h { font-family: var(--sans); font-size: 8.9pt; margin: 0 0 .18em; }
.rv-num { color: var(--muted); font-size: 7.6pt; margin-right: 1.6mm; letter-spacing: .06em; }
.rv-tag { font-size: 6.8pt; text-transform: uppercase; letter-spacing: .08em; color: var(--muted);
          border: .5pt solid var(--rule); padding: 0 1.2mm; margin-left: 2mm; border-radius: 2pt; }
.rv-thm-s { font-size: 9.3pt; margin-bottom: .2em; }
.rv-thm-a, .rv-thm-w, .rv-thm-u { font-family: var(--sans); font-size: 8.1pt; color: #333; margin: 0 0 .12em; }
.rv-thm-u { color: var(--muted); }
.rv-thm-a b, .rv-thm-w b, .rv-thm-u b { color: var(--ink); }

/* formula tables */
.rv-fcat { font-size: 8.4pt; text-transform: uppercase; letter-spacing: .1em; margin-top: 1em; }
table { width: 100%; border-collapse: collapse; }
.rv-ftab { font-family: var(--sans); font-size: 8pt; margin-bottom: .8em; }
.rv-ftab th { text-align: left; font-size: 7.2pt; letter-spacing: .09em; text-transform: uppercase;
              color: var(--muted); border-bottom: .8pt solid var(--rule); padding: .3em .5em; }
.rv-ftab td { border-bottom: .5pt solid #ddd; padding: .35em .5em; vertical-align: top; }
.rv-fx { width: 46%; }
.rv-fx .katex-display { margin: .15em 0; text-align: left; }
.rv-fname { display: block; font-size: 7.4pt; color: var(--muted); }
.rv-cond { color: var(--muted); font-size: 7.6pt; }

/* cram sheet */
.cram { break-before: page; break-after: page; }
.cram h2 { margin-top: 0; }
.cram-grid { column-count: 2; column-gap: 7mm; column-rule: .5pt solid var(--rule); }
.cram-grid h4 { margin-top: .7em; }
.cram-grid h4:first-child { margin-top: 0; }
.cram ul { margin: 0 0 .5em; padding-left: 4mm; }
.cram li { font-size: 8.5pt; margin: .12em 0; break-inside: avoid; }
.cram .cx { font-size: 8.6pt; margin: .15em 0 .3em; }
.cram .katex-display { margin: .15em 0; }

/* methods */
.rv-method { break-inside: avoid; margin-bottom: .6em; border-left: 2.2pt solid #999; padding-left: 3mm; }
.rv-method h3 { margin: .1em 0 .2em; color: var(--ink); font-size: 9.2pt; }
.rv-method ol { margin: .15em 0 .2em; padding-left: 4.5mm; font-size: 8.9pt; }
.rv-method li { margin: .1em 0; }
.rv-method p { font-size: 8.6pt; margin: .15em 0; }

/* worked problems */
.rv-prob { break-inside: avoid; margin-bottom: .75em; }
.rv-prob-h { font-family: var(--sans); font-size: 8.8pt; font-weight: 700; margin: 0 0 .15em; }
.rv-prob-h span { color: var(--muted); font-weight: 400; margin-left: 2mm; font-size: 7.8pt; }
.rv-prob-q { font-size: 9.2pt; margin-bottom: .2em; }
.rv-sol { font-size: 8.9pt; border-left: 2.2pt solid #ccc; padding-left: 3mm; }
.rv-sol .katex-display { margin: .25em 0; }
.rv-sol p:last-child { margin-bottom: 0; }

/* traps and Q&A */
.rv-trap-list { margin: 0; padding-left: 4.5mm; }
.rv-trap-list li { font-size: 8.7pt; margin: 0 0 .3em; break-inside: avoid; }
.qa { break-inside: avoid; margin-bottom: .35em; font-size: 8.8pt; }
.qa b { color: var(--accent); }

/* back matter */
.back { break-before: page; }
.idx { column-count: 2; column-gap: 7mm; font-family: var(--sans); font-size: 8pt; }
.idx p { margin: 0 0 .18em; text-align: left; }
.idx .pg { color: var(--muted); }
.katex { font-size: 1.02em; }
.katex-display { font-size: .98em; }
"""


def page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="katex/katex.min.css">
<style>{CSS}</style>
</head><body>
{body}
</body></html>
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="review/build")
    ap.add_argument("--toc", default="")  # optional JSON of {heading: page}
    args = ap.parse_args()
    out = ROOT / args.out
    if out.exists():
        shutil.rmtree(out)
    (out / "katex").mkdir(parents=True)

    toc_pages = {}
    if args.toc and Path(args.toc).exists():
        toc_pages = json.loads(Path(args.toc).read_text())

    theorems = load_json("theorems.json")
    formulas = load_json("formulas.json")

    # ---- front matter -------------------------------------------------
    fm_meta, fm_body = read_front_matter(ROOT / "review" / "00-front.md")
    front_html = mb.render_sections(mb.build_sections(mb.parse_blocks(tokenize_math(fm_body)), "front"))

    cover = f"""
<section class="cover">
  <div class="cover-top">
    <p class="cover-kicker">Semester examination · revision handbook</p>
    <h1>Probability and<br>Stochastic Processes</h1>
    <p class="cover-sub">Everything examinable, compressed: every definition, every theorem statement,
    every formula, the standard methods, worked problems and the traps that cost marks.</p>
    <div class="cover-rule"></div>
    <p class="cover-meta">
      <b>Scope</b> &nbsp;Five modules · 45 syllabus topics<br>
      <b>Contains</b> &nbsp;73 definitions · {len(theorems)} theorem statements · {len(formulas)} formulas ·
      5 one-page cram sheets · 25 worked exam problems · 50 rapid-fire questions<br>
      <b>Companion</b> &nbsp;The full textbook: proofs, derivations, 145 worked examples, 134 exercises,
      21 interactive simulators
    </p>
  </div>
  <div class="cover-box">
    <h4>How to use this in the last two weeks</h4>
    <ol>
      <li><b>Day 1–2, per module:</b> read the cram sheet, then the definitions. Say each definition out loud without looking.</li>
      <li><b>Day 3–4:</b> theorems — statement <em>and</em> hypotheses. Cover the "why it holds" column and reconstruct it.</li>
      <li><b>Day 5:</b> formulas — write the sheet from memory, then check. Conditions matter more than the formula.</li>
      <li><b>Day 6:</b> the standard methods. These are the recipes that turn a question into marks.</li>
      <li><b>Day 7:</b> worked problems under time, then the rapid-fire questions with the answers covered.</li>
      <li><b>Exam morning:</b> the five cram sheets only, plus the "traps" lists.</li>
    </ol>
  </div>
</section>
"""

    # ---- contents -----------------------------------------------------
    toc_rows = []
    for n, title, sub in MODULES:
        toc_rows.append((f"{n}", f"Module {n} · {title}", f"m{n}"))
        toc_rows.append(("", "At a glance (cram sheet)", f"m{n}-cram", "lvl2"))
        toc_rows.append(("", "Definitions", f"m{n}-defs", "lvl2"))
        toc_rows.append(("", "Theorems and hypotheses", f"m{n}-thms", "lvl2"))
        toc_rows.append(("", "Formula sheet", f"m{n}-forms", "lvl2"))
        toc_rows.append(("", "Standard methods", f"m{n}-methods", "lvl2"))
        toc_rows.append(("", "Worked exam problems", f"m{n}-probs", "lvl2"))
        toc_rows.append(("", "Traps", f"m{n}-traps", "lvl2"))
        toc_rows.append(("", "Rapid revision", f"m{n}-qa", "lvl2"))
    toc_rows.append(("", "Formula finder", "idx-formulas", "mod"))
    toc_rows.append(("", "Theorem finder", "idx-theorems", "mod"))
    toc_rows.append(("", "Exam strategy", "idx-strategy", "mod"))

    def toc_entry(num, name, anchor, cls=""):
        pg = toc_pages.get(anchor, "00")
        return (f'<li class="{cls}"><span class="t-num">{num}</span>'
                f'<span class="t-name">{html.escape(name)}</span>'
                f'<span class="t-dots"></span><span class="t-pg">{pg}</span></li>')

    toc = ('<section class="toc back"><h2>Contents</h2><ol>'
           + "".join(toc_entry(*r) for r in toc_rows) + "</ol></section>")

    # ---- modules ------------------------------------------------------
    parts = [cover, '<section class="back">' + front_html + "</section>", toc]
    for n, title, sub in MODULES:
        meta, body = read_front_matter(ROOT / "review" / f"m{n}.md")
        sections_html = mb.render_sections(
            mb.build_sections(mb.parse_blocks(tokenize_math(body)), f"m{n}"))
        defs = definitions_section(collect_defs(n)).replace('<section class="rv-sec">',
                                                            f'<section class="rv-sec" id="m{n}-defs">', 1)
        thms = theorems_section([t for t in theorems if t["module"] == n]).replace(
            '<section class="rv-sec">', f'<section class="rv-sec" id="m{n}-thms">', 1)
        forms = formulas_section([f for f in formulas if f["module"] == n]).replace(
            '<section class="rv-sec">', f'<section class="rv-sec" id="m{n}-forms">', 1)
        traps = traps_section(collect_warns(n)).replace(
            '<section class="rv-sec rv-traps">', f'<section class="rv-sec rv-traps" id="m{n}-traps">', 1)
        parts.append(
            f'<section class="mod-open" id="m{n}">'
            f'<div class="mod-band"><p class="k">Module {n}</p><h1>{html.escape(title)}</h1>'
            f"<p>{html.escape(sub)}</p></div>"
            f"{sections_html}{defs}{thms}{forms}{traps}</section>")

    # ---- back matter --------------------------------------------------
    frows = "".join(
        f'<p><b>{html.escape(f["name"])}</b> <span class="pg">M{f["module"]}</span></p>'
        for f in sorted(formulas, key=lambda x: x["name"].lower()))
    trows = "".join(
        f'<p><b>{html.escape(t["name"])}</b> <span class="pg">M{t["module"]}</span></p>'
        for t in sorted(theorems, key=lambda x: x["name"].lower()))
    back = f"""
<section class="back" id="idx-formulas"><h2>Formula finder</h2>
<p class="rv-lead">All {len(formulas)} formulas, alphabetical, with the module whose sheet holds them.</p>
<div class="idx">{frows}</div></section>
<section class="back" id="idx-theorems"><h2>Theorem finder</h2>
<p class="rv-lead">All {len(theorems)} results, alphabetical, with the module that states them.</p>
<div class="idx">{trows}</div></section>
<section class="back" id="idx-strategy"><h2>Exam strategy</h2>
<div class="rv-sol" style="border-left:3pt solid #2f3168">
<h3>Reading the paper</h3>
<ol style="font-size:9pt">
<li><b>Two minutes, no writing.</b> Mark every question <em>D</em> (definition), <em>S</em> (state a theorem),
<em>C</em> (compute), <em>P</em> (prove) or <em>M</em> (model a situation).</li>
<li><b>Order by marks per minute, not by question number.</b> A definition worth 4 marks in three
lines beats a 12-mark proof you cannot finish.</li>
<li><b>Write the statement before the working.</b> In proof and "state and prove" questions the
statement carries marks independently of the argument.</li>
</ol>
<h3>Where marks are actually lost</h3>
<ol style="font-size:9pt">
<li><b>Hypotheses omitted.</b> "By the central limit theorem…" earns nothing unless you say i.i.d.,
finite mean and finite positive variance.</li>
<li><b>Conditions of a formula dropped.</b> Using the binomial pmf for sampling without replacement,
or $\Var(X+Y)=\Var X+\Var Y$ for dependent variables.</li>
<li><b>Mixing $\\le$ and $<$,</b> especially with atoms: $\\Prob(X=a)=F(a)-F(a^{-})$, not $1-F(a)$.</li>
<li><b>Convergence modes named loosely.</b> "Converges" is not an answer; say in probability, almost
surely, in distribution or in $L^{p}$.</li>
<li><b>Arithmetic at the end.</b> Keep one extra digit, then round once; check the answer is inside
the obvious bounds (a probability in $[0,1]$, a variance non-negative, a rate positive).</li>
</ol>
<h3>Answer templates</h3>
<p><b>State and prove.</b> Statement (with hypotheses) → why the hypotheses are needed → proof in
labelled steps → what the result buys. Four lines of "why the hypotheses are needed" is usually
where the top band lives.</p>
<p><b>Compute.</b> Model and notation → the distribution or theorem used → substitution → number →
one sentence of interpretation.</p>
<p><b>Model a situation.</b> State the state space, the index set, the assumptions that make the model
valid, then the quantity asked for, then the computation.</p>
</div></section>
"""
    parts.append(back)

    doc = page("Probability and Stochastic Processes — Revision Handbook", "".join(parts))

    rendered = render_math(MATH)
    doc = re.sub(r"\x00(m\d+)\x00", lambda m: rendered.get(m.group(1), ""), doc)
    (out / "handbook.html").write_text(doc, encoding="utf-8")

    kd = ROOT / "node_modules" / "katex" / "dist"
    shutil.copy(kd / "katex.min.css", out / "katex" / "katex.min.css")
    shutil.copytree(kd / "fonts", out / "katex" / "fonts", dirs_exist_ok=True)

    print(json.dumps({"html": str(out / "handbook.html"), "math": len(MATH.items),
                      "bytes": (out / "handbook.html").stat().st_size}))


def render_math(store: mb.MathStore) -> dict[str, str]:
    payload = json.dumps({"items": store.items, "macros": KATEX_MACROS})
    res = subprocess.run(["node", str(ROOT / "build" / "render_math.js")],
                         input=payload, capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit("KaTeX renderer failed:\n" + res.stderr[:3000])
    data = json.loads(res.stdout)
    if data["errs"]:
        for e in data["errs"][:20]:
            print(f"[{e['id']}] {e['msg'][:150]}\n  tex: {e['tex'][:150]}", file=sys.stderr)
        raise SystemExit(f"{len(data['errs'])} LaTeX expressions failed")
    return data["out"]


if __name__ == "__main__":
    main()
