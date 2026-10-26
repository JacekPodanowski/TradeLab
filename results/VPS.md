# VPS · 2026-10-26 07:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20m · restarts 12 · CPU 0.0% · mem 80 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 15h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 20m · restarts 34 · CPU 0.2% · mem 67 MiB of 192 MiB (35%)
- **db** running (healthy) · up 7d 15h · restarts 0 · CPU 0.0% · mem 22 MiB of 128 MiB (17%)
- **harvester** running · up 18m · restarts 106 · CPU 0.0% · mem 16 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 20m · restarts 12 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 21m · restarts 12 · CPU 28.2% · mem 108 MiB of 256 MiB (42%)
- **research** running · up 20m · restarts 12 · CPU 102.5% · mem 1487 MiB of 6144 MiB (24%)
- **trader** running (healthy) · up 3d 21h · restarts 0 · CPU 5.9% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.8 of 95.8 GB used

## Checkout
- main @ 131b01c (code 10631ff) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-26 07:51 UTC (-1m ago) · HEAD last moved 10-26 07:45 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 10631ff · dashboard 10631ff · lab-api 10631ff · lab-sync 10631ff · research 10631ff · trader efc9857 · main's code 10631ff

## Cron
- lab_ops: last 10-26 07:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 07:50 UTC (0m ago), exit 0, 1.9 s
- trader_autodeploy: last 10-26 07:07 UTC (44m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 07:50 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 274 task(s), about 0.2 h · status 10-26 07:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T07:51:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"10631ff","commit":"131b01c","head_moved":"2026-10-26T07:45:48+00:00","last_fetch":"2026-10-26T07:51:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"10631ff","dashboard":"10631ff","lab-api":"10631ff","lab-sync":"10631ff","research":"10631ff","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":80.5,"restarts":12,"service":"analyzer","state":"running","uptime_s":1209},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":660339},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.2,"restarts":34,"service":"dashboard","state":"running","uptime_s":1233},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":21.6,"restarts":0,"service":"db","state":"running","uptime_s":660339},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":16.2,"restarts":106,"service":"harvester","state":"running","uptime_s":1129},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":12,"service":"lab-api","state":"running","uptime_s":1223},{"commit":null,"cpu_pct":28.25,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":108.3,"restarts":12,"service":"lab-sync","state":"running","uptime_s":1267},{"commit":null,"cpu_pct":102.52,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":1486.8,"restarts":12,"service":"research","state":"running","uptime_s":1244},{"commit":"efc9857b8379","cpu_pct":5.91,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":205.0,"restarts":0,"service":"trader","state":"running","uptime_s":336555}],"cron":{"lab_ops":{"at":"2026-10-26T07:50:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T07:50:03+00:00","exit":0,"seconds":1.9},"trader_autodeploy":{"at":"2026-10-26T07:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.8},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":274,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T07:50:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T07:50:59+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
