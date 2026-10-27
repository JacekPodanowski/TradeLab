# VPS · 2026-10-27 14:01 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 59m · restarts 7 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 3m · restarts 42 · CPU 0.2% · mem 100 MiB of 256 MiB (39%)
- **db** running (healthy) · up 8d 21h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (38%)
- **harvester** running · up 3m · restarts 5 · CPU 3.6% · mem 394 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 2h 3m · restarts 7 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 2h 3m · restarts 7 · CPU 0.0% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 2h 3m · restarts 7 · CPU 114.0% · mem 1055 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 115.4% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.9 of 95.8 GB used

## Checkout
- main @ 1d73fc3 (code 6e5fe96) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 10-27 14:00 UTC (0m ago) · HEAD last moved 10-27 13:46 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 6e5fe96 · dashboard 6e5fe96 · lab-api 6e5fe96 · lab-sync 6e5fe96 · research 6e5fe96 · trader efc9857 · main's code 6e5fe96

## Cron
- lab_ops: last 10-27 14:00 UTC (1m ago), exit 0, 1.1 s
- lab_watchdog: last 10-27 14:00 UTC (0m ago), exit 0, 3.0 s
- trader_autodeploy: last 10-27 13:07 UTC (54m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 14:00 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 4af29d38519a · Lab 4af29d38519a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 14:00 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T14:01:03+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"6e5fe96","commit":"1d73fc3","head_moved":"2026-10-27T13:46:30+00:00","last_fetch":"2026-10-27T14:00:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"6e5fe96","dashboard":"6e5fe96","lab-api":"6e5fe96","lab-sync":"6e5fe96","research":"6e5fe96","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.1,"restarts":7,"service":"analyzer","state":"running","uptime_s":7197},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":768940},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":99.9,"restarts":42,"service":"dashboard","state":"running","uptime_s":7391},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.5,"restarts":0,"service":"db","state":"running","uptime_s":768940},{"commit":null,"cpu_pct":3.6,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":393.9,"restarts":5,"service":"harvester","state":"running","uptime_s":233},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.6,"restarts":7,"service":"lab-api","state":"running","uptime_s":7388},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.3,"restarts":7,"service":"lab-sync","state":"running","uptime_s":7435},{"commit":null,"cpu_pct":113.99,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1054.7,"restarts":7,"service":"research","state":"running","uptime_s":7410},{"commit":"efc9857b8379","cpu_pct":115.37,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.1,"restarts":0,"service":"trader","state":"running","uptime_s":88406}],"cron":{"lab_ops":{"at":"2026-10-27T14:00:03+00:00","exit":0,"seconds":1.1},"lab_watchdog":{"at":"2026-10-27T14:00:04+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-10-27T13:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T14:00:11+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4af29d38519a","bundle_pending":null,"lab_bundle":"4af29d38519a","last_ok":"2026-10-27T14:00:10+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
