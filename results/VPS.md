# VPS · 2026-12-02 19:00 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 20h · restarts 0 · CPU 0.0% · mem 231 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 45d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 31d 2h · restarts 53 · CPU 1.1% · mem 17 MiB of 320 MiB (5%)
- **db** running (healthy) · up 45d 2h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 22d 0h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 2d 20h · restarts 0 · CPU 2.1% · mem 60 MiB of 192 MiB (31%)
- **lab-sync** running · up 2d 20h · restarts 0 · CPU 0.2% · mem 217 MiB of 576 MiB (38%)
- **research** running · up 2d 20h · restarts 0 · CPU 0.6% · mem 1002 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 20h · restarts 0 · CPU 123.7% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ 8c1b36d (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-02 18:59 UTC (0m ago) · HEAD last moved 12-02 18:46 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-02 18:59 UTC (0m ago), exit 0, 2.0 s
- lab_watchdog: last 12-02 19:00 UTC (-1m ago), exit 0, 1.6 s
- trader_autodeploy: last 12-02 18:07 UTC (53m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-02 18:59 UTC (0m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-02 18:57 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-02T19:00:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"8c1b36d","head_moved":"2026-12-02T18:46:30+00:00","last_fetch":"2026-12-02T18:59:21+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":230.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":247479},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":3897278},{"commit":null,"cpu_pct":1.08,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":17.2,"restarts":53,"service":"dashboard","state":"running","uptime_s":2686754},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.0,"restarts":0,"service":"db","state":"running","uptime_s":3897278},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1903338},{"commit":null,"cpu_pct":2.1,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":60.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":247479},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":217.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":247479},{"commit":null,"cpu_pct":0.64,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1002.0,"restarts":0,"service":"research","state":"running","uptime_s":247479},{"commit":"efc9857b8379","cpu_pct":123.65,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":198.7,"restarts":0,"service":"trader","state":"running","uptime_s":247479}],"cron":{"lab_ops":{"at":"2026-12-02T18:59:03+00:00","exit":0,"seconds":2.0},"lab_watchdog":{"at":"2026-12-02T19:00:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-12-02T18:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-02T18:57:56+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-02T18:59:19+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
