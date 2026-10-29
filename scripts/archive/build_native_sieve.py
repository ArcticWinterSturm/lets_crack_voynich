"""
Build the sieve's native code (native_sieve.c) for x86_64 and aarch64 and write native_sieve_lib.py, the module
that carries both shared objects (base64, sha256) and the sha256 of the source they come from; it deploys with
the scripts like lamac_native_lib.py.

The flags are those of build_native.py (freestanding: no libc, no undefined symbols, so no GLIBC version to need;
-ffp-contract=off: no fused multiply-add, the same floating point on both architectures). Unlike build_native.py
no docker: the host gcc for x86_64 and the cross gcc aarch64-linux-gnu-gcc (package gcc-aarch64-linux-gnu), each
checked with its own nm and objdump. The aarch64 build cannot be run here: its identity with Python is checked on
a Pi by `native_sieve.py selfcheck` (module docstring).

Run from the repository root:
~/voynich_venv/bin/python3 scripts/build_native_sieve.py
"""

from __future__ import annotations

import base64
import hashlib
import subprocess
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
SOURCE = SCRIPTS / "native_sieve.c"
MODULE = SCRIPTS / "native_sieve_lib.py"
CFLAGS = ["-std=c11", "-O2", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", "-nostdlib", "-ffreestanding", "-fno-builtin",
          "-fno-tree-loop-distribute-patterns", "-fvisibility=hidden", "-ffp-contract=off", "-Wl,--build-id=none", "-s"]
TOOLCHAINS = {"x86_64": "", "aarch64": "aarch64-linux-gnu-"}
EXTRA = {"x86_64": [], "aarch64": ["-mno-outline-atomics"]}


def main() -> None:
    libraries = {}
    for arch, prefix in TOOLCHAINS.items():
        with tempfile.TemporaryDirectory() as out:
            so = Path(out, "native_sieve.so")
            subprocess.run([f"{prefix}gcc", *CFLAGS, *EXTRA[arch], "-o", str(so), str(SOURCE)], check=True)
            undefined = subprocess.run([f"{prefix}nm", "-D", "--undefined-only", str(so)], check=True, capture_output=True, text=True).stdout.strip()
            if undefined:
                raise ValueError(f"{arch}: undefined symbols in the build:\n{undefined}")
            dynamic = subprocess.run([f"{prefix}objdump", "-T", str(so)], check=True, capture_output=True, text=True).stdout
            if "GLIBC" in dynamic:
                raise ValueError(f"{arch}: the build needs a GLIBC version")
            header = subprocess.run([f"{prefix}objdump", "-f", str(so)], check=True, capture_output=True, text=True).stdout
            want = {"x86_64": "x86-64", "aarch64": "aarch64"}[arch]
            if want not in header:
                raise ValueError(f"{arch}: the build is not {want}:\n{header}")
            blob = so.read_bytes()
        libraries[arch] = {"sha256": hashlib.sha256(blob).hexdigest(), "data": base64.b64encode(blob).decode()}
        print(f"{arch}: {len(blob)} bytes, sha256 {libraries[arch]['sha256']}, no undefined symbols, no GLIBC version")
    write_module(libraries)


def write_module(libraries: dict) -> None:
    source_sha = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    lines = [
        '"""',
        "The sieve's native code built by build_native_sieve.py from native_sieve.c (sha256 below): one shared object",
        "per architecture, base64, with its sha256. Generated, do not edit; rebuild with build_native_sieve.py.",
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


if __name__ == "__main__":
    main()
