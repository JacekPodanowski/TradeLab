import base64
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "opencode_auth_to_env", Path(__file__).resolve().parents[2] / "scripts" / "opencode_auth_to_env.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def test_set_line_replaces_and_keeps_crlf():
    env = "A=1\r\nOPENCODE_AUTH=old\r\n# OPENCODE_AUTH=comment\r\n"
    assert mod.set_line(env, "OPENCODE_AUTH", "new") == "A=1\r\nOPENCODE_AUTH=new\r\n# OPENCODE_AUTH=comment\r\n"


def test_set_line_appends_when_missing():
    assert mod.set_line("A=1\n", "OPENCODE_AUTH", "x") == "A=1\nOPENCODE_AUTH=x\n"
    assert mod.set_line("", "OPENCODE_AUTH", "x") == "OPENCODE_AUTH=x\n"


def test_main_writes_base64_and_prints_no_value(tmp_path, capsys):
    auth, env = tmp_path / "auth.json", tmp_path / ".env"
    auth.write_bytes(b'{"opencode": {"type": "api", "key": "sk-test"}}')
    env.write_text("A=1\n")
    assert mod.main([str(auth), str(env)]) == 0
    line = [x for x in env.read_text().splitlines() if x.startswith("OPENCODE_AUTH=")][0]
    assert base64.b64decode(line.split("=", 1)[1]) == auth.read_bytes()
    assert "sk-test" not in capsys.readouterr().out
    assert mod.main([str(tmp_path / "none.json"), str(env)]) == 1
