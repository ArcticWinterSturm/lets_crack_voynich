# 2026-11-18 move_reader

```toml
jmeno = "move_reader"
datum = 2026-11-18
co = "Je slovo posun kola? Čtenář pro šifru se stavem, zkoušený na textu"
otazka = "Když symbol textu neznačí písmeno, ale posun po řadě (otevřené písmeno je místo, kam se došlo), nebo když po slově na `-y` značí místo a jinak posun: nese pořadí slov v řádku jazyk?"
mira = "Slovo rozřezané na jednotky (předpona, jádro, počet `e`, koncovka; A13, A16), jednotka jako symboly podle schématu. Skrytý řetěz písmen v 17 třídách s bigramem jazyka (`box.battery.models`), tabulka [posun nebo písmeno][symbol] učená EM z osmi náhodných startů. Log2 věrohodnost textu na symbol pro čtenáře `move` (symbol = posun), `letter` (symbol = písmeno) a u schémat se švem `seam` (po `-y`, `-d` a na začátku řádku místo, jinak posun)."
nula = "Slova každého řádku v jiném pořadí, učeno znovu stejným kódem. K tomu texty vylosované z řetězu symbolů rukopisu samého (`chain`): jen vazba symbolu na předchozí symbol, nic jiného."
kontrola = "Latina mimo model zapsaná tak, jak čtenář čte (posuny s homofony; bez stavu s homofony; podle švu), stejné řádky a počet symbolů jako text; čtenář musí vrátit písmena. tests/analysis/test_move_reader.py"
skript = "scripts/analysis/slovo/move_reader.py"
commit = "viz git log"
verdikt = "ne: rukopis má pod čtenářem posunů desetinu toho, co zasazená latina, a stejně nebo víc dá text vylosovaný jen z vazby sousedních symbolů rukopisu; smíšený čtenář podle švu nic"
fakta = ["I338"]
soubory = ["move_reader_chain_run.txt", "move_reader_core_by_seam_eight_seam_run.txt", "move_reader_core_his_run.txt", "move_reader_core_eight_both_run.txt", "move_reader_front_eight_run.txt", "move_reader_unit_eight_run.txt", "move_reader_front_by_seam_eight_seam_run.txt", "move_reader_languages_run.txt", "move_reader_core_by_seam_eight_run.txt", "move_reader_front_by_seam_eight_run.txt", "move_reader_core_eight_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 18. 11. 2026)"
```

**Otázka.** RemoteFox o kole: „otoč kolo po každém znaku co zapíšeš … znak by mi řekl o kolik“. Vzato doslova: co je napsáno, neříká písmeno, ale o kolik míst řady se jde od minulého písmene k dalšímu; otevřený text je průběžný součet po řádku. Takový text nemá četnosti písmen a jeho sousední slova na sebe nenavazují, takže ho řešič záměny nepřečte. Nezávislá recenze téže noci (sonda mimo repo) ukázala, že stav po každém kusu je nutný: totéž slovo hned za sebou má rukopis stejně často jako po zamíchání, otevřené texty skoro nikdy.

K tomu jeho věta z 18. 11. o švu: „no ten sev neco rika spis o kvadrantech kde z kola se to bere ne? nebo o postupu? to co popisujes zni jako rotace kol“. Čtení „postup“ (hypotéza agentky): po slově na `-y` nebo `-d` a na začátku řádku se kolo nastavuje znovu (symbol = místo řady), po jiném konci se pokračuje z místa (symbol = posun). To je čtenář `seam`.

**Verdikt: ne.** Osm stránek (čtyři jeho čtení: f66r, f58r, f49v, f85r1; čtyři ZL: f111r, f76r, f80r, f85r2), 3 820 symbolů, latina. Bity na symbol nad slovy řádku v jiném pořadí:

| schéma | symbolů | zasazená latina svým čtenářem (písmena zpátky) | rukopis jako posun | rukopis jako písmeno |
|---|---|---|---|---|
| `core` (jádro s počtem `e`) | 46 | posuny +0,490 (0,98); bez stavu +0,315 (0,95) | +0,052 | +0,029 |
| `front` (předpona a jádro) | 49 | posuny +0,482 (0,98); bez stavu +0,306 (0,95) | +0,051 | +0,030 |
| `unit` (jádro s počtem a koncovka) | 136 | posuny se nenašly (0,10); bez stavu +0,246 (0,83) | +0,032 | +0,038 |
| `front|seam`, čtenář `seam` | 99 | podle švu +0,369 (0,96) | +0,003 (z 0,9) | |
| `core|seam`, čtenář `seam` | 102 | podle švu +0,332 (0,95) | +0,004 (z 1,2) | |
| `core`, jen jeho čtyři stránky (1 577 symbolů) | 36 | posuny se nenašly (0,29); bez stavu +0,273 (0,86) | nesoudí se (+0,025) | +0,014 |

- Rukopis má pod čtenářem posunů asi desetinu toho, co skutečná šifra tohohle druhu.
- **Kontrola řetězem** (`move_reader_chain_run.txt`): text vylosovaný jen z vazby symbolu na předchozí symbol rukopisu dá čtenáři posunů +0,054 až +0,067 a čtenáři písmen +0,048 až +0,053 (tři losy), rukopis +0,048 a +0,027. Co čtenář posunů na rukopisu vidí, je tedy šev a jemu podobné vazby prvního řádu, ne šifra s posuny. Že je čtenář posunů nad čtenářem písmen, nic neznamená.
- Smíšený čtenář podle švu: zasazený text přečte (0,96 písmen), rukopis nad nulou nestojí.
- **Jazyky** (`move_reader_languages_run.txt`, schéma `core`, 27 jazyků baterie, tři nuly na jazyk): čtenář posunů +0,033 (rétorománština, furlanština) až +0,055 (navarrština), latina +0,043; čtenář písmen +0,020 až +0,033. Žádný jazyk nevyčnívá; rozdíly jsou v šumu startů.
- U schémat se značkou švu (`front|seam`, `core|seam`) vycházejí čtenáři `move` a `letter` výš (+0,108 až +0,136 a +0,03 až +0,06). Je to artefakt značky: značka slova plyne z konce slova před ním, takže přeházení slov ji rozbije.

**Kontrola a meze nástroje.**
- Asi polovina náhodných startů učení zasazenou tabulku najde celou (0,96 až 0,98 písmen zpátky), zbytek skončí v ničem a mezi tím nic neleží; bere se nejlepší z osmi.
- Čím víc symbolů na stejný text, tím hůř: při ~45 symbolech na 3 820 míst kontrola prochází, při ~100 a 136 už čistá kontrola posunů ne. Na jeho čtyřech stránkách samotných (1 577 symbolů) je nástroj na hraně.
- Abeceda leží na řadě v pořadí 17 tříd `box.plaintext.latin17` (předpoklad testu A baterie). Jiné rozložení písmen na řadě nástroj nezkouší.
- Schémata o dvou symbolech na jednotku (`core,ending`, `front,ending`; 7 640 symbolů) se do dvou a půl hodiny na běh nevešla a výpis nemají; nespočítáno.
- Jeden symbol nese jedno písmeno; „každý znak má svůj krok a slovo posune kolo o součet“ se učit nepodařilo (sonda mimo repo, kontrola neprošla), takže o té podobě výsledek neříká nic.
- Tři dřívější podoby téhož pokusu kontrolou neprošly a nejsou v repu: tvrdé hledání posunů (krokové i žíhání), čtenář bez jazyka (přechody učené taky) a kroky po znacích.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py run --scheme core
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py run --scheme "front|seam"
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py chain --scheme core --nulls 4
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/move_reader.py languages --scheme core --nulls 3
```
