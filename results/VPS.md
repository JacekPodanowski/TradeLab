# VPS · 2026-12-04 15:43 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 17h · restarts 0 · CPU 0.0% · mem 258 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 46d 23h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 32d 23h · restarts 53 · CPU 1.2% · mem 17 MiB of 320 MiB (5%)
- **db** running (healthy) · up 46d 23h · restarts 0 · CPU 15.2% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 23d 21h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 4d 17h · restarts 0 · CPU 0.7% · mem 52 MiB of 192 MiB (27%)
- **lab-sync** running · up 4d 17h · restarts 0 · CPU 0.0% · mem 286 MiB of 576 MiB (50%)
- **research** running · up 4d 17h · restarts 0 · CPU 112.6% · mem 1187 MiB of 4096 MiB (29%)
- **trader** running (healthy) · up 4d 17h · restarts 0 · CPU 4.2% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.6 of 95.8 GB used

## Checkout
- main @ f2e0a20 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 12-04 15:42 UTC (0m ago) · HEAD last moved 12-04 15:35 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-04 15:42 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-04 15:40 UTC (2m ago), exit 0, 3.5 s
- trader_autodeploy: last 12-04 15:07 UTC (36m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-04 15:42 UTC (0m ago)) · broker connected · 11 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-04 15:41 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-04T15:43:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"f2e0a20","head_moved":"2026-12-04T15:35:34+00:00","last_fetch":"2026-12-04T15:42:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":257.7,"restarts":0,"service":"analyzer","state":"running","uptime_s":408460},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":4058260},{"commit":null,"cpu_pct":1.24,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":16.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":2847735},{"commit":null,"cpu_pct":15.15,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.2,"restarts":0,"service":"db","state":"running","uptime_s":4058260},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":2064319},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":52.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":408460},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":286.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":408460},{"commit":null,"cpu_pct":112.61,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1186.8,"restarts":0,"service":"research","state":"running","uptime_s":408460},{"commit":"efc9857b8379","cpu_pct":4.24,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.0,"restarts":0,"service":"trader","state":"running","uptime_s":408460}],"cron":{"lab_ops":{"at":"2026-12-04T15:42:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-04T15:40:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-12-04T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-04T15:41:54+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-04T15:42:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":11,"role":"primary"}}
```
