# VPS · 2026-10-12 04:46 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2h 54m · restarts 22 · CPU 0.0% · mem 252 MiB of 768 MiB (33%)
- **autoheal** running (healthy) · up 1d 9h · restarts 0 · CPU 6.9% · mem 6 MiB of 64 MiB (10%)
- **db** running (healthy) · up 9h 34m · restarts 0 · CPU 0.0% · mem 25 MiB of 320 MiB (8%)
- **harvester** running · up 19h 30m · restarts 0 · CPU 0.0% · mem 41 MiB of 1024 MiB (4%)
- **lab-api** running (healthy) · up 2h 58m · restarts 16 · CPU 0.8% · mem 62 MiB of 256 MiB (24%)
- **lab-sync** running · up 2h 59m · restarts 22 · CPU 0.0% · mem 93 MiB of 256 MiB (36%)
- **research** running · up 2h 58m · restarts 23 · CPU 0.0% · mem 278 MiB of 5632 MiB (5%)
- **trader** running (healthy) · up 1h 37m · restarts 0 · CPU 0.3% · mem 68 MiB of 256 MiB (27%)

## Disk
- data/: 5.04 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 21.8 of 95.8 GB used

## Checkout
- main @ 977d2f9 (code 737a6e7) · behind main 0 (as of the last fetch) · 1 changed tracked file(s)
- last fetch 10-12 04:45 UTC (0m ago) · HEAD last moved 10-12 04:37 UTC (8m ago)
- lock files: none

## Code each service runs
- analyzer 737a6e7 · dashboard 7d3ab9f · lab-api 737a6e7 · lab-sync 737a6e7 · research 737a6e7 · trader 1a80d4c · main's code 737a6e7

## Cron
- lab_ops: last 10-12 04:45 UTC (1m ago), exit 0, 0.1 s
- lab_watchdog: last 10-12 04:45 UTC (1m ago), exit 0, 0.8 s
- trader_autodeploy: last 10-12 04:07 UTC (39m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 10-12 04:45 UTC (0m ago)) · broker connected · 0 position(s), 0 order(s)
- bundle: Trader ec124a5992c1 · Lab ec124a5992c1 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 10-12 04:46 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- tradelab-research: 2026-10-12 01:36:30 UTC (1×): `BrokenPipeError: [Errno 32] Broken pipe`

```json vps-facts
{"at":"2026-10-12T04:46:03+00:00","checkout":{"behind":0,"branch":"main","changed":1,"code_commit":"737a6e7","commit":"977d2f9","head_moved":"2026-10-12T04:37:13+00:00","last_fetch":"2026-10-12T04:45:26+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"737a6e7","dashboard":"7d3ab9f","lab-api":"737a6e7","lab-sync":"737a6e7","research":"737a6e7","trader":"1a80d4c"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":768,"mem_mib":252.0,"restarts":22,"service":"analyzer","state":"running","uptime_s":10492},{"commit":null,"cpu_pct":6.9,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":6.5,"restarts":0,"service":"autoheal","state":"running","uptime_s":120492},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.1,"restarts":0,"service":"db","state":"running","uptime_s":34479},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1024,"mem_mib":41.1,"restarts":0,"service":"harvester","state":"running","uptime_s":70221},{"commit":null,"cpu_pct":0.84,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":61.6,"restarts":16,"service":"lab-api","state":"running","uptime_s":10701},{"commit":null,"cpu_pct":0.03,"exit_code":0,"health":null,"limit_mib":256,"mem_mib":93.0,"restarts":22,"service":"lab-sync","state":"running","uptime_s":10747},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":5632,"mem_mib":277.6,"restarts":23,"service":"research","state":"running","uptime_s":10709},{"commit":"1a80d4ccc6b8","cpu_pct":0.33,"exit_code":0,"health":"healthy","limit_mib":256,"mem_mib":68.1,"restarts":0,"service":"trader","state":"running","uptime_s":5867}],"cron":{"lab_ops":{"at":"2026-10-12T04:45:01+00:00","exit":0,"seconds":0.1},"lab_watchdog":{"at":"2026-10-12T04:45:02+00:00","exit":0,"seconds":0.8},"trader_autodeploy":{"at":"2026-10-12T04:07:02+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":5.04,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":21.8},"errors":{"tradelab-research":{"count":1,"last":"2026-10-12 01:36:30","line":"BrokenPipeError: [Errno 32] Broken pipe"}},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-10-12T04:46:03+00:00"},"trader":{"broker_connected":true,"bundle_applied":"ec124a5992c1","bundle_pending":null,"lab_bundle":"ec124a5992c1","last_ok":"2026-10-12T04:45:25+00:00","mode":"<hidden>","online":true,"orders":0,"positions":0,"role":"primary"}}
```
