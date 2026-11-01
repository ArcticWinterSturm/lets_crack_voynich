# 2026-11-01 bench_flag

```toml
jmeno = "bench_flag"
datum = 2026-11-01
rodina = ""
co = "Lavice s vysokým znakem (ckh, cth, cph, cfh) jako příznak na vysokém znaku (RemoteFox 1. 11.: jiný kruh, cleartext, přenastavení kola, další kvadrant prstence 2): mění se u lavice, ze které čtvrtiny prstenců 1/3/4 kolo bere kusy? Čtyři stránky katalogu obálky a kniha, prstenec 2 jen vstupem (hlavní) i výstupem, odstavec (hlavní) i řádek."
otazka = "Vypadá text za lavicí jinak než před ní (kusy z jiné čtvrtiny prstenců 1/3/4, jeho „najednou dostáváme dkalas a jindy otal“) víc než kolem holé šibenice téže stránky, místa ve slově a téhož X? Pokud ano, je to skok o čtvrtinu (4), nebo kamkoli (3)? Vedle: jsou lavice na stránce pravidelněji rozestoupené, a je vazba jednotky před lavicí a za ní slabší než přes holou šibenici?"
mira = "Profil čtvrtin úseku: slovo rozložené na kusy kola (obálka, mód wheel, prstence 1/3/4), všechny rozklady vážené cenou pro člověka (kus ×1/4, řez ×1/2, řez rodiny a ×1/2), každé písmeno dostane očekávanou čtvrtinu míst svého kusu. D = rozdíl (total variation) profilů přesně 15 písmen před bodem a 15 za ním (1 písmeno u bodu vynechané), průměr přes body; H = L2 − (L1+L3)/2 (půlotočka stejně častá jako čtvrtina = přenastavení kamkoli). Vedle: pravidelnost = −sd mezer mezi lavicemi na stránce (mezery děleny průměrem stránky); přerušení = −průměrné PMI dvojice (jednotka před, jednotka za) z tabulky všech takových dvojic textu."
nula = "Šibenicová (verdikt): lavice rozdané mezi pozice šibenic (lavice i holé) téže stránky, téhož místa ve slově a téhož X, 1 000 losů u rukopisu, 200 u plantu. Náhodná (řádek vedle, bez verdiktu): mezi ostatní jednotky téže stránky a místa ve slově; X neudrží. Viděno = p ≤ 0,01 (p z pořadí)."
kontrola = "Zasazení písaři na skutečném kole v tvaru rukopisu (délky slov, lavice a holé šibenice s X přesně na místech rukopisu), ~4 % lokálních chyb, 30 % cizích kusů, 10 % z řady; stav písaře = místo na řadě, latinské písmeno vybere místo čtvrtiny, kus je celá položka nebo řez položky prstence 1/3/4 na paprsku toho místa. Písaři: quarter (4: +17 míst u lavice), reset (3: kamkoli), ring 2 (1) a cleartext (2: X sám, stav jede dál), canon (lavice = X uvnitř kusu jako holá šibenice); pro rozestupy periodic a random places. Čtyři stránky 20 textů na písaře, kniha 4. Kniha, řádek: skok 4 i 3 kontrola prošla. Kniha, odstavec (hlavní): skok 4 i 3 kontrola NEprošla jen na zasazeném cleartext (viděn ve 2 ze 4, přebytek D 0,006, desetina zasazené čtvrtiny 0,053). Rozestupy a přerušení v knize prošly. Čtyři stránky: skoky, H a přerušení neprošly (síla), rozestupy prošly."
skript = "scripts/analysis/kolo/bench_flag.py"
skripty = ["scripts/analysis/kolo/bench_flag.py", "scripts/box/wheel/envelope.py", "scripts/box/control/run.py"]
commit = "f51a452c"
verdikt = "ne"
vysledek = "Skok u lavice ne: v knize se profil čtvrtin u lavice mění stejně jako u holé šibenice téže stránky, místa a X (odstavec D 0,2061 proti 0,2070, p 0,61; řádek 0,2005 proti 0,2086, p 0,94, kontrola prošla, síla 1,00 pro čtvrtinu a 0,90 pro přenastavení, test by viděl 0,26 / 0,44 zasazeného skoku). Přenastavení proti čtvrtině (H) slabé, bez skoku bezpředmětné. Lavice nejsou pravidelnější než šibenice, naopak se shlukují (z −4,5, p 1,00). Přes lavici je vazba jednotek mnohem slabší než přes holou šibenici (z 25,7, p 0,001; kontrola prošla, vidí příznak 1 až 4, ne kanon): lavice přerušuje běh kusu, ale kolo za ní nebere odjinud. Čtyři stránky: nerozhodnuto (síla)."
fakta = ["I251", "I252"]
soubory = ["bench_flag_run.txt", "bench_flag_summary.json"]
data_v_gitu = true
vyplneno = "ručně (agentka bench_flag, 1. 11. 2026)"
```

**Otázka.** RemoteFox v chatu 1. 11. po I250, doslova: „hm. možná je to prostě .. posun o kruh. jakože tím chce říct že ten znak vzal z jiného kruhu než normálně. třeba normálně bere z 4 kruhu, a když ho vezme z 2, tak dá znak do lavice. nebo možná použije znak z cleartextu, a aby zdůraznil že nebyl šifrovaný, tak ho dá do lavice. nebo přenastaví kolo na jiný znak, a dá ho do lavice, aby bylo jasné že se to stalo. nebo jde na další kvadrant na kole 2, tak ho dá do lavice.“ A hned potom: „jakože .. minimálně to poslední by mělo být vidět na tom že se najednou změní .. odkud kolo pickuje slova, takže by mělo jít vidět že ty řádky najednou vypadají jinak ne?“ Upřesnění téhož dne: „jo, ale pokud považujeme prstenec 2 za vstup, tak víme že výstup bude někde na 1/3/4, vyjímečně 2. mělo by jít vidět že najednou dostáváme dkalas a jindy otal“ (`dkals` r1:27 ve čtvrtině 3, `otal` r3:28 ve čtvrtině 4). Společné jádro: lavice není kus kola, ale příznak na vysokém znaku X. (1) X z prstence 2 místo obvyklého, stav jede dál; (2) X z cleartextu, stav jede dál; (3) přenastavení kola, od lavice libovolný posun; (4) další kvadrant prstence 2, od lavice posun o 17 míst řady. (1) a (2) se liší jen tím, odkud X je, a to žádné písmeno textu neukáže: tady se nerozlišují.

**Zdroj textu.** Běh 1: čtyři stránky katalogu obálky (f49v, f58r, f85r1 jeho čtení, f66r textové řádky z papíru jako jeden odstavec), 4 531 jednotek, 53 lavic (`ckh` 15, `cth` 23, `cph` 12, `cfh` 3), 545 holých šibenic. Běh 2: kniha, text odstavců přes `box.sources` (jeho čtení, kde stránku přečetl, jinde ZL), 207 stránek, 4 130 řádků, 133 624 jednotek, 2 017 lavic (864 / 889 / 198 / 66), 15 965 holých šibenic; 1 534 řádků má lavici, 389 dvě a víc. Abeceda kola: `sh`, `ch` znaky kola, lavice jako svoje X, první čtení jednotky (jeho `{a|b}` a alternativy ZL se neberou).

**Míra a nuly.** Viz hlavička a docstring skriptu. Prstenec 2 je řada sedmnáct čtyřikrát dokola, takže na něm samém čtvrtina vidět není; čtvrtinu nesou místa kusů na prstencích 1, 3, 4 (v úhlu kresby, nula 308,55°, jako `images/teorie/f57v_strips_q*.jpg`). D nezávisí na tom, jak jsou prstence 3, 4 natočené proti řadě (porovnává jen „odkud před“ s „odkud za“); H ano, bere kresbu. Šibenicová nula drží X, protože `p` a `f` stojí na kole jen v některých čtvrtinách: X sám hýbe profilem. Proto náhodná nula jen vedle.

**Předpověď (zapsaná v registraci před měřením rukopisu).** Skok 4: zasazená čtvrtina viděna, ring 2 / cleartext / canon ne (sonda: čtyři stránky 19 z 20, kniha 4 ze 4). Skok 3: přenastavení viděno, čtyři stránky asi neprojdou (sonda 14 z 20). H: přenastavení viděno, čtvrtina ne. Rozestupy: periodic viděn. Přerušení: všichni písaři s příznakem viděni, canon ne; nerozliší 3/4 od 1/2. Očekávání agentky: D v knize neviděno, přerušení v knize viděno. Změny nástroje po sondě (jen planty) a dva časové testy, které vypsaly holou hodnotu D rukopisu bez nuly, jsou v registraci (`changes`).

**Výsledek.**

| text, rozsah | míra (varianta) | kontrola | rukopis proti šibenicím | verdikt |
|---|---|---|---|---|
| kniha, odstavec (hlavní) | D (4, čtvrtina) | neprošla: cleartext viděn 2 ze 4 (přebytek 0,006) | D 0,2061, nula 0,2070, p 0,61, 967 bodů | ne podle čísel, formálně kontrola neprošla; síla 1,00, viditelné 0,16 zasazeného |
| kniha, odstavec | D (3, přenastavení) | neprošla (totéž) | totéž | totéž; viditelné 0,24 zasazeného |
| kniha, řádek | D (4) | prošla | D 0,2005, nula 0,2086, p 0,94, 262 bodů | **ne** (síla 1,00, viditelné 0,26 zasazeného) |
| kniha, řádek | D (3) | prošla | totéž | **ne** (síla 0,90) |
| kniha, prstenec 2 výstupem | D (4 / 3) | neprošla (cleartext 2 ze 4) | D 0,2113, nula 0,2122, p 0,63 | jako hlavní |
| kniha, odstavec / řádek | H (3 proti 4) | odstavec neprošla (reset 3 ze 4), řádek prošla | H −0,0033 (p 0,95) / −0,0024 (p 0,37) | slabé (síla 0,75 / 0,58); bez skoku bezpředmětné |
| kniha | rozestupy | prošla | −0,941, nula −0,863, z −4,5, p 1,00 | **ne**: lavice se shlukují, nejsou pravidelnější |
| kniha | přerušení | prošla (příznak 1–4 viděn 4 ze 4, z ≈ 15; canon 0 ze 4) | 0,075, nula −0,349, z 25,7, p 0,001 | **platí**: přes lavici je vazba slabší než přes holou šibenici |
| čtyři stránky, odstavec | D (4 / 3) | neprošla (čtvrtina 11 ze 20, přenastavení 7 ze 20) | D 0,2024, nula 0,2125, p 0,71, 31 bodů | nerozhodnuto (síla 0,15) |
| čtyři stránky | rozestupy | prošla | −1,012, nula −0,938, p 0,76 | ne (síla 0,92) |
| čtyři stránky | přerušení | neprošla (příznak 0 až 3 ze 20) | z 6,7, p 0,001 | nerozhodnuto (kontrola) |

Po variantách: **(4) další kvadrant: ne.** **(3) přenastavení: ne.** Kolo u lavice nemění, odkud bere kusy, víc než u holé šibenice. **(1) jiný kruh a (2) cleartext: nevyloučené a od sebe nerozlišitelné.** Lavice přerušuje vazbu jednotek, což sedí na X odjinud bez skoku stavu (1, 2). Totéž by ale dalo i čtení kanonu `e` X `e`, které plant „canon“ nemodeluje (viz Meze).

Post hoc (mimo kontrolu a verdikt): rukopis vůbec nese místní profil čtvrtin, jen slabší než plant. Sousední okna jsou si v knize bližší než okna z různých stránek o 0,0215 (D 0,2093 proti 0,2308), u plantu canon o 0,0653, u čtvrtiny o 0,0499, na čtyřech stránkách o 0,0148. Je to asi třetina plantu. Test vidí 0,16 až 0,26 zasazeného skoku, takže by skok viděl i při třetinové lokalitě. Půlky knihy po stránkách střídavě: D p 0,78 a 0,46. Bez nejčastějšího slova s lavicí: p 0,64. Po stránkách katalogu (3 / 5 / 8 / 15 bodů): p 0,97 / 0,95 / 0,60 / 0,33. Nestojí to na jedné stránce ani na jednom slově.

**Na skutečných slovech** (hlavní běh, nejlevnější kusy oken s místy r prstenec:místo q čtvrtina; profil q1/q2/q3/q4):

- f66r řádek 3 `ykshedy chady [cth]dy qokees cheeo okchody chekeey chedy ch[ckh]y`, `cth`: před q0,13/0,28/0,18/0,41 (`qok` r1:39q4, `shd` r1:26q2, `she` r1:49q4 / r3:3q1 / r4:30q4), za q0,48/0,08/0,19/0,24 (`q` r1:39q4 + `okees` r1:5q1, `chee` r1:8q1 + `o`, `ody` r1:34q3 / r4:31q4): D 0,37. Tady text za lavicí „najednou vypadá jinak“ (ze čtvrtiny 4 do čtvrtiny 1).
- f85r1 řádek 28 `… otechdy dal [cph]edy`, `cph`: před q0,15/0,35/0,30/0,20 (`ched` r3:15q2, `or` r3:21q3, `ote` r1:25q2), za q0,47/0,17/0,13/0,23 (`ees` r1:5q1 / r1:8q1, `eeody` r4:31q4): D 0,36.
- f58r řádek 2 `dshodal or [ckh]y olchear char tal ytal ytar`, `ckh`: před q0,13/0,20/0,41/0,25 (`dsh` r1:26q2 + `odal` r3:19q3 / r4:29q3, `or` r3:21q3, `otal` r3:28q4), za q0,19/0,29/0,20/0,33 (`ol` r1:18q2 / r3:9q1, `tal` r3:28q4): D 0,22.
- f58r řádek 20 `ysheo[ckh]y olchey oleesey alaiin …`, `ckh`: před q0,47/0,13/0,17/0,23 (`ees` r1:5q1 / r1:8q1, `aly` r1:1q1), za q0,56/0,19/0,11/0,14 (`chey` r3:2q1, `ees` r1:5q1 / r1:8q1): D 0,15, text se nemění.

Takové skoky jako u f66r.3 jsou kolem holých šibenic stejně časté: průměr D u lavic čtyř stránek 0,2024 proti 0,2125 u rozdaných šibenic. Všech 53 lavic s okny je ve výpisu, 22 z nich nemá na některé straně 15 písmen.

**Meze.**

- Plant opisuje celé položky nebo jejich řezy. Čtvrtinu nese jen kus, který stojí na kole na jednom místě (`dkals`, `otal`); jednotlivé písmeno nebo krátký řez (`e` ze `soefchees`) stojí v každé čtvrtině. Písař, který bere jen písmena nebo krátké kusy, vyzkoušený není a skok by test neviděl: „ne“ platí jen pro písaře s celými položkami nebo velkými kusy (doplněno controllerem 1. 11.).
- Plant zná jen kolo, které bere kusy z paprsku místa řady v nakreslené poloze (70 % kusů), 30 % odkudkoli a 10 % z řady. Stav se mění jen u lavice a přes konec řádku jde dál. Písař, jehož kusy nejsou místně vázané (bere z celého kola bez ohledu na stav), skok nemá čím ukázat. Lokalita rukopisu je ale třetinová, ne nulová.
- V hlavním běhu kontrola formálně neprošla: písař s osamělým X bez skoku ukáže v knize malý přebytek D (0,003 až 0,006), protože lavice přeruší kus, kdežto holá šibenice leží uvnitř kusu. Rukopis leží pod nulou (−0,0008), tedy i pod tímto přebytkem. Čistě prošlý verdikt „ne“ dává rozsah řádek.
- H (3 proti 4) bere čtvrtiny v nakreslené poloze. Zasazenou čtvrtinu nevidí (Fq 0 z 20, 1 ze 4 v sondě), proto se 3 a 4 odlišují jen přes zasazené přenastavení. Na čtyřech stránkách to nejde vůbec.
- Rozestupy předpokládají kolo, které se točí stejnoměrně (lavice při každém přechodu čtvrtiny). Kolo, které skočí jen na pokyn otevřeného textu, pravidelné rozestupy dávat nemusí.
- Přerušení odliší příznak (1 až 4) od lavice, která je X uvnitř kusu jako holá šibenice. Neodliší ho od kanonu `e` X `e`, kde sousedé lavice sousedí s `e`, ne s X. Přebytek rukopisu (0,42) je trojnásobek přebytku zasazených příznaků (0,14).
- Čtyři stránky mají 31 bodů s plnými okny (z 53 lavic): na skok nemají sílu.
- Čte se první čtení jednotky; jeho alternativy `{a|b}` a alternativy ZL ne. Holé `c` před šibenicí (I111, 79× v knize) se jako lavice nebere.

**Co doplnila agentka (osy, ne pevná volba).** Stav písaře jako místo na řadě, kterým latinské písmeno vybírá místo v rámci čtvrtiny, a kus z paprsku toho místa (RemoteFox řekl „kvadrant na kole 2“ a „výstup na 1/3/4“). Dále podíly 30 % cizích a 10 % z řady, ceny rozkladů (kus 1/4, řez 1/2), okno 15 písmen a odstavec jako úsek, a nula s týmž X. Přenastavení je v plantu skok kamkoli na řadě, kanon je lavice uvnitř kusu.

**Soubory.** `bench_flag_run.txt` obsahuje hlavičky registrací (pravidlo, předpověď, změny po sondě), tabulky kontrol všech běhů, post hoc lokalitu a části a všech 53 lavic čtyř stránek s profily a nejlevnějšími kusy oken. `bench_flag_summary.json` obsahuje řádky plantů a rukopisu po bězích a post hoc.
