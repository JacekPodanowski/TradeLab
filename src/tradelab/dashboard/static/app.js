/* TradeLab panel behaviour: hash navigation (HTMX swaps into <main>, URL = /#page), the status popover,
   the meditation button, smooth transitions, "API unreachable" dimming, the equity range control, the trade drawer,
   and live pages: the open page refreshes itself and new values animate in (owner, 2026-10-06). */
(() => {
"use strict";
const $ = (s, el = document) => el.querySelector(s);
const main = $("#main"), drawerHost = $("#drawerHost");
const links = [...document.querySelectorAll("nav.main a[data-page]")];
const PAGES = links.map(a => a.dataset.page);

/* ---------------- navigation ---------------- */
const pageFromHash = () => { const p = location.hash.slice(1); return PAGES.includes(p) ? p : "overview"; };
function go(page) {
  links.forEach(a => a.dataset.page === page ? a.setAttribute("aria-current", "page") : a.removeAttribute("aria-current"));
  closeDrawer(false); TLCharts.hideTip(); liveHash = null; liveDirty = false;
  htmx.ajax("GET", "/p/" + page, { target: main, swap: "innerHTML" }).then(() => {
    document.title = page === "overview" ? "TradeLab" : `${links.find(a => a.dataset.page === page).firstChild.textContent.trim()} · TradeLab`;
  });
}
addEventListener("hashchange", () => go(pageFromHash()));

/* charts inside any newly swapped content (pages, fragments, the drawer) */
htmx.onLoad(node => { if (node.nodeType !== 1) return;
  if (node.matches("[data-chart]")) TLCharts.hydrate(node.parentNode || document); else TLCharts.hydrate(node); });

/* equity range: 30D / 60D / All */
document.addEventListener("click", e => { const b = e.target.closest("[data-range]"); if (!b) return;
  b.parentNode.querySelectorAll("[data-range]").forEach(x => x.setAttribute("aria-pressed", x === b));
  TLCharts.load($("#equity"), "/api/equity?range=" + b.dataset.range); });

/* ---------------- smooth changes ----------------
   Swaps you cause (page switch, a button's result) cross-fade with a view transition; the 10 s / 60 s polls
   swap quietly so nothing flickers. Popover and drawer fade (and slide) in and out. */
const calm = () => !document.startViewTransition || matchMedia("(prefers-reduced-motion: reduce)").matches;
/* the Strategies page's version switch (owner, 2026-10-07): the filled chip is the version shown (at first the one
   that trades); clicking another shows its status and results, counting to the new numbers; the choice survives the
   live refresh (beforeNodeMorphed above); a family with one version has nothing to switch */
const shownIn = cell => [...cell.children].find(x => x.classList.contains("vv") && getComputedStyle(x).display !== "none");
const textsOf = el => { const out = [], w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
  for (let n = w.nextNode(); n; n = w.nextNode()) if (n.nodeValue.trim()) out.push(n); return out; };
main.addEventListener("click", e => {
  const more = e.target.closest(".srow .vmore");
  if (more) { e.preventDefault(); const row = more.closest(".srow"); row.classList.toggle("show-old"); row.dataset.userOld = row.classList.contains("show-old") ? "1" : ""; return; }
  const chip = e.target.closest(".srow .vchip[data-v]");
  if (!chip) return;
  e.preventDefault();                                          // the chip sits in <summary>: no open / close
  const row = chip.closest(".srow"), v = chip.dataset.v;
  if (row.dataset.sel === v || chip.parentElement.children.length < 2) return;   // shown already, or the only one
  const cells = [...row.querySelectorAll(":scope > summary > span")].filter(c => c.querySelector(":scope > .vv"));
  const before = cells.map(c => { const s = shownIn(c); return s ? textsOf(s).map(n => n.nodeValue) : []; });
  row.dataset.sel = v; row.dataset.userSel = "1";
  if (calm()) return;
  cells.forEach((c, i) => {                                    // numbers count from the old version's, labels ease in
    const s = shownIn(c);
    if (!s) return;
    const now = textsOf(s);
    now.forEach((n, j) => { const from = before[i][j]; if (from !== undefined && from !== n.nodeValue) countTo(n, from, n.nodeValue); });
    [...s.children].forEach(k => { k.classList.remove("vv-in"); void k.offsetWidth; k.classList.add("vv-in"); });
  });
});
document.body.addEventListener("htmx:beforeSwap", e => {
  const elt = e.detail.elt; if (calm() || !elt.getAttribute || e.detail.target === drawerHost) return;
  if ((elt.getAttribute("hx-trigger") || "").includes("every")) return;
  const spec = e.detail.swapOverride || elt.getAttribute("hx-swap") || htmx.config.defaultSwapStyle;
  if (!/transition:/.test(spec)) e.detail.swapOverride = spec + " transition:true";
});
const FADE_MS = 160;
function show(el) { clearTimeout(el._fade); el.classList.remove("leaving"); el.hidden = false; }
function fadeOut(el) {
  if (el.hidden) return; el.classList.add("leaving");
  el._fade = setTimeout(() => { el.hidden = true; el.classList.remove("leaving"); }, calm() ? 0 : FADE_MS);
}

/* ---------------- live pages: new results appear by themselves, changed values animate ----------------
   Every LIVE_MS while the tab is visible the open page asks the server again with the hash of what it shows
   (X-Live-Hash): 204 while nothing changed, else the new HTML is merged into the page in place (Idiomorph), so only
   what changed moves: a changed number counts to its new value and glows, a new row or card eases in. Charts are
   redrawn only when their data changed. No refresh while a form on the page is being filled in. Elements marked
   data-morph (the Cores card's own 2 s poll) are merged the same way. */
const LIVE_MS = 10000, MAX_ANIM = 80;
let liveHash = null, liveDirty = false, liveBusy = false;
const NUM = /(?<![\w.:\/-])[+\-−]?\d[\d,]*(?:\.\d+)?/g;
const CLOCKY = /\d{1,2}:\d{2}|\d{4}-\d{2}-\d{2}/;               // times and dates change, they never count
function fmtLike(x, tmpl) {                                     // x written the way tmpl is: decimals, sign, commas
  const dec = (tmpl.split(".")[1] || "").length, signed = /^[+\-−]/.test(tmpl);
  let s = Math.abs(x).toFixed(dec);
  if (tmpl.includes(",")) s = s.replace(/^\d+/, d => (+d).toLocaleString("en-US"));
  const neg = x < 0 && +s.replace(/,/g, "") !== 0;
  return (neg ? (tmpl.startsWith("-") ? "-" : "−") : signed ? "+" : "") + s;
}
function countTo(node, from, to) {                              // a text's numbers count from their old values
  if (calm() || CLOCKY.test(from) || CLOCKY.test(to)) return;
  const a = from.match(NUM), b = to.match(NUM);
  if (!a || !b || a.length !== b.length || from.replace(NUM, "#") !== to.replace(NUM, "#")) return;
  const val = s => +s.replace(/,/g, "").replace("−", "-"), parts = to.split(NUM);
  const x0 = a.map(val), x1 = b.map(val);
  if (x0.every((v, i) => v === x1[i])) return;
  const t0 = performance.now(), T = 650;
  const frame = t => {
    if (node.nodeValue !== node._tl) return;                    // something newer wrote it meanwhile
    const k = Math.min(1, (t - t0) / T), e = 1 - (1 - k) ** 3;
    node.nodeValue = node._tl = k < 1 ? parts.map((p, i) => i < b.length ? p + fmtLike(x0[i] + (x1[i] - x0[i]) * e, b[i]) : p).join("") : to;
    if (k < 1) requestAnimationFrame(frame);
  };
  node.nodeValue = node._tl = from; requestAnimationFrame(frame);
}
const flash = el => { if (!el || calm()) return; el.classList.remove("live-hl"); void el.offsetWidth; el.classList.add("live-hl"); };
const one = el => ({ querySelectorAll: () => [el] });
function morph(target, html, style) {
  const texts = [], added = [], charts = [];
  Idiomorph.morph(target, html, { morphStyle: style, ignoreActiveValue: true, callbacks: {
    beforeNodeMorphed(old, nu) {
      if (old.nodeType === 1 && old.dataset && old.dataset.userSel && old.classList.contains("srow")) {
        nu.dataset.sel = old.dataset.sel; nu.dataset.userSel = "1";       // the version the owner picked stays
      }
      if (old.nodeType === 1 && old.classList && old.classList.contains("srow") && old.classList.contains("show-old")) nu.classList.add("show-old");
      if (old.nodeType === 3) { if (old.nodeValue !== nu.nodeValue) texts.push([old, old.nodeValue, nu.nodeValue]); return true; }
      if (old.nodeType === 1 && old.hasAttribute("data-chart")) { // drawn here: keep the drawing unless its data changed
        const same = old.attributes.length === nu.attributes.length && [...nu.attributes].every(x => old.getAttribute(x.name) === x.value);
        if (!same) { [...nu.attributes].forEach(x => old.setAttribute(x.name, x.value)); charts.push(old); }
        return false;
      }
      return true;
    },
    afterNodeAdded(n) { if (n.nodeType === 1) added.push(n); },
  }});
  htmx.process(style === "outerHTML" ? document.getElementById(target.id) || main : target);
  charts.forEach(c => TLCharts.hydrate(one(c)));
  added.forEach(n => TLCharts.hydrate(n));
  if (texts.length + added.length <= MAX_ANIM) {                // a whole new page just appears: no confetti
    for (const [node, from, to] of texts) {
      if (!node.isConnected || node.parentElement.closest("[data-quiet]")) continue;   // data-quiet: values that change too often to glow (owner, 2026-10-11)
      countTo(node, from, to); flash(node.parentElement);
    }
    if (!calm()) added.forEach(n => { if (n.isConnected) n.classList.add("live-in"); });
  }
  glideAll(style === "outerHTML" ? document.getElementById(target.id) || main : target);
}
document.body.addEventListener("htmx:beforeSwap", e => {        // data-morph elements merge their poll's answer
  const t = e.detail.target;
  if (!t || !t.hasAttribute || !t.hasAttribute("data-morph") || e.detail.xhr.status !== 200) return;
  e.detail.shouldSwap = false;
  morph(t, e.detail.serverResponse, "outerHTML");
});
document.body.addEventListener("htmx:afterRequest", e => {
  if (e.detail.target === main && e.detail.successful) liveHash = e.detail.xhr.getResponseHeader("X-Live-Hash");
});
main.addEventListener("input", e => { if (e.target.closest("form")) liveDirty = true; });
main.addEventListener("submit", () => { liveDirty = false; });
async function liveTick() {
  if (document.hidden || liveBusy || liveDirty || stale) return;
  const a = document.activeElement;
  if (a && main.contains(a) && /^(INPUT|SELECT|TEXTAREA)$/.test(a.tagName)) return;
  const page = pageFromHash();
  liveBusy = true;
  try {
    const res = await fetch("/p/" + page, { headers: { "HX-Request": "true", "X-Live-Hash": liveHash || "" } });
    if (res.status !== 200 || page !== pageFromHash() || liveDirty) return;
    const html = await res.text();
    if (page !== pageFromHash() || liveDirty) return;
    liveHash = res.headers.get("X-Live-Hash");
    morph(main, html, "innerHTML");
  } catch (_) { /* an unreachable API: the status poll shows it */ } finally { liveBusy = false; }
}
setInterval(liveTick, LIVE_MS);
document.addEventListener("visibilitychange", () => { if (!document.hidden) liveTick(); });
/* Sleep, Wake, Full power or zzz clicked (owner, 2026-10-11: "more responsive"): the helper applies it at its next
   2 s sync and the VPS fills the new cores on the ones after, so the top bar, the page and the helper card look again
   a few times over the next ~10 s instead of waiting for their 10-30 s polls. */
const FOLLOW_MS = [1500, 3500, 6000, 10000];
function followHelper() {
  FOLLOW_MS.forEach(ms => setTimeout(() => {
    htmx.trigger("#statusPoll", "refresh");
    const card = document.getElementById("helperCard");
    if (card) htmx.trigger(card, "refresh");
    liveTick();
  }, ms));
}
document.body.addEventListener("htmx:afterRequest", e => {
  const path = (e.detail.requestConfig && e.detail.requestConfig.path) || "";
  if (e.detail.successful && /^\/p\/(helper\/(full|sleep)|meditate)/.test(path)) followHelper();
});

/* progress bars glide between the 10% steps a task reports (research/progress.py STEPS), at the task's expected pace (data-expect: the
   scheduler's learned seconds) or its pace so far, never past its next step: one transform animation per bar,
   run by the compositor, so a smooth bar costs no script time per frame */
const STEP = 0.1;                                              // one progress step: a bar never runs past the next
const scaleOf = el => { const m = getComputedStyle(el).transform; return m && m.startsWith("matrix(") ? +m.slice(7).split(",")[0] : 0; };
function glide(i) {
  const p = +i.dataset.p || 0, key = i.dataset.key;
  const fresh = i._key !== key;                                 // a new task on this core's bar: start from its own value
  const cur = fresh ? p : Math.max(scaleOf(i), p);
  i._key = key;
  if (i._anim) i._anim.cancel();
  i.style.transform = `scaleX(${cur})`;
  const el = (Date.now() - Date.parse(i.dataset.since)) / 1000, exp = +i.dataset.expect || 0;
  const speed = exp ? 1 / exp : p > 0 && el > 0 ? p / el : 0;   // share of the task per second
  const cap = Math.min(p + STEP, 0.97);
  if (calm() || i.hasAttribute("data-hold") || !speed || cur >= cap) return;
  const secs = Math.max(cap / speed - el, 0.4);
  i._anim = i.animate([{ transform: `scaleX(${cur})` }, { transform: `scaleX(${cap})` }],
                      { duration: secs * 1000, easing: "linear", fill: "forwards" });
}
function glideAll(root) { (root && root.querySelectorAll ? root : document).querySelectorAll("[data-glide]").forEach(glide); }
htmx.onLoad(node => { if (node.nodeType === 1) glideAll(node); });

/* ---------------- status popover ---------------- */
const sb = $("#statusBtn"), pop = $("#statusPop");
const popOpen = () => !pop.hidden && !pop.classList.contains("leaving");
const setPop = open => { open ? show(pop) : fadeOut(pop); sb.setAttribute("aria-expanded", open); };
sb.addEventListener("click", e => { e.stopPropagation(); setPop(!popOpen()); });
document.addEventListener("click", e => { if (popOpen() && !pop.contains(e.target)) setPop(false); });

/* ---------------- meditation: research and heavy Lab work paused for 2 h, with a rolling countdown ---------------- */
/* odometer: one reel of 0-9 per digit, moved with a CSS transition, so numbers roll instead of jumping */
function odo(el, text) {
  const shape = text.replace(/\d/g, "0");
  if (el.dataset.shape !== shape) {
    el.dataset.shape = shape;
    el.innerHTML = [...text].map(c => /\d/.test(c)
      ? `<span class="odo-d"><span>${[..."0123456789"].map(d => `<i>${d}</i>`).join("")}</span></span>`
      : `<span class="odo-c">${c}</span>`).join("");
  }
  [...text].forEach((c, i) => { if (/\d/.test(c)) el.children[i].firstChild.style.transform = `translateY(${-c * 10}%)`; });
}
const hms = s => `${Math.floor(s / 3600)}:${String(Math.floor(s / 60) % 60).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
const medBtn = $("#medBtn"), medOdo = $("#medOdo");
let medEl = null, medUntil = null, medLeft0 = 0, medT0 = 0, medAsked = false, medBusy = false;
function medTick() {
  const d = $("#medData"); if (!d) return;
  if (d !== medEl && !medBusy) { medEl = d;                      // new data from a poll: keep the running clock if it's the same meditation
    if (d.dataset.until !== medUntil) { medUntil = d.dataset.until || null; medLeft0 = +d.dataset.left || 0; medT0 = Date.now(); medAsked = false; } }
  const on = medUntil !== null, left = on ? Math.max(0, medLeft0 - Math.floor((Date.now() - medT0) / 1000)) : 0;
  if (medBtn.classList.contains("on") !== on) {
    medBtn.classList.toggle("on", on); medBtn.setAttribute("aria-pressed", on);
    medBtn.setAttribute("aria-label", on ? "Wake this PC now: the helper takes tasks again" : "Sleep this PC 2 hours: the helper stops, the VPS keeps researching");
    medBtn.title = on ? "This PC sleeps: the helper takes no tasks. Click to wake it now."
                      : "Sleep this PC 2 h: the helper hands its tasks back to the VPS and frees the PC (the VPS keeps researching)";
  }
  if (on) odo(medOdo, hms(left));
  if (on && left === 0 && !medAsked) { medAsked = true; htmx.ajax("GET", "/p/status", { target: "#statusPoll", swap: "none" }); }
}
setInterval(medTick, 1000); medTick();
medBtn.addEventListener("click", () => {
  if (medBusy) return;
  const start = medUntil === null; medBusy = true;               // switch now; a poll answering meanwhile is ignored
  medUntil = start ? "starting" : null; medLeft0 = 7200; medT0 = Date.now(); medAsked = false;
  if (start) medOdo.dataset.shape = "";                          // fresh digits, no roll from the last meditation
  medTick();
  htmx.ajax("POST", "/p/meditate", { target: "#statusPoll", swap: "none", values: { on: start } })
    .finally(() => { medBusy = false; medEl = null; medTick(); });
});

/* ---------------- API unreachable: Stopped pill, dimmed data, "last updated hh:mm" ---------------- */
let lastOk = new Date(), stale = false;
const hm = d => d.toISOString().slice(11, 16);
function setStale(on) {
  if (on === stale) return; stale = on;
  document.body.classList.toggle("stale", on);
  const note = $("#staleNote"); note.hidden = !on; note.textContent = on ? `last updated ${hm(lastOk)} UTC` : "";
  if (on) { $("#statusDot").className = "dot off"; $("#statusLbl").textContent = "Stopped";
    const hb = $("#hbState"); hb.className = "hb-state err"; hb.textContent = "ERROR"; }
}
document.body.addEventListener("htmx:afterRequest", e => {
  const x = e.detail.xhr;
  if (e.detail.successful) { lastOk = new Date(); if (stale && e.detail.elt.id === "statusPoll") setStale(false); }
  else if (!x || x.status === 0 || x.status >= 500) setStale(true);
});
document.body.addEventListener("htmx:sendError", () => setStale(true));

/* ---------------- trade drawer ---------------- */
let opener = null;
document.body.addEventListener("htmx:beforeRequest", e => { if (e.detail.target === drawerHost) opener = e.detail.elt; });
document.body.addEventListener("htmx:afterSwap", e => { if (e.detail.target === drawerHost) { const d = $(".drawer", drawerHost); if (d) d.focus(); } });
function closeDrawer(restore = true) { const kids = [...drawerHost.children]; if (!kids.length || drawerHost.classList.contains("leaving")) return;
  TLCharts.hideTip(); drawerHost.classList.add("leaving");
  setTimeout(() => { kids.forEach(k => k.remove()); drawerHost.classList.remove("leaving"); }, calm() ? 0 : FADE_MS + 60);
  if (restore && opener && document.contains(opener)) opener.focus(); }
drawerHost.addEventListener("click", e => { if (e.target.closest("[data-close]")) closeDrawer(); });
document.addEventListener("keydown", e => {
  if (e.key === "Escape") { if (drawerHost.firstElementChild) closeDrawer(); else if (popOpen()) { setPop(false); sb.focus(); } return; }
  if (e.key === "Tab" && drawerHost.firstElementChild) {           // keep focus inside the open drawer
    const f = [...drawerHost.querySelectorAll("button,a[href],[tabindex]:not([tabindex='-1'])")]; if (!f.length) return;
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    else if (!drawerHost.contains(document.activeElement)) { e.preventDefault(); f[0].focus(); }
  }
});

go(pageFromHash());
})();
