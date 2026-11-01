# VPS · 2026-11-01 06:10 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 8h 3m · restarts 16 · CPU 0.0% · mem 186 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 13h · restarts 0 · CPU 4.1% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 8h 4m · restarts 51 · CPU 0.5% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 13d 13h · restarts 0 · CPU 0.0% · mem 31 MiB of 128 MiB (25%)
- **harvester** running · up 7h 12m · restarts 11 · CPU 11.8% · mem 469 MiB of 1152 MiB (41%)
- **lab-api** running (healthy) · up 8h 5m · restarts 16 · CPU 0.4% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 8h 5m · restarts 16 · CPU 0.0% · mem 143 MiB of 512 MiB (28%)
- **research** running · up 8h 4m · restarts 16 · CPU 0.0% · mem 741 MiB of 4096 MiB (18%)
- **trader** running (healthy) · up 5d 16h · restarts 0 · CPU 3.4% · mem 196 MiB of 512 MiB (38%)

## Disk
- data/: 6.56 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.2 of 95.8 GB used

## Checkout
- main @ 9b2b237 (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 06:09 UTC (0m ago) · HEAD last moved 11-01 05:59 UTC (10m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 06:09 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 06:10 UTC (0m ago), exit 0, 4.7 s
- trader_autodeploy: last 11-01 06:07 UTC (3m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 06:09 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 8f85b031c125 · Lab 8f85b031c125 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 06:09 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T06:10:07+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"9b2b237","head_moved":"2026-11-01T05:59:22+00:00","last_fetch":"2026-11-01T06:09:49+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.3,"restarts":16,"service":"analyzer","state":"running","uptime_s":29033},{"commit":null,"cpu_pct":4.06,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":1172683},{"commit":null,"cpu_pct":0.52,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.9,"restarts":51,"service":"dashboard","state":"running","uptime_s":29077},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.4,"restarts":0,"service":"db","state":"running","uptime_s":1172683},{"commit":null,"cpu_pct":11.76,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":468.8,"restarts":11,"service":"harvester","state":"running","uptime_s":25971},{"commit":null,"cpu_pct":0.41,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.2,"restarts":16,"service":"lab-api","state":"running","uptime_s":29117},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":142.8,"restarts":16,"service":"lab-sync","state":"running","uptime_s":29128},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":741.1,"restarts":16,"service":"research","state":"running","uptime_s":29099},{"commit":"efc9857b8379","cpu_pct":3.44,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":196.3,"restarts":0,"service":"trader","state":"running","uptime_s":492149}],"cron":{"lab_ops":{"at":"2026-11-01T06:09:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T06:10:06+00:00","exit":0,"seconds":4.7},"trader_autodeploy":{"at":"2026-11-01T06:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.56,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T06:09:49+00:00"},"trader":{"broker_connected":true,"bundle_applied":"8f85b031c125","bundle_pending":null,"lab_bundle":"8f85b031c125","last_ok":"2026-11-01T06:09:47+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
