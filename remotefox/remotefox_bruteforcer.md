# Lamač: sudoku po stavech

Co dělá lamač, na čem stojí a co vidí. Dohody a plán jsou na stránce [Lamač: design a dohody](lamac_design.md); tady je stroj a jeho výstupy. Pojmy (nula, bit, šev, třída slova) jsou ve slovníčku na stránce [Šifra: co o ní odhadujeme](remotefox_sifra_zjisteni.md).

Dvě verze: noční z 12. na 13. 10. (`scripts/state_sudoku_fast.py`, lavice čtená jako `e e`, jedno písmeno na znak) a dnešní `scripts/lamac.py` (lavice jako vlastní znak, políčko 0 až 3 písmena, ceny za klíč), která běží v první vlně. Obrázky níž jsou z noční verze; kde se dnešní liší, je to řečeno.

## Otázka

Je text jazyk zapsaný záměnou znak → písmena, kde klíč záměny závisí na stavu stroje? Stav je to, co jsme změřili: čtvrtina kola (třída slova, I95), jemné počítadlo po řádku (I96) a šev (poslední znak slova před, I101). Lamač nezná klíč ani jazyk; zkouší jazyky z `data/period` a klíč si hledá sám, zvlášť pro každý stav.

Je to třetí díl lamače. I109 zkoušel řadu sedmnácti jako abecedu s otáčením (klíč pevný, daný kolem): nic. I108 zkoušel volný klíč, ale jedno písmeno na slovo, bez stavu: nic. Tohle je volný klíč na úrovni znaků se stavem, který text ukazuje.

## Stav slova

![Stav slova: třída podle kola, půlka řádku, poslední znak slova před; jeden řádek ruky 2 rozložený do stavů](images/teorie/lamac_stav.jpg)

Stav má tři složky a všechny jsou ze změřeného: třída slova (E za čárou začátku kola, A před ní, EA obojí, N nic; I95), půlka řádku (hrubý zástupce počítadla `k` → `t`, I96) a poslední znak slova před (`y n r l o d s`, jiný, nebo nic na začátku řádku; šev, I101). Dohromady 72 možných stavů, v textu 64. Varianta se čtvrtinami řádku místo půlek má 144 stavů. Varianta „místo ve slově“ dělí navíc každé slovo na začátek, jádro a koncovku a každá část má vlastní klíč (248 stavů).

## Co lamač dostane

![Slovo rozepsané na znaky a klíč jednoho stavu](images/teorie/lamac_znaky.jpg)

Noční verze (na obrázku) četla lavici `ch`, `sh` jako `e e` a vysoký znak v lavici jako vysoký znak a `e e`. **To je alternativa, ne hlavní čtení.** Dnešní verze bere lavice `ch sh ckh cth cph cfh` jako vlastní znaky a rodinu `a` jako vlastní znaky, každý tvar zvlášť (`ain` ≠ `aiin` ≠ `air`, nikdy sloučené). Políčko klíče smí dát 0 písmen (znak je jen nastavení), 1 písmeno, a u lavice a rodiny `a` až 3. Dva znaky smějí sdílet písmeno, ale v jednom stavu nesmí dva znaky dát stejný řetězec, jedno písmeno patří nejvýš dvěma znakům a vyhozených je nejvýš čtvrtina. Vzorek 250 náhodných řádků rukou 2 a 3.

## Jak hledá

![Architektura: funkce lamače a co mezi nimi teče](images/teorie/lamac_architektura.jpg)

Žíhání: na začátku náhodný klíč v každém stavu, pak milion tahů. Tah změní jedno políčko (jiné písmeno, písmeno navíc nebo míň, vyhození a vrácení) nebo prohodí výstupy dvou znaků v jednom stavu. Horší tah se přijme s pravděpodobností, která s časem klesá. Přepočítají se jen místa, kterých se tah dotkl.

![Jeden tah žíhání s přírůstkovým skóre](images/teorie/lamac_tah.jpg)

**Skóre** jsou bity na znak: bity všech písmen, která znak dá, podle trigramů jazyka; vyhozený znak stojí bity písmene bez kontextu (asi 4). K tomu dvě ceny za klíč, bez kterých lamač ošidil kontrolu: políčko s víc než jedním písmenem nebo s nulou stojí 4,2 bitu jednou za políčko (časté znaky to zaplatí výskyty, vzácné zůstanou u jednoho písmene), a políčko, které se liší od společného klíče znaku napříč stavy, stojí půl písmene (stavy se liší jen tam, kde to zaplatí). Bez těchto cen našel lamač klíče s lepšími bity než čistý text, a špatné.

## S čím se srovnává

Pro každý jazyk čtyři čísla: jeden klíč (všechny stavy stejný klíč, obyčejná záměna), klíče po stavech, náhodné stavy (slova dostanou stavy zamíchané a žíhá se znovu, třikrát; co lamač najde tam, je jen volnost 64 klíčů), slovník (kolik rozluštěného textu pokryjí slova jazyka od pěti písmen). **Zisk = náhodné stavy − klíče po stavech;** platí jen, co je nad tím.

Kontrola před rukopisem: zádržný kus jazyka, čtyři časté dvojice písmen jako jeden znak, rozsekaný na falešná slova, stavy stejným pravidlem, jeden základní klíč a v každém stavu 40 % políček jinak. Lamač musí dojít do 0,25 bitu na znak od čistého textu a mít zisk aspoň 0,1; jinak výpis říká NEPROŠLA a čísla rukopisu neplatí. Procento vrácených políček se tiskne jako informace: se třemi až osmi výskyty na políčko přesný klíč nevrátí nikdo, měřítkem je zisk.

Na konci výpisu je klíč každého stavu, klíč jedné nuly (jak vypadá „jen volnost“), tři rozluštěné řádky a index shody.

## Co vidí a co ne

**Vidí:** záměnu znak → 0 až 3 písmena, jejíž klíč závisí jen na těch stavech, v jazycích z `data/period` (latina, stará a střední francouzština, stará čeština, střední horní němčina), i když dva znaky sdílejí písmeno nebo některé znaky nenesou nic.

**Nevidí:**

- klíč, který se mění podle něčeho jiného (barva stránky, I112; počítadlo jemnější než čtvrtina řádku; poloha v odstavci): stav se rozmaže a klíče po stavech spadnou k náhodným stavům;
- víc znaků za písmeno (homofony), přesmyčky, zkratky, slabiky; jazyk mimo seznam; obsah nesený jádrem jako číslem nebo nastavením stránky;
- klíč, který se mezi stavy liší úplně: cena za odchylku od společného klíče ho tlačí k jednomu klíči; kontrola zasazuje 40 % odchylek a tu vrací.

## Výstupy

**Noc 12.–13. 10., lavice jako `e e` (alternativa), I113: ne.** 250 řádků, 2 000 000 tahů, kontrola prošla ve všech sedmi bězích na bity.

| jazyk | jeden klíč | klíče po stavech | náhodné stavy | zisk | zisk kontroly | slovník / kontrola |
|---|---|---|---|---|---|---|
| latina | 3,27 | 3,26 | 3,32 | +0,06 | +1,29 | 0,35 / 0,74 |
| stará francouzština | 3,11 | 3,03 | 3,15 | +0,12 | +0,53 | 0,22 / 0,34 |
| stará čeština | 3,07 | 2,98 | 3,05 | +0,06 | +0,26 | 0,52 / 0,41 |
| střední francouzština | 3,06 | 3,09 | 3,14 | +0,06 | +1,50 | 0,33 / 0,65 |
| střední horní němčina | 3,29 | 3,10 | 3,23 | +0,13 | +0,66 | 0,44 / 0,40 |
| místo ve slově, latina | 3,39 | 3,20 | 3,35 | +0,15 | +1,33 | 0,25 / 0,75 |
| místo ve slově, stará francouzština | 3,26 | 2,93 | 3,17 | +0,24 | +0,53 | 0,23 / 0,34 |

Zisk je pětina až desetina toho, co dá zasazený klíč. Slovník sbírá odpad z krátkých slov (`sssiii`, `iiii`, `uuen`), proto má stará čeština víc než svá kontrola. Rukopis dosáhne bitů čistého jazyka i pod jedním klíčem: text je málo entropický, samotné bity nic neříkají. Nula byla z jednoho zamíchání, takže +0,24 u staré francouzštiny s místem ve slově se nedá číst; první vlna to měří znovu s nulou třikrát. Výpisy `data/state_sudoku_fast_ee_*_run.txt`.

**První vlna, `lamac.py`, 13. 10. odpoledne, I115: ne.** Lavice a rodina `a` jako znaky, políčko 0 až 3 písmena, 250 řádků, milion tahů, nula třikrát.

| varianta | nad volnou nulou | nad nulou držící třídu | kontrola: písmen správně |
|---|---|---|---|
| 64 stavů (ofr / latin / mhg) | +0,14 / +0,16 / +0,19 | −0,03 / +0,03 / +0,07 | 49 / 34 / 20 % |
| 144 stavů | +0,20 / +0,14 / +0,19 | +0,06 / +0,06 / +0,05 | 28 / 24 / 18 % |
| 144 stavů, nula uvnitř třídy × půlky (ofr) | | +0,01 | |
| stav = stránka, 12 stránek | +0,05 / +0,02 / +0,02 | | 59 / 43 / 35 % |
| homofony, až 6 znaků na písmeno | +0,12 / +0,10 / +0,13 | | 20 / 23 / 9 % (neprošla) |
| místo ve slově (ofr / latin / frm / oldczech) | +0,28 / +0,33 / +0,32 / +0,30 | běží | 16 / 18 / 17 / 17 % |
| klíč jiný v každém stavu | +0,16 / +0,09 / +0,19 | běží | 40 / 38 / 20 % |

Čtení: zisk nad volnou nulou je ve všech jazycích stejný a zmizí, jakmile nula míchá stavy jen uvnitř třídy slova. Stavy jsou dané obsahem slova (E má `e`, A má rodinu `a`), takže klíč per stav vyhrává jen tím, že si přizpůsobí písmena znakům častým ve svém stavu. Klíč podle 64 nebo 144 stavů text nenese; ani klíč na stránku. Rozluštěné řádky (`eeieetresiestsse…`) vypadají francouzsky stejně jako řádky z nuly. Co zbývá z téhle rodiny: místo ve slově a klíč jiný v každém stavu, obojí s třídní nulou ve frontě. Výpisy `data/lamac_*_run.txt`, přehled `scripts/lamac_prehled.py`.

**Soubory:** `scripts/lamac.py`, `scripts/state_sudoku_fast.py`, `scripts/state_sudoku.py`, `scripts/language_model.py`, obrázky `scripts/bruteforcer_figures.py`.
