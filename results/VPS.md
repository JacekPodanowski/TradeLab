# VPS · 2026-10-31 17:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 19h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 13d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 19h · restarts 50 · CPU 0.8% · mem 96 MiB of 256 MiB (38%)
- **db** running (healthy) · up 13d 1h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 58m · restarts 7 · CPU 5.0% · mem 432 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 2d 19h · restarts 15 · CPU 2.3% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 19h · restarts 15 · CPU 0.0% · mem 299 MiB of 384 MiB (78%)
- **research** running · up 2d 19h · restarts 15 · CPU 0.0% · mem 969 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 5d 4h · restarts 0 · CPU 0.7% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.9 of 95.8 GB used

## Checkout
- main @ f89ada9 (code 8e000b2) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-31 17:53 UTC (0m ago) · HEAD last moved 10-31 17:44 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 17:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 17:50 UTC (4m ago), exit 0, 0.6 s
- trader_autodeploy: last 10-31 17:07 UTC (46m ago), exit 0, 6.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 17:53 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 17:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T17:54:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"8e000b2","commit":"f89ada9","head_moved":"2026-10-31T17:44:18+00:00","last_fetch":"2026-10-31T17:53:46+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":243354},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1128522},{"commit":null,"cpu_pct":0.82,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":96.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":243530},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":1128522},{"commit":null,"cpu_pct":5.02,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":432.1,"restarts":7,"service":"harvester","state":"running","uptime_s":3512},{"commit":null,"cpu_pct":2.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":243569},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":298.8,"restarts":15,"service":"lab-sync","state":"running","uptime_s":243583},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":968.6,"restarts":15,"service":"research","state":"running","uptime_s":243529},{"commit":"efc9857b8379","cpu_pct":0.72,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.7,"restarts":0,"service":"trader","state":"running","uptime_s":447987}],"cron":{"lab_ops":{"at":"2026-10-31T17:53:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T17:50:02+00:00","exit":0,"seconds":0.6},"trader_autodeploy":{"at":"2026-10-31T17:07:08+00:00","exit":0,"seconds":6.8}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T17:53:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T17:53:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
