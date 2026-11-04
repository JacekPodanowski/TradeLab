# VPS · 2026-11-04 18:50 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 3d 2h · restarts 2 · CPU 0.0% · mem 231 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 17d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 3d 2h · restarts 53 · CPU 0.3% · mem 77 MiB of 256 MiB (30%)
- **db** running (healthy) · up 17d 2h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 1d 0h · restarts 23 · CPU 4.0% · mem 508 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 3d 2h · restarts 2 · CPU 0.3% · mem 14 MiB of 192 MiB (7%)
- **lab-sync** running · up 3d 2h · restarts 2 · CPU 0.0% · mem 286 MiB of 512 MiB (56%)
- **research** running · up 3d 2h · restarts 2 · CPU 0.0% · mem 1101 MiB of 4096 MiB (27%)
- **trader** running (healthy) · up 3d 2h · restarts 0 · CPU 3.3% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.5 of 95.8 GB used

## Checkout
- main @ 45505e4 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-04 18:49 UTC (0m ago) · HEAD last moved 11-04 18:37 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 18:49 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 18:50 UTC (0m ago), exit 0, 3.4 s
- trader_autodeploy: last 11-04 18:07 UTC (43m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 18:49 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 18:49 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T18:50:04+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"45505e4","head_moved":"2026-11-04T18:37:13+00:00","last_fetch":"2026-11-04T18:49:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":231.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":266938},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1477481},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":77.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":266957},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.0,"restarts":0,"service":"db","state":"running","uptime_s":1477481},{"commit":null,"cpu_pct":3.99,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":508.5,"restarts":23,"service":"harvester","state":"running","uptime_s":86654},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":14.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":266990},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":285.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":266954},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1100.8,"restarts":2,"service":"research","state":"running","uptime_s":266926},{"commit":"efc9857b8379","cpu_pct":3.34,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.8,"restarts":0,"service":"trader","state":"running","uptime_s":268147}],"cron":{"lab_ops":{"at":"2026-11-04T18:49:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T18:50:04+00:00","exit":0,"seconds":3.4},"trader_autodeploy":{"at":"2026-11-04T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.5},"errors":{"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T18:49:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T18:49:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
