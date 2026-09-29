# Sessions and time

Session opens and closes, the FX day, time-zone shifts, scheduled releases. The fixings are in algo_footprints.md (London 4 pm, K-algo-002), fx.md (Tokyo 9:55, K-fx-001) and gold.md (the LBMA auctions).

### K-sessions-001 · London and the London-New York overlap carry the FX day
**Rule:** FX turnover, volatility and the tightest spreads concentrate in the London session and its overlap with New York (about 12:00-16:00 London); the Asian session tends to build a range that London then breaks, and London sets most of the day's high and low in EUR and GBP.
**Applies to:** EURUSD, GBPUSD, USDJPY (and gold); intraday.
**Source:** Ito, T. & Hashimoto, Y. (2006), Intraday Seasonality in Activities of the Foreign Exchange Markets: Evidence from the Electronic Broking System, NBER WP 12413 (EBS data); BIS Triennial Central Bank Survey (turnover by centre). "London sets the range": practitioner consensus, no study checked.
**Evidence:** paper (activity pattern); practitioner (the range claim) → formations/asian_range_london_breakout.yaml (untested)
**Use:** the basis of london_breakout and the London window of pdh_pdl_sweep; test an overlap-hours variant. Costs are lowest in these hours.

### K-sessions-002 · The FX day ends at 17:00 New York
**Rule:** Brokers roll positions and charge swap at 17:00 New York (the FX daily candle boundary, a 5-day week); spreads widen for some minutes around it (K-costs-003).
**Applies to:** FX and gold; anything held over 17:00 New York.
**Source:** broker mechanics, e.g. Pepperstone, FX Swap Trading: How Do Forex Swaps Work? (pepperstone.com).
**Evidence:** practitioner (mechanics, undisputed).
**Use:** daily levels for FX and gold use `prev_day` with rollover "17:00" America/New_York, never the UTC day (TOOLS_AUDIT A-06). No entries in the minutes around 17:00 New York.

### K-sessions-003 · For two to three weeks a year, London and New York are one hour closer
**Rule:** The US moves its clocks on the second Sunday of March and the first Sunday of November, Europe on the last Sundays of March and October, so for about three weeks in March and one in October-November the London-New York gap is 4 hours instead of 5, and US releases (08:30 New York) come an hour earlier in London time.
**Applies to:** everything with a session window; most of all strategies anchored in London time that react to New York events.
**Source:** the official daylight-saving rules of the US and the EU (calendar fact). We also saw it in data: HistData's timestamps follow the European switch (research/DATA_SOURCES.md).
**Evidence:** practitioner (calendar fact, checked in data).
**Use:** define every window in the market's own time zone (`session.timezone`), never as a fixed UTC offset; our engine does this. A result that changes in those weeks is a time-zone effect, not an edge.

### K-sessions-004 · Scheduled US releases spike volatility and spreads at a fixed minute
**Rule:** Employment (NFP, first Friday of the month), CPI and other 08:30 New York releases, and FOMC decisions at 14:00, cause a sharp spike in volatility and spreads that lasts minutes to about half an hour. We saw NFP bars of 30-80 pips in EURUSD against about 2 pips in the minute before.
**Applies to:** EURUSD, GBPUSD, USDJPY, XAUUSD, NAS100; M1-M30.
**Source:** our own measurement on HistData EURUSD 2023 (research/DATA_SOURCES.md); practitioner reports of gold spreads widening many times over (magnitudes not verified).
**Evidence:** tested by us (the spike exists); practitioner (the spreads).
**Use:** no entries in the release minute; the cost model must widen costs there (TOOLS_AUDIT A-02). A news calendar would let strategies stand aside: not planned yet.
