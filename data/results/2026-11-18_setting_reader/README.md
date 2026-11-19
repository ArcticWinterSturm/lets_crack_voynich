# 2026-11-18 setting_reader

```toml
jmeno = "setting_reader"
datum = 2026-11-18
co = "Nastavuje se kolo pro řádek znovu? Čtenář se skrytým pootočením kola, které sdílejí řádky jedné značky"
otazka = "Když se kolo na začátku řádku nebo stránky přetočí, jedna tabulka přes všechny stránky text nepřečte, ani kdyby tvar šifry byl správně. Čte se text, když každá značka (první znak řádku, stránka) dostane vlastní pootočení tabulky o 0 až 16 míst?"
mira = "Skrytý řetěz písmen a tabulka [místo][symbol] z move_reader (schéma `core`), ke každé značce skryté pootočení sečtené v učení (EM, šest startů). Log2 věrohodnost textu na symbol proti téže tabulce bez pootočení."
nula = "Značky rozdané mezi řádky znovu (dva losy); slova řádku v jiném pořadí; a místo 17 pootočení 17 rozdaných pořadí řádků tabulky (`mixed`): řádky jedné značky, které jen píšou jiná slova, z něj získají stejně, otočené kolo ne."
kontrola = "Latina mimo model zapsaná s tajným pootočením pro každou značku textu. tests/analysis/test_setting_reader.py"
skript = "scripts/analysis/slovo/setting_reader.py"
commit = "viz git log"
verdikt = "ne: značky řádky třídí (pravé značky nad rozdanými +0,040 a +0,087 bitu na symbol), ale rozdaná pořadí řádků tabulky dají totéž co pootočení (−0,009 a −0,005; u zasazené latiny je pootočení o +0,31 výš) a pořadí slov pod tím jazyk nenese"
vysledek = "Čtenář písmen, první znak řádku / stránka: pravé značky nad rozdanými +0,040 / +0,087, pootočení nad rozdanými pořadími řádků tabulky −0,009 / −0,005, nad slovy v jiném pořadí +0,019 / −0,000; zasazená latina pootočení nad rozdanými pořadími +0,310 / +0,307, písmena zpátky 0,989 / 0,986."
fakta = ["I340"]
soubory = ["setting_reader_first_core_run.txt", "setting_reader_page_core_run.txt", "setting_reader_first_core_mixed_run.txt", "setting_reader_page_core_mixed_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 19. 11. 2026)"
```

**Otázka.** RemoteFox 10. 11. 2026 o znaku přilepeném na začátek řádku: „pismeno je realne nejaky nastaveni, ktery ti rika at pretocis kola na tohle … casto byva na zacatku odstavce a kdybych to delal ja, tak si udelam nastaveni presne tam“; 11. 11. o f66r: „asi meni nastaveni po kazdym radku“. Že nastavení je pootočení celé tabulky o počet míst, doplnila agentka.

**Verdikt: ne.** Osm stránek (čtyři jeho čtení, čtyři ZL), schéma `core`, 3 820 symbolů, 46 druhů, latina, čtenář písmen (`_mixed_run.txt`):

| značka | text | pootočení dá | pravé značky nad rozdanými | pootočení nad rozdanými pořadími řádků | nad slovy v jiném pořadí | písmena zpátky |
|---|---|---|---|---|---|---|
| první znak řádku (14) | zasazená latina | +0,480 | +0,484 | +0,310 | +0,403 | 0,989 (s rozdanými značkami 0,07 a 0,08) |
| | rukopis | +0,035 | +0,040 | −0,009 | +0,019 | |
| stránka (8) | zasazená latina | +0,438 | +0,452 | +0,307 | +0,368 | 0,986 (0,12 a 0,09) |
| | rukopis | +0,074 | +0,087 | −0,005 | −0,000 | |

- Kontrola prošla: tajná pootočení se najdou všechna (až na společný posun, který nic nemění) a s rozdanými značkami se nenajde nic.
- Rukopis: značky něco nesou, ale stejně mu poslouží 17 náhodných pořadí řádků tabulky. Je to třídění řádků podle slovníku, ne otočené kolo: u stránek dostanou stejné pootočení f111r s f76r; u prvního znaku mají `d`, `q`, `s`, `o`, `y` jedno společné a jiné jen `p`, `t`, `k`, `sh`, `ch`, `l`, tedy hlavně začátky odstavců (I321).
- Pořadí slov v řádku pod tím jazyk nenese (u stránek 0,000).

**Meze.**
- Čtenář posunů (`one disc`) s pootočením kontrolou neprošel (písmena zpátky 0,09 a 0,16; `setting_reader_{first,page}_core_run.txt`), o rukopisu z něj neplyne nic.
- Značka `line` (každý řádek sám) a schémata o dvou symbolech nepuštěná.
- Abeceda na řadě popořadě, latina, čtyři z osmi stránek ZL.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/setting_reader.py run --labels first --scheme core --restarts 6 --readers letters
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/setting_reader.py run --labels page --scheme core --restarts 6 --readers letters
```
