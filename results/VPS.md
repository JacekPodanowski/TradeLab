# VPS · 2026-10-25 07:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 18m · restarts 10 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 22m · restarts 32 · CPU 0.3% · mem 65 MiB of 256 MiB (25%)
- **db** running (healthy) · up 6d 15h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 36m · restarts 72 · CPU 3.1% · mem 489 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 5h 22m · restarts 10 · CPU 0.2% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 5h 23m · restarts 10 · CPU 0.0% · mem 128 MiB of 256 MiB (50%)
- **research** running · up 5h 21m · restarts 10 · CPU 109.5% · mem 1835 MiB of 6144 MiB (30%)
- **trader** running (healthy) · up 2d 21h · restarts 0 · CPU 2.2% · mem 221 MiB of 512 MiB (43%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.4 of 95.8 GB used

## Checkout
- main @ 8e47408 (code 2a3e73b) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-25 07:33 UTC (0m ago) · HEAD last moved 10-25 07:28 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 07:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 07:30 UTC (4m ago), exit 0, 1.0 s
- trader_autodeploy: last 10-25 07:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 07:33 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 37 task(s), about 0.0 h · status 10-25 07:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T07:34:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"2a3e73b","commit":"8e47408","head_moved":"2026-10-25T07:28:09+00:00","last_fetch":"2026-10-25T07:33:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":10,"service":"analyzer","state":"running","uptime_s":19088},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":572922},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.2,"restarts":32,"service":"dashboard","state":"running","uptime_s":19376},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.3,"restarts":0,"service":"db","state":"running","uptime_s":572922},{"commit":null,"cpu_pct":3.11,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":488.6,"restarts":72,"service":"harvester","state":"running","uptime_s":2186},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":10,"service":"lab-api","state":"running","uptime_s":19367},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.2,"restarts":10,"service":"lab-sync","state":"running","uptime_s":19383},{"commit":null,"cpu_pct":109.53,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":1835.0,"restarts":10,"service":"research","state":"running","uptime_s":19319},{"commit":"efc9857b8379","cpu_pct":2.22,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":221.2,"restarts":0,"service":"trader","state":"running","uptime_s":249138}],"cron":{"lab_ops":{"at":"2026-10-25T07:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T07:30:02+00:00","exit":0,"seconds":1.0},"trader_autodeploy":{"at":"2026-10-25T07:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.4},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":37,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T07:33:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T07:33:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
