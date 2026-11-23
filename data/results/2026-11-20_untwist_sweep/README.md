# 2026-11-20 untwist_sweep

```toml
jmeno = "untwist_sweep"
datum = 2026-11-20
co = "Každé pravidlo otočného kola s viditelným pootočením a každý řez slova bez pravidla, odtočené na místa řady bez předpokladu o pořadí abecedy a souzené baterií testů (rodina pro pool)"
otazka = "Rodiny reader_sweep, state_sweep a state_more soudily pravidlo věrohodností učené tabulky s abecedou na řadě popořadě: zamíchanou abecedu neviděly a žádný text nevydaly. Vypadne z rukopisu pod některým pravidlem latina, když se pořadí abecedy nepředpokládá a čtení soudí baterie?"
mira = "Pod pravidlem, jehož pootočení je vidět v napsaném (state_sweep, state_more, skryté 0), stojí symbol na jednom řádku tabulky a místo řady = řádek symbolu − pootočení. Hledá se řádek každého symbolu (šplhání z 20 startů, míra bigram latiny přes písmena míst + kanál homofonů; untwist.py). Co stojí aspoň 0,15 bitu na symbol nad lepší ze dvou nul, a první kus každého dílu vždy, jde přes box.battery.decrypt.measure (testy A, C, d1, d2, E) a ukládá se přečtená latinka."
nula = "Slova každého řádku v jiném pořadí (pootočení přepočítané z přeházených slov), dvakrát; v baterii slova řádku v jiném pořadí (`words`, tři nuly, v kontrole kandidátů šest)."
kontrola = "Každý kus má vlastní latinu položenou na řadu v tajném náhodném pořadí a zapsanou týmž pravidlem; soudí se jen kusy, kde se vrátilo aspoň 0,9 písmen. V každém dílu jde první kus i se zasazenou latinou celou cestou přes baterii; ověřovací běh na čtyřech strojích dal stejná čísla i text. tests/analysis/test_untwist.py, test_untwist_sweep.py"
skript = "scripts/analysis/slovo/untwist_sweep.py"
commit = "viz git log"
verdikt = "ne: žádné pravidlo s viditelným pootočením nedá z rukopisu latinu, ani když se pořadí abecedy na řadě nepředpokládá; u kusů, které prošly baterií, leží ve slovech latinského slovníku nejvýš 0,49 písmen (medián 0,33), u zasazené latiny 0,56 až 0,74"
vysledek = "33 652 kusů, zasazená latina zpátky u 21 466; baterií prošlo 799, z toho 313 souzených: písmena ve slovech slovníku medián 0,334, nejvíc 0,487; text nad lepší z nul nejvíc +0,263 bitu na symbol, medián +0,003."
fakta = ["I359"]
soubory = ["untwist_sweep_run.txt", "candidates_run.txt", "probe_run.txt", "probe.json"]
data_v_gitu = true
vyplneno = "ručně (zápis, 20. 11. 2026)"
```

**Otázka.** RemoteFox 20. 11. 2026 (chat agentky kola): „mno ale od toho mame nejaky ty gradient descent baterie testu a dalsi veci co umi vystupy odprehazet ne?“; „jak doprdele poznate ze jste neco nasly nebo ne?“; „jakoze k cemu je teda cely beh toho co ted resi pool?“; „tohle zapis do skillu jakoze se ma pouzivat pokazdy kdyz zkousime neco bruteforcovat tve. napis controlleru at vsechno z poolu vyhodi a pak se zkoordinuj s controllerem a druhou agentkou at se ty veci ze vcera a dneska daj do poolu znova s timhle“.

**Verdikt: ne.** Osm stránek (čtyři jeho čtení, čtyři ZL), latina, 601 dílů, 297 jádro-hodin.

| řez slova | kusů | zasazená latina zpátky (≥ 0,9) |
|---|---|---|
| `core` | 9 761 | 8 453 |
| `front` | 9 761 | 8 433 |
| `start,end` | 3 457 | 1 021 |
| `high,end` | 3 457 | 1 013 |
| `front,ending` | 2 305 | 739 |
| `core,ending` | 2 305 | 765 |
| `start` | 833 | 376 |
| `high` | 833 | 355 |
| `piece` | 833 | 310 |
| 106 schémat `reader_sweep` bez pravidla (`cut:`) | 106 | 0 |
| `unit` bez pravidla | 1 | 1 |

- **Pravidla.** Text stojí nad lepší ze svých dvou nul nejvíc o +0,263 bitu na symbol (`start,end one.sum.line.8@a+one.sum.line.8@b`), 81 kusů o 0,15 a víc; zasazená latina stojí o 0,3 až 0,4. Baterie z těch kusů čte směs písmen: písmena ve slovech slovníku (test E) nejvýš 0,487, medián 0,334, stejně jako u nul.
- **Kontrola kandidáta** (`candidates_run.txt`, šest nul, hodnoty nul vypsané): `front,ending one.sum.page.6@a+one.sum.page.6@b`: test C (bity latiny na písmeno) text −4,469, nuly −4,74 až −4,77, tedy pořadí slov pod pravidlem něco nese; ale test E text 0,418, nuly 0,39 až 0,45, slova z toho nejsou („ter ii uocem as un c a te lu a ui caue do n i de…“). Zasazená latina v témž řezu a pravidle: písmena zpátky 1,000, E 0,737 proti nulám 0,45, čte „in hoc libro contenta cui liber dici tur secretum secretorum…“.
- **Past dvou symbolů.** U 106 schémat `cut:` bez pravidla dává baterie 0,55 až 0,61 písmen ve slovech slovníku a čte řady krátkých latinských slov („p et usi com ope mel o di rum…“). Není to čtení: slova řádku v jiném pořadí dají totéž (`cut:Pbt|Baicy none`: text 0,560, nuly 0,528 až 0,576), zasazená latina se v těch řezech nevrátí vůbec (0,006 až 0,19 písmen) a její „čtení“ vypadá stejně (0,546). Dva symboly na slovo se přiřadí souhlásce a samohlásce a slovník v té řadě najde krátká slova vždy. Test E je u řezů o dvou symbolech bez nul k ničemu.

**Meze.**
- Třetina kusů se nesoudí: zasazená latina se nevrátila (hlavně řezy o dvou symbolech a pravidla s málo polohami pootočení; všech 106 schémat `cut:`). O těch výsledek neříká nic.
- Jen pravidla s pootočením viditelným v napsaném. Autoklíč na otevřené písmeno (skryté ≠ 0) pokrytý není: pět hledání druhé relace vlákna zasazenou latinu nenašlo, i když míra pravdu pozná.
- Hledání potřebuje text kolem 4 000 symbolů; latina; řešič a slovník baterie jsou latinské.
- Odchylky v checkpointech jsou ze tří nul a u testu E skáčou (některé nuly vyjdou stejně); kandidáta soudit podle `candidates`-ového tvaru s hodnotami nul.
- Čtyři z osmi stránek jsou ZL.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist.py control --scheme core --rule one.sum.line.5 --battery
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_sweep.py summary checkpoints/untwist_sweep_*.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_sweep.py battery checkpoints/untwist_sweep_*.json --piece "front,ending one.sum.page.6@a+one.sum.page.6@b"
```
