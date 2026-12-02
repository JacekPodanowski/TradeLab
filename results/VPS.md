# VPS · 2026-12-02 18:38 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 20h · restarts 0 · CPU 0.0% · mem 231 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 45d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 31d 1h · restarts 53 · CPU 0.3% · mem 17 MiB of 320 MiB (5%)
- **db** running (healthy) · up 45d 2h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 22d 0h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 2d 20h · restarts 0 · CPU 0.8% · mem 60 MiB of 192 MiB (31%)
- **lab-sync** running · up 2d 20h · restarts 0 · CPU 0.0% · mem 217 MiB of 576 MiB (38%)
- **research** running · up 2d 20h · restarts 0 · CPU 103.5% · mem 1228 MiB of 4096 MiB (30%)
- **trader** running (healthy) · up 2d 20h · restarts 0 · CPU 5.2% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ 8d36a11 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 12-02 18:37 UTC (0m ago) · HEAD last moved 12-02 18:30 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-02 18:37 UTC (0m ago), exit 0, 1.4 s
- lab_watchdog: last 12-02 18:35 UTC (2m ago), exit 0, 1.3 s
- trader_autodeploy: last 12-02 18:07 UTC (31m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-02 18:37 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-02 18:37 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-02T18:38:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"8d36a11","head_moved":"2026-12-02T18:30:35+00:00","last_fetch":"2026-12-02T18:37:59+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":230.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":246159},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3895958},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":17.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":2685434},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.0,"restarts":0,"service":"db","state":"running","uptime_s":3895958},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1902018},{"commit":null,"cpu_pct":0.85,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":60.3,"restarts":0,"service":"lab-api","state":"running","uptime_s":246159},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":216.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":246159},{"commit":null,"cpu_pct":103.53,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1227.8,"restarts":0,"service":"research","state":"running","uptime_s":246159},{"commit":"efc9857b8379","cpu_pct":5.25,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.7,"restarts":0,"service":"trader","state":"running","uptime_s":246159}],"cron":{"lab_ops":{"at":"2026-12-02T18:37:03+00:00","exit":0,"seconds":1.4},"lab_watchdog":{"at":"2026-12-02T18:35:03+00:00","exit":0,"seconds":1.3},"trader_autodeploy":{"at":"2026-12-02T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-02T18:37:15+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-02T18:37:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
