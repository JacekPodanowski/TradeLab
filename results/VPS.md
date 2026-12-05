# VPS · 2026-12-05 03:03 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 5d 4h · restarts 0 · CPU 0.0% · mem 261 MiB of 3072 MiB (9%)
- **autoheal** running (healthy) · up 47d 10h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 33d 10h · restarts 53 · CPU 0.2% · mem 14 MiB of 320 MiB (4%)
- **db** running (healthy) · up 47d 10h · restarts 0 · CPU 0.0% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 24d 8h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 5d 4h · restarts 0 · CPU 20.0% · mem 38 MiB of 192 MiB (20%)
- **lab-sync** running · up 5d 4h · restarts 0 · CPU 0.0% · mem 298 MiB of 576 MiB (52%)
- **research** running · up 5d 4h · restarts 0 · CPU 203.9% · mem 1461 MiB of 4096 MiB (36%)
- **trader** running (healthy) · up 5d 4h · restarts 0 · CPU 2.4% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 7.0 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.8 of 95.8 GB used

## Checkout
- main @ 59c7be4 (code 5dc714a) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 12-05 03:02 UTC (0m ago) · HEAD last moved 12-05 02:54 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-05 03:02 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 12-05 03:00 UTC (3m ago), exit 0, 1.4 s
- trader_autodeploy: last 12-05 02:07 UTC (56m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-05 03:02 UTC (0m ago)) · broker connected · 8 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-05 03:02 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-05T03:03:04+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"5dc714a","commit":"59c7be4","head_moved":"2026-12-05T02:54:49+00:00","last_fetch":"2026-12-05T03:02:16+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":261.3,"restarts":0,"service":"analyzer","state":"running","uptime_s":449261},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.3,"restarts":0,"service":"autoheal","state":"running","uptime_s":4099061},{"commit":null,"cpu_pct":0.21,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":13.8,"restarts":53,"service":"dashboard","state":"running","uptime_s":2888536},{"commit":null,"cpu_pct":0.01,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":47.2,"restarts":0,"service":"db","state":"running","uptime_s":4099061},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":2105120},{"commit":null,"cpu_pct":19.99,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":38.5,"restarts":0,"service":"lab-api","state":"running","uptime_s":449261},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":298.4,"restarts":0,"service":"lab-sync","state":"running","uptime_s":449261},{"commit":null,"cpu_pct":203.92,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":1461.2,"restarts":0,"service":"research","state":"running","uptime_s":449261},{"commit":"efc9857b8379","cpu_pct":2.41,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":193.0,"restarts":0,"service":"trader","state":"running","uptime_s":449261}],"cron":{"lab_ops":{"at":"2026-12-05T03:02:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-12-05T03:00:03+00:00","exit":0,"seconds":1.4},"trader_autodeploy":{"at":"2026-12-05T02:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":7.0,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.8},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-05T03:02:40+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-05T03:02:14+00:00","mode":"<hidden>","online":true,"orders":0,"positions":8,"role":"primary"}}
```
