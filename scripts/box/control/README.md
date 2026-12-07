# Jak udělat kontrolu: krabička 6, `box.control`

**Každá nová rodina, měření nebo síto dělá kontrolu se zasazeným textem tudy, ne vlastní kostrou.** Rodina dodá jen **míru** (data → čísla) a pro plant **generátor** (otevřený text → šifrový text). Krabička udělá zbytek: plant v režimu rukopisu, negativní stroje v rámci plantu, nuly stejným kódem, rukopis přes `box.sources`, pravidlo verdiktu zapsané předem se sha256, sílu testu a verdikt slovem.

Proč: dvakrát kontrola prošla jen svou konstrukcí. Hrubá síla s3c losovala cizí kusy mimo tabulku a nechala uklouznout stav (FAKTA I199); síto vybralo kept set podle plantů téhož modelu písaře a v rámci plantu propustilo rozházený stroj 9 z 23 (I205). Kostry plantů, nul a negativních kontrol se psaly pokaždé znovu (plant W, K1–K4, NEG/POS/MOVE, RATIO).

- **Zatím jen lokálně.** Balík kódu pro pool nenese podsložku `scripts/box/`; úloha pro pool na `box.control` stát nesmí, dokud runner podsložku neumí (krok 1 návrhu architektury dat).
- Data jen z `box.sources` (rukopis, korpusy); výchozí čtení RemoteFoxovo.

## Co dodáš, co dostaneš

| dodáš | dostaneš |
|---|---|
| `measure(data, rng) -> dict` (nebo dataclass): čísla jedné položky; buď s vlastní nulou a `z`, nebo jen hodnotu a nulu udělá krabička (`value=`, `null_draws=`) | každý řádek změřený stejným kódem: plant, negativní stroje, nuly, rukopis, řádky vedle (rs_hook), dodatečné řádky |
| `generate(plant, rng) -> Written`: co mechanismus rodiny udělá s otevřeným textem (z `plant.plain`, `plant.layout` přes `control.write(...)` s vlastním kodérem, nebo úpravou `plant.base`) | plant ve tvaru rukopisu: latina (a další jazyky) z `box.sources.corpora` na řádcích, odstavcích a stránkách ruky, start švu v podílu φ, ~4 % lokálních chyb písaře, volitelně cizí kusy `F` |
| `Rule`: podmínka verdiktu (`"z >= 3"`), kontroly (`Check`), síla (`Power`), předpověď slovy | hlavička výpisu PŘED měřením: registrace (pravidlo, míra a její sha256, skript a jeho sha256, seed, plant, otisk zdrojů `sources.fingerprint()`: abeceda a sha256 čtecí vrstvy) s sha256 a časem UTC; verdikt jiné pravidlo odmítne; nový kanon nebo čtení = nová registrace, checkpoint staré se neobnoví |
| | tabulka (kandidáti jako medián [min max] přes texty), kontroly pass / FAIL, síla na každé jednotce, **verdikt slovem** |

Verdikty (ve výpisu anglicky): `holds` = platí, `no` = ne, `weak` = slabé, `undecided` = nerozhodnuto, `control failed` = kontrola neprošla.

- **Jednotka** (ruka, sada stránek): `holds`, když podmínka platí; jinak `no` jen tehdy, když test má sílu (`Power`) na té jednotce, jinak `weak`; bez deklarované síly nikdy `no`. NaN = `undecided`.
- **Celkem:** neprošla-li kontrola, `control failed` (slova jednotek se vytisknou, ale nejsou verdikt); jinak slovo jednotek, když se shodují, jinak `undecided`.
- **Síla:** efekt k zachycení E = `share` × medián `effect` referenčního kandidáta (typicky plant); na jednotce s nulovým sd s a prahem t je síla Φ(|E|/s − |t|) a efekt viditelný se silou 0,8 je (|t| + 0,84) · s, vytištěný i jako podíl plantu.

## Šablona nové rodiny

```python
"""Question, measure, null, control (box.control), what merges. Run from data/: PYTHONPATH=../scripts python ../scripts/my_family.py"""
from box import control
from box import sources

HOLDS = "z >= 3"
NEGATIVES = ("garbled", "blind", "noise", "book words")          # stroje, které MAJÍ padnout
RULE = control.Rule(
    holds=HOLDS,
    checks=control.standard_checks(HOLDS, NEGATIVES, nulls=("words",)),   # plant v >= 90 % textů, ostatní v <= 10 %
    power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),   # nula krabičky: null mean, null sd, excess, z
    show=("value", "excess", "z"),
    prediction="plant z >= 3, negatives under, the hands ...",           # předem, slovy
)

def measure(text: control.Written, rng) -> dict:                  # JEDINÁ míra, stejná všude
    return {"value": ...}

def encode(word: tuple[str, ...], place: control.Place) -> tuple[str, ...]:   # mechanismus rodiny: písmena -> jednotky
    return ...

SPEC = control.PlantSpec(language="latin", shape="hand 2")
hands = control.hands()                                           # box.sources, MDL čtení po typu, 10 000 tokenů na ruku
run = control.Control("my_family", RULE, measure, seed=1, spec=SPEC, script=__file__)
print(run.header(sources.banner(*hands.values())))               # NIC se neměří před hlavičkou
book = control.Book.of(hands, run.rng)

def generate(plant: control.Plant, rng) -> control.Written:       # otevřený text -> šifrový text
    return control.write(plant.plain, plant.layout, encode, plant.cipher, book, SPEC, rng)

control.standard(run, SPEC, generate, hands, book, NEGATIVES, ("words",), value="value", null_draws=19, null_kind="pages")
print(run.report())
```

Co udělá `standard()`: pro každý text plant, každý negativní stroj **v rámci plantu** (stejný otevřený text, řádky, start švu a chyby; liší se jen mechanismus), každou nulu plantu, pak každou ruku. Míra porovnávající text s cílem (pásma rukopisu): `target=True` a `measure((text, target), rng)`; krabička pak měří v rámci plantu (cíl = vlastní text plantu, druhý los téhož stroje a písaře) i v rámci rukopisu (cíl = ruka tvaru) a `standard_checks(..., target=True)` vyžaduje pád v obou (I205). Řádky rukopisu pro míru s cílem přidává rodina sama (co stroj píše z jakého textu, je její otázka).

Volnější tok (pořadí podle starého skriptu, vlastní kandidáti): `run.candidate(name, text, data)`, `run.manuscript(unit, data, verdict=True)`, `run.post_hoc(...)`, `run.null(row, null_data, value)`; vzor obě ukázky.

## Části

| co | volání | poznámka |
|---|---|---|
| ruce rukopisu | `control.hands(size=10000, which=("1","2","3"), alphabet=sources.CANON)` | `box.sources.pages` (vrstva noise), čtení typu podle MDL inventáře `cipher_units.segment` přes celou ruku; `sources.RS_HOOK` vedle |
| plant | `control.PlantSpec(...)`, `control.Book.of(hands, rng)`, `control.plants(spec, book, hands, rng)` | plant W: písmeno → jedna z 30 nejčastějších jednotek, start švu z tabulky rukopisu pevně podle poslední jednotky, φ 0,5, chyby 0,04 |
| zápis vlastním kodérem | `control.write(plain, layout, encode, cipher, book, spec, rng)`; `encode(word, place) -> units`, `place.previous / page / paragraph / index` | start švu, lokální chyby a cizí kusy přidá zápis |
| negativní stroje | `control.negative(name, plant, book, spec, rng)`; `control.NEGATIVES` | `base` (plant W bez mechanismu rodiny), `substitution`, `garbled`, `blind`, `noise`, `book words`, `bigram words` |
| nuly | `control.null_text(text, kind, rng)`; `control.NULL_KINDS` | `words`, `words in line`, `words in page`, `units`, `units in text`, `pages` |
| pravidlo | `control.Rule`, `control.Check(name, candidates, "z >= 3", "median" / "every" / "at least 0.9" / "at most 0.1")`, `control.Power` | podmínka `klíč op číslo`, `|klíč|` = absolutní hodnota; `"*"` = všechny řádky kromě dodatečných |
| běh | `control.Control(name, rule, measure, seed, spec, script)`, `.header()`, `.verdict()`, `.report()` | `run.rng` = proud rodiny i krabičky v pořadí volání; `run.side_rng` pro dodatečné řádky (nehnou registrovanými čísly) |
| proudy po jednotce | `control.Control(..., streams="row")`, `run.stream(*části)`, `box.control.streams` (`rng`, `np_rng`, `seed_of`) | každý řádek a jeho nula losují z vlastního proudu odvozeného sha256 ze seedu, druhu, jména a textu řádku: čísla ruky nevisí na rukách změřených před ní ani na pořadí (vzor `page_seed`); vlastní losy rodiny (plant ruky) z `run.stream("plant", d, ruka)`. Režim `row` jde do registrace, výchozí `run` registraci nemění. Baterie analýz bere `row` (30. 10.). Sůl: `with streams.salted(k):` losuje všechno znovu (oba režimy, `salted_seed(seed)` pro přímo osévaný generátor; sůl 0 = registrovaný los beze změny, sůl jde do registrace); baterie tak opakuje kontrolu na hranici (31. 10., `box.result`, Hraniční kontrola) |
| ověření výpisu | `control.verify_header(text)` | přepočte sha256 registrace z hlavičky; upravená hlavička = `ValueError` |

**Chyby písaře jen lokální** (kanon `voynich`, „Písař je člověk bez compute“): v podílu `errors` slov jedna z třetin: špatná jednotka, vynechaná jednotka uvnitř slova (proud jde dál, start dalšího slova se čte z napsaného), špatně vylosovaný start. `error_kind` jiný než `local` = `ValueError`. **Cizí kusy** jen „jak padnou“ (`foreign_draw="any"`); `avoid` = `ValueError` (I199). Rodina částečné šifry musí `foreign` zadat výslovně v pásmu rukopisu, výchozí je 0.

## Co krabička nedělá

- nevybírá míru ani předpověď a nehlídá, že negativní stroje dávají smysl pro tvoji míru: u zákona zkratky mají zákon i texty bez obsahu (ukázka níž), takže tam jediný negativní je nula. Vyber, co má padnout, a napiš to do pravidla;
- nehlídá pořadí výpočtu (rukopis smí být změřen dřív než planty, jako v nočních skriptech); hlídá, že pravidlo je v hlavičce před prvním měřením a že verdikt bere právě to pravidlo;
- nepočítá průběh pro dashboard ani checkpoint; průběh dlouhého běhu hlásí skript sám přes `box.report` (`scripts/box/report/README.md`);
- jeho alternativy `{a|b}` za hlavní podobou slova zatím nečte (stejně jako noční skripty): MDL bere jednu podobu na výskyt.

## Ukázky (regrese nočních výpisů)

| ukázka | co je z rodiny | co z krabičky | sedí |
|---|---|---|---|
| `examples/abbreviation_law.py` | míra (Spearman log četnosti typu × délka, délky permutované mezi typy), délka slova | ruce i s rs_hook, 25 latinských + 18 italských textů z `box.sources.corpora`, POS (každý latinský text z < −3) a NEG (|průměr nuly| ≤ 0,01 všude), síla, verdikt | všechna čísla výpisu `data/abbreviation_law_run.txt`; verdikt `holds` (ruce z −16,1 / −10,7 / −13,6) |
| `examples/page_e_given_skeleton.py` | míra I(počet `e` v jádru; stránka \| slovo bez `e`) s vlastní nulou, generátor nastavení `gallows_e_setting.set_core_e` | ruce, plant W na řádcích ruky 2 (25 latinských textů), K1–K4, síla, verdikt | všechna čísla výpisu `data/page_e_given_skeleton_run.txt`; verdikt `holds` |

```
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.control.examples.abbreviation_law
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.control.examples.page_e_given_skeleton
```

Dodatečně (vedlejší proud, mimo pravidlo): u zákona zkratky mají zákon i plant W (ρ −0,28), `garbled` (−0,29), slova z bigramu jednotek bez obsahu (−0,42) a plant W s jednotkami rozdanými přes text (−0,35); u `page_e` padá `book words` (z −0,1), jak má.

## Soubory

| soubor | co dělá |
|---|---|
| `text.py` | `Written`, `hands()`, `lay_out()` |
| `plant.py` | `PlantSpec`, `Book`, `Cipher`, `plants()`, `write()`, `scribe()` (lokální chyby, cizí kusy), `plain_words()` |
| `negatives.py` | negativní stroje v rámci plantu, `null_text()` |
| `rule.py` | `Condition`, `Check`, `Power`, `Rule`, sha256 registrace, `verify_header()` |
| `run.py` | `Control` (hlavička, řádky, kontroly, síla, verdikt, tabulka), `standard()`, `standard_checks()` |
| `examples/` | dvě noční měření přes krabičku |

Testy: `tests/box/test_control_rule.py` (pravidlo předem nejde přepsat, síla, verdikty), `test_control_plant.py` (jen lokální chyby, plant W bit po bitu jako `word_order_operations`, nuly drží tvar, negativní v rámci plantu), `test_control_standard.py` (plant projde, negativní padnou, slepá míra = `control failed`, oba rámce u míry s cílem), `test_control_examples.py` (integration: obě ukázky na číslech výpisů).

## Vytaženo ve fázi 1b refaktoringu (30. 10. 2026)

| modul | co | odkud |
|---|---|---|
| `information` | `conditional_mi` (I(hodnota; stránka \| slovo)), `conditional_entropy`, `cross_word_correlation` | `page_e_given_skeleton.py` |
| `page_value` | hodnota tokenu jako vlastnost stránky: `Token`, `groups_of`, `options`, nula `deal`, plant `page_plant`, písařské `slips` (`ERRORS`) | `bench_shape_page.py` |
| `null_readings` | nula `permuted` (slova míchaná uvnitř stránky mezi slovy se stejnými okraji), kterou předepisuje skill | `null_readings.py` (archiv) |
| `dealt_values` | nuly „hodnota rozdaná mezi slovy téže skupiny (kmen, tělo) s drženým sousedem“: `Words.of`, `groups` (uvnitř stránky / odstavce / řádku; drží kmen před, kmen za, oba, polohu v řádku, vlastní sloupec jako šev), `dealt`, `turned` (otočené dávky), `shifted_breaks` (posunuté hranice řádku a odstavce), `movable`; každý los nese `moved` | `workbench/b0/2026-12-04_{uprava,retez,fraze,konec,vlozene_o}` (kopie, 4. 12. 2026) |
| `line_nulls` | nuly pro čtečku „slovo = jedna hodnota“: `inner_order` (slova řádku v novém pořadí, první a poslední na místě), `dealt_classes` (třídy rozdané mezi typy slov, velikosti tříd drží; říká, jestli na řezu do tříd něco stojí), `subset_like` (náhodná podmnožina typů se stejným počtem typů a profilem četností jako vybraná; pro síto, které vybírá slova podle rysu) | `tests/box/test_control_line_nulls.py`; 5. 12. 2026 |
| `section_nulls` | nuly pro text rozřezaný na úseky (odstavce, řádky, stránky, bloky f66r), když míra dává úseku vlastní nastavení: `turned` (slova stránky otočená podél jejích úseků o počet slov, který nechá úseky co nejméně stejné; velikosti a místa úseků i pořadí slov drží, pryč je jen to, která slova stojí ve kterém úseku), `purity`, `dealt` (znaky úseků rozdané mezi úseky). Na textu psaném jedním klíčem vyjde `turned` o vlásek pod textem (šev otočení), proto se vedle pořadí čte i odstup od mediánu losů | |
| `seam_shuffle` | nula `seam_shuffle` (drží šev: slova míchaná uvnitř stránky se stejným prvním a posledním glyfem) | `order_beyond_seam.py` (archiv) |

Příklad: `from box.control.seam_shuffle import seam_shuffle; null = seam_shuffle(pages, random.Random(seed))`.
