# VPS · 2026-12-02 05:16 UTC
One look at the VPS, written by `scripts/lab_ops.py` every ~10 minutes and published with results/ (src/tradelab/vpsinfo.py). `tradelab doctor` reads the JSON block at the end. A closer look: `tradelab ops ask <kind> --wait` (CLAUDE.md → Managing the VPS).

## Containers
- **analyzer** running · up 2d 7h · restarts 0 · CPU 0.0% · mem 230 MiB of 3072 MiB (7%)
- **autoheal** running (healthy) · up 44d 12h · restarts 0 · CPU 4.4% · mem 7 MiB of 64 MiB (12%)
- **dashboard** running (healthy) · up 30d 12h · restarts 53 · CPU 30.7% · mem 25 MiB of 320 MiB (8%)
- **db** running (healthy) · up 44d 12h · restarts 0 · CPU 6.2% · mem 47 MiB of 128 MiB (37%)
- **harvester** running · up 21d 10h · restarts 30 · CPU 0.0% · mem 7 MiB of 1344 MiB (1%)
- **lab-api** running (healthy) · up 2d 7h · restarts 0 · CPU 0.3% · mem 59 MiB of 192 MiB (31%)
- **lab-sync** running · up 2d 7h · restarts 0 · CPU 0.0% · mem 204 MiB of 576 MiB (35%)
- **research** running · up 2d 7h · restarts 0 · CPU 0.0% · mem 980 MiB of 4096 MiB (24%)
- **trader** running (healthy) · up 2d 7h · restarts 0 · CPU 4.3% · mem 199 MiB of 512 MiB (39%)

## Disk
- data/: 6.99 GB of LAB_DISK_GB 70 (measured hourly by research)
- disk: 55.4 of 95.8 GB used

## Checkout
- main @ 7844f61 (code 5dc714a) · behind main 0 (as of the last fetch) · 2 changed tracked file(s)
- last fetch 12-02 05:15 UTC (0m ago) · HEAD last moved 12-02 05:02 UTC (13m ago)
- lock files: none

## Code each service runs
- analyzer 5dc714a · dashboard 5dc714a · lab-api 5dc714a · lab-sync 5dc714a · research 5dc714a · trader efc9857 · main's code 5dc714a

## Cron
- lab_ops: last 12-02 05:15 UTC (1m ago), exit 0, 0.2 s
- lab_watchdog: last 12-02 05:15 UTC (0m ago), exit 0, 1.5 s
- trader_autodeploy: last 12-02 05:07 UTC (9m ago), exit 0, 0.0 s

## Trader
- primary: <hidden> · online (lab-sync saw it 12-02 05:15 UTC (0m ago)) · broker connected · 14 position(s), 0 order(s)
- bundle: Trader 2f262603e415 · Lab 2f262603e415 · the same

## Research
- ON (default: default on) · queue 0 task(s) · status 12-02 05:15 UTC (0m ago)

## Newest error per service (results/ERRORS.md)
- none in 24h

```json vps-facts
{"at":"2026-12-02T05:16:02+00:00","checkout":{"behind":0,"branch":"main","changed":2,"code_commit":"5dc714a","commit":"7844f61","head_moved":"2026-12-02T05:02:16+00:00","last_fetch":"2026-12-02T05:15:57+00:00","locks":[],"stale_locks":[]},"code":{"analyzer":"5dc714a","dashboard":"5dc714a","lab-api":"5dc714a","lab-sync":"5dc714a","research":"5dc714a","trader":"efc9857"},"containers":[{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":3072,"mem_mib":229.8,"restarts":0,"service":"analyzer","state":"running","uptime_s":198040},{"commit":null,"cpu_pct":4.39,"exit_code":0,"health":"healthy","limit_mib":64,"mem_mib":7.4,"restarts":0,"service":"autoheal","state":"running","uptime_s":3847839},{"commit":null,"cpu_pct":30.7,"exit_code":0,"health":"healthy","limit_mib":320,"mem_mib":25.3,"restarts":53,"service":"dashboard","state":"running","uptime_s":2637315},{"commit":null,"cpu_pct":6.15,"exit_code":0,"health":"healthy","limit_mib":128,"mem_mib":46.9,"restarts":0,"service":"db","state":"running","uptime_s":3847839},{"commit":null,"cpu_pct":0.0,"exit_code":0,"health":null,"limit_mib":1344,"mem_mib":7.3,"restarts":30,"service":"harvester","state":"running","uptime_s":1853899},{"commit":null,"cpu_pct":0.34,"exit_code":0,"health":"healthy","limit_mib":192,"mem_mib":59.4,"restarts":0,"service":"lab-api","state":"running","uptime_s":198040},{"commit":null,"cpu_pct":0.04,"exit_code":0,"health":null,"limit_mib":576,"mem_mib":203.8,"restarts":0,"service":"lab-sync","state":"running","uptime_s":198040},{"commit":null,"cpu_pct":0.02,"exit_code":0,"health":null,"limit_mib":4096,"mem_mib":980.3,"restarts":0,"service":"research","state":"running","uptime_s":198040},{"commit":"efc9857b8379","cpu_pct":4.26,"exit_code":0,"health":"healthy","limit_mib":512,"mem_mib":199.2,"restarts":0,"service":"trader","state":"running","uptime_s":198040}],"cron":{"lab_ops":{"at":"2026-12-02T05:15:02+00:00","exit":0,"seconds":0.2},"lab_watchdog":{"at":"2026-12-02T05:15:03+00:00","exit":0,"seconds":1.5},"trader_autodeploy":{"at":"2026-12-02T05:07:01+00:00","exit":0,"seconds":0.0}},"disk":{"data_gb":6.99,"data_limit_gb":70,"disk_total_gb":95.8,"disk_used_gb":55.4},"errors":{},"research":{"cores_in_use":0,"next_change":null,"queue_eta_h":null,"queue_tasks":0,"reason":"default on","source":"default","state":"on","updated_at":"2026-12-02T05:15:50+00:00"},"trader":{"broker_connected":true,"bundle_applied":"2f262603e415","bundle_pending":null,"lab_bundle":"2f262603e415","last_ok":"2026-12-02T05:15:55+00:00","mode":"<hidden>","online":true,"orders":0,"positions":14,"role":"primary"}}
```
