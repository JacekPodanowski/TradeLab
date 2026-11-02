# VPS · 2026-11-02 15:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 23h 0m · restarts 2 · CPU 0.0% · mem 183 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 23h · restarts 0 · CPU 3.3% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 23h 1m · restarts 53 · CPU 0.4% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 23h · restarts 0 · CPU 8.4% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 9h 25m · restarts 21 · CPU 15.6% · mem 384 MiB of 1152 MiB (33%)
- **lab-api** running (healthy) · up 23h 1m · restarts 2 · CPU 1.0% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 23h 1m · restarts 2 · CPU 0.0% · mem 162 MiB of 512 MiB (32%)
- **research** running · up 23h 0m · restarts 2 · CPU 0.2% · mem 867 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 23h 21m · restarts 0 · CPU 3.5% · mem 203 MiB of 512 MiB (40%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.4 of 95.8 GB used

## Checkout
- main @ 0f9dfc6 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 15:41 UTC (0m ago) · HEAD last moved 11-02 15:30 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 15:41 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 11-02 15:40 UTC (2m ago), exit 0, 1.2 s
- trader_autodeploy: last 11-02 15:07 UTC (35m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 15:41 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 15:41 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T15:42:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"0f9dfc6","head_moved":"2026-11-02T15:30:18+00:00","last_fetch":"2026-11-02T15:41:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":182.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":82858},{"commit":null,"cpu_pct":3.3,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1293401},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.5,"restarts":53,"service":"dashboard","state":"running","uptime_s":82877},{"commit":null,"cpu_pct":8.45,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.9,"restarts":0,"service":"db","state":"running","uptime_s":1293401},{"commit":null,"cpu_pct":15.64,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":383.8,"restarts":21,"service":"harvester","state":"running","uptime_s":33957},{"commit":null,"cpu_pct":0.97,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":82910},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":161.6,"restarts":2,"service":"lab-sync","state":"running","uptime_s":82874},{"commit":null,"cpu_pct":0.19,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":867.1,"restarts":2,"service":"research","state":"running","uptime_s":82846},{"commit":"efc9857b8379","cpu_pct":3.46,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.8,"restarts":0,"service":"trader","state":"running","uptime_s":84067}],"cron":{"lab_ops":{"at":"2026-11-02T15:41:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-11-02T15:40:02+00:00","exit":0,"seconds":1.2},"trader_autodeploy":{"at":"2026-11-02T15:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T15:41:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T15:41:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
