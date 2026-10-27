# VPS · 2026-10-27 10:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 13m · restarts 4 · CPU 0.0% · mem 79 MiB of 3008 MiB (3%)
- **autoheal** running (healthy) · up 8d 18h · restarts 0 · CPU 0.0% · mem 8 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 8h 16m · restarts 39 · CPU 0.6% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 8d 18h · restarts 0 · CPU 0.0% · mem 49 MiB of 128 MiB (38%)
- **harvester** running · up 11m · restarts 144 · CPU 5.7% · mem 414 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 8h 16m · restarts 4 · CPU 2.0% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 8h 16m · restarts 4 · CPU 0.0% · mem 139 MiB of 256 MiB (54%)
- **research** running · up 8h 15m · restarts 4 · CPU 0.0% · mem 855 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 21h 1m · restarts 0 · CPU 3.1% · mem 212 MiB of 512 MiB (41%)

## Disk
- data/: 6.42 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 32.8 of 95.8 GB used

## Checkout
- main @ e3ed2eb (code 7b0a69d) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-27 10:28 UTC (0m ago) · HEAD last moved 10-27 10:20 UTC (9m ago)
- lock files: none

## Code each service runs
- analyzer 7b0a69d · dashboard 7b0a69d · lab-api 7b0a69d · lab-sync 7b0a69d · research 7b0a69d · trader efc9857 · main's code 7b0a69d

## Cron
- lab_ops: last 10-27 10:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-27 10:25 UTC (3m ago), exit 0, 3.8 s
- trader_autodeploy: last 10-27 10:07 UTC (22m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-27 10:28 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader be2e86e98ef9 · Lab be2e86e98ef9 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-27 10:28 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-27T10:29:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"7b0a69d","commit":"e3ed2eb","head_moved":"2026-10-27T10:20:04+00:00","last_fetch":"2026-10-27T10:28:35+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"7b0a69d","dashboard":"7b0a69d","lab-api":"7b0a69d","lab-sync":"7b0a69d","research":"7b0a69d","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":79.3,"restarts":4,"service":"analyzer","state":"running","uptime_s":29586},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.7,"restarts":0,"service":"autoheal","state":"running","uptime_s":756220},{"commit":null,"cpu_pct":0.6,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":39,"service":"dashboard","state":"running","uptime_s":29772},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":48.9,"restarts":0,"service":"db","state":"running","uptime_s":756220},{"commit":null,"cpu_pct":5.74,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":413.5,"restarts":144,"service":"harvester","state":"running","uptime_s":700},{"commit":null,"cpu_pct":1.99,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.9,"restarts":4,"service":"lab-api","state":"running","uptime_s":29773},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":139.4,"restarts":4,"service":"lab-sync","state":"running","uptime_s":29779},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":855.4,"restarts":4,"service":"research","state":"running","uptime_s":29755},{"commit":"efc9857b8379","cpu_pct":3.1,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":212.0,"restarts":0,"service":"trader","state":"running","uptime_s":75686}],"cron":{"lab_ops":{"at":"2026-10-27T10:28:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-27T10:25:05+00:00","exit":0,"seconds":3.8},"trader_autodeploy":{"at":"2026-10-27T10:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.42,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":32.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-27T10:28:58+00:00"},"trader":{"broker_connected":true,"bundle_applied":"be2e86e98ef9","bundle_pending":null,"lab_bundle":"be2e86e98ef9","last_ok":"2026-10-27T10:28:33+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
