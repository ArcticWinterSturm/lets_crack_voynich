"""
Native code of a lamač: one way to build a C source into shared objects that deploy with the scripts, and one way to
load them through ctypes (README.md beside this file). The scheme of build_wheel_vm.py and wheel_vm.load (and of the
archived lamac_native, native_sieve and inverse_native, which copied it), written once.

    build(library)   the C source compiled per variant (host gcc for x86_64 with and without FMA, the cross gcc for
                     aarch64), freestanding (no libc, no undefined symbols), the exports checked; the shared objects
                     go base64 with their sha256 and the source's sha256 into a generated module <name>_lib.py beside
                     the source, which deploys with the scripts (the .c does not: the bundle carries .py and .json)
    load(library)    the shared object for this machine (variant()) from that module through a memfd; a stale build
                     (the source changed since), a hash that does not match or a missing variant fail loud

The caller declares the functions (restype, argtypes) and checks its own ABI on the CDLL it gets back.
"""

from __future__ import annotations

import os
import base64
import ctypes
import hashlib
import platform
import tempfile
import importlib.util
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

CFLAGS = (
    "-std=c11", "-O3", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", "-nostdlib", "-ffreestanding", "-fno-builtin",
    "-fno-tree-loop-distribute-patterns", "-fvisibility=hidden", "-ffp-contract=off", "-Wl,--build-id=none", "-s",
)
VARIANTS = {
    "x86_64_fma": ("gcc", "nm", ("-mfma", "-mavx2")),
    "x86_64": ("gcc", "nm", ()),
    "aarch64": ("aarch64-linux-gnu-gcc", "aarch64-linux-gnu-nm", ("-mno-outline-atomics",)),
}


class NativeError(RuntimeError):
    """A native build that cannot be used on this machine: missing, stale, corrupt or of another variant."""


@dataclass(frozen=True)
class Library:
    """
    A C source and the module generated beside it (source wheel_vm.c -> module wheel_vm_lib.py): exports = the
    symbols the shared object must define, and nothing else; cflags and variants as build_wheel_vm.py's by default.
    """

    source: Path
    exports: frozenset[str]
    cflags: tuple[str, ...] = CFLAGS
    variants: dict[str, tuple[str, str, tuple[str, ...]]] = field(default_factory=lambda: dict(VARIANTS))

    @property
    def name(self) -> str:
        return self.source.stem

    @property
    def module(self) -> Path:
        return self.source.with_name(f"{self.name}_lib.py")


def build(library: Library) -> dict[str, str]:
    """
    Compile every variant, check that it has no undefined symbol and exports exactly library.exports, and write the
    module with the builds.

    Returns:
        {variant: sha256 of its shared object}.

    Raises:
        NativeError: A variant with undefined symbols or other exports than declared.
    """
    import sh

    built = {}
    with tempfile.TemporaryDirectory() as tmp:
        for name, (cc, nm, extra) in library.variants.items():
            out = Path(tmp) / f"{library.name}_{name}.so"
            getattr(sh, cc)(*library.cflags, *extra, "-o", str(out), str(library.source), _tty_out=False)
            undefined = str(getattr(sh, nm)("-D", "--undefined-only", str(out), _tty_out=False)).strip()
            if undefined:
                raise NativeError(f"{library.name} {name}: undefined symbols {undefined}")
            exported = {line.split()[-1] for line in str(getattr(sh, nm)("-D", "--defined-only", str(out), _tty_out=False)).splitlines() if line.strip()}
            if exported != set(library.exports):
                raise NativeError(f"{library.name} {name}: exports {sorted(exported)}, expected {sorted(library.exports)}")
            blob = out.read_bytes()
            built[name] = {"sha256": hashlib.sha256(blob).hexdigest(), "data": base64.b64encode(blob).decode()}
    library.module.write_text(render(library, hashlib.sha256(library.source.read_bytes()).hexdigest(), built))
    return {name: entry["sha256"] for name, entry in built.items()}


def render(library: Library, source_sha: str, built: dict) -> str:
    lines = [
        '"""',
        f"{library.source.name} built by box.native (sha256 of the source below): one shared object per variant, base64, with",
        "its sha256. Generated, do not edit; rebuild with box.native.build.",
        '"""',
        "",
        f'SOURCE_SHA256 = "{source_sha}"',
        "LIBRARIES = {",
    ]
    for name, entry in built.items():
        lines += [f'    "{name}": {{', f'        "sha256": "{entry["sha256"]}",', '        "data": (']
        data = entry["data"]
        lines += [f'            "{data[i:i + 100]}"' for i in range(0, len(data), 100)]
        lines += ["        ),", "    },"]
    lines += ["}", ""]
    return "\n".join(lines)


def variant() -> str:
    """The build this machine runs: aarch64, x86_64_fma (FMA in the CPU flags) or x86_64 (fused multiply-add in software)."""
    arch = {"arm64": "aarch64", "amd64": "x86_64"}.get(platform.machine().lower(), platform.machine().lower())
    if arch != "x86_64":
        return arch
    try:
        flags = next(line for line in Path("/proc/cpuinfo").read_text().splitlines() if line.startswith("flags"))
    except (OSError, StopIteration):
        return arch
    return "x86_64_fma" if " fma " in flags + " " else arch


def load(library: Library, name: str | None = None) -> ctypes.CDLL:
    """
    The shared object for this machine (or the variant `name`) from the library's generated module, through a memfd.

    Raises:
        NativeError: No build, a stale build of the source (where the source is here: the pool has the module only),
            a variant not built, or a hash that does not match.
    """
    if not library.module.exists():
        raise NativeError(f"{library.module.name} missing: build {library.source.name} with box.native.build")

    spec = importlib.util.spec_from_file_location(library.module.stem, library.module)
    built = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(built)
    if library.source.exists() and hashlib.sha256(library.source.read_bytes()).hexdigest() != built.SOURCE_SHA256:
        raise NativeError(f"{library.source.name} changed since the build: rebuild it with box.native.build")

    name = name or variant()
    entry = built.LIBRARIES.get(name)
    if entry is None:
        raise NativeError(f"{library.name}: no build for {name}")

    blob = base64.b64decode(entry["data"])
    if hashlib.sha256(blob).hexdigest() != entry["sha256"]:
        raise NativeError(f"{library.name}: sha256 of the {name} build does not match")

    fd = os.memfd_create(library.name)
    os.write(fd, blob)
    return ctypes.CDLL(f"/proc/self/fd/{fd}")
