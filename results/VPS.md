# VPS · 2026-10-28 22:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6m · restarts 15 · CPU 0.0% · mem 50 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 10d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 50 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 10d 5h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 44m · restarts 8 · CPU 6.5% · mem 378 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 10m · restarts 15 · CPU 1.0% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 10m · restarts 15 · CPU 0.0% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 9m · restarts 15 · CPU 0.7% · mem 289 MiB of 4096 MiB (7%)
- **trader** running (healthy) · up 2d 8h · restarts 0 · CPU 89.3% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.9 of 95.8 GB used

## Checkout
- main @ 7378b32 (code 8e000b2) · behind main 0 (as of the last fetch) · 43 changed tracked file(s)
- last fetch 10-28 22:24 UTC (0m ago) · HEAD last moved 10-28 22:14 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-28 22:24 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-28 22:25 UTC (0m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-28 22:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 22:24 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader a4cb65daad8a · Lab a4cb65daad8a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 22:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T22:25:03+00:00","checkout":{"behind":0,"branch":"main","changed":43,"code_commit":"8e000b2","commit":"7378b32","head_moved":"2026-10-28T22:14:29+00:00","last_fetch":"2026-10-28T22:24:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":50.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":412},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":885580},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":589},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.9,"restarts":0,"service":"db","state":"running","uptime_s":885580},{"commit":null,"cpu_pct":6.49,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":378.5,"restarts":8,"service":"harvester","state":"running","uptime_s":2687},{"commit":null,"cpu_pct":0.99,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.0,"restarts":15,"service":"lab-api","state":"running","uptime_s":627},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":642},{"commit":null,"cpu_pct":0.68,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":288.6,"restarts":15,"service":"research","state":"running","uptime_s":588},{"commit":"efc9857b8379","cpu_pct":89.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.5,"restarts":0,"service":"trader","state":"running","uptime_s":205046}],"cron":{"lab_ops":{"at":"2026-10-28T22:24:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-28T22:25:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-28T22:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T22:24:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"a4cb65daad8a","bundle_pending":null,"lab_bundle":"a4cb65daad8a","last_ok":"2026-10-28T22:24:54+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
