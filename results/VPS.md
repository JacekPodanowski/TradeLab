# VPS · 2026-11-02 16:26 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23h 44m · restarts 2 · CPU 0.0% · mem 187 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 15d 0h · restarts 0 · CPU 6.5% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 23h 45m · restarts 53 · CPU 0.2% · mem 73 MiB of 256 MiB (28%)
- **db** running (healthy) · up 15d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 10h 9m · restarts 21 · CPU 3.2% · mem 417 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 23h 45m · restarts 2 · CPU 1.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 23h 45m · restarts 2 · CPU 0.0% · mem 162 MiB of 512 MiB (32%)
- **research** running · up 23h 44m · restarts 2 · CPU 15.9% · mem 860 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 1d 0h · restarts 0 · CPU 6.8% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.5 of 95.8 GB used

## Checkout
- main @ c28a36b (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 16:25 UTC (0m ago) · HEAD last moved 11-02 16:17 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 16:25 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 16:25 UTC (0m ago), exit 0, 2.5 s
- trader_autodeploy: last 11-02 16:07 UTC (19m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 16:25 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 16:26 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T16:26:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"c28a36b","head_moved":"2026-11-02T16:17:52+00:00","last_fetch":"2026-11-02T16:25:13+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":85497},{"commit":null,"cpu_pct":6.48,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1296040},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.6,"restarts":53,"service":"dashboard","state":"running","uptime_s":85515},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":1296040},{"commit":null,"cpu_pct":3.23,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":417.4,"restarts":21,"service":"harvester","state":"running","uptime_s":36595},{"commit":null,"cpu_pct":1.33,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":85549},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":161.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":85513},{"commit":null,"cpu_pct":15.9,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":860.0,"restarts":2,"service":"research","state":"running","uptime_s":85485},{"commit":"efc9857b8379","cpu_pct":6.78,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.9,"restarts":0,"service":"trader","state":"running","uptime_s":86706}],"cron":{"lab_ops":{"at":"2026-11-02T16:25:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T16:25:05+00:00","exit":0,"seconds":2.5},"trader_autodeploy":{"at":"2026-11-02T16:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.5},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T16:26:05+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T16:25:11+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
