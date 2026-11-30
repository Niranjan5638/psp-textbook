#!/usr/bin/env python3
"""Static audit of the generated site.

Checks performed
  1. every internal link resolves to a file in the build;
  2. every fragment (#anchor) exists in its target page;
  3. every referenced asset (css, js, images, fonts) exists;
  4. no page contains leftover authoring markup, null tokens or raw LaTeX;
  5. no page has duplicate element ids;
  6. every page has a title, a single h1 and a lang attribute;
  7. the search index points only at existing pages;
  8. quiz and exam answer keys are internally consistent.

Exit status is non-zero if any check fails, so it can gate a deployment.

Usage: python3 tools/audit.py [site_dir]
"""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site"

problems: list[str] = []
notes: list[str] = []


class VisibleText(HTMLParser):
    """Collects text a sighted reader sees: skips aria-hidden and MathML subtrees."""

    SKIP = {"annotation", "math"}
    VOID = {"br", "img", "hr", "input", "meta", "link"}

    def __init__(self) -> None:
        super().__init__()
        self.out: list[str] = []
        self.depth = 0  # >0 means we are inside a subtree to be ignored

    def handle_starttag(self, tag, attrs):
        if self.depth:
            if tag not in self.VOID:
                self.depth += 1
            return
        d = dict(attrs)
        if tag in self.SKIP or d.get("aria-hidden") == "true":
            if tag not in self.VOID:
                self.depth = 1
            return
        if tag in ("p", "div", "li", "h1", "h2", "h3", "h4", "br", "td", "th"):
            self.out.append(" ")

    def handle_endtag(self, tag):
        if self.depth:
            self.depth -= 1
            return
        if tag in ("p", "div", "li", "h1", "h2", "h3", "h4", "td", "th"):
            self.out.append(" ")

    def handle_data(self, data):
        if not self.depth:
            self.out.append(data)


def visible_text(html_text: str) -> str:
    p = VisibleText()
    p.feed(html_text)
    return " ".join("".join(p.out).split())


def fail(msg: str) -> None:
    problems.append(msg)


def rel(p: Path) -> str:
    return str(p.relative_to(SITE))


pages = sorted(SITE.glob("*.html"))
if not pages:
    fail("no HTML pages found in " + str(SITE))
    print("\n".join(problems))
    sys.exit(1)

text = {p.name: p.read_text(encoding="utf-8") for p in pages}
ids = {name: set(re.findall(r'\sid="([^"]+)"', body)) for name, body in text.items()}

# ---------------------------------------------------------------- 1 & 2 links
LINK = re.compile(r'(?:href|src)="([^"]+)"')
for name, body in text.items():
    for target in LINK.findall(body):
        if target.startswith(("http://", "https://", "mailto:", "data:", "javascript:")):
            continue
        if target.startswith("#"):
            if target[1:] and target[1:] not in ids[name]:
                fail(f"{name}: missing local anchor {target}")
            continue
        path, _, frag = target.partition("#")
        path = path.split("?")[0]
        if not path:
            continue
        candidate = (SITE / path).resolve()
        if not candidate.exists():
            fail(f"{name}: broken link -> {target}")
            continue
        if frag and path.endswith(".html"):
            other = Path(path).name
            if other in ids and frag not in ids[other]:
                fail(f"{name}: missing anchor #{frag} in {other}")

# ------------------------------------------------------------------ 3 assets
for name, body in text.items():
    for target in LINK.findall(body):
        if target.startswith(("http", "mailto:", "data:", "javascript:", "#")):
            continue
        path = target.split("#")[0].split("?")[0]
        if path.endswith((".css", ".js", ".svg", ".png", ".woff2", ".woff", ".ttf")):
            if not (SITE / path).exists():
                fail(f"{name}: missing asset {path}")

# ------------------------------------------------------ 4 leftover markup
for name, body in text.items():
    for pattern, label in [
        ("\x00", "null math token"),
        ("::end", "block terminator"),
        ("::def", "block opener"),
        ("::thm", "block opener"),
        ("@@hint", "exercise marker"),
        ("&amp;lt;", "double-escaped entity"),
    ]:
        if pattern in body:
            fail(f"{name}: leftover {label} ({pattern!r})")
    # raw LaTeX outside KaTeX output. KaTeX embeds the original TeX in an
    # <annotation> element and hides its own markup from assistive technology,
    # so the visible-text extractor skips both.
    visible = visible_text(body)
    if re.search(r"\\[a-zA-Z]{2,}\{", visible):
        snippet = re.search(r"\\[a-zA-Z]{2,}\{[^}]{0,30}", visible).group(0)
        fail(f"{name}: raw LaTeX visible in text ({snippet!r})")
    if re.search(r"(?<!\$)\$[^$\n]{2,60}\$(?!\$)", visible):
        snippet = re.search(r"(?<!\$)\$[^$\n]{2,60}\$(?!\$)", visible).group(0)
        fail(f"{name}: unrendered $...$ ({snippet!r})")

# ------------------------------------------------------------- 5 duplicate ids
for name, body in text.items():
    counts = Counter(re.findall(r'\sid="([^"]+)"', body))
    dupes = [k for k, v in counts.items() if v > 1]
    if dupes:
        fail(f"{name}: duplicate ids {dupes[:5]}")

# --------------------------------------------------------- 6 basic structure
for name, body in text.items():
    if "<title>" not in body or re.search(r"<title>\s*</title>", body):
        fail(f"{name}: missing title")
    if 'lang="en"' not in body:
        fail(f"{name}: missing lang attribute")
    h1s = len(re.findall(r"<h1[ >]", body))
    if h1s != 1:
        fail(f"{name}: {h1s} h1 elements (expected 1)")

# --------------------------------------------------------- 7 search index
index_path = SITE / "assets" / "data" / "search-index.json"
if index_path.exists():
    index = json.loads(index_path.read_text(encoding="utf-8"))
    for e in index:
        page = e["u"].split("#")[0]
        if page and not (SITE / page).exists():
            fail(f"search index: unknown page {page}")
        frag = e["u"].partition("#")[2]
        if frag and page in ids and frag not in ids[page]:
            fail(f"search index: missing anchor #{frag} in {page}")
    notes.append(f"search index: {len(index)} entries, all targets verified")
else:
    fail("search index missing")

# ------------------------------------------------------------- 8 quiz keys
for quiz_file in (ROOT / "data" / "quizzes.json", ROOT / "data" / "exam.json"):
    data = json.loads(quiz_file.read_text(encoding="utf-8"))
    items = [q for v in data.values() for q in v] if isinstance(data, dict) else data
    for q in items:
        t = q["type"]
        if t in ("mcq", "tf"):
            n = len(q.get("options", []))
            if not (0 <= int(q["answer"]) < n):
                fail(f"{quiz_file.name}: {q['id']} answer index out of range")
            if t == "tf" and n != 2:
                fail(f"{quiz_file.name}: {q['id']} true/false must have 2 options")
        if not q.get("explanation"):
            fail(f"{quiz_file.name}: {q['id']} has no explanation")
    notes.append(f"{quiz_file.name}: {len(items)} questions checked")

# ------------------------------------------------------------------ summary
size = sum(p.stat().st_size for p in SITE.rglob("*") if p.is_file())
print(f"pages audited: {len(pages)}")
print(f"site size: {size/1e6:.1f} MB")
for n in notes:
    print("  ok:", n)
if problems:
    print(f"\nFAILED with {len(problems)} problem(s):")
    for p in problems[:60]:
        print("  -", p)
    sys.exit(1)
print("\nAll checks passed.")
