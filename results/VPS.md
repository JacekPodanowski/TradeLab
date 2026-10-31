# VPS · 2026-10-31 21:34 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 23h · restarts 15 · CPU 0.0% · mem 206 MiB of 3008 MiB (7%)
- **autoheal** running (healthy) · up 13d 5h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 2d 23h · restarts 50 · CPU 40.7% · mem 96 MiB of 256 MiB (37%)
- **db** running (healthy) · up 13d 5h · restarts 0 · CPU 0.0% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 7m · restarts 10 · CPU 4.3% · mem 430 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 2d 23h · restarts 15 · CPU 0.4% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 23h · restarts 15 · CPU 0.0% · mem 280 MiB of 384 MiB (73%)
- **research** running · up 2d 23h · restarts 15 · CPU 0.0% · mem 961 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 5d 8h · restarts 0 · CPU 0.5% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 08a823a (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-31 21:33 UTC (0m ago) · HEAD last moved 10-31 21:26 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 21:33 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-31 21:30 UTC (3m ago), exit 0, 3.5 s
- trader_autodeploy: last 10-31 21:07 UTC (27m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 21:33 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 21:32 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T21:34:03+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"08a823a","head_moved":"2026-10-31T21:26:20+00:00","last_fetch":"2026-10-31T21:33:41+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":206.4,"restarts":15,"service":"analyzer","state":"running","uptime_s":256552},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1141720},{"commit":null,"cpu_pct":40.73,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":95.9,"restarts":50,"service":"dashboard","state":"running","uptime_s":256729},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":35.5,"restarts":0,"service":"db","state":"running","uptime_s":1141720},{"commit":null,"cpu_pct":4.26,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":430.4,"restarts":10,"service":"harvester","state":"running","uptime_s":435},{"commit":null,"cpu_pct":0.4,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.2,"restarts":15,"service":"lab-api","state":"running","uptime_s":256767},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":279.6,"restarts":15,"service":"lab-sync","state":"running","uptime_s":256782},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":960.8,"restarts":15,"service":"research","state":"running","uptime_s":256728},{"commit":"efc9857b8379","cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":195.9,"restarts":0,"service":"trader","state":"running","uptime_s":461186}],"cron":{"lab_ops":{"at":"2026-10-31T21:33:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-31T21:30:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-10-31T21:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T21:32:09+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T21:33:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
