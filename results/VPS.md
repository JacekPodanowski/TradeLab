# VPS · 2026-11-02 04:57 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 12h 15m · restarts 2 · CPU 0.0% · mem 181 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 12h · restarts 0 · CPU 8.8% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 12h 16m · restarts 53 · CPU 0.4% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 14d 12h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 12h 3m · restarts 20 · CPU 2.5% · mem 392 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 12h 16m · restarts 2 · CPU 0.5% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 12h 16m · restarts 2 · CPU 0.0% · mem 144 MiB of 512 MiB (28%)
- **research** running · up 12h 15m · restarts 2 · CPU 103.5% · mem 1206 MiB of 4096 MiB (29%)
- **trader** running (healthy) · up 12h 36m · restarts 0 · CPU 2.4% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.3 of 95.8 GB used

## Checkout
- main @ 8ee48c8 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 04:56 UTC (0m ago) · HEAD last moved 11-02 04:44 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 04:56 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 04:55 UTC (1m ago), exit 0, 2.3 s
- trader_autodeploy: last 11-02 04:07 UTC (50m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 04:56 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 04:56 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T04:57:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"8ee48c8","head_moved":"2026-11-02T04:44:54+00:00","last_fetch":"2026-11-02T04:56:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":180.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":44155},{"commit":null,"cpu_pct":8.76,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1254699},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":69.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":44174},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.6,"restarts":0,"service":"db","state":"running","uptime_s":1254699},{"commit":null,"cpu_pct":2.51,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":392.4,"restarts":20,"service":"harvester","state":"running","uptime_s":43416},{"commit":null,"cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":44207},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":144.4,"restarts":2,"service":"lab-sync","state":"running","uptime_s":44171},{"commit":null,"cpu_pct":103.53,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1206.3,"restarts":2,"service":"research","state":"running","uptime_s":44143},{"commit":"efc9857b8379","cpu_pct":2.38,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.9,"restarts":0,"service":"trader","state":"running","uptime_s":45364}],"cron":{"lab_ops":{"at":"2026-11-02T04:56:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T04:55:03+00:00","exit":0,"seconds":2.3},"trader_autodeploy":{"at":"2026-11-02T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T04:56:25+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T04:56:26+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
