# VPS · 2026-10-27 15:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 40m · restarts 8 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 8d 22h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 44m · restarts 43 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 22h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 7m · restarts 7 · CPU 6.1% · mem 405 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 44m · restarts 8 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 44m · restarts 8 · CPU 117.8% · mem 129 MiB of 256 MiB (50%)
- **research** running · up 43m · restarts 8 · CPU 117.2% · mem 1416 MiB of 4096 MiB (35%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 23.6% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.9 of 95.8 GB used

## Checkout
- main @ 48d2778 (code 647d902) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-27 15:07 UTC (-1m ago) · HEAD last moved 10-27 14:53 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 15:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 15:05 UTC (2m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-27 14:07 UTC (1h 0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 15:07 UTC (-1m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 4af29d38519a · Lab 4af29d38519a · the same

## Research
- ON (default: default on) · queue 117 task(s), about 0.0 h · status 10-27 15:05 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T15:07:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"647d902","commit":"48d2778","head_moved":"2026-10-27T14:53:34+00:00","last_fetch":"2026-10-27T15:07:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.4,"restarts":8,"service":"analyzer","state":"running","uptime_s":2447},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":772901},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.9,"restarts":43,"service":"dashboard","state":"running","uptime_s":2684},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":49.6,"restarts":0,"service":"db","state":"running","uptime_s":772901},{"commit":null,"cpu_pct":6.08,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":405.2,"restarts":7,"service":"harvester","state":"running","uptime_s":451},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.3,"restarts":8,"service":"lab-api","state":"running","uptime_s":2679},{"commit":null,"cpu_pct":117.82,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":128.6,"restarts":8,"service":"lab-sync","state":"running","uptime_s":2684},{"commit":null,"cpu_pct":117.19,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1416.2,"restarts":8,"service":"research","state":"running","uptime_s":2600},{"commit":"efc9857b8379","cpu_pct":23.6,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.0,"restarts":0,"service":"trader","state":"running","uptime_s":92367}],"cron":{"lab_ops":{"at":"2026-10-27T15:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T15:05:03+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-27T14:07:03+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.9},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":117,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T15:05:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4af29d38519a","bundle_pending":null,"lab_bundle":"4af29d38519a","last_ok":"2026-10-27T15:07:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
