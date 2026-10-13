# Formation discovery: every scan

Written 2026-10-13 04:37 UTC by the Lab (src/tradelab/formations/discover.py, steps 8-9). The scans are listed in control/discover.yaml; one table per scan in this folder.

**Counted:** 245 discovery candidates in the ledger's pool `formations`, which holds 511 trials (48% of it). Every trial raises m in the Formationer's Benjamini-Hochberg correction (q = p · m / rank), so each scan makes every formation's test harder: a scan worth running finds more than it costs.

**Pace:** one new scan at a time, after the last one’s verdicts. Next: xmrusd_h1_252699 (no filed candidate waits for a verdict; it runs once its history is on disk).

| scan | symbol | tf | run | events | candidates | counted | filed | verdicts |
|---|---|---|---|---|---|---|---|---|
| [nas100_h1_252699](nas100_h1_252699.md) | NAS100 | H1 | 2026-10-12 | 3,669 | 14 | 14 | 11 | 10 rejected, 1 needs_more_data |
| [xauusd_h1_252699](xauusd_h1_252699.md) | XAUUSD | H1 | 2026-10-13 | 3,385 | 13 | 13 | 10 | 10 rejected |
| [eurusd_h1_252699](eurusd_h1_252699.md) | EURUSD | H1 | 2026-10-13 | 3,620 | 14 | 14 | 11 | 11 rejected |
| [gbpusd_h1_252699](gbpusd_h1_252699.md) | GBPUSD | H1 | 2026-10-13 | 3,639 | 14 | 14 | 12 | 12 rejected |
| [usdjpy_h1_252699](usdjpy_h1_252699.md) | USDJPY | H1 | 2026-10-13 | 3,641 | 14 | 14 | 11 | 10 rejected, 1 needs_more_data |
| [btcusd_h1_252699](btcusd_h1_252699.md) | BTCUSD | H1 | 2026-10-13 | 3,076 | 12 | 12 | 9 | 9 rejected |
| [xtiusd_h1_252699](xtiusd_h1_252699.md) | XTIUSD | H1 | 2026-10-13 | 3,150 | 12 | 12 | 10 | 10 rejected |
| [nas100_h4_252699](nas100_h4_252699.md) | NAS100 | H4 | 2026-10-13 | 1,087 | 4 | 4 | 4 | 4 rejected |
| [xauusd_h4_252699](xauusd_h4_252699.md) | XAUUSD | H4 | 2026-10-13 | 959 | 4 | 4 | 4 | 3 rejected, 1 needs_more_data |
| [eurusd_h4_252699](eurusd_h4_252699.md) | EURUSD | H4 | 2026-10-13 | 1,022 | 4 | 4 | 4 | 4 rejected |
| [gbpusd_h4_252699](gbpusd_h4_252699.md) | GBPUSD | H4 | 2026-10-13 | 985 | 4 | 4 | 4 | 4 rejected |
| [usdjpy_h4_252699](usdjpy_h4_252699.md) | USDJPY | H4 | 2026-10-13 | 970 | 4 | 4 | 4 | 4 rejected |
| [btcusd_h4_252699](btcusd_h4_252699.md) | BTCUSD | H4 | 2026-10-13 | 926 | 4 | 4 | 4 | 4 rejected |
| [xtiusd_h4_252699](xtiusd_h4_252699.md) | XTIUSD | H4 | 2026-10-13 | 911 | 4 | 4 | 4 | 4 rejected |
| [us500_h1_252699](us500_h1_252699.md) | US500 | H1 | 2026-10-13 | 3,655 | 13 | 13 | 12 | 12 rejected |
| [us500_h4_252699](us500_h4_252699.md) | US500 | H4 | 2026-10-13 | 1,032 | 4 | 4 | 4 | 4 rejected |
| [ger40_h1_252699](ger40_h1_252699.md) | GER40 | H1 | 2026-10-13 | 3,474 | 13 | 13 | 12 | 11 rejected, 1 needs_more_data |
| [ger40_h4_252699](ger40_h4_252699.md) | GER40 | H4 | 2026-10-13 | 966 | 4 | 4 | 4 | 4 rejected |
| [xagusd_h1_252699](xagusd_h1_252699.md) | XAGUSD | H1 | 2026-10-13 | 3,317 | 12 | 12 | 10 | 10 rejected |
| [xagusd_h4_252699](xagusd_h4_252699.md) | XAGUSD | H4 | 2026-10-13 | 924 | 4 | 4 | 4 | 4 rejected |
| [audusd_h1_252699](audusd_h1_252699.md) | AUDUSD | H1 | 2026-10-13 | 3,715 | 14 | 14 | 13 | 12 rejected, 1 needs_more_data |
| [audusd_h4_252699](audusd_h4_252699.md) | AUDUSD | H4 | 2026-10-13 | 965 | 4 | 4 | 4 | 3 rejected, 1 needs_more_data |
| [usdcad_h1_252699](usdcad_h1_252699.md) | USDCAD | H1 | 2026-10-13 | 3,578 | 13 | 13 | 11 | 11 rejected |
| [usdcad_h4_252699](usdcad_h4_252699.md) | USDCAD | H4 | 2026-10-13 | 929 | 4 | 4 | 4 | 4 rejected |
| [ethusd_h1_252699](ethusd_h1_252699.md) | ETHUSD | H1 | 2026-10-13 | 3,108 | 12 | 12 | 9 | 9 rejected |
| [ethusd_h4_252699](ethusd_h4_252699.md) | ETHUSD | H4 | 2026-10-13 | 889 | 4 | 4 | 4 | 4 rejected |
| [xrpusd_h1_252699](xrpusd_h1_252699.md) | XRPUSD | H1 | 2026-10-13 | 2,439 | 9 | 9 | 8 | 8 rejected |
| [xrpusd_h4_252699](xrpusd_h4_252699.md) | XRPUSD | H4 | 2026-10-13 | 674 | 4 | 4 | 2 | 2 rejected |
| [solusd_h1_252699](solusd_h1_252699.md) | SOLUSD | H1 | 2026-10-13 | 1,806 | 6 | 6 | 6 | 6 rejected |
| [solusd_h4_252699](solusd_h4_252699.md) | SOLUSD | H4 | 2026-10-13 | 470 | 4 | 4 | 4 | 4 rejected |
| xmrusd_h1_252699 | XMRUSD | H1 | not yet | – | – | 0 | 0 | – |
| xmrusd_h4_252699 | XMRUSD | H4 | not yet | – | – | 0 | 0 | – |

**Confirmed:** **Confirmed:** none yet.
