"""cTrader tokens: the pair in .env is only the starting point.

Every refresh returns a NEW refresh token and makes the old one invalid, so the current pair lives in
data/brokers/ctrader/tokens.json (one file per cTrader ID: the key is the env prefix they came from).
When you paste a new pair into .env (after a new Playground authorisation), .env wins: the file
remembers a fingerprint of the .env refresh token it was seeded from, and a different one reseeds it.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlsplit

from ..profiles import Credentials

REFRESH_BEFORE_S = 3 * 86400          # renew when less than 3 days are left (access tokens last ~30 days)
AUTH_URL = "https://id.ctrader.com/my/settings/openapi/grantingaccess/"
TOKEN_URL = "https://openapi.ctrader.com/apps/token"


def _fingerprint(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()[:16]


@dataclass
class Tokens:
    access: str
    refresh: str
    expires_at: float | None = None   # unix time; None = unknown (the .env pair)

    def due(self, now: float | None = None) -> bool:
        return self.expires_at is not None and self.expires_at - (now or time.time()) < REFRESH_BEFORE_S


class TokenStore:
    def __init__(self, data_dir: Path, creds: Credentials):
        self.creds = creds
        self.path = Path(data_dir) / "brokers" / "ctrader" / (
            "tokens.json" if creds.source == "CTRADER" else f"tokens-{creds.source.lower()}.json")

    def _read(self) -> dict | None:
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    def load(self) -> Tokens:
        saved = self._read()
        seed = _fingerprint(self.creds.refresh_token)
        if saved and saved.get("seeded_from") == seed and saved.get("access_token"):
            return Tokens(saved["access_token"], saved["refresh_token"], saved.get("expires_at"))
        return Tokens(self.creds.access_token, self.creds.refresh_token, None)

    def save(self, access: str, refresh: str, expires_in: float | None) -> Tokens:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tokens = Tokens(access, refresh, time.time() + expires_in if expires_in else None)
        data = {"access_token": access, "refresh_token": refresh, "expires_at": tokens.expires_at,
                "saved_at": time.time(), "seeded_from": _fingerprint(self.creds.refresh_token)}
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=1), encoding="utf-8")
        os.replace(tmp, self.path)
        try:
            os.chmod(self.path, 0o600)
        except OSError:
            pass
        return tokens


# ---------------- OAuth helper for `tradelab broker login` ----------------
def authorize_url(client_id: str, redirect_uri: str, scope: str = "trading") -> str:
    return AUTH_URL + "?" + urlencode({"client_id": client_id, "redirect_uri": redirect_uri, "scope": scope, "product": "web"})


def code_from_redirect(url_or_code: str) -> str:
    """Accept either the full URL the browser was sent to, or just the code."""
    text = url_or_code.strip()
    if "code=" in text:
        code = parse_qs(urlsplit(text).query).get("code", [""])[0]
        if code:
            return code
    return text


def exchange_code(creds: Credentials, code: str, redirect_uri: str, fetch=None) -> dict:
    """Trade an authorisation code for {accessToken, refreshToken, expiresIn}. `fetch` is injectable for tests."""
    import urllib.request

    query = urlencode({"grant_type": "authorization_code", "code": code, "redirect_uri": redirect_uri,
                       "client_id": creds.client_id, "client_secret": creds.client_secret})
    if fetch is None:
        def fetch(url):
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.loads(r.read().decode())
    data = fetch(f"{TOKEN_URL}?{query}")
    if data.get("errorCode") or not data.get("accessToken"):
        raise RuntimeError(f"token exchange failed: {data.get('errorCode')} {data.get('description', '')}".strip())
    return data
