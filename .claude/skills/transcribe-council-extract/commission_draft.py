#!/usr/bin/env python3
"""Convert a clean (no tracked changes) Commission draft or final text from PDF to diffable markdown.

Usage: python3 commission_draft.py <file.pdf> [--pages 2-34] [--prefix sec]   -> markdown on stdout

One source paragraph becomes one line, so `git diff` between a draft and its final version follows the text and
not the page layout. Page headers, page numbers and tables of contents are left out. Footnotes become [^n].
Needs `pip install pymupdf`. Prose only: transcribe forms and tables by hand (pages with a
table are named on stderr).
"""
import argparse
import re
import sys

import pymupdf

LIST = re.compile(r"^([–•▪➢−-]|o|[a-z]{1,2}\)|[a-h]\.|\([a-z]{1,2}\)|\([ivx]+\)|[ivx]+[.)]|\d{1,2}[.)])(?=\s|$)")
BULLET = re.compile(r"^([–•▪➢−-]|o)(?=\s|$)")
PARA = re.compile(r"^\((\d{1,3})\)")
NUM = re.compile(r"^((?:\d+\.)+\d*\.?|[IVX]+\.|[a-z]\)|[ivx]+[.)])\s*(?=\S)")
ARTICLE = re.compile(r"^(Article \d+|Chapter [IVX]+|CHAPTER [IVX]+|ANNEX\b.*)$")


def spans_text(spans, plain=False):
    """Join spans; bold and italic runs become markdown unless `plain`."""
    runs = []
    for s in spans:
        t = s["text"].replace("\u00a0", " ").replace("\u200b", "")
        style = "" if plain else ("**" if s["flags"] & 16 else "") + ("*" if s["flags"] & 2 else "")
        if s["ref"]:
            n = t.strip()  # two adjacent references are one run: 109110
            half = len(n) // 2
            twin = len(n) in (4, 6) and int(n[half:]) == int(n[:half]) + 1
            t, style = (f"[^{n[:half]}][^{n[half:]}]" if twin else f"[^{n}]"), ""
        else:
            t = t.replace("*", "\\*").replace("<", "&lt;")
        if not t.strip() and runs:
            runs[-1][0] += t
        elif runs and runs[-1][1] == style:
            runs[-1][0] += t
        else:
            runs.append([t, style])
    out = ""
    for t, st in runs:
        core = t.strip()
        if st and core:
            out += t[: len(t) - len(t.lstrip())] + st + core + st[::-1] + t[len(t.rstrip()):]
        else:
            out += t
    return re.sub(r"[ \t]+", " ", out).strip()


def page_lines(page):
    rows = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            sp = [dict(s) for s in l["spans"] if s["text"].strip()]
            if not sp:
                continue
            spans = [dict(s) for s in l["spans"]]
            base = max(s["size"] for s in sp)
            x0, x1 = sp[0]["bbox"][0], sp[-1]["bbox"][2]
            y = max(s["origin"][1] for s in sp if s["size"] > base - 1)
            for s in spans:
                s["ref"] = s["size"] < 8.6 and base > 10.2 and s["text"].strip().isdigit()
            rows.append(dict(x=x0, x1=x1, y=y, size=base, spans=spans))
    rows.sort(key=lambda r: (r["y"], r["x"]))
    out = []
    for r in rows:
        if out and abs(out[-1]["y"] - r["y"]) < 4:
            o = out[-1]
            both = sorted([o, r], key=lambda k: k["x"])
            gap = dict(both[0]["spans"][-1], text=" ", ref=False)
            o["spans"] = both[0]["spans"] + [gap] + both[1]["spans"]
            o["x"], o["x1"], o["size"] = both[0]["x"], max(o["x1"], r["x1"]), max(o["size"], r["size"])
        else:
            out.append(r)
    return out


def join(a, b):
    if a and b and re.search(r"[A-Za-z0-9/]-$", a[-1]["text"].rstrip()):
        a[-1]["text"] = a[-1]["text"].rstrip()
        return a + b
    return a + [dict(a[-1], text=" ", ref=False)] + b


def convert(path, first, last):
    doc = pymupdf.open(path)
    paras, notes, cur_note = [], {}, None
    last_para, toc = 0, False
    for pno in range(first - 1, last):
        page = doc[pno]
        prev_y = None
        if page.find_tables().tables:
            print(f"check page {pno + 1}: table", file=sys.stderr)
        for r in page_lines(page):
            raw = "".join(s["text"] for s in r["spans"]).strip()
            if r["y"] < 50 or r["y"] > 772 and re.fullmatch(r"(EN\s*)?\d*(\s*EN)?", raw):
                continue
            if raw == "Contents":
                toc = True
            if raw.startswith("Disclaimer"):
                toc = False
            if toc:
                continue
            if r["size"] <= 10.2:  # footnote
                vis = [s for s in r["spans"] if s["text"].strip()]
                m = re.match(r"\d+$", vis[0]["text"].strip()) if vis[0]["size"] < 8.6 else None
                if m:
                    cur_note = m.group()
                    while cur_note in notes:  # the source uses a number twice: 52, 52b
                        cur_note += "b"
                    notes[cur_note] = [s for s in r["spans"] if s is not vis[0]]
                elif cur_note:
                    notes[cur_note] = join(notes[cur_note], r["spans"])
                else:
                    raise SystemExit(f"page {pno + 1}: small text outside a footnote: {raw}")
                continue
            vis = [s for s in r["spans"] if s["text"].strip()]
            bold = all(s["flags"] & 16 or s["ref"] for s in vis)
            p = paras[-1] if paras else None
            start = bool(PARA.match(raw) or LIST.match(raw))
            mp = PARA.match(raw)
            if mp and last_para and int(mp.group(1)) != last_para + 1:
                mp, start = None, bool(LIST.match(raw))
            # a reference such as "Article 6 / (2)" that wraps to a new line is not a new item
            if start and not mp and p and not BULLET.match(raw) and r["x"] >= p["tx"] - 3 and not re.search(r"([:;.,]|\bor|\band|\])$", p["raw"]):
                start = False
            if mp:
                last_para = int(mp.group(1))
            if p is None:
                new = True
            elif start or bool(ARTICLE.match(raw)) or ARTICLE.match(p["raw"]):
                new = True
            elif bold and p["bold"] and p["num"] and re.match(r"\d+\.\d+\.", raw):
                new = True
            elif bold != p["bold"] and (p["bold"] and p["num"] or bold and NUM.match(raw)):
                new = True
            elif prev_y is None:  # first line of a page
                new = not (p["x1"] > 480 and abs(r["x"] - p["tx"]) < 4 or raw[0].islower())
            else:
                new = r["y"] - prev_y > 19 or bold != p["bold"] and p["bold"] and p["x1"] < 470
            if new:
                m = mp or LIST.match(raw) or NUM.match(raw)
                paras.append(dict(spans=r["spans"], x=r["x"], tx=r["x"], raw=raw, bold=bold, num=bool(NUM.match(raw)),
                                  kind="para" if mp else "item" if LIST.match(raw) else "text", x1=r["x1"], page=pno + 1))
                if m:
                    after = [s for s in r["spans"] if s["text"].strip() and s["bbox"][0] > r["x"] + 6]
                    paras[-1]["tx"] = after[0]["bbox"][0] if after else r["x"]
            else:
                p["spans"] = join(p["spans"], r["spans"])
                p.update(raw=p["raw"] + " " + raw, x1=r["x1"], tx=r["x"])
            prev_y = r["y"]
    return paras, notes


def level(num):
    if re.fullmatch(r"[IVX]+\.", num):
        return 2
    if re.match(r"\d", num):
        return min(5, 2 + len([x for x in num.split(".") if x]))
    return 6


def render(paras, notes, prefix):
    out, seen, stack, sec = [], {}, [], prefix
    for p in paras:
        plain = re.sub(r"\s+", " ", spans_text(p["spans"], plain=True))
        vis = [s for s in p["spans"] if s["text"].strip()]
        italic = all(s["flags"] & 2 or s["ref"] for s in vis)
        m = NUM.match(plain)
        art = ARTICLE.match(plain)
        if art or (p["bold"] and m and p["kind"] != "para") or (italic and re.match(r"([ivx]+\.|[a-h]\))\s+[A-Z‘]", plain) and len(plain) < 120 and plain[-1] not in ";.,"):
            slug = plain.lower() if art else prefix + "-" + (m.group(1) if m else "")
            slug = re.sub(r"[^a-z0-9]+", "-", slug.lower()).strip("-")
            if m and level(m.group(1)) == 6:  # a) or i. under the last numbered section
                slug = sec + "-" + re.sub(r"\W", "", m.group(1))
            elif m:
                sec = slug
            seen[slug] = seen.get(slug, 0) + 1
            if seen[slug] > 1:
                slug += f"-{seen[slug]}"
            if m:
                plain = m.group(1) + " " + plain[m.end():].strip()
            lv = 3 if art else level(m.group(1))
            out.append(f'{"#" * lv} <a id="{slug}"></a>{plain}')
            stack = []
            continue
        t = spans_text(p["spans"])
        if p["kind"] == "para":
            n = PARA.match(plain).group(1)
            seen["para-" + n] = seen.get("para-" + n, 0) + 1
            a = "para-" + n + ("" if seen["para-" + n] == 1 else f"-{seen['para-' + n]}")
            out.append(f'<a id="{a}"></a>{t}')
            stack = []
        elif p["kind"] == "item":
            num, sub = bool(re.match(r"\d", plain)), plain.startswith("(")
            while stack and (p["x"] < stack[-1][0] - 5 or abs(p["x"] - stack[-1][0]) <= 5 and not (sub and stack[-1][1])):
                stack.pop()
            stack.append((p["x"], num))
            if BULLET.match(plain):
                t = re.sub(r"^(\**)[–•▪➢−o-](\**)\s+", r"\1\2", t)
            out.append("\x00" + "   " * (len(stack) - 1) + ("" if num else "- ") + t)
        else:
            stack = []
            out.append(t)
    md = re.sub(r"(\x00[^\n]*)\n\n(?=\x00)", r"\1\n", "\n\n".join(out)).replace("\x00", "")
    if notes:
        md += "\n\n### Footnotes\n\n" + "\n".join(f"[^{n}]: {spans_text(s) or '[empty in source]'}" for n, s in notes.items())
    return md.replace("](", "]\\(") + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--pages", help="for example 2-34; default: all")
    ap.add_argument("--prefix", default="sec")
    a = ap.parse_args()
    n = len(pymupdf.open(a.pdf))
    lo, hi = map(int, a.pages.split("-")) if a.pages else (1, n)
    print(render(*convert(a.pdf, lo, hi), a.prefix), end="")
