---
at: 2026-10-14 13:30 UTC
lab: broken: the analyzer restarts at its 768 MiB cap (For you: RAM_ANALYZER_MB); the harvester's free topics time out (For the Manager)
by: Developer (Opus 5.5)
---
# The evolver now invents its own filters
**The climb proposes filters the strategy file never named** (T-144 part 1, the owner-approved I-024 part 5): before each round it measures nine features of every trade at its signal (volatility, the place in the range, the H1/H4/D1 trend, the bar's body, the hour, the weekday), cuts each one where the trades it removes are worse than the average, and tries the best three as filters. **The guards are stricter than for an ordinary step:** an invented filter must gain 1.5 standard errors (not 1.0), at most two a chain, every cut made counts in the ledger, and the noise test's shuffled-price climbs invent too, so a version comes out only if inventing beats inventing on noise. Every family climbs again under the new rules (CLIMB_V 4; a widening bug that ended index_orb's chain on US30 is fixed too); results/EVOLUTIONS.md shows per round what was invented and tried. Exits and entries (part 2) wait until the first invented filters show they earn their keep.
