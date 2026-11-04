# VPS · 2026-11-04 02:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 10h · restarts 2 · CPU 0.0% · mem 227 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 10h · restarts 53 · CPU 0.2% · mem 95 MiB of 256 MiB (37%)
- **db** running (healthy) · up 16d 10h · restarts 0 · CPU 0.0% · mem 39 MiB of 128 MiB (31%)
- **harvester** running · up 8h 8m · restarts 23 · CPU 3.7% · mem 457 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 2d 10h · restarts 2 · CPU 0.4% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 2d 10h · restarts 2 · CPU 37.2% · mem 233 MiB of 512 MiB (46%)
- **research** running · up 2d 10h · restarts 2 · CPU 251.9% · mem 1532 MiB of 4096 MiB (37%)
- **trader** running (healthy) · up 2d 10h · restarts 0 · CPU 3.5% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.62 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 47.0 of 95.8 GB used

## Checkout
- main @ fd90fa0 (code 5dc714a) · behind main 0 (as of the last fetch) · 15 changed tracked file(s)
- last fetch 11-04 02:52 UTC (1m ago) · HEAD last moved 11-04 02:42 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 02:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 02:50 UTC (4m ago), exit 0, 2.3 s
- trader_autodeploy: last 11-04 02:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 02:54 UTC (-1m ago)) · broker connected · 5 position(s), 0 order(s)
- bundle: Trader 78206d8450d1 · Lab 78206d8450d1 · the same

## Research
- ON (default: default on) · queue 4 task(s), about 0.0 h · status 11-04 02:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T02:54:04+00:00","checkout":{"behind":0,"branch":"main","changed":15,"code_commit":"5dc714a","commit":"fd90fa0","head_moved":"2026-11-04T02:42:33+00:00","last_fetch":"2026-11-04T02:52:05+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":227.3,"restarts":2,"service":"analyzer","state":"running","uptime_s":209577},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1420120},{"commit":null,"cpu_pct":0.2,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":94.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":209596},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":39.1,"restarts":0,"service":"db","state":"running","uptime_s":1420120},{"commit":null,"cpu_pct":3.67,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":457.3,"restarts":23,"service":"harvester","state":"running","uptime_s":29294},{"commit":null,"cpu_pct":0.39,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.7,"restarts":2,"service":"lab-api","state":"running","uptime_s":209629},{"commit":null,"cpu_pct":37.25,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":233.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":209593},{"commit":null,"cpu_pct":251.89,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1531.9,"restarts":2,"service":"research","state":"running","uptime_s":209565},{"commit":"efc9857b8379","cpu_pct":3.47,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.2,"restarts":0,"service":"trader","state":"running","uptime_s":210786}],"cron":{"lab_ops":{"at":"2026-11-04T02:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T02:50:04+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-11-04T02:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.62,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":47.0},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":4,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T02:54:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"78206d8450d1","bundle_pending":null,"lab_bundle":"78206d8450d1","last_ok":"2026-11-04T02:54:07+00:00","mode":"<hidden>","online":true,"orders":0,"positions":5,"role":"primary"}}
```
