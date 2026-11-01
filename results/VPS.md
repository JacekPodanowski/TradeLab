# VPS · 2026-11-01 15:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17h 34m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 17h 35m · restarts 51 · CPU 0.2% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 23h · restarts 0 · CPU 10.6% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 18m · restarts 19 · CPU 6.3% · mem 389 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 17h 36m · restarts 16 · CPU 0.6% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 17h 36m · restarts 16 · CPU 0.0% · mem 162 MiB of 512 MiB (32%)
- **research** running · up 17h 35m · restarts 16 · CPU 0.0% · mem 888 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 6d 2h · restarts 0 · CPU 1.5% · mem 214 MiB of 512 MiB (42%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.5 of 95.8 GB used

## Checkout
- main @ d2a2830 (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 15:40 UTC (0m ago) · HEAD last moved 11-01 15:27 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 15:40 UTC (0m ago), exit 0, 5.3 s
- lab_watchdog: last 11-01 15:40 UTC (0m ago), exit 0, 4.1 s
- trader_autodeploy: last 11-01 15:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 15:40 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 15:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T15:41:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"d2a2830","head_moved":"2026-11-01T15:27:44+00:00","last_fetch":"2026-11-01T15:40:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":189.4,"restarts":16,"service":"analyzer","state":"running","uptime_s":63288},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1206938},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.2,"restarts":51,"service":"dashboard","state":"running","uptime_s":63332},{"commit":null,"cpu_pct":10.55,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":32.0,"restarts":0,"service":"db","state":"running","uptime_s":1206938},{"commit":null,"cpu_pct":6.28,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":388.9,"restarts":19,"service":"harvester","state":"running","uptime_s":1081},{"commit":null,"cpu_pct":0.64,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":63372},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":162.2,"restarts":16,"service":"lab-sync","state":"running","uptime_s":63383},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":887.5,"restarts":16,"service":"research","state":"running","uptime_s":63354},{"commit":"efc9857b8379","cpu_pct":1.49,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":214.2,"restarts":0,"service":"trader","state":"running","uptime_s":526404}],"cron":{"lab_ops":{"at":"2026-11-01T15:40:06+00:00","exit":0,"seconds":5.3},"lab_watchdog":{"at":"2026-11-01T15:40:05+00:00","exit":0,"seconds":4.1},"trader_autodeploy":{"at":"2026-11-01T15:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T15:40:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T15:40:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
