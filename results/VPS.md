# VPS · 2026-10-30 10:58 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 12h · restarts 15 · CPU 0.0% · mem 179 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 18h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 12h · restarts 50 · CPU 1.9% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 18h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (30%)
- **harvester** running · up 35m · restarts 16 · CPU 15.4% · mem 415 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 1d 12h · restarts 15 · CPU 0.2% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 12h · restarts 15 · CPU 0.0% · mem 239 MiB of 320 MiB (75%)
- **research** running · up 1d 12h · restarts 15 · CPU 0.0% · mem 819 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 3d 21h · restarts 0 · CPU 13.2% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ ed60949 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-30 10:57 UTC (0m ago) · HEAD last moved 10-30 10:51 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 10:57 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 10:55 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-30 10:07 UTC (51m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 10:57 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 10:56 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T10:58:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"ed60949","head_moved":"2026-10-30T10:51:46+00:00","last_fetch":"2026-10-30T10:57:12+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.1,"restarts":15,"service":"analyzer","state":"running","uptime_s":131990},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1017158},{"commit":null,"cpu_pct":1.94,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.3,"restarts":50,"service":"dashboard","state":"running","uptime_s":132167},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.6,"restarts":0,"service":"db","state":"running","uptime_s":1017158},{"commit":null,"cpu_pct":15.39,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":415.4,"restarts":16,"service":"harvester","state":"running","uptime_s":2124},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.2,"restarts":15,"service":"lab-api","state":"running","uptime_s":132205},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":239.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":132220},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":818.6,"restarts":15,"service":"research","state":"running","uptime_s":132166},{"commit":"efc9857b8379","cpu_pct":13.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.8,"restarts":0,"service":"trader","state":"running","uptime_s":336624}],"cron":{"lab_ops":{"at":"2026-10-30T10:57:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T10:55:03+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-30T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T10:56:21+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T10:57:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
