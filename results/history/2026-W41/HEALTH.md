# HEALTH 7d | uptime 53.6% | gaps 75 | reconnects 15 | orders 80 ok / 0 rejected
window 09-29 09:37 → 10-06 04:16 UTC (ends at the Trader's last collected row)

## GAPS (asleep, offline or stopped: bars not evaluated)
|start UTC|dur|why|positions affected|handled|
|10-05 18:18|9h58m|GAP|0|none|
|10-03 21:03|41h04m|RESTART|2|2 closed offline (SL, TRAIL)|
|10-03 16:30|0h16m|NOT_EVALUATED|3|3 resumed|
|10-03 15:45|0h01m|GAP|3|3 resumed|
|10-03 15:30|0h01m|GAP|3|3 resumed|
|10-03 15:00|0h01m|GAP|3|3 resumed|
|10-03 14:45|0h01m|GAP|2|2 resumed|
|10-03 14:30|0h01m|GAP|3|3 resumed|
|10-03 14:15|0h01m|GAP|3|3 resumed|
|10-03 14:00|0h01m|GAP|3|3 resumed|
|10-03 13:45|0h01m|GAP|3|3 resumed|
|10-03 13:30|0h01m|GAP|4|4 resumed|
|10-03 13:15|0h01m|GAP|4|4 resumed|
|10-03 13:00|0h01m|GAP|4|4 resumed|
|10-03 12:45|0h01m|GAP|4|4 resumed|
|10-03 12:30|0h01m|GAP|4|4 resumed|
|10-03 12:15|0h01m|GAP|5|5 resumed|
|10-03 12:00|0h01m|GAP|5|5 resumed|
|10-03 11:45|0h01m|GAP|5|5 resumed|
|10-03 11:30|0h01m|GAP|5|5 resumed|
|10-03 11:15|0h01m|GAP|5|5 resumed|
|10-03 11:00|0h01m|GAP|5|5 resumed|
|10-03 10:45|0h01m|GAP|5|5 resumed|
|10-03 10:30|0h01m|GAP|5|5 resumed|
|10-03 10:15|0h01m|GAP|5|5 resumed|
(+50 more → the panel's Health page)

## ERRORS (grouped)
|code|count|first|last|example|
|LOOP_ERROR|26|09-29 20:45|10-02 11:24|No module named 'sqlalchemy'|
|BROKER_LOST|15|09-30 10:09|10-05 17:56|BLOCKED_PAYLOAD_TYPE: You are being rate limited|
|BROKER_ERROR|7|09-30 12:52|10-03 17:30|CANT_ROUTE_REQUEST: Cannot route request|
|TRACK_ERROR|7|09-30 10:25|09-30 10:25|BLOCKED_PAYLOAD_TYPE: You are being rate limited|
|BROKER_NOT_CONFIGURED|3|09-29 09:37|09-29 13:40|icmarkets: fill in .env: CTRADER_ACCESS_TOKEN, CTRADER_REFRESH_TOKEN (see docs/B|
|RECONCILE_ERROR|2|09-30 10:09|09-30 10:15|INCORRECT_BOUNDARIES: Incorrect period boundaries|

## JOURNAL
trades 77 | open 0 | dropped 0 | hash changes 0 | versions loaded 12

## BAR DATA (the Lab's M1 cache; topped up hourly; stale = over 2 h behind on a trading day)
last top-up 2026-10-06 04:16 UTC (through the Trader) | failed: BTCUSD, EURUSD, GBPUSD, NAS100, USDJPY, XAUUSD, XTIUSD
BTCUSD 10.7h STALE | EURUSD 10.7h STALE | GBPUSD 10.7h STALE | NAS100 10.7h STALE | USDJPY 10.7h STALE | XAUUSD 10.7h STALE | XTIUSD 10.7h STALE
stale: BTCUSD, EURUSD, GBPUSD, NAS100, USDJPY, XAUUSD, XTIUSD
