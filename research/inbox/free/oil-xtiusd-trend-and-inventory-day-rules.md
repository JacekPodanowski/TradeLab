# oil-xtiusd-trend-and-inventory-day-rules
Searched: Wen et al. 2023 (EIA intraday predictability), Economic Modelling 2021 intraday momentum, NexusFi CL playbook, GitHub WTI backtests (KunalFirake-sys, natecode880), author/Adelaide profiles. Result: 4 items. Blocked or empty sites: papers.ssrn.com (Cloudflare), sciencedirect.com full text (app-blocked; abstracts only), Semantic Scholar API (empty), hdl.handle.net/2440/141224 (DSpace shell, no text), no open-access PDF of Wen et al. 2023 found.

## 1 · FORMATION · XTIUSD EIA-Wednesday third half-hour momentum continues
**Rules:** symbol XTIUSD; Wednesdays only (EIA release 10:30 ET); timeframe M15 (half-hour = 2 bars). Long when the 10:30-11:00 ET ("third half-hour") return is positive, short when negative; entry at the 11:00 ET bar, hold into the last half-hour of the US session; claim = continuation in that direction. Stop = 1 ATR, target = 1 ATR (formation convention). Non-EIA days: the source says only the first half-hour (mainly its overnight gap component) predicts — that version is already archived (item 3).
**Source:** Wen, Indriawan, Lien & Xu, "Intraday Return Predictability in the Crude Oil Market: The Role of EIA Inventory Announcements", The Energy Journal 44(5), 149-171 (2023), https://hdl.handle.net/2440/141224 (author page: https://researchers.adelaide.edu.au/profile/ivan.indriawan). Related, conflicting: Wen, Gong, Ma & Xu, Economic Modelling (2021), https://www.sciencedirect.com/science/article/abs/pii/S0264999319310417.
**Evidence:** peer-reviewed (Energy Journal). On announcement days the third-half-hour return positively predicts the last-half-hour return; on non-announcement days the first half-hour does. Exact sample period, R², and event count: unknown (paywalled). Related 2021 paper (USO, 2006-2018) reports a naive first-half-hour/last-half-hour timing rule at IS R² 0.729%, OS R² 0.659%, but explicitly finds inventory announcements do NOT add predictability — the two papers disagree, so treat the EIA-specific edge as unconfirmed.
**Critique:** the two same-author papers conflict on whether the EIA release carries the signal or the third half-hour is just a higher-volatility window; the effect may be a microstructure artifact of USO (the 2021 paper's ETF) rather than tradeable in XTIUSD. Our own EIA test (item 3) found ~zero directional edge. Trading a 5-hour hold also picks up Wednesday's triple swap if held overnight.
**Survives costs?** Unclear. A same-day 10:30→16:00 move is large enough in principle to clear XTIUSD's 0.05 spread+slippage, but the source gives no after-cost number and our own EIA reactions net out to ~0, so expect it to be marginal at best.
**Next step:** test the exact formation on XTIUSD M15 (Wednesdays, 11:00 entry, last-half-hour target), then compare with a placebo that fires at the same time on non-EIA Wednesdays; if no positive excess ATR, drop the line.
**File:** formations/xtiusd_eia_third_halfhour_momentum.yaml

## 2 · NOT-TO-TRADE · WTI daily simple-trend suite (MA cross, momentum, regime, Donchian)
**Rules:** CL=F daily, 2015-2024 (2,513 days). V1: 20/50 MA cross + 10-day ROC momentum. V2: same + 200-day MA regime filter. V3: 20-day Donchian breakout + 200-day regime. V4: regime-switching combination of all. Costs 0.1% per side assumed.
**Source:** https://github.com/KunalFirake-sys/crude-oil-quant (repo read).
**Evidence:** all four variants lost money over 10 years; the best (V4) returned about -0.45% over the whole decade, profit factor 0.91 on 257 trades. This is independent confirmation of our archived `xtiusd_ma_cross_long` (10Y -0.03R/tr on 12 trades) and of the dead Donchian/MA-cross families.
**Critique:** 0.1%/side is below real CFD costs, so live results would be worse; still, the direction of the finding (no edge in simple daily WTI trend) matches our own tests.
**Survives costs?** No. Grossly negative already, and the cost assumption here is optimistic.
**Next step:** none — do not re-file MA-cross, ROC-momentum, daily 200-MA-regime, or daily Donchian on WTI; the whole simple daily trend family is a proven loser.

## 3 · NOT-TO-TRADE · EIA oil report has no tradeable directional reaction (continuation or fade)
**Rules:** XTIUSD around the 10:30 ET Wednesday EIA release. "Continuation": enter with the first move after the release, hold a fixed horizon. "Fade" (NexusFi "Inventory Report Fade"): after the impulse, take the opposite side back toward the pre-report range/VWAP. Same event, two mirror rules.
**Source:** NexusFi CL playbook, https://nexusfi.com/a/strategies/crude-oil-cl-trading-strategies; our archived formation `xtiusd_eia_reaction_continuation` (brief/known.md).
**Evidence:** our own test: 372 events over the archive, excess -0.01 R, i.e. statistically indistinguishable from zero, and -0.24R per trade after costs. Because the mirror (fade) is the negative of this, its gross edge is also ~0 and it fails costs the same way. NexusFi gives no numbers.
**Critique:** the playbook rules are discretionary ("wait for the reaction to exhaust"); the exact signing of any edge would need the surprise vs consensus, which we do not have.
**Survives costs?** No. A ~0R gross directional edge cannot pay 0.05 spread+slippage on XTIUSD.
**Next step:** none for the raw reaction; only the conditional third-half-hour form (item 1) is worth a lookup.

## 4 · RULE · EIA-Wednesday volatility windows (a filter, not a signal)
**Rules:** on EIA Wednesdays, the 10:30-11:00 ET release window and the ~14:00 ET Reuters weekly survey ("tenth half-hour") carry elevated volume/volatility; price moves after the 10:30 release are concentrated in the first 5-10 minutes ("shock" ~60 min). The immediate reaction to an unexpected inventory build is negative and statistically significant over the first 1-30 minutes.
**Source:** brief/known.md context (Wen et al. 2021), Miao, Journal of Futures Markets (2026), https://www.sciencedirect.com/science/article/pii/S1062940826001294 (abstract/snippet only — full text blocked).
**Evidence:** Miao 2026 finds significant negative intraday return impact from EIA surprises lasting 5-10 minutes; Wen et al. 2021 locate the second weekly announcement near 14:00 ET. Direction needs the surprise series, which is not in our data.
**Critique:** actionable only as a filter; the "surprise" sign is unavailable to us, so it cannot be a standalone entry.
**Survives costs?** As a signal, no (needs unreachable consensus data). As a filter, it is neutral on costs but means EIA-Wednesday stops should not be placed inside the 10:30-11:00 range.
**Next step:** use it only to widen stops / avoid the 10:30-11:00 window in any WTI intraday test.

## Good places for future searches
- https://researchers.adelaide.edu.au/profile/ivan.indriawan: full publication list + handles (hdl.handle.net/2440/...) for the EIA paper; a repository PDF may appear here later.
- https://nexusfi.com/a/strategies/crude-oil-cl-trading-strategies: five qualitative CL setups (inventory fade, IB breakout+retest, EMA/HVN pullback) — no numbers.
- https://github.com/KunalFirake-sys/crude-oil-quant: clean 10Y WTI daily backtest harness; useful for what NOT to try.
- https://www.sciencedirect.com/science/article/abs/pii/S0264999319310417: Wen et al. 2021 intraday momentum (USO) — abstract readable, full text blocked.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `xtiusd_eia_third_halfhour_momentum` (formation): Imported: `formations/xtiusd_eia_third_halfhour_momentum.yaml`, untested; the Lab tests it by itself
