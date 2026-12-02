# VPS · 2026-12-02 13:42 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 15h · restarts 0 · CPU 0.0% · mem 229 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 44d 21h · restarts 0 · CPU 8.2% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 30d 21h · restarts 53 · CPU 1.1% · mem 16 MiB of 320 MiB (5%)
- **db** running (healthy) · up 44d 21h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 21d 19h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 2d 15h · restarts 0 · CPU 0.6% · mem 56 MiB of 192 MiB (29%)
- **lab-sync** running · up 2d 15h · restarts 0 · CPU 0.0% · mem 214 MiB of 576 MiB (37%)
- **research** running · up 2d 15h · restarts 0 · CPU 125.7% · mem 1005 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 2d 15h · restarts 0 · CPU 9.4% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ c1d82e9 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 12-02 13:41 UTC (0m ago) · HEAD last moved 12-02 13:29 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-02 13:41 UTC (0m ago), exit 0, 3.1 s
- lab_watchdog: last 12-02 13:40 UTC (1m ago), exit 0, 2.8 s
- trader_autodeploy: last 12-02 13:07 UTC (35m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-02 13:41 UTC (0m ago)) · broker connected · 13 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-02 13:40 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-02T13:42:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"c1d82e9","head_moved":"2026-12-02T13:29:00+00:00","last_fetch":"2026-12-02T13:41:45+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":228.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":228398},{"commit":null,"cpu_pct":8.15,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":3878198},{"commit":null,"cpu_pct":1.15,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":16.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":2667673},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.5,"restarts":0,"service":"db","state":"running","uptime_s":3878198},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1884257},{"commit":null,"cpu_pct":0.61,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":56.3,"restarts":0,"service":"lab-api","state":"running","uptime_s":228398},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":213.7,"restarts":0,"service":"lab-sync","state":"running","uptime_s":228398},{"commit":null,"cpu_pct":125.71,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1005.0,"restarts":0,"service":"research","state":"running","uptime_s":228398},{"commit":"efc9857b8379","cpu_pct":9.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.2,"restarts":0,"service":"trader","state":"running","uptime_s":228398}],"cron":{"lab_ops":{"at":"2026-12-02T13:41:04+00:00","exit":0,"seconds":3.1},"lab_watchdog":{"at":"2026-12-02T13:40:05+00:00","exit":0,"seconds":2.8},"trader_autodeploy":{"at":"2026-12-02T13:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-02T13:40:22+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-02T13:41:42+00:00","mode":"<hidden>","online":true,"orders":0,"positions":13,"role":"primary"}}
```
