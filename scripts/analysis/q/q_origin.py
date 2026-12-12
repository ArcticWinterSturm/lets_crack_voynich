"""
Where does the scribe get q at the start of a word? On the wheel q stands only in the item qokar (ring 1); in the
manuscript q stands first in its word (q o ... in nearly all), and the sieve of machines needs a mechanism that
writes it (sieve_grammar.py, scribe axis q: none / prefix_o / y_to_qo; theory odkud_q). Five hypotheses side by
side, none chosen (RemoteFox 22 Oct 2026: test them all):

  a  separable prefix of the scribe: q + a word that exists without q, q chosen freely
  b  setting marker (RemoteFox 22 Oct 2026: the first sign of a word can be the setting of the wheel, written down):
     q carries information about what follows (in the word, in the next word) and none about what came before
  c  from the item qokar: what follows q looks like o k ar more often than after a plain o
  d  rewrite rule o -> q o at the start of a word under conditions: place in the line, page, hand
  e  seam through q: does q depend on the end of the word before (q changes the seam) or is it transparent to it

Scope     (RemoteFox 22 Oct 2026: not the whole text, the long pages) f66r, f49v, f58r, f85r1, f85r2, each alone and
          the five together; the running text (loci P and the circle text C of f85r2), labels left out. One page is
          one hand here (f66r 5, f49v 1, f58r 3, f85r1 and f85r2 2), so hand is page in the pooled scope.
Reading   box.sources in the canon (see Source below): a word is its units, each unit kept as a CLASS of its
          readings and named by the first (ch -> ee, a bench with k -> kee standing for kee/eke/eek, sh -> see
          standing for its nine readings, the a family one unit: ar, aiin ...). Identity of words and of units is the
          identity of these classes, so the alternatives do not change any count here. RemoteFox's own readings of
          the pages he has read (--reading remotefox) replace ZL there. r and s: the seam context is also counted
          with r and s as one class (rs_hook).
Population the words whose core starts with o (core = the word without a leading q): every q o ... word and every
          o ... word. The q flag on them is the choice the hypotheses explain. q words whose core does not start with
          o are counted and shown, not tested.
Measures  on the population, mutual information of the q flag with
            prev_end   the last unit of the word before in the line (^ at the line start)          -> d, e
            place      first word / second / last / inside of the line                            -> d
            page       the page (pooled scope only; = hand)                                       -> d
            next_unit  the unit after o in the core ($ when the core is o alone)                  -> b, c
            next_word  the first unit of the next word in the line ($ at the line end)            -> b
            core       the core itself (q bound to a word type rather than chosen per token)      -> against a
          okar = mean longest common prefix of the core with o k ar, q words minus plain o words      -> c
          a_drop = share of q o X tokens whose o X exists as a word of the scope, against the same share for
            u o X tokens with any first unit u other than q (does u o X without u exist), two-proportion z;
            descriptive only: in the first run it could not tell the free plant from the lexical one (the rest of
            ANY first unit exists about as often, o words being most of the vocabulary)
          a_y = share of q o X whose y X exists, against plain o X whose y X exists (scribe axis y_to_qo: y read
            as q o); descriptive, no plant, confounded with next_unit (which X go with q)
Null      for the MI and okar: the q flag permuted inside each page (keeps page and hand; for page itself over the
          scope), PERMS permutations, p one-sided; significant at p <= ALPHA. a_drop and a_y: two-proportion z.
Check     planted texts of the size of each scope: the scope's text with every leading q removed, then q put back
          on the population by one hypothesis at the scope's own rate of q (odds ODDS for the favoured words), then
          the scribe's local errors (ERRORS of the words: one unit replaced or dropped, or q added or dropped).
            free     a: q on any population word with one probability
            lexical  q bound to word types (every token of the chosen o types gets q; the null of a)
            marker   b: favoured when the unit after o is one of the commonest units other than k (about 1/3)
            qokar    c: favoured when the core starts o k
            rule     d: favoured on the first two words of a line, and on f66r and f85r1 in the pooled scope
            seam     e: favoured after a word ending in y
          A hypothesis is distinguishable in a scope when its signature fires on its own plant in >= POWER of SEEDS
          texts and on every other plant (qokar excepted for b) in <= FALSE of them; else "indistinguishable". Signatures:
            a = no context MI (prev_end, place, page, next_unit, next_word) and no core MI: q chosen freely per
                token (an absence signature: it fires on the free plant, any dependence kills it);  b = next_unit or next_word;
            c = okar;  d = place or page;  e = prev_end.  c is a special case of b (its plant fires b as well).
Merged    nothing beyond the canon; words with an unreadable glyph stay in the line (they hold the seam and the place).

Source of the text: box.sources set by --transcription (zl by default, as the runs of 22 and 23 Oct; remotefox puts
his readings of f49v and f66r in place of ZL, his main spelling of a word) and --alphabet (a profile name); the
battery (run_all.py) passes its own. Up to 29 Oct the text came from corpus.tokens with sh in nine readings; the
names of the classes do not change with the twelve (a word is named by the first reading of every unit).
Randomness (page_seed): every scope (page, the five) draws its nulls and plants from its own streams, so a page's
numbers do not move when another page's text changes.
Run from data/: PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/q/q_origin.py > q_origin_run.txt
"""

from __future__ import annotations

import random
import argparse
import page_seed
import numpy as np
from box import result
from box import sources
from collections import Counter
from dataclasses import dataclass
from collections import defaultdict

COST = "light"
PAGES = ("f66r", "f49v", "f58r", "f85r1", "f85r2")
KINDS = "PC"
PERMS = 400
ALPHA = 0.01
SEEDS = 30
SEED = 20261022
ODDS = 3.0
ERRORS = 0.03
POWER = 0.5
FALSE = 0.2
OKAR = ("o", "k", "ar")
FAVOURED_PAGES = ("f66r", "f85r1")
MI_TESTS = ("prev_end", "prev_end_rs", "place", "page", "next_unit", "next_word", "core")
CONTEXT = ("prev_end", "place", "page", "next_unit", "next_word")

Word = tuple[str, ...]


@dataclass
class Line:
    page: str
    words: list[Word]


def show(word: Word) -> str:
    return ".".join(word)


def load(setting: sources.Sources) -> tuple[list[Line], str]:
    """The lines of the five pages (paragraphs and circle text), every word its units named by their first readings."""
    text = setting.pages(kind=KINDS, only=frozenset(PAGES))
    lines = [Line(page.name, [tuple("".join(unit[0]) for unit in word.units) for word in line]) for page in text for line in page.lines()]
    return [line for line in lines if line.words], sources.banner(text)


def core_of(word: Word) -> Word:
    return word[1:] if word and word[0] == "q" else word


def place_of(i: int, n: int) -> str:
    return "first" if i == 0 else "last" if i == n - 1 else "second" if i == 1 else "inside"


def population(lines: list[Line]) -> list[dict]:
    """
    One record per word whose core starts with o: its q flag and its contexts.
    """
    out = []
    for li, line in enumerate(lines):
        n = len(line.words)
        for i, word in enumerate(line.words):
            core = core_of(word)
            if not core or core[0] != "o":
                continue
            prev_end = line.words[i - 1][-1] if i and line.words[i - 1] else "^"
            out.append(
                {
                    "q": int(word[0] == "q"),
                    "page": line.page,
                    "line": li,
                    "prev_end": prev_end,
                    "prev_end_rs": "r|s" if prev_end in ("r", "s") else prev_end,
                    "place": place_of(i, n),
                    "next_unit": core[1] if len(core) > 1 else "$",
                    "next_word": line.words[i + 1][0] if i + 1 < n and line.words[i + 1] else "$",
                    "core": core,
                    "okar": lcp(core, OKAR),
                }
            )
    return out


def lcp(a: Word, b: Word) -> int:
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return n


def permutations(strata: list[str], rng: np.random.Generator) -> np.ndarray:
    """
    PERMS x n index arrays, each a permutation inside every stratum.
    """
    n = len(strata)
    out = np.tile(np.arange(n), (PERMS, 1))
    groups: dict[str, list[int]] = defaultdict(list)
    for i, s in enumerate(strata):
        groups[s].append(i)
    for idx in groups.values():
        idx = np.array(idx)
        out[:, idx] = rng.permuted(np.tile(idx, (PERMS, 1)), axis=1)
    return out


def mi_rows(q: np.ndarray, codes: np.ndarray, k: int) -> np.ndarray:
    """
    MI (bits) of the q flag with a categorical variable, one value per row of q (rows x n).
    """
    n = q.shape[1]
    onehot = np.zeros((n, k))
    onehot[np.arange(n), codes] = 1
    nx = onehot.sum(0)
    n1 = q @ onehot
    n0 = nx - n1
    nq1 = q.sum(1, keepdims=True)
    nq0 = n - nq1
    with np.errstate(divide="ignore", invalid="ignore"):
        t1 = np.where(n1 > 0, n1 / n * np.log2(n1 * n / (nx * nq1)), 0.0)
        t0 = np.where(n0 > 0, n0 / n * np.log2(n0 * n / (nx * nq0)), 0.0)
    return (t1 + t0).sum(1)


def okar_rows(q: np.ndarray, score: np.ndarray) -> np.ndarray:
    nq1 = q.sum(1)
    nq0 = q.shape[1] - nq1
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.nan_to_num(q @ score / nq1 - (1 - q) @ score / nq0)


def perm_tests(pop: list[dict], pooled: bool, rng: np.random.Generator) -> dict[str, tuple[float, float]]:
    """
    For every measure: (observed, one-sided permutation p).
    """
    if len(pop) < 4 or len({r["q"] for r in pop}) < 2:
        return {name: (float("nan"), 1.0) for name in (*MI_TESTS, "okar")}
    q = np.array([r["q"] for r in pop], dtype=float)
    inside = permutations([r["page"] for r in pop], rng)
    across = permutations(["all"] * len(pop), rng)
    out = {}
    for name in MI_TESTS:
        if name == "page" and not pooled:
            out[name] = (float("nan"), 1.0)
            continue
        values = [r[name] for r in pop]
        index = {v: i for i, v in enumerate(dict.fromkeys(values))}
        codes = np.array([index[v] for v in values])
        idx = across if name == "page" else inside
        obs = mi_rows(q[None, :], codes, len(index))[0]
        null = mi_rows(q[idx], codes, len(index))
        out[name] = (obs, (1 + (null >= obs - 1e-12).sum()) / (1 + PERMS))
    score = np.array([r["okar"] for r in pop], dtype=float)
    obs = okar_rows(q[None, :], score)[0]
    null = okar_rows(q[inside], score)
    out["okar"] = (obs, (1 + (null >= obs - 1e-12).sum()) / (1 + PERMS))
    return out


def a_tests(lines: list[Line]) -> dict[str, tuple[float, float, float, int, int]]:
    """
    a_drop: share of q o X whose o X exists against u o X (u != q) whose o X exists; a_y: share of q o X whose y X
    exists against plain o X whose y X exists. (share q, share other, z, n q, n other); descriptive, no plant.
    """
    vocab = {w for line in lines for w in line.words}
    out = {}
    for name, rest in (("a_drop", lambda w: w[1:]), ("a_y", lambda w: ("y",) + core_of(w)[1:])):
        hit = Counter()
        seen = Counter()
        for line in lines:
            for w in line.words:
                if name == "a_drop" and len(w) >= 2 and w[1] == "o":
                    side = "q" if w[0] == "q" else "other"
                elif name == "a_y" and core_of(w)[:1] == ("o",):
                    side = "q" if w[0] == "q" else "other"
                else:
                    continue
                seen[side] += 1
                hit[side] += rest(w) in vocab
        sq = hit["q"] / seen["q"] if seen["q"] else float("nan")
        so = hit["other"] / seen["other"] if seen["other"] else float("nan")
        n1, n2 = seen["q"], seen["other"]
        if n1 and n2:
            p = (hit["q"] + hit["other"]) / (n1 + n2)
            se = (p * (1 - p) * (1 / n1 + 1 / n2)) ** 0.5
            z = (sq - so) / se if se else 0.0
        else:
            z = 0.0
        out[name] = (sq, so, z, n1, n2)
    return out


def signatures(perm: dict, a: dict, pooled: bool) -> dict[str, bool]:
    sig = {name: perm[name][1] <= ALPHA for name in perm}
    context = any(sig[c] for c in CONTEXT if pooled or c != "page")
    return {
        "a": not context and not sig["core"],
        "b": sig["next_unit"] or sig["next_word"],
        "c": sig["okar"],
        "d": sig["place"] or (pooled and sig["page"]),
        "e": sig["prev_end"],
    }


def stripped(lines: list[Line]) -> list[Line]:
    return [Line(line.page, [core_of(w) if w and w[0] == "q" and len(w) > 1 else w for w in line.words]) for line in lines]


def plant(lines: list[Line], kind: str, rate: float, pooled: bool, rng: random.Random) -> list[Line]:
    """
    The scope's text without q, q put back on the population by one hypothesis, then the scribe's local errors.
    """
    base = stripped(lines)
    pop = population(base)
    nexts = Counter(r["next_unit"] for r in pop if r["next_unit"] != "k")
    marked, covered = set(), 0
    for unit, count in nexts.most_common():
        if covered >= len(pop) / 3:
            break
        marked.add(unit)
        covered += count
    lexical = set()
    if kind == "lexical":
        types = Counter(r["core"] for r in pop)
        order = list(types)
        rng.shuffle(order)
        got = 0
        for t in order:
            if got >= rate * len(pop):
                break
            lexical.add(t)
            got += types[t]

    def favoured(r: dict) -> bool:
        if kind == "marker":
            return r["next_unit"] in marked
        if kind == "qokar":
            return r["okar"] >= 2
        if kind == "rule":
            return r["place"] in ("first", "second") or (pooled and r["page"] in FAVOURED_PAGES)
        if kind == "seam":
            return r["prev_end"] == "y"
        return False

    weights = [ODDS if favoured(r) else 1.0 for r in pop]
    scale = rate * len(pop) / sum(weights)
    out = [Line(line.page, list(line.words)) for line in base]
    k = 0
    for li, line in enumerate(out):
        for i, w in enumerate(line.words):
            if not w or w[0] != "o":
                continue
            r, weight = pop[k], weights[k]
            k += 1
            put = r["core"] in lexical if kind == "lexical" else rng.random() < min(0.95, weight * scale)
            if put:
                line.words[i] = ("q",) + w
    pool = [u for line in out for w in line.words for u in w]
    for line in out:
        for i, w in enumerate(line.words):
            if rng.random() >= ERRORS or not w:
                continue
            how = rng.choice(("replace", "drop", "q"))
            if how == "q":
                line.words[i] = w[1:] if w[0] == "q" and len(w) > 1 else ("q",) + w
            else:
                j = rng.randrange(len(w))
                if how == "replace":
                    line.words[i] = w[:j] + (rng.choice(pool),) + w[j + 1 :]
                elif len(w) > 1:
                    line.words[i] = w[:j] + w[j + 1 :]
    return out


def fmt_p(p: float) -> str:
    return "<0.003" if p < 0.003 else f"{p:.3f}"


def report_real(name: str, lines: list[Line], pooled: bool, rng: np.random.Generator) -> tuple[dict, dict, dict, float]:
    pop = population(lines)
    q_words = [w for line in lines for w in line.words if w and w[0] == "q"]
    q_inside = [w for line in lines for w in line.words if "q" in w[1:]]
    not_o = [w for w in q_words if len(w) < 2 or w[1] != "o"]
    rate = sum(r["q"] for r in pop) / len(pop) if pop else 0.0
    words = sum(len(line.words) for line in lines)
    print(f"\n=== {name}: {len(lines)} lines, {words} words; q first in {len(q_words)} words, q inside a word {len(q_inside)}; population (core o...) {len(pop)}, q rate {rate:.2f}")
    if not_o:
        print(f"  q words whose core does not start with o (not tested): {', '.join(show(w) for w in not_o)}")
    perm = perm_tests(pop, pooled, rng)
    a = a_tests(lines)
    for test in (*MI_TESTS, "okar"):
        obs, p = perm[test]
        if obs == obs:
            unit = "bits" if test != "okar" else "units of o k ar"
            print(f"  {test:12s} {obs:7.4f} {unit:16s} p {fmt_p(p)}{'  *' if p <= ALPHA else ''}")
    for test, (sq, so, z, n1, n2) in a.items():
        other = "u o X, u != q" if test == "a_drop" else "plain o X"
        print(f"  {test:12s} q o X {sq:.2f} (n {n1})   {other} {so:.2f} (n {n2})   z {z:+.1f}")
    vocab = {w for line in lines for w in line.words}
    with_rest = Counter(w for w in q_words if w[1:] in vocab)
    without = Counter(w for w in q_words if w[1:] not in vocab)
    print(f"  q words whose rest stands alone: {', '.join(f'{show(w)} ({show(w[1:])})' for w, _ in with_rest.most_common(8)) or '-'}")
    print(f"  q words whose rest does not:     {', '.join(show(w) for w, _ in without.most_common(8)) or '-'}")
    nexts_q = Counter(r["next_unit"] for r in pop if r["q"])
    nexts_o = Counter(r["next_unit"] for r in pop if not r["q"])
    print(f"  unit after o, q o ...: {dict(nexts_q.most_common(6))}   o ...: {dict(nexts_o.most_common(6))}")
    ends_q = Counter(r["prev_end"] for r in pop if r["q"])
    ends_o = Counter(r["prev_end"] for r in pop if not r["q"])
    print(f"  end of the word before, q o ...: {dict(ends_q.most_common(6))}   o ...: {dict(ends_o.most_common(6))}")
    places = {pl: (sum(r["q"] for r in pop if r["place"] == pl), sum(r["place"] == pl for r in pop)) for pl in ("first", "second", "inside", "last")}
    print("  q / population by place: " + "   ".join(f"{pl} {a_}/{b_}" for pl, (a_, b_) in places.items()))
    sig = signatures(perm, a, pooled)
    return perm, a, sig, rate


def check(lines: list[Line], rate: float, pooled: bool, scope: str) -> dict[str, dict[str, float]]:
    """
    For every plant, the share of SEEDS texts on which every signature fires.
    """
    out = {}
    rng_np = page_seed.np_rng(SEED, scope, "check null")
    for kind in ("free", "lexical", "marker", "qokar", "rule", "seam"):
        fired = Counter()
        for seed in range(SEEDS):
            text = plant(lines, kind, rate, pooled, page_seed.rng(SEED, scope, "plant", kind, seed))
            perm = perm_tests(population(text), pooled, rng_np)
            a = a_tests(text)
            for h, on in signatures(perm, a, pooled).items():
                fired[h] += on
        out[kind] = {h: fired[h] / SEEDS for h in "abcde"}
    return out


OWN = {"a": "free", "b": "marker", "c": "qokar", "d": "rule", "e": "seam"}


def main() -> None:
    args = parse_args()
    measure_all(sources.using(args.transcription, args.alphabet))


def run(setting: sources.Sources) -> result.Result:
    """The battery: the whole run; the pooled five pages as numbers, every scope's signatures in the printout."""
    results, pooled, banner, tables = measure_all(setting)
    verdicts = dict(results)["all five"]
    perm, a, rate, size = pooled
    numbers = [result.Number("population", size, "", "slov na `o` (jádro)"), result.Number("q rate", rate, "", "podíl `q`")]
    for test in (*MI_TESTS, "okar"):
        obs, p = perm[test]
        numbers += [result.Number(f"{test}", obs, "bitu" if test != "okar" else "jednotek", test), result.Number(f"{test} p", p, "", f"p {test}")]
    numbers += [result.Number(f"{test} z", a[test][2], "", f"z {test}") for test in a]
    fires = [h for h, v in verdicts.items() if v == "FIRES"]
    hidden = [h for h, v in verdicts.items() if v == "indistinguishable"]
    silent = [h for h, v in verdicts.items() if v == "silent"]
    numbers.append(result.Number("fires", len(fires), "", "podpisů, které na pěti stránkách spustí"))
    said = {"a": "volná předpona", "b": "značka nastavení", "c": "z položky `qokar`", "d": "přepis podle místa nebo stránky", "e": "šev přes `q`"}
    sentence = (
        f"Na pěti dlouhých stránkách ({size} slov na `o`, `q` u {result.czech(rate)}) závisí `q` na konci předchozího slova "
        f"({result.czech(perm['prev_end'][0])} bitu, p {result.czech(perm['prev_end'][1])}) a na jednotce za `o` ({result.czech(perm['next_unit'][0])} bitu, p {result.czech(perm['next_unit'][1])}); "
        f"podpis spustí {', '.join(said[h] for h in fires) or 'žádná hypotéza'}; mlčí {', '.join(said[h] for h in silent) or 'žádná'}; nerozlišitelné zůstávají {', '.join(said[h] for h in hidden) or 'žádné'}."
    )
    return result.Result(
        name="q_origin",
        title="Odkud je `q` na začátku slova",
        question="Je `q` volná předpona, značka nastavení, stopa položky `qokar`, přepis podle místa, nebo šev přes `q`?",
        sentence=sentence,
        numbers=tuple(numbers),
        null=f"příznak `q` permutovaný uvnitř stránky ({PERMS} permutací), p jednostranné, hranice {ALPHA}",
        check=result.Check(len(hidden) < len(said), f"šest zasazených textů velikosti každého rozsahu ({SEEDS} na hypotézu, chyby písaře {result.czech(ERRORS)}); hypotéza se počítá, jen když její podpis najde vlastní plant v ≥ {result.czech(POWER)} textů a cizí v ≤ {result.czech(FALSE)}; nerozlišitelné: {len(hidden)} z 5.", bounds=check_bounds(tables["all five"])),
        verdict=result.PARTLY if fires else result.WEAK,
        facts=("I160",),
        reads="jednotky abecedy kola pojmenované prvním čtením (třída čtení), text odstavců a kruhu pěti stránek",
        banner=banner,
    )


def check_bounds(table: dict[str, dict[str, float]]) -> tuple[result.Bound, ...]:
    """Per hypothesis (a group of its own): its own plant found in >= POWER of the texts, every other in <= FALSE."""
    out = []
    for h, kind in OWN.items():
        own = table[kind][h]
        worst = max(table[k][h] for k in table if k != kind and not (h == "b" and k == "qokar"))
        out += [
            result.bound(f"{h} own plant", own, f">= {POWER}", label=f"podpis {h} na vlastním plantu (podíl textů)", sigma=result.share_sigma(own, SEEDS), group=h),
            result.bound(f"{h} other plants", worst, f"<= {FALSE}", label=f"podpis {h} na nejhorším cizím plantu (podíl textů)", sigma=result.share_sigma(worst, SEEDS), group=h),
        ]
    return tuple(out)


def measure_all(setting: sources.Sources) -> tuple[list, tuple, str, dict]:
    print(__doc__.split("Run from")[0])
    print("PREDICTION (written before the numbers):")
    print("  real: q depends on the end of the word before (y before q o, the known -y | q o seam) -> e fires on the pooled")
    print("  pages and on the larger ones; the unit after o differs (q o k more than o k) -> b and c fire on the pooled")
    print("  pages; the rests of q words often stand alone (o k ee d y) -> a_drop high, but a fails as a signature")
    print("  because a context fires; place weak. Check: each plant fires its own signature on the pooled scope; on a")
    print("  single page (11 to 44 q words) most are indistinguishable, f49v (11 q words) all.")
    print("  (second run: the first showed a_drop cannot tell the free plant from the lexical one, a is now the absence")
    print("  signature; the prediction for a stays: silent wherever any context fires.)")
    lines_all, banner = load(setting)
    print(banner)
    print(f"text: {setting.describe()}")
    scopes = [(p, [line for line in lines_all if line.page == p], False) for p in PAGES] + [("all five", lines_all, True)]
    results, tables = [], {}
    for name, lines, pooled in scopes:
        scope = "five" if pooled else name
        perm, a, sig, rate = report_real(name, lines, pooled, page_seed.np_rng(SEED, scope, "manuscript null"))
        if pooled:
            whole = (perm, a, rate, len(population(lines)))
        table = check(lines, rate, pooled, scope)
        tables[name] = table
        print(f"  check ({SEEDS} planted texts per plant, rate {rate:.2f}, odds {ODDS:g}, errors {ERRORS:.0%}): share of texts each signature fires")
        print("    plant      " + "  ".join(f"  {h}  " for h in "abcde"))
        for kind, row in table.items():
            print(f"    {kind:9s}  " + "  ".join(f"{row[h]:5.2f}" for h in "abcde"))
        verdicts = {}
        for h, kind in OWN.items():
            others = [table[k][h] for k in table if k != kind and not (h == "b" and k == "qokar")]
            ok = table[kind][h] >= POWER and max(others) <= FALSE
            verdicts[h] = ("FIRES" if sig[h] else "silent") if ok else "indistinguishable"
        print("  manuscript: " + "   ".join(f"{h} {v}" for h, v in verdicts.items()))
        results.append((name, verdicts))
    print("\nSUMMARY (signature on the manuscript; indistinguishable = its own plant not found or another plant fires it)")
    print("  scope       " + "  ".join(f"{h:18s}" for h in "abcde"))
    for name, verdicts in results:
        print(f"  {name:10s}  " + "  ".join(f"{verdicts[h]:18s}" for h in "abcde"))
    return results, whole, banner, tables


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--transcription", choices=sources.TRANSCRIPTIONS, default="zl")
    parser.add_argument("--alphabet", default="canon", help="an alphabet profile name (box.sources.alphabet.named)")
    return parser.parse_args()


if __name__ == "__main__":
    main()
