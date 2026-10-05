# Sessions and time

Session opens and closes, the FX day, time-zone shifts, scheduled releases. The fixings are in algo_footprints.md (London 4 pm, K-algo-002), fx.md (Tokyo 9:55, K-fx-001) and gold.md (the LBMA auctions).

### K-sessions-002 · The FX day ends at 17:00 New York
**Rule:** Brokers roll positions and charge swap at 17:00 New York (the FX daily candle boundary, a 5-day week); spreads widen for some minutes around it (K-costs-003).
**Applies to:** FX and gold; anything held over 17:00 New York.
**Source:** broker mechanics, e.g. Pepperstone, FX Swap Trading: How Do Forex Swaps Work? (pepperstone.com).
**Evidence:** practitioner (mechanics, undisputed).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** daily levels for FX and gold use `prev_day` with rollover "17:00" America/New_York, never the UTC day (TOOLS_AUDIT A-06). No entries in the minutes around 17:00 New York.

### K-sessions-003 · For two to three weeks a year, London and New York are one hour closer
**Rule:** The US moves its clocks on the second Sunday of March and the first Sunday of November, Europe on the last Sundays of March and October, so for about three weeks in March and one in October-November the London-New York gap is 4 hours instead of 5, and US releases (08:30 New York) come an hour earlier in London time.
**Applies to:** everything with a session window; most of all strategies anchored in London time that react to New York events.
**Source:** the official daylight-saving rules of the US and the EU (calendar fact). We also saw it in data: HistData's timestamps follow the European switch (research/DATA_SOURCES.md).
**Evidence:** practitioner (calendar fact, checked in data).
**Tested by:** nothing yet: test being built (PLAN.md, Build tests for the knowledge rules)
**Use:** define every window in the market's own time zone (`session.timezone`), never as a fixed UTC offset; our engine does this. A result that changes in those weeks is a time-zone effect, not an edge.

### K-sessions-004 · Scheduled US releases spike volatility and spreads at a fixed minute
**Rule:** Employment (NFP, first Friday of the month), CPI and other 08:30 New York releases, and FOMC decisions at 14:00, cause a sharp spike in volatility and spreads that lasts minutes to about half an hour. We saw NFP bars of 30-80 pips in EURUSD against about 2 pips in the minute before.
**Applies to:** EURUSD, GBPUSD, USDJPY, XAUUSD, NAS100; M1-M30.
**Source:** our own measurement on HistData EURUSD 2023 (research/DATA_SOURCES.md); practitioner reports of gold spreads widening many times over (magnitudes not verified).
**Evidence:** tested by us (the spike exists); practitioner (the spreads).
**Tested by:** nothing yet: test being built (PLAN.md). The Formationer measures direction, not range: nfp_first15_continuation (direction after NFP) was rejected and archived 2026-10-05, but on its 192 events 28% reached 0.5 ATR against 18% of the baseline (90% CI of the excess [+0.03, +0.18]): the spike shows; a range test (a `reach` claim) is still needed
**Use:** no entries in the release minute; the cost model must widen costs there (TOOLS_AUDIT A-02). A news calendar would let strategies stand aside: not planned yet.
