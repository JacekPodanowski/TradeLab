# Historical data sources

Where the Lab's M1 history comes from, and what we checked (2026-09-29). **Decision: one source, our broker (cTrader, IC Markets).** The owner decided no duplicates: the other sources below were tested, then their data was deleted.

## The source we use: the broker (cTrader)

| | |
|---|---|
| Symbols | all 23 active symbols (`control/symbols.yaml`); NAS100 = the broker's USTEC |
| M1 history | from about 2011-02 (EURUSD, GBPUSD, USDJPY), 2012-06 (XAUUSD), 2014-07 (NAS100), 2017-06 (BTCUSD), 2017-07 (XTIUSD) |
| We keep | from **2016-01-01** (owner: about 10 years is enough); later runs only add new days, nothing is removed |
| Prices | bid bars (cTrader trendbars) with tick volume; time = bar open, UTC |
| Why | the exact prices the Trader trades, so backtest and live see the same feed; spreads come from the Trader's own records later |
| Limits | cTrader allows 5 history requests a second and answers `BLOCKED_PAYLOAD_TYPE: You are being rate limited` when pushed (we hit it once with fast probing plus a reconnect per request) |
| Cost, licence | free with our demo login; the broker's data, for our own research only |

**How we download (since 2026-09-30):** through the Trader (`GET /bars`, one token pair per app, the Trader's), one symbol at a time with a 1-second pause, in the research container; the hourly top-up keeps the cache current. **The first download (2026-09-29) was:** 5 workers, one connection and one symbol each; 5 days per request with a 0.3 s pause (about 1 request a second per worker, well under the limit); when throttled the worker doubles its pause for good and retries after a growing wait (15 s to 30 min) on a fresh connection; saved after every month. `scripts/history_download_loop.sh` restarts it after a crash. **Measured 2026-10-12 (owner): 7 workers ran with no throttling and no errors** (5 + 2 processes, while the Trader ran), so for a batch of new symbols use **one worker per symbol to download** (`--workers <number of symbols>`), as many as there are. About 4 s per month per worker: the whole 2016-2026 history in well under an hour (the first, gentler version took 40 s a month). Progress: `--status`; log: `data/logs/history_download.log`. The cache is `data/bars/icmarkets/<symbol>/M1/`, where the backfill reads.

## Checked and not used

| Source | What we found | Why not |
|---|---|---|
| **Dukascopy** (free datafeed) | Bid and ask M1 candles per day, UTC, all our symbols (NAS100 = USATECHIDXUSD, WTI = LIGHTCMDUSD). Worked for a few files, then HTTP 429 "Too Many Requests". Their bulk route is now an AWS S3 bucket (`cfg-public-proper-wallaby`, requester pays: about $0.06 per FX pair, ticks only, ~$16 for the whole archive) | Throttled; bulk needs an AWS account and money. Its ask prices (real spreads) would be the one reason to come back |
| **HistData.com** | Free M1 bid bars, one zip per year: FX from 2000, XAUUSD from 2009, NAS100 (NSXUSD) and WTI (WTIUSD) from 2010, no BTC; no volume; a gap report per file. **Its time stamps are not "EST without DST" as its FAQ says:** the US 08:30 release spikes show the clock is London time minus 5 h (UTC-5 in the European winter, UTC-4 in the European summer, switching on the European dates; checked on 10 release days of 2023). Some release days miss bars (2023-03-10: 660 of ~1,400) | A duplicate of the broker's data, with a time-zone trap and holes |
| **Binance** (data.binance.vision) | Free BTCUSDT M1 klines, monthly zips from 2017-08, daily zips for the current month; timestamps in ms until 2024, µs from 2025 | Exchange spot, not our broker's CFD; a duplicate |
| TrueFX | Free FX tick data (registration) | FX only |
| Stooq | Free, but 5-minute bars at best | No M1 |
| Kibot, FirstRate Data, Databento | Paid; free samples too short | Money; not needed |
| MT5 history (the broker's demo) | The broker's own quotes through MetaTrader | The same broker as cTrader, more work |
| Kaggle datasets | Re-uploads of the above, unclear origin and licence | Unknown provenance |

If a second source is ever needed to catch bad bars (tools audit A-13), Dukascopy's ask candles are the best candidate, fetched slowly.
