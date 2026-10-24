# VPS · 2026-10-24 02:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 7 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21m · restarts 29 · CPU 0.4% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 10h · restarts 0 · CPU 4.1% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 24m · restarts 28 · CPU 2.3% · mem 419 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 20m · restarts 7 · CPU 0.3% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 7 · CPU 0.1% · mem 91 MiB of 256 MiB (35%)
- **research** running · up 20m · restarts 7 · CPU 102.7% · mem 686 MiB of 6144 MiB (11%)
- **trader** running (healthy) · up 1d 16h · restarts 0 · CPU 1.7% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.4 of 95.8 GB used

## Checkout
- main @ 1092e6d (code d9829a8) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-24 02:38 UTC (0m ago) · HEAD last moved 10-24 02:33 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 02:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 02:35 UTC (4m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-24 02:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 02:38 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 02:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T02:39:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"d9829a8","commit":"1092e6d","head_moved":"2026-10-24T02:33:19+00:00","last_fetch":"2026-10-24T02:38:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":7,"service":"analyzer","state":"running","uptime_s":1088},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":468820},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.6,"restarts":29,"service":"dashboard","state":"running","uptime_s":1264},{"commit":null,"cpu_pct":4.11,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.6,"restarts":0,"service":"db","state":"running","uptime_s":468820},{"commit":null,"cpu_pct":2.28,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":419.0,"restarts":28,"service":"harvester","state":"running","uptime_s":1488},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":7,"service":"lab-api","state":"running","uptime_s":1256},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":90.7,"restarts":7,"service":"lab-sync","state":"running","uptime_s":1297},{"commit":null,"cpu_pct":102.65,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":686.0,"restarts":7,"service":"research","state":"running","uptime_s":1248},{"commit":"efc9857b8379","cpu_pct":1.72,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":145036}],"cron":{"lab_ops":{"at":"2026-10-24T02:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T02:35:02+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-24T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T02:38:14+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T02:38:29+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
