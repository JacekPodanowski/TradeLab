# VPS · 2026-12-01 02:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 4h · restarts 0 · CPU 0.0% · mem 214 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 43d 10h · restarts 0 · CPU 5.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 29d 10h · restarts 53 · CPU 6.6% · mem 26 MiB of 320 MiB (8%)
- **db** running (healthy) · up 43d 10h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (38%)
- **harvester** running · up 20d 8h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 1d 4h · restarts 0 · CPU 0.3% · mem 66 MiB of 192 MiB (35%)
- **lab-sync** running · up 1d 4h · restarts 0 · CPU 0.0% · mem 163 MiB of 576 MiB (28%)
- **research** running · up 1d 4h · restarts 0 · CPU 0.0% · mem 775 MiB of 4096 MiB (19%)
- **trader** running (healthy) · up 1d 4h · restarts 0 · CPU 3.5% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 53.4 of 95.8 GB used

## Checkout
- main @ c036978 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-01 02:40 UTC (0m ago) · HEAD last moved 12-01 02:26 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-01 02:40 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 12-01 02:40 UTC (1m ago), exit 0, 0.8 s
- trader_autodeploy: last 12-01 02:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-01 02:40 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-01 02:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-analyzer: 2026-11-30 22:18:19 UTC (1×): `ValueError: day is out of range for month`

```json vps-facts
{"at":"2026-12-01T02:41:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"c036978","head_moved":"2026-12-01T02:26:31+00:00","last_fetch":"2026-12-01T02:40:15+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":214.4,"restarts":0,"service":"analyzer","state":"running","uptime_s":102340},{"commit":null,"cpu_pct":5.13,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":3752139},{"commit":null,"cpu_pct":6.56,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":26.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":2541615},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.1,"restarts":0,"service":"db","state":"running","uptime_s":3752139},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":1758199},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":102340},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":163.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":102340},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":775.4,"restarts":0,"service":"research","state":"running","uptime_s":102340},{"commit":"efc9857b8379","cpu_pct":3.49,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.0,"restarts":0,"service":"trader","state":"running","uptime_s":102340}],"cron":{"lab_ops":{"at":"2026-12-01T02:40:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-12-01T02:40:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-12-01T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":53.4},"errors":{"tradelab-analyzer":{"count":1,"last":"2026-11-30 22:18:19","line":"ValueError: day is out of range for month"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-01T02:40:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-01T02:40:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
