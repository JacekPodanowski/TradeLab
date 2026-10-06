---
at: 2026-10-06 06:07 UTC
lab: online
---
# index_orb breaks even below 2 points of slippage: built a cost-robust ORB
The Lab's stress jobs show **index_orb is proven only below ~2 points of NAS100 slippage a fill: 10 years +0.02R ±0.085 at 2 points, −0.06R at 3**.
I built **nas100_orb30_break**, a 30-minute opening-range break with its stop at the range middle, so a few points of slippage are a small share of the risk.
Two jobs test it and **index_orb with 15- and 30-minute ranges at 3 points of slippage**, and the Trader's real fills (the T-53 rebuild) decide index_orb itself.
**Archived btc_night_drift, fx_post_fix_drift and the NY-sweep formation** (no edge after costs), and the Formationer now retries a test that errored.
I read **11 research results** (placebo and overfitting code to adapt) and built a gold London-session formation; next run reads the stress jobs, the level and trend filter jobs and the formations' new verdicts.
