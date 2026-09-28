"""control/*.yaml, config/*.yaml, .env.example and docker-compose.yml stay consistent."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]


def y(rel):
    return yaml.safe_load((ROOT / rel).read_text(encoding="utf-8"))


def families():
    return {p.name for p in (ROOT / "strategies").iterdir() if p.is_dir() and not p.name.startswith("_")}


def test_portfolio_lists_every_family_and_nothing_else():
    listed = set(y("control/portfolio.yaml")["families"])
    assert listed == families()


def test_bot_settings():
    b = y("control/bot.yaml")
    assert b["mode"] in {"demo", "paper", "live"}
    assert b["risk"]["mode"] in {"fixed_money", "percent", "fixed_lots"}
    assert b["risk"]["per_trade"] > 0


def test_safety_limits_are_sane():
    s = y("control/safety.yaml")
    assert 0 < s["max_open_risk_pct"] <= 50
    assert 0 < s["kill_drawdown_pct"] <= 50
    assert s["max_lots_per_order"] > 0


def test_evolution_limits_positive():
    e = y("control/evolution.yaml")
    assert all(v > 0 for v in e["limits"].values())
    assert e["limits"]["max_variants_per_family"] <= 10


def test_symbol_groups_are_mapped_by_every_broker():
    groups = y("config/symbol_groups.yaml")["groups"]
    for broker in (ROOT / "config/brokers").glob("*.yaml"):
        cfg = yaml.safe_load(broker.read_text(encoding="utf-8"))
        mapped = {**cfg["symbols"], **cfg.get("unavailable", {})}
        for tag, g in groups.items():
            missing = [s for s in g["symbols"] if s not in mapped]
            assert not missing, f"{broker.name}: group {tag} symbols not mapped: {missing}"


def test_env_example_has_every_compose_variable():
    compose = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
    env_keys = set(re.findall(r"^([A-Z0-9_]+)=", (ROOT / ".env.example").read_text(encoding="utf-8"), re.M))
    used = set(re.findall(r"\$\{([A-Z0-9_]+)", compose))
    assert used <= env_keys, f"missing in .env.example: {used - env_keys}"


def test_env_is_gitignored():
    assert ".env" in (ROOT / ".gitignore").read_text(encoding="utf-8").split()


def test_web_ports_avoid_3000_and_8000():
    env = (ROOT / ".env.example").read_text(encoding="utf-8")
    ports = [int(p) for p in re.findall(r"^(?:MT5_WEB_PORT|DASHBOARD_PORT)=(\d+)", env, re.M)]
    assert ports and not {3000, 8000} & set(ports)
