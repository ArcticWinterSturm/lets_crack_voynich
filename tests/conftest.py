import os
import sys
import types
import contextlib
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


@pytest.fixture(scope="session")
def geo_readback_before_1b() -> types.ModuleType:
    """
    geo_readback as the scripts of older commits import it: the current module with the names phase 1b of the
    refactor moved into the box (the same objects), for the tests that run an old geo_readback2 / 3 beside the new one.
    """
    from bruteforcers.geo_readback import geo_readback
    from box.wheel import readback
    from box.report import legacy
    from box.plaintext import latin17
    from box.score import search_result

    merged = types.ModuleType("geo_readback")
    for module in (legacy, search_result, latin17, readback, geo_readback):
        merged.__dict__.update(vars(module))
    return merged


@pytest.fixture(scope="session")
def flat_modules():
    """
    Scripts of older commits import the bruteforcers flat (`import geo_readback as gr`), the tree since phase 3 of
    the refactor as packages (`bruteforcers.geo_readback.geo_readback`): `with flat_modules(geo_readback=m):` lets
    the flat name stand for `m` while an old script is imported, and takes it away (or back) after.
    """

    @contextlib.contextmanager
    def standing_for(**modules: types.ModuleType):
        before = {name: sys.modules.get(name) for name in modules}
        sys.modules.update(modules)
        try:
            yield
        finally:
            for name, module in before.items():
                if module is None:
                    del sys.modules[name]
                else:
                    sys.modules[name] = module

    return standing_for
