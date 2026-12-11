# gold-day-of-week-drift-evidence
Searched: Seasonax, MarketCheese, IMC/Business Perspectives, CESifo, RePEc/Springer, Wiley. Result: 3 items. Blocked or empty sites: SSRN PDFs (Cloudflare), ScienceDirect full text (paywall), Springer full text (JS challenge), Caporale & Plastun 2017 (paywall).

## 1 · NOT-TO-TRADE · Gold Friday close-to-close drift
**Rules:** Buy XAUUSD at the Thursday daily close and sell at the Friday daily close. No filter. This is the line TradeLab already tested as `gold_friday_calendar_long` v1/v2; do not re-draft it.
**Source:** Kohli 2012, "Day-of-the-week effect and January effect examined in gold and silver metals", IMC 2012, https://businessperspectives.org/images/pdf/applications/publishing/templates/article/assets/4996/IMC_2012_02_Kohli.pdf · Seasonax, 5 Feb 2018, https://www.seasonax.com/the-strange-behavior-of-gold-investors-from-monday-to-thursday/ · Anton Volkov, MarketCheese, 8 Jun 2022, https://marketcheese.com/research/1174-the-day-of-the-week-effect-in-the-gold-market · Yu, Lee & Shih 2016, Banks and Bank Systems 11(2):33-44, https://pdfs.semanticscholar.org/7cb4/bf57a4799ac172f09807b3b0ca70ef22e856.pdf
**Evidence:** Seasonax: gold 2000-2017, 4,585 trading days; Friday +7.50% annualized vs +8.84% total; the first four days were sideways and Tuesday slightly negative. MarketCheese: gold futures daily 1990-Mar 2022, 8,216 values; Friday +0.097%/trade, 53.49% positive, 82% of the total increase, max DD 17.53%; Wednesday +0.022%, Thursday +0.018%, Tuesday -0.003%, Monday -0.017%. Kohli 1980-Oct 2012: Friday positive and significant; Monday -0.000468 (p=0.115), Wednesday +0.000551 (p=0.063), Thursday ~0 (p=0.96). Yu/Lee/Shih 1978-2011: Friday London +0.000385, NY +0.00029, Tokyo +0.000215; Tuesday negative; Monday effect gone.
**Critique:** Seasonax and MarketCheese give no t-stat; MarketCheese charges no costs and its close-to-close return includes the overnight gap. Blose & Gondhalekar 2013 (1975-2011) find Friday-close-to-Monday-close returns lower than weekdays only in bear markets, not in bull markets. TradeLab's own v1 has 3Y/5Y intervals reaching below 0; v2's year gate made it worse.
**Survives costs?** No. Gross Friday mean 0.097% at $1,800 gold = $1.75, above the $1.28 4× round-trip bar, but a long Thursday-to-Friday hold pays one night's swap 0.45 plus round trip 0.32 = 0.77; net ~$0.98, below the $1.28 bar; v1's 3Y/5Y intervals already reach below 0.
**Next step:** Do not test the calendar long again. If revisiting, test only an overnight/session decomposition (item 2) with a new mechanism.
**File:** none (failed line; no file).

## 2 · RULE · The gold weekday drift is an overnight effect, not a Friday daytime effect
**Rules:** Decompose any gold weekday return into overnight (prior close to open) and intraday (open to close). Do not buy the Friday London/NY session on the strength of a positive Friday close-to-close number; the positive drift may be earned before the session opens.
**Source:** Blose, Gondhalekar & Kort 2018, "Overnight versus day returns in gold and gold related assets", Journal of Economics and Finance 42:526-549, DOI 10.1007/s12197-017-9403-0, abstract at https://ideas.repec.org/a/spr/jecfin/v42y2018i3d10.1007_s12197-017-9403-0.html
**Evidence:** 1985-2015. Overnight returns significantly positive and day returns significantly negative in COMEX gold futures, London Fix gold, gold miners, gold closed-end funds and ETFs; the asymmetry is present in both up and down markets and survives transaction costs. Search snippet: $100 in gold on 1 Jul 1985 was $368.53 on 30 Jun 2015; overnight-only was $4,673.69; day-only was $7.89; London Fix gold returned 4.44%/yr. Full text was blocked, so the $100 figures are from the paper's snippet, not an independent replication.
**Critique:** "Day" and "overnight" are defined by market/fixing boundaries, not our CFD rollover; the paper's exact windows must be mapped before testing. The snippet's numbers are gross of the costs in `brief/costs.md`.
**Survives costs?** N/A as a rule, but the overnight-only leg still pays one swap 0.45 plus round trip 0.32 = 0.77; a gross move must clear the $1.28 4× round-trip bar before that swap.
**Next step:** Use as a falsification gate for any Friday or session draft: test the overnight leg and the intraday leg separately.
**File:** none.

## 3 · STRATEGY · Gold Monday open-to-close short
**Rules:** Short XAUUSD on Monday 00:00-21:00 UTC, stop 2 ATR(14), target 2R (4 ATR), one trade per day, time exit 21h. Source rule: sell on Monday open, close on Monday close. The source gives no timezone or intraday stop; the draft uses the Monday UTC session as a proxy and researcher-supplied stop/target.
**Source:** Caporale, Gil-Alana, Plastun & Makarenko 2014, "The Weekend Effect: A Trading Robot and Fractional Integration Analysis", CESifo Working Paper 4849, https://www.ifo.de/DocDL/cesifo1_wp4849.pdf
**Evidence:** Gold 2005-Apr 2014. Strategy 2 (sell Monday open, close Monday close): 449 trades, 50% profitable, total net +15,673, +35/deal. Strategy 1 (sell Friday close, close Monday close): 453 trades, 46% profitable, total net -18,733, -41/deal. The paper concludes weekend strategies are profitable only in a minority of gold and stock cases, most in FX. MarketCheese 1990-2022: Monday average -0.017%, the worst day, max DD 48.48%.
**Critique:** The sample ends Apr 2014. Yu/Lee/Shih 2016 find the Monday effect gone: Monday means London +0.000059, NY -0.000008, Tokyo +0.000089. The +35/deal is tiny and the contract size is not stated. The source has no stop or target; those are additions.
**Survives costs?** Likely no. If +35/deal is $0.35/oz on a 100 oz lot, that is only ~1.1× our 0.32 round trip and fails the 4× rule. Test only to confirm the null, not as a keeper.
**Next step:** TradeLab test on 10Y XAUUSD; expect no edge. If it fires, check whether any positive result is pre-2015.
**File:** strategies/gold_monday_short/v1.tsf.yaml

## Good places for future searches
- https://www.seasonax.com/the-strange-behavior-of-gold-investors-from-monday-to-thursday/ — weekday seasonality tables for gold and HUI; gross, no costs.
- https://marketcheese.com/research/1174-the-day-of-the-week-effect-in-the-gold-market — daily gold futures 1990-2022 with an XLSX appendix; no costs.
- https://www.ifo.de/DocDL/cesifo1_wp4849.pdf — direct trading-robot weekend strategies with net PnL per deal.
- https://ideas.repec.org/a/spr/jecfin/v42y2018i3d10.1007_s12197-017-9403-0.html — overnight vs day abstract; full text paywalled.
- https://businessperspectives.org/images/pdf/applications/publishing/templates/article/assets/4996/IMC_2012_02_Kohli.pdf — day-of-week t-stats for gold and silver, 1980-2012.
- https://pdfs.semanticscholar.org/7cb4/bf57a4799ac172f09807b3b0ca70ef22e856.pdf — Tokyo/London/NY weekday means.
- SSRN PDFs and ScienceDirect full text were blocked; use abstracts/snippets only.

## TradeLab import

The Lab imported each valid draft by itself (T-64): the backfill or the Formationer tests it, the auto-archive removes what fails. Review an imported draft against the item's Rules only once it survives (EXECUTOR.md task 4). Items without a draft: review as usual.

- item #3 `gold_monday_short` (strategy): Imported: `strategies/gold_monday_short/v1.tsf.yaml`, untested; the Lab tests it by itself
