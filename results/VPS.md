# VPS · 2026-10-27 23:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 9 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 6h · restarts 0 · CPU 13.5% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 44 · CPU 0.6% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 6h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (39%)
- **harvester** running · up 4m · restarts 2 · CPU 16.5% · mem 413 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 9m · restarts 9 · CPU 0.8% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 9m · restarts 9 · CPU 0.1% · mem 122 MiB of 256 MiB (48%)
- **research** running · up 9m · restarts 9 · CPU 251.1% · mem 1758 MiB of 4096 MiB (43%)
- **trader** running (healthy) · up 1d 9h · restarts 0 · CPU 59.3% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.0 of 95.8 GB used

## Checkout
- main @ 2879178 (code 5b1d600) · behind main 0 (as of the last fetch) · 25 changed tracked file(s)
- last fetch 10-27 23:23 UTC (0m ago) · HEAD last moved 10-27 23:13 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-27 23:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 23:20 UTC (2m ago), exit 0, 2.9 s
- trader_autodeploy: last 10-27 23:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 23:22 UTC (0m ago)) · broker connected · 16 position(s), 0 order(s)
- bundle: Trader 25ceb6e4b982 · Lab 25ceb6e4b982 · the same

## Research
- ON (default: default on) · queue 86 task(s), about 0.1 h · status 10-27 23:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T23:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":25,"code_commit":"5b1d600","commit":"2879178","head_moved":"2026-10-27T23:13:16+00:00","last_fetch":"2026-10-27T23:23:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.1,"restarts":9,"service":"analyzer","state":"running","uptime_s":523},{"commit":null,"cpu_pct":13.46,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":802659},{"commit":null,"cpu_pct":0.6,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.8,"restarts":44,"service":"dashboard","state":"running","uptime_s":583},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.4,"restarts":0,"service":"db","state":"running","uptime_s":802659},{"commit":null,"cpu_pct":16.47,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":412.6,"restarts":2,"service":"harvester","state":"running","uptime_s":277},{"commit":null,"cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.1,"restarts":9,"service":"lab-api","state":"running","uptime_s":580},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.3,"restarts":9,"service":"lab-sync","state":"running","uptime_s":599},{"commit":null,"cpu_pct":251.06,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1758.2,"restarts":9,"service":"research","state":"running","uptime_s":591},{"commit":"efc9857b8379","cpu_pct":59.34,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.1,"restarts":0,"service":"trader","state":"running","uptime_s":122125}],"cron":{"lab_ops":{"at":"2026-10-27T23:22:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T23:20:05+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-10-27T23:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":86,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T23:23:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"25ceb6e4b982","bundle_pending":null,"lab_bundle":"25ceb6e4b982","last_ok":"2026-10-27T23:22:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":16,"role":"primary"}}
```
