# VPS · 2026-12-02 11:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 13h · restarts 0 · CPU 0.0% · mem 228 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 44d 19h · restarts 0 · CPU 5.9% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 30d 18h · restarts 53 · CPU 0.3% · mem 14 MiB of 320 MiB (4%)
- **db** running (healthy) · up 44d 19h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 21d 17h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 2d 13h · restarts 0 · CPU 0.5% · mem 56 MiB of 192 MiB (29%)
- **lab-sync** running · up 2d 13h · restarts 0 · CPU 0.0% · mem 205 MiB of 576 MiB (36%)
- **research** running · up 2d 13h · restarts 0 · CPU 0.2% · mem 1004 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 2d 13h · restarts 0 · CPU 113.6% · mem 200 MiB of 512 MiB (39%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ d92bd1e (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-02 11:29 UTC (0m ago) · HEAD last moved 12-02 11:24 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-02 11:29 UTC (0m ago), exit 0, 2.5 s
- lab_watchdog: last 12-02 11:30 UTC (-1m ago), exit 0, 3.8 s
- trader_autodeploy: last 12-02 11:07 UTC (22m ago), exit 0, 4.8 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-02 11:29 UTC (0m ago)) · broker connected · 13 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-02 11:27 UTC (2m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-02T11:30:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"d92bd1e","head_moved":"2026-12-02T11:24:03+00:00","last_fetch":"2026-12-02T11:29:28+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":227.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":220478},{"commit":null,"cpu_pct":5.94,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":3870278},{"commit":null,"cpu_pct":0.27,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":13.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":2659753},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.9,"restarts":0,"service":"db","state":"running","uptime_s":3870278},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1876337},{"commit":null,"cpu_pct":0.45,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":56.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":220478},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":205.2,"restarts":0,"service":"lab-sync","state":"running","uptime_s":220478},{"commit":null,"cpu_pct":0.22,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1004.0,"restarts":0,"service":"research","state":"running","uptime_s":220478},{"commit":"efc9857b8379","cpu_pct":113.62,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.8,"restarts":0,"service":"trader","state":"running","uptime_s":220478}],"cron":{"lab_ops":{"at":"2026-12-02T11:29:04+00:00","exit":0,"seconds":2.5},"lab_watchdog":{"at":"2026-12-02T11:30:05+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-12-02T11:07:07+00:00","exit":0,"seconds":4.8}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-02T11:27:46+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-02T11:29:20+00:00","mode":"<hidden>","online":true,"orders":0,"positions":13,"role":"primary"}}
```
