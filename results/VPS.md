# VPS · 2026-12-01 08:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 10h · restarts 0 · CPU 0.0% · mem 213 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 43d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 29d 16h · restarts 53 · CPU 0.3% · mem 22 MiB of 320 MiB (7%)
- **db** running (healthy) · up 43d 16h · restarts 0 · CPU 5.6% · mem 48 MiB of 128 MiB (38%)
- **harvester** running · up 20d 14h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 1d 10h · restarts 0 · CPU 0.9% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 10h · restarts 0 · CPU 106.2% · mem 174 MiB of 576 MiB (30%)
- **research** running · up 1d 10h · restarts 0 · CPU 0.0% · mem 882 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 1d 10h · restarts 0 · CPU 109.9% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 54.4 of 95.8 GB used

## Checkout
- main @ fec1533 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-01 08:55 UTC (-1m ago) · HEAD last moved 12-01 08:45 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-01 08:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-01 08:55 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 12-01 08:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-01 08:55 UTC (-1m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-01 08:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-11-30 22:18:19 UTC (1×): `ValueError: day is out of range for month`

```json vps-facts
{"at":"2026-12-01T08:55:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"fec1533","head_moved":"2026-12-01T08:45:37+00:00","last_fetch":"2026-12-01T08:55:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":213.0,"restarts":0,"service":"analyzer","state":"running","uptime_s":124781},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":3774580},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":21.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":2564056},{"commit":null,"cpu_pct":5.59,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.5,"restarts":0,"service":"db","state":"running","uptime_s":3774580},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1780640},{"commit":null,"cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.9,"restarts":0,"service":"lab-api","state":"running","uptime_s":124781},{"commit":null,"cpu_pct":106.16,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":173.6,"restarts":0,"service":"lab-sync","state":"running","uptime_s":124781},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":882.5,"restarts":0,"service":"research","state":"running","uptime_s":124781},{"commit":"efc9857b8379","cpu_pct":109.94,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.1,"restarts":0,"service":"trader","state":"running","uptime_s":124781}],"cron":{"lab_ops":{"at":"2026-12-01T08:54:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-01T08:55:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-12-01T08:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":54.4},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-11-30 22:18:19","line":"ValueError: day is out of range for month"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-01T08:54:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-01T08:55:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
