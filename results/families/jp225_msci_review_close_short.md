# FAMILY jp225_msci_review_close_short | GENERAL | versions 1/10
[GENERAL] Works on: JP225. Short into the Tokyo close on the last trading day of February, May, August and November, the days MSCI index reviews take effect as of the close and index funds trade the changes in the closing auction. Deleted stocks are sold into the print; in Asia-Pacific that last-min

## LINEAGE (live)
-

## TRACKS (live, by E)
-

## EXITS (live)
-

## MANAGEMENT (live; E and SD of the same trades: real, first bracket untouched, no stop/target moves)
- (no shadow outcomes yet: the Lab's M1 cache must cover the trades)

## FINDINGS (live; kept: >= 15 trades, |effect| >= 0.15R, BH q <= 0.1; MFE/MAE checks)
- (fewer than 15 trades per segment yet)

## BACKTESTS (backfill, iid CI)
|variant|track|period|N|E|CI|PF|v|
|jp225_msci_review_close_short@v1|JP225@M5|10Y|39|-0.44|-0.69..-0.20|0.4|n<100|
|jp225_msci_review_close_short@v1|JP225@M5|5Y|19|-0.62|-0.94..-0.29|0.2|n<100|
|jp225_msci_review_close_short@v1|JP225@M5|3Y|11|-0.81|-1.15..-0.47|0.1|n<100|
|jp225_msci_review_close_short@v1|JP225@M5|1Y|3|-1.06|-1.08..-1.03|0.0|n<100|
