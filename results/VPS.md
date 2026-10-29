# VPS · 2026-10-29 20:52 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 22h 33m · restarts 15 · CPU 0.0% · mem 99 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 11d 4h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 22h 36m · restarts 50 · CPU 0.2% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 11d 4h · restarts 0 · CPU 0.0% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 9m · restarts 9 · CPU 4.9% · mem 412 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 22h 37m · restarts 15 · CPU 0.5% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 22h 37m · restarts 15 · CPU 0.0% · mem 170 MiB of 320 MiB (53%)
- **research** running · up 22h 36m · restarts 15 · CPU 14.7% · mem 642 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 3d 7h · restarts 0 · CPU 3.5% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.45 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 39.1 of 95.8 GB used

## Checkout
- main @ 13a23ce (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-29 20:51 UTC (0m ago) · HEAD last moved 10-29 20:41 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-29 20:51 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-29 20:50 UTC (1m ago), exit 0, 2.3 s
- trader_autodeploy: last 10-29 20:07 UTC (45m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-29 20:51 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader c561ddb608bc · Lab c561ddb608bc · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-29 20:52 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-29T20:52:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"13a23ce","head_moved":"2026-10-29T20:41:55+00:00","last_fetch":"2026-10-29T20:51:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":99.0,"restarts":15,"service":"analyzer","state":"running","uptime_s":81230},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":966398},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.1,"restarts":50,"service":"dashboard","state":"running","uptime_s":81406},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.1,"restarts":0,"service":"db","state":"running","uptime_s":966398},{"commit":null,"cpu_pct":4.94,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":411.9,"restarts":9,"service":"harvester","state":"running","uptime_s":571},{"commit":null,"cpu_pct":0.49,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.8,"restarts":15,"service":"lab-api","state":"running","uptime_s":81445},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":169.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":81459},{"commit":null,"cpu_pct":14.72,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":642.3,"restarts":15,"service":"research","state":"running","uptime_s":81405},{"commit":"efc9857b8379","cpu_pct":3.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.5,"restarts":0,"service":"trader","state":"running","uptime_s":285864}],"cron":{"lab_ops":{"at":"2026-10-29T20:51:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-29T20:50:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-10-29T20:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.45,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":39.1},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-29T20:52:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"c561ddb608bc","bundle_pending":null,"lab_bundle":"c561ddb608bc","last_ok":"2026-10-29T20:51:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
