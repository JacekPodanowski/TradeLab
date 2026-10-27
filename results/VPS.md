# VPS · 2026-10-27 17:08 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 41m · restarts 8 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 45m · restarts 43 · CPU 0.3% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 0h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 5m · restarts 10 · CPU 2.8% · mem 440 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 2h 45m · restarts 8 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 45m · restarts 8 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 2h 44m · restarts 8 · CPU 0.0% · mem 701 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 6.0% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.9 of 95.8 GB used

## Checkout
- main @ e1ff231 (code 647d902) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-27 17:07 UTC (0m ago) · HEAD last moved 10-27 17:01 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 17:07 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 17:05 UTC (3m ago), exit 0, 3.3 s
- trader_autodeploy: last 10-27 17:07 UTC (1m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 17:07 UTC (0m ago)) · broker connected · 17 position(s), 0 order(s)
- bundle: Trader 4af29d38519a · Lab 4af29d38519a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 17:08 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T17:08:05+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"647d902","commit":"e1ff231","head_moved":"2026-10-27T17:01:00+00:00","last_fetch":"2026-10-27T17:07:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":8,"service":"analyzer","state":"running","uptime_s":9708},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":780162},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":43,"service":"dashboard","state":"running","uptime_s":9945},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":780162},{"commit":null,"cpu_pct":2.76,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":440.4,"restarts":10,"service":"harvester","state":"running","uptime_s":315},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":8,"service":"lab-api","state":"running","uptime_s":9940},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":122.6,"restarts":8,"service":"lab-sync","state":"running","uptime_s":9945},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":700.7,"restarts":8,"service":"research","state":"running","uptime_s":9861},{"commit":"efc9857b8379","cpu_pct":6.01,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":209.1,"restarts":0,"service":"trader","state":"running","uptime_s":99628}],"cron":{"lab_ops":{"at":"2026-10-27T17:07:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T17:05:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-10-27T17:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T17:08:04+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4af29d38519a","bundle_pending":null,"lab_bundle":"4af29d38519a","last_ok":"2026-10-27T17:07:17+00:00","mode":"<hidden>","online":true,"orders":0,"positions":17,"role":"primary"}}
```
