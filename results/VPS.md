# VPS · 2026-10-25 01:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 24m · restarts 9 · CPU 0.0% · mem 165 MiB of 3008 MiB (5%)
- **autoheal** running (healthy) · up 6d 9h · restarts 0 · CPU 5.5% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 11h 26m · restarts 31 · CPU 0.3% · mem 71 MiB of 256 MiB (28%)
- **db** running (healthy) · up 6d 9h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 1h 21m · restarts 63 · CPU 3.4% · mem 411 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 11h 26m · restarts 9 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 11h 27m · restarts 9 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 11h 26m · restarts 9 · CPU 106.3% · mem 661 MiB of 6144 MiB (11%)
- **trader** running (healthy) · up 2d 15h · restarts 0 · CPU 35.1% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.3 of 95.8 GB used

## Checkout
- main @ 0899eb8 (code c94e2b4) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-25 01:44 UTC (0m ago) · HEAD last moved 10-25 01:39 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer c94e2b4 · dashboard c94e2b4 · lab-api c94e2b4 · lab-sync c94e2b4 · research c94e2b4 · trader efc9857 · main's code c94e2b4

## Cron
- lab_ops: last 10-25 01:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 01:45 UTC (0m ago), exit 0, 2.2 s
- trader_autodeploy: last 10-25 01:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 01:44 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader cb4ff8f6c03f · Lab cb4ff8f6c03f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 01:44 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T01:45:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"c94e2b4","commit":"0899eb8","head_moved":"2026-10-25T01:39:10+00:00","last_fetch":"2026-10-25T01:44:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"c94e2b4","dashboard":"c94e2b4","lab-api":"c94e2b4","lab-sync":"c94e2b4","research":"c94e2b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":164.6,"restarts":9,"service":"analyzer","state":"running","uptime_s":41055},{"commit":null,"cpu_pct":5.55,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":551980},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.3,"restarts":31,"service":"dashboard","state":"running","uptime_s":41192},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.1,"restarts":0,"service":"db","state":"running","uptime_s":551980},{"commit":null,"cpu_pct":3.43,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":410.6,"restarts":63,"service":"harvester","state":"running","uptime_s":4864},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":9,"service":"lab-api","state":"running","uptime_s":41184},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.2,"restarts":9,"service":"lab-sync","state":"running","uptime_s":41225},{"commit":null,"cpu_pct":106.28,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":661.1,"restarts":9,"service":"research","state":"running","uptime_s":41186},{"commit":"efc9857b8379","cpu_pct":35.06,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.3,"restarts":0,"service":"trader","state":"running","uptime_s":228196}],"cron":{"lab_ops":{"at":"2026-10-25T01:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T01:45:03+00:00","exit":0,"seconds":2.2},"trader_autodeploy":{"at":"2026-10-25T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T01:44:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"cb4ff8f6c03f","bundle_pending":null,"lab_bundle":"cb4ff8f6c03f","last_ok":"2026-10-25T01:44:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
