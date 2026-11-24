"""
Where are the battery and a reader with state blind? Texts that are not prose letter by letter, enciphered by the
simplest member, through the battery as the families use it at the end and through the reader `letters`.

Question  Every "no with a control" since 13 Nov 2026 asks one thing: is the reading Latin prose letter by letter in
          the 17 classes? What does the battery say of a reading that is right but whose plain text is of another
          kind: Latin with its period abbreviations unexpanded, a recipe list with numbers and apothecary signs, a
          text written by syllables, a nomenclator, a language outside the battery's 27?
Texts     (every Latin text but the recipe is the battery's held-out text latin17.PLANT_TEXT, outside its models)
  prose     the held-out Latin, letters folded to the 17 classes (the positive control: what "read" looks like)
  abbrev    the same with the period abbreviations of Cappelli's tables unwritten: whole-word sigla (et, est, quod,
            enim, autem ...), the prefixes per- pro- prae- con-, the endings -rum -que -tur -us, a final m or n as
            a stroke; each sign its own symbol of the plain text (ABBREVIATED, a rule taken with ABBREVIATE_SHARE)
  contract  the same contractions and suspensions with the letters dropped and no sign written (dns, scs, gra, oms)
  recipe    the recipe clauses of latin_platearius_practica (the sentences with an ounce, a drachm or a scruple
            sign): roman numerals as their letters i v x, the signs of ounce, drachm and scruple their own symbols.
            The text is in the battery's Latin model (a bias towards "read")
  syll60    the held-out Latin cut into syllables (Latin rules: one consonant to the next syllable, two split but a
  syll200   mute with a liquid; diphthongs ae oe au one nucleus); the 60 or 200 commonest syllables are units, any
            other syllable is written by its letters; a unit (and a letter) a code of two signs of the row
  nomen50   a nomenclator: the 50 or 200 commonest words of the held-out Latin a code of two signs each, every
  nomen200  other word letter by letter
  hungarian Latin-script languages outside the battery's 27 (sources.corpora), folded to the 17 classes; Cuman's
  oldczech  ɣ ı ŋ read as g i n
  cuman
  noise     places drawn uniformly, the word lengths of prose (the negative control)
Paths     substitution  a letter -> a place of the row (a random bijection of the 17 classes), a sign of the plain
                        text -> a random place, a two-sign code -> two places; the plain words are the battery's
                        words, laid on the lines of his four pages (words a line as they stand there), PLACES places
          round_trip    the plain symbols run together as round_trip's planted member's letters (PLANTED: written
                        into the shape of his four pages, the plain text running across the words, read back by the
                        member with its starts chosen by the reading), exactly round_trip's path a member takes
Battery   untwist.judged_by_battery (decrypt.measure, null `words`, one key for the book) as the families end with;
          "read" = C and E both z >= LEAST_Z (round_trip.planted_holds). On the substitution path also the null
          `dealt` (decrypt.measure, the places of a line dealt among its words), the battery's default.
Reader    setting_reader.fitted, reader `letters` (reader_sweep's first reader: a symbol is a letter of a hidden
          Latin chain), no turn, on the substitution path: bits a symbol of the text, of its lines with their words
          shuffled, of a text drawn from its own first-order chain and that one shuffled; beyond = what the text has
          above its shuffled lines beyond what its chain has (reader_sweep.describe_summary); letters given back
          where the plain units are letters.
Assumed   by the agent: every choice of the texts above (the rules, K, N, the share, the code of two signs), the
          paths' sizes; none is RemoteFox's.

Run from data/:
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_battery_limits.py texts
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_battery_limits.py run --path substitution --texts prose >> results/2026-11-24_battery_limits/battery_limits_run.txt
  PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_meze/meze_battery_limits.py run --path round_trip --texts prose >> results/2026-11-24_battery_limits/battery_limits_run.txt
  (the 23 other runs, one text and path each, went to the pool as tries: about 4 to 7 minutes a text on one core)
"""

from __future__ import annotations

import re
import sys
import json
import time
import random
import argparse
import functools
import itertools
import unicodedata
import collections

import numpy as np

from box import report
from box import sources
from box.battery import decrypt
from box.control import streams
from box.plaintext import latin17
from analysis.slovo import untwist
from analysis.slovo import disc_reader
from analysis.slovo import setting_reader
from analysis.slovo import move_reader as one_disc

SEED = 20261124
JOB = "battery_limits"
TEXTS = (
    "prose",
    "abbrev",
    "contract",
    "recipe",
    "syll60",
    "syll200",
    "nomen50",
    "nomen200",
    "hungarian",
    "oldczech",
    "cuman",
    "noise",
)
PATHS = ("substitution", "round_trip")
PLACES = 4000
STREAM = 60_000
SKIP_WORDS = 300
LEAST_Z = 5.0
ABBREVIATE_SHARE = 0.7
READER_RESTARTS = 6
SHOWN = 24
RECIPE_TEXT = "latin_platearius_practica"
RECIPE_SIGNS = {"℥": "<ounce>", "ʒ": "<drachm>", "э": "<scruple>", "℈": "<scruple>"}
OTHER_LETTERS = {"ɣ": "g", "ı": "i", "ŋ": "n"}
VOWELS = set("aeiouy")
DIPHTHONGS = ("ae", "oe", "au")
MUTA_LIQUIDA = {a + b for a in "bcdfgpt" for b in "lr"} | {"ch", "ph", "th", "qu", "gu"}
SIGLA = {
    "et": ("<et>",),
    "est": ("<est>",),
    "quod": ("c", "<quod>"),
    "enim": ("<enim>",),
    "autem": ("a", "<autem>"),
    "uel": ("<uel>",),
    "esse": ("<esse>",),
}
CONTRACTED = {
    "dominus": "dns",
    "domini": "dni",
    "deus": "ds",
    "dei": "di",
    "sanctus": "scs",
    "gratia": "gra",
    "omnis": "oms",
    "omnes": "oes",
    "omnia": "oia",
    "nihil": "nl",
    "secundum": "scdm",
    "quoniam": "qm",
    "igitur": "ig",
    "tamen": "tn",
    "nunc": "nc",
    "sicut": "sic",
    "homo": "ho",
    "hominis": "hois",
    "quam": "qm",
    "quia": "qa",
    "unde": "un",
}
PREFIXES = (
    ("prae", "<prae>"),
    ("pre", "<prae>"),
    ("per", "<per>"),
    ("pro", "<pro>"),
    ("con", "<con>"),
    ("com", "<con>"),
)
ENDINGS = (("rum", "<rum>"), ("que", "<que>"), ("tur", "<tur>"), ("us", "<us>"))

Unit = str
PlainWord = tuple[Unit, ...]
Placed = tuple[int, ...]


def main() -> None:
    args = parse_args()
    if args.command == "texts":
        show_texts()
        return

    names = TEXTS if args.texts == "all" else tuple(args.texts.split(","))
    unknown = [name for name in names if name not in TEXTS]
    if unknown:
        raise ValueError(f"unknown texts {unknown}: one of {TEXTS}")

    print(sources.banner(*[sources.page(name) for name in sources.read_pages()]))
    print(
        f"{JOB}: path {args.path}, texts {', '.join(names)}; seed {SEED}, null draws {args.null_draws}, read = C and E z >= {LEAST_Z}",
        flush=True,
    )
    progress = report.Progress(report.job_name(), total=len(names), part=args.path, unit="text")
    for name in names:
        started = time.time()
        if args.path == "substitution":
            out = through_substitution(name, args.null_draws, args.reader)
        else:
            out = through_round_trip(name, args.null_draws)
        out["seconds"] = round(time.time() - started)
        print(f"{name}: {json.dumps(out, ensure_ascii=False)}", flush=True)
        progress.advance(1, name)
    progress.finish()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("texts", help="every text: its units, kinds and the first words, plain and enciphered")
    runner = commands.add_parser("run", help="texts through a path, the battery and (substitution) the reader")
    runner.add_argument("--path", choices=PATHS, required=True)
    runner.add_argument("--texts", default="all")
    runner.add_argument("--null-draws", type=int, default=untwist.NULL_DRAWS)
    runner.add_argument("--reader", action=argparse.BooleanOptionalAction, default=True)
    return parser.parse_args()


def show_texts() -> None:
    for name in TEXTS:
        plain = plain_text(name)
        table = code_table(name, plain)
        kinds = collections.Counter(unit for word in plain for unit in word)
        coded = sum(len(table[unit]) == 2 for word in plain for unit in word) / max(1, sum(len(word) for word in plain))
        print(
            f"{name}: {sum(len(w) for w in plain)} units in {len(plain)} words, {len(kinds)} kinds of unit, {coded:.2f} of the units a code of two signs"
        )
        print(
            "  plain: "
            + " ".join(
                ".".join(word) if len(word) > 1 and any(len(u) > 1 for u in word) else "".join(word)
                for word in plain[SKIP_WORDS : SKIP_WORDS + SHOWN]
            )
        )
        print(
            "  places: "
            + " ".join(
                "-".join(str(p + 1) for p in placed(word, table)) for word in plain[SKIP_WORDS : SKIP_WORDS + 10]
            )
        )


def through_substitution(name: str, null_draws: int, reader: bool) -> dict:
    """A text on the substitution path: the battery with both nulls, the reader."""
    plain = plain_text(name)
    table = code_table(name, plain)
    words = [placed(word, table) for word in plain[SKIP_WORDS:]]
    sections, truth = on_his_lines(words, plain[SKIP_WORDS:])
    out = {
        "places": sum(len(w) for s in sections for w in s),
        "words": sum(len(s) for s in sections),
        "lines": len(sections),
    }
    out["words_null"] = judged(sections, "words", null_draws)
    out["dealt_null"] = judged(sections, "dealt", null_draws)
    if reader:
        out["reader"] = read_by_letters(sections, truth if letters_only(name) else None)
    return out


def through_round_trip(name: str, null_draws: int) -> dict:
    """A text on round_trip's path of its planted member: written into his four pages, read back, the battery."""
    from bruteforcers.short_programs import round_trip as rt
    from bruteforcers.short_programs import bench_sieve as bz

    plain = plain_text(name)
    table = code_table(name, plain)
    stream = np.array([p for word in plain for p in placed(word, table)][:STREAM], dtype=np.int64)
    bz.plain_letters = lambda: stream
    trial = rt.Trial.built(rt.DRAW_SEED, null_draws)
    base, rules, stretch = bz.member_named(rt.PLANTED)
    bound = trial.bound(base)
    back, lost = trial.round_trip(bound, base.family, rules, stretch)
    reader = rt.reading_machine(trial.world, bound, base.family, rules)
    written, _ = trial.written(bound, base.family, rules, stretch, rt.shape_of(rt.BATTERY_TEXT))
    got = rt.Book(trial.world, rt.written_sections(written.lines)).read(reader)
    right = bz.letters_back(decrypt.Reading([got.words]), written)
    out = {
        "stream": len(stream),
        "trip_back": round(back, 4),
        "lost": round(lost, 4),
        "parsed": round(got.share, 4),
        "pages_back": round(right, 4),
    }
    out["words_null"] = verdict_of(trial.judged(got))
    out["written"] = " ".join(form for line in written.lines[:3] for form, _ in line)
    return out


def judged(sections: list[list[Placed]], null: str, null_draws: int) -> dict:
    """The battery on the sections under a null: the families' fields (untwist.judged_by_battery) and the verdict."""
    if null == "words":
        return verdict_of(untwist.judged_by_battery(sections, seed=0, null_draws=null_draws))

    measured = decrypt.measure(decrypt.Reading(sections), null_draws=null_draws, seed=0, shifts=False, null=null)
    tests = {
        key: [round(float(m.value), 4), round(float(decrypt.z_against(m.value, np.array(m.nulls))), 2)]
        for key, m in measured.measured.items()
    }
    latin = " ".join(form for section in measured.split.words for form in section)
    return verdict_of({"battery": tests, "latin": latin[: untwist.LATIN_SHOWN], "language": measured.best_language})


def verdict_of(judged: dict) -> dict:
    tests = judged["battery"]
    lower = min(float(z) if np.isfinite(z) else -np.inf for z in (tests[key][1] for key in ("C_latin", "E_covered")))
    return {"read": bool(lower >= LEAST_Z), "lower_z": round(lower, 2) if np.isfinite(lower) else None, **judged}


def read_by_letters(sections: list[list[Placed]], truth: list[list[tuple[int, ...]]] | None) -> dict:
    """The reader `letters` with no turn (module, Reader)."""
    rows = [
        [tuple(("first", str(p)) for p in word) for word in line]
        for line in sections
        if sum(map(len, line)) >= disc_reader.SHORTEST
    ]
    lines, count, number = one_disc.numbered(rows)
    kinds = disc_reader.kinds_of(number, count)
    labels = np.zeros(len(lines), dtype=np.int64)
    uni, transition = one_disc.language_chain("latin")
    rng = streams.np_rng(SEED, JOB, "reader")
    dice = streams.rng(SEED, JOB, "reader nulls")

    def fitted(text: one_disc.Lines) -> tuple[float, np.ndarray, np.ndarray]:
        return setting_reader.fitted(
            text, kinds, labels, uni, transition, "letters", rng, READER_RESTARTS, turned=False
        )

    value, table, _ = fitted(lines)
    drawn = one_disc.drawn_from_chain(lines, dice)
    out = {
        "symbols": count,
        "text": round(value, 4),
        "text_null": round(fitted([dice.sample(line, len(line)) for line in lines])[0], 4),
        "chain": round(fitted(drawn)[0], 4),
        "chain_null": round(fitted([dice.sample(line, len(line)) for line in drawn])[0], 4),
    }
    out["beyond"] = round((out["text"] - out["text_null"]) - (out["chain"] - out["chain_null"]), 4)
    if truth is not None:
        kept = [line for line, row in zip(truth, sections) if sum(map(len, row)) >= disc_reader.SHORTEST]
        letters = [x for line in kept for word in line for x in word]
        out["back"] = round(
            setting_reader.given_back(
                lines, table, np.zeros((1, one_disc.PLACES)), labels, uni, transition, "letters", letters
            ),
            4,
        )
    return out


def on_his_lines(words: list[Placed], plain: list[PlainWord]) -> tuple[list[list[Placed]], list[list[tuple[int, ...]]]]:
    """The words laid on the lines of his four pages (as many words a line, cycling) until PLACES places; the plain letters a line."""
    sizes = his_line_sizes()
    sections, truth, at, total = [], [], 0, 0
    for size in iter_cycled(sizes):
        if total >= PLACES or at >= len(words):
            break
        line = words[at : at + size]
        sections.append(line)
        truth.append(
            [
                tuple(latin17.LETTERS17.index(u) for u in word if len(u) == 1 and u in latin17.LETTERS17)
                for word in plain[at : at + size]
            ]
        )
        total += sum(map(len, line))
        at += size
    return sections, truth


def iter_cycled(sizes: list[int]):
    while True:
        yield from sizes


@functools.cache
def his_line_sizes() -> list[int]:
    return [len(line) for name in sources.read_pages() for line in sources.page(name).lines() if line]


def letters_only(name: str) -> bool:
    return name in ("prose", "contract", "hungarian", "oldczech", "cuman")


def placed(word: PlainWord, table: dict[Unit, Placed]) -> Placed:
    return tuple(p for unit in word for p in table[unit])


def code_table(name: str, plain: list[PlainWord]) -> dict[Unit, Placed]:
    """The substitution of a text (module, Paths): letters a bijection, signs a random place, codes two places."""
    rng = random.Random(f"{SEED} {name} key")
    order = list(range(latin17.NPLACE))
    rng.shuffle(order)
    kinds = sorted({unit for word in plain for unit in word})
    syllabic_text = name.startswith("syll")
    pairs = [(a, b) for a in range(latin17.NPLACE) for b in range(latin17.NPLACE)]
    rng.shuffle(pairs)
    table: dict[Unit, Placed] = {}
    for unit in kinds:
        if name == "noise":
            table[unit] = (int(unit),)
        elif unit.startswith(("syl:", "w:")) or (syllabic_text and len(unit) == 1):
            table[unit] = pairs.pop()
        elif len(unit) == 1:
            table[unit] = (order[latin17.LETTERS17.index(unit)],)
        else:
            table[unit] = (rng.randrange(latin17.NPLACE),)
    return table


@functools.cache
def plain_text(name: str) -> list[PlainWord]:
    """The plain text of a name (module, Texts) as words of units, long enough for both paths."""
    if name in ("hungarian", "oldczech", "cuman"):
        return language_words(name)
    if name == "recipe":
        return recipe_words()
    if name == "noise":
        rng = random.Random(f"{SEED} noise")
        return [tuple(str(rng.randrange(latin17.NPLACE)) for _ in word) for word in plain_text("prose")]

    raw = held_out_latin()
    if name == "prose":
        return [folded(word) for word in raw if folded(word)]
    if name in ("abbrev", "contract"):
        rng = random.Random(f"{SEED} {name}")
        return [w for w in (abbreviated(word, rng, signs=name == "abbrev") for word in raw) if w]
    if name.startswith("syll"):
        return syllabic(raw, int(name.removeprefix("syll")))
    return nomenclator(raw, int(name.removeprefix("nomen")))


@functools.cache
def held_out_latin() -> tuple[str, ...]:
    return tuple(
        word for line in sources.corpora.words("latin", tokenizer="model", only=latin17.PLANT_TEXT) for word in line
    )


def folded(word: str) -> PlainWord:
    return tuple(latin17.LETTERS17[x] for x in latin17.fold(word))


def abbreviated(word: str, rng: random.Random, signs: bool) -> PlainWord:
    """
    A Latin word as a scribe abbreviates it (module, Texts: abbrev, contract): a siglum or a contraction for the
    whole word, else a prefix and an ending sign, each rule taken with ABBREVIATE_SHARE; signs=False drops the
    letters a rule takes and writes no sign.
    """
    if word in SIGLA:
        return tuple(u for u in SIGLA[word] if signs or len(u) == 1) or folded(word[:1])
    if word in CONTRACTED and rng.random() < ABBREVIATE_SHARE:
        return folded(CONTRACTED[word]) + (("<stroke>",) if signs else ())

    front: PlainWord = ()
    for prefix, sign in PREFIXES:
        if word.startswith(prefix) and len(word) > len(prefix) + 2 and rng.random() < ABBREVIATE_SHARE:
            front, word = ((sign,) if signs else ()), word[len(prefix) :]
            break
    back: PlainWord = ()
    for ending, sign in ENDINGS:
        if word.endswith(ending) and len(word) > len(ending) + 1 and rng.random() < ABBREVIATE_SHARE:
            back, word = ((sign,) if signs else ()), word[: -len(ending)]
            break
    if not back and len(word) > 2 and word[-1] in "mn" and word[-2] in VOWELS and rng.random() < ABBREVIATE_SHARE:
        back, word = (("<stroke>",) if signs else ()), word[:-1]
    return front + folded(word) + back


def recipe_words() -> list[PlainWord]:
    """The recipe clauses of RECIPE_TEXT (module, Texts: recipe), a word its letters or one apothecary sign."""
    text = next(t for t in sources.corpora.texts("latin") if t.name == RECIPE_TEXT)
    raw = unicodedata.normalize("NFKD", text.path.read_text(encoding="utf-8")).lower()
    out: list[PlainWord] = []
    for sentence in re.split(r"[.;:?!]", raw):
        if not any(sign in sentence for sign in RECIPE_SIGNS):
            continue
        for token in re.findall(r"[a-z]+|[℥ʒэ℈]", sentence):
            word = (RECIPE_SIGNS[token],) if token in RECIPE_SIGNS else folded(token)
            if word:
                out.append(word)
    return out


def language_words(language: str) -> list[PlainWord]:
    out = []
    for line in sources.corpora.words(language, tokenizer="model"):
        for word in line:
            letters = folded("".join(OTHER_LETTERS.get(c, c) for c in word))
            if letters:
                out.append(letters)
        if len(out) > 4 * STREAM // 5:
            break
    return out


def syllabic(raw: tuple[str, ...], kinds: int) -> list[PlainWord]:
    """The words cut into syllables, the `kinds` commonest syllables units, every other syllable its letters."""
    cut = [[s for s in syllables(word) if folded(s)] for word in raw]
    counts = collections.Counter(s for word in cut for s in word)
    kept = {s for s, _ in counts.most_common(kinds)}
    out = []
    for word in cut:
        units = tuple(u for s in word for u in ((f"syl:{s}",) if s in kept else folded(s)))
        if units:
            out.append(units)
    return out


def syllables(word: str) -> list[str]:
    """A Latin word cut into syllables (module, Texts: syll)."""
    nuclei, at = [], 0
    while at < len(word):
        if word[at] in VOWELS and not (
            word[at] == "u" and at and word[at - 1] in "qg" and at + 1 < len(word) and word[at + 1] in VOWELS
        ):
            end = at + 2 if word[at : at + 2] in DIPHTHONGS else at + 1
            nuclei.append((at, end))
            at = end
            continue
        at += 1
    if len(nuclei) < 2:
        return [word]

    cuts = []
    for (_, end), (start, _) in itertools.pairwise(nuclei):
        between = word[end:start]
        if len(between) <= 1:
            cuts.append(end)
        elif between[-2:] in MUTA_LIQUIDA:
            cuts.append(start - 2)
        else:
            cuts.append(start - 1)
    bounds = [0, *cuts, len(word)]
    return [word[a:b] for a, b in itertools.pairwise(bounds) if b > a]


def nomenclator(raw: tuple[str, ...], size: int) -> list[PlainWord]:
    """The `size` commonest words a code each, every other word its letters."""
    words = [w for w in raw if folded(w)]
    kept = {w for w, _ in collections.Counter(words).most_common(size)}
    return [(f"w:{w}",) if w in kept else folded(w) for w in words]


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
