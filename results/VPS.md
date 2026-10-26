# VPS · 2026-10-26 10:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 32m · restarts 12 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 7d 17h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2h 32m · restarts 34 · CPU 1.1% · mem 65 MiB of 192 MiB (34%)
- **db** running (healthy) · up 7d 17h · restarts 0 · CPU 1.4% · mem 25 MiB of 128 MiB (20%)
- **harvester** running · up 28m · restarts 109 · CPU 3.1% · mem 391 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2h 32m · restarts 12 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 33m · restarts 12 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 2h 32m · restarts 12 · CPU 0.0% · mem 696 MiB of 6144 MiB (11%)
- **trader** running (healthy) · up 3d 23h · restarts 0 · CPU 5.8% · mem 219 MiB of 512 MiB (43%)

## Disk
- data/: 6.35 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.9 of 95.8 GB used

## Checkout
- main @ 036f1de (code 10631ff) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-26 10:02 UTC (0m ago) · HEAD last moved 10-26 09:52 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 10631ff · dashboard 10631ff · lab-api 10631ff · lab-sync 10631ff · research 10631ff · trader efc9857 · main's code 10631ff

## Cron
- lab_ops: last 10-26 10:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-26 10:00 UTC (3m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-26 09:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 10:02 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 75e7c4d0d30d · Lab 75e7c4d0d30d · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-26 10:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-26T10:03:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"10631ff","commit":"036f1de","head_moved":"2026-10-26T09:52:08+00:00","last_fetch":"2026-10-26T10:02:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"10631ff","dashboard":"10631ff","lab-api":"10631ff","lab-sync":"10631ff","research":"10631ff","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":12,"service":"analyzer","state":"running","uptime_s":9130},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":668260},{"commit":null,"cpu_pct":1.06,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":34,"service":"dashboard","state":"running","uptime_s":9154},{"commit":null,"cpu_pct":1.39,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":668260},{"commit":null,"cpu_pct":3.07,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":391.4,"restarts":109,"service":"harvester","state":"running","uptime_s":1721},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":61.5,"restarts":12,"service":"lab-api","state":"running","uptime_s":9144},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.4,"restarts":12,"service":"lab-sync","state":"running","uptime_s":9188},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":696.5,"restarts":12,"service":"research","state":"running","uptime_s":9165},{"commit":"efc9857b8379","cpu_pct":5.78,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":218.9,"restarts":0,"service":"trader","state":"running","uptime_s":344476}],"cron":{"lab_ops":{"at":"2026-10-26T10:02:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-26T10:00:03+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-26T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.35,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T10:02:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"75e7c4d0d30d","bundle_pending":null,"lab_bundle":"75e7c4d0d30d","last_ok":"2026-10-26T10:02:38+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
