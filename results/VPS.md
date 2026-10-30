# VPS · 2026-10-30 19:13 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 20h · restarts 15 · CPU 0.0% · mem 179 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 12d 2h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 20h · restarts 50 · CPU 0.3% · mem 17 MiB of 256 MiB (7%)
- **db** running (healthy) · up 12d 2h · restarts 0 · CPU 0.0% · mem 35 MiB of 128 MiB (28%)
- **harvester** running · up 33m · restarts 22 · CPU 2.8% · mem 409 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 1d 20h · restarts 15 · CPU 0.6% · mem 24 MiB of 192 MiB (12%)
- **lab-sync** running · up 1d 20h · restarts 15 · CPU 0.0% · mem 199 MiB of 320 MiB (62%)
- **research** running · up 1d 20h · restarts 15 · CPU 0.0% · mem 1010 MiB of 4096 MiB (25%)
- **trader** running (healthy) · up 4d 5h · restarts 0 · CPU 3.2% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ 7f70c58 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-30 19:12 UTC (0m ago) · HEAD last moved 10-30 18:57 UTC (15m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 19:12 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-30 19:10 UTC (2m ago), exit 0, 1.7 s
- trader_autodeploy: last 10-30 19:07 UTC (6m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 19:12 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 19:12 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T19:13:01+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"7f70c58","head_moved":"2026-10-30T18:57:45+00:00","last_fetch":"2026-10-30T19:12:25+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":178.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":161690},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1046858},{"commit":null,"cpu_pct":0.3,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":16.7,"restarts":50,"service":"dashboard","state":"running","uptime_s":161867},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.3,"restarts":0,"service":"db","state":"running","uptime_s":1046858},{"commit":null,"cpu_pct":2.79,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":408.7,"restarts":22,"service":"harvester","state":"running","uptime_s":2030},{"commit":null,"cpu_pct":0.57,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":24.0,"restarts":15,"service":"lab-api","state":"running","uptime_s":161905},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":199.0,"restarts":15,"service":"lab-sync","state":"running","uptime_s":161920},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1010.0,"restarts":15,"service":"research","state":"running","uptime_s":161866},{"commit":"efc9857b8379","cpu_pct":3.16,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.2,"restarts":0,"service":"trader","state":"running","uptime_s":366324}],"cron":{"lab_ops":{"at":"2026-10-30T19:12:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-30T19:10:03+00:00","exit":0,"seconds":1.7},"trader_autodeploy":{"at":"2026-10-30T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T19:12:43+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T19:12:23+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
