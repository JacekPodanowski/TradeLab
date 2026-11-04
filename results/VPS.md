# VPS · 2026-11-04 13:31 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 20h · restarts 2 · CPU 0.0% · mem 230 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 16d 21h · restarts 0 · CPU 8.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 20h · restarts 53 · CPU 7.2% · mem 76 MiB of 256 MiB (30%)
- **db** running (healthy) · up 16d 21h · restarts 0 · CPU 0.0% · mem 40 MiB of 128 MiB (32%)
- **harvester** running · up 18h 45m · restarts 23 · CPU 41.6% · mem 516 MiB of 1152 MiB (45%)
- **lab-api** running (healthy) · up 2d 20h · restarts 2 · CPU 0.7% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 2d 20h · restarts 2 · CPU 0.0% · mem 267 MiB of 512 MiB (52%)
- **research** running · up 2d 20h · restarts 2 · CPU 141.2% · mem 1080 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 2d 21h · restarts 0 · CPU 19.9% · mem 192 MiB of 512 MiB (38%)

## Disk
- data/: 6.69 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 48.3 of 95.8 GB used

## Checkout
- main @ fcc8bd8 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-04 13:30 UTC (0m ago) · HEAD last moved 11-04 13:22 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-04 13:30 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-04 13:30 UTC (1m ago), exit 0, 1.8 s
- trader_autodeploy: last 11-04 13:07 UTC (24m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-04 13:30 UTC (0m ago)) · broker connected · 7 position(s), 0 order(s)
- bundle: Trader 981b8f4cdb1f · Lab 981b8f4cdb1f · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-04 13:29 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-03 18:45:48 UTC (1×): `2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th`
- tradelab-lab-sync: 2026-11-04 02:53:07 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-04T13:31:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"fcc8bd8","head_moved":"2026-11-04T13:22:41+00:00","last_fetch":"2026-11-04T13:30:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":230.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":247797},{"commit":null,"cpu_pct":7.95,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1458341},{"commit":null,"cpu_pct":7.19,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":75.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":247816},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":40.5,"restarts":0,"service":"db","state":"running","uptime_s":1458341},{"commit":null,"cpu_pct":41.59,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":516.2,"restarts":23,"service":"harvester","state":"running","uptime_s":67514},{"commit":null,"cpu_pct":0.74,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.8,"restarts":2,"service":"lab-api","state":"running","uptime_s":247850},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":267.2,"restarts":2,"service":"lab-sync","state":"running","uptime_s":247814},{"commit":null,"cpu_pct":141.15,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1080.3,"restarts":2,"service":"research","state":"running","uptime_s":247786},{"commit":"efc9857b8379","cpu_pct":19.88,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.2,"restarts":0,"service":"trader","state":"running","uptime_s":249007}],"cron":{"lab_ops":{"at":"2026-11-04T13:30:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-04T13:30:03+00:00","exit":0,"seconds":1.8},"trader_autodeploy":{"at":"2026-11-04T13:07:03+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.69,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":48.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-03 18:45:48","line":"2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts th"},"tradelab-lab-sync":{"count":1,"last":"2026-11-04 02:53:07","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-04T13:29:22+00:00"},"trader":{"broker_connected":true,"bundle_applied":"981b8f4cdb1f","bundle_pending":null,"lab_bundle":"981b8f4cdb1f","last_ok":"2026-11-04T13:30:08+00:00","mode":"<hidden>","online":true,"orders":0,"positions":7,"role":"primary"}}
```
