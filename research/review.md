---
at: 2026-10-22 02:40 UTC
lab: not checked (Keeper's)
by: Developer
---
# Six new indicators the free agents named, checked against TA-Lib
**Strategies can now use `aroon`, `willr`, `vortex`, `chop`, `kama` (with its efficiency ratio `kama.er`) and `pgo` directly**, instead of the long hand-written formulas or approximations the drafts used. Four of them give exactly TA-Lib's numbers from their first bar; the Choppiness Index and the Pretty Good Oscillator (not in TA-Lib) are checked on hand-worked bars. None is proven yet: the Inventor gives each a test (a filter job or a formation) before a strategy leans on it. The VIX half of the task waits on the broker's symbol list (a Keeper check, now due).
