# VM2, vrstva 2: jádro stroje kola

Zadání: [wheel_vm2_zadani_2026-10-29.md](../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md) (oddíl „Požadavky 1. 11. 2026“ přednostně), rozbor staré VM: [vm1_rozbor.md](../../docs/distributed/vm/vm1_rozbor.md) (oddíl 6, osm instrukcí, makra a „Jak ověřit“). Stará VM (`scripts/wheel_vm.c`, `wheel_vm.py`) se nemění; tady je nová vedle ní.

**Takhle jsem to pochopila:** program s dírami se pro každé obsazení děr zkompiluje do konečného převodníku, tabulky (stav, písmeno, volba) → (buňka pohledu kola, další stav); čtení zpět (Viterbi) i zápis jedou jen po té tabulce, váhy jazyka a sloupce W dostane jádro zvenku a o latině ani abecedě nic neví. **Příklad na skutečném kole** (Program 0 ze zadání, [examples/program0.vm2](examples/program0.vm2), test `test_program_0_on_the_drawn_wheel`): písmeno na místě 2 řady (`d`, kvadrant 1) → týž znak v dalším kvadrantu (místo 19) → nit při kresbě → prstenec 1 `sh`, prstenec 3 `dkedar`, prstenec 4 `x`, tedy příklad ze zadání.

## Jak se to pouští

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 build                                  # vm2.c -> vm2_lib.py (x86_64_fma, x86_64, aarch64; box.native)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 show --file ../scripts/vm2/examples/program0.vm2
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 show --human 13000                       # starý program jako program VM2 (profil legacy)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 decode --human 13000 --trace trace.jsonl # f66r čtený zpět, slov/s, trace
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 forward --wave1 77 --trace trace.jsonl   # text plantu zapsaný v délkách slov f66r
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/vm2/gate.py all --workers 12          # brána (oddíl Brána)
```

`--human K` = K-tá kombinace `wheel_vm.HUMAN_AXES` v pořadí `wheel_vm.human_space()`, `--wave1 K` = K-tý stroj vlny 1 (`readback.MACHINES`). `--trace` je přepínač běhu: rychlé běhy vydají cestu, trace ji projde pomalým dvojčetem interpretu (oddíl Trace). Z Pythonu:

```python
from vm2 import asm, core, views
from box.wheel import geometry_vm

program = asm.parse(text)                                  # nebo asm.Program() a Block.mov/add/.../read po instrukcích
compiled = asm.compile_program(program)                    # kontroly, rozpočet; compiled.describe() = velikosti
world, tabs = views.geometry_world(geometry_vm.build_tables("12|34"))
machine = core.Machine(compiled, world)
table = machine.tables[machine.table("letter", holes)]     # převodník jednoho bloku pod jedním obsazením děr
written = core.forward(machine, text_, plain, lengths=lengths)
decoded = core.decode(machine, lattice, text_)             # lattice = vstup od skórovače (oddíl Zpětný chod)
```

## Registry, díry, stav, rozpočet

| druh | co | kdo ho píše |
|---|---|---|
| `hole` (díra) | pevná na úsek, obsazení dává nastavení (vektor na řádek: `Text.holes`); rozsah = počet hodnot pro počet běhů | nikdo uvnitř bloku (kompilátor zápis odmítne) |
| `state` (stav) | to, co se uvnitř úseku mění a co nese Viterbi; rozsah = počet hodnot `0 .. n-1` | program; hodnota mimo rozsah je chyba (−3), ne tichý modulo |
| `aux` (pomocný) | žije jednou během bloku, na začátku 0 | program |
| `ZERO`, `ONE` | konstanty 0 a 1 | nikdo |
| vstupy `letter` (IN0), IN1..IN7 | písmeno a vstupy bloku (pojmenované direktivou `input`; víc jmen smí sdílet jeden slot) | nikdo |

Stav = součin rozsahů stavových registrů, balený od prvního deklarovaného (ten se mění nejrychleji). **Rozpočet** (`asm.DEFAULT_STATE_BUDGET` = 1 285 stavů): tabulka LETTER (stav × 17 písmen × 12 B) se vejde do poloviny L2 (512 KiB na jádro u Cortex-A76; druhá polovina na vstup). Přes rozpočet kompilátor program odmítne a ve zprávě vždy řekne velikost tabulky v bajtech (`--budget` nebo `compile_program(budget=…)` ho posune); `Compiled.describe()` vypíše stavy a bajty každé tabulky vždy. Profil legacy: vlna 1 má 1 156 stavů (P 68 × ORIGIN 17, ORIGIN nastavují události sloupce slovo po slově), lidský prostor nejvýš 816 (P 68 × R 3 × G 4). Vstup (W) se do L2 nevejde: na f66r 2,8 až 3,5 MB pro všechny pohledy, jedno slovo ale čte jen své řádky W (desítky kB).

## Osm instrukcí

Instrukce má 8 bajtů: `op` (dolní 4 bity kód, `0x10` = okamžitý operand, `0x20` = násobitel z registru), `d`, `a`, `b` (registry), `k`, `m` (int16). Dispatch computed goto, blok končí `END` (není instrukce, jen konec).

| instrukce | text | co |
|---|---|---|
| `MOV` | `MOV d, s` | d = registr nebo `#imm` |
| `ADD` | `ADD d, a, b, k, m` | d = (a + k × b) mod m; k = `#imm` nebo registr (směr ±1), m = 0 bez modula |
| `TAB` | `TAB d, T, a` | d = T[a] (tabulka z programu, profilu nebo kola; index mimo tabulku = chyba −2) |
| `BR` | `BR a op b, návěští` | `==` `!=` `<` `>=`, b registr nebo `#imm`; **jen dopředu** (kompilátor zpětný skok odmítne), takže blok je konečný graf |
| `CHOOSE` | `CHOOSE d, n` | volba písaře 0..n−1 = rozměr tabulky; pozpátku Viterbi bere všechny, dopředu ji dodá vstup |
| `FAIL` | `FAIL` | tahle cesta neexistuje |
| `READ` | `READ v, rho, q [, glyph]` | kolo: pohled v, čára (rho, q) → buňka; dopředu kus, pozpátku sloupec W; `glyph` = dopředu napřed glyf prstence 4 |
| `PUT` | `PUT s` | symbol, který není z kola (jednotka značky), nejvýš 3, jen v bloku WORD |

Kompilátor dál hlídá: blok LETTER čte kolo na každé cestě právě jednou, PUT jen ve WORD, READ jen v LETTER, bloky událostí (PAGE, SEGMENT, LINE, WORD0) písmeno nevidí, nejvýš 64 registrů.

## Bloky jako události, úsek

`page` (začátek stránky), `segment` (začátek úseku: stránka, odstavec, řádek nebo seznam míst; data `Text.seg_start`, na začátku úseku jde stav na 0 a hodnota písmene na `log_start`), `line` (začátek řádku), `word0` (před slovem, vstupy = události slova), `letter` (každé písmeno), `word` (po slově, vstupy = délka napsaného slova, místo a třída poslední jednotky podle profilu, zápis značky přes PUT), `slip` (slovo, které písař přeskočil; `slip exact` = k skrytých písmen přes tabulku LETTER, `slip block` = jeden přechod bloku `slip` se vstupem k). Pořadí na začátku slova: PAGE (jen slovo 0), SEGMENT, LINE, WORD0.

## Formát programu (text)

```
program jmeno
reg P state 68           ; ukazatel na řadě prstence 2
reg ORIGIN hole 17
reg t aux
input len 1              ; IN1 se v bloku word jmenuje len
table RUNNING 1 3 3 5 ...
slip exact
profile legacy 3c...     ; jméno a sha profilu abecedy (jde do trace)
letter:
  ADD t, ORIGIN, letter, #1, 17
  BR t == #3, pryc
  READ V, P, t
  ADD P, P, ONE, #1, 68
  BR ZERO == #0, konec
pryc:
  FAIL
konec:
```

`;` začíná komentář, `#5` je okamžitá hodnota, uvnitř bloku je `jmeno:` návěští. **Makra** jsou funkce Pythonu nad `asm.Block` ([macros.py](macros.py)): dnešní opcody (`find`, `emit`, `step`, `align`, `mark`, `graph_step`, `colkey`, `reset_cursor`, `inc`, slip vlny 1) a hodiny ukazatele `tick` (RemoteFox 1. 11.: „krokování pravítka a nitě jako program counter … po řadě 2“: ukazatel = stavový registr na 68 místech řady, krok konstantou nebo hodnotou registru, třeba počtem k z `a + k × i + n`; druh ukazatele nit / pravítko je díra, strana čáry jde do `q` pohledu vrstvy 1).

## Formát tabulek (převodník)

Tabulka jednoho bloku pod jedním obsazením děr a jedním vektorem vstupů, index `((stav × 17) + písmeno) × volby + volba`:

| blok | záznam | bajty |
|---|---|---|
| LETTER | `Step`: `cell` u32, `next` u16 (`0xFFFF` = cesta neexistuje), `col` u16 (sloupec W buňky), `view` u8, `flags` u8 (`glyph`), výplň | 12 |
| ostatní | `Move`: `next` i32 (−1 neexistuje), `put` 3 × i16, `nput` u8, výplň | 12 |

Klíč tabulky = hodnoty děr, které blok skutečně čte (`Compiled.reads`), a jeho vstupy; `core.Machine.table` ji postaví jednou a drží. Velikosti: `Compiled.sizes()`.

## Zpětný a dopředný chod

- **Zpětný (`core.decode`, `vm2_decode`)**: Viterbi nad tabulkami. Vstup od skórovače (`core.Lattice`): každý typ slova má úseky jednotek `[a, b)`, každý úsek je řádek W; `logW` (log2 vah, float32) po pohledech; `log_bigram` a `log_start` přes 17 tříd (VM jen sčítá); cena a počet skrytých písmen skluzu; **cesty konce slova** (cesta 0 = všechny jednotky jsou písmena; cesta k = písmena končí na `way_end`, zbytek musí WORD dát přes PUT; vstupy WORD pro tu cestu). Výstup: písmena slova, stav na začátku slova a po WORD, hodnota konce slova (log2, kumulativní v úseku: u posledního slova úseku je to skóre nejlepší cesty), cesta po písmenech (stav před a po, úsek, volba, hodnota). Pravidlo remíz a „každé slovo na svém nejlepším konci“ jsou ze staré VM (brána je drží bit po bitu).
- **Dopředný (`core.forward`, `vm2_forward`)**: písmena přes tutéž tabulku LETTER, konce slov podle hranic slov otevřeného textu nebo délek slov rukopisu (stejné pravidlo jako stará VM), bloky událostí a WORD se spustí na konkrétním stavu (jeden záznam téže tabulky). Volba písaře přichází jako vstup (`word_choice`, `letter_choice`). Co čtení zpět nedokáže, se nezapíše (−6, −7).

## Trace

`--trace FILE` (nebo `vm2.trace.decode_records` / `forward_records`): JSONL, jeden krok na řádek. První řádek `{"step": "run", …}` nese program, profil abecedy (jméno, sha), stavové registry, velikosti tabulek a jména pohledů. Pak:

| `step` | pole |
|---|---|
| `letter` | `segment`, `line`, `word`, `piece` (kolikátý kus slova), `letter`, `view`, `cell`, `rho` + `d` (pohled kolem řady) nebo `rho` + `q` (mřížka vrstvy 1), `angle` (úhel čáry na prstenci, kde ho svět zná), `written` (kus z kola), `units` + `span` (pozpátku: jednotky slova, které kus pokryl), `place` (místo řady, registr `pl`), `choice`, `value` a `cost` (pozpátku), `state_before`, `state_after` (registry jménem) |
| `op` | `block`, `pc`, `op` (text instrukce), `reg` (zapsaný registr), `value` (zapsaná hodnota; u BR 1 = skočila) |
| `word` | pozpátku `read`, `way`, `value`; dopředu `written`, `taken`; stavy |
| `event` | dopředu PAGE / SEGMENT / LINE / WORD0 před slovem, stavy |

Rychlá a pomalá smyčka interpretu jsou z jednoho zdroje (makro `DEFINE_EXEC` ve `vm2.c`: `exec_fast` bez záznamů, `exec_trace` se záznamem za každou instrukcí); v rychlé smyčce žádné `if (trace)`. Kreslení nad trace je vrstva nad tím.

## Brána (profil legacy)

`legacy.py` přeloží starý program (obraz `wheel_vm.assemble`) přes makra: statické registry (D1 D2 D3 ORIGIN DIR RING B D2L ORIGINL) jsou díry s hodnotami, které stará stránka a řádek nastaví (`resolve_holes`), P (a R, G, C, kde je program dělá dynamickými, ORIGIN u událostí sloupce) je stav; svět, stránka a skórovač jsou pole staré `Machine` (jedno čtení slova `Page.canonical`, první čtení kusu, staré pohledy). [gate.py](gate.py) porovná tři patra proti staré VM přeložené beze změny ([oracle_vm1.c](oracle_vm1.c) ji jen `#include`-uje a vyvede tabulky ven):

1. tabulky LETTER a WORD (u vlny 1 i WORD0) pro všechny programy a obsazení děr: vlna 1 = 216 dávek × 4 programy × 17 počátků (WORD0 pro všech 10 368 strojů), lidský prostor = všech 384 912 kombinací os s jednotkou `letter` (i mrtvé; dvojče `verbose` má tytéž tabulky, jednotka mění jen úseky stránky) × 17 počátků, `1|2|3|4` × D2 ∈ {0, 5, 34, 67};
2. zápis na f66r: všech 10 368 strojů vlny 1 (latina plantu v délkách slov f66r i po slovech; verbose písmeno na slovo) a všech 61 812 živých programů lidského prostoru při vylosovaném nastavení;
3. čtení zpět: písmena a stavy každého slova shodně, hodnota konce slova v 1e−9 (relativně) proti kopii `vm_decode` v orákulu, každý 25. program i proti vlastnímu `decode` staré VM; f66r (vlna 1 a živý lidský prostor) a planty `wheel_vm_known` (jeho seed, tři fáze, prostor pravého programu, text i náhodná slova).

Výsledek: [data/results/2026-11-01_vm2_gate](../../data/results/2026-11-01_vm2_gate/) (čísla v hlášení a v README výsledku).

## Zástrčky pro další vrstvy

- **Vrstva 1, geometrie** (`box.wheel.geometry_vm`, `.npz` formátu `vm2_geometry/2`, popis v [box/wheel/README.md](../box/wheel/README.md), „Tabulky pro VM2“; čára jde středem znaku): [views.py](views.py) z ní udělá pohledy druhu 1 (mřížka): pro výstupní prstenec k a kus (`whole`, `before`, `after` podle `cut`) pohled `r{k}.{kus}` (každá položka sama) a, kde tabulka nese běhy sousedních samostatných znaků (režim `joined` / `both`), i `r{k}.{kus}.joined` (čára na běhu čte celý běh, řez `run_cut`; mimo běh položku). Režim `both` = obě sady pohledů, program volí dírou nebo `CHOOSE`. `READ v, rho, q` s **rho = index natočení v tabulce prstence k** (`ravel_multi_index` voleb jeho párů, 0 = kresba) a **q = 2 × místo ukazatele + strana** (0 nit, 1 naproti pro pravítko). Mezera nebo prázdný kus = cesta neexistuje. Táž pole jdou i jako tabulky pro `TAB` (`ITEM3`, `CUT3`, `THROUGH3`, `RUN3`, `RUNCUT3`, `RUNTHROUGH3`, index rho × 136 + q), takže program může mezeru otestovat a jít jinudy (lavice jako signál, že kolo selhalo), místo aby cesta umřela. Rozložená tabulka na prstenec (ne `dense`): u `12|34` r3 a r4 po 896 × 136 buňkách. Formát pohledu pro kohokoli dalšího: `core.World` (druh, `a`, `b`, posun buněk, sloupec W, kus, glyf, kusy jako jednotky, volitelně úhel čáry).
- **Tabulka znak → operace** (zadání, „Znaky jako operace“): tabulka pro `TAB` indexovaná znakem (vstupu nebo zásahu na výstupu), hodnota = kód operace, výchozí 0 = žádná; program větví `BR` na makra tahů (pod, nad, naproti, o k vpravo, najdi znak na prstenci). Legacy ji má jako `OPKIND` / `OPARG` po 17 místech řady (makro `find`); pro znaky kola stejně, jen index = znak (`same_sign` vrstvy 1 dá místa téhož znaku).
- **Obálka** (`box.wheel.envelope`, svaz poloh kusů): obrácená tabulka `READ`. Pro zpětný chod je to řídké W: řádek = úsek jednotek slova, sloupec = kus pohledu, nenulové jen tam, kde obálka kus slova na kole najde (`Location` → pohled, buňky, kus). VM nic dalšího nepotřebuje, dodá ji skórovač jako `Lattice`.
- **Profil abecedy** (`box.sources.alphabet.Alphabet.profile()`): jméno a sha jdou do programu (`profile`) a do první řádky trace; jednotky kusů (`World.units`), čtení slov a jejich úseky (`Lattice`), jednotka značky (`MARKUNIT`) a rysy slova pro WORD (`World.unit_feat`) staví profil, C písmena nevidí. Profil legacy = dnešní `Page.canonical` a první čtení kusu (`legacy.PROFILE`).
- **Slovo = krok** (doplněk zadání 1. 11.): slovo jako jedna jednotka (jako dnešní `verbose`: úsek = celé slovo, jeden řádek W); tři sloty předpona / jádro / koncovka by byly vstupy WORD0 a LETTER, to je vrstva 3.

## Rychlost (f66r, jeden program, jedno jádro x86)

Čtení zpět: program lidského prostoru (68 stavů) 4 409 slov/s (65 ms na 287 slov), stará VM na téže sadě 867 slov/s; vlna 1 (1 156 stavů kvůli ORIGIN jako stavu) 2 146 slov/s, stará 8 551 (68 stavů). Zápis: 287 slov za 0,07 ms. Stavba jedné tabulky LETTER (68 stavů × 17 písmen) ~0,3 ms.

## Co chybí (vrstvy 3 a 4)

- globální nejlepší cesta přes slova (dnes každé slovo na svém nejlepším konci jako stará VM; skóre posledního slova úseku je přesto skóre nejlepší cesty);
- součet přes cesty (dopředný algoritmus staré `vm_score`, režim 2 pro hledání B po řádku a pořadí podle excesu): stejná smyčka s jiným polookruhem, ještě není;
- mřížka přes všechna čtení slova (profil jiný než legacy), chyby písaře jako výslovná větev (`CHOOSE`), lavice jako vynucený skok, první znak odstavce jako nastavení, cena pro člověka jako váha;
- deploy: `scripts/vm2/` je balík mimo `box/`, na stroje poolu dnes jde jen `scripts/*.py`, `*.json` a `box/`.

## Soubory

| soubor | co |
|---|---|
| `vm2.c` | jádro (freestanding, bez alokací): interpret ×2, `vm2_table`, `vm2_decode`, `vm2_forward`, `vm2_exec_trace` |
| `vm2_lib.py` | sestavené jádro (generované `python -m vm2 build`) |
| `asm.py` | model programu, textový tvar, kompilátor a kontroly, rozpočet a velikosti |
| `core.py` | ctypes dveře, `World`, `Machine` (tabulky v mezipaměti), `Lattice`, `Text`, `decode`, `forward` |
| `macros.py` | dnešní opcody z osmi instrukcí, `tick` |
| `legacy.py` | profil legacy: starý program → VM2, díry ze starých bloků, svět a mřížka ze staré `Machine` |
| `views.py` | pohledy z tabulek vrstvy 1 |
| `trace.py` | JSONL |
| `gate.py`, `oracle_vm1.c` | brána |
| `examples/program0.vm2` | Program 0 ze zadání (bez operací znaků) |

Testy: `tests/vm2/` (`timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/vm2 -q`, pod minutu).
