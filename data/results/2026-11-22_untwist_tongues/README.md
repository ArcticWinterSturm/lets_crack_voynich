# 2026-11-22 untwist_tongues

```toml
jmeno = "untwist_tongues"
datum = 2026-11-23
co = "Pravidla otočného kola s viditelným pootočením a řezy slova čtené znovu silnějším hledáním (trojice písmen) a ve 27 středověkých jazycích baterie (rodina pro pool)"
otazka = "untwist_sweep hodnotil čtení dvojicemi písmen latiny: třetina kusů se nesoudila a rozhodující krok byl jen latinský. Vypadne z rukopisu text, když hledání skóruje trojicemi a jazyk je kterýkoli z 27 jazyků baterie?"
mira = "Jako untwist_sweep (místo řady = řádek symbolu − pootočení, hledá se řádek každého symbolu), skóre trojicemi písmen jazyka kusu + kanál homofonů, polovina startů šplhá napřed dvojicemi. Co stojí aspoň 0,15 bitu na symbol nad lepší ze dvou nul, a první kus každého dílu vždy, jde přes baterii testů (písmena jako místa v pořadí abecedy, aby test A mohl určit jazyk) a ukládá se, co hledání přečetlo."
nula = "Slova každého řádku v jiném pořadí, dvakrát; v kontrole kandidátů šestkrát, a k tomu slova rozdaná jen mezi místa se stejným pootočením."
kontrola = "Každý kus má vlastní text svého jazyka na řadě v tajném náhodném pořadí (latina a enhg text mimo modely, ostatní jazyky texty, které modely viděly); soudí se kusy s aspoň 0,9 písmen zpátky. První kus dílu jde i se zasazeným textem celou cestou. Ověřovací běh latiny a italštiny na všech strojích dal stejná čísla. tests/analysis/test_untwist.py, test_untwist_tongues.py"
skript = "scripts/analysis/slovo/untwist_tongues.py"
commit = "viz git log"
verdikt = "ne: v žádném z 27 jazyků nedá žádné pravidlo ani řez z rukopisu text; kusy, které v poolu vyšly 0,25 až 0,35 bitu na symbol nad svými nulami, při opakování se šesti nulami nad nulami nestojí (skóre textu samo se mezi běhy hledání liší až o 0,4) a čtou směs písmen"
vysledek = "73 276 kusů, 1 275 jádro-hodin; zasazený text zpátky u 21 760 z 33 652 latinských a u 433 až 1 099 z 1 524 v ostatních jazycích; nad prahem 0,15 v latině 83 kusů, jinde 0 až 15, nejvíc +0,353; kontrola čtyř nejvyšších: text uvnitř rozsahu nul u všech."
fakta = ["I360"]
soubory = ["untwist_tongues_run.txt", "candidates_run.txt", "probe_run.txt", "probe.json"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** RemoteFox 22. 11. 2026 (chat agentky kola): „ok, pokud mas nejaky napady, tak se zkoordinuj s ostantima a do poolu s tim“. Dva nápady agentky: trojice písmen místo dvojic jako míra hledání a jiné jazyky než latina.

**Verdikt: ne.** Osm stránek (čtyři jeho čtení, čtyři ZL), 1 451 dílů.

| jazyk | kusů | zasazený text zpátky | text nad lepší z nul: medián | nejvíc | kusů nad 0,15 |
|---|---|---|---|---|---|
| latina | 33 652 | 21 760 | +0,004 | +0,290 | 83 |
| italština | 1 524 | 1 062 | +0,005 | +0,306 | 11 |
| benátština | 1 524 | 1 068 | +0,005 | +0,288 | 10 |
| sicilština | 1 524 | 1 056 | +0,002 | +0,327 | 9 |
| okcitánština | 1 524 | 1 020 | −0,001 | +0,299 | 9 |
| katalánština | 1 524 | 959 | −0,003 | +0,218 | 5 |
| kastilština | 1 524 | 1 052 | +0,008 | +0,238 | 12 |
| navarrština | 1 524 | 1 042 | +0,005 | +0,353 | 14 |
| stará francouzština | 1 524 | 1 025 | +0,003 | +0,267 | 12 |
| středohornoněmčina | 1 524 | 888 | −0,000 | +0,221 | 5 |
| raně novohornoněmčina | 1 524 | 724 | −0,005 | +0,154 | 2 |
| střední dolnoněmčina | 1 524 | 1 081 | +0,004 | +0,219 | 15 |
| střední nizozemština | 1 524 | 1 099 | +0,001 | +0,230 | 10 |

Ostatních 14 jazyků (italské dialekty, sardinština, furlanština, rétorománština, aragonština, leonština, portugalština, střední francouzština) je v `untwist_tongues_run.txt`; žádný se neliší.

- **Text nevypadl v žádném jazyce.** Kusy nad prahem čtou směs písmen („bath mh hg cgff mggh dm hd gmod…“, „itet en im aetu enls ua li suth…“); zasazené texty se čtou a test A u nich určí jazyk (latina z +17).
- **Nejvyšší kusy jsou šum hledání** (`candidates_run.txt`). Skoro všechny jsou téhož tvaru: řez `front,ending`, dva disky s krokem po slově, kroky se často doplňují do 17, a vycházejí ve všech jazycích. Při opakování se šesti nulami: `front,ending one.sum.page.11@a+one.sum.page.6@b` (navarrština; v poolu text −6,378 proti nulám −6,731 a −6,739) dá text −6,758, slova řádku v jiném pořadí −6,754 až −6,425, slova rozdaná jen mezi místa se stejným pootočením −6,644 až −6,430; zasazený text −5,624 (písmena 1,000). Totéž u latiny (text −6,362, nuly −6,639 až −6,359), benátštiny a u `high,end q.sum…`. Skóre textu se tedy mezi dvěma běhy téhož hledání liší až o 0,4 bitu na symbol: na rukopisu hledání u těchhle kusů nekonverguje, a nejvyšší z desítek tisíc kusů je jen nejšťastnější los. Hypotéza agentky „pravidlo zachytává polohu slova v řádku“ se nepotvrdila: nula, která polohu drží, vyjde stejně jako nula, která ji nedrží.
- **Co trojice spravily:** řezy bez pravidla se vracejí (10 z 10 základních, 71 ze 106 schémat `reader_sweep`; v `untwist_sweep` 0 ze 106).
- **Co nespravily:** pravidla, jejichž pootočení bere málo poloh (`*.last`: vysoký znak, poslední znak, konec na `y` slova před): zasazený text zpátky u pětiny (`core` 210 z 1 040); dvousymbolová pravidla s těmi vlastnostmi stejně. Proto se v latině soudí 21 760 kusů, skoro jako minule (21 466).

**Meze.**
- Práh 0,15 nad lepší ze dvou nul je vůči šumu hledání na rukopisu moc nízko; kandidát se smí brát vážně až po opakování s víc nulami a s jiným semínkem hledání.
- Řešič a slovník baterie jsou latinské; u jiných jazyků rozhoduje skóre proti nulám, test A a přečtený text.
- Ostatní jazyky dostaly jen řezy bez pravidla, pravidla `state_sweep` na `core` a dva disky s krokem na `front,ending`.
- Autoklíč na otevřené písmeno pokrytý není; čtyři z osmi stránek jsou ZL; 17 tříd `latin17` pro každý jazyk.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist.py control --scheme front,ending --rule none --triples --language italian
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/untwist_tongues.py summary checkpoints/untwist_tongues_*.json
```
