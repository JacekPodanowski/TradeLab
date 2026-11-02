# VPS · 2026-11-02 09:02 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 16h 20m · restarts 2 · CPU 0.0% · mem 182 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 16h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 16h 21m · restarts 53 · CPU 1.3% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 16h · restarts 0 · CPU 11.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 45m · restarts 21 · CPU 8.8% · mem 434 MiB of 1152 MiB (38%)
- **lab-api** running (healthy) · up 16h 21m · restarts 2 · CPU 0.6% · mem 66 MiB of 192 MiB (35%)
- **lab-sync** running · up 16h 21m · restarts 2 · CPU 0.0% · mem 153 MiB of 512 MiB (30%)
- **research** running · up 16h 20m · restarts 2 · CPU 120.8% · mem 1632 MiB of 4096 MiB (40%)
- **trader** running (healthy) · up 16h 41m · restarts 0 · CPU 2.4% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.58 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.4 of 95.8 GB used

## Checkout
- main @ 04f5e62 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-02 09:01 UTC (0m ago) · HEAD last moved 11-02 08:55 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 09:01 UTC (1m ago), exit 0, 0.6 s
- lab_watchdog: last 11-02 09:00 UTC (1m ago), exit 0, 3.3 s
- trader_autodeploy: last 11-02 08:07 UTC (55m ago), exit 0, 0.1 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 09:01 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 212 task(s), about 0.0 h · status 11-02 09:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T09:02:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"04f5e62","head_moved":"2026-11-02T08:55:33+00:00","last_fetch":"2026-11-02T09:01:54+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":181.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":58858},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1269401},{"commit":null,"cpu_pct":1.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":58877},{"commit":null,"cpu_pct":10.96,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1269401},{"commit":null,"cpu_pct":8.81,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":434.1,"restarts":21,"service":"harvester","state":"running","uptime_s":9956},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":66.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":58910},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":153.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":58874},{"commit":null,"cpu_pct":120.77,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1632.3,"restarts":2,"service":"research","state":"running","uptime_s":58846},{"commit":"efc9857b8379","cpu_pct":2.36,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.4,"restarts":0,"service":"trader","state":"running","uptime_s":60067}],"cron":{"lab_ops":{"at":"2026-11-02T09:01:02+00:00","exit":0,"seconds":0.6},"lab_watchdog":{"at":"2026-11-02T09:00:06+00:00","exit":0,"seconds":3.3},"trader_autodeploy":{"at":"2026-11-02T08:07:02+00:00","exit":0,"seconds":0.1}},"disk":{"data_gb":6.58,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.4},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.0,"queue_tasks":212,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T09:02:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T09:01:51+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
