# VPS · 2026-11-04 03:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 10h · restarts 2 · CPU 0.0% · mem 227 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 10h · restarts 53 · CPU 0.4% · mem 92 MiB of 256 MiB (36%)
- **db** running (healthy) · up 16d 11h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (31%)
- **harvester** running · up 8h 52m · restarts 23 · CPU 5.1% · mem 483 MiB of 1152 MiB (42%)
- **lab-api** running (healthy) · up 2d 10h · restarts 2 · CPU 0.7% · mem 19 MiB of 192 MiB (10%)
- **lab-sync** running · up 2d 10h · restarts 2 · CPU 0.1% · mem 264 MiB of 512 MiB (52%)
- **research** running · up 2d 10h · restarts 2 · CPU 0.2% · mem 1756 MiB of 4096 MiB (43%)
- **trader** running (healthy) · up 2d 11h · restarts 0 · CPU 5.2% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.67 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.0 of 95.8 GB used

## Checkout
- main @ 58e38bc (code 5dc714a) · behind main 0 (as of the last fetch) · 12 changed tracked file(s)
- last fetch 11-04 03:37 UTC (0m ago) · HEAD last moved 11-04 03:29 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 03:37 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-04 03:35 UTC (3m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-04 03:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 03:37 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader f8a8d98a77c1 · Lab f8a8d98a77c1 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 03:38 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T03:38:03+00:00","checkout":{"behind":0,"branch":"main","changed":12,"code_commit":"5dc714a","commit":"58e38bc","head_moved":"2026-11-04T03:29:16+00:00","last_fetch":"2026-11-04T03:37:43+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":227.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":212216},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1422760},{"commit":null,"cpu_pct":0.37,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":91.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":212235},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.0,"restarts":0,"service":"db","state":"running","uptime_s":1422760},{"commit":null,"cpu_pct":5.07,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":483.1,"restarts":23,"service":"harvester","state":"running","uptime_s":31933},{"commit":null,"cpu_pct":0.74,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":212269},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":264.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":212233},{"commit":null,"cpu_pct":0.17,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1756.2,"restarts":2,"service":"research","state":"running","uptime_s":212204},{"commit":"efc9857b8379","cpu_pct":5.2,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.6,"restarts":0,"service":"trader","state":"running","uptime_s":213426}],"cron":{"lab_ops":{"at":"2026-11-04T03:37:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-04T03:35:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-04T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.67,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.0},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T03:38:00+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f8a8d98a77c1","bundle_pending":null,"lab_bundle":"f8a8d98a77c1","last_ok":"2026-11-04T03:37:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
