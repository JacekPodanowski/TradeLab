# VPS · 2026-11-02 00:33 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 7h 51m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 7h 52m · restarts 53 · CPU 1.1% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 8h · restarts 0 · CPU 0.5% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 7h 39m · restarts 20 · CPU 3.1% · mem 418 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 7h 52m · restarts 2 · CPU 0.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 7h 52m · restarts 2 · CPU 0.0% · mem 132 MiB of 256 MiB (51%)
- **research** running · up 7h 51m · restarts 2 · CPU 0.0% · mem 543 MiB of 4096 MiB (13%)
- **trader** running (healthy) · up 8h 12m · restarts 0 · CPU 3.2% · mem 182 MiB of 512 MiB (36%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 43.3 of 95.8 GB used

## Checkout
- main @ 49bac9e (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 00:32 UTC (0m ago) · HEAD last moved 11-02 00:18 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 00:32 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 00:30 UTC (3m ago), exit 0, 2.7 s
- trader_autodeploy: last 11-02 00:07 UTC (26m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 00:32 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 00:32 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T00:33:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"49bac9e","head_moved":"2026-11-02T00:18:40+00:00","last_fetch":"2026-11-02T00:32:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":28317},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1238860},{"commit":null,"cpu_pct":1.09,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":28336},{"commit":null,"cpu_pct":0.51,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1238860},{"commit":null,"cpu_pct":3.09,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":418.5,"restarts":20,"service":"harvester","state":"running","uptime_s":27577},{"commit":null,"cpu_pct":0.44,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":28369},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":131.7,"restarts":2,"service":"lab-sync","state":"running","uptime_s":28333},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":543.0,"restarts":2,"service":"research","state":"running","uptime_s":28305},{"commit":"efc9857b8379","cpu_pct":3.19,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":182.2,"restarts":0,"service":"trader","state":"running","uptime_s":29526}],"cron":{"lab_ops":{"at":"2026-11-02T00:32:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T00:30:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-11-02T00:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":43.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T00:32:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T00:32:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
