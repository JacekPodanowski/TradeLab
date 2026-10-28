# VPS · 2026-10-28 11:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 41m · restarts 14 · CPU 0.0% · mem 39 MiB of 3008 MiB (1%)
- **autoheal** running (healthy) · up 9d 18h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (3%)
- **dashboard** running (healthy) · up 42m · restarts 49 · CPU 21.4% · mem 64 MiB of 256 MiB (25%)
- **db** running (healthy) · up 9d 18h · restarts 0 · CPU 0.0% · mem 29 MiB of 128 MiB (22%)
- **harvester** running · up 22m · restarts 3 · CPU 3.0% · mem 465 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 42m · restarts 14 · CPU 0.8% · mem 50 MiB of 192 MiB (26%)
- **lab-sync** running · up 43m · restarts 14 · CPU 0.0% · mem 109 MiB of 256 MiB (43%)
- **research** running · up 42m · restarts 14 · CPU 121.1% · mem 1607 MiB of 4096 MiB (39%)
- **trader** running (healthy) · up 1d 21h · restarts 0 · CPU 4.0% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 36.2 of 95.8 GB used

## Checkout
- main @ 4e489ab (code 28893fa) · behind main 0 (as of the last fetch) · 6 changed tracked file(s)
- last fetch 10-28 11:02 UTC (0m ago) · HEAD last moved 10-28 10:51 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 11:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 11:00 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-28 10:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 11:02 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader b0a599cf732e · Lab b0a599cf732e · the same

## Research
- ON (default: default on) · queue 139 task(s), about 0.1 h · status 10-28 11:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T11:03:04+00:00","checkout":{"behind":0,"branch":"main","changed":6,"code_commit":"28893fa","commit":"4e489ab","head_moved":"2026-10-28T10:51:50+00:00","last_fetch":"2026-10-28T11:02:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":38.7,"restarts":14,"service":"analyzer","state":"running","uptime_s":2513},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.8,"restarts":0,"service":"autoheal","state":"running","uptime_s":844661},{"commit":null,"cpu_pct":21.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":64.5,"restarts":49,"service":"dashboard","state":"running","uptime_s":2562},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":28.6,"restarts":0,"service":"db","state":"running","uptime_s":844661},{"commit":null,"cpu_pct":3.03,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":465.2,"restarts":3,"service":"harvester","state":"running","uptime_s":1354},{"commit":null,"cpu_pct":0.76,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":50.3,"restarts":14,"service":"lab-api","state":"running","uptime_s":2546},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":109.1,"restarts":14,"service":"lab-sync","state":"running","uptime_s":2594},{"commit":null,"cpu_pct":121.08,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1606.7,"restarts":14,"service":"research","state":"running","uptime_s":2561},{"commit":"efc9857b8379","cpu_pct":4.0,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.5,"restarts":0,"service":"trader","state":"running","uptime_s":164127}],"cron":{"lab_ops":{"at":"2026-10-28T11:02:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T11:00:04+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-28T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":36.2},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":139,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T11:02:28+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b0a599cf732e","bundle_pending":null,"lab_bundle":"b0a599cf732e","last_ok":"2026-10-28T11:02:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
