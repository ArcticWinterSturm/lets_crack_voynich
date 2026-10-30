import io
import ast
import sys
import json
import stat
import tarfile
import hashlib
import tomllib
from pathlib import Path

import pytest

from pool import lamac_api
from pool import lamac_api_setup
from pool import lamac_bootstrap as bootstrap


def make_code_bundle(folder: Path, files: dict[str, str]) -> tuple[bytes, dict]:
    folder.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        (folder / name).write_text(text)
    return lamac_api.build_bundle(folder, "v1")


def make_repo(root: Path) -> Path:
    data = root / "data"
    for name in ("period/a/x.txt", "corpus/c.txt", "metrics/m.tsv", "notes.md", "rows.jsonl", "words.txt", "lamac_hruba_0of4_latin_run.txt", "results_log.jsonl", "words.sync-conflict-20261015-1.txt", "checkpoints/sito.json", "lamac_fronta/a.job"):
        (data / name).parent.mkdir(parents=True, exist_ok=True)
        (data / name).write_text(name)
    (root / "pyproject.toml").write_text("[project]\n")
    (root / "uv.lock").write_text("lock\n")
    programs = root / "tables" / "wheel_programs_list.jsonl"
    programs.parent.mkdir()
    programs.write_text('{"p": 1}\n')
    return programs


@pytest.fixture
def machine(tmp_path, monkeypatch):
    """A fake bare machine: a store serving a code and a data bundle, uv/systemctl replaced by recorders."""
    tarball, manifest = make_code_bundle(tmp_path / "src", {"lamac_queue.py": "print('runner')\n", "lamac_api.py": "API = 1\n"})
    programs = make_repo(tmp_path / "repo")
    data_bundle = tmp_path / "voynich_data_v9.tar.gz"
    lamac_api_setup.build_data_bundle(tmp_path / "repo", programs, data_bundle)
    data_bytes = data_bundle.read_bytes()
    kv = {
        "voynich/code/current": json.dumps("v1").encode(),
        "voynich/code/v1": tarball,
        "voynich/code/v1/manifest": json.dumps(manifest).encode(),
        "voynich/data/current": json.dumps({"url": data_bundle.as_uri(), "sha256": hashlib.sha256(data_bytes).hexdigest(), "size": len(data_bytes)}).encode(),
    }
    calls = []

    class FakeStore:
        def __init__(self, url, token):
            calls.append(("store", url, token))

        def get(self, key):
            return kv[key]

    monkeypatch.setattr(bootstrap, "Store", FakeStore)
    monkeypatch.setattr(bootstrap, "CONFIG", tmp_path / "home" / ".config" / "voynich" / "rfox_api.toml")
    monkeypatch.setattr(bootstrap, "ensure_uv", lambda: Path("/fake/uv"))
    monkeypatch.setattr(bootstrap, "sync_venv", lambda uv, tree: calls.append(("uv", tree)) or "3.14")
    monkeypatch.setattr(bootstrap, "unit_path", lambda root: tmp_path / "units" / "voynich-lamac-queue.service")
    monkeypatch.setattr(bootstrap, "start_unit", lambda root: calls.append(("start", root)))
    monkeypatch.setattr(bootstrap, "show_state", lambda root, log: calls.append(("state", log)))
    monkeypatch.setattr(bootstrap.os, "geteuid", lambda: 1000)
    monkeypatch.setattr(bootstrap, "BASIC_USER", "api")
    monkeypatch.setattr(bootstrap, "BASIC_PASSWORD", 'filled "pw"')
    return tmp_path, kv, calls


def run_bootstrap(monkeypatch, argv):
    monkeypatch.setattr(sys, "argv", ["-", *argv])
    bootstrap.main()


def test_args_defaults_and_flags(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["-", "kamos1", "tok"])
    args = bootstrap.parse_args()
    assert (args.host, args.token, args.all_cores, args.tree, args.url) == ("kamos1", "tok", True, "~/voynich", "https://api.rfox.eu")
    assert args.slots == (bootstrap.os.cpu_count() or 1)

    monkeypatch.setattr(sys, "argv", ["-", "kamos1", "tok", "--slots", "3", "--no-all-cores", "--url", "https://workers.example"])
    args = bootstrap.parse_args()
    assert (args.slots, args.all_cores, args.url) == (3, False, "https://workers.example")

    monkeypatch.setattr(sys, "argv", ["-", "Bad_Name", "tok"])
    with pytest.raises(SystemExit):
        bootstrap.parse_args()


def test_bootstrap_installs_everything_and_is_idempotent(machine, monkeypatch):
    tmp_path, kv, calls = machine
    tree = tmp_path / "voynich"
    run_bootstrap(monkeypatch, ["kamos1", "tok-123", "--slots", "4", "--tree", str(tree)])

    config = bootstrap.CONFIG
    assert stat.S_IMODE(config.stat().st_mode) == 0o600
    assert tomllib.loads(config.read_text()) == {"url": "https://api.rfox.eu", "basic_user": "api", "basic_password": 'filled "pw"', "token": "tok-123", "host": "kamos1"}
    assert ("store", "https://api.rfox.eu", "tok-123") in calls

    assert sorted(p.name for p in (tree / "scripts").glob("*.py")) == ["lamac_api.py", "lamac_queue.py"]
    assert (tree / "data" / "wheel_programs_list.jsonl").read_text() == '{"p": 1}\n'
    assert (tree / "data" / "period" / "a" / "x.txt").exists()
    assert (tree / "pyproject.toml").exists()
    assert (tree / bootstrap.DATA_MARKER).read_text().strip() == json.loads(kv["voynich/data/current"])["sha256"]

    unit = (tmp_path / "units" / "voynich-lamac-queue.service").read_text()
    python = tree / ".venv" / "bin" / "python"
    assert f"WorkingDirectory={tree / 'data'}" in unit
    assert "Environment=PYTHONPATH=../scripts" in unit
    assert f"Environment=VOYNICH_PROGRAMS={tree / 'data' / 'wheel_programs_list.jsonl'}" in unit
    assert f"ExecStart={python} ../scripts/lamac_queue.py --slots 4 --all-cores --python {python}" in unit
    assert f"StandardOutput=append:{tree / 'data' / 'lamac_queue_kamos1.log'}" in unit
    assert "KillMode=mixed" in unit and "TimeoutStopSec=200" in unit and "Restart=on-failure" in unit
    assert "WantedBy=default.target" in unit
    assert ("start", False) in calls

    (tree / "scripts" / "stale.py").write_text("old\n")
    (tree / "data" / "period" / "a" / "x.txt").write_text("touched")
    run_bootstrap(monkeypatch, ["kamos1", "tok-456", "--slots", "2", "--no-all-cores", "--tree", str(tree)])
    assert not (tree / "scripts" / "stale.py").exists()
    assert (tree / "data" / "period" / "a" / "x.txt").read_text() == "touched", "same data bundle: not unpacked again"
    assert tomllib.loads(config.read_text())["token"] == "tok-456"
    unit = (tmp_path / "units" / "voynich-lamac-queue.service").read_text()
    assert "--slots 2 --python" in unit and unit.count("ExecStart=") == 1


def test_owner_notes_and_scripts(tmp_path):
    tree = tmp_path / "voynich"
    written = bootstrap.write_owner_notes(tmp_path, tree, "kamos1", 2, root=False)
    assert [p.name for p in written] == ["README.md", "voynich-start.sh", "voynich-stop.sh", "voynich-slots.sh"]
    readme = (tmp_path / "README.md").read_text()
    assert readme.startswith(bootstrap.NOTES_MARK)
    assert "systemctl --user stop voynich-lamac-queue" in readme and "nejvýš 2 naráz" in readme
    assert "lamac_dashboard.html" in readme and "loginctl disable-linger" in readme
    for name in ("voynich-start.sh", "voynich-stop.sh", "voynich-slots.sh"):
        assert stat.S_IMODE((tmp_path / name).stat().st_mode) == 0o755
        assert (tmp_path / name).read_text().startswith("#!/bin/sh\n")
    assert "systemctl --user start voynich-lamac-queue" in (tmp_path / "voynich-start.sh").read_text()
    assert f"lamac_api.py command kamos1 slots \"$1\"" in (tmp_path / "voynich-slots.sh").read_text()
    assert f"cd {tree / 'data'}" in (tmp_path / "voynich-slots.sh").read_text()

    bootstrap.write_owner_notes(tmp_path, tree, "kamos1", 2, root=False)
    assert not (tmp_path / "README-voynich.md").exists(), "our own README is rewritten in place"
    (tmp_path / "README.md").write_text("the owner's own notes\n")
    written = bootstrap.write_owner_notes(tmp_path, tree, "kamos1", 2, root=False)
    assert written[0].name == "README-voynich.md" and (tmp_path / "README.md").read_text() == "the owner's own notes\n"

    as_root = bootstrap.owner_readme(Path("/root/voynich"), "kamos2", 8, root=True)
    assert "systemctl stop voynich-lamac-queue" in as_root and "--user" not in as_root and "disable-linger" not in as_root


def test_root_gets_a_system_unit(tmp_path):
    unit = bootstrap.unit_text(Path("/root/voynich"), "kamos2", 8, True, root=True)
    assert "WantedBy=multi-user.target" in unit
    assert bootstrap.unit_path(True) == Path("/etc/systemd/system/voynich-lamac-queue.service")


def test_install_code_records_the_release_for_the_runner(tmp_path):
    import lamac_queue

    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "lamac_queue.py").write_text("print('runner')\n")
    tarball, manifest = lamac_api.build_bundle(tmp_path / "src", "v1", seq=7)
    kv = {"voynich/code/current": json.dumps("v1").encode(), "voynich/code/v1": tarball, "voynich/code/v1/manifest": json.dumps(manifest).encode()}

    class FakeStore:
        def get(self, key):
            return kv[key]

    scripts = tmp_path / "voynich" / "scripts"
    bootstrap.install_code(FakeStore(), scripts)
    assert json.loads((tmp_path / "voynich" / "scripts.deployed.json").read_text()) == {"version": "v1", "seq": 7, "sha256": manifest["sha256"]}
    assert lamac_queue.running_version(scripts) == ("v1", "v7")


def test_code_bundle_with_a_wrong_sha256_is_refused(tmp_path):
    tarball, manifest = make_code_bundle(tmp_path, {"lamac_queue.py": "x = 1\n"})
    assert set(bootstrap.verified_bundle(tarball, manifest["sha256"])) == {"lamac_queue.py"}
    with pytest.raises(ValueError, match="lamac_queue.py"):
        bootstrap.verified_bundle(tarball, {"lamac_queue.py": "0" * 64})
    with pytest.raises(ValueError, match="missing.py"):
        bootstrap.verified_bundle(tarball, {**manifest["sha256"], "missing.py": "0" * 64})


def test_data_bundle_with_a_wrong_sha256_is_refused(machine, monkeypatch):
    tmp_path, kv, _ = machine
    current = json.loads(kv["voynich/data/current"])
    kv["voynich/data/current"] = json.dumps({**current, "sha256": "0" * 64}).encode()
    with pytest.raises(ValueError, match="sha256"):
        run_bootstrap(monkeypatch, ["kamos1", "tok", "--tree", str(tmp_path / "voynich")])
    assert not (tmp_path / "voynich" / "data").exists()


def test_data_bundle_may_not_write_outside_data(tmp_path):
    buffer = io.BytesIO()
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        info = tarfile.TarInfo("scripts/lamac_queue.py")
        info.size = 1
        tar.addfile(info, io.BytesIO(b"x"))
    buffer.seek(0)
    with pytest.raises(ValueError, match="scripts/lamac_queue.py"):
        bootstrap.unpack_data(buffer, tmp_path)


def test_data_bundle_command_packs_the_right_files(tmp_path):
    programs = make_repo(tmp_path / "repo")
    path = tmp_path / "out" / "voynich_data_v1.tar.gz"
    count = lamac_api_setup.build_data_bundle(tmp_path / "repo", programs, path)
    with tarfile.open(path) as tar:
        names = sorted(tar.getnames())
    assert names == sorted(["pyproject.toml", "uv.lock", "data/period/a/x.txt", "data/corpus/c.txt", "data/metrics/m.tsv", "data/notes.md", "data/rows.jsonl", "data/words.txt", "data/wheel_programs_list.jsonl"])
    assert count == len(names)
    assert lamac_api_setup.sha256_of(path) == hashlib.sha256(path.read_bytes()).hexdigest()


def test_known_hosts_adds_the_registered_ones():
    class FakeApi:
        def kv_get(self, key):
            return ["rpi5", "kamos1"] if key == lamac_api_setup.HOSTS_KEY else None

    assert lamac_api_setup.known_hosts(FakeApi()) == [*lamac_api_setup.HOSTS, "kamos1"]


class RecordingConnection:
    def __init__(self):
        self.headers = None

    def request(self, method, path, body=None, headers=None):
        self.headers = headers

    def getresponse(self):
        class Response:
            status = 200

            def read(self):
                return b"null"

        return Response()


def sent_headers(config: Path) -> dict:
    api = lamac_api.Api.from_config(config)
    connection = RecordingConnection()
    api.link.append(connection)
    api.request("GET", "/kv/x")
    return connection.headers


def test_api_without_basic_fields_sends_the_token_only(tmp_path):
    config = tmp_path / "rfox_api.toml"
    config.write_text('url = "https://workers.example/"\ntoken = "tok"\nhost = "kamos1"\n')
    assert sent_headers(config) == {"X-API-Key": "tok", "Content-Type": "application/json"}

    config.write_text('url = "https://api.rfox.eu"\nbasic_user = "api"\nbasic_password = "pw"\ntoken = "tok"\nhost = "rpi5"\n')
    assert sent_headers(config)["Authorization"] == "Basic YXBpOnB3"


def test_publish_fills_the_placeholders(monkeypatch):
    text = (Path(bootstrap.__file__)).read_text()
    filled = lamac_api_setup.fill_bootstrap(text, "api", 'p"w\\x')
    values = dict(line.split(" = ", 1) for line in filled.splitlines() if line.startswith("BASIC_"))
    assert (ast.literal_eval(values["BASIC_USER"]), ast.literal_eval(values["BASIC_PASSWORD"])) == ("api", 'p"w\\x')


def test_repo_copy_refuses_to_run(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "argv", ["-", "kamos1", "tok", "--tree", str(tmp_path)])
    with pytest.raises(ValueError, match="repo copy"):
        bootstrap.main()


def test_add_claims_patches_only_the_tokens_missing_a_claim():
    tokens = {"voynich-rpi5": {"claims": ["QS_ALL", "KV_ALL"]}, "voynich-vps": {"claims": ["KV_ALL", "METRICS_ALL", "QS_ALL"]}, "admin": {"claims": ["ADMIN"]}}
    sent = []

    def transport(method, path, body=None, token=""):
        sent.append((method, path, body, token))
        if method == "PATCH":
            tokens[body["name"]]["claims"] = body["claims"]
            return True
        return tokens

    lines = lamac_api_setup.add_claims(["METRICS_ALL"], ["rpi5", "vps", "nope"], "adm", transport)
    assert lines == ["voynich-rpi5: KV_ALL QS_ALL -> KV_ALL METRICS_ALL QS_ALL", "voynich-vps: already KV_ALL METRICS_ALL QS_ALL", "voynich-nope: no such token"]
    assert sent == [("GET", "/auth/", None, "adm"), ("PATCH", "/auth/", {"name": "voynich-rpi5", "claims": ["KV_ALL", "METRICS_ALL", "QS_ALL"]}, "adm")]

    sent.clear()
    again = lamac_api_setup.add_claims(["METRICS_ALL"], ["rpi5", "vps"], "adm", transport)
    assert again == ["voynich-rpi5: already KV_ALL METRICS_ALL QS_ALL", "voynich-vps: already KV_ALL METRICS_ALL QS_ALL"]
    assert [method for method, *_ in sent] == ["GET"]


def test_install_code_takes_json_data_and_removes_stale_json(tmp_path):
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "lamac_queue.py").write_text("print('runner')\n")
    (tmp_path / "src" / "sieve_targets.json").write_text('{"a": 1}')
    tarball, manifest = lamac_api.build_bundle(tmp_path / "src", "v1", seq=8)
    assert set(bootstrap.verified_bundle(tarball, manifest["sha256"])) == {"lamac_queue.py", "sieve_targets.json"}
    kv = {"voynich/code/current": json.dumps("v1").encode(), "voynich/code/v1": tarball, "voynich/code/v1/manifest": json.dumps(manifest).encode()}

    class FakeStore:
        def get(self, key):
            return kv[key]

    scripts = tmp_path / "voynich" / "scripts"
    scripts.mkdir(parents=True)
    (scripts / "stale.json").write_text("{}")
    bootstrap.install_code(FakeStore(), scripts)
    assert sorted(p.name for p in scripts.iterdir()) == ["lamac_queue.py", "sieve_targets.json"]
