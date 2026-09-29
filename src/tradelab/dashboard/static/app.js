/* TradeLab panel behaviour: hash navigation (HTMX swaps into <main>, URL = /#page), the status popover,
   the meditation button, smooth transitions, "API unreachable" dimming, the equity range control and the trade drawer. */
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
  closeDrawer(false); TLCharts.hideTip();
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
    medBtn.setAttribute("aria-label", on ? "Wake up now: resume research" : "Meditate 2 hours: pause research and heavy Lab work");
    medBtn.title = on ? "Meditating: research and heavy Lab work are paused. Click to wake up now."
                      : "Meditate 2 h: pause research and heavy Lab work (the Trader keeps trading)";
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
