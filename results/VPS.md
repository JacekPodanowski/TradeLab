# VPS · 2026-11-02 17:32 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 0h · restarts 2 · CPU 0.0% · mem 187 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 15d 1h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 0h · restarts 53 · CPU 1.4% · mem 68 MiB of 256 MiB (27%)
- **db** running (healthy) · up 15d 1h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 11h 15m · restarts 21 · CPU 7.0% · mem 388 MiB of 1152 MiB (34%)
- **lab-api** running (healthy) · up 1d 0h · restarts 2 · CPU 0.2% · mem 63 MiB of 192 MiB (33%)
- **lab-sync** running · up 1d 0h · restarts 2 · CPU 0.0% · mem 172 MiB of 512 MiB (34%)
- **research** running · up 1d 0h · restarts 2 · CPU 108.5% · mem 880 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 1d 1h · restarts 0 · CPU 5.5% · mem 201 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.5 of 95.8 GB used

## Checkout
- main @ c5cd23f (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-02 17:32 UTC (0m ago) · HEAD last moved 11-02 17:20 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 17:31 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 11-02 17:30 UTC (2m ago), exit 0, 4.5 s
- trader_autodeploy: last 11-02 17:07 UTC (24m ago), exit 0, 6.5 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 17:31 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 17:31 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-harvester: 2026-11-02 06:16:07 UTC (1×): `2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container`

```json vps-facts
{"at":"2026-11-02T17:32:05+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"c5cd23f","head_moved":"2026-11-02T17:20:23+00:00","last_fetch":"2026-11-02T17:32:02+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":186.8,"restarts":2,"service":"analyzer","state":"running","uptime_s":89459},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.1,"restarts":0,"service":"autoheal","state":"running","uptime_s":1300002},{"commit":null,"cpu_pct":1.42,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":89478},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.8,"restarts":0,"service":"db","state":"running","uptime_s":1300002},{"commit":null,"cpu_pct":6.98,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":388.3,"restarts":21,"service":"harvester","state":"running","uptime_s":40557},{"commit":null,"cpu_pct":0.25,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":63.4,"restarts":2,"service":"lab-api","state":"running","uptime_s":89511},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":172.5,"restarts":2,"service":"lab-sync","state":"running","uptime_s":89475},{"commit":null,"cpu_pct":108.52,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":880.4,"restarts":2,"service":"research","state":"running","uptime_s":89447},{"commit":"efc9857b8379","cpu_pct":5.45,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":200.9,"restarts":0,"service":"trader","state":"running","uptime_s":90668}],"cron":{"lab_ops":{"at":"2026-11-02T17:31:02+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-11-02T17:30:05+00:00","exit":0,"seconds":4.5},"trader_autodeploy":{"at":"2026-11-02T17:07:08+00:00","exit":0,"seconds":6.5}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.5},"errors":{"tradelab-harvester":{"count":1,"last":"2026-11-02 06:16:07","line":"2026-11-02 06:16:06,966 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-01T17:38:39Z and none succeeded (reasons: stalled 48); exiting so Docker restarts the container"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T17:31:13+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T17:31:56+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
