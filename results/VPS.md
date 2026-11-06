# VPS · 2026-11-06 03:28 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 10h · restarts 2 · CPU 0.0% · mem 268 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 11h · restarts 0 · CPU 6.4% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4d 10h · restarts 53 · CPU 1.9% · mem 22 MiB of 256 MiB (9%)
- **db** running (healthy) · up 18d 11h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (34%)
- **harvester** running · up 7h 11m · restarts 25 · CPU 36.6% · mem 586 MiB of 1152 MiB (51%)
- **lab-api** running (healthy) · up 4d 10h · restarts 2 · CPU 0.6% · mem 13 MiB of 192 MiB (7%)
- **lab-sync** running · up 4d 10h · restarts 2 · CPU 0.0% · mem 338 MiB of 512 MiB (66%)
- **research** running · up 4d 10h · restarts 2 · CPU 0.0% · mem 1556 MiB of 4096 MiB (38%)
- **trader** running (healthy) · up 4d 11h · restarts 0 · CPU 77.2% · mem 220 MiB of 512 MiB (43%)

## Disk
- data/: 6.77 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 49.9 of 95.8 GB used

## Checkout
- main @ cd23364 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-06 03:27 UTC (0m ago) · HEAD last moved 11-06 03:23 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 03:27 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-06 03:25 UTC (3m ago), exit 0, 1.3 s
- trader_autodeploy: last 11-06 03:07 UTC (21m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 03:27 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader 983e8f212f34 · Lab 983e8f212f34 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 03:27 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`
- tradelab-lab-sync: 2026-11-05 05:31:08 UTC (1×): `FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'`

```json vps-facts
{"at":"2026-11-06T03:28:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"cd23364","head_moved":"2026-11-06T03:23:18+00:00","last_fetch":"2026-11-06T03:27:32+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":268.2,"restarts":2,"service":"analyzer","state":"running","uptime_s":384417},{"commit":null,"cpu_pct":6.37,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1594961},{"commit":null,"cpu_pct":1.9,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":22.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":384436},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":43.6,"restarts":0,"service":"db","state":"running","uptime_s":1594961},{"commit":null,"cpu_pct":36.65,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":585.9,"restarts":25,"service":"harvester","state":"running","uptime_s":25887},{"commit":null,"cpu_pct":0.61,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":13.0,"restarts":2,"service":"lab-api","state":"running","uptime_s":384470},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":337.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":384434},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1556.5,"restarts":2,"service":"research","state":"running","uptime_s":384406},{"commit":"efc9857b8379","cpu_pct":77.18,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":219.9,"restarts":0,"service":"trader","state":"running","uptime_s":385627}],"cron":{"lab_ops":{"at":"2026-11-06T03:27:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-06T03:25:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-11-06T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.77,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":49.9},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"},"tradelab-lab-sync":{"count":1,"last":"2026-11-05 05:31:08","line":"FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/tokyo_range_fade_long/v1.tsf.yaml'"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T03:27:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"983e8f212f34","bundle_pending":null,"lab_bundle":"983e8f212f34","last_ok":"2026-11-06T03:27:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
