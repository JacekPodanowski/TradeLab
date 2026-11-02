# VPS · 2026-11-02 09:24 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16h 42m · restarts 2 · CPU 0.0% · mem 182 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 16h 43m · restarts 53 · CPU 3.7% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 16h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 3h 7m · restarts 21 · CPU 25.7% · mem 389 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 16h 43m · restarts 2 · CPU 0.7% · mem 66 MiB of 192 MiB (35%)
- **lab-sync** running · up 16h 43m · restarts 2 · CPU 0.0% · mem 146 MiB of 512 MiB (29%)
- **research** running · up 16h 42m · restarts 2 · CPU 121.2% · mem 1789 MiB of 4096 MiB (44%)
- **trader** running (healthy) · up 17h 3m · restarts 0 · CPU 13.9% · mem 163 MiB of 512 MiB (32%)

## Disk
- data/: 6.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.4 of 95.8 GB used

## Checkout
- main @ 4bc9488 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 09:23 UTC (0m ago) · HEAD last moved 11-02 09:11 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 09:23 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 09:20 UTC (3m ago), exit 0, 4.8 s
- trader_autodeploy: last 11-02 09:07 UTC (16m ago), exit 0, 5.6 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 09:23 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 115 task(s), about 0.1 h · status 11-02 09:23 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T09:24:03+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"4bc9488","head_moved":"2026-11-02T09:11:22+00:00","last_fetch":"2026-11-02T09:23:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":181.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":60176},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1270719},{"commit":null,"cpu_pct":3.74,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.7,"restarts":53,"service":"dashboard","state":"running","uptime_s":60195},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1270719},{"commit":null,"cpu_pct":25.66,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":389.1,"restarts":21,"service":"harvester","state":"running","uptime_s":11275},{"commit":null,"cpu_pct":0.67,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.5,"restarts":2,"service":"lab-api","state":"running","uptime_s":60228},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":146.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":60192},{"commit":null,"cpu_pct":121.19,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1788.9,"restarts":2,"service":"research","state":"running","uptime_s":60164},{"commit":"efc9857b8379","cpu_pct":13.86,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":162.6,"restarts":0,"service":"trader","state":"running","uptime_s":61385}],"cron":{"lab_ops":{"at":"2026-11-02T09:23:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T09:20:08+00:00","exit":0,"seconds":4.8},"trader_autodeploy":{"at":"2026-11-02T09:07:06+00:00","exit":0,"seconds":5.6}},"disk":{"data_gb":6.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":115,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T09:23:26+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T09:23:57+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
