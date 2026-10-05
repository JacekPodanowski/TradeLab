/* TradeLab charts: hand-written SVG, from docs/design/panel-reference.html (equity, daily, spark, ciBar, heatmap)
   plus the trade drawer's price chart. Elements declare themselves with data-chart="…" and get their data from
   data-src (a /api URL), data-json (a <script type="application/json"> selector) or data-* attributes.
   TLCharts.hydrate(root) renders every chart inside root; app.js calls it after each HTMX swap. */
(() => {
"use strict";
const NS = "http://www.w3.org/2000/svg";
const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
let C = null;
const colors = () => C || (C = { accent: css("--accent"), gain: css("--gain"), loss: css("--loss"), surface: css("--surface"),
  surface2: css("--surface-2"), muted: css("--muted"), text: css("--text"), text2: css("--text-2"), grid: css("--grid"), cell0: css("--cell-0") });
const MINUS = "−";
const sign = (x, d = 2) => (x >= 0 ? "+" : MINUS) + Math.abs(x).toFixed(d);
const fmtR = (x, d = 2) => sign(x, d) + "R";
const fmtUsd = x => "$" + Math.round(Math.abs(x)).toLocaleString("en-US");
const toDate = s => new Date(s.length === 10 ? s + "T00:00:00Z" : s);
const fmtD = d => d.toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" });
const fmtHM = d => d.toISOString().slice(11, 16);
const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

/* ---------------- tooltip ---------------- */
const tipEl = () => document.getElementById("tip");
function showTip(html, x, y) { const tip = tipEl(); tip.innerHTML = html; tip.hidden = false;
  const w = tip.offsetWidth, h = tip.offsetHeight; let L = x + 14, T = y + 14;
  if (L + w > innerWidth - 8) L = x - w - 14; if (T + h > innerHeight - 8) T = y - h - 14;
  tip.style.left = Math.max(8, L) + "px"; tip.style.top = Math.max(8, T) + "px"; }
const hideTip = () => { const t = tipEl(); if (t) t.hidden = true; };
const row = (k, v) => `<div class="r"><span>${k}</span><span>${v}</span></div>`;

/* ---------------- svg helpers ---------------- */
function svg(w, h) { const s = document.createElementNS(NS, "svg"); s.setAttribute("viewBox", `0 0 ${w} ${h}`); return s; }
function el(tag, attrs, parent) { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
function niceTicks(min, max, count = 4) { if (max === min) { max += 1; min -= 1; }
  const span = max - min, step0 = span / count, mag = 10 ** Math.floor(Math.log10(step0));
  const step = [1, 2, 2.5, 5, 10].map(m => m * mag).find(s => span / s <= count) || mag * 10;
  const out = []; for (let v = Math.ceil(min / step) * step; v <= max + 1e-9 * Math.abs(max || 1); v += step) out.push(+v.toFixed(10)); return out; }
/* x-axis label positions: 4 labels, or 3 on narrow charts so they never overlap */
const labelIdx = (n, from, W) => [...new Set(W < 520 ? [from, Math.round((from + n) / 2), n]
  : [from, Math.round(from + (n - from) / 3), Math.round(from + 2 * (n - from) / 3), n])];
function empty(box, msg) { box.innerHTML = `<div class="empty-state">${esc(msg)}</div>`; }

/* ---------------- equity line ---------------- */
function equity(box, data) {
  box.innerHTML = ""; const c = colors();
  if (!data || !data.length) return empty(box, "No equity data yet.");
  const base = data[0].cum_r - data[0].day_r;
  const pts = [{ d: null, cum: 0 }, ...data.map(p => ({ d: toDate(p.date), r: p.day_r, cum: p.cum_r - base, eq: p.equity }))];
  const W = Math.max(320, box.clientWidth), H = 300, m = { l: 48, r: 64, t: 14, b: 28 };
  const BH = 64, GAP = 12, LB = H - m.b - BH - GAP;             /* the daily bars' strip under the line (owner, 2026-10-05) */
  const ys = pts.map(p => p.cum), lo = Math.min(0, ...ys), hi = Math.max(...ys);
  const ticks = niceTicks(lo, hi, 4), y0 = Math.min(lo, ticks[0]), y1 = Math.max(hi, ticks[ticks.length - 1]);
  const n = pts.length - 1;
  const X = i => m.l + (i / n) * (W - m.l - m.r), Y = v => m.t + (1 - (v - y0) / (y1 - y0)) * (LB - m.t);
  const s = svg(W, H); box.appendChild(s);
  const g = el("g", { class: "axis" }, s);
  ticks.forEach(t => { el("line", { x1: m.l, x2: W - m.r, y1: Y(t), y2: Y(t), class: t === 0 ? "zero" : "gridline" }, g);
    const tx = el("text", { x: m.l - 8, y: Y(t) + 4, "text-anchor": "end" }, g); tx.textContent = (t > 0 ? "+" : t < 0 ? MINUS : "") + Math.abs(t) + "R"; });
  labelIdx(n, 1, W).forEach(i => { const tx = el("text", { x: X(i), y: H - 8, "text-anchor": i === n ? "end" : "middle" }, g); tx.textContent = fmtD(pts[i].d); });
  const line = pts.map((p, i) => `${i ? "L" : "M"}${X(i).toFixed(1)},${Y(p.cum).toFixed(1)}`).join("");
  el("path", { d: `${line}L${X(n)},${LB}L${X(0)},${LB}Z`, fill: c.accent, "fill-opacity": .09 }, s);
  /* each day's R as gain / loss bars on their own scale, zero in the middle of the strip */
  const dmax = Math.max(1e-9, ...pts.slice(1).map(p => Math.abs(p.r || 0))), bz = LB + GAP + BH / 2;
  el("line", { x1: m.l, x2: W - m.r, y1: bz, y2: bz, class: "zero" }, g);
  const bl = el("text", { x: m.l - 8, y: bz + 4, "text-anchor": "end" }, g); bl.textContent = "day";
  const bw = Math.max(1.5, Math.min(10, (W - m.l - m.r) / Math.max(n, 1) * .62));
  pts.slice(1).forEach((p, k) => { const v = p.r || 0, h = Math.abs(v) / dmax * (BH / 2);
    if (h > 0) el("rect", { x: X(k + 1) - bw / 2, y: v >= 0 ? bz - h : bz, width: bw, height: h, rx: Math.min(2, bw / 2),
                            fill: v >= 0 ? c.gain : c.loss, "fill-opacity": .85 }, s); });
  el("path", { d: line, fill: "none", stroke: c.accent, "stroke-width": 2, "stroke-linejoin": "round", "stroke-linecap": "round" }, s);
  const end = pts[n];
  el("circle", { cx: X(n), cy: Y(end.cum), r: 4.5, fill: c.accent, stroke: c.surface, "stroke-width": 2 }, s);
  const lbl = el("text", { x: X(n) + 10, y: Y(end.cum) + 4, fill: c.text, "font-size": 12, "font-family": "Geist Mono, monospace" }, s); lbl.textContent = fmtR(end.cum, 1);
  const cross = el("line", { y1: m.t, y2: H - m.b, stroke: c.muted, "stroke-opacity": .5, "stroke-width": 1, visibility: "hidden" }, s);
  const hd = el("circle", { r: 4.5, fill: c.accent, stroke: c.surface, "stroke-width": 2, visibility: "hidden" }, s);
  const hit = el("rect", { x: m.l, y: m.t, width: W - m.l - m.r, height: H - m.t - m.b, fill: "transparent" }, s);
  hit.addEventListener("pointermove", ev => { const r = s.getBoundingClientRect(), px = (ev.clientX - r.left) * (W / r.width);
    const i = Math.max(1, Math.min(n, Math.round((px - m.l) / (W - m.l - m.r) * n))), p = pts[i];
    cross.setAttribute("x1", X(i)); cross.setAttribute("x2", X(i)); cross.setAttribute("visibility", "visible");
    hd.setAttribute("cx", X(i)); hd.setAttribute("cy", Y(p.cum)); hd.setAttribute("visibility", "visible");
    showTip(`<div class="t">${fmtD(p.d)}</div>${row("Day", fmtR(p.r, 1))}${row("Cumulative", fmtR(p.cum, 1))}${row("Equity", fmtUsd(p.eq))}`, ev.clientX, ev.clientY); });
  hit.addEventListener("pointerleave", () => { cross.setAttribute("visibility", "hidden"); hd.setAttribute("visibility", "hidden"); hideTip(); });
}

/* ---------------- daily bars ---------------- */
function daily(box, data) {
  box.innerHTML = ""; const c = colors();
  if (!data || !data.length) return empty(box, "No trading days yet.");
  const W = Math.max(300, box.clientWidth), H = 240, m = { l: 40, r: 8, t: 12, b: 26 };
  const vals = data.map(d => d.r), ticks = niceTicks(Math.min(0, ...vals), Math.max(0, ...vals), 4);
  const y0 = Math.min(ticks[0], ...vals), y1 = Math.max(ticks[ticks.length - 1], ...vals);
  const Y = v => m.t + (1 - (v - y0) / (y1 - y0)) * (H - m.t - m.b), band = (W - m.l - m.r) / data.length, bw = Math.min(24, band * .62);
  const s = svg(W, H); box.appendChild(s); const g = el("g", { class: "axis" }, s);
  ticks.forEach(t => { el("line", { x1: m.l, x2: W - m.r, y1: Y(t), y2: Y(t), class: t === 0 ? "zero" : "gridline" }, g);
    const tx = el("text", { x: m.l - 8, y: Y(t) + 4, "text-anchor": "end" }, g); tx.textContent = (t > 0 ? "+" : t < 0 ? MINUS : "") + Math.abs(t); });
  labelIdx(data.length - 1, 0, W).forEach(i => { const tx = el("text", { x: m.l + band * (i + .5), y: H - 8, "text-anchor": "middle" }, g); tx.textContent = fmtD(toDate(data[i].date)); });
  data.forEach((d, i) => {
    const x = m.l + band * i + (band - bw) / 2, yz = Y(0), yv = Y(d.r), h = Math.abs(yv - yz), rr = Math.min(4, h, bw / 2), up = d.r >= 0;
    const top = up ? yv : yz, bot = up ? yz : yv;
    const p = up ? `M${x},${bot}V${top + rr}Q${x},${top} ${x + rr},${top}H${x + bw - rr}Q${x + bw},${top} ${x + bw},${top + rr}V${bot}Z`
                 : `M${x},${top}V${bot - rr}Q${x},${bot} ${x + rr},${bot}H${x + bw - rr}Q${x + bw},${bot} ${x + bw},${bot - rr}V${top}Z`;
    el("path", { d: p, fill: up ? c.gain : c.loss }, s);
    const hit = el("rect", { x: m.l + band * i, y: m.t, width: band, height: H - m.t - m.b, fill: "transparent" }, s);
    hit.addEventListener("pointermove", ev => showTip(`<div class="t">${fmtD(toDate(d.date))}</div>${row("Result", fmtR(d.r, 1))}${row("P/L", (d.pnl >= 0 ? "+" : MINUS) + fmtUsd(d.pnl))}`, ev.clientX, ev.clientY));
    hit.addEventListener("pointerleave", hideTip);
  });
}

/* ---------------- leaderboard cells ---------------- */
function spark(vals) {
  const c = colors(), w = 96, h = 26, lo = Math.min(...vals), hi = Math.max(...vals);
  const X = i => 2 + i / Math.max(1, vals.length - 1) * (w - 6), Y = v => 3 + (1 - (v - lo) / ((hi - lo) || 1)) * (h - 6);
  const d = vals.map((v, i) => `${i ? "L" : "M"}${X(i).toFixed(1)},${Y(v).toFixed(1)}`).join("");
  return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" aria-hidden="true"><path d="${d}" fill="none" stroke="${c.muted}" stroke-width="1.5" stroke-linejoin="round"/><circle cx="${X(vals.length - 1)}" cy="${Y(vals[vals.length - 1])}" r="3" fill="${c.accent}"/></svg>`;
}
function ciBar(v) {
  const c = colors(), w = 120, h = 16, a = -.4, b = .7, X = x => 4 + (Math.max(a, Math.min(b, x)) - a) / (b - a) * (w - 8);
  const col = v.lo > 0 ? c.gain : v.hi < 0 ? c.loss : c.muted;
  return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" aria-hidden="true"><line x1="${X(0)}" x2="${X(0)}" y1="1" y2="${h - 1}" stroke="#3d3639"/><line x1="${X(v.lo)}" x2="${X(v.hi)}" y1="8" y2="8" stroke="${col}" stroke-width="3" stroke-linecap="round"/><circle cx="${X(v.e)}" cy="8" r="3.5" fill="${c.text}" stroke="${c.surface}" stroke-width="2"/></svg>`;
}

/* ---------------- heatmap ---------------- */
function mix(a, b, t) { const p = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const A = p(a), B = p(b);
  return "#" + A.map((v, i) => Math.round(v + (B[i] - v) * t).toString(16).padStart(2, "0")).join(""); }
function heat(box, fit) {
  const c = colors();
  if (!fit || !fit.rows || !fit.rows.length) return empty(box, "No fit table yet.");
  const syms = fit.symbols;
  box.style.gridTemplateColumns = `minmax(150px,auto) repeat(${syms.length},minmax(52px,1fr))`;
  let h = `<div></div>` + syms.map(s => `<div class="hd">${esc(s)}</div>`).join("");
  fit.rows.forEach((f, ri) => { h += `<div class="rl">${esc(f.family)}${f.scope === "adjusted" ? '<span class="scope adj">ADJ</span>' : ""}</div>`;
    syms.forEach(s => { const cell = f.cells[s];
      if (!cell) { h += `<div class="c na" aria-hidden="true"></div>`; return; }
      const t = Math.min(1, Math.abs(cell.e) / .4), bg = mix(c.cell0, cell.e >= 0 ? c.gain : c.loss, .15 + .7 * t);
      const mark = cell.verdict === "FAV" ? "★ " : cell.verdict === "AVOID" ? "✕ " : "";
      h += `<div class="c" style="background:${bg}" data-k="${ri}|${esc(s)}" aria-label="${esc(f.family)} ${esc(s)}: ${fmtR(cell.e)}, ${cell.n} trades, ${cell.verdict}"><span class="v">${mark}${sign(cell.e)}</span></div>`; }); });
  box.innerHTML = h;
  box.querySelectorAll(".c[data-k]").forEach(el => { const [ri, s] = el.dataset.k.split("|"), f = fit.rows[+ri], cell = f.cells[s];
    const tfs = Object.entries(cell.by_tf || {}).map(([tf, x]) => row(tf, `${fmtR(x.e)} · ${x.n}`)).join("");
    el.addEventListener("pointermove", ev => showTip(`<div class="t">${esc(f.family)} · ${esc(s)}</div>${row("Expectancy", fmtR(cell.e))}${row("Trades", cell.n)}${row("Verdict", cell.verdict)}${tfs}`, ev.clientX, ev.clientY));
    el.addEventListener("pointerleave", hideTip); });
}

/* ---------------- price chart (trade drawer) ---------------- */
function price(box, t) {
  box.innerHTML = ""; const c = colors();
  const bars = t.bars || []; if (!bars.length) return empty(box, "No price bars recorded for this trade.");
  const dg = t.digits ?? 2, fmtP = v => (+v).toFixed(dg);
  const W = Math.max(300, box.clientWidth), H = 260, m = { l: 8, r: 78, t: 12, b: 26 };
  const levels = [["SL", t.sl], ["TP", t.tp]].filter(([, v]) => v != null), lv = levels.map(([, v]) => v);   // a trade may have no TP
  const lo0 = Math.min(...bars.map(b => b.l), ...lv), hi0 = Math.max(...bars.map(b => b.h), ...lv), pad = (hi0 - lo0) * .05;
  const ticks = niceTicks(lo0 - pad, hi0 + pad, 4), y0 = Math.min(lo0 - pad, ticks[0]), y1 = Math.max(hi0 + pad, ticks[ticks.length - 1]);
  const band = (W - m.l - m.r) / bars.length, bw = Math.max(2, Math.min(10, band * .6));
  const X = i => m.l + band * (i + .5), Y = v => m.t + (1 - (v - y0) / (y1 - y0)) * (H - m.t - m.b);
  const idx = ts => { const k = bars.findIndex(b => b.t === ts); return k >= 0 ? k : bars.length - 1; };
  const ie = idx(t.entry.t), ix = idx(t.exit.t);
  const s = svg(W, H); box.appendChild(s); const g = el("g", { class: "axis" }, s);
  ticks.forEach(v => el("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v), class: "gridline" }, g));
  labelIdx(bars.length - 1, 0, W).forEach(i => { const tx = el("text", { x: X(i), y: H - 8, "text-anchor": "middle" }, g); tx.textContent = fmtHM(new Date(bars[i].t)); });
  el("rect", { x: X(ie), y: m.t, width: Math.max(1, X(ix) - X(ie)), height: H - m.t - m.b, fill: c.surface2 }, s);   // holding period
  levels.forEach(([k, v]) => {
    el("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v), stroke: c.muted, "stroke-dasharray": "4 4", "stroke-width": 1 }, s);
    const tx = el("text", { x: W - m.r + 8, y: Y(v) + 4, fill: c.muted, "font-size": 11, "font-family": "Geist Mono, monospace" }, s); tx.textContent = `${k} ${fmtP(v)}`; });
  bars.forEach((b, i) => { const up = b.c >= b.o, col = up ? c.text2 : c.muted;
    el("line", { x1: X(i), x2: X(i), y1: Y(b.h), y2: Y(b.l), stroke: col, "stroke-width": 1 }, s);
    const top = Y(Math.max(b.o, b.c)), hgt = Math.max(1, Math.abs(Y(b.o) - Y(b.c)));
    el("rect", { x: X(i) - bw / 2, y: top, width: bw, height: hgt, rx: 1, fill: up ? c.surface : col, stroke: col, "stroke-width": 1 }, s); });
  el("line", { x1: X(ie), y1: Y(t.entry.price), x2: X(ix), y2: Y(t.exit.price), stroke: c.accent, "stroke-width": 1.5, "stroke-dasharray": "2 3" }, s);
  el("circle", { cx: X(ie), cy: Y(t.entry.price), r: 4.5, fill: c.accent, stroke: c.surface, "stroke-width": 2 }, s);
  el("circle", { cx: X(ix), cy: Y(t.exit.price), r: 4.5, fill: c.text, stroke: c.surface, "stroke-width": 2 }, s);
  const lbl = (i, v, txt, dy) => { const tx = el("text", { x: X(i), y: Y(v) + dy, fill: c.text, "font-size": 11, "text-anchor": "middle",
    stroke: c.surface, "stroke-width": 4, "paint-order": "stroke", "stroke-linejoin": "round" }, s); tx.textContent = txt; };
  const d = t.side === "long" ? 1 : -1;
  lbl(ie, t.entry.price, "Entry", d > 0 ? 18 : -10); lbl(ix, t.exit.price, "Exit", (t.exit.price >= t.entry.price) ? -10 : 18);
  const g2 = el("g", { class: "axis" }, s);
  ticks.forEach(v => { if (lv.some(l => Math.abs(Y(v) - Y(l)) < 12)) return;
    const tx = el("text", { x: W - m.r + 8, y: Y(v) + 4 }, g2); tx.textContent = fmtP(v); });
  bars.forEach((b, i) => { const hit = el("rect", { x: m.l + band * i, y: m.t, width: band, height: H - m.t - m.b, fill: "transparent" }, s);
    hit.addEventListener("pointermove", ev => showTip(`<div class="t">${fmtD(new Date(b.t))} ${fmtHM(new Date(b.t))} UTC${i === ie ? " · entry" : i === ix ? " · exit" : ""}</div>${row("Open", fmtP(b.o))}${row("High", fmtP(b.h))}${row("Low", fmtP(b.l))}${row("Close", fmtP(b.c))}`, ev.clientX, ev.clientY));
    hit.addEventListener("pointerleave", hideTip); });
}

/* ---------------- hydration ---------------- */
const RENDER = { equity, daily, heat, price };
function draw(node) { if (node._data !== undefined && RENDER[node.dataset.chart]) RENDER[node.dataset.chart](node, node._data); }
async function load(node, src) {
  if (src) node.dataset.src = src;
  try {
    const res = await fetch(node.dataset.src, { headers: { Accept: "application/json" } });
    if (!res.ok) throw new Error(res.status);
    node._data = await res.json(); draw(node);
  } catch (e) { if (node._data === undefined) empty(node, "Couldn't load this chart."); }
}
function hydrate(root = document) {
  root.querySelectorAll("[data-chart]").forEach(node => {
    const kind = node.dataset.chart;
    if (kind === "spark") node.innerHTML = spark(node.dataset.values.split(",").map(Number));
    else if (kind === "ci") node.innerHTML = ciBar({ lo: +node.dataset.lo, hi: +node.dataset.hi, e: +node.dataset.e });
    else if (node.dataset.json) { const src = document.querySelector(node.dataset.json); node._data = src ? JSON.parse(src.textContent) : null; draw(node); }
    else if (node.dataset.src) load(node);
  });
}
function redraw() { document.querySelectorAll('[data-chart="equity"],[data-chart="daily"],[data-chart="price"]').forEach(draw); }

let rt; addEventListener("resize", () => { clearTimeout(rt); rt = setTimeout(redraw, 120); });
window.TLCharts = { hydrate, load, redraw, hideTip };
})();
