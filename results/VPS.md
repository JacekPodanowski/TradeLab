# VPS · 2026-11-02 03:07 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 25m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 26m · restarts 53 · CPU 0.3% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 10h · restarts 0 · CPU 1.4% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 10h 13m · restarts 20 · CPU 6.4% · mem 452 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 10h 26m · restarts 2 · CPU 14.2% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10h 26m · restarts 2 · CPU 0.1% · mem 140 MiB of 512 MiB (27%)
- **research** running · up 10h 25m · restarts 2 · CPU 194.1% · mem 1201 MiB of 4096 MiB (29%)
- **trader** running (healthy) · up 10h 46m · restarts 0 · CPU 8.4% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 43.8 of 95.8 GB used

## Checkout
- main @ 560198a (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 11-02 03:06 UTC (0m ago) · HEAD last moved 11-02 02:54 UTC (12m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 03:06 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 03:05 UTC (2m ago), exit 0, 1.4 s
- trader_autodeploy: last 11-02 03:07 UTC (0m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 03:06 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 03:07 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T03:07:04+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"560198a","head_moved":"2026-11-02T02:54:39+00:00","last_fetch":"2026-11-02T03:06:24+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":37557},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1248100},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":37576},{"commit":null,"cpu_pct":1.44,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":1248100},{"commit":null,"cpu_pct":6.4,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":451.6,"restarts":20,"service":"harvester","state":"running","uptime_s":36818},{"commit":null,"cpu_pct":14.21,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":37609},{"commit":null,"cpu_pct":0.06,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":140.3,"restarts":2,"service":"lab-sync","state":"running","uptime_s":37573},{"commit":null,"cpu_pct":194.14,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1201.2,"restarts":2,"service":"research","state":"running","uptime_s":37545},{"commit":"efc9857b8379","cpu_pct":8.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.4,"restarts":0,"service":"trader","state":"running","uptime_s":38766}],"cron":{"lab_ops":{"at":"2026-11-02T03:06:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T03:05:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-11-02T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":43.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T03:07:01+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T03:06:21+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
