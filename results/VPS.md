# VPS · 2026-10-31 12:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 13h · restarts 15 · CPU 0.0% · mem 235 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 12d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 13h · restarts 50 · CPU 6.8% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 12d 19h · restarts 0 · CPU 4.3% · mem 38 MiB of 128 MiB (29%)
- **harvester** running · up 24m · restarts 4 · CPU 19.4% · mem 434 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 2d 13h · restarts 15 · CPU 2.7% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 13h · restarts 15 · CPU 0.1% · mem 252 MiB of 384 MiB (66%)
- **research** running · up 2d 13h · restarts 15 · CPU 0.0% · mem 998 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 4d 22h · restarts 0 · CPU 115.9% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.8 of 95.8 GB used

## Checkout
- main @ 2d81fd1 (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 12:02 UTC (0m ago) · HEAD last moved 10-31 11:58 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 12:02 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-31 12:00 UTC (3m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-31 11:07 UTC (55m ago), exit 0, 6.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 12:02 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 12:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T12:03:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"2d81fd1","head_moved":"2026-10-31T11:58:03+00:00","last_fetch":"2026-10-31T12:02:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":234.6,"restarts":15,"service":"analyzer","state":"running","uptime_s":222292},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1107460},{"commit":null,"cpu_pct":6.78,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.2,"restarts":50,"service":"dashboard","state":"running","uptime_s":222468},{"commit":null,"cpu_pct":4.28,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.5,"restarts":0,"service":"db","state":"running","uptime_s":1107460},{"commit":null,"cpu_pct":19.39,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":434.4,"restarts":4,"service":"harvester","state":"running","uptime_s":1444},{"commit":null,"cpu_pct":2.7,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":222507},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":251.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":222521},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":997.5,"restarts":15,"service":"research","state":"running","uptime_s":222467},{"commit":"efc9857b8379","cpu_pct":115.91,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.1,"restarts":0,"service":"trader","state":"running","uptime_s":426926}],"cron":{"lab_ops":{"at":"2026-10-31T12:02:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-31T12:00:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-31T11:07:08+00:00","exit":0,"seconds":6.5}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T12:02:57+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T12:02:16+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
