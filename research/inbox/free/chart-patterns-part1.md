# chart-patterns-part1
Searched: thepatternsite.com (Bulkowski index, rank, aggregate-stat pages + ~50 individual pattern pages), Wikipedia (chart/candlestick pattern articles), harmonic sources (harmonictrader, luxalgo, mql5, forex.com), academic evidence (Lo/Mamaysky/Wang and successors). Result: 49 patterns + the evidence backbone. Blocked or empty sites: onlinelibrary.wiley.com (403), tandfonline (403), academic.oup.com (403), sagepub (403), core.ac.uk (403), quantifiedstrategies (bot wall), harmonictrader.com/5-0 (WP login), several PDFs (binary). **PART 1 of 2.**

## How to read this file

- Every pattern below is real and was read at the URL given; nothing is invented. Two tiers of source:
  **B** = Bulkowski's ThePatternSite (his tests: ~4.7M candle lines / 500-stock and 5,000-stock daily databases,
  1990s–2010s, "perfect trades", no costs), **W** = Wikipedia, **P** = practitioner/other, **A** = academic.
- **Bulkowski's metric conventions** (they apply to every B number here): *failure* = price never moves >5% beyond
  the breakout before reversing; *throwback* (up breakouts) / *pullback* (down breakouts) = price returns to the
  breakout level within 30 days; *meets target* = share reaching the measured-move objective; *rank* = 1 = best of
  the pattern set in that table (usually 36–39 chart patterns); *perfect trade* = open after the breakout, hold to
  the ultimate high/low, no commissions.
- **TradeLab status** marks the pattern if `brief/failed.md` already tested and killed it.

## Evidence backbone (read this first — it frames every entry)

**Bulkowski aggregates (B, numbers only):**
- Top-10 by average move after breakout (top10.html, updated 2022-07-07, matches Encyclopedia 3rd ed., 76 patterns):
  best *reversal-up* = rounded top 61%, bump-and-run bottom 55%, double bottom Eve&Eve 50%; best *continuation-up*
  = cup with handle 54%, rectangle top 51%, ascending triangle 43%; best *reversal-down* = V top extended 18%,
  diamond top 17%, big M 17%, BARR top 17%, complex H&S top 17%; best *continuation-down* = broadening top 20%,
  descending triangle 17%. **Note the asymmetry: up-breakout averages are 40–60%, down-breakout averages 13–20%.**
- Throwbacks (throwbacks.html): since 2000, **58% of 10,305** upward breakouts threw back; price climbs ~6 days,
  loop takes ~10 days, average height 8%; high-volume breakouts throw back **70%** of the time; after the return,
  35% fall below the pattern and 65% hold. 1991–2005: held → avg rise **40%** (400 samples) vs dropped below →
  **29%** (2,767 samples). Practical rule: a throwback is normal, breaking *below* the pattern on it is not.
- Time decay of pattern quality (TimePerformance.html, avg rise 1990s/2000s/2010s): H&S bottom 45/46/44%,
  rounding bottom 55/66/56%, cup 49/54/55%, ascending triangle 47/47/35%, symmetrical triangle 41/38/29%,
  descending triangle 51/37/27%, **flags 14/12/6%, pennants 10/7/4%** (rank 56/57 of 57 up-breakout patterns).
  Flags and pennants are the worst decaying continuations he tracks — relevant because they are the most-taught
  continuation pattern.
- Frequency (frequency.html, 500 stocks, Jul 1991–Jul 1996): most common up breakouts = pipe bottoms, ascending
  triangles, ascending scallops, H&S bottoms, BARR bottoms; most common down = BARR tops, descending triangles,
  H&S tops, inverted+descending scallops, pipe tops.
- Small patterns (SmallPatterns.html, 2025-02-21): with a 7% target, 7% stop and $20 round-trip commission,
  **every** short-side small pattern lost money on average (best −$35.77, worst −$137.97); best longs made ~$132
  vs ~$680 for a full target. Small (few-bar) patterns are where costs eat the edge — the same lesson TradeLab
  applies to M1 formations.

**Academic evidence (A):**
- **Lo, Mamaysky & Wang 2000** (J. Finance 55(4):1705–1765; daily NYSE/AMEX+Nasdaq 1962–1996, kernel-smoothed
  geometric definitions of 10 patterns): double tops/bottoms most frequent (>2,000 each), H&S and inverted H&S
  >1,600 each. Standardized conditional next-day means: HS −0.038, inverted HS +0.040, broadening bottom −0.062,
  triangle top +0.021, rectangle top +0.009, double top +0.017. Broadening bottom (p 5.1%), triangle top (p 21.2%)
  and double bottom (p 16.6%) fail to reject on the full sample; **all 10 significant at 5% on the Nasdaq
  subsample.** Conclusion: several patterns carry incremental information. *(snippet only — Wiley 403, PDFs
  unreadable; treat the decimals as unverified, the direction and significance structure as reliable.)*
- **Chang & Osler** (FRBNY staff report, via Lo et al.): head-and-shoulders on 6 FX rates, bootstrap vs simulated —
  significant profit on **2 of 6** (yen, Deutsche mark). *(snippet only.)*
- **Savin, Weller & Zvingelis 2007** (JFE 5:243–265): H&S on S&P 500/Russell 2000 1990–1999 with analyst-style
  filters → risk-adjusted excess **5–7%/yr**. *(snippet only.)*
- **Caginalp & Laurent 1998** (Applied Math Finance): all S&P 500 stocks, daily OHLC 1992–1996, out-of-sample
  **36σ**, ~**1% per 2-day hold**. *(snippet only.)*
- **Candlesticks do NOT replicate in the West:** Marshall, Young & Rose 2006 (35 DJIA stocks 1992–2002, bootstrap,
  10-day hold) → no significant excess returns; Marshall, Young & Cahan 2008 (100 largest TSE stocks 1975–2002)
  → no predictive power in Japan. Both *snippet only*, and both already in `known.md`.
- **Candlesticks in Asia, mixed:** Goo, Chen & Chang 2007 (26 patterns, Taiwan 1997–2006) → bearish patterns best
  at 3–4-day holds, bullish at 9–10 days; a Pacific-Basin Finance paper (151 Taiwan stocks 1992–2009) → **4 of the
  one-day patterns profitable after costs**, better in small/low-priced stocks. *(snippet only.)*
- **Bajgrowicz & Scaillet 2012** (JFE 106(3):473–491, opened: archive-ouverte.unige.ch/unige:85618): DJIA
  1897–2011, false-discovery-rate control over the Sullivan–Timmermann–White rule universe — an investor **could
  never have picked the future best rules ex ante**, and in-sample gains are offset by low transaction costs.
  The single most important null result for any pattern catalogue: **a ranking of patterns is not a strategy.**
- **Read-the-tape backtest** (readthetape.cc/tested, opened; 758,032 sessions, 153 S&P 500 names 2005–2025,
  share of names up 5 sessions later, base rate 54.7%): hammer 53.8% (n 5,953, no effect), bearish engulfing
  54.8% (n 14,930, none), golden cross 54.8%, doji 55.1%, shooting star 55.9%, bullish engulfing 56.0% (+1.3),
  RSI oversold 57.8% (+3.1), 60-day-low breakdown 58.0% (+3.3 — works *against* the breakdown), 60-day-high
  breakout 52.6% (−2.1 — works *against* the breakout), RSI overbought 52.4% (−2.3). Non-peer-reviewed but the
  largest single open test of candlesticks + breakouts.
- **Gap fill:** Abidou 2019 (IOSR-JEF, snippet): by the close, **81.5% of up gaps and 60.2% of down gaps** fill,
  median 22 min (up) / 98 min (down); only 12.1% of gaps ≥ +2.0% fill same day. Trade-That-Swing rolling SPY
  (opened): same-session fill ~60%, falling to <50% for gaps >0.4%, 86–89% of fills by noon ET. "Gaps always
  fill" is false for large gaps.

---

## A · Classical chart-pattern reversals (27)

### 1 · Head-and-shoulders top
- **Kind:** B · reversal, bearish. **Aliases:** H&S top.
- **Rule:** uptrend in; three peaks — left shoulder, higher head, right shoulder — shoulders at about the same
  price, about the same distance from the head, similar width; neckline through the two armpit lows; completes on
  the first close below the neckline (or below the right armpit if the neckline slopes down). Volume falls across
  the pattern 61% of the time. Target = head-to-neckline × 51%.
- **Evidence:** B: failure 19%, avg decline 16%, pullback 68%, meets target 51%, >2,800 perfect trades, perf rank
  9/36, failure rank 10/36; avg decline by decade 20/14/15%. A: the flagship pattern of Lo et al. (HS conditional
  mean −0.038 std, >1,600 occurrences); Chang & Osler got it working on 2 of 6 FX rates.
- **TradeLab:** untested as such (its cousin `structure_bos_with_daily_trend` and all PDH/PDL level plays died).
- **Sources:** https://thepatternsite.com/hst.html · https://en.wikipedia.org/wiki/Head_and_shoulders_(chart_pattern)

### 2 · Head-and-shoulders bottom (inverse H&S)
- **Kind:** B · reversal, bullish. **Aliases:** inverse H&S.
- **Rule:** downtrend in (best 0–3 months); three valleys, middle lowest, shoulders at about the same price/
  distance/width; neckline through the two armpit highs; completes on the first close above the neckline. Volume
  declines across the pattern 65% of the time; down-sloping necklines work slightly better. Target =
  (neckline − head) × 71%.
- **Evidence:** B: failure 11%, avg rise 45%, throwback 65%, meets target 71%, 3,197 perfect trades, perf rank
  13/39, failure rank 10/39; avg rise by decade 45/46/44% (one of the least-decayed patterns); frequent appearance
  (top-5 most common up breakout, frequency study).
- **TradeLab:** untested.
- **Sources:** https://thepatternsite.com/hsb.html · https://en.wikipedia.org/wiki/Head_and_shoulders_(chart_pattern)

### 3 · Complex head-and-shoulders top
- **Kind:** B · reversal, bearish.
- **Rule:** same skeleton as #1 but ≥2 heads or ≥2 shoulders; neckline joins the lowest armpits, usually nearly
  horizontal; trade the inner H&S if one exists; completes on first close below neckline/right armpit. Target =
  head-to-neckline × 47%.
- **Evidence:** B: failure 18%, avg decline 17%, pullback 66%, meets target 47%, >650 perfect trades, perf rank
  7/36, failure rank 9/36; best of the down-breakout continuations over 1/2/3 months (−8/−10/−10%).
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/chst.html

### 4 · Complex head-and-shoulders bottom
- **Kind:** B · reversal, bullish.
- **Rule:** mirror of #3; ≥2 heads or shoulders in an uptrend-reversal; completes on first close above neckline.
  Target = (neckline − head) × 71%. Best results: down-sloping neckline, breakout in the middle third of the
  yearly range, rising volume trend.
- **Evidence:** B: **failure 7%** (failure rank 3/39), avg rise 47%, throwback 66%, meets target 71%, 933 perfect
  trades, perf rank 9/39.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/chsb.html

### 5 · Double top
- **Kind:** B/W · reversal, bearish. **Aliases:** Adam & Adam / Adam & Eve / Eve & Adam / Eve & Eve double top.
- **Rule:** two peaks of about the same height separated by a trough; complete on the first close below that
  trough. Variant classifier (B): **Adam** = narrow spike that stays thin through its height, **Eve** = wide,
  rounded, widening toward its base — compare width at the top of each shape. Peaks too close in time = just
  consolidation (W).
- **Evidence:** B, bull-market down breakouts: Adam&Eve avg decline 16% (perf rank 10/36), Eve&Eve 16% (rank 12,
  failure 11), Eve&Adam (rank 16), Adam&Adam (rank 19, failure 21); all four beat the median. Eve&Eve has the
  lowest failure of the four (B, value not published). 1–3 month forward: Adam&Adam −6/−4/−3%. A: >2,000 double
  tops in Lo et al.'s 35-year stock sample, conditional mean +0.017 (wrong sign for the bearish claim, raw ≈ 0).
- **TradeLab:** **already failed** — `double_bottom_top` archived: the move is real (+0.07 R over random bars,
  q 0.003, 4,273 events) but costs ate it (−0.06 R/trade; strategy `double_bottom_measured` 5Y −0.04R, 10Y −0.05R).
- **Sources:** https://thepatternsite.com/AdamEvePatterns.html · https://en.wikipedia.org/wiki/Double_top_and_double_bottom

### 6 · Double bottom
- **Kind:** B/W · reversal, bullish. **Aliases:** same four Adam/Eve variants.
- **Rule:** mirror of #5 — two valleys at about the same price, complete on first close above the intervening
  peak; classify each valley Adam (V-sharp) or Eve (U-rounded).
- **Evidence:** B, up breakouts: Eve&Eve avg rise **50%** (perf rank 5/39), Adam&Eve 43% (17), Eve&Adam (20),
  Adam&Adam (26); Eve&Eve also ranks top-5 on 1/2/3-month forward returns (9/12/13%). A: >2,000 occurrences in
  Lo et al.; conditional mean −0.001 (≈0).
- **TradeLab:** **already failed** (same `double_bottom_top` test as #5).
- **Sources:** https://thepatternsite.com/AdamEvePatterns.html · https://en.wikipedia.org/wiki/Double_top_and_double_bottom

### 7 · Triple top
- **Kind:** B · reversal, bearish.
- **Rule:** uptrend in; three peaks at about the same price (if the middle peak is the *highest* it is an H&S
  top instead); valleys between them; completes on first close below the lowest valley. Volume trends down 62%
  of the time. Target = (highest peak − lowest valley) × 49%.
- **Evidence:** B: failure 25%, avg decline 14%, pullback 66%, meets target 49%, 1,964 perfect trades, perf rank
  24/36; more triple tops form in bear markets; avg decline by decade 17/13/14%.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/tt.html

### 8 · Triple bottom
- **Kind:** B · reversal, bullish.
- **Rule:** downtrend in (≤6 months preferred), price must not close below the first bottom before completion;
  three similar valleys near the same price; completes on first close above the highest intervening peak.
  Volume trends down 61%. Target = (highest peak − lowest valley) × 74%.
- **Evidence:** B: failure 13%, avg rise 46%, throwback 65%, meets target 74%, >2,500 perfect trades, perf rank
  12/39.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/tb.html

### 9 · Rounding top
- **Kind:** B · reversal (breakout either way), bearish-leaning.
- **Rule:** visible on daily/weekly; uptrend in; price traces an inverted-bowl curve, the two rims ending at
  about the same price (right rim above left 58% of the time); up breakout = close above the pattern high, down
  breakout = close below the lower rim. Aggressive entry at a 32% retrace of the pattern height from the right
  rim.
- **Evidence:** B up/down: failure 9% / 20%, avg move **55% / 17%**, meets target 58% / 14%, >950 perfect trades,
  perf rank 2/39 (up) and 3/36 (down) — the single best-ranked up breakout in his reversal table; by decade up
  53/78/60%.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/roundingtop.html

### 10 · Rounding bottom (saucer)
- **Kind:** B · reversal-leaning, bullish (but 67% have an *up* trend into them — continuation-flavoured).
- **Rule:** bowl over many months, best on weekly; optional mid-turn bump; completes on first close above the
  left lip. Target = (left lip − valley) × 65%.
- **Evidence:** B: **failure 4% (failure rank 1/39 — the least-likely-to-fail up breakout he measured)**, avg
  rise 48%, throwback 64%, meets target 65%, 990 perfect trades, perf rank 7/39; by decade 55/66/56%.
- **TradeLab:** untested (timescale is weeks–months; testable as a D1/H4 context pattern).
- **Source:** https://thepatternsite.com/roundb.html

### 11 · Cup with handle
- **Kind:** B/W · continuation-to-reversal, bullish. Origin: William O'Neil (W).
- **Rule:** U-shaped cup (not V) with rims at about the same price, 7–65 weeks long (W: 1–6 months); handle on
  the right side ≥1 week, in the **upper half** of the cup, retracing ≤ the cup height (W: 30–50% of the right
  rise), on decreasing volume; entry on first close above the right rim or above the handle downtrend. Target =
  (right lip − cup low) × 61%; handle low = stop.
- **Evidence:** B: failure 5% (rank 2/39), avg rise **54%**, throwback 62%, meets target 61%, 913 perfect trades,
  perf rank 3/39; by decade 49/54/55%. Caveat B published separately: 47% of 300 cups retrace substantially
  within 2 months of the breakout (1990–Mar 2024), 23% rise <15% before dropping.
- **TradeLab:** untested.
- **Sources:** https://thepatternsite.com/cup.html · https://en.wikipedia.org/wiki/Cup_and_handle

### 12 · Inverted cup with handle
- **Kind:** B · reversal, bearish.
- **Rule:** rounded inverted turn, rims at about the same price; handle to the right, must not rise above the cup
  top, typically retraces 30–60% of the cup height; completes on first close below the right rim. Target = handle
  height subtracted from the right rim low.
- **Evidence:** B: failure 18%, avg decline 17%, pullback 67%, meets target 62%, 556 perfect trades, perf rank
  6/36 (down), failure rank 7/36; 1-month forward −8%.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/icup.html

### 13 · Broadening top (megaphone)
- **Kind:** B · reversal-with-two-ways, bearish-leaning. **Aliases:** megaphone, reverse symmetrical triangle.
- **Rule:** upward trend in; up-sloping top line + down-sloping bottom line (successively higher peaks and lower
  valleys); ≥5 touches total with 3 peaks *or* 3 valleys on their own line and ≥2 on the other; price crosses
  side-to-side filling the white space; completes on a trendline pierce or a move past the pattern end.
- **Evidence:** B: breakout **up 60%** of the time; up/down: failure 18% / 27%, avg move 42% / 13%, samples
  1,215 / 804. Its best tradeable fact: a **partial rise predicts a down breakout 52%** of the time and a
  **partial decline predicts an up breakout 72%** of the time. A: Lo et al. broadening top conditional mean
  −0.005 (correct sign, weak).
- **TradeLab:** untested.
- **Sources:** https://thepatternsite.com/bt.html · https://en.wikipedia.org/wiki/Broadening_top

### 14 · Broadening bottom
- **Kind:** B · reversal, bullish-leaning.
- **Rule:** downtrend in, same geometry as #13 (≥5 touches, 3 on one line, ≥2 on the other).
- **Evidence:** B: breakout up 60%; up/down failure 16% / 26%, avg move 45% / 15%, samples 599 / 405; partial
  decline predicts up breakout 73%, partial rise predicts down 53%. A: Lo et al. broadening bottom conditional
  mean −0.062 — the largest-magnitude effect in their table, but p = 5.1% (fails to reject at 5% on the full
  sample).
- **TradeLab:** untested.
- **Sources:** https://thepatternsite.com/broadb.html · https://en.wikipedia.org/wiki/Broadening_top

### 15 · Diamond top
- **Kind:** B · reversal, bearish.
- **Rule:** uptrend in; first half broadening (higher peaks, lower valleys), second half contracting (lower
  peaks, higher valleys); each trendline touched once or twice; completes on first close outside a boundary.
  Volume trends down 55–59%. Down breakout 54% of the time. Target = full height applied at the breakout.
- **Evidence:** B: down breakout — failure 15%, avg decline 17%, meets target 63%; perf rank **3/36** (down),
  failure rank 3/36; up breakout is the **worst of 39** patterns (avg rise 29%, failure 21%). 1-month forward
  −8%. A: not in Lo et al.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/diamondt.html

### 16 · Diamond bottom
- **Kind:** B · reversal, bullish.
- **Rule:** downtrend in, broadening-then-contracting diamond; completes on first close outside a boundary; up
  breakout **74%** of the time; falling volume favours the up breakout; avoid breakouts near the yearly high.
- **Evidence:** B: up — failure 13%, avg rise 39%, meets target 73%, 477 perfect trades; down breakout perf rank
  **1/36 (best)** with 15% failure and 19% average decline; 1-month forward −10% (down side).
- **TradeLab:** untested (rare on short timeframes — expect few events on M15/H1).
- **Source:** https://thepatternsite.com/diamondb.html

### 17 · Roof
- **Kind:** B · reversal, mildly bearish.
- **Rule:** horizontal bottom line + rising trendline on the first half and falling trendline on the second half
  (an inverted V sitting on a flat base); price touches the flat base ≥3 times; halves roughly symmetrical; must
  not qualify as an H&S; completes on first close outside a trendline. Down breakout 58% of the time. Tall =
  height ÷ base price >8.7%.
- **Evidence:** B: up/down failure 26% / 22%, avg move 34% / 15%, meets target 62% / 63%, >300 perfect trades,
  perf rank 35/39 (up), 16/36 (down). Down-side avg decline by decade 21/16/16%... (rounded top row) — page's
  down average 16%.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/roof.html

### 18 · Inverted roof
- **Kind:** B · reversal, mildly bullish.
- **Rule:** horizontal top line + V-shaped bottom (the lower half of a diamond); price touches the flat top
  repeatedly; not classifiable as an H&S bottom; completes on first close outside a boundary; overshoot above
  the top happens ~15%.
- **Evidence:** B: up/down failure 23% / 25%, avg move 34% / 14%, meets target 65% / 47%, >450 perfect trades,
  perf rank 37/39 (up), 26/36 (down) — a weak pattern by his table.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/iroof.html

### 19 · Island reversal (top and bottom)
- **Kind:** B · reversal; top bearish, bottom bullish.
- **Rule:** a run of bars isolated by two gaps whose price ranges **overlap** (share part of the same range);
  trend into the island up (top) or down (bottom); volume high on the second gap; island lasts 1 day to months;
  completes on the gap leaving the island. Target = island height applied at the break.
- **Evidence:** B: island bottoms — failure 31%, avg rise 31%, meets target 82%, perf rank 38/39 (up), failure
  rank 39/39 (worst); island tops — failure 34%, avg decline 13%, meets target 62%, perf rank 31/36; >2,000
  perfect trades. Rarely worth trading by his own numbers despite being textbook.
- **TradeLab:** untested (24/7 markets rarely gap — FX/gold almost never; NAS100/BTC gaps only).
- **Source:** https://thepatternsite.com/islandrev.html

### 20 · Bump-and-run reversal top (BARR top)
- **Kind:** B · reversal, bearish.
- **Rule:** arithmetic chart; lead-in phase along a ~30–45° trendline (≥1 month, lead-in height ≥1 unit scaled
  to price); bump phase steeper 45–60° on high volume with the bump height **≥2× the lead-in height**; price
  rounds over and returns to the lead-in trendline; completes on first close below that trendline. Target = the
  bottom of the pattern. Extra bumps occur 18–21% of the time.
- **Evidence:** B: failure 14%, avg decline 17%, pullback 64%, meets target 44%, 1,488 perfect trades, perf rank
  3/36, **failure rank 1/36 (fewest failures of any down breakout)**; by decade down 19/18/19% (rank 1 of the
  2010s).
- **TradeLab:** untested (needs a steep, sustained rally first — fits XAUUSD/BTC episodes).
- **Source:** https://thepatternsite.com/barrt.html

### 21 · Bump-and-run reversal bottom (BARR bottom)
- **Kind:** B · reversal, bullish.
- **Rule:** mirror of #20 — descending lead-in trendline 0–45° (≥1 month, average 35 days), then a ≥60°
  capitulation drop whose height is ≥2× the lead-in height, then a round-out; completes on first close above the
  lead-in trendline; volume high at pattern start, bump start and breakout. Target = pattern high.
- **Evidence:** B: **perf rank 1/39 (best-performing up breakout of all 39 patterns)**, failure 9%, avg rise
  **55%**, throwback 61%, meets target 76%, 1,099 perfect trades; by decade 44/67/65% (2010s rank 1).
- **TradeLab:** untested — arguably the highest-value lead in section A.
- **Source:** https://thepatternsite.com/barrb.html

### 22 · Three falling peaks
- **Kind:** B · reversal, bearish.
- **Rule:** three consecutive peaks each lower than the last, peaks looking alike (all narrow or all wide);
  no trendline required; completes on first close below the lowest valley. Aggressive variant: use the second
  valley as the confirmation price if it is lower than the first. Target = (highest peak − lowest valley) × 23%.
- **Evidence:** B: failure 22%, avg decline 15%, pullback 66%, meets target 23% (small!), 2,300 perfect trades,
  perf rank 21/36. Page warns it is unreliable as a bear-market exit.
- **TradeLab:** untested (its shape ≈ a lower-highs sequence = `structure` indicator with dir down).
- **Source:** https://thepatternsite.com/3fp.html

### 23 · Three rising valleys
- **Kind:** B · reversal/continuation, bullish.
- **Rule:** three valleys each higher than the last, valleys alike; volume trends down 64%; completes on first
  close above the highest peak; early entry if the tallest peak sits between valleys 1–2 — buy a close above the
  down-line through the two highest peaks. Target = (highest peak − lowest valley) × 57%.
- **Evidence:** B: failure 10%, avg rise **48%**, throwback 66%, meets target 57%, 3,061 perfect trades, perf
  rank 6/39, failure rank 8/39; by decade 45/50/47%; breakouts near the yearly high work best; continuation
  instances beat reversals.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/3rv.html

### 24 · Big M
- **Kind:** B · reversal, bearish.
- **Rule:** long, often straight-line rally in; a double top at the crest of an M with tall sides — twin peaks
  <4% apart, the drop between them 10–20%+; completes on first close below the lowest valley. Target = the
  "launch price" where the left rally began (price reaches it 52% of the time).
- **Evidence:** B: failure 14%, avg decline 17%, pullback 67%, meets target 55%, >2,000 perfect trades, perf rank
  8/36, **failure rank 2/36**; 1-month forward −6%.
- **TradeLab:** untested (double-top-like but with a required tall-sided geometry — a stricter, higher-quality
  version of the failed `double_bottom_top`).
- **Source:** https://thepatternsite.com/bigm.html

### 25 · Big W
- **Kind:** B · reversal, bullish.
- **Rule:** mirror of #24 — long decline in, double bottom at the base of a W with tall sides, rise between the
  bottoms 10–20%+; volume falls off between the bottoms 69% of the time; completes on first close above the
  highest peak; pullback/handle may form en route to the left-side high. Target = full height added to the peak.
- **Evidence:** B: failure 9%, avg rise 46%, throwback 64%, meets target 74%, >2,100 perfect trades, perf rank
  11/39, **failure rank 5/39**; 1/2/3-month forward 9/12/13% class (Eve&Eve row).
- **TradeLab:** untested (same reasoning as #24).
- **Source:** https://thepatternsite.com/bigw.html

### 26 · V top
- **Kind:** B · reversal, bearish.
- **Rule:** straight-line rally with few pauses (often inside a parallel channel), 3 weeks–3 months wide; apex
  is a one-day reversal / island / tail, usually on heavy volume; **no pause** after the apex (else "extended V");
  right side must retrace ≥38.2% of the left side — the 38.2% level *is* the entry/breakout. Excludes tops made
  of a single long bar. Target = where the pattern started.
- **Evidence:** B: failure 29%, avg decline 15%, pullback 56%, meets target 37%, 2,416 perfect trades, perf rank
  20/36. The *extended* V top is much better: perf rank 2/36, failure 3%, avg decline 18%.
- **TradeLab:** untested.
- **Source:** https://thepatternsite.com/VTop.html

### 27 · V bottom
- **Kind:** B · reversal, bullish.
- **Rule:** mirror of #26 — straight-line decline, apex on volume (may gap up), no pause after the apex, right
  side retraces ≥38.2% of the left (entry at that retrace level); down-sloping trendline through the falling tops
  being pierced confirms. Target = the left-side high.
- **Evidence:** B: failure 19%, avg rise 40%, throwback 55%, meets target 52%, 1,997 perfect trades, perf rank
  24/39; the *extended* V bottom: failure 9%, rank 24 (up) with failure rank 9/39.
- **TradeLab:** untested — the 38.2%-retrace rule is directly expressible with `roc`/`highest`/`lowest`.
- **Source:** https://thepatternsite.com/vBottoms.html

---

## B · Advanced / less-taught price patterns (7)

### 28 · Wolfe wave (bullish and bearish)
- **Kind:** B · reversal at point 5. Origin: Bill Wolfe (trademark); B tested the bare public definition.
- **Rule:** five numbered turning points; a falling-wedge variant (bullish) or rising-wedge variant (bearish);
  lines through 1-3 and 2-4 must **converge**; enter in the "sweet spot" between point 5 and a line through 3
  parallel to 2-4; target = the EPA line drawn from 1 through 4; ETA = where lines 1-3 / 2-4 converge in time.
  No Fibonacci.
- **Evidence:** B (updated 2020-08-27, 1990–Jul 2019, prices ≥$5): **bullish** 6,269 patterns on 3,522 stocks —
  35% reached the ultimate high, 15% touched EPA then stopped out, **49% stopped out below point 5**;
  **bearish** 7,086 patterns on 3,387 stocks — 26% reached the ultimate low, 57% stopped out, avg drop to EPA
  10%, avg time to EPA 14 days, perf rank 35/36, failure 30%. Bulkowski's own summary: the unfiltered rule set
  loses more often than it wins.
- **TradeLab:** untested — good NOT-TO-TRADE candidate; the EPA target (a straight-line projection) is trivially
  expressible.
- **Sources:** https://thepatternsite.com/WolfeWaveBull.html · https://thepatternsite.com/WolfeWaveBear.html

### 29 · Three peaks and domed house
- **Kind:** P · major-trend structure. Origin: George Lindsay (1971).
- **Rule:** ~28 numbered points: three similar peaks rising from a base, a separating decline that must undercut
  points 4 and 6, then a two-storey "domed house"; timing rules (peaks span ~8 months; points 14–23 ≈ 7 months
  8–10 days; rise 14→15 balances decline 27→28). Applies to the DJIA on monthly/daily scales.
- **Evidence:** B: Bulkowski could not gather enough samples to include it in his Encyclopedia — explicitly
  *"couldn't find enough samples"*. No independent empirical evidence found.
- **TradeLab:** unusable as a formation (timescale is months, sample too small); kept as a documented lead.
- **Source:** https://thepatternsite.com/3peaksdome.html

### 30 · Failure swings (indicator divergence)
- **Kind:** B · rule/filter on an oscillator (RSI family).
- **Rule:** small M or W on the indicator line: bearish = second peak fails above the first while spanning the
  70 line; bullish = second trough fails below the first while spanning 30; some variants require a cross of the
  trigger line.
- **Evidence:** B: qualitative only, no statistics published. No academic evidence found.
- **TradeLab:** expressible today (`rsi` + `highest`/`lowest`); worth testing as a *filter*, not as a strategy.
- **Source:** https://thepatternsite.com/failswing.html

### 31 · 1-2-3 trend change
- **Kind:** P · rule. Origin: Victor Sperandeo, *Trader Vic*.
- **Rule:** bottom version: (1) close above the down trendline drawn from the highest high to the lowest low;
  (2) price retests the recent low (may undercut slightly, must turn up); (3) close above the intervening high B.
  Top version mirrored.
- **Evidence:** B's own samples: bottom version → **73% (74/101)** saw price rise ≥20% from the low; top version
  → only **43% (29/67)** saw declines ≥20%. Works far better for bottoms than tops.
- **TradeLab:** untested; the `structure` indicator in the vocabulary gives the pivots needed.
- **Sources:** https://thepatternsite.com/123tc.html · https://thepatternsite.com/Bottom.html

### 32 · Spike / tail reversal
- **Kind:** B · single-bar reversal.
- **Rule:** a tall intraday range with the close at the opposite end — a plunge that closes near the high
  (bullish) or a spike-up that closes near the low (bearish), usually on heavy volume; wait one bar to confirm
  the spike stands alone.
- **Evidence:** B: qualitative only; downward spikes more reliable than upward; neither usually marks a major
  trend change. No statistics published.
- **TradeLab:** already adjacent to the failed `pin_bar_rejection` (excess −0.02 ATR, CI top +0.01) and
  `wide_range_bar_followthrough` (+0.02 ATR, costs killed it) — a near-duplicate; skip unless the "close at the
  opposite end + volume" filter is new.
- **Source:** https://thepatternsite.com/spikes.html

### 33 · Pipe bottom (and pipe top)
- **Kind:** B · two-bar reversal, weekly-scale. Discovered by Bulkowski 1998.
- **Rule:** two adjacent weeks forming twin spikes (downward for bottoms) that tower over surrounding price with
  large overlap; confirmed by a close above the higher spike (bottoms) / below the lower spike (tops); most
  reliable on the **weekly** chart; pipe bottoms near a market low appear in clusters ~1 month before the real
  bottom (B labels that claim anecdotal, not studied).
- **Evidence:** B (weekly): pipe bottoms — failure 8%, **avg rise 54%**, meets target 77%, >8,800 perfect trades,
  rank 3/3; pipe tops — failure 13%, avg decline 19%, meets target 54%, >4,000 perfect trades, rank 1/2. The
  **most common up-breakout pattern** in his 1991–96 frequency study.
- **TradeLab:** untested — but needs weekly bars; on M1–H4 the two-bar equivalent is the failed `pin_bar`/
  `engulfing` family, so treat as a *timescale* lead, not a new pattern.
- **Sources:** https://thepatternsite.com/pipeb.html · https://thepatternsite.com/pipet.html

---

## C · Harmonic patterns (13) — exact ratios

*All are XA-B-C-D five-point structures traded for a reversal at the D point (the "PRZ"), except where noted.
B's numbers: "reversed at D" = share of patterns where price turned at D; ranks are against the **other four**
Fibonacci patterns only (a 5-pattern field), not the whole universe.*

### 34 · Gartley ("Gartley 222")
- **Origin/structure:** H.M. Gartley, *Profits in the Stock Market* 1935 (page 222); B classifies it as a
  measured move down (bullish form). Price falling below X at D invalidates.
- **Ratios:** AB ≈ 0.618 of XA; BC retracement 0.618 or 0.786 of AB; CD = 1.27 or 1.618 of BC (B's test spec).
  Carney's line: B = 0.618 XA, D = 0.786 XA with an AB=CD converging there.
- **Claim:** reversal up at D (bullish form) / down (bearish).
- **Evidence:** B (updated 2020-08-28): bullish — perf rank **5 (worst) of 5**, failure 14%, avg rise 36%,
  **90% reversed at D**, >1,900 perfect trades; bearish — rank 3/5, failure 22%, avg decline 14%, 87% at D,
  >2,400 perfect trades. Independent backtest (ES 15m, 2020–24): 16 trades, +$810, PF 1.40, 62.5% win — author's
  verdict: sample too thin to trade.
- **Sources:** https://thepatternsite.com/GartleyBull.html · https://thepatternsite.com/GartleyBear.html ·
  https://harmonictrader.weebly.com/gartley.html · https://www.forex.com/en-sg/trading-academy/courses/advanced-trading-strategies/harmonic-patterns

### 35 · Bat
- **Origin:** Scott Carney (trademarked). **Ratios:** AB/AX = 0.382 or 0.50; BC retracement ∈ {0.382…0.886};
  CD/BC ∈ {1.618, 2.0, 2.24, 2.618}; **D = 0.886 of AX** (B allows 0.856–0.916).
- **Claim:** reversal up at D.
- **Evidence:** B: **rank 1 (best) of 5**, failure 10%, avg rise 44%, **91% reversed at D**, 259 perfect trades;
  post-D targets: C 64%, B 86%, A 58%. Independent ES 15m backtest: 17 trades, PF 1.05, expectancy $10.75/trade
  — break-even.
- **Sources:** https://thepatternsite.com/BatBull.html · https://www.anupshinde.com/harmonic-patterns-backtested

### 36 · Butterfly
- **Origin:** Scott Carney (trademark). Extension pattern — **D completes beyond X** (a fresh extreme).
  **Ratios:** B = 0.786 of XA; D ≈ 1.272 of XA (AD = 1.27 of AX); CD/BC ≈ 1.618 in B's worked example.
- **Claim:** reversal at D against the move that just exceeded X.
- **Evidence:** B: rank 2/5, failure 11%, avg rise 40%, 91% turned at D, >700 perfect trades; post-D: A 39%,
  B 79%, C 49%. Independent backtest: the **only positive of the four** — 29 trades, PF 1.37, expectancy
  $61.82/trade — but it failed cross-instrument (GC PF 0.64, NQ max DD 61%).
- **Sources:** https://thepatternsite.com/ButterflyBull.html · https://www.anupshinde.com/harmonic-patterns-backtested

### 37 · Crab
- **Origin:** Scott Carney (trademark). Deepest extension: **AD/AX = 1.618** (B allows ±3 points). B's worked
  example: AB/AX ≈ 0.618, CB/AB ≈ 0.707, CD/CB ≈ 2.618, AD/AX = 1.625.
- **Claim:** sharpest reversal from an exhaustion overshoot at D.
- **Evidence:** B: rank 3/5, **failure 7% (lowest of the four)**, avg rise 39%, **92% reversed at D**, >550
  perfect trades; post-D: X 65%, A 33%, B 48%. Independent backtest: **negative** — 15m PF 0.43, 5m PF 0.74,
  expectancy −$57/trade. B's high "reversed at D" coexists with a losing trade record: the reversal happens, the
  payoff doesn't cover the stop.
- **Sources:** https://thepatternsite.com/CrabBull.html · https://www.anupshinde.com/harmonic-patterns-backtested

### 38 · AB=CD (bullish and bearish)
- **Origin:** Carney (trademarked); B tested it from public descriptions. Once A, B, C are known, D is
  calculated: BC retracement ∈ {0.382, 0.5, 0.618, 0.707, 0.786, 0.886} of BA, and D = the reciprocal projection
  of BC (equivalently AB ≈ CD).
- **Claim:** price reaches D, then reverses there.
- **Evidence:** B (the sharpest negative finding in the whole catalogue): **bullish — D is reached 100% of the
  time but price turns up there only 38%**; rank 4/5, failure 12%, avg rise 38%, ≥1,741 trades. **Bearish — D
  reached 95% of the time, reverses down only 32%** (keeps rising 68%); rank 5/5, failure 26%, avg decline 13%,
  2,649 trades. **The projection works; the reversal claim does not.**
- **TradeLab:** NOT-TO-TRADE candidate as a fade-at-D rule; possibly useful as a *price target* rule instead.
- **Sources:** https://thepatternsite.com/ABCDBull.html · https://thepatternsite.com/ABCDBear.html

### 39 · Alternate AB=CD
- **Origin:** Carney. Variant used inside the Bat (the extended 1.618 AB=CD). No numeric table published on the
  page read. **Evidence:** none found.
- **Source:** https://harmonictrader.weebly.com/alternate-abcd.html

### 40 · Alternate Bat
- **Origin:** Carney, 2003. **Ratios:** D = 1.13 of XA (the defining element — an *extension*, not a
  retracement); B ≤ 0.382 of XA; BC projection ≥ 2.0; internal AB=CD usually the 1.618. **Claim:** reversal at
  the 1.13 PRZ. **Evidence:** none found.
- **Source:** https://harmonictrader.weebly.com/alternate-bat.html

### 41 · Harmonic Shark
- **Origin:** Carney, 2011. **Structure:** labelled 0-X-A-B-C-D but **completes at C**, not D; AB must extend
  beyond X (failed structure); often precedes a 5-0 (the Shark's C becomes the 5-0's 0 point).
  **Ratios:** B = 1.13–1.618 of XA; C = 0.886 retrace to 1.13 extension of 0X, confluencing with a 1.618–2.24
  extension of AB; invalidation beyond 1.13 of 0X. **Evidence:** none found — the source states no rigorous
  public statistics exist.
- **Source:** https://www.luxalgo.com/library/concept/shark/

### 42 · Cypher
- **Origin:** attributed to Darren Oglesbee. **Ratios:** B = 0.382–0.618 of XA; C = 1.272–1.414 of XA (extends
  beyond A); **D = 0.786 of XC**. **Claim:** reversal at the 0.786 XC completion. **Evidence:** none found.
- **Sources:** https://www.mql5.com/en/blogs/post/753328 · https://www.luxalgo.com/library/concept/shark/

### 43 · 5-0
- **Origin:** Carney. **Structure:** 0-X-A-B-C-D; starts from a *failed* trend, BC is read as the first leg of a
  new trend → functions as a **continuation** entry rather than a deep reversal; contains a reciprocal AB=CD.
  **Ratios:** AB = 1.13–1.618 of XA (must exceed X); BC = 1.618–2.24 of AB; **D = 0.50 retracement of BC**;
  invalidation beyond the 0.618 BC retrace. **Evidence:** none found; rare.
- **Source:** https://www.luxalgo.com/library/concept/5-0/

### 44 · Three Drives
- **Origin:** harmonic authors formalised older "three pushes" lore. **Structure:** three successive symmetric
  pushes to new extremes separated by two pullbacks; symmetry in price *and* time is the identity; a sustained
  fourth push voids it. **Ratios:** each pullback ≈ 0.618 of the prior drive (0.786 tolerated); each drive
  completes at 1.27–1.618 extension of the preceding pullback. **Claim:** third drive = terminal zone.
  **Evidence:** none found.
- **Source:** https://www.luxalgo.com/library/concept/three-drives/

### 45 · Deep Crab
- **Origin:** Carney, 2001. **Ratios:** B = **0.886** of XA (much deeper than the plain Crab); D = **1.618** of
  XA; usually a 1.27 AB=CD. **Evidence:** none found.
- **Source:** https://harmonictrader.com/harmonic-patterns/deep-crab-pattern

### 46 · Nen Star (and "exotic harmonics": White/Black Swan)
- **Origin:** online harmonic communities, not the Gartley lineage. **Ratios (Nen):** B = 0.382–0.786 of XA;
  C = 1.13–1.414 of AB; D = 1.272–2.618 of BC **and** 1.13–1.272 of XA. Exotics share the five-pivot grammar
  with no canonical spec — **ratio windows differ between tools, so two scanners disagree on the same chart.**
- **Evidence:** none published; the source explicitly says definitions vary by tool.
- **Sources:** https://www.tradingview.com/script/u5vmHqnP-Nen-Star-Harmonic-Pattern-TradingFinder-NenStar-Reversal-Auto/ · https://www.luxalgo.com/library/concept/exotic-harmonics

**Harmonic section verdict:** the only independent backtest found (anupshinde.com, ES 15m 2020–2024, same
harness for all four classics) produced Gartley PF 1.40 / Bat 1.05 / Butterfly 1.37 / Crab 0.43, and Butterfly
then failed on NQ and GC. Bulkowski's own 87–92% "reversed at D" rates sit alongside average moves of 36–44% in
a 5-pattern field. No peer-reviewed evidence for any harmonic pattern was found.

---

## Good places for future searches
- https://thepatternsite.com/chartpatterns.html — Bulkowski's alphabetical index of every chart pattern (200+); free, plain fetch, numbers-only extraction as usual.
- https://thepatternsite.com/id75.html · `/id73.html` · `/id84.html` — performance rank, alphabetical rank and failure rank tables for all ~39 patterns, both breakout directions.
- https://thepatternsite.com/top10.html · `/BestPatterns.html` · `/frequency.html` · `/TimePerformance.html` · `/throwbacks.html` — the aggregate statistics used in the backbone above.
- https://thepatternsite.com/CandleEntry.html — Bulkowski's full candlestick index (130+); the candlestick catalogue is Part 2's backbone.
- https://en.wikipedia.org/wiki/Chart_pattern — definitions + the traditional/harmonic/candlestick split.
- https://readthetape.cc/tested — 758k-session open test of 11 patterns (breakouts, engulfing, hammer, doji, crosses).
- https://archive-ouverte.unige.ch/unige:85618 — Bajgrowicz & Scaillet 2012 full text, the FDR null result.
- https://www.anupshinde.com/harmonic-patterns-backtested — the only honest harmonic backtest found (ES 15m, four patterns, includes its own negative results).
- https://www.luxalgo.com/library/concept/ — ratio definitions for Shark, Cypher, 5-0, Three Drives, exotic harmonics.

## Blocked or empty (recorded so Part 2 doesn't re-hit them)
- onlinelibrary.wiley.com (403), tandfonline (403), academic.oup.com (403), journals.sagepub.com (403),
  core.ac.uk (403) — academic full texts; numbers above recovered from search snippets and marked "snippet only".
- quantifiedstrategies.com — bot-verification wall (same wall as previous passes).
- harmonictrader.com/harmonic-patterns/5-0-pattern — redirects to a WordPress login.
- web.mit.edu and cis.upenn.edu copies of Lo et al. — raw/oversized PDF bytes, no extractable text.

## Part 2 covers
The cancelled research thread, now completed: **continuation patterns** — triangles, flags, pennants, high-tight
flags, rectangles, wedges, measured moves, channels, flat bases, all gap types — plus the rest of Bulkowski's
index (scallops, horns, V pivots, dead-cat, small patterns, multi-touch shapes, event flags, Carl V, busted
patterns) so Parts 1+2 catalogue the whole chart-pattern index. The full **candlestick catalogue** (~103
patterns) is Part 3; its aggregate stats are seeded at the end of Part 2.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (MANAGER.md task 4). Items without a draft: review as usual.

- item #1 `head_and_shoulders_top` (formation): Imported: `formations/head_and_shoulders_top.yaml`, untested; the Lab tests it by itself
- item #2 `head_and_shoulders_bottom` (formation): Imported: `formations/head_and_shoulders_bottom.yaml`, untested; the Lab tests it by itself
- item #3 `complex_head_and_shoulders_top` (formation): Imported: `formations/complex_head_and_shoulders_top.yaml`, untested; the Lab tests it by itself
- item #4 `complex_head_and_shoulders_bottom` (formation): Imported: `formations/complex_head_and_shoulders_bottom.yaml`, untested; the Lab tests it by itself
- item #5 `double_top` (formation): Imported: `formations/double_top.yaml`, untested; the Lab tests it by itself
- item #6 `double_bottom` (formation): Imported: `formations/double_bottom.yaml`, untested; the Lab tests it by itself
- item #7 `triple_top` (formation): Imported: `formations/triple_top.yaml`, untested; the Lab tests it by itself
- item #8 `triple_bottom` (formation): Imported: `formations/triple_bottom.yaml`, untested; the Lab tests it by itself

Archived the same day (2026-10-09, the owner's review): all 8 drafts were coded wrong (formations/archive/ARCHIVE.md). The Manager codes the chart patterns itself now (TODO.md → Owner's findings).
