# 2026-11-19 step_reader

```toml
jmeno = "step_reader"
datum = 2026-11-19
co = "Točí se kolo po každém slově o pevný krok? Čtenář pro takovou šifru, zkoušený na textu"
otazka = "Když se kolo po každém slově pootočí o stejný krok, ať je písmeno jakékoli, píše se totéž slovo na dalším místě pro jiné písmeno a sousedi na sebe nenavazují; čtenáři bez kroku takový text nepřečtou. Čte se rukopis pod některým krokem 1 až 16?"
mira = "Skrytý řetěz písmen a tabulka [místo nebo posun][symbol] z move_reader (čtenáři `letters`, `one disc`), n-té slovo úseku čtené tabulkou pootočenou o n × krok; úsek řádek nebo stránka; schémata `core` a `front`. Pro každý krok vlastní tabulka (EM, čtyři starty), log2 věrohodnost na symbol; nejlepší krok proti kroku 0."
nula = "Slova každého řádku v jiném pořadí a text z řetězu symbolů rukopisu, každý se svým nejlepším krokem (volba mezi 17 kroky je i v nule)."
kontrola = "Latina mimo model zapsaná s tajným krokem v řádcích textu: tajný krok musí vyjít nejlepší a vrátit písmena. tests/analysis/test_step_reader.py"
skript = "scripts/analysis/slovo/step_reader.py"
commit = "viz git log"
verdikt = "ne: rukopis má pod nejlepším krokem nejvýš +0,016 bitu na symbol nad žádným krokem (v šesti případech z osmi je nejlepší krok 0), text se slovy řádku v jiném pořadí si najde až +0,020; zasazená latina +0,52 až +0,55"
vysledek = "Nejlepší krok nad krokem 0: rukopis nejvýš +0,016 bitu na symbol (`core`, řádek, `letters`, krok 13), v šesti z osmi případů krok 0; slova řádku v jiném pořadí až +0,020; text z řetězu 0; zasazená latina +0,515 až +0,551, tajný krok nejlepší v osmi z osmi."
fakta = ["I342"]
soubory = ["step_reader_core_line_run.txt", "step_reader_core_page_run.txt", "step_reader_front_line_run.txt", "step_reader_front_page_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 19. 11. 2026)"
```

**Otázka.** RemoteFox 10. 11. 2026: „moje představa je něco ve stylu po každém slově otočím tenhle disk o písmeno a tenhle o dva, nebo tak něco (jasný pattern, co se bude opakovat na celou řádku), ne po každém slově otočím všechny disky náhodně“. Dosavadní čtenáři měli stav žádný, daný předchozím písmenem, nebo značkou řádku.

**Verdikt: ne.** Osm stránek (čtyři jeho čtení, čtyři ZL), 3 820 symbolů, latina. „Krok dá“ = nejlepší krok nad krokem 0, bity na symbol; v závorce nejlepší krok:

| schéma, úsek | čtenář | zasazená latina (písmena zpátky) | rukopis | slova řádku v jiném pořadí | text z řetězu |
|---|---|---|---|---|---|
| `core`, řádek | `letters` | +0,519, krok nalezen (0,988) | +0,016 (13) | +0,020 (3) | 0 (0) |
| | `one disc` | +0,515, krok nalezen (0,973) | 0 (0) | +0,006 (15) | 0 (0) |
| `core`, stránka | `letters` | +0,541, krok nalezen (0,992) | 0 (0) | +0,017 (11) | 0 (0) |
| | `one disc` | +0,545, krok nalezen (0,979) | 0 (0) | +0,003 (3) | 0 (0) |
| `front`, řádek | `letters` | +0,544, krok nalezen (0,988) | +0,003 (15) | +0,002 (16) | 0 (0) |
| | `one disc` | +0,519, krok nalezen (0,971) | 0 (0) | 0 (0) | 0 (0) |
| `front`, stránka | `letters` | +0,551, krok nalezen (0,990) | 0 (0) | +0,004 (5) | 0 (0) |
| | `one disc` | +0,532, krok nalezen (0,976) | 0 (0) | 0 (0) | 0 (0) |

- Kontrola je ostrá: tajný krok vyjde nejlepší ve všech osmi případech, druhý nejlepší krok je o 0,33 až 0,51 bitu níž. Čtenář bez kroku z takového textu nevrátí nic (zkouška při stavbě: 0,08 písmen), takže dřívější „ne“ čtenářů bez kroku o tomhle tvaru nic neříkala.
- Rukopis: krok nic nepřidá.

**Meze.** Jeden symbol na jednotku slova (krok pro každý ze dvou disků zvlášť je v rodině pro pool); krok v místech řady o 17, stejný pro celý text; abeceda na řadě popořadě; latina; čtyři z osmi stránek ZL. Širší prostor stavů (krok spolu s autoklíči a vlastnostmi slova): rodina `state_sweep`.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/step_reader.py run --scheme core --anew line
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/step_reader.py run --scheme front --anew page
```
