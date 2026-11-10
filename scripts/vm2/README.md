# VM2: stroj kola, vrstvy 2 až 4

Zadání: [wheel_vm2_zadani_2026-10-29.md](../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md) (oddíl „Požadavky 1. 11. 2026“ přednostně), rozbor staré VM: [vm1_rozbor.md](../../docs/distributed/vm/vm1_rozbor.md) (oddíl 6, osm instrukcí, makra a „Jak ověřit“). Stará VM (`scripts/wheel_vm.c`, `wheel_vm.py`) se nemění; tady je nová vedle ní.

**Takhle jsem to pochopila:** program s dírami se pro každé obsazení děr zkompiluje do konečného převodníku, tabulky (stav, písmeno, volba) → (buňka pohledu kola, další stav); čtení zpět (Viterbi) i zápis jedou jen po té tabulce, váhy jazyka a sloupce W dostane jádro zvenku a o latině ani abecedě nic neví. **Příklad na skutečném kole** (Program 0 ze zadání, [examples/program0.vm2](examples/program0.vm2), test `test_program_0_on_the_drawn_wheel`): písmeno na místě 2 řady (`d`, kvadrant 1) → týž znak v dalším kvadrantu (místo 19) → nit při kresbě → prstenec 1 `sh`, prstenec 3 `dkedar`, prstenec 4 `x`, tedy příklad ze zadání.

**Vrstva 3, takhle jsem to pochopila:** úsek (stránka, odstavec, řádek nebo seznam míst, po stránce nastavitelný) je jedna cesta stroje přes všechna svá slova, stav jde přes hranice slov a na začátku úseku na 0; slovo rukopisu vstupuje jako graf svých čtení z obálky (kusy, které na kole stojí), ne jako kusy vyrobené dopředu; `sh` a `ch` jsou znaky kola. **Příklad:** `dsheol` (f66r.56) má v grafu kusy `d`, `dsh`, `sh`, `she`, `e`, `eol`, `o`, `ol`, `l` (jeho `d` + `sh` + `eol` i `dsh` + `eol`); Program 0 při kresbě (r4, celá položka) čte `dar` na f66r.53 jako `g`: místo řady 7 (`k`, ORIGIN 0), Q 1 → 2, místo 41, nit protne r4:27 `dar`, od 2. 11. 2026 na tom místě `d` a za ním `as` (trace `data/results/2026-11-02_vm2_l34/program0_trace.jsonl`).

**Vrstva 4, takhle jsem to pochopila:** každá jeho domněnka o tom, co písař s kolem dělá navíc, je přepínač programu, vypnutý = Program 0 přesně, jak ho řekl; zapnutý přidá díry (osy pro pool) nebo volby písaře (`CHOOSE`, rozměr tabulky) a mřížka je váží. **Příklad:** lavice jako výjimka: čára na prstenci 4 padne do mezery → písař vezme znak, kterým čára prochází na prstenci BRING, a napíše ho do lavice `[X]`; bez přepínače se taková slova nedají přečíst vůbec (plant 0,75 proti 0,02).

## Jak se to pouští

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 build                                  # vm2.c -> vm2_lib.py (x86_64_fma, x86_64, aarch64; box.native)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 show --file ../scripts/vm2/examples/program0.vm2
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 show --human 13000                       # starý program jako program VM2 (profil legacy)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 decode --human 13000 --trace trace.jsonl # f66r čtený zpět, slov/s, trace
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 forward --wave1 77 --trace trace.jsonl   # text plantu zapsaný v délkách slov f66r
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/vm2/gate.py all --workers 12          # brána (oddíl Brána)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 program0 --pages f66r,f58r --gap bench+next --trace program0.jsonl  # Program 0 nad jeho čtením
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 program0 --pages f66r,f58r --gap bench+next --search                 # + díry při natočení proti nule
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

from vm2 import segments, lattices, program0 as p0, check  # vrstvy 3 a 4
lay = segments.layout(["f66r", "f58r"], segments.DEFAULT)  # úseky: f66r po řádku, jinak po odstavci
built = lattices.build([lattices.chains_of(w) for w in lay.words], world)   # obálka jako vstup, profil wheel
best = core.sections(machine, built.lattice, lay.text(holes), "best")      # nejlepší cesta přes každý úsek
total = core.sections(machine, built.lattice, lay.text(holes), "sum")      # součet přes cesty (skóre úseku)
world, tabs = p0.world(p0.Options(gap="bench+next", ops=True))            # Program 0 s přepínači vrstvy 4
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

`--trace FILE` (nebo `vm2.trace.decode_records` / `forward_records`): JSONL, jeden krok na řádek. První řádek `{"step": "run", …}` nese program, profil abecedy (jméno, sha), stavové registry, velikosti tabulek a jména pohledů; u `program0` navíc přepínače vrstvy 4 (`switches`), úseky (`sections`), díry (`holes`), stránky a první znaky úseků. Čtení `core.sections` jde přes tutéž funkci; kus slova z grafu obálky dá `span_units` (`lattices.Built.span_letters`). Pak:

| `step` | pole |
|---|---|
| `letter` | `segment`, `line`, `word`, `piece` (kolikátý kus slova), `letter`, `view`, `cell`, `rho` + `d` (pohled kolem řady) nebo `rho` + `q` (mřížka vrstvy 1), `angle` (úhel čáry na prstenci, kde ho svět zná), `written` (kus z kola), `units` + `span` (pozpátku: jednotky slova, které kus pokryl), `place` (místo řady, registr `pl`), `choice`, `value` a `cost` (pozpátku), `state_before`, `state_after` (registry jménem) |
| `op` | `block`, `pc`, `op` (text instrukce), `reg` (zapsaný registr), `value` (zapsaná hodnota; u BR 1 = skočila) |
| `word` | pozpátku `read` (`null` = skluz), `way` (−1 skluz), `value`, `section_value` (u `core.sections`), `written` (slovo, jak stojí, s `word_text`); dopředu `written`, `taken`; stavy |
| `event` | dopředu PAGE / SEGMENT / LINE / WORD0 před slovem, stavy |

Rychlá a pomalá smyčka interpretu jsou z jednoho zdroje (makro `DEFINE_EXEC` ve `vm2.c`: `exec_fast` bez záznamů, `exec_trace` se záznamem za každou instrukcí); v rychlé smyčce žádné `if (trace)`. Kreslení nad trace je vrstva nad tím.

## Brána (profil legacy)

`legacy.py` přeloží starý program (obraz `wheel_vm.assemble`) přes makra: statické registry (D1 D2 D3 ORIGIN DIR RING B D2L ORIGINL) jsou díry s hodnotami, které stará stránka a řádek nastaví (`resolve_holes`), P (a R, G, C, kde je program dělá dynamickými, ORIGIN u událostí sloupce) je stav; svět, stránka a skórovač jsou pole staré `Machine` (jedno čtení slova `Page.canonical`, první čtení kusu, staré pohledy). [gate.py](gate.py) porovná tři patra proti staré VM přeložené beze změny ([oracle_vm1.c](oracle_vm1.c) ji jen `#include`-uje a vyvede tabulky ven):

1. tabulky LETTER a WORD (u vlny 1 i WORD0) pro všechny programy a obsazení děr: vlna 1 = 216 dávek × 4 programy × 17 počátků (WORD0 pro všech 10 368 strojů), lidský prostor = všech 384 912 kombinací os s jednotkou `letter` (i mrtvé; dvojče `verbose` má tytéž tabulky, jednotka mění jen úseky stránky) × 17 počátků, `1|2|3|4` × D2 ∈ {0, 5, 34, 67};
2. zápis na f66r: všech 10 368 strojů vlny 1 (latina plantu v délkách slov f66r i po slovech; verbose písmeno na slovo) a všech 61 812 živých programů lidského prostoru při vylosovaném nastavení;
3. čtení zpět: písmena a stavy každého slova shodně, hodnota konce slova v 1e−9 (relativně) proti kopii `vm_decode` v orákulu, každý 25. program i proti vlastnímu `decode` staré VM; f66r (vlna 1 a živý lidský prostor) a planty `wheel_vm_known` (jeho seed, tři fáze, prostor pravého programu, text i náhodná slova).

Výsledek: [data/results/2026-11-01_vm2_gate](../../data/results/2026-11-01_vm2_gate/) (čísla v hlášení a v README výsledku). Po vrstvách 3 a 4 (2. 11., `vm2_decode`, `vm2_table`, `vm2_forward` beze změny, `vm2_lib.py` přestavěný): vzorek lokálně (`--stride 499 --limit 432` tabulky a zápis, `--stride 2999 --limit 108` čtení zpět, 2 procesy) 11 140 programů / 1 093 326 304 položek tabulek, 10 492 programů / 3 322 244 slov zápisu, 5 763 programů / 1 653 981 slov čtení zpět, 0 rozdílů ([data/results/2026-11-02_vm2_l34](../../data/results/2026-11-02_vm2_l34/)); plná brána čeká na deploy `scripts/vm2/` na pool.

## Vrstva 3

- **Úseky** ([segments.py](segments.py); RemoteFox 1. 11.: „mělo by to být nějak specifikovatelné. pro celou stránku, nebo něco co ti dává rozdělení. třeba po odstavcích“, „na stránkách jako 66 to chceš měnit po řádku“): `Spec` = výchozí druh a druh nebo seznam míst po stránce (`page`, `paragraph`, `line`, nebo `f58r.5+f58r.20:3` = řádky a k-té slovo řádku); text `paragraph,f66r=line,f58r=page`. Na začátku úseku jde stav na 0 a první písmeno váží `log_start` (`Text.seg_start`, blok SEGMENT). Text z `box.sources` (jeho čtení, kde je; f66r z papíru `f66r.lines("paper")`, odstavce podle lokusu řádku). Odstavce `box.sources` jsou odstavce lokusů ZL; na f49v, f58r, f85r1, f85r2 a f66r jsou to přesně prázdné řádky jeho čtení (ověřeno 1. 11. pro text odstavců, jiné rozdíly jsou popisky a sloupec, druh L a C). **Výchozí:** f66r po řádku, ostatní po odstavci (`segments.DEFAULT`).
- **Nejlepší cesta přes úsek a součet přes cesty** (`vm2_segments`, `core.sections(machine, lattice, text, "best" | "sum")`): Viterbi přes všechna slova úseku se stavem přes hranice slov; součet (dopředný algoritmus, log2) přes tytéž cesty jako skóre úseku. `vm2_decode` (slovo po slovu na svém nejlepším konci, brána) zůstává beze změny vedle. Nejlepší cesta: první průchod nese na slovo jen mapu „stav po slově → stav po slově předtím“, konec úseku se vycouvá přes ně, písmena slova se vezmou ze stopy slova; stopy všech slov úseku se drží, když se vejdou do `core.KEEP_BYTES` (64 MB), jinak druhý průchod úsek přepočítá (oba způsoby dávají totéž, test). Součet sčítá lineárně pod posunem o maximum (jeden `exp2` na položku tabulky, `log2` jednou na stav a kus), vlastní `exp2`/`log2` (jádro je bez libc), přesnost 1e−9 proti výčtu všech cest. **Skluz** (slovo přečtené jako k neviděných písmen) pustí blok WORD s *libovolnou* volbou (konec slova nikdo nečetl); vrstva 2 pouští jen WORD bez PUT, u programu se značkou WORD přeskočí (proto se hodnoty obou liší u programů se značkou, bez ní jsou shodné).
- **Obálka jako vstup** ([lattices.py](lattices.py); RemoteFox 1. 11.: „tohle by měl být další mód vstupu“): slovo = graf jeho čtení: řetěz jednotek na každý zápis (jeho `{a|b}`), každá jednotka se všemi čteními vedle sebe (`box.wheel.envelope.unit_options`), takže dvanáct čtení `sh` stojí dvanáct krátkých větví, ne dvanáct kopií slova (bench mode `shekyotodal` 34 uzlů místo 906 stromu předpon). Úsek grafu = řádek W; W pohledu je konečné jen tam, kde kus buňky = písmena úseku. Úseky = kusy obálky na výstupních prstencích (výchozí 1, 3, 4) a běhy sousedních značek vrstvy 1 (`r{k}.*.joined`; obálka drží kusy uvnitř položky, on chtěl obojí: „dol“ i tři samostatné znaky); ligatura obálky drží písmena pohromadě. `pieces="world"` = každý úsek, který je kusem světa (planty).
- **Profil `wheel`** (T139, RemoteFox 1. 11.: „na kole jsou tak je řešit nebudeme a nebudou to ee a tak“): `sh` a `ch` jsou znaky kola po jednom písmenu, lavice s vysokým znakem jedno písmeno, jak je psaná (9. 11.), které žádný kus kola nemá, takže slovo s ní čte VM jen skluzem (`bench_units` přidá `[X]` pohledu lavice), rodina `a` rozepsaná po glyfech (kus smí skončit uvnitř), `r`/`s`, `k`/`t`, `p`/`f` zvlášť. `lattices.PROFILE` = jméno a sha přepínačů, jde do programu i trace. Profily `wheel_before_9nov` (lavice kanon / otvírák / ligatura) a `bench` (kanon před 1. 11.: `ch` = `e e`, `sh` lavice) zůstávají jako módy obálky (reprodukce, `bench` negativní kontrola), profil legacy je `legacy.py`.

## Vrstva 4: Program 0 s přepínači

[program0.py](program0.py), `Options` (všechno vypnuté = `PROGRAM0` = [examples/program0.vm2](examples/program0.vm2), test). Čí je co: RemoteFox = jeho slova, doplněk = můj výklad (osa, ne pevná volba).

| přepínač | co | čí |
|---|---|---|
| `gap` | řetěz kroků, když čára padne do mezery (28 % čar na prstencích 1, 3, 4 při kresbě): `fail` (cesta není, Program 0 jak ho řekl), `next` (týž znak v dalším kvadrantu, kde čára položku protne), `bench` (znak, kterým čára prochází na prstenci BRING, pak na ostatních, v lavici `[X]`), `shift` (zobáček se posune o místo šibenice řady X, písař volí X, píše `[X]` a položku tam; posun drží stav OFF), spojené `+` (`bench+next`) | `next` doplněk („skok na další kvadrant povolený“), `bench` RemoteFox („opíšeš znak z dalšího kruhu a zapíšeš ho do lavice“), `shift` jeho varianta 5 („posunul jsem zobáček na t“) v mém výkladu |
| `bench_signs` | co smí do lavice: `any` (jeho slova) nebo `gallows` (jen `k t f p`, jak lavice v knize vypadá; odpověď kola na jeho „proč jen pár písmen“) | `any` RemoteFox, `gallows` doplněk |
| `ops` | znak řady, na který písmeno padne, nese operaci (díra na znak `v` `169v` `170` `171` `172`, `OPS`): `above` (prstenec 1), `below` (prstenec 3), `opposite` (druhá strana pravítka), `right` (položka vpravo), `above_right`, `joined` (běh), `cut` (půlka před čarou); výchozí obsazení jeho varianty (`HIS_OPS`: `v` nad, `169v` doprava nahoru, `170` sluč, `171` naproti, `172` nic) | RemoteFox („teď si cucám z prstu grafické významy“), tahy doplněk |
| `hit` | zobáček pod čarou na výstupu (`v`, `vs`, `vo`): co stojí nad ním (r4 → r3, r3 → r1, na r1 cesta není) | RemoteFox („pokud je to zobáček, děje se nad tím“), směr doplněk |
| `errors` | chyba písaře jako `CHOOSE`: ukazatel sklouzne o jedno místo řady pro jedno písmeno, čte dvojče pohledu `.err` za `Errors.slip` (6 bitů); k tomu tolerance W: kus o jedno písmeno vedle za `Errors.substitution` (8 bitů) | doplněk (kanon: jen lokální chyby) |
| `piece` | `hole` (kus říká V) nebo `choose` (písař volí celou / před / za čarou, váha `HumanCost`) | RemoteFox („cena pro člověka je váha, ne filtr“) |
| `HumanCost` | váha v mřížce: řez 3 bity, běh 1, celá položka 0,5, samostatný znak 0 | RemoteFox („řez drahý, znak levný“), čísla doplněk |
| první znak úseku | `setting_choices`: znak X → natočení, které namíří zobáček (výchozí `v` řady, čtvrtina 1) na položku prstence 4 začínající X (geometrie vrstvy 1, ne volná tabulka); X se ze slova vyjme (`run0 --first-sign`, `check.with_first_signs`) | RemoteFox („první znak odstavce je ve skutečnosti nastavení kola“), „posuň zobáček na X“ doplněk |
| slovo = krok | `word_step`: předpona (A4 `qo o q d y s`, vstup WORD0, odečte ji ovladač) = kvadrant (díry `PQ_k`), jádro = jeden kus = písmeno, koncovka = písař volí, o kolik se ukazatel P posune (WORD: `CHOOSE`, `PUT` jejích jednotek, P += e); stav P 68 × Q 4 | RemoteFox („předpona, prostředek, konec“), význam slotů doplněk (hypotéza) |

**Znak pod čarou jako volba programu (10. 11. 2026):** vedle kusů `before` a `after` (řez podle pravidla, se kterým se stavěly tabulky) má `views.geometry_world(tables, pieces=…)` kusy, které samy říkají, co se znakem pod čarou: `before.with`, `before.without`, `after.with`, `after.without` (pohledy `r{k}.before.with` atd.). Pravidlo `box.wheel.cut` je pak výběr pohledů, `views.pieces_under("skip")` je vyjmenuje, a program ho smí volit podle stavu (RemoteFox 8. 11.: „pokud jo, tak vynechas znak“): pole `FIRST{k}`, `LAST{k}`, `THROUGH{k}` jsou tabulky pro `TAB`. Příklad na kole: nit středem `d` čtvrté čtvrtiny prochází `a` slova `qokar`; `r1.before.without` čte `qok`, `r1.before.with` `qoka`, `r1.after.without` `r`, `r1.after.with` `ar`. Test `tests/vm2/test_views.py` (pohledy proti `cut.split` pro každé pravidlo).

Pohledy pro přepínače staví `views.geometry_world(..., neighbours, bench, shift, twins)`; výchozí vypnuté, svět je pak pohled po pohledu svět vrstvy 2 (test). Řádek W nese masku pohledů v 64 bitech: 18 hlavních + 18 navíc + 18 dvojčat.

## Krok bez písmene: VM pro vnější vrstvu (10. 11. 2026)

[outer.py](outer.py), testy [tests/vm2/test_outer.py](../../tests/vm2/test_outer.py). **Takhle jsem to pochopila:** poslední krok písaře opisuje kusy z kola; které písmeno otevřeného textu za kusem stálo, je otázka kroků před ním. Program posledního kroku proto písmeno nemá: blok `letter` znamená „vezmi další kus“ a řídí ho jen stav kola (a `CHOOSE`, kde má písař volbu). V jádře se nic nemění, abeceda je jeho parametr: tady má jeden symbol s nulovou cenou, takže cesta existuje právě tehdy, když program slovo z kola napíše. Program je jeden a čte se beze změny přes všechny řádky (RemoteFox 10. 11.: „ty postupy sifrovani budou porad stejny. muzou mit nejaky if podminky“); větve jsou `BR` nad stavem a nad tabulkami kola (`ITEM{k}`, `THROUGH{k}`, `FIRST{k}`, `LAST{k}`, index rho × 136 + q), které `outer.machine` programu podá.

**Kde se to zlomí:** `outer.read` čte úsek, dokud má program cestu, slovo, které nenapíše, označí a za ním začne znovu jako na začátku úseku (stav 0). O stavu kola po nevysvětleném slově se nic nepředpokládá. Skluz jádra je vypnutý: pod programem se stavem většinou projít nemůže a pak shodí celý úsek. Nový začátek je pro program dárek (stav 0 může být poloha, kde by písař nebyl, nebo srovnání zadarmo), proto počet napsaných slov neříká, že program drží přes řádek: drží řada slov bez zlomu (`outer.longest_run`, poslední řádek výpisu), každé slovo nese, kolikátý začátek úseku ho napsal (`WordRead.start`, ve výpisu `//` před novým začátkem), a `read(restart=False)` / `--no-restart` skončí úsek na prvním zlomu (`-slovo` = nečtené).

**Příklad na skutečném kole** ([examples/two_pieces.vm2](examples/two_pieces.vm2), ukázka zápisu, ne tvrzení o písaři):

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 outer --file ../scripts/vm2/examples/two_pieces.vm2 --pages f66r --lines f66r.54 --holes P=53,T=228,A=r1.before.without,B=r4.after.with,C=r4.after.without
```

Nit na `d` čtvrté čtvrtiny (místo 53), vnitřní disk otočený tak, že nit leží na prvním `e` z `ee` v `oteeody`. Pátý řádek f66r: `qokeeody` = `qok` + `eeody` (znak pod nití vzatý), `qokeody` = `qok` + `eody` (znak pod nití vynechaný), dvakrát, pak zlom na `qokar` a `sheky`, znovu `qokeeody`, zlom na `okedy` a `kodary`; 4 slova z 8, nejdelší řada bez zlomu 3, jedno slovo až po novém začátku. Test hlídá, že VM napíše slovo právě při těch natočeních, kde ty dva kusy vyřízne `box.wheel.cut`.

Z Pythonu: `m = outer.machine(text, world, tabs)`, `built = outer.lattice(words, world)`, `reads = outer.read(m, built, text_)` (na slovo: napsané nebo ne, kusy s pohledem, místem řady, stranou a indexem natočení, stav před a po), `outer.describe(reads, …)` pro lidi. Svět se všemi druhy kusu: `views.geometry_world(tables, pieces=outer.EVERY_PIECE)`.

## Kontrola (planty)

[check.py](check.py), testy [tests/vm2/test_layer34.py](../../tests/vm2/test_layer34.py): latina plantu (`latin17.PLANT_TEXT`, mimo model jazyka), 160 slov po nejvýš 9 písmenech, řádky po 8 slovech, úsek po 4 řádcích, 4 % slov s lokální chybou písaře (špatný kus = ukazatel o jedno místo řady vedle, nebo chyba opisu jedné jednotky; stav jde dál, jak bylo napsáno). Čte se týmž strojem; nula = slova zamíchaná uvnitř úseků, stejný kód. Nastavení jsou ta, kde funkce změní většinu zapsaných slov (kalibrace 1. 11.: operace r4 / T 300 / ORIGIN 0 změní 133 ze 160 slov, zobáček r3 / T 200 / ORIGIN 10 93, lavice r4 / T 300 / ORIGIN 8 a posun r4 / T 100 / ORIGIN 0 všechna).

| funkce | plant s ní | bez ní | zamíchaný |
|---|---|---|---|
| `gap=next` proti Programu 0 jak ho řekl | 0,784 | 0,028 | 0,561 |
| operace znaků (`ops`) | 0,822 | 0,126 | 0,539 |
| zásah zobáčku (`hit`) | 0,787 | 0,308 | 0,536 |
| lavice jako výjimka (`bench+next`) | 0,748 | 0,020 | 0,171 |
| posun zobáčku (`shift`) | 0,606 | 0,001 | 0,213 |
| úseky: plant s resetem po řádku (posun), čtení po řádku / po stránce | 0,802 | 0,449 | |
| obálka, profil `wheel` / `bench` (EVA plantu přes obálku) | 0,802 | 0,266 | |
| kus jako volba + cena / jen celá položka | 0,813 | 0,496 | |
| první znak úseku jako nastavení / při kresbě se znakem ve slově | 0,786 | 0,017 | |
| slovo = krok / čteno Programem 0 | 0,617 | 0,000 | 0,058 |
| chyby (30 % slov): sklouznutý ukazatel přes `CHOOSE` / bez ošetření chyb | 0,614 | 0,456 | |
| chyby: chyba opisu přes toleranci W / bez | 0,740 | 0,065 | |

Tabulka je z 1. 11. 2026, na kole před změnou čtení z 2. 11. (dvanácté místo řady a znak prstence 4 za `ar` `o` zkusmo `s`, `dar` je `d` `as`); přeměřená není.

Skóre (součet nejlepších cest úseků na slovo) je u zamíchaného textu ve všech řádcích tabulky nižší. **Meze:** nad tolerancí W přidá `CHOOSE` chyb písaře jen 0,02 (0,614 / 0,596): sklouznutý kus bývá od pravého o jedno písmeno, a to tolerance pohltí. Nejlepší cesta úseku vrací písmen o něco méně než čtení slovo po slovu vrstvy 2 (0,775 / 0,808 na plantu krátkých slov): jedna nejlepší cesta není nejlepší čtení každého slova zvlášť; zato je souvislá (0 přerušení stavu mezi slovy, slovo po slovu 10) a její hodnota je vyšší (test `test_section_path_is_one_path`). Součet přes cesty najde na plantu pravý počátek abecedy ze 17 (i na zamíchaném, s menším odstupem: 0,68 proti 1,31 bitu na slovo). Planty jsou psané stejným strojem, kterým se čtou, a se známými dírami; síla hledání děr je jen ORIGIN ze 17.

## Program 0 na rukopisu

`python -m vm2 program0` ([run0.py](run0.py)): stránky v jeho čtení (f66r z papíru po řádku, f58r po odstavcích), slova přes obálku v profilu `wheel`, Program 0 s přepínači, na úsek nejlepší cesta a součet proti nule (slova zamíchaná v úseku), čtení řádek po řádku, `--search` ORIGIN × výstupní pohled × strana při natočení podle součtu proti nule, `--trace`. Běh 2. 11. (`--gap bench+next --view r4.whole`, [data/results/2026-11-02_vm2_l34](../../data/results/2026-11-02_vm2_l34/)): 660 slov, 35 úseků, mřížka 151 řádků, nejvýš 23 uzlů na slovo; Program 0 při kresbě rukopis nečte (skoro každé slovo skluz, zisk proti nule −0,02 bitu na slovo); hledání 170 nastavení: nejvyšší zisk 0,14 bitu na slovo (z 3,4) mají všechna nastavení r4 / celá položka / strana 1 bez ohledu na ORIGIN, tedy vlastnost pohledu proti nule, ne klíč.

## Parametry, které jsem rozhodla (zadání je nechalo otevřené)

| parametr | výchozí | proč |
|---|---|---|
| úseky | f66r po řádku, jinak po odstavci | zadání: „f66r po řádku, f49v, f58r, f85r1 po stránce nebo odstavci“ |
| výstupní prstence obálky | 1, 3, 4 | prstenec 2 je vstup (výstup jen přepínačem) |
| cena skluzu | −30 bitů | slovo, které stroj nevysvětlí, nesmí být levnější než jeho čtení; pod tím se plant čte hůř |
| `gap` | `fail` | Program 0 jak ho řekl; `next` / `bench` / `shift` jsou osy |
| obsah lavice | `any` | jeho slova; `gallows` je moje omezení |
| posun zobáčku | o místo šibenice řady (k +6, f/p +8, t +10), drží do dalšího posunu | „posunul jsem zobáček na t“ v mém výkladu |
| operace znaků zapnuté | jeho varianty (`HIS_OPS`), díra na znak | 172 „fakt nevím“ = žádná |
| zásah zobáčku | nad ním: r4 → r3, r3 → r1 | r3 → r2 by byla řada (výstup jen přepínačem) |
| chyba písaře | ±1 místo řady, 6 bitů; záměna písmene 8 bitů | lokální chyby (kanon), ceny pod cenou skluzu |
| cena pro člověka | řez 3, běh 1, celá 0,5, znak 0 bitů | „řez drahý, znak levný“ |
| první znak → natočení | `v` řady, čtvrtina 1, na položku prstence 4 začínající tím znakem (první v pořadí prstence) | geometrie místo volné tabulky; zobáček a prstenec jsou osy |
| slovo = krok | předpony A4, kvadrant `PREFIX_QUARTER` (0 1 2 3 0 1 2), 13 koncovek do 3 jednotek, P += pořadí koncovky | hypotéza; MAXPUT 3 vyřadí `aiin` jako koncovku |
| model jazyka | latinský bigram 17 písmen (`latin17`, plant mimo) | VM dostává váhy zvenku |
| stopy úseku v paměti | do 64 MB, jinak druhý průchod | rychlost proti paměti |

## Rychlost (f66r, jeden program, jedno jádro x86)

Vrstva 2: program lidského prostoru (68 stavů) 4 409 slov/s (65 ms na 287 slov), stará VM na téže sadě 867 slov/s; vlna 1 (1 156 stavů kvůli ORIGIN jako stavu) 2 146 slov/s, stará 8 551 (68 stavů). Zápis: 287 slov za 0,07 ms. Stavba jedné tabulky LETTER (68 stavů × 17 písmen) ~0,3 ms.

Vrstva 3 proti vrstvě 2 na téže mřížce (f66r, 287 slov, slov/s nativního volání, nejlepší z pěti, jedno jádro x86, 2. 11.):

| program | stavů | vrstva 2 slovo po slovu | úsek = stránka, nejlepší cesta | úsek = řádek, nejlepší cesta | součet přes cesty (stránka) |
|---|---|---|---|---|---|
| human #13000 | 68 | 5 063 | 1 564 | 3 193 | 1 162 |
| human #5000 | 68 | 22 810 | 4 090 | 8 085 | 9 769 |
| wave1 #77 | 1156 | 2 443 | 712 | 1 258 | 1 675 |
| Program 0, `bench+next`, f66r + f58r (660 slov, obálka) | 4 | 237 791 | | 137 571 (f66r po řádku, f58r po odstavci) | 23 645 |

Nejlepší cesta úseku je 1,6× až 3,6× pomalejší než slovo po slovu: drží stopy všech slov úseku (po řádku se vejdou do `KEEP_BYTES`, celá stránka u 68 a více stavů ne, pak jde úsek dvakrát). Součet byl před přepsáním do lineární domény 4 074 slov/s u Programu 0 (log2-součet na každou položku), teď 23 645.

**Rozpočet stavů a L2:** `asm.DEFAULT_STATE_BUDGET` 1 285 stavů (tabulka LETTER do poloviny L2 512 KiB); `Compiled.describe()` nově hlásí i součet tabulek všech bloků proti L2 (`OVER L2`). Program 0: 4 stavy (tabulka LETTER 816 B; s chybami nebo volbou kusu 2 448 B, se vším 7,3 kB), posun zobáčku 16 stavů (9,8 kB); slovo = krok 272 stavů, LETTER 55 kB, WORD 721 kB (13 voleb koncovky) = **přes L2** (hlášeno). Data tabulek programu (pole vrstvy 1 pro `TAB`, `ITEM` / `BENCHCELL`) 1 až 2 MB, čtou se jen při stavbě tabulek, ne ve smyčce čtení. W mřížky z obálky pro f66r + f58r 3,5 MB (řádky × kusy světa × pohledy, float32); slovo čte jen své řádky.

## Co chybí

- hledání děr ve velkém (natočení × ORIGIN × pohled × přepínače) jako rodina pro pool; tady jen `--search` při jednom natočení;
- další tahy písaře z požadavků (najdi týž znak na prstenci 4 jako vstup, pod tím a o k doprava jako tah s parametrem), dva druhy ukazatele jako díra programu nad Programem 0 (dnes strana SIDE), kotvy zobáčků jako seznam v konfiguraci (dnes `geometry_vm.ANCHORS`);
- prstenec 2 jako výstup (přepínač), rodina `a` jako počitadlo (`a + k × i + n` v programu nad obálkou);
- W jako řídká tabulka (dnes hustá řádky × 533 kusů × pohledy);
- `CHOOSE` chyb písaře nad tolerancí W skoro nic nepřidá; ceny chyb a skluzu jsou ručně zvolené.

## Soubory

| soubor | co |
|---|---|
| `vm2.c` | jádro (freestanding, bez alokací): interpret ×2, `vm2_table`, `vm2_decode`, `vm2_forward`, `vm2_exec_trace`; vrstva 3 `vm2_segments` (nejlepší cesta přes úsek, součet přes cesty) |
| `vm2_lib.py` | sestavené jádro (generované `python -m vm2 build`) |
| `asm.py` | model programu, textový tvar, kompilátor a kontroly, rozpočet a velikosti (i proti L2) |
| `core.py` | ctypes dveře, `World`, `Machine` (tabulky v mezipaměti), `Lattice`, `Text`, `decode`, `forward`, `sections` |
| `macros.py` | dnešní opcody z osmi instrukcí, `tick` |
| `legacy.py` | profil legacy: starý program → VM2, díry ze starých bloků, svět a mřížka ze staré `Machine` |
| `views.py` | pohledy z tabulek vrstvy 1; pohledy přepínačů (sousedé, lavice, posun, dvojčata) |
| `segments.py` | úseky (vrstva 3) |
| `lattices.py` | obálka jako vstup, graf čtení slova, profil `wheel`, váhy (cena pro člověka, chyby) |
| `program0.py` | Program 0 a přepínače vrstvy 4, slovo = krok, první znak → natočení |
| `check.py` | planty s lokálními chybami písaře, čtení zpět, nula |
| `run0.py` | Program 0 nad rukopisem (`python -m vm2 program0`) |
| `outer.py` | krok bez písmene: program vnější vrstvy nad rukopisem (`python -m vm2 outer`), čtení se zlomy, výpis v polohách kola |
| `trace.py` | JSONL |
| `gate.py`, `oracle_vm1.c` | brána |
| `examples/program0.vm2` | Program 0 ze zadání (bez přepínačů) |
| `examples/two_pieces.vm2` | ukázka programu bez písmene: dva kusy na slovo při jedné poloze niti |

Testy: `tests/vm2/` (`timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/vm2 -q`, asi 50 s): `test_sections.py` (vrstva 3 proti výčtu všech cest), `test_layer34.py` (planty každé funkce, negativní kontrola, nula, úseky z jeho čtení).

Na pool jde `scripts/vm2/` od 2. 11. (`pool/lamac_bootstrap.BUNDLE_SUBDIRS`; `.py` a `.json`, jádro ve `vm2_lib.py`, `vm2.c` a `examples/*.vm2` zůstávají doma).
