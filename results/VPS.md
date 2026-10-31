# VPS · 2026-10-31 20:06 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 21h · restarts 15 · CPU 4.9% · mem 237 MiB of 3008 MiB (8%)
- **autoheal** running (healthy) · up 13d 3h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2d 21h · restarts 50 · CPU 0.2% · mem 100 MiB of 256 MiB (39%)
- **db** running (healthy) · up 13d 3h · restarts 0 · CPU 9.8% · mem 36 MiB of 128 MiB (28%)
- **harvester** running · up 9m · restarts 9 · CPU 9.8% · mem 417 MiB of 1152 MiB (36%)
- **lab-api** running (healthy) · up 2d 21h · restarts 15 · CPU 1.0% · mem 15 MiB of 192 MiB (8%)
- **lab-sync** running · up 2d 21h · restarts 15 · CPU 0.0% · mem 301 MiB of 384 MiB (78%)
- **research** running · up 2d 21h · restarts 15 · CPU 0.0% · mem 954 MiB of 4096 MiB (23%)
- **trader** running (healthy) · up 5d 6h · restarts 0 · CPU 0.9% · mem 197 MiB of 512 MiB (39%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.0 of 95.8 GB used

## Checkout
- main @ 1458357 (code 8e000b2) · behind main 0 (as of the last fetch) · 3 changed tracked file(s)
- last fetch 10-31 20:05 UTC (0m ago) · HEAD last moved 10-31 19:51 UTC (14m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-31 20:05 UTC (1m ago), exit 0, 0.3 s
- lab_watchdog: last 10-31 20:05 UTC (1m ago), exit 0, 3.5 s
- trader_autodeploy: last 10-31 19:07 UTC (59m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-31 20:05 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 39b887a26866 · Lab 39b887a26866 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-31 20:05 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-31T20:06:05+00:00","checkout":{"behind":0,"branch":"main","changed":3,"code_commit":"8e000b2","commit":"1458357","head_moved":"2026-10-31T19:51:49+00:00","last_fetch":"2026-10-31T20:05:38+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":4.9,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":236.8,"restarts":15,"service":"analyzer","state":"running","uptime_s":251274},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1136442},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":100.0,"restarts":50,"service":"dashboard","state":"running","uptime_s":251450},{"commit":null,"cpu_pct":9.8,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":36.2,"restarts":0,"service":"db","state":"running","uptime_s":1136442},{"commit":null,"cpu_pct":9.81,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":417.4,"restarts":9,"service":"harvester","state":"running","uptime_s":579},{"commit":null,"cpu_pct":1.01,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":15.1,"restarts":15,"service":"lab-api","state":"running","uptime_s":251489},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":384,"mem_mib":300.9,"restarts":15,"service":"lab-sync","state":"running","uptime_s":251503},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":954.0,"restarts":15,"service":"research","state":"running","uptime_s":251449},{"commit":"efc9857b8379","cpu_pct":0.92,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.4,"restarts":0,"service":"trader","state":"running","uptime_s":455907}],"cron":{"lab_ops":{"at":"2026-10-31T20:05:02+00:00","exit":0,"seconds":0.3},"lab_watchdog":{"at":"2026-10-31T20:05:05+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-10-31T19:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.0},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-31T20:05:45+00:00"},"trader":{"broker_connected":true,"bundle_applied":"39b887a26866","bundle_pending":null,"lab_bundle":"39b887a26866","last_ok":"2026-10-31T20:05:36+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
