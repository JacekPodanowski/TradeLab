# VPS · 2026-10-27 11:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16m · restarts 6 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 18h · restarts 0 · CPU 5.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 19m · restarts 41 · CPU 0.5% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 18h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (38%)
- **harvester** running · up 4m · restarts 146 · CPU 3.8% · mem 379 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 19m · restarts 6 · CPU 1.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 20m · restarts 6 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 16m · restarts 6 · CPU 105.4% · mem 492 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 21h 50m · restarts 0 · CPU 3.6% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ 58c9d0a (code 632b4f1) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 10-27 11:17 UTC (0m ago) · HEAD last moved 10-27 11:13 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 632b4f1 · dashboard 632b4f1 · lab-api 632b4f1 · lab-sync 632b4f1 · research 632b4f1 · trader efc9857 · main's code 632b4f1

## Cron
- lab_ops: last 10-27 11:17 UTC (1m ago), exit 0, 1.3 s
- lab_watchdog: last 10-27 11:15 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-27 11:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 11:17 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 11:01 UTC (16m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T11:18:09+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"632b4f1","commit":"58c9d0a","head_moved":"2026-10-27T11:13:17+00:00","last_fetch":"2026-10-27T11:17:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"632b4f1","dashboard":"632b4f1","lab-api":"632b4f1","lab-sync":"632b4f1","research":"632b4f1","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":6,"service":"analyzer","state":"running","uptime_s":1019},{"commit":null,"cpu_pct":4.97,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":759166},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.5,"restarts":41,"service":"dashboard","state":"running","uptime_s":1167},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.4,"restarts":0,"service":"db","state":"running","uptime_s":759166},{"commit":null,"cpu_pct":3.81,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":379.3,"restarts":146,"service":"harvester","state":"running","uptime_s":273},{"commit":null,"cpu_pct":1.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":6,"service":"lab-api","state":"running","uptime_s":1163},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.2,"restarts":6,"service":"lab-sync","state":"running","uptime_s":1213},{"commit":null,"cpu_pct":105.44,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":492.5,"restarts":6,"service":"research","state":"running","uptime_s":998},{"commit":"efc9857b8379","cpu_pct":3.61,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.9,"restarts":0,"service":"trader","state":"running","uptime_s":78631}],"cron":{"lab_ops":{"at":"2026-10-27T11:17:03+00:00","exit":0,"seconds":1.3},"lab_watchdog":{"at":"2026-10-27T11:15:05+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-27T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T11:01:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T11:17:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
