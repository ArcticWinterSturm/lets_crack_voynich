# Jak se kolo používalo: f66r jako praktická ukázka (4. 11. 2026)

Zadání RemoteFoxe (4. 11.): podívat se na kolo a f66r jako na praktickou ukázku použití, vymyslet, jak se to dělalo, zformovat hypotézy nebo najít chyby v myšlení, ideálně s něčím do poolu. Hypotézy v tomhle zápisu jsou **moje (agentka)**, kde není řečeno jinak; jeho otázky a teze jsou označené jménem. Nic z toho nejsou fakta, žádný řádek FAKTA z toho nevzešel.

Podklady: sken kola s přepisem, sken f66r (`data/scans/f66r.jpg`, výřezy sloupce a znaků 172 a 195), jeho přepis f66r z papíru (`box.sources.f66r.lines("paper")`), úhly kola z `box.sources.wheel`, obálka `box.wheel.envelope`, krátké programy `scripts/bruteforcers/short_programs/` (VM, jen jeden otočný disk). Rychlé skripty leží mimo repo (`/tmp/kolo_pouziti.*`), nejsou registrované a nemají zasazenou kontrolu: všechna čísla níž jsou orientační.

## 1. Co je vidět

**172 a 195 jsou jeden znak.** Výřezy obou ve čtyřnásobném zvětšení: obě „vidlička“, levé rameno krátké, pravé se zvedá do kapky; 195 je jen bledší, 172 má vlevo drobný náběh. Souhlasím s ním (stejně už analýza kola, „Číslované znaky na listu a na kole“). Dál čtu 195 jako 172.

**`saiin` leží v prstenci 1 nad jediným znakem řady, a to nad 172.** `saiin` 297,6–306,1°, 172 čtvrté kopie 297,3–300,0°, nic jiného z řady pod ním není. Sloupec u `saiin` má 195 (= 172) a `l`. Že `saiin` stojí nad švem řady, bylo vidět už 8. 10. (spojení dokumentů, „Kde něco sedí“, bod 1); nové je jen, že první znak bloku je přesně ten znak pod ním.

**`saly` leží nad `l d` (313°, 318°), sloupec u `saly` má `d` a `sh`. A jediné samostatné `sh` prstence 1 (55,4–58,5°) leží přesně nad `d` druhé čtvrtiny (55,9–57,8°).** Oba znaky bloku `saly` jsou tedy svázané s `d`: `saly` nad `d` první čtvrtiny, `sh` nad `d` druhé, o 98° dál, což je délka čtvrtiny 1 (97,7°). Jedno místo, vybrané po prohlédnutí.

**Trojznakové bloky končí znakem ze švu řady.** `qor` (`y d o`), `fary` (`f y o`), `doly` (`x t o`), `ykaly` (`f e 172`): poslední znak je `o` (místo 1) nebo 172 (místo 17), a to jsou sousedé přes čáru začátku (172 na 297°, `o` na 309°). Že trojice končí `o`, je v teorii od 26. 10.; 172 jako táž věc z druhé strany švu je moje čtení. Naivně (7 švových znaků z 34) je to (7/34)⁴ ≈ 0,2 %, ale vybrané po prohlédnutí.

**Dvě `o` stojí u řádků bez textu** (za ř. 17 a za ř. 24) a třetí u krátkého posledního řádku prvního odstavce („wtf with that o“). Znak, který nemá řádek, nemůže být nastavení řádku; je to pokyn. Za druhým prázdným `o` přichází blok `saiin`, tedy slovo, které stojí na čáře začátku, se znakem 172, který stojí na čáře začátku.

**`x` stojí ve sloupci třikrát a pokaždé hned za 169, 172 nebo `o`** (`f 169 | x air`, `f e 172 | x t o`, `o x`). Na řadě je `x` místo 6, hned za zobáčkem `v` (místo 5).

**`f` a `p` ve sloupci říkají půlku kola.** Místo 9 řady je `f` jen ve čtvrtinách 1 a 2, `p` jen ve 3 a 4. Sloupec má `f` čtyřikrát (`dary`, `salf`, `fary`, `ykaly`) a `p` jednou, v posledním bloku (`raral`). Kdo píše `f` nebo `p`, říká tím i polovinu kola, ostatní znaky řady polohu nedělí.

**Šipka pod nápisem v rohu f66r je obrácené `v` s nožkou.** Na stránce, kde se kolo vysvětluje, se `v` používá jako ukazatel „tohle znamená tohle“. Podporuje to jeho čtení `v` jako šipky; na kole stojí tři `v` u čáry začátku.

**Proč vzácná slova, když je to návod** (jeho otázka). Slova sloupce nejsou slova textu, ale štítky z kusů kola: rodiny `sal` + {`s`, `y`, `f`}, {`r`, `d`, `f`} + `ary`, `qo` + {`r`, `tesy`, `kal`, `lsa`}; obměna je vždy znak řady (známé: šablona sedmi slov, poslední glyf mezi znaky 5 z 15, I77). K tomu moje: `q` je na kole jen v `qokar` (222°) a pod `qokar` leží z řady `l d r`; `qo-r`, `qo-l-sa`, `qo-kal` nesou právě ty znaky a `qokal` je doslova `qokar` + `okal`, dvě sousední položky. Štítek adresy z kusů kola musí být vzácné slovo, protože žádná věta ho neřekne.

**Řádek u `saly`** (jeho dotaz, jestli najednou jde z kvadrantu). Kusy ř. 12–13 (`daly daiin dal(sh)edy`, `daiir`, `daiin`, `lkarol`) se podobají prstenci 3 přes čáru začátku (`dal 172 daiin aiin otal daro v | daiin otey`) a `daiir` prstence 1 (105°). Měřením níž (H5) se ale řádek do jedné čtvrtiny nesoustředí víc než slova zamíchaná mezi řádky.

## 2. Hypotézy, jak se to používalo

Každá jako postup pro člověka se svíčkou, s tím, co předpovídá na f66r, co rychle vyšlo a verdikt.

### H1 (agentka): sloupec je souřadnice na vnějším disku

**Postup:** slovo bloku najdi v prstenci 1 (vybere čtvrtinu, protože řada je čtyřikrát a znak sám nestačí), znak u řádku je znak řady pod ním; na ten znak namiř zobáček otočného disku. **Předpověď:** ř. 12 = `d` čtvrtiny 1 (318°), ř. 25 = 172 čtvrtiny 4 (297°). **Ověření** (`addr.py`): každé slovo sloupce položené na nejbližší úsek prstence 1 (1–3 položky, editační vzdálenost), znaky řady pod ním; zásahy 5 z 34 (nula: skupiny znaků rozdané mezi slova, 20 000×, p 0,85), s okrajem jedné položky 14 (p 0,63). Doslova jsou na kole jen `saly` a `saiin` a obě sedí; dvojice náhodou zhruba 5 %, vybraná po prohlédnutí. **Verdikt:** jako pravidlo pro celý sloupec padá; dva body (`saly` → `d`, `saiin` → 172) slabé.

### H2 (agentka, nad jeho třemi díly): sloupec natáčí prstenec 1 proti prstenci 2

**Postup:** „slovo nad znak“: polož položku prstence 1 nad znak řady. To má smysl, jen když prstence 1 a 2 jsou dva disky (jeho špalek a dva kruhy z f66r, rozdělení `1|2|34` nebo `1|23|4`). Řada čtyřikrát dokola pak dává čtyři polohy pro každé „slovo nad znak“ a druhý znak bloku rozhodne: `saly` nad `d` a `sh` nad `d` jsou dvě polohy o čtvrtinu od sebe. **Předpověď:** oba bloky s doslovnými slovy popisují přesně nakreslenou polohu (natočení 0); blok `saly` posouvá mezi ř. 12 a 13 o čtvrtinu. **Ověření:** nejde, krátké programy v `main` mají jen jeden otočný disk a při řezu `12|34` jsou prstence 1 a 2 jeden kus (ukázka: `any+thread1+item` píše pod všemi 273 nastaveními totéž). **Verdikt:** hypotéza, netestováno; jde do vlny dvou natočení (oddíl 4).

### H3 (agentka): sloupec je posloupnost pokynů, `o` (a 172) je návrat na nulu

**Postup:** u každého řádku jeden pokyn; `o` = vrať disk do nakreslené polohy (zobáčky na čáře začátku), smí stát i u řádku bez textu; blok začíná znovu od nuly. **Předpověď:** trojice končí švem (4 ze 4, vidět předem ne); řádek po resetu (ř. 8, 18, 25) čte prstenec 3 od `daiin`. **Ověření** (`zeroalign.py`, monotónní zarovnání prvních 6 slov proti 10 položkám od každého startu): ř. 18 a 25 mají start 0 prstence 3 na 1. místě z 18, ale start 0 vede (pořadí ≤ 3) i u 12 z 29 ostatních řádků a ř. 27 a 31, které začínají `daiin`, mají skóre vyšší (2,78 a 3,18 proti 2,88 u ř. 25). Je to první slovo `daiin`, ne reset. **Verdikt:** „řádek po resetu čte od nuly“ padá; „`o` je pokyn, ne nastavení řádku“ zůstává hypotéza (prázdné řádky jinak vysvětlit neumím).

### H4 (agentka, k jeho P-B a k příští rodině): číslované znaky a `o` jsou instrukce kola, `x` jde s nimi

**Postup:** znak, který kniha nepíše (169, 170, 171, 172, `v`), je při psaní pokyn (otoč o klik, skoč o čtvrtinu, vrať na nulu, přepni prstenec), proto ho text nikdy neobsahuje; f66r ho píše do sloupce, protože je to návod. `x` po 169 / 172 / `o` je druhá půlka pokynu nebo potvrzení. **Předpověď:** 169 u ř. 9, 172 u ř. 22, 195 u ř. 25 jsou místa, kde se mění stav bloku. **Ověření:** žádné; tři výskyty se změřit nedají. **Verdikt:** hypotéza; f66r dává pro hrubou sílu přiřazení znak → operace jedno pevné vodítko: `o` = reset (oddíl 4).

### H5 (jeho otázka): jde řádek z jednoho kvadrantu? Točí se po písmenu, po slově?

**Ověření a** (`linequad.py`): kusy slov řádku (aspoň 2 písmena, nejlevnější rozklady obálky) v nakreslené poloze, největší podíl ve výseku 90°, proti slovům zamíchaným mezi řádky stránky (300×). f66r prstenec 1 z +1,95, prstence 3 a 4 z −0,97; f58r +1,15 / +1,99; f49v +0,94 / −0,12. Řádek je o chlup soustředěnější než zamíchaný na každé stránce, což dělá žvatlání (sousední slova si jsou podobná), ne kvadrant f66r. Navíc všechny řádky f66r míří na tentýž výsek 185–275° (`qokar`, `okal`: `qo` jinde na kole není) a řádky jednoho bloku si nejsou podobnější než sousední řádky přes hranici bloku (kosinus 0,547 proti 0,552). **Ověření b** (`drift.py`): úhel kusů od čáry začátku podle pořadí slova v řádku (Spearman, nula: slova zamíchaná v řádku): f66r prstenec 1 z −0,79, prstence 3 a 4 −1,67 (spíš proti směru), f58r +1,00 / +1,94, f49v nic. **Verdikt:** „řádek z jednoho kvadrantu“ touhle mírou padá, „řádek jde po kole“ v úhlech kusů na f66r nevidět. Obojí jen pro nakreslenou polohu a kusy bez programu: při otočném disku úhly kusů prstence 3 a 4 nic neznamenají, takže pro točení po písmenu nebo slově z toho neplyne nic. Co z f66r plyne: jeden znak na řádek = stav se mění aspoň po řádku; čtu to jako přesynchronizování na začátku každého řádku (jako Albertiho index), takže chyba písaře umře na konci řádku, což sedí na jeho „chyby jen lokální“.

### H6 (agentka): znak u řádku je natočení zobáčku, zkoušeno ve VM

**Postup:** zobáček otočného disku (řez `12|34` nebo `123|4`, kterýkoli zobáček) na místo řady se znakem sloupce, čtvrtina volná. **Ověření** (`vmcol2.py`): 600 náhodných krátkých programů do dvou kroků (výstup položka, znak, běh, `before`, `after`, `unit`), u 321 živých: kolik slov řádku jde pod nastavením napsat, nejlepší ze „sloupcových“ nastavení minus očekávané maximum stejně velké náhodné sady; nula znaky rozdané mezi řádky (100×). p ≤ 0,05 u 10 programů (3,1 %, čekáno 5 %), rozdíly kolem 0,01 slova. **Verdikt:** slabé, ne ne: pokrytí na nastavení skoro nereaguje (ukázka na ř. 12: `any+below+item` 0,11 až 0,22 pod všemi nastaveními, `any+thread3+unit` 0,78 skoro pod každým), kontrola se zasazeným sloupcem neběžela.

## 3. Chyby v dosavadním myšlení

1. **Lamač neumí to, co sloupec nejspíš popisuje.** Dvě doslovná slova sloupce popisují vztah prstence 1 a prstence 2 (`saly` nad `d`, `saiin` nad 172, `sh` nad `d`). Při řezu `12|34` (jeho sázka od 10. 10. a jediný řez lamače, kde se točí prstenec 3) je tenhle vztah pevný a „nastavení“ z něj nic nenastaví; `thread1` a `find1` jsou pod ním na nastavení slepé. Jestli sloupec něco nastavuje, mluví spíš pro `1|2|34` nebo `1|23|4` (jeho tři díly), které se teprve stavějí.
2. **Model „znak = absolutní nastavení řádku“ má špatný tvar.** I245 (δ = ±(místo − místo `y`) + 17k) i moje H1 a H6 berou každý znak jako polohu pro svůj řádek. Dvě `o` u řádků bez textu tomu odporují: aspoň část sloupce jsou pokyny (relativní krok, reset), ne polohy. Osa má být „znak = operace“ s `o` = reset, ne „znak = místo“.
3. **Měřit nastavení pokrytím nejde.** Pokrytí je vlastnost tvaru (to už README krátkých programů ví), a přesto na něm stojí moje H6 i část starších vln na f66r; jejich „nic“ je slabé. Nastavení se pozná jen čtením zpět s klíčem, kde klíč je společný řádkům (rovnák).
4. **Úhel kusu není stav.** `qo` stojí na kole jen v `qokar`, takže každý řádek s `q` „ukazuje“ na čtvrtinu 4, ať se kolo točí jak chce. Každá úhlová míra musí `q` brát zvlášť (jako I242 skok na `qokar`), jinak měří slovník stránky.
5. **Pareidolie na prvním slově.** Já jsem málem četla ř. 25 jako prstenec 3 od nuly (`ydaiin` ≈ `daiin`, `ot(ch)edy` ≈ `otey`); totéž dělá každý řádek, který začíná `daiin` (ř. 27, 31). Podobnost řádku u `saly` s prstencem 3 (`dal 172 daiin aiin`) má stejný původ: `dal` a `daiin` jsou běžné. Taková podobnost potřebuje nulu z řádků se stejným prvním slovem.
6. **`f`/`p` jako zdroj čtvrtiny se nepoužívá.** VM drží `f` a `p` jako různé znaky různých čtvrtin, ale výklad sloupce s tím nepočítal: `f` u řádku vylučuje čtvrtiny 3 a 4.

## 4. Co z toho jde do poolu

Nic jsem nezařazovala. Tři návrhy, od nejlevnějšího.

**A. Souhlas sloupce f66r s nastavením, které si zvolí čtení (jazyk nerozhoduje).** Každý program vlny 1 (`scripts/short_programs_w1.json`, 11 498) přečíst na f66r jednou s volným nastavením **po řádku** (řádky jako oddíly, `reading.page_of` je bere), klíč společný stránce (rovnák jako dnes). Ze zvolených nastavení pak bez dalšího počítání: kolik řádků má zvolené místo řady = místo znaku sloupce + k (mod 17) pro nejlepší k, a totéž se sloupcem rozdaným mezi řádky (tisíce nul zadarmo), u `f`/`p` i polovina kola. Pravý program a pravý výklad sloupce dá shodu nad nulou, aniž by se cokoli četlo latinsky; je to druhá nezávislá míra vedle V. Cena: odhad jedno čtení f66r (319 tokenů) ~70 až 110 s, tedy ~250 až 350 jádro-hodin za celou vlnu 1. Před poolem praktický test: plant zašifrovaný se zasazeným sloupcem (posun k, reset na `o`) musí shodu ukázat. Chybí: čtení po řádku místo po odstavci ověřit na kulaté cestě. **Upřesnění večer (oddíl 5):** kulatá cesta po řádcích funguje (plant 20 z 32 nastavení zpět), ale souhlas se sloupcem má malou sílu (p ~0,01 i v příznivém případě) a nastavení po řádku má smysl jen u programu, kde se tabulky mezi místy opravdu liší (do dvou kroků nejvýš 38 z 68 míst). Cena se změnila na 1 563 programů do dvou kroků s pevnými řezy, ~50 až 75 s rychlým rovnákem, ~25 až 30 jádro-hodin.

**B. Vlna dvou natočení s vazbou na f66r** (až agentka dvou natočení dodá `two_turns.py` do `blind_v2`). Rozdělení `1|2|34` a `1|23|4`, natočení prstence 1 proti 2 jako druhý registr; pro ř. 12–13 a 25–26 pevně nula (H2), u ř. 13 i posun o čtvrtinu. Jako omezení je to levné: zúží druhý registr ze 68 na 1 až 2 hodnoty na čtyřech řádcích. Velikost se odvodí z ceny jejich vlny, sama nic nepřidává.

**C. Znaky jako instrukce (příští rodina na stole) s vodítkem z f66r.** Přiřazení {169, 170, 171, 172, `v`} → operace {klik +1, klik −1, další čtvrtina, předchozí čtvrtina, přepni výstupní prstenec, reset}: 6⁵ = 7 776 přiřazení; když se z f66r vezme `o` = reset a 172 ≡ druhá strana švu (taky reset), zbude 6⁴ = 1 296 nad každým programem. Na f66r navíc přečíst sloupec jako posloupnost týchž operací (H3, H4) a ptát se, jestli program se zasazenými operacemi čte f66r líp než se sloupcem zamíchaným.

## 5. Pokračování 4. 11. večer: sloupec jako posloupnost operací (H3, H4) čtením zpět

Po zápisu výš (na pokyn controllera: hrát dál s H3/H4, `try` smím, na `steps.py`, `geometry_vm` a dvě natočení nesahat).

**Test bez pravidla** (`colops.py`). Řádky f66r jako oddíly rovnáku: každý řádek dostane vlastní nastavení, klíč (záměna místo → písmeno) je společný stránce, rozhoduje `exact` jako ve vlnách. Ze zvolených nastavení se spočítá, nic se nečte latinsky:
- `rel`: dvojice řádků se stejným znakem sloupce (ne `o`), u kterých je posun zobáčku od předchozího řádku stejný (mod 68; přes prázdný řádek `o` se posun nepočítá);
- `o`: dvojice řádků se znakem `o` (ř. 2, 7, 29) se stejným nastavením (reset na tutéž polohu);
- `abs` vedle: dvojice se stejným znakem a stejným místem řady mod 17 (tvar H1 a I245, absolutní poloha).
Nula: znaky sloupce rozdané mezi 32 řádků textu (prázdné řádky `o` zůstávají), 2 000×, stejná zvolená nastavení. Pravidlo, který znak dělá jaký posun, se nehádá: stačí, že stejný znak dělá pokaždé totéž.

**Kontrola:** plant z latiny zapsaný programem po řádcích f66r, nastavení řízené sloupcem (`o` = výchozí poloha p0, prázdný řádek `o` taky; každý jiný znak = jeden pevný posun, různý pro různé znaky, losovaný tak, aby každý řádek ztratil nejvýš 0,2 písmen); proti tomu plant s náhodným nastavením na řádek. Program brány (`q1+next2+thread4+item`) má v rodině nastavení jen 13 platných míst z 68 a posuny se do nich nevejdou, kontrola proto běží na programech se všemi 68 místy platnými a výstupem na otočném prstenci (`q4+thread3+opposite+item` …).

**Předpověď (zapsaná před čísly):** na plantu řízeném sloupcem `rel` + `o` vysoko nad nulou (p < 0,01), na náhodném plantu kolem nuly. Na f66r: kdyby sloupec byl posloupnost operací a program byl blízko pravého, čekám u několika programů `rel` + `o` nad nulou a `abs` ne; čekám ale spíš nic, protože programy do dvou kroků nejspíš pravý program nejsou a čtení s volným klíčem na 32 krátkých oddílech volí nastavení málo jistě. Výsledek „nic“ bez prošlé kontroly bude slabé.

**Kontrola, co vyšlo** (jeden los, seed 1, plant 32 řádků ve tvaru f66r, nula 2 000 rozdání):
- **Napřed moje chyba:** první kontrola (`q4+thread3+opposite+item`) losovala rodinu nastavení, ve které se točí disk, který program nepoužívá (pravá tabulka byla totožná u 71 z 273 nastavení). Rovnák pak „netrefil“ ani jedno nastavení (0 z 32), ale nebylo co trefit. Plant teď bere jen rodinu, kde se tabulky mezi platnými místy liší (aspoň 90 %). Pro programy bez `find` to splní nejvýš 38 míst z 68 (`q1+below+bench2+item`, `12|34`, zobáček `v` prstence 3); se všemi 68 platnými a různými není žádný program do dvou kroků.
- **Plant řízený sloupcem**, `q1+below+bench2+item`: pravá nastavení `rel` 18 (nula 0,93), `o` 3 (0,09), `abs` 3 (2,36, nic, jak má). Přečtená: správně 20 z 32 řádků, `rel` 2 (nula 0,15, p 0,009), `o` 0, `rel+o` 2 (0,20, p 0,015).
- **Plant s náhodným nastavením na řádek**: přečtená správně 21 z 32, `rel+o` 0 (p 1,0).
- **Co to znamená:** míra pravý sloupec pozná a falešný ne, ale síla je malá. Posun je správně, jen když vyjdou oba sousední řádky, takže z 21 pravých dvojic zbudou 2, a tři resety `o` se ztratí všechny. I v příznivém případě (program, kterým plant psal, a čisté čtení) je to p ~0,01; s chybami písaře, cizím programem nebo řezy bude míň. Kontrola prošla jen na hraně.

**Kontroly na poolu** (`try` `…_af757a`, losy 1 až 3, dva programy; los 3 se sloupcem nenašel posuny, při kterých by každý řádek zůstal platný):
- **Plant řízený sloupcem, 4 ze 4 poznané:** `q1+below+bench2+item` `rel+o` p 0,015 a 0,0015 (zpět 20 a 19 z 32 nastavení); s pevným řezem `q1+below+bench2+unit` p 0,0005 a 0,0005 (zpět 29 a 32 z 32, u losu 2 vrácený celý sloupec: `rel` 18, `o` 3).
- **Náhodný plant, 0 z 6 falešně:** p 1,0 u všech.
- `abs` (stejný znak → stejné místo) na plantu řízeném posuny nikdy nevyskočí, jak má.
- **Kontrola prošla.** S řezem je míra silná, protože řez čte víc slov a rovnák pak trefí skoro všechna nastavení.

**f66r, vzorek 121 programů** (`try` `…_7f3c6c` a `…_d3b47b`, díly 0 a 13 z 26 seznamu 1 563 programů do dvou kroků s výstupem položka, znak a pět pevných řezů; rychlý rovnák; jeho čtení z papíru):
- **Čtou málo:** medián 0,18 slov, nejvýš 0,59. Žádný program nečte f66r tak, aby šlo o čtení.
- **`rel+o` (sloupec jako operace):** p ≤ 0,05 u 4 ze 121 (3,3 %, čekáno 5 %), p ≤ 0,01 u 3. Ty tři jsou jedno a totéž čtení pod třemi jmény (`q1+prev2+find4+before`, `q4+find4+find4+before`, `q4+thread3+find4+unitbefore`, V −8 971, 0,19 slov), tedy jedno čtení, ne tři. Programů čtoucích aspoň polovinu slov je 8 a žádný nemá p ≤ 0,05.
- **`abs` (stejný znak → stejné místo, tvar H1 a I245):** p ≤ 0,05 u 8 ze 121, p ≤ 0,01 u 4. Totéž čtení má `abs` 10 proti nule 3,9 (p 0,004): **všechny čtyři řádky se znakem `d` (ř. 6, 12, 18, 32) dostaly totéž nastavení (zobáček na místo 37) a tři ze čtyř řádků s `f` (8, 16, 20) jiné společné (18).** Nastavení 37 má ale 6 řádků z 32 a každý řádek čte 1 až 4 slova z 8 až 11. Pravděpodobnost, že čtyři `d` padnou na tutéž šestici, je 15 ku 35 960 (0,04 %), ale je to nejlepší ze 16 znaků a ~40 různých čtení, vybrané po prohlédnutí: po korekci zhruba čtvrtina.
- **Stabilita, padá.** Totéž čtení plným rovnákem (ne rychlým), losy 2 a 3: stejné V −8 971, ale jiná nastavení (`d`-řádky 38, 19, 38, 38; `abs` p 0,28, `rel+o` p 0,21). Řádek, který čte 1 až 4 slova, má mezi nastaveními remízu a rovnák volí jedno z rovnocenných. Shoda `d`-řádků byla remíza, ne sloupec.

**Verdikt oddílu 5:**
- **Míra souhlasu sloupce s nastavením po řádku funguje.** Kontrola prošla (s řezem 2 ze 2 plantů s p 0,0005, náhodné 0 z 6).
- **Na f66r ve vzorku 121 programů do dvou kroků nic nad náhodu.** Jediný kandidát se rozpadl na remíze.
- **Slabé, ne ne:** programy čtou f66r z 18 % (medián). Nastavení řádku, který skoro nic nepřečte, není nastavení, takže míra je silná jen u programu, který stránku čte. H3 a H4 zůstávají hypotézy; touhle cestou je otestuje až program, který f66r opravdu přečte.

**Co z toho do poolu (upřesňuje A v oddílu 4):**
- Míra je hotová a levná, jde jako **sloupec navíc k jakékoli vlně na f66r**, ne jako vlastní vlna. Ze záznamu stačí nastavení po řádku. Řádky jako oddíly mění čtení jen v tom, že se nastavení volí po řádku, ne po odstavci.
- **Samostatná vlna celých 1 563 programů** (~25 až 30 jádro-hodin) by podle vzorku dala totéž, co vzorek: programy, které f66r nečtou. Nedoporučuji ji, dokud není program, který f66r čte aspoň z poloviny.
- **Řádky s malým čtením vyloučit nebo vážit:** nastavení řádku započítat, jen když řádek čte aspoň 3 slova, a remízy (víc nastavení se stejnou hodnotou) brát jako „neurčeno“. Jinak míra chytá remízy, jako v kandidátovi výš.

## 6. H2 na dvou natočeních (4. 11. pozdě večer)

Dvě natočení jsou v `main` (`two_turns.py`, I276). Varianta `1|2|34q`: pár 1 = prstenec 1 proti řadě jen 0 nebo ± čtvrtina, pár 2 = vnitřní disk, 204 zobáčků.

**Test** (`~/.cache/kolo_pouziti_save/h2_quarter.py`, lokálně, bez kontroly):
- **Programy:** 634 programů do dvou kroků přes jiný prstenec, jejichž kniha závisí na páru 1 (`two_turns.angles_of` = `pair 1` nebo `two`).
- **Míra:** u každého řádku f66r pokrytí (kolik slov jde napsat) při páru 1 = 0 minus nejlepší při čtvrtině, vždy s nejlepším párem 2. Statistika: průměr přes řádky bloků `saly` a `saiin` (12, 13, 25, 26) minus průměr přes ostatní řádky.
- **Nula:** náhodné čtveřice řádků (5 000).
- **Předpověď před během:** pod H2 víc než 5 % programů s p ≤ 0,05.

**Vyšlo:** p ≤ 0,05 u 28 z 634 (4,4 %), p ≤ 0,01 u žádného. Ani nejlepší programy nedávají řádkům `saly`/`saiin` nulu konzistentně (`[-0,11; 0; -0,11; 0]`); přebytek nesou ostatní řádky, které mají raději čtvrtinu. **Slabé:** pokrytí je hrubá míra a programy f66r nečtou (medián 18 % slov, oddíl 5). Na čtení zpět s klíčem pod `1|2|34q` čeká deploy prefixu `short_programs_tworot:` (controller, po vlně e/i).

**Čtení zpět, 5. 11.** (`scripts/analysis/f66r/h2_tworot.py`, výpis `data/results/2026-11-05_h2_tworot/`):
- **Nastavení:** f66r po řádcích pod `1|2|34q`, 24 programů s nejvyšším pokrytím, řádky pod 3 přečtenými slovy neurčené.
- **Kontrola prošla:** plant H2 4 ze 4, p 0,0002; pár 1 losovaný nic.
- **f66r:** H2 nic. Nejlepší program 2 ze 4 (p 0,046), ale jedno takové p ze 24 je náhodou čekané.
- **Nula se stejnou volností:** program, který f66r čte z 53 %, čte stejně i text s jednotkami rozházenými uvnitř slov (0,52 až 0,55). Těch 53 % je tedy víc tabulek, ne čtení. Slova na svých řádcích dají o 0,05 víc než rozdaná mezi řádky, to je žvatlání.
- **Verdikt:** H2 slabé, nic.

## 7. Dvě ostré stopy pravidel kola (5. 11.)

Sonda pravidel (I278) nevidí nic nad nulou se stejnou volností. Proto dvě úzké předpovědi, každá s plantem psaným týmž strojem s pravidlem a bez (`data/results/2026-11-05_rules_fingerprints/`):

1. **Zdvojená slova při otáčení o čtvrtinu po slově** (jeho anti-písmena). f58r má 0,6 % stejných sousedních slov (2 z ~330). Planty s pravidlem i bez skáčou podle losu mezi 0 a 5,7 %. Nerozlišitelné.
2. **Ocasy `q`-slov při skoku pod `qokar`** mají být méně rozmanité než ocasy ostatních slov. Na f58r je 28 `q`-slov, poměr entropií 0,91 / 0,83. Plant se skokem dá 0,75 až 0,99, plant jen s odříznutou předponou 0,79 až 1,12, takže se překrývají. Kontrola neprošla; entropie z 28 výskytů je navíc posunutá dolů.

**Verdikt:** na jedné stránce jsou obě stopy pod rozlišením, „ne“ z toho neplyne.

**Po stránkách ruky 2** (44 stránek; na pokyn controllera): kontrola neprošla, protože předpověď byla chybná, ne pro malou sílu. Skok pod `qokar` je pevná záměna, takže ocasy nezúží (plant se skokem vyšel spíš rozmanitější). V rukopisu jsou ocasy po `qok` skoro stejné jako ocasy po `ok` u slov bez `q` (−0,1 / −0,2 bitu na stránku): `q` vypadá jako předpona na obyčejném ok-slově.

Skripty: `addr.py`, `linequad.py`, `drift.py`, `zeroalign.py`, `vmcol2.py`, `salydemo.py`, `colops.py` (módy `plant`, `controls`, `batch`, `page`; na poolu jako `try_colops.py`) v `/tmp/kolo_pouziti.oqFD/`; výstupy `try` v `data/try/try_try-colops_20261104T19400*` (dočasné, tmpfs); výpisy tamtéž. Kdyby se z něčeho mělo stát měření, patří do `scripts/analysis/f66r/` s registrací a kontrolou.
