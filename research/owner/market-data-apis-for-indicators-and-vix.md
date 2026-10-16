# market-data-apis-for-indicators-and-vix

Searched: Tiingo, Alpha Vantage, Polygon, FRED, Cboe, Stooq, CoinGecko, Binance, alternative.me, DBnomics, World Bank API, CNN wrappers, GitHub mirrors. Result: 5 items (all RULE · data feeds). Blocked or empty sites: `stooq.com` (now needs a CAPTCHA-issued apikey); `fred.stlouisfed.org` web host times out — only `api.stlouisfed.org` is usable; Polygon indices need a paid plan; `production.dataviz.cnn.io/graphdata/2011-01-01` returns HTTP 500 (floor is 2021-02-01).

**These are data-source proposals, not trade rules.** No draft files: TradeLab's engine reads only broker symbols (`close@SYMBOL`); no external series is expressible today, and `researcher.md` excludes VIX/fear-index-driven *trading* ideas from our tests (the CNN-fear-index formations already failed). The owner's rule stands — the broker remains the sole price feed; everything below is an add-on for indicators/filters only.

## 1 · RULE · Volatility-index history (VIX, GVZ gold, OVX oil, VVIX, VXN): Cboe CSV first
**First choice — exact endpoint:** `https://cdn.cboe.com/api/global/us_indices/daily_prices/<ID>_History.csv`. Same paths answered on `cdn-api.cboe.com` and `res-certification.cboe.com`. IDs seen: `VIX` (1990-01-02→, ~9k rows), `VVIX` (2006-03-06→), `VIX9D`, `OVX` (2007-05-10→), `GVZ` (2009-09-18→; FRED/ALFRED shows 2008-06-03→), `VXN`, `VXD`, `RVX`, `VXAPL`, `VXAZN`, `VXEEM`.
**Format:** CSV, header `DATE,OPEN,HIGH,LOW,CLOSE`; pre-2004 VIX rows carry OHLC all equal to the close. **Rate limit:** none documented (static CDN files). **Cost:** free, no key. **Licence:** no explicit licence on the Cboe page — fine for internal research, don't redistribute; the datahub mirror below is explicitly ODC-PDDL 1.0.
**Source:** Cboe historical-data page `https://www.cboe.com/tradable_products/vix/vix_historical_data` (I read the CDN CSVs' contents via search, not the page body). ALFRED `GVZCLS` confirms GVZ from 2008-06-03.
**Backup 1:** FRED hosts the same series (`VIXCLS`, `GVZCLS`, `OVXCLS`, `VVIXCLS`, `VIXCLS`…) — see item 2 for the endpoint.
**Backup 2:** `https://datahub.io/core/finance-vix/_r/-/data/vix-daily.csv` (and `vix-monthly.csv`) — Open Data Commons PDDL 1.0, VIX OHLC 1990→present, updated 2026-09-23, ~8k rows; pipeline fetches the Cboe CSV above.
**Next step:** if a gold/oil vol gate is ever wanted, ingest GVZ/OVX daily closes; test only as context (D1), alongside our M1–H4 bars.
**File:** none (data source, no trade rules).

## 2 · RULE · Macro / economic series: FRED API first
**First choice — exact endpoint:** `https://api.stlouisfed.org/fred/series/observations?series_id=<ID>&api_key=<KEY>&file_type=json` (also `file_type=xml|xls|csv` — csv arrives zipped). Free key by registration. **Rate limit:** ~120 requests/min per key (some docs say 40/min for `series/observations`); over-limit = HTTP 429. **History:** per series (VIXCLS 1990→, GVZCLS 2008→, DGS10 1962→, CPIAUCSL 1947→, FEDFUNDS 1954→). **Cost:** free. **Licence:** free for personal, educational and non-commercial research with attribution; commercial use needs written consent, and third-party series (the Cboe ones) keep their own terms — internal research is covered.
**Source:** `https://api.stlouisfed.org/docs/api/fred/` series index + `/series_observations.html`; legal terms at `fred.stlouisfed.org/legal/api/terms.html`. (The `fred.stlouisfed.org` *web* host times out for us; the API host is separate and works.)
**Backup 1:** DBnomics — `https://api.db.nomics.world/v22/series/<provider>/<dataset>/<series>?observations=true&format=json`; no key, free, open-source, aggregates FRED + ECB + Eurostat + OECD + World Bank (90+ providers), daily updates.
**Backup 2:** World Bank — `https://api.worldbank.org/v2/country/<ISO>/indicator/<IND>?format=json&per_page=20000`; no key, annual only, 1960→, CC-BY 4.0. (Alpha Vantage also has REAL_GDP/CPI/INFLATION/TREASURY_YIELD/FEDERAL_FUNDS_RATE/UNEMPLOYMENT/NONFARM_PAYROLL but on 25 req/day — a distant third.)
**Next step:** only if a macro filter is proposed; pull D1 closes via FRED, forward-fill, align to the broker session (no look-ahead: use the release-lagged ALFRED vintage).
**File:** none.

## 3 · RULE · CNN Fear & Greed history: the hidden JSON endpoint first
**First choice — exact endpoint:** `https://production.dataviz.cnn.io/index/fearandgreed/graphdata` (current value + last ~251 daily points), and `https://production.dataviz.cnn.io/index/fearandgreed/graphdata/<YYYY-MM-DD>` for a longer window. `/<2021-02-01>` returned 1,434 daily points (2021-02-01→2026-10-15); `/<2011-01-01>` returned HTTP 500, so 2021-02-01 is the practical JSON floor (CNN only guarantees accuracy from then).
**Format:** JSON. `fear_and_greed` → `{score, rating, timestamp, previous_close, previous_1_week, previous_1_month, previous_1_year}`; `fear_and_greed_historical.data[]` → `{x: epoch_ms, y: score, rating}`; **plus the 7 sub-components** as top-level series: `market_momentum_sp500`, `market_momentum_sp125`, `stock_price_strength`, `stock_price_breadth`, `put_call_options`, `market_volatility_vix`, `market_volatility_vix_50`, `junk_bond_demand`, `safe_haven_demand`. **Rate limit:** undocumented; a plain GET worked from this host (some wrappers add a browser UA/Referer). **Cost:** free. **Licence:** undocumented — internal research only, do not redistribute.
**Source:** the endpoint itself (read directly); wrapper docs (Go module `wildsurfer/cnn-fear-and-greed-parse`, MIT) describe the same URL and the browser-header caveat.
**Backup 1:** `https://github.com/gman4774/Fear_and_Greed_Index/blob/main/fear-greed.csv` — daily F&G 2011-01-03→ (2,446 rows); third-party compiled, licence unknown.
**Backup 2:** `https://www.finhacker.cz/en/fear-and-greed-index-historical-data-and-chart/` — 2011→2026 chart + stats (page only); licence unknown.
**Next step:** replay the already-failed `fear_index_*` formations only if a *new* variant is proposed; otherwise use the VIX sub-component as a regime context.
**File:** none.

## 4 · RULE · Crypto Fear & Greed: Alternative.me first
**First choice — exact endpoint:** `https://api.alternative.me/fng/?limit=0&format=json` (add `date_format=us`; `format=csv` also works). `limit=0` = full history, daily, 2018-02→present. **Format:** JSON `data[] → {value (0–100 string), value_classification, timestamp (epoch s), time_until_update}`. **Rate limit:** none documented. **Cost:** free, no key. **Licence:** attribution required; commercial use allowed if the source is credited next to the data.
**Source:** `https://alternative.me/crypto/fear-and-greed-index/` (rules + endpoint) and `https://alternative.me/crypto/api/`.
**Backup 1:** CoinMarketCap crypto Fear & Greed — needs a key (free Basic: 15,000 credits/mo, 50/min); API path undocumented publicly, page at `coinmarketcap.com/charts/fear-and-greed-index/`.
**Backup 2:** CoinGecko shows a Fear & Greed value but exposes no documented F&G endpoint (its figure is alternative.me-sourced) — fall through to its price API (item 5).
**Next step:** only as a crypto regime context; the prior `crypto_fear_*` formation already failed after costs.
**File:** none.

## 5 · RULE · Crypto daily price/index feeds + verdicts on the named providers
**First choice (crypto daily OHLC):** CoinGecko Demo — `https://api.coingecko.com/api/v3/coins/<id>/market_chart?vs_currency=usd&days=max` and `/coins/<id>/ohlc?vs_currency=usd&days=...`. Demo tier: 10,000 calls/month, 100/min, **1 year** history (daily + hourly), key via `x-cg-demo-api-key`, attribution required. **Backup 1:** Binance public REST `https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=1d&limit=1000&startTime=<ms>` — no key, OHLCV back to 2017, weight-based (~6,000 weight/min per IP). **Backup 2:** CoinPaprika `https://api.coinpaprika.com/v1/` — free 20,000 credits/mo, 2,000 coins, full daily history is paid.

| provider | free tier | format | history depth | licence / verdict |
|---|---|---|---|---|
| **Cboe CDN** | free, no key | CSV | VIX 1990→; others per ID | best VIX/vol source; internal research |
| **FRED API** | free key, ~120/min | JSON/XML/XLS/CSV(zip) | per series | macro first choice; non-commercial; attribute |
| **Stooq** | CAPTCHA-issued `apikey` now | CSV | 30y+ daily, ~9mo H1, ~1mo M5 | was the free workhorse; now key-gated → skip |
| **Tiingo** | 50/hr, 1,000/day, 500 sym/mo | JSON/CSV | EOD 30y+; IEX intraday Aug-2017→; FX 2020→ | no VIX/indices; internal-use-only; $30/mo for volume |
| **Alpha Vantage** | 25/day, 5/min | JSON/CSV | 20y+ equities; macro; gold/silver spot | has macro + commodities, **no VIX**; 25/day too tight for bulk |
| **Polygon** | 5/min, EOD only, 2y | JSON | 2y free | indices need $29/mo Starter; no VIX on free |
| **DBnomics** | free, no key | JSON/CSV | provider-dependent | macro aggregator backup |
| **CoinGecko** | 10k/mo, 100/min | JSON | 1y free | crypto; attribution required |
| **Binance** | free, no key | JSON | 2017→ | crypto; deepest free history |

**Source:** provider docs read: `tiingo.com/documentation/(end-of-day|iex)` + `/products/iex-api` (free-tier table), `alphavantage.co/documentation/` + `/premium/`, `polygon.io/pricing` + `/knowledge-base/...request-limit...`, `docs.coingecko.com`/`coingecko.com/en/api/pricing`, `developers.binance.com/.../Kline-Candlestick-Data`, `stooq.com/q/d/?get_apikey`, `docs.db.nomics.world/`, `datahelpdesk.worldbank.org` API docs.
**Critique:** Stooq's key gate, Alpha Vantage's 25/day and Polygon's paid indices all disqualify them as *first* choices; Tiingo is the best free *intraday equity* backup but stocks-only for our purposes.
**Survives costs?** n/a (feeds, not trades). All are free for internal research; only FRED/Cboe/Cnn carry redistribution caveats.
**Next step:** owner decides whether to adopt one feed; if yes, the first build is a cached daily CSV loader (Cboe for VIX/GVZ/OVX, FRED for macro, CNN for F&G) with an as-of date so no series is read before its publication time.
**File:** none.

## Good places for future searches
- `https://api.stlouisfed.org/docs/api/fred/` — FRED endpoint canon (web host times out; use the API host).
- `https://cdn.cboe.com/api/global/us_indices/daily_prices/<ID>_History.csv` — every Cboe vol-index daily CSV (VIX/GVZ/OVX/VVIX/VXN…).
- `https://production.dataviz.cnn.io/index/fearandgreed/graphdata/<date>` — CNN Fear & Greed history JSON, floor 2021-02-01.
- `https://api.db.nomics.world/v22` — no-key macro aggregator (FRED/ECB/Eurostat/OECD/World Bank).
- `https://docs.coingecko.com` · `https://developers.binance.com` — crypto feed docs, deepest free history on Binance.
- `https://stooq.com/q/d/?s=<sym>&get_apikey` — CAPTCHA-gated since early 2026; note before re-trying Stooq.
