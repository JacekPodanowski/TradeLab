# VPS · 2026-10-31 12:36 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 14h · restarts 15 · CPU 0.0% · mem 204 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 12d 20h · restarts 0 · CPU 29.1% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 14h · restarts 50 · CPU 0.3% · mem 15 MiB of 256 MiB (6%)
- **db** running (healthy) · up 12d 20h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (27%)
- **harvester** running · up 57m · restarts 4 · CPU 10.9% · mem 451 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 2d 14h · restarts 15 · CPU 0.5% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 14h · restarts 15 · CPU 0.0% · mem 260 MiB of 384 MiB (68%)
- **research** running · up 2d 14h · restarts 15 · CPU 0.0% · mem 988 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 4d 23h · restarts 0 · CPU 0.4% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 41.8 of 95.8 GB used

## Checkout
- main @ 8b0d1ff (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 12:35 UTC (0m ago) · HEAD last moved 10-31 12:28 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 12:35 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 12:35 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-31 12:07 UTC (29m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 12:35 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 12:35 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T12:36:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"8b0d1ff","head_moved":"2026-10-31T12:28:57+00:00","last_fetch":"2026-10-31T12:35:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":224272},{"commit":null,"cpu_pct":29.06,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1109439},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":224448},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.0,"restarts":0,"service":"db","state":"running","uptime_s":1109439},{"commit":null,"cpu_pct":10.95,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":451.3,"restarts":4,"service":"harvester","state":"running","uptime_s":3424},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.4,"restarts":15,"service":"lab-api","state":"running","uptime_s":224487},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":260.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":224501},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":988.1,"restarts":15,"service":"research","state":"running","uptime_s":224447},{"commit":"efc9857b8379","cpu_pct":0.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.4,"restarts":0,"service":"trader","state":"running","uptime_s":428905}],"cron":{"lab_ops":{"at":"2026-10-31T12:35:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T12:35:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-31T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":41.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T12:35:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T12:35:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
