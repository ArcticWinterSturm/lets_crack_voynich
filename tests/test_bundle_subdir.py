import io
import os
import sys
import json
import hashlib
import tarfile
import tempfile
import subprocess
from pathlib import Path

import pytest

import lamac_queue as queue
from pool import lamac_api
from pool import lamac_bootstrap as bootstrap

SCRIPTS = Path(lamac_api.__file__).resolve().parents[1]


class BundleApi:
    def __init__(self, bundles: dict[str, tuple[bytes, dict]]):
        self.bundles = bundles

    def fetch_bundle(self, version: str) -> tuple[bytes | None, dict | None]:
        return self.bundles.get(version, (None, None))


def make_tree(root: Path, files: dict[str, str]) -> Path:
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    return root


def tree_snapshot(root: Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def tarball_of(names: list[str], symlink: str | None = None) -> bytes:
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        for name in names:
            info = tarfile.TarInfo(name)
            info.size = 1
            tar.addfile(info, io.BytesIO(b"x"))
        if symlink:
            info = tarfile.TarInfo(symlink)
            info.type = tarfile.SYMTYPE
            info.linkname = "/etc/passwd"
            tar.addfile(info)
    return buffer.getvalue()


def old_runner_unpack(tarball: bytes) -> None:
    """The rule of every runner before box/ (lamac_queue.unpack_bundle up to 26 Oct 2026), frozen here."""
    with tarfile.open(fileobj=io.BytesIO(tarball), mode="r:gz") as tar:
        for member in tar.getmembers():
            if not member.isfile() or "/" in member.name or not member.name.endswith((".py", ".json")):
                raise ValueError(f"the tarball holds {member.name!r}, not a flat .py or .json file")


SOURCE = {
    "lamac.py": "lamac",
    "data.json": "{}",
    "INDEX.md": "index",
    "box/__init__.py": "",
    "box/sources/__init__.py": "from box.sources.paths import ROOT\n",
    "box/sources/paths.py": "from pathlib import Path\nROOT = Path(__file__).resolve().parents[3]\n",
    "box/sources/README.md": "readme",
    "box/sources/small.tsv": "a\tb\n",
    "box/sources/scan.png": "png",
    "box/sources/__pycache__/paths.cpython-314.pyc": "pyc",
    "box/sources/paths.sync-conflict-20261026-1.py": "conflict",
    "plants/view.py": "not box",
    "archive/old.py": "not carried",
    "pool/__init__.py": "",
    "pool/lamac_api.py": "API = 1",
    "bruteforcers/__init__.py": "",
    "bruteforcers/geo_readback/geo_readback2.py": "g2",
    "analysis/kolo/README.md": "readme",
    "figures/f66r_figure.py": "stays home",
    "tools/refaktor/moves.tsv": "stays home",
}
CARRIED = [
    "analysis/kolo/README.md",
    "box/__init__.py",
    "box/sources/README.md",
    "box/sources/__init__.py",
    "box/sources/paths.py",
    "box/sources/small.tsv",
    "bruteforcers/__init__.py",
    "bruteforcers/geo_readback/geo_readback2.py",
    "data.json",
    "lamac.py",
    "pool/__init__.py",
    "pool/lamac_api.py",
]


def test_bundle_carries_the_box_tree_with_its_folders(tmp_path):
    source = make_tree(tmp_path / "src", SOURCE)
    tarball, manifest = lamac_api.build_bundle(source, "v2")
    assert sorted(manifest["sha256"]) == CARRIED
    assert sorted(queue.unpack_bundle(tarball)) == CARRIED


def test_flat_bundle_is_the_one_an_old_runner_installs(tmp_path):
    source = make_tree(tmp_path / "src", SOURCE)
    flat, manifest = lamac_api.build_bundle(source, "v1", subdirs=False)
    assert sorted(manifest["sha256"]) == ["data.json", "lamac.py"]
    old_runner_unpack(flat)

    full, _ = lamac_api.build_bundle(source, "v2")
    with pytest.raises(ValueError, match="not a flat"):
        old_runner_unpack(full)


def box_runner_unpack(tarball: bytes) -> None:
    """The rule of every runner from box/ to phase 3 of the refactor (lamac_bootstrap.is_bundle_path, 26-30 Oct 2026), frozen here."""
    with tarfile.open(fileobj=io.BytesIO(tarball), mode="r:gz") as tar:
        for member in tar.getmembers():
            parts = member.name.split("/")
            if len(parts) > 1 and parts[0] != "box":
                raise ValueError(f"the tarball holds {member.name!r}, not a top-level .py or .json file nor a file under box/")


def test_a_runner_of_box_alone_refuses_the_package_folders_so_the_runner_goes_first(tmp_path):
    """
    Phase 3's deploy comes in two steps: this runner (it knows BUNDLE_SUBDIRS) from a tree whose only package folder
    of BUNDLE_SUBDIRS is box/ (figures/ and tools/ are not carried, so main before the move is such a tree), then
    the tree with pool/, bruteforcers/ and analysis/.
    """
    box_only = make_tree(tmp_path / "box_only", {name: text for name, text in SOURCE.items() if name.split("/")[0] in ("box", name)})
    box_runner_unpack(lamac_api.build_bundle(box_only, "v1")[0])

    with pytest.raises(ValueError, match="nor a file under box/"):
        box_runner_unpack(lamac_api.build_bundle(make_tree(tmp_path / "src", SOURCE), "v2")[0])


def test_new_runner_installs_the_box_tree_and_verifies_it(tmp_path):
    source = make_tree(tmp_path / "src", SOURCE)
    api = BundleApi({"v2": lamac_api.build_bundle(source, "v2", seq=51)})
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old", "notes.txt": "kept", "plants/view.py": "kept"})

    text = queue.install_bundle(api, "v2", scripts)

    assert text == f"deployed v2: {len(CARRIED)} scripts verified, tree swapped"
    assert tree_snapshot(scripts) == {**{name: SOURCE[name].encode() for name in CARRIED}, "notes.txt": b"kept", "plants/view.py": b"kept"}
    assert queue.running_version(scripts) == ("v2", "v51")
    assert queue.install_bundle(api, "v2", scripts) == f"deployed v2: all {len(CARRIED)} scripts were already in place"


def test_new_runner_takes_an_old_flat_bundle_and_drops_box(tmp_path):
    source = make_tree(tmp_path / "src", SOURCE)
    api = BundleApi({"v2": lamac_api.build_bundle(source, "v2", seq=2), "v1": lamac_api.build_bundle(source, "v1", seq=1, subdirs=False)})
    scripts = make_tree(tmp_path / "live" / "scripts", {"lamac.py": "old"})
    queue.install_bundle(api, "v2", scripts)
    (scripts / "box" / "sources" / "__pycache__").mkdir()

    queue.install_bundle(api, "v1", scripts)

    assert tree_snapshot(scripts) == {"data.json": b"{}", "lamac.py": b"lamac"}
    assert not any((scripts / folder).exists() for folder in bootstrap.BUNDLE_SUBDIRS)
    assert queue.running_version(scripts) == ("v1", "v1")


def test_bootstrap_installs_the_box_tree_and_removes_stale_box_files(tmp_path):
    source = make_tree(tmp_path / "src", SOURCE)
    tarball, manifest = lamac_api.build_bundle(source, "v2", seq=3)
    kv = {"voynich/code/current": json.dumps("v2").encode(), "voynich/code/v2": tarball, "voynich/code/v2/manifest": json.dumps(manifest).encode()}

    class FakeStore:
        def get(self, key):
            return kv[key]

    scripts = make_tree(tmp_path / "voynich" / "scripts", {"box/gone/old.py": "stale", "plants/view.py": "kept"})
    bootstrap.install_code(FakeStore(), scripts)
    assert tree_snapshot(scripts) == {**{name: SOURCE[name].encode() for name in CARRIED}, "plants/view.py": b"kept"}
    assert not (scripts / "box" / "gone").exists()
    assert queue.running_version(scripts) == ("v2", "v3")


@pytest.mark.parametrize("name", ["../evil.py", "/etc/evil.py", "box/../../evil.py", "box/./x.py", "box//x.py", "box\\..\\x.py", "plants/x.py", "archive/x.py", "figures/x.py", "tools/x.py", "pool/../../evil.py", "box/x.png", "box/__pycache__/x.py", "INDEX.md"])
def test_unpack_refuses_a_path_outside_scripts_or_box(name):
    with pytest.raises(ValueError, match="not a top-level"):
        queue.unpack_bundle(tarball_of(["lamac.py", name]))
    with pytest.raises(ValueError, match="not a top-level"):
        bootstrap.verified_bundle(tarball_of(["lamac.py", name]), {})


def test_unpack_refuses_a_symlink_under_box():
    with pytest.raises(ValueError, match="box/link.py"):
        queue.unpack_bundle(tarball_of(["lamac.py"], symlink="box/link.py"))


def test_box_imports_from_an_unpacked_tree(tmp_path):
    api = BundleApi({"v9": lamac_api.build_bundle(SCRIPTS, "v9")})
    tree = tmp_path / "pool"
    (tree / "scripts").mkdir(parents=True)
    (tree / "data").mkdir()
    queue.install_bundle(api, "v9", tree / "scripts")
    assert (tree / "scripts" / "box" / "sources" / "README.md").is_file()

    probe = "import box.sources, box.wheel, box.control; from box.sources import paths; print(paths.ROOT, paths.READINGS_BUNDLE.is_file())"
    env = dict(os.environ, PYTHONPATH=str(tree / "scripts"))
    done = subprocess.run([sys.executable, "-c", probe], cwd=tree / "data", env=env, capture_output=True, text=True, timeout=60, check=False)
    assert done.returncode == 0, done.stderr
    assert done.stdout.split() == [str(tree.resolve()), "True"]


def test_every_program_of_the_runner_is_a_script_the_bundle_carries():
    carried = {bootstrap.bundle_name(path, SCRIPTS) for path in bootstrap.code_files(SCRIPTS)}
    assert sorted(set(queue.SCRIPTS.values()) - carried) == []


class ScratchApi:
    def __init__(self, script: bytes):
        self.script = script

    def fetch_scratch(self, sha: str) -> bytes:
        return self.script


@pytest.fixture(scope="module")
def installed(tmp_path_factory) -> Path:
    """The tree of this repo as a runner installs it from the bundle: scripts/ and an empty data/."""
    tree = tmp_path_factory.mktemp("installed")
    (tree / "scripts").mkdir()
    (tree / "data").mkdir()
    queue.install_bundle(BundleApi({"v9": lamac_api.build_bundle(SCRIPTS, "v9")}), "v9", tree / "scripts")
    return tree


@pytest.mark.parametrize("program", sorted(queue.SCRIPTS))
def test_a_try_of_a_program_imports_its_packages_from_the_installed_tree(program, installed, tmp_path, monkeypatch):
    """
    A try runs the main script alone from a temporary folder (launch_try), so a bruteforcer below the top level
    finds its own package and the box only through the deployed scripts/ on PYTHONPATH (absolute imports).
    """
    script = (SCRIPTS / queue.SCRIPTS[program]).read_bytes()
    job = queue.Job(["try:", hashlib.sha256(script).hexdigest(), "try_probe_20261030T120000", "120", "any", "--help"])
    monkeypatch.setattr(queue, "CODE_DIR", installed / "scripts")
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))
    monkeypatch.chdir(installed / "data")

    process = queue.launch_try(ScratchApi(script), job, sys.executable)

    output = (queue.try_folder(job.name) / "output.txt")
    assert process.wait(timeout=120) == 0, output.read_text()
    assert "usage:" in output.read_text()
