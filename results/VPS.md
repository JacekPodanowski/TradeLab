# VPS · 2026-10-26 03:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12h 56m · restarts 11 · CPU 0.0% · mem 164 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 7d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 12h 56m · restarts 33 · CPU 0.5% · mem 69 MiB of 192 MiB (36%)
- **db** running (healthy) · up 7d 10h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 14m · restarts 99 · CPU 2.8% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 12h 56m · restarts 11 · CPU 0.5% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 12h 56m · restarts 11 · CPU 0.0% · mem 143 MiB of 256 MiB (56%)
- **research** running · up 12h 56m · restarts 11 · CPU 0.0% · mem 556 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 3d 16h · restarts 0 · CPU 4.8% · mem 207 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.7 of 95.8 GB used

## Checkout
- main @ e77dd8e (code 47250a8) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-26 03:11 UTC (0m ago) · HEAD last moved 10-26 03:07 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-26 03:11 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 10-26 03:10 UTC (2m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-26 03:07 UTC (4m ago), exit 0, 3.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 03:11 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader bcff8669eeb7 · Lab bcff8669eeb7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 03:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T03:12:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"47250a8","commit":"e77dd8e","head_moved":"2026-10-26T03:07:58+00:00","last_fetch":"2026-10-26T03:11:10+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":164.4,"restarts":11,"service":"analyzer","state":"running","uptime_s":46570},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":643600},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":69.2,"restarts":33,"service":"dashboard","state":"running","uptime_s":46575},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.1,"restarts":0,"service":"db","state":"running","uptime_s":643600},{"commit":null,"cpu_pct":2.79,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":379.7,"restarts":99,"service":"harvester","state":"running","uptime_s":848},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.8,"restarts":11,"service":"lab-api","state":"running","uptime_s":46568},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":143.0,"restarts":11,"service":"lab-sync","state":"running","uptime_s":46618},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":556.3,"restarts":11,"service":"research","state":"running","uptime_s":46602},{"commit":"efc9857b8379","cpu_pct":4.75,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.9,"restarts":0,"service":"trader","state":"running","uptime_s":319816}],"cron":{"lab_ops":{"at":"2026-10-26T03:11:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-10-26T03:10:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-26T03:07:05+00:00","exit":0,"seconds":3.8}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T03:11:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"bcff8669eeb7","bundle_pending":null,"lab_bundle":"bcff8669eeb7","last_ok":"2026-10-26T03:11:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
