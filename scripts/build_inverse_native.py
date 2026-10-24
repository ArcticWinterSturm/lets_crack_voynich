"""
Build the inverse sieve's native core (inverse_native.c) for x86_64 and aarch64 and write inverse_native_lib.py, the
module that carries both shared objects (base64, sha256) and the sha256 of the source they come from (the scheme of
build_native.py and lamac_native_lib.py, so the objects deploy with the scripts to every machine of the pool).

build       the host's gcc for x86_64 and the cross gcc (gcc-aarch64-linux-gnu) for aarch64, freestanding with the
            flags of build_native.py: no libc, no undefined symbols, so no GLIBC version to need; checked with nm.
            The same toolchains and flags as build_native_sieve.py (with -mno-outline-atomics on aarch64);
            build_native.py builds in a pinned container instead (same bytes on every builder); this one builds
            with the local toolchains (no docker on the staging machine), so the bytes depend on the gcc version,
            never the numbers (-ffp-contract=off, no libm: every logarithm comes from Python).
check       the native reading and link against the Python oracle (inverse_sieve.measure with native=False) on a
            short text for a set of machines over every driver, cell rule, automaton and marker; the same numbers
            bit for bit. Runs on the architecture it is started on (on a Pi through lamac_api.py try).

Run from the repository root:
~/voynich_venv/bin/python3 scripts/build_inverse_native.py build
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/build_inverse_native.py check
"""

from __future__ import annotations

import sys
import base64
import hashlib
import argparse
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
SOURCE = SCRIPTS / "inverse_native.c"
MODULE = SCRIPTS / "inverse_native_lib.py"
COMPILERS = {"x86_64": ("gcc", "nm"), "aarch64": ("aarch64-linux-gnu-gcc", "aarch64-linux-gnu-nm")}
CFLAGS = ["-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", "-nostdlib", "-ffreestanding", "-fno-builtin",
          "-fno-tree-loop-distribute-patterns", "-fvisibility=hidden", "-ffp-contract=off", "-Wl,--build-id=none", "-s"]
EXTRA = {"x86_64": [], "aarch64": ["-mno-outline-atomics"]}
EXPORTS = {"in_abi", "in_ctx_size", "in_read", "in_tokens", "in_link"}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("build", "check"))
    args = p.parse_args()
    if args.command == "build":
        build()
    else:
        check()


def build() -> None:
    import sh

    libraries = {}
    with tempfile.TemporaryDirectory() as tmp:
        for arch, (cc, nm) in COMPILERS.items():
            out = Path(tmp) / f"inverse_native_{arch}.so"
            getattr(sh, cc)(*CFLAGS, *EXTRA[arch], "-o", str(out), str(SOURCE), _tty_out=False)
            undefined = str(getattr(sh, nm)("-D", "--undefined-only", str(out), _tty_out=False)).strip()
            if undefined:
                raise ValueError(f"{arch}: undefined symbols {undefined}")
            exported = {line.split()[-1] for line in str(getattr(sh, nm)("-D", "--defined-only", str(out), _tty_out=False)).splitlines() if line.strip()}
            if exported != EXPORTS:
                raise ValueError(f"{arch}: exports {sorted(exported)}, expected {sorted(EXPORTS)}")
            blob = out.read_bytes()
            libraries[arch] = {"sha256": hashlib.sha256(blob).hexdigest(), "data": base64.b64encode(blob).decode()}
            print(f"{arch}: {len(blob)} bytes, sha256 {libraries[arch]['sha256'][:12]} ({cc})")
    MODULE.write_text(render(hashlib.sha256(SOURCE.read_bytes()).hexdigest(), libraries))
    print(f"wrote {MODULE.name}")


def render(source_sha: str, libraries: dict) -> str:
    lines = [
        '"""',
        "The inverse sieve's native core built by build_inverse_native.py from inverse_native.c (sha256 below): one shared",
        "object per architecture, base64, with its sha256. Generated, do not edit; rebuild with build_inverse_native.py build.",
        '"""',
        "",
        f'SOURCE_SHA256 = "{source_sha}"',
        "LIBRARIES = {",
    ]
    for arch, entry in libraries.items():
        lines += [f'    "{arch}": {{', f'        "sha256": "{entry["sha256"]}",', '        "data": (']
        data = entry["data"]
        lines += [f'            "{data[i:i + 100]}"' for i in range(0, len(data), 100)]
        lines += ["        ),", "    },"]
    lines += ["}", ""]
    return "\n".join(lines)


def check() -> None:
    sys.path.insert(0, str(SCRIPTS))
    import inverse_sieve as inv
    import inverse_native

    print(f"backend: {inverse_native.BACKEND}")
    if inverse_native.LIB is None:
        raise ValueError("the native library did not load: nothing to check")
    bad = 0
    cases = inv.parity_cases()
    for core, marker, text in cases:
        reader = inv.Reader(core, marker)
        a = inv.measure(reader, text, seed=5, native=True)
        b = inv.measure(reader, text, seed=5, native=False)
        same = a == b
        bad += not same
        print(f"  {'same' if same else 'DIFFERENT'}  {core} | marker {marker[0]} {marker[1]}: native {a} python {b}" if not same else f"  same  {core} | marker {' '.join(marker)}: word {a['word']} inner {a['inner']} cover {a['cover']:.4f}")
    print(f"{len(cases) - bad} of {len(cases)} machines give the same numbers natively and in Python")
    if bad:
        raise ValueError(f"{bad} machines differ")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
