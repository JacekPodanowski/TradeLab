"""Login for DASHBOARD_AUTH=login: argon2 password hash, signed session cookie, rate limiting.

The credentials file (default data/dashboard/auth.json, git-ignored) is written once with
`tradelab dashboard set-password`. It also holds the cookie signing secret, which is rotated on
every password change, so changing the password logs every session out.
"""
import base64
import hashlib
import hmac
import json
import secrets
import time
from collections import defaultdict, deque
from pathlib import Path

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError

COOKIE = "tl_session"
SESSION_S = 12 * 3600               # without "remember me" (also a browser-session cookie)
REMEMBER_S = 30 * 24 * 3600
MAX_FAILS, FAIL_WINDOW_S = 5, 10 * 60

_hasher = PasswordHasher()
_DUMMY_HASH = _hasher.hash("tradelab-timing-equaliser")


def write_credentials(path: Path, username: str, password: str) -> None:
    if not username or not password:
        raise ValueError("username and password are required")
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {"username": username, "password_hash": _hasher.hash(password), "secret": secrets.token_hex(32)}
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    try:
        path.chmod(0o600)
    except OSError:
        pass


class Auth:
    def __init__(self, path: Path):
        self.path = path
        self._fails: dict[str, deque] = defaultdict(deque)

    def _creds(self) -> dict | None:
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None

    @property
    def configured(self) -> bool:
        return self._creds() is not None

    # ---- rate limiting (per client address) ----
    def retry_after(self, client: str) -> int:
        q, now = self._fails[client], time.monotonic()
        while q and now - q[0] > FAIL_WINDOW_S:
            q.popleft()
        return int(FAIL_WINDOW_S - (now - q[0])) + 1 if len(q) >= MAX_FAILS else 0

    def _fail(self, client: str) -> None:
        self._fails[client].append(time.monotonic())

    # ---- password ----
    def check(self, client: str, username: str, password: str) -> bool:
        creds = self._creds()
        stored = creds["password_hash"] if creds and hmac.compare_digest(username, creds["username"]) else _DUMMY_HASH
        try:
            ok = _hasher.verify(stored, password) and stored is not _DUMMY_HASH
        except (VerifyMismatchError, VerificationError, InvalidHashError):
            ok = False
        if ok:
            self._fails.pop(client, None)
        else:
            self._fail(client)
        return ok

    # ---- session cookie: base64(json) . hmac ----
    def _sign(self, payload: bytes, secret: str) -> str:
        return hmac.new(secret.encode(), payload, hashlib.sha256).hexdigest()

    def make_session(self, username: str, remember: bool) -> tuple[str, int]:
        ttl = REMEMBER_S if remember else SESSION_S
        body = base64.urlsafe_b64encode(json.dumps({"u": username, "exp": int(time.time()) + ttl}).encode())
        return f"{body.decode()}.{self._sign(body, self._creds()['secret'])}", ttl

    def user(self, cookie: str | None) -> str | None:
        creds = self._creds()
        if not cookie or not creds or "." not in cookie:
            return None
        body, sig = cookie.rsplit(".", 1)
        if not hmac.compare_digest(sig, self._sign(body.encode(), creds["secret"])):
            return None
        try:
            data = json.loads(base64.urlsafe_b64decode(body.encode()))
        except ValueError:
            return None
        if data.get("exp", 0) < time.time() or data.get("u") != creds["username"]:
            return None
        return data["u"]
