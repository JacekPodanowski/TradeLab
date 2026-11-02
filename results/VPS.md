# VPS · 2026-11-02 12:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 20h 4m · restarts 2 · CPU 0.0% · mem 184 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 20h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 20h 5m · restarts 53 · CPU 0.2% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 20h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 6h 29m · restarts 21 · CPU 7.6% · mem 404 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 20h 5m · restarts 2 · CPU 0.5% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 20h 5m · restarts 2 · CPU 0.0% · mem 161 MiB of 512 MiB (31%)
- **research** running · up 20h 4m · restarts 2 · CPU 0.0% · mem 890 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 20h 25m · restarts 0 · CPU 6.1% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.3 of 95.8 GB used

## Checkout
- main @ fee807a (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 12:45 UTC (0m ago) · HEAD last moved 11-02 12:36 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 12:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 12:45 UTC (1m ago), exit 0, 1.1 s
- trader_autodeploy: last 11-02 12:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 12:45 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 12:45 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T12:46:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"fee807a","head_moved":"2026-11-02T12:36:50+00:00","last_fetch":"2026-11-02T12:45:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":183.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":72298},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1282842},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":72317},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1282842},{"commit":null,"cpu_pct":7.64,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":403.7,"restarts":21,"service":"harvester","state":"running","uptime_s":23397},{"commit":null,"cpu_pct":0.48,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":72351},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":161.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":72315},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":890.0,"restarts":2,"service":"research","state":"running","uptime_s":72287},{"commit":"efc9857b8379","cpu_pct":6.06,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.7,"restarts":0,"service":"trader","state":"running","uptime_s":73508}],"cron":{"lab_ops":{"at":"2026-11-02T12:45:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T12:45:03+00:00","exit":0,"seconds":1.1},"trader_autodeploy":{"at":"2026-11-02T12:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.3},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T12:45:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T12:45:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
