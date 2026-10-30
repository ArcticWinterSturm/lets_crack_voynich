"""
Does the deployed code bundle carry scripts/box/, and can a job on this machine read its data through box.sources?

A check of the deploy, not a measurement: no null, no control, nothing merges. Each step calls the box.sources
door the way a pool job will and prints one line, `ok` with what it read and from where, or `FAILED` with the
error; the exit code is 1 when any step failed. Expected on a pool machine (no remotefox/ folder and no root
files there): the manuscript in his reading comes from the bundled page_readings.json, the glyph angles and the
f66r paper reading from the small data the code bundle carries for box.sources (paths.BUNDLED; the paper reading
as an exact copy of his file in the root of the repo), the rest from the data bundle. A step that fails names a
file neither bundle carries.

Run as a try (the progress goes to the dashboard under the try's name):
python scripts/lamac_api.py try --timeout 600 scripts/pool/box_bundle_probe.py
Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/pool/box_bundle_probe.py
"""

from __future__ import annotations

import sys
from pathlib import Path
from collections.abc import Callable

RULER_AT = 202.3


def main() -> None:
    try:
        from box import report
        from box import sources
        from box.sources import paths
        import box.wheel
        import box.control
    except ImportError as error:
        print(f"import box: FAILED {type(error).__name__}: {error} (the bundle on this machine has no scripts/box/?)")
        sys.exit(1)

    print(f"box from {Path(box.wheel.__file__).parent.parent}, tree root {paths.ROOT}")
    checks: list[tuple[str, Callable[[], str]]] = [
        ("manuscript", lambda: describe_text(sources)),
        ("wheel rings", lambda: f"{sum(len(items) for items in sources.wheel.rings().values())} items, rings {sorted(sources.wheel.rings())}"),
        ("wheel geometry", lambda: describe_geometry(sources)),
        ("glyph angles", lambda: describe_glyphs(sources)),
        ("box.wheel ruler", lambda: f"{len(box.wheel.Wheel().ruler(RULER_AT).cuts())} cuts at {RULER_AT:.1f} and {(RULER_AT + 180) % 360:.1f}"),
        ("f66r paper lines", lambda: f"{len(sources.f66r.lines('paper'))} lines of text from {sources.f66r.paper_text()[1].describe()}"),
        ("f66r blocks", lambda: f"{len(sources.f66r.blocks())} blocks by the paper reading, from {sources.f66r.paper_text()[1].describe()}"),
        ("period corpora", lambda: f"{len(sources.corpora.languages())} languages: {', '.join(sources.corpora.languages())}"),
        ("box.control", lambda: f"loaded from {Path(box.control.__file__).parent.name}/"),
    ]

    progress = report.Progress(report.job_name(), total=len(checks), part="probe")
    failed = 0
    for step, (what, check) in enumerate(checks, 1):
        progress.put(what, done=step - 1)
        try:
            print(f"{what}: ok, {check()}", flush=True)
        except Exception as error:  # noqa: BLE001 (every step reports, the probe goes on)
            failed += 1
            print(f"{what}: FAILED {type(error).__name__}: {str(error)[:300]}", flush=True)
    progress.finish()

    print(f"{len(checks) - failed} of {len(checks)} steps ok")
    if failed:
        sys.exit(1)


def describe_text(sources) -> str:
    text = sources.pages()
    words = text.words()
    return f"{len(words)} words, read by him: {', '.join(sources.read_pages())}; {sources.banner(text)}"


def describe_geometry(sources) -> str:
    geometry, centre, device = sources.wheel.geometry(), sources.wheel.centre(), sources.wheel.device()
    return f"{type(geometry).__name__}, {len(centre)} words of the centre, device {type(device).__name__}"


def describe_glyphs(sources) -> str:
    found = sources.wheel.glyph_rings()
    items = [item for ring in found.values() for item in ring]
    return f"{len(items)} items with angles from {items[0].source.describe()}"


if __name__ == "__main__":
    main()
