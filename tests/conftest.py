import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
os.environ["VOYNICH_OFFLINE"] = "1"
INTEGRATION_TIMEOUT = 120
# Tests of scripts/archive/: the archive is frozen and does not run, its tests stay only as a record.
collect_ignore = ["archive"]


def pytest_addoption(parser):
    parser.addoption("--slow", action="store_true", help="run the tests marked slow (minutes each)")


def pytest_configure(config):
    config.addinivalue_line("markers", "slow: minutes long; run with --slow")
    # The xdist controller collects nothing; its cwd is where the workers start and resolve `tests` from.
    if not getattr(config.option, "numprocesses", None) or os.environ.get("PYTEST_XDIST_WORKER"):
        os.chdir(ROOT / "data")


def pytest_collection_modifyitems(config, items):
    for item in items:
        if "integration" in item.keywords and item.get_closest_marker("timeout") is None:
            item.add_marker(pytest.mark.timeout(INTEGRATION_TIMEOUT))
    if config.getoption("--slow"):
        return
    skip = pytest.mark.skip(reason="slow; run with --slow")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip)
