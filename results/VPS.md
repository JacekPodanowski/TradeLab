# VPS · 2026-10-31 21:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 23h · restarts 15 · CPU 0.0% · mem 206 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 13d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 23h · restarts 50 · CPU 0.2% · mem 96 MiB of 256 MiB (37%)
- **db** running (healthy) · up 13d 5h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 29m · restarts 10 · CPU 8.8% · mem 414 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 2d 23h · restarts 15 · CPU 0.3% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 23h · restarts 15 · CPU 0.0% · mem 304 MiB of 384 MiB (79%)
- **research** running · up 2d 23h · restarts 15 · CPU 0.0% · mem 960 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 5d 8h · restarts 0 · CPU 1.4% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 39dd139 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-31 21:56 UTC (0m ago) · HEAD last moved 10-31 21:42 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 21:55 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 10-31 21:55 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-31 21:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 21:55 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 21:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T21:56:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"39dd139","head_moved":"2026-10-31T21:42:06+00:00","last_fetch":"2026-10-31T21:56:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":206.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":257871},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1143039},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":95.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":258047},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.6,"restarts":0,"service":"db","state":"running","uptime_s":1143039},{"commit":null,"cpu_pct":8.78,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":413.6,"restarts":10,"service":"harvester","state":"running","uptime_s":1754},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.2,"restarts":15,"service":"lab-api","state":"running","uptime_s":258086},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":304.3,"restarts":15,"service":"lab-sync","state":"running","uptime_s":258100},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":959.8,"restarts":15,"service":"research","state":"running","uptime_s":258046},{"commit":"efc9857b8379","cpu_pct":1.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.0,"restarts":0,"service":"trader","state":"running","uptime_s":462505}],"cron":{"lab_ops":{"at":"2026-10-31T21:55:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-10-31T21:55:04+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-31T21:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T21:55:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T21:55:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
