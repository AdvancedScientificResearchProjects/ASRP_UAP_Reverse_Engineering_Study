#!/usr/bin/env python3
"""Phone (portrait) twins of every generated figure the pages show: NAME-mobile.LANG.svg next to NAME.LANG.svg.

    python3 tools/mobile_visuals.py          # all twins (also run by build_visuals.py and build_diagrams.py)

A twin is not a scaled copy. It is drawn again for a narrow screen from the same data the desktop generators
use (imported from tools/build_visuals.py and tools/build_diagrams.py, never retyped): same labels, numbers,
statuses, colours and description, re-flowed into one or two columns, read top to bottom.

Phone rules on top of the ASRP visual standard (tools/svgkit.py):
  * viewBox 420 wide: the smallest text (13 units) is about 12 px on a 390 px screen;
  * a status keeps its word and its shape, but the shape is drawn (square, half square, cross, diamond,
    dashed ring, tick), not typed, so it shows in any font;
  * a tinted panel is a solid blended colour, so text contrast holds without transparency;
  * diagrams: an arrow is drawn when its path is clear; a link to a card further away runs along the side
    gutter (unlabelled links) or is written inside the source card as an arrow row "label: target"
    (labelled links), so every node, edge and edge label of the source is still there.

Output: guide/assets/banner/hero-banner-mobile.{en,ru}.svg, guide/assets/diagrams/<slug>-mobile.{en,ru}.svg
"""
import math
import os
import re
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import (BG0, BG1, PANEL, LINE, INK, MUTED, TEAL, VIOLET, GOLD, GREEN, AMBER, BLUE, FS_SMALL,  # noqa: E402
                    Canvas, text, text_width, wrap, write)

W = 420          # viewBox width of every twin
M = 16           # side margin
CW = W - 2 * M   # content width
FS_T = 22        # heading
LH = 19          # line advance of 13-unit text
GLYPHS = {"■": "square", "▪": "small", "◧": "half", "✕": "cross", "◇": "diamond", "◌": "ring", "✓": "tick", "·": "dot"}


# --- kit -------------------------------------------------------------------------------------
def blend(col, base=PANEL, a=0.16):
    """Solid colour = `a` of `col` over `base` (instead of fill-opacity, so contrast is measurable)."""
    c = [int(col[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(base[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(b[k] + (c[k] - b[k]) * a) for k in range(3))


def split_status(s):
    """'■ BUILT / RUNS' -> ('square', 'BUILT / RUNS'); a status without a glyph keeps kind None."""
    s = s.strip()
    if s and s[0] in GLYPHS:
        return GLYPHS[s[0]], s[1:].strip()
    return None, s


def shape(kind, x, y, col):
    """A 10 x 10 status shape whose box is (x, y-10)..(x+10, y): sits on a text baseline at y."""
    t = y - 10
    if kind == "square":
        return "<rect x='%.1f' y='%.1f' width='10' height='10' rx='1.5' fill='%s'/>" % (x, t, col)
    if kind == "small":
        return "<rect x='%.1f' y='%.1f' width='7' height='7' rx='1' fill='%s'/>" % (x + 1.5, t + 1.5, col)
    if kind == "half":
        return ("<rect x='%.1f' y='%.1f' width='9' height='9' rx='1.5' fill='none' stroke='%s' stroke-width='1.6'/>"
                "<rect x='%.1f' y='%.1f' width='4.5' height='9' fill='%s'/>" % (x + .5, t + .5, col, x + .5, t + .5, col))
    if kind == "cross":
        return ("<path d='M%.1f %.1f l9 9 M%.1f %.1f l-9 9' stroke='%s' stroke-width='2.2' stroke-linecap='round'/>"
                % (x + .5, t + .5, x + 9.5, t + .5, col))
    if kind == "diamond":
        return ("<path d='M%.1f %.1f l5 5 l-5 5 l-5 -5 z' fill='none' stroke='%s' stroke-width='1.6'/>" % (x + 5, t, col))
    if kind == "ring":
        return ("<circle cx='%.1f' cy='%.1f' r='4.5' fill='none' stroke='%s' stroke-width='1.6' stroke-dasharray='2 2'/>"
                % (x + 5, t + 5, col))
    if kind == "tick":
        return ("<path d='M%.1f %.1f l3.5 3.5 l6 -7' fill='none' stroke='%s' stroke-width='2.2' stroke-linecap='round' "
                "stroke-linejoin='round'/>" % (x + .5, t + 5.5, col))
    if kind == "dot":
        return "<circle cx='%.1f' cy='%.1f' r='2.5' fill='%s'/>" % (x + 5, t + 5, col)
    return ""


def split_long(s, size, width, bold=False):
    """Word wrap that also breaks a single token wider than the line (paths) after '/' or '_'."""
    words = []
    for w_ in s.split(" "):
        while text_width(w_, size, bold) > width:
            cut = max((i for i, ch in enumerate(w_) if ch in "/_-" and text_width(w_[:i + 1], size, bold) <= width), default=None)
            if cut is None:
                break
            words.append(w_[:cut + 1] + "\u0000")
            w_ = w_[cut + 1:]
        words.append(w_)
    lines, cur = [], ""
    for w_ in words:
        glue = "" if cur.endswith("\u0000") else " "
        trial = (cur.rstrip("\u0000") + glue + w_) if cur else w_
        if cur and (text_width(trial.replace("\u0000", ""), size, bold) > width or len(trial) > 68):
            lines.append(cur.replace("\u0000", ""))
            cur = w_
        else:
            cur = trial
    if cur:
        lines.append(cur.replace("\u0000", ""))
    return lines


class Card:
    """A card: rows of (kind, payload). Kinds: 'title', 'body', 'ink', 'kick', 'status', 'link'. `h` is measured."""

    def __init__(self, w, pad=12, title_size=15):
        self.w, self.pad, self.ts, self.rows = w, pad, title_size, []

    @property
    def inner(self):
        return self.w - 2 * self.pad

    def title(self, s, size=None, col=INK):
        size = size or self.ts
        for ln in split_long(s, size, self.inner, True):
            self.rows.append(("t", ln, size, col, 700, size + 7))
        return self

    def body(self, s, col=MUTED, weight=400):
        for ln in split_long(s, FS_SMALL, self.inner, weight >= 600):
            self.rows.append(("t", ln, FS_SMALL, col, weight, LH))
        return self

    def kick(self, s, col=TEAL):
        for ln in split_long(s, FS_SMALL, self.inner, True):
            self.rows.append(("t", ln, FS_SMALL, col, 700, LH + 2))
        return self

    def status(self, s, col):
        kind, word = split_status(s)
        off = 14 if kind else 0
        for i, ln in enumerate(split_long(word, FS_SMALL, self.inner - off, True)):
            self.rows.append(("s", ln, kind if i == 0 else None, col, off, LH + 2))
        return self

    def link(self, style, s, both=False):
        for i, ln in enumerate(split_long(s, FS_SMALL, self.inner - 30)):
            self.rows.append(("l", ln, style if i == 0 else None, both, 30, LH))
        return self

    def gap(self, px=6):
        self.rows.append(("g", px))
        return self

    @property
    def h(self):
        return self.pad + sum(r[-1] for r in self.rows) + self.pad - 4

    def draw(self, cv, x, y, stroke, h=None, fill=PANEL, dash=False):
        h = h or self.h
        d = " stroke-dasharray='7 5'" if dash else ""
        cv.add("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='12' fill='%s' stroke='%s' stroke-width='1.6'%s/>"
               % (x, y, self.w, h, fill, stroke, d))
        cy = y + self.pad
        for r in self.rows:
            if r[0] == "g":
                cy += r[1]
                continue
            cy += r[-1]
            base = cy - 5
            if r[0] == "t":
                _, ln, size, col, weight, _ = r
                cv.add(text("%.1f" % (x + self.pad), "%.1f" % base, ln, size, col, "start", weight, 0, self.inner))
            elif r[0] == "s":
                _, ln, kind, col, off, _ = r
                if kind:
                    cv.add(shape(kind, x + self.pad, base, col))
                cv.add(text("%.1f" % (x + self.pad + off), "%.1f" % base, ln, FS_SMALL, col, "start", 700, 0, self.inner - off))
            elif r[0] == "l":
                _, ln, style, both, off, _ = r
                if style:
                    cv.add(mini_arrow(x + self.pad, base - 4.5, style, both))
                cv.add(text("%.1f" % (x + self.pad + off), "%.1f" % base, ln, FS_SMALL, INK, "start", 400, 0, self.inner - off))
        return (x, y, self.w, h)


def mini_arrow(x, y, style, both=False):
    """A 22-px arrow icon in the colour and dash of an edge style (see EDGE in this file)."""
    col, dashed, _ = EDGE[style]
    d = " stroke-dasharray='4 3'" if dashed else ""
    o = "<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='2'%s/>" % (x + (6 if both else 0), y, x + 16, y, col, d)
    if style != "p":
        o += "<path d='M%.1f %.1f l7 4.5 l-7 4.5 z' fill='%s'/>" % (x + 15, y - 4.5, col)
        if both:
            o += "<path d='M%.1f %.1f l-7 4.5 l7 4.5 z' fill='%s'/>" % (x + 7, y - 4.5, col)
    return o


def header(cv, tag, head, sub=None, y=34):
    for ln in split_long(tag, FS_SMALL, CW, True):
        cv.add(text(M, y, ln, FS_SMALL, TEAL, "start", 700, 1, CW))
        y += 20
    y += 10
    for ln in split_long(head, FS_T, CW - 24, True):
        cv.add(text(M, y, ln, FS_T, INK, "start", 700, 0, CW))
        y += 28
    if sub:
        y -= 4
        for ln in split_long(sub, 14, CW):
            cv.add(text(M, y, ln, 14, MUTED, "start", 400, 0, CW))
            y += 20
    return y + 10


def foot(cv, parts, y, col=MUTED):
    for p in ([parts] if isinstance(parts, str) else parts):
        for ln in split_long(p, FS_SMALL, CW):
            y += LH
            cv.add(text(M, "%.1f" % y, ln, FS_SMALL, col, "start", 400, 0, CW))
    return y


def legend_rows(cv, y, items, lang=None):
    """items: (kind, colour, text) with kind in dot / swatch / solid / dashed / thick / plain; one per line."""
    for kind, col, label in items:
        label = label[lang] if isinstance(label, dict) else label
        y += 24
        if kind == "dot":
            cv.add("<circle cx='%d' cy='%.1f' r='5' fill='%s'/>" % (M + 6, y - 4.5, col))
            tx = M + 20
        elif kind == "swatch":
            cv.add("<rect x='%d' y='%.1f' width='14' height='14' rx='3' fill='%s'/>" % (M, y - 12, col))
            tx = M + 24
        else:
            dash = " stroke-dasharray='7 6'" if kind == "dashed" else ""
            sw = 3.5 if kind == "thick" else 2
            end = "" if kind == "plain" else "<path d='M%d %.1f l9 5 l-9 5 z' fill='%s'/>" % (M + 34, y - 9.5, col)
            cv.add("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='%s'%s/>%s" % (M, y - 4.5, M + 36, y - 4.5, col, sw, dash, end))
            tx = M + 50
        lines = split_long(label, FS_SMALL, W - M - tx)
        for i, ln in enumerate(lines):
            cv.add(text(tx, "%.1f" % (y + i * LH), ln, FS_SMALL, MUTED, "start", 400, 0, W - M - tx))
        y += LH * (len(lines) - 1)
    return y


def make(title, desc, body):
    """Two passes: draw once to learn the height, then draw for real. `body(cv)` returns the last y used."""
    h = 4000
    for _ in range(2):
        cv = Canvas(W, h, title, desc)
        y = body(cv)
        h = int(math.ceil(y + 20))
    return "\n".join(cv.o + ["</svg>\n"])


def arrow_path(cv, pts, col, dashed=False, width=2, head=True, start_head=False, curve=False, animate=False):
    mk = cv._marker(col) if head or start_head else None
    if curve and len(pts) == 2:
        (x0, y0), (x1, y1) = pts
        dy = (y1 - y0) / 2
        d = "M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f" % (x0, y0, x0, y0 + dy, x1, y1 - dy, x1, y1)
    else:
        d = "M" + " L".join("%.1f,%.1f" % p for p in pts)
    dash = " stroke-dasharray='7 6'" if dashed else ""
    ends = (" marker-end='url(#%s)'" % mk if head else "") + (" marker-start='url(#%s)'" % (mk + "s") if start_head else "")
    if start_head and (mk + "s") not in cv._markers:
        cv._markers.add(mk + "s")
        cv.add("<defs><marker id='%ss' viewBox='0 0 10 10' refX='1' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
               "<path d='M10,0 L0,5 L10,10z' fill='%s'/></marker></defs>" % (mk, col))
    anim = ("<animate attributeName='stroke-dashoffset' from='26' to='0' dur='1.6s' repeatCount='indefinite'/>"
            if dashed and animate else "")
    cv.add("<path d='%s' fill='none' stroke='%s' stroke-width='%s'%s%s stroke-opacity='0.9'>%s</path>" % (d, col, width, dash, ends, anim))


def label_box(cv, cx, cy, lines, col=INK):
    wmax = max(text_width(l, FS_SMALL, True) for l in lines) + 12
    hh = 17 * len(lines) + 6
    cv.add("<rect x='%.1f' y='%.1f' width='%.1f' height='%d' rx='6' fill='%s'/>" % (cx - wmax / 2, cy - hh / 2, wmax, hh, BG1))
    for k, ln in enumerate(lines):
        cv.add(text("%.1f" % cx, "%.1f" % (cy - hh / 2 + 17 * k + 16), ln, FS_SMALL, col, "middle", 600, 0, wmax))
    return (cx - wmax / 2, cy - hh / 2, cx + wmax / 2, cy + hh / 2)


def out(rel_desktop, lang, svg):
    write(rel_desktop.replace(".%s.svg" % lang, "-mobile.%s.svg" % lang), svg)


# --- build_visuals twins ---------------------------------------------------------------------
def bv():
    import build_visuals
    return build_visuals


def banner_m(lang):
    b = bv()
    c = b.BANNER[lang]

    def body(cv):
        y = 34
        for ln in split_long(c["tag"], FS_SMALL, CW, True):
            cv.add(text(M, y, ln, FS_SMALL, MUTED, "start", 700, 0, CW))
            y += 20
        cx, cy, r = W / 2, y + 112, 98
        n = 11
        pts = [(cx + r * math.cos(math.radians(-90 + 360 * i / n)), cy + r * math.sin(math.radians(-90 + 360 * i / n))) for i in range(n)]
        ring = " ".join("%s%.1f,%.1f" % ("M" if i == 0 else "L", x, yy) for i, (x, yy) in enumerate(pts)) + " Z"
        cv.add("<path d='%s' fill='none' stroke='%s' stroke-opacity='0.5'/>" % (ring, LINE))
        for i, (x, yy) in enumerate(pts):
            col = b.KIND_COLOR[b.TRACK_KIND[i + 1]]
            cv.add("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='1.4' stroke-opacity='0.7' stroke-dasharray='5 7'>"
                   "<animate attributeName='stroke-dashoffset' from='24' to='0' dur='%.1fs' repeatCount='indefinite'/></line>"
                   % (cx, cy, x, yy, col, 2.2 + 0.2 * i))
        cv.add("<circle cx='%.1f' cy='%.1f' r='36' fill='%s' stroke='%s' stroke-width='2' filter='url(#glow)'/>" % (cx, cy, PANEL, TEAL))
        cv.add(text("%.1f" % cx, "%.1f" % (cy + 6), "UAP", 18, INK, "middle", 800, 1))
        for i, (x, yy) in enumerate(pts):
            col = b.KIND_COLOR[b.TRACK_KIND[i + 1]]
            cv.add("<circle cx='%.1f' cy='%.1f' r='15' fill='%s' stroke='%s' stroke-width='2.4'/>" % (x, yy, BG0, col))
            cv.add(text("%.1f" % x, "%.1f" % (yy + 5), str(i + 1), FS_SMALL, INK, "middle", 700))
        y = cy + r + 50
        cv.add(text(M, y, c["kicker"], FS_SMALL, TEAL, "start", 700, 2, CW))
        y += 42
        for ln in split_long(c["title"], 32, CW, True):
            cv.add(text(M, y, ln, 32, INK, "start", 800, 0, CW))
            y += 40
        y -= 6
        for ln in split_long(" ".join(c["sub"]), 17, CW):
            cv.add(text(M, y, ln, 17, MUTED, "start", 400, 0, CW))
            y += 24
        y += 6
        for i, chip in enumerate(c["chips"]):
            chip = b.fmt(chip)
            w = text_width(chip, 14, True) + 24
            col = [GOLD, TEAL, AMBER][i]
            cv.add("<rect x='%d' y='%.1f' width='%.1f' height='36' rx='18' fill='%s' stroke='%s'/>" % (M, y, w, blend(col, BG1, 0.08), col))
            cv.add(text("%.1f" % (M + 12), "%.1f" % (y + 23), chip, 14, INK, "start", 700, 0, w - 20))
            y += 44
        return foot(cv, c["foot"], y)
    return make(c["title"], b.fmt(c["desc"]), body)


def trackmap_m(lang):
    b = bv()
    c, st = b.TRACKMAP[lang], b.STATE[lang]

    def body(cv):
        y = header(cv, c["tag"], c["title"], c["sub"])
        cv.add(text(M, y + 4, {"en": "KINDS", "ru": "ВИДЫ"}[lang], FS_SMALL, TEAL, "start", 700, 1))
        y += 4
        y = legend_rows(cv, y + 2, [("swatch", {"gold": GOLD, "teal": TEAL, "violet": VIOLET, "blue": BLUE}[cn], lab) for cn, lab in c["legend"]]) + 18
        for num, title, bdy, state in c["cards"]:
            col = b.KIND_COLOR[b.TRACK_KIND[num]]
            lab, _ = st[state]
            card = Card(CW).title(title).body(b.fmt(bdy)).gap(2).status(lab, col)
            card.draw(cv, M, y, col)
            y += card.h + 10
        return foot(cv, c["foot"], y)
    return make(c["title"], b.fmt(c["desc"]), body)


# the desktop subtitle says "left ... right"; the phone figure stacks the two, so its subtitle names them instead
CLAIM_SUB = {"en": "Claimed: README, reference or graph. Shown: what the files show",
             "ru": "Заявлено: README, референс или граф. Показано: что показывают файлы"}


def claimed_m(lang):
    b = bv()
    c, st = b.CLAIM[lang], b.STATE[lang]

    def body(cv):
        y = header(cv, c["tag"], c["title"], CLAIM_SUB[lang])
        for topic, claim, shown, state in c["rows"]:
            label, col = st[state]
            card = (Card(CW).title(topic).gap(2).kick(c["cols"][1], BLUE).body(b.fmt(claim)).gap(4)
                    .kick(c["cols"][2], col).body(b.fmt(shown), INK).gap(4).status(label, col))
            card.draw(cv, M, y, col)
            y += card.h + 10
        return foot(cv, c["foot"], y)
    return make(c["title"], b.claimed_desc(lang), body)


def matrix_m(lang, title, sub, tag, desc, heads, rows, foot_lines, summary_col):
    """Portrait matrix: one card per row; the three percipient cells side by side under the row label."""
    b = bv()

    def body(cv):
        y = header(cv, tag, title, sub)
        for ln in split_long("%s · %s" % (heads[0], heads[1]), FS_SMALL, CW, True):
            cv.add(text(M, y, ln, FS_SMALL, MUTED, "start", 700, 0, CW))
            y += 22
        cw = (CW - 2 * 8) / 3
        for k in range(3):
            cv.add(text("%.1f" % (M + k * (cw + 8) + cw / 2), y + 4, "P%d" % (k + 1), FS_SMALL + 1, TEAL, "middle", 700))
        y += 16
        for label, cells, summ, scol in rows:
            lines = split_long(label, 15, CW, True)
            for ln in lines:
                y += 22
                cv.add(text(M, y, ln, 15, INK, "start", 700, 0, CW))
            y += 10
            for k, kind in enumerate(cells):
                word = b.CELL[kind][0] if lang == "en" else b.CELL_RU[kind]
                col, glyph = b.CELL[kind][1], b.CELL[kind][2]
                x = M + k * (cw + 8)
                cv.add("<rect x='%.1f' y='%.1f' width='%.1f' height='38' rx='8' fill='%s' stroke='%s'/>" % (x, y, cw, blend(col), col))
                kd = GLYPHS[glyph]
                wd = text_width(word, FS_SMALL, True) + 16
                x0 = x + (cw - wd) / 2
                cv.add(shape(kd, x0, y + 24, col))
                cv.add(text("%.1f" % (x0 + 16), y + 24, word, FS_SMALL, INK, "start", 700, 0, cw - 8))
            y += 44
            cv.add("<rect x='%d' y='%.1f' width='%d' height='32' rx='8' fill='%s' stroke='%s'/>" % (M, y, CW, blend(scol), scol))
            cv.add(text(M + 12, "%.1f" % (y + 21), summ, FS_SMALL, INK, "start", 700, 0, CW - 20))
            y += 40
        return foot(cv, foot_lines, y)
    return make(title, desc, body)


def blinding_m(lang):
    b = bv()
    c = b.BLIND[lang]

    def body(cv):
        y = header(cv, c["tag"], c["title"], c["sub"])
        xs, ws = [68, 172, 270, 364], [104, 76, 76, 76]
        cols = [TEAL, GOLD, AMBER, AMBER]
        top = y
        for x, w, name, col in zip(xs, ws, c["lanes"], cols):
            cv.add("<rect x='%.1f' y='%.1f' width='%d' height='36' rx='10' fill='%s' stroke='%s' stroke-width='1.6'/>" % (x - w / 2, top, w, PANEL, col))
            cv.add(text(x, "%.1f" % (top + 23), name, FS_SMALL, INK, "middle", 700, 0, w - 8))
        y0 = top + 36
        y = y0 + 40
        rows_y = []
        for a, bb, label in c["steps"]:
            rows_y.append(y)
            y += 52
        y1 = y - 22
        for x in xs:
            cv.add("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='1.4' stroke-dasharray='3 6' stroke-opacity='0.8'/>" % (x, y0 + 2, x, y1, LINE))
        for (a, bb, label), yy in zip(c["steps"], rows_y):
            xa, xb = xs[a], xs[bb]
            sgn = 1 if xb > xa else -1
            col = TEAL if a == 0 else GOLD
            arrow_path(cv, [(xa + sgn * 4, yy), (xb - sgn * 4, yy)], col)
            mid = (xa + xb) / 2
            wl = text_width(label, FS_SMALL, True)
            mid = min(max(mid, M + wl / 2), W - M - wl / 2)
            cv.add(text("%.1f" % mid, "%.1f" % (yy - 9), label, FS_SMALL, INK, "middle", 600, 0, CW))
        y = y1 + 18
        for k in (1, 2, 3):
            word, col, why = c["notes"][k]
            card = Card(CW).title(c["lanes"][k], 14).status(word, col).body(why)
            card.draw(cv, M, y, col)
            y += card.h + 10
        return foot(cv, c["foot"], y)
    return make(c["title"], c["desc"], body)


def aicontrol_m(lang):
    b = bv()
    c, F = b.AI[lang], b.F

    def body(cv):
        y = header(cv, c["tag"], c["title"], c["sub"])
        x0, x1 = M + 10, W - M - 12
        sx = lambda v: x0 + (x1 - x0) * v
        mean, sd = float(F["fossil_mean"]), float(F["fossil_std"])
        band = split_long(b.fmt(c["band"]), FS_SMALL, CW, True)
        for ln in band:
            y += LH
            cv.add(text(M, "%.1f" % y, ln, FS_SMALL, GOLD, "start", 600, 0, CW))
        y += 14
        lh = 100
        top = y
        cv.add("<rect x='%.1f' y='%.1f' width='%.1f' height='%d' fill='%s' stroke='%s' stroke-opacity='0.6'/>"
               % (sx(mean - sd), top, sx(mean + sd) - sx(mean - sd), 5 * lh, blend(GOLD, BG1, 0.10), GOLD))
        scores = b.control_scores()
        lane = {"A": 2, "B": 3, "C": 4}
        for i, name in enumerate(c["lanes"]):
            ly = top + i * lh
            cv.add(text(M, "%.1f" % (ly + 18), name, FS_SMALL, INK, "start", 700, 0, CW))
            cv.add("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-width='1' stroke-opacity='0.7'/>" % (x0, ly + 52, x1, ly + 52, LINE))
        # control dots with labels on tiers that never collide
        placed = {}
        for ident, grp, v in sorted(scores, key=lambda s: s[2]):
            li = lane[ident[0]]
            ly = top + li * lh + 52
            col = {"A": TEAL, "B": VIOLET, "C": MUTED}[ident[0]]
            cv.add("<circle cx='%.1f' cy='%.1f' r='6' fill='%s' stroke='%s' stroke-width='2'/>" % (sx(v), ly, BG0, col))
            wl = text_width(ident, FS_SMALL, True) + 4
            for tier, dy in enumerate((-13, 24, 41)):
                spans = placed.setdefault((li, tier), [])
                xa, xb = sx(v) - wl / 2, sx(v) + wl / 2
                if all(xb < s0 or xa > s1 for s0, s1 in spans):
                    spans.append((xa, xb))
                    cv.add(text("%.1f" % min(max(sx(v), M + wl / 2), W - M - wl / 2), "%.1f" % (ly + dy), ident, FS_SMALL, INK, "middle", 600))
                    break
            else:
                raise SystemExit("no free tier for label %s" % ident)
        for li, v, mark in ((0, float(F["score_crop"]), c["marks"][0]), (1, float(F["score_full4"]), c["marks"][1])):
            ly = top + li * lh + 52
            cv.add("<path d='M%.1f %.1f l8 8 l-8 8 l-8 -8 z' fill='%s' stroke='%s' stroke-width='2'/>" % (sx(v), ly - 8, GOLD, GOLD))
            for k, ln in enumerate(split_long(b.fmt(mark), FS_SMALL, CW, True)):
                cv.add(text(W - M, "%.1f" % (ly + 26 + k * LH), ln, FS_SMALL, INK, "end", 700, 0, CW))
        ya = top + 5 * lh
        for v in (0, 0.25, 0.5, 0.75, 1.0):
            cv.add("<line x1='%.1f' y1='%.1f' x2='%.1f' y2='%.1f' stroke='%s' stroke-opacity='0.6'/>" % (sx(v), ya, sx(v), ya + 6, MUTED))
            cv.add(text("%.1f" % sx(v), "%.1f" % (ya + 22), "%g" % v, FS_SMALL, MUTED, "middle"))
        return foot(cv, c["foot"], ya + 30)
    return make(c["title"], b.fmt(c["desc"]), body)


def timeline_m(lang):
    b = bv()
    title, sub, items, ext, desc = b.timeline_data(lang)
    tag = {"en": "TIMELINE", "ru": "ХРОНОЛОГИЯ"}[lang]

    def body(cv):
        y = header(cv, tag, title, sub)
        cv.add(text(M, y + 4, {"en": "THIS STUDY, 2026 (to scale)", "ru": "ЭТО ИССЛЕДОВАНИЕ, 2026 (в масштабе)"}[lang], FS_SMALL, TEAL, "start", 700, 0, CW))
        d0, d1 = date(2026, 4, 1), date(2026, 7, 18)
        ax, ya, L = 62, y + 34, 720
        ypos = lambda s: ya + L * (date.fromisoformat(s) - d0).days / (d1 - d0).days
        cv.add("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s' stroke-width='2.4'/>" % (ax, ya - 12, ax, ya + L + 12, LINE))
        for mth in (4, 5, 6, 7):
            yy = ypos("2026-%02d-01" % mth)
            cv.add("<line x1='%d' y1='%.1f' x2='%d' y2='%.1f' stroke='%s'/>" % (ax - 6, yy, ax + 6, yy, MUTED))
            cv.add(text(ax - 12, "%.1f" % (yy + 5), ({4: "Apr", 5: "May", 6: "Jun", 7: "Jul"} if lang == "en" else {4: "апр", 5: "май", 6: "июн", 7: "июл"})[mth], FS_SMALL, MUTED, "end"))
        lx, prev = ax + 34, ya - 40
        for i, (d, t, f, n) in enumerate(items):
            col = TEAL if i < 5 else GOLD
            py = ypos(d)
            lines = split_long(t, FS_SMALL, W - M - lx)
            hh = LH + LH * len(lines)
            top = max(py - 14, prev + 8)
            cv.add("<path d='M%d %.1f L%d %.1f L%d %.1f' fill='none' stroke='%s' stroke-opacity='0.8'/>" % (ax + 7, py, ax + 18, top + 9, lx - 6, top + 9, LINE))
            cv.add("<circle cx='%d' cy='%.1f' r='6' fill='%s' stroke='%s' stroke-width='2'/>" % (ax, py, BG0, col))
            cv.add(text(lx, "%.1f" % (top + 14), d, FS_SMALL, col, "start", 700, 0, W - M - lx))
            for k, ln in enumerate(lines):
                cv.add(text(lx, "%.1f" % (top + 14 + LH * (k + 1)), ln, FS_SMALL, INK, "start", 400, 0, W - M - lx))
            prev = top + hh
        if prev > ya + L + 30:
            raise SystemExit("timeline labels run past the axis")
        y = ya + L + 50
        cv.add(text(M, y, {"en": "DATES THE ARCHIVES RECORD (not to scale)", "ru": "ДАТЫ, ЗАПИСАННЫЕ АРХИВАМИ (не в масштабе)"}[lang], FS_SMALL, VIOLET, "start", 700, 0, CW))
        y += 14
        bw = (CW - 10) / 2
        cards = [Card(bw).title(d).body(t) for d, t, f, n in ext]
        for r in range(2):
            hh = max(cards[2 * r].h, cards[2 * r + 1].h)
            for k in range(2):
                cards[2 * r + k].draw(cv, M + k * (bw + 10), y, VIOLET, h=hh)
            y += hh + 10
        return foot(cv, {"en": "Upper-lane dates are taken from the cited reports; the FBI date is from a single-author recap.",
                         "ru": "Даты верхней полосы взяты из указанных отчётов; дата ФБР из пересказа одного автора."}[lang], y)
    return make(title, desc, body)


def ecosystem_m(lang):
    b = bv()
    c = b.ECO[lang]

    def body(cv):
        y = header(cv, c["tag"], c["title"], c["sub"])
        prev = None
        for i, name in enumerate(c["loop"]):
            col = AMBER if i in (2, 3, 4) else TEAL
            card = Card(CW - 60, pad=10).title(name)
            if prev is not None:
                arrow_path(cv, [(W / 2, prev + 2), (W / 2, y - 3)], GREEN if i < 2 else AMBER, dashed=i >= 2)
            card.draw(cv, M + 30, y, col)
            prev = y + card.h
            y += card.h + 30
        y -= 30
        y = foot(cv, c["loop_note"], y + 6) + 18
        card = Card(CW).title(c["sib"][0], 16)
        for ln in c["sib"][1]:
            card.body(ln)
        card.draw(cv, M, y, BLUE)
        y += card.h + 12
        card = Card(CW).title(c["graph"][0], 16)
        for ln in c["graph"][1] + [c["graph_note"]]:
            card.body(ln)
        card.draw(cv, M, y, AMBER)
        y += card.h
        y = legend_rows(cv, y + 4, [(k, col, t) for k, col, t in c["legend"]])
        return foot(cv, {"en": "Source: README (loop, siblings), graph/uap_kumu.json (outreach nodes or-doe, or-stanford, or-nci, or-cortical; inst-boeing).",
                         "ru": "Источник: README (контур, родственные), graph/uap_kumu.json (узлы or-doe, or-stanford, or-nci, or-cortical; inst-boeing)."}[lang], y + 6)
    return make(c["title"], c["desc"], body)


def build_visual_twins():
    b = bv()
    for lang in ("en", "ru"):
        out("guide/assets/banner/hero-banner.%s.svg" % lang, lang, banner_m(lang))
        out("guide/assets/diagrams/tracks-map.%s.svg" % lang, lang, trackmap_m(lang))
        out("guide/assets/diagrams/claimed-vs-shown.%s.svg" % lang, lang, claimed_m(lang))
        out("guide/assets/diagrams/ecp-agreement.%s.svg" % lang, lang, b.agreement(lang, draw=matrix_m))
        out("guide/assets/diagrams/ecp-validation.%s.svg" % lang, lang, b.validation(lang, draw=matrix_m))
        out("guide/assets/diagrams/blinding-sequence.%s.svg" % lang, lang, blinding_m(lang))
        out("guide/assets/diagrams/ai-control.%s.svg" % lang, lang, aicontrol_m(lang))
        out("guide/assets/diagrams/timeline.%s.svg" % lang, lang, timeline_m(lang))
        out("guide/assets/diagrams/ecosystem-claims.%s.svg" % lang, lang, ecosystem_m(lang))


# --- build_diagrams twins: grid engine -------------------------------------------------------
EDGE = {  # same styles as tools/build_diagrams.py EDGE_STYLE: (colour, dashed, width)
    "s": (BLUE, False, 2), "t": (TEAL, False, 3.5), "d": (VIOLET, True, 2), "p": (MUTED, False, 1.6),
    "r": (AMBER, True, 2.6), "rt": (AMBER, False, 3.5), "bt": (BLUE, False, 3.5), "gt": (GREEN, False, 3.5),
}
LINK_NOTE = {"en": "arrow row inside a card: link to the card it names", "ru": "строка со стрелкой в карточке: связь с названной карточкой"}
GUTTER = 7


def draw_mobile(spec, mob, lang):
    """Portrait drawing of a build_diagrams spec. `mob`: ncol, pos {id: (col, row, span)}, optional sections
    [(label_en, label_ru, colour, [ids])], gap (column gap), margin, pad."""
    t = spec["text"][lang]
    nodes, kinds = spec["nodes"], spec["kinds"]
    ncol, pos = mob["ncol"], mob["pos"]
    marg, gcol, pad = mob.get("margin", 30), mob.get("gap", 14), mob.get("pad", 10)
    colw = (W - 2 * marg - (ncol - 1) * gcol) / ncol
    if set(pos) != set(nodes):
        raise SystemExit("phone layout must place every node: %s" % sorted(set(nodes) ^ set(pos)))

    def xw(i):
        c, r, span = (pos[i] + (1,))[:3]
        return marg + c * (colw + gcol), span * colw + (span - 1) * gcol
    row_of = {i: pos[i][1] for i in nodes}
    rows = sorted(set(row_of.values()))
    in_row = {r: sorted([i for i in nodes if row_of[i] == r], key=lambda i: xw(i)[0]) for r in rows}
    # edges: drop duplicates, merge anti-parallel pairs (as build_diagrams.layout does)
    es, seen = [], set()
    for a, b_, sty, *lab in spec["edges"]:
        if (a, b_) in seen:
            continue
        seen.add((a, b_))
        if (b_, a) in seen:
            for e in es:
                if (e["a"], e["b"]) == (b_, a):
                    e["both"] = True
            continue
        es.append({"a": a, "b": b_, "s": sty, "lab": lab[0][lang] if lab else None, "both": False})

    def blocked(a, b_):
        ra, rb = sorted((row_of[a], row_of[b_]))
        xa, wa = xw(a)
        xb, wb = xw(b_)
        lo, hi = min(xa + wa / 2, xb + wb / 2) - 12, max(xa + wa / 2, xb + wb / 2) + 12
        for r in rows:
            if ra < r < rb:
                for n in in_row[r]:
                    x, w = xw(n)
                    if x < hi and x + w > lo:
                        return True
        return False

    def edge_of_row(i, side):
        r = in_row[row_of[i]]
        return r[0] == i if side == "l" else r[-1] == i
    # classify
    gap_labels = {}
    for e in es:
        a, b_ = e["a"], e["b"]
        ra, rb = row_of[a], row_of[b_]
        if ra == rb:
            r = in_row[ra]
            ka, kb = r.index(a), r.index(b_)
            e["route"] = "h" if abs(ka - kb) == 1 and not e["lab"] else "list"
        elif not blocked(a, b_) and (not e["lab"] or rows.index(max(ra, rb)) - rows.index(min(ra, rb)) == 1):
            e["route"] = "v"
        elif not e["lab"] and edge_of_row(a, "l") and edge_of_row(b_, "l"):
            e["route"] = "gl"
        elif not e["lab"] and edge_of_row(a, "r") and edge_of_row(b_, "r"):
            e["route"] = "gr"
        else:
            e["route"] = "list"
    # attachment x on the facing sides, spread when several edges share a side
    ports = {}
    for e in es:
        if e["route"] != "v":
            continue
        down = row_of[e["b"]] > row_of[e["a"]]
        ports.setdefault((e["a"], "b" if down else "t"), []).append((e, "a", e["b"]))
        ports.setdefault((e["b"], "t" if down else "b"), []).append((e, "b", e["a"]))
    for (n, side), lst in ports.items():
        x, w = xw(n)
        lst.sort(key=lambda it: xw(it[2])[0] + xw(it[2])[1] / 2)
        k = len(lst)
        for j, (e, end, other) in enumerate(lst):
            e["x" + end] = x + w / 2 if k == 1 else x + w * (0.25 + 0.5 * j / (k - 1))
    # labels on drawn edges: one gap each, no two overlapping, else the edge is written in the card
    for e in es:
        if e["route"] == "v" and e["lab"]:
            g = min(row_of[e["a"]], row_of[e["b"]])
            wl = max(text_width(l, FS_SMALL, True) for l in e["lab"]) + 12
            mx = (e["xa"] + e["xb"]) / 2
            mx = min(max(mx, wl / 2 + 2), W - wl / 2 - 2)
            span = (mx - wl / 2 - 4, mx + wl / 2 + 4)
            if any(not (span[1] < s0 or span[0] > s1) for s0, s1 in gap_labels.get(g, [])):
                e["route"] = "list"
                continue
            gap_labels.setdefault(g, []).append(span)
            e["lx"] = mx
    # cards
    cards = {}
    for i in nodes:
        n = nodes[i]
        col, st = kinds[n["k"]]
        st = n.get("st", {}).get(lang, st[lang]) if st else None
        x, w = xw(i)
        cd = Card(w, pad=pad, title_size=15 if w > 200 else 14 if w > 150 else 13).title(n[lang][0])
        for ln in n[lang][1:]:
            cd.body(ln)
        if st:
            cd.gap(2).status(st, col)
        listed = [e for e in es if e["a"] == i and e["route"] == "list"]
        if listed:
            cd.gap(4)
        for e in listed:
            tgt = nodes[e["b"]][lang][0]
            cd.link(e["s"], (" ".join(e["lab"]) + ": " if e["lab"] else "") + tgt, e["both"])
        cards[i] = (cd, col)
    # rows and gaps (sections add a heading before their first row and padding after the last)
    sections = mob.get("sections", [])
    first = {min(row_of[m] for m in mem): (le, lr, c_) for le, lr, c_, mem in sections}
    last = {max(row_of[m] for m in mem) for _, _, _, mem in sections}

    def body(cv):
        y = header(cv, t["tag"], t["title"], t["sub"]) + 4
        top, rh = {}, {}
        for k, r in enumerate(rows):
            if r in first:
                y += 40
            top[r] = y
            rh[r] = max(cards[i][0].h for i in in_row[r])
            y += rh[r]
            gapp = 34
            if r in gap_labels:
                gapp = max(gapp, max(17 * len(e["lab"]) + 6 for e in es if e.get("lx") is not None and min(row_of[e["a"]], row_of[e["b"]]) == r) + 26)
            if r in last:
                gapp += 12
            y += gapp
        y -= 34
        rect = {}
        for i in nodes:
            x, w = xw(i)
            r = row_of[i]
            hh = cards[i][0].h
            rect[i] = (x, top[r] + (rh[r] - hh) / 2, w, hh)
        for le, lr, colr, mem in sections:
            rs = [rect[m] for m in mem]
            x0, y0 = min(r[0] for r in rs) - 10, min(r[1] for r in rs) - 36
            x1, y1 = max(r[0] + r[2] for r in rs) + 10, max(r[1] + r[3] for r in rs) + 10
            cv.add("<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='14' fill='%s' stroke='%s' stroke-opacity='0.8'/>"
                   % (x0, y0, x1 - x0, y1 - y0, blend(colr, BG1, 0.06), colr))
            cv.add(text("%.1f" % (x0 + 12), "%.1f" % (y0 + 22), le if lang == "en" else lr, FS_SMALL, colr, "start", 800, 0.6, x1 - x0 - 24))
        lanes = {"l": [], "r": []}
        labels = []
        for e in es:
            col, dashed, wd = EDGE[e["s"]]
            ra, rb = rect[e["a"]], rect[e["b"]]
            head = e["s"] != "p"
            if e["route"] == "v":
                down = rb[1] > ra[1]
                ya = ra[1] + ra[3] if down else ra[1]
                yb = rb[1] if down else rb[1] + rb[3]
                pts = [(e["xa"], ya + (1 if down else -1)), (e["xb"], yb + (-3 if down else 3))]
                arrow_path(cv, pts, col, dashed, wd, head, e["both"] and head, curve=True)
                if e.get("lx") is not None:
                    labels.append((e["lx"], (ya + yb) / 2, e["lab"]))
            elif e["route"] == "h":
                right = rb[0] > ra[0]
                yy = max(ra[1], rb[1]) + min(ra[3], rb[3]) / 2
                xa = ra[0] + ra[2] if right else ra[0]
                xb = rb[0] if right else rb[0] + rb[2]
                pts = [(xa + (1 if right else -1), yy), (xb + (-3 if right else 3), yy)]
                arrow_path(cv, pts, col, dashed, wd, head, e["both"] and head)
            elif e["route"] in ("gl", "gr"):
                side = e["route"][1]
                into = [f for f in es if f.get("route") == e["route"] and f["b"] == e["b"] and f["s"] == e["s"]]
                key = ("to", e["b"], e["s"]) if len(into) > 1 else (e["a"], e["s"])
                if key not in lanes[side]:
                    lanes[side].append(key)
                k = lanes[side].index(key)
                if k > 2:
                    raise SystemExit("more than three gutter lanes on one side: %s" % (key,))
                gx = marg - GUTTER * (k + 1) if side == "l" else W - marg + GUTTER * (k + 1)
                xa = ra[0] if side == "l" else ra[0] + ra[2]
                xb = rb[0] if side == "l" else rb[0] + rb[2]
                ya_, yb_ = ra[1] + ra[3] / 2, rb[1] + rb[3] / 2
                pts = [(xa, ya_), (gx, ya_), (gx, yb_), (xb + (-3 if side == "l" else 3), yb_)]
                arrow_path(cv, pts, col, dashed, min(wd, 2.6), head)
        for lx, ly, lines in labels:
            label_box(cv, lx, ly, lines)
        for i in nodes:
            cd, col = cards[i]
            x, yy, w, hh = rect[i]
            cd.draw(cv, x, yy, col)
        y += 6
        leg = list(spec["legend"])
        if any(e["route"] == "list" for e in es):
            leg.append(("plain", INK, LINK_NOTE))
        y = legend_rows(cv, y, [(k, c_, lab) for k, c_, lab in leg], lang)
        return foot(cv, t["foot"], y + 8)
    return make(t["title"], t["desc"], body), es


# phone layouts: (column, row[, span]) in a grid of `ncol` columns
MOBILE = {
    "overview-pipeline": dict(ncol=2, pos={
        "A": (0, 0, 2), "B": (0, 1), "C": (1, 1), "G": (0, 2), "H": (1, 2), "D": (1, 3), "E": (1, 4),
        "F": (1, 5), "I": (1, 6), "J": (0, 7, 2)}),
    "evidence-flow": dict(ncol=2, pos={"A": (0.5, 0), "B": (0, 1), "F": (1, 1), "C": (0.5, 2), "D": (0.5, 3), "E": (0.5, 4)}),
    "ai-pipeline": dict(ncol=3, pad=5, margin=16, gap=8, pos={"A": (0.5, 0, 2), "B": (0.5, 1, 2), "C": (0, 2), "D": (1, 2), "E": (2, 2),
                                            "F": (0, 3), "G": (0, 4, 3)}),
    "timeline-flow": dict(ncol=2, pos={"A": (0, 0), "B": (1, 0), "C": (0, 1), "D": (1, 1), "E": (0, 2), "F": (1, 2)}),
    "s4-contractor-bridge": dict(ncol=3, pad=5, margin=16, gap=8, pos={
        "CT2": (0.5, 0, 2), "KLAS": (0, 1), "LZRTAPE": (1, 1), "JRE": (2, 1), "EGNG": (0, 2, 2), "HYP1": (0, 3, 3),
        "URS": (0, 4, 2), "CT7": (2, 4), "AECOM": (0, 5, 2), "AMTM": (0, 6), "HYP2": (1, 6, 2)}),
    "fuel-loop": dict(ncol=2, pos={
        "THESIS": (0, 0, 2), "LAZAR": (0.5, 1), "S4R": (0, 2), "EGNG": (1, 2), "MC": (0, 3), "URS": (1, 3),
        "PHYS": (0, 4), "AECOM": (1, 4), "JINR": (0, 5), "AMTM": (1, 5), "LLNL": (0, 6), "LLNS": (1, 6)}),
    "detective-board": dict(ncol=2, pos={
        "KG": (0, 0), "BL": (0, 1), "S4": (0, 2), "C1": (1, 2), "O1": (0, 3), "O2": (1, 3),
        "YO": (0, 4), "LLNL": (1, 4), "DUBNA": (0, 5), "E1": (1, 5), "E2": (0, 6), "E3": (1, 7),
        "GSI": (0, 8), "RES": (1, 8), "E6": (0, 9), "DB": (0.5, 10), "ASRP": (0, 11), "RC": (1, 11),
        "E4": (0, 12), "E5": (1, 12), "O3": (0, 13, 2)}),
    "validation-pipeline": dict(ncol=2, pos={
        "S1": (0, 0), "S2": (1, 0), "S3": (0, 1), "S4": (1, 1), "S5": (0, 2), "S6": (1, 2), "S7": (0.5, 3),
        "G": (0.5, 4), "R1": (0, 5), "R2": (1, 5), "R3": (0, 6), "R4": (1, 6), "R5": (0.5, 7), "NEW": (0.5, 8),
        "ER1": (0, 9), "ER2": (1, 9), "ER3": (0.5, 10)}),
    "cluster-map": dict(ncol=2, pos={
        "LANL": (0, 0, 2), "P1": (0, 1), "P2": (1, 1), "JPL": (0, 2, 2), "P3": (0, 3), "P4": (1, 3), "P5": (0, 4),
        "AFRL": (0, 5, 2), "P6": (0, 6), "MIT": (0, 7, 2), "P7": (0, 8), "CALTECH": (0, 9, 2), "P8": (0, 10),
        "KCNSC": (0, 11, 2), "P9": (0, 12), "IFES": (0, 13, 2), "P10": (0, 14), "NOVA": (0, 15, 2), "P11": (0, 16)}),
    "uap-taxonomy": dict(ncol=6, pos={  # an outline: each category, then what maps onto it, indented
        "ROOT": (0, 0, 6), "C1": (0, 1, 5), "L": (1, 2, 5), "DUBNA": (1, 3, 5), "C2": (0, 4, 5), "CH1": (1, 5, 5),
        "C3": (0, 6, 5), "CH2": (1, 7, 5), "ECP": (1, 8, 5)}),
}
MOBILE["cross-archive-links"] = dict(ncol=2, margin=18, pos={
    "L1": (0.5, 0), "L2": (0, 1), "L3": (1, 1), "L4": (0, 2), "L5": (1, 2),
    "C4": (0.5, 3), "C1": (0.5, 4), "C2": (0, 5), "C3": (1, 5),
    "D3": (0.5, 6), "D1": (0.5, 7), "D2": (0, 8), "D4": (1, 8), "D5": (0.5, 9),
    "P1": (0, 10, 2), "P2": (0, 11, 2), "P3": (0, 12, 2), "P4": (0, 13, 2), "P5": (0, 14, 2), "P6": (0, 15, 2), "P7": (0, 16, 2),
    "P8": (0, 17, 2), "P9": (0, 18, 2),
    "G1": (0.5, 19), "G2": (0, 20), "G3": (1, 20), "G4": (0, 21), "G5": (1, 21),
    "T1": (0, 22, 2), "T2": (0, 23, 2), "T3": (0, 24, 2), "T4": (0, 25, 2), "T5": (0, 26, 2)},
    sections=[("Lazar archive", "Архив Лазара", AMBER, ["L1", "L2", "L3", "L4", "L5"]),
              ("Chernobrov archive", "Архив Черноброва", GOLD, ["C1", "C2", "C3", "C4"]),
              ("Dubna archive", "Архив Дубны", BLUE, ["D1", "D2", "D3", "D4", "D5"]),
              ("PURSUE archive R01 + R02", "Архив PURSUE R01 + R02", GREEN, ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9"]),
              ("Gershtein archive", "Архив Герштейна", TEAL, ["G1", "G2", "G3", "G4", "G5"])])


def build_diagram_twins(slugs=None):
    import build_diagrams
    for slug, spec in build_diagrams.SPECS.items():
        if slugs and slug not in slugs:
            continue
        for lang in ("en", "ru"):
            svg, _ = draw_mobile(spec, MOBILE[slug], lang)
            write("guide/assets/diagrams/%s-mobile.%s.svg" % (slug, lang), svg)


def main():
    build_visual_twins()
    build_diagram_twins(sys.argv[1:] or None)


if __name__ == "__main__":
    main()
