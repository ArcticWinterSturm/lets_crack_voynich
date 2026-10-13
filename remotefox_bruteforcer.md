# Lamač: sudoku po stavech

Co dělá lamač, který běží v noci na 13. 10. 2026 (`scripts/state_sudoku_fast.py`), na čem stojí a co vidí. Výsledky přijdou dolů, až doběhne. Pojmy (nula, bit, šev, třída slova) jsou ve slovníčku na stránce [Šifra: co o ní odhadujeme](remotefox_sifra_zjisteni.md).

## Otázka

Je text jazyk zapsaný záměnou znak → písmeno, kde klíč záměny závisí na stavu stroje? Stav je to, co jsme změřili: čtvrtina kola (třída slova, I95), jemné počítadlo po řádku (I96) a šev (poslední znak slova před, I101). Lamač nezná klíč ani jazyk; zkouší jazyky z `data/period` a klíč si hledá sám, zvlášť pro každý stav.

Je to třetí a poslední díl lamače. I109 zkoušel řadu sedmnácti jako abecedu s otáčením (klíč pevný, daný kolem): nic. I108 zkoušel volný klíč, ale jedno písmeno na slovo, bez stavu: nic. Tohle je volný klíč na úrovni znaků se stavem, který text ukazuje.

## Stav slova

![Stav slova: třída podle kola, půlka řádku, poslední znak slova před; jeden řádek ruky 2 rozložený do stavů](images/teorie/lamac_stav.jpg)

Stav má tři složky a všechny jsou ze změřeného: třída slova (E za čárou začátku kola, A před ní, EA obojí, N nic; I95), půlka řádku (první nebo druhá; hrubý zástupce počítadla `k` → `t`, I96) a poslední znak slova před (`y n r l o d s`, jiný, nebo nic na začátku řádku; šev, I101). Dohromady 72 možných stavů, v textu jich je 64. Každý stav dostane vlastní klíč.

Varianta „místo ve slově“ (POSITION=1 MERGE=1) dělí navíc každé slovo na začátek, jádro a koncovku a každá část má vlastní klíč (248 stavů), s rodinou `a` (`aiin`, `ar`, `al`, `am`) a `qo` jako jedním znakem. Tvoje otázka, jestli se dělají záměny i kolem jádra, ne jen v něm.

## Co lamač dostane

![Slovo rozepsané na znaky a klíč jednoho stavu](images/teorie/lamac_znaky.jpg)

Slovo se rozepíše na znaky podle čtení ze [stránky abecedy](remotefox_abeceda.md): lavice `ch`, `sh` jsou `e e`, vysoký znak v lavici je vysoký znak a `e e`, běh `i` je jeden znak, ostatní jak je psáno. Znaků je 22, písmen jazyka 19, takže dva znaky smějí sdílet jedno písmeno. Klíč je 64 × 22 políček, všechna volná; skóre je jedno: bity na písmeno z trigramů jazyka přes celý rozluštěný text (řádky vcelku, slova bez mezer). Vzorek 250 náhodných řádků rukou 2 a 3, asi 12 000 znaků.

## Jak hledá

![Architektura: funkce lamače a co mezi nimi teče](images/teorie/lamac_architektura.jpg)

Žíhání: na začátku náhodný klíč v každém stavu, pak dva miliony tahů. Tah změní jedno políčko (znak jednoho stavu dostane jiné volné písmeno) nebo prohodí písmena dvou znaků v jednom stavu. Horší tah se přijme s pravděpodobností, která s časem klesá.

![Jeden tah žíhání s přírůstkovým skóre](images/teorie/lamac_tah.jpg)

Rychlá verze přepočítá jen místa, kterých se tah dotkl (změněná a dvě za každým, protože trigram vidí dva znaky dozadu). Pomalá verze (`scripts/state_sudoku.py`) skórovala po každém tahu celý text, za 40 000 tahů se nedostala ke dnu a kontrola jí neprošla; její výpisy z 12. 10. jsou neprůkazné a nepočítají se.

## S čím se srovnává

Pro každý jazyk čtyři čísla:

1. **Jeden klíč.** Stejné žíhání, ale všech 64 stavů drží tentýž klíč. Obyčejná záměna, bez stavu.
2. **Klíče po stavech.** To, co se měří.
3. **Náhodné stavy.** Slova dostanou stavy zamíchané (stejný počet, stejné velikosti) a žíhá se znovu. Čtyřiašedesát klíčů sedí na cokoli líp než jeden; tohle říká, kolik z toho je jen volnost. Zisk stavů = 3 − 2; platí jen, co je nad tím.
4. **Slovník.** Kolik rozluštěného textu pokryjí slova jazyka o čtyřech a víc písmenech (Viterbi bez mezer), a prvních pár takových slov.

Kontrola před rukopisem: zádržný kus jazyka rozsekaný na falešná slova, stavy přidělené stejným pravidlem, každý stav zašifrovaný vlastním náhodným klíčem. Lamač ho musí vrátit do 0,25 bitu od čistého textu, jinak výpis říká NEPROŠLA a čísla rukopisu pod ní neplatí. Na 30 řádcích prošla na 150 000 tazích (2,97 bitu, čistý text 3,02), na 20 000 ne (3,37).

## Co vidí a co ne

**Vidí:** záměnu znak → písmeno, jejíž klíč závisí jen na těch 64 stavech (nebo 248 s místem ve slově), v jazycích z `data/period` (latina, stará a střední francouzština, stará čeština, střední horní němčina), i když dva znaky sdílejí písmeno. Kontrola říká, že takový klíč vrátí.

**Nevidí:**

- klíč, který se mění podle něčeho jiného: barva stránky (I112), počítadlo jemnější než půlka řádku, poloha v odstavci; v takovém případě se stav rozmaže a klíče po stavech spadnou k náhodným stavům;
- znak za víc písmen nebo víc znaků za písmeno (zkratky, `9` za `-us`, slabiky), přesmyčky, prázdné znaky; jediné sloučení, které dělá, je čtení lavice jako `e e`;
- jazyk mimo seznam, nebo pravopis daleko od textů v `period`;
- běhy `e`: když lavice je `e e`, má text dlouhé běhy jednoho znaku (`chcheey` → `e e e e e e y`) a jedna ku jedné z nich udělá běh jednoho písmene; žádný jazyk tak nepíše. Když je čtení lavice špatně, lamač to odnese; test to nerozliší od „není to jazyk“;
- obsah nesený jádrem jako číslem nebo nastavením stránky (odhad na stránce zjištění): to není záměna znaků a tenhle lamač na to nemíří.

## Výstupy

Běží od 13. 10. 2026, 03:00: latina, stará francouzština, stará čeština a střední francouzština na VPS, střední horní němčina a varianta s místem ve slově (stará francouzština, latina) na Pi. Výpisy `data/state_sudoku_fast_<jazyk>_run.txt` a `data/state_sudoku_fast_position_<jazyk>_run.txt`. Výsledky sem doplním, až doběhnou.

**Soubory:** `scripts/state_sudoku_fast.py`, `scripts/state_sudoku.py`, `scripts/language_model.py`, obrázky `scripts/bruteforcer_figures.py`.
