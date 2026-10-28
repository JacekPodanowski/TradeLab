# VPS · 2026-10-28 11:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 25m · restarts 14 · CPU 0.0% · mem 71 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 26m · restarts 49 · CPU 0.9% · mem 98 MiB of 256 MiB (38%)
- **db** running (healthy) · up 9d 19h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 1h 6m · restarts 3 · CPU 4.7% · mem 426 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 1h 26m · restarts 14 · CPU 0.2% · mem 46 MiB of 192 MiB (24%)
- **lab-sync** running · up 1h 27m · restarts 14 · CPU 26.8% · mem 144 MiB of 256 MiB (56%)
- **research** running · up 1h 26m · restarts 14 · CPU 96.0% · mem 1378 MiB of 4096 MiB (34%)
- **trader** running (healthy) · up 1d 22h · restarts 0 · CPU 5.5% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.44 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 31.0 of 95.8 GB used

## Checkout
- main @ a2bb23a (code 28893fa) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-28 11:46 UTC (0m ago) · HEAD last moved 10-28 11:38 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 28893fa · dashboard 28893fa · lab-api 28893fa · lab-sync 28893fa · research 28893fa · trader efc9857 · main's code 28893fa

## Cron
- lab_ops: last 10-28 11:46 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 11:45 UTC (2m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-28 11:07 UTC (39m ago), exit 0, 5.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 11:47 UTC (-1m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader b0a599cf732e · Lab b0a599cf732e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-28 11:46 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T11:47:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"28893fa","commit":"a2bb23a","head_moved":"2026-10-28T11:38:41+00:00","last_fetch":"2026-10-28T11:46:07+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"28893fa","dashboard":"28893fa","lab-api":"28893fa","lab-sync":"28893fa","research":"28893fa","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":71.4,"restarts":14,"service":"analyzer","state":"running","uptime_s":5153},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":847301},{"commit":null,"cpu_pct":0.89,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":98.1,"restarts":49,"service":"dashboard","state":"running","uptime_s":5202},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.2,"restarts":0,"service":"db","state":"running","uptime_s":847301},{"commit":null,"cpu_pct":4.7,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":426.0,"restarts":3,"service":"harvester","state":"running","uptime_s":3994},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":45.5,"restarts":14,"service":"lab-api","state":"running","uptime_s":5186},{"commit":null,"cpu_pct":26.77,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":144.4,"restarts":14,"service":"lab-sync","state":"running","uptime_s":5234},{"commit":null,"cpu_pct":96.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1378.3,"restarts":14,"service":"research","state":"running","uptime_s":5201},{"commit":"efc9857b8379","cpu_pct":5.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.8,"restarts":0,"service":"trader","state":"running","uptime_s":166767}],"cron":{"lab_ops":{"at":"2026-10-28T11:46:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T11:45:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-28T11:07:08+00:00","exit":0,"seconds":5.8}},"disk":{"data_gb":6.44,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":31.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T11:46:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b0a599cf732e","bundle_pending":null,"lab_bundle":"b0a599cf732e","last_ok":"2026-10-28T11:47:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
