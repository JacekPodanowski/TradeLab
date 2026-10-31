# VPS · 2026-10-31 23:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 28m · restarts 16 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 7h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 1h 29m · restarts 51 · CPU 0.3% · mem 70 MiB of 256 MiB (28%)
- **db** running (healthy) · up 13d 7h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 37m · restarts 11 · CPU 3.3% · mem 393 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1h 30m · restarts 16 · CPU 0.2% · mem 65 MiB of 192 MiB (34%)
- **lab-sync** running · up 1h 30m · restarts 16 · CPU 0.0% · mem 128 MiB of 384 MiB (33%)
- **research** running · up 1h 29m · restarts 16 · CPU 0.0% · mem 426 MiB of 4096 MiB (10%)
- **trader** running (healthy) · up 5d 10h · restarts 0 · CPU 57.5% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 1ced73c (code 00e5eba) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-31 23:34 UTC (0m ago) · HEAD last moved 10-31 23:24 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 10-31 23:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 23:35 UTC (0m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-31 23:07 UTC (27m ago), exit 0, 9.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 23:34 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader f25eb650a783 · Lab f25eb650a783 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 23:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T23:35:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"00e5eba","commit":"1ced73c","head_moved":"2026-10-31T23:24:26+00:00","last_fetch":"2026-10-31T23:34:53+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":176.1,"restarts":16,"service":"analyzer","state":"running","uptime_s":5331},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1148982},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.4,"restarts":51,"service":"dashboard","state":"running","uptime_s":5375},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.5,"restarts":0,"service":"db","state":"running","uptime_s":1148982},{"commit":null,"cpu_pct":3.31,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":393.3,"restarts":11,"service":"harvester","state":"running","uptime_s":2269},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":65.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":5415},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":127.8,"restarts":16,"service":"lab-sync","state":"running","uptime_s":5427},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":426.0,"restarts":16,"service":"research","state":"running","uptime_s":5397},{"commit":"efc9857b8379","cpu_pct":57.5,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.0,"restarts":0,"service":"trader","state":"running","uptime_s":468448}],"cron":{"lab_ops":{"at":"2026-10-31T23:34:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T23:35:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-31T23:07:11+00:00","exit":0,"seconds":9.1}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T23:34:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f25eb650a783","bundle_pending":null,"lab_bundle":"f25eb650a783","last_ok":"2026-10-31T23:34:50+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
