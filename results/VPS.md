# VPS · 2026-10-18 14:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 34m · restarts 2 · CPU 0.0% · mem 77 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 7d 18h · restarts 0 · CPU 0.0% · mem 6 MiB of 64 MiB (10%)
- **dashboard** running (healthy) · up 3h 37m · restarts 7 · CPU 0.6% · mem 79 MiB of 256 MiB (31%)
- **db** running (healthy) · up 17h 18m · restarts 0 · CPU 0.0% · mem 30 MiB of 128 MiB (24%)
- **harvester** running · up 4m · restarts 16 · CPU 0.0% · mem 12 MiB of 1024 MiB (1%)
- **lab-api** running (healthy) · up 3h 36m · restarts 2 · CPU 2.7% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 3h 37m · restarts 2 · CPU 0.1% · mem 110 MiB of 256 MiB (43%)
- **research** running · up 3h 35m · restarts 2 · CPU 110.6% · mem 692 MiB of 4608 MiB (15%)
- **trader** running (healthy) · up 3h 59m · restarts 0 · CPU 0.5% · mem 185 MiB of 512 MiB (36%)

## Disk
- data/: 6.12 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.7 of 95.8 GB used

## Checkout
- main @ b8a7362 (code d4aa4f0) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-18 14:05 UTC (0m ago) · HEAD last moved 10-18 13:54 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer d4aa4f0 · dashboard d4aa4f0 · lab-api d4aa4f0 · lab-sync d4aa4f0 · research d4aa4f0 · trader a21d698 · main's code d4aa4f0

## Cron
- lab_ops: last 10-18 14:05 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-18 14:05 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-18 13:07 UTC (58m ago), exit 0, 4.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-18 14:05 UTC (0m ago)) · broker connected · 3 position(s), 0 order(s)
- bundle: Trader 9d765bbfb022 · Lab 9d765bbfb022 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-18 14:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-dashboard: 2026-10-18 11:53:45 UTC (2×): `_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384`

```json vps-facts
{"at":"2026-10-18T14:06:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"d4aa4f0","commit":"b8a7362","head_moved":"2026-10-18T13:54:04+00:00","last_fetch":"2026-10-18T14:05:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"d4aa4f0","dashboard":"d4aa4f0","lab-api":"d4aa4f0","lab-sync":"d4aa4f0","research":"d4aa4f0","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":77.4,"restarts":2,"service":"analyzer","state":"running","uptime_s":12889},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":672492},{"commit":null,"cpu_pct":0.56,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":78.7,"restarts":7,"service":"dashboard","state":"running","uptime_s":13027},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":30.4,"restarts":0,"service":"db","state":"running","uptime_s":62285},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":11.9,"restarts":16,"service":"harvester","state":"running","uptime_s":280},{"commit":null,"cpu_pct":2.69,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":13005},{"commit":null,"cpu_pct":0.09,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":110.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":13041},{"commit":null,"cpu_pct":110.62,"exit_code":0,"health":null,"limit_mib":4608,"mem_mib":692.5,"restarts":2,"service":"research","state":"running","uptime_s":12931},{"commit":"a21d6984b525","cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":184.8,"restarts":0,"service":"trader","state":"running","uptime_s":14395}],"cron":{"lab_ops":{"at":"2026-10-18T14:05:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-18T14:05:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-18T13:07:05+00:00","exit":0,"seconds":4.1}},"disk":{"data_gb":6.12,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.7},"errors":{"tradelab-dashboard":{"count":2,"last":"2026-10-18 11:53:45","line":"_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-18T14:05:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9d765bbfb022","bundle_pending":null,"lab_bundle":"9d765bbfb022","last_ok":"2026-10-18T14:05:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":3,"role":"primary"}}
```
