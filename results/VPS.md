# VPS · 2026-11-02 01:17 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 36m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 8h · restarts 0 · CPU 0.0% · mem 2 MiB of 64 MiB (2%)
- **dashboard** running (healthy) · up 8h 36m · restarts 53 · CPU 2.4% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 8h · restarts 0 · CPU 10.5% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 8h 23m · restarts 20 · CPU 10.9% · mem 372 MiB of 1152 MiB (32%)
- **lab-api** running (healthy) · up 8h 36m · restarts 2 · CPU 2.5% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 8h 36m · restarts 2 · CPU 0.3% · mem 112 MiB of 256 MiB (44%)
- **research** running · up 8h 35m · restarts 2 · CPU 24.6% · mem 554 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 8h 56m · restarts 0 · CPU 29.9% · mem 185 MiB of 512 MiB (36%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 43.2 of 95.8 GB used

## Checkout
- main @ 5081ce9 (code 5dc714a) · behind main 0 (as of the last fetch) · 5 changed tracked file(s)
- last fetch 11-02 01:16 UTC (0m ago) · HEAD last moved 11-02 01:06 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 01:16 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 01:15 UTC (2m ago), exit 0, 3.1 s
- trader_autodeploy: last 11-02 01:07 UTC (10m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 01:16 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 01:14 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T01:17:11+00:00","checkout":{"behind":0,"branch":"main","changed":5,"code_commit":"5dc714a","commit":"5081ce9","head_moved":"2026-11-02T01:06:06+00:00","last_fetch":"2026-11-02T01:16:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":30965},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":1.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1241508},{"commit":null,"cpu_pct":2.35,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":30983},{"commit":null,"cpu_pct":10.5,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1241508},{"commit":null,"cpu_pct":10.88,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":372.1,"restarts":20,"service":"harvester","state":"running","uptime_s":30225},{"commit":null,"cpu_pct":2.45,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.1,"restarts":2,"service":"lab-api","state":"running","uptime_s":31017},{"commit":null,"cpu_pct":0.35,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":112.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":30981},{"commit":null,"cpu_pct":24.62,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":554.4,"restarts":2,"service":"research","state":"running","uptime_s":30953},{"commit":"efc9857b8379","cpu_pct":29.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":185.3,"restarts":0,"service":"trader","state":"running","uptime_s":32174}],"cron":{"lab_ops":{"at":"2026-11-02T01:16:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T01:15:05+00:00","exit":0,"seconds":3.1},"trader_autodeploy":{"at":"2026-11-02T01:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":43.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T01:14:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T01:16:43+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
