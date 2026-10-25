# VPS · 2026-10-25 11:35 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 19m · restarts 10 · CPU 0.0% · mem 77 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 6d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9h 23m · restarts 32 · CPU 0.2% · mem 24 MiB of 256 MiB (9%)
- **db** running (healthy) · up 6d 19h · restarts 0 · CPU 0.0% · mem 26 MiB of 128 MiB (20%)
- **harvester** running · up 30m · restarts 78 · CPU 2.8% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 9h 23m · restarts 10 · CPU 0.2% · mem 19 MiB of 256 MiB (7%)
- **lab-sync** running · up 9h 23m · restarts 10 · CPU 0.0% · mem 130 MiB of 256 MiB (51%)
- **research** running · up 9h 22m · restarts 10 · CPU 0.0% · mem 423 MiB of 6144 MiB (7%)
- **trader** running (healthy) · up 3d 1h · restarts 0 · CPU 87.2% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.5 of 95.8 GB used

## Checkout
- main @ cfccb50 (code 2a3e73b) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-25 11:34 UTC (0m ago) · HEAD last moved 10-25 11:25 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 2a3e73b · dashboard 2a3e73b · lab-api 2a3e73b · lab-sync 2a3e73b · research 2a3e73b · trader efc9857 · main's code 2a3e73b

## Cron
- lab_ops: last 10-25 11:34 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-25 11:35 UTC (-1m ago), exit 0, 1.2 s
- trader_autodeploy: last 10-25 11:07 UTC (28m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 11:34 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 11:34 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T11:35:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"2a3e73b","commit":"cfccb50","head_moved":"2026-10-25T11:25:17+00:00","last_fetch":"2026-10-25T11:34:47+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"2a3e73b","dashboard":"2a3e73b","lab-api":"2a3e73b","lab-sync":"2a3e73b","research":"2a3e73b","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":76.9,"restarts":10,"service":"analyzer","state":"running","uptime_s":33544},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":587377},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":24.3,"restarts":32,"service":"dashboard","state":"running","uptime_s":33832},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":26.2,"restarts":0,"service":"db","state":"running","uptime_s":587377},{"commit":null,"cpu_pct":2.78,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":388.4,"restarts":78,"service":"harvester","state":"running","uptime_s":1804},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":19.1,"restarts":10,"service":"lab-api","state":"running","uptime_s":33822},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":129.5,"restarts":10,"service":"lab-sync","state":"running","uptime_s":33839},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":423.2,"restarts":10,"service":"research","state":"running","uptime_s":33775},{"commit":"efc9857b8379","cpu_pct":87.17,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":211.3,"restarts":0,"service":"trader","state":"running","uptime_s":263593}],"cron":{"lab_ops":{"at":"2026-10-25T11:34:01+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-25T11:35:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-10-25T11:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T11:34:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T11:34:45+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
