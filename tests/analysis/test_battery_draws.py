"""
Every draw of a battery analysis comes from box.control.streams (the one mechanism, 31 Oct 2026): a random.Random or
numpy generator is seeded from a stream, from another generator, or through streams.salted_seed, so that the salt of
a repeated control (box.result.borderline) reaches it. A seed written straight from SEED or a literal would draw the
same in every salt and the repeats would not be independent.
"""

import re
from pathlib import Path

ANALYSIS = Path(__file__).resolve().parents[2] / "scripts" / "analysis"
CALL = re.compile(r"(?:random\.Random|default_rng)\(([^\n]*)")
DERIVED = re.compile(r"rng\b|randrange|getrandbits|seed_of|salted_seed")
ALLOWED = {
    # 31 Oct 2026: WHEELS (200 shuffled wheels) and the ALIGNED cache are built at import, before any salt; heavy, so
    # never repeated by the battery. Moving them into the run is the work for when heavy analyses are repeated.
    ("neighbour_wheel_steps", "SEED * 1000 + k"),
}


def battery_files() -> list[Path]:
    return [path for path in sorted(ANALYSIS.glob("*/*.py")) if "\ndef run(" in path.read_text(encoding="utf-8")]


def test_no_battery_analysis_seeds_a_draw_past_the_streams():
    found = []
    for path in battery_files():
        for line in path.read_text(encoding="utf-8").splitlines():
            for argument in CALL.findall(line):
                if DERIVED.search(argument):
                    continue
                if not any(path.stem == stem and seed in argument for stem, seed in ALLOWED):
                    found.append(f"{path.relative_to(ANALYSIS)}: {line.strip()[:120]}")
    assert not found, "seeded past box.control.streams:\n" + "\n".join(found)


def test_the_old_draws_module_is_gone():
    assert not any("box.result.draws" in path.read_text(encoding="utf-8") for path in battery_files())
