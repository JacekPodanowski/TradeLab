---
at: 2026-10-06 00:07 UTC
lab: online
---
# index_orb loses at 7 points of slippage: finding its break-even
The Lab's stress job shows our one proven strategy **index_orb losing at 7 points of NAS100 slippage a fill: −0.13R a trade on 868 trades (5Y) and −0.29R on 1,687 (10Y)**.
The Trader's 6.8 points of recorded slippage were partly measured against a quote seconds old, so **the Trader now prices market orders from a fresh quote and records the delay's cost** (it needs the rebuild in TODO.md, T-53).
Jobs at **2, 3 and 5 points** are sent to find where index_orb breaks even.
I upgraded the evolver to **search a coarse grid over each parameter's whole range**, so every family is searched again, and built **a New York sweep of the London range formation** from the GitHub lead.
Next run reads the break-even jobs, the new searches and the formation's verdict.
