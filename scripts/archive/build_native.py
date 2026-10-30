"""
Build the native annealer (lamac_native.c) for aarch64 and x86_64 on the Pi and write lamac_native_lib.py, the
module that carries both shared objects (base64, sha256) and the sha256 of the source they come from; then check
the x86_64 build against the Python oracle under glibc 2.28 (the oldest machine of the pool, CentOS 8).

build       gcc 12 of a pinned debian:bookworm-slim, one container per architecture (x86_64 through qemu
            binfmt), freestanding: no libc, no undefined symbols, so no GLIBC version to need; checked with nm
            and objdump in the same container. Same image, same flags, same bytes.
crosscheck  cases of the scorer and a chain (two readings of the glyphs and two languages, one chain with pages,
            one with a single key): the Python oracle's totals after key and turn changes, replayed natively here
            and in python:3.8-slim-buster amd64 (glibc 2.28); the totals within 1e-9 of the oracle, the chain the
            same bit for bit on both architectures.

Needs docker running and qemu binfmt for amd64 on the Pi:
    sudo systemctl start docker
    docker run --privileged --rm tonistiigi/binfmt:qemu-v9.2.2 --install amd64

Run from the repository root:
~/voynich_venv/bin/python scripts/build_native.py build && ~/voynich_venv/bin/python scripts/build_native.py crosscheck
"""

from __future__ import annotations

import os
import sys
import json
import base64
import random
import hashlib
import argparse
import tempfile
from pathlib import Path

import sh

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))
import lamac  # noqa: E402
import lamac_native  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
from language_model import Language  # noqa: E402

SOURCE = SCRIPTS / "lamac_native.c"
MODULE = SCRIPTS / "lamac_native_lib.py"
BUILD_IMAGE = "debian@sha256:7c7b2c966bc9ee8cedfeef67e0e279108992c77681fa595db4a9d65c06ccc587"
OLD_GLIBC_IMAGE = "python@sha256:8799b0564103a9f36cfb8a8e1c562e11a9a6f2e3bb214e2adc23982b36a04511"
PLATFORMS = {"aarch64": "linux/arm64", "x86_64": "linux/amd64"}
CFLAGS = ["-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", "-nostdlib", "-ffreestanding", "-fno-builtin",
          "-fno-tree-loop-distribute-patterns", "-fvisibility=hidden", "-ffp-contract=off", "-Wl,--build-id=none", "-s"]
CHAIN_MOVES = 20000

docker = sh.docker.bake(_tty_out=False)


def main() -> None:
    args = parse_args()
    if args.command == "build":
        build()
    else:
        crosscheck()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("build", "crosscheck"))
    return p.parse_args()


def build() -> None:
    libraries = {}
    for arch, platform in PLATFORMS.items():
        image = builder_image(arch, platform)
        with tempfile.TemporaryDirectory() as out:
            script = (f"gcc {' '.join(CFLAGS)} -o /out/lamac_native.so /src/lamac_native.c"
                      " && nm -D --undefined-only /out/lamac_native.so > /out/undefined"
                      " && objdump -T /out/lamac_native.so > /out/dynamic")
            docker.run("--rm", "--platform", platform, "-v", f"{SCRIPTS}:/src:ro", "-v", f"{out}:/out", image, "sh", "-c", script)
            undefined = Path(out, "undefined").read_text().strip()
            if undefined:
                raise ValueError(f"{arch}: undefined symbols in the build:\n{undefined}")
            if "GLIBC" in Path(out, "dynamic").read_text():
                raise ValueError(f"{arch}: the build needs a GLIBC version")
            blob = Path(out, "lamac_native.so").read_bytes()
        libraries[arch] = {"sha256": hashlib.sha256(blob).hexdigest(), "data": base64.b64encode(blob).decode()}
        print(f"{arch}: {len(blob)} bytes, sha256 {libraries[arch]['sha256']}, no undefined symbols, no GLIBC version")
    write_module(libraries)


def builder_image(arch: str, platform: str) -> str:
    """The pinned Debian with gcc, built once per architecture and kept as a local image."""
    tag = f"voynich-native-gcc:{arch}"
    if docker.images("-q", tag).strip():
        return tag

    dockerfile = f"FROM {BUILD_IMAGE}\nRUN apt-get update && apt-get install -y --no-install-recommends gcc binutils && rm -rf /var/lib/apt/lists/*\n"
    docker.build("--platform", platform, "-t", tag, "-", _in=dockerfile)
    return tag


def write_module(libraries: dict) -> None:
    source_sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    lines = [
        '"""',
        "The native annealer built by build_native.py from lamac_native.c (sha256 below): one shared object per",
        "architecture, base64, with its sha256. Generated, do not edit; rebuild with build_native.py build.",
        '"""',
        "",
        f'SOURCE_SHA256 = "{source_sha}"',
        "LIBRARIES = {",
    ]
    for arch, entry in libraries.items():
        lines.append(f'    "{arch}": {{')
        lines.append(f'        "sha256": "{entry["sha256"]}",')
        lines.append('        "data": (')
        data = entry["data"]
        lines.extend(f'            "{data[i:i + 100]}"' for i in range(0, len(data), 100))
        lines.append("        ),")
        lines.append("    },")
    lines.append("}")
    MODULE.write_text("\n".join(lines) + "\n")
    print(f"written {MODULE.name}, source sha256 {source_sha}")


def crosscheck() -> None:
    os.chdir(SCRIPTS.parent / "data")
    cases = [make_case(variant) for variant in VARIANTS]
    with tempfile.TemporaryDirectory(dir=SCRIPTS.parent / "data") as work:
        for k, case in enumerate(cases):
            Path(work, f"case{k}.json").write_text(json.dumps(case))
        name = Path(work).name
        for k, case in enumerate(cases):
            here = json.loads(str(sh.Command(sys.executable)("-I", str(SCRIPTS / "lamac_native.py"), "replay", str(Path(work, f"case{k}.json")), _cwd=str(SCRIPTS))))
            there = json.loads(str(docker.run("--rm", "--platform", "linux/amd64", "-v", f"{SCRIPTS}:/scripts:ro", "-v", f"{work}:/work:ro", "-w", "/scripts",
                                              OLD_GLIBC_IMAGE, "python", "-I", "/scripts/lamac_native.py", "replay", f"/work/case{k}.json")))
            for label, got in (("here", here), ("x86_64 glibc 2.28", there)):
                worst = max(abs(a - b) for a, b in zip(got["totals"], case["oracle"]))
                if len(got["totals"]) != len(case["oracle"]) or worst > 1e-9:
                    raise ValueError(f"{case['label']}, {label}: native totals part from the Python oracle by {worst:.3g}")
            if here["chain"] != there["chain"]:
                raise ValueError(f"{case['label']}: the chain differs between {here['backend']} and {there['backend']}")
            print(f"{case['label']}: {len(case['ops'])} changes within 1e-9 of Python on {here['backend']} and {there['backend']}; "
                  f"chain of {case['moves']} moves the same on both ({here['chain']['total_bits'] / case['spec']['n']:.4f} bits per sign)")
        print(f"crosscheck passed ({name})")


VARIANTS = [
    {"label": "ofr, glyphs as read, states64", "lang": "ofr", "decompose": False, "states": "states64"},
    {"label": "latin, ch/cXh as e-strings, pages", "lang": "latin", "decompose": True, "states": "pageline"},
    {"label": "ofr, one key without the wheel", "lang": "ofr", "decompose": False, "states": "single"},
]


def make_case(variant: dict) -> dict:
    """
    A case for lamac_native.replay: the native spec of a scorer over manuscript lines, a random sequence of key
    (and turn) changes, and the totals the Python scorer gives for it (the oracle).
    """
    rng = random.Random(7)
    lang = Language(variant["lang"], "medieval")
    pages = None
    if variant["states"] == "pageline":
        tagged = lamac.page_lines("23", 3, rng)
        lines = [[decomposed(w) if variant["decompose"] else w for w in words[1:]] for words in tagged]
        items, n_states, classes = kolo.prepare_by_line(lines, "line", "23")
        pages = kolo.page_groups([words[0][1:] for words in tagged])
    else:
        lines = [[decomposed(w) if variant["decompose"] else w for w in words] for words in lamac.lines_of("23")[:12]]
        items, n_states = lamac.prepare(lines, "states64", "sign")
        classes = kolo.class_of_states(lines)
    seeds = [rng.getrandbits(64) for _ in range(4)]
    if variant["states"] == "single":
        single = [[(0, xs) for _, xs in row] for row in items]
        sc = lamac.Scorer(single, lang, 4.0, 0.0, 0.5)
        signs = sorted(set(sc.signs))
        key = lamac.starting_key(signs, sc.letters, rng)
        big = {x for x in signs if lamac.is_big(x)}
        sc.set_keys([key])
        spec = lamac_native.single_spec(sc, key, big, 2, seeds)
        ops, oracle = single_ops(sc, key, big, rng)
    else:
        wheel = kolo.Wheel(kolo.load_rings(), "shift")
        sc = kolo.WheelScorer(items, lang, 4.0, wheel, classes)
        turns = [rng.randrange(kolo.TURNS) for _ in range(n_states)]
        sc.set_turns(turns, 0)
        key = {z: rng.choice(["", *sc.letters[:5]]) for z in sorted(set(wheel.signs) | set(sc.signs))}
        sc.set_key(key)
        big = {z for z in key if lamac.is_big(z)}
        spec = lamac_native.wheel_spec(sc, wheel, classes, turns, key, 0, pages, kolo.line_turn, 2, big, seeds)
        ops, oracle = wheel_ops(sc, wheel, classes, key, turns, rng)
    return {"label": variant["label"], "spec": spec, "ops": ops, "oracle": oracle, "moves": CHAIN_MOVES, "chunk": 3000}


def decomposed(word: str) -> str:
    """The reading where a bench is two e and a bench with a gallows is e, the gallows, e (the canon)."""
    for bench, gallows in (("ckh", "k"), ("cth", "t"), ("cph", "p"), ("cfh", "f")):
        word = word.replace(bench, f"e{gallows}e")
    return word.replace("ch", "ee")


def wheel_ops(sc, wheel, classes: dict[int, int], key: dict, turns: list[int], rng: random.Random) -> tuple[list, list[float]]:
    """Random key and turn changes on a WheelScorer, half kept; the oracle totals: start, then (trial, total) each."""
    ops, oracle = [], [sc.total_bits]
    for step in range(120):
        accept = step % 2 == 0
        if step % 5 == 4 and len(turns) > 1:
            s = rng.randrange(len(turns))
            positions = sc.by_state[s]
            if not positions:
                continue
            turn = rng.randrange(kolo.TURNS)
            outs = [wheel.map(sc.signs[i], classes.get(s, 0), turn, sc.k[i], 0)[0] for i in positions]
            _, undo, bits = sc.try_positions(positions, ["".join(key.get(z, "") for z in out) for out in outs], 0.0)
            if accept:
                sc.total_bits = bits
                turns[s] = turn
                for i, out in zip(positions, outs):
                    sc.wheel_out[i] = out
            else:
                sc.undo_positions(undo)
            ops.append(["turn", s, turn, accept])
        else:
            occurring = sorted({z for out in sc.wheel_out for z in out})
            z = rng.choice(occurring)
            changes = {z: rng.choice(strings(sc.letters, lamac.is_big(z)))}
            if rng.random() < 0.3:
                other = rng.choice(occurring)
                if other != z:
                    changes[other] = key[z]
            old = {y: key[y] for y in changes}
            positions = [i for i, out in enumerate(sc.wheel_out) if out and out[0] in changes]
            key.update(changes)
            cell_delta = sum(sc.cell_cost(v) - sc.cell_cost(old[y]) for y, v in changes.items())
            _, undo, bits = sc.try_positions(positions, [sc.render(key, i) for i in positions], cell_delta)
            if accept:
                sc.total_bits = bits
            else:
                key.update(old)
                sc.undo_positions(undo)
            ops.append(["key", list(changes.items()), accept])
        oracle.extend([bits, sc.total_bits])
    return ops, oracle


def single_ops(sc, key: dict, big: set, rng: random.Random) -> tuple[list, list[float]]:
    """Random key changes on a one-state lamac.Scorer, half kept; the oracle totals as wheel_ops."""
    ops, oracle = [], [sc.total_bits]
    signs = sorted(key)
    for step in range(120):
        accept = step % 2 == 0
        x = rng.choice(signs)
        changes = {x: rng.choice(strings(sc.letters, x in big))}
        if rng.random() < 0.3:
            other = rng.choice(signs)
            if other != x:
                changes[other] = key[x]
        _, undo, bits = sc.try_changes([(y, sc.where[(0, y)], key[y], new) for y, new in changes.items()])
        if accept:
            sc.total_bits = bits
            key.update(changes)
        else:
            sc.undo_all(undo)
        ops.append(["key", list(changes.items()), accept])
        oracle.extend([bits, sc.total_bits])
    return ops, oracle


def strings(letters: list[str], big: bool) -> list[str]:
    """Key strings to try: empty, a letter, and for a big sign two and three letters."""
    common = letters[:5]
    return ["", *common, *([common[0] + common[1], common[2] + common[0] + common[3]] if big else [])]


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
