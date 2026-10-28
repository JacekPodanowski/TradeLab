# VPS · 2026-10-28 07:41 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 19m · restarts 11 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21m · restarts 46 · CPU 1.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 15h · restarts 0 · CPU 5.4% · mem 43 MiB of 128 MiB (34%)
- **harvester** running · up 37m · restarts 12 · CPU 5.0% · mem 390 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 20m · restarts 11 · CPU 3.6% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 21m · restarts 11 · CPU 0.0% · mem 94 MiB of 256 MiB (37%)
- **research** running · up 20m · restarts 11 · CPU 112.8% · mem 578 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 1d 18h · restarts 0 · CPU 3.1% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.9 of 95.8 GB used

## Checkout
- main @ 1edeb1b (code 815e7b4) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-28 07:40 UTC (0m ago) · HEAD last moved 10-28 07:35 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 815e7b4 · dashboard 815e7b4 · lab-api 815e7b4 · lab-sync 815e7b4 · research 815e7b4 · trader efc9857 · main's code 815e7b4

## Cron
- lab_ops: last 10-28 07:40 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 07:40 UTC (1m ago), exit 0, 3.2 s
- trader_autodeploy: last 10-28 07:07 UTC (34m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 07:40 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader d69029a52b6e · Lab d69029a52b6e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 07:40 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T07:41:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"815e7b4","commit":"1edeb1b","head_moved":"2026-10-28T07:35:36+00:00","last_fetch":"2026-10-28T07:40:51+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"815e7b4","dashboard":"815e7b4","lab-api":"815e7b4","lab-sync":"815e7b4","research":"815e7b4","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.1,"restarts":11,"service":"analyzer","state":"running","uptime_s":1197},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":832541},{"commit":null,"cpu_pct":1.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.2,"restarts":46,"service":"dashboard","state":"running","uptime_s":1269},{"commit":null,"cpu_pct":5.4,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.9,"restarts":0,"service":"db","state":"running","uptime_s":832541},{"commit":null,"cpu_pct":5.03,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":390.0,"restarts":12,"service":"harvester","state":"running","uptime_s":2267},{"commit":null,"cpu_pct":3.59,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":11,"service":"lab-api","state":"running","uptime_s":1259},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":94.0,"restarts":11,"service":"lab-sync","state":"running","uptime_s":1286},{"commit":null,"cpu_pct":112.77,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":578.4,"restarts":11,"service":"research","state":"running","uptime_s":1255},{"commit":"efc9857b8379","cpu_pct":3.11,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.9,"restarts":0,"service":"trader","state":"running","uptime_s":152007}],"cron":{"lab_ops":{"at":"2026-10-28T07:40:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T07:40:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-10-28T07:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T07:40:17+00:00"},"trader":{"broker_connected":true,"bundle_applied":"d69029a52b6e","bundle_pending":null,"lab_bundle":"d69029a52b6e","last_ok":"2026-10-28T07:40:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
