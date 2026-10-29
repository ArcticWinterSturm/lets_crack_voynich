"""
Build the wheel machine's interpreter (wheel_vm.c) and write wheel_vm_lib.py, the module that carries the shared
objects (base64, sha256) and the sha256 of the source (the scheme of build_inverse_native.py, so they deploy with
the scripts); then check it against geo_readback (wave 1) bit for bit.

build   the host's gcc for x86_64 twice (x86_64_fma with -mfma for CPUs with FMA, x86_64 with the fused
        multiply-add in software, for those without) and the cross gcc for aarch64, freestanding (no libc, no
        libm, no undefined symbols), -ffp-contract=off. Every product of the bigram is one fused multiply-add per
        class in order, as OpenBLAS's sgemm does it, so the numbers do not depend on the build.
check   on f66r: every one of geo_readback's 10368 machines (216 batches x 48) through Reader.run_batch and through
        wheel_vm.Reader.run_batch: the log2 score and the words explained the same bit for bit; decode (the reading
        back) on one machine of every batch; forward (Latin -> cipher, the plants' way, without the scribe) on the
        same machines. Runs on x86_64 with numpy's OpenBLAS (geo_readback's own numbers come from it).

Run from the repository root / from data/:
~/voynich_venv/bin/python3 scripts/build_wheel_vm.py build
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/build_wheel_vm.py check [--batches N] > wheel_vm_check_run.txt
"""

from __future__ import annotations

import sys
import time
import base64
import random
import hashlib
import argparse
import tempfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
SOURCE = SCRIPTS / "wheel_vm.c"
MODULE = SCRIPTS / "wheel_vm_lib.py"
CFLAGS = ["-std=c11", "-O3", "-Wall", "-Wextra", "-Werror", "-fPIC", "-shared", "-nostdlib", "-ffreestanding", "-fno-builtin",
          "-fno-tree-loop-distribute-patterns", "-fvisibility=hidden", "-ffp-contract=off", "-Wl,--build-id=none", "-s"]
VARIANTS = {
    "x86_64_fma": ("gcc", "nm", ["-mfma", "-mavx2"]),
    "x86_64": ("gcc", "nm", []),
    "aarch64": ("aarch64-linux-gnu-gcc", "aarch64-linux-gnu-nm", ["-mno-outline-atomics"]),
}
EXPORTS = {"vm_abi", "vm_sizes", "vm_score", "vm_decode", "vm_forward"}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("command", choices=("build", "check"))
    p.add_argument("--batches", type=int, default=0, help="check: only the first N batches (0: all 216)")
    args = p.parse_args()
    if args.command == "build":
        build()
    else:
        check(args)


def build() -> None:
    import sh

    libraries = {}
    with tempfile.TemporaryDirectory() as tmp:
        for name, (cc, nm, extra) in VARIANTS.items():
            out = Path(tmp) / f"wheel_vm_{name}.so"
            getattr(sh, cc)(*CFLAGS, *extra, "-o", str(out), str(SOURCE), _tty_out=False)
            undefined = str(getattr(sh, nm)("-D", "--undefined-only", str(out), _tty_out=False)).strip()
            if undefined:
                raise ValueError(f"{name}: undefined symbols {undefined}")
            exported = {line.split()[-1] for line in str(getattr(sh, nm)("-D", "--defined-only", str(out), _tty_out=False)).splitlines() if line.strip()}
            if exported != EXPORTS:
                raise ValueError(f"{name}: exports {sorted(exported)}, expected {sorted(EXPORTS)}")
            blob = out.read_bytes()
            libraries[name] = {"sha256": hashlib.sha256(blob).hexdigest(), "data": base64.b64encode(blob).decode()}
            print(f"{name}: {len(blob)} bytes, sha256 {libraries[name]['sha256'][:12]} ({cc} {' '.join(extra)})")
    MODULE.write_text(render(hashlib.sha256(SOURCE.read_bytes()).hexdigest(), libraries))
    print(f"wrote {MODULE.name}")


def render(source_sha: str, libraries: dict) -> str:
    lines = [
        '"""',
        "The wheel machine's interpreter built by build_wheel_vm.py from wheel_vm.c (sha256 below): one shared object",
        "per variant, base64, with its sha256. Generated, do not edit; rebuild with build_wheel_vm.py build.",
        '"""',
        "",
        f'SOURCE_SHA256 = "{source_sha}"',
        "LIBRARIES = {",
    ]
    for name, entry in libraries.items():
        lines += [f'    "{name}": {{', f'        "sha256": "{entry["sha256"]}",', '        "data": (']
        data = entry["data"]
        lines += [f'            "{data[i:i + 100]}"' for i in range(0, len(data), 100)]
        lines += ["        ),", "    },"]
    lines += ["}", ""]
    return "\n".join(lines)


def check(args: argparse.Namespace) -> None:
    sys.path.insert(0, str(SCRIPTS))
    import numpy as np

    import wheel_vm as vm
    from box.plaintext import latin17
    from box.report import legacy
    from box.score import search_result
    from box.wheel import readback
    from box import report
    from box import sources

    page = readback.Page.of_f66r()
    print(sources.banner(*page.provenance))
    world = readback.World.build()
    table = world.real
    ref = readback.Reader(world, search_result.TOL, legacy.Progress(None, 0))
    mine = vm.Reader(world)
    print(f"native build: {vm.lib().name}; f66r {page.size} words, {len(page.types)} types; {len(readback.MACHINES)} machines in {len(readback.BATCHES)} batches")
    batches = readback.BATCHES[: args.batches] if args.batches else readback.BATCHES
    plain = [(letter,) for letter in world.lm.letters_of(latin17.PLANT_TEXT, 8 * page.size)]
    lengths = [len(readback.Page.canonical(w)) for w in page.words]
    words = world.lm.words_of(latin17.PLANT_TEXT, 60)
    rng = random.Random(readback.SEED)
    progress = report.Progress(report.job_name(), total=len(batches), part="check")
    bad = {"score": 0, "explained": 0, "decode": 0, "forward": 0}
    machines = decoded = 0
    seconds = {"python": 0.0, "native": 0.0}
    for batch in batches:
        t0 = time.time()
        a, ea = ref.run_batch(page, table, batch)
        t1 = time.time()
        b, eb = mine.run_batch(page, table, batch)
        t2 = time.time()
        seconds["python"] += t1 - t0
        seconds["native"] += t2 - t1
        machines += len(a)
        bad["score"] += int((a != b).sum())
        bad["explained"] += int((ea != eb).any(1).sum())
        for member in rng.sample(readback.MEMBERS, 2):
            m = readback.Machine(batch, member)
            decoded += 1
            bad["decode"] += readback.decode(page, ref, m) != mine.decode(page, table, m)
            if batch.unit == "letter":
                same = readback.forward(page, table, m, plain, lengths=lengths) == mine.forward(page, table, m, plain, lengths=lengths)
                same &= readback.forward(page, table, m, words) == mine.forward(page, table, m, words)
            else:
                single = plain[: page.size]
                same = readback.forward(page, table, m, single) == mine.forward(page, table, m, single)
            bad["forward"] += not same
        if (a != b).any():
            print(f"  DIFFERENT {batch}: {int((a != b).sum())} machines, largest {float(np.abs(a - b).max()):.3g} bits")
        progress.advance(1, f"{batch.unit} {batch.shape} {batch.piece} {batch.step}")
    progress.finish()
    print(f"score (log2 likelihood ratio): {machines - bad['score']} of {machines} machines the same bit for bit")
    print(f"words explained: {machines - bad['explained']} of {machines} machines the same")
    print(f"reading back (decode): {decoded - bad['decode']} of {decoded} machines the same word for word")
    print(f"forward (Latin -> cipher, the manuscript's shape and plain words): {decoded - bad['forward']} of {decoded} machines the same")
    print(f"time on this machine: python {seconds['python']:.0f} s, interpreter {seconds['native']:.0f} s (one core each, the interpreter one machine at a time)")
    if any(bad.values()):
        raise ValueError(f"differences: {bad}")


if __name__ == "__main__":
    try:
        main()
    except ValueError as e:
        print(f"ERROR: {e}")
        sys.exit(1)
