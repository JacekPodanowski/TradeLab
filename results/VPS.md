# VPS · 2026-12-03 11:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 13h · restarts 0 · CPU 0.0% · mem 246 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 45d 19h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 31d 18h · restarts 53 · CPU 0.5% · mem 21 MiB of 320 MiB (7%)
- **db** running (healthy) · up 45d 19h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (36%)
- **harvester** running · up 22d 17h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 3d 13h · restarts 0 · CPU 0.2% · mem 47 MiB of 192 MiB (25%)
- **lab-sync** running · up 3d 13h · restarts 0 · CPU 59.2% · mem 247 MiB of 576 MiB (43%)
- **research** running · up 3d 13h · restarts 0 · CPU 0.0% · mem 1017 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 3d 13h · restarts 0 · CPU 5.9% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ c0dedc8 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 12-03 11:28 UTC (0m ago) · HEAD last moved 12-03 11:21 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-03 11:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-03 11:25 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 12-03 11:07 UTC (21m ago), exit 0, 4.3 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-03 11:29 UTC (-1m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-03 11:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-03T11:29:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"c0dedc8","head_moved":"2026-12-03T11:21:44+00:00","last_fetch":"2026-12-03T11:28:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":245.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":306821},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":3956620},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":21.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":2746096},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.6,"restarts":0,"service":"db","state":"running","uptime_s":3956620},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1962680},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":47.1,"restarts":0,"service":"lab-api","state":"running","uptime_s":306821},{"commit":null,"cpu_pct":59.25,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":247.0,"restarts":0,"service":"lab-sync","state":"running","uptime_s":306821},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1017.0,"restarts":0,"service":"research","state":"running","uptime_s":306821},{"commit":"efc9857b8379","cpu_pct":5.94,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.4,"restarts":0,"service":"trader","state":"running","uptime_s":306821}],"cron":{"lab_ops":{"at":"2026-12-03T11:28:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-03T11:25:04+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-12-03T11:07:06+00:00","exit":0,"seconds":4.3}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-03T11:28:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-03T11:29:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
