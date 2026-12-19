#!/usr/bin/env python3
"""Convert a CCAR exam-guide PDF to Markdown (PyMuPDF; layout rules tuned to these guides).

Usage: pdf-guide-to-md.py guide.pdf [out.md]

Layout facts the rules rely on (see font survey in the PDFs):
  24.8 pt serif   title            -> #
  15.8 pt serif   subtitle         -> plain line
  21.8 pt serif   section          -> ##
  12.0 pt bold    domain/scenario  -> ###
  10.5 pt bold    task statement   -> ####   (whole line bold)
  10.5 pt, x=70   bullet items (glyph not extractable; items split by the larger line gap)
  10.5 pt, x=54 + bold "A." label at the same y, text at x=75 -> answer option
  10.1/9.4 pt     table cells
The PDF's content stream is not in reading order, so lines are re-sorted by position.
"""
import re
import sys

import fitz  # PyMuPDF

BODY_GAP = 20.0  # baseline gap above which a new paragraph / bullet starts


def page_lines(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            spans = [s for s in l["spans"] if s["text"].strip()]
            if not spans:
                continue
            x0, y0, x1, y1 = l["bbox"]
            out.append(dict(x=x0, y=y0, size=spans[0]["size"], spans=spans))
    return out


def split_answer(lines):
    """The PDF sometimes puts the end of option D and "Correct Answer: X." on one line."""
    out = []
    for ln in lines:
        sp = ln["spans"]
        k = next((i for i, s in enumerate(sp) if i > 0 and s["flags"] & 16 and s["text"].startswith("Correct Answer")), None)
        if k is None:
            out.append(ln)
        else:
            out.append(dict(ln, spans=sp[:k]))
            out.append(dict(x=54.0, y=ln["y"] + 6, size=ln["size"], spans=sp[k:]))
    return out


def is_chrome(ln):
    return ln["y"] < 50  # running header: "Claude Certification Program" / "Exam guide"


def all_bold(ln):
    return all(s["flags"] & 16 for s in ln["spans"])


def text_of(ln, inline_bold=True):
    parts = []
    for s in ln["spans"]:
        t = s["text"].replace("\xa0", " ")
        bold = s["flags"] & 16
        if inline_bold and bold and not all_bold(ln) and t.strip():
            lead = t[: len(t) - len(t.lstrip())]
            trail = t[len(t.rstrip()):]
            t = f"{lead}**{t.strip()}**{trail}"
        parts.append(t)
    return "".join(parts).strip()


def group_rows(lines):
    """Group lines sharing a baseline (options: label + text; table cells)."""
    lines = sorted(lines, key=lambda l: (round(l["y"], 1), l["x"]))
    rows = []
    for ln in lines:
        if rows and abs(rows[-1][0]["y"] - ln["y"]) < 3.5:
            rows[-1].append(ln)
        else:
            rows.append([ln])
    for r in rows:
        r.sort(key=lambda l: l["x"])
    return rows


def esc_cell(t):
    return t.replace("|", "\\|")


def render_table(rows):
    """rows: list of row-groups (each a list of cell lines at one y)."""
    header = None
    if any(s["flags"] & 16 and abs(s["size"] - 9.4) < 0.2 for s in rows[0][0]["spans"]):
        header = rows[0]
        rows = rows[1:]
        starts = [c["x"] for c in header]
    else:
        starts = [54.0, 180.0]

    def col(x):
        return min(range(len(starts)), key=lambda i: abs(starts[i] - x))

    recs = []
    for r in rows:
        if r[0]["x"] < 60:  # first-column cell present -> new record
            recs.append([[] for _ in starts])
        for c in r:
            recs[-1][col(c["x"])].append(text_of(c, False))
    cells = [[esc_cell(" ".join(c)) for c in rec] for rec in recs]
    out = []
    if header:
        out.append("| " + " | ".join(esc_cell(text_of(c, False)) for c in header) + " |")
        # header rows with a missing column title (e.g. blank) keep their count
    else:
        head, cells = cells[0], cells[1:]
        out.append("| " + " | ".join(head) + " |")
    out.append("|" + "---|" * len(starts))
    for rec in cells:
        if rec[0] == "Total":
            rec = [f"**{c}**" if c else c for c in rec]
        out.append(re.sub(r"\| +\|", "| |", "| " + " | ".join(rec) + " |"))
    return "\n".join(out)


def convert(path):
    doc = fitz.open(path)
    blocks = []  # (kind, text); kinds: h1 h2 h3 h4 sub p b o table
    last_y = None  # baseline of the previous body line on this page
    prev_text_end = ""

    def add(kind, text):
        blocks.append([kind, text])

    for page in doc:
        rows = group_rows(split_answer([l for l in page_lines(page) if not is_chrome(l)]))
        last_y = None
        i = 0
        first_on_page = True
        while i < len(rows):
            row = rows[i]
            ln = row[0]
            size = ln["size"]
            # --- table: consecutive rows made of 10.1 / 9.4 pt lines
            if size < 10.3:
                if size < 9 and len(row) == 1 and not blocks[-1][0] == "table":
                    add("p", text_of(ln))  # version line (8.2 pt)
                    i += 1
                    continue
                j = i
                while j < len(rows) and rows[j][0]["size"] < 10.3:
                    j += 1
                add("table", render_table(rows[i:j]))
                i = j
                last_y = None
                first_on_page = False
                continue
            gap = (ln["y"] - last_y) if last_y is not None else 999
            last_y = ln["y"]
            t = text_of(ln)
            if size > 24:
                add("h1", t)
            elif size > 20:
                if blocks[-1][0] == "h2" and gap < 35 and not first_on_page:
                    blocks[-1][1] = glue(blocks[-1][1], t)  # section title wrapped
                else:
                    add("h2", t)
            elif size > 15:
                add("sub", t)
            elif 11.5 < size < 13 and all_bold(ln):
                add("h3", t)
            elif re.fullmatch(r"Sample \d+", ln["spans"][0]["text"].strip()) and ln["spans"][0]["flags"] & 16:
                add("h3", re.sub(r"\s+", " ", re.sub(r"(\d)\s*·", r"\1 ·", "".join(x["text"] for x in ln["spans"]).replace("\xa0", " "))).strip())
            elif all_bold(ln) and len(row) == 1 and t.endswith(":") and len(t) < 30:
                add("p", f"**{t}**")
            elif all_bold(ln) and len(row) == 1 and not re.fullmatch(r"[A-F]\.", t):
                if blocks[-1][0] == "h4" and gap < BODY_GAP and not first_on_page:
                    blocks[-1][1] = glue(blocks[-1][1], t)  # heading wrapped over two lines
                else:
                    add("h3" if t.startswith("Scenario") else "h4", t)
            elif len(row) > 1 and re.fullmatch(r"\d+\.", text_of(row[0], False)):
                add("n", f"{text_of(row[0], False)} " + " ".join(text_of(c, False) for c in row[1:]))
            elif blocks and blocks[-1][0] == "n" and 66 < ln["x"] < 72:
                blocks[-1][1] = glue(blocks[-1][1], t)
            elif len(row) > 1 and re.fullmatch(r"[A-F]\.", text_of(row[0], False)):
                body = " ".join(text_of(c, False) for c in row[1:])
                add("o", f"**{text_of(row[0], False)}** {body}")
            elif ln["x"] > 72 and blocks and blocks[-1][0] == "o":
                blocks[-1][1] = glue(blocks[-1][1], t)  # option continuation
            elif 66 < ln["x"] < 72:
                if blocks[-1][0] == "b" and (continues(t) if first_on_page else gap < BODY_GAP):
                    blocks[-1][1] = glue(blocks[-1][1], t)
                else:
                    add("b", t)
            elif t in ("Knowledge of:", "Skills in:"):
                add("p", f"**{t}**")
            else:  # paragraph at x=54
                cont = blocks[-1][0] == "p" and (
                    (continues(t) and not re.search(r"[.:?!)”\"]$", blocks[-1][1]))
                    if first_on_page
                    else gap < BODY_GAP
                )
                if cont:
                    blocks[-1][1] = glue(blocks[-1][1], t)
                else:
                    add("p", t)
            first_on_page = False
            i += 1
    return blocks


def continues(t):
    """At a page top, a lowercase start means the previous line wrapped across the break."""
    return t[:1].islower() and not re.match(r"[a-z]+_[a-z_]+|--", t)


def glue(prev, t):
    """Join a wrapped line. A trailing hyphen is a compound split across lines
    ("AI-" + "driven"), so no space, except before a function word ("mid-" + "to")."""
    if re.search(r"\w-$", prev) and not re.match(r"(to|and|or)\b", t):
        return prev + t
    return prev + " " + t


def to_markdown(blocks):
    out = []
    prev = None
    h3_seen = False  # an h4 straight under an h2 is promoted to h3
    for kind, text in blocks:
        if kind == "h2":
            h3_seen = False
        elif kind == "h3":
            h3_seen = True
        elif kind == "h4" and not h3_seen:
            kind = "h3"
        if kind == "h1":
            s = f"# {text}"
        elif kind == "h2":
            s = f"## {text}"
        elif kind == "h3":
            s = f"### {text}"
        elif kind == "h4":
            s = f"#### {text}"
        elif kind in ("b", "o"):
            s = f"- {text}"
        elif kind == "n":
            s = text
        else:
            s = text
        s = re.sub(r"^\*\*Correct Answer: ([A-F]\.)\*\*", r"**Correct Answer:** \1", s)
        if kind in ("b", "o", "n") and prev == kind:
            out[-1] += "\n" + s
        else:
            out.append(s)
        prev = kind
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else re.sub(r"\.pdf$", ".md", src)
    md = to_markdown(convert(src))
    with open(dst, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"{src} -> {dst} ({len(md.splitlines())} lines)")
