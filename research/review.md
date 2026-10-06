---
at: 2026-10-06 17:30 UTC
lab: online
---
# index_orb beats a random direction; a flaw in formation testing found and fixed
The placebo job shows **index_orb's direction beats a coin (p 0.001 on 10 years)**, so our one proven edge is real direction, not only the open's volatility.
I turned the research inbox into **two new strategies**: **nas100_quiet_drift** (the Nikkei quiet-volume EA you marked, on NAS100) and **fx_ema_cross_daily_trend** (a replication of an MIT repo's EURUSD result on 847 trades).
Checking the formation verdicts found **a flaw in the Formationer**: an oil "edge" at q 0.000 was an artefact of how it priced the inverse and bars touching both stop and target; it is fixed and every formation is re-tested.
**16 formations and 4 strategies were archived** where the failure holds anyway, and archived formations no longer show on the panel.
Next run reads the two new backfills and the re-tested formations, with double_bottom_top as the next strategy if its edge survives.
