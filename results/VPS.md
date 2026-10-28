# VPS · 2026-10-28 01:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1h 58m · restarts 9 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 9d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1h 59m · restarts 44 · CPU 0.9% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 9d 8h · restarts 0 · CPU 0.0% · mem 50 MiB of 128 MiB (39%)
- **harvester** running · up 1h 13m · restarts 3 · CPU 3.6% · mem 554 MiB of 1152 MiB (48%)
- **lab-api** running (healthy) · up 1h 59m · restarts 9 · CPU 0.4% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 1h 59m · restarts 9 · CPU 0.0% · mem 142 MiB of 256 MiB (56%)
- **research** running · up 1h 59m · restarts 9 · CPU 114.5% · mem 1830 MiB of 4096 MiB (45%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 4.8% · mem 209 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 33.6 of 95.8 GB used

## Checkout
- main @ 237293f (code 5b1d600) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-28 01:12 UTC (0m ago) · HEAD last moved 10-28 01:10 UTC (2m ago)
- lock files: none

## Code each service runs
- analyzer 5b1d600 · dashboard 5b1d600 · lab-api 5b1d600 · lab-sync 5b1d600 · research 5b1d600 · trader efc9857 · main's code 5b1d600

## Cron
- lab_ops: last 10-28 01:12 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 01:10 UTC (2m ago), exit 0, 2.4 s
- trader_autodeploy: last 10-28 01:07 UTC (6m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 01:12 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader e0f3ba5318fd · Lab e0f3ba5318fd · the same

## Research
- ON (default: default on) · queue 41 task(s), about 0.0 h · status 10-28 01:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T01:13:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5b1d600","commit":"237293f","head_moved":"2026-10-28T01:10:22+00:00","last_fetch":"2026-10-28T01:12:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5b1d600","dashboard":"5b1d600","lab-api":"5b1d600","lab-sync":"5b1d600","research":"5b1d600","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.0,"restarts":9,"service":"analyzer","state":"running","uptime_s":7123},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":809260},{"commit":null,"cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.9,"restarts":44,"service":"dashboard","state":"running","uptime_s":7184},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":50.2,"restarts":0,"service":"db","state":"running","uptime_s":809260},{"commit":null,"cpu_pct":3.59,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":553.8,"restarts":3,"service":"harvester","state":"running","uptime_s":4409},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":9,"service":"lab-api","state":"running","uptime_s":7180},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":142.3,"restarts":9,"service":"lab-sync","state":"running","uptime_s":7199},{"commit":null,"cpu_pct":114.52,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1829.9,"restarts":9,"service":"research","state":"running","uptime_s":7191},{"commit":"efc9857b8379","cpu_pct":4.84,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":208.8,"restarts":0,"service":"trader","state":"running","uptime_s":128726}],"cron":{"lab_ops":{"at":"2026-10-28T01:12:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T01:10:04+00:00","exit":0,"seconds":2.4},"trader_autodeploy":{"at":"2026-10-28T01:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":33.6},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":41,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T01:12:30+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e0f3ba5318fd","bundle_pending":null,"lab_bundle":"e0f3ba5318fd","last_ok":"2026-10-28T01:12:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
