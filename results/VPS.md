# VPS · 2026-10-30 10:47 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 1d 12h · restarts 15 · CPU 0.0% · mem 179 MiB of 3008 MiB (6%)
- **autoheal** running (healthy) · up 11d 18h · restarts 0 · CPU 0.0% · mem 7 MiB of 64 MiB (11%)
- **dashboard** running (healthy) · up 1d 12h · restarts 50 · CPU 0.5% · mem 18 MiB of 256 MiB (7%)
- **db** running (healthy) · up 11d 18h · restarts 0 · CPU 0.0% · mem 38 MiB of 128 MiB (30%)
- **harvester** running · up 24m · restarts 16 · CPU 3.9% · mem 463 MiB of 1152 MiB (40%)
- **lab-api** running (healthy) · up 1d 12h · restarts 15 · CPU 0.3% · mem 16 MiB of 192 MiB (8%)
- **lab-sync** running · up 1d 12h · restarts 15 · CPU 0.1% · mem 195 MiB of 320 MiB (61%)
- **research** running · up 1d 12h · restarts 15 · CPU 101.4% · mem 820 MiB of 4096 MiB (20%)
- **trader** running (healthy) · up 3d 21h · restarts 0 · CPU 5.2% · mem 193 MiB of 512 MiB (38%)

## Disk
- data/: 6.54 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 40.3 of 95.8 GB used

## Checkout
- main @ cd162aa (code 8e000b2) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 10-30 10:46 UTC (0m ago) · HEAD last moved 10-30 10:35 UTC (11m ago)
- lock files: none

## Code each service runs
- analyzer 8e000b2 · dashboard 8e000b2 · lab-api 8e000b2 · lab-sync 8e000b2 · research 8e000b2 · trader efc9857 · main's code 8e000b2

## Cron
- lab_ops: last 10-30 10:46 UTC (0m ago), exit 0, 0.4 s
- lab_watchdog: last 10-30 10:45 UTC (1m ago), exit 0, 1.6 s
- trader_autodeploy: last 10-30 10:07 UTC (40m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-30 10:46 UTC (0m ago)) · broker connected · 9 position(s), 0 order(s)
- bundle: Trader 574deef82090 · Lab 574deef82090 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-30 10:45 UTC (1m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-10-30T10:47:01+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"8e000b2","commit":"cd162aa","head_moved":"2026-10-30T10:35:59+00:00","last_fetch":"2026-10-30T10:46:34+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"8e000b2","dashboard":"8e000b2","lab-api":"8e000b2","lab-sync":"8e000b2","research":"8e000b2","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3008,"mem_mib":179.1,"restarts":15,"service":"analyzer","state":"running","uptime_s":131330},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.2,"restarts":0,"service":"autoheal","state":"running","uptime_s":1016498},{"commit":null,"cpu_pct":0.54,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":18.3,"restarts":50,"service":"dashboard","state":"running","uptime_s":131507},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":38.5,"restarts":0,"service":"db","state":"running","uptime_s":1016498},{"commit":null,"cpu_pct":3.89,"exit_code":0,"health":null,"limit_mib":1152,"mem_mib":463.4,"restarts":16,"service":"harvester","state":"running","uptime_s":1463},{"commit":null,"cpu_pct":0.28,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":16.2,"restarts":15,"service":"lab-api","state":"running","uptime_s":131545},{"commit":null,"cpu_pct":0.07,"exit_code":0,"health":null,"limit_mib":320,"mem_mib":195.1,"restarts":15,"service":"lab-sync","state":"running","uptime_s":131560},{"commit":null,"cpu_pct":101.39,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":819.5,"restarts":15,"service":"research","state":"running","uptime_s":131506},{"commit":"efc9857b8379","cpu_pct":5.18,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":192.8,"restarts":0,"service":"trader","state":"running","uptime_s":335964}],"cron":{"lab_ops":{"at":"2026-10-30T10:46:02+00:00","exit":0,"seconds":0.4},"lab_watchdog":{"at":"2026-10-30T10:45:03+00:00","exit":0,"seconds":1.6},"trader_autodeploy":{"at":"2026-10-30T10:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.54,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":40.3},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-30T10:45:33+00:00"},"trader":{"broker_connected":true,"bundle_applied":"574deef82090","bundle_pending":null,"lab_bundle":"574deef82090","last_ok":"2026-10-30T10:46:30+00:00","mode":"<hidden>","online":true,"orders":0,"positions":9,"role":"primary"}}
```
