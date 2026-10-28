# VPS · 2026-10-28 09:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 6m · restarts 13 · CPU 0.0% · mem 48 MiB of 3008 MiB (2%)
- **autoheal** running (healthy) · up 9d 17h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 9m · restarts 48 · CPU 0.7% · mem 66 MiB of 256 MiB (26%)
- **db** running (healthy) · up 9d 17h · restarts 0 · CPU 0.0% · mem 42 MiB of 128 MiB (33%)
- **harvester** running · up 13m · restarts 1 · CPU 2.5% · mem 454 MiB of 1152 MiB (39%)
- **lab-api** running (healthy) · up 10m · restarts 13 · CPU 0.9% · mem 64 MiB of 192 MiB (33%)
- **lab-sync** running · up 10m · restarts 13 · CPU 108.2% · mem 104 MiB of 256 MiB (41%)
- **research** running · up 7m · restarts 13 · CPU 109.7% · mem 1450 MiB of 4096 MiB (35%)
- **trader** running (healthy) · up 1d 20h · restarts 0 · CPU 45.4% · mem 205 MiB of 512 MiB (40%)

## Disk
- data/: 6.43 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 34.0 of 95.8 GB used

## Checkout
- main @ b40be47 (code 83dcee9) · behind main 1 (as of the last fetch) · 22 changed tracked file(s)
- last fetch 10-28 09:31 UTC (0m ago) · HEAD last moved 10-28 09:26 UTC (5m ago)
- lock files: none

## Code each service runs
- analyzer 83dcee9 · dashboard 83dcee9 · lab-api 83dcee9 · lab-sync 83dcee9 · research 83dcee9 · trader efc9857 · main's code 83dcee9

## Cron
- lab_ops: last 10-28 09:31 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-28 09:30 UTC (1m ago), exit 0, 4.3 s
- trader_autodeploy: last 10-28 09:07 UTC (24m ago), exit 0, 3.9 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-28 09:32 UTC (-1m ago)) · broker connected · 10 position(s), 0 order(s)
- bundle: Trader 84b4b781f7dd · Lab 84b4b781f7dd · the same

## Research
- ON (default: default on) · queue 198 task(s), about 0.1 h · status 10-28 09:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-28T09:32:04+00:00","checkout":{"behind":1,"branch":"main","changed":22,"code_commit":"83dcee9","commit":"b40be47","head_moved":"2026-10-28T09:26:52+00:00","last_fetch":"2026-10-28T09:31:06+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"83dcee9","dashboard":"83dcee9","lab-api":"83dcee9","lab-sync":"83dcee9","research":"83dcee9","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":48.1,"restarts":13,"service":"analyzer","state":"running","uptime_s":362},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":839201},{"commit":null,"cpu_pct":0.66,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":65.8,"restarts":48,"service":"dashboard","state":"running","uptime_s":592},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":42.5,"restarts":0,"service":"db","state":"running","uptime_s":839201},{"commit":null,"cpu_pct":2.55,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":454.1,"restarts":1,"service":"harvester","state":"running","uptime_s":828},{"commit":null,"cpu_pct":0.95,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.6,"restarts":13,"service":"lab-api","state":"running","uptime_s":642},{"commit":null,"cpu_pct":108.16,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":103.9,"restarts":13,"service":"lab-sync","state":"running","uptime_s":639},{"commit":null,"cpu_pct":109.74,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1450.0,"restarts":13,"service":"research","state":"running","uptime_s":468},{"commit":"efc9857b8379","cpu_pct":45.42,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":204.9,"restarts":0,"service":"trader","state":"running","uptime_s":158667}],"cron":{"lab_ops":{"at":"2026-10-28T09:31:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-28T09:30:05+00:00","exit":0,"seconds":4.3},"trader_autodeploy":{"at":"2026-10-28T09:07:06+00:00","exit":0,"seconds":3.9}},"disk":{"data_gb":6.43,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":34.0},"errors":{},"research":{"cores_in_use":4,"next_change":null,"queue_eta_h":0.1,"queue_tasks":198,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-28T09:31:32+00:00"},"trader":{"broker_connected":true,"bundle_applied":"84b4b781f7dd","bundle_pending":null,"lab_bundle":"84b4b781f7dd","last_ok":"2026-10-28T09:32:06+00:00","mode":"<hidden>","online":true,"orders":0,"positions":10,"role":"primary"}}
```
