# VPS · 2026-10-27 10:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 47m · restarts 4 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 50m · restarts 39 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 17h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 27m · restarts 143 · CPU 6.2% · mem 398 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 7h 50m · restarts 4 · CPU 1.9% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 7h 50m · restarts 4 · CPU 0.0% · mem 139 MiB of 256 MiB (54%)
- **research** running · up 7h 49m · restarts 4 · CPU 0.0% · mem 854 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 20h 35m · restarts 0 · CPU 3.9% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ 5d06e4a (code 7b0a69d) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-27 10:02 UTC (0m ago) · HEAD last moved 10-27 09:47 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 10:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 10:00 UTC (3m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-27 09:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 10:02 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 10:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T10:03:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"7b0a69d","commit":"5d06e4a","head_moved":"2026-10-27T09:47:48+00:00","last_fetch":"2026-10-27T10:02:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":28028},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":754662},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":39,"service":"dashboard","state":"running","uptime_s":28214},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.8,"restarts":0,"service":"db","state":"running","uptime_s":754662},{"commit":null,"cpu_pct":6.25,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":397.8,"restarts":143,"service":"harvester","state":"running","uptime_s":1670},{"commit":null,"cpu_pct":1.88,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.7,"restarts":4,"service":"lab-api","state":"running","uptime_s":28215},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":139.3,"restarts":4,"service":"lab-sync","state":"running","uptime_s":28221},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":854.2,"restarts":4,"service":"research","state":"running","uptime_s":28197},{"commit":"efc9857b8379","cpu_pct":3.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.4,"restarts":0,"service":"trader","state":"running","uptime_s":74128}],"cron":{"lab_ops":{"at":"2026-10-27T10:02:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T10:00:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-27T09:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T10:03:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T10:02:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
