# VPS · 2026-12-04 09:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 10h · restarts 0 · CPU 0.0% · mem 259 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 46d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 32d 16h · restarts 53 · CPU 0.2% · mem 16 MiB of 320 MiB (5%)
- **db** running (healthy) · up 46d 16h · restarts 0 · CPU 2.9% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 23d 14h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 4d 10h · restarts 0 · CPU 0.3% · mem 42 MiB of 192 MiB (22%)
- **lab-sync** running · up 4d 10h · restarts 0 · CPU 36.0% · mem 276 MiB of 576 MiB (48%)
- **research** running · up 4d 10h · restarts 0 · CPU 0.0% · mem 1025 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 4d 10h · restarts 0 · CPU 12.2% · mem 202 MiB of 512 MiB (40%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.5 of 95.8 GB used

## Checkout
- main @ 67bc0de (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-04 09:07 UTC (0m ago) · HEAD last moved 12-04 08:59 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-04 09:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-04 09:05 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 12-04 09:07 UTC (-1m ago), exit 0, 4.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-04 09:07 UTC (-1m ago)) · broker connected · 12 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-04 09:06 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-04T09:07:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"67bc0de","head_moved":"2026-12-04T08:59:17+00:00","last_fetch":"2026-12-04T09:07:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":258.6,"restarts":0,"service":"analyzer","state":"running","uptime_s":384700},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":4034499},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":16.4,"restarts":53,"service":"dashboard","state":"running","uptime_s":2823975},{"commit":null,"cpu_pct":2.93,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.1,"restarts":0,"service":"db","state":"running","uptime_s":4034499},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.4,"restarts":30,"service":"harvester","state":"running","uptime_s":2040559},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":42.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":384700},{"commit":null,"cpu_pct":36.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":276.0,"restarts":0,"service":"lab-sync","state":"running","uptime_s":384700},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1025.0,"restarts":0,"service":"research","state":"running","uptime_s":384700},{"commit":"efc9857b8379","cpu_pct":12.15,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.3,"restarts":0,"service":"trader","state":"running","uptime_s":384700}],"cron":{"lab_ops":{"at":"2026-12-04T09:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-04T09:05:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-12-04T09:07:05+00:00","exit":0,"seconds":4.1}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-04T09:06:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-04T09:07:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":12,"role":"primary"}}
```
