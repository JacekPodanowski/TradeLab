# VPS · 2026-10-31 13:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 15h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 21h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 15h · restarts 50 · CPU 0.3% · mem 95 MiB of 256 MiB (37%)
- **db** running (healthy) · up 12d 21h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (27%)
- **harvester** running · up 2h 3m · restarts 4 · CPU 24.0% · mem 413 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 2d 15h · restarts 15 · CPU 0.7% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 15h · restarts 15 · CPU 82.8% · mem 270 MiB of 384 MiB (70%)
- **research** running · up 2d 15h · restarts 15 · CPU 0.0% · mem 984 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 5d 0h · restarts 0 · CPU 0.8% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.8 of 95.8 GB used

## Checkout
- main @ f069b0d (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 13:42 UTC (-1m ago) · HEAD last moved 10-31 13:32 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 13:41 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 13:40 UTC (2m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-31 13:07 UTC (35m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 13:42 UTC (-1m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 13:40 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T13:42:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"f069b0d","head_moved":"2026-10-31T13:32:32+00:00","last_fetch":"2026-10-31T13:42:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.3,"restarts":15,"service":"analyzer","state":"running","uptime_s":228233},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.9,"restarts":0,"service":"autoheal","state":"running","uptime_s":1113400},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":228409},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.0,"restarts":0,"service":"db","state":"running","uptime_s":1113400},{"commit":null,"cpu_pct":23.97,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":412.6,"restarts":4,"service":"harvester","state":"running","uptime_s":7385},{"commit":null,"cpu_pct":0.74,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":228448},{"commit":null,"cpu_pct":82.77,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":270.4,"restarts":15,"service":"lab-sync","state":"running","uptime_s":228462},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":984.1,"restarts":15,"service":"research","state":"running","uptime_s":228408},{"commit":"efc9857b8379","cpu_pct":0.8,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.9,"restarts":0,"service":"trader","state":"running","uptime_s":432866}],"cron":{"lab_ops":{"at":"2026-10-31T13:41:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T13:40:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-31T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T13:40:11+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T13:42:05+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
