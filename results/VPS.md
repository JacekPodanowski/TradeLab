# VPS · 2026-11-02 00:55 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 13m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 14m · restarts 53 · CPU 0.2% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 8h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 8h 1m · restarts 20 · CPU 2.0% · mem 419 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 8h 14m · restarts 2 · CPU 0.2% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 8h 14m · restarts 2 · CPU 0.0% · mem 132 MiB of 256 MiB (52%)
- **research** running · up 8h 13m · restarts 2 · CPU 101.3% · mem 830 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 8h 34m · restarts 0 · CPU 2.5% · mem 182 MiB of 512 MiB (36%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 43.2 of 95.8 GB used

## Checkout
- main @ a17ca78 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 11-02 00:54 UTC (0m ago) · HEAD last moved 11-02 00:50 UTC (4m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 00:54 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 00:55 UTC (0m ago), exit 0, 4.0 s
- trader_autodeploy: last 11-02 00:07 UTC (48m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 00:54 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 00:54 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T00:55:05+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"a17ca78","head_moved":"2026-11-02T00:50:07+00:00","last_fetch":"2026-11-02T00:54:20+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":29639},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1240182},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":29658},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.7,"restarts":0,"service":"db","state":"running","uptime_s":1240182},{"commit":null,"cpu_pct":1.97,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":418.6,"restarts":20,"service":"harvester","state":"running","uptime_s":28899},{"commit":null,"cpu_pct":0.23,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":2,"service":"lab-api","state":"running","uptime_s":29691},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":132.1,"restarts":2,"service":"lab-sync","state":"running","uptime_s":29655},{"commit":null,"cpu_pct":101.3,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":830.2,"restarts":2,"service":"research","state":"running","uptime_s":29627},{"commit":"efc9857b8379","cpu_pct":2.48,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":182.5,"restarts":0,"service":"trader","state":"running","uptime_s":30848}],"cron":{"lab_ops":{"at":"2026-11-02T00:54:03+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T00:55:05+00:00","exit":0,"seconds":4.0},"trader_autodeploy":{"at":"2026-11-02T00:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":43.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T00:54:37+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T00:54:18+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
