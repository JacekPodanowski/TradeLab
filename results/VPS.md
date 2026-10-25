# VPS · 2026-10-25 14:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 11h 57m · restarts 10 · CPU 0.0% · mem 84 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 12h 1m · restarts 32 · CPU 0.3% · mem 22 MiB of 256 MiB (9%)
- **db** running (healthy) · up 6d 21h · restarts 0 · CPU 3.5% · mem 27 MiB of 128 MiB (21%)
- **harvester** running · up 23m · restarts 82 · CPU 0.0% · mem 13 MiB of 1152 MiB (1%)
- **lab-api** running (healthy) · up 12h 1m · restarts 10 · CPU 0.3% · mem 19 MiB of 256 MiB (8%)
- **lab-sync** running · up 12h 2m · restarts 10 · CPU 0.0% · mem 131 MiB of 256 MiB (51%)
- **research** running · up 12h 0m · restarts 10 · CPU 0.0% · mem 573 MiB of 6144 MiB (9%)
- **trader** running (healthy) · up 3d 3h · restarts 0 · CPU 0.9% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.5 of 95.8 GB used

## Checkout
- main @ 8967f97 (code 2a3e73b) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-25 14:12 UTC (0m ago) · HEAD last moved 10-25 14:03 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 14:12 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 14:10 UTC (3m ago), exit 0, 1.5 s
- trader_autodeploy: last 10-25 14:07 UTC (6m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 14:12 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 14:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T14:13:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2a3e73b","commit":"8967f97","head_moved":"2026-10-25T14:03:28+00:00","last_fetch":"2026-10-25T14:12:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":83.8,"restarts":10,"service":"analyzer","state":"running","uptime_s":43027},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":596860},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":22.3,"restarts":32,"service":"dashboard","state":"running","uptime_s":43315},{"commit":null,"cpu_pct":3.46,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.9,"restarts":0,"service":"db","state":"running","uptime_s":596860},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":12.9,"restarts":82,"service":"harvester","state":"running","uptime_s":1432},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.2,"restarts":10,"service":"lab-api","state":"running","uptime_s":43305},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":130.8,"restarts":10,"service":"lab-sync","state":"running","uptime_s":43321},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":572.9,"restarts":10,"service":"research","state":"running","uptime_s":43257},{"commit":"efc9857b8379","cpu_pct":0.87,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.8,"restarts":0,"service":"trader","state":"running","uptime_s":273076}],"cron":{"lab_ops":{"at":"2026-10-25T14:12:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T14:10:02+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-10-25T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T14:12:36+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T14:12:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
