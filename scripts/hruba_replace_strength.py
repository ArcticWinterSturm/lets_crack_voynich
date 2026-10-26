"""
Can the brute force over the wheel's programs (lamac_hruba, the s3c family shbench_open_s3c_cap1_ind_k2_rev_s18) find
a planted key when most of the text is foreign, as the manuscript is (I140: the best programs write 11 to 18 % of
its pieces)? The audit of 25 Oct 2026 (point 3): the controls so far put the foreign chunks in as nulls (insert)
drawn again until the program does not write them at the true turn, so they pass by construction.

Plant    the program the control uses today (k3 prev whole + next next proj_above, indicator, step 2, direction -1,
         18 pages of hands 2 and 3, the manuscript's shape), the plain text latin or oldczech, a share F of the
         letters' pieces replaced by manuscript chunks (--plant-foreign-mode replace) taken as they fall
         (--plant-foreign-draw any: no redraw away from the table), the scribe's errors 4 % of the words and
         local only (--plant-error-kind local: a wrong letter or a copying slip of one unit; nothing that
         moves the turn). F 0.5, 0.7, 0.85; at 0.85 latin also with the redraw (avoid) for comparison.
Measure  one shard (1 of 75) of the pool's family with the plant joined, s3c gain per written piece (mean over
         5 exact regroupings, gain_sd), its rank among the annealed programs by the gain alone (the pool ranks by
         it), its z against the shard (median / MAD), the planted key's letters given back.
Null     the same run's --null-text shuffled: every program also on the plant text with its words shuffled
         across the lines (gain_shuffled); the plant's gain there and the best of the shard there.
Filters  the pool's family runs with --min-cover 0.4; a program under it is never annealed. Each F runs twice:
         at the pool's 0.4 (does the pool's run anneal it at all?) and at 0.15 (can the score find it when it does?).
Merges   nothing beyond lamac_hruba's canon reading.

anatomy  (local, light): the plant built by lamac_hruba's own functions, per F: the cover the min-cover filter
         sees, the turn cover at the planted offset and at the best one, the written pieces s3c counts, and how
         many of the foreign chunks the program writes at their turn (0 by construction with the redraw).
summary  the try outputs (data/try/) into the table of the report.

Run from data/:
PYTHONPATH=../scripts python ../scripts/hruba_replace_strength.py anatomy
PYTHONPATH=../scripts python ../scripts/hruba_replace_strength.py summary try/try_<name>.txt ...
"""

from __future__ import annotations

import re
import sys
import random
import argparse
import statistics
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lamac  # noqa: E402
import lamac_hruba as hruba  # noqa: E402
import lamac_kolo as kolo  # noqa: E402
import lamac_sito as sito  # noqa: E402
import wheel_programs as wp  # noqa: E402
from language_model import Language  # noqa: E402

PLANT = "k3 prev whole + next next proj_above"
RULE = hruba.TurnRule("indicator", 2, -1)
SHARES = (0.0, 0.3, 0.4, 0.5, 0.7, 0.85)
ERRORS = 0.04
LINE = re.compile(r"^   (?P<program>k\d .+?)\s+cover (?P<cover>\d+)%.*?\| gain (?P<gain>[+-]\d\.\d+) sd (?P<sd>\d\.\d+).*?\| shuffled: written \d+, gain (?P<shuffled>[+-]\d\.\d+)")
VERDICT = re.compile(r"^PLANT .*")
HEADER = re.compile(r"^the language (?P<lang>\w+) enciphered by .*?(?P<share>\d+)% of the pieces foreign \((?P<mode>\w+): (?P<draw>[^)]*)\)")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("anatomy")
    s = sub.add_parser("summary")
    s.add_argument("outputs", nargs="+", type=Path)
    args = p.parse_args()
    if args.command == "anatomy":
        print_anatomy()
        return

    for path in args.outputs:
        print_summary(path)


def print_anatomy() -> None:
    wheel = wp.Wheel(kolo.load_rings())
    prog = sito.parse_program(PLANT)
    tagged = lamac.page_lines("23", 18, random.Random(11))
    pages = [words[0][1:] for words in tagged]
    manuscript = [words[1:] for words in tagged]
    device = hruba.ProgramDevice(wheel, prog, hruba.table_key(wheel, prog), hruba.Reading())
    print(f"plant {PLANT}, {describe(RULE)}, 18 pages of hands 2+3 (ZL through lamac.page_lines), {sum(map(len, manuscript))} words")
    print("the manuscript itself under the plant's program: " + measure(device, manuscript, pages))
    for lang_name in ("latin", "oldczech"):
        lang = Language(lang_name, "medieval")
        for share in SHARES:
            for avoid in (False, True) if share else (True,):
                nulls = CountingForeignPieces(wheel, prog, manuscript, share, "replace", avoid=avoid) if share else None
                lines, _, _ = hruba.planted_lines_manuscript(wheel, prog, pages, manuscript, lang, random.Random(1011), "sign", RULE, ERRORS, nulls, "local")
                draw = "" if not share else (" redraw" if avoid else " as it falls")
                foreign = "" if not nulls else f" | foreign chunks {nulls.chunks} of {nulls.pieces} letter pieces, written by the program at their turn {nulls.written_at_turn} ({nulls.written_at_turn / max(1, nulls.chunks):.0%})"
                print(f"{lang_name} F {share:.2f}{draw}: {measure(device, lines, pages)}{foreign}")


def describe(rule: hruba.TurnRule) -> str:
    return f"turns by the indicator, step {rule.step}, direction {rule.direction}"


def measure(device: hruba.ProgramDevice, lines: list[list[str]], pages: list[str]) -> str:
    """The numbers the shard's filters see: cover (--min-cover), turn cover at the best offset, written pieces (s3's few written)."""
    text = [[hruba.word_readings(w, device.reading) for w in words] for words in lines]
    text, indicators = hruba.split_indicators(text, RULE)
    rel = hruba.relative_turns(text, indicators, RULE, hruba.row_places(device.wheel.rings))
    cut = [[device.cut(w) for w in words] for words in text]
    pieces = [p for row in cut for ps in row for p in ps]
    cover = sum(p in device.item_of for p in pieces) / max(1, len(pieces))
    offset, turn_cover = hruba.best_offset(device, cut, rel)
    turns = hruba.fixed_word_turns(device, cut, pages, "pageline", rel)
    written = hruba.written_pieces(device, cut, turns)
    floor = max(hruba.S3_MIN_WRITTEN, round(hruba.S3_MIN_SHARE * sum(1 for row, ts in zip(cut, turns) for ps, t in zip(row, ts) if t is not None for _ in ps)))
    cover_word = "passes" if cover >= 0.4 else "SKIPPED"
    return f"pieces {len(pieces)}, cover {cover:.0%} (min-cover 0.4 {cover_word}), best offset {offset} turn cover {turn_cover:.0%}, written {written} (floor {floor})"


def print_summary(path: Path) -> None:
    """One try output: the header, the plant's line and verdict, the shard's gains, the null of the shuffled text."""
    rows, header, verdict, unmeasurable, unmeasurable_rivals, ended = [], None, None, None, 0, "finished"
    for line in path.read_text().splitlines():
        if "UNMEASURABLE" in line:
            if line.startswith(f"   {PLANT} "):
                unmeasurable = line.split("UNMEASURABLE: ")[1]
            else:
                unmeasurable_rivals += 1
        if line.startswith("timed out") or "stopped on request" in line:
            ended = line.strip()
        if (m := HEADER.match(line)) is not None:
            header = m
        if (m := LINE.match(line)) is not None:
            rows.append((m["program"].strip(), int(m["cover"]), float(m["gain"]), float(m["sd"]), float(m["shuffled"])))
        if VERDICT.match(line):
            verdict = line
    print(f"== {path.name}")
    if header is not None:
        print(f"   {header['lang']}, F {int(header['share']) / 100:.2f} {header['mode']}, {header['draw']}")
    print(f"   ended: {ended}; rivals unmeasurable {unmeasurable_rivals}")
    if verdict is not None:
        print(f"   {verdict}")
    if not rows:
        print("   no program annealed")
        return

    gains = [g for _, _, g, _, _ in rows]
    rivals = [r for r in rows if r[0] != PLANT]
    mine = next((r for r in rows if r[0] == PLANT), None)
    med = statistics.median(gains)
    mad = statistics.median(abs(g - med) for g in gains) or 1e-9
    best_rival = max(rivals, key=lambda r: r[2], default=None)
    best_shuffled = max(rows, key=lambda r: r[4])
    print(f"   annealed {len(rows)}; shard gain median {med:+.3f}, MAD {mad:.3f}; best rival {best_rival[0] if best_rival else '-'} {best_rival[2] if best_rival else 0:+.3f}")
    print(f"   null (words shuffled): best of the shard {best_shuffled[0]} {best_shuffled[4]:+.3f}")
    if mine is None:
        print(f"   plant UNMEASURABLE: {unmeasurable}" if unmeasurable else "   plant not annealed")
        return

    rank = 1 + sorted(gains, reverse=True).index(mine[2])
    print(f"   plant gain {mine[2]:+.3f} sd {mine[3]:.3f} (cover {mine[1]}%), rank by gain {rank} of {len(rows)}, z {(mine[2] - med) / (1.4826 * mad):+.1f}, on the shuffled text {mine[4]:+.3f}")


class CountingForeignPieces(hruba.ForeignPieces):
    """ForeignPieces that counts what it does: letter pieces seen, chunks put in, chunks the program writes at their turn."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.pieces = self.chunks = self.written_at_turn = 0

    def write(self, piece: str, turn: int) -> str:
        self.pieces += 1
        return super().write(piece, turn)

    def chunk(self, piece: str, turn: int) -> str:
        out = super().chunk(piece, turn)
        self.chunks += 1
        at_turn = self.device.by_turn[turn % kolo.TURNS]
        self.written_at_turn += any(p in at_turn for p in self.device.cut(hruba.word_readings(out, hruba.Reading())))
        return out


if __name__ == "__main__":
    main()
