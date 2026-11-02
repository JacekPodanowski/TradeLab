# VPS · 2026-11-02 15:53 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23h 11m · restarts 2 · CPU 0.0% · mem 187 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 23h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 23h 12m · restarts 53 · CPU 0.3% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 23h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 9h 36m · restarts 21 · CPU 3.7% · mem 441 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 23h 12m · restarts 2 · CPU 1.1% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 23h 12m · restarts 2 · CPU 0.0% · mem 162 MiB of 512 MiB (32%)
- **research** running · up 23h 11m · restarts 2 · CPU 0.0% · mem 865 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 23h 32m · restarts 0 · CPU 61.1% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.4 of 95.8 GB used

## Checkout
- main @ 9eb6f65 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-02 15:52 UTC (0m ago) · HEAD last moved 11-02 15:46 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 15:52 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 15:50 UTC (2m ago), exit 0, 3.0 s
- trader_autodeploy: last 11-02 15:07 UTC (46m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 15:52 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 15:52 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T15:53:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"9eb6f65","head_moved":"2026-11-02T15:46:04+00:00","last_fetch":"2026-11-02T15:52:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.9,"restarts":2,"service":"analyzer","state":"running","uptime_s":83516},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1294060},{"commit":null,"cpu_pct":0.29,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":83535},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":1294060},{"commit":null,"cpu_pct":3.72,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":441.3,"restarts":21,"service":"harvester","state":"running","uptime_s":34615},{"commit":null,"cpu_pct":1.11,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":83569},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":162.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":83533},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":865.0,"restarts":2,"service":"research","state":"running","uptime_s":83504},{"commit":"efc9857b8379","cpu_pct":61.08,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.8,"restarts":0,"service":"trader","state":"running","uptime_s":84726}],"cron":{"lab_ops":{"at":"2026-11-02T15:52:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T15:50:05+00:00","exit":0,"seconds":3.0},"trader_autodeploy":{"at":"2026-11-02T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T15:52:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T15:52:22+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
