# VPS · 2026-10-31 19:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 20h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 13d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 20h · restarts 50 · CPU 0.3% · mem 100 MiB of 256 MiB (39%)
- **db** running (healthy) · up 13d 2h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 34m · restarts 8 · CPU 35.0% · mem 385 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 2d 20h · restarts 15 · CPU 2.1% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 20h · restarts 15 · CPU 0.1% · mem 303 MiB of 384 MiB (79%)
- **research** running · up 2d 20h · restarts 15 · CPU 154.7% · mem 1027 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 5d 5h · restarts 0 · CPU 161.5% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.9 of 95.8 GB used

## Checkout
- main @ 05a560e (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 19:00 UTC (0m ago) · HEAD last moved 10-31 18:48 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 18:59 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 19:00 UTC (0m ago), exit 0, 8.8 s
- trader_autodeploy: last 10-31 18:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 18:59 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 18:59 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T19:00:11+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"05a560e","head_moved":"2026-10-31T18:48:25+00:00","last_fetch":"2026-10-31T19:00:01+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":247320},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1132488},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":247497},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.4,"restarts":0,"service":"db","state":"running","uptime_s":1132488},{"commit":null,"cpu_pct":35.01,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":385.0,"restarts":8,"service":"harvester","state":"running","uptime_s":2056},{"commit":null,"cpu_pct":2.11,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":247535},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":302.7,"restarts":15,"service":"lab-sync","state":"running","uptime_s":247550},{"commit":null,"cpu_pct":154.74,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1027.1,"restarts":15,"service":"research","state":"running","uptime_s":247496},{"commit":"efc9857b8379","cpu_pct":161.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.1,"restarts":0,"service":"trader","state":"running","uptime_s":451954}],"cron":{"lab_ops":{"at":"2026-10-31T18:59:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T19:00:11+00:00","exit":0,"seconds":8.8},"trader_autodeploy":{"at":"2026-10-31T18:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T18:59:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T18:59:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
