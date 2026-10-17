"""Dashboard settings from the environment (.env holds only technical switches; see .env.example)."""
import ipaddress
import os
from dataclasses import dataclass, field
from pathlib import Path

LOCAL_NAMES = {"localhost", "ip6-localhost"}


def is_local_host(host: str | None) -> bool:
    """True for loopback addresses (127.0.0.0/8, ::1) and 'localhost'."""
    if not host:
        return False
    host = host.strip().strip("[]").lower()
    if host in LOCAL_NAMES:
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


TAILNET = ipaddress.ip_network("100.64.0.0/10")     # the address range Tailscale hands out


def is_tailnet_host(host: str | None) -> bool:
    """True for a Tailscale address (100.64.0.0/10): only devices on the owner's tailnet can reach it."""
    try:
        return ipaddress.ip_address((host or "").strip().strip("[]")) in TAILNET
    except ValueError:
        return False


def _flag(name: str, default: str = "0") -> bool:
    return os.environ.get(name, default).strip().lower() in {"1", "true", "yes", "on"}


def lab_url_from_env() -> str | None:
    """LAB_URL, or built from the PC's LAB_VPS_HOST and LAB_API_PORT (docs/VPS.md: One token, one address ...)."""
    if (os.environ.get("LAB_MODE") or "").strip().lower() == "vps":
        return None                                  # the VPS's own panel reads this machine's files, never itself
    url = (os.environ.get("LAB_URL") or "").strip()
    host = (os.environ.get("LAB_VPS_HOST") or "").strip()
    return url or (f"http://{host}:{(os.environ.get('LAB_API_PORT') or '7778').strip()}" if host else None)


@dataclass
class Settings:
    auth: str = "none"                       # none | login
    fixtures: bool = False                   # serve fixtures/*.json instead of the analyzer's tables
    published_host: str | None = None        # address the port is published on (DASHBOARD_HOST); None = bind address
    repo_root: Path = field(default_factory=Path.cwd)
    auth_file: Path | None = None
    cookie_secure: bool | None = None        # None = Secure only over https
    lab_url: str | None = None               # read the VPS Lab through its lab-api (docs/VPS.md); None = this machine
    lab_token: str = ""                       # LAB_TOKEN for that lab-api
    trust_tailnet: bool = False              # DASHBOARD_TRUST_TAILNET: no login when published on a Tailscale address only

    def __post_init__(self):
        if self.auth not in {"none", "login"}:
            raise ValueError(f"DASHBOARD_AUTH must be 'none' or 'login', not {self.auth!r}")
        if self.auth_file is None:
            self.auth_file = self.repo_root / "data" / "dashboard" / "auth.json"

    @classmethod
    def from_env(cls) -> "Settings":
        root = Path(os.environ.get("TRADELAB_ROOT") or Path.cwd())
        secure = os.environ.get("DASHBOARD_COOKIE_SECURE")
        return cls(
            auth=os.environ.get("DASHBOARD_AUTH", "none").strip().lower() or "none",
            fixtures=_flag("DASHBOARD_FIXTURES"),
            published_host=os.environ.get("DASHBOARD_HOST") or None,
            repo_root=root,
            auth_file=Path(os.environ["DASHBOARD_AUTH_FILE"]) if os.environ.get("DASHBOARD_AUTH_FILE") else None,
            cookie_secure=None if secure is None else secure.strip().lower() in {"1", "true", "yes", "on"},
            lab_url=lab_url_from_env(),
            lab_token=(os.environ.get("LAB_TOKEN") or "").strip(),
            trust_tailnet=_flag("DASHBOARD_TRUST_TAILNET"),
        )

    def unsafe_reason(self, bind_host: str | None = None) -> str | None:
        """Why serving is refused (no login on a non-localhost address), or None when it's fine."""
        if self.auth != "none":
            return None
        host = self.published_host or bind_host
        if host is None or is_local_host(host):
            return None
        if self.trust_tailnet and self.published_host and is_tailnet_host(self.published_host):
            return None                                  # owner, 2026-10-17: Tailscale is the lock (never a public address)
        return (f"DASHBOARD_AUTH=none but the panel is published on {host}. "
                "Bind it to 127.0.0.1 or set DASHBOARD_AUTH=login (see docs/FRONTEND.md §7).")
