# VPS · 2026-11-04 03:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 10h · restarts 2 · CPU 0.0% · mem 227 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 10h · restarts 53 · CPU 0.2% · mem 95 MiB of 256 MiB (37%)
- **db** running (healthy) · up 16d 10h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 8h 19m · restarts 23 · CPU 4.8% · mem 496 MiB of 1152 MiB (43%)
- **lab-api** running (healthy) · up 2d 10h · restarts 2 · CPU 0.2% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 2d 10h · restarts 2 · CPU 0.1% · mem 234 MiB of 512 MiB (46%)
- **research** running · up 2d 10h · restarts 2 · CPU 402.2% · mem 2087 MiB of 4096 MiB (51%)
- **trader** running (healthy) · up 2d 10h · restarts 0 · CPU 6.0% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.62 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 47.5 of 95.8 GB used

## Checkout
- main @ 8ad1509 (code 5dc714a) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-04 03:04 UTC (0m ago) · HEAD last moved 11-04 02:58 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 03:04 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 03:05 UTC (0m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-04 02:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 03:04 UTC (0m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 07496750e773 · Lab 07496750e773 · the same

## Research
- ON (default: default on) · queue 5 task(s), about 0.0 h · status 11-04 03:05 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T03:05:04+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"5dc714a","commit":"8ad1509","head_moved":"2026-11-04T02:58:21+00:00","last_fetch":"2026-11-04T03:04:42+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":227.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":210237},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1420781},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":210256},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.1,"restarts":0,"service":"db","state":"running","uptime_s":1420781},{"commit":null,"cpu_pct":4.76,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":496.4,"restarts":23,"service":"harvester","state":"running","uptime_s":29954},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":210289},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":233.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":210253},{"commit":null,"cpu_pct":402.23,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2086.9,"restarts":2,"service":"research","state":"running","uptime_s":210225},{"commit":"efc9857b8379","cpu_pct":5.96,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.5,"restarts":0,"service":"trader","state":"running","uptime_s":211446}],"cron":{"lab_ops":{"at":"2026-11-04T03:04:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T03:05:04+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-04T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.62,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":47.5},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":5,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T03:05:06+00:00"},"trader":{"broker_connected":true,"bundle_applied":"07496750e773","bundle_pending":null,"lab_bundle":"07496750e773","last_ok":"2026-11-04T03:04:40+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
