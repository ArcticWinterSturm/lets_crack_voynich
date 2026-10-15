"""
One-time setup of the breaker machines against rfox_api (api.rfox.eu): one API token per machine (claims QS_ALL
and KV_ALL, created on the VPS through the local port with the admin token that lives there, so the admin token
never leaves the VPS), and the credentials file ~/.config/voynich/rfox_api.toml (mode 600, outside the synced
tree) on the Pi, the VPS and the staging VPS. The notebook's token is kept in the Pi's file as `token_t14` until
the notebook is back. Run by RemoteFox from the Pi (the assistant may not touch credentials):

python scripts/lamac_api_setup.py all --password <basic auth password of user api>
python scripts/lamac_api_setup.py one --host shoggden --password <...>   (a machine added later)
python scripts/lamac_api_setup.py create-tokens [--hosts shoggden]   (on the VPS: prints `host token` lines)
python scripts/lamac_api_setup.py write-config --host rpi5 --token ... --password ... [--extra token_t14=...]
"""

from __future__ import annotations

import os
import sys
import json
import argparse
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


def main() -> None:
    args = parse_args()
    if args.command == "create-tokens":
        for host, token in create_tokens(args.hosts or HOSTS).items():
            print(host, token)
    elif args.command == "write-config":
        write_config(args.host, args.token, args.password, dict(kv.split("=", 1) for kv in args.extra))
    elif args.command == "one":
        tokens = tokens_from_vps([args.host])
        write_config_on(args.host, tokens[args.host], args.password)
    else:
        setup_all(args.password)


def setup_all(password: str) -> None:
    tokens = tokens_from_vps(list(HOSTS))
    write_config("rpi5", tokens["rpi5"], password, {"token_t14": tokens["t14"]})
    for host in SSH_TARGETS:
        write_config_on(host, tokens[host], password)


def tokens_from_vps(hosts: list[str]) -> dict[str, str]:
    env = dict(os.environ, SSH_AUTH_SOCK="")
    run = subprocess.run(["ssh", "-o", "BatchMode=yes", VPS, "python3", "-", "create-tokens", "--hosts", *hosts], input=Path(__file__).read_bytes(), capture_output=True, env=env)
    if run.returncode != 0:
        raise ValueError(f"create-tokens on the VPS failed:\n{run.stderr.decode(errors='replace')[-1500:]}")
    out = run.stdout.decode()
    tokens = dict(line.split() for line in out.splitlines() if line.strip())
    missing = [h for h in hosts if h not in tokens]
    if missing:
        raise ValueError(f"tokens missing for {missing}; output was:\n{out}")
    return tokens


def write_config_on(host: str, token: str, password: str) -> None:
    env = dict(os.environ, SSH_AUTH_SOCK="")
    cmd = ["ssh", "-o", "BatchMode=yes", *SSH_TARGETS[host], "python3", "-", "write-config", "--host", host, "--token", token, "--password", password]
    subprocess.run(cmd, input=Path(__file__).read_bytes(), env=env, check=True)
    print(f"{host}: config zapsán")


def create_tokens(hosts: tuple[str, ...] | list[str]) -> dict[str, str]:
    """On the VPS: a token per host; a stale token of the same name is deleted first (its value cannot be read back)."""
    claims = json.loads(Path(CLAIMS_FILE).read_text())
    admin = next(t for t, v in claims.items() if "ADMIN" in v.get("claims", []))
    existing = set(call("GET", "/auth/", token=admin).keys())
    tokens = {}
    for host in hosts:
        name = f"voynich-{host}"
        if name in existing:
            call("DELETE", "/auth/", {"name": name}, token=admin)
            print(f"{name}: starý token smazán (hodnota se zpětně zjistit nedá), zakládám nový", file=sys.stderr)
        answer = call("POST", "/auth/", {"name": name, "claims": ["QS_ALL", "KV_ALL"], "description": "runner lamače voynich"}, token=admin)
        tokens[host] = answer if isinstance(answer, str) else answer["token"]
    return tokens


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
    o.add_argument("--host", required=True, choices=list(SSH_TARGETS))
    o.add_argument("--password", required=True)
    w = sub.add_parser("write-config")
    w.add_argument("--host", required=True)
    w.add_argument("--token", required=True)
    w.add_argument("--password", required=True)
    w.add_argument("--extra", nargs="*", default=[], help="key=value lines added to the file")
    a = sub.add_parser("all")
    a.add_argument("--password", required=True)
    args = p.parse_args()
    if args.command is None:
        p.error("command needed: all, create-tokens, write-config")
    return args


if __name__ == "__main__":
    main()
