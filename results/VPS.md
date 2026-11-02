# VPS · 2026-11-02 10:23 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 17h 41m · restarts 2 · CPU 0.0% · mem 182 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 17h · restarts 0 · CPU 18.4% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 17h 42m · restarts 53 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 17h · restarts 0 · CPU 12.3% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 4h 6m · restarts 21 · CPU 0.0% · mem 21 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 17h 42m · restarts 2 · CPU 0.2% · mem 66 MiB of 192 MiB (35%)
- **lab-sync** running · up 17h 42m · restarts 2 · CPU 0.0% · mem 144 MiB of 512 MiB (28%)
- **research** running · up 17h 41m · restarts 2 · CPU 0.0% · mem 908 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 18h 2m · restarts 0 · CPU 1.5% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.5 of 95.8 GB used

## Checkout
- main @ 6415512 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 10:22 UTC (0m ago) · HEAD last moved 11-02 10:14 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 10:22 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 10:20 UTC (2m ago), exit 0, 2.9 s
- trader_autodeploy: last 11-02 10:07 UTC (16m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 10:22 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 10:22 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T10:23:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"6415512","head_moved":"2026-11-02T10:14:49+00:00","last_fetch":"2026-11-02T10:22:11+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":181.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":63716},{"commit":null,"cpu_pct":18.43,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1274260},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":63735},{"commit":null,"cpu_pct":12.34,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":1274260},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":21.4,"restarts":21,"service":"harvester","state":"running","uptime_s":14815},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":63769},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":143.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":63733},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":908.3,"restarts":2,"service":"research","state":"running","uptime_s":63705},{"commit":"efc9857b8379","cpu_pct":1.51,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.6,"restarts":0,"service":"trader","state":"running","uptime_s":64926}],"cron":{"lab_ops":{"at":"2026-11-02T10:22:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T10:20:05+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-11-02T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.5},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T10:22:42+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T10:22:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
