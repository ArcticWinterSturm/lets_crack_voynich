# 2026-11-24 last_orders

```toml
jmeno = "last_orders"
datum = 2026-11-24
co = "Pravidla s pootočením z vlastnosti slova těsně před (`*.last`) čtená s DANÝM pořadím abecedy na řadě ze seznamu 191 pořadí (rodina pro pool, nezařazená)"
otazka = "Pravidla, kde kolo má po slově jen pár poloh podle toho, čím skončilo slovo před (vysoký znak, poslední znak, konec na y), untwist nesoudil: zasazená latina se vrátila u pětiny kusů. Dají se soudit, když se pořadí abecedy nehledá, ale vezme ze seznamu, a učí se jen tabulka symbol → řádek?"
mira = "Model: písmeno leží na místě řady 0..16 podle pořadí; řádek tabulky = místo písmene + pootočení (mod 17), pootočení dává pravidlo z napsaného slova před, první slovo řádku bez pootočení. Tabulka symbol → řádek se učí EM (state_sweep.fitted bez autoklíče) ze 4 náhodných startů, jazyk je bigram jazyka pořadí nad jeho třídami. Nalezeno = nejlepší start aspoň 0,15 bitu na symbol nad nulou A aspoň 0,15 nad mediánem ostatních pořadí téhož pravidla a řezu. Nalezené jde přes baterii (box.battery, decrypt.measure s nulou words, prvních 4 000 míst) a ukládá se přečtený text."
nula = "Slova každého řádku v jiném pořadí, pootočení přepočítané z toho pořadí, týmž kódem, 4 starty. Druhá reference: ostatní pořadí seznamu pod týmž pravidlem a řezem."
kontrola = "Zasazený text ve tvaru rukopisu (řádky, slova, druhy symbolů a pootočení osmi stránek), bez výplně a bez chyb písaře: (i) pořadí ze seznamu nalezeno 18 z 18; (ii) latina v náhodném pořadí mimo seznam 0 z 90 členů; (iii) zamíchaná slova zasazených textů 0 z 18. Viz níž. tests/analysis/test_last_orders.py"
skript = "scripts/analysis/slovo/last_orders.py nad state_sweep.py, state_more.py, autokey_orders.py, autokey_reader.py, untwist.py"
commit = "viz git log"
verdikt = "hotovo, čeká na deploy a zařazení (kontrola prošla; vzorek rukopisu 0 z 32 a první díl 0 z 64 nad prahem)"
vysledek = "kontrola (i) 18 z 18 (0,974 až 0,997 písmen zpátky, +0,40 až +0,83 nad nulou, +0,16 až +0,52 nad cizími pořadími), (ii) 0 z 90 (nad nulou +0,11 až +0,29, nad ostatními nejvýš +0,049), (iii) 0 z 18 (do +0,010); vzorek rukopisu 32 členů: nad nulou +0,021 až +0,089, nad ostatními nejvýš +0,034; rodina 42 784 členů, 672 dílů, ~185 jádro-hodin"
fakta = []
soubory = ["rates_core_a000_run.txt", "check_i_core_run.txt", "check_i_front_run.txt", "check_i_battery_run.txt", "check_ii_core_run.txt", "check_ii_front_run.txt", "check_iii_core_run.txt", "check_iii_front_run.txt", "sample_manuscript_run.txt", "size_run.txt", "probe_run.txt", "probe_summary_run.txt", "try_last_orders_probe.json"]
data_v_gitu = true
vyplneno = "agentka kola (subagentka), 24. 11. 2026"
```

**Otázka.** RemoteFox 19. 11. 2026 ~16:00 (chat agentky kola): „nevim proc proste neudelame bruteforce pres vsechny stavy. jakoze jeden krok, dva kroky, n kroku. pak bruteforce po autoklicich na X ruznych variant, posledni pismeno, jen nektery znaky skacou a tak. also v tomhle ocekavam praci od tebe“. Volba právě téhle díry a seznam pořadí jsou osy agentky kola, ne jeho. `untwist_sweep` a `untwist_tongues` hledaly řádek symbolu i pořadí abecedy naráz a u pravidel, jejichž pootočení bere málo poloh, skončily pod pravdou (`core` 210 z 1 040 kusů se zasazenou latinou zpátky). Pootočení je tu vidět v napsaném, takže s daným pořadím zbývá jen tabulka.

**Proč nestačí nula ze zamíchaných slov.** Text napsaný pravidlem stojí nad svou nulou pod JAKÝMKOLI pořadím: tabulka pohltí každé pořadí tam, kde kolo stojí v nejčastější poloze, a zamíchaná slova tu shodu rozbijí. V kontrole (ii) stálo nad nulou všech 90 členů s cizím pořadím (+0,11 až +0,29; samotný práh 0,15 nad nulou by jich „našel“ 80). Pravé pořadí se pozná až tím, že stojí i nad ostatními pořadími téhož pravidla a řezu. Obě podmínky byly do výpisu zapsané před čísly.

**Kontrola** (osm stránek `state_sweep` přes `box.sources`: f66r, f58r, f49v, f85r1 jeho čtení, f111r, f76r, f80r, f85r2 ZL; 3 815 symbolů, 46 druhů symbolů na `core`, 49 na `front`; 4 starty pro text i pro nulu).

Podíl startů na hladině pravé tabulky (`rates_core_a000_run.txt`, krok 5, `a000`): `ends_y` 21 z 24, `gallows_place` 24 z 24, `last_place` 24 z 24. Proto 4 starty.

(i) Latina (jednou italština) v pořadí ze seznamu, čtená s ním; kroky 1, 5, 12, řezy `core` a `front`, osm různých pořadí z os a až e (`check_i_core_run.txt`, `check_i_front_run.txt`): nalezeno 18 z 18.

| pravidlo | polohy pootočení | písmena zpátky | nad nulou | nad mediánem 4 cizích pořadí | starty na hladině pravdy |
|---|---|---|---|---|---|
| `gallows_place` | 4 | 0,974 až 0,997 | +0,41 až +0,61 | +0,25 až +0,36 | 4 ze 4 |
| `last_place` | 12 | 0,985 až 0,996 | +0,46 až +0,83 | +0,28 až +0,52 | 4 ze 4 |
| `ends_y` | 2 | 0,976 až 0,986 | +0,40 až +0,43 | +0,16 až +0,19 | 3 až 4 ze 4 |

Baterie na třech zasazených textech (`check_i_battery_run.txt`, `core`, krok 5): latinské dva čte (E 0,65, z +40,7 a +6,3; řešič „in hoc libro con te n t a cui liber dicitur se c re tum secreto r u m…“); italský text dá latinskému slovníku E 0,42 a test A říká occitan.

(ii) Latina v náhodném pořadí mimo seznam, čtená 11 latinskými pořadími seznamu pod týmž pravidlem a `a000` pod kroky 2, 7, 11, 16 (`check_ii_*_run.txt`; tři pravidla, krok 5, oba řezy): nalezeno 0 z 90. Nad nulou +0,11 až +0,29, nad mediánem ostatních nejvýš +0,049.

(iii) Zasazené texty z (i) se slovy řádků v jiném pořadí (`check_iii_*_run.txt`): nalezeno 0 z 18; nad nulou −0,013 až +0,010, nad cizími pořadími −0,008 až +0,010. Šum hladin je tedy ~0,01.

**Vzorek rukopisu** (`sample_manuscript_run.txt`; pořadí `a000`, `c001`, `d000`, `e000` × `ends_y` krok 5 a 1, `gallows_place` krok 5, `last_place` krok 5 × `core`, `front`): 0 z 32. Nad nulou +0,021 až +0,089, nad ostatními pořadími nejvýš +0,034 (`d000 last_place.last.line.5 front`). Baterie na rukopisu neběžela, práh nikdo nepřekročil. Rukopis stojí v modelu ~0,9 bitu na symbol nad zasazenou latinou (−4,0 proti −4,9), stejně jako u `autokey_orders`.

**Rodina** (`size_run.txt`): 7 vlastností slova před, jejichž pootočení bere málo poloh (`gallows`, `gallows_place`, `last_place`, `first_place`, `ends_y`, `q`, `a`) × krok 1 až 16 × úsek řádek = 112 pravidel; × 2 řezy × 191 pořadí = 42 784 členů na osmi stránkách. Pořadí a jeho krok řady (místo → a × místo) jsou totéž pořadí pod jiným krokem pravidla, seznam drží jednoho zástupce, proto se čtou všechny kroky. Díl = jedno pravidlo a řez pod každým třetím pořadím seznamu (63 až 64 pořadí rozprostřených přes osy), 672 dílů, job soubor `data/last_orders_jobs.txt` (672 řádků, jména `last_orders_NNNN`).

Díl ukládá ke každému členu surová čísla (každý start, nula). Po přečtení dílu jde baterie na členy 0,15 nad nulou i 0,15 nad mediánem ostatních členů dílu. První pořadí dílu čte i svůj zasazený text (jeho pravidlo, jeho pořadí, tvar textu) stejnou cestou proti 4 cizím pořadím, v každém 25. dílu i přes baterii. `summary` počítá odstup od mediánu VŠECH ostatních pořadí téhož pravidla a řezu přes všechny díly, vypíše členy +0,10 nad ostatními, které nalezené nejsou (k opakování s jiným semínkem, kvůli dvoupolohovým vlastnostem), a po vlastnostech medián a nejvyšší odstup od nuly (text psaný pravidlem stál v (ii) aspoň +0,11 nad nulou pod každým pořadím).

**Zkouška cesty úlohy** (první řádek job souboru pod jménem `try_last_orders_probe` s checkpointem, jedno vlákno; `probe_run.txt`, `try_last_orders_probe.json`, `probe_summary_run.txt`): díl 0 (`gallows.last.line.1 core`, 64 pořadí), registrace `726c05e4867400d3`. Zasazený text `a000`: +0,440 nad nulou, +0,178 nad cizími pořadími, 0,977 písmen zpátky, baterie E 0,65 (z +12,0), test A latin, čte „is hoc libro con te n t a cui liber dicitur se c re tum secreto r u m…“; 381 s. 64 členů: 919 s, nad nulou medián +0,029, nejvýš +0,048, nad ostatními pořadími nejvýš +0,020 (`c034`), nalezeno 0.

**Cena** (jedno jádro x86): člen ~14 s, díl ~16 min, každý 25. díl ~22 min (baterie na zasazeném textu ~6 min); celkem ~185 jádro-hodin, plus ~7 min baterie na každý nalezený člen.

**Meze.**
- Osm stránek, z toho čtyři ZL; jedna tabulka na celý text; jazyk bigram; pootočení celé tabulky o místa řady 17; jen režim `last` a úsek řádek (první slovo řádku bez pootočení; úsek `page` se liší jen u prvního slova řádku a zkoušený není).
- U `ends_y` (dvě polohy) přelézá pravé pořadí práh 0,15 nad cizími pořadími jen o 0,01 až 0,04; kontrola (i) měla 4 cizí pořadí, rodina jich má 190. `gallows`, `first_place`, `q`, `a` v kontrole nebyly, soudí je zasazené texty dílů.
- Pořadí blízké pravému čte skoro stejně (zasazené `a006`, cizí `a000` o 0,05 až 0,13 níž; zasazené `a000`, cizí `a001` o 0,0003 níž): nalezené pořadí je třída blízkých pořadí, ne jedno.
- Zasazené texty jiných jazyků než latiny baterie nečte (řešič a slovník jsou latinské); tam rozhodují odstupy a písmena zpátky.
- Pořadí mimo seznam rodina nenajde (kontrola ii). Že by ho prozradil odstup všech členů od nuly (podlaha +0,11), je úsudek z latiny, tří vlastností a kroku 5, ne změřená vlastnost rodiny.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py check --which i --cuts core
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py run --part 0 --job try_last_orders_probe --checkpoint results/2026-11-24_last_orders/try_last_orders_probe.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/last_orders.py summary checkpoints/last_orders_*.json
```
