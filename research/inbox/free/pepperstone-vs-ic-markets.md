# pepperstone-vs-ic-markets
Searched: pepperstone.com (en-eu PDF + en-gb fee tables), icmarkets.eu, icmarkets.com, icmarkets.eu FAQ, help.ctrader.com, openapi.ctrader.com, Trustpilot, Reddit .rss (r/cTrader_Club, r/Forexstrategy, r/Daytrading). Result: 4 items. Blocked or empty sites: pepperstone.com/en-eu spread tables (JS-only, en-eu fee URLs 404), icmarkets.eu/regulation and /pricing/trading-costs (404), reddit .json (403, .rss used).

## 1 · RULE · Cost per trade: Pepperstone EU Razor/cTrader vs IC Markets EU cTrader Raw
**Rules:** published average spreads per symbol; commission is equal on FX ($6 round turn, both), so on FX the only difference is spread. Pepperstone EU charges commission **only on FX** (index, metal, crypto, soft commodity are spread-inclusive); IC cTrader charges "$3.0 per USD 100k per side" — scope beyond FX not stated on its EU pages, confirm in demo (flagged in item 4). Units are as each broker quotes them; oil/crypto ticks differ between brokers, so those rows are not directly subtractable.
**Source:** Pepperstone EU Cost & Charges PDF v9/2026 (pepperstone.com/en-eu/legal-documents, example TomNext dated 02/02/2026); Pepperstone en-gb fee tables, data 01/08/2026–31/08/2026 (en-eu tables render only in JS); icmarkets.eu spreads/swaps page and account overview (fetched 07/10/2026, **page carries no data date**, footer only "© 2026").
**Evidence:**

| symbol | Pepperstone EU avg (date) | IC EU avg (date) | cheaper, per 1-lot round trip |
|---|---|---|---|
| EURUSD | 0.1 pip (08/2026) | 0.06 pip (undated) | IC, 0.04 pip ≈ $4 |
| GBPUSD | 0.2 pip (08/2026) | 0.26 pip (undated) | Pepperstone, 0.06 pip ≈ $6 |
| USDJPY | 0.2 pip (08/2026) | 0.22 pip (undated) | Pepperstone, 0.02 pip ≈ $0.13 |
| AUDUSD | 0.1 pip (08/2026) | 0.10 pip (undated) | tie |
| USDCAD | 0.2 pip (08/2026) | 0.23 pip (undated) | Pepperstone, 0.03 pip ≈ $2 |
| XAUUSD | 0.25 (min 0.05, PDF v9/2026), no commission | 0.08 (min 0.00, undated) + ~$6 comm | **IC, ≈$11** (0.17 spread ≈ $17 minus its commission) |
| XAGUSD | 0.018 min only (08/2026), no commission | 0.01 (min 0.00) + ~$6 comm | IC only if its commission ≈ $6; Pepperstone average not published |
| NAS100 (IC: USTEC) | 1.0 min (08/2026, no avg published) | 1.57 (min 1.00) | Pepperstone likely (min vs avg not comparable) |
| US500 | 0.4 min (08/2026) | 0.36 (min 0.20) | IC likely |
| GER40 (IC: DE40) | 1.4 avg / 0.9 min (PDF v9/2026) | 1.46 (min 0.50) | tie on average |
| XTIUSD | 2.00 min / 2.30 avg points (PDF v9/2026) | 0.03 avg points (undated) | **not comparable — different tick conventions, measure in demo** |
| BTCUSD | 15.33 avg / 15.00 min (PDF v9/2026) | 6.46 avg (min 1.85) | **IC, ≈$9** even with commission |
| ETHUSD | "from $2" (pepperstone.com crypto page) | 2.97 avg (min 2.31) | unknown: min vs avg, Pepperstone EU average unpublished |
| XRPUSD | listed, avg not published | 0.01 avg (min 0.01) | unknown |
| SOLUSD | listed, avg not published | 0.10 avg (min 0.10) | unknown |
| XMRUSD | **not offered** | **not offered** (checked full crypto list) | symbol must be dropped at either broker |

Commission: both cTrader $3/side = **$6 per 1-lot FX round turn** (Pepperstone PDF v9/2026 "cTrader Razor: USD 3 (USD 6 round turn)"; same PDF also shows a "cTrader/TradingView $3.50 ($7 RT)" row and IC EU overview "Commission per USD 100k $3.0" — the $7 row conflicts with the PDF's own narrative, verify in platform). Swaps: IC EU publishes a static per-symbol table in points (e.g. EURUSD −8.111/+1.409, XAUUSD −59.340/+41.233, USTEC −7.284/−0.139, DE40 −4.981/−1.197, XTIUSD +12.943/−21.257, BTCUSD −20.000/0.000) **with no date**; Pepperstone publishes only formulas (FX: TomNext +3% markup; indices: (ARR ±2.5%)/360; triple swap Wednesday), rates live on platform only.
**Critique:** dates differ (Pepperstone 08/2026 vs IC undated), averages vs minimums are mixed where a broker publishes only one, IC's commission scope outside FX is unstated, and oil/ETH/XRP/SOL spreads for Pepperstone are simply not published on its EU site. Trustpilot-scale rating differences say nothing about fills.
**Survives costs?** Verdict: **on published numbers the two are a near-tie — do not switch for cost alone.** Across our 5 FX pairs the net spread difference is ≈ $4/lot in Pepperstone's favour (±noise vs the 4× cost rule); IC is ~$11/lot cheaper on XAUUSD and ~$9/lot cheaper on BTCUSD, both material for our xauusd_* and btc_* rules; indices are within 0.1 points on average where comparable; XTIUSD/ETH/XRP/SOL cannot be compared from published pages. Swaps dominate overnight strategies and move hard at both (user report below).
**Next step:** 2-week parallel demo at both brokers, same 16 symbols, log fill vs cTrader bid/ask at order send and read swaps from ProtoOA symbol data — that resolves every "unknown" row above.

## 2 · RULE · cTrader Open API: what stays, what changes when switching
**Rules:** the API itself is Spotware's, so the protocol, limits and token model are identical; only account-level and symbol-level details change.
**Source:** help.ctrader.com/open-api (getting started, register application, FAQ) and openapi.ctrader.com (fetched 07/10/2026); Reddit r/cTrader_Club u/icecola78 2026-09-12 (live Pepperstone account on Open API); icmarkets.eu site nav (cTrader, cTrader Algo).
**Evidence:** app is registered once at openapi.ctrader.com with a cTID and approved by Spotware (redirect URIs editable) — credentials are reusable across brokers; auth code (1 min) → access token 30 days + refresh token that rotates on each use (valid until used or re-authorisation). Hard limits: 50 req/s non-historical, 5 req/s historical; at most 2 connections (one demo, one live), each carrying unlimited accounts; history ≈14,000 bars of M1 per request (~2 weeks M1) — **neither broker can give us 10-year M1 through the API, our own store stays required**. Demo runs on the same API as live. Weekend maintenance windows can make the API unavailable (Spotware FAQ). Switching IC → Pepperstone means: **new token pair per account**, symbol re-discovery (symbolId is per broker — Pepperstone NAS100 = 10014, with NAS100-F and NAS100-PERP siblings on the same account; our names differ too: IC USTEC/DE40 vs Pepperstone NAS100/GER40), commission accounting change (Pepperstone: commission on FX only), EUR base account at either (no PLN at either broker), and re-export of trade history. Pepperstone EU hosts cTrader at ct.eu.pepperstone.com; IC EU offers cTrader, cTrader Algo and FIX via cTrader (IC help: no FIX on MT).
**Critique:** Pepperstone's own en-eu "cTrader Automate" page rendered "(not available in this region)" for our non-EU fetch — likely IP geo-gating, but it is exactly the wrong page to be ambiguous about; a live Reddit user does run the Open API on a Pepperstone account, entity unstated.
**Survives costs?** Switching cost is engineering time, not money: one new token pair, one symbol-map table, commission-rule branch — a day of work plus the demo audit.
**Next step:** before any real move, open a **Pepperstone EU demo from an EU IP**, register/authorise the existing Spotware app against it, and confirm Open API + symbol list incl. SOL/XRP; do the same at IC EU if not already done.

## 3 · RULE · Regulation, funds protection, leverage, funding and non-trading fees (EU entities only)
**Rules:** for a Polish resident both routes land on a CySEC entity; the IC "global" entity is off-limits for EU visitors and is a different regime, so use IC EU numbers only.
**Source:** pepperstone.com/en-eu legal footer and Cost & Charges PDF v9/2026; icmarkets.eu FAQ, professional-clients and why-us pages (fetched 07/10/2026); cdn.icmarkets.eu EU Terms & Conditions (ICF clause 13.1); icmarkets.com footer (Seychelles).
**Evidence:**

| topic | Pepperstone EU Limited | IC Markets (EU) Ltd |
|---|---|---|
| Entity / licence | HE 398429, CySEC 388/20, Limassol | HE 356877, CySEC 362/18, Limassol (licence since 25/06/2018) |
| Compensation / NBP | ICF €20k, negative-balance protection (retail) | ICF member: max €20,000 or 90% of covered claims, whichever lower; NBP for retail (Leverage Policy) |
| Leverage (retail) | 30:1 majors, 20:1 gold/minors/major indices, 10:1 commodities, 5:1 shares, 2:1 crypto (EU PDF) | 1:30 / 1:10 on certain products; pro up to 1:500 (loses ICF + NBP) |
| Account currencies | GBP, USD, EUR, CHF (en-gb page; EU confirm at signup) — **no PLN** | EUR, USD, GBP — **no PLN** |
| Deposit / withdrawal | deposits free on all methods; $20 fee only on international bank wire; cards instant, bank transfer up to 7 days | EU FAQ: "we do not charge any additional fees for withdrawals"; min deposit €200; global sheet had SEPA free / intl wire $20 (min $50) |
| Inactivity | **none** (EU PDF) | **10 per account currency per month after 6 consecutive idle months** (EU FAQ) |
| Swap-free / Islamic | offered regionally: first 4 nights free, then **USD 100 per lot per 5 days** (FX + precious metals) | **not offered at all** by IC Markets (EU) (FAQ: regulatory limits) |
| Other | no bonus; ICF €20k | 73.46% of retail accounts lose money (site risk warning) |

**Critique:** both are CySEC tier-2 protection with the same €20k cap, so the safety difference is negligible; Pepperstone's CHF/PLN handling and exact EU funding methods are only visible after signup, IC's "no withdrawal fee" sits next to its own global sheet's $20 wire fee — the EU method list must be read in the client area.
**Survives costs?** For us the €200 IC minimum is irrelevant, the IC inactivity fee is avoidable (one trade/6 months), and PLN converts to EUR at either broker — funding is a wash.
**Next step:** pick the EUR SEPA route at whichever broker; set a calendar reminder to trade before IC's 6-month inactivity threshold if IC is kept.

## 4 · LEAD · Execution quality and what users report (decides the switch, not the price table)
**Rules:** neither EU entity publishes fill-rate or slippage statistics we can verify; the only usable evidence is a short live audit plus user reports.
**Source:** pepperstone.com cTrader page (fill rate footnotes with dates); icmarkets.com homepage and Order Execution Policy PDF (2024-01-24); Trustpilot pages fetched 07/10/2026; Reddit .rss threads: r/Forexstrategy u/TheresDboy 2025-12-23, r/cTrader_Club u/icecola78 2026-09-12, r/Daytrading 2026-06-06.
**Evidence:** Pepperstone: execution from 50 ms, fill rate **99.32% (01/10/2025–31/12/2025)**, 98.84% on indices (01/04/2026–30/06/2026), 99.00% on crypto (01/01/2026–31/03/2026), no dealer intervention. IC: global site claims average execution <40 ms (Equinix NY4), no fill-rate figure; EU order-execution policy: no requotes, VWAP aggregation, positive or negative slippage possible, no guaranteed execution — **no published statistics at icmarkets.eu**. Trustpilot (07/10/2026): IC Markets (EU) **4.9/5, 4,081 reviews, 95% 5-star** (page dated 04/06/2026); IC Global 4.8/5 ~55k; Pepperstone (pepperstone.com) **4.5 TrustScore / 4.3 average, 3,448 reviews, 9% 1-star**, 484 reviews last 12 months. Reddit: (a) Pepperstone cTrader XAGUSD overnight funding moved from **−0.41 to −5.21 pips within ~2 months** — same trades, swap cost ×10, wrecking a backtest (2025-12-23); (b) a live TradingView→Python→**cTrader Open API→Pepperstone** bot logs 5–8 index-point gaps vs TradingView while cTrader's own spread was 1.1 — advice was to measure slippage against the cTrader bid/ask at webhook receipt, not against the signal price (2026-09-12); (c) the r/Daytrading "Pepperstone or IC Markets?" thread (2026-06-06) got one reply ("Ig") — public comparisons are thin.
**Critique:** broker-published fill rates are marketing with self-chosen windows; Trustpilot skews to support experiences, not fills; the swap-hike post is one symbol on one date; the NAS100 gap poster may be comparing different feeds, not bad execution.
**Survives costs?** Yes — these are the facts that decide the switch: cost is a near-tie (item 1), so the choice should be made on a 2-week demo slippage audit and on API availability, not on the price table.
**Next step:** run the parallel demo (item 1), log fill vs quoted bid/ask per symbol and per session, and count weekend/API outages for two weeks; keep whichever broker's EU entity passes with lower negative slippage — plus confirm IC's per-lot commission on indices/crypto while in demo.

## Good places for future searches
- icmarkets.eu "Trading Costs"/spec-sheet PDFs (EU URLs 404'd today) — the missing per-instrument commission scope for index and crypto lots.
- pepperstone.com/en-eu from an EU IP — real spread tables (currently JS-only), funding method list, and whether cTrader Automate/Open API is genuinely enabled for EU clients.
- Trustpilot " Pepperstone EU" profile (none found; reviews pool to pepperstone.com) and ForexPeaceArmy Pepperstone thread — next round of user reports.
