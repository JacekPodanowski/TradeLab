# VPS · 2026-10-22 14:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16m · restarts 4 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 3d 22h · restarts 0 · CPU 5.8% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 20m · restarts 26 · CPU 0.3% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 3d 22h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 58m · restarts 12 · CPU 3.6% · mem 407 MiB of 1024 MiB (40%)
- **lab-api** running (healthy) · up 20m · restarts 4 · CPU 0.4% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 21m · restarts 4 · CPU 0.0% · mem 106 MiB of 256 MiB (41%)
- **research** running · up 20m · restarts 4 · CPU 0.0% · mem 206 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 4h 10m · restarts 0 · CPU 4.0% · mem 197 MiB of 512 MiB (38%)

## Disk
- data/: 6.28 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 23.2 of 95.8 GB used

## Checkout
- main @ 04b912d (code ed836c7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-22 14:31 UTC (0m ago) · HEAD last moved 10-22 14:26 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-22 14:31 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-22 14:30 UTC (1m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-22 14:07 UTC (25m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-22 14:31 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader b62da64ec84e · Lab b62da64ec84e · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-22 14:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-22T14:32:02+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"ed836c7","commit":"04b912d","head_moved":"2026-10-22T14:26:44+00:00","last_fetch":"2026-10-22T14:31:58+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":4,"service":"analyzer","state":"running","uptime_s":970},{"commit":null,"cpu_pct":5.82,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":338799},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.2,"restarts":26,"service":"dashboard","state":"running","uptime_s":1237},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":338799},{"commit":null,"cpu_pct":3.62,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":406.9,"restarts":12,"service":"harvester","state":"running","uptime_s":3517},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":62.5,"restarts":4,"service":"lab-api","state":"running","uptime_s":1235},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":105.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":1267},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":206.1,"restarts":4,"service":"research","state":"running","uptime_s":1227},{"commit":"efc9857b8379","cpu_pct":3.97,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.1,"restarts":0,"service":"trader","state":"running","uptime_s":15015}],"cron":{"lab_ops":{"at":"2026-10-22T14:31:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-22T14:30:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-22T14:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.28,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":23.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-22T14:31:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"b62da64ec84e","bundle_pending":null,"lab_bundle":"b62da64ec84e","last_ok":"2026-10-22T14:31:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
