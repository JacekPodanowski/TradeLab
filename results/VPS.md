# VPS · 2026-10-31 06:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 7h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 7h · restarts 50 · CPU 0.5% · mem 17 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 13h · restarts 0 · CPU 6.6% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 6m · restarts 29 · CPU 8.2% · mem 402 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 2d 7h · restarts 15 · CPU 0.5% · mem 20 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 7h · restarts 15 · CPU 0.0% · mem 213 MiB of 384 MiB (55%)
- **research** running · up 2d 7h · restarts 15 · CPU 0.0% · mem 884 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 4d 16h · restarts 0 · CPU 39.2% · mem 218 MiB of 512 MiB (43%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.4 of 95.8 GB used

## Checkout
- main @ 8b2b290 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 06:01 UTC (0m ago) · HEAD last moved 10-31 05:56 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 06:01 UTC (0m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 06:00 UTC (1m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-31 05:07 UTC (55m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 06:01 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 06:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T06:02:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"8b2b290","head_moved":"2026-10-31T05:56:31+00:00","last_fetch":"2026-10-31T06:01:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":200630},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1085798},{"commit":null,"cpu_pct":0.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":200807},{"commit":null,"cpu_pct":6.58,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.1,"restarts":0,"service":"db","state":"running","uptime_s":1085798},{"commit":null,"cpu_pct":8.16,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":401.7,"restarts":29,"service":"harvester","state":"running","uptime_s":373},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.8,"restarts":15,"service":"lab-api","state":"running","uptime_s":200845},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":212.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":200860},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":883.9,"restarts":15,"service":"research","state":"running","uptime_s":200806},{"commit":"efc9857b8379","cpu_pct":39.21,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":217.8,"restarts":0,"service":"trader","state":"running","uptime_s":405264}],"cron":{"lab_ops":{"at":"2026-10-31T06:01:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T06:00:02+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-31T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T06:01:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-31T06:01:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
