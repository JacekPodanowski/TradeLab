# VPS · 2026-10-27 07:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5h 24m · restarts 4 · CPU 0.0% · mem 74 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 15h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 5h 27m · restarts 39 · CPU 0.5% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 15h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 9m · restarts 140 · CPU 3.6% · mem 384 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 5h 27m · restarts 4 · CPU 0.2% · mem 64 MiB of 192 MiB (34%)
- **lab-sync** running · up 5h 27m · restarts 4 · CPU 0.0% · mem 133 MiB of 256 MiB (52%)
- **research** running · up 5h 26m · restarts 4 · CPU 107.8% · mem 2831 MiB of 4096 MiB (69%)
- **trader** running (healthy) · up 18h 12m · restarts 0 · CPU 42.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.37 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.7 of 95.8 GB used

## Checkout
- main @ 225a2b4 (code 7b0a69d) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 10-27 07:39 UTC (0m ago) · HEAD last moved 10-27 07:26 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 07:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 07:40 UTC (0m ago), exit 0, 1.4 s
- trader_autodeploy: last 10-27 07:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 07:39 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 340 task(s), about 0.2 h · status 10-27 07:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-db: 2026-10-26 10:12:18 UTC (2×): `2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist`

```json vps-facts
{"at":"2026-10-27T07:40:04+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"7b0a69d","commit":"225a2b4","head_moved":"2026-10-27T07:26:07+00:00","last_fetch":"2026-10-27T07:39:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":74.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":19446},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":746081},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.2,"restarts":39,"service":"dashboard","state":"running","uptime_s":19633},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.4,"restarts":0,"service":"db","state":"running","uptime_s":746081},{"commit":null,"cpu_pct":3.6,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":384.2,"restarts":140,"service":"harvester","state":"running","uptime_s":553},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":19633},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":133.4,"restarts":4,"service":"lab-sync","state":"running","uptime_s":19640},{"commit":null,"cpu_pct":107.82,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2831.4,"restarts":4,"service":"research","state":"running","uptime_s":19616},{"commit":"efc9857b8379","cpu_pct":42.32,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.6,"restarts":0,"service":"trader","state":"running","uptime_s":65547}],"cron":{"lab_ops":{"at":"2026-10-27T07:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T07:40:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-10-27T07:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.37,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.7},"errors":{"tradelab-db":{"count":2,"last":"2026-10-26 10:12:18","line":"2026-10-26 10:12:18.729 UTC [487257] FATAL:  role \"postgres\" does not exist"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.2,"queue_tasks":340,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T07:39:35+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T07:39:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
