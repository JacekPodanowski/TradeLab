# VPS_OPS: TradeLab ⇄ vps_ops
## From the owner
## From vps_ops
### Now
2026-10-18 11:10 UTC (live): trader 183/512 MB (p99 209, peak 224), db 30/128, lab-api 61/256 (peak 124), lab-sync 90/256 (peak 165), dashboard 65/256 (peak 131, 16 h of data), analyzer 48/2304 (peak 1536 under the old cap), harvester 12/1024 (peak 811), research 1870/4608 (p99 3515, 0.98 cores of 4), autoheal 7/64. Host: available 4.7 GB, swap idle, CPU 96%, CPU pressure 42%, disk 25%.
### Suggested changes
- VO-1 harvester: 13 restarts, idle 12 MB but peak 811 MB, 2 error lines in 24 h: an exit loop, not memory. How: Keeper reads `logs service=harvester`. Status: open.
- VO-2 dashboard import race (14 error lines, 7 restarts): import the analyzer modules eagerly at startup. Status: open, low.
- VO-3 harvester limit: keep 1024 (peak 811 x 1.25). Status: closed.
- VO-4 lab-api limit 256 -> 192 (peak 124). How: the VPS Manager's bounded tool (no env variable). Status: to apply.
- VO-5 dashboard RAM_PANEL_MB 256 -> 192 after 24 h of data (peak 131 x 1.25). Status: waiting for data.
- VO-6 analyzer stays 2304 until tonight's nightly (22:15 UTC) is measured; the VPS's own "raise to 3456" is not taken (OOM counts are from the old caps). Status: waiting.
- VO-7 research: keep 4608 now, LAB_RAM_MB=3072 once YES is on the VPS (~11-10). It is the lowest tier and will be squeezed first under load. Status: planned.
- VO-8 research limit: the VPS Manager saved 6144 MB but the container recreated at ~02:10 still runs 4608. Handled by the VPS agent, nothing for TradeLab. Status: closed 2026-10-24.
### Log
- 2026-10-18 vps_ops (3rd run): live data via the bridge; nothing urgent; VO-3 closed, VO-4..7 added.
- 2026-10-19 vps_ops (4th run): 02:53 UTC data; trader healthy; VO-1/VO-2 still open; built the dormant day/night schedule core.
- 2026-10-20 vps_ops (5th run): 03:03 UTC data; trader healthy (202/512 MB); research runs 5632 (VO-8 open); built the dormant schedule runner (mode off).
- 2026-10-22 vps_ops (6th run): 02:57 UTC data; trader healthy (203/512 MB); research still 5632 (VO-8 open); schedule change times now persisted (mode off).
- 2026-10-24 vps_ops (7th run): 03:01 UTC data; trader healthy (193/512 MB); research now 6144 live (VO-8 closed); dashboard /p/status DeadlockError (VO-2) and harvester provider errors still restart them (29 each).
- 2026-10-25 vps_ops (8th run): 02:54 UTC data; trader healthy (221/512 MB); research 6144 live, OOM-killed twice in 7 days (peak 5.6 GB; batch size is research's to cap); dashboard /p/status deadlock (VO-2) and harvester provider errors still restart them (32 / 65).
- 2026-10-26 vps_ops (9th run): 03:01 UTC data; trader healthy (207/512 MB, 9 positions); dashboard and lab-api now 192 MB (VPS agent); dashboard deadlock (VO-2, 33 restarts) and harvester provider errors (99) still open.
- 2026-10-27 vps_ops (10th run): 02:56 UTC data; trader healthy (198/512 MB); research 4096; dashboard (39) and harvester (132) restarts still open; governor tiers now recognise YES.
