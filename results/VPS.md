# VPS · 2026-10-31 09:51 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 11h · restarts 15 · CPU 0.0% · mem 41 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 12d 17h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 11h · restarts 50 · CPU 0.4% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 17h · restarts 0 · CPU 0.0% · mem 25 MiB of 128 MiB (19%)
- **harvester** running · up 1h 12m · restarts 2 · CPU 6.5% · mem 490 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 2d 11h · restarts 15 · CPU 50.5% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 11h · restarts 15 · CPU 0.0% · mem 263 MiB of 384 MiB (69%)
- **research** running · up 2d 11h · restarts 15 · CPU 0.0% · mem 1246 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 4d 20h · restarts 0 · CPU 0.7% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.7 of 95.8 GB used

## Checkout
- main @ 6b6da86 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 09:50 UTC (0m ago) · HEAD last moved 10-31 09:36 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 09:50 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 09:50 UTC (1m ago), exit 0, 2.0 s
- trader_autodeploy: last 10-31 09:07 UTC (43m ago), exit 0, 3.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 09:50 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5584407e6909 · Lab 5584407e6909 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 09:50 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T09:51:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"6b6da86","head_moved":"2026-10-31T09:36:06+00:00","last_fetch":"2026-10-31T09:50:37+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":41.2,"restarts":15,"service":"analyzer","state":"running","uptime_s":214372},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1099539},{"commit":null,"cpu_pct":0.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":214548},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":24.6,"restarts":0,"service":"db","state":"running","uptime_s":1099539},{"commit":null,"cpu_pct":6.45,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":490.4,"restarts":2,"service":"harvester","state":"running","uptime_s":4354},{"commit":null,"cpu_pct":50.46,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.9,"restarts":15,"service":"lab-api","state":"running","uptime_s":214587},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":263.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":214601},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1246.2,"restarts":15,"service":"research","state":"running","uptime_s":214547},{"commit":"efc9857b8379","cpu_pct":0.73,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.2,"restarts":0,"service":"trader","state":"running","uptime_s":419005}],"cron":{"lab_ops":{"at":"2026-10-31T09:50:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T09:50:03+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-10-31T09:07:05+00:00","exit":0,"seconds":3.8}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.7},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T09:50:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5584407e6909","bundle_pending":null,"lab_bundle":"5584407e6909","last_ok":"2026-10-31T09:50:35+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
