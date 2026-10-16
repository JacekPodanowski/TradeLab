# vix-free-daily-history-source

Searched: CBOE official files, FRED, Stooq, Yahoo — all probed with live requests from our host. Result: 4 sources + 1 chart-family lead. Blocked or empty sites: fred.stlouisfed.org web host (timeouts), stooq.com (new JS challenge).

**Bottom line:** first choice is **CBOE's own daily CSV** (`VIX_History.csv`) — free, no key, 1990→present, daily, verified 200 from here. Backup is **FRED `VIXCLS`** (same Cboe series, CSV, no key) — but its `fred.stlouisfed.org` host times out from our box, so keep it as fallback only. Stooq now serves a JS gate; Yahoo's chart JSON is the practical third. Nothing here is a testable draft: our engine has **no VIX series / no volatility-index symbol** (vocabulary lists only our tradable symbols), so a VIX-gated rule cannot be coded as a draft file yet — see item 5. No draft files written.

Ranked, for the fetch layer:
1. CBOE `VIX_History.csv` — primary. 2. FRED `VIXCLS` — backup. 3. Yahoo chart JSON `^VIX` — third. 4. Stooq `^VIX` — currently gated, do not rely on it.

## 1 · RULE · CBOE official daily VIX history (VIX_History.csv) — FIRST CHOICE
**Rules:** GET `https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv` (mirror host `cdn-api.cboe.com` also 200). No auth, no key, no headers needed.
**Series:** VIX (Cboe Volatility Index). Columns `DATE,OPEN,HIGH,LOW,CLOSE`, dates `MM/DD/YYYY`. **Start 1990-01-02** (verified first row 17.24). Caveat: rows before 1992-01-02 are flat (`OPEN=HIGH=LOW=CLOSE`) — only the close reconstructs; true OHLC begins 1992-01-02.
**Close or intraday:** daily close (plus daily OHLC from 1992). Intraday VIX is not here — that is paid (Cboe DataShop).
**Licence for our research use:** free public download; Cboe states the index data is "compiled for the convenience of site visitors and furnished without responsibility for accuracy". Values are Cboe IP; internal research is fine, for anything redistributed cite Cboe. Cost: $0.
**Update:** daily, after the US cash close (VIX settles 16:00 ET; file refreshed that evening, ~16:15 ET). Official page says "Updated Daily".
**Fetch (Python, verified):**
```python
import urllib.request, csv, io
u="https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"
rows=list(csv.reader(io.StringIO(urllib.request.urlopen(u,timeout=30).read().decode())))
# rows[0]=['DATE','OPEN','HIGH','LOW','CLOSE']; rows[1]=['01/02/1990',...]; parse DATE=%m/%d/%Y
```
**Same URL pattern, free, one fetch each (verified 200):** `VIX9D_History.csv` (VIX9D, from 2011-01-04), `VIX3M_History.csv` (VIX3M, from 2009-09-18), `VVIX_History.csv` (VVIX — single `DATE,VVIX` column), `VXN_History.csv` (Nasdaq-100 vol), `VXD_History.csv` (Dow vol), `GVZ_History.csv` (Gold vol — single column), `OVX_History.csv` (Crude-oil vol — single column), `VXAPL/VXAZN/VXEEM_History.csv`. Some are OHLC, some single-value — check the header.
**Also from CBOE:** old-methodology VXO `https://cdn.cboe.com/resources/us/indices/vxocurrent.csv` (2004–Jan 2021) and `.xls` (1986–2003); VIX futures volume/OI/prices via the futures historical-data page.
**Critique:** the pre-1992 flat-OHLC quirk will corrupt any high/low study if not dropped; dates are US-format, and the feed is US business days only (holidays absent, no "NA" rows).
**Survives costs?** n/a — this is data, not a trade. It is free and needs no round trip.
**Next step:** loader that pulls all daily vols, drops pre-1992 rows, maps the file to TradeLab's daily context.
**Source:** Cboe, "Historical Data for Cboe VIX Index and Other Volatility Indices", https://www.cboe.com/tradable_products/vix/vix_historical_data/ ; file opened: https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv

## 2 · RULE · FRED series VIXCLS — BACKUP (same Cboe series, clean CSV)
**Rules:** GET `https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS` (no key). JSON API also exists at `https://api.stlouisfed.org/fred/series/observations?series_id=VIXCLS&file_type=json&api_key=<FREE_KEY>`.
**Series:** `VIXCLS`, "CBOE Volatility Index: VIX", Source Chicago Board Options Exchange, Release "CBOE Market Statistics", Frequency **Daily, Close**, units Index, NSA. **Date range 1990-01-02 → present**. Columns `observation_date,VIXCLS`; holidays are `.` (missing).
**Close or intraday:** daily close only. Licence: Cboe data, FRED flag **"Copyrighted: Citation Required"** — free for research, cite "Chicago Board Options Exchange, CBOE Volatility Index: VIX [VIXCLS], retrieved from FRED". Cost: $0.
**Update:** next business morning (~08:36 CT) after the prior US session.
**Evidence / host note:** from this host `fred.stlouisfed.org` **times out** for both the graph CSV and the series page (repeated, webfetch and python); `api.stlouisfed.org` **does respond** (400 until a free key is added). Series metadata read via search excerpts of `https://fred.stlouisfed.org/data/VIXCLS.txt`, not opened directly.
**Critique:** identical values to CBOE but one extra network dependency and a citation requirement; keyless CSV endpoint is the only reason to prefer it, and it is unreachable here.
**Next step:** use only if the CBOE CDN ever fails; API path with a free key is the robust variant.
**Source:** FRED / St. Louis Fed, series VIXCLS, https://fred.stlouisfed.org/series/VIXCLS (page not reachable from here).

## 3 · RULE · Yahoo Finance chart JSON, symbol ^VIX — THIRD
**Rules:** GET `https://query1.finance.yahoo.com/v8/finance/chart/%5EVIX?range=10y&interval=1d` → JSON with `timestamp[]` + `indicators.quote[0].{open,high,low,close}[]`. Verified 200: `firstTradeDate=631267200` = **1990-01-02**, daily. Intraday intervals (`1m`,`5m`,`15m`,`1h`) cover only recent windows, not history.
**Close or intraday:** both, intraday only for a short recent lookback. Licence/cost: free, **unofficial** — Yahoo ToS restrict redistribution/automated use; treat as convenience, not authoritative. Update: near-real-time on US session days.
**Critique:** no official CSV download any more (the old `/v7/finance/download` needs a cookie+crumb); is a third-party mirror of CBOE, can differ by a few minutes at the close. Known.md already warns against Yahoo as *tradeable* data — that caveat applies to signals; as a VIX context series it is only provisional.
**Next step:** use for quick spot-checks, never as the archived source of record.
**Source:** Yahoo Finance query API, https://query1.finance.yahoo.com/v8/finance/chart/%5EVIX (opened).

## 4 · RULE / NOT-TO-TRADE · Stooq `^VIX` daily CSV — CURRENTLY GATED
**Rules:** GET `https://stooq.com/q/d/l/?s=%5Evix&i=d` (CSV: `Date,Open,High,Low,Close,Volume`). Free, no key/registration historically.
**Status now:** returns a **796-byte JS proof-of-work challenge** ("This site requires JavaScript to verify your browser", SHA-256 `/__verify` POST), **not data** — verified from our host on 2026-10-16. So Stooq is no longer a plain-fetch source; a headless browser could clear it but is not worth it while CBOE works.
**Start date / licence:** not readable through the gate; Stooq terms forbid bulk redistribution. Do not spend budget here.
**Next step:** drop unless the CBOE CDN and FRED both fail; if needed, fetch with a JS-capable client.
**Source:** https://stooq.com/q/d/l/?s=%5EviX&i=d (opened; returned the challenge page).

## 5 · LEAD · Sibling CBOE vol indices that map onto our book (GVZ→XAUUSD, OVX→XTIUSD, VXN→NAS100)
**Rules:** same free daily fetch as item 1 — `GVZ_History.csv` (Gold ETF vol, from 2009-09-18, single `DATE,GVZ` column), `OVX_History.csv` (Crude-oil ETF vol, from 2009-09-18), `VXN_History.csv` (Nasdaq-100 vol, from 2009-09-14), `VXD_History.csv` (Dow). These are the on-theme version of the already-failed **Williams Vix Fix** synthetic VIX (`wvf_capitulation`, rejected): real implied vol for our own instruments, not a price-derived proxy.
**Why no draft file:** TradeLab's strategy vocabulary has **no volatility-index input** and VIX/GVZ/OVX are not in our tradable symbol list, so a rule like "trade only when VIX > 25" or "buy dips when GVZ spikes" cannot be expressed yet — it needs a new `ext_series`-style context input. Per `how.md`, rules in words with the missing feature named, no YAML.
**Evidence:** none — these are data, not claims. First observation date and column shape verified on each file.
**Next step:** add the daily series as a context/regime input, then test the classic vol-regime gates (e.g. NAS100 breakout only above a VIX/GVZ percentile) that the failed synthetic-VIX draft could not test honestly.

## Good places for future searches
- `https://cdn.cboe.com/api/global/us_indices/daily_prices/<SYMBOL>_History.csv`: official, free, keyless daily history for ~dozens of Cboe volatility indices; swap `<SYMBOL>`. Verified 200.
- `https://www.cboe.com/tradable_products/vix/vix_historical_data/`: master index of every free CBOE vol file plus VIX futures historical data and the paid DataShop; fetch-plain.
- `https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>`: keyless CSV for any FRED series; note the web host was unreachable from our box (use `api.stlouisfed.org` with a free key instead).
- `https://query1.finance.yahoo.com/v8/finance/chart/<TICKER>?range=&interval=`: unofficial but working JSON OHLC for any listed ticker/index when nothing official exists.
- Stooq: **now JS-gated** (verified 2026-10-16) — treat as blocked unless a browser is used.
