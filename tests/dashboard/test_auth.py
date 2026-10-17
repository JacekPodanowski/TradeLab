"""Access (docs/FRONTEND.md §7): no login on localhost, a real login page on a server, and the safety net."""
import pytest

from tradelab.cli import main as cli_main
from tradelab.dashboard.auth import COOKIE, MAX_FAILS, write_credentials
from tradelab.dashboard.settings import Settings, is_local_host

PASSWORD = "correct horse battery"


@pytest.fixture
def login_client(make_client, tmp_path):
    auth_file = tmp_path / "auth.json"
    write_credentials(auth_file, "owner", PASSWORD)
    return make_client(auth="login", auth_file=auth_file)


def sign_in(c, password=PASSWORD, remember=False, next_="/"):
    data = {"username": "owner", "password": password, "next": next_}
    if remember:
        data["remember"] = "true"
    return c.post("/login", data=data, follow_redirects=False)


# ---------------- DASHBOARD_AUTH=none ----------------
def test_no_login_on_localhost(client):
    assert client.get("/").status_code == 200
    assert client.get("/api/status").status_code == 200
    assert client.get("/login", follow_redirects=False).headers["location"] == "/"


@pytest.mark.parametrize("host, local", [("127.0.0.1", True), ("localhost", True), ("::1", True), ("127.0.0.5", True),
                                         ("0.0.0.0", False), ("192.168.1.20", False), ("example.com", False), ("", False)])
def test_is_local_host(host, local):
    assert is_local_host(host) is local


def test_refuses_to_serve_without_login_on_a_public_address(make_client):
    c = make_client(published_host="0.0.0.0")
    with pytest.raises(RuntimeError, match="DASHBOARD_AUTH=none"):
        with c:                        # lifespan startup refuses
            pass
    c = make_client(published_host=None)   # falls back to the socket address ("testserver" here: not local)
    res = c.get("/")
    assert res.status_code == 403 and "Refusing to serve" in res.text


def test_cli_refuses_none_auth_on_public_bind(monkeypatch, capsys):
    monkeypatch.setenv("DASHBOARD_AUTH", "none")
    monkeypatch.delenv("DASHBOARD_HOST", raising=False)
    assert cli_main(["dashboard", "--host", "0.0.0.0"]) == 2
    assert "refusing to start" in capsys.readouterr().err


def test_cli_refuses_login_mode_without_password(monkeypatch, tmp_path, capsys):
    monkeypatch.setenv("DASHBOARD_AUTH", "login")
    monkeypatch.setenv("DASHBOARD_AUTH_FILE", str(tmp_path / "missing.json"))
    assert cli_main(["dashboard"]) == 2
    assert "set-password" in capsys.readouterr().err


def test_cli_set_password(monkeypatch, tmp_path, capsys):
    import io
    auth_file = tmp_path / "a" / "auth.json"
    monkeypatch.setenv("DASHBOARD_AUTH_FILE", str(auth_file))
    monkeypatch.setattr("sys.stdin", io.StringIO(PASSWORD + "\n"))
    assert cli_main(["dashboard", "set-password", "--username", "owner", "--password-stdin"]) == 0
    text = auth_file.read_text()
    assert "$argon2" in text and PASSWORD not in text


def test_settings_reject_unknown_auth_mode():
    with pytest.raises(ValueError):
        Settings(auth="basic")


# ---------------- DASHBOARD_AUTH=login ----------------
def test_login_required(login_client):
    res = login_client.get("/", follow_redirects=False)
    assert res.status_code == 303 and res.headers["location"] == "/login"
    assert login_client.get("/api/overview").status_code == 401
    res = login_client.get("/p/overview")
    assert res.status_code == 401 and res.headers["hx-redirect"] == "/login"
    assert login_client.get("/static/panel.css").status_code == 200     # the login page needs its styles
    assert login_client.get("/healthz").status_code == 200


def test_login_page_is_a_proper_page(login_client):
    html = login_client.get("/login").text
    for needle in ("Sign in to TradeLab", "<svg", 'type="password"', "Username", "Password", "Remember me",
                   'class="primary"', "/static/panel.css"):
        assert needle in html
    assert "set-password" not in html      # a password is configured


def test_wrong_password_shows_inline_error(login_client):
    res = sign_in(login_client, "nope")
    assert res.status_code == 401 and "Wrong username or password" in res.text
    assert COOKIE not in res.cookies


def test_sign_in_sets_a_secure_session_cookie(login_client):
    res = sign_in(login_client, next_="/#review")
    assert res.status_code == 303 and res.headers["location"] == "/#review"
    cookie = res.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=strict" in cookie and "max-age" not in cookie
    assert login_client.get("/api/overview").status_code == 200
    assert "Log out" in login_client.get("/").text


def test_remember_me_keeps_the_cookie_30_days(login_client):
    cookie = sign_in(login_client, remember=True).headers["set-cookie"].lower()
    assert "max-age=2592000" in cookie


def test_next_cannot_redirect_off_site(login_client):
    assert sign_in(login_client, next_="//evil.example/").headers["location"] == "/"


def test_tampered_cookie_is_rejected(login_client):
    sign_in(login_client)
    value = login_client.cookies[COOKIE]
    login_client.cookies.set(COOKIE, value[:-1] + ("0" if value[-1] != "0" else "1"))
    assert login_client.get("/api/overview").status_code == 401


def test_logout(login_client):
    sign_in(login_client)
    res = login_client.post("/logout", follow_redirects=False)
    assert res.status_code == 303 and res.headers["location"] == "/login"
    login_client.cookies.clear()
    assert login_client.get("/api/overview").status_code == 401


def test_password_change_logs_everyone_out(login_client, tmp_path):
    sign_in(login_client)
    write_credentials(tmp_path / "auth.json", "owner", "a brand new password")
    assert login_client.get("/api/overview").status_code == 401


def test_attempts_are_rate_limited(login_client):
    for _ in range(MAX_FAILS):
        assert sign_in(login_client, "nope").status_code == 401
    res = sign_in(login_client)            # even the right password waits
    assert res.status_code == 429 and "Too many attempts" in res.text


def test_login_page_explains_missing_password(make_client, tmp_path):
    c = make_client(auth="login", auth_file=tmp_path / "none.json")
    assert "tradelab dashboard set-password" in c.get("/login").text
    assert sign_in(c).status_code == 401


def test_no_login_is_accepted_only_on_a_tailscale_address_when_trusted(tmp_path):
    from tradelab.dashboard.settings import Settings
    mk = lambda host, trust: Settings(auth="none", published_host=host, repo_root=tmp_path, trust_tailnet=trust)
    assert mk("100.104.120.1", True).unsafe_reason() is None             # the VPS: Tailscale is the lock
    assert mk("100.104.120.1", False).unsafe_reason()                    # not trusted: still refused
    assert mk("203.0.113.7", True).unsafe_reason()                       # a public address: always refused
    assert mk("0.0.0.0", True).unsafe_reason() and mk("192.168.1.5", True).unsafe_reason()
    assert mk("127.0.0.1", False).unsafe_reason() is None
