"""
The verdict on the finished s3b families of the brute force that does not rest on the s3b null (RemoteFox, 21 Oct
2026: "proč na to prostě nemůžeme najebat langdetect a detekovat jazyk?"; "můžeš to udělat, jak chceš"). The jobs
run scripts/lamac_verdict.py in the pool; this script writes their lines and reads their checkpoints.

Question  A (read): does a top program of a family read the manuscript as the language clearly better than it reads
          the same text with the words shuffled across the lines, by more than that difference varies among the
          family's top programs? B (perm, prevword only): does a top program read the text better at the true
          places of the row than at every one of 20 permutations of them?
Programs  per family x language the top --top-read (A) and --top-perm (B) annealed programs by the family's rank
          (min(gain, gain_diff), lamac_hruba), tables (turn_matters False) left out: a table reads the same at
          every turn, the shuffled text and the permuted places do not touch it. Read from the checkpoints one
          file at a time.
Reading   the jobs' own (the family's lamac_hruba arguments: the canon, sample 18, cap 1, the rule of turns).
Measure   A: d = lexicon(text) - lexicon(shuffled), lexicon = share of the output's letters in lexicon words of 5
          letters or more, after the second-stage anneal (1e6 moves, 2 chains) of each; bits per letter beside it.
          A program is READABLE when d > max(D_FLOOR, median + 3 x 1.4826 MAD) of the d of the family x language's
          programs (the threshold). B: gain_k = bits per piece at permutation k - at the true places, the key
          annealed anew each time (20000 moves); PASS when every gain_k > 0 (p < 1/21).
Control   the plants in the manuscript's shape with 80 % insert nulls (lamac_hruba msh ins80; prevword with 4 % of
          the scribe's errors): plant A (k2 opposite prev proj_above + prev prev proj_below) for every family,
          plant k3 (k3 prev whole + next next proj_above) for prevword, in every language. A: the plant's d must
          clear the threshold of its family x language; B: the plant must PASS.
Prediction (written before the run) A: the manuscript's d within +-0.03 of 0 and no program READABLE; plant A d
          +0.05 to +0.3. B: the plants PASS with min gain over +0.01; the manuscript's programs better than about
          half of the permutations.

Run from data/:
python3 ../scripts/hruba_family_verdict.py jobs --families page prevword_k0 prevword_k1 > hruba_family_verdict_jobs.txt
python3 ../scripts/hruba_family_verdict.py report > hruba_family_verdict_run.txt
"""

from __future__ import annotations

import re
import sys
import json
import heapq
import argparse
import statistics
from pathlib import Path

CHECKPOINTS = Path("checkpoints")
PLANT_A = "k2 opposite prev proj_above + prev prev proj_below"
PLANT_K3 = "k3 prev whole + next next proj_above"
COMMON = "--sh bench --bench-order open --cap 1 --score s3 --null-text shuffled --sample 18"
READ_MOVES = 1000000
PERM_MOVES = 20000
PERM_PER_JOB = 5
D_FLOOR = 0.05
SAMPLE_TOP = 3
SAMPLE_LINES = 14
FAMILY = re.compile(r"^(page|prevword_km?\d+(?:_rev)?)$")
VERDICT_NAME = re.compile(r"^verdict_([AB])_(page|prevword_km?\d+(?:_rev)?)_([a-z]+)_(\w+)\.json$")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    jobs = sub.add_parser("jobs", help="the job lines of A and B for the families (stdout)")
    jobs.add_argument("--families", nargs="+", required=True, help="page, prevword_k0, prevword_k1, prevword_km1_rev ...")
    jobs.add_argument("--top-read", type=int, default=20)
    jobs.add_argument("--top-perm", type=int, default=10)
    sub.add_parser("report", help="the verdict from the collected checkpoints (stdout)")
    args = p.parse_args()
    if args.command == "jobs":
        write_jobs(args.families, args.top_read, args.top_perm)
        return
    report()


def write_jobs(families: list[str], top_read: int, top_perm: int) -> None:
    """Controls first, then the programs; a family's top programs read from its checkpoints."""
    for family in families:
        if not FAMILY.match(family):
            raise ValueError(f"unknown family {family}")
    tops = {family: top_programs(family, max(top_read, top_perm)) for family in families}
    for family in families:
        for lang in sorted(tops[family]):
            for plant_name, plant in plants_of(family):
                print(job_line("read", "A", family, lang, f"plant{plant_name}", [plant], plant))
                if family != "page":
                    print(job_line("perm", "B", family, lang, f"plant{plant_name}", [plant], plant))
    for family in families:
        for lang in sorted(tops[family]):
            ranked = tops[family][lang]
            for i, name in enumerate(ranked[:top_read]):
                print(job_line("read", "A", family, lang, f"{i:02d}", [name], None))
            if family == "page":
                continue
            chosen = ranked[:top_perm]
            for part in range(0, len(chosen), PERM_PER_JOB):
                print(job_line("perm", "B", family, lang, f"p{part // PERM_PER_JOB}", chosen[part : part + PERM_PER_JOB], None))


def top_programs(family: str, n: int) -> dict[str, list[str]]:
    """Per language the n best annealed programs of the family whose turn matters, by rank, best first."""
    rule = "" if family == "page" else f"_{family}"
    manuscript = re.compile(rf"^hruba_\d+of\d+_([a-z]+)_shbench_open_s3b_cap1{rule}_nsh_s18\.json$")
    heaps: dict[str, list[tuple[float, str]]] = {}
    shards: dict[str, int] = {}
    for path in sorted(CHECKPOINTS.iterdir()):
        m = manuscript.match(path.name)
        if not m:
            continue
        saved = json.loads(path.read_text())
        if not saved.get("finished"):
            continue
        lang = m[1]
        shards[lang] = shards.get(lang, 0) + 1
        heap = heaps.setdefault(lang, [])
        for r in saved["records"]:
            if "gain" not in r or "skipped" in r or not r.get("turn_matters"):
                continue
            item = (min(r["gain"], r.get("gain_diff", r["gain"])), r["program"])
            (heapq.heappush if len(heap) < n else heapq.heappushpop)(heap, item)
    print(f"# {family}: finished shards per language {shards}", file=sys.stderr)
    return {lang: [name for _, name in sorted(heap, reverse=True)] for lang, heap in heaps.items()}


def plants_of(family: str) -> list[tuple[str, str]]:
    return [("A", PLANT_A)] if family == "page" else [("A", PLANT_A), ("k3", PLANT_K3)]


def job_line(test: str, letter: str, family: str, lang: str, part: str, programs: list[str], plant: str | None, prefix: str = "verdict") -> str:
    """One verdict job: the family's lamac_hruba arguments (and the plant's, msh ins80) after the test's own."""
    tag = "shbench_open_s3b_cap1" + ("" if family == "page" else f"_{family}") + "_nsh_s18"
    rule = family_rule(family)
    moves = READ_MOVES if test == "read" else PERM_MOVES
    plant_args = ""
    if plant:
        errors = "" if family == "page" else " --plant-errors 0.04"
        plant_args = f' --plant "{plant}" --plant-shape manuscript --plant-foreign 0.8 --plant-foreign-mode insert{errors}'
        tag += "_msh_ins80"
    names = " ".join(f'--program "{name}"' for name in programs)
    return f"verdict: --test {test} {names} --job {prefix}_{letter}_{family}_{lang}_{part} --lang {lang} --moves {moves} {COMMON}{rule}{plant_args} --tag {tag}"


def family_rule(family: str) -> str:
    if family == "page":
        return ""
    m = re.fullmatch(r"prevword_k(m?)(\d+)(_rev)?", family)
    step = -int(m[2]) if m[1] else int(m[2])
    return f" --turns prevword --step {step}" + (" --direction -1" if m[3] else "")


def report() -> None:
    """A and B per family x language from the verdict checkpoints, then the readings of the top programs of A."""
    reads: dict[tuple[str, str], dict[str, dict]] = {}
    perms: dict[tuple[str, str], dict[str, list[dict]]] = {}
    unfinished = 0
    for path in sorted(CHECKPOINTS.iterdir()):
        m = VERDICT_NAME.match(path.name)
        if not m:
            continue
        saved = json.loads(path.read_text())
        if not saved.get("finished"):
            unfinished += 1
            continue
        letter, family, lang, part = m[1], m[2], m[3], m[4]
        if letter == "A":
            for r in saved["records"]:
                reads.setdefault((family, lang), {})[part if part.startswith("plant") else r["program"]] = r
            continue
        for r in saved["records"]:
            perms.setdefault((family, lang), {}).setdefault(part if part.startswith("plant") else "programs", []).append(r)
    print(f"Verdict without the s3b null (scripts/hruba_family_verdict.py; jobs scripts/lamac_verdict.py). Unfinished checkpoints skipped: {unfinished}.")
    print(f"A: d = lexicon(text) - lexicon(words shuffled across lines), second stage 1e6 moves x 2 chains; READABLE when d > threshold = max({D_FLOOR}, median + 3 x 1.4826 MAD of the family x language's programs); the plant (msh ins80) must clear it.")
    print("B: gain_k = bits per piece at permuted row places k - at the true places (20 permutations, key annealed anew, 20000 moves); PASS when all 20 > 0.\n")
    sample_candidates = report_reads(reads)
    report_perms(perms)
    report_samples(sample_candidates)


def report_reads(reads: dict[tuple[str, str], dict[str, dict]]) -> dict[str, list[tuple[float, str, dict]]]:
    """The A table; returns per family its programs by d for the samples."""
    print("== A (read): family language | programs | lexicon text median, shuffled median | d median MAD, max | threshold | READABLE | plants d (pass) | bits/letter text - shuffled median")
    by_family: dict[str, list[tuple[float, str, dict]]] = {}
    for (family, lang), rows in sorted(reads.items()):
        programs = {k: r for k, r in rows.items() if not k.startswith("plant")}
        ds = [r["lexicon_diff"] for r in programs.values()]
        if not ds:
            print(f"  {family:18} {lang:11} | no program finished | plants " + plant_cells(rows, None))
            continue
        med = statistics.median(ds)
        mad = statistics.median(abs(d - med) for d in ds)
        threshold = max(D_FLOOR, med + 3 * 1.4826 * mad)
        readable = [k for k, r in programs.items() if r["lexicon_diff"] > threshold]
        lex_t = statistics.median(r["text"]["lexicon"] for r in programs.values())
        lex_s = statistics.median(r["shuffled"]["lexicon"] for r in programs.values())
        bpl = statistics.median(-r["bits_per_letter_diff"] for r in programs.values())
        print(f"  {family:18} {lang:11} | {len(ds):2} | {lex_t:.3f} {lex_s:.3f} | {med:+.3f} {mad:.3f} {max(ds):+.3f} | {threshold:.3f} | {len(readable)} | {plant_cells(rows, threshold)} | {bpl:+.3f}")
        for k in readable:
            r = programs[k]
            print(f"      READABLE {k}: d {r['lexicon_diff']:+.3f}, lexicon {r['text']['lexicon']:.3f} against {r['shuffled']['lexicon']:.3f}, bits/letter {r['text']['bits_per_letter']:.3f} against {r['shuffled']['bits_per_letter']:.3f}, written {r['text']['written']}")
        by_family.setdefault(family, []).extend((r["lexicon_diff"], f"{lang} {k}", r) for k, r in programs.items())
    print()
    return by_family


def plant_cells(rows: dict[str, dict], threshold: float | None) -> str:
    cells = []
    for name in sorted(k for k in rows if k.startswith("plant")):
        d = rows[name]["lexicon_diff"]
        verdict = "" if threshold is None else (" pass" if d > threshold else " FAIL")
        cells.append(f"{name.removeprefix('plant')} {d:+.3f} (lex {rows[name]['text']['lexicon']:.2f}/{rows[name]['shuffled']['lexicon']:.2f}){verdict}")
    return ", ".join(cells) or "none"


def report_perms(perms: dict[tuple[str, str], dict[str, list[dict]]]) -> None:
    print("== B (perm): family language | programs | PASS | true better than k of 20, per program | plants: min gain, better than (PASS)")
    for (family, lang), groups in sorted(perms.items()):
        programs = groups.get("programs", [])
        passed = [r for r in programs if r["above"] == r["perms"]]
        plants = ", ".join(f"{k.removeprefix('plant')} {r['min_gain']:+.4f} {r['above']}/{r['perms']}{' PASS' if r['above'] == r['perms'] else ' FAIL'}" for k in sorted(g for g in groups if g.startswith("plant")) for r in groups[k])
        print(f"  {family:18} {lang:11} | {len(programs):2} | {len(passed)} | {' '.join(str(r['above']) for r in programs)} | {plants or 'none'}")
        for r in passed:
            print(f"      PASS {r['program']}: min gain {r['min_gain']:+.4f}, true bits {r['true']['bits']:.4f}, turn cover {r['true']['turn_cover']:.3f}, letters {r['true']['letters']:.3f}")
    print()


def report_samples(by_family: dict[str, list[tuple[float, str, dict]]]) -> None:
    """The key and the first lines read of the top programs of A per family by d."""
    print(f"== Readings of the top {SAMPLE_TOP} programs of A per family by d (key, then per page the line in the wheel's alphabet and '->' what the key reads)")
    for family, rows in sorted(by_family.items()):
        for d, where, r in sorted(rows, key=lambda x: x[0], reverse=True)[:SAMPLE_TOP]:
            print(f"\n-- {family} {where}: d {d:+.3f}, lexicon {r['text']['lexicon']:.3f} / shuffled {r['shuffled']['lexicon']:.3f}")
            print("\n".join(r["sample"].splitlines()[:SAMPLE_LINES]))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
