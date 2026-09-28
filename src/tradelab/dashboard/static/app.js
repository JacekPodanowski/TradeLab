/* TradeLab panel behaviour: hash navigation (HTMX swaps into <main>, URL = /#page), the status popover,
   the heartbeat counter, "API unreachable" dimming, the equity range control and the trade drawer. */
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

/* ---------------- status popover ---------------- */
const sb = $("#statusBtn"), pop = $("#statusPop");
const setPop = open => { pop.hidden = !open; sb.setAttribute("aria-expanded", open); };
sb.addEventListener("click", e => { e.stopPropagation(); setPop(pop.hidden); });
document.addEventListener("click", e => { if (!pop.hidden && !pop.contains(e.target)) setPop(false); });

/* heartbeat age counts up between 10 s polls */
let hbEl = null, hbBase = 0, hbT0 = 0;
setInterval(() => { const el = $("#hb"); if (!el || !el.dataset.age) return;
  if (el !== hbEl) { hbEl = el; hbBase = +el.dataset.age; hbT0 = Date.now(); }
  el.textContent = `heartbeat ${hbBase + Math.floor((Date.now() - hbT0) / 1000)}s ago`; }, 1000);

/* ---------------- API unreachable: Stopped pill, dimmed data, "last updated hh:mm" ---------------- */
let lastOk = new Date(), stale = false;
const hm = d => d.toISOString().slice(11, 16);
function setStale(on) {
  if (on === stale) return; stale = on;
  document.body.classList.toggle("stale", on);
  const note = $("#staleNote"); note.hidden = !on; note.textContent = on ? `last updated ${hm(lastOk)} UTC` : "";
  if (on) { $("#statusDot").className = "dot off"; $("#statusLbl").textContent = "Stopped";
    const hb = $("#hb"); hb.removeAttribute("data-age"); hb.textContent = "no connection"; }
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
function closeDrawer(restore = true) { if (!drawerHost.firstElementChild) return; drawerHost.innerHTML = ""; TLCharts.hideTip();
  if (restore && opener && document.contains(opener)) opener.focus(); }
drawerHost.addEventListener("click", e => { if (e.target.closest("[data-close]")) closeDrawer(); });
document.addEventListener("keydown", e => {
  if (e.key === "Escape") { if (drawerHost.firstElementChild) closeDrawer(); else if (!pop.hidden) { setPop(false); sb.focus(); } return; }
  if (e.key === "Tab" && drawerHost.firstElementChild) {           // keep focus inside the open drawer
    const f = [...drawerHost.querySelectorAll("button,a[href],[tabindex]:not([tabindex='-1'])")]; if (!f.length) return;
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    else if (!drawerHost.contains(document.activeElement)) { e.preventDefault(); f[0].focus(); }
  }
});

go(pageFromHash());
})();
