"""Jinja2 environment and the number/date formatting used by every page (mirrors the reference's fmtR, fmtUsd, tri)."""
import html
import re
from datetime import datetime, timedelta
from pathlib import Path

from fastapi.templating import Jinja2Templates
from markupsafe import Markup

from .api import parse_ts

MINUS = "−"


def _ts(v) -> datetime:
    return v if isinstance(v, datetime) else parse_ts(v)


def fmt_signed(x, d: int = 2) -> str:
    x = float(x)
    return ("+" if x >= 0 else MINUS) + f"{abs(x):.{d}f}"


def fmt_r(x, d: int = 2) -> str:
    return fmt_signed(x, d) + "R"


def fmt_usd(x) -> str:
    return "$" + f"{round(abs(float(x))):,}"


def fmt_usd_short(x) -> str:
    """$1M, $250k, $900 (page subtitles)."""
    x = abs(float(x))
    for div, unit in ((1e6, "M"), (1e3, "k")):
        if x >= div:
            return f"${x / div:.1f}".rstrip("0").rstrip(".") + unit
    return fmt_usd(x)


def fmt_signed_usd(x) -> str:
    return ("+" if float(x) >= 0 else MINUS) + fmt_usd(x)


def tri(x) -> Markup:
    up = float(x) >= 0
    return Markup(f'<span class="tri {"up" if up else "dn"}" aria-hidden="true">{"▲" if up else "▼"}</span>')


def fmt_day(v) -> str:
    t = _ts(v)
    return f"{t.day} {t:%b}"


def fmt_daytime(v) -> str:
    t = _ts(v)
    return f"{t.day} {t:%b %H:%M}"


def fmt_stamp(v) -> str:
    t = _ts(v)
    return f"{t.day} {t:%b %Y, %H:%M}"


def fmt_hm(v) -> str:
    return f"{_ts(v):%H:%M}"


def fmt_when(v, now: datetime) -> str:
    """'14:35' today, 'yday 21:00' yesterday, '26 Sep 21:00' before that."""
    t = _ts(v)
    if t.date() == now.date():
        return f"{t:%H:%M}"
    if t.date() == (now - timedelta(days=1)).date():
        return f"yday {t:%H:%M}"
    return fmt_daytime(t)


def fmt_relday(v, now: datetime) -> str:
    t = _ts(v)
    if t.date() == now.date():
        return "today"
    if t.date() == (now - timedelta(days=1)).date():
        return "yesterday"
    return fmt_day(t)


def fmt_duration(seconds) -> str:
    h, m = divmod(int(round(float(seconds) / 60)), 60)
    d, h = divmod(h, 24)
    if d:
        return f"{d}d {h}h {m:02d}m"
    return f"{h}h {m:02d}m" if h else f"{m}m"


def vname(variant: str) -> Markup:
    fam, _, ver = variant.partition("@")
    out = html.escape(fam)
    if ver:
        out += f'<span class="ver">@{html.escape(ver)}</span>'
    return Markup(out)


def _inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", text)


def markdown(text: str) -> Markup:
    """Just enough Markdown for the agent's notes: paragraphs, '- ' lists, **bold**, `code`. Input is escaped."""
    out = []
    for block in re.split(r"\n\s*\n", (text or "").strip()):
        lines = [ln.rstrip() for ln in block.splitlines() if ln.strip()]
        if not lines:
            continue
        if all(re.match(r"^\s*[-*] ", ln) for ln in lines):
            out.append("<ul>" + "".join(f"<li>{_inline(re.sub(r'^\s*[-*] ', '', ln))}</li>" for ln in lines) + "</ul>")
        elif re.match(r"^#{1,6} ", lines[0]):
            out.append(f"<p><b>{_inline(lines[0].lstrip('#').strip())}</b></p>")
            if lines[1:]:
                out.append(f"<p>{_inline(' '.join(lines[1:]))}</p>")
        else:
            out.append(f"<p>{_inline(' '.join(lines))}</p>")
    return Markup("\n".join(out))


def inline_md(text: str) -> Markup:
    return Markup(_inline(text or ""))


NONE = "—"


def _or_dash(fn):
    """Missing values (no data yet) render as a dash instead of failing."""
    def wrapped(x, *a, **k):
        return NONE if x is None else fn(x, *a, **k)
    return wrapped


def make_templates() -> Jinja2Templates:
    t = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))
    t.env.filters.update({k: _or_dash(f) for k, f in dict(
        r=fmt_r, signed=fmt_signed, usd=fmt_usd, usd_short=fmt_usd_short, stamp=fmt_stamp, signed_usd=fmt_signed_usd, day=fmt_day,
        daytime=fmt_daytime, hm=fmt_hm, when=fmt_when, relday=fmt_relday, duration=fmt_duration, pct=lambda x, d=1: f"{float(x):.{d}f}%",
        num=lambda x, d=0: f"{float(x):.{d}f}").items()})
    t.env.filters.update(tri=lambda x: Markup("") if x is None else tri(x), vname=vname, md=markdown, imd=inline_md)
    static = Path(__file__).parent / "static"                    # ?v=<mtime>: a changed file is fetched again, never cached
    t.env.globals["asset"] = lambda name: f"/static/{name}?v={int((static / name).stat().st_mtime)}"
    t.env.trim_blocks = True
    t.env.lstrip_blocks = True
    return t
