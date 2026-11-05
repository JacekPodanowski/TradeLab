# turnaround-tuesday-index-evidence
Searched: web search and direct pages/PDFs (WH SelfInvest, MQL5, YuRa, NAAIM, Gregoriou, Algomatic). Result: 5 items. Blocked or empty sites: QuantifiedStrategies (reCAPTCHA), SSRN (Cloudflare/origin refusal).

## 1 · NOT-TO-TRADE · FTSE 100 Monday effect after the bid-ask spread
**Rules:** Long the FTSE 100 on Monday / after a down Monday, exit Tuesday; the paper tests the day-of-week effect with the bid-ask spread as the transaction cost. Exact entry time and holding variant: unknown.
**Source:** Gregoriou, Kontonikas & Tsitsianis, "The day of the week effect in the UK stock market: a note on the impact of transaction costs" (2004), https://uhra.herts.ac.uk/id/eprint/51/1/102618.pdf
**Evidence:** FTSE 100, 1986-1997, 3,131 daily observations. The Monday/day-of-week effect is present before costs and disappears once the bid-ask spread is charged. Not out of sample; no live record.
**Critique:** Old sample, spread-only cost model, and it tests a day-of-week long rather than exactly "buy after a down Monday". A modern CFD also pays swaps and slippage, so this is a lower bound on the cost problem.
**Survives costs?** No. The paper's central result is that the FTSE Monday effect is not significant after the spread.
**Next step:** Do not test a pure FTSE Monday/Turnaround Tuesday long. Use this as the non-US cost baseline.

## 2 · NOT-TO-TRADE · Cross-country IBS/Turnaround Tuesday is US-only; the DAX ETF is inverted
**Rules:** Long a local equity index ETF at Monday's close when the IBS (close-low)/(high-low) is low or after a down Monday, exit Tuesday's close.
**Source:** Alexandros Pagonidis, "The IBS Effect: Mean Reversion in Equity ETFs" (NAAIM, 2014), https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf
**Evidence:** US equity ETFs show strong IBS mean reversion, strongest on Mondays ("Turnaround Tuesday"). Local equity index ETFs in France, Australia, Germany, Spain, Switzerland, Taiwan and the UK either do not exhibit it or show a much smaller effect; the German DAX ETF effect is even inversed (the top IBS bucket has the highest returns). Sample runs to 2013. No out-of-sample non-US confirmation.
**Critique:** ETF-era sample, IBS rather than a down-Monday close, and the paper does not model our CFD swaps. The inversion in Germany is the opposite of the claimed long edge.
**Survives costs?** No non-US edge to survive. The US effect is small and cost-sensitive; outside the US the published evidence is absent or reversed.
**Next step:** Do not test a pure non-US IBS/Turnaround Tuesday long. Treat this as the cross-country null that the Lab's own `h_turnaround_tuesday` result agrees with.

## 3 · STRATEGY · Stagge DAX Turnaround Tuesday (34-day MA, Monday to Wednesday)
**Rules:** GER40, long only. At Monday 17:45 Europe/Berlin, if the DAX is below its 34-day SMA, buy at market. Exit Wednesday 09:20 Europe/Berlin. Emergency stop 200 index points; no target; no other filter. The source says "hold about 36 hours", but its exact automated times imply about 39h35m; the draft uses the exact times and encodes the 200-point stop as `pips: 200`.
**Source:** André Stagge, "DAX Turnaround Tuesday", WH SelfInvest, https://www.whselfinvest.com/en-ch/trading-platform/free-trading-strategies/tradingsystem/60-dax-turnaround-tuesday-andre-stagge-free
**Evidence:** Published track record since 2007 on the vendor page; automated version 17:45 Monday to 09:20 Wednesday. Trade count, costs and drawdown: unknown in the text. This is a new-evidence variant of the failed `h_turnaround_tuesday` line, not a v2 of the down-Monday close rule: it adds the SMA34 filter, enters after the Monday cash close, holds into Wednesday, and uses a fixed 200-point emergency stop. A related vendor simulation (MQL5 "Second Wind", DE40 below daily SMA40, Monday 09:05 to Tuesday 22:55) reports 446 trades in 2005-2026, PF 1.39 after spread plus one night swap, max DD 9.0%; it is not the same rule (https://www.mql5.com/en/blogs/post/778434).
**Critique:** Vendor-hosted track record, unclear whether real or hypothetical, no trade count or costed return. The MA filter may be long beta in a secular DAX bull market; the 200-point stop is about 1% at DAX 20,000, so risk per trade is large. A 2-night GER40 long costs about 7.8 index points (1.8 spread+slippage, 6 swap), only ~4% of the 200-point stop; the cost line is not the main problem, the missing evidence is.
**Survives costs?** Plausible but unproven. The cost is small relative to the stop, but the source gives no net return, trade count, or out-of-sample split.
**Next step:** Test the exact rule with the 200-point stop and Wednesday 09:20 exit on GER40 M5; compare with a Monday-close/Tuesday-close version and with a no-MA control to see whether the filter or the long beta carries it.
**File:** strategies/stagge_dax_turnaround/v1.tsf.yaml

## 4 · RULE · Overnight financing consumes the multi-night index bounce
**Rules:** Long an index CFD at Monday's close after a down Monday, exit Tuesday or Wednesday at the close; pay the long swap every night held.
**Source:** YuRa Trading, "Turnaround Tuesday", https://yuratrading.com/blogs/turnaround-tuesday
**Evidence:** S&P 500, Dow and Nasdaq 100 CFDs, 2019-2021 in-sample, 2022-2026 out-of-sample. 133 trades, +0.55% pre-cost, 58.6% winners, about 6x the round-trip cost gross. With 1.5% risk sizing and costs: net -$40.16, PF 0.95 on 121 trades; financing -$84.44 against a pre-cost +$67.48. The best in-sample 3-night hold has PF 1.10, below the source's 1.30 threshold. US indices, not DAX/FTSE, but the financing arithmetic applies to any multi-night index CFD.
**Critique:** Vendor test, US-only, retail CFD costs. The pre-cost edge is real but small; the result is dominated by financing, not by the entry signal.
**Survives costs?** No. Financing alone exceeds the gross bounce in the source's own sample.
**Next step:** Use as a hard gate for any non-US Turnaround Tuesday draft: gross edge must exceed roughly 2x financing plus spread, or hold only one night. Do not test a 3-night index CFD hold without a much larger gross edge.

## 5 · LEAD · Algomatic 20-year DAX40/FTSE100 Turnaround Tuesday test
**Rules:** Time-based Monday entry with a daily MA filter; exact entry time, exit, stop and sizing are behind the paywall. The free post covers a related US Tech 100/DAX40 time-based mean-reversion rule with a daily MA filter.
**Source:** Algomatic Trading, "Strategy #13: How a boring weekly rule..." (Substack, 2026), https://algomatictrading.substack.com/p/strategy-13-how-a-boring-weekly-rule ; free post: https://www.algomatictrading.com/post/turnaround-tuesday-strategy-for-major-indices
**Evidence:** The paid preview reports a 20-year test on Nasdaq 100, DAX40 and FTSE100, 1-hour data, April 2006 to January 2026, 2-point spread, ATR sizing and a fixed percentage stop: CAGR 4.68-5.76%, max drawdown 5.61-17.42%, win rate 58-60%, PF 1.43-1.63. Exact rules are not visible.
**Critique:** Paywalled, vendor-run, no independent replication; 2-point spread may be optimistic for DAX40/FTSE100, and swaps are not included. The free post is a different rule on a different symbol mix.
**Survives costs?** Unknown. The reported PF is after 2-point spread but not after our GER40/UK100 swaps; it is promising enough to pursue.
**Next step:** Obtain the exact rules or reconstruct them from the free post, then test DAX40 and FTSE100 with our spread, slippage and swaps.

## Good places for future searches
- https://algomatictrading.substack.com/p/strategy-13-how-a-boring-weekly-rule: paid, exact DAX40/FTSE100/Nasdaq 20-year rules; the best lead.
- https://www.whselfinvest.com/en-ch/trading-platform/free-trading-strategies/tradingsystem/60-dax-turnaround-tuesday-andre-stagge-free: Stagge DAX track record since 2007; no costs or trade count.
- https://www.mql5.com/en/blogs/post/778434: DE40 SMA40 Monday-to-Tuesday simulation, 2005-2026, costed; related but not the same rule.
- https://yuratrading.com/blogs/turnaround-tuesday: explicit financing math on US index CFDs.
- https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf: cross-country IBS null; US-only effect.
- https://uhra.herts.ac.uk/id/eprint/51/1/102618.pdf: FTSE 100 day-of-week effect after bid-ask spread.
- https://www.quantifiedstrategies.com/turnaround-tuesday-strategy/: blocked by reCAPTCHA; retry later.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #3 `stagge_dax_turnaround` (strategy): Imported: `strategies/stagge_dax_turnaround/v1.tsf.yaml`, untested; the Lab tests it by itself
