"""Content parser and renderer for the Probability & Stochastic Processes textbook.

The authoring format is a small, deterministic markdown dialect:

    ---
    title: Probability Spaces
    module: 1
    order: 1
    slug: probability-spaces
    minutes: 45
    objectives: first || second
    prereqs: free text
    ---

    # Section heading
    ## Sub heading
    prose with $inline$ and $$display$$ mathematics
    ::def{title="Definition 1.1 (Probability space)"}
    body ...
    ::end

Block kinds: axm, def, thm, lem, cor, prop, proof, ex, sol, remark, warn,
note, exercise, key, widget, ref, steps.

`exercise` bodies may contain `@@hint` and `@@answer` markers, which are turned
into collapsible <details> elements.
"""
from __future__ import annotations

import html
import re
from dataclasses import dataclass, field

# --------------------------------------------------------------------------
# Mathematics extraction
# --------------------------------------------------------------------------

DISPLAY_RE = re.compile(r"\$\$(.+?)\$\$", re.S)
INLINE_RE = re.compile(r"(?<!\\)\$(?!\$)(.+?)(?<!\\)\$", re.S)


class MathStore:
    """Collects LaTeX found in content so it can be rendered in one batch."""

    def __init__(self) -> None:
        self.items: list[dict] = []
        self._n = 0

    def add(self, tex: str, display: bool) -> str:
        self._n += 1
        mid = f"m{self._n}"
        self.items.append({"id": mid, "tex": tex.strip(), "display": display})
        return f"\x00{mid}\x00"

    def tokenize(self, text: str) -> str:
        """Replace LaTeX with placeholder tokens.

        A line whose content is exactly $$...$$ (or a block delimited by a
        line holding only $$) becomes display mathematics on its own
        paragraph. $$...$$ inside a sentence is treated as inline, so that a
        stray display delimiter can never break a sentence into fragments.
        """
        lines = text.split("\n")
        out: list[str] = []
        i = 0
        while i < len(lines):
            st = lines[i].strip()
            if st.startswith("$$"):
                if st == "$$":
                    j = i + 1
                    buf: list[str] = []
                    while j < len(lines) and lines[j].strip() != "$$":
                        buf.append(lines[j])
                        j += 1
                    if j < len(lines):
                        out.extend(["", self.add("\n".join(buf), True), ""])
                        i = j + 1
                        continue
                elif st.endswith("$$") and len(st) > 4 and st.count("$$") == 2:
                    out.extend(["", self.add(st[2:-2], True), ""])
                    i += 1
                    continue
            out.append(self._inline_math(lines[i]))
            i += 1
        return "\n".join(out)

    def _inline_math(self, line: str) -> str:
        line = DISPLAY_RE.sub(lambda m: self.add(m.group(1), False), line)
        line = INLINE_RE.sub(lambda m: self.add(m.group(1), False), line)
        return line


# --------------------------------------------------------------------------
# Front matter
# --------------------------------------------------------------------------

def parse_front_matter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw = text[3:end].strip()
    body = text[end + 4:]
    meta: dict = {}
    for line in raw.splitlines():
        if not line.strip() or ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if k in ("objectives", "prereqs_list"):
            meta[k] = [x.strip() for x in v.split("||") if x.strip()]
        elif k in ("order", "module", "minutes"):
            meta[k] = int(v)
        else:
            meta[k] = v
    return meta, body


# --------------------------------------------------------------------------
# Inline markdown
# --------------------------------------------------------------------------

def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+?)`", r"<code>\1</code>", text)
    text = re.sub(r"\[([^\]]+?)\]\((https?://[^)]+?)\)",
                  r'<a href="\2" rel="noopener">\1</a>', text)
    text = re.sub(r"--", "&ndash;", text)
    return text


TABLE_ROW = re.compile(r"^\s*\|.*\|\s*$")


def _table(lines: list[str]) -> str:
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in lines]
    if len(rows) >= 2 and re.fullmatch(r"[\s|:-]+", lines[1]):
        head, body = rows[0], rows[2:]
    else:
        head, body = None, rows
    out = ['<div class="table-wrap"><table>']
    if head:
        out.append("<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead>")
    out.append("<tbody>")
    for r in body:
        out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def render_prose(text: str) -> str:
    """Render paragraphs, lists, tables and headings of a prose chunk."""
    out: list[str] = []
    lines = text.split("\n")
    i = 0
    para: list[str] = []

    def flush() -> None:
        if para:
            joined = " ".join(x.strip() for x in para).strip()
            if joined:
                if re.fullmatch(r"\x00m\d+\x00", joined):
                    out.append(f'<div class="math-block">{joined}</div>')
                else:
                    out.append(f"<p>{inline(joined)}</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            flush()
            i += 1
            continue
        if s.startswith("#### "):
            flush()
            out.append(f"<h4>{inline(s[5:])}</h4>")
            i += 1
            continue
        if TABLE_ROW.match(ln):
            flush()
            tbl = []
            while i < len(lines) and TABLE_ROW.match(lines[i]):
                tbl.append(lines[i])
                i += 1
            out.append(_table(tbl))
            continue
        if re.match(r"^[-*]\s+", s):
            flush()
            items = []
            while i < len(lines) and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(inline(re.sub(r"^[-*]\s+", "", lines[i].strip())))
                i += 1
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
            continue
        if re.match(r"^\d+[.)]\s+", s):
            flush()
            items = []
            while i < len(lines) and re.match(r"^\d+[.)]\s+", lines[i].strip()):
                items.append(inline(re.sub(r"^\d+[.)]\s+", "", lines[i].strip())))
                i += 1
            out.append("<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>")
            continue
        if s.startswith("> "):
            flush()
            quote = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                quote.append(lines[i].strip()[2:])
                i += 1
            out.append(f'<blockquote><p>{inline(" ".join(quote))}</p></blockquote>')
            continue
        para.append(ln)
        i += 1
    flush()
    return "\n".join(out)


# --------------------------------------------------------------------------
# Blocks
# --------------------------------------------------------------------------

BLOCK_START = re.compile(r"^::([a-z]+)\s*(?:\{(.*)\})?\s*$")
ATTR_RE = re.compile(r'([a-z_]+)\s*=\s*"([^"]*)"')

LABELS = {
    "axm": ("Axiom", "axm"),
    "def": ("Definition", "def"),
    "thm": ("Theorem", "thm"),
    "lem": ("Lemma", "lem"),
    "cor": ("Corollary", "cor"),
    "prop": ("Proposition", "prop"),
    "ex": ("Example", "ex"),
    "sol": ("Solution", "sol"),
    "proof": ("Proof", "proof"),
    "remark": ("Remark", "remark"),
    "warn": ("Common pitfall", "warn"),
    "note": ("Note", "note"),
    "key": ("Key results", "key"),
    "exercise": ("Exercise", "exr"),
    "steps": ("Derivation", "steps"),
}


def parse_attrs(raw: str | None) -> dict:
    if not raw:
        return {}
    return {k: v for k, v in ATTR_RE.findall(raw)}


@dataclass
class Block:
    kind: str
    attrs: dict = field(default_factory=dict)
    body: str = ""


@dataclass
class Section:
    level: int
    title: str
    anchor: str
    blocks: list = field(default_factory=list)


def slugify(s: str) -> str:
    s = re.sub(r"\$[^$]*\$", "", s)
    s = re.sub(r"[^A-Za-z0-9\s-]", "", s).strip().lower()
    return re.sub(r"[\s_]+", "-", s)[:60] or "section"


def parse_blocks(body: str) -> list:
    """Split the body into a flat sequence of ('h2'|'h3'|'prose'|Block)."""
    items: list = []
    buf: list[str] = []
    i = 0
    lines = body.split("\n")

    def flush() -> None:
        if buf:
            chunk = "\n".join(buf).strip()
            if chunk:
                items.append(("prose", chunk))
            buf.clear()

    while i < len(lines):
        ln = lines[i]
        m = BLOCK_START.match(ln.strip())
        if m:
            flush()
            kind, raw = m.group(1), m.group(2)
            blk = Block(kind, parse_attrs(raw))
            i += 1
            inner: list[str] = []
            while i < len(lines) and lines[i].strip() != "::end":
                inner.append(lines[i])
                i += 1
            i += 1  # skip ::end
            blk.body = "\n".join(inner)
            items.append(("block", blk))
            continue
        if ln.startswith("# "):
            flush()
            items.append(("h2", ln[2:].strip()))
            i += 1
            continue
        if ln.startswith("## "):
            flush()
            items.append(("h3", ln[3:].strip()))
            i += 1
            continue
        buf.append(ln)
        i += 1
    flush()
    return items


def render_block(blk: Block, math_placeholder: str) -> str:
    kind = blk.kind
    attrs = blk.attrs

    if kind == "widget":
        wid = attrs.get("id", "")
        cap = attrs.get("caption", "")
        return (f'<figure class="widget" data-widget="{html.escape(wid)}">'
                f'<div class="widget-body"><p class="widget-loading">Loading interactive figure&hellip;</p></div>'
                f'<figcaption>{inline(cap)}</figcaption></figure>')

    if kind == "ref":
        book = attrs.get("book", "")
        sec = attrs.get("sec", "")
        page = attrs.get("page", "")
        bits = [b for b in (sec, (f"p.&nbsp;{page}" if page else "")) if b]
        tail = ", ".join(bits)
        return (f'<p class="src-ref"><span class="src-label">Source</span>'
                f'<span class="src-book" data-book="{html.escape(book)}">{html.escape(book)}</span>'
                f'{(", " + html.escape(tail)) if tail else ""}</p>')

    if kind == "proof":
        body = render_prose(blk.body)
        label = attrs.get("title", "Proof")
        return (f'<div class="box box-proof"><p class="box-title">{inline(label)}</p>'
                f'{body}<p class="qed" aria-label="end of proof">&#8718;</p></div>')

    if kind == "exercise":
        parts = re.split(r"^@@(hint|answer)\s*$", blk.body, flags=re.M)
        question = render_prose(parts[0])
        extras = ""
        for j in range(1, len(parts), 2):
            which, content = parts[j], parts[j + 1]
            label = "Hint" if which == "hint" else "Full solution"
            extras += (f'<details class="exr-{which}"><summary>{label}</summary>'
                       f'<div class="exr-body">{render_prose(content)}</div></details>')
        title = attrs.get("title", "Exercise")
        level = attrs.get("level", "")
        badge = f'<span class="lvl lvl-{level}">Level {level}</span>' if level else ""
        return (f'<div class="box box-exr"><p class="box-title">{inline(title)} {badge}</p>'
                f'{question}{extras}</div>')

    label, cls = LABELS.get(kind, (kind.title(), kind))
    title = attrs.get("title") or label
    level = attrs.get("level", "")
    badge = f'<span class="lvl lvl-{level}">Level {level}</span>' if level and kind == "ex" else ""
    body = render_prose(blk.body)
    anchor = attrs.get("id", "")
    aid = f' id="{anchor}"' if anchor else ""
    return (f'<div class="box box-{cls}"{aid}><p class="box-title">'
            f'<span class="box-kind">{label}</span> {inline(title)} {badge}</p>{body}</div>')


# --------------------------------------------------------------------------
# Whole-document render
# --------------------------------------------------------------------------

def build_sections(items: list, slug_prefix: str) -> tuple[list[Section], str]:
    """Group items under h2 headings and render to HTML with anchors."""
    sections: list[Section] = []
    cur = Section(2, "Introduction", f"{slug_prefix}-intro", [])
    sections.append(cur)
    started = False
    for kind, payload in items:
        if kind == "h2":
            if not started and not cur.blocks:
                sections.pop()
            started = True
            cur = Section(2, payload, f"{slug_prefix}-{slugify(payload)}", [])
            sections.append(cur)
        elif kind == "h3":
            cur.blocks.append(("h3", payload))
        else:
            started = True
            cur.blocks.append((kind, payload))
    return sections


def render_sections(sections: list[Section]) -> str:
    out: list[str] = []
    seen: set[str] = set()
    for sec in sections:
        anchor = sec.anchor
        if anchor in seen:
            k = 2
            while f"{anchor}-{k}" in seen:
                k += 1
            anchor = f"{anchor}-{k}"
        sec.anchor = anchor
        seen.add(anchor)
        out.append(f'<section id="{anchor}"><h2>{inline(sec.title)}'
                   f'<a class="anchor" href="#{anchor}" aria-label="Link to this section">#</a></h2>')
        for kind, payload in sec.blocks:
            if kind == "h3":
                out.append(f"<h3>{inline(payload)}</h3>")
            elif kind == "prose":
                out.append(render_prose(payload))
            else:
                out.append(render_block(payload, ""))
        out.append("</section>")
    return "\n".join(out)
