---
name: voynich
description: Jak pracovat s repem lets_crack_voynich, když chceš zkusit vlastní hypotézu o Voynichově rukopisu. Obsahuje cíl projektu, jak se čte rukopis (abeceda kola), kolo f57v, standardní komponenty (box.sources, box.wheel, VM2, krátké programy, box.battery), pravidla měření a kontrolu se zasazeným textem, kde je změřené, jak zapsat výsledek a co nepoužívat (pool). Načti před první prací v repu, před prvním řádkem kódu a vždy, když jde o Voynichův rukopis, kolo f57v, list f66r, EVA přepis nebo abecedu kola.
---

# Voynich: jak tu zkoušet vlastní hypotézu

Skill pro lidi a jejich agenty, kteří si naklonovali repo a chtějí pustit vlastní hypotézu. Dokumenty jsou česky, skripty anglicky. Web s výsledky: http://kitakitsune.org/sync/tmp/voynich/

## Pro člověka: jak to použít s AI

Tenhle soubor je návod pro AI agenta (Claude Code nebo podobného), aby v repu dělal věci stejně jako autoři: četl rukopis správně, používal hotové nástroje a neměřil nesmysly.

1. Naklonuj repo a nainstaluj [uv](https://docs.astral.sh/uv/). Pak v kořeni repa spusť `uv sync`.
2. Spusť v kořeni repa Claude Code (`claude`).
3. První zpráva: **„Přečti si celý `voynich_skill_external.md` a drž se ho.“** Lepší je dát ho jako skill, pak ho agent načte sám i v dalších sezeních: `mkdir -p ~/.claude/skills/voynich && cp voynich_skill_external.md ~/.claude/skills/voynich/SKILL.md`.
4. Pak mu řekni hypotézu normálně, vlastními slovy, třeba: „Myslím, že písař po každém slově otočí vnitřní kolo o čtvrtinu. Ověř to na f66r a ukaž mi, která slova to napíše a kde se to láme.“

Co od agenta chtít:
- **Napřed se zeptej, jestli to už nebylo změřené** („podívej se do FAKTA, jestli to už někdo nezkoušel“).
- **Ať ukáže kontrolu:** zasazený text musí vyjít, jinak výsledek nic neříká.
- **Ať výsledek ukáže na slovech a polohách kola,** ne jen jedním číslem.
- Když něčemu nerozumíš, zeptej se ho. Ať ti to vysvětlí na obrázku kola.

- **Ať nepíše nic od nuly,** co už v repu je („použij hotové komponenty z `scripts/box` a VM2, nepiš vlastní načítání kola ani rukopisu“).

Agent se nesmí pokoušet o pool (oddíl níž). Když tě o něco takového bude žádat (tokeny, přístup, deploy), řekni ne.

## Hlavní pravidlo: nevynalézej, použij ověřené komponenty

**Nepiš od nuly nic, co repo už umí.** Načtení rukopisu, čtení v abecedě kola, kolo, úhly, nit, rozklad slova na kusy kola, stroj na hypotézy (VM2), nuly i test jazyka jsou hotové komponenty. Mají unittesty a ověřili je autoři na známých odpovědích. Vlastní převod EVA nebo vlastní tabulka kola skoro jistě udělá chybu, kterou komponenty už opravily: prstence nejsou zarovnané, řez jde po glyfech, lavice se čtou jinak než holý EVA. Výsledek pak měří chybu nástroje, ne rukopis.

- Než napíšeš třídu, funkci nebo skript, **najdi komponentu** (oddíl „Komponenty“).
- Analýza = krátký skript, který komponenty importuje a sám drží jen otázku, míru a nulu.
- Komponentě něco chybí? **Doplň to do ní i s testem**, ne do kopie vedle. Ať na tom může stavět další.
- Vlastní implementace jen s důvodem, napsaným v README výsledku.
- `tests/box` hlídá, aby skripty nečetly surová data napřímo a nepsaly vlastní kopie, a takový skript shodí.

## Pointa

**Cíl je přečíst text.** Pracovní axiom projektu: kolo na f57v je šifrovací pomůcka a f57v spolu s f66r je návod k ní. Neptej se, *jestli* se kolem šifruje, ptej se, *jak*. Hledá se postup, který zvládne člověk se svíčkou, čtenář se stejným kolem ho přečte jednoznačně a vysvětlí každý znak textu bez výplně.

- **Metoda je reverse engineering po krocích zpátky.** Šifrový text je výstup posledního kroku. Hledá se pravidlo, podle kterého písař bral místa kola. Musí beze změny platit i o řádek níž, ne jen tam, kde se našlo. Kroků bude víc a každý vysvětlí kus. Rozklad slova musí plynout z pravidla, ne se vybírat po slově.
- **Ukázka, ne statistika.** Výsledek ukaž na skutečných slovech a polohách kola, třeba „kolo nastavené takhle, nit odřízne tohle, písař opíše tohle“. Měř jen to, co zúží prostor nebo něco přečte. Pokrytí je nutná podmínka, ne důkaz.
- **Anomálie je vodítko.** Místo, kde šifra dělá něco divného, je stopa. Vyvrátit hypotézu nestačí: z toho, co nesedí, udělej novou a zkus ji na jiném kusu textu.
- **Pravidla jsou lidská.** Spíš po čtvrtinách a půlkách nebo „znak nad tím / pod tím“ než o 32° a jindy o 84°. Písař má na znak pár operací.
- **Drift** je stav, kdy tvůj krok neodpovídá na otázku „jak tohle přiblíží přečtení textu nebo pochopení, jak písař kolo používá?“. Typicky jde o kalibraci měřidla, statistiku, kterou nikdo nechtěl, nebo přeměřování vyřešeného. Než to začneš dělat, grepni FAKTA (oddíl „Co je změřené“).

## Než začneš: podívej se na kolo

Na kolo se dívej, ne o něm jen čti. Na obrázku se přemýšlí líp.

- `images/teorie/f57v_kolo_sken_s_prepisem.jpg`: sken kola s přepisem nad každou položkou. Čte se po směru hodin, začátek je vlevo nahoře u slova `dairal` vně kruhu.
- `images/teorie/f57v_strips_q1.jpg` až `q4.jpg`: kolo rozvinuté po úhlu, sloupec je paprsek, nula je 308,55°.
- `images/teorie/f66r_kresba_dole.jpg`: spodek f66r se dvěma kruhy a válcem, podle autora rozložený nákres dvou kotoučů.
- Plná analýza kola: `remotefox/remotefox_analyza_kola.md`, velká, čti po oddílech. Úvod do projektu: `UVOD.md` a `README.md`.

**Co na kole stojí, zvenku dovnitř:**
- **Prstenec 1:** 51 položek, slova a skupiny značek. Jediné `q` na kole je `qokar`.
- **Prstenec 2:** řada sedmnácti čtyřikrát dokola, `o l d r v x k m f/p 169v t s? 170 171 y e 172`. Kopie se liší jen 9. místem (`f f p p`), jedna kopie je jeden kvadrant.
- **Prstenec 3:** 31 položek.
- **Prstenec 4:** 36 položek, hlavně znaky řady.
- **Střed:** osm nápisů.

Pracovní model otáčení: prstence 1 a 2 stojí, prstence 3 a 4 se točí spolu (disky `12|34`).

Místa řady se v textu počítají od 1 (`o` = 1), v kódu od 0. Kolo jako tabulku vypíše `python -m box.sources wheel rings`. Co protne nit přes místo řady, ukáže `python -m box.wheel.geometry_vm pointer <místo>`.

## Kanon: jak se čte rukopis

Platí před jakýmkoli kódem. Kód, který čte holý EVA přepis, měří něco jiného než zbytek projektu. Plné znění je v `remotefox/remotefox_abeceda.md`.

1. **Slovo rukopisu se skládá z kroků kola.** Kolo vydává položky a znaky krok po kroku, slovo vzniká jejich řazením. Nežádej, aby část slova byla celá jedna položka.
2. **Rukopis se čte v abecedě kola, nikdy jako holý EVA:**
   - `ch` a `sh` jsou znaky kola;
   - lavice s vysokým znakem (`ckh`, `cth`, `cph`, `cfh`) na kole není, je to `e` + znak + `e`;
   - rodina `a` (`aiin`, `ain`, `ar`, `al`, `am`, `air`) je jeden znak;
   - `g` = `m`, holé `h` = `e`, `b` = `in`, `u` = `an`.

   Alternativy se berou po výskytu: slovo dostane čtení, které kolo složí, ne jedno pevné čtení na celou knihu.
3. **`k` a `t` se neslučují**, jsou to různá místa řady. `p`/`f` je otevřené, výchozí je bez sloučení.
4. **Vzácná písmena přepisu ZL jsou opatrnost přepisovatele, ne znaky:** `j` → `d`, `I` → `c`-tah místa 16, holé `c` → `e` nebo načatá lavice.
5. **Buňka klíče je znak, ne položka.** Každý znak řady stojí na kole aspoň pětkrát a všechny jeho výskyty nesou totéž písmeno. Homofony jsou v kole zabudované.
6. **`r` a `s` jsou dvě písmena, ale ZL je často plete.** Kde na nich výsledek stojí, uveď ho i s `canon_alphabet.unit_readings(rs_hook=True)`.

Tohle všechno dělá `box.sources`. Čti rukopis přes něj a nepiš vlastní převod.

## Axiomy

- **Text nese obsah, kolo je pomůcka, ne generátor.**
- **Směr příčiny:** rukopis = šifra(otevřený text, nastavení kola, postup). Kolo vytváří slova knihy a kniha nese otisk kola, nikdy obráceně. Vzor v textu je stopa nastavení kola a otevřeného textu, ne „stránka nastavuje“ ani „písař volí“.
- **Písař do šifrového textu nic nepřidává.** Každý znak je výstup postupu s kolem, výplň neexistuje.
- **Písař je člověk bez počítače:** málo kroků na znak, malé otočení, rozpoznatelné kusy. Chyby jsou jen lokální, chybný kus, nikdy rozhozený stav pro zbytek řádku. Čistě zapsaný vzácný tvar není chyba písaře, je to chyba teorie.
- **Slova na sebe nenavazují, šifra to smazala.** Neměř návaznost slov ani klíč v četnostech slov.
- **Šev (konec slova → začátek dalšího) je otisk stavu kola.** Tabulka švu je hotová v `box.language.seam_table`, nepočítej ji znovu.

## Jak pouštět

Potřebuješ [uv](https://docs.astral.sh/uv/). Skripty se pouštějí z `data/`:

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/<skript>.py > results/$(date +%F)_<jmeno>/<jmeno>_run.txt
```

Složku výsledku nejdřív založ přes `mkdir -p`. Moduly se pouštějí stejně: `PYTHONPATH=../scripts uv run --project .. python -m vm2 …`. C jádro VM2 je v repu sestavené (`scripts/vm2/vm2_lib.py`). Po změně `vm2.c` ho přestav: `python -m vm2 build`.

Testy pouštěj jen pro moduly, na které jsi sáhl, a vždy s tvrdým timeoutem, protože celá sada je velká:

```
timeout -s KILL 300 uv run pytest -q tests/box tests/<tvoje>.py
```

**Paměť:** nic nenačítej celé, ani všechny checkpointy, ani velké seznamy. Pracuj po kusech. Dlouhý výpočet rozsekej na díly.

## Pool nepoužívat

V repu je distribuovaný pool, který autoři používají pro hrubou sílu: `scripts/lamac_api.py`, `lamac_queue.py`, `try`, `deploy`, job soubory `data/*_jobs.txt` a `box.job`. **Nic z toho nevolej.** Je to provoz autorů, bez přístupu stejně nefunguje a kód pro něj nepotřebuješ. Všechno pouštěj lokálně. `box.report.Progress` bez poolu jen tiskne průběh na stderr, ten klidně používej.

## Komponenty: napřed hledej, pak programuj

Jak najít, co už existuje:

1. Tabulka „Co chci → co zavolat“ v `scripts/box/sources/README.md`.
2. `grep -n <téma> scripts/INDEX.md`, kde je každý skript s popisem.
3. `grep -n <téma> docs/fakta/fakta.toml`, jestli to už někdo neměřil.
4. Co komponentě chybí, doplň do ní i s testem.

Tabulka kola po úhlech postavená mimo komponenty nefunguje: prstence nejsou zarovnané a řez jde po glyfech, ne po položkách.

### Data a kolo

| chci | kde |
|---|---|
| rukopis, stránku, slova se všemi čteními | `box.sources.pages()`, `page("f66r")`, `words(page=…)`, `word.readings()`; f66r: `box.sources.f66r`; odkud co je: `python -m box.sources where` |
| oddělovač před slovem, nejisté mezery | `word.before`, `box.sources.divisions(line)`, `box.sources.joined(words)` |
| položky prstenců 1–4, řada (68 míst) | `box.sources.wheel.rings()`, `items(k)`, `row()` |
| úhel každého glyfu | `box.sources.wheel.glyphs(k)`; prstence jako pole po 0,1° `box.wheel.angle_rings.load()` |
| co čára protne a vyřízne | `box.wheel.cut` (`cross`, `Rule`, `pieces`); přehled ve `scripts/box/wheel/README.md` |
| co leží pod nití nebo pravítkem | `python -m box.wheel ruler <θ> [--discs "1\|2\|34"] [--turn 1=5.3]`, `thread <θ>` |
| kde jedna čára složí slovo | `python -m box.wheel word <slovo> --most 3 [--thread]` |
| rozklad slova na kusy kola (obálka) | `box.wheel.envelope.decompose(word)` |
| zobáčky, zamíření, natočení, běhy značek | `box.wheel.geometry_vm` |
| úhel jako lidské nastavení („zobáček na znak“) | `box.wheel.thread.point_at(ring, úhel)`, `row_place_named("170 q4")` |
| značka jako nůž mezi disky, disk nastavený značkou | `box.wheel.knife`, `box.wheel.dialing` |
| všechny způsoby, jak kolo o třech discích napíše slovo | `box.wheel.ways` |
| tabulka švu | `box.language.seam_table` |

`data/f57v_prstence.tsv` je surová tabulka bez oprav čtení kola. Needituj ji a nečti ji napřímo, opravené čtení dává jen `box.sources.wheel`.

### VM2 (`scripts/vm2/`, C jádro, README tamtéž)

Stroj na ověřování hypotéz a hrubou sílu. Hypotéza je program, ne nový skript. Model písaře, ze kterého VM vychází, je v `docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md`, oddíly „Požadavky 1. 11.“ a „Požadavky 2. 11.“.

| chci | kde |
|---|---|
| napsat hypotézu jako program | text `.vm2`, vzor `scripts/vm2/examples/program0.vm2`; `vm2.asm.parse`, `asm.compile_program` |
| číst zpátky, psát dopředu | `vm2.core.sections`, `core.decode`, `core.forward` |
| zasazený text a nula | `vm2/check.py` |
| program na stránkách proti nule | `python -m vm2 program0 --pages f66r,f58r --gap bench+next [--trace t.jsonl]` |
| krok po kroku, co VM dělá | `--trace` (JSONL: písmeno, pohled, úhel čáry, kus z kola, stav) |
| poslední krok písaře (vnější vrstva) | `vm2.outer`, vzor `scripts/vm2/examples/two_pieces.vm2`, `python -m vm2 outer --file P --pages f66r …` |

### Krátké programy (`scripts/bruteforcers/short_programs/`)

| chci | kde |
|---|---|
| program o 1 až 3 krocích písaře | `steps.py`: `INPUTS`, `STEPS`, `OUTPUTS`; `Composer.codebook` |
| kolik slov stránky program napíše | `reading.Coverage(…).per_setting(book)` |
| nuly | `reading.py`: `dealt_words`, `dealt_pieces`, `positional_dealt` |
| stav kola jako operace (otočení, zamíření, autoklíč) | `wheel_rules.py` |
| síto dopředu bez klíče | `forward_sieve.py` |
| další rodiny | `ei_step.py`, `instructions.py`, `word_grammar.py`, `two_turns.py`, `spans.py`, `bench_sieve.py` |

### Test jazyka: `box.battery`

Čtení pozpátku dá na každé slovo posloupnost míst řady. `box.battery.decrypt` se ptá, jestli je za tím evropský jazyk: jazyky ve 17 třídách, volná záměna na latinku, slovník. Každý stupeň porovnává proti nule počítané stejným kódem. Popis je v `scripts/box/battery/README.md`.

### Zasazený text: `box.control`

Kontrola pro novou rodinu programů, popsaná ve `scripts/box/control/README.md`.

## Jak napsat analýzu

Analýza je krátký skript, který komponenty **importuje** a sám drží jen otázku, míru a nulu. Postup:

1. **Otázka jednou větou** a předpověď: co vyjde, když hypotéza platí, a co, když ne.
2. **Najdi komponenty** (oddíl výš) a FAKTA k tématu. Když komponentě něco chybí, doplň to do ní i s testem.
3. **Míra a nula stejným kódem.** Nula zachová všechno známé (délky slov, stránku, šev) a rozbije jen to, na co se ptáš.
4. **Kontrola:** text zasazený tvou hypotézou (`vm2/check.py`, `short_programs/plant.py`, `box.control`) musí měrou projít a zamíchaný text ne. Teprve potom rukopis.
5. **Výpis:** zdroj textu, číslo, nula, a hlavně ukázka na slovech a polohách kola.
6. Výsledek zapiš (oddíl „Jak zapsat výsledek“).

Kostra (běží asi 2 s, ověřeno):

```python
"""
Question: do the words of a page fall apart into fewer pieces of the wheel than the same letters dealt among the words?

Measure: the mean of the fewest pieces of the wheel per word (box.wheel.envelope), over the words that decompose.
Null: the letters of the page dealt anew among its words, word lengths kept, the same code.
Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/<this>.py --page f66r
"""

import argparse
import random
import statistics

from box import sources
from box.wheel import envelope


def fewest(spelling: str) -> int | None:
    found = [n for v in envelope.decompose_spellings((spelling,)) if (n := v.fewest()) is not None]
    return min(found) if found else None


def measure(spellings: list[str]) -> tuple[float, int]:
    sizes = [n for s in spellings if (n := fewest(s)) is not None]
    return statistics.mean(sizes), len(sizes)


def dealt(spellings: list[str], rng: random.Random) -> list[str]:
    letters = [c for s in spellings for c in s]
    rng.shuffle(letters)
    out, at = [], 0
    for s in spellings:
        out.append("".join(letters[at : at + len(s)]))
        at += len(s)
    return out


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--page", default="f66r")
    parser.add_argument("--draws", type=int, default=200)
    args = parser.parse_args()

    words = sources.words(page=args.page)
    print(f"source: {words[0].source.name} ({words[0].source.reading}), {len(words)} words")
    spellings = [w.written for w in words]
    value, count = measure(spellings)
    rng = random.Random(1)
    nulls = [measure(dealt(spellings, rng))[0] for _ in range(args.draws)]
    print(f"manuscript: {value:.3f} pieces per word over {count} decomposable words")
    print(f"null: median {statistics.median(nulls):.3f}, as low or lower {sum(n <= value for n in nulls)} of {args.draws}")
    for w in words[:5]:
        print(f"  {w.written:12} fewest pieces {fewest(w.written)}")


if __name__ == "__main__":
    main()
```

Na f66r to vypíše 2,18 kusu na slovo proti nule 3,74. **Tahle nula je ale schválně slabá:** rozdaná písmena rozbijí stavbu slov, takže ji porazí každý text, který nějakou stavbu slov má, i bez kola. Je to „tuhý vnitřek slov“, ne důkaz o kole. Skutečná analýza potřebuje nulu, která stavbu slov drží (`reading.dealt_pieces`, `positional_dealt`, slova přeházená celá), a kontrolu se zasazeným textem. Chyba „nula je moc slabá, takže všechno vyjde“ je nejčastější past projektu.

## Pravidla měření

- **Kontrola musí projít, jinak čísla nic neříkají.** Má tři kroky: zasazený text, zamíchaný text, rukopis. Předpověď zapiš do výpisu před během na rukopisu.
- **Zasazený text ve tvaru rukopisu:** délky slov z rukopisu, otevřený text jde přes hranice slov, bez výplně a bez chyb písaře. Zasazený text musí vyjít první, zřetelně nad ostatními, a zamíchaný text nesmí vyhrát. Když neprojde, opravuje se nástroj; o rukopisu to nic neříká.
- **Verdikt je zisk rukopisu nad nulou spočítanou stejným kódem.** Silnější hledání najde i hlubší nesmysl. Záporný výsledek bez prošlé kontroly je „slabé“, ne „vyloučeno“.
- **Nula musí držet, co je známé:** šev, stránku, délky slov. Pro kandidáta jsou nuly `dealt` (místa rozdaná mezi slova) a `words` (slova přeházená celá). Jen nad `words` se ukáže otevřený text, který běží přes slova. Vysoké skóre nad `dealt` umí i tuhý vnitřek slov.
- **Kandidát z velké rodiny je odlehlá hodnota proti celé rodině** (z přes medián a MAD, s počtem programů), ne „prošel pevným prahem“. Nejlepší z tisíců projde vždycky. Ověř ho jinými losy a zamícháním.
- **Počítej různé programy, ne záznamy.**
- Kde existuje čtení stránky od autora (`remotefox/cteni/*.txt`), `box.sources` ho bere jako výchozí. Jinak je zdrojem ZL. Zdroj textu uveď.

## Co je změřené

- FAKTA: `docs/fakta/fakta.toml` (grep podle slova), čitelně `docs/FAKTA.md`. Značky: ✔ platí, ⚠ slabé / kandidát, ✖ ne.
- Výsledky: `data/results/<datum>_<jméno>/README.md`, katalog v `data/results/README.md`, přehled pokusů v `docs/POKUSY.md`.
- Teorie a úkoly: `docs/teorie/teorie.toml`, `docs/todo/todo.toml`, `TODO.md`.
- Žvatlání, tedy sousední slova lišící se počtem `e` nebo `i`, je změřené, neměř ho znovu: I213, I224, I225, I265, I269, I274, I278, I283.
- Výsledky se starou VM (před VM2) se neberou jako platné.

## Jak zapsat výsledek

1. Skript do `scripts/`, celý anglicky (identifikátory, docstringy, výpisy). Docstring říká otázku, míru, nulu, kontrolu a „Run from data/: …“. Přidej řádek do `scripts/INDEX.md` a test do `tests/`.
2. Výstup do `data/results/<datum>_<jméno>/<jméno>_run.txt`.
3. `README.md` ve složce výsledku, česky:
   - co to říká lidsky a verdikt slovem (platí / slabé / ne / nerozhodnuto);
   - kontrolu;
   - meze;
   - **přesný příkaz ke každému výpisu**.

   **Žádné číslo, které není ve výpisu.**
4. Když to chceš poslat autorům, pošli fork nebo pull request s výsledkem. Do FAKTA a `remotefox/` nepiš, to zapisují autoři.

## Kód a git

- Data ber jen z `box.sources`. Skript, který otevře surový zdroj napřímo (ZL, `remotefox/cteni`, `f57v_prstence.tsv`), shodí testy v `tests/box`.
- `remotefox/` je jmenný prostor autora: jeho hypotézy a čtení neměň.
- Změna čtecí vrstvy (`box/sources`, `corpus.py`) mění otisk čtení. Starší checkpointy se pak nenačtou, a je to záměr.
- Ve výpisech nejmenuj stroje, jen architekturu (x86, aarch64). Cenu uváděj v jádro-hodinách.
