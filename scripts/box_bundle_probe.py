"""
Does the deployed code bundle carry scripts/box/, and can a job on this machine read its data through box.sources?

A check of the deploy, not a measurement: no null, no control, nothing merges. Each step calls the box.sources
door the way a pool job will and prints one line, `ok` with what it read and from where, or `FAILED` with the
error; the exit code is 1 when any step failed. Expected on a pool machine (no remotefox/ folder there): the
manuscript in his reading comes from the bundled page_readings.json; the f66r paper reading and any table the
data bundle predates fail, which says what the data bundle has to carry.

Run as a try (the progress goes to the dashboard under the try's name):
python scripts/lamac_api.py try --timeout 600 scripts/box_bundle_probe.py
Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/box_bundle_probe.py
"""

from __future__ import annotations

import sys
import time
import lamac
from pathlib import Path
from collections.abc import Callable

STATUS_DIR = Path("lamac_status")
NAME = Path(__file__).stem
STARTED = time.time()


def main() -> None:
    try:
        from box import sources
        from box.sources import paths
        import box.wheel
        import box.control
    except ImportError as error:
        put_progress(1, 1, "import failed", force=True)
        print(f"import box: FAILED {type(error).__name__}: {error} (the bundle on this machine has no scripts/box/?)")
        sys.exit(1)

    print(f"box from {Path(box.wheel.__file__).parent.parent}, tree root {paths.ROOT}")
    checks: list[tuple[str, Callable[[], str]]] = [
        ("manuscript", lambda: describe_text(sources)),
        ("wheel rings", lambda: f"{sum(len(items) for items in sources.wheel.rings().values())} items, rings {sorted(sources.wheel.rings())}"),
        ("glyph angles", lambda: f"{sum(len(items) for items in sources.wheel.glyph_rings().values())} items with angles"),
        ("f66r blocks", lambda: f"{len(sources.f66r.blocks())} blocks by the paper reading"),
        ("period corpora", lambda: f"{len(sources.corpora.languages())} languages: {', '.join(sources.corpora.languages())}"),
        ("box.control", lambda: f"loaded from {Path(box.control.__file__).parent.name}/"),
    ]

    failed = 0
    for step, (what, check) in enumerate(checks, 1):
        put_progress(step - 1, len(checks), what)
        try:
            print(f"{what}: ok, {check()}", flush=True)
        except Exception as error:  # noqa: BLE001 (every step reports, the probe goes on)
            failed += 1
            print(f"{what}: FAILED {type(error).__name__}: {str(error)[:300]}", flush=True)
    put_progress(len(checks), len(checks), "done", force=True)

    print(f"{len(checks) - failed} of {len(checks)} steps ok")
    if failed:
        sys.exit(1)


def describe_text(sources) -> str:
    text = sources.pages()
    words = text.words()
    return f"{len(words)} words, read by him: {', '.join(sources.read_pages())}; {sources.banner(text)}"


def put_progress(step: int, steps: int, what: str, force: bool = False) -> None:
    elapsed = time.time() - STARTED
    head = f"{NAME} @{lamac.machine_name()}  probe {step}/{steps} {what}  {100 * step // steps}%  {step / max(elapsed, 1e-9):,.2f} conf/s  left ?  running {elapsed / 60:.0f} min  {time.strftime('%H:%M:%S')}"
    lamac.put_status(NAME, head + "\n", STATUS_DIR, force=force)


if __name__ == "__main__":
    main()
