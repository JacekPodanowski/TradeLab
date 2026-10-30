# VPS · 2026-10-30 18:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 19h · restarts 15 · CPU 0.0% · mem 180 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 19h · restarts 50 · CPU 2.6% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 1h · restarts 0 · CPU 0.0% · mem 22 MiB of 128 MiB (17%)
- **harvester** running · up 58m · restarts 21 · CPU 2.5% · mem 410 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1d 19h · restarts 15 · CPU 0.3% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 19h · restarts 15 · CPU 0.0% · mem 229 MiB of 320 MiB (72%)
- **research** running · up 1d 19h · restarts 15 · CPU 111.7% · mem 1076 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 4d 4h · restarts 0 · CPU 8.3% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.9 of 95.8 GB used

## Checkout
- main @ dafd708 (code 8e000b2) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-30 18:06 UTC (0m ago) · HEAD last moved 10-30 17:54 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 18:06 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 18:05 UTC (1m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-30 18:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 18:06 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 18:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T18:07:01+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"8e000b2","commit":"dafd708","head_moved":"2026-10-30T17:54:19+00:00","last_fetch":"2026-10-30T18:06:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.9,"restarts":15,"service":"analyzer","state":"running","uptime_s":157730},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1042898},{"commit":null,"cpu_pct":2.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.4,"restarts":50,"service":"dashboard","state":"running","uptime_s":157907},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":22.3,"restarts":0,"service":"db","state":"running","uptime_s":1042898},{"commit":null,"cpu_pct":2.47,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":410.1,"restarts":21,"service":"harvester","state":"running","uptime_s":3495},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.0,"restarts":15,"service":"lab-api","state":"running","uptime_s":157945},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":228.8,"restarts":15,"service":"lab-sync","state":"running","uptime_s":157960},{"commit":null,"cpu_pct":111.68,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1076.2,"restarts":15,"service":"research","state":"running","uptime_s":157906},{"commit":"efc9857b8379","cpu_pct":8.35,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.4,"restarts":0,"service":"trader","state":"running","uptime_s":362364}],"cron":{"lab_ops":{"at":"2026-10-30T18:06:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T18:05:03+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-30T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T18:06:22+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T18:06:52+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
