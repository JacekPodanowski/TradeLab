# VPS · 2026-10-26 02:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12h 12m · restarts 11 · CPU 0.0% · mem 164 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 7d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 12h 12m · restarts 33 · CPU 0.3% · mem 69 MiB of 192 MiB (36%)
- **db** running (healthy) · up 7d 10h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 11m · restarts 98 · CPU 4.2% · mem 409 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 12h 12m · restarts 11 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 12h 12m · restarts 11 · CPU 0.0% · mem 145 MiB of 256 MiB (57%)
- **research** running · up 12h 12m · restarts 11 · CPU 0.0% · mem 435 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 3d 16h · restarts 0 · CPU 9.7% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.7 of 95.8 GB used

## Checkout
- main @ 80fa28b (code 47250a8) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-26 02:27 UTC (0m ago) · HEAD last moved 10-26 02:20 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-26 02:27 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 02:25 UTC (2m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-26 02:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 02:27 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader bcff8669eeb7 · Lab bcff8669eeb7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 02:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T02:28:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"47250a8","commit":"80fa28b","head_moved":"2026-10-26T02:20:13+00:00","last_fetch":"2026-10-26T02:27:36+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":164.4,"restarts":11,"service":"analyzer","state":"running","uptime_s":43930},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":640960},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":69.2,"restarts":33,"service":"dashboard","state":"running","uptime_s":43935},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.1,"restarts":0,"service":"db","state":"running","uptime_s":640960},{"commit":null,"cpu_pct":4.18,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":408.9,"restarts":98,"service":"harvester","state":"running","uptime_s":672},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.8,"restarts":11,"service":"lab-api","state":"running","uptime_s":43927},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":144.9,"restarts":11,"service":"lab-sync","state":"running","uptime_s":43977},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":434.6,"restarts":11,"service":"research","state":"running","uptime_s":43961},{"commit":"efc9857b8379","cpu_pct":9.73,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.7,"restarts":0,"service":"trader","state":"running","uptime_s":317176}],"cron":{"lab_ops":{"at":"2026-10-26T02:27:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T02:25:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-26T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T02:27:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bcff8669eeb7","bundle_pending":null,"lab_bundle":"bcff8669eeb7","last_ok":"2026-10-26T02:27:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
