# VPS · 2026-12-05 03:25 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5d 5h · restarts 0 · CPU 0.0% · mem 261 MiB of 3072 MiB (9%)
- **autoheal** running (healthy) · up 47d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 33d 10h · restarts 53 · CPU 0.3% · mem 17 MiB of 320 MiB (5%)
- **db** running (healthy) · up 47d 10h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 24d 9h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 5d 5h · restarts 0 · CPU 2.9% · mem 23 MiB of 192 MiB (12%)
- **lab-sync** running · up 5d 5h · restarts 0 · CPU 0.4% · mem 298 MiB of 576 MiB (52%)
- **research** running · up 5d 5h · restarts 0 · CPU 0.0% · mem 1041 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 5d 5h · restarts 0 · CPU 1.6% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.6 of 95.8 GB used

## Checkout
- main @ bf634d0 (code 5dc714a) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 12-05 03:24 UTC (0m ago) · HEAD last moved 12-05 03:10 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-05 03:24 UTC (1m ago), exit 0, 0.0 s
- lab_watchdog: last 12-05 03:25 UTC (0m ago), exit 0, 1.6 s
- trader_autodeploy: last 12-05 03:07 UTC (18m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-05 03:24 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-05 03:24 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-05T03:25:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"5dc714a","commit":"bf634d0","head_moved":"2026-12-05T03:10:46+00:00","last_fetch":"2026-12-05T03:24:39+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":261.3,"restarts":0,"service":"analyzer","state":"running","uptime_s":450582},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":4100381},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":17.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":2889857},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.1,"restarts":0,"service":"db","state":"running","uptime_s":4100381},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":2106441},{"commit":null,"cpu_pct":2.94,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":23.3,"restarts":0,"service":"lab-api","state":"running","uptime_s":450582},{"commit":null,"cpu_pct":0.42,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":298.1,"restarts":0,"service":"lab-sync","state":"running","uptime_s":450582},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1041.4,"restarts":0,"service":"research","state":"running","uptime_s":450582},{"commit":"efc9857b8379","cpu_pct":1.59,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.9,"restarts":0,"service":"trader","state":"running","uptime_s":450582}],"cron":{"lab_ops":{"at":"2026-12-05T03:24:01+00:00","exit":0,"seconds":0.0},"lab_watchdog":{"at":"2026-12-05T03:25:04+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-12-05T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.6},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-05T03:24:41+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-05T03:24:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
