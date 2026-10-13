# Lamač: design a dohody

Co o lamači (sudoku po stavech, [popis dnešní verze](remotefox_bruteforcer.md)) platí, co RemoteFox zadal a co je otevřené. Stav k 13. 10. 2026, 18:50 (I115 zapsáno; fronty běží). V každé kapitole nejdřív **dohodnuto**, pak **otevřené**. Nic z nového ještě neběží ani není napsané; jak se s kolem točí (zobáček, prstence, předchozí slovo) je další krok, ne tenhle design.

## 1. Co lamač je

Hledá, jestli je text jazyk zapsaný záměnou, jejíž klíč závisí na stavu stroje. Nezná klíč ani jazyk: jazyky zkouší z `data/period`, klíč si hledá žíháním, zvlášť pro každý stav. Každá varianta se měří proti nule (náhodné stavy, přeházené kolo) a musí projít kontrolou (jazyk zašifrovaný přesně tou šifrou, kterou lamač hledá).

![Tok lamače: text, jednotky, stav, klíč, písmena, skóre; nula, kontrola, výstup](images/teorie/lamac_schema_tok.jpg)

## 2. Vstup: text a jednotky

**Dohodnuto**

- **Text:** odstavcové řádky rukou 2 a 3 (podoba B), bez listu f57v, řádky s aspoň pěti slovy; náhodný vzorek 250 řádků (asi 12 000 znaků), řádky vcelku, slova bez mezer. Pro variantu stav = stránka místo toho 10 až 15 celých stránek. Vedle textu knihy i slova z listů (sloupec f66r, slova na kole f57v, f49v, f76r) jako pracovní příklady, u kterých je vidět, co má vyjít.
- **Znaky:** každý glyf přepisu je znak. **Lavice `ch`, `sh`, `ckh`, `cth`, `cph`, `cfh` jsou vlastní znaky.** Rodina `a` jsou vlastní znaky, každý tvar zvlášť: `ain`, `aiin`, `air`, `aiir`, `al`, `ar`, `am`, `an`; **`air` ≠ `ain`, jistě**, nikdy se neslučují. Běh `i` je jeden znak. Volné tvary (`k`/`t`, `p`/`f`, `ch`/`sh`) se neslučují; lamač je smí poslat na totéž písmeno sám.
- **Čtení „lavice je `e e`“ je alternativa, ne hlavní teorie.** Noční běh 12.–13. 10. jel jen pod ní; výpisy se přejmenují na `data/state_sudoku_fast_ee_*`.
- **Jednotka** = jak velký kus textu je jedno políčko klíče. Hlavní: glyf (s lavicí a rodinou `a` jako znaky). Hrubší varianty: část slova (začátek, jádro, koncovka jako políčko, nebo uvnitř části po glyfech), celé slovo pro pár set častých slov (zbytek po glyfech). Celé slovo pro všechna slova nejde: dva tisíce typů na deset tisíc slov se nenaučí (past `class_seam`).

![Jednotky klíče na jednom slově a co políčko smí dát](images/teorie/lamac_schema_jednotky.jpg)

**Otevřené**

- Ruka 1 (podoba A) zvlášť: až hlavní běh něco ukáže.

## 3. Kde se při dekódování nastavují písmena

Stav = to, z čeho se vybírá klíč. Lamač nepředpokládá, co klíč mění; každé z míst níž je stav v jiné variantě a zisk nad nulou řekne, které klíč opravdu mění.

![Jedna stránka s místy, kde se klíč může nastavovat: stránka, písmeno navíc, slovo před, místo v řádku, třída slova, část slova](images/teorie/lamac_schema_stavy.jpg)

**Dohodnuto**

| co nastavuje | z čeho | stavů | odkud to víme | stav |
|---|---|---|---|---|
| třída slova × půlka řádku × znak před | kolo (čtvrtina), počítadlo, šev | 64 | I95, I96, I101 | hlavní běh |
| třída × čtvrtina řádku × znak před | jemnější počítadlo | 144 | I96 | hlavní běh, vedle 64 |
| … × část slova (začátek, jádro, koncovka) | klíč na část slova | 248 | I103; otázka RemoteFox 12. 10. | hlavní běh (stará francouzština) |
| stránka | barva stránky | 10 až 15 | I112 | další vlna, vzorek z celých stránek |
| místo v řádku přímo (1. až 8. slovo) | počítadlo bez třídy | 8 × 9 | I96 | k výběru |
| jen šev / jen třída | která složka nese zisk | 9 / 4 | I101, I95 | k výběru |
| otočení kola po stavu | kolo nese závislost, viz kapitola 6 | 17 | | další vlna |

**Otevřené**

- Jestli se po slovech nastavuje všechno, nebo jen část (I110: jádro drží vazbu dvě až čtyři slova): varianta, kde stav mění klíč jen pro část slova a zbytek drží.

## 4. Klíč a šifra: co lamač smí

**Dohodnuto**

- Klíč = tabulka jednotka → písmena, jedna na stav. **Políčko smí dát 0 až 3 písmena:** 0 = znak je jen nastavení a obsah nenese (lamač to zjistí sám, nepředpokládá se); 1 = obyčejná záměna; 2 až 3 jen pro lavici a rodinu `a` (ne nutně `ee`, třeba `en`). Dva znaky smějí sdílet písmeno.
- **Omezení se neukládají, lamač je rozhoduje za běhu** (RemoteFox: kdyby to lamač uměl ověřit nebo vyvrátit žíháním, je to lepší než předpokládat). Co má být klíč a co obsah (I103) se nečte z předpokladu, ale z toho, co lamač vyškrtá na nulu písmen.
- **Hypotézy o třídách písmen:** klíč napřed jen do tříd (znak → samohláska / souhláska), prostor malý, skóre proti vzoru souhlásek a samohlásek v jazyce; co projde, se rozepíše na písmena. Hypotézu („rodina `a` jsou samohlásky“) lze zadat ručně jako omezení, nebo nechat najít.
- Stejnou volnost dostane nula i „jeden klíč“, jinak se zisk nafoukne.

**Otevřené**

- Směr šifry obráceně: písmeno → znaky (homofony, jedno písmeno má v daném stavu víc podob). Jiný lamač nad stejným rámem; sedí na „slova knihy se k sobě nehodí“.
- Horní mez písmen na políčko: tři, nebo víc pro `aiin`/`aiir`.

## 5. Algoritmus a skóre

**Dohodnuto**

- Žíhání, dva miliony tahů na klíč. Tah změní jedno políčko jednoho stavu (jiné písmeno, jiný počet písmen, prohození dvou znaků). Skóre jen z míst, kterých se tah dotkl; pomalá verze s přeskórováním celého textu nekonvergovala a nepoužívá se.
- Skóre: bity na písmeno z trigramů jazyka přes celý rozluštěný text. **Slovník do skóre:** trigramy chválí i salát (`sssiii`, `iiii`), proto se přidá bonus za celá slova od pěti písmen; na kontrole se zjistí, které skóre vrátí zasazený klíč spolehlivěji.
- **Detektor jazyka** je `scripts/language_model.py` (trigramy, index shody, slovník se segmentací, osekaná abeceda), jeden model na jazyk; lamač běží per jazyk. Univerzální detektor (otázka RemoteFox 13. 10.): jako **směs jazyků** (skóre = nejlepší z vybraných modelů naráz) jde, jeden běh místo pěti, ale každý tah se skóruje proti všem modelům; nad pěti jazyky by to neběželo. **Měřítka bez jazyka** (index shody, entropie, Zipf) jako cíl žíhání ne: lamač je ošidí (klíč „všechno na `e`“ má krásný index shody); tisknou se jen do výpisu. Cíl zůstává per jazyk, směs pěti jako varianta, když jazyk neznáme.
- Každá varianta nejdřív na 30 řádcích a 150 000 tazích: kontrola projde nebo ne za pár minut. Noc jen pro to, co projde.

## 6. Kolo v lamači

Dnešní lamač bere kolo jen přes čtvrtinu (třídu slova). Páry naproti sobě, paprsky a pravidla se zkoušely zvlášť a bez stavu (I93, I100, I109, pokus 25) a nikdy spojené s klíčem po stavech.

![Dvoustupňový lamač přes kolo](images/teorie/lamac_schema_kolo.jpg)

**Dohodnuto**

- **Dvoustupňový lamač.** První stupeň je kolo, znak → znak: výstup je znak naproti přes deváté místo čtvrtiny, znak na témž paprsku (úhel, co na co ukazuje; paprsky středu a ruce postav), nebo pravidlo (co stojí pod znakem, v každé čtvrtině jinak). Stav říká, o kolik je vnitřní kolo otočené (0 až 16). Druhý stupeň je jeden volný klíč znak → písmena, společný všem stavům. Závislost na stavu nese kolo, ne 64 tabulek; prostor o řád menší a přímější test kola.
- **Kde se vstupuje a kde čte** (RemoteFox: obě varianty, vstup na kole 4, na kole 2, nebo někde mezi, a skákat přes to do dalších kruhů): všechny dvojice prstenec vstupu × prstenec výstupu. Vstupní znak se hledá na prstenci 4, na řadě (2), nebo na prstencích 1 a 3 (tam jsou slova; zásah = položka, která znak obsahuje, s jejím úhlem). **Když znak na zvoleném prstenci není, skáče se dál v daném pořadí** (2 → 1 → 3 → 4): něco matchne na kruhu 1, když nic nematchlo na kruhu 2. Když je výstupem položka prstence 1 nebo 3, je to celé slovo a jde do druhého stupně po svých znacích. Výpis říká pro každý znak, kde se chytil.
- **Přepisovací pravidla** (RemoteFox 8. 10.: „nehledám generátor, hledám šifrovací a dešifrovací pomůcku; minimálně čekám, že tam budou rewrite rules“; pokus 25 je četl ručně z patnácti párů f66r). Tři podoby, všechny jako režim prvního stupně: kolo jako tabulka pravidel (znak řady dává, co stojí pod ním na paprsku, prstence 1, 3, 4 a střed, v každé čtvrtině jinak; výstup je běh jednoho až tří znaků); pravidla na částech slov (jednotka pravidla je začátek, jádro nebo koncovka); pravidla jako páry, inverze (co stojí na kole proti sobě, je „nahraď A za B“; co je na kole, v textu není, I94). Skript `f66r_rewrite_rules.py` tabulku z kola už staví, z něj se vyjde.
- **Primitivní pravidla** (RemoteFox 13. 10.): skupina značek na kole, třeba `o d`, je pravidlo „`o` → `d`“; uplatní se ve slově od začátku po koncovku (koncovka se nechá), samo a spolu s dalšími páry do ±6 políček na témž prstenci. Měří se, jestli po přepisu vyjdou slova knihy častěji než po náhodném páru, a jestli text pod jedním klíčem sedí na jazyk líp. Levné, minuty; patří do první vlny.
- **Otočení po stavu, o kolik** (RemoteFox 13. 10.): nezadává se, zkouší se všechna. Otočení je políčko klíče per stav, 0 až 16 cvaknutí (řada má 17 míst, kolo 4 taky 17 znaků); lamač si pro každý stav vybere žíháním, nula = náhodná otočení po stavech. Jednotka cvaknutí ve dvou variantách: o jedno místo řady (17 na kruh), nebo o čtvrtinu (4 na kruh). Vedle toho **otočení dané znakem, bez hledání:** stav sám říká, kam otočit (třeba zobáček na poslední znak předchozího slova), jedna možnost místo sedmnácti; **obojí se zkouší**, volné otočení i otočení ze znaku (RemoteFox 13. 10.), každé jako vlastní běh.
- **Skok mezi abecedami po stavu** (RemoteFox 13. 10.): vstupní prstenec není pevný pro celý běh, ale políčko per stav: v jednom stavu se vstup dává na kolo 2 (řadu), v jiném na kolo 4, a může se to po stavech prohazovat. Lamač si vybere per stav z {2, 4, 1, 3} stejně jako otočení; nula = náhodný prstenec po stavech. Totéž jde pro výstupní prstenec.
- Nula: položky kola přeházené na prstencích, nebo náhodná otočení po stavech. Kontrola: jazyk zašifrovaný přes kolo (stejný první stupeň pozpátku, náhodný druhý klíč).

**Hypotéza RemoteFox, 13. 10. večer: řetěz přes tři prstence.** Řada (kolo 2, zvenku druhé) je otevřená strana, latinka: proto na ní stojí i znaky, které kniha nikdy nepíše (`v`, 169v, 170, 171, 172; ty voynichština smaže), a proto je tam čtyřikrát, aby byla po ruce dokola. Šifrování: písmeno se najde v řadě, natočením a transpozicí se přenese na kolo 4 (jiné písmeno), a odtud se převede na slovo voynichštiny na prstenci 1 nebo 3. Během řádku se kolem možná netočí, jen se obchází dokola; točí se na začátku řádku (nastavení klíče), nebo na stránku. Dvanácté místo řady je možná `s` (pochybné `r`), `v` je pak písmeno.

Co z toho běží: otočení per řádek s obcházením (`kolo: --state line --step 1`, a krok 0 a hledaný), dvanácté místo jako `s` (`--row12 s`), kolo jako tabulka pravidel po úhlu (`wheel_table_rules.py`, osm hypotéz: který prstenec, i střídavě). Co padá počítáním a neběží: čtení kola 4 pod otočeným místem (9 až 15 různých výstupů na natočení, kontrola složeného lamače `lamac_slozeny.py` má 81 % písmen bez položky) a převod na slovo z prstence 1 nebo 3 (60 slov kola proti 7 000 typům slov knihy; buď je kolo jen návod a tabulka slov jinde, nebo slovo nevzniká z kola). Co by řetěz zachránilo, je jiné čtení kola 4 než po úhlu (po místech: kolo 4 má 28 značek a 5 slov, ne 17) a tabulka slov mimo kolo; to je k rozhodnutí na skenu, ne v lamači.

**Otevřené**

- Jak se s kolem točí při šifrování (zobáček na znak vstupu, nebo zobáček stojí a nastavuje ho předchozí slovo; slova z listů jako vstup; po písmenech): další krok, mimo tenhle design.

## 7. Porovnání, kontroly, výstupy

**Dohodnuto**

- Pro každý jazyk čtyři čísla: jeden klíč (obyčejná záměna, všechny stavy stejný klíč), klíče po stavech, náhodné stavy, slovník. **Zisk = klíče po stavech proti náhodným stavům;** platí jen, co je nad tím.
- **Nula třikrát**, ne jednou. Noc měla jednu, a +0,24 u staré francouzštiny s místem ve slově se bez rozptylu nedá číst.
- **Kontrola na míru každé variantě:** jazyk zašifrovaný přesně tou šifrou, kterou lamač hledá (stavy, 0 až 3 písmena, přes kolo, po částech slov). Jinak negativ neříká, jestli „není“, nebo „lamač to nevidí“. Práh: do 0,25 bitu od čistého textu.
- Jazyky: stará francouzština, latina, střední horní němčina (tři největší zisky z noci), stará čeština, střední francouzština; všechny přes osekanou abecedu („medieval“: `u`=`v`, `i`=`j`, bez diakritiky).
- **Klíče na konci ano:** nejlepší klíč každého stavu ve výpisu, pár rozluštěných řádků, u kolových variant pro každý znak, kde se chytil. Noc klíče nevypisovala, to byla chyba.
- Zápis: I113 za noc (alternativa `e e`), I114 primitivní pravidla, I115 za hlavní běh; výsledky krátce na [stránce lamače](remotefox_bruteforcer.md) v oddílu Výstupy, čísla z výpisů.

**Otevřené**

- Vypsat i klíč z nuly, aby šlo vidět, jak vypadá „jen volnost“. Navrhuju ano, jeden.

## 8. Co kde testujeme: plán vln

| vlna | varianta | vstup | stav | klíč | kolik |
|---|---|---|---|---|---|
| 1 | hlavní běh, lavice jako znak, volný počet písmen | 250 řádků | 64 | 0–3 písmena po stavech | hotovo: ne (I115) |
| 1 | totéž, čtvrtiny řádku | 250 řádků | 144 | totéž | hotovo: ne (I115) |
| 1 | místo ve slově | 250 řádků | 248 | totéž | nad volnou nulou +0,3; třídní nula běží |
| 1 | primitivní pravidla z párů na kole | řádky | pár, ±6 políček | pravidlo | hotovo: ne (I114) |
| 1 | stav = stránka | 12 celých stránek | stránka | po stavech | hotovo: ne (I115) |
| 2 | dvoustupňový přes kolo: naproti / paprsek / pravidlo × vstupní a výstupní prstenec (i per stav) | řádky + listy | otočení volné (17) nebo ze znaku; vstupní prstenec per stav | jeden klíč | po jedné kombinaci |
| 2 | klíč do tříd písmen (samohláska / souhláska) | 250 řádků | 64 | třídy | 3 jazyky |
| 3 | jen šev, jen třída, místo v řádku přímo | 250 řádků | 9 / 4 / 72 | po stavech | 1 jazyk |
| 1 | homofony: až 6 znaků na písmeno, cena za četnosti písmen | 250 řádků | 64, místo ve slově | obrácený směr | hotovo: kontrola neprošla, nic neříká (I115) |
| 3 | část slova a časté slovo jako jednotka | 250 řádků | 64 | hrubší jednotka | 1 jazyk |
| 3 | jádro jako číslo | 250 řádků | | pořadí v abecedě, posun, index do řady | levné |

Padlo dřív: řada sedmnácti jako abeceda s otáčením (I109), volný klíč jedno písmeno na slovo bez stavu (I108), 64 stavů s lavicí `e e` (noc, I113).

## 9. Běh

**Dohodnuto** (RemoteFox 13. 10.)

- **Stroje.** VPS kitakitsune na všech jádrech kromě posledních dvou: osm jader, tedy **šest procesů**. Zároveň Pi (tři procesy, `nice 19`) a případně notebook RemoteFox na některé běhy. Paměť na VPS je 4 GB v cgroupu a OOM už jednou při pěti procesech zabil jeho syncthing a irssi; šest procesů se vejde při 200 až 450 MB na proces (nuly jedou za sebou, ne naráz), před startem `free -m`, pod 1 GB rezervy jen pět.
- **Fronta na stroj** (`scripts/lamac_queue.py`): seznam úloh v `data/lamac_jobs_<stroj>.txt`, runner drží N úloh naráz, hotové (checkpoint `finished`) přeskočí, nové řádky v souboru si vezme sám. Do fronty se dá všechno, co je napsané; RemoteFox 13. 10.: počítat všechno naráz, mez je jen RAM.
- **Úloha = varianta × jazyk** (per jazyk je v pořádku). Každá úloha má vlastní výpis `data/state_sudoku_fast_<varianta>_<jazyk>_run.txt` a vlastní checkpoint `data/checkpoints/<varianta>_<jazyk>.json`: nejlepší klíče, číslo tahu, stav generátoru, hotové kusy (jeden klíč, klíče po stavech, kolikátá nula, kontrola).
- **Pozastavit a pokračovat.** Běh se zabije podle PID (nikdy podle jména procesu); checkpoint se ukládá každých pár minut. Příští start téže úlohy na kterémkoli stroji pokračuje od checkpointu a hotové kusy neopakuje; hotová úloha má ve checkpointu značku `done` a přeskočí se. Checkpointy se synchronizují Syncthingem jako výpisy; jednu úlohu nikdy nespouštět na dvou strojích naráz (konflikt souboru). Úlohy strojům přiděluju jmenovitě při startu, žádné automatické braní z fronty.
- `nohup` s PID souborem; běh se nesleduje, stav se čte, až se RemoteFox ozve. Před plným během krátký test (30 řádků, 150 000 tahů), že kontrola projde.
- První vlna: 64 × 3 jazyky, 144 × 3 jazyky, místo ve slově × stará francouzština, primitivní pravidla; VPS šest, Pi zbytek.

**Otevřené**

- Doba hlavního běhu: VPS 720 tahů/s na kontrole (4 000 znaků), rukopis (12 000 znaků) pomaleji; milion tahů × osm fází, odhad do večera.
- Notebook: jaké prostředí (uv, `data/period`); stejný strom přes Syncthing, nebo kopie.

## 10. Co z noci platí (alternativa `e e`)

250 řádků, 2 000 000 tahů, kontrola prošla ve všech sedmi bězích. Zisk klíčů po stavech nad náhodnými stavy +0,06 až +0,13 bitu (kontrola +0,26 až +1,50); s místem ve slově latina +0,15, stará francouzština +0,24 (kontrola +1,33, +0,53). Slovník sbírá odpad z krátkých slov (`sssiii`, `iiii`, `uuen`), proto má stará čeština 0,52 nad svou kontrolou 0,41. **Čtení: ne**, s výhradou nuly z jednoho zamíchání u staré francouzštiny s místem ve slově. Rukopis se dostane na bity čistého jazyka (3,0 až 3,3) i pod jedním klíčem: text je málo entropický a samotné bity nic neříkají, jen zisk nad nulou a slovník.

## 11. Stav kódu

`scripts/lamac.py` (13. 10. 13:30) umí: lavice a rodina `a` jako znaky (`--bench sign`, `ee` alternativa), stavy 64 / 144 / místo ve slově, políčko 0 až 3 písmena, cena za popis klíče a za políčko lišící se od společného klíče znaku, omezení per stav, skóre bity na znak s cenou za vyhozený znak, nula třikrát, kontrola se zasazeným klíčem (základ + 40 % políček jinak, čtyři dvojice písmen jako jeden znak), výpis klíčů všech stavů a tří rozluštěných řádků, checkpoint s pokračováním (`--checkpoint`), stavový soubor pro `watch` (`data/lamac_status/`). Co se při ladění ukázalo: bez cen za klíč najde lamač klíče s **lepšími** bity než čistý text a špatné (zasazená políčka 7 až 26 %); s cenami kontrola projde na bity a zisk, políčka přesně nevrátí (tři až osm výskytů na políčko), takže měřítkem je zisk nad náhodnými stavy, ne políčka.

Od 14:30 navíc: homofony (`--cap`, `--freq-cost`, kontrola se zasazenými homofony), stav = stránka (`--variant page`), fronta (`lamac_queue.py`), verdikt slovy ve stavu, 18 testů. Nenapsané: třídy písmen, slovník ve skóre, kolové stupně (píšou se), směs jazyků. Primitivní pravidla hotová (`scripts/wheel_pair_rules.py`, I114: ne). Běží první vlna (kapitola 9). Schémata kreslí `scripts/lamac_design_figures.py`.
