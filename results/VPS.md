# VPS · 2026-11-01 11:29 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 13h 22m · restarts 16 · CPU 0.0% · mem 189 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 13d 19h · restarts 0 · CPU 6.4% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 13h 23m · restarts 51 · CPU 5.5% · mem 70 MiB of 256 MiB (27%)
- **db** running (healthy) · up 13d 19h · restarts 0 · CPU 7.3% · mem 32 MiB of 128 MiB (25%)
- **harvester** running · up 1h 22m · restarts 15 · CPU 33.7% · mem 403 MiB of 1152 MiB (35%)
- **lab-api** running (healthy) · up 13h 24m · restarts 16 · CPU 2.6% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 13h 24m · restarts 16 · CPU 0.6% · mem 150 MiB of 512 MiB (29%)
- **research** running · up 13h 23m · restarts 16 · CPU 109.0% · mem 897 MiB of 4096 MiB (22%)
- **trader** running (healthy) · up 5d 22h · restarts 0 · CPU 191.3% · mem 224 MiB of 512 MiB (44%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 42.4 of 95.8 GB used

## Checkout
- main @ 1921d77 (code 00e5eba) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 11-01 11:28 UTC (0m ago) · HEAD last moved 11-01 11:15 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 00e5eba · dashboard 00e5eba · lab-api 00e5eba · lab-sync 00e5eba · research 00e5eba · trader efc9857 · main's code 00e5eba

## Cron
- lab_ops: last 11-01 11:28 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-01 11:25 UTC (3m ago), exit 0, 3.5 s
- trader_autodeploy: last 11-01 11:07 UTC (21m ago), exit 0, 7.4 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-01 11:28 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-01 11:27 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-01T11:29:04+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"00e5eba","commit":"1921d77","head_moved":"2026-11-01T11:15:52+00:00","last_fetch":"2026-11-01T11:28:40+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"00e5eba","dashboard":"00e5eba","lab-api":"00e5eba","lab-sync":"00e5eba","research":"00e5eba","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":188.7,"restarts":16,"service":"analyzer","state":"running","uptime_s":48170},{"commit":null,"cpu_pct":6.38,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1191821},{"commit":null,"cpu_pct":5.5,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":70.2,"restarts":51,"service":"dashboard","state":"running","uptime_s":48214},{"commit":null,"cpu_pct":7.29,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":31.9,"restarts":0,"service":"db","state":"running","uptime_s":1191821},{"commit":null,"cpu_pct":33.72,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":403.4,"restarts":15,"service":"harvester","state":"running","uptime_s":4947},{"commit":null,"cpu_pct":2.62,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":64.3,"restarts":16,"service":"lab-api","state":"running","uptime_s":48254},{"commit":null,"cpu_pct":0.55,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":149.5,"restarts":16,"service":"lab-sync","state":"running","uptime_s":48266},{"commit":null,"cpu_pct":109.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":896.8,"restarts":16,"service":"research","state":"running","uptime_s":48236},{"commit":"efc9857b8379","cpu_pct":191.31,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":224.5,"restarts":0,"service":"trader","state":"running","uptime_s":511286}],"cron":{"lab_ops":{"at":"2026-11-01T11:28:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-01T11:25:06+00:00","exit":0,"seconds":3.5},"trader_autodeploy":{"at":"2026-11-01T11:07:09+00:00","exit":0,"seconds":7.4}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":42.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-01T11:27:11+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-01T11:28:37+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
