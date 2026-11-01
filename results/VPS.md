# VPS · 2026-11-01 05:04 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6h 57m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 12h · restarts 0 · CPU 5.4% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 6h 58m · restarts 51 · CPU 65.3% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 12h · restarts 0 · CPU 0.0% · mem 31 MiB of 128 MiB (25%)
- **harvester** running · up 6h 6m · restarts 11 · CPU 3.1% · mem 470 MiB of 1152 MiB (41%)
- **lab-api** running (healthy) · up 6h 59m · restarts 16 · CPU 0.3% · mem 66 MiB of 192 MiB (35%)
- **lab-sync** running · up 6h 59m · restarts 16 · CPU 0.0% · mem 140 MiB of 512 MiB (27%)
- **research** running · up 6h 58m · restarts 16 · CPU 0.3% · mem 1006 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 5d 15h · restarts 0 · CPU 0.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.55 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.2 of 95.8 GB used

## Checkout
- main @ 19b0eb6 (code 00e5eba) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 11-01 05:03 UTC (0m ago) · HEAD last moved 11-01 04:55 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 05:03 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 05:00 UTC (3m ago), exit 0, 6.0 s
- trader_autodeploy: last 11-01 04:07 UTC (57m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 05:03 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 9e9065e02d8c · Lab 7f0ef2a6c53e · **DIFFERENT**

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 05:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T05:04:05+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"00e5eba","commit":"19b0eb6","head_moved":"2026-11-01T04:55:53+00:00","last_fetch":"2026-11-01T05:03:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.3,"restarts":16,"service":"analyzer","state":"running","uptime_s":25072},{"commit":null,"cpu_pct":5.4,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1168722},{"commit":null,"cpu_pct":65.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":25116},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.4,"restarts":0,"service":"db","state":"running","uptime_s":1168722},{"commit":null,"cpu_pct":3.09,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":469.8,"restarts":11,"service":"harvester","state":"running","uptime_s":22009},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.4,"restarts":16,"service":"lab-api","state":"running","uptime_s":25156},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":140.0,"restarts":16,"service":"lab-sync","state":"running","uptime_s":25167},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1006.0,"restarts":16,"service":"research","state":"running","uptime_s":25138},{"commit":"efc9857b8379","cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.1,"restarts":0,"service":"trader","state":"running","uptime_s":488188}],"cron":{"lab_ops":{"at":"2026-11-01T05:03:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T05:00:08+00:00","exit":0,"seconds":6.0},"trader_autodeploy":{"at":"2026-11-01T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.55,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T05:03:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"9e9065e02d8c","bundle_pending":null,"lab_bundle":"7f0ef2a6c53e","last_ok":"2026-11-01T05:03:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
