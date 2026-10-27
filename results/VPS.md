# VPS · 2026-10-27 05:49 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3h 33m · restarts 4 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 13h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 3h 36m · restarts 39 · CPU 0.5% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 13h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 21m · restarts 137 · CPU 0.0% · mem 19 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 3h 36m · restarts 4 · CPU 0.8% · mem 68 MiB of 192 MiB (35%)
- **lab-sync** running · up 3h 36m · restarts 4 · CPU 0.0% · mem 130 MiB of 256 MiB (51%)
- **research** running · up 3h 35m · restarts 4 · CPU 107.3% · mem 1109 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 16h 21m · restarts 0 · CPU 5.1% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.6 of 95.8 GB used

## Checkout
- main @ a7c9b9b (code 7b0a69d) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 10-27 05:48 UTC (0m ago) · HEAD last moved 10-27 05:36 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 05:48 UTC (1m ago), exit 0, 0.4 s
- lab_watchdog: last 10-27 05:45 UTC (3m ago), exit 0, 3.4 s
- trader_autodeploy: last 10-27 05:07 UTC (42m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 05:48 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 05:47 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T05:49:02+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"7b0a69d","commit":"a7c9b9b","head_moved":"2026-10-27T05:36:45+00:00","last_fetch":"2026-10-27T05:48:17+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":12785},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":739419},{"commit":null,"cpu_pct":0.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":39,"service":"dashboard","state":"running","uptime_s":12971},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.2,"restarts":0,"service":"db","state":"running","uptime_s":739419},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":18.8,"restarts":137,"service":"harvester","state":"running","uptime_s":1289},{"commit":null,"cpu_pct":0.85,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":67.6,"restarts":4,"service":"lab-api","state":"running","uptime_s":12972},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":130.2,"restarts":4,"service":"lab-sync","state":"running","uptime_s":12978},{"commit":null,"cpu_pct":107.34,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1109.0,"restarts":4,"service":"research","state":"running","uptime_s":12954},{"commit":"efc9857b8379","cpu_pct":5.06,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.4,"restarts":0,"service":"trader","state":"running","uptime_s":58885}],"cron":{"lab_ops":{"at":"2026-10-27T05:48:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-27T05:45:04+00:00","exit":0,"seconds":3.4},"trader_autodeploy":{"at":"2026-10-27T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.6},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T05:47:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T05:48:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
