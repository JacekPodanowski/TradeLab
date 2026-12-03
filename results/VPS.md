# VPS · 2026-12-03 10:45 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 12h · restarts 0 · CPU 0.0% · mem 246 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 45d 18h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 31d 18h · restarts 53 · CPU 0.7% · mem 20 MiB of 320 MiB (6%)
- **db** running (healthy) · up 45d 18h · restarts 0 · CPU 6.2% · mem 47 MiB of 128 MiB (36%)
- **harvester** running · up 22d 16h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 3d 12h · restarts 0 · CPU 0.4% · mem 52 MiB of 192 MiB (27%)
- **lab-sync** running · up 3d 12h · restarts 0 · CPU 0.0% · mem 244 MiB of 576 MiB (42%)
- **research** running · up 3d 12h · restarts 0 · CPU 113.4% · mem 1241 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 3d 12h · restarts 0 · CPU 30.2% · mem 191 MiB of 512 MiB (37%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ d97e002 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 12-03 10:44 UTC (0m ago) · HEAD last moved 12-03 10:33 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-03 10:44 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-03 10:45 UTC (0m ago), exit 0, 3.1 s
- trader_autodeploy: last 12-03 10:07 UTC (38m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-03 10:44 UTC (0m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-03 10:43 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-03T10:45:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"d97e002","head_moved":"2026-12-03T10:33:54+00:00","last_fetch":"2026-12-03T10:44:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":245.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":304182},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":3953981},{"commit":null,"cpu_pct":0.7,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":20.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":2743457},{"commit":null,"cpu_pct":6.23,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.6,"restarts":0,"service":"db","state":"running","uptime_s":3953981},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1960041},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":52.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":304182},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":243.6,"restarts":0,"service":"lab-sync","state":"running","uptime_s":304182},{"commit":null,"cpu_pct":113.4,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1241.1,"restarts":0,"service":"research","state":"running","uptime_s":304182},{"commit":"efc9857b8379","cpu_pct":30.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.0,"restarts":0,"service":"trader","state":"running","uptime_s":304182}],"cron":{"lab_ops":{"at":"2026-12-03T10:44:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-03T10:45:04+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-12-03T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-03T10:43:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-03T10:44:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
