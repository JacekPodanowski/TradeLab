# VPS · 2026-10-25 14:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 43m · restarts 11 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 6d 22h · restarts 0 · CPU 4.2% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 43m · restarts 33 · CPU 0.2% · mem 67 MiB of 256 MiB (26%)
- **db** running (healthy) · up 6d 22h · restarts 0 · CPU 0.0% · mem 25 MiB of 128 MiB (20%)
- **harvester** running · up 28m · restarts 83 · CPU 1.9% · mem 386 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 43m · restarts 11 · CPU 0.4% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 43m · restarts 11 · CPU 0.0% · mem 114 MiB of 256 MiB (45%)
- **research** running · up 43m · restarts 11 · CPU 0.1% · mem 190 MiB of 6144 MiB (3%)
- **trader** running (healthy) · up 3d 4h · restarts 0 · CPU 1.0% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.34 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 26.5 of 95.8 GB used

## Checkout
- main @ f6c0301 (code 47250a8) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 10-25 14:58 UTC (0m ago) · HEAD last moved 10-25 14:46 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 47250a8 · dashboard 47250a8 · lab-api 47250a8 · lab-sync 47250a8 · research 47250a8 · trader efc9857 · main's code 47250a8

## Cron
- lab_ops: last 10-25 14:58 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-25 14:55 UTC (3m ago), exit 0, 2.6 s
- trader_autodeploy: last 10-25 14:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-25 14:58 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 4e5e26714335 · Lab 4e5e26714335 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-25 14:59 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-25T14:59:02+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"47250a8","commit":"f6c0301","head_moved":"2026-10-25T14:46:52+00:00","last_fetch":"2026-10-25T14:58:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"47250a8","dashboard":"47250a8","lab-api":"47250a8","lab-sync":"47250a8","research":"47250a8","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":47.6,"restarts":11,"service":"analyzer","state":"running","uptime_s":2589},{"commit":null,"cpu_pct":4.19,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":8.0,"restarts":0,"service":"autoheal","state":"running","uptime_s":599619},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":66.8,"restarts":33,"service":"dashboard","state":"running","uptime_s":2594},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":599619},{"commit":null,"cpu_pct":1.88,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":386.1,"restarts":83,"service":"harvester","state":"running","uptime_s":1728},{"commit":null,"cpu_pct":0.36,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.6,"restarts":11,"service":"lab-api","state":"running","uptime_s":2586},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":114.4,"restarts":11,"service":"lab-sync","state":"running","uptime_s":2636},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":189.9,"restarts":11,"service":"research","state":"running","uptime_s":2620},{"commit":"efc9857b8379","cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.7,"restarts":0,"service":"trader","state":"running","uptime_s":275835}],"cron":{"lab_ops":{"at":"2026-10-25T14:58:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-25T14:55:04+00:00","exit":0,"seconds":2.6},"trader_autodeploy":{"at":"2026-10-25T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.34,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":26.5},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-25T14:59:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4e5e26714335","bundle_pending":null,"lab_bundle":"4e5e26714335","last_ok":"2026-10-25T14:58:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
