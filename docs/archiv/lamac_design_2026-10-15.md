# Lamač: design a dohody (archiv)

> Doslovné znění stránky `remotefox/lamac_design.md` do 15. 10. 2026. Současný stav je na [nové stránce](../../remotefox/lamac_design.md).

Co o lamači (sudoku po stavech, [popis dnešní verze](../../remotefox/remotefox_bruteforcer.md)) platí, co RemoteFox zadal a co je otevřené. Stav k 13. 10. 2026, 22:05 (I117 zapsáno; fronty běží; lamač teorie napsaný, smoke test). V každé kapitole nejdřív **dohodnuto**, pak **otevřené**. Nic z nového ještě neběží ani není napsané; jak se s kolem točí (zobáček, prstence, předchozí slovo) je další krok, ne tenhle design.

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

**Postup RemoteFox, 13. 10. pozdě večer, a co na něj říká počítání.** Nastavit kolo (snad opsat jako první znak), písmeno latinky → znak řady, najít ho na kole 2; (a) opsat, co je pod ním na kole 4, nebo (b) najít tentýž znak na kole 4 a opsat, co je nad ním na prstenci 3 (u slova půlku); další písmeno v dalším kvadrantu; na novém řádku otočit kolo o jedno doprava (proto se první písmena nemusí poznamenávat). `x` z třetího kruhu; role prstence 1 nevysvětlená.

- (b) má stálou abecedu: 15 ze 17 znaků řady má dvojníka na kole 4 (169v a 172 ne), a nad dvojníky leží při natočeních 0 až 16 vždy 10 až 17 různých položek prstence 3 z 15 vstupů.
- Výstup (b) jsou kusy prstence 3 (10 znaků, 20 slov na půlky): slova knihy z nich jdou beze zbytku poskládat ve 43,5 %, ale půlky dvaceti **náhodných slov knihy** stejných délek dají 27 až 74 %, medián 41,5 %. Slova knihy nejsou ze slov prstence 3 poskládaná o nic víc než z kterýchkoli dvaceti slov.
- (a) zůstává u 8, 9, 2, 2 samostatných položek pod místy řady ve čtyřech čtvrtinách.

Dešifrovač k (b) běží na staging jako `lamac_prstenec3.py` (kus slova → položka 3 → znak kola 4 pod ní při otočení → jeden klíč). Otáčí ale prstenec 3 proti prstenci 4; podle [stránky teorie](../../remotefox/remotefox_teorie.md#latinka-na-rade-postup-sifrovani) jsou 3 a 4 jedno vnitřní kolo a točí se proti řadě. Měří tedy jiný stroj, než stránka popisuje.

**Lamač teorie, 13. 10. 22:00 (`lamac_teorie.py`): stroj přesně podle stránky teorie, s jejími otevřenými místy jako volbami.** Vnější kolo = prstenec 1 a řada, vnitřní = prstence 3 a 4; jediné otočení je mezi nimi, o celá místa řady (0 až 16). Čtení: kus slova → položka psaného prstence → co pod ní leží napevno → co nad tím leží při otočení → písmeno jedním klíčem.

| volba | hodnoty | co znamená |
|---|---|---|
| `--open` | 2 / 4 | otevřená strana: písmeno = číslo místa řady (1 až 17, ve všech čtvrtinách stejné) / písmeno = položka kola 4 (stejný text, stejné písmeno) |
| `--out` | 3 / 1 / 13 | co se píše: položka prstence 3 nad slotem kola 4 / položka prstence 1 nad místem řady / obojí, kus textu jde za svým prstencem |
| `--state` | line / page / pageline | otočení per řádek volně / jednou na stránku / posun stránky + pořadí řádku |
| `--walk` | sign / word / graph-sign / graph-word | obcházení čtvrtin uvnitř řádku, jen v kontrole: po znaku nebo po slově, dokola nebo po pohledech postav 1 → 2 → 3 → 4 → 3 → 4 (RemoteFox 13. 10. 22:00) |

Do čtení obcházení nevstupuje (číslo místa je ve všech čtvrtinách stejné), proto je jen v kontrole. Tři věci, které kontrola naučila (13. 10. večer): stejný text stojí na prstenci 3 víckrát (`o`, `da`, `y`), kus patří první položce, jejíž je celým textem, a šifrování smí psát jen kusy, které se ke své položce vrátí; položka nad mezerou kola 4 nemá písmeno z kola a jde dál jako vlastní znak (v rukopisu 38 % kusů prstence 3), `--gaps nearest` ji dosadí; a hledání otočení přes klíč z náhodného klíče nevyjde, otočení se napřed zarovnají bez klíče z četností symbolů (otočení o jedno posune čísla míst o jedno, srovnává se jen přes místa krytá u obou stavů), odtud žíhání. Písmena, která kolo při daném otočení nepoloží, píše kontrola pevným glyfem mimo kolo, jako to lamač předpokládá u rukopisu (55 % kusů čte pevným klíčem). Dvě kombinace otočení nepotřebují (`--open 2 --out 1`, `--open 4 --out 3`: psaný prstenec sedí na otevřené straně napevno) a lamač to vypíše. Kusy jako u (b): znak, celé slovo, půlky slova. Nula: položky psaných prstenců přeházené po obloucích. Kontrola: jazyk zašifrovaný dopředu (písmeno → místo čtvrtiny, kam se došlo → slot pod ním při zasazeném otočení → položka nad slotem, celá nebo půlka; šum, když tam nic není), projde při 60 % vrácených otočení a zisku 0,1.

**Otevřené**

- Jak se s kolem točí při šifrování (zobáček na znak vstupu, nebo zobáček stojí a nastavuje ho předchozí slovo; slova z listů jako vstup; po písmenech): další krok, mimo tenhle design.

## 7. Porovnání, kontroly, výstupy

**Dohodnuto**

- Pro každý jazyk čtyři čísla: jeden klíč (obyčejná záměna, všechny stavy stejný klíč), klíče po stavech, náhodné stavy, slovník. **Zisk = klíče po stavech proti náhodným stavům;** platí jen, co je nad tím.
- **Nula třikrát**, ne jednou. Noc měla jednu, a +0,24 u staré francouzštiny s místem ve slově se bez rozptylu nedá číst.
- **Kontrola na míru každé variantě:** jazyk zašifrovaný přesně tou šifrou, kterou lamač hledá (stavy, 0 až 3 písmena, přes kolo, po částech slov). Jinak negativ neříká, jestli „není“, nebo „lamač to nevidí“. Práh: do 0,25 bitu od čistého textu.
- Jazyky: stará francouzština, latina, střední horní němčina (tři největší zisky z noci), stará čeština, střední francouzština; všechny přes osekanou abecedu („medieval“: `u`=`v`, `i`=`j`, bez diakritiky).
- **Klíče na konci ano:** nejlepší klíč každého stavu ve výpisu, pár rozluštěných řádků, u kolových variant pro každý znak, kde se chytil. Noc klíče nevypisovala, to byla chyba.
- Zápis: I113 za noc (alternativa `e e`), I114 primitivní pravidla, I115 za hlavní běh; výsledky krátce na [stránce lamače](../../remotefox/remotefox_bruteforcer.md) v oddílu Výstupy, čísla z výpisů.

**Otevřené**

- Vypsat i klíč z nuly, aby šlo vidět, jak vypadá „jen volnost“. Navrhuju ano, jeden.

## 8. Co kde testujeme: plán a stav

| rodina | vstup | stav / klíč | stav k 13. 10. večer |
|---|---|---|---|
| klíč podle stavu slova, 64 a 144 stavů, 0–3 písmena | 250 řádků | po stavech | **ne** (I115) |
| stav = stránka | 12 celých stránek | po stránkách | **ne** (I115) |
| homofony, až 6 znaků na písmeno | 250 řádků | obrácený směr | kontrola neprošla, nic (I115) |
| místo ve slově (248 stavů) | 250 řádků | po stavech | **ne** (I117): nad nulou třída × část slova −0,02 až +0,03 |
| klíč jiný v každém stavu (bez ceny za odchylku) | 250 řádků | po stavech | **ne** (I116, I117): +0,01 nad třídní nulou |
| další jazyky (enhg, me, occitan, italianmed, castilian) | 250 řádků | 64 stavů | stejný obrázek jako u prvních tří jazyků |
| primitivní pravidla z párů značek | řádky | pár, ±6 políček | **ne** (I114) |
| kolo jako tabulka pravidel po úhlu, osm hypotéz | řádky | prstenec 3 / 1 / 4 / dohromady / střídavě | **ne** (I116) |
| kolo řada → řada | řádky | otočení per stav / per řádek, krok 0 / 1 / hledaný, `row12` | kontrola vrací všechna otočení (+0,54); rukopis běží, zatím 3,72 proti 3,06 bez kola |
| kolo řada → kolo 4 → slovo (řetěz) | řádky | část slova → prstenec | padá počítáním, neběží |
| slovo = písmeno | celé ruce 2 a 3 | typ slova → písmeno | **ne** (I117) |
| jednotky z více glyfů (`lamac_jednotky.py`) | 250 řádků | 40 dvojic + 20 trojic glyfů zapínaných žíháním, jeden klíč, bity na glyf, nula glyfy zpřeházené v řádku | napsaný, **neběží**: kontrola (rozvláčná záměna) zapne 1 z 8 zasazených skupin a 9 falešných sloučení častých párů písmen; trigram odmění každé zkrácení výstupu stejně (2,58 bitu pod čistým textem 3,02). Chce jinou míru (slovník, nebo úplný model glyfů), ne další ladění |
| lamač teorie (`lamac_teorie.py`) | 6 stránek | otevřená strana 2 / 4 × psaný prstenec 3 / 1 / oba × otočení stránka / stránka + řádek; `--pieces projection`, `--click item3/search` | **ne** (I120): kontrola prošla 2 z 9 variant, tam kolo čte o 0,9 až 1,4 bitu hůř než bez kola |
| hrubá síla přes postupy (`wheel_programs.py`, `lamac_hruba.py`) | 6 stránek | 111 859 tabulek programů (písmeno na kruhu 1–4, až dva tahy, opis kusu, dvě cesty), nula = program na zpřeházeném kole | **ne** (I120): 0 z 3 909 lepší než bez kola; dvojice s krytím pod 40 % neprožíhané |
| jádro → písmeno / slabika (`lamac_jadro.py`) | celé ruce 2 a 3 | klíč jádro → 0–1 písmeno nebo 0–3 písmena, rámy stranou, nula zpřeházená jádra | smoke: slabika kontrola prošla (30 %), písmeno ne (1 %, 400 řádků); ve frontách Pi a VPS |
| třídy písmen (samohláska / souhláska), jen šev / jen třída, místo v řádku přímo, část slova jako jednotka, jádro jako číslo | | | nenapsané; po dnešním výsledku má smysl jen to, co nestaví na klíči podle stavu slova |

Výsledky s čísly jsou na [stránce lamače](../../remotefox/remotefox_bruteforcer.md).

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

## 10. Co je rozhodnuté

- Klíč podle stavu slova (třída × místo v řádku × šev) text nenese: zisk nad volnou nulou +0,14 až +0,20 je volnost na četnostech znaků a nad nulou držící třídu slova je −0,03 až +0,07 (I115). Totéž s lavicí čtenou `e e` (I113). Klíč na stránku ne.
- Čtení kola po paprsku na nerovnoměrné prstence (1, 3, 4) nemůže nést abecedu: 9 až 15 výstupů na natočení, žádný ve všech. Samostatná položka pod místem řady je jen u 2 až 9 míst ze 17 na čtvrtinu. Slov na kole je 60 proti 7 000 typům knihy. Z řetězu RemoteFox tedy zbývá k testu řada → řada (běží) a „slovo = písmeno“ bez kola (běží).
- Rozluštěné řádky, které vypadají jako jazyk, vypadají tak i z nuly; čte se jen zisk nad nulou a slovník.

## 11. Stav kódu

`scripts/lamac.py` (klíč podle stavu, 0–3 písmena, ceny za klíč, homofony, stránka, třídní nula `--null class`, kontrola se zasazeným klíčem, checkpoint, stav), `scripts/lamac_kolo.py` (řada → řada, otočení per stav / řádek / stránka, krok po znacích, `--row12`, tah prohledávající všech 17 otočení, kontrola na otočení až na společný posun), `scripts/lamac_slovo.py` (slovo = písmeno), `scripts/lamac_prstenec3.py` (postup (b)), `scripts/lamac_teorie.py` (stroj podle stránky teorie: `--open`, `--out`, `--state`, `--walk`), `scripts/lamac_slozeny.py` (řetěz; kontrola padá počítáním), `scripts/wheel_pair_rules.py`, `scripts/wheel_table_rules.py`; `scripts/lamac_queue.py` (fronta na stroj, `kolo:`, `slovo:`, `prstenec3:` a `teorie:` řádky, zámky), `scripts/lamac_prehled.py` (přehled, procenta, věty KONTROLA / VOYNICH, `--put-aside`), `scripts/lamac_pull.py` (stahování ze staging). Testy `tests/test_lamac.py`, `tests/test_lamac_kolo.py`, `tests/test_lamac_teorie.py` (45). Stroje: VPS 6 míst, Pi 3, staging `rfoxstaging` 14; venv mimo synchronizovaný strom (`~/voynich_venv`), `.venv` ve stromu se přes Syncthing rozbíjí.
