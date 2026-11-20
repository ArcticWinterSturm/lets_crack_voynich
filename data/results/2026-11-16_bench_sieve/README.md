# 2026-11-16 bench sieve

```toml
jmeno = "bench_sieve"
datum = 2026-11-16
co = "Lavice na začátku slova (I330) jako síto programů písaře: program napíše dopředu text ve tvaru jazyka A a text jde sítem `box.language.bench_seam`. První rodina se stavem přes šev: krátký program o 1 až 3 krocích × operace, která píše lavici × pravidlo, které po napsaném kusu posune zobáček × kde začíná řádek."
otazka = "Napíše některý krátký program se stavem lavici na začátku slova tak jako rukopis: po `-n`, `-r`, `-s` skoro vždy, po `-y`, `-o` zřídka, první slovo řádku nikdy?"
mira = "Profil napsaného textu (podíl začátků s lavicí po `n, r, s`, po `y, o` a první v řádku), síto `passes` s prahy, jak stojí, a vzdálenost profilu od jazyka A (součet rozdílů tří podílů)."
nula = "Tentýž kód s pravidlem `aim:random` (stejně otáčení, vylosované jednou na buňku knihy, slepé k napsanému znaku) a člen bez stavu (`off`)."
kontrola = "Zasazený člen (pravidlo I330 vepsané z konstrukce do tabulky `aim:table`: po kusu na `n`, `r`, `s` zobáček na místo, kde vysoké znaky padnou do lavice, jinak a na začátku řádku na místo, kde ne) projde (1,00 / 0,00 / 0,00) a je první z 559 členů šesti základů; jeho text se slovy stránek zamíchanými neprojde (0 z 20); týž program bez stavu neprojde; nula 0 z 12. Testy `tests/bruteforcers/test_bench_sieve.py`."
skript = "scripts/bruteforcers/short_programs/bench_sieve.py list | control | run | summary | confirm | jobs"
commit = "viz git log"
verdikt = "staženo pro kandidáta: člen, který pravidlo držel, byl artefakt chyby ve `steps.py` (opravené 17. 11.); rodina jako celek nad nulou nestojí."
vysledek = "Celá rodina (1 072 dílů, 3 215 základů, 298 995 členů): sítem projde 539 z 289 350 členů se stavem (0,0019), 19 z 6 430 s náhodným mířením (0,0030) a 2 z 3 215 bez stavu; se ztrátou písmen do 0,30 je to 21 / 0 / 0. Při jiném losu z 21 obstojí jeden: `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line`, na 20 losech po `-n`, `-r`, `-s` medián 0,81, po `-y`, `-o` 0,25, první v řádku 0,05, směr ve 20 z 20, sítem 11 z 20, zamíchaný 0 ze 400; tentýž krok s `aim:random` 4 z 20 a bez stavu 1 z 20. Lokální vzorek ze 16. 11. (14 základů): 4 z 1 302 členů, při jiném losu nestabilně. Síto pouští i programy, které lavici skoro nepíšou."
fakta = ["I331"]
soubory = ["control_run.txt", "local_part0000_run.txt", "local_part0311_run.txt", "local_part0000.json", "local_part0311.json", "local_summary_run.txt", "confirm_first_run.txt", "confirm_local_run.txt", "pool_summary_run.txt", "pool_summary_all_run.txt", "pool_confirm_run.txt", "pool_confirm_top_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka síta, 16. 11. 2026)"
```

## Chyba ve `steps.py` (zjištěno 17. 11., zapsáno 20. 11.)

Skoky o čtvrtinu `next2`, `prev2` a `opposite2` ve `scripts/bruteforcers/short_programs/steps.py` nekontrolovaly, jestli pod nití vůbec je znak řady. Po kroku, který padne mezi dva znaky řady (`opposite`), byla položka −1 a skok dopadl na místo (−1 + skok) mod 68, u `prev2` na místo 50; program tam psal, ačkoli tam nemá co napsat. Opraveno 17. 11. 2026 (commity `ba662a78`, `643f8c14`): skok z mezery nepíše nic.

Kandidát `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line` je přesně takový program: všech 1 437 lavic, které napsal, bylo `cfh` a 1 436 z nich ze stavu 50. Pravidlo lavice I330 tedy držel díky chybě. Po opravě umí 10 ze 17 písmen a sítem neprojde (3 losy). I331 je stažené, I332 zůstává s poznámkou, že čte text programu s chybou a o kole nic neříká. RemoteFox 20. 11. 2026 ~01:25 (chat controllera, ze zprávy controllera) na controllerovu větu „Zůstává otevřené I331/I332: navrhuju I331 stáhnout a I332 nechat s poznámkou, že o kole nic neříká.“: „ok, souhlas“.

Co to dělá s ostatním: v rodině je takových základů nejvýš 453 z 3 215 (odhad podle jména: `opposite` a za ním `next2`, `prev2` nebo `opposite2`); ty běžely s chybou, záporný verdikt rodiny (jako celek nad náhodným mířením nestojí) se o ně neopírá a pro ostatní platí dál. Rodinu kvůli tomu neopakujeme. Uložený seznam základů `scripts/bench_sieve.json` je před dalším během potřeba přegenerovat (registrace rodiny se opravou změnila).

## Proč

RemoteFox 16. 11. 2026: „mno hele mame nejaky ty baterie testu co poznaj jazyk, muzeme se dostat v dohledny dobe do bodu kdy budeme moct zkouset programy co lusti kolo?“ a po plánu agentky kola: „jo, udelej kroky k tomuhle, davam ti volnou ruku proste pracovat dokud se nedostanes k tomu ze muzeme rozjet bruteforce.“ K lavicím 14. 11.: „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“; 16. 11.: „lavice imho nejsou jen tak pro srandu … obcas jsou v knize vedle vysokych znaku a ocividne to neco znamena“.

Dnešní I330 je první tvrdé pravidlo se stavem přes šev. Tady je z něj síto, kterým projde program dřív, než jde na baterii jazyka, a první rodina programů se stavem.

> ?? Co je osa agentek, ne RemoteFoxova volba: že lavice na začátku slova je stav po předchozím slově; které pravidlo stav posouvá; která operace lavici píše; kde začíná řádek; prahy síta.

## Co stroje umějí a co bylo potřeba dostavět

- Psaní dopředu se stavem (`wheel_rules.write`, `core.forward`) lavici na začátku slova podle stavu po předchozím slově vydat umí: kniha programu je tabulka poloha zobáčku × písmeno → kus a kus může být lavice `[X]`.
- Lavici píše krok `bench2` (poslední krok programu: kde nit padne do mezery, znak řady pod nití do lavice) a operace `sign_bench` z `instructions.py` (kde nit padne na `v` nebo číslovaný znak). Obě dávají jeden kus na písmeno a polohu. `sign_bench_any` a `bench_row` jsou volba písaře (víc kusů na buňku); psaní dopředu bere vždy první, takže do rodiny nepatří. Přepínač lavice v `vm2/program0.py` je jiný stroj (vrstva 4) a tady použitý není.
- Operace z `instructions.py` šly se stavovými pravidly složit jen zčásti: `wheel_rules.bind` teď přijme knihu operace bez stavu (`book=`). Operace s vlastním stavem (`bench_ring`, `sign_switch`: lavice nebo znak přepne výstupní prstenec) složit nejdou, program pravidel má jediný registr.
- Dostavěno v komponentách: `wheel_rules.bind(book=)`, `wheel_rules.writer` (stroj jednou pro mnoho textů), `Written.turns` (poloha po každém slově), `wheel_rules.eva` (jednotky → slovo v EVA, `[t]` → `cth`); `core.forward` hledá tabulku písmene jednou na řádek, ne na slovo.

## Rodina

Člen = základ | pravidlo | řádek.

- **Základ:** program ze `steps.programs` (jeden pevný kvadrant, výstup položka, znak nebo běh značek), operace lavice (`bench2`, nebo `sign_bench`) a zobáček (čtyři). Zůstaly knihy, které píšou lavici i holý vysoký znak na začátku kusu, jedna na různou knihu: 3 215 ze 163 200.
- **Pravidlo** (93 členů na základ s řádkem): zobáček na právě napsaný znak (8 způsobů), na místo opsaného kusu, na znak právě zašifrovaného písmene (5), každé samo a s krokem o jedno místo dál nebo zpět po slově; samotné otočení po slově o 1, −1 a čtvrtinu; `aim:random` jako nula; `off` bez stavu.
- **Řádek:** stav běží přes celou stránku, nebo se na každém řádku vrací na start stránky.
- Tabulky (autoklíč, `aim:table`) v seznamu nejsou: 68 hodnot na klíč je hledání, ne výčet. Zasazený člen je tabulka psaná rukou.

Kandidát agentky kola (RemoteFox ho neschválil): v řadě stojí za `r` hned `v` a za `s` hned `170`; zobáček na poslední napsaný znak, o místo dál, a číslovaný znak tam dá dalšímu slovu lavici. V rodině je jménem (`turn:word:1,aim:last.*` se `sign_bench`), vedle něj krok −1 a 0.

## Kontrola (`control_run.txt`)

| text | po `n, r, s` | po `y, o` | první v řádku | projde |
|---|---|---|---|---|
| jazyk A | 0,83 (309 z 371) | 0,30 (227 z 750) | 0,02 (5 z 294) | ano |
| zasazený člen | 1,00 (639 z 639) | 0,00 (0 z 1 147) | 0,00 (0 z 633) | ano, první z 559 |
| jeho text, slova stránek zamíchaná | 0,17 | 0,18 | 0,15 | 0 z 20 |
| týž program bez stavu | 0,23 (209 z 906) | 0,37 (66 z 180) | 0,25 (58 z 234) | ne |
| 540 členů se stavem z pěti dalších základů | | | | 0 |
| nula (`aim:random`), 12 členů | | | | 0 |

Zasazený člen: `q1+below+bench2+item`, zobáček rodiny 2; po kusu končícím `n`, `r`, `s` zobáček na místo 55, jinak a na začátku řádku na místo 9. Ukázka řádku: `tchor daiin cth shxchety tchor aiin daiin daiin otal`.

## Lokální vzorek rodiny

14 základů (tři zvlášť, díly 0 a 311 z 624 po šesti a pěti), 1 302 členů. Sítem prošly čtyři členy tří základů:

| člen | po `n, r, s` | po `y, o` | první v řádku | ztracených písmen | jiné losy |
|---|---|---|---|---|---|
| `q1+thread4+item`, `sign_bench`, zobáček 0, `aim:plain.q1`, řádek od startu (totéž `aim:place`) | 0,68 (54 z 79) | 0,23 (44 z 192) | 0,07 (25 z 363) | 0,46 | 2 ze 6 |
| `q2+thread4+next4+find4+run`, `sign_bench`, zobáček 1, `aim:plain.q4`, řádek od startu | 0,62 (63 z 102) | 0,01 (1 ze 70) | 0,00 (0 z 28) | 0,81 | 1 ze 4 |
| `q4+opposite+prev2+thread4+item`, `sign_bench`, zobáček 1, `aim:plain.q3` a o místo zpět, řádek od startu | 0,25 (337 z 1 346) | 0,08 (19 z 232) | 0,03 (8 z 317) | 0,56 | 1 ze 4 |

Zamíchaný text neprošel nikdy (0 z 280), takže to, co prošlo, je šev, ne nastavení stránky. Nula 0 z 28, členy bez stavu 0 ze 14.

## Co to říká

Síto pozná program, který pravidlo píše, a odmítne tentýž program bez stavu i jeho zamíchaný text. Z prvních 1 302 členů prošly čtyři a žádný stabilně: se stejným programem a jiným klíčem většinou neprojdou. Všechny čtyři míří zobáček na znak otevřeného písmene, ne na to, co bylo napsáno.

> ?? Hypotéza agentky síta: síto soudí dvojici program a klíč, ne program sám. U pravidel řízených otevřeným písmenem klíč rozhoduje, která písmena jsou vysoké znaky a po kterých koncích stojí; hrubá síla by proto měla člen, který projde, brát jako kandidáta s tím klíčem a před baterií jazyka ho potvrdit víc losy.

**Meze:**

- Rodina neběžela: 14 z 3 215 základů. „Neprošel“ platí pro vzorek, ne pro rodinu.
- Jeden los na člen. Průchod závisí na losu, jeden běh rodiny tedy podíl prošlých podhodnotí i nadhodnotí; rozhoduje `confirm`.
- Programy ztrácejí 15 až 85 % otevřených písmen (písmeno, které se v poloze nedá napsat, se vynechá). Síto na to nehledí; člen se ztrátou 0,81 není šifra, kterou čtenář přečte, a prošel. Podmínka na ztrátu do síta patří, práh jsem nenastavovala.
- Tvar textu je jazyk A v přepisu ZL; síto potřebuje aspoň 20 začátků v každé skupině.
- Psaní po řádcích dokončí řádek dřív, než začne další; `wheel_rules.write` na celé stránce po každém vynechaném písmenu začíná znovu, takže se v posledním slově řádku může lišit.
- Volba písaře (`bench_row`, `sign_bench_any`, kvadrant `any`), operace se stavem prstence a tabulky v rodině nejsou.

**Soubory:** `control_run.txt` (kontrola), `local_part0000_run.txt`, `local_part0311_run.txt` a jejich `.json` (dva díly), `local_summary_run.txt` (souhrn dílů), `confirm_first_run.txt`, `confirm_local_run.txt` (jiné losy a zamíchání). Job soubor `data/bench_sieve_jobs.txt` (1 072 řádků), seznam základů `scripts/bench_sieve.json`.

## Běh celé rodiny (17. 11. 2026, `pool_summary_run.txt`, `pool_summary_all_run.txt`)

Všech 1 072 dílů doběhlo (3 215 základů, 298 995 členů, jedna registrace). Jazyk A pro srovnání: po `-n`, `-r`, `-s` 0,83, po `-y`, `-o` 0,30, první v řádku 0,02.

| skupina | prošlo sítem | podíl | z toho se ztrátou písmen do 0,30 |
|---|---|---|---|
| se stavem | 539 z 289 350 | 0,0019 | 21 |
| nula (`aim:random`) | 19 z 6 430 | 0,0030 | 0 |
| bez stavu (`off`) | 2 z 3 215 | 0,0006 | 0 |

**Rodina jako celek nestojí nad nulou:** náhodné míření projde sítem častěji než členy se stavem. Nula u filtru ztráty nic neříká (při podílu rodiny by z 6 430 nulových členů vyšlo 0,5).

**Síto je děravé na programy, které lavici skoro nepíšou.** Podmínky síta jsou poměry, takže projde i člen s podíly 0,02 / 0,00 / 0,00. Z 21 členů má 15 po `-n`, `-r`, `-s` podíl pod 0,35; ty se rukopisu nepodobají a rozhoduje u nich vzdálenost, ne „prošel“. Příští verze síta potřebuje dolní mez podílu po `-n`, `-r`, `-s`.

## Potvrzení (`pool_confirm_run.txt`, `pool_confirm_top_run.txt`)

21 členů, každý třikrát s jiným losem, každý text 20× se zamíchanými slovy stránek: zamíchaný text projde 2× z 1 260. Při jiném losu ale 19 z 21 členů projde jen v tom losu, ve kterém je běh našel (1 ze 3). Dvakrát ze tří projdou dva; jeden z nich lavici skoro nepíše (0,02 / 0,00 / 0,00).

Zbývá jeden člen: `q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line`. Na 20 losech (5 zamíchání každý):

| člen | po `-n`, `-r`, `-s` (medián, rozsah) | po `-y`, `-o` | první v řádku | víc po `-n`, `-r`, `-s` než po `-y`, `-o` | prošel sítem |
|---|---|---|---|---|---|
| `…+sign`, `aim:place`, řádek | 0,81 (0,13 až 0,88) | 0,25 (0,03 až 0,51) | 0,05 (0,01 až 0,11) | 20 z 20 | 11 z 20 |
| `…+item`, `aim:place`, řádek | 0,53 (0,04 až 0,85) | 0,33 (0,00 až 0,64) | 0,03 (0,01 až 0,09) | 18 z 20 | 3 z 20 |
| `…+sign`, `aim:random` (nula) | 0,02 (0,00 až 0,10) | 0,04 (0,01 až 0,06) | 0,04 (0,01 až 0,09) | 4 z 20 | 0 z 20 |
| `…+sign`, bez stavu | 0,01 (0,00 až 0,05) | 0,07 (0,00 až 0,15) | 0,03 (0,01 až 0,09) | 1 z 20 | 0 z 20 |

Zamíchaný text neprošel ani jednou ze 400. Ztráta písmen 0,17 až 0,30.

**Co ten člen dělá.** Krok: od místa písmene naproti přes střed, tentýž znak na prstenci 2 v předchozí čtvrtině, o prstenec dovnitř, opíše se jeden znak. Lavice: na instrukci se znak řady pod nití napíše v lavici (`sign_bench`). Stav: `aim:place`, zobáček se po každém kusu namíří tam, kde právě opsaný kus na kole leží; na začátku řádku se stav vrací.

**Co to říká.** Směr pravidla I330 (lavice po `-n`, `-r`, `-s` často, po `-y`, `-o` zřídka, na začátku řádku skoro nikdy) jde napsat jedním krátkým programem se stavem, a to stavem, který je „kam míří zobáček po posledním opsaném kusu“. Stejný krok s náhodným mířením nebo bez stavu to nedělá, takže to nese stav, ne krok. Drží to při jiných losech, takže to není výběr jednoho šťastného textu.

**Meze.** Je to jeden člen z 289 350 a nejlepší z nich: že existuje, je čekané; nové je jen to, že drží při jiných losech a jeho nula ne. Podíly kolísají (v 9 z 20 losů sítem neprojde). Program ztrácí čtvrtinu písmen. O rukopisu to neříká nic: baterie jazyka ho 17. 11. zkusila a neprošel (I332, `data/results/2026-11-17_bench_battery/`): přečte čtvrtinu slov jazyka A a latina nestojí nad slovy přeházenými celými. Síto měří jen lavici na začátku slova.

**Soubory:** `pool_summary_run.txt` (filtr ztráty 0,30), `pool_summary_all_run.txt` (bez filtru), `pool_confirm_run.txt` (21 členů, 3 losy), `pool_confirm_top_run.txt` (člen, sourozenec, nula a bez stavu, 20 losů).

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py summary --show 40 --most-lost 0.3 checkpoints/bench_sieve_*.json > results/2026-11-16_bench_sieve/pool_summary_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py summary --show 40 --most-lost 1.0 checkpoints/bench_sieve_*.json > results/2026-11-16_bench_sieve/pool_summary_all_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line;q4+opposite+prev2+find3+run|sign_bench|f0|turn:word:67,aim:place|line;q4+opposite+prev2+find3+run|sign_bench|f0|aim:place|line;q3+find4+run|sign_bench|f2|aim:last.same|line;q3+find4+run|sign_bench|f2|aim:lastrow.same|line;q1+find3+run|sign_bench|f0|turn:word:1,aim:plain.q1|line;q1+opposite+prev2+below+item|sign_bench|f0|aim:place|line;q1+opposite+opposite2+below+run|sign_bench|f2|turn:word:1,aim:plain.q4|line;q3+opposite+opposite2+below+sign|sign_bench|f0|turn:word:1,aim:plain.q4|line;q4+below+sign|sign_bench|f2|turn:word:1,aim:place|line;q4+below+sign|sign_bench|f2|turn:word:1,aim:plain.q4|line;q4+opposite+next2+find3+run|sign_bench|f1|aim:plain.q3|page;q1+below+run|sign_bench|f1|aim:lastrow.ahead|line;q4+opposite+next2+find3+item|sign_bench|f1|aim:plain.q3|page;q4+below+opposite+run|sign_bench|f1|turn:word:67,aim:lastrow.near|line;q4+below+opposite+sign|sign_bench|f1|aim:last.ahead|line;q4+below+opposite+sign|sign_bench|f1|aim:lastrow.ahead|line;q2+find4+item|sign_bench|f2|turn:word:1,aim:last.same|page;q2+find4+item|sign_bench|f2|turn:word:1,aim:lastrow.same|page;q1+opposite+next2+below+item|sign_bench|f0|turn:word:1,aim:plain.q1|line;q1+opposite+find3+item|sign_bench|f2|turn:word:1,aim:plain.q3|page' > results/2026-11-16_bench_sieve/pool_confirm_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --seeds 20 --shuffles 5 --members 'q1+opposite+prev2+below+sign|sign_bench|f0|aim:place|line;q1+opposite+prev2+below+item|sign_bench|f0|aim:place|line;q1+opposite+prev2+below+sign|sign_bench|f0|aim:random|line;q1+opposite+prev2+below+sign|sign_bench|f0|off|line' > results/2026-11-16_bench_sieve/pool_confirm_top_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py control > results/2026-11-16_bench_sieve/control_run.txt
```

Výpisy lokálního vzorku ze 16. 11. (`local_*`, `confirm_first_run.txt`, `confirm_local_run.txt`) vznikly před poslední úpravou rodiny: mají starší registraci (`0f1caddea0a26228`) a dělení na 624 dílů, dnešním kódem by vyšly s jinou registrací. Tehdejší příkazy:

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py run --part 0 --parts 624 --checkpoint results/2026-11-16_bench_sieve/local_part0000.json > results/2026-11-16_bench_sieve/local_part0000_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py run --part 311 --parts 624 --checkpoint results/2026-11-16_bench_sieve/local_part0311.json > results/2026-11-16_bench_sieve/local_part0311_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py summary --show 8 results/2026-11-16_bench_sieve/local_part0000.json results/2026-11-16_bench_sieve/local_part0311.json > results/2026-11-16_bench_sieve/local_summary_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --seeds 6 --members 'q1+thread4+item|sign_bench|f0|aim:plain.q1|line;q1+thread4+item|sign_bench|f0|aim:place|line' > results/2026-11-16_bench_sieve/confirm_first_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/bench_sieve.py confirm --seeds 4 --members 'q2+thread4+next4+find4+run|sign_bench|f1|aim:plain.q4|line;q4+opposite+prev2+thread4+item|sign_bench|f1|turn:word:67,aim:plain.q3|line' > results/2026-11-16_bench_sieve/confirm_local_run.txt
```
