"""What each parameter of a strategy is and how far it may move (TSF 1.2, STRATEGY_FORMAT.md §3.11, T-66).

- **Roles.** Every `params` entry has a role, `stop | target | entry | filter | exit | time`, from its `tune`
  entry's `role:` or, when that is missing, from where the file uses `$name` (`close.stop_loss` → stop,
  `close.take_profit` → target, the rest of `close` → exit, `session` → time, `filters` and optional filters →
  filter, `open`, `indicators`, `states` → entry). Inferred, so every existing (hash-locked) file has roles.
- **Default ranges.** A stop or target param that `evolution.tune` leaves out (and `evolution.fixed` doesn't
  freeze), and any tune entry written as a role alone (`sl_atr: {role: stop}`), gets a range around its value:
  ±`spread` of it in `steps` steps each way, on a round step (control/evolution.yaml → `tune_defaults`). Only files with an `evolution:` block: without one a strategy is
  frozen, as before.
- **Constraints.** `evolution.constraints: ["tp_atr > sl_atr"]`: comparisons of params, numbers and + - * /; the
  validator checks the file's values, the evolver skips a variant that breaks one.
"""
from __future__ import annotations

import ast
import copy
import operator
import re
from decimal import Decimal
from pathlib import Path

import yaml

ROLES = ("stop", "target", "entry", "filter", "exit", "time")
PRIORITY = ("stop", "target", "exit", "time", "filter", "entry")   # a param used in several places: the first wins
DEFAULT_ROLES = ("stop", "target")                                 # the roles that get a range by default
DEFAULTS = {"spread": 0.5, "steps": 4}
REF = re.compile(r"\$([A-Za-z_][A-Za-z0-9_]*)")
NICE = (Decimal("1"), Decimal("2"), Decimal("2.5"), Decimal("5"))


def _section_role(path: tuple) -> str | None:
    """The role of a `$param` used at this path of the document (overrides' path without its key)."""
    if not path:
        return None
    top = path[0]
    if top == "close":
        sub = path[1] if len(path) > 1 else ""
        return {"stop_loss": "stop", "take_profit": "target"}.get(sub, "exit")
    if top == "session":
        return "time"
    if top == "filters":
        return "filter"
    if top == "evolution":
        return "filter" if len(path) > 1 and path[1] == "optional_filters" else None
    if top in ("open", "indicators", "states"):
        return "entry"
    return None


def _walk(node, path: tuple, out: dict[str, set]) -> None:
    if isinstance(node, dict):
        for k, v in node.items():
            _walk(v, path + (str(k),), out)
    elif isinstance(node, list):
        for v in node:
            _walk(v, path, out)
    elif isinstance(node, str):
        for name in REF.findall(node):
            out.setdefault(name, set()).add(path)


def uses(doc: dict) -> dict[str, set[str]]:
    """{param: the roles of the places it is used}; `overrides` count as the section they override."""
    paths: dict[str, set] = {}
    for key, val in (doc or {}).items():
        if key == "overrides":
            for ov in (val or {}).values():
                for section, body in (ov or {}).items():
                    _walk(body, (str(section),), paths)
        elif key not in ("params", "meta", "learn", "examples", "python"):
            _walk(val, (str(key),), paths)
    out: dict[str, set[str]] = {}
    for name, ps in paths.items():
        out[name] = {r for r in (_section_role(p) for p in ps) if r}
    return out


def roles(doc: dict) -> dict[str, str | None]:
    """{param: role}: the `tune` entry's `role:`, else inferred from its uses (None: used nowhere with a role)."""
    tune = ((doc.get("evolution") or {}).get("tune") or {})
    used = uses(doc)
    out = {}
    for name in doc.get("params") or {}:
        declared = (tune.get(name) or {}).get("role") if isinstance(tune.get(name), dict) else None
        if declared:
            out[name] = declared
            continue
        rs = used.get(name) or set()
        out[name] = next((r for r in PRIORITY if r in rs), None)
    return out


def load_defaults(root: Path | str | None) -> dict:
    """control/evolution.yaml → tune_defaults, over the built-in DEFAULTS."""
    out = dict(DEFAULTS)
    if root is None:
        return out
    try:
        cfg = yaml.safe_load((Path(root) / "control" / "evolution.yaml").read_text(encoding="utf-8")) or {}
    except (OSError, yaml.YAMLError):
        return out
    for k, v in (cfg.get("tune_defaults") or {}).items():
        if k in out and isinstance(v, (int, float)) and not isinstance(v, bool):
            out[k] = v
    return out


def _nice(x: Decimal) -> Decimal:
    """The round step (1, 2, 2.5 or 5 × 10^k) nearest to x."""
    k = x.adjusted()
    best = None
    for e in (k - 1, k, k + 1):
        for m in NICE:
            c = m.scaleb(e)
            if best is None or abs(c - x) <= abs(best - x):     # a tie: the wider step
                best = c
    return best.normalize()


def default_range(value, defaults: dict | None = None) -> dict | None:
    """{min, max, step} around a positive number: ±spread of it in `steps` round steps each way, never ≤ 0. A
    whole number gets whole steps (a bar count stays a count). None for anything else."""
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        return None
    d = {**DEFAULTS, **(defaults or {})}
    steps = max(1, int(d["steps"]))
    v = Decimal(str(value))
    raw = v * Decimal(str(d["spread"])) / steps
    if isinstance(value, int):
        step = Decimal(max(1, int(raw.to_integral_value())))
    else:
        step = _nice(raw) if raw > 0 else Decimal("0.1")
    k = steps
    while k > 0 and v - k * step <= 0:
        k -= 1
    lo, hi = v - k * step, v + steps * step
    conv = (lambda x: int(x)) if isinstance(value, int) else (lambda x: float(x))
    return {"min": conv(lo), "max": conv(hi), "step": conv(step)}


def has_range(spec: dict) -> bool:
    return "choices" in spec or any(k in spec for k in ("min", "max", "step"))


def fixed(doc: dict) -> set[str]:
    return {str(x) for x in ((doc.get("evolution") or {}).get("fixed") or [])}


def effective_tune(doc: dict, defaults: dict | None = None) -> dict[str, dict]:
    """The file's `tune` plus a default range for each stop or target param it leaves out (not `fixed`, numeric,
    positive). {} for a frozen file (no `evolution:`)."""
    ev = doc.get("evolution")
    if not ev:
        return {}
    params, frozen, rl = doc.get("params") or {}, fixed(doc), roles(doc)
    out = {}
    for k, v in (ev.get("tune") or {}).items():
        if isinstance(v, dict) and not has_range(v):          # {role: stop} alone: the default range
            rng = default_range(params.get(k), defaults)
            if rng:
                out[k] = {**rng, **v, "default": True}
        else:
            out[k] = v
    for name, val in params.items():
        if name in out or name in frozen or rl.get(name) not in DEFAULT_ROLES:
            continue
        rng = default_range(val, defaults)
        if rng:
            out[name] = {**rng, "role": rl[name], "default": True}
    return out


def with_defaults(doc: dict, defaults: dict | None = None) -> dict:
    """A copy of `doc` whose `evolution.tune` holds the default ranges too (what the evolver searches)."""
    tune = effective_tune(doc, defaults)
    if not tune or tune == ((doc.get("evolution") or {}).get("tune") or {}):
        return doc
    out = copy.deepcopy(doc)
    out["evolution"]["tune"] = {k: {kk: vv for kk, vv in v.items() if kk != "default"} if isinstance(v, dict) else v
                                for k, v in tune.items()}
    return out


# ---------------- constraints ----------------
class ConstraintError(ValueError):
    pass


_CMP = {ast.Gt: operator.gt, ast.GtE: operator.ge, ast.Lt: operator.lt, ast.LtE: operator.le,
        ast.Eq: operator.eq, ast.NotEq: operator.ne}
_BIN = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def _parse(text: str) -> ast.Compare:
    try:
        tree = ast.parse(str(text), mode="eval").body
    except SyntaxError as e:
        raise ConstraintError(f"{text!r}: can't read it ({e.msg})") from None
    if not isinstance(tree, ast.Compare):
        raise ConstraintError(f"{text!r}: must be a comparison, e.g. tp_atr > sl_atr")
    for node in ast.walk(tree):
        ok = (ast.Compare, ast.BinOp, ast.UnaryOp, ast.USub, ast.Name, ast.Load, ast.Constant) + tuple(_CMP) + tuple(_BIN)
        if not isinstance(node, ok) or isinstance(node, ast.Constant) and (
                isinstance(node.value, bool) or not isinstance(node.value, (int, float))):
            raise ConstraintError(f"{text!r}: only params, numbers, + - * / and comparisons")
    return tree


def names(text: str) -> set[str]:
    return {n.id for n in ast.walk(_parse(text)) if isinstance(n, ast.Name)}


def _eval(node, params: dict):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        v = params.get(node.id)
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            raise ConstraintError(f"{node.id} isn't a numeric param")
        return v
    if isinstance(node, ast.UnaryOp):
        return -_eval(node.operand, params)
    if isinstance(node, ast.BinOp):
        return _BIN[type(node.op)](_eval(node.left, params), _eval(node.right, params))
    raise ConstraintError("unsupported")


def holds(text: str, params: dict) -> bool:
    """Does the constraint hold for these param values? Raises ConstraintError for a bad one."""
    tree = _parse(text)
    left = _eval(tree.left, params)
    for op, comp in zip(tree.ops, tree.comparators):
        right = _eval(comp, params)
        if not _CMP[type(op)](left, right):
            return False
        left = right
    return True


def constraints(doc: dict) -> list[str]:
    return [str(c) for c in ((doc.get("evolution") or {}).get("constraints") or [])]


def allowed(doc: dict, params: dict) -> bool:
    """Every constraint of `doc` holds for `params` (a bad constraint counts as broken: the validator names it)."""
    try:
        return all(holds(c, params) for c in constraints(doc))
    except (ConstraintError, ZeroDivisionError):
        return False


# ---------------- the table ----------------
def table(doc: dict, defaults: dict | None = None) -> list[dict]:
    """One row per param: {name, value, role, range, source}; source = declared | default | fixed | - ."""
    tune = effective_tune(doc, defaults)
    declared = ((doc.get("evolution") or {}).get("tune") or {})
    frozen, rl = fixed(doc), roles(doc)
    rows = []
    for name, val in (doc.get("params") or {}).items():
        spec = tune.get(name)
        if name in frozen:
            src, rng = "fixed", "-"
        elif spec is None:
            src, rng = "-", "-"
        else:
            src = "default" if spec.get("default") else "declared"
            rng = (f"choices {list(spec['choices'])}" if "choices" in spec
                   else f"{spec.get('min')} .. {spec.get('max')} step {spec.get('step')}")
        rows.append({"name": name, "value": val, "role": rl.get(name) or "-", "range": rng, "source": src})
    return rows


def format_table(doc: dict, defaults: dict | None = None) -> str:
    rows = table(doc, defaults)
    cons = constraints(doc)
    head = ("param", "value", "role", "range", "tuned")
    data = [(r["name"], str(r["value"]), r["role"], r["range"], r["source"]) for r in rows]
    w = [max(len(h), *(len(d[i]) for d in data)) if data else len(h) for i, h in enumerate(head)]
    lines = ["  ".join(h.ljust(w[i]) for i, h in enumerate(head))]
    lines += ["  ".join(d[i].ljust(w[i]) for i in range(len(head))) for d in data]
    if cons:
        lines += ["", "constraints: " + "; ".join(cons)]
    if not (doc.get("evolution")):
        lines += ["", "frozen: no evolution block, nothing is tuned"]
    return "\n".join(lines)
