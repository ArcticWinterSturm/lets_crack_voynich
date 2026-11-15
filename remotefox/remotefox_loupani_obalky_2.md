# Loupání obálky 2: malé kroky mezi sousedy, lavice, kvadranty

Stav k 14. 11. 2026 večer. Navazuje na [Loupání obálky](loupani_obalky.md) a na [způsoby a škrtání](remotefox_loupani_obalky_skrtani.md). Slova a položky v abecedě kola. Jeho slova jsou v rámečcích doslova (chat agentky kola, 14. 11. 2026 večer); všechno ostatní je čtení agentky kola (Fable 5.2), které on nepotvrdil. Je to zápis diskuse, ne verdikt: nic tu není změřené proti nule tak, aby z toho plynulo „platí“ nebo „ne“.

![Kolo na f57v, sken s latinkou nad každým slovem](../images/teorie/f57v_kolo_sken_s_prepisem.jpg)

## O co jde

> !! (RemoteFox, 14. 11. 2026 večer) „prijde mi ze vzdycky reknu ze jdeme koumat jak kolo funguje a model se casem utrhne nekam uplne jinak.“

> !! (RemoteFox, 14. 11. 2026 večer) „musi to jeste nejak vysvetlit lavice / znaky v lavici, nestaci je napsat, musime nejak odhalit co to dela, jsou tam jeste dalsi constrainy, treba to zvatlani s q nam rika ze se pouziva jediny kvadrant k vystupu“

Větu o jediném kvadrantu hned potom opravil (oddíl o žvatlání níž). Stránka drží pohromadě, co z večera zbylo: žvatlání jako obecný mechanismus, znaky v lavici a jejich místa na kole, kvadranty. Má sloužit jako podklad pro programy, které to budou zkoušet hrubou silou; ty zatím nejsou.

> !! (RemoteFox, 14. 11. 2026 večer) „zatim stale diskuze.“

## Proč postup pohromadě sám nekouše

Čtení agentky kola. 13. 11. se ukázalo, že podmínka volby podle stavu kola nemá na vnější vrstvě zuby: poloha disku je daná písmenem, písmeno je bez klíče volné, takže každou podmínku jde splnit. Sonda z 13. 11. (není v repu): pravidlo „další disk podle toho, jestli pod značkou něco leží“ napíše v mediánu 965 slov z nejvýš 983 a táž podmínka pootočená proti kolu dá totéž.

Postup tedy potřebuje něco pevného navíc. Dnešní constrainty (žvatlání jako mechanismus, lavice) jsou kandidáti na to pevné.

## Žvatlání jako obecný mechanismus

> !! (RemoteFox, 14. 11. 2026 večer, oprava k větě o jediném kvadrantu) „ty kvadranty vysvetli. jakoze rozhodne ne ze se ma pouzivat jen jeden kvadrant k vystupu, to byla otazka u zvatlani. jakoze hypoteza; v textu by melo byt videt zvatlani po jinych slovech, ktery clovek nepozna jako zvatlani, ptze se jinak potkaj ty slova (treba je pod tim kratsi slovo nebo tak neco), ale mel by to byt stejny mechanismus.“

> !! (RemoteFox, 14. 11. 2026 večer) „jo, to s tím "q" by mělo fungovat i na další slova. mělo by to být vidět v textu.“

Jak to čte agentka kola, na položkách kola:

- Na f66r ř. 5 (`qokeeody qokeody qokeody qokar`) je žvatlání vidět, protože se nůž posunul o jeden znak uvnitř dlouhé položky prstence 4 `oteeody`: napřed zbyde `eeody`, pak `eody`.
- Stejný malý pohyb jinde vypadá jinak. Prstenec 4 má 31 z 36 položek jednoznakových. Posun o jedno místo tam nedá kratší konec, ale záměnu konce: `l`→`r` (`l r` stojí na prstenci 4 vedle sebe dvakrát), `s`→`y`, `k`→`x`. Tedy `dal dar`, `ol or`, které jako žvatlání nikdo nečte.
- Na prstenci 1 stojí `qokar` hned vedle `okal okal` a za nimi značky `d o l`. Posun o položku dá `qok-`→`ok-`, posun o značku `o`↔`l` na začátku slova.

> ?? Hypotéza (agentka kola, ostrá podoba jeho věty): sousední slova se liší o kus, který na kole leží hned vedle, a liší se na tom konci slova, který nese pohyblivý disk.

## Výpis sousedních dvojic na kole

Pohled, ne měření ([výsledek s celým výpisem](../data/results/2026-11-14_neighbour_look/README.md)). Vstup je 64 blízkých sousedních dvojic slov na šesti stránkách (f66r, f58r, f49v, f85r1 v jeho čtení; f80r a f85r2 ze ZL) z měření druhého vlákna z 10. 11.; nula je 20 rozdání týchž stránek. U každé dvojice výpis říká, jestli kus, kterým se slova liší, leží na některém prstenci vedle sebe, a kde stojí v řadě sedmnácti.

Počtem nad nulou nic:

| co | text | rozdané stránky |
|---|---|---|
| záměna znaku, oba znaky sousedí na prstenci přes hranici položky | 10 z 23 | 2 až 11 z 12 až 32 |
| přidaný nebo ubraný kus jako krok řezu přes hranici položky | 5 ze 41 | 3 až 11 z 26 až 50 |

Na 64 dvojicích test sílu nemá a slovník stránky dá totéž. Zajímavá jsou slova (výřez; `r4:2` je položka 2 prstence 4 počítaná od nuly, místa řady od 1):

| řádek | dvojice | co výpis říká |
|---|---|---|
| f58r.2 | `ytal` → `ytar` | `l r` sousedé na prstenci 4 (položky 2–3 a 15–16), přes hranici položky; řada 2 a 4 |
| f58r.5 | `ar` → `al` | totéž, opačným směrem |
| f49v.50 | `chol` → `chor` | totéž |
| f80r.12 (ZL) | `l` → `r` | totéž; slovo je jediný znak |
| f58r.18 | `okal` → `otal` | `k` a `t` nesousedí nikde; řada 7 a 11 |
| f85r1.29 | `okar` → `otar` | nesousedí; řada 7 a 11 |
| f85r1.5 | `kedy` → `tedy` | nesousedí; řada 7 a 11 |
| f85r1.5 | `tchedy` → `kchedy` | nesousedí; řada 11 a 7 |
| f80r.12 (ZL) | `qokain` → `qotain` | nesousedí; řada 7 a 11 |
| f66r.76 | `qocthedy` → `qokedy` | lavice proti holému znaku; nesousedí |
| f80r.17 (ZL) | `sheckhy` → `sheky` | lavice proti holému znaku; nesousedí |
| f58r.35 | `ckhol` → `shol` | lavice proti `sh`; nesousedí |
| f85r1.16 | `qokar` → `okar` | `q o` za sebou jen uvnitř `qokar` (prstenec 1, položka 39) |
| f80r.19, f80r.32 (ZL) | `qokain` → `okain` | totéž |
| f80r.24 (ZL) | `oty` → `qoty` | totéž |
| f58r.5 (dvakrát) | `char` → `ar` | `ch a` na kole za sebou nestojí |
| f85r1.11 | `dal` → `chdal` | `ch d` na kole za sebou nestojí |
| f49v.6 | `chcthy` → `cthy` | `ch` před lavicí na kole nestojí |

Jak to čte agentka kola:

- **`l`↔`r`:** třikrát na konci slova, jednou jako celé jednoznakové slovo. Oba znaky jsou sousedé na prstenci 4, v řadě stojí na místech 2 a 4.
- **`k`↔`t`:** `k` a `t` nesousedí nikde na kole. V řadě stojí na místech 7 a 11, oba jsou znaky z lavic a leží souměrně kolem středu čtvrtiny. Zbytek slova se nemění.
- **Lavice proti holému vysokému znaku:** `qocthedy`→`qokedy`, `sheckhy`→`sheky`; mění se i znak (`t`→`k`) nebo jen lavice kolem něj. `ckhol`→`shol` sem nepatří: proti lavici stojí `sh`, vysoký znak zmizel celý.
- **`q` vpředu:** `q o` je na kole jen uvnitř `qokar`.
- **Nesedí nikam:** `ch` vpředu přidané nebo ubrané. Na kole `ch` před `a` ani před `d` nestojí.

> ?? Hypotéza (agentka kola): malý krok mezi sousedy má dva druhy. `l`↔`r` a `q` jsou posun po prstenci. `k`↔`t` posun po prstenci není: je to stejné slovo se značkou na druhém ze dvou vysokých míst řady. Vysoký znak ve slově by pak nebyl kus opsaný z disku, ale opis toho, na čem v řadě stojí značka.

Prstenec 2 jako zdroj výstupu neumí VM (`scripts/vm2/README.md`, „Co chybí“); solver z 10. 11. z něj celé znaky bere. I323 zkoušel jen znak uvnitř lavice.

**Staženo téhož večera.** Na f66r ř. 5 (`qokeeody qokeody qokeody qokar`) jde `k` z položky `qokar` i s `qo`, ne z řady; opis z řady by tam musel platit zároveň a nemůže. On k tomu:

> !! (RemoteFox, 14. 11. 2026 večer) „also ten ř 5 je co? to jsem myslel ze dava smysl jen s natocenim prstencu ze, doslova z toho muzes zpetne precist natoceni prstencu“

Dvojici `okal`→`otal` jde číst i bez řady: `okal` je položka prstence 1, `otal` položka prstence 3. Ostatní dvojice `k`↔`t` z výpisu (`kedy`/`tedy`, `tchedy`/`kchedy`, `okar`/`otar`, `qokain`/`qotain`) takové dvojče na kole nemají.

## Lavice čtená skrz

> !! (RemoteFox, 14. 11. 2026 večer, k tomu, že `okal` a `otal` jsou položky dvou různých prstenců) „mno, ok. tohle jsem myslel jestli nedelaj teda ty lavice, ze najednou vezmes okal.“

Natočení jde zpátky číst solverem z 10. 11. ([způsoby a škrtání](remotefox_loupani_obalky_skrtani.md)). Ten ale u lavice kolo nastavoval volně znovu, takže neříkal, jestli se tam něco pohnulo. Nově se slovo s lavicí čte celé z kola (lavice jako holý vysoký znak, nebo `e` + znak) a řada říká sama, kde drží a kde se trhá ([výsledek](../data/results/2026-11-14_bench_through/README.md); čtyři stránky v jeho čtení, 53 lavic, nula 20 rozdání týchž stránek):

| co | text | rozdané stránky |
|---|---|---|
| řada se trhá mezi slovem s lavicí a sousedem | 9 ze 46 (0,196) | 0,233 (0,132 až 0,342) |
| řada se trhá mezi slovem s holým vysokým znakem a sousedem | 70 z 332 (0,211) | 0,219 (0,175 až 0,258) |
| řada se trhá mezi slovy bez vysokého znaku | 10 z 220 (0,045) | 0,094 (0,052 až 0,129) |
| vysoký znak jako samotný znak řady: slova s lavicí | 0,241 (32 slov) | |
| vysoký znak jako samotný znak řady: slova s holým znakem | 0,148 (333 slov) | |

- **Na lavicích se řada netrhá víc než jinde**, ani víc než po rozdání slov. Lavice jako místo, kde se mění nastavení, v tomhle solveru vidět není.
- **Vysoký znak z lavice nejde z jiného prstence než holý.** Rozdíl u řady jsou asi tři slova.
- Slova s vysokým znakem (s lavicí i bez) se trhají čtyřikrát až pětkrát častěji než slova bez něj, v textu i po rozdání: je to vlastnost těch slov.

Slabé ne, ne vyloučení: solver smí mezi slovy otočit jeden disk o cokoli, takže drží snadno; lavic je 53 a zasazený text k tomu není.

### Jak daleko se kolo mezi sousedy otočí

Totéž s velikostí kroku: nejmenší otočení jednoho disku, kterým kolo přejde od psaní jednoho slova k psaní souseda (jednotka je znak řady).

- **Přes všechny dvojice to nic nerozliší.** Slovo s mnoha způsoby jde napsat skoro při každé poloze: do jednoho znaku řady vyjde 0,39 až 0,45 dvojic se slovem s vysokým znakem v textu a 0,45 po rozdání slov. Lavice se od holého znaku neliší.
- **U slov s málo způsoby jeden disk většinou nestačí, ale o kole to neříká nic.** Dvojic, kde obě slova mají nejvýš tři způsoby, je 31. U 23 se z jedné polohy do druhé otočením jednoho disku dojít nedá (po rozdání slov 0,89). Skoro bez otočení jsou tři a všechny jsou totéž slovo dvakrát: `qokeeody qokeody` a `qokeody qokeody` na f66r ř. 5 a `chokeey chekey` na f66r.72.
- **Slovo s málo způsoby není slovo se známou polohou** ([výpis z 15. 11.](../data/results/2026-11-15_settings/README.md)). Ze 126 takových slov má 94 v každém způsobu kus o jediném znaku (`y`, `d`, `o`, `p`, `t`), který leží na kole na mnoha místech. `tchedy` a `kchedy` (f85r1.5, záměna `k`↔`t`) skládá solver z úplně jiných položek: `t` + `che` z `chety` + `dy` z `dydas` proti `k` + `ched` z `chedaiin` + `y`. Kolo položku s koncem `-edy` nemá.
- **Poloha se čte jen ze slov ze dvou dlouhých kusů:** levá část jedné položky po značku a pravá část druhé od značky, jako na ř. 5. `qokeeody` = `qok` z `qokar` + `eeody` z `oteeody`, `qokeody` = `qok` + `eody`, `qokeol` = `qok` + `eol` z `lkeeol`, `qotcho` = `qo` + `tcho` z `tchor`, `chokeey` = `ch` + `okeey`. Slovo s lavicí `shckheody` se s lavicí čtenou jako `k` píše stejně jako `qokeody`: `shk` z `shkeal` + `eody` z `oteeody` při téže značce.

> ?? Čtení agentky kola (15. 11.): ř. 5 není výjimka mechanismu, je to místo, kde se opakuje totéž slovo. „Mezi sousedy se otočí nejvýš jeden disk“ je předpoklad solveru, ne RemoteFoxovo slovo, a výpis ho nepodpírá ani nevyvrací, protože solver lepí konce slov z volných krátkých kusů.

## Znaky v lavici a jejich místa na kole

> !! (RemoteFox, 14. 11. 2026 večer) „podle mě je signifikantní že v lavici jsou specifická písmena, a ne jiná. ty písmena mají docela divné rozložení na kole, jakože prstenec 2 a tak.“

Co je na kole (řada prstence 2 má 17 míst, střed je místo 9):

| místo řady | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|
| znak | `k` | `m` | `f` (čtvrtiny 1–2), `p` (čtvrtiny 3–4) | 169v | `t` |
| v lavici v textu | ano | ne | ano | ne | ano |

- Vysoké znaky stojí na místech 7, 9 a 11; místo 9 je přesně uprostřed. Mezi nimi leží `m` a 169v, které text v lavici nepíše.
- Místo 9 je jediné, kterým se kopie řady liší: `f` ve čtvrtinách 1–2, `p` ve 3–4.
- Na prvním řádku odstavce stojí lavice s `p`/`f` (místo 9) 9× z 15, lavice s `k`/`t` (místa 7 a 11) 1× z 38 (I321; pozorování bez nuly).
- Jediná lavice na kole je `ocfhor` ve středu.

> ?? Hypotéza (agentka kola): lavice jmenuje místo vůči středu čtvrtiny (střed, o dvě před, o dvě za) a `f`/`p` navíc půlku kola.

## Kvadranty

> !! (RemoteFox, 14. 11. 2026 večer) „nevím co je kdvadrant výstupu no. na kole 2 jsou kvadranty, nevím jestli jsou i na kole 1 nebo tak. je to spekulace.“

> !! (RemoteFox, 14. 11. 2026 večer) „jo, pocitam ze jeden staticky dil, dva rotujici.“

Kde kvadranty na kole jsou, jak to čte agentka kola:

- **Prstenec 2:** má je z konstrukce, tatáž řada čtyřikrát.
- **Prstenec 1:** jen tím, že jeho slova leží nad určitými znaky řady; prstence 1 a 2 jsou nakreslené v registru (I293, z týdne 4.–9. 11.; okem dnes neověřeno).
- **Prstence 3 a 4:** nemají je. Nic se na nich neopakuje a točí se.
- **Střed:** má je. Čtyři postavy, nápisy jdou od růžice po začátcích čtvrtin.

Mechanicky: „značka na `o`“ má čtyři řešení a každé otočí disk jinam. Co vybírá kopii řady, se neví: stav, lavice, nebo nic (pak jsou kopie homofony).

## Lavice: kvadrant, nebo otočení

Agentka kola navrhla, že „co vybírá kopii řady“ a „co dělá lavice“ jsou možná jedna otázka. On k tomu:

> !! (RemoteFox, 14. 11. 2026 večer) „mno, tj mozna spojeny, ta 1 a 2. co potrebujes vybirat? rotace a kvadranty. takze bych cekal ze to dela jedno nebo druhy ze“

Čtení agentky kola, co mluví pro které:

| | lavice vybírá kvadrant | lavice je otočení |
|---|---|---|
| počty | vysoké znaky jsou čtyři (`k`, `t`, `p`, `f`), čtvrtiny čtyři, a `f`/`p` už půlky rozlišují | tři místa ze 17 jsou divně málo cílů, leda jako relativní krok |
| co by předpovídalo | stav: platí od lavice do další lavice, slova mezi dvěma lavicemi jdou z jedné kopie | jednorázové: změní kus hned za lavicí |

Proti kvadrantu leží na stole I322 („čtvrtina se nastaví na lavici a drží do další“): úseky mezi lavicemi držely jednu čtvrtinu hůř než úseky mezi vylosovanými místy (medián −1,34 proti +0,57; jen 4 losy z 200 stejně nízko). Je to opačný směr, ne nula. Měřilo se to ale ve stroji s jedním nožem na disk, který je sám zavřený (I314, I325).

Tři čtení toho výsledku:

1. Špatný stroj.
2. Lavice kvadrant nemění.
3. Čtvrtina se mění i jinde a lavice je jen jedno z míst. To by sedělo s I252 (lavice přerušuje běh jednotek).

Agentka kola se kloní ke kvadrantu a I322 bere jako anomálii k vysvětlení.

## Co padlo během diskuse

Agentka kola přečetla jeho větu o `q` („zvatlani s q nam rika ze se pouziva jediny kvadrant k vystupu“) jako „výstup jde jen z jedné čtvrtiny“ a navrhla pevné výstupní okno. On to opravil (rámeček v oddílu o žvatlání). Pevné okno i nula „okno v jiné čtvrtině“ jsou škrtnuté.

## Otevřené

- Co vybírá kopii řady a co dělá lavice (možná jedna otázka).
- Vysoký znak jako opis řady: staženo (ř. 5). Proč se při záměně `k`↔`t` nemění zbytek slova, zůstává bez vysvětlení.
- `ch` vpředu slova: přidané nebo ubrané, na kole pro to místo není.
- Programy pro hrubou sílu na tohle zatím nejsou; diskuse trvá.

## Kde to je

- Výpis sousedních dvojic: [výsledek](../data/results/2026-11-14_neighbour_look/README.md), skript `scripts/analysis/kolo/neighbour_look.py`.
- Dřívější zkoušky lavic: [čtvrtina a disk na lavici](../data/results/2026-11-14_dial_quarters/README.md), [lavice jako viditelné písmeno](../data/results/2026-11-14_bench_letter/README.md), [první řádek odstavce](../data/results/2026-11-14_paragraph_start/README.md).
