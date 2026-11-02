# VPS · 2026-11-02 03:18 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 10h 37m · restarts 2 · CPU 0.0% · mem 176 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 14d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 10h 37m · restarts 53 · CPU 3.8% · mem 68 MiB of 256 MiB (26%)
- **db** running (healthy) · up 14d 10h · restarts 0 · CPU 6.9% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 10h 24m · restarts 20 · CPU 6.2% · mem 421 MiB of 1152 MiB (37%)
- **lab-api** running (healthy) · up 10h 37m · restarts 2 · CPU 0.3% · mem 62 MiB of 192 MiB (32%)
- **lab-sync** running · up 10h 37m · restarts 2 · CPU 0.0% · mem 140 MiB of 512 MiB (27%)
- **research** running · up 10h 36m · restarts 2 · CPU 106.1% · mem 854 MiB of 4096 MiB (21%)
- **trader** running (healthy) · up 10h 57m · restarts 0 · CPU 4.8% · mem 198 MiB of 512 MiB (39%)

## Disk
- data/: 6.57 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 44.2 of 95.8 GB used

## Checkout
- main @ 989594a (code 5dc714a) · behind main 0 (as of the last fetch) · 4 changed tracked file(s)
- last fetch 11-02 03:17 UTC (0m ago) · HEAD last moved 11-02 03:10 UTC (7m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 11-02 03:17 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 11-02 03:15 UTC (3m ago), exit 0, 2.9 s
- trader_autodeploy: last 11-02 03:07 UTC (11m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 11-02 03:17 UTC (0m ago)) · broker connected · 6 position(s), 0 order(s)
- bundle: Trader 5608338d54a7 · Lab 5608338d54a7 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 11-02 03:17 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-11-02T03:18:08+00:00","checkout":{"behind":0,"branch":"main","changed":4,"code_commit":"5dc714a","commit":"989594a","head_moved":"2026-11-02T03:10:40+00:00","last_fetch":"2026-11-02T03:17:22+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":175.6,"restarts":2,"service":"analyzer","state":"running","uptime_s":38221},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":1248765},{"commit":null,"cpu_pct":3.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":67.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":38240},{"commit":null,"cpu_pct":6.86,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.5,"restarts":0,"service":"db","state":"running","uptime_s":1248765},{"commit":null,"cpu_pct":6.16,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":420.7,"restarts":20,"service":"harvester","state":"running","uptime_s":37482},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":62.2,"restarts":2,"service":"lab-api","state":"running","uptime_s":38274},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":512,"mem_mib":139.8,"restarts":2,"service":"lab-sync","state":"running","uptime_s":38238},{"commit":null,"cpu_pct":106.12,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":853.9,"restarts":2,"service":"research","state":"running","uptime_s":38209},{"commit":"efc9857b8379","cpu_pct":4.81,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":197.6,"restarts":0,"service":"trader","state":"running","uptime_s":39431}],"cron":{"lab_ops":{"at":"2026-11-02T03:17:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-11-02T03:15:04+00:00","exit":0,"seconds":2.9},"trader_autodeploy":{"at":"2026-11-02T03:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.57,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":44.2},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-11-02T03:17:39+00:00"},"trader":{"broker_connected":true,"bundle_applied":"5608338d54a7","bundle_pending":null,"lab_bundle":"5608338d54a7","last_ok":"2026-11-02T03:17:13+00:00","mode":"<hidden>","online":true,"orders":0,"positions":6,"role":"primary"}}
```
