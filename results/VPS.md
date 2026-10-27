# VPS · 2026-10-27 16:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 8m · restarts 8 · CPU 0.0% · mem 76 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 12m · restarts 43 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 0h · restarts 0 · CPU 13.5% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 13m · restarts 9 · CPU 8.2% · mem 380 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 2h 12m · restarts 8 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 2h 12m · restarts 8 · CPU 0.4% · mem 123 MiB of 256 MiB (48%)
- **research** running · up 2h 11m · restarts 8 · CPU 0.0% · mem 709 MiB of 4096 MiB (17%)
- **trader** running (healthy) · up 1d 3h · restarts 0 · CPU 104.3% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.9 of 95.8 GB used

## Checkout
- main @ 4683b5b (code 647d902) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-27 16:34 UTC (0m ago) · HEAD last moved 10-27 16:29 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 647d902 · dashboard 647d902 · lab-api 647d902 · lab-sync 647d902 · research 647d902 · trader efc9857 · main's code 647d902

## Cron
- lab_ops: last 10-27 16:34 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 16:35 UTC (0m ago), exit 0, 3.1 s
- trader_autodeploy: last 10-27 16:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 16:34 UTC (0m ago)) · broker connected · 17 position(s), 0 order(s)
- bundle: Trader 4af29d38519a · Lab 4af29d38519a · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 16:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T16:35:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"647d902","commit":"4683b5b","head_moved":"2026-10-27T16:29:00+00:00","last_fetch":"2026-10-27T16:34:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"647d902","dashboard":"647d902","lab-api":"647d902","lab-sync":"647d902","research":"647d902","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.1,"restarts":8,"service":"analyzer","state":"running","uptime_s":7726},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":778180},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.7,"restarts":43,"service":"dashboard","state":"running","uptime_s":7963},{"commit":null,"cpu_pct":13.5,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":778180},{"commit":null,"cpu_pct":8.18,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":380.5,"restarts":9,"service":"harvester","state":"running","uptime_s":798},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.0,"restarts":8,"service":"lab-api","state":"running","uptime_s":7958},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":123.0,"restarts":8,"service":"lab-sync","state":"running","uptime_s":7963},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":708.7,"restarts":8,"service":"research","state":"running","uptime_s":7879},{"commit":"efc9857b8379","cpu_pct":104.34,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":209.1,"restarts":0,"service":"trader","state":"running","uptime_s":97646}],"cron":{"lab_ops":{"at":"2026-10-27T16:34:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T16:35:04+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-10-27T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.9},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T16:34:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4af29d38519a","bundle_pending":null,"lab_bundle":"4af29d38519a","last_ok":"2026-10-27T16:34:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":17,"role":"primary"}}
```
