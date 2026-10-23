# VPS · 2026-10-23 11:59 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21h 43m · restarts 4 · CPU 0.0% · mem 166 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 4d 19h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 21h 47m · restarts 26 · CPU 0.3% · mem 20 MiB of 256 MiB (8%)
- **db** running (healthy) · up 4d 19h · restarts 0 · CPU 0.0% · mem 34 MiB of 128 MiB (26%)
- **harvester** running · up 2h 9m · restarts 20 · CPU 3.5% · mem 386 MiB of 1024 MiB (38%)
- **lab-api** running (healthy) · up 21h 47m · restarts 4 · CPU 0.4% · mem 16 MiB of 256 MiB (6%)
- **lab-sync** running · up 21h 48m · restarts 4 · CPU 41.8% · mem 141 MiB of 256 MiB (55%)
- **research** running · up 21h 47m · restarts 4 · CPU 12.0% · mem 586 MiB of 6144 MiB (10%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 38.2% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.3 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 24.3 of 95.8 GB used

## Checkout
- main @ 0529009 (code ed836c7) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-23 11:59 UTC (-1m ago) · HEAD last moved 10-23 11:44 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer ed836c7 · dashboard ed836c7 · lab-api ed836c7 · lab-sync ed836c7 · research ed836c7 · trader efc9857 · main's code ed836c7

## Cron
- lab_ops: last 10-23 11:58 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-23 11:55 UTC (3m ago), exit 0, 2.5 s
- trader_autodeploy: last 10-23 11:07 UTC (52m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-23 11:58 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 3e87d3a7c8fa · Lab 3e87d3a7c8fa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-23 11:59 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-23T11:59:02+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"ed836c7","commit":"0529009","head_moved":"2026-10-23T11:44:18+00:00","last_fetch":"2026-10-23T11:59:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"ed836c7","dashboard":"ed836c7","lab-api":"ed836c7","lab-sync":"ed836c7","research":"ed836c7","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":165.7,"restarts":4,"service":"analyzer","state":"running","uptime_s":78189},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":416018},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":20.3,"restarts":26,"service":"dashboard","state":"running","uptime_s":78456},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":33.9,"restarts":0,"service":"db","state":"running","uptime_s":416018},{"commit":null,"cpu_pct":3.54,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":386.4,"restarts":20,"service":"harvester","state":"running","uptime_s":7752},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":15.7,"restarts":4,"service":"lab-api","state":"running","uptime_s":78454},{"commit":null,"cpu_pct":41.77,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":141.0,"restarts":4,"service":"lab-sync","state":"running","uptime_s":78487},{"commit":null,"cpu_pct":12.0,"exit_code":0,"health":null,"limit_mib":6144,"mem_mib":586.5,"restarts":4,"service":"research","state":"running","uptime_s":78446},{"commit":"efc9857b8379","cpu_pct":38.23,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.3,"restarts":0,"service":"trader","state":"running","uptime_s":92234}],"cron":{"lab_ops":{"at":"2026-10-23T11:58:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-23T11:55:03+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-10-23T11:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.3,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":24.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-23T11:59:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"3e87d3a7c8fa","bundle_pending":null,"lab_bundle":"3e87d3a7c8fa","last_ok":"2026-10-23T11:58:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
