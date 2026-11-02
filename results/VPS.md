# VPS · 2026-11-02 14:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 21h 21m · restarts 2 · CPU 0.0% · mem 183 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 21h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 21h 22m · restarts 53 · CPU 0.3% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 21h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 7h 46m · restarts 21 · CPU 2.9% · mem 431 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 21h 22m · restarts 2 · CPU 0.6% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 21h 22m · restarts 2 · CPU 0.1% · mem 158 MiB of 512 MiB (31%)
- **research** running · up 21h 21m · restarts 2 · CPU 0.1% · mem 879 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 21h 42m · restarts 0 · CPU 5.5% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.3 of 95.8 GB used

## Checkout
- main @ 2760708 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 14:02 UTC (0m ago) · HEAD last moved 11-02 13:55 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 14:02 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 11-02 14:00 UTC (2m ago), exit 0, 3.5 s
- trader_autodeploy: last 11-02 13:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 14:02 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 14:03 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T14:03:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"2760708","head_moved":"2026-11-02T13:55:22+00:00","last_fetch":"2026-11-02T14:02:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":182.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":76916},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":1287459},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":76935},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":1287459},{"commit":null,"cpu_pct":2.88,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":430.9,"restarts":21,"service":"harvester","state":"running","uptime_s":28015},{"commit":null,"cpu_pct":0.61,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":76968},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":157.9,"restarts":2,"service":"lab-sync","state":"running","uptime_s":76932},{"commit":null,"cpu_pct":0.05,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":879.0,"restarts":2,"service":"research","state":"running","uptime_s":76904},{"commit":"efc9857b8379","cpu_pct":5.52,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":201.0,"restarts":0,"service":"trader","state":"running","uptime_s":78125}],"cron":{"lab_ops":{"at":"2026-11-02T14:02:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-11-02T14:00:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-11-02T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T14:03:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T14:02:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
