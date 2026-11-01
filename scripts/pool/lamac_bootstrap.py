"""
Join a fresh Debian/Ubuntu machine to the breaker pool with one command and no ssh from the Pi. The script is
served from the public storage as https://storage.rfox.eu/voynich_bootstrap.py (`lamac_api_setup.py
publish-bootstrap`) and runs on the bare machine, before any venv exists, so it uses the standard library only
and Python 3.9 is enough. The repo copy carries placeholders for nginx's basic auth; `publish-bootstrap` fills
them from the Pi's config into the copy that goes to the storage, so the new machine is asked for no password.

Steps, each one idempotent (a second run updates config, code, data and unit, duplicates nothing):
1. uv in ~/.local/bin (installed from astral.sh when missing).
2. ~/.config/voynich/rfox_api.toml (mode 600): url, basic_user, basic_password, token, host.
3. The code bundle named by `voynich/code/current`, checked file by file against its manifest's sha256 and
   unpacked into <tree>/scripts/ (top-level .py files the bundle lacks are removed, as a deploy does).
4. The data bundle named by `voynich/data/current` ({"url", "sha256", "size"}, built by
   `lamac_api_setup.py data-bundle`), checked against its sha256 and unpacked into <tree>/ (data/ with the
   programs list, pyproject.toml, uv.lock); skipped when <tree>/.data_bundle_sha256 already names it.
5. `uv sync --python 3.14` in <tree>, 3.13 when 3.14 fails.
6. The systemd unit voynich-lamac-queue: a user unit plus `loginctl enable-linger` for a normal user, a system
   unit for root; daemon-reload, enable, restart (SIGTERM drains the jobs, their checkpoints are kept).
7. Notes for the machine's owner in the home directory: README.md (Czech: what runs here, what it costs, how
   to stop, start, throttle, sleep and remove it; a README.md that is not ours is left alone and the notes go
   to README-voynich.md) and the scripts voynich-start.sh, voynich-stop.sh, voynich-slots.sh (RemoteFox
   15 Oct 2026: "hoď mu tam README.md s infem jak to stopnout, nastartovat, throttlovat … pridej mu tam
   start a stop sh scripty").
8. The unit's state and the last lines of the runner's log.

On the new machine (the token comes from `lamac_api_setup.py one --host <host>`):
curl -fsS https://storage.rfox.eu/voynich_bootstrap.py | python3 - <host> <token> [--slots N] [--no-all-cores] [--tree ~/voynich] [--url https://api.rfox.eu]
"""

from __future__ import annotations

import io
import os
import re
import sys
import json
import time
import shutil
import base64
import getpass
import hashlib
import tarfile
import argparse
import tempfile
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from dataclasses import dataclass

API_URL = "https://api.rfox.eu"
BASIC_USER = "@@BASIC_USER@@"
BASIC_PASSWORD = "@@BASIC_PASSWORD@@"
CONFIG = Path.home() / ".config" / "voynich" / "rfox_api.toml"
UNIT = "voynich-lamac-queue"
PYTHONS = ("3.14", "3.13")
HOST_NAME = re.compile(r"[a-z0-9][a-z0-9-]*")
DATA_MARKER = ".data_bundle_sha256"
BUNDLE_SUFFIXES = (".py", ".json")
# The package folders of scripts/ a code bundle carries (refactor phase 3): what the runner and its jobs import; vm2/ the
# wheel machine VM2 (its native core rides in vm2_lib.py; vm2.c and examples/*.vm2 stay home). figures/ and tools/ (the
# web, the refactor) stay home, as do archive/, glyphs/, plants/.
BUNDLE_SUBDIRS = ("box", "analysis", "bruteforcers", "pool", "vm2")
SUBDIR_SUFFIXES = (".py", ".json", ".md", ".tsv")
TOP_LEVEL_DATA = ("pyproject.toml", "uv.lock")
REQUEST_TIMEOUT = 120
CHUNK = 1 << 20
LOG_WAIT = 15
LOG_LINES = 20


def main() -> None:
    args = parse_args()
    tree = Path(args.tree).expanduser().resolve()
    root = os.geteuid() == 0
    check_tools()
    if BASIC_PASSWORD.startswith("@@"):
        raise ValueError("this is the repo copy: run the one `lamac_api_setup.py publish-bootstrap` filled in")

    uv = ensure_uv()
    print(f"uv: {uv}", flush=True)
    print(f"config: {write_config(CONFIG, args.url, args.token, args.host)}", flush=True)
    store = Store(args.url, args.token)
    print(f"code: {install_code(store, tree / 'scripts')}", flush=True)
    print(f"data: {install_data(store, tree)}", flush=True)
    print(f"python: {sync_venv(uv, tree)}", flush=True)

    unit = unit_path(root)
    unit.parent.mkdir(parents=True, exist_ok=True)
    unit.write_text(unit_text(tree, args.host, args.slots, args.all_cores, root))
    print(f"unit: {unit}", flush=True)
    for path in write_owner_notes(Path.home(), tree, args.host, args.slots, root):
        print(f"notes: {path}", flush=True)
    start_unit(root)
    show_state(root, tree / "data" / f"lamac_queue_{args.host}.log")


def check_tools() -> None:
    if sys.version_info < (3, 9):  # noqa: UP036 (runs on bare machines, not under pyproject's 3.13)
        raise ValueError(f"python {sys.version.split()[0]} is too old, 3.9 at least")
    if not shutil.which("systemctl"):
        raise ValueError("systemctl is missing: the runner runs as a systemd unit")


def ensure_uv() -> Path:
    """uv on PATH or in ~/.local/bin, else installed there by astral's installer (which then needs curl)."""
    local = Path.home() / ".local" / "bin" / "uv"
    found = shutil.which("uv") or (str(local) if local.exists() else None)
    if found:
        return Path(found)

    if not shutil.which("curl"):
        raise ValueError("curl is needed to install uv: apt install curl")
    installer = subprocess.run(["curl", "-LsSf", "https://astral.sh/uv/install.sh"], capture_output=True, check=True).stdout
    subprocess.run(["sh"], input=installer, env=dict(os.environ, UV_NO_MODIFY_PATH="1"), check=True)
    if not local.exists():
        raise ValueError(f"the uv installer finished but {local} is not there")
    return local


def write_config(path: Path, url: str, token: str, host: str) -> Path:
    """The credentials file, mode 600 before anything is written into it; TOML basic strings via json.dumps."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch(mode=0o600, exist_ok=True)
    os.chmod(path, 0o600)
    values = {"url": url, "basic_user": BASIC_USER, "basic_password": BASIC_PASSWORD, "token": token, "host": host}
    path.write_text("".join(f"{key} = {json.dumps(value)}\n" for key, value in values.items()))
    return path


def install_code(store: Store, scripts: Path) -> str:
    version = json.loads(store.get("voynich/code/current"))
    tarball = store.get(f"voynich/code/{version}")
    manifest = json.loads(store.get(f"voynich/code/{version}/manifest"))
    files = verified_bundle(tarball, manifest["sha256"])

    scripts.mkdir(parents=True, exist_ok=True)
    stale = [path for path in code_files(scripts) if bundle_name(path, scripts) not in files]
    for path in stale:
        path.unlink()
    for subdir in BUNDLE_SUBDIRS:
        remove_empty_dirs(scripts / subdir)
    for name, (data, mode) in files.items():
        target = scripts / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        target.chmod(mode)
    record_deployed(scripts, manifest)
    return f"{version}: {len(files)} scripts verified and installed, {len(stale)} stale removed"


def code_files(scripts: Path, subdirs: bool = True) -> list[Path]:
    """
    The files a code bundle carries: the top-level .py and .json files and, with `subdirs`, every .py, .json,
    .md and .tsv file under the package folders of BUNDLE_SUBDIRS (is_bundle_path; no __pycache__, no sync-conflict copy). Lives here, not in
    lamac_api, because this bootstrap (stdlib only) removes the stale ones the same way a deploy does. A runner
    older than the subfolder refuses a bundle with box/ in it; `subdirs=False` builds one without (rollback tests).
    """
    found = [path for path in scripts.iterdir() if path.is_file()]
    for subdir in BUNDLE_SUBDIRS if subdirs else ():
        nested = scripts / subdir
        if nested.is_dir():
            found += [path for path in nested.rglob("*") if path.is_file()]
    return sorted(path for path in found if is_bundle_path(bundle_name(path, scripts)))


def bundle_name(path: Path, scripts: Path) -> str:
    """The name a file has in the bundle and its manifest: its path under scripts/, parts joined by `/`."""
    return path.relative_to(scripts).as_posix()


def is_bundle_path(name: str) -> bool:
    """
    Whether a code bundle may carry `name` (relative to scripts/): a top-level .py or .json file, or a .py,
    .json, .md or .tsv file under a folder of BUNDLE_SUBDIRS. Never an absolute path, `..`, `.`, an empty part or a backslash, so an
    unpacked bundle cannot write outside scripts/; never __pycache__ nor a sync-conflict copy.
    """
    parts = name.split("/")
    if "\\" in name or ".sync-conflict-" in name or "__pycache__" in parts or any(part in ("", ".", "..") for part in parts):
        return False
    if len(parts) == 1:
        return name.endswith(BUNDLE_SUFFIXES)
    return parts[0] in BUNDLE_SUBDIRS and name.endswith(SUBDIR_SUFFIXES)


def remove_empty_dirs(root: Path) -> None:
    """
    Every directory under `root` (and `root`) left empty once a deploy removed its files: an empty folder of a
    package the bundle dropped would still import, as a namespace package.
    """
    if not root.is_dir():
        return

    for path in sorted((p for p in [root, *root.rglob("*")] if p.is_dir()), reverse=True):
        if not any(path.iterdir()):
            path.rmdir()

def deployed_record(scripts: Path) -> Path:
    """
    Beside the tree, not in it: a deploy swaps the tree, and in the Pi's git tree a file in scripts/ would
    make every `lamac_api.py deploy` version `+dirty`. Lives here (stdlib only, runs before the venv) so the
    runner's deploy and the bootstrap write the same record; lamac_queue imports it.
    """
    return scripts.with_name(scripts.name + ".deployed.json")


def record_deployed(scripts: Path, manifest: dict) -> None:
    path = deployed_record(scripts)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps({key: manifest.get(key) for key in ("version", "seq", "sha256")}))
    tmp.replace(path)


def verified_bundle(tarball: bytes, wanted: dict[str, str]) -> dict[str, tuple[bytes, int]]:
    """
    {file: (bytes, mode)} of a code bundle whose files match the manifest's sha256 exactly (same names, same
    hashes); a member is_bundle_path refuses (outside scripts/, outside the folders of BUNDLE_SUBDIRS, another suffix) refuses the bundle.

    Raises:
        ValueError: On a member that is not a file a bundle carries, or any difference from the manifest.
    """
    files = {}
    with tarfile.open(fileobj=io.BytesIO(tarball), mode="r:gz") as tar:
        for member in tar.getmembers():
            if not member.isfile() or not is_bundle_path(member.name):
                raise ValueError(f"the code bundle holds {member.name!r}, not a top-level .py or .json file nor a file under {'/, '.join(BUNDLE_SUBDIRS)}/")
            files[member.name] = (tar.extractfile(member).read(), member.mode)

    got = {name: hashlib.sha256(data).hexdigest() for name, (data, _) in files.items()}
    wrong = sorted(name for name in got.keys() | wanted.keys() if got.get(name) != wanted.get(name))
    if wrong:
        raise ValueError(f"the code bundle differs from its manifest in {wrong}")
    return files


def install_data(store: Store, tree: Path) -> str:
    current = json.loads(store.get("voynich/data/current"))
    marker = tree / DATA_MARKER
    if marker.exists() and marker.read_text().strip() == current["sha256"]:
        return f"{current['url']} already unpacked"

    tree.mkdir(parents=True, exist_ok=True)
    print(f"downloading {current['url']} ({current['size'] / 1e6:.0f} MB)", flush=True)
    with tempfile.TemporaryFile(dir=tree) as download:
        digest, size = fetch_to(current["url"], download)
        if size != current["size"] or digest != current["sha256"]:
            raise ValueError(f"{current['url']}: got {size} B sha256 {digest}, the store says {current['size']} B {current['sha256']}")
        download.seek(0)
        count = unpack_data(download, tree)
    marker.write_text(current["sha256"] + "\n")
    return f"{current['url']}: sha256 verified, {count} files unpacked into {tree}"


def fetch_to(url: str, target: io.BufferedIOBase) -> tuple[str, int]:
    """The URL streamed into the open file; returns its sha256 and size."""
    digest = hashlib.sha256()
    size = 0
    with urllib.request.urlopen(url, timeout=REQUEST_TIMEOUT) as response:
        while chunk := response.read(CHUNK):
            digest.update(chunk)
            target.write(chunk)
            size += len(chunk)
    return digest.hexdigest(), size


def unpack_data(fileobj: io.BufferedIOBase, tree: Path) -> int:
    """
    The data tarball into the tree. Only regular files and directories under data/ plus pyproject.toml and
    uv.lock are accepted, so a bundle can never overwrite scripts/ or the venv.

    Raises:
        ValueError: On any other member.
    """
    with tarfile.open(fileobj=fileobj, mode="r:gz") as tar:
        members = tar.getmembers()
        for member in members:
            parts = Path(member.name).parts
            allowed = member.name in TOP_LEVEL_DATA or (parts[:1] == ("data",) and ".." not in parts)
            if not allowed or member.name.startswith("/") or not (member.isfile() or member.isdir()):
                raise ValueError(f"the data bundle holds {member.name!r}, outside data/ or not a plain file")
        extra = {"filter": "data"} if hasattr(tarfile, "data_filter") else {}
        tar.extractall(tree, members, **extra)
    return sum(member.isfile() for member in members)


def sync_venv(uv: Path, tree: Path) -> str:
    """`uv sync` with the first Python of PYTHONS that works; returns the one used."""
    for version in PYTHONS:
        run = subprocess.run([str(uv), "sync", "--python", version], cwd=tree, check=False)
        if run.returncode == 0:
            return f"{version} in {tree / '.venv'}"
        print(f"uv sync --python {version} failed (exit {run.returncode})", file=sys.stderr, flush=True)
    raise ValueError(f"uv sync failed with every python of {PYTHONS}")


def unit_path(root: bool) -> Path:
    if root:
        return Path("/etc/systemd/system") / f"{UNIT}.service"
    return Path.home() / ".config" / "systemd" / "user" / f"{UNIT}.service"


def unit_text(tree: Path, host: str, slots: int, all_cores: bool, root: bool) -> str:
    python = tree / ".venv" / "bin" / "python"
    cores = " --all-cores" if all_cores else ""
    return f"""[Unit]
Description=Voynich: queue runner of the breaker jobs on {host} (shared queue in rfox_api)
After=network-online.target
Wants=network-online.target

[Service]
WorkingDirectory={tree / "data"}
Environment=PYTHONPATH=../scripts
Environment=VOYNICH_PROGRAMS={tree / "data" / "wheel_programs_list.jsonl"}
ExecStart={python} ../scripts/lamac_queue.py --slots {slots}{cores} --python {python}
Nice=19
KillMode=mixed
TimeoutStopSec=200
Restart=on-failure
RestartSec=30
StandardOutput=append:{tree / "data" / f"lamac_queue_{host}.log"}
StandardError=inherit

[Install]
WantedBy={"multi-user.target" if root else "default.target"}
"""


NOTES_MARK = "<!-- voynich breaker notes -->"


def write_owner_notes(home: Path, tree: Path, host: str, slots: int, root: bool) -> list[Path]:
    """README.md (or README-voynich.md when a foreign README.md is there) and the three scripts, mode 755."""
    readme = home / "README.md"
    if readme.exists() and NOTES_MARK not in readme.read_text(errors="replace"):
        readme = home / "README-voynich.md"
    readme.write_text(owner_readme(tree, host, slots, root))
    written = [readme]
    for name, body in owner_scripts(tree, host, root).items():
        path = home / name
        path.write_text(body)
        path.chmod(0o755)
        written.append(path)
    return written


def owner_readme(tree: Path, host: str, slots: int, root: bool) -> str:
    ctl = " ".join(systemctl(root))
    log = tree / "data" / f"lamac_queue_{host}.log"
    return f"""{NOTES_MARK}
# Co tu běží: lamač Voynichova rukopisu

Tenhle stroj (`{host}`) je jedním z počítačů, které hrubou silou zkoušejí postupy šifrování Voynichova
rukopisu (projekt RemoteFoxe, https://github.com/Bystroushaak/lets_crack_voynich). Co se právě počítá a jak
je na tom tenhle stroj, ukazuje stránka http://kitakitsune.org/sync/tmp/voynich/data/lamac_dashboard.html.

Všechno běží pod jednou systemd službou `{UNIT}`. Ta si z fronty bere úlohy a pouští je jako podprocesy,
nejvýš {slots} naráz (jedna úloha = jedno jádro). Kód a data jsou v `{tree}`, log v `{log}`.

## Co to žere

- CPU: počet úloh naráz = {slots}, každá na jednom jádru, všechno s `nice 19`, takže cokoli jiného na stroji dostane přednost.
- Paměť: zhruba 0,3 až 1 GB na úlohu; když volné paměti zbývá pod 1,2 GB, runner další úlohu nebere.
- Disk: pár set MB v `{tree}`. Síť: jen malé zprávy do fronty, žádné stahování dat za běhu.

## Zastavit a spustit

```
./voynich-stop.sh      # zastaví službu; běžící úlohy se do 200 s uloží a vrátí do fronty, nic se neztratí
./voynich-start.sh     # spustí službu znova, úlohy pokračují tam, kde skončily
```

Totéž ručně: `{ctl} stop {UNIT}` a `{ctl} start {UNIT}`. Stav: `{ctl} status {UNIT}`,
poslední řádky logu: `tail -n 30 {log}`.

## Přiškrtit

```
./voynich-slots.sh 1   # nejvýš jedna úloha naráz (1 jádro); přebytečné úlohy se uloží a vrátí do fronty
./voynich-slots.sh {slots}   # zpátky na plný počet
```

Změna platí do další změny, přežije i restart služby. Úplné ticho = `./voynich-stop.sh`.

## Uspání, restart, výpadek sítě

Nic není potřeba řešit. Výpadek nebo spánek do 15 minut si úlohy nevšimnou a dopočítají se. Po delším
výpadku si rozdělanou úlohu vezme jiný stroj z posledního uloženého stavu a tady se po probuzení sama
ukončí do pár sekund. Po restartu stroje se služba spustí sama.

## Úplně odstranit

```
./voynich-stop.sh
{ctl} disable {UNIT}
rm -rf {tree} {"/etc/systemd/system/" + UNIT + ".service" if root else "~/.config/systemd/user/" + UNIT + ".service && loginctl disable-linger"}
rm -f ~/.config/voynich/rfox_api.toml ~/voynich-start.sh ~/voynich-stop.sh ~/voynich-slots.sh
```

Kdyby cokoli: RemoteFox.
"""


def owner_scripts(tree: Path, host: str, root: bool) -> dict[str, str]:
    ctl = " ".join(systemctl(root))
    python = tree / ".venv" / "bin" / "python"
    return {
        "voynich-start.sh": f"""#!/bin/sh
# Voynich breaker: start the runner service; the jobs go on from their saved state.
{ctl} start {UNIT} && {ctl} --no-pager status {UNIT} | head -n 5
""",
        "voynich-stop.sh": f"""#!/bin/sh
# Voynich breaker: stop the runner service; running jobs save their state (up to 200 s) and go back to the queue.
{ctl} stop {UNIT} && {ctl} --no-pager status {UNIT} | head -n 3
""",
        "voynich-slots.sh": f"""#!/bin/sh
# Voynich breaker: at most N jobs at once on this machine (N = cores used); the order goes through the queue's store.
[ -n "$1" ] || {{ echo "usage: $0 N"; exit 2; }}
cd {tree / "data"} && PYTHONPATH=../scripts exec {python} ../scripts/lamac_api.py command {host} slots "$1"
""",
    }


def start_unit(root: bool) -> None:
    """Linger first (a user unit must outlive the login), then reload, enable and (re)start the unit."""
    if not root:
        subprocess.run(["loginctl", "enable-linger", getpass.getuser()], check=True)
    for step in (["daemon-reload"], ["enable", UNIT], ["restart", UNIT]):
        subprocess.run(systemctl(root) + step, env=systemctl_env(root), check=True)


def systemctl(root: bool) -> list[str]:
    return ["systemctl"] if root else ["systemctl", "--user"]


def systemctl_env(root: bool) -> dict[str, str]:
    """`systemctl --user` needs XDG_RUNTIME_DIR, which a `su` or a bare ssh command may not set."""
    if root:
        return dict(os.environ)
    return dict(os.environ, XDG_RUNTIME_DIR=os.environ.get("XDG_RUNTIME_DIR") or f"/run/user/{os.getuid()}")


def show_state(root: bool, log: Path) -> None:
    time.sleep(LOG_WAIT)
    state = subprocess.run(systemctl(root) + ["is-active", UNIT], env=systemctl_env(root), capture_output=True, text=True, check=False)
    print(f"\n{UNIT}: {state.stdout.strip()}")
    lines = log.read_text(errors="replace").splitlines()[-LOG_LINES:] if log.exists() else [f"({log} not written yet)"]
    print("\n".join(lines))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("host", help="the machine's name in the pool (heartbeats, logs, orders)")
    p.add_argument("token", help="its API token, printed by `lamac_api_setup.py one --host <host>`")
    p.add_argument("--slots", type=int, default=os.cpu_count() or 1, help="parallel jobs (default: the cpu count)")
    p.add_argument("--no-all-cores", dest="all_cores", action="store_false", help="keep one core free")
    p.add_argument("--tree", default="~/voynich", help="where scripts/, data/ and .venv go")
    p.add_argument("--url", default=API_URL)
    args = p.parse_args()
    if not HOST_NAME.fullmatch(args.host):
        p.error(f"host {args.host!r}: lowercase letters, digits and dashes only")
    if args.slots < 1:
        p.error("--slots must be at least 1")
    return args


@dataclass(frozen=True)
class Store:
    """The kv store of rfox_api: basic auth at nginx, this machine's token (X-API-Key) at the API."""

    url: str
    token: str

    def get(self, key: str) -> bytes:
        basic = base64.b64encode(f"{BASIC_USER}:{BASIC_PASSWORD}".encode()).decode()
        headers = {"Authorization": f"Basic {basic}", "X-API-Key": self.token}
        request = urllib.request.Request(f"{self.url.rstrip('/')}/kv/{key}", headers=headers)
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
            return response.read()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, subprocess.CalledProcessError, urllib.error.URLError) as error:
        print(f"bootstrap failed: {error}", file=sys.stderr)
        sys.exit(1)
