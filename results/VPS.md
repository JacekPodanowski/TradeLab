# VPS · 2026-10-24 05:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 41m · restarts 7 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 5d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 44m · restarts 29 · CPU 0.4% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 5d 12h · restarts 0 · CPU 0.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 17m · restarts 33 · CPU 1.7% · mem 438 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 2h 43m · restarts 7 · CPU 35.1% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 44m · restarts 7 · CPU 0.0% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 2h 43m · restarts 7 · CPU 101.7% · mem 937 MiB of 6144 MiB (15%)
- **trader** running (healthy) · up 1d 18h · restarts 0 · CPU 0.5% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.31 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 25.4 of 95.8 GB used

## Checkout
- main @ b3d5992 (code d9829a8) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-24 05:01 UTC (0m ago) · HEAD last moved 10-24 04:55 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer d9829a8 · dashboard d9829a8 · lab-api d9829a8 · lab-sync d9829a8 · research d9829a8 · trader efc9857 · main's code d9829a8

## Cron
- lab_ops: last 10-24 05:01 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-24 05:00 UTC (2m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-24 04:07 UTC (55m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-24 05:01 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 69dc7f9c6cef · Lab 69dc7f9c6cef · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-24 05:01 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-24T05:02:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"d9829a8","commit":"b3d5992","head_moved":"2026-10-24T04:55:04+00:00","last_fetch":"2026-10-24T05:01:23+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d9829a8","dashboard":"d9829a8","lab-api":"d9829a8","lab-sync":"d9829a8","research":"d9829a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.2,"restarts":7,"service":"analyzer","state":"running","uptime_s":9667},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":477399},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.4,"restarts":29,"service":"dashboard","state":"running","uptime_s":9843},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.7,"restarts":0,"service":"db","state":"running","uptime_s":477399},{"commit":null,"cpu_pct":1.69,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":437.9,"restarts":33,"service":"harvester","state":"running","uptime_s":1057},{"commit":null,"cpu_pct":35.08,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.7,"restarts":7,"service":"lab-api","state":"running","uptime_s":9835},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.5,"restarts":7,"service":"lab-sync","state":"running","uptime_s":9876},{"commit":null,"cpu_pct":101.71,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":937.2,"restarts":7,"service":"research","state":"running","uptime_s":9827},{"commit":"efc9857b8379","cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.2,"restarts":0,"service":"trader","state":"running","uptime_s":153615}],"cron":{"lab_ops":{"at":"2026-10-24T05:01:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-24T05:00:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-24T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.31,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":25.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-24T05:01:13+00:00"},"trader":{"broker_connected":true,"bundle_applied":"69dc7f9c6cef","bundle_pending":null,"lab_bundle":"69dc7f9c6cef","last_ok":"2026-10-24T05:01:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
