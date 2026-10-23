# VPS · 2026-10-23 14:39 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 18m · restarts 5 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 4d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 21m · restarts 27 · CPU 1.5% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 4d 22h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (27%)
- **harvester** running · up 2h 19m · restarts 21 · CPU 3.5% · mem 384 MiB of 1024 MiB (37%)
- **lab-api** running (healthy) · up 21m · restarts 5 · CPU 19.4% · mem 71 MiB of 256 MiB (28%)
- **lab-sync** running · up 21m · restarts 5 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 21m · restarts 5 · CPU 104.2% · mem 172 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 1d 4h · restarts 0 · CPU 3.7% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ cdd97fa (code cd6072c) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-23 14:38 UTC (0m ago) · HEAD last moved 10-23 14:33 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer cd6072c · dashboard cd6072c · lab-api cd6072c · lab-sync cd6072c · research cd6072c · trader efc9857 · main's code cd6072c

## Cron
- lab_ops: last 10-23 14:38 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 14:35 UTC (4m ago), exit 0, 0.9 s
- trader_autodeploy: last 10-23 14:07 UTC (32m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 14:38 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 14:37 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T14:39:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"cd6072c","commit":"cdd97fa","head_moved":"2026-10-23T14:33:25+00:00","last_fetch":"2026-10-23T14:38:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"cd6072c","dashboard":"cd6072c","lab-api":"cd6072c","lab-sync":"cd6072c","research":"cd6072c","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":5,"service":"analyzer","state":"running","uptime_s":1083},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":425619},{"commit":null,"cpu_pct":1.47,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.0,"restarts":27,"service":"dashboard","state":"running","uptime_s":1289},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.1,"restarts":0,"service":"db","state":"running","uptime_s":425619},{"commit":null,"cpu_pct":3.5,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":383.6,"restarts":21,"service":"harvester","state":"running","uptime_s":8347},{"commit":null,"cpu_pct":19.38,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":71.2,"restarts":5,"service":"lab-api","state":"running","uptime_s":1287},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.3,"restarts":5,"service":"lab-sync","state":"running","uptime_s":1294},{"commit":null,"cpu_pct":104.15,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":172.3,"restarts":5,"service":"research","state":"running","uptime_s":1283},{"commit":"efc9857b8379","cpu_pct":3.66,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.2,"restarts":0,"service":"trader","state":"running","uptime_s":101835}],"cron":{"lab_ops":{"at":"2026-10-23T14:38:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T14:35:02+00:00","exit":0,"seconds":0.9},"trader_autodeploy":{"at":"2026-10-23T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T14:37:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T14:38:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
