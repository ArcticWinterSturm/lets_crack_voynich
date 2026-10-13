# Lamač: design a dohody

Co o lamači (sudoku po stavech, [popis](remotefox_bruteforcer.md)) platí, co RemoteFox zadal a co je otevřené. Stav k 13. 10. 2026, 13:00. V každém oddílu nejdřív **dohodnuto**, pak **otevřené**. Nic z nového ještě neběží ani není napsané.

## 1. Vstupy: co lamač dostane

**Dohodnuto**

- Text: odstavcové řádky rukou 2 a 3 (podoba B), bez listu f57v, řádky s aspoň pěti slovy; náhodný vzorek 250 řádků (asi 12 000 znaků). Řádky vcelku, slova bez mezer.
- Znaky: každý glyf přepisu je znak. **Lavice `ch`, `sh`, `ckh`, `cth`, `cph`, `cfh` jsou vlastní znaky.** Rodina `a` jsou vlastní znaky, každý tvar zvlášť: `ain`, `aiin`, `air`, `aiir`, `al`, `ar`, `am`, `an`. **`air` ≠ `ain`, jistě:** nikdy se neslučují. Běh `i` je jeden znak. Volné tvary (`k`/`t`, `p`/`f`, `ch`/`sh`) se neslučují, lamač je smí poslat na totéž písmeno sám.
- Čtení „lavice je `e e`“ je alternativa, ne hlavní teorie. Noční běh 12.–13. 10. jel jen pod ní; jeho výpisy se přejmenují na `data/state_sudoku_fast_ee_*`.
- Stav slova, hlavní podoba (64 stavů): třída slova (E má `e`, A má rodinu `a`, EA obojí, N nic; třída = kde na kole slovo leží, I95) × půlka řádku (I96) × poslední znak slova před (`y n r l o d s`, jiný, nic na začátku řádku; šev, I101).
- Stav slova, jemnější podoba (144 stavů): totéž, jen čtvrtina řádku místo půlky. Běží vedle hlavní, srovnají se.
- Místo ve slově (248 stavů): slovo rozříznuté na začátek, jádro a koncovku, každá část má v daném stavu vlastní klíč, takže `o` na začátku slova smí být jiné písmeno než `o` v koncovce (otázka RemoteFox 12. 10., jestli děláme záměny i kolem jádra). Běží dál.

**Otevřené**

- Ruka 1 (podoba A) zvlášť: zatím ne, až hlavní běh něco ukáže.
- Vzorek 250 řádků stačí? Víc řádků = pomalejší; 250 vrátí zasazený klíč, to je zatím měřítko.

## 2. Algoritmy: jak hledá

**Dohodnuto**

- Klíč: pro každý stav tabulka znak → písmena. **Lamač si sám vybírá, kolik písmen znak nese:** lavice a rodina `a` jedno až tři písmena (ne nutně `ee`, třeba `en`), ostatní znaky jedno. Dva znaky smějí sdílet písmeno.
- Hledání: žíhání, dva miliony tahů na klíč. Tah změní jedno políčko jednoho stavu (jiné písmeno, jiný počet písmen, nebo prohození dvou znaků). Skóre jen z míst, kterých se tah dotkl (přírůstkově; pomalá verze s přeskórováním celého textu nekonvergovala a nepoužívá se).
- Skóre: bity na písmeno z trigramů jazyka přes celý rozluštěný text. Slovník jazyka až na rozhodčí (kolik textu pokryjí slova o čtyřech a víc písmenech).
- Kontrola před každým během: kus jazyka zašifrovaný klíčem závislým na stavu; lamač ho musí vrátit do 0,25 bitu od čistého textu. S volným klíčem se zasadí i lavice nesoucí dvě písmena, aby kontrola zkoušela to, co lamač smí.

**Otevřené**

- Horní mez písmen na znak: tři, nebo víc pro `aiin`/`aiir`.
- Lepší skóre než trigramy (slovník přímo ve skóre): zatím ne, trigramy stačí na kontrolu; slovník sbírá odpad z krátkých slov (`iiii`, `sssiii`), a jako rozhodčí se mu věří jen u slov od pěti písmen.

## 3. Porovnání a výstupy

**Dohodnuto**

- Pro každý jazyk čtyři čísla: jeden klíč (obyčejná záměna, všech 64 stavů stejný klíč), klíče po stavech, náhodné stavy (slova dostanou stavy zamíchané, stejné velikosti; co lamač najde tam, je jen volnost 64 klíčů), slovník. **Zisk = klíče po stavech proti náhodným stavům;** platí jen, co je nad tím. Stejnou volnost (počet písmen na znak) dostane i nula a jeden klíč.
- **Nula třikrát**, ne jednou: aby bylo vidět, jak kolísá.
- Jazyky: stará francouzština, latina, střední horní němčina (tři největší zisky z noci), stará čeština, střední francouzština. Všechny jsou v `data/period` přes osekanou abecedu („medieval“: `u`=`v`, `i`=`j`, bez diakritiky).
- **Klíče na konci ano:** nejlepší klíč každého stavu se vypíše do výpisu (znak → písmena po stavech) a k tomu rozluštěný vzorek pár řádků, aby šlo číst očima, co lamač udělal. Noc je nevypisovala, to byla chyba.
- Zápis: I113 za noc (alternativa `e e`), I114 za hlavní běh; výsledky krátce na stránce lamače v oddílu Výstupy, čísla z výpisů.

**Otevřené**

- Jestli vypisovat i klíč z nuly (náhodné stavy), aby šlo vidět, jak vypadá „jen volnost“. Navrhuju ano, jeden.

## 4. Varianty: odkud se bere klíč a jaká je šifra

RemoteFox: rozhodně zkoušet víc variant, kde se bere klíč a/nebo šifra. Zatím zkoušené a plánované:

| varianta | co je stav / klíč | stav |
|---|---|---|
| řada sedmnácti jako abeceda s otáčením | klíč pevný, daný kolem; 7040 kombinací | padlo (I109) |
| volný klíč, jedno písmeno na slovo, bez stavu | klíč volný, stav žádný | padlo (I108) |
| klíče po 64 stavech, lavice `e e` | stav = třída × půlka × znak před | ne (noc 12.–13. 10., I113) |
| klíče po 64 stavech, lavice znak, volný počet písmen | totéž, hlavní čtení | **další běh** |
| klíče po 144 stavech (čtvrtiny řádku) | jemnější počítadlo | **další běh** |
| místo ve slově (248 stavů) | část slova má vlastní klíč | **další běh** |

**Jednotka slovo** (otázka RemoteFox 13. 10.: co když to padne na slovo?). Dnešní lamač je na znacích; slovo jako jednotku (slovo = písmeno, slabika, položka slovníku) neuvidí. Padlo: jedno písmeno na slovo braný z části slova (I108). Nejde: celé slovo jako znak s volným klíčem, dva tisíce typů na deset tisíc slov se nenaučí (past `class_seam`). Jde a nabízím:

- slovo jako znak jen pro častá slova (pár set typů, asi půlka textu), zbytek po znacích;
- rám slova (začátek + koncovka, pod sto typů) jako znak a jádro zvlášť: střední jednotka mezi znakem a slovem.

**Geometrie kola** (RemoteFox 13. 10.: jít i po boxících, co si na kole odpovídají, a po úhlech, co na co ukazuje). Dnešní lamač bere kolo jen přes čtvrtinu (třídu slova). Páry naproti sobě a paprsky se zkoušely zvlášť a bez stavu: nastav kolo podle znaku a čti položku (825 teorií, I100), řada jako abeceda s otáčením (I109), virtuální kolo ve Hře s písmenky; nikdy spojené s klíčem po stavech. Návrh, **dvoustupňový lamač:**

1. první stupeň je kolo, znak → znak: buď znak, který stojí naproti přes deváté místo čtvrtiny (páry `f57v_geometry_figure.PAIRS`), nebo znak na témž paprsku (úhel; paprsky středu a ruce postav, `f57v_virtual_wheel.on_ray`); stav říká, o kolik cvaknutí (0 až 16) je vnitřní kolo otočené;
2. druhý stupeň je jeden volný klíč znak → písmena, společný všem stavům.

Závislost na stavu nese kolo, ne 64 tabulek; hledá se jen otočení na stav a jeden klíč, prostor o řád menší, a je to přímější test kola. Stejný rám: nula (náhodná otočení), kontrola (jazyk zašifrovaný přes kolo).

**Kde se na kole vstupuje a kde čte** (RemoteFox 13. 10.: obě varianty, vstup na kole 4, na kole 2, nebo někde mezi, a skákat přes to do dalších kruhů). První stupeň zkouší všechny dvojice **prstenec vstupu × prstenec výstupu**: vstupní znak se najde na prstenci 4 (17 znaků), na prstenci 2 (řada sedmnácti), nebo na prstencích 1 a 3 (tam jsou slova; zásah = položka, která znak obsahuje, s jejím úhlem); výstup se čte na jiném prstenci na témž paprsku, nebo naproti. **Když znak na zvoleném prstenci není, skáče se dál v daném pořadí** (třeba 2 → 1 → 3 → 4): něco matchne na kruhu 1, když nic nematchlo na kruhu 2. Když je výstupem položka prstence 1 nebo 3, je to celé slovo; jde dál do druhého stupně po svých znacích. Varianty prvního stupně tedy: vstupní prstenec a pořadí skoků × výstupní prstenec × naproti / paprsek × co se točí (vnitřní kolo, nebo řada) × směr. Každá kombinace jeden běh v tom samém rámu, výpis říká pro každý znak, na kterém prstenci se chytil.

**Přepisovací pravidla** (RemoteFox 8. 10.: „nehledám generátor, hledám šifrovací a dešifrovací pomůcku; minimálně čekám, že tam budou rewrite rules“; pokus 25 ve Hře s písmenky je četl z patnácti párů f66r ručně, čitelný text nedaly, proti náhodě se nepočítaly). Do lamače jdou jako třetí režim prvního stupně, vedle „naproti“ a „paprsek“:

- **kolo jako tabulka pravidel:** znak řady dává to, co stojí pod ním na jeho paprsku (prstence 1, 3, 4, střed), a v každé čtvrtině něco jiného; výstupem je běh jednoho až tří znaků, ne jeden znak;
- **pravidla na částech slov:** jednotka pravidla je začátek, jádro nebo koncovka (`word_parts`), ne znak; pravidlo říká, co se s kterou částí dělá;
- **pravidla jako páry, inverze:** co stojí na kole proti sobě, je pár „nahraď A za B“; co je na kole, v textu není (pokus z 11. 10.: páry jsou na krajích slov dvojího druhu, I94).

Stav říká čtvrtinu (nebo otočení), ve které pravidlo platí; druhý stupeň je zase jeden volný klíč. Ve stejném rámu (nula: pravidla z přeházeného kola; kontrola: jazyk zašifrovaný přes pravidla). Skript `f66r_rewrite_rules.py` už tabulku z kola staví (oddíl Table), z něj se vyjde.

**Další stavy, nabízím k výběru** (každá je jeden další běh se stejným rámem):

- Stav = **stránka** místo půlky řádku (barva stránky, I112): klíč stejný pro celou stránku, jiný pro každou stránku; zjistí, jestli se klíč mění po stránkách.
- Stav = **místo v řádku přímo** (1., 2., … 8. slovo) místo půlky: jemné počítadlo bez zprostředkování třídou.
- Stav = **jen šev** (poslední znak slova před, 9 stavů) a **jen třída** (4 stavy): které složce stav vděčí za zisk.
- Šifra ne záměna znak → písmena, ale **písmeno → znaky** (homofony: jedno písmeno jazyka má v daném stavu víc znaků); obrácený směr, jiný lamač nad stejným rámem.

## 5. Běh: stroje, paralelismus, restart

**Dohodnuto**

- VPS kitakitsune: nejvýš čtyři procesy naráz (4 GB RAM, každý 200 až 450 MB; při pěti a víc padl OOM a zabil jeho služby). Pi: tři procesy s `nice 19`. Každý proces jeden jazyk × jedna varianta, výstup `data/state_sudoku_fast_<varianta>_<jazyk>_run.txt`, průběžně.
- Spuštění přes `nohup` s PID souborem; zabíjí se podle PID, nikdy podle jména procesu. Běh se nesleduje, stav se čte, až se RemoteFox ozve.
- Před plným během krátký test (30 řádků, 150 000 tahů), že kontrola projde.

**Otevřené**

- **Restart:** zatím nejde; když proces spadne, začíná od začátku. Navrhuju: každých N tahů uložit nejlepší klíče a stav žíhání do `data/checkpoints/<běh>.json`, při startu s `RESUME=1` pokračovat odtud. Hodina práce, vyplatí se při bězích přes noc.
- Kolik běhů naráz: sedm míst (VPS 4, Pi 3). Hlavní návrh: 64 stavů × 3 jazyky, 144 stavů × 3 jazyky, místo ve slově × stará francouzština. Zbylé dva jazyky a varianty z oddílu 4 v další vlně.
- Doba: volný klíč je pomalejší než noc (víc políček, víc dotčených míst), odhad do večera; změřím na testu a napíšu sem.

## Co z noci platí (alternativa `e e`)

250 řádků, 2 000 000 tahů, kontrola prošla ve všech sedmi bězích. Zisk klíčů po stavech nad náhodnými stavy +0,06 až +0,13 bitu (kontrola +0,26 až +1,50); s místem ve slově latina +0,15, stará francouzština +0,24 (kontrola +1,33, +0,53). Slovník sbírá odpad z krátkých slov (`sssiii`, `iiii`, `uuen`), proto má stará čeština 0,52 nad svou kontrolou 0,41. **Čtení: ne**, s výhradou nuly z jednoho zamíchání u staré francouzštiny s místem ve slově. Rukopis se dostane na bity čistého jazyka (3,0 až 3,3) i pod jedním klíčem: text je málo entropický a samotné bity nic neříkají, jen zisk nad nulou a slovník.

## Stav kódu

`scripts/state_sudoku.py` a `scripts/state_sudoku_fast.py` jsou v commitnutém stavu (čtou lavici jako `e e`, jedno písmeno na znak, klíče nevypisují). Volný klíč, lavice jako znak, výpis klíčů, nula třikrát a restart nejsou napsané. Nic neběží.
