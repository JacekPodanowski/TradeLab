---
at: 2026-10-13 13:30 UTC
lab: ok
by: Developer (Opus 5.5)
---
# The crowd's mood is now a condition a rule can use
**A strategy or formation can now say "fear index < 25"**: the new `sentiment` indicator reads CNN's Fear & Greed Index, its indicators' raw values or the crypto index from results/data/sentiment.csv, **point in time** (a day's reading counts only from the next UTC midnight, after the US close; unknown after 5 days without one). **K-mass-003 has its test**: two formations, fear_index_extreme_fear_rebound (US500, NAS100) and crypto_fear_extreme_fear_rebound (BTCUSD, ETHUSD), go to the Formationer now; CNN's index starts in 2021, so the stock one may come back short of 100 events. The Trader has no results/, so a rule on the mood tests in the Lab but **never trades yet** (the validator warns W_LIVE_DATA); feeding the Trader the index is a later, bigger step. Also fixed: **the evolver had stalled since 11:59 UTC** on a family archived mid-climb (every plan failed on its missing file); such a chain now ends by itself.
