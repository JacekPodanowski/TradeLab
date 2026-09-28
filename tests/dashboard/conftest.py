"""Dashboard test helpers: apps in fixture mode, and a shape checker for the JSON contract (docs/FRONTEND.md §6)."""
import pytest
from fastapi.testclient import TestClient

from tradelab.dashboard.app import create_app
from tradelab.dashboard.settings import Settings

NUM = (int, float)
OPT_STR = (str, type(None))


def check_shape(value, spec, path="$"):
    """spec: a type or tuple of types, a dict {key: spec} (extra keys allowed), or a one-item list [item_spec]."""
    if isinstance(spec, dict):
        assert isinstance(value, dict), f"{path}: expected object, got {type(value).__name__}"
        for key, sub in spec.items():
            assert key in value, f"{path}: missing key {key!r}"
            check_shape(value[key], sub, f"{path}.{key}")
    elif isinstance(spec, list):
        assert isinstance(value, list), f"{path}: expected list, got {type(value).__name__}"
        for i, item in enumerate(value):
            check_shape(item, spec[0], f"{path}[{i}]")
    else:
        assert isinstance(value, spec) and not (spec is NUM and isinstance(value, bool)), \
            f"{path}: expected {spec}, got {value!r}"


@pytest.fixture
def make_client(tmp_path):
    def make(**overrides):
        settings = Settings(**{"fixtures": True, "published_host": "127.0.0.1", "repo_root": tmp_path, **overrides})
        return TestClient(create_app(settings))
    return make


@pytest.fixture
def client(make_client):
    return make_client()
