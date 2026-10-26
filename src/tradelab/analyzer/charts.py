"""CHARTS (docs/REPORTS.md): results/charts/<family>_equity.svg and <family>_hours.svg, in the panel's dark style
(docs/FRONTEND.md tokens). SVG, not PNG: GitHub shows it in the reports, and it needs no plotting library.

  equity   cumulative R per variant, trade by trade; the best variant in the accent, the others muted, each
           labelled at its line end (identity never by colour alone); hover a line end for its numbers
  hours    E per entry hour (UTC) x weekday: gain / loss by sign on a neutral cell, stronger with |E|, empty
           below 3 trades; every cell has a hover title (E, N)
"""
from __future__ import annotations

from html import escape
from pathlib import Path

SURFACE, GRID, TEXT, TEXT2, MUTED = "#1C191C", "#272225", "#E6DFDC", "#BDB3AF", "#948A87"
ACCENT, GAIN, LOSS, CELL0 = "#D9826F", "#33A690", "#9C7BC9", "#2E292C"
FONT = "font-family='Inter,Segoe UI,Arial,sans-serif'"
WD = ("Mon", "Tue", "Wed", "Thu", "Fri")
MIN_CELL = 3


def _svg(w: int, h: int, title: str, body: list[str]) -> str:
    return "\n".join([f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' {FONT}>",
                      f"<title>{escape(title)}</title>", f"<rect width='{w}' height='{h}' rx='8' fill='{SURFACE}'/>",
                      f"<text x='16' y='24' font-size='13' fill='{TEXT}'>{escape(title)}</text>", *body, "</svg>"]) + "\n"


def equity(fam: str, curves: dict[str, list[float]]) -> str | None:
    """`curves` = {variant: [R per trade, in time order]}."""
    curves = {v: rs for v, rs in curves.items() if rs}
    if not curves:
        return None
    w, h, l, r, t, b = 640, 260, 44, 110, 40, 28
    cums = {}
    for v, rs in curves.items():
        c, out = 0.0, [0.0]
        for x in rs:
            c += x
            out.append(c)
        cums[v] = out
    n = max(len(c) for c in cums.values()) - 1
    lo, hi = min(min(c) for c in cums.values()), max(max(c) for c in cums.values())
    lo, hi = min(lo, 0.0), max(hi, 0.0)
    if hi - lo < 1e-9:
        hi = lo + 1
    x = lambda i: l + (w - l - r) * i / max(n, 1)                      # noqa: E731
    y = lambda v: t + (h - t - b) * (hi - v) / (hi - lo)                # noqa: E731
    body = [f"<line x1='{l}' x2='{w - r}' y1='{y(0):.1f}' y2='{y(0):.1f}' stroke='{GRID}' stroke-width='1'/>",
            f"<text x='{l - 6}' y='{y(0) + 4:.1f}' font-size='10' fill='{MUTED}' text-anchor='end'>0R</text>",
            f"<text x='{l - 6}' y='{y(hi) + 4:.1f}' font-size='10' fill='{MUTED}' text-anchor='end'>{hi:+.0f}</text>",
            f"<text x='{l - 6}' y='{y(lo) + 4:.1f}' font-size='10' fill='{MUTED}' text-anchor='end'>{lo:+.0f}</text>",
            f"<text x='{w - r}' y='{h - 8}' font-size='10' fill='{MUTED}' text-anchor='end'>trades → {n}</text>"]
    best = max(cums, key=lambda v: cums[v][-1])
    ends = []
    for v in sorted(cums, key=lambda v: v == best):                     # the highlight is drawn last, on top
        c = cums[v]
        pts = " ".join(f"{x(i):.1f},{y(val):.1f}" for i, val in enumerate(c))
        col = ACCENT if v == best else MUTED
        body.append(f"<polyline points='{pts}' fill='none' stroke='{col}' stroke-width='2' stroke-linejoin='round' "
                    f"stroke-linecap='round'><title>{escape(v)}: {c[-1]:+.1f}R over {len(c) - 1} trades</title></polyline>")
        ends.append((y(c[-1]), x(len(c) - 1), v, c[-1], col))
    last = -99.0
    for y0, xx, v, val, col in sorted(ends):                            # labels at the line ends, never overlapping
        yy = max(y0, last + 13)
        last = yy
        body.append(f"<circle cx='{xx:.1f}' cy='{y0:.1f}' r='4' fill='{col}' stroke='{SURFACE}' stroke-width='2'/>")
        body.append(f"<text x='{w - r + 8}' y='{yy + 4:.1f}' font-size='11' fill='{TEXT2}'>{escape(v)} {val:+.1f}R</text>")
    return _svg(w, h, f"{fam}: cumulative R per variant (live)", body)


def hours(fam: str, trades: list[dict]) -> str | None:
    """E per entry hour (UTC) x weekday of the family's live trades."""
    cells: dict[tuple[int, int], list[float]] = {}
    for tr in trades:
        wd = tr["t_in"].weekday()
        if wd < 5:
            cells.setdefault((wd, tr["t_in"].hour), []).append(tr["r"])
    if not cells:
        return None
    cw, ch, l, t = 22, 22, 44, 44
    w, h = l + 24 * cw + 16, t + 5 * ch + 34
    body = []
    for hr in range(0, 24, 3):
        body.append(f"<text x='{l + hr * cw + cw / 2:.0f}' y='{t - 6}' font-size='10' fill='{MUTED}' "
                    f"text-anchor='middle'>{hr:02d}</text>")
    for d in range(5):
        body.append(f"<text x='{l - 8}' y='{t + d * ch + 15}' font-size='10' fill='{MUTED}' text-anchor='end'>{WD[d]}</text>")
        for hr in range(24):
            rs = cells.get((d, hr)) or []
            fill, op = CELL0, 1.0
            if len(rs) >= MIN_CELL:
                e = sum(rs) / len(rs)
                fill, op = (GAIN if e > 0 else LOSS), round(0.25 + 0.75 * min(abs(e), 1.0), 2)
            tip = f"{WD[d]} {hr:02d}h UTC: " + (f"E {sum(rs) / len(rs):+.2f}R, N {len(rs)}" if rs else "no trades")
            body.append(f"<rect x='{l + hr * cw + 1}' y='{t + d * ch + 1}' width='{cw - 2}' height='{ch - 2}' rx='3' "
                        f"fill='{fill}' fill-opacity='{op}'><title>{tip}</title></rect>")
    body.append(f"<text x='{l}' y='{h - 10}' font-size='10' fill='{MUTED}'>E per trade by entry hour (UTC): green above 0, "
                f"purple below, stronger = larger |E|; empty under {MIN_CELL} trades</text>")
    return _svg(w, h, f"{fam}: E by entry hour and weekday (live)", body)


def write(results: Path, families: dict[str, list[dict]]) -> list[str]:
    """`families` = {family: its live trades in time order}; writes both charts per family, removes its own old ones
    (`*_equity.svg`, `*_hours.svg`): other writers' charts in results/charts/ (a discovered formation's
    `<id>_shape.svg`, formations/discover.py) are left alone."""
    out = results / "charts"
    out.mkdir(parents=True, exist_ok=True)
    written = set()
    for fam, ts_ in families.items():
        curves: dict[str, list[float]] = {}
        for tr in ts_:
            curves.setdefault(tr["variant"], []).append(tr["r"])
        for name, svg in ((f"{fam}_equity.svg", equity(fam, curves)), (f"{fam}_hours.svg", hours(fam, ts_))):
            if svg:
                (out / name).write_text(svg, encoding="utf-8")
                written.add(name)
    for p in [*out.glob("*_equity.svg"), *out.glob("*_hours.svg")]:
        if p.name not in written:
            p.unlink()
    return sorted(written)
