# VPS · 2026-10-30 03:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 5h · restarts 15 · CPU 0.0% · mem 18 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 11d 11h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1d 5h · restarts 50 · CPU 50.7% · mem 28 MiB of 256 MiB (11%)
- **db** running (healthy) · up 11d 11h · restarts 0 · CPU 0.0% · mem 28 MiB of 128 MiB (22%)
- **harvester** running · up 2h 7m · restarts 12 · CPU 16.6% · mem 494 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 1d 5h · restarts 15 · CPU 3.3% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 5h · restarts 15 · CPU 0.0% · mem 172 MiB of 320 MiB (54%)
- **research** running · up 1d 5h · restarts 15 · CPU 127.1% · mem 1282 MiB of 4096 MiB (31%)
- **trader** running (healthy) · up 3d 14h · restarts 0 · CPU 5.1% · mem 188 MiB of 512 MiB (37%)

## Disk
- data/: 6.46 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.0 of 95.8 GB used

## Checkout
- main @ 52d3705 (code 8e000b2) · behind main 0 (as of the last fetch) · 18 changed tracked file(s)
- last fetch 10-30 03:27 UTC (0m ago) · HEAD last moved 10-30 03:16 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 03:27 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 03:25 UTC (2m ago), exit 0, 1.1 s
- trader_autodeploy: last 10-30 03:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 03:27 UTC (0m ago)) · broker connected · 18 position(s), 0 order(s)
- bundle: Trader e17f4434c9bf · Lab e17f4434c9bf · the same

## Research
- ON (default: default on) · queue 19 task(s), about 0.0 h · status 10-30 03:26 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T03:28:02+00:00","checkout":{"behind":0,"branch":"main","changed":18,"code_commit":"8e000b2","commit":"52d3705","head_moved":"2026-10-30T03:16:15+00:00","last_fetch":"2026-10-30T03:27:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":17.5,"restarts":15,"service":"analyzer","state":"running","uptime_s":104991},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":990158},{"commit":null,"cpu_pct":50.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":27.8,"restarts":50,"service":"dashboard","state":"running","uptime_s":105167},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":27.8,"restarts":0,"service":"db","state":"running","uptime_s":990158},{"commit":null,"cpu_pct":16.56,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":493.5,"restarts":12,"service":"harvester","state":"running","uptime_s":7643},{"commit":null,"cpu_pct":3.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.7,"restarts":15,"service":"lab-api","state":"running","uptime_s":105206},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":171.8,"restarts":15,"service":"lab-sync","state":"running","uptime_s":105220},{"commit":null,"cpu_pct":127.11,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1282.0,"restarts":15,"service":"research","state":"running","uptime_s":105166},{"commit":"efc9857b8379","cpu_pct":5.11,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":188.2,"restarts":0,"service":"trader","state":"running","uptime_s":309624}],"cron":{"lab_ops":{"at":"2026-10-30T03:27:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T03:25:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-10-30T03:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.46,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":19,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T03:26:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e17f4434c9bf","bundle_pending":null,"lab_bundle":"e17f4434c9bf","last_ok":"2026-10-30T03:27:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":18,"role":"primary"}}
```
