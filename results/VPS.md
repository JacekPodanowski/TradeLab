# VPS · 2026-11-06 00:54 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 8h · restarts 2 · CPU 0.0% · mem 271 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4d 8h · restarts 53 · CPU 27.7% · mem 27 MiB of 256 MiB (11%)
- **db** running (healthy) · up 18d 8h · restarts 0 · CPU 2.0% · mem 45 MiB of 128 MiB (35%)
- **harvester** running · up 4h 37m · restarts 25 · CPU 4.1% · mem 509 MiB of 1152 MiB (44%)
- **lab-api** running (healthy) · up 4d 8h · restarts 2 · CPU 0.2% · mem 18 MiB of 192 MiB (9%)
- **lab-sync** running · up 4d 8h · restarts 2 · CPU 0.0% · mem 337 MiB of 512 MiB (66%)
- **research** running · up 4d 8h · restarts 2 · CPU 0.0% · mem 2217 MiB of 4096 MiB (54%)
- **trader** running (healthy) · up 4d 8h · restarts 0 · CPU 4.0% · mem 211 MiB of 512 MiB (41%)

## Disk
- data/: 6.75 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.8 of 95.8 GB used

## Checkout
- main @ db2e34c (code 5dc714a) · behind main 0 (as of the last fetch) · 10 changed tracked file(s)
- last fetch 11-06 00:53 UTC (0m ago) · HEAD last moved 11-06 00:46 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 00:53 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-06 00:50 UTC (4m ago), exit 0, 1.4 s
- trader_autodeploy: last 11-06 00:07 UTC (47m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 00:53 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 44c24bbf00ac · Lab 44c24bbf00ac · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 00:53 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-06T00:54:04+00:00","checkout":{"behind":0,"branch":"main","changed":10,"code_commit":"5dc714a","commit":"db2e34c","head_moved":"2026-11-06T00:46:08+00:00","last_fetch":"2026-11-06T00:53:30+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":270.7,"restarts":2,"service":"analyzer","state":"running","uptime_s":375178},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1585721},{"commit":null,"cpu_pct":27.71,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":27.1,"restarts":53,"service":"dashboard","state":"running","uptime_s":375197},{"commit":null,"cpu_pct":1.98,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.2,"restarts":0,"service":"db","state":"running","uptime_s":1585721},{"commit":null,"cpu_pct":4.1,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":508.6,"restarts":25,"service":"harvester","state":"running","uptime_s":16647},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":18.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":375230},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":336.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":375194},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2217.0,"restarts":2,"service":"research","state":"running","uptime_s":375166},{"commit":"efc9857b8379","cpu_pct":4.01,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":210.6,"restarts":0,"service":"trader","state":"running","uptime_s":376387}],"cron":{"lab_ops":{"at":"2026-11-06T00:53:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-06T00:50:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-11-06T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.75,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.8},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T00:53:38+00:00"},"trader":{"broker_connected":true,"bundle_applied":"44c24bbf00ac","bundle_pending":null,"lab_bundle":"44c24bbf00ac","last_ok":"2026-11-06T00:53:28+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
