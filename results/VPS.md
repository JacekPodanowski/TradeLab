# VPS · 2026-10-31 04:12 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 5h · restarts 15 · CPU 0.0% · mem 205 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 5h · restarts 50 · CPU 0.2% · mem 22 MiB of 256 MiB (9%)
- **db** running (healthy) · up 12d 11h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (29%)
- **harvester** running · up 1h 16m · restarts 27 · CPU 4.0% · mem 446 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 2d 5h · restarts 15 · CPU 0.3% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 2d 5h · restarts 15 · CPU 106.2% · mem 218 MiB of 384 MiB (57%)
- **research** running · up 2d 5h · restarts 15 · CPU 0.0% · mem 874 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 4d 14h · restarts 0 · CPU 0.7% · mem 206 MiB of 512 MiB (40%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.4 of 95.8 GB used

## Checkout
- main @ f6a7e1b (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-31 04:11 UTC (0m ago) · HEAD last moved 10-31 04:06 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 04:11 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 04:10 UTC (1m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-31 04:07 UTC (5m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 04:12 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 04:11 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T04:12:01+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"f6a7e1b","head_moved":"2026-10-31T04:06:53+00:00","last_fetch":"2026-10-31T04:11:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":205.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":194030},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1079197},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":22.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":194206},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.5,"restarts":0,"service":"db","state":"running","uptime_s":1079197},{"commit":null,"cpu_pct":4.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":445.7,"restarts":27,"service":"harvester","state":"running","uptime_s":4593},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":194245},{"commit":null,"cpu_pct":106.15,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":218.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":194259},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":873.9,"restarts":15,"service":"research","state":"running","uptime_s":194205},{"commit":"efc9857b8379","cpu_pct":0.67,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":206.0,"restarts":0,"service":"trader","state":"running","uptime_s":398663}],"cron":{"lab_ops":{"at":"2026-10-31T04:11:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T04:10:03+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-31T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T04:11:59+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-31T04:12:02+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
