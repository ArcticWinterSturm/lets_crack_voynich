"""
Parallel passages: a run of words that stands here and comes back there, with something changed. (RemoteFox, 2 Oct 2026)

The whole paragraph text in raw EVA as one stream per page. Seeds are rare words (2 to SEED_MAX occurrences)
standing at two places; around every pair of such places the two contexts (SPAN words each side) are aligned
word by word (local alignment; two words match when their glyph edit distance is at most a third of the
longer one). An alignment is worth the sum of the rarity (bits) of its matched words, weighted by their
similarity; frequent words add little, so "qokeedy qokeedy" does not win.

Writes ../docs/gramatika/PARALELY.md: the best passages aligned one under the other, with addresses, section, hand,
and the differences marked (= same word, ~ changed word, the changed glyphs shown).
The last lines of the output compare the scores with the same search on the text with the words shuffled
inside every page (how many such parallels come out of nothing).

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/parallels.py
"""

from __future__ import annotations

import math
import random
from pathlib import Path
from lines import GLYPHS
from q_marker import LOCUS
from q_marker import tokenize
from q_marker import PAGE_VAR
from functools import lru_cache
from collections import Counter
from q_marker import PAGE_HEADER
from collections import defaultdict
from burst_structure import edit_distance

SEED_MAX = 12
SPAN = 7
GAP = 3.0
MISMATCH = 4.0
KEEP = 220
MIN_MATCHED = 3
SECTIONS = {"H": "herbář", "B": "lázně", "S": "recepty", "P": "farmacie", "Z": "zodiak", "C": "kosmologie", "A": "astronomie", "T": "text"}

CROPS = Path("../images/paralely")
INTRO = """# Paralelní místa

Řada slov, která stojí na jednom místě rukopisu a na jiném se vrací s drobnou změnou. Hledat je byl nápad RemoteFox (2. 10. 2026): „tahle struktura slov je tady a pak se opakuje tady, akorát se změnilo tohle“. Stránku generuje `scripts/parallels.py`; ručně needitovat.

## Jak se hledá

Vezmu každé vzácné slovo (2 až 12 výskytů v celém textu) a každou dvojici míst, kde stojí. Okolí obou míst (sedm slov na každou stranu) položím pod sebe a zarovnám slovo po slově. Dvě slova se počítají jako stejná nebo podobná, když se liší nejvýš ve třetině znaků. Váha místa je součet vzácnosti shodných slov: shoda dvou vzácných slov váží hodně, shoda dvou `daiin` skoro nic.

## Jak číst ukázky

Horní řádek je první místo, dolní druhé. Mezi nimi `=` stejné slovo, `~` podobné slovo, `·` slovo navíc na jedné straně. V nadpisu je adresa (stránka.řádek), oddíl a ruka písaře. Pod ukázkou jsou odkazy na skeny obou stránek; u nejsilnějších míst i výřez ze skenu. Výřez ukazuje řádek, na kterém místo začíná; řada slov může pokračovat na dalším řádku, který na výřezu není. U prvních ukázek je pod výřezem ještě týž řádek s popsanými znaky: pod každým znakem rukopisu stojí písmeno, kterým ho zapisuje přepis.\n\n{alphabet}

## Kolik z toho je náhoda

Stejné hledání na textu, kde jsem slova uvnitř každé stránky zamíchala, dá taky „paralely“. Počet míst nad danou váhou, skutečný text / zamíchané stránky:

| váha aspoň | 20 | 22 | 24 | 26 | 28 | 30 |
|---|---|---|---|---|---|---|
| skutečný text | {t20} | {t22} | {t24} | {t26} | {t28} | {t30} |
| zamíchané stránky | {c20} | {c22} | {c24} | {c26} | {c28} | {c30} |

Kolem váhy 20 je víc než polovina míst taková, jaká vyjdou i ze zamíchaného textu, a i nad vahou 28 jich zamíchání dá jedno až šest (záleží na tom, jak se zrovna zamíchá). Čím níž v seznamu, tím míň ukázka znamená.

## Co je na nich vidět

Všechno níže je spočítané v `scripts/todo_parallels.py` (2. 10. 2026) proti třem kontrolám: skutečným textům, textu bez obsahu a zamíchaným stránkám.

- **Paralel je málo.** Stejné hledání na dvaceti skutečných textech stejné délky (herbáře, receptáře, lékařské spisy, kázání, kroniky; latina, řečtina, arabština, čínština a další) dá proti vlastnímu zamíchání dvacetkrát víc míst (nejméně 6,5×); rukopis 1,6×. Platearius má nad vahou 28 míst 717, rukopis 14.
- **Nejsou doslovné.** Ve skutečných textech je mezi shodnými slovy paralely 85–97 % doslova stejných a nejdelší doslovná řada má typicky 13 slov. V rukopisu je doslova stejných 53 % a nejdelší řada má čtyři slova (jediná: `ol shedy qokedy qokeedy` na f75v.47 a f84r.22, z běžných slov; zamíchaný text vyrobí taky jednu). Formule typu „vezmi … po … dej“ tu nejsou.
- **Podoba A nemá nad náhodu žádné,** všechny jsou v B.
- **Drží se ruky a oddílu,** ne archu. Obě místa má u téže ruky 69 % dvojic a v témž oddílu 61 %; na témž archu 14 %. Zamíchané stránky ale dávají totéž, takže to je otisk zásoby slov každé ruky, ne opisování.
- **Nemění se v nich nic zvláštního.** Dvojice podobných slov v paralelách se liší jen začátkem v 11 %, jen koncovkou v 17 %, jen jádrem v 29 % a ve více částech ve 43 %; libovolná dvě podobná slova z textu mají skoro stejné rozdělení. Tvrzení „mění se okraje, střed zůstává“ neplatí.

## Co to znamená

1. **Vracející se fráze jazyka to nejsou.** Skutečný text jakéhokoli druhu jich má desetkrát až stokrát víc a opakuje je doslova.
2. **Opisování s obměnou to není.** Když jsem do zamíchaného textu vložila šedesát okopírovaných řad s jedním až dvěma změněnými slovy, hledání je našlo a každá vážila přes 30. Takových míst má rukopis deset (zamíchaný text jedno až tři), takže okopírovaných řad je v celé knize nejvýš kolem deseti.
3. **Vyrobí je malá zásoba slov sama.** Text bez obsahu z generátoru (`scripts/gen_e.py`) má paralel stejně jako rukopis, stejně málo doslovných a stejně dlouhé řady. Paralely tedy rukopis od postupu bez obsahu neodliší.

Stránka je materiál k prohlížení. Nejvýš prvních deset míst může být něco víc než náhoda a zásoba slov.

## Místa

Prvních {keep} podle váhy.
"""

Word = tuple[str, ...]


def main() -> None:
    tokens = read()
    found = search(tokens)
    rng = random.Random(71)
    by_page = defaultdict(list)
    for t in tokens:
        by_page[t[1]].append(t)
    mixed = []
    for page_tokens in by_page.values():
        words = [t[0] for t in page_tokens]
        rng.shuffle(words)
        mixed += [(w,) + t[1:] for w, t in zip(words, page_tokens)]
    control = search(mixed)

    thresholds = (18, 20, 22, 24, 26, 28, 30)
    counts = {t: (sum(s >= t for s, *_ in found), sum(s >= t for s, *_ in control)) for t in thresholds}
    alphabet = "Přehled znaků a jejich písmen v přepisu:\n\n![znaky rukopisu a jejich písmena v přepisu](../../images/paralely/abeceda.png)" if (CROPS / "abeceda.png").exists() else ""
    out = INTRO.format(keep=KEEP, alphabet=alphabet, **{f"t{t}": n for t, (n, _) in counts.items()}, **{f"c{t}": n for t, (_, n) in counts.items()}).split("\n")
    for score, a, b, pairs in found[:KEEP]:
        out += [f"## {tokens[a][2]} ({describe(tokens[a])}) ↔ {tokens[b][2]} ({describe(tokens[b])}) — váha {score:.0f}", "", "```"]
        top, bottom, marks = [], [], []
        for i, j in pairs:
            x = "".join(tokens[i][0]) if i is not None else ""
            y = "".join(tokens[j][0]) if j is not None else ""
            width = max(len(x), len(y), 1)
            top.append(x.ljust(width))
            bottom.append(y.ljust(width))
            marks.append(("=" if x == y else "~" if x and y else "·").ljust(width))
        out += [" ".join(top), " ".join(marks), " ".join(bottom), "```", ""]
        for token in (tokens[a], tokens[b]):
            if (CROPS / f"{token[2]}.jpg").exists():
                out += [f"![{token[2]}](../../images/paralely/{token[2]}.jpg)", ""]
            if (CROPS / f"{token[2]}_popis.png").exists():
                out += [f"![{token[2]}, znaky s přepisem](../../images/paralely/{token[2]}_popis.png)", ""]
        scans = [f"`data/scans/{token[1]}.jpg`" for token in (tokens[a], tokens[b]) if Path(f"scans/{token[1]}.jpg").exists()]
        if scans:
            out += ["Skeny stránek: " + ", ".join(dict.fromkeys(scans)), ""]
    Path("../docs/gramatika/PARALELY.md").write_text("\n".join(out) + "\n")

    print("\n".join(out[4 : 4 + 6 * 45]))
    print("  passages at or above a weight: " + "; ".join(f"{t}: text {sum(s >= t for s, *_ in found)}, shuffled pages {sum(s >= t for s, *_ in control)}" for t in thresholds))
    same = sum(tokens[a][1] == tokens[b][1] for _, a, b, _ in found[:KEEP])
    print(f"  of the first {KEEP}: both places on one page {same}, on different pages {KEEP - same}")
    crossing = Counter((tokens[a][3], tokens[b][3]) for _, a, b, _ in found[:KEEP])
    print("  sections of the two places: " + ", ".join(f"{SECTIONS.get(x, x)}–{SECTIONS.get(y, y)} {n}" for (x, y), n in crossing.most_common(10)))


def describe(token: tuple) -> str:
    return f"{SECTIONS.get(token[3], token[3])}, ruka {token[4]}"


def search(tokens: list[tuple]) -> list[tuple[float, int, int, list]]:
    counts = Counter(t[0] for t in tokens)
    total = len(tokens)
    info = {w: -math.log2(c / total) for w, c in counts.items()}
    places = defaultdict(list)
    for i, t in enumerate(tokens):
        if 2 <= counts[t[0]] <= SEED_MAX and len(t[0]) >= 3:
            places[t[0]].append(i)

    results = []
    for positions in places.values():
        for x in range(len(positions)):
            for y in range(x + 1, len(positions)):
                a, b = positions[x], positions[y]
                if b - a <= SPAN:
                    continue
                left = window(tokens, a)
                right = window(tokens, b)
                if left[-1] >= right[0]:
                    continue
                score, pairs = align(tokens, left, right, info)
                if sum(i is not None and j is not None for i, j in pairs) >= MIN_MATCHED:
                    results.append((score, pairs[0][0], pairs[0][1], pairs))
    results.sort(key=lambda r: -r[0])
    kept, used = [], set()
    for score, a, b, pairs in results:
        cells = {i for i, _ in pairs if i is not None} | {j for _, j in pairs if j is not None}
        if cells & used:
            continue
        used |= cells
        kept.append((score, a, b, pairs))
    return kept


def window(tokens: list[tuple], center: int) -> list[int]:
    page = tokens[center][1]
    return [i for i in range(max(0, center - SPAN), min(len(tokens), center + SPAN + 1)) if tokens[i][1] == page]


@lru_cache(maxsize=None)
def similarity(a: Word, b: Word) -> float:
    if a == b:
        return 1.0
    distance = edit_distance(a, b) / max(len(a), len(b))
    return 1 - distance if distance <= 1 / 3 + 1e-9 else 0.0


def align(tokens: list[tuple], left: list[int], right: list[int], info: dict[Word, float]) -> tuple[float, list]:
    n, m = len(left), len(right)
    table = [[0.0] * (m + 1) for _ in range(n + 1)]
    move = [[None] * (m + 1) for _ in range(n + 1)]
    best, end = 0.0, (0, 0)
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            a, b = tokens[left[i - 1]][0], tokens[right[j - 1]][0]
            sim = similarity(a, b)
            step = sim * sim * min(info[a], info[b]) if sim else -MISMATCH
            options = ((table[i - 1][j - 1] + step, "d"), (table[i - 1][j] - GAP, "u"), (table[i][j - 1] - GAP, "l"), (0.0, None))
            table[i][j], move[i][j] = max(options, key=lambda o: o[0])
            if table[i][j] > best:
                best, end = table[i][j], (i, j)
    pairs = []
    i, j = end
    while move[i][j]:
        if move[i][j] == "d":
            pairs.append((left[i - 1], right[j - 1]) if similarity(tokens[left[i - 1]][0], tokens[right[j - 1]][0]) else (left[i - 1], None))
            if not similarity(tokens[left[i - 1]][0], tokens[right[j - 1]][0]):
                pairs.append((None, right[j - 1]))
            i, j = i - 1, j - 1
        elif move[i][j] == "u":
            pairs.append((left[i - 1], None))
            i -= 1
        else:
            pairs.append((None, right[j - 1]))
            j -= 1
    pairs.reverse()
    while pairs and None in pairs[0]:
        pairs.pop(0)
    return best, pairs or [(left[0], right[0])]


def read() -> list[tuple[Word, str, str, str, str]]:
    tokens = []
    page = section = hand = None
    for raw in Path("ZL3b-n.txt").read_text(encoding="latin-1").splitlines():
        header = PAGE_HEADER.match(raw)
        if header:
            variables = dict(PAGE_VAR.findall(header.group(2)))
            page, section, hand = header.group(1), variables.get("I", "?"), variables.get("H", "?")
            continue
        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P":
            continue
        for word in tokenize(locus.group(6)):
            glyphs = tuple(GLYPHS.findall(word))
            if glyphs and "?" not in word:
                tokens.append((glyphs, page, f"{locus.group(1)}.{locus.group(2)}", section, hand))
    return tokens


if __name__ == "__main__":
    main()
