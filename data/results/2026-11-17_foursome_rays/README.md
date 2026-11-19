# 2026-11-17 foursome_rays

```toml
jmeno = "foursome_rays"
datum = 2026-11-17
co = "Čtyři písmena, každé ve své kopii řady, a co leží nad nimi a pod nimi, když kolo stojí; po slově se něčím pootočí"
otazka = "Když kolo stojí v jednom natočení a k-té písmeno čtveřice je znak k-té čtvrtiny řady, jehož paprsek uřízne kus na prstenci 1, 3 nebo 4: píše pořadí čtvrtin dokola víc slov než jiná pořadí?"
mira = "Prstence 3 a 4 otočené holým zobáčkem `v` na znak řady (68 × 68 natočení), prstenec 1 jak je nakreslený. Slova napsaná v řadě: každý řádek při svém nejlepším natočení, každá stránka při svém nejlepším, a každý řádek pod nejlepším pravidlem kroku (po každém slově každý otočný prstenec o 0, 1 nebo 2 znaky řady, jedno pravidlo pro všechny stránky)."
nula = "Ostatní pořadí čtyř různých čtvrtin a pořadí, která drží jednu čtvrtinu: totéž hledání, táž volnost."
kontrola = "Zasazený text: 30 řádků psaných pod pořadím 1234, natočení losované na řádek, bez chyb: `foursome_rays_plant_whole_run.txt` (prošla), `foursome_rays_plant_cut_run.txt` (neprošla); tests/analysis/test_foursome_rays.py"
skript = "scripts/analysis/kolo/foursome_rays.py"
commit = "viz git log"
verdikt = "ne pro kusy `whole` (celá položka), kde má míra sílu (se slovem jako čtveřicí slabý náskok pořadí dokola, 14 slov z 1 135); s řezanými kusy (`cut`) míra pořadí čtvrtin nevidí a rukopis se na ní nepouštěl"
vysledek = "Kusy `whole`, natočení držené na řádek, z 1 135 slov: přes slova dokola 461 a 473, křížem 461 až 474, jedna čtvrtina 395 až 471; slovo jako čtveřice dokola v průměru 362,0, křížem 348,3. Kontrola: `whole` pravé pořadí 270 z 270, ostatní nejvýš 167 (prošla); `cut` ostatní 266 až 270 (neprošla)."
fakta = ["I337"]
soubory = ["foursome_rays_plant_whole_run.txt", "foursome_rays_plant_cut_run.txt", "foursome_rays_whole_34_on_run.txt", "foursome_rays_whole_34_word_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 17. 11. 2026)"
```

**Otázka.** RemoteFox 17. 11. 2026, k první zkoušce (`data/results/2026-11-17_dial_foursome/`): „napad byl spis ze proste priradis pismeno, ne ze na nej jedes zobackem, proste pri nejaky rotaci kol se podivas co je pod / nad tema pismenama a to pak opisujes“ a „jo, a pak proste otocis necim“. Písmena tedy kolem netočí: kolo stojí, písmeno je znak řady ve své čtvrtině a opisuje se, co jeho paprsek protíná na prstencích nad ním a pod ním; po opsání se něčím pootočí.

**Kontrola rozhodla, co jde měřit.**
- Kusy `cut` (celá položka nebo část před či za paprskem): text psaný pořadím 1234 napíše pravé pořadí celý (270 z 270 slov), ale ostatních pět pořadí taky skoro celý (266 až 270) a jedna držená čtvrtina 244 až 255; jedno natočení držené přes všech 30 řádků, z nichž každý byl psaný jiným, 239 až 250. Dokud písmeno není určené (kterýkoli ze 17 znaků čtvrtiny, kterýkoli prstenec, kterýkoli řez), na pořadí čtvrtin ani na natočení skoro nezáleží. Neprošla, rukopis se nepouštěl.
- Kusy `whole` (jen celá položka): pravé pořadí 270 z 270, ostatní pořadí 158 až 167, držená čtvrtina 101 až 122, jedno natočení přes všechny řádky 145. Prošla.

**Verdikt pro `whole`: ne.** Čtyři stránky jeho čtení, 1 135 slov (`foursome_rays_whole_34_on_run.txt`, `foursome_rays_whole_34_word_run.txt`):

| počítání | pořadí | natočení držené na řádek | držené na stránku | nejlepší krok po slově |
|---|---|---|---|---|
| přes slova | dokola (1234, 1432) | 461, 473 | 365, 382 | 458, 473 |
| přes slova | křížem (4 pořadí) | 461 až 474 | 354 až 383 | 460 až 472 |
| přes slova | jedna čtvrtina | 395 až 471 | 356 až 429 | 390 až 461 |
| slovo je čtveřice | dokola (8 pořadí) | 345 až 384 | 237 až 309 | 343 až 377 |
| slovo je čtveřice | křížem (16 pořadí) | 325 až 378 | 220 až 280 | 322 až 378 |
| slovo je čtveřice | jedna čtvrtina | 395 až 471 | 356 až 429 | 390 až 461 |

- S počtem přes slova pořadí dokola nepíše víc než pořadí křížem; na zasazeném textu byl rozdíl 270 proti nejvýš 167.
- Se slovem jako čtveřicí je pořadí dokola v průměru o 14 slov výš (362 proti 348 na řádek, 260 proti 241 na stránku, 359 proti 348 s krokem), rozsahy se překrývají, na směru nezáleží (po směru řady 345 až 371, proti 345 až 384) a jedna držená čtvrtina píše víc než obojí. Slabé, bez nuly, která by řekla, kolik takový rozdíl dá náhoda; nestavět na tom.
- Krok po slově nepřidá nic proti natočení drženému na řádek.
- 580 až 661 slov z 1 135 se nenapíše při žádném natočení: celé položky kola text většinou nepíše.

**Meze.**
- Natočení jen „holý zobáček prstence na středu znaku řady“ (68 na prstenec), otočné jen prstence 3 a 4; která značka se staví a že prstenec 1 stojí, je volba agentky. Kombinace 1,3 a 1,4 skript umí (`--turning`), nepuštěné.
- Krok přichází po slově, ne po čtveřici uvnitř slova; s počtem `word` je to totéž.
- Písmeno opíše jeden kus z jednoho prstence. Přísnější podoba, kde paprsek dává pevný výstup ze všech prstenců naráz (68 výstupů na natočení), není postavená; on na otázku, jestli se opisuje všechno, nebo jeden prstenec, zatím neodpověděl.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py plant --pieces whole --lines 30
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py plant --pieces cut --lines 30
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py run --pieces whole --turning 3,4 --count on
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/foursome_rays.py run --pieces whole --turning 3,4 --count word
```
