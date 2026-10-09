# chart-patterns-part2 — the rest of Bulkowski's chart-pattern index

Searched: thepatternsite.com pattern pages (root-level URLs), fetched directly + via research
subagents, Oct 2026. **Part 2 of 2** — continues numbering from `chart-patterns-part1.md`
(entries 1–46); entries 47–122 here → 122 patterns catalogued total. Metric conventions are
the same as Part 1 (failure = <5% past breakout; throwback/pullback = return within 30 days;
rank 1 = best of 36–39 big patterns or 22–23 small patterns; "perfect trades" = no commissions,
held to ultimate high/low). Newer pages report avg profit/trade vs benchmark ratio
(universes: 44 stocks / 42 ETFs / 26 crypto) — those ratios are noted where available.

## How to read this file
Same block format as Part 1. Two extra conventions used here:
- **Small-pattern pages** (Section E) rank among ~23 small patterns and measure failure from the
  trend high/low (5%), not from a breakout. Their "avg move" numbers look tiny compared to the
  big patterns — that is the short-term swing, not the ultimate move.
- **Newer pages** (2024–2026 studies) report `$avg profit per trade vs benchmark$` with a ratio
  rank. Ratio < 1.0 = Bulkowski says avoid.

---

## Section D · Continuation and consolidation (47–70)

### 47 · Ascending triangle
- **Kind:** continuation (also reversal off a low). **Direction:** both; breaks up 63% of the time.
- **Rule:** flat resistance top + rising lower trendline; buy on close above the top; volume trends
  down 78% of the time into the breakout.
- **Evidence:** rank 16/39 (up), 30/36 (down); failure 17% up / 38% down; avg +43% / −13%;
  throwback 64% / pullback 63%; meets target 70% up / 44% down; >1,400 perfect trades.
- **TradeLab:** classic consolidation-breakout structure; 46% of *down* breakouts bust back up —
  never pre-commit to direction, wait for the close beyond the line (this is the engine's
  `donchian20_breakout_continuation` logic, but with a shape filter).
- **Sources:** https://thepatternsite.com/at.html

### 48 · Descending triangle
- **Kind:** continuation. **Direction:** both; breaks down more often, but up 53% of breakouts.
- **Rule:** flat floor + falling upper trendline; volume recedes 78%, lowest just before breakout.
- **Evidence:** rank 33/39 (up), 15/36 (down); failure 22% up / 23% down; avg +38% / −15%;
  throwback 60% / pullback 58%; meets target 64% up / 50% down; >1,300 perfect trades.
- **TradeLab:** Bulkowski loved the up-breakout version, but performance roughly halved since the
  1990s — treat all triangle stats as regime-dependent, not invariant.
- **Sources:** https://thepatternsite.com/dt.html

### 49 · Symmetrical triangle
- **Kind:** continuation. **Direction:** both; up 60% of breakouts.
- **Rule:** two converging sloping trendlines; volume trends down 84–86%; heavy breakout volume
  helps; often double-busts back to the original direction.
- **Evidence:** rank 36/39 (up), 34/36 (down) — near the bottom of the table; failure 25% up /
  37% down; avg +34% / −12%; throwback 62% / pullback 65%; meets target 58% up / 36% down;
  >3,000 perfect trades.
- **TradeLab:** very common but Bulkowski's verdict is "performance is awful"; skip as a
  standalone entry signal — only trade after a clean close with volume confirmation.
- **Sources:** https://thepatternsite.com/st.html

### 50 · Flags
- **Kind:** continuation. **Direction:** both; up 60%.
- **Rule:** small (<3 weeks) rectangle tilted *against* a steep flagpole; tight beats loose;
  volume falls 74–77%.
- **Evidence:** unranked (short-term pattern); failure 44% up / 45% down; avg +9% / −8%;
  meets target 46% / 46%; hundreds of perfect trades. Numbers are for the short swing only.
- **TradeLab:** near-miss with archived `bull_bear_flag` — the engine's flag logic existed but was
  killed; failure ≈45% at 5% threshold matches why it never earned its keep.
- **Sources:** https://thepatternsite.com/flags.html

### 51 · Pennants
- **Kind:** continuation. **Direction:** both; up 57%.
- **Rule:** short symmetrical triangle (<3 weeks) atop a flagpole; volume falls 86%.
- **Evidence:** unranked; failure 54% (both directions!) — the worst failure rate in the flag
  family; avg +7% / −6%; meets target 35% / 32%; >1,600 perfect trades. Midpoint ("half-staff")
  rule works only ~30% of the time.
- **TradeLab:** do NOT trade — 54% failure and a midpoint rule that misses more than it hits.
- **Sources:** https://thepatternsite.com/pennants.html

### 52 · High and tight flag
- **Kind:** continuation. **Direction:** up only.
- **Rule:** pause after a ≥90% surge in ≤2 months; buy only on a close above the pattern's highest
  peak (including the flagpole).
- **Evidence:** rank 30/39; failure 15%; avg +39%; throwback 67%; meets target 82% (half-height
  target); 1,028 perfect trades; volume recedes for best performance.
- **TradeLab:** strong target hit-rate; entry must be the close-above-highest-peak test —
  trendline-break entries fail too often (Bulkowski's newer research).
- **Sources:** https://thepatternsite.com/htf.html

### 53 · Rectangle top
- **Kind:** continuation/reversal. **Direction:** both; up 63%.
- **Rule:** horizontal channel entered from below; partial rise predicts a down breakout 75% of the
  time, partial decline predicts an up breakout 79%.
- **Evidence:** rank 4/39 (up) — one of the best big patterns; 32/36 (down); failure 15% up /
  34% down; avg +51% / −13%; throwback 66% / pullback 64%; meets target 78% up / 54% down;
  >1,000 perfect trades; volume trends down 70%.
- **TradeLab:** best-ranked continuation in this file for up-breakouts; horizontal SR box = the
  engine's `sr_multi_touch` context plus a directional edge.
- **Sources:** https://thepatternsite.com/recttops.html

### 54 · Rectangle bottom
- **Kind:** reversal/continuation. **Direction:** both; up 59%.
- **Rule:** horizontal channel entered from above; rising-volume trend outperforms; breakouts near
  the yearly low do best; tall up-breakout patterns much better than short.
- **Evidence:** rank 8/39 (up), 14/36 (down); failure 15% up / 24% down; avg +48% / −16%;
  throwback 64% / pullback 66%; meets target 79% up / 55% down; >900 perfect trades.
- **TradeLab:** partner of double-bottom logic but statistically cleaner (flat second touch).
- **Sources:** https://thepatternsite.com/rectbots.html

### 55 · Flat base
- **Kind:** continuation. **Direction:** up favored.
- **Rule:** long sideways region on a *linear* scale; tops/bottoms need not be flat; buy on close
  above the highs; measure rule = 85% of height up, 50% down from the extremes.
- **Evidence:** unranked; bases <65 days average +41% vs ≥65 days +51% (rectangle-bottom data,
  median base 65 days); meets target 85% up / 50% down.
- **TradeLab:** search on linear scale only (log-scale detection gives different geometry).
- **Sources:** https://thepatternsite.com/FlatBase.html

### 56 · Rising wedge
- **Kind:** reversal/continuation. **Direction:** both; down 60%.
- **Rule:** two up-sloping converging trendlines; wide beats narrow (up breakouts).
- **Evidence:** rank 32/39 (up) / **36/36 — last place (down)**; failure 19% up / **51% down**;
  avg +38% / −9%; throwback 72% / pullback 72%; meets target 63% up / 32% down; >1,400 trades.
- **TradeLab:** downward breakouts are among the worst numbers on the whole site — do not short
  rising-wedge breakdowns without extra confirmation.
- **Sources:** https://thepatternsite.com/risewedge.html

### 57 · Falling wedge
- **Kind:** reversal. **Direction:** both; up 68%.
- **Rule:** two down-sloping converging trendlines; tall beats short; heavy breakout-day volume
  helps.
- **Evidence:** rank 31/39 (up), 27/36 (down); failure 26% up / 29% down; avg +38% / −14%;
  throwback 62% / pullback 74%; meets target 62% up / 29% down; >800 trades; volume down 72–75%.
- **TradeLab:** Bulkowski's own example is titled "why I avoid wedges" — despite being the
  canonical bullish reversal, its rank is poor. Lowest priority.
- **Sources:** https://thepatternsite.com/fallwedge.html

### 58 · Ascending broadening wedge
- **Kind:** reversal/continuation. **Direction:** both; down 52%.
- **Rule:** megaphone tilted up (both lines rise, top steeper); partial rise works 60%, partial
  decline 65%; avoid multi-peak zones overhead.
- **Evidence:** rank 23/39 (up), 33/36 (down); failure 15% up / 31% down; avg +41% / −12%;
  throwback 68% / pullback 62%; meets target 61% up / 71% down; 690 trades.
- **Sources:** https://thepatternsite.com/abw.html

### 59 · Descending broadening wedge
- **Kind:** reversal/continuation. **Direction:** both; up 72%.
- **Rule:** megaphone tilted down; trade only upward breakouts; partial decline predicts an up
  breakout 79% (partial rise just 36%).
- **Evidence:** rank 27/39 (up), 29/36 (down); failure 18% up / 35% down; avg +39% / −13%;
  throwback 62% / pullback 64%; meets target 83% up / 32% down; 757 trades.
- **Sources:** https://thepatternsite.com/dbw.html

### 60 · Measured move up
- **Kind:** reversal (after decline). **Direction:** up.
- **Rule:** rise → corrective retrace → second leg ideally mirroring the first in price and time;
  reality falls short of equal legs; larger corrective retrace → better odds of hitting target.
- **Evidence:** unranked; leg 1 avg +36% in 38 days, correction retraces 48% in 27 days, leg 2
  avg +31% in 33 days; meets target 60%; >1,000 perfect trades.
- **TradeLab:** leg-length projection = the engine's TP logic; the 48% average retrace is the
  number to encode for pullback entries.
- **Sources:** https://thepatternsite.com/mmu.html

### 61 · Measured move down
- **Kind:** reversal (after rise). **Direction:** down.
- **Rule:** decline → bounce → second leg mirroring the first; algorithmic ID wants ≥70% retrace
  for best measure-rule results.
- **Evidence:** unranked; leg 1 avg −20% in 26 days, correction retraces 48% in 21 days, leg 2
  avg −21% in 27 days; meets target 43%; >950 perfect trades.
- **Sources:** https://thepatternsite.com/mmd.html

### 62 · Channels
- **Kind:** continuation. **Direction:** both.
- **Rule:** price trending between two parallel tilted trendlines; trade up channels long, down
  channels short; behaves like a rectangle (Bulkowski's expectation, unstudied).
- **Evidence:** no statistics — Bulkowski: "I haven't studied channels for performance."
- **TradeLab:** concept/structure rather than a signal; use as a regime filter, not an entry.
- **Sources:** https://thepatternsite.com/channels.html

### 63 · Breakaway gap
- **Kind:** event (continuation start). **Direction:** both.
- **Rule:** gap leaving consolidation on high volume, starting a new trend; rarely fills.
- **Evidence:** closes within a week only 1% (up) / 1% (down); median time to close 89 days (up) /
  84 days (down); all gap types share a >1,100-trade sample.
- **TradeLab:** best near the yearly high in bull markets (yearly low in bear); this is the
  strongest of the gap family to fade-fail against (i.e., expect no fill).
- **Sources:** https://thepatternsite.com/gaps.html

### 64 · Area (common/pattern) gap
- **Kind:** event. **Direction:** both.
- **Rule:** gap inside trendless congestion; fills quickly; volume normal after 1–2 days.
- **Evidence:** closes within a week 85% (up) / 90% (down); median time to close 3–4 days.
- **TradeLab:** "closes too quickly to trade" — directly kills the archived gap-fill strategies'
  premise that a quick fill is capturable; mostly spread/slippage noise.
- **Sources:** https://thepatternsite.com/gaps.html

### 65 · Continuation (runaway/measuring) gap
- **Kind:** event (continuation). **Direction:** both.
- **Rule:** gap mid-trend in a straight-line move; marks the halfway point — gap center sits
  50–52% along the very short-term trend; project from there.
- **Evidence:** closes within a week 8% (up) / 15% (down); median time to close 45 days (up) /
  25 days (down).
- **TradeLab:** the midpoint (measuring) rule is a usable TP/entry projection for trend gaps.
- **Sources:** https://thepatternsite.com/gaps.html

### 66 · Exhaustion gap
- **Kind:** event (reversal). **Direction:** both.
- **Rule:** gap at trend end, often tall, on high volume, followed by consolidation or reversal;
  often appears right after a continuation gap.
- **Evidence:** closes within a week 60% (up) / 66% (down); median time to close 6 days (up) /
  5 days (down).
- **Sources:** https://thepatternsite.com/gaps.html

### 67 · Long island
- **Kind:** continuation (island fenced by two non-aligned gaps). **Direction:** both.
- **Rule:** breakout the day after the second gap; islands shorter than 4 months preferred;
  half-island-height target rule.
- **Evidence:** rank 43/56 (up), 34/53 (down) — wider universe than the classic table; failure
  21% up / 27% down; avg +33% / −14%; throwback 53% / pullback 52%; meets target 71% up /
  55% down; >1,000 trades.
- **TradeLab:** as of 9/11/2020 Bulkowski no longer considers it a valid pattern — catalogue for
  completeness, do not implement.
- **Sources:** https://thepatternsite.com/longisland.html

### 68 · Vertical run up
- **Kind:** event. **Direction:** up.
- **Rule:** ≥4 sessions of near-vertical gains with little bar-to-bar overlap (median overlap
  33%); expect the first close below the pattern top.
- **Evidence:** continues higher only 21% of the time; 79% see a first close below the pattern
  top; 22% fully retrace; median retrace 52%; median recovery 27 days; pause ("flag") 18%;
  3,024 runs in 247 stocks, Jul 1995–Jan 2014.
- **TradeLab:** parabolic runs are distribution bait — the 21% continuation number justifies
  fading/skipping momentum chases after 4+ vertical bars.
- **Sources:** https://thepatternsite.com/VerticalRunUp.html

### 69 · Vertical run down
- **Kind:** event. **Direction:** down.
- **Rule:** ≥4 sessions of near-vertical declines, little overlap; gap >$0.25 is a continuation
  gap 75% of the time; half-run-up buy-stop target works 64%.
- **Evidence:** 46% fully retrace the drop; 84% retrace at least partly (median retrace 81%);
  16% keep falling slower; pause occurs 6% of runs; 2,036 runs in 469 stocks, Jul 1995–Jan 2014.
- **TradeLab:** 84% partial-retrace statistic = the mean-reversion basis for dip-buying crashes
  (with the caveat that 16% keep falling).
- **Sources:** https://thepatternsite.com/VerticalRunDown.html

### 70 · Monthly symmetrical triangle
- **Kind:** continuation. **Direction:** up (buy only on upward trendline breakout).
- **Rule:** symmetrical triangle on the monthly chart; volume trends down 64%; up-trending volume
  averaged +140% vs +107%; tall+narrow best; low-third entry best; average hold 367 days.
- **Evidence:** **highest average rise of any pattern Bulkowski studied: +121% (bull, n=124) vs
  S&P +35%**; only 1 of 124 bull samples rose <15%; 83% rose >45%; tall+narrow avg +262% (n=16);
  147 triangles from 788 stocks, Jan 1988–Jul 2006; thin sample — expect change.
- **TradeLab:** monthly-scale, 367-day hold — out of scope for M1–H4 execution, but the best
  long-horizon bias filter in the whole catalogue.
- **Sources:** https://thepatternsite.com/msymtri.html

---

## Section E · Small patterns, 1–5 bars (71–97)

### 71 · NR4 (narrow range 4)
- **Kind:** small (4-bar). **Direction:** both.
- **Rule:** today's range narrower than each of the prior three; breakout = close beyond the
  four-bar range.
- **Evidence:** rank 7/23; failure 46% up / 48% down (bull); avg +7% / −6%; meets target 55%;
  1,200 stocks (1-in-50), Jan 1990–Mar 2013; ratio 1.27 (rank 21/44 stocks), 1.20 ETF, 0.70 crypto.
- **TradeLab:** near-miss with killed `nr7_breakout`; beats random only "not by much" — confirms
  the kill was right.
- **Sources:** https://thepatternsite.com/NR4.html

### 72 · NR7 (narrow range 7)
- **Kind:** small (7-bar). **Direction:** both.
- **Rule:** today's range is the narrowest of the last seven; breakout = close beyond the range.
- **Evidence:** rank 11/23; failure 46% up / 47% down (bull); avg +7% / −6%; meets target 43%;
  1,201 stocks (1-in-25), Jan 1990–Mar 2013, 29,021 trades; ratio 1.13 stocks / 1.20 ETF /
  0.79 crypto. NR7-2 (two narrow days) is stronger.
- **TradeLab:** killed `nr7_breakout` — stats agree (46–47% failure); Bulkowski does use NR7 in
  his own chart-pattern indicator, so keep it as a *volatility filter*, not a signal.
- **Sources:** https://thepatternsite.com/nr7.html

### 73 · Inside days
- **Kind:** small (2-bar). **Direction:** both.
- **Rule:** second bar's high/low inside the first bar's range; breakout = close beyond either edge.
- **Evidence:** rank 10/23; failure 32% up / 39% down (bull); avg +10% / −8%; meets target 80%;
  continuation 62% of the time; 1,260 stocks, 29,641 samples, Dec 1989–Jan 2013; ratio 1.30
  stocks / 0.82 ETF (avoid) / 0.73 crypto (avoid).
- **TradeLab:** killed `inside_bar_breakout` — the shape itself is fine (80% target hit in
  stocks) but ETF/crypto fail the benchmark; restrict to stocks/FX with trend alignment.
- **Sources:** https://thepatternsite.com/InsideDays.html

### 74 · Outside days
- **Kind:** small (2-bar). **Direction:** both.
- **Rule:** second bar trades beyond both sides of the first; breakout = close outside the range.
- **Evidence:** rank 6/23; failure 32% up / 40% down (bull); avg +10% / −8%; meets target 82%;
  continuation 63%; 1,258 stocks, 29,725 samples, Dec 1989–Jan 2013; ratio 1.38 stocks / 0.98
  ETF / 0.73 crypto ("dismal failure" in crypto, avoid ETFs).
- **Sources:** https://thepatternsite.com/OutsideDays.html

### 75 · Hook reversal (both)
- **Kind:** small (2-bar inside day). **Direction:** both — HRU headlines down-breakouts, HRD
  headlines up-breakouts.
- **Rule:** two-bar inside day; HRU last bar opens near high/closes near low (in uptrend), HRD
  mirror (in downtrend).
- **Evidence:** HRU rank 16/23, failure 49% down, avg −6%/+7%, target 63%, 23,120 trades; HRD
  rank 9/23, failure 42% up, avg +8%/−6%, target 69%, 18,543 trades; 1,201 stocks, 1990–2013.
  **Supposed to reverse but 52%/51% continue**; crypto: HRD worst (−0.17 ratio, last of 26).
- **TradeLab:** label is a lie — these are continuation-leaning; do not use as reversal triggers.
- **Sources:** https://thepatternsite.com/HRU.html, https://thepatternsite.com/HRD.html

### 76 · Key reversal (both)
- **Kind:** small (2-bar outside day). **Direction:** both.
- **Rule:** KU: opens above prior close, closes below prior low, high exceeds prior high (uptrend);
  KD mirror (downtrend).
- **Evidence:** KU rank 16/23, failure 45%/50%, avg +7%/−6%, target 71%, 13,177 trades; KD rank
  **3/23**, failure 43%/50%, avg +7%/−7%, target 69%, 11,985 trades; 1,189 stocks, 1990–2013;
  51% continue in the trend direction anyway; ratios 1.09 (KU) / 1.36 (KD) stocks.
- **TradeLab:** near-miss with killed `key_reversal_bar` (the v1 concept) — KD ranks 3/23 but the
  51% continuation rate means context (trend age, SR level) does the work, not the bar shape.
- **Sources:** https://thepatternsite.com/KRU.html, https://thepatternsite.com/KRD.html

### 77 · Key reversal bar v2 (both)
- **Kind:** small (1-bar). **Direction:** KRB2 up; KRB2Bear down (78% break down).
- **Rule:** one tall bar opening well beyond the prior close but closing back near/through it.
- **Evidence:** KRB2 rank 4/35, **$135.16/trade vs $62.36 benchmark (ratio 2.17)**, 489 stocks,
  1,945 trades, 1990–2025 — but ETFs flop ($49.57 vs $49.24); volume test cuts it to $101.77.
  KRB2Bear: up-breakout test +$91.56 vs $32.55 (2.81); **down-breakout trades LOST $96.17**
  (1,638 trades); ETF up-breakouts $4.64 vs $38.39 (don't trade).
- **TradeLab:** the direct heir of killed `key_reversal_bar`; stock-only, up-breakout-only is the
  defensible slice.
- **Sources:** https://thepatternsite.com/KRB2.html, https://thepatternsite.com/KRB2Bear.html

### 78 · Closing price reversal (both)
- **Kind:** small (1-bar). **Direction:** CPRU down, CPRD up.
- **Rule:** open near one extreme, close near the other, close beyond the prior close.
- **Evidence:** **CPRU rank 23/23 — worst of the small patterns** (failure 52% down in bull;
  shorting lost $137.97/trade; yet its up-breakout target test made $64.48 vs $32.55); CPRD rank
  23/23, failure 43%, avg +8%, target 72%; 1,199 stocks, 1990–2013; ratios 1.98 (CPRU up-breakout
  slice) / 1.03 (CPRD).
- **TradeLab:** headline ranks are last place — only the CPRU long-side exit slice has edge.
- **Sources:** https://thepatternsite.com/CPRU.html, https://thepatternsite.com/CPRD.html

### 79 · Open-close reversal (both)
- **Kind:** small (1–2 bars). **Direction:** both.
- **Rule:** closes back inside the prior bar's range after opening beyond it; breaks out randomly.
- **Evidence:** OCRU rank **2/23**, failure 45%/50%, target 84%, 6,167 trades; OCRD rank 5/23,
  failure 42%/51%, target 82%, 5,061 trades; 1,149 stocks, 1990–2013; reverses only ~50% of the
  time (label misleading); ratios 1.76 / 1.18.
- **Sources:** https://thepatternsite.com/OCRU.html, https://thepatternsite.com/OCRD.html

### 80 · Pivot point reversal (both)
- **Kind:** small (2-bar). **Direction:** both.
- **Rule:** second bar closes beyond the prior bar's extreme (reversal claim).
- **Evidence:** PPRU rank 15/23, failure 43%, target 80%, 19,676 trades; PPRD rank 17/23,
  failure 43%, target 77%, 18,627 trades; 1,125 stocks, 1990–2013; **reverses only 33%/31% of
  the time**; ratios 1.83 / 1.31.
- **TradeLab:** same verdict as hooks — reversal names, continuation statistics.
- **Sources:** https://thepatternsite.com/PPRU.html, https://thepatternsite.com/PPRD.html

### 81 · Wide ranging day reversal (both)
- **Kind:** small (1-bar, range ≥3× one-month average). **Direction:** both.
- **Rule:** unusually tall bar closing at the "wrong" extreme; weak measure rule because the bar
  itself is tall (tests relaxed to 2× height).
- **Evidence:** WRDU rank 12/23, failure 39%, target 40%, 4,291 trades; WRDD rank **4/23**,
  failure 43%, target 42%, 3,357 trades; 1,138 stocks, 1990–2013; ratios: WRDD 3×-height test
  **$200.40 vs $32.55 = 6.16, rank 1 of 44 stock patterns** (only 460 trades; 2× cut = $91.83).
- **TradeLab:** near-miss with killed `wide_range_bar_followthrough`; the top-ranked ratio comes
  from a small slice — promising but needs out-of-sample proof before resuscitating.
- **Sources:** https://thepatternsite.com/WRDUR.html, https://thepatternsite.com/WRDDR.html

### 82 · One-day reversal, top and bottom
- **Kind:** small (isolated tall bar, open/close at the far extreme, flanked by shorter bars).
- **Direction:** ODRT down, ODRB up.
- **Evidence:** ODRT rank 20/23, failure 48% bull / 31% bear, −6%/−10%, target 67%, shorting lost
  $97.80/trade; ODRB rank 20/23, failure 39% / 31%, +8%/+10%, target 73%; 1,160 stocks, 1990–2013;
  ODRB has the best small-pattern ETF win/loss seen (61%); rare (4,790 / 5,532 trades).
- **Sources:** https://thepatternsite.com/ODRT.html, https://thepatternsite.com/ODRB.html

### 83 · Upside weekly reversal
- **Kind:** small (2 weekly bars). **Direction:** both.
- **Rule:** after a weekly downtrend, an outside week closing above the first bar's high.
- **Evidence:** rank 8/23; failure 16%; avg +19%; meets target 70%; reversal 67% of the time;
  1,233 stocks, Dec 1989–Feb 2013; newer test: $248.34 vs $253.78 benchmark (ratio 0.98,
  rank 39/44) — **ETF verdict: "Don't trade the pattern."**
- **Sources:** https://thepatternsite.com/WeeklyRevsUpside.html

### 84 · Downside weekly reversal
- **Kind:** small (2 weekly bars). **Direction:** both.
- **Rule:** after a weekly uptrend, an outside week closing below the first bar's low.
- **Evidence:** rank 22/23; failure 24%; avg −12% (bear-market continuation −26%); meets target
  52%; 1,234 stocks, Dec 1989–Dec 2012; newer test $224.21 vs $200.96 (ratio 1.12, rank 30/44);
  best as bear-market continuation; the 7%-stop variant ranks 1/23 at $132.39.
- **Sources:** https://thepatternsite.com/WeeklyRevsDownside.html

### 85 · Gap2H
- **Kind:** small (3-bar continuation). **Direction:** up.
- **Rule:** gap higher, then two bars with higher highs and lows; third bar's low stays below the
  second bar's high.
- **Evidence:** rank 21/23; failure 34%; avg +10%; target 53%; continuation 72% of the time;
  1,225 stocks, Dec 1989–Feb 2013; ratio **1.86, rank 11/44** ($154.46 vs $83.91, downtrend
  entry strongest); ETF 1.67; crypto "doesn't usually gap".
- **TradeLab:** one of the better small-pattern ratios in a *downtrend* (bounce context), not the
  classic trend-following use.
- **Sources:** https://thepatternsite.com/Gap2H.html

### 86 · 3DC (3-day compression / trend compression)
- **Kind:** small (3-bar). **Direction:** up.
- **Rule:** third bar's height < one-third of bars 1+2 combined; position irrelevant.
- **Evidence:** ratio 1.25, rank 23/44 ($104.70 vs $83.91 downtrend; $87.83 vs $73.54 uptrend);
  ETF 1.08; crypto both worse than benchmark — **"Don't use this pattern to trade
  cryptocurrencies"**; 490 stocks, 94 ETFs.
- **Sources:** https://thepatternsite.com/3DC.html

### 87 · 3-Bar
- **Kind:** small (3-bar). **Direction:** up.
- **Rule:** first closes below prior close, middle dips below both neighbors, last closes above
  both neighbors' highs.
- **Evidence:** rank 22/34; up breakout 85% of the time; ratio 1.23, rank 25/44 ($90.81 vs
  $73.54); ETF 0.99; crypto 1.14; 489 stocks, 1990–2024. Bulkowski: **"Performance sucks"**,
  "Don't use this pattern in ETFs."
- **Sources:** https://thepatternsite.com/3Bar.html

### 88 · 3L-R (three lows reversal)
- **Kind:** small (4-bar). **Direction:** up.
- **Rule:** two successively lower lows, then a bar whose high exceeds the first bar's high.
- **Evidence:** rank 14/23; failure 38%; avg +9%; target 56%; 1,242 stocks, Dec 1989–Feb 2013;
  ratio 1.06, rank 34/44; ETF 0.95, crypto 0.79 — **"isn't worth trading" in ETFs, "don't trade
  crypto"**. Inverted variant exists (rank 40/44 stocks, 0.91).
- **Sources:** https://thepatternsite.com/3L-R.html

### 89 · Shark-32
- **Kind:** small (3-bar, two consecutive inside days). **Direction:** both.
- **Rule:** successively lower highs and higher lows; last bar not a four-price doji.
- **Evidence:** rank 18/23; failure 32%; avg +11%; throwback 64%; target 72%; 1,189 stocks,
  23,492 patterns, Jan 1990–Jan 2013; ratio 1.07 stocks (gains decayed 13% in the 1990s → 9% in
  the 2010s); ETF 1.29 (up) / 0.58 crypto (down) — "avoid in crypto".
- **Sources:** https://thepatternsite.com/Shark32.html

### 90 · 2-Dance
- **Kind:** small (2-bar, long wicks). **Direction:** up.
- **Rule:** shadows ≥3× body height, longer shadow ≥2× the shorter; ideally bar1 long lower wick,
  bar2 long upper wick.
- **Evidence:** ratio 1.22 stocks (rank 26/44), 1.50 ETF (10/42), 1.53 crypto (4/26); $83.54 vs
  $48.01 (downtrend reversal best); 7,241 stock trades, 1990–2024; don't short or trade busted
  versions; doji/inside-day second bar helps.
- **Sources:** https://thepatternsite.com/2Dance.html

### 91 · 2-Did
- **Kind:** small (2-bar: two tall bars, second an inside day). **Direction:** up.
- **Rule:** both bars ≥1.5× the 22-day average height; second bar inside the first.
- **Evidence:** ratio **2.15, rank 6/44 stocks** ($103.39 vs $48.01 uptrend; $112.40 vs $68.70
  downtrend); **ETF worst of 42 (0.09)** — "Don't trade the 2-did in ETFs"; 497 stocks,
  1990–2024.
- **Sources:** https://thepatternsite.com/2Did.html

### 92 · 2-Tall (Tall Dance)
- **Kind:** small (2-bar). **Direction:** up.
- **Rule:** two adjacent bars each ≥1.5–2× the prior month's average bar height; up breakouts only.
- **Evidence:** **ratio 3.12 rank 2 / 44 stocks, 3.67 rank 1 / 42 ETFs, 3.63 rank 1 / 26 crypto
  — the single best small pattern across all three universes**; $142.63 vs $48.01 (stocks up),
  $214.49 vs $68.70 (stocks down), crypto $779.98 vs $214.65; rare in ETFs/crypto (crypto n=58
  up); avoid the ETF downtrend version (loses $42.03/trade).
- **TradeLab:** top candidate for implementation — 2-tall-bar momentum with an up-breakout filter.
- **Sources:** https://thepatternsite.com/TallDance.html

### 93 · Fakey (bullish/bearish)
- **Kind:** small (4-bar). **Direction:** up (FakeyBull).
- **Rule:** inside day, then two bars of falling highs/lows; valid only if price later rises above
  the pattern high.
- **Evidence:** failure **47%** ("very high failure rate"), avg +22% (perfect-trade basis);
  4,219 perfect trades, 519 stocks, Jan 2010–Jun 2018; ratio 1.25, rank 24/44; ETF 1.55 (up),
  1.37 (bear); crypto 1.34; avoid fakey in ETF downtrends ($72.38 vs $83.76).
- **Sources:** https://thepatternsite.com/FakeyBull.html

### 94 · Turn-key (bullish/bearish) — NOT-TO-TRADE
- **Kind:** small (4-bar zigzag). **Direction:** up / down.
- **Evidence:** up-breakout 73%, down-breakout 71% — but ratios: stocks 0.71 (bull, 42/44) and
  0.88 (bear, 41/44); ETFs 0.61 / 0.67; crypto 0.69; shorting test lost $96–100/trade;
  2,111 + 1,869 stock trades.
- **TradeLab:** **NOT-TO-TRADE** — Bulkowski: "Look elsewhere for a better performing pattern" /
  "Avoid trading using this pattern."
- **Sources:** https://thepatternsite.com/TurnkeyBull.html, https://thepatternsite.com/TurnkeyBear.html

### 95 · 2-Step (bullish/bearish) — NOT-TO-TRADE
- **Kind:** small (5-bar). **Direction:** up (2StepBull).
- **Evidence:** up-breakout 79%, but **worst of 44 stock patterns: ratio 0.49** ($15.27 vs
  $102.71 uptrend; $64.58 vs $131.16 downtrend); ETF 1.74 (few samples); 430 + 376 stock trades.
- **TradeLab:** **NOT-TO-TRADE** — "Don't trade using this pattern."
- **Sources:** https://thepatternsite.com/2StepBull.html

### 96 · 2-Close (bullish/bearish)
- **Kind:** small (3-bar). **Direction:** up (2Closebull).
- **Rule:** three lower-low bars where the last closes above both prior closes.
- **Evidence:** up-breakout 71%; height target hit 38%; ratio 1.05, rank 35/44 ($76.96 vs $73.54);
  ETF 0.61, crypto 0.81 — "poor performer… Look elsewhere", avoid in ETFs and crypto;
  bearish variant ranks 31/44 (1.11).
- **Sources:** https://thepatternsite.com/2Closebull.html

### 97 · Double key reversal (bullish/bearish)
- **Kind:** small (3-bar). **Direction:** up.
- **Rule:** first bar closes in its lower 25%; second and third make lower lows but each close
  above the prior close.
- **Evidence:** ratio 1.00, rank 38/44 stocks ($36.97 vs $73.54 uptrend; $84.06 vs $83.91
  downtrend); ETF 1.14; crypto 2.06 (few trades); bearish variant 0.67 (rank 43/44).
- **TradeLab:** Bulkowski's caveat applies to the whole family: "A winning pattern may result in
  losses in actual trading."
- **Sources:** https://thepatternsite.com/DoubleKeyBull.html

---

## Section F · The rest of the index: scallops, horns, shapes, events (98–122)

### 98 · Ascending scallop
- **Kind:** continuation (large). **Direction:** both; breaks up 83% in bull markets.
- **Rule:** J-shaped rounded turn — two peaks with a rounded valley between, right peak higher;
  heavy breakout volume and middle-third yearly range perform best.
- **Evidence:** rank 20/39 (up), 22/36 (down); failure 11% up / 23% down; avg +42% / −15%;
  throwback 68% / pullback 64%; meets target 62% up / 29% down; >1,600 perfect trades.
- **Sources:** https://thepatternsite.com/ascscallop.html

### 99 · Descending scallop
- **Kind:** continuation (large). **Direction:** both; breaks down 78% of the time.
- **Rule:** backward-J, left peak higher than right, rounded valley; up-breakout scallops
  reversing a downtrend do best.
- **Evidence:** rank 29/39 (up), 12/36 (down); failure 14% up / 18% down; avg +39% / −16%;
  throwback 67% / pullback 65%; meets target 52% up / 34% down; >2,000 trades (updated 8/26/2020).
- **Sources:** https://thepatternsite.com/descscallops.html

### 100 · Ascending + inverted scallops
- **Kind:** continuation (large). **Direction:** up (95% up breakouts).
- **Rule:** right half of an umbrella — straight rise, rounded top, small decline; right end
  typically retraces 54% of the prior rise; avoid if price drops below the pattern start.
- **Evidence:** rank 14/39 (bull-market up breakouts); failure 9%; avg +45%; throwback 66%;
  meets target 64%; n=1,776 perfect trades.
- **Sources:** https://thepatternsite.com/aiscallop.html

### 101 · Inverted + descending scallops
- **Kind:** continuation (large). **Direction:** both.
- **Rule:** inverted-J with rounded top falling to the end low; tall beats short; throwbacks hurt.
- **Evidence:** rank 9/39 (up), 10/36 (down); failure 16% up / 17% down; avg +47% / −16%;
  throwback 58% / pullback 66%; meets target 62% up / 29% down; >1,500 trades (updated
  8/27/2020); discovered by Bulkowski mid-2004.
- **Sources:** https://thepatternsite.com/idscallops.html

### 102 · Horn bottoms (weekly)
- **Kind:** small (3-bar weekly). **Direction:** up.
- **Rule:** two parallel downward price spikes separated by one week; confirm on close above the
  3-week high.
- **Evidence:** rank 2/3 (weekly); failure 6%; avg +59%; meets target 74%; >1,000 perfect trades;
  ratio rank 4/44 stocks ($620.02 vs $259.81, 2.39). Weekly beats daily; downtrend horns do
  especially well but trades are few.
- **Sources:** https://thepatternsite.com/hornb.html

### 103 · Horn tops (weekly)
- **Kind:** small (3-bar weekly). **Direction:** down.
- **Rule:** two parallel upward spikes separated by a week; confirm on close below the 3-week low.
- **Evidence:** rank 1/2 (weekly); failure 9%; avg −19%; meets target 54%; 843 perfect trades;
  usually signals trend change within 2 months; avoid near the end of a downtrend.
- **Sources:** https://thepatternsite.com/hornt.html

### 104 · V pivot (weekly)
- **Kind:** small (3-bar weekly). **Direction:** up.
- **Rule:** middle bar's low ≥2% below both neighbors (V shape); confirm on close above the
  highest of the three bars.
- **Evidence:** unranked (would place 3rd of 4 weekly); failure 8%; avg +55%; meets target 74%;
  ~1,400 perfect trades; only 51% are true downtrend reversals; heavy breakout volume helps;
  identified by Vicky Wong (2020).
- **Sources:** https://thepatternsite.com/VPivot.html

### 105 · Inverted V pivot (weekly)
- **Kind:** small (3-bar weekly). **Direction:** down.
- **Rule:** middle bar's high ≥2% above both neighbors; confirm on close below the lowest of the
  three.
- **Evidence:** unranked (would place 1st of 3, 3-way tie); failure 11%; avg −19%; meets target
  41%; ~1,400 perfect trades; 63% lead in uptrends; prolific — Bulkowski catalogued only 1 of
  every 5 (project targets conservatively).
- **Sources:** https://thepatternsite.com/InvVPivot.html

### 106 · Dead-cat bounce
- **Kind:** event/reversal. **Direction:** down.
- **Rule:** sharp news-driven drop (~31% avg), a bounce, then renewed decline to a lower low.
- **Evidence:** event decline −31%, bounce +28% over 23 days, post-bounce −30% over 49 days;
  58% close the gap within 6 months; 26% form a second bounce ≥15% within 3 months; "hundreds of
  perfect trades"; not covered in the 3rd-edition book.
- **TradeLab:** the bounce is real (+28%/23d) but is followed by another −30% — bounce-long only
  with a hard time stop; matches why `fx_weekend_gap_fill` style mean reversion needed caps.
- **Sources:** https://thepatternsite.com/dcb.html

### 107 · Inverted dead-cat bounce
- **Kind:** event/reversal. **Direction:** down after an up-spike.
- **Rule:** news-driven jump ≥5%, brief higher high, then slower decline; sell the day after the
  initial rise.
- **Evidence:** "tens of thousands" of samples across bull and bear markets, no headline stats;
  avoid takeover rumors (they stay high); results vary widely.
- **Sources:** https://thepatternsite.com/idcb.html

### 108 · 2B (Sperandeo)
- **Kind:** reversal. **Direction:** both.
- **Rule:** price nudges past an earlier peak/valley then reverses; tops: 1st peak ≥4% below 2nd;
  bottoms: 1st valley ≥4% above 2nd.
- **Evidence:** bottoms avg +43%, tops avg −16% (median −7% all tops); **beat the all-peaks
  benchmark only 34% (tops) / 33% (bottoms) of the time**; 41,702 tops + 14,890 bottoms,
  468 stocks, 2010–2020.
- **TradeLab:** the headline claim fails its own benchmark test — do not implement as a
  standalone reversal trigger; the Ironwood "below random" follow-up was not found on this page
  (n/a), but Bulkowski's own numbers say the same thing.
- **Sources:** https://thepatternsite.com/2B.html

### 109 · Ugly double bottom
- **Kind:** reversal. **Direction:** up.
- **Rule:** double bottom whose second low sits 5–15% above the first; confirm on close above the
  peak between them.
- **Evidence:** rank 23/41 (up breakouts); failure 15%; avg +41%; throwback 64%; meets target
  63%; n=4,376 perfect trades, 1,326 stocks, Jul 1991–Jul 2025; slightly beats regular double
  bottoms (41% vs 37%); avoid breakouts near the yearly low; discovered by Bulkowski, March 2006.
- **TradeLab:** relevant to killed `double_bottom_top` — the slanted (asymmetric) second touch
  outperforms the textbook symmetric version.
- **Sources:** https://thepatternsite.com/udb.html

### 110 · Multi-peaks top
- **Kind:** reversal. **Direction:** down.
- **Rule:** flat top with ≥4 peaks near the same price and an irregular bottom; confirm on close
  below the lowest valley.
- **Evidence:** rank 10/37; failure 21%; avg −16%; pullback 63%; meets target 54%; n=657 perfect
  trades. 2B-variant better (failure 14%, decline 18%, target 57%); ≥91-day width: decline 20%,
  failure 12%.
- **TradeLab:** multi-touch resistance with a defined trigger — maps cleanly onto `sr_multi_touch`
  (which the engine killed) but with a directional break rule added.
- **Sources:** https://thepatternsite.com/MultiPeaks.html

### 111 · Three peaks and spike
- **Kind:** reversal. **Direction:** down (index entry; statistics not fetched as a separate page —
  covered via MultiPeaks index row).
- **Rule:** see the index entry "3-peaks and spike"; related family: 3 falling peaks, 3 peaks &
  domed house (both in Part 1).
- **Evidence:** n/a (page not opened individually — marked snippet-only/unverified).
- **Sources:** https://thepatternsite.com/chartpatterns.html (index row "3-peaks and spike")

### 112 · Cat's ears
- **Kind:** reversal. **Direction:** down. **Scale:** daily.
- **Rule:** bearish double-top-like shape after a steep decline — pause, left ear, scalp, lower
  right ear, scalp-line break; based on Siligardos (S&C, Dec 2012).
- **Evidence:** **no statistics — Bulkowski has neither tested performance nor verified the ID
  guidelines.**
- **TradeLab:** catalogue only; never implement untested geometry.
- **Sources:** https://thepatternsite.com/CatsEars.html

### 113 · Diving board (weekly)
- **Kind:** reversal. **Direction:** up. **Scale:** weekly.
- **Rule:** flat-bottomed base, straight-line plunge, then recovery; buy on close above the
  pattern top; wider boards (>204-day median width) do better (80% vs 67%).
- **Evidence:** rank 1/3 (weekly); failure 4%; avg **+73%**; 71% return to the board bottom
  (support); n=760 perfect trades, 513 stocks, May 1990–Jun 2019; avoid a second lower plunge.
- **Sources:** https://thepatternsite.com/DivingBoard.html

### 114 · Pothole (daily-scale diving board)
- **Kind:** continuation/reversal. **Direction:** up. **Scale:** daily.
- **Rule:** flat "road" of support, a dip below it, then recovery shooting above the pattern top;
  best near trend start (<142-day trend), near yearly low, taller/wider than the 8%/26-day
  medians.
- **Evidence:** unranked (would be 4/40); failure 9%; avg +51%; throwback 66%; meets target 86%;
  n=755 perfect trades (bull market, up breakouts); rare.
- **Sources:** https://thepatternsite.com/Pothole.html

### 115 · Trading knots (congestion as support)
- **Kind:** setup/study, not a chart pattern. **Direction:** down targets after double-top breakouts.
- **Rule:** ≥3 overlapping bars in an uptrend act as support/targets after double-top breakouts.
- **Evidence:** knot-as-support works 64% (n=173 simulations); knot near confirmation predicts a
  measure-rule decline 70% (90/129 tests); pullback after breakout ~66%; only double tops tested;
  distances eyeballed manually — "your results may vary."
- **Sources:** https://thepatternsite.com/TradingKnots.html

### 116 · Price mountain
- **Kind:** phenomenon/event (not a ranked pattern). **Direction:** up then bearish aftermath.
- **Rule:** large multi-year rise reversing into a tall peak; the page studies recovery time.
- **Evidence:** average 6.0 years (median 4.7) to retake the peak; 38% fail a new high within
  1 year; 23% never exceed it; n=731 (2021), 749 (2013), ≥5,598 (1981–2006); recovery lengthens
  with bull-run length.
- **Sources:** https://thepatternsite.com/mountain.html

### 117 · Price mirrors
- **Kind:** concept (support/resistance forecast). **Direction:** both.
- **Rule:** prior peaks/valleys reappearing at similar price levels later; matter only when price
  is ready to reverse; work on all timeframes.
- **Evidence:** no statistics on the page.
- **Sources:** https://thepatternsite.com/Mirrors.html

### 118 · Right-angled ascending broadening formation
- **Kind:** reversal/continuation. **Direction:** both; up 55% of breakouts.
- **Rule:** megaphone with a horizontal bottom line and rising top line; ≥5 touches; partial rise
  works 61%, partial decline 80%.
- **Evidence:** rank 18/39 (up), 25/36 (down); failure 15% / 28%; avg +43% / −14%; throwback 68% /
  pullback 63%; meets target 67% / 40%; n=551 up, 455 down; overhead resistance is the main trap.
- **Sources:** https://thepatternsite.com/rabfa.html

### 119 · Right-angled descending broadening formation
- **Kind:** reversal/continuation. **Direction:** both; up 64% of breakouts.
- **Rule:** megaphone with a horizontal top line and falling bottom line; ≥5 touches; avoid a
  fast rise into it.
- **Evidence:** rank 19/39 (up), 18/36 (down); failure 21% / 23%; avg +43% / −15%; throwback 64% /
  pullback 69%; meets target 65% / 51%; n=601 up, 335 down; Bulkowski: "not a chart pattern
  you'll want to curl up with."
- **Sources:** https://thepatternsite.com/rabfd.html

### 120 · Partial rise / partial decline (breakout pre-signal)
- **Kind:** continuation signal inside rectangles/broadening patterns. **Direction:** partial
  rise → down breakout; partial decline → up breakout.
- **Rule:** partial rise = price rises off the lower line but stalls before the top line;
  partial decline = dips off the upper line but holds above the bottom.
- **Evidence:** partial rise predicts down breakouts 14–74% depending on pattern; partial decline
  predicts up breakouts 35–91%; avg move with/without: rise −13% vs −14% ("statistical tie"),
  decline **+33% vs +29% (having one improves gains)**; n=5,959 pool, 1989–2013. Rectangle-top
  version: rise → down 75%, decline → up 79%.
- **TradeLab:** the decline-side pre-signal is the usable half — pair with rectangle tops.
- **Sources:** https://thepatternsite.com/partrises.html, https://thepatternsite.com/partdecline.html

### 121 · Carl V (bullish + bearish)
- **Kind:** reversal (5-turn XABCD, broadening-like). **Direction:** both variants exist.
- **Rule:** minor low X → broadening ABCD (C above A, D below B in the bullish version);
  breakout = close above C (up) or below X (down); Vanhaesendonck's entry = 25% of XC height
  from D, stop a penny beyond D, breakeven stop at 50%, scale out half at 100% of XC, exit rest
  at a pivot / 200%.
- **Evidence (bullish):** not ranked; failure 1%; avg +63%; throwback 65%; meets target 57%;
  1,379 perfect trades (measured from the low at D, not a breakout); 2,474 patterns found Jul
  1996–Sep 2020; entry test at 25%: 49% win, $0.55 P/L, payoff 174%, expectancy 34 — 65% reach
  the 50% target, 20% the 100% target, 4% the 200% target. Reversals vs continuations: gains
  44% vs 39%, failures 16% vs 20%.
- **Evidence (bearish):** not ranked; failure 24%; avg −14%; pullback 63%; meets target 36%;
  1,619 perfect trades (measured from D); 4,300 patterns, Sep 1992–Oct 2020; **Bulkowski could
  not make it profitable on daily stocks** — only the bearish-pivot entry made money (expectancy
  +1), and most entries lost (10–35% down tests: −6 to −23); 54% break out upward anyway.
- **TradeLab:** bullish version's 1%/63%/57% numbers look spectacular but are measured from D
  (entry inside the pattern), not from a breakout — not comparable to Part-1 stats; the bearish
  version is a NOT-TO-TRADE on US daily stocks.
- **Sources:** https://thepatternsite.com/CarlVBull.html, https://thepatternsite.com/CarlVBear.html

### 122 · Busted patterns (family)
- **Kind:** breakout-failure reversal family. **Direction:** both.
- **Rule:** price breaks out, travels ≤10%, then reverses and closes beyond the opposite side —
  the failed move often runs harder than the original.
- **Evidence:** example stats — 286 busted triple bottoms avg +37% vs 145 busted triple tops avg
  +42%; triple-top busts occur 19% single-bust, 1% double, 1% triple-or-more. Dedicated pages:
  busted ascending/descending triangles, double bottoms, double tops, H&S tops/bottoms,
  rectangles, symmetrical triangles, triple bottoms/tops, plus a BustPerformance.html stats page.
- **TradeLab:** the "failed move runs harder" thesis is the anti-fade logic the engine's
  `turtle soup`/fakeout entries try to exploit — the bust-performance page is the next fetch
  if this family gets implemented.
- **Sources:** https://thepatternsite.com/Busted.html

---

## Candlestick aggregates (seed for Part 3)

The full candlestick catalogue (~103 individual patterns with per-pattern statistics) is
**Part 3** — individual candle pages carry their own stat tables, so it needs a dedicated run.
What exists as aggregate pages on the site (verified Oct 2026):

- `CandleContinue.html` / `CandleReverse.html` — top-10 continuation and reversal candle
  performance lists (short top-10s, not full tables).
- `CandlePerformers.html` — best/worst candle performers summary.
- `CandleEntry.html`, `CandleTips.html`, `CandleCPBkout.html` — identification and breakout tips.
- **`candleperf.html` 404s** — the once-linked full candle performance table is gone.
- `rank.html` and `id75.html` are **chart-pattern** rankings only (39 up / 36 down rows) —
  there is no candlestick equivalent of the big rank table.
- Conclusion for the plan: there is no single "full candle stats table" to harvest; Part 3 must
  walk the individual pattern pages (each has failure/rank/avg-move blocks like the chart pages).

Candlestick family pages worth opening first in Part 3: the candle index
`https://thepatternsite.com/CandleIndex.html`, the candle picture index, `CandlestickTip.html`,
and the reversal/continuation aggregate pages above.

## Coverage: Bulkowski's chart-pattern index, accounted for

**In scope, catalogued (Parts 1 + 2):** every classic chart-pattern entry — triangles (incl.
busted/Elliott/setup variants noted), rectangles, wedges, broadening family (tops, bottoms,
right-angled ascending/descending), flags, pennants, high-tight flags, flat base, channels,
gaps (all 7 types incl. ex-dividend), islands, measured moves, H&S simple/complex, doubles
(Adam/Adam, Adam/Eve, Eve/Adam, Eve/Eve, ugly), triples, rounding, cups (+inverted), diamonds,
roofs, BARR, Big M/W, V tops/bottoms (+extended), Wolfe waves, 3 peaks & domed house, failure
swings, 1-2-3, spikes/tails, pipes, scallops (4 variants), horns, V pivots (2), dead-cat (2),
2B, multi-peaks, multi-touch shapes, cat's ears, diving board, pothole, trading knots, price
mountain, price mirrors, partial rise/decline, monthly symmetrical triangle, all 30 small
patterns (NR4/NR7, inside/outside, hooks, key reversals v1+v2, closing/open-close/pivot/wide
ranging/one-day reversals, weekly reversals, Gap2H, 3DC, 3-Bar, 3L-R, Shark-32, 2-dance/2-did/
2-tall, fakey, turn-key, 2-step, 2-Close, double key), earnings flag, Carl V (both), busted
family, and the harmonic set (butterfly/bat/Gartley/crab/AB=CD/Wolfe, Part 1).

**Deliberately skipped (out of scope for a pattern catalogue):**
- **Elliott-wave content:** motive/corrective phases, wave extensions (1st/3rd/5th/unknown),
  truncation, ABC corrections, flat/running/triangles as wave forms, diagonal triangles,
  zigzag/double zigzag — separate discipline, no Bulkowski stat tables.
- **Volume pages:** volume patterns (dome, random, U-shaped), volume trend/rising/falling,
  volume breakout day, dome-shaped volume — a possible future section.
- **How-to/concept pages:** trendlines, channels drawing, drawing 3-point channels, performance
  rank/time tables, throwbacks, pullbacks, minor highs/lows, support/resistance, divergence,
  stop types (elevator/volatility/38% exit), best buy days/months, asset protection, averaging
  down, upgrades/downgrades, earnings surprises, same-store sales, FDA approvals, Dutch auction,
  10-baggers, book reviews, quizzes, glossary/scoring pages.
- **Event patterns beyond the earnings flag:** (they have their own small stat family — could be
  a Part 4 if wanted).
- **Candlesticks** → Part 3 (see above).
- **Index rows not fetched as pages** (flagged in-file): "3-peaks and spike" as its own page
  (entry 111, snippet-only), Island tops/bottoms/reversal (covered by island entries in Part 1),
  "Expanded flag", "Running triangle", "Reverse symmetrical triangle", "Cloud banks",
  "Performance rank" tables.

## Good places for future searches
- https://thepatternsite.com/chartpatterns.html — full alphabetical index (200+ rows) for gap-checks.
- https://thepatternsite.com/Busted.html + BustPerformance.html — bust/reversal family stats.
- https://thepatternsite.com/SmallPatterns.html — 44/42/26-universe ratio tables (stocks/ETF/crypto).
- https://thepatternsite.com/CandleIndex.html — Part 3 entry point.
- https://thepatternsite.com/id75.html, id84.html, rank.html — current chart-pattern rank tables.
- https://thepatternsite.com/EventPatterns.html — event-pattern family (possible Part 4).
- https://en.wikipedia.org/wiki/Chart_pattern — traditional/harmonic/candlestick taxonomy.

## TradeLab killed-formations cross-reference (this file)
`bull_bear_flag` → flags/pennants (47–51, failure 44–54%); `nr7_breakout` / `donchian20_breakout_continuation`
→ NR4/NR7 + triangles (71–72, 47–49); `inside_bar_breakout` → inside days (73, shape fine, venue matters);
`key_reversal_bar` → key reversals v1/v2 (76–77, v2 stocks-only survives); `wide_range_bar_followthrough`
→ WRD reversals (81, ratio 6.16 top slice); `double_bottom_top` → ugly double bottom + rectangles
(109, 54); `sr_multi_touch` → multi-peaks (110) + partial signals (120); `turtle soup`/fakeout logic
→ busted family (122) + 2B (108, fails its own benchmark); gap-fill strategies (`fx_weekend_gap_fill`,
`nas100_opening_gap_fill`, archived) → area gaps fill in 3–4 days median, breakaway gaps almost never
(63–64); `rsi2_oversold`-style mean reversion → vertical runs (68–69, 84% partial retrace).
