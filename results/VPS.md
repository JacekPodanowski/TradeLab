# VPS · 2026-10-28 07:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8m · restarts 11 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 10m · restarts 46 · CPU 4.4% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 15h · restarts 0 · CPU 9.9% · mem 43 MiB of 128 MiB (33%)
- **harvester** running · up 26m · restarts 12 · CPU 19.7% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 9m · restarts 11 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10m · restarts 11 · CPU 0.0% · mem 88 MiB of 256 MiB (34%)
- **research** running · up 9m · restarts 11 · CPU 122.5% · mem 1568 MiB of 4096 MiB (38%)
- **trader** running (healthy) · up 1d 18h · restarts 0 · CPU 94.0% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.9 of 95.8 GB used

## Checkout
- main @ fa8b76d (code 815e7b4) · behind main 0 (as of the last fetch) · 18 changed tracked file(s)
- last fetch 10-28 07:29 UTC (0m ago) · HEAD last moved 10-28 07:19 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 815e7b4 · dashboard 815e7b4 · lab-api 815e7b4 · lab-sync 815e7b4 · research 815e7b4 · trader efc9857 · main's code 815e7b4

## Cron
- lab_ops: last 10-28 07:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 07:30 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-28 07:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 07:29 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader d69029a52b6e · Lab d69029a52b6e · the same

## Research
- ON (default: default on) · queue 28 task(s), about 0.0 h · status 10-28 07:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T07:30:03+00:00","checkout":{"behind":0,"branch":"main","changed":18,"code_commit":"815e7b4","commit":"fa8b76d","head_moved":"2026-10-28T07:19:47+00:00","last_fetch":"2026-10-28T07:29:19+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"815e7b4","dashboard":"815e7b4","lab-api":"815e7b4","lab-sync":"815e7b4","research":"815e7b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.1,"restarts":11,"service":"analyzer","state":"running","uptime_s":537},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":831880},{"commit":null,"cpu_pct":4.43,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.2,"restarts":46,"service":"dashboard","state":"running","uptime_s":609},{"commit":null,"cpu_pct":9.94,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.8,"restarts":0,"service":"db","state":"running","uptime_s":831880},{"commit":null,"cpu_pct":19.68,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.8,"restarts":12,"service":"harvester","state":"running","uptime_s":1607},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":11,"service":"lab-api","state":"running","uptime_s":598},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":87.5,"restarts":11,"service":"lab-sync","state":"running","uptime_s":626},{"commit":null,"cpu_pct":122.53,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1567.7,"restarts":11,"service":"research","state":"running","uptime_s":595},{"commit":"efc9857b8379","cpu_pct":94.02,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.9,"restarts":0,"service":"trader","state":"running","uptime_s":151346}],"cron":{"lab_ops":{"at":"2026-10-28T07:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T07:30:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-28T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":28,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T07:29:31+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d69029a52b6e","bundle_pending":null,"lab_bundle":"d69029a52b6e","last_ok":"2026-10-28T07:29:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
