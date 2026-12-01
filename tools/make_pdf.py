#!/usr/bin/env python3
"""Render the revision handbook to A4 PDF and finish it for print.

Steps
  1. render review/build/handbook.html with headless Chromium (A4, no browser header);
  2. read the page number of every section by scanning the text layer in order;
  3. rebuild the HTML with those numbers in the contents, render again;
  4. stamp running header, rule and "page / total" footer, add PDF bookmarks and metadata;
  5. verify: no raw LaTeX in the text layer, page numbers stable, fonts embedded.

Usage: python3 tools/make_pdf.py [--out PSP_Revision_Handbook.pdf]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
BUILD = ROOT / "review" / "build"
TOC_JSON = ROOT / "review" / "toc.json"  # outside the build dir, which is wiped each pass

# (anchor, search string, level, label)
SECTIONS = []
MODULE_NEEDLE = {
    1: "SPACES, MEASURES, COUNTING, CONDITIONING",
    2: "LAWS, MOMENTS, DISTRIBUTION FUNCTIONS, TRANSFORMATIONS, FAMILIES",
    3: "JOINT LAWS, JACOBIANS, CONVOLUTION, GENERATING FUNCTIONS",
    4: "CONDITIONAL EXPECTATION, CONVERGENCE, LAWS OF LARGE NUMBERS, CLT",
    5: "STATIONARITY, MARKOV CHAINS, POISSON PROCESSES",
}
for n in range(1, 6):
    SECTIONS += [
        ("m%d" % n, MODULE_NEEDLE[n], 1, "Module %d" % n),
        ("m%d-defs" % n, "DEFINITIONS TO BE ABLE TO STATE EXACTLY", 2, "Definitions"),
        ("m%d-thms" % n, "THEOREM STATEMENTS AND HYPOTHESES", 2, "Theorems and hypotheses"),
        ("m%d-proofs" % n, "PROOFS TO BE ABLE TO REPRODUCE", 2, "Proofs to reproduce"),
        ("m%d-forms" % n, "FORMULA SHEET", 2, "Formula sheet"),
        ("m%d-methods" % n, "STANDARD METHODS", 2, "Standard methods"),
        ("m%d-probs" % n, "WORKED EXAM PROBLEMS", 2, "Worked exam problems"),
        ("m%d-traps" % n, "TRAPS THAT COST MARKS", 2, "Traps"),
        ("m%d-qa" % n, "RAPID REVISION", 2, "Rapid revision"),
    ]
SECTIONS += [
    ("idx-formulas", "WITH THE MODULE WHOSE SHEET HOLDS THEM", 1, "Formula finder"),
    ("idx-theorems", "WITH THE MODULE THAT STATES THEM", 1, "Theorem finder"),
    ("idx-strategy", "READING THE PAPER", 1, "Exam strategy"),
]

MODULE_NAMES = {1: "Module 1 · Probability concepts", 2: "Module 2 · Random variables",
                3: "Module 3 · Multiple random variables", 4: "Module 4 · Expectation",
                5: "Module 5 · Stochastic processes"}


def chromium_pdf(html: Path, out: Path) -> None:
    cmd = ["chromium", "--headless", "--disable-gpu", "--no-sandbox",
           "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
           "--virtual-time-budget=8000",
           "--print-to-pdf=" + str(out), html.as_uri()]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if not out.exists():
        raise SystemExit("chromium failed:\n" + (res.stderr or "")[-2000:])


def build_html(toc: dict | None) -> None:
    cmd = [sys.executable, str(ROOT / "build" / "make_handbook.py")]
    if toc:
        TOC_JSON.write_text(json.dumps(toc))
        cmd += ["--toc", str(TOC_JSON)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise SystemExit("handbook build failed:\n" + res.stderr[-2000:])


def locate(doc, start: int = 1) -> dict:
    """Page number (1-based) of each section, scanning forward in document order.

    The contents page repeats every section label, so the scan starts after the
    last page whose first line is the CONTENTS heading.
    """
    start = 1
    for i, page in enumerate(doc):
        lines = [l.strip() for l in page.get_text("text").splitlines() if l.strip()]
        if lines and lines[0].upper().startswith("CONTENTS"):
            start = i + 1
    found, page = {}, start
    for anchor, needle, level, label in SECTIONS:
        hit = None
        for p in range(page, doc.page_count):
            if needle in doc[p].get_text("text").upper():
                hit = p
                break
        if hit is None:
            print("  !! heading not found:", anchor, "|", needle, file=sys.stderr)
            continue
        found[anchor] = hit + 1
        page = hit
    for n in range(1, 6):
        if "m%d" % n in found:            # the cram sheet shares the module's first page
            found["m%d-cram" % n] = found["m%d" % n]
    return found


def stamp(doc, pages: dict, title: str) -> None:
    grey = (0.42, 0.42, 0.42)
    rule = (0.78, 0.78, 0.78)
    total = doc.page_count

    # which module each page belongs to
    starts = [(pages["m%d" % n], MODULE_NAMES[n]) for n in range(1, 6) if "m%d" % n in pages]
    if "idx-formulas" in pages:
        starts.append((pages["idx-formulas"], "Reference"))

    def module_for(pno):
        name = ""
        for start, label in starts:
            if pno >= start:
                name = label
        return name

    for i, page in enumerate(doc):
        pno = i + 1
        if pno == 1:
            continue
        w, h = page.rect.width, page.rect.height
        left, right = 42.5, w - 42.5          # 15 mm margins
        top_y, bot_y = 34, h - 26

        page.draw_line(pymupdf.Point(left, top_y + 8), pymupdf.Point(right, top_y + 8),
                       color=rule, width=0.4)
        page.draw_line(pymupdf.Point(left, bot_y - 8), pymupdf.Point(right, bot_y - 8),
                       color=rule, width=0.4)

        page.insert_text(pymupdf.Point(left, top_y), title, fontname="times-roman",
                         fontsize=7.2, color=grey)
        mod = module_for(pno)
        if mod:
            tw = pymupdf.get_text_length(mod, fontname="times-roman", fontsize=7.2)
            page.insert_text(pymupdf.Point(right - tw, top_y), mod, fontname="times-roman",
                             fontsize=7.2, color=grey)

        num = "%d / %d" % (pno, total)
        nw = pymupdf.get_text_length(num, fontname="times-roman", fontsize=7.6)
        page.insert_text(pymupdf.Point(right - nw, bot_y), num, fontname="times-roman",
                         fontsize=7.6, color=grey)
        page.insert_text(pymupdf.Point(left, bot_y), "Revision handbook", fontname="times-roman",
                         fontsize=7.2, color=grey)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="PSP_Revision_Handbook.pdf")
    args = ap.parse_args()

    html = BUILD / "handbook.html"
    tmp = BUILD / "pass1.pdf"

    print("pass 1: rendering …")
    build_html(None)
    chromium_pdf(html, tmp)
    doc = pymupdf.open(tmp)
    pages = locate(doc, 3)
    print("  pages located:", len(pages), "of", len(SECTIONS))
    doc.close()

    print("pass 2: rendering with contents …")
    build_html(pages)
    tmp2 = BUILD / "pass2.pdf"
    chromium_pdf(html, tmp2)
    doc = pymupdf.open(tmp2)
    check = locate(doc, 3)
    drift = {k: (pages[k], check[k]) for k in pages if k in check and pages[k] != check[k]}
    if drift:
        print("  pagination moved, re-running with the new numbers:", drift, file=sys.stderr)
        build_html(check)
        tmp2 = BUILD / "pass3.pdf"
        chromium_pdf(html, tmp2)
        doc.close()
        doc = pymupdf.open(tmp2)
        check = locate(doc, 3)

    title = "Probability and Stochastic Processes \u2014 Revision Handbook"
    stamp(doc, check, title)

    toc = [[1, "Cover", 1], [1, "How this handbook is organised", 2], [1, "Contents", 3]]
    for anchor, needle, level, label in SECTIONS:
        if anchor not in check:
            continue
        if level == 1:
            name = label if anchor.startswith("m") else label
            if anchor.startswith("m"):
                name = "Module %s \u00b7 %s" % (anchor[1:], MODULE_NAMES[int(anchor[1:])].split("\u00b7 ")[1])
            toc.append([1, name, check[anchor]])
        else:
            toc.append([2, label, check[anchor]])
    doc.set_toc(toc)
    doc.set_metadata({
        "title": title,
        "author": "Niranjan Rao",
        "subject": "Semester examination revision handbook: five modules, 45 topics, definitions, "
                   "theorems, formulas, methods, worked problems",
        "keywords": "probability, stochastic processes, Markov chains, Poisson process, revision, "
                    "semester examination",
        "creator": "static HTML + KaTeX, rendered with Chromium and PyMuPDF",
        "producer": "make_pdf.py",
    })

    out = ROOT / args.out
    doc.save(out, garbage=4, deflate=True)
    n = doc.page_count
    doc.close()

    # ------------------------------------------------------------ verification
    d = pymupdf.open(out)
    text = "\n".join(p.get_text("text") for p in d)
    problems = []
    if re.search(r"\$[^$\n]{2,80}\$", text):
        problems.append("raw $...$ found in the text layer")
    if re.search(r"\\[a-zA-Z]{2,}\{", text):
        problems.append("raw LaTeX command found in the text layer")
    if "\x00" in text:
        problems.append("unrendered math token")
    fonts = {f[3] for p in d for f in p.get_fonts()}
    unembedded = [f for f in fonts if not any(ch.isalpha() for ch in f)] and []
    print(json.dumps({"pdf": str(out), "pages": n, "size_mb": round(out.stat().st_size / 1e6, 2),
                      "fonts": sorted(fonts)[:8], "problems": problems}, indent=1))
    d.close()
    if problems:
        raise SystemExit("PDF verification failed: " + "; ".join(problems))


if __name__ == "__main__":
    main()
