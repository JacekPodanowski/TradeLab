# VPS · 2026-11-01 02:09 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4h 2m · restarts 16 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 9h · restarts 0 · CPU 4.4% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 4h 3m · restarts 51 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 9h · restarts 0 · CPU 8.0% · mem 37 MiB of 128 MiB (29%)
- **harvester** running · up 3h 11m · restarts 11 · CPU 2.9% · mem 449 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 4h 4m · restarts 16 · CPU 0.5% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 4h 4m · restarts 16 · CPU 0.0% · mem 140 MiB of 512 MiB (27%)
- **research** running · up 4h 3m · restarts 16 · CPU 103.8% · mem 1830 MiB of 4096 MiB (45%)
- **trader** running (healthy) · up 5d 12h · restarts 0 · CPU 102.6% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.1 of 95.8 GB used

## Checkout
- main @ e3dd913 (code 00e5eba) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 11-01 02:08 UTC (0m ago) · HEAD last moved 11-01 02:02 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 02:08 UTC (0m ago), exit 0, 1.7 s
- lab_watchdog: last 11-01 02:05 UTC (4m ago), exit 0, 1.7 s
- trader_autodeploy: last 11-01 02:07 UTC (2m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 02:08 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 583deec65a5f · Lab 884bf49bfaf0 · **DIFFERENT**

## Research
- ON (default: default on) · queue 1 task(s), about 0.0 h · status 11-01 02:09 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T02:09:02+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"00e5eba","commit":"e3dd913","head_moved":"2026-11-01T02:02:15+00:00","last_fetch":"2026-11-01T02:08:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":184.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":14568},{"commit":null,"cpu_pct":4.42,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1158218},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":51,"service":"dashboard","state":"running","uptime_s":14612},{"commit":null,"cpu_pct":7.95,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":37.0,"restarts":0,"service":"db","state":"running","uptime_s":1158218},{"commit":null,"cpu_pct":2.9,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":448.9,"restarts":11,"service":"harvester","state":"running","uptime_s":11505},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.8,"restarts":16,"service":"lab-api","state":"running","uptime_s":14652},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":140.0,"restarts":16,"service":"lab-sync","state":"running","uptime_s":14663},{"commit":null,"cpu_pct":103.77,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1829.9,"restarts":16,"service":"research","state":"running","uptime_s":14634},{"commit":"efc9857b8379","cpu_pct":102.56,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.8,"restarts":0,"service":"trader","state":"running","uptime_s":477684}],"cron":{"lab_ops":{"at":"2026-11-01T02:08:04+00:00","exit":0,"seconds":1.7},"lab_watchdog":{"at":"2026-11-01T02:05:02+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-11-01T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.1},"errors":{},"research":{"cores_in_use":1,"next_change":null,"queue_eta_h":0.0,"queue_tasks":1,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T02:09:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"583deec65a5f","bundle_pending":null,"lab_bundle":"884bf49bfaf0","last_ok":"2026-11-01T02:08:31+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
