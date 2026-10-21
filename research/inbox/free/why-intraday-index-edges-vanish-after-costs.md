# why-intraday-index-edges-vanish-after-costs

Searched: web (academic papers, SSRN/arXiv/Wiley/Elsevier, IEEE, FGV, practitioner write-ups). Result: 5 items. Blocked or empty sites: SSRN (Cloudflare+origin), Wiley full text (403), scispace PDF (HTML shell), FGV bitstream (bot wall), IEEE PDF (502); abstracts/alt-mirrors read instead.

The topic is largely a *why* question, so the payload is economics + one testable survivor and two falsification batteries.

## 1 · NOT-TO-TRADE · ORB does not survive realistic futures costs (pre-registered 225-cell test)
**Rules:** 9 liquid US futures (equity index, metals, energy) × 2 session anchors (09:30 ET cash open / 18:00 ET Globex) × 4 range lengths (5/15/30/60 min) × 3 literature exit rules, plus a vol-threshold comparator.
**Source:** Mulham Fetna, "Opening-Range Breakout Does Not Survive Trading Costs", SSRN 7428398 (2026-09-07). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7428398 (abstract page read; PDF not opened).
**Evidence:** 16 years of 1-minute data (2010–2026), split into fixed exploration/confirmation/reserve windows. 0/225 cells clear the pre-registered bar (t ≥ 2.5 at $25 round-trip). Gross +$1.57M on the confirmation window; **−$6.49M at $25/round-trip**. Median gross edge −0.01 ticks/trade; 155/225 cells within 2 ticks of zero — i.e. the gross breakout edge sits *inside the spread*. 28 cells negative with power; the 5-min range (the literature's favourite) is the worst; the single biggest surviving cell fails a random-anchor control (it is volatility-expansion continuation, not the session open). All 79 claims re-derive from committed evidence via a public harness.
**Critique:** Single author, preprint, non-indexed. But it is the strongest *design* we have seen (pre-registration, power analysis, random-anchor control) and its conclusion is copy of our own failure list.
**Survives costs?** No — this is the textbook illustration of the topic: gross edge ≈ 0 to +1 tick, cost ≈ several ticks. Our NAS100 round-trip (spread 1 + slip 0.5) is a *fraction* of a NAS100 point, but the source's point stands: ORB's gross edge is spread-sized, so retail costs remove it.
**Next step:** Use as our ORB-family kill reference. Adopt the random-anchor control (break the same range length at a random time of day) as a new gate for any opening-range draft.
**File:** none (negative evidence; the ORB strategy is already on our failed list).

## 2 · NOT-TO-TRADE · Retail day traders lose after costs; no learning (Brazil, all trades)
**Rules:** Population study, not a strategy. Mini-Ibovespa index futures, all 19,646 first-time day traders 2013–2015.
**Source:** Chague, De-Losso & Giovannetti, "Day trading for a living?" (2020). Working paper http://repec.eae.fea.usp.br/documentos/Chague_Losso_Giovannetti_47WP.pdf (full PDF read). COVID update: Brazilian Review of Finance 23(1) 2025, https://periodicos.fgv.br/rbfin/article/view/94291.
**Evidence:** Of those persisting >300 days (1,551), **97% lost money** net of exchange+brokerage fees; only 0.4–0.5% out-earned a bank teller (US$54/day); the single best earner made US$310/day at US$2,560/day std dev. Average daily net PnL **−US$48.81**; positive-net share falls monotonically with days traded (29.8% at 1 day → 3.0% at >300) — the casino-signature of costs, not skill. No learning: first-250-trade and later performance are equally negative (−47.34 vs −51.65). COVID update: gross losses R$9.9bn 2020–2023, avg −R$10,200/individual. Earlier studies (Linnainmaa, Jordan & Diltz, Barber et al.) found only 20–36% profitable net.
**Critique:** Futuros Ibovespa is a single index-futures market; individual discipline/selection differ from a mechanical system. Excludes taxes and platform/course fees, so real performance is *worse*. Strengths: full population, actual fills, costs charged.
**Survives costs?** It is the cost result itself. The monotone decay of winners with trade count is the cleanest economic statement of our topic: intraday edges evaporate once frictions are charged repeatedly.
**Next step:** Nothing to test. Cite as the baseline prior whenever a draft claims intraday index edge; require the draft to beat a "−cost per trade" null.

## 3 · FORMATION · Open-range break continues to the close (index futures, 1-min)
**Rules:** Take the high/low of the first `probe_min` minutes after the cash open. Long when price closes above that high, short when it closes below that low; hold in that direction toward the cash close. Paper's best US probe times: **1 min** on E-mini NASDAQ and E-mini S&P 500, **4 min** on E-mini DJIA.
**Source:** Tsai et al. (2019), IEEE Access 7, 32061-32071. https://doi.org/10.1109/ACCESS.2019.2899177 (abstract + ResearchGate/scispace snippets read; full PDF behind IEEE 502/scispace shell).
**Evidence:** 1-min data, DJIA 2003-01→2013-12, S&P 500 and NASDAQ 2001-01→2013-12 (also HSI, TAIEX). Claims **>8% annual return in all five markets, p<3%, with transaction costs**; best 20.28%/yr (TAIEX); "timely" TORB beats plain TRB, which shows **no significant result in any of the five markets**. Signals line up with foreign-institution flow on TAIEX. No Sharpe, no crowding/decay test past 2013.
**Critique:** 1-minute probe with a market stop means paying spread + slippage on entry *and* the stop level is the breakout level, so fills are adverse (the exact convention the nq-intraday audit priced at −15.7% of PnL). Results stop in 2013; US index opening behaviour has changed. Unknown whether "transaction costs" included slippage.
**Survives costs?** Marginal. The US probe times are 1–4 min, i.e. the gross edge is at its largest right at the open where spreads are widest. Our NAS100 round-trip is small in points, so test it — but treat it as a decaying-historical edge, not a proven one.
**Next step:** Backtest TORB probe ∈ {1,2,4,5,15} min on NAS100/US500 M1, next-bar-open fills, and check per-year decay 2013→2026.
**File:** strategies/nas100_torb_t1/v1.tsf.yaml  ·  formations/open_range_break_continuation.yaml

## 4 · NOT-TO-TRADE · Intraday momentum predictability disappears out of sample
**Rules:** Long at the start of the last 30 min if the overnight return is positive, short otherwise; unwind at the close. Variant: fire only when |overnight return| exceeds a threshold.
**Source:** Carlo Rosa, "Understanding intraday momentum strategies", Journal of Futures Markets 42(12), 2022, 2218-2234. https://doi.org/10.1002/fut.22375 (Wiley full text 403; read abstract + vLex summary).
**Evidence:** Gao et al. (2018, SPY 1993–2013) found overnight → last-half-hour predictability (Sharpe ~1.08 timing). Rosa re-examines and the predictability **vanishes out of sample**; the high-predictability regime occurred only Mar–Dec 2020 (COVID). The disappearance "rather than decay" suggests data-mining. A threshold variant improves success rate/Sharpe but the active fraction falls; total return is hump-shaped and the best threshold is >0.
**Critique:** Sample/licence limits; the regime claim is post-hoc (the model is told when the regime was). Still, the OOS disappearance is the point.
**Survives costs?** No. Any last-half-hour index trade holds ~30 min and pays a full round trip for a signal whose gross predictability collapses OOS. Confirms our archived "market intraday momentum" null.
**Next step:** None new; reinforces the failed intraday-momentum family. If revisited, use the Markov/threshold structure as a *regime read* on other drafts.

## 5 · RULE · Short-horizon "reversal" is largely bid-ask bounce (microstructure), not tradeable direction
**Rules:** Diagnostic, not a strategy. Decompose return autocorrelation into a magnitude channel and a sign channel; a lag-1 negative autocorrelation driven by magnitude = bid-ask bounce / stale constituents.
**Source:** Victoria Portnaya, "The Bounce Has No Direction", arXiv:2606.29591 (2026-06-28). https://arxiv.org/abs/2606.29591 (abstract read).
**Evidence:** SPY lag-1 autocorrelation ρ(1)=−0.081 (z=−7.4) is **entirely magnitude** (sign test p=0.11; full test p<10⁻¹²): "a large move yesterday predicts a smaller move today regardless of direction." Only a genuine directional channel at lag 3 (p=0.02). Cross-asset panel: mean reversion confined to equities and sovereign bonds; **commodities, FX and crypto indistinguishable from random walks**. All estimators pass 27 unit tests.
**Critique:** Single-author preprint; SPY-centric. But it formalizes the Roll (1984) mechanism our topic rests on and directly matches our failed short-horizon reversion drafts on FX/gold/crypto.
**Survives costs?** It is the *reason* they cannot: a "reversal" that only shrinks magnitude in both directions cannot be harvested for a trading PnL, and what little directional component exists at lag 3 is inside the spread.
**Next step:** Before testing any 1–3-bar reversion on XAUUSD/FX/crypto, confirm its edge exceeds the round-trip cost — expect it not to.

## Good places for future searches
- https://arxiv.org/list/q-fin.TR/recent: market-microstructure theory is where the "why costs kill it" mechanics live; abstracts fetch plain.
- https://doi.org/10.1109/ACCESS.2019.2899177 (IEEE Access): open access, but PDF currently 502 from here — retry or use a mirror; page numbers 32061-32071.
- http://repec.eae.fea.usp.br: full-text working papers (Chague et al.) fetch as PDF where SSRN is blocked.
- https://periodicos.fgv.br/rbfin: Brazilian Review of Finance open journal; population-level trader-performance studies, no paywall.
- SSRN abstract pages fetch plain but PDFs/Delivery.cfm are Cloudflare+origin blocked — read abstracts and cite the DOI.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #3 `nas100_torb_t1` (strategy): Imported: `strategies/nas100_torb_t1/v1.tsf.yaml`, untested; the Lab tests it by itself
- item #3 `open_range_break_continuation` (formation): Not imported (invalid): dry run: a state, not a one-bar event: 98% of its 45965 true NAS100 M1 bars in the last year follow a true bar (use cross_above / cross_below, or a structure indicator's bos)
