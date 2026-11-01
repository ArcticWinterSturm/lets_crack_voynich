# 2026-11-01 vm2_gate

```toml
jmeno = "vm2_gate"
datum = 2026-11-01
rodina = ""
co = "Brána VM2: profil legacy (stará VM přes makra osmi instrukcí) proti staré VM, tři patra"
otazka = "Dělá jádro VM2 s dnešními opcody jako makry přesně to, co stará VM (wheel_vm.c)? Brána = 0 rozdílů; rozdíl opravuje makro, ne referenci."
mira = "Patro 1: přechodové tabulky LETTER a WORD (u vlny 1 i WORD0) proti tabulkám staré VM (orákulum vyvede compile_letter a word_map ven, wheel_vm.c přeložený beze změny). Patro 2: zápis latiny na f66r, jednotky každého slova a počet písmen, nebo stejné odmítnutí. Patro 3: čtení zpět, písmena a stav před a po každém slově shodně, hodnota konce slova v 1e-9 relativně."
nula = "Nemá (shoda, ne měření)."
kontrola = "Sonda před během: jeden program lidského prostoru shodně na f66r; vzorek každého 499. programu lidského prostoru a dvou dávek vlny 1 ve všech třech patrech shodně. Kopie vm_decode v orákulu (kvůli hodnotě konce slova) se každý 25. program porovná s vlastním decode staré VM."
skript = "scripts/vm2/gate.py"
skripty = ["scripts/vm2/gate.py", "scripts/vm2/oracle_vm1.c", "scripts/vm2/legacy.py", "scripts/vm2/macros.py", "scripts/vm2/vm2.c"]
commit = "f16ccd65"
verdikt = "platí"
vysledek = "platí: 0 rozdílů ve všech třech patrech. Tabulky: 395 280 programů (10 368 strojů vlny 1, 384 912 kombinací lidského prostoru), 260 393 448 288 položek. Zápis: 72 180 programů, 21 026 700 slov. Čtení zpět: 72 740 programů (vlna 1, 61 812 živých lidského prostoru, 560 na plantech wheel_vm_known), 20 876 380 slov, písmena, stavy i hodnota konce slova shodně."
fakta = []
soubory = ["vm2_gate_tables_0_run.txt", "vm2_gate_tables_1_run.txt", "vm2_gate_forward_run.txt", "vm2_gate_decode_0_run.txt", "vm2_gate_decode_1_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka vm2_core, 1. 11. 2026)"
```

**Co se porovnává.** Program staré VM (obraz `wheel_vm.assemble`) přeložený do VM2 (`scripts/vm2/legacy.py`: statické registry jako díry, kurzor jako stav, dnešní opcody jako makra osmi instrukcí `scripts/vm2/macros.py`) na světě, stránce a skórovači staré `Machine` (jedno čtení slova `Page.canonical`, první čtení kusu, staré pohledy). Reference je stará VM sama: `scripts/vm2/oracle_vm1.c` `#include`-uje `scripts/wheel_vm.c` beze změny a vyvede smyčky `compile_letter` a `word_map` ven; zápis jde přes starou `Machine.forward`.

**Sada.** Patro 1: vlna 1 = 216 dávek × 4 programy (směr, sense) × 17 počátků abecedy, WORD0 pro všech 10 368 strojů na událostech f66r; lidský prostor = všech 384 912 kombinací `wheel_vm.HUMAN_AXES` s jednotkou `letter` (i mrtvé; dvojče `verbose` má tytéž tabulky, jednotka mění jen úseky stránky) × 17 počátků, `1|2|3|4` × D2 ∈ {0, 5, 34, 67}. Patro 2: všech 10 368 strojů vlny 1 (latina plantu v délkách slov f66r i po slovech; verbose písmeno na slovo) a všech 61 812 živých programů lidského prostoru při vylosovaném nastavení (počátek, D2, B po řádku, značky; seed 1101). Patro 3: f66r (vlna 1 a živý lidský prostor při témž losu) a planty `wheel_vm_known` (jeho seed a pořadí losů, tři fáze, celý prostor pravého programu, text i náhodná slova, nastavení zapsané při šifrování).

**Výsledek (platí).** 0 rozdílů.

| patro | programy | porovnáno | rozdíly | čas (12 procesů, x86) |
|---|---|---|---|---|
| tabulky LETTER / WORD / WORD0 | 395 280 | 260 393 448 288 položek | 0 | 1 465 + 1 627 s |
| zápis | 72 180 | 21 026 700 slov | 0 | 103 s |
| čtení zpět | 72 740 | 20 876 380 slov | 0 | 1 625 + 1 576 s |

Odmítnutí na obou stranách se v sadě nevyskytla (žádný program neodmítla stará VM ani VM2, žádný zápis nebyl `Unwritable`). Rychlost nativního čtení zpět na téže sadě (jedno jádro): stará VM 1 059 až 1 084 slov/s, VM2 3 331 až 3 358 slov/s.

**Meze.** Stará VM nevydává hodnotu konce slova; porovnává se s kopií jejího `vm_decode` v orákulu (stejný kód, jeden výstup navíc), kopie je hlídaná proti originálu každý 25. program. Na D2 je v patře 1 vzorek 4 hodnot (v patře 2 a 3 los). Jednotka `verbose` v patře 1 jen přes dvojče. Shoda platí pro profil legacy; jiný profil abecedy (všechna čtení slova, `sh`/`ch` jako znaky kola) je jiná mřížka, ne táž brána.

**Soubory.** `vm2_gate_tables_0_run.txt`, `vm2_gate_tables_1_run.txt` (patro 1 ve dvou dílech, `--part 0/2`, `1/2`: každý druhý úkol), `vm2_gate_forward_run.txt`, `vm2_gate_decode_0_run.txt`, `vm2_gate_decode_1_run.txt` (výpisy), `*_err.txt` (průběh).
