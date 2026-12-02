# VPS · 2026-12-02 00:30 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 2h · restarts 0 · CPU 0.0% · mem 232 MiB of 3072 MiB (8%)
- **autoheal** running (healthy) · up 44d 8h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 30d 7h · restarts 53 · CPU 0.2% · mem 14 MiB of 320 MiB (4%)
- **db** running (healthy) · up 44d 8h · restarts 0 · CPU 4.8% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 21d 6h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 2d 2h · restarts 0 · CPU 0.2% · mem 56 MiB of 192 MiB (29%)
- **lab-sync** running · up 2d 2h · restarts 0 · CPU 0.0% · mem 190 MiB of 576 MiB (33%)
- **research** running · up 2d 2h · restarts 0 · CPU 0.0% · mem 918 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 2d 2h · restarts 0 · CPU 13.4% · mem 202 MiB of 512 MiB (39%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 54.4 of 95.8 GB used

## Checkout
- main @ bae82b4 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-02 00:29 UTC (0m ago) · HEAD last moved 12-02 00:18 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-02 00:29 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-02 00:30 UTC (0m ago), exit 0, 3.2 s
- trader_autodeploy: last 12-02 00:07 UTC (23m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-02 00:29 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-02 00:29 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-02T00:30:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"bae82b4","head_moved":"2026-12-02T00:18:52+00:00","last_fetch":"2026-12-02T00:29:27+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":231.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":180882},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":3830681},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":13.9,"restarts":53,"service":"dashboard","state":"running","uptime_s":2620157},{"commit":null,"cpu_pct":4.83,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.9,"restarts":0,"service":"db","state":"running","uptime_s":3830681},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1836741},{"commit":null,"cpu_pct":0.24,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":56.0,"restarts":0,"service":"lab-api","state":"running","uptime_s":180882},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":190.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":180882},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":918.0,"restarts":0,"service":"research","state":"running","uptime_s":180882},{"commit":"efc9857b8379","cpu_pct":13.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":202.1,"restarts":0,"service":"trader","state":"running","uptime_s":180882}],"cron":{"lab_ops":{"at":"2026-12-02T00:29:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-02T00:30:04+00:00","exit":0,"seconds":3.2},"trader_autodeploy":{"at":"2026-12-02T00:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":54.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-02T00:29:52+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-02T00:29:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
