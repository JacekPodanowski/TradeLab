# VPS · 2026-11-02 02:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 9h 52m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 10h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 9h 53m · restarts 53 · CPU 0.5% · mem 72 MiB of 256 MiB (28%)
- **db** running (healthy) · up 14d 10h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 9h 40m · restarts 20 · CPU 9.4% · mem 424 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 9h 53m · restarts 2 · CPU 1.1% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 9h 53m · restarts 2 · CPU 0.0% · mem 136 MiB of 512 MiB (27%)
- **research** running · up 9h 52m · restarts 2 · CPU 0.0% · mem 553 MiB of 4096 MiB (14%)
- **trader** running (healthy) · up 10h 13m · restarts 0 · CPU 6.0% · mem 194 MiB of 512 MiB (38%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 43.3 of 95.8 GB used

## Checkout
- main @ 7478e59 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-02 02:33 UTC (0m ago) · HEAD last moved 11-02 02:22 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 02:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 02:30 UTC (4m ago), exit 0, 2.7 s
- trader_autodeploy: last 11-02 02:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 02:33 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 02:33 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T02:34:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"7478e59","head_moved":"2026-11-02T02:22:50+00:00","last_fetch":"2026-11-02T02:33:29+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":35577},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":1246121},{"commit":null,"cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":72.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":35596},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":1246121},{"commit":null,"cpu_pct":9.39,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":424.0,"restarts":20,"service":"harvester","state":"running","uptime_s":34838},{"commit":null,"cpu_pct":1.06,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":35629},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":136.0,"restarts":2,"service":"lab-sync","state":"running","uptime_s":35593},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":553.1,"restarts":2,"service":"research","state":"running","uptime_s":35565},{"commit":"efc9857b8379","cpu_pct":6.0,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":194.3,"restarts":0,"service":"trader","state":"running","uptime_s":36786}],"cron":{"lab_ops":{"at":"2026-11-02T02:33:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T02:30:04+00:00","exit":0,"seconds":2.7},"trader_autodeploy":{"at":"2026-11-02T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":43.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T02:33:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T02:33:27+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
