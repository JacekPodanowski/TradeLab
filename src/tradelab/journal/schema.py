"""The journal's tables in the Lab database (Postgres in Docker, SQLite in tests). Append-only; every row keeps
the Trader row it came from (node, store_id, seq), so an import can run twice without doubling anything.

The raw rows stay in `trader_journal` (sync/labdb.py); these tables are what the analyzer queries. Columns are
added, never renamed (TODO.md §3 contracts); anything else of a row is in `data` (JSON).
"""
from __future__ import annotations

from sqlalchemy import BigInteger, Boolean, Column, Float, MetaData, String, Table, Text

meta = MetaData()


def _src():
    return [Column("node", String(64), primary_key=True), Column("store_id", String(32), primary_key=True),
            Column("seq", BigInteger, primary_key=True), Column("time", String(40), nullable=False, index=True)]


decisions = Table(
    "decisions", meta, *_src(),
    Column("key", String(120), index=True), Column("strategy", String(80), index=True), Column("symbol", String(20)),
    Column("tf", String(4)), Column("side", String(5)), Column("bar_time", String(40)),
    Column("outcome", String(60), index=True),          # OPENED, PAPER, or the rule that said no
    Column("position_id", String(40)), Column("data", Text))

orders = Table(
    "orders", meta, *_src(),
    Column("key", String(120), index=True), Column("symbol", String(20)), Column("side", String(5)), Column("lots", Float),
    Column("ok", Boolean), Column("code", String(60)), Column("latency_ms", Float), Column("price", Float),
    Column("slippage", Float), Column("position_id", String(40)), Column("data", Text))

opens = Table(
    "opens", meta, *_src(),
    Column("position_id", String(40), index=True), Column("key", String(120), index=True), Column("strategy", String(80)),
    Column("symbol", String(20)), Column("tf", String(4)), Column("side", String(5)), Column("lots", Float),
    Column("entry", Float), Column("sl", Float), Column("tp", Float), Column("risk_money", Float), Column("spread", Float),
    Column("data", Text))

trades = Table(
    "trades", meta, *_src(),
    Column("position_id", String(40), index=True), Column("key", String(120), index=True),
    Column("strategy", String(80), index=True), Column("symbol", String(20), index=True), Column("tf", String(4)),
    Column("side", String(5)), Column("entry", Float), Column("exit", Float), Column("initial_sl", Float),
    Column("initial_tp", Float), Column("open_time", String(40)), Column("exit_time", String(40), index=True),
    Column("pnl", Float), Column("risk_money", Float), Column("r", Float), Column("price_r", Float),
    Column("exit_reason", String(40)), Column("spread_entry", Float), Column("slippage", Float),
    Column("static_bracket_r", Float), Column("no_manage_r", Float),     # shadow outcomes (backtest.shadow, later)
    Column("data", Text))

events = Table(
    "events", meta, *_src(),
    Column("code", String(60), index=True), Column("data", Text))

equity = Table(
    "equity", meta, *_src(),
    Column("balance", Float), Column("equity", Float), Column("positions", BigInteger), Column("data", Text))

variants = Table(                                         # the traded-versions hash registry
    "variants", meta,
    Column("strategy", String(80), primary_key=True),     # family@vN
    Column("sha256", String(64), primary_key=True),
    Column("first_seen", String(40), nullable=False), Column("last_seen", String(40), nullable=False),
    Column("node", String(64)))

trade_fixes = Table(                                      # corrections to trade rows (`trader repair-trades`, I-014)
    "trade_fixes", meta,                                  # keyed like the trade row they correct, never editing it
    Column("node", String(64), primary_key=True), Column("store_id", String(32), primary_key=True),
    Column("seq", BigInteger, primary_key=True), Column("position_id", String(40), index=True),
    Column("fixed_at", String(40), nullable=False), Column("why", String(80)),
    Column("fields", Text, nullable=False),               # {column: corrected value}
    Column("before", Text, nullable=False))               # {column: the value before the first fix}

cursor = Table(
    "journal_cursor", meta,
    Column("node", String(64), primary_key=True), Column("store_id", String(32), primary_key=True),
    Column("seq", BigInteger, nullable=False))

TYPED = {"decision": decisions, "order": orders, "open": opens, "trade": trades, "event": events, "equity": equity}
