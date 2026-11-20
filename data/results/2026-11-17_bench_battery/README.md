# 2026-11-17 bench battery

```toml
jmeno = "bench_battery"
datum = 2026-11-17
co = "Kandidát rodiny `bench_sieve` (jediný člen, který dopředu píše lavici na začátku slova podobně jako rukopis) čte rukopis pozpátku a čtení jde dešifrovací baterií `box.battery`; vedle něj tentýž krok s `aim:random` a bez stavu."
otazka = "Vypadá rukopis čtený pozpátku členem `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line` jako jazyk, nebo je shoda v lavicích jen shoda v jedné vlastnosti?"
mira = "Podíl slov, která člen přečte (ostatní jsou skluz), a stupně baterie na přečtených místech řady: A (jazyky ve 17 třídách), C (latina po volné záměně, bity na písmeno), d1, d2, E. Stránka je úsek, jeden klíč na knihu, bez posunu řady na úsek."
nula = "Tímtéž kódem z téhož čtení: `dealt` (místa stránky rozdaná mezi její přečtená slova) a `words` (přečtená slova stránky celá, v novém pořadí). Vedle toho tentýž krok s `aim:random` a bez stavu (`off`) stejným příkazem."
kontrola = "Text ve tvaru jazyka A napsaný týmž členem (bez výplně, bez chyb písaře): přečte 1,000 slov, vrátí 0,511 otevřených písmen, start stránky najde na 113 ze 114 stránek a nikde nečte hůř než z pravého; C nad `dealt` z 12,3, nad `words` z 5,0. Tentýž text se slovy stránek zamíchanými: 0,737 slov, C nad `words` z −2,5. Všech šest podmínek zapsaných před během drží. Testy `tests/bruteforcers/test_bench_sieve.py`, `tests/bruteforcers/test_wheel_rules.py`, `tests/box/battery/test_decrypt.py`."
skript = "scripts/bruteforcers/short_programs/bench_sieve.py battery_control | battery"
commit = "viz git log"
verdikt = "ne: kandidát rukopis jako jazyk nečte; přečte čtvrtinu slov, míň než tentýž krok s náhodným mířením, a nad nulou celých slov nestojí. Kandidát byl artefakt chyby ve `steps.py` (I331 staženo), takže tohle čtení o kole nic neříká."
vysledek = "Jazyk A (ZL, 11 337 slov): kandidát přečte 0,259 slov, `aim:random` 0,512, bez stavu 0,241; C nad `words` z 0,2 / 0,4 / 0,8, nad `dealt` z 21,5 / 14,0 / 18,6. Čtyři stránky v RemoteFoxově čtení (1 137 slov): slov 0,182 / 0,515 / 0,177; C nad `words` z −0,1 / 3,0 / 0,5."
fakta = ["I332"]
soubory = ["battery_control_run.txt", "battery_A_place_run.txt", "battery_A_random_run.txt", "battery_A_off_run.txt", "battery_pages_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka baterie, 17. 11. 2026)"
```

## Chyba ve `steps.py` (zjištěno 17. 11., zapsáno 20. 11.)

Skoky o čtvrtinu `next2`, `prev2` a `opposite2` ve `scripts/bruteforcers/short_programs/steps.py` nekontrolovaly, jestli pod nití vůbec je znak řady. Po kroku, který padne mezi dva znaky řady (`opposite`), byla položka −1 a skok dopadl na místo (−1 + skok) mod 68, u `prev2` na místo 50; program tam psal, ačkoli tam nemá co napsat. Opraveno 17. 11. 2026 (commity `ba662a78`, `643f8c14`): skok z mezery nepíše nic.

Čtený člen `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line` takový skok dělá (všech 1 437 lavic `cfh`, 1 436 ze stavu 50), takže tady baterie četla text programu s chybou: výsledek „ne“ zůstává, ale o kole nic neříká. Po opravě kandidát umí 10 ze 17 písmen a sítem lavice neprojde (I331 je stažené, `data/results/2026-11-16_bench_sieve/`). Srovnávací člen s náhodným mířením má týž krok, platí pro něj totéž; člen bez stavu taky. Čtení se kvůli tomu neopakuje. RemoteFox 20. 11. 2026 ~01:25 (chat controllera, ze zprávy controllera) na controllerovu větu „Zůstává otevřené I331/I332: navrhuju I331 stáhnout a I332 nechat s poznámkou, že o kole nic neříká.“: „ok, souhlas“.

## Proč

RemoteFox 16. 11. 2026 ~15:30: „mno hele mame nejaky ty baterie testu co poznaj jazyk, muzeme se dostat v dohledny dobe do bodu kdy budeme moct zkouset programy co lusti kolo?“ a „jo, udelej kroky k tomuhle, davam ti volnou ruku proste pracovat dokud se nedostanes k tomu ze muzeme rozjet bruteforce.“

Rodina `bench_sieve` ([výsledek](../2026-11-16_bench_sieve/README.md)) našla jeden program, který dopředu píše lavici na začátku slova podobně jako rukopis. To je shoda v jedné vlastnosti. Tady ten program čte rukopis pozpátku a baterie říká, jestli z toho vypadne jazyk.

## Co bylo potřeba dostavět

Cesta z krátkého programu se stavem na baterii šla ze stávajících dílů, chyběly tři malé kusy:

- `wheel_rules.read_from`: čtení se startem daným, ne voleným. Čte týž stroj, kterým `write` píše (program v režimu `write`), takže text čte přesně ten program, který ho napsal. Řádek jako úsek = člen, který každý řádek začíná znovu.
- `box.battery.decrypt`: nula `words` (`Reading.dealt_words`, `measure(null="words")`) a vypínač posunu řady na úsek (`measure(shifts=False)`; člen žádný posun nemá a při 114 úsecích by ho řešič zkoušel každý proti každému).
- `bench_sieve.py battery_control` a `battery`: stránka se čte z každého ze 68 startů a bere se ten s nejvyšší plochou hodnotou čtení (start stránky je klíč čtenáře, jako je los startu klíč písaře). `written_text` si nově drží otevřená písmena každého slova.

## Kontrola (unittest nástroje, o rukopisu neříká nic)

Předpověď je ve výpisu před čísly. Text ve tvaru jazyka A (114 stránek, 1 557 řádků, 11 337 slov, 40 467 otevřených písmen, ztraceno 0,28) napsaný kandidátem:

| | slov přečte | písmen zpět | C | nula `dealt` (z) | nula `words` (z) |
|---|---|---|---|---|---|
| text | 1,000 | 0,511 | −4,353 | −4,472 (12,3) | −4,441 (5,0) |
| slova stránek zamíchaná | 0,737 | | −4,820 | −4,518 (−22,0) | −4,677 (−2,5) |

Kontrola drží. Stupně A (latina), d1, d2 a E nad nulou nestojí ani u zasazeného textu, jak předpověď čekala (klíč je náhodná permutace a otevřený text se neláme na hranicích slov).

> !! Písmen se vrací jen polovina. Kandidát píše na písmeno jeden znak a při téže poloze disku píše tentýž znak víc písmen; čtenář se stejným kolem je nerozliší a čtení bere první. Jednorázový pohled do knihy kandidáta (mimo výpisy): z 842 buněk poloha × písmeno, které něco píšou, jich 546 píše jen znak, který při téže poloze píše i jiné písmeno. Postup, který čtenář nepřečte jednoznačně, není šifra, jakou hledáme.

## Rukopis

Jazyk A, ZL (`box.sources.words(reading="zl", language="A")`, 114 stránek, 11 337 slov), z = nad `dealt` / nad `words`:

| člen | slov přečte | písmen | C z | E (pokrytí) z | A latina z | d1 z |
|---|---|---|---|---|---|---|
| kandidát `aim:place` | 0,259 | 8 172 | 21,5 / 0,2 | 8,3 / −0,8 | 19,4 / 3,6 | 3,8 / – |
| `aim:random` | 0,512 | 20 299 | 14,0 / 0,4 | 2,9 / 0,7 | 2,9 / 0,7 | 1,0 / – |
| bez stavu `off` | 0,241 | 8 436 | 18,6 / 0,8 | 5,6 / 0,3 | 11,8 / 1,6 | 5,4 / – |

Čtyři stránky f66r, f58r, f49v, f85r1 v RemoteFoxově čtení (`box.sources.words(page=…)`, zdroj `remotefox/cteni/*.txt`, 1 137 slov):

| člen | slov přečte | písmen | C z | E (pokrytí) z | A latina z | d1 z |
|---|---|---|---|---|---|---|
| kandidát `aim:place` | 0,182 | 640 | 24,2 / −0,1 | 0,0 / −1,0 | 5,0 / 0,7 | 1,5 / – |
| `aim:random` | 0,515 | 2 372 | 4,0 / 3,0 | 0,8 / 0,8 | 0,4 / −0,2 | −0,2 / – |
| bez stavu `off` | 0,177 | 657 | 8,4 / 0,5 | 8,6 / 3,1 | 1,3 / −1,4 | 1,3 / – |

**Výsledek:** ne. Kandidát přečte čtvrtinu slov jazyka A (0,259) a pětinu čtyř stránek (0,182): stejně jako tentýž krok bez stavu (0,241; 0,177) a polovinu toho, co přečte s náhodným mířením (0,512; 0,515). Co přečte, stojí vysoko nad místy rozdanými mezi slova (C z 21,5), ale to má každý ze tří členů (14,0; 18,6): je to tuhý vnitřek slov rukopisu, ne jazyk. Nad slovy přeházenými celými nestojí nic (C z 0,2; zasazený text 5,0). Stav `aim:place` čtení rukopisu nepomáhá; shoda v lavicích byla shoda v jedné vlastnosti.

**Meze:**
- Kde víc písmen píše tentýž znak, bere čtení první z nich; zasazený text se tak vrací z poloviny a baterie ho přesto pozná (C nad `words` z 5,0), ale slabší jazyk by projít nemusel.
- z je ze šesti nul (A ze čtyřiceti), jednotky z se nedají brát přesně. C nad `words` z 3,0 u `aim:random` na čtyřech stránkách je na hraně prahu kontroly; na jazyce A je 0,4.
- Řádek „A nejlepší jazyk“ ve výpisech vybírá největší z z 27 jazyků a 34 poloh abecedy a stojí vysoko i u zamíchaného zasazeného textu (z 11,5 nad `words`): nerozlišuje, v tabulkách tu není.
- d1 nad `words` nemá rozptyl (celá slova mají tytéž tvary), z není.
- Řešič B a slovník jsou jen latina.
- Start stránky se bere podle ploché hodnoty čtení (nejmíň skluzů), ne podle jazyka.
- Jeden člen a dvě srovnání; o ostatních členech rodiny to neříká nic.
- Výpis kontroly vznikl před úpravou tisku řádku „A nejlepší jazyk“ (dva jazyky v jednom řádku); čísla ostatních řádků se úpravou nemění.

**Soubory:** `battery_control_run.txt` (kontrola), `battery_A_place_run.txt`, `battery_A_random_run.txt`, `battery_A_off_run.txt` (jazyk A, člen po členu, aby se běh vešel do půl hodiny), `battery_pages_run.txt` (čtyři stránky, tři členy).

## Příkazy

Z `data/`, jedno jádro x86; kontrola 1 767 s, jazyk A 585 + 941 + 540 s, čtyři stránky 152 s, špička paměti 153 MB.

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery_control --member 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line' > results/2026-11-17_bench_battery/battery_control_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery --text A --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line' > results/2026-11-17_bench_battery/battery_A_place_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery --text A --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:random|line' > results/2026-11-17_bench_battery/battery_A_random_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery --text A --members 'q1+opposite+prev2+below+sign|sign_bench|f0|off|line' > results/2026-11-17_bench_battery/battery_A_off_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py battery --text pages --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line;q1+opposite+prev2+below+sign|sign_bench|f0|aim:random|line;q1+opposite+prev2+below+sign|sign_bench|f0|off|line' > results/2026-11-17_bench_battery/battery_pages_run.txt
```
