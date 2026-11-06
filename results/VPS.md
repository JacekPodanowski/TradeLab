# VPS · 2026-11-06 10:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 4d 17h · restarts 2 · CPU 0.0% · mem 269 MiB of 3008 MiB (9%)
- **autoheal** running (healthy) · up 18d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 4d 17h · restarts 53 · CPU 0.3% · mem 16 MiB of 256 MiB (6%)
- **db** running (healthy) · up 18d 17h · restarts 0 · CPU 0.0% · mem 41 MiB of 128 MiB (32%)
- **harvester** running · up 14h 8m · restarts 25 · CPU 7.0% · mem 517 MiB of 1152 MiB (45%)
- **lab-api** running (healthy) · up 4d 17h · restarts 2 · CPU 0.3% · mem 20 MiB of 192 MiB (10%)
- **lab-sync** running · up 4d 17h · restarts 2 · CPU 75.9% · mem 353 MiB of 512 MiB (69%)
- **research** running · up 4d 17h · restarts 2 · CPU 107.8% · mem 1531 MiB of 4096 MiB (37%)
- **trader** running (healthy) · up 4d 18h · restarts 0 · CPU 4.1% · mem 192 MiB of 512 MiB (37%)

## Disk
- data/: 6.78 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 50.1 of 95.8 GB used

## Checkout
- main @ 7fdd0b9 (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-06 10:25 UTC (-1m ago) · HEAD last moved 11-06 10:12 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-06 10:24 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-06 10:25 UTC (0m ago), exit 0, 2.5 s
- trader_autodeploy: last 11-06 10:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-06 10:25 UTC (0m ago)) · broker connected · 4 position(s), 0 order(s)
- bundle: Trader e760d1c7b3aa · Lab e760d1c7b3aa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-06 10:22 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-05 20:16:36 UTC (1×): `2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so`

```json vps-facts
{"at":"2026-11-06T10:25:06+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"7fdd0b9","head_moved":"2026-11-06T10:12:30+00:00","last_fetch":"2026-11-06T10:25:08+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":269.1,"restarts":2,"service":"analyzer","state":"running","uptime_s":409439},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1619982},{"commit":null,"cpu_pct":0.26,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":409458},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":41.3,"restarts":0,"service":"db","state":"running","uptime_s":1619982},{"commit":null,"cpu_pct":7.02,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":517.4,"restarts":25,"service":"harvester","state":"running","uptime_s":50908},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":19.6,"restarts":2,"service":"lab-api","state":"running","uptime_s":409491},{"commit":null,"cpu_pct":75.92,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":353.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":409455},{"commit":null,"cpu_pct":107.83,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1530.9,"restarts":2,"service":"research","state":"running","uptime_s":409427},{"commit":"efc9857b8379","cpu_pct":4.13,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":191.9,"restarts":0,"service":"trader","state":"running","uptime_s":410648}],"cron":{"lab_ops":{"at":"2026-11-06T10:24:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-06T10:25:03+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-11-06T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.78,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":50.1},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-05 20:16:36","line":"2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-06T10:22:55+00:00"},"trader":{"broker_connected":true,"bundle_applied":"e760d1c7b3aa","bundle_pending":null,"lab_bundle":"e760d1c7b3aa","last_ok":"2026-11-06T10:25:03+00:00","mode":"<hidden>","online":true,"orders":0,"positions":4,"role":"primary"}}
```
