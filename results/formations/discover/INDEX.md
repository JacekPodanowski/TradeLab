# Formation discovery: every scan

Written 2026-10-13 02:31 UTC by the Lab (src/tradelab/formations/discover.py, steps 8-9). The scans are listed in control/discover.yaml; one table per scan in this folder.

**Counted:** 113 discovery candidates in the ledger's pool `formations`, which holds 371 trials (30% of it). Every trial raises m in the Formationer's Benjamini-Hochberg correction (q = p · m / rank), so each scan makes every formation's test harder: a scan worth running finds more than it costs.

**Pace:** one new scan at a time, after the last one’s verdicts. Next: btcusd_h4_252699, waiting for the verdicts of 4 filed candidates (disc_usdjpy_h4_252699_down01, disc_usdjpy_h4_252699_down02, disc_usdjpy_h4_252699_up01, disc_usdjpy_h4_252699_up02).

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
| [usdjpy_h4_252699](usdjpy_h4_252699.md) | USDJPY | H4 | 2026-10-13 | 970 | 4 | 4 | 4 | 4 untested |
| btcusd_h4_252699 | BTCUSD | H4 | not yet | – | – | 0 | 0 | – |
| xtiusd_h4_252699 | XTIUSD | H4 | not yet | – | – | 0 | 0 | – |
| us500_h1_252699 | US500 | H1 | not yet | – | – | 0 | 0 | – |
| us500_h4_252699 | US500 | H4 | not yet | – | – | 0 | 0 | – |
| ger40_h1_252699 | GER40 | H1 | not yet | – | – | 0 | 0 | – |
| ger40_h4_252699 | GER40 | H4 | not yet | – | – | 0 | 0 | – |
| xagusd_h1_252699 | XAGUSD | H1 | not yet | – | – | 0 | 0 | – |
| xagusd_h4_252699 | XAGUSD | H4 | not yet | – | – | 0 | 0 | – |
| audusd_h1_252699 | AUDUSD | H1 | not yet | – | – | 0 | 0 | – |
| audusd_h4_252699 | AUDUSD | H4 | not yet | – | – | 0 | 0 | – |
| usdcad_h1_252699 | USDCAD | H1 | not yet | – | – | 0 | 0 | – |
| usdcad_h4_252699 | USDCAD | H4 | not yet | – | – | 0 | 0 | – |
| ethusd_h1_252699 | ETHUSD | H1 | not yet | – | – | 0 | 0 | – |
| ethusd_h4_252699 | ETHUSD | H4 | not yet | – | – | 0 | 0 | – |
| xrpusd_h1_252699 | XRPUSD | H1 | not yet | – | – | 0 | 0 | – |
| xrpusd_h4_252699 | XRPUSD | H4 | not yet | – | – | 0 | 0 | – |
| solusd_h1_252699 | SOLUSD | H1 | not yet | – | – | 0 | 0 | – |
| solusd_h4_252699 | SOLUSD | H4 | not yet | – | – | 0 | 0 | – |
| xmrusd_h1_252699 | XMRUSD | H1 | not yet | – | – | 0 | 0 | – |
| xmrusd_h4_252699 | XMRUSD | H4 | not yet | – | – | 0 | 0 | – |

**Confirmed:** **Confirmed:** none yet.
