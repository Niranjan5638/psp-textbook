#!/usr/bin/env python3
"""Build the revision handbook as one print-ready HTML file.

The handbook reuses the textbook's authoring dialect and KaTeX pipeline, and
pulls four of its sections straight from the same sources so it cannot drift
from the site: definitions (::def blocks), theorems (data/theorems.json),
formulas (data/formulas.json) and traps (::warn blocks).

Written by hand for the handbook: module introductions, one-page cram sheets,
standard methods, worked exam problems, rapid-revision questions.

Usage: python3 build/make_handbook.py [--out review/build] [--toc toc.json]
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
import build as _build  # noqa: E402
from build import KATEX_MACROS, rich, tokenize_math  # noqa: E402

# use the same store as build.py, because tokenize_math() writes into it
MATH = _build.MATH

MODULES = [
    (1, "Review of Probability Concepts", "Spaces, measures, counting, conditioning"),
    (2, "Random Variables", "Laws, moments, distribution functions, transformations, families"),
    (3, "Multiple Random Variables", "Joint laws, Jacobians, convolution, generating functions"),
    (4, "Expectation", "Conditional expectation, convergence, laws of large numbers, CLT"),
    (5, "Stochastic Processes", "Stationarity, Markov chains, Poisson processes"),
]


def read_front_matter(path: Path):
    return mb.parse_front_matter(path.read_text(encoding="utf-8"))


def _blocks(m: int, kind: str) -> list[dict]:
    out = []
    for f in sorted((ROOT / "content" / f"m{m}").glob("[0-9]*.md")):
        meta, body = read_front_matter(f)
        title = meta.get("title", f.stem)
        for k, payload in mb.parse_blocks(body):
            if k == "block" and payload.kind == kind:
                out.append({"topic": title, "title": payload.attrs.get("title", kind),
                            "body": tokenize_math(payload.body.strip())})
    return out


def load_json(name: str):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def definitions_section(defs, anchor):
    if not defs:
        return ""
    rows = []
    for d in defs:
        label = re.sub(r"^Definition\s*[\d.]*\s*", "", d["title"]).strip(" ()") or "Definition"
        rows.append('<div class="rv-def"><p class="rv-def-t">' + rich(label) +
                    '<span class="rv-src">' + rich(d["topic"]) + "</span></p>" +
                    '<div class="rv-def-b">' + mb.render_prose(d["body"]) + "</div></div>")
    return ('<section class="rv-sec" id="' + anchor + '">'
            "<h2>Definitions to be able to state exactly</h2>"
            '<p class="rv-lead">The sentences an examiner asks for verbatim. Learn the hypotheses as '
            "part of the statement: a definition quoted without its condition is a lost mark.</p>"
            + "".join(rows) + "</section>")


def theorems_section(thms, anchor):
    if not thms:
        return ""
    rows = []
    for t in thms:
        tag = "supplementary" if t.get("supplementary") else "syllabus"
        rows.append(
            '<div class="rv-thm" id="' + t["id"] + '">'
            '<p class="rv-thm-h"><span class="rv-num">' + t["id"].upper() + "</span><strong>" +
            rich(t["name"]) + '</strong><span class="rv-tag">' + tag + "</span></p>"
            '<div class="rv-thm-s">' + tokenize_math(t["statement"]) + "</div>"
            '<p class="rv-thm-a"><b>Hypotheses.</b> ' + tokenize_math(t["assumptions"]) + "</p>"
            '<p class="rv-thm-w"><b>Why it holds.</b> ' + tokenize_math(t["intuition"]) + "</p>"
            '<p class="rv-thm-u"><b>Used for.</b> ' + tokenize_math(t["example"]) + "</p></div>")
    return ('<section class="rv-sec" id="' + anchor + '">'
            "<h2>Theorem statements and hypotheses</h2>"
            '<p class="rv-lead">Every result you may be asked to state, with the hypotheses that carry '
            "the marks and a one-line reason it is true. Proofs are in the textbook; the aim here is "
            "accurate recall under time pressure.</p>" + "".join(rows) + "</section>")


def _sym(text: str) -> str:
    """Wrap a bare LaTeX symbol list (no $ delimiters) so it renders as maths."""
    text = str(text)
    if "\\" in text and "$" not in text:
        return rich("$" + text + "$")
    return rich(text)


def formulas_section(forms, anchor):
    if not forms:
        return ""
    cats = {}
    for f in forms:
        cats.setdefault(f["category"], []).append(f)
    out = ['<section class="rv-sec" id="' + anchor + '"><h2>Formula sheet</h2>',
           '<p class="rv-lead">Every formula in this module with its symbols and the conditions under '
           "which it is valid. A formula used outside its conditions is worth nothing.</p>"]
    for cat, items in cats.items():
        out.append('<h3 class="rv-fcat">' + html.escape(cat) + "</h3>")
        out.append('<table class="rv-ftab"><thead><tr><th>Formula</th><th>Symbols and conditions</th>'
                   "</tr></thead><tbody>")
        for f in items:
            out.append('<tr><td class="rv-fx">' + tokenize_math("$$" + f["tex"] + "$$") +
                       '<span class="rv-fname">' + html.escape(f["name"]) + "</span></td><td>" +
                       _sym(f["symbols"]) + '<br><span class="rv-cond">' + rich(f["conditions"]) +
                       "</span></td></tr>")
        out.append("</tbody></table>")
    out.append("</section>")
    return "".join(out)


def traps_section(warns, anchor):
    if not warns:
        return ""
    lis = []
    for w in warns:
        body = mb.render_prose(w["body"]).replace("<p>", "").replace("</p>", " ")
        lis.append('<li><b>' + html.escape(w["topic"]) + ".</b> " + body + "</li>")
    return ('<section class="rv-sec rv-traps" id="' + anchor + '"><h2>Traps that cost marks</h2>'
            '<ul class="rv-trap-list">' + "".join(lis) + "</ul></section>")


CSS = r"""
:root{ --ink:#111; --muted:#555; --rule:#bbb; --accent:#2f3168; --soft:#f2f1ec;
       --serif:"Iowan Old Style", Palatino, Georgia, serif; --sans:"Helvetica Neue", Arial, sans-serif; }
@page { size: A4; margin: 17mm 15mm 16mm 15mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: var(--serif); font-size: 10.4pt; line-height: 1.52; color: var(--ink); margin: 0; }
p { margin: 0 0 .42em; text-align: justify; hyphens: auto; }
h1,h2,h3,h4 { font-family: var(--sans); color: var(--ink); }
h1 { font-size: 15pt; margin: 0 0 .2em; }
h2 { font-size: 11.6pt; letter-spacing:.02em; text-transform:uppercase; margin:1.7em 0 .5em;
     padding-bottom:.18em; border-bottom:1.2pt solid var(--accent); break-after: avoid; }
h3 { font-size: 10pt; margin: 1.05em 0 .3em; color: var(--accent); break-after: avoid; }
h4 { font-size: 9.6pt; margin: .8em 0 .2em; break-after: avoid; }
a { color: var(--accent); text-decoration: none; }
code { font-family:"SF Mono",Menlo,monospace; font-size:.9em; }
.cover { height: 256mm; display:flex; flex-direction:column; justify-content:space-between; }
.cover-top { border-top: 3pt solid var(--accent); padding-top: 8mm; }
.cover-kicker { font-family: var(--sans); font-size:9pt; letter-spacing:.22em; text-transform:uppercase; color:var(--accent); }
.cover h1 { font-size: 30pt; line-height:1.06; margin:6mm 0 4mm; letter-spacing:-.01em; }
.cover-sub { font-size: 12.5pt; color:#333; margin-bottom:6mm; text-align:left; }
.cover-rule { height:1.2pt; background:var(--rule); margin:6mm 0; }
.cover-meta { font-family: var(--sans); font-size:8.6pt; color:var(--muted); line-height:1.75; text-align:left; }
.cover-meta b { color: var(--ink); }
.cover-box { border:1pt solid var(--rule); background:var(--soft); padding:5mm 6mm; font-family:var(--sans); font-size:8.6pt; }
.cover-box h4 { margin:0 0 2mm; font-size:8.6pt; letter-spacing:.1em; text-transform:uppercase; color:var(--accent); }
.cover-box ol { margin:0; padding-left:4.5mm; }
.cover-box li { margin:.6mm 0; }
.toc { font-family: var(--sans); font-size:9pt; }
.toc h2 { border:none; font-size:12pt; margin-top:0; }
.toc ol { list-style:none; padding:0; margin:0; }
.toc li { display:flex; align-items:baseline; gap:2mm; padding:.5mm 0; }
.toc .t-num { width:9mm; color:var(--accent); font-weight:700; }
.toc .t-name { flex:1; }
.toc .t-dots { flex:0 0 auto; border-bottom:.6pt dotted var(--rule); min-width:8mm; }
.toc .t-pg { width:8mm; text-align:right; font-variant-numeric: tabular-nums; }
.toc .lvl2 { padding-left:9mm; font-size:8.4pt; color:#333; }
.toc .mod { margin-top:2.4mm; font-weight:700; }
.mod-open { break-before: page; }
.mod-band { background:var(--accent); color:#fff; padding:4.5mm 6mm; margin:0 0 4mm; }
.mod-band .k { font-family:var(--sans); font-size:8pt; letter-spacing:.2em; text-transform:uppercase; opacity:.85; }
.mod-band h1 { color:#fff; font-size:17pt; margin:1mm 0 0; }
.mod-band p { color:#e6e6f2; font-size:9pt; margin:1.5mm 0 0; text-align:left; }
.rv-lead { font-size:8.8pt; color:var(--muted); font-style:italic; margin-bottom:.7em; }
.rv-def { border-left:2.2pt solid var(--accent); padding-left:3.2mm; margin:0 0 .55em; break-inside:avoid; }
.rv-def-t { font-family:var(--sans); font-size:8.4pt; font-weight:700; letter-spacing:.04em;
            text-transform:uppercase; color:var(--accent); margin:0 0 .12em; }
.rv-src { font-weight:400; letter-spacing:0; text-transform:none; color:var(--muted); font-size:7.8pt; margin-left:2mm; }
.rv-def-b p:last-child { margin-bottom:0; }
.rv-def-b .katex-display { margin:.25em 0; }
.rv-thm { border-top:.6pt solid var(--rule); padding-top:.45em; margin-bottom:.55em; break-inside:avoid; }
.rv-thm-h { font-family:var(--sans); font-size:8.9pt; margin:0 0 .18em; }
.rv-num { color:var(--muted); font-size:7.6pt; margin-right:1.6mm; letter-spacing:.06em; }
.rv-tag { font-size:6.8pt; text-transform:uppercase; letter-spacing:.08em; color:var(--muted);
          border:.5pt solid var(--rule); padding:0 1.2mm; margin-left:2mm; border-radius:2pt; }
.rv-thm-s { font-size:9.3pt; margin-bottom:.2em; }
.rv-thm-a,.rv-thm-w,.rv-thm-u { font-family:var(--sans); font-size:8.1pt; color:#333; margin:0 0 .12em; }
.rv-thm-u { color:var(--muted); }
.rv-thm-a b,.rv-thm-w b,.rv-thm-u b { color:var(--ink); }
.rv-fcat { font-size:8.4pt; text-transform:uppercase; letter-spacing:.1em; margin-top:1em; }
table { width:100%; border-collapse:collapse; }
.rv-ftab { font-family:var(--sans); font-size:8pt; margin-bottom:.8em; }
.rv-ftab th { text-align:left; font-size:7.2pt; letter-spacing:.09em; text-transform:uppercase;
              color:var(--muted); border-bottom:.8pt solid var(--rule); padding:.3em .5em; }
.rv-ftab td { border-bottom:.5pt solid #ddd; padding:.35em .5em; vertical-align:top; }
.rv-fx { width:46%; }
.rv-fx .katex-display { margin:.15em 0; text-align:left; }
.rv-fname { display:block; font-size:7.4pt; color:var(--muted); }
.rv-cond { color:var(--muted); font-size:7.6pt; }
.cram { break-after:page; }
.cram h2 { margin-top:0; }
.cram-grid { column-count:2; column-gap:7mm; column-rule:.5pt solid var(--rule); }
.cram-grid h4 { margin-top:1.05em; font-size:10.6pt; margin-bottom:.35em; }
.cram-grid h4:first-child { margin-top:0; }
.cram ul { margin:0 0 .7em; padding-left:4mm; }
.cram li { font-size:10.1pt; line-height:1.45; margin:.22em 0; break-inside:avoid; }
.cram .cx { font-size:10.2pt; margin:.15em 0 .3em; }
.cram .katex-display { margin:.15em 0; }
.rv-method { break-inside:avoid; margin-bottom:.6em; border-left:2.2pt solid #999; padding-left:3mm; }
.rv-method h3 { margin:.1em 0 .2em; color:var(--ink); font-size:9.2pt; }
.rv-method ol { margin:.15em 0 .2em; padding-left:4.5mm; font-size:8.9pt; }
.rv-method li { margin:.1em 0; }
.rv-method p { font-size:8.6pt; margin:.15em 0; }
.rv-prob { break-inside:avoid; margin-bottom:.75em; }
.rv-prob-h { font-family:var(--sans); font-size:8.8pt; font-weight:700; margin:0 0 .15em; }
.rv-prob-h span { color:var(--muted); font-weight:400; margin-left:2mm; font-size:7.8pt; }
.rv-prob-q { font-size:9.2pt; margin-bottom:.2em; }
.rv-sol { font-size:8.9pt; border-left:2.2pt solid #ccc; padding-left:3mm; }
.rv-sol .katex-display { margin:.25em 0; }
.rv-sol p:last-child { margin-bottom:0; }
.rv-trap-list { margin:0; padding-left:4.5mm; }
.rv-trap-list li { font-size:8.7pt; margin:0 0 .3em; break-inside:avoid; }
.qa { break-inside:avoid; margin-bottom:.35em; font-size:8.8pt; }
.qa b { color:var(--accent); }
.back { break-before:page; }
.pb { break-before: page; }
.idx { column-count:2; column-gap:7mm; font-family:var(--sans); font-size:8pt; }
.idx p { margin:0 0 .18em; text-align:left; }
.idx .pg { color:var(--muted); }
.katex { font-size:1.02em; }
.katex-display { font-size:.98em; }
"""


# --------------------------------------------------------------- handbook blocks

def _render_cram(blk):
    return ('<section class="cram"><div class="cram-grid">'
            + mb.render_prose(blk.body) + "</div></section>")


def _render_method(blk):
    title = blk.attrs.get("title", "Method")
    return ('<div class="rv-method"><h3>' + html.escape(title) + "</h3>"
            + mb.render_prose(blk.body) + "</div>")


def _render_problem(blk):
    parts = re.split(r"^@@sol\s*$", blk.body, flags=re.M)
    q = mb.render_prose(parts[0])
    sol = mb.render_prose(parts[1]) if len(parts) > 1 else ""
    level = blk.attrs.get("level", "")
    return ('<div class="rv-prob"><p class="rv-prob-h">' + html.escape(blk.attrs.get("title", "Problem"))
            + '<span>' + html.escape(level) + "</span></p>"
            + '<div class="rv-prob-q">' + q + "</div>"
            + '<div class="rv-sol">' + sol + "</div></div>")


def _render_qa(blk):
    items, q, a = [], None, []
    for line in blk.body.split("\n"):
        t = line.strip()
        if t.startswith("Q:"):
            if q is not None:
                items.append((q, " ".join(a).strip()))
            q, a = t[2:].strip(), []
        elif t.startswith("A:"):
            a = [t[2:].strip()]
        elif t and q is not None and a:
            a.append(t)
    if q is not None:
        items.append((q, " ".join(a).strip()))
    return "".join('<div class="qa"><b>Q.</b> ' + mb.inline(x) + '<br><b>A.</b> ' + mb.inline(y) + "</div>"
                   for x, y in items)


def render_block2(blk):
    kind = blk.kind
    if kind == "cram":
        return _render_cram(blk)
    if kind == "method":
        return _render_method(blk)
    if kind == "problem":
        return _render_problem(blk)
    if kind == "qa":
        return _render_qa(blk)
    return mb.render_block(blk, "")


ANCHOR_BY_KIND = {"cram": "cram", "method": "methods", "problem": "probs", "qa": "qa"}


def render_sections2(sections):
    out, seen = [], set()
    for sec in sections:
        anchor = sec.anchor
        first = sec.blocks[0] if sec.blocks else None
        if first and first[0] == "block":
            suffix = ("proofs" if "proof" in sec.title.lower()
                      else ANCHOR_BY_KIND.get(first[1].kind))
            prefix = anchor.split("-")[0]
            if suffix and prefix.startswith("m"):
                anchor = prefix + "-" + suffix
        if anchor in seen:
            k = 2
            while "%s-%d" % (anchor, k) in seen:
                k += 1
            anchor = "%s-%d" % (anchor, k)
        seen.add(anchor)
        cls = "pb" if (anchor.endswith("-forms") or anchor.endswith("-probs")
                       or anchor.endswith("-methods") or anchor.endswith("-qa")) else ""
        head = ""
        if not (first and first[0] == "block" and first[1].kind == "cram"):
            head = "<h2>" + mb.inline(sec.title) + '<a class="anchor" href="#' + anchor + '"></a></h2>'
        out.append('<section id="' + anchor + '"' + (' class="' + cls + '"' if cls else "") + '>' + head)
        for kind, payload in sec.blocks:
            if kind == "h3":
                out.append("<h3>" + mb.inline(payload) + "</h3>")
            elif kind == "prose":
                out.append(mb.render_prose(payload))
            else:
                out.append(render_block2(payload))
        out.append("</section>")
    return "\n".join(out)


def page(title, body):
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            "<title>" + html.escape(title) + "</title>"
            '<link rel="stylesheet" href="katex/katex.min.css">'
            "<style>" + CSS + "</style></head><body>" + body + "</body></html>")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="review/build")
    ap.add_argument("--toc", default="")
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

    fm_meta, fm_body = read_front_matter(ROOT / "review" / "00-front.md")
    front_html = mb.render_sections(mb.build_sections(mb.parse_blocks(tokenize_math(fm_body)), "front"))

    cover = (
        '<section class="cover"><div class="cover-top">'
        '<p class="cover-kicker">Semester examination &middot; revision handbook</p>'
        "<h1>Probability and<br>Stochastic Processes</h1>"
        '<p class="cover-sub">Everything examinable, compressed: every definition, every theorem '
        "statement, every formula, the standard methods, worked problems and the traps that cost marks.</p>"
        '<div class="cover-rule"></div>'
        '<p class="cover-meta"><b>Scope</b> &nbsp;Five modules &middot; 45 syllabus topics<br>'
        "<b>Contains</b> &nbsp;73 definitions &middot; " + str(len(theorems)) + " theorem statements &middot; "
        + str(len(formulas)) + " formulas &middot; 5 cram sheets &middot; 25 worked exam problems &middot; "
        "50 rapid-fire questions<br>"
        "<b>Companion</b> &nbsp;The full textbook: proofs, derivations, 145 worked examples, 134 exercises, "
        "21 interactive simulators</p></div>"
        '<div class="cover-box"><h4>How to use this in the last two weeks</h4><ol>'
        "<li><b>Days 1&ndash;2, per module:</b> read the cram sheet, then the definitions. Say each definition "
        "aloud without looking.</li>"
        "<li><b>Days 3&ndash;4:</b> theorems &mdash; statement <em>and</em> hypotheses. Cover the &ldquo;why it "
        "holds&rdquo; line and reconstruct it.</li>"
        "<li><b>Day 5:</b> formulas &mdash; write the sheet from memory, then check. The conditions matter more "
        "than the formula.</li>"
        "<li><b>Day 6:</b> the standard methods &mdash; the recipes that turn a question into marks.</li>"
        "<li><b>Day 7:</b> worked problems under time, then the rapid-fire questions with answers covered.</li>"
        "<li><b>Exam morning:</b> the five cram sheets only, plus the traps lists.</li>"
        "</ol></div></section>")

    toc_rows = []
    for n, title, sub in MODULES:
        toc_rows.append((str(n), "Module " + str(n) + " &middot; " + html.escape(title), "m%d" % n, ""))
        for label, key in [("At a glance (cram sheet)", "cram"), ("Definitions", "defs"),
                           ("Theorems and hypotheses", "thms"), ("Proofs to reproduce", "proofs"),
                           ("Formula sheet", "forms"),
                           ("Standard methods", "methods"), ("Worked exam problems", "probs"),
                           ("Traps that cost marks", "traps"), ("Rapid revision", "qa")]:
            toc_rows.append(("", label, "m%d-%s" % (n, key), "lvl2"))
    toc_rows.append(("", "Formula finder", "idx-formulas", "mod"))
    toc_rows.append(("", "Theorem finder", "idx-theorems", "mod"))
    toc_rows.append(("", "Exam strategy", "idx-strategy", "mod"))

    def toc_entry(num, name, anchor, cls):
        pg = toc_pages.get(anchor, "00")
        return ('<li class="' + cls + '"><span class="t-num">' + num + '</span>'
                '<span class="t-name">' + name + '</span><span class="t-dots"></span>'
                '<span class="t-pg">' + str(pg) + "</span></li>")

    toc = ('<section class="back toc"><h2>Contents</h2><ol>'
           + "".join(toc_entry(*r) for r in toc_rows) + "</ol></section>")

    parts = [cover, '<section class="back">' + front_html + "</section>", toc]
    for n, title, sub in MODULES:
        meta, body = read_front_matter(ROOT / "review" / ("m%d.md" % n))
        all_sections = mb.build_sections(mb.parse_blocks(tokenize_math(body)), "m%d" % n)
        # keep the handbook order: cram sheet, definitions, theorems, formulas,
        # methods, problems, traps, rapid revision
        by_kind = {}
        for sec in all_sections:
            first = sec.blocks[0] if sec.blocks else None
            kind = None
            t = sec.title.lower()
            if "proof" in t:                      # "Proofs to be able to reproduce"
                kind = "proofs"
            elif first and first[0] == "block":
                kind = {"cram": "cram", "method": "methods", "problem": "probs", "qa": "qa"}.get(first[1].kind)
            if kind is None:
                kind = ("cram" if "at a glance" in t else "methods" if "methods" in t
                        else "proofs" if "proof" in t else "probs" if "problems" in t
                        else "qa" if "rapid" in t else "other")
            by_kind.setdefault(kind, []).append(sec)
        cram_html = render_sections2(by_kind.get("cram", []) + by_kind.get("other", []))
        proofs_html = render_sections2(by_kind.get("proofs", []))
        methods_html = render_sections2(by_kind.get("methods", []))
        probs_html = render_sections2(by_kind.get("probs", []))
        qa_html = render_sections2(by_kind.get("qa", []))
        parts.append('<section class="mod-open" id="m%d">' % n
                     + '<div class="mod-band"><p class="k">Module ' + str(n) + "</p><h1>"
                     + html.escape(title) + "</h1><p>" + html.escape(sub) + "</p></div>"
                     + cram_html
                     + definitions_section(_blocks(n, "def"), "m%d-defs" % n)
                     + theorems_section([t for t in theorems if t["module"] == n], "m%d-thms" % n)
                     + proofs_html
                     + formulas_section([f for f in formulas if f["module"] == n], "m%d-forms" % n)
                     + methods_html
                     + probs_html
                     + traps_section(_blocks(n, "warn"), "m%d-traps" % n)
                     + qa_html
                     + "</section>")

    frows = "".join("<p><b>" + html.escape(f["name"]) + '</b> <span class="pg">M' + str(f["module"]) + "</span></p>"
                    for f in sorted(formulas, key=lambda x: x["name"].lower()))
    trows = "".join("<p><b>" + rich(t["name"]) + '</b> <span class="pg">M' + str(t["module"]) + "</span></p>"
                    for t in sorted(theorems, key=lambda x: x["name"].lower()))

    back = ('<section class="back" id="idx-formulas"><h2>Formula finder</h2>'
            '<p class="rv-lead">All ' + str(len(formulas)) + " formulas, alphabetical, with the module whose "
            'sheet holds them.</p><div class="idx">' + frows + "</div></section>"
            '<section class="back" id="idx-theorems"><h2>Theorem finder</h2>'
            '<p class="rv-lead">All ' + str(len(theorems)) + " results, alphabetical, with the module that "
            'states them.</p><div class="idx">' + trows + "</div></section>")
    back += tokenize_math(STRATEGY)

    doc = page("Probability and Stochastic Processes \u2014 Revision Handbook", "".join(parts) + back)
    rendered = render_math(MATH)
    doc = re.sub(r"\x00(m\d+)\x00", lambda m: rendered.get(m.group(1), ""), doc)
    (out / "handbook.html").write_text(doc, encoding="utf-8")

    kd = ROOT / "node_modules" / "katex" / "dist"
    shutil.copy(kd / "katex.min.css", out / "katex" / "katex.min.css")
    shutil.copytree(kd / "fonts", out / "katex" / "fonts", dirs_exist_ok=True)
    print(json.dumps({"html": str(out / "handbook.html"), "math": len(MATH.items)}))


STRATEGY = r"""
<section class="back" id="idx-strategy"><h2>Exam strategy</h2>
<div class="rv-sol" style="border-left:3pt solid #2f3168">
<h3>Reading the paper</h3>
<ol style="font-size:9pt">
<li><b>Two minutes, no writing.</b> Mark every question <em>D</em> (definition), <em>S</em> (state a
theorem), <em>C</em> (compute), <em>P</em> (prove) or <em>M</em> (model a situation).</li>
<li><b>Order by marks per minute, not by question number.</b> A definition worth four marks in three
lines beats a twelve-mark proof you cannot finish.</li>
<li><b>Write the statement before the working.</b> In &ldquo;state and prove&rdquo; questions the
statement carries marks independently of the argument.</li>
</ol>
<h3>Where marks are actually lost</h3>
<ol style="font-size:9pt">
<li><b>Hypotheses omitted.</b> &ldquo;By the central limit theorem&hellip;&rdquo; earns nothing unless
you say i.i.d., finite mean and finite positive variance.</li>
<li><b>Conditions of a formula dropped.</b> Using the binomial pmf for sampling without replacement,
or $\Var(X+Y)=\Var X+\Var Y$ for dependent variables.</li>
<li><b>Mixing $\le$ and $<$</b>, especially with atoms: $\Prob(X=a)=F(a)-F(a^{-})$, not $1-F(a)$.</li>
<li><b>Convergence modes named loosely.</b> &ldquo;Converges&rdquo; is not an answer: say in probability,
almost surely, in distribution or in $L^{p}$.</li>
<li><b>Arithmetic at the end.</b> Keep one extra digit and round once; check the answer is inside the
obvious bounds &mdash; a probability in $[0,1]$, a variance non-negative, a rate positive.</li>
</ol>
<h3>Answer templates</h3>
<p><b>State and prove.</b> Statement with hypotheses &rarr; why each hypothesis is needed &rarr; proof in
labelled steps &rarr; what the result buys you. The &ldquo;why the hypotheses are needed&rdquo; paragraph
is usually where the top band lives.</p>
<p><b>Compute.</b> Model and notation &rarr; the distribution or theorem used &rarr; substitution &rarr;
number &rarr; one sentence of interpretation.</p>
<p><b>Model a situation.</b> State the state space, the index set and the assumptions that make the model
valid; then the quantity asked for; then the computation.</p>
</div></section>
"""


def render_math(store):
    payload = json.dumps({"items": store.items, "macros": KATEX_MACROS})
    res = subprocess.run(["node", str(ROOT / "build" / "render_math.js")],
                         input=payload, capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit("KaTeX renderer failed:\n" + res.stderr[:3000])
    data = json.loads(res.stdout)
    if data["errs"]:
        for e in data["errs"][:20]:
            print("[" + e["id"] + "] " + e["msg"][:150] + "\n  tex: " + e["tex"][:150], file=sys.stderr)
        raise SystemExit(str(len(data["errs"])) + " LaTeX expressions failed")
    return data["out"]


if __name__ == "__main__":
    main()
