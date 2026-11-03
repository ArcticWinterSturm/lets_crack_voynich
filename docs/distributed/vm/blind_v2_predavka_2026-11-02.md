# Předávka blind_v2, 2. 11. 2026 (noc)

Stav práce agentky blind_v2. Zadání se nepřepisuje: platí oddíly „Požadavky 2. 11. 2026“, „Reprezentace kola a programu“, „Co nedělat“ a „Pořadí stavby a nasazení“ v `docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md`. Tady je jen stav.

Worktree `/home/bystrousak/.cache/voynich_worktrees/blind_v2`, větev `blind_v2` (přenesená na main 3be46283, pak jen moje commity). Nic nepushnuto, nic nezařazeno.

## Stav dál (druhá agentka, 2. 11. ráno)

Kód: `scripts/bruteforcers/short_programs/` `steps.py` (+ krok `thread`, posuny přes disk), `reading.py` (plochý model, svět z kódové knihy, nuly), `straighten.py` (rovnák + nastavení + čtení střídavě), `scoring.py` (záznam úlohy, nuly `dealt` a `atoms`, `gain_order`), `plant.py`, `gate.py` (brána, výpis `data/results/2026-11-02_short_programs/gate_run.txt`), `short_programs.py` (`list` / `run` / `jobs`), `short_programs_floor.py`; `scripts/short_programs_w1.json` = 1 388 programů (218 i přísně).

Co se ukázalo a mění návrh:
- **Plochý model nastavení neurčí.** Jiné nastavení je jen jiná záměna kus → znak, rovnák ji pohltí; rozhoduje jen společná záměna přes odstavce. Proto nastavení vybírá až rovnák (Viterbi pod `φ`, nastavení jako volný stav).
- **Volba pořadím láme cíl řešiče** (syntetika, 3 kolize: pravý klíč −4,05, nalezený −3,82 bitu na písmeno). Výchozí čtení je proto `--ties language`, `order` zůstává přepínač (ot. 7).
- Zisk po písmenu proti nule z atomů nestačí (špatný program +0,79). Hlavní míra `gain_order` = bity cesty přes stránku proti **týmž kusům rozdaným mezi přečtená slova**.
- Plant musí mít různá natočení (`table_distance`); tři zobáčky na totéž natočení jsou jedna záměna a brána by prošla i s vypnutým krokem.

- Nula `words` (přečtená slova rozdaná celá): zisk nad kusy je na f58r vnitřní řád slov (`q1+below+sign` +548 nad kusy, +2 nad slovy). Kandidát potřebuje obojí.

Brána prošla (`data/results/2026-11-02_short_programs/`). Job soubory `data/short_programs_w1_jobs.txt` (45 řádků, jeden kvadrant) a `data/short_programs_w1any_jobs.txt` (56, `any`, bez prokázané síly). Nic nezařazeno, nic nepushnuto. Zbývá: rozhodnutí o zařazení, deploy, ověřovací `try`, vlna, floor.

## Hotové a otestované

| co | soubory | commit | testy | čísla |
|---|---|---|---|---|
| jeho `_` v závorkách jako přepínač čtení | `scripts/page_readings.py` (`load(..., unsure=)`, `UNSURE`), `scripts/box/sources/manuscript.py` (`pages/page(unsure=)`, poznámka zdroje při `wildcard`) | 01b62b91, 34f4efb3 | `tests/test_page_readings.py::test_an_underscore_in_braces_on_his_page_defined_or_wildcard` (f58r.4, f58r.24, f85r1.12) | `defined` (výchozí): f58r.4 `sholalaim`, f58r.24 `takain taelain taolain`, f85r1.12 `aim`; `wildcard`: každé `_` v alternativě = `?`, nic nebo `??` (0 až 2 jednotky); v šablonách ZL `_` dál jeden nepřečtený glyf |
| důsledky změny čtecí vrstvy | `tests/box/wheel/test_envelope.py` (katalog 4 300 → 4 286 variant), `scripts/f58r_blind_languages.json` přestavěný (otisk) | f61c7fb4 | `tests/box`, `test_lang_power.py`, `test_f58r_blind.py` zelené | |
| dešifrovací baterie | `scripts/box/battery/` (`decrypt.py`, `models.py`, `README.md`, `data/languages17.json` 3,1 MB, `data/latin.json` 0,5 MB) | 2d9ee0e0 | `tests/box/battery/test_decrypt.py` (6) | zasazená latina 500 písmen záměnou: řešič vrací 1,00 písmen (4 semena), C z 9,9 až 34, d2 0,80 proti 0,21, E 0,90 proti 0,45; šum nic; README baterie má tabulku testů a časy |
| kolo jako pole podle úhlu | `scripts/box/wheel/angle_rings.py`, `scripts/box/wheel/data/angle_rings.json` (81 kB, otisk 682686ea56d8) | 2c51b576 | `tests/box/wheel/test_angle_rings.py` (3) | 3 600 buněk na prstenec; mezera v buňkách 0,280 / 0,386 / 0,278 / 0,327 (prstence 1 až 4); všechny položky v poli; zmizet můžou jen mezery užší než buňka (nejužší: prstenec 4 0,05°, prstenec 2 položky na sebe navazují); znak pod nití shodný s přesnou geometrií v 0,983 / 1,000 / 0,994 / 0,998 mimo okraje |
| kroky písaře a skládání programů (WIP) | `scripts/bruteforcers/short_programs/steps.py` | 5678a03a | `tests/bruteforcers/test_short_programs.py` (3; krok „pod“ z řady proti tabulce vrstvy 1 téhož zobáčku: shoda > 0,99) | viz níž |

Baterie, klíčové poznatky:
- Řešič záměny bez členu kanálu homofonů (log₂ P(místo | písmeno) = −log₂ počtu míst na písmeno) slije všech 17 míst do `e t s r a` a skóre má vyšší než pravý klíč (−3,14 proti −3,41 bitu na písmeno). S ním vrací pravý klíč.
- Jazyk podle holého poměru vybere malý ostrý model (piedmontština), podle z proti nulám latinu; z jazyka potřebuje ~40 nul (6 nestačilo, vyhrála navarrština). V baterii `LANGUAGE_NULLS = 40`.
- d3 (počty opakování) je 1,00 na plantu i na šumu: nerozlišuje.
- black a ruff na tomhle stroji nejsou (`~/voynich_venv` je nemá), nové soubory jimi neprošly.

Programy (`steps.py`), čísla ze skládání:
- Nastavení na odstavec: řez 0 (`1234`, jak nakresleno) 1, řez 2 (`12|34`, zobáčky prstenců 3 a 4: `v` r4:1, `v` r3:30, `vo` r3:20) 3 × 68 míst řady, řez 3 (`123|4`, `v` r4:1) 68; celkem 273.
- Vstup `q1` až `q4` nebo `any` (kvadrant volí písař); kroky `below above opposite next2 prev2 next4 prev4 find1 find3 find4 bench2` (bench2 jen poslední); výstup `item`, `sign`, `run`. 18 315 programů délky 1 až 3.
- Skládání 1,6 ms na program (všech 18 315 za 30 s, špička 317 MB).
- Po sloučení (stejná kódová kniha [nastavení, 17, volby]) podle pravidla mezery:

| délka | programů | pravidlo `setting` (nastavení, kde některé písmeno padne do mezery, neplatí) | pravidlo `letter` (jen to písmeno se pod tím nastavením nedá napsat; nastavení platí při ≥ 12 písmenech) |
|---|---|---|---|
| 1 | 165 | 11 (bez nastavení 108, identita 45, stejná tabulka 1) | 56 (bez nastavení 48, identita 60, stejná 1) |
| 2 | 1 650 | 53 (1 419 / 135 / 43) | 231 (885 / 260 / 274) |
| 3 | 16 500 | 103 (15 655 / 405 / 337) | 700 (12 233 / 1 180 / 2 387) |

Identita = program píše znak řady sám (písmeno otevřeně; `f`/`p` řady jako jeden).

## Rozdělané

**Čtení kódové knihy jádrem VM2** (prototyp jen ve scratchpadu, proto tady): svět s jedním pohledem druhu 1 (mřížka), `view_a` = počet nastavení, `view_b` = 17 × volby, `cell_col` = kódová kniha zploštěná [nastavení, písmeno, volba] (−1 = nic), jádra = vesmír kusů (94). Program:

```
reg T state 273        ; nastavení odstavce jako stav
segment:  CHOOSE T, 273 ; Viterbi ho vybere na začátku úseku (odstavce)
letter:   CHOOSE c, NCH ; kvadrant u vstupu any
          ADD q, c, letter, #NCH, 0
          READ ZERO, T, q
```

`asm.compile_program(p, budget=4096)`, `core.sections(m, lattice, text, "best")`, úsek = odstavec. Mřížka: šablonový svět se všemi jádry vesmíru, `lattices.build([lattices.chains_of(w, bench_units=True) ...], template, pieces="world")` (f58r: 41 řádků, W 15 kB). Ověřeno na `any+below+item` pod latinskou mřížkou: nejlepší hodnoty odstavců (−4 594,26 / −3 198,43 / −4 896,53) a vybraná nastavení (7, 109, 8) bit po bitu shodné se smyčkou přes `T` jako díru; 0,8 s na stránku proti 1,09 s. Jedna tabulka na program, natočení jako volný počáteční stav.

**Nehotové** (v pořadí zadání): nula (rozdané atomy odstavce nad řetězy obálky; logika jako `f58r_blind.paragraph.null_page`), mřížka s plochým modelem písmen (zadání: žádná abeceda v hledání), proud glyfů do baterie, řazení, kulatá cesta (brána), plant, floor, job soubor, `try`, `rodiny.toml`, prefix v `lamac_queue.py`, `scripts/INDEX.md`, README výsledku.

## Zahozené a proč

- Lamač nad surovými instrukcemi (MOV ADD … po délkách): RemoteFox to opravil, program jsou kroky písaře.
- Čtení se 34 polohami abecedy (start × směr) pod společným modelem 17 tříd uvnitř hledání: zadání „Co nedělat“; abeceda od startu zůstává jen jako reference v testu A baterie.
- Skládání přes přesnou geometrii (`cross_angles` na každý krok): nahrazeno polem podle úhlu podle zadání (rozdíl jen na okrajích do 0,1°).
- První řešič (náhodné tahy, Metropolis): slévání znaků; nahrazený souřadnicovým výstupem (všech 23 písmen pro jedno místo naráz) s poruchami a restarty plus kanál homofonů.
- „Je v lavici“ jako znak uvnitř položky: kolo žádnou položku s lavicí nemá (žádné `c?h`), proto `bench2` = výjimka vrstvy 4 (zásah do mezery → znak řady pod nití do lavice `[X]`, slovo jen u šibenic).

## Co z dosavadního kódu vzít

- Ano: `vm2.core` (`sections`, `CHOOSE` v SEGMENT pro nastavení jako stav, `forward` pro plant), `vm2.lattices` (`build(pieces="world")`, `chains_of(bench_units=True)`, `chain_of_units`), `box.battery`, `box.wheel.angle_rings`, `box.wheel.geometry_vm` (nastavení a test proti vrstvě 1), `box.control.streams`, myšlenka nuly z `f58r_blind.paragraph.null_page`, z po jazycích přes rodinu z `f58r_blind_floor.Table.report`.
- Ne: `f58r_blind.search` a `readings` (profil legacy, stará `Machine`, abeceda od startu v hledání), `vm2.program0` přepínače (jiná reprezentace), `f58r_blind.languages` (baterie má vlastní modely s trigramem; balík f58r_blind zůstává pro staré skripty).

## Změřené ceny (jedno jádro x86, f58r = 373 slov)

| co | čas |
|---|---|
| skládání programu (kódová kniha 273 × 17 × volby) | 1,6 ms |
| čtení kódové knihy, nastavení jako stav, jedna stránka | 0,8 s (`any`, 4 volby, 273 stavů) |
| čtení, smyčka přes nastavení jako díru | 1,09 s |
| sonda dřív, svět vrstvy 1, jedno čtení | 3,5 ms (4 stavy), 30 ms (272 stavů); úsek 4,8 / 171 ms |
| baterie A bigram / trigram (27 jazyků, 34 poloh abecedy) | 1,3 / 2,2 ms |
| baterie B řešič (4 restarty × 20 poruch) | 2,2 s; 2 × 8: 0,53 s, vrací 0,09 až 0,85; 1 × 4: 0,15 s, 0,07 až 0,40 |
| d1 + d3 / d2 / E / F | 1,4 / 0,3 / 3 až 8 / 0,3 ms (F + 1,7 s jednou načtení korpusu, jen lokálně) |

Odhad vlny (neměřeno celé): ~1 000 programů (pravidlo `letter`) × (text a nula 2 × 0,8 s + A + řešič na textu a jedné nule 2 × 2,2 s) ≈ 6 s na program ≈ 1,7 jádro-hodiny. Zrychlení nejsou potřeba.

## Nerozhodnuté otázky

1. **Pravidlo mezery.** Přísně („zásah do mezery = program neplatný“, po nastavení) zbude 167 programů a vypadne i program brány: znak na 2 v kvadrantu 1 → další kvadrant → opiš ze 4 nemá žádné natočení, kde všech 17 písmen padne na položku prstence 4 (medián 12 ze 17); s volbou kvadrantu (`any`) 209 nastavení. Pravidlo `letter` dává 987 programů. Které platí, a jak má brána šifrovat písmena, která padnou do mezery?
2. „Opiš ze 4“ z řady = dva kroky `below` (niť přes prstenec 3 pokračuje i přes mezeru) nebo vlastní krok „niť rovnou na X“?
3. Niť po `below`/`above`/`opposite` drží svou přímku (nepřesazuje se na střed zasažené položky); `find`, `next`/`prev` ji přesadí na střed nového znaku. Tak?
4. „Najdi znak na X“: nejbližší výskyt k niti (doplněk agentky) nebo volba písaře mezi výskyty (homofony)?
5. Nastavení: 68 míst na zobáček (17 znaků × 4 kvadranty) proti jeho „zobáčky × 17 znaků“.
6. „Když v lavici, vezmi z 2“ jako výjimka mezery (viz Zahozené) – jeho význam?
7. Bez abecedy v hledání čte VM s plochým modelem písmen: kde dva znaky řady píšou tentýž kus, rozhodne pořadí, a rovnák dostane libovolnou volbu. Nechat, nebo vracet všechna čtení / střídat rovnák a čtení?
8. Žolík `?` z `wildcard` mřížka zatím nezná (jednotka `?` nesedí na nic); druhá vlna ho potřebuje.
9. Řazení programů: z přes rodinu ze zisku rovnáku (C) jako hlavní, z jazyka ve 17 třídách (A) jako reference?
