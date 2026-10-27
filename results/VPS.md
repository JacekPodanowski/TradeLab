# VPS · 2026-10-27 10:40 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 24m · restarts 4 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 18h · restarts 0 · CPU 11.3% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 8h 27m · restarts 39 · CPU 8.4% · mem 155 MiB of 256 MiB (61%)
- **db** running (healthy) · up 8d 18h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 22m · restarts 144 · CPU 0.0% · mem 18 MiB of 1152 MiB (2%)
- **lab-api** running (healthy) · up 8h 27m · restarts 4 · CPU 11.3% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 8h 27m · restarts 4 · CPU 0.3% · mem 140 MiB of 256 MiB (55%)
- **research** running · up 8h 26m · restarts 4 · CPU 182.9% · mem 1060 MiB of 4096 MiB (26%)
- **trader** running (healthy) · up 21h 12m · restarts 0 · CPU 16.4% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ 0be5864 (code 7b0a69d) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-27 10:39 UTC (0m ago) · HEAD last moved 10-27 10:33 UTC (6m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 10:39 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 10:40 UTC (0m ago), exit 0, 2.1 s
- trader_autodeploy: last 10-27 10:07 UTC (33m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 10:39 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 10:39 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T10:40:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"7b0a69d","commit":"0be5864","head_moved":"2026-10-27T10:33:53+00:00","last_fetch":"2026-10-27T10:39:18+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":30246},{"commit":null,"cpu_pct":11.34,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":756881},{"commit":null,"cpu_pct":8.4,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":155.1,"restarts":39,"service":"dashboard","state":"running","uptime_s":30433},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.9,"restarts":0,"service":"db","state":"running","uptime_s":756881},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":18.2,"restarts":144,"service":"harvester","state":"running","uptime_s":1361},{"commit":null,"cpu_pct":11.3,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.9,"restarts":4,"service":"lab-api","state":"running","uptime_s":30434},{"commit":null,"cpu_pct":0.32,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":139.6,"restarts":4,"service":"lab-sync","state":"running","uptime_s":30440},{"commit":null,"cpu_pct":182.91,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1059.8,"restarts":4,"service":"research","state":"running","uptime_s":30416},{"commit":"efc9857b8379","cpu_pct":16.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.0,"restarts":0,"service":"trader","state":"running","uptime_s":76347}],"cron":{"lab_ops":{"at":"2026-10-27T10:39:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T10:40:03+00:00","exit":0,"seconds":2.1},"trader_autodeploy":{"at":"2026-10-27T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T10:39:24+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T10:39:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
