"""
One-time setup of the breaker machines against rfox_api (api.rfox.eu): one API token per machine (claims QS_ALL,
KV_ALL and METRICS_ALL, created on the VPS through the local port with the admin token that lives there, so the admin token
never leaves the VPS), and the credentials file ~/.config/voynich/rfox_api.toml (mode 600, outside the synced
tree) on the Pi, the VPS and the staging VPS. The notebook's token is kept in the Pi's file as `token_t14` until
the notebook is back. Run by RemoteFox from the Pi (the assistant may not touch credentials):

PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py all --password <basic auth password of user api>
PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py one --host shoggden --password <...>   (a machine with an ssh target: config via ssh)
PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py one --host kamos1   (any other name: prints the token and the bootstrap command)
PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py create-tokens [--hosts shoggden]   (on the VPS: prints `host token` lines)
PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py write-config --host rpi5 --token ... --password ... [--extra token_t14=...]
PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py claims --add METRICS_ALL [--host rpi5 vps]   (adds claims to the existing tokens
    `voynich-<host>` of every known host, through the VPS like create-tokens; idempotent, one line per token)

A new machine joins without ssh (lamac_bootstrap.py): `one --host <name>` creates its token, adds the name to
`voynich/hosts` in the store (the machines the overview and `command all` know beside HOSTS) and prints the line
to run there. The script it runs and the data it downloads live on the public storage (storage.rfox.eu); the
store keeps only the code bundle (`voynich/code/*`, as for a deploy) and `voynich/data/current`:
PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py publish-bootstrap   (fills the basic auth into a temp copy, prints its scp)
PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py data-bundle [--out /var/tmp] [--programs ~/voynich_tables/wheel_programs_list.jsonl]
PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py publish-data --version <v> --sha256 <hash> --size <bytes>   (after the scp)
"""

from __future__ import annotations

import os
import re
import sys
import json
import time
import hashlib
import tarfile
import argparse
import tempfile
import subprocess
import urllib.error
import urllib.request
from pathlib import Path

HOSTS = ("rpi5", "vps", "rfoxstaging", "t14", "shoggden", "rfoxplayground", "bherzet")
SSH_TARGETS = {"vps": ["bystrousak@rfox.eu"], "rfoxstaging": ["-J", "bystrousak@shoggden.rfox.eu", "root@2a03:3b40:fe:74c::1"], "shoggden": ["bystrousak@shoggden.rfox.eu"], "t14": ["-J", "bystrousak@rfox.eu", "-p", "2223", "bystrousak@localhost"], "rfoxplayground": ["-J", "bystrousak@shoggden.rfox.eu", "root@185.8.164.57"], "bherzet": ["bherzet"]}
API_URL = "https://api.rfox.eu"
VPS = "bystrousak@rfox.eu"
CLAIMS_FILE = "/var/lib/rfox-api/auth_claims.json"
LOCAL_API = "http://127.0.0.1:12247"
HOSTS_KEY = "voynich/hosts"
BOOTSTRAP_NAME = "voynich_bootstrap.py"
DATA_KEY = "voynich/data/current"
HOST_NAME = re.compile(r"[a-z0-9][a-z0-9-]*")
STORAGE_URL = "https://storage.rfox.eu"
STORAGE_TARGET = "bystrousak@rfox.eu:~/web/rfox_storage/"
DATA_DIRS = ("period", "corpus", "metrics")
DATA_PATTERNS = ("*.txt", "*.tsv", "*.md", "*.jsonl")
DATA_SKIPPED = ("results_log.jsonl",)


def main() -> None:
    args = parse_args()
    if args.command == "create-tokens":
        for host, token in create_tokens(args.hosts or HOSTS).items():
            print(host, token)
    elif args.command == "write-config":
        write_config(args.host, args.token, args.password, dict(kv.split("=", 1) for kv in args.extra))
    elif args.command == "claims":
        from pool.lamac_api import Api

        hosts = args.host or known_hosts(Api.from_config())
        print(run_on_vps("add-claims", "--add", *args.add, "--hosts", *hosts), end="")
    elif args.command == "add-claims":
        for line in add_claims(args.add, args.hosts, admin_token()):
            print(line)
    elif args.command == "one":
        setup_one(args.host, args.password)
    elif args.command == "publish-bootstrap":
        publish_bootstrap()
    elif args.command == "data-bundle":
        build_data_bundle_here(Path(args.out), Path(args.programs).expanduser())
    elif args.command == "publish-data":
        publish_data(args.version, args.sha256, args.size)
    else:
        setup_all(args.password)


def setup_one(host: str, password: str | None) -> None:
    """
    A token for one machine, its name in `voynich/hosts`, and then either its config over ssh (a host of
    SSH_TARGETS) or the bootstrap line to run there, which carries the token: it is printed only here.
    """
    if host in SSH_TARGETS and not password:
        raise ValueError(f"{host} gets its config over ssh: --password needed")

    token = tokens_from_vps([host])[host]
    print(f"{HOSTS_KEY}: {register_host(host)}")
    if host in SSH_TARGETS:
        write_config_on(host, token, password)
        return

    print(f"\ntoken voynich-{host} (printed only now, not stored here): {token}")
    print(f"\non {host}:")
    print(f"curl -fsS {STORAGE_URL}/{BOOTSTRAP_NAME} | python3 - {host} {token}")


def register_host(host: str) -> str:
    """The host appended to `voynich/hosts` (seeded with HOSTS when the key is new); nothing when it is there."""
    from pool.lamac_api import Api

    api = Api.from_config()
    hosts = api.kv_get(HOSTS_KEY) or list(HOSTS)
    if host in hosts:
        return f"{host} already listed"
    api.kv_put(HOSTS_KEY, [*hosts, host])
    return f"{host} added ({len(hosts) + 1} machines)"


def known_hosts(api: object) -> list[str]:
    """HOSTS plus the machines `one` registered in the store, in that order, each once."""
    return list(dict.fromkeys([*HOSTS, *(api.kv_get(HOSTS_KEY) or [])]))


def publish_bootstrap() -> None:
    """
    scripts/pool/lamac_bootstrap.py with nginx's basic auth of this machine's config filled in, as a temporary copy
    (mode 600) and the scp line that puts it on the storage; nothing is copied by itself.
    """
    import tomllib

    config = tomllib.loads((Path.home() / ".config" / "voynich" / "rfox_api.toml").read_text())
    path = Path(tempfile.mkdtemp()) / BOOTSTRAP_NAME
    path.touch(mode=0o600)
    path.write_text(fill_bootstrap((repo_root() / "scripts" / "pool" / "lamac_bootstrap.py").read_text(), config["basic_user"], config["basic_password"]))
    print(f"{path}: {path.stat().st_size} B with the basic auth filled in")
    print(f"SSH_AUTH_SOCK= scp {path} {STORAGE_TARGET}{BOOTSTRAP_NAME}")


def fill_bootstrap(text: str, user: str, password: str) -> str:
    """The placeholders' string literals replaced by Python literals of the values (json.dumps escapes them)."""
    for placeholder, value in (('"@@BASIC_USER@@"', user), ('"@@BASIC_PASSWORD@@"', password)):
        if text.count(placeholder) != 1:
            raise ValueError(f"lamac_bootstrap.py should hold {placeholder} exactly once")
        text = text.replace(placeholder, json.dumps(value))
    return text


def build_data_bundle_here(out: Path, programs: Path) -> None:
    version = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    path = out / f"voynich_data_{version}.tar.gz"
    count = build_data_bundle(repo_root(), programs, path)
    digest, size = sha256_of(path), path.stat().st_size
    print(f"{path}: {count} files, {size / 1e6:.0f} MB, sha256 {digest}")
    print(f"\nSSH_AUTH_SOCK= scp {path} {STORAGE_TARGET}")
    print(f"PYTHONPATH=scripts python scripts/pool/lamac_api_setup.py publish-data --version {version} --sha256 {digest} --size {size}")
    print(f"\n{DATA_KEY} will then hold {json.dumps({'url': data_url(version), 'sha256': digest, 'size': size})}")


def build_data_bundle(repo: Path, programs: Path, path: Path) -> int:
    """
    The data a runner needs, as a tar.gz with paths relative to the tree: data/period, data/corpus,
    data/metrics, the data/*.txt|tsv|md|jsonl files (not the breakers' own `lamac_*` files, not
    results_log.jsonl, no sync-conflict copies; checkpoints and job folders are directories and stay out), the
    programs list as data/wheel_programs_list.jsonl, pyproject.toml and uv.lock.

    Returns:
        The number of files packed.
    """
    if not programs.exists():
        raise ValueError(f"{programs}: the programs list is missing (--programs)")

    data = repo / "data"
    files = [(repo / name, name) for name in ("pyproject.toml", "uv.lock")]
    for folder in DATA_DIRS:
        files += [(p, str(p.relative_to(repo))) for p in sorted((data / folder).rglob("*")) if p.is_file() and is_data_file(p)]
    for pattern in DATA_PATTERNS:
        files += [(p, f"data/{p.name}") for p in sorted(data.glob(pattern)) if p.is_file() and is_data_file(p) and not p.name.startswith("lamac_") and p.name not in DATA_SKIPPED]
    files.append((programs, "data/wheel_programs_list.jsonl"))

    path.parent.mkdir(parents=True, exist_ok=True)
    with tarfile.open(path, "w:gz", compresslevel=6) as tar:
        for source, name in files:
            tar.add(source, arcname=name, recursive=False)
    return len(files)


def repo_root() -> Path:
    """The repository of this script; not a module constant, the VPS runs this file from stdin without __file__."""
    return Path(__file__).resolve().parents[2]


def is_data_file(path: Path) -> bool:
    return ".sync-conflict-" not in path.name and "__pycache__" not in path.parts


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1 << 20):
            digest.update(chunk)
    return digest.hexdigest()


def data_url(version: str) -> str:
    return f"{STORAGE_URL}/voynich_data_{version}.tar.gz"


def publish_data(version: str, digest: str, size: int) -> None:
    """`voynich/data/current` set to the uploaded bundle, once the storage serves it with the expected size."""
    from pool.lamac_api import Api

    url = data_url(version)
    with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30) as response:
        served = int(response.headers["Content-Length"])
    if served != size:
        raise ValueError(f"{url} is {served} B, the bundle was {size} B: the upload is not finished or not this one")
    value = {"url": url, "sha256": digest, "size": size}
    Api.from_config().kv_put(DATA_KEY, value)
    print(f"{DATA_KEY} = {json.dumps(value)}")


def setup_all(password: str) -> None:
    tokens = tokens_from_vps(list(HOSTS))
    write_config("rpi5", tokens["rpi5"], password, {"token_t14": tokens["t14"]})
    for host in SSH_TARGETS:
        write_config_on(host, tokens[host], password)


def tokens_from_vps(hosts: list[str]) -> dict[str, str]:
    out = run_on_vps("create-tokens", "--hosts", *hosts)
    tokens = dict(line.split() for line in out.splitlines() if line.strip())
    missing = [h for h in hosts if h not in tokens]
    if missing:
        raise ValueError(f"tokens missing for {missing}; output was:\n{out}")
    return tokens


def run_on_vps(*args: str) -> str:
    """This script run on the VPS (from stdin) with `args`, where the admin token lives; its stdout."""
    env = dict(os.environ, SSH_AUTH_SOCK="")
    run = subprocess.run(["ssh", "-o", "BatchMode=yes", VPS, "python3", "-", *args], input=Path(__file__).read_bytes(), capture_output=True, env=env)
    if run.returncode != 0:
        raise ValueError(f"{args[0]} on the VPS failed:\n{run.stderr.decode(errors='replace')[-1500:]}")
    return run.stdout.decode()


def write_config_on(host: str, token: str, password: str) -> None:
    env = dict(os.environ, SSH_AUTH_SOCK="")
    cmd = ["ssh", "-o", "BatchMode=yes", *SSH_TARGETS[host], "python3", "-", "write-config", "--host", host, "--token", token, "--password", password]
    subprocess.run(cmd, input=Path(__file__).read_bytes(), env=env, check=True)
    print(f"{host}: config zapsán")


def create_tokens(hosts: tuple[str, ...] | list[str]) -> dict[str, str]:
    """On the VPS: a token per host; a stale token of the same name is deleted first (its value cannot be read back)."""
    admin = admin_token()
    existing = set(call("GET", "/auth/", token=admin).keys())
    tokens = {}
    for host in hosts:
        name = f"voynich-{host}"
        if name in existing:
            call("DELETE", "/auth/", {"name": name}, token=admin)
            print(f"{name}: starý token smazán (hodnota se zpětně zjistit nedá), zakládám nový", file=sys.stderr)
        answer = call("POST", "/auth/", {"name": name, "claims": ["QS_ALL", "KV_ALL", "METRICS_ALL"], "description": "runner lamače voynich"}, token=admin)
        tokens[host] = answer if isinstance(answer, str) else answer["token"]
    return tokens


def admin_token() -> str:
    """On the VPS: the admin token from the API's claims file; it never leaves the VPS."""
    claims = json.loads(Path(CLAIMS_FILE).read_text())
    return next(t for t, v in claims.items() if "ADMIN" in v.get("claims", []))


def add_claims(added: list[str], hosts: list[str], admin: str, transport=None) -> list[str]:
    """
    On the VPS: every runner token `voynich-<host>` gets the union of its claims and `added` (PATCH /auth/
    with the admin token); a token that has them all already is left alone.

    Returns:
        One line per host: what changed, that nothing had to, or that the token does not exist.
    """
    send = transport or call
    tokens = send("GET", "/auth/", token=admin)
    lines = []
    for host in hosts:
        name = f"voynich-{host}"
        if name not in tokens:
            lines.append(f"{name}: no such token")
            continue

        have = sorted(tokens[name].get("claims", []))
        wanted = sorted(set(have) | set(added))
        if wanted == have:
            lines.append(f"{name}: already {' '.join(have)}")
            continue
        send("PATCH", "/auth/", {"name": name, "claims": wanted}, token=admin)
        lines.append(f"{name}: {' '.join(have)} -> {' '.join(wanted)}")
    return lines


def call(method: str, path: str, body: dict | None = None, token: str = "") -> dict:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(LOCAL_API + path, data=data, method=method, headers={"X-API-Key": token, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode() or "null")


def write_config(host: str, token: str, password: str, extra: dict[str, str]) -> None:
    folder = Path.home() / ".config" / "voynich"
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "rfox_api.toml"
    lines = [f'url = "{API_URL}"', 'basic_user = "api"', f'basic_password = "{password}"', f'token = "{token}"', f'host = "{host}"'] + [f'{k} = "{v}"' for k, v in extra.items()]
    path.write_text("\n".join(lines) + "\n")
    os.chmod(path, 0o600)
    print(f"{path} zapsán ({host})")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command")
    c = sub.add_parser("create-tokens")
    c.add_argument("--hosts", nargs="*", default=None)
    o = sub.add_parser("one")
    o.add_argument("--host", required=True)
    o.add_argument("--password", default=None, help="basic auth password, needed for a host of SSH_TARGETS only")
    sub.add_parser("publish-bootstrap")
    d = sub.add_parser("data-bundle")
    d.add_argument("--out", default="/var/tmp", help="where the tarball is written (keep it out of the synced tree)")
    d.add_argument("--programs", default="~/voynich_tables/wheel_programs_list.jsonl")
    pd = sub.add_parser("publish-data")
    pd.add_argument("--version", required=True)
    pd.add_argument("--sha256", required=True)
    pd.add_argument("--size", type=int, required=True)
    cl = sub.add_parser("claims", help="add claims to the runner tokens of the known hosts (through the VPS)")
    cl.add_argument("--add", nargs="+", required=True, help="claims to add, e.g. METRICS_ALL")
    cl.add_argument("--host", nargs="+", default=None, help="only these hosts; default HOSTS plus the ones registered in the store")
    ac = sub.add_parser("add-claims", help="on the VPS: the part of `claims` that holds the admin token")
    ac.add_argument("--add", nargs="+", required=True)
    ac.add_argument("--hosts", nargs="+", required=True)
    w = sub.add_parser("write-config")
    w.add_argument("--host", required=True)
    w.add_argument("--token", required=True)
    w.add_argument("--password", required=True)
    w.add_argument("--extra", nargs="*", default=[], help="key=value lines added to the file")
    a = sub.add_parser("all")
    a.add_argument("--password", required=True)
    args = p.parse_args()
    if args.command is None:
        p.error("command needed: all, one, create-tokens, claims, write-config, publish-bootstrap, data-bundle, publish-data")
    if args.command == "one" and not HOST_NAME.fullmatch(args.host):
        p.error(f"host {args.host!r}: lowercase letters, digits and dashes only")
    return args


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
