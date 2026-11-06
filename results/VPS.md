# VPS · 2026-11-06 04:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 11h · restarts 2 · CPU 0.0% · mem 270 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 12h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4d 11h · restarts 53 · CPU 17.6% · mem 28 MiB of 256 MiB (11%)
- **db** running (healthy) · up 18d 12h · restarts 0 · CPU 0.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 8h 17m · restarts 25 · CPU 2.7% · mem 567 MiB of 1152 MiB (49%)
- **lab-api** running (healthy) · up 4d 11h · restarts 2 · CPU 2.8% · mem 17 MiB of 192 MiB (9%)
- **lab-sync** running · up 4d 11h · restarts 2 · CPU 0.0% · mem 344 MiB of 512 MiB (67%)
- **research** running · up 4d 11h · restarts 2 · CPU 103.4% · mem 1984 MiB of 4096 MiB (48%)
- **trader** running (healthy) · up 4d 12h · restarts 0 · CPU 3.4% · mem 208 MiB of 512 MiB (41%)

## Disk
- data/: 6.78 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.9 of 95.8 GB used

## Checkout
- main @ 76beefa (code 5dc714a) · behind main 0 (as of the last fetch) · 7 changed tracked file(s)
- last fetch 11-06 04:33 UTC (0m ago) · HEAD last moved 11-06 04:26 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 04:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-06 04:30 UTC (3m ago), exit 0, 2.0 s
- trader_autodeploy: last 11-06 04:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 04:33 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 4ef11adf8f90 · Lab 4ef11adf8f90 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 04:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-06T04:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":7,"code_commit":"5dc714a","commit":"76beefa","head_moved":"2026-11-06T04:26:34+00:00","last_fetch":"2026-11-06T04:33:55+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":270.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":388376},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1598920},{"commit":null,"cpu_pct":17.64,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":27.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":388395},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.9,"restarts":0,"service":"db","state":"running","uptime_s":1598920},{"commit":null,"cpu_pct":2.69,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":566.9,"restarts":25,"service":"harvester","state":"running","uptime_s":29846},{"commit":null,"cpu_pct":2.83,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":17.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":388429},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":344.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":388393},{"commit":null,"cpu_pct":103.39,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1984.5,"restarts":2,"service":"research","state":"running","uptime_s":388365},{"commit":"efc9857b8379","cpu_pct":3.39,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":207.9,"restarts":0,"service":"trader","state":"running","uptime_s":389586}],"cron":{"lab_ops":{"at":"2026-11-06T04:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-06T04:30:04+00:00","exit":0,"seconds":2.0},"trader_autodeploy":{"at":"2026-11-06T04:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.78,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.9},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T04:33:24+00:00"},"trader":{"broker_connected":true,"bundle_applied":"4ef11adf8f90","bundle_pending":null,"lab_bundle":"4ef11adf8f90","last_ok":"2026-11-06T04:33:53+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
