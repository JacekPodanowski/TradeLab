# VPS · 2026-11-03 04:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 11h · restarts 2 · CPU 0.0% · mem 205 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 15d 11h · restarts 0 · CPU 0.0% · mem 1 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 1d 11h · restarts 53 · CPU 0.4% · mem 109 MiB of 256 MiB (43%)
- **db** running (healthy) · up 15d 11h · restarts 0 · CPU 0.0% · mem 44 MiB of 128 MiB (35%)
- **harvester** running · up 9h 26m · restarts 22 · CPU 3.5% · mem 439 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 1d 11h · restarts 2 · CPU 1.0% · mem 23 MiB of 192 MiB (12%)
- **lab-sync** running · up 1d 11h · restarts 2 · CPU 0.2% · mem 171 MiB of 512 MiB (33%)
- **research** running · up 1d 11h · restarts 2 · CPU 103.4% · mem 2059 MiB of 4096 MiB (50%)
- **trader** running (healthy) · up 1d 11h · restarts 0 · CPU 5.7% · mem 195 MiB of 512 MiB (38%)

## Disk
- data/: 6.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 46.1 of 95.8 GB used

## Checkout
- main @ 8dcc1e2 (code 5dc714a) · behind main 0 (as of the last fetch) · 11 changed tracked file(s)
- last fetch 11-03 04:09 UTC (0m ago) · HEAD last moved 11-03 04:01 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-03 04:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-03 04:10 UTC (0m ago), exit 0, 3.3 s
- trader_autodeploy: last 11-03 04:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-03 04:09 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39cbd352135d · Lab 39cbd352135d · the same

## Research
- ON (default: default on) · queue 2 task(s), about 0.0 h · status 11-03 04:10 UTC (-1m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 18:43:32 UTC (2×): `2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-03T04:10:06+00:00","checkout":{"behind":0,"branch":"main","changed":11,"code_commit":"5dc714a","commit":"8dcc1e2","head_moved":"2026-11-03T04:01:47+00:00","last_fetch":"2026-11-03T04:09:14+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":204.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":127739},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1338283},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":109.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":127758},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":44.4,"restarts":0,"service":"db","state":"running","uptime_s":1338283},{"commit":null,"cpu_pct":3.54,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":438.9,"restarts":22,"service":"harvester","state":"running","uptime_s":33993},{"commit":null,"cpu_pct":1.04,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":23.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":127791},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":171.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":127755},{"commit":null,"cpu_pct":103.38,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":2059.3,"restarts":2,"service":"research","state":"running","uptime_s":127727},{"commit":"efc9857b8379","cpu_pct":5.72,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.1,"restarts":0,"service":"trader","state":"running","uptime_s":128948}],"cron":{"lab_ops":{"at":"2026-11-03T04:09:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-03T04:10:05+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-11-03T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":46.1},"errors":{"tradelab-harvester":{"count":2,"last":"2026-11-02 18:43:32","line":"2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container"}},"research":{"cores_in_use":2,"next_change":null,"queue_eta_h":0.0,"queue_tasks":2,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-03T04:10:09+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39cbd352135d","bundle_pending":null,"lab_bundle":"39cbd352135d","last_ok":"2026-11-03T04:09:09+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
