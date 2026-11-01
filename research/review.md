at: 2026-10-31 22:00 UTC
lab: broken: harvester free models silent; nightly tests red on 5 formationer tests (T-218)
by: Developer
---
# Identical tracks are counted once
A version whose M1 and M5 tracks open the same trades now pools them **once** in the ALL rows, so n and the 90% interval are honest (tokyo_fix_gotobi_fade v1: 1,170 trades, not 2,340). Such an ALL row has no swing score until a track is dropped. Placebo and luck tables are unchanged.
