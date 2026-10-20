# VPS · 2026-10-20 17:05 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 54m · restarts 2 · CPU 0.0% · mem 77 MiB of 1984 MiB (4%)
- **autoheal** running (healthy) · up 2d 0h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 2h 53m · restarts 15 · CPU 0.3% · mem 118 MiB of 256 MiB (46%)
- **db** running (healthy) · up 2d 0h · restarts 0 · CPU 0.0% · mem 46 MiB of 128 MiB (36%)
- **harvester** running · up 2h 54m · restarts 0 · CPU 115.6% · mem 655 MiB of 1024 MiB (64%)
- **lab-api** running (healthy) · up 2h 54m · restarts 2 · CPU 1.3% · mem 64 MiB of 256 MiB (25%)
- **lab-sync** running · up 2h 53m · restarts 3 · CPU 0.5% · mem 118 MiB of 256 MiB (46%)
- **research** running · up 2h 53m · restarts 3 · CPU 0.0% · mem 950 MiB of 5632 MiB (17%)
- **trader** running (healthy) · up 3h 19m · restarts 0 · CPU 61.8% · mem 190 MiB of 512 MiB (37%)

## Disk
- data/: 6.14 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 22.3 of 95.8 GB used

## Checkout
- main @ 14bf691 (code 4ad3e89) · behind main 0 (as of the last fetch) · 0 changed tracked file(s)
- last fetch 10-20 17:04 UTC (0m ago) · HEAD last moved 10-20 17:04 UTC (0m ago)
- lock files: none

## Code each service runs
- analyzer 4ad3e89 · dashboard 4ad3e89 · lab-api 4ad3e89 · lab-sync 4ad3e89 · research 4ad3e89 · trader a21d698 · main's code 4ad3e89

## Cron
- lab_ops: last 10-20 17:04 UTC (0m ago), exit 0, 1.7 s
- lab_watchdog: last 10-20 17:05 UTC (-1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-20 16:07 UTC (58m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-20 17:04 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader f0f3678eccaa · Lab f0f3678eccaa · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-20 17:04 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-20T17:05:01+00:00","checkout":{"behind":0,"branch":"main","changed":0,"code_commit":"4ad3e89","commit":"14bf691","head_moved":"2026-10-20T17:04:44+00:00","last_fetch":"2026-10-20T17:04:44+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"4ad3e89","dashboard":"4ad3e89","lab-api":"4ad3e89","lab-sync":"4ad3e89","research":"4ad3e89","trader":"a21d698"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1984,"mem_mib":77.0,"restarts":2,"service":"analyzer","state":"running","uptime_s":10456},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":175178},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":117.9,"restarts":15,"service":"dashboard","state":"running","uptime_s":10433},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":45.6,"restarts":0,"service":"db","state":"running","uptime_s":175178},{"commit":null,"cpu_pct":115.62,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":655.0,"restarts":0,"service":"harvester","state":"running","uptime_s":10453},{"commit":null,"cpu_pct":1.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":63.9,"restarts":2,"service":"lab-api","state":"running","uptime_s":10454},{"commit":null,"cpu_pct":0.53,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":118.2,"restarts":3,"service":"lab-sync","state":"running","uptime_s":10434},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":949.8,"restarts":3,"service":"research","state":"running","uptime_s":10408},{"commit":"a21d6984b525","cpu_pct":61.78,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":189.5,"restarts":0,"service":"trader","state":"running","uptime_s":11962}],"cron":{"lab_ops":{"at":"2026-10-20T17:04:04+00:00","exit":0,"seconds":1.7},"lab_watchdog":{"at":"2026-10-20T17:05:02+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-20T16:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.14,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":22.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-20T17:04:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"f0f3678eccaa","bundle_pending":null,"lab_bundle":"f0f3678eccaa","last_ok":"2026-10-20T17:04:39+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
