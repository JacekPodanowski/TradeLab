# VPS · 2026-12-02 14:15 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 15h · restarts 0 · CPU 0.0% · mem 229 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 44d 21h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 30d 21h · restarts 53 · CPU 0.3% · mem 16 MiB of 320 MiB (5%)
- **db** running (healthy) · up 44d 21h · restarts 0 · CPU 0.0% · mem 48 MiB of 128 MiB (37%)
- **harvester** running · up 21d 19h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 2d 15h · restarts 0 · CPU 1.4% · mem 56 MiB of 192 MiB (29%)
- **lab-sync** running · up 2d 15h · restarts 0 · CPU 0.0% · mem 217 MiB of 576 MiB (38%)
- **research** running · up 2d 15h · restarts 0 · CPU 0.0% · mem 1001 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 15h · restarts 0 · CPU 103.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ 70098b3 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-02 14:14 UTC (0m ago) · HEAD last moved 12-02 14:00 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-02 14:14 UTC (0m ago), exit 0, 2.0 s
- lab_watchdog: last 12-02 14:15 UTC (-1m ago), exit 0, 1.4 s
- trader_autodeploy: last 12-02 14:07 UTC (8m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-02 14:14 UTC (0m ago)) · broker connected · 13 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-02 14:14 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-02T14:15:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"70098b3","head_moved":"2026-12-02T14:00:59+00:00","last_fetch":"2026-12-02T14:14:52+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":228.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":230379},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":3880179},{"commit":null,"cpu_pct":0.31,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":16.0,"restarts":53,"service":"dashboard","state":"running","uptime_s":2669654},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.5,"restarts":0,"service":"db","state":"running","uptime_s":3880179},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1886238},{"commit":null,"cpu_pct":1.4,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":56.3,"restarts":0,"service":"lab-api","state":"running","uptime_s":230379},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":216.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":230379},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1001.0,"restarts":0,"service":"research","state":"running","uptime_s":230379},{"commit":"efc9857b8379","cpu_pct":103.27,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.9,"restarts":0,"service":"trader","state":"running","uptime_s":230379}],"cron":{"lab_ops":{"at":"2026-12-02T14:14:03+00:00","exit":0,"seconds":2.0},"lab_watchdog":{"at":"2026-12-02T14:15:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-12-02T14:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-02T14:14:47+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-02T14:14:46+00:00","mode":"<hidden>","online":true,"orders":0,"positions":13,"role":"primary"}}
```
