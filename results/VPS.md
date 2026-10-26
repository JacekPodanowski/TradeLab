# VPS · 2026-10-26 19:48 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 51m · restarts 3 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 54m · restarts 38 · CPU 0.2% · mem 118 MiB of 192 MiB (62%)
- **db** running (healthy) · up 8d 3h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 38m · restarts 123 · CPU 7.6% · mem 426 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 54m · restarts 3 · CPU 0.4% · mem 34 MiB of 192 MiB (17%)
- **lab-sync** running · up 54m · restarts 3 · CPU 64.2% · mem 116 MiB of 256 MiB (45%)
- **research** running · up 53m · restarts 3 · CPU 116.9% · mem 1655 MiB of 4096 MiB (40%)
- **trader** running (healthy) · up 6h 20m · restarts 0 · CPU 16.5% · mem 184 MiB of 512 MiB (36%)

## Disk
- data/: 6.36 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ 42ac69b (code 7abfec0) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-26 19:48 UTC (-1m ago) · HEAD last moved 10-26 19:40 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 7abfec0 · dashboard 7abfec0 · lab-api 7abfec0 · lab-sync 7abfec0 · research 7abfec0 · trader efc9857 · main's code 7abfec0

## Cron
- lab_ops: last 10-26 19:47 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-26 19:45 UTC (3m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-26 19:07 UTC (41m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-26 19:48 UTC (-1m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader dcd009ab6594 · Lab dcd009ab6594 · the same

## Research
- ON (default: default on) · queue 158 task(s), about 0.1 h · status 10-26 19:47 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-26T19:48:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"7abfec0","commit":"42ac69b","head_moved":"2026-10-26T19:40:46+00:00","last_fetch":"2026-10-26T19:48:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7abfec0","dashboard":"7abfec0","lab-api":"7abfec0","lab-sync":"7abfec0","research":"7abfec0","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":78.7,"restarts":3,"service":"analyzer","state":"running","uptime_s":3116},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":703360},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":118.2,"restarts":38,"service":"dashboard","state":"running","uptime_s":3276},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.5,"restarts":0,"service":"db","state":"running","uptime_s":703360},{"commit":null,"cpu_pct":7.56,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":426.1,"restarts":123,"service":"harvester","state":"running","uptime_s":2303},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":33.5,"restarts":3,"service":"lab-api","state":"running","uptime_s":3282},{"commit":null,"cpu_pct":64.15,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":116.0,"restarts":3,"service":"lab-sync","state":"running","uptime_s":3294},{"commit":null,"cpu_pct":116.9,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1654.8,"restarts":3,"service":"research","state":"running","uptime_s":3232},{"commit":"efc9857b8379","cpu_pct":16.52,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":184.2,"restarts":0,"service":"trader","state":"running","uptime_s":22826}],"cron":{"lab_ops":{"at":"2026-10-26T19:47:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-26T19:45:02+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-26T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.36,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":158,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-26T19:47:20+00:00"},"trader":{"broker_connected":true,"bundle_applied":"dcd009ab6594","bundle_pending":null,"lab_bundle":"dcd009ab6594","last_ok":"2026-10-26T19:48:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
