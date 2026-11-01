# VPS · 2026-11-01 23:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 56m · restarts 2 · CPU 0.0% · mem 173 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 7h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 6h 57m · restarts 53 · CPU 9.8% · mem 74 MiB of 256 MiB (29%)
- **db** running (healthy) · up 14d 7h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 6h 44m · restarts 20 · CPU 6.2% · mem 432 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 6h 57m · restarts 2 · CPU 0.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 6h 57m · restarts 2 · CPU 0.0% · mem 126 MiB of 256 MiB (49%)
- **research** running · up 6h 56m · restarts 2 · CPU 0.0% · mem 480 MiB of 4096 MiB (12%)
- **trader** running (healthy) · up 7h 17m · restarts 0 · CPU 2.6% · mem 179 MiB of 512 MiB (35%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.6 of 95.8 GB used

## Checkout
- main @ 1f700fc (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 23:37 UTC (0m ago) · HEAD last moved 11-01 23:32 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-01 23:37 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 23:35 UTC (2m ago), exit 0, 2.4 s
- trader_autodeploy: last 11-01 23:07 UTC (30m ago), exit 0, 5.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 23:37 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 23:38 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T23:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"1f700fc","head_moved":"2026-11-01T23:32:06+00:00","last_fetch":"2026-11-01T23:37:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":172.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":25017},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.6,"restarts":0,"service":"autoheal","state":"running","uptime_s":1235560},{"commit":null,"cpu_pct":9.83,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":74.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":25036},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.5,"restarts":0,"service":"db","state":"running","uptime_s":1235560},{"commit":null,"cpu_pct":6.23,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":431.9,"restarts":20,"service":"harvester","state":"running","uptime_s":24277},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":25069},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":125.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":25033},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":479.8,"restarts":2,"service":"research","state":"running","uptime_s":25005},{"commit":"efc9857b8379","cpu_pct":2.59,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":179.1,"restarts":0,"service":"trader","state":"running","uptime_s":26226}],"cron":{"lab_ops":{"at":"2026-11-01T23:37:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T23:35:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-11-01T23:07:07+00:00","exit":0,"seconds":5.8}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T23:38:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T23:37:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
