# VPS · 2026-11-02 03:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 58m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 11h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 59m · restarts 53 · CPU 0.2% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 11h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 10h 46m · restarts 20 · CPU 83.7% · mem 431 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 10h 59m · restarts 2 · CPU 11.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10h 59m · restarts 2 · CPU 0.7% · mem 137 MiB of 512 MiB (27%)
- **research** running · up 10h 58m · restarts 2 · CPU 153.1% · mem 639 MiB of 4096 MiB (16%)
- **trader** running (healthy) · up 11h 19m · restarts 0 · CPU 90.4% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.2 of 95.8 GB used

## Checkout
- main @ f20d249 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 03:39 UTC (0m ago) · HEAD last moved 11-02 03:25 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 03:39 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-02 03:40 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 11-02 03:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 03:39 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 03:38 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T03:40:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"f20d249","head_moved":"2026-11-02T03:25:49+00:00","last_fetch":"2026-11-02T03:39:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":39537},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1250080},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":39556},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1250080},{"commit":null,"cpu_pct":83.66,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":430.6,"restarts":20,"service":"harvester","state":"running","uptime_s":38797},{"commit":null,"cpu_pct":11.35,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":39589},{"commit":null,"cpu_pct":0.74,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":137.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":39553},{"commit":null,"cpu_pct":153.1,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":639.0,"restarts":2,"service":"research","state":"running","uptime_s":39525},{"commit":"efc9857b8379","cpu_pct":90.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.5,"restarts":0,"service":"trader","state":"running","uptime_s":40746}],"cron":{"lab_ops":{"at":"2026-11-02T03:39:01+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-02T03:40:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-11-02T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T03:38:10+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T03:39:32+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
