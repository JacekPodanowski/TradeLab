"""tradelab command line. Today: the web panel. Other commands (run, analyze, evolve, ...) arrive with their layers."""
import argparse
import getpass
import sys


def _dashboard_serve(args) -> int:
    import uvicorn

    from tradelab.dashboard.settings import Settings

    settings = Settings.from_env()
    if reason := settings.unsafe_reason(args.host):
        print(f"tradelab dashboard: refusing to start. {reason}", file=sys.stderr)
        return 2
    if settings.auth == "login":
        from tradelab.dashboard.auth import Auth
        if not Auth(settings.auth_file).configured:
            print("tradelab dashboard: DASHBOARD_AUTH=login but no password is set. "
                  "Run: tradelab dashboard set-password", file=sys.stderr)
            return 2
    uvicorn.run("tradelab.dashboard.app:app", host=args.host, port=args.port, reload=args.reload,
                proxy_headers=True, log_level="info")
    return 0


def _dashboard_set_password(args) -> int:
    from tradelab.dashboard.auth import write_credentials
    from tradelab.dashboard.settings import Settings

    settings = Settings.from_env()
    username = args.username or input("Username [admin]: ").strip() or "admin"
    if args.password_stdin:
        password = sys.stdin.readline().rstrip("\r\n")
    else:
        password = getpass.getpass("New password: ")
        if password != getpass.getpass("Repeat password: "):
            print("Passwords don't match.", file=sys.stderr)
            return 1
    if len(password) < 10:
        print("Use at least 10 characters.", file=sys.stderr)
        return 1
    write_credentials(settings.auth_file, username, password)
    print(f"Saved login for {username!r} to {settings.auth_file} (hashed with argon2). Existing sessions are logged out.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tradelab")
    sub = parser.add_subparsers(dest="command", required=True)

    dash = sub.add_parser("dashboard", help="web panel (http://localhost:7777)")
    dash.add_argument("action", nargs="?", choices=["serve", "set-password"], default="serve")
    dash.add_argument("--host", default="127.0.0.1", help="bind address (default 127.0.0.1; Docker uses 0.0.0.0)")
    dash.add_argument("--port", type=int, default=7777)
    dash.add_argument("--reload", action="store_true", help="restart on code changes (development)")
    dash.add_argument("--username", help="set-password: login name (default: ask, 'admin')")
    dash.add_argument("--password-stdin", action="store_true", help="set-password: read the password from stdin")

    args = parser.parse_args(argv)
    if args.command == "dashboard":
        return _dashboard_set_password(args) if args.action == "set-password" else _dashboard_serve(args)
    return 1


if __name__ == "__main__":
    sys.exit(main())
