# VPS · 2026-11-01 10:56 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12h 49m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 18h · restarts 0 · CPU 5.2% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 12h 50m · restarts 51 · CPU 0.3% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 18h · restarts 0 · CPU 0.0% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 49m · restarts 15 · CPU 14.6% · mem 407 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 12h 51m · restarts 16 · CPU 1.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 12h 51m · restarts 16 · CPU 0.0% · mem 149 MiB of 512 MiB (29%)
- **research** running · up 12h 50m · restarts 16 · CPU 93.5% · mem 891 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 5d 21h · restarts 0 · CPU 1.3% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.4 of 95.8 GB used

## Checkout
- main @ 5a4ea13 (code 00e5eba) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-01 10:55 UTC (0m ago) · HEAD last moved 11-01 10:44 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 10:55 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 10:55 UTC (0m ago), exit 0, 3.8 s
- trader_autodeploy: last 11-01 10:07 UTC (49m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 10:55 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 10:55 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T10:56:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"00e5eba","commit":"5a4ea13","head_moved":"2026-11-01T10:44:15+00:00","last_fetch":"2026-11-01T10:55:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.7,"restarts":16,"service":"analyzer","state":"running","uptime_s":46189},{"commit":null,"cpu_pct":5.19,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1189840},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.1,"restarts":51,"service":"dashboard","state":"running","uptime_s":46233},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.8,"restarts":0,"service":"db","state":"running","uptime_s":1189840},{"commit":null,"cpu_pct":14.56,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":407.4,"restarts":15,"service":"harvester","state":"running","uptime_s":2966},{"commit":null,"cpu_pct":1.4,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":16,"service":"lab-api","state":"running","uptime_s":46273},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":149.4,"restarts":16,"service":"lab-sync","state":"running","uptime_s":46285},{"commit":null,"cpu_pct":93.5,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":891.0,"restarts":16,"service":"research","state":"running","uptime_s":46256},{"commit":"efc9857b8379","cpu_pct":1.33,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.3,"restarts":0,"service":"trader","state":"running","uptime_s":509306}],"cron":{"lab_ops":{"at":"2026-11-01T10:55:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T10:55:05+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-11-01T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T10:55:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T10:55:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
