# 2026-11-24 column_ring_choice

```toml
jmeno = "column_ring_choice"
datum = 2026-11-24
co = "Znak sloupce f66r (a štítek řádku f49v) jako VOLBA prstence členstvím: nastavuje se prstenec, který ten znak má jako vlastní položku. Tabulka členství; rodina strojů (prstenec se znakem postavený na nulovou čáru, k zobáčku prstence 3 nebo 4, proti témuž znaku řady; řada se točí i proti prstenci 1; jednotka řádek po pořadí, řádek geometricky, blok s nápisem); zvlášť rodina, kde znak říká jen, ze kterého prstence se bere"
otazka = "Skládají se slova řádku z položek, které jsou po ruce, když se prstenec vybraný znakem postaví podle znaku, líp se skutečným sloupcem a nakresleným kolem než se sloupcem přeházeným a kolem rozdaným?"
mira = "Slovo jde, když se celé rozloží na kusy položek po ruce (obálka, kterákoli varianta). Vlastní stav minus ostatní: slova řádku ze stavu vlastního řádku minus průměr ze stavů ostatních řádků téhož člena, součet přes řádky; nejlepší člen rodiny."
nula = "Nejlepší člen celé rodiny týmž kódem (1) na sloupci se znaky přeházenými přes jeho pozice, (2) na kole rozdaném `matched` (`box.wheel.dealt_items`; u rodiny ring napříč prstenci 1, 3, 4, protože uvnitř prstence si prstenec položky nechá). p max = větší z obou p."
kontrola = "Zasazený text ve tvaru stránky (počty slov řádků a jejich délky, bez výplně, bez chyb): podíl 0,3 slov z kusů po ruce jednoho člena se skutečným sloupcem, zbytek z kusů kdekoli na prstencích 1, 3, 4; dva zasazení členové na rodinu. Registrováno: zasazený člen do 5. místa rodiny v ≥ 0,8 textů, p max ≤ 0,05 v ≥ 0,8, text zasazený z přeházeného sloupce p ≤ 0,05 v ≤ 0,2. f66r geo prošla (16 z 16, 14 z 16, 0 ze 4); f66r ring neprošla (15 z 20, 3 z 20); f49v geo neprošla (8 z 20, 16 z 20, 2 z 5); f49v ring neprošla (8 z 20, 1 z 20)."
skript = "workbench/b0/2026-11-24_sloupec_volba/ring_choice.py (test), ring_choice_common.py (kolo jako hodnota, rodina, stavy), ring_choice_table.py (tabulky), ring_choice_word.py (nápis bloku, po prohlédnutí), ring_choice_word_test.py (nápis bloku s kontrolou); staví na workbench/b0/2026-11-24_sloupec/column_common.py a column_state.py"
commit = "viz git log"
verdikt = "f66r, znak staví prstenec, který ho má, a řádek se píše z paprsku: ne (kontrola prošla, síla 1,00). f66r, znak říká jen prstenec, ze kterého se bere: nerozhodnuto (kontrola neprošla). f49v: nerozhodnuto pro obě rodiny (kontrola neprošla). Nápis bloku jako místo na prstenci 1 (hypotéza z lomu, test s kontrolou): ne (kontrola prošla, síla 1,00)."
vysledek = "f66r geo (1408 členů): rukopis +16,7, přeházený sloupec 17,8 ± 3,0 (p 0,65), rozdané kolo 18,4 (p 0,69); zasazený text 27,8 až 43,5 proti nule 16 až 20. f66r ring (36 členů): rukopis +0,7 proti 3,6 ± 3,5, nesouzeno. f49v geo (384 členů): +6,4 proti 9,9 ± 3,7, nesouzeno. Členství: jen řada má 169 a `p`; žádný prstenec nemá `air` (f49v: 140, 192, 164); na všech čtyřech prstencích jsou `y o s d l` (16 ze 34 znaků sloupce). Dvojice znaků bloku jako sousedé nebo na jednom paprsku v nakreslené poloze: 8 z 15 bloků proti 8,3 (p 0,70) a 10,0 na rozdaném kole (p 0,98). Po prohlédnutí: znak řady pod nápisem bloku na prstenci 1: +16,7 proti nápisům rozdaným mezi bloky 8,0 ± 5,2 (p 0,051), proti přeházeným znakům p 0,21. Test s kontrolou (co místo přidá nad položku, která nápis nese): rukopis +12,9, nápisy rozdané mezi bloky 7,6 ± 4,7 (p 0,15), prstence 3 a 4 rozdané kolem stojícího prstence 1 10,2 (p 0,26); zasazená poloha 29 až 67, zasazená shoda písmen −4,6 až +7,0."
fakta = ["I399", "I400"]
soubory = ["table_run.txt", "f66r_geo_run.txt", "f66r_ring_run.txt", "f49v_geo_run.txt", "f49v_ring_run.txt", "f66r_geo_show.txt", "f66r_ring_show.txt", "f49v_geo_show.txt", "block_word_run.txt", "block_word_test_run.txt", "block_word_test_show.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree sloupec_1124b), 24. 11. 2026"
```

**Otázka.** RemoteFox 24. 11. 2026 (chat agentky kola): „tohle bylo msleno tak ze na 66 je v ty rade pred textem pouzit znak x. tudiz vis ze se tim musi nastavovat kolo, ktery ma x, ne jiny kolo.“ Téhož dne dřív: „ty polozky sloupce 66 jsou docela zajimavy, ptze skoro urcite jsou nastaveni kola, takze ti rikaj neco co se nastavuje a kde se sifruje. specialni znaky jako x ti urcuji kola“. K zobáčkům: „počítal bych prostě obojí. nebo že se točí všechny disky že. idk. nebo to taky třeba nejsou zobáčky a kolo vůbec žádné zobáčky nemá.“ K blokům: „jo, jako pokud projdes ty znaky v f66 tak by ti melo byt jasny ktery kruhy to budou ne? a jsou tam pro kazdy napis nalevo dva znaky“. K řadě: „2 se taky může točit vůči 1“.

Hypotéza je čtení agentky kola, ne jeho slova: znak před řádkem říká, KTERÝ prstenec se nastavuje, a to členstvím (nastavuje se prstenec, který znak má jako položku). Co znamená „nastavit“, navrhla subagentka jako osy rodiny.

**Co bylo rozhodnuté dřív a co ne.**
- `column_beak` (9. 11.): šest ukazatelů, každý zvlášť a u všech řádků tentýž (zobáček prstence 1, 3 nebo 4 na znak ŘADY, nit na řadě, zobáček prstence 3 nebo 4 na značku prstence 1), řada stojí, nastavení má vydržet celý řádek pod chamtivým čtenářem. Prstenec se tam nevybíral ničím. Rozhodnuté tím je jen „zobáček pevně daného prstence na kopii znaku v řadě, držený celý řádek“: ne.
- `column_state` (I391): disk vybírá jen `x` (nebo i 169, 172, 195) jako „další disk“ nebo pevné zobrazení, obyčejný znak staví zobáček na znak řady, řada vždy stojí. Ne.
- Nepokryté a postavené tady: výběr prstence členstvím; znak NA vybraném prstenci (ne kopie v řadě) jako to, co se staví; řada jako točný disk, i proti prstenci 1; obě `v` jako zobáček i varianta bez zobáčku; blok s nápisem jako jednotka.

## 1. Které prstence mají který znak (`table_run.txt`)

Položka = celá položka prstence je ten znak. Úhel je střed položky, místa od 0.

| znak | ve sloupci f66r | prstenec 1 | řada (2) | prstenec 3 | prstenec 4 |
|---|---|---|---|---|---|
| `y` | 4× | 1× (101°) | 4× | 1× (98°) | 3× (32°, 113°, 153°) |
| `o` | 5× | 4× (352°, 41°, 252°, 282°) | 4× | 2× (357°, 28°) | 2× (99°, 301°) |
| `s` | 2× | 1× (98°) | 4× | 1× (92°) | 4× (24°, 106°, 137°, 282°) |
| `d` | 4× | 2× (355°, 249°) | 4× | 1× (3°) | 3× (355°, 146°, 162°) |
| `l` | 1× | 2× (10°, 256°) | 4× | 1× (24°) | 5× (315°, 38°, 62°, 128°, 286°) |
| `sh` | 2× | 1× (57°) | – | 1× (201°) | – |
| `f` | 4× | 1× (39°) | 2× | – | 1× (17°) |
| `r` | 1× | 2× (163°, 199°) | 4× | – | 2× (323°, 70°) |
| `x` | 3× | – | 4× | 1× (149°) | 2× (55°, 275°) |
| `e` | 1× | – | 4× | – | 1× (10°) |
| `t` | 2× | – | 4× | – | 1× (122°) |
| 172 | 1× | – | 4× | 1× (235°) | – |
| 195 (čteno jako 172) | 1× | – | 4× | 1× | – |
| 169 | 1× | – | 4× | – | – |
| `p` | 1× | – | 2× | – | – |
| `air` | 1× | – | – | – | – |

- **Jen řada:** 169 a `p`. **Žádný prstenec:** `air`.
- **Na všech čtyřech:** `y o s d l`, dohromady 16 ze 34 znaků sloupce. U nich členství nevybírá nic.
- **Členství zužuje:** `sh` (1, 3), `x` (2, 3, 4), `e` a `t` (2, 4), 172 (2, 3), `f` a `r` (1, 2, 4).
- **f49v** (26 štítků): `e` 4× (2, 4), `f` (1, 2, 4), `r` 2× (1, 2, 4), `p` 2× (jen řada); `o y k s d` na všech čtyřech; 140 (2×), 192 a 164 nemá žádný prstenec.

**Bloky f66r** (nápis na okraji a jeho znaky; z papírového přepisu, ne okem):

| nápis | řádky | znaky a jejich prstence | společné | bez řady |
|---|---|---|---|---|
| `rary` | `f66r.50`–`.51` | `y` 1234, `o` 1234 | 1234 | 134 |
| `sals` | `.52`–`.53` | `s` 1234, `sh` 13 | 13 | 13 |
| `qor` | `.54`–`.56` | `y` 1234, `d` 1234, `o` 1234 | 1234 | 134 |
| `dary` | `.57`–`.58` | `f` 124, 169 2 | 2 | – |
| `ykeol` | `.59`–`.60` | `x` 234, `air` žádný | 234 | 34 |
| `saly` | `.61`–`.62` | `d` 1234, `sh` 13 | 13 | 13 |
| `salf` | `.63`–`.64` | `y` 1234, `f` 124 | 124 | 14 |
| `fary` | `.65`–`.66` | `f` 124, `y` 1234, `o` 1234 | 124 | 14 |
| `qotesy` | `.67`–`.68` | `d` 1234, `s` 1234 | 1234 | 134 |
| `ykaly` | `.69`–`.71` | `f` 124, `e` 24, 172 23 | 2 | – |
| `doly` | `.72`–`.73` | `x` 234, `t` 24, `o` 1234 | 24 | 4 |
| `saiin` | `.74`–`.75` | 195 23, `l` 1234 | 23 | 3 |
| `qokal` | `.76`–`.77` | `r` 124, `t` 24 | 24 | 4 |
| `qolsa` | `.78`–`.79` | `o` 1234, `x` 234 | 234 | 34 |
| `raral` | `.80`–`.81` | `p` 2, `d` 1234 | 2 | – |

Průnik dává jediný prstenec mimo řadu u `doly` a `qokal` (4) a `saiin` (3); u `dary`, `ykaly`, `raral` zbývá jen řada.

**Dvojice znaků bloku v nakreslené poloze** (samostatné číslo; řada se smí točit proti prstenci 1, takže se podle něj hypotéza nesoudí):
- sousedé v řadě: `dary` (`f`, 169), `ykaly` (`e`, 172); sousedé na prstenci 1, 3 nebo 4: `qor`, `fary`, `qotesy`, `ykaly`; na jednom paprsku přes dva prstence: `rary`, `qor`, `saly` (`d` řady pod `sh` prstence 1), `fary`, `ykaly`, `saiin` (172 řady a `l` prstence 4).
- Počty bloků (sousedé v řadě / sousedé jinde / jeden paprsek / cokoli): **2 / 4 / 6 / 8 z 15**.
  - Znaky přeházené přes pozice sloupce (2000×): 1,5 / 4,3 / 6,9 / 8,3; p 0,47 / 0,72 / 0,80 / 0,70.
  - Kolo rozdané `matched` (200×): – / 4,6 / 7,5 / 10,0; p 0,79 / 0,89 / 0,98.
- **Nic nad nulou.** Sousedství `f`,169 a `e`,172 v řadě je vidět, ale dva bloky z patnácti dá i náhodné rozdání znaků.

**Nápis bloku na kole a znaky bloku pod ním:**
- celou položkou jsou jen `saly` (prstenec 1, místo 1; pod ním v řadě `l d`, znak bloku `d`) a `saiin` (prstenec 1, místo 50; pod ním 172 a `o`, znak bloku 195 = 172);
- ostatní nápisy leží jen kusem (`qor`: `qo` v `qokar`; `qokal`: `qoka` v `qokar`, `okal` v `okal`; `dary`: `dar` v `daram`, `dkedar`, `kedar`, `daro`, `teodar`);
- bloků, kde aspoň jeden jejich znak leží pod některým místem nápisu: **12 z 15** proti 9,6 při přeházených znacích (p 0,075); bloků se všemi znaky pod jedním místem: 0.

## 2. Ukázka na `f66r.50` až `.55` (`f66r_geo_show.txt`, `f66r_ring_show.txt`)

**Člen jmenovaný před během** (řádek po pořadí; nastavují se prstence, které znak mají, řada jen když ho má sama; znak k zobáčku prstence 3, prstenec 3 sám svým `v` na kopii znaku v řadě; po ruce paprsek a jedno místo řady na každou stranu; řada se nepíše):

| řádek | znak | prstence | jak kolo stojí | po ruce | jde | nejde |
|---|---|---|---|---|---|---|
| `.50` | `y` | 1, 3, 4 | r3 −3,0° (`v` na `y` řady, 290,9°), r1 −170,1°, r4 −100,8° (jejich `y` k zobáčku) | r1 `yty s y daiir`, r3 `daiin daro v`, r4 `s y l` | 0 z 9 | `pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals` |
| `.51` | `o` | 1, 3, 4 | r3 +15,3°, r1 +27,0°, r4 +8,7°; paprsek 309,3° | r1 `dydas o k sher`, r3 `daiin daro v`, r4 `o v l` | 5 z 9: `sair shekey okal okedy okedy` | `qokeedar qokeedy qokal qokshd` |
| `.52` | `s` | 1, 3, 4 | r3 −20,6°, r1 +175,8°, r4 −8,6°; paprsek 273,4° | r1 `yty s y daiir`, r3 `daiin daro v`, r4 `x s l` | 0 z 9 | všech devět |
| `.53` | `sh` | 1, 3 | r1 −122,9° (`sh` k zobáčku na 294,0°); prstenec 3 stojí, `sh` v řadě není | r1 `rkedam sh ofol`, r3 `daiin daro v`, r4 `o l` | 2 z 10: `dar kolar` | `shdy qotedy chdy chedy qotedal chcpheor ykady qotey` |
| `.54` | `y` | 1, 3, 4 | jako `.50` | jako `.50` | 0 z 8 | `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary` |
| `.55` | `d` | 1, 3, 4 | r3 +25,2°, r1 −35,5°, r4 −35,6°; paprsek 319,2° | r1 `okees d soefchees`, r3 `daiin daro v`, r4 `aiin d 170` | 0 z 8 | všech osm |

Na všech 32 řádcích 71 slov z vlastního stavu, vlastní minus ostatní −1,1.

**Nejlepší člen rodiny** (blok; řada otočená tak, aby kopie prvního znaku bloku stála pod místem prstence 1, které nese nápis bloku nebo jeho nejdelší kus; stav nesený; po ruce paprsek ± jedno místo; řada se píše):

| blok | řádek | jak kolo stojí | po ruce | jde | nejde |
|---|---|---|---|---|---|
| `rary` (`y`, `o`) | `.50` | řada +8,7°, paprsek 215,8° | r1 `okeey daram qokar`, řada `171 y e 172`, r3 `kedar dal`, r4 `otodal` | 1 z 9: `oteedy` | ostatních osm |
| | `.51` | totéž | totéž | 6 z 9: `qokeedar okal okedy qokeedy qokal okedy` | `sair shekey qokshd` |
| `sals` (`s`, `sh`) | `.52` | řada +37,5°, paprsek 137,6° | r1 `dshdy dkals oty`, řada `t s 170`, r3 `chety x`, r4 `l s d` | 6 z 9: `ykshedy chady cheeo okchody chekeey chedy` | `cthdy qokees chckhy` |
| | `.53` | totéž | totéž | 4 z 10: `shdy chdy chedy ykady` | `qotedy qotedal chcpheor dar qotey kolar` |
| `qor` (`y`, `d`, `o`) | `.54` | řada +19,8°, `y` řady pod `qokar`, paprsek 226,9° | r1 `daram qokar okal`, řada `171 y e 172`, r3 `kedar dal 172`, r4 `otodal sheky` | **8 z 8** | – |
| | `.55` | totéž | totéž | 4 z 8: `ykeeody okeody qokeey dyky` | `choekeey chekeody chctho rotaiin` |

Na všech 32 řádcích 135 slov, vlastní minus ostatní +16,7. **Nad nulou to není** (oddíl 3): na sloupci s přeházenými znaky dá nejlepší člen rodiny v průměru 17,8.

**Rodina ring** (znak říká jen prstenec): `.53` se znakem `sh` bere z prstenců 1 a 3 a jde 9 z 10 slov (nejde `chcpheor`); ostatních pět řádků má znak na všech prstencích, po ruce je všech 118 položek a jde 7 až 9 slov z 8 až 9. Rozdíl mezi řádky tu dělají jen lavice mimo kolo.

## 3. Test (`f66r_geo_run.txt`, `f66r_ring_run.txt`, `f49v_geo_run.txt`, `f49v_ring_run.txt`)

**Rodina geo**, osy (žádná rozhodnutá předem):
- jednotka: řádek po pořadí / řádek geometricky / blok;
- znak na víc prstencích: nastaví se všechny (i řada) / řada jen když ho má sama / řada se netočí;
- disky: čtyři volné prstence / prstence 3 a 4 jako jeden disk; řada je vždy vlastní disk, točí se i proti prstenci 1;
- kam se znak vybraného prstence staví: nulová čára / zobáček prstence 3 / zobáček prstence 4 / proti témuž znaku řady;
- který výskyt znaku: první od nulové čáry / s nejmenším otočením;
- stav nesený mezi jednotkami / každá jednotka z nakreslené polohy;
- po ruce: paprsek / paprsek a jedno místo řady na každou stranu;
- řada se píše / nepíše;
- u bloku navíc dvojice: první znak jmenuje prstenec a poslední říká, proti kterému znaku řady ho postavit (a obráceně); kopie prvního znaku v řadě pod položku prstence 1, která je posledním znakem (a obráceně); kopie prvního nebo posledního znaku v řadě pod nápis bloku na prstenci 1.
- 195 se čte jako 172.

f66r má 1408 členů, f49v (bez bloků) 384. **Rodina ring** (po ruce všechny položky vybraných prstenců) má 36 a 12 členů.

Registrace přes `box.control` před prvním řádkem každého běhu (sha v hlavičce výpisu).

| běh | kontrola: zasazený člen do 5. místa | nad oběma nulami | text z přeházeného sloupce | kontrola | rukopis | přeházený sloupec | rozdané kolo | verdikt |
|---|---|---|---|---|---|---|---|---|
| f66r geo | 16 z 16 | 14 z 16 | 0 ze 4 | **prošla** | +16,7 | 17,8 ± 3,0, p 0,65 | 18,4, p 0,69 | **ne** (síla 1,00) |
| f66r ring | 15 z 20 | 3 z 20 | 0 z 5 | neprošla | +0,7 | 3,6 ± 3,5, p 0,78 | 1,2, p 0,59 | nerozhodnuto |
| f49v geo | 8 z 20 | 16 z 20 | 2 z 5 | neprošla | +6,4 | 9,9 ± 3,7, p 0,81 | 7,5, p 0,63 | nerozhodnuto |
| f49v ring | 8 z 20 | 1 z 20 | 0 z 5 | neprošla | +0,6 | 2,5 ± 4,3, p 0,67 | 2,9, p 0,88 | nerozhodnuto |

- **f66r geo:** zasazený text dává 27,8 až 43,5 proti nule 16 až 20 (16 textů; p na dně dosažitelného, 0,012 a 0,038). Rukopis leží uprostřed nuly. Míra by zasazený signál podílu 0,3 viděla.
- **f66r ring:** množiny po ruce jsou celé prstence a překrývají se; zasazený člen řádkový stojí nad přeházeným sloupcem (medián p 0,017), ale ne nad kolem rozdaným napříč prstenci (medián p 0,094), zasazený člen blokový není vidět vůbec (medián p 0,59). Stejná mez jako u širokých výsečí v `column_state`.
- **f49v:** 26 řádků a jen 4 druhy znaků, u kterých členství zužuje. Zasazený člen se nenajde nahoře (8 z 20) a text ze sloupce přeházeného projde ve 2 z 5: sloupec f49v má 5× `y`, 4× `o`, 4× `e`, takže přeházený sloupec je skutečnému často blízko. Čísla rukopisu nesoudím.

**Rozsahy.** „17,8 ± 3,0“ je průměr a směrodatná odchylka NEJLEPŠÍHO člena rodiny přes losy nuly, ne rozsah členů. U zasazených textů je rozsah přes texty.

## 4. Kde se to láme

1. **Půlka sloupce členstvím nevybírá.** `y o s d l` (16 ze 34 znaků) jsou na všech čtyřech prstencích; `x` je na třech. Jeden prstenec mimo řadu vyjde jen z průniku dvojice u tří bloků.
2. **Znak na paprsku nabízí znak, řádek chce nápisy.** Postavím-li `y` prstenců 1 a 4 k zobáčku, jsou po ruce `y`, `s`, `l` a sousedé; `f66r.50` a `.54` potřebují `daiin`, `oteedy`, `qokar`, `oteeody`, `sheky`. Jednoznakové značky stojí na kole pohromadě (prstenec 4 skoro celý, prstenec 1 mezi nápisy), takže paprsek u značky bere zase značky.
3. **Nejlepší člen znaky k místu nepotřebuje.** Místo na prstenci 1 mu dává nápis bloku (`qor` → `qokar`, `sals` → `dkals`), znak jen určí, o kolik se pootočí řada. Proto ho přeházení znaků nesrazí.
4. **`f66r.54` jde 8 z 8, `.55` z téhož stavu 4 z 8.** Blok jako jednotka jednoho stavu nedrží ani uvnitř sebe.

## 5. Z lomu: nápis bloku místo znaků (`block_word_run.txt`, po prohlédnutí)

Hypotéza subagentky, ne jeho: **místo, odkud blok bere, jmenuje nápis na okraji (jeho položka nebo kus na prstenci 1), ne znaky sloupce.** Znaky pak říkají něco jiného než místo.

Hned zkoušeno na 32 členech, kteří staví znak řady pod nápis bloku na prstenci 1:
- skutečné nápisy +16,7;
- nápisy rozdané mezi bloky (1000×): 8,0 ± 5,2, nejvýš 26,6, **p 0,051**;
- znaky přeházené přes sloupec (1000×): 13,9 ± 3,3, p 0,21;
- kolo rozdané `matched` (100×): 11,5 ± 5,6, p 0,19.

**Slabé, jen náznak.** Členové byli vybráni po pohledu na nejlepšího člena, zasazený text není. Rozdané kolo nápis nesrazí (p 0,19), takže část toho je prostá shoda písmen (blok `qor` má řádky plné `qok-`), ne poloha na kole.

Co by to rozhodlo: zasazený text, kde blok bere z okolí položky svého nápisu, a nula, která drží písmena (nápis na témže místě prstence 1, ale sousedé na ostatních prstencích rozdaní). f49v nápisy na okraji nemá, nezávislé svědectví odtud nebude.

Druhá hypotéza z lomu (nezkoušená): znaky, u kterých členství nezužuje (`y o s d l`), nejsou volba prstence, ale něco na řadě (kterou kopii, kterou čtvrtinu); volbu prstence nesou jen `sh x e t f r` a číselné znaky. Test jen na těch 17 znacích má 17 jednotek a na f66r samotném sílu mít nebude.

## 6. Nápis bloku jako místo na prstenci 1, s kontrolou (`block_word_test_run.txt`, `block_word_test_show.txt`)

Hypotéza z oddílu 5 (subagentky): nápis na okraji jmenuje místo prstence 1 (položku, která nápis nebo jeho nejdelší kus nese), řada se pootočí kopií znaku bloku pod to místo a řádky bloku se píšou z paprsku ± jedno místo řady.

**Míra odděluje polohu od shody písmen.** Na řádek: slova, která jdou z položek po ruce v tom místě, minus slova, která jdou už ze samotné položky prstence 1 na paprsku (ta nese shodu písmen nápisu s řádky). Z rozdílu „vlastní stav minus ostatní“, nejlepší z 32 členů (první nebo poslední znak bloku; první nebo nejbližší výskyt; stav nesený nebo ne; paprsek nebo ± 1; řada se píše nebo ne).

**Nuly** (nejlepší člen týmž kódem): nápisy rozdané mezi 15 bloků (300×); kolo, kde prstenec 1 a řada stojí, jak jsou nakreslené, a prstence 3 a 4 jsou rozdané `matched` (100×): položka nápisu zůstane a dává stejná písmena, sousedé ne.

**Kontrola, registrovaná před během, prošla celá:**

| zasazený text (podíl 0,3) | hodnota | nápisy rozdané | kolo s rozdanými 3, 4 | registrováno | vyšlo |
|---|---|---|---|---|---|
| poloha, člen řádkový (10 textů) | 33,0 až 67,1 | 9,2 až 15,4; p 0,003 až 0,007 | 17,6 až 35,0; p 0,010 až 0,030 | do 3. místa a p max ≤ 0,05 v ≥ 0,8 | 20 z 20 a 19 z 20 (oba členové) |
| poloha, člen nesený (10) | 29,0 až 57,4 | 8,3 až 12,7; p 0,003 až 0,007 | 13,8 až 29,0; p 0,010 až 0,089 | | |
| jen shoda písmen (10): slova z kusů položek, které nápis nesou, bez sousedů | −4,6 až +7,0 | p 0,59 až 0,99 | p 0,089 až 0,85 | p max ≤ 0,05 v ≤ 0,2 | 0 z 10 |
| poloha z nápisů rozdaných mezi bloky (5) | 9,4 až 21,8 | p 0,15 až 0,55 | p 0,010 až 0,72 | p max ≤ 0,05 v ≤ 0,2 | 0 z 5 |

**Rukopis: +12,9** (týž člen jako v oddíle 2). Nápisy rozdané mezi bloky 7,6 ± 4,7, **p 0,15**; kolo s rozdanými prstenci 3 a 4 10,2, **p 0,26**. **Verdikt: ne**, při síle 1,00 (zasazená poloha podílu 0,3 dává 29 až 67).

**Ukázka** (nejlepší člen; „jen se sousedy“ = slovo nejde z položky nápisu, jde až s položkami kolem):

| řádek | blok | položka nápisu | řada, paprsek | jen se sousedy | nejde |
|---|---|---|---|---|---|
| `f66r.50` | `rary` | r1 `daram` | +8,7°, 215,8° | `oteedy` | ostatních osm |
| `.51` | | | | `qokeedar okal okedy qokeedy qokal okedy` | `sair shekey qokshd` |
| `.52` | `sals` | r1 `dkals` | +37,5°, 137,6° | `ykshedy chady cheeo okchody chekeey chedy` | `cthdy qokees chckhy` |
| `.53` | | | | `shdy chdy chedy ykady` | `qotedy qotedal chcpheor dar qotey kolar` |
| `.54` | `qor` | r1 `qokar` | +19,8°, 226,9° | sedm slov; `qokar` z položky samotné | – |
| `.55` | | | | `ykeeody okeody qokeey dyky` | `choekeey chekeody chctho rotaiin` |

Dva bloky, kde to nejde:
- **`doly`** (`f66r.72`–`.73`, znaky `x t o`; položka r1 `saly`, řada +156,0°, paprsek 316,3°; po ruce r1 `v saly soeos`, řada `v x k`, r3 `daiin otey`, r4 `v l r`): 5 z 20. `.72` jde `oteedy ykeeody ol ld`, nejde `sshedy sheocthy lshedy chokeey chekey chey`; `.73` jde jen `dor`, nejde `ysheeod qoteeod qotol qoky chckhedy shey dcheol cheky cheo`.
- **`saiin`** (`.74`–`.75`, znaky 195 `l`; položka r1 `saiin`, řada +170,4°, paprsek 301,8°; po ruce r1 `v sher saiin`, řada `e 172 o`, r3 `daiin v`, r4 `o v l`): 5 z 20. `.74` jde jen `daiin`; `.75` jde `sheor ol ar rol`. Nápis `saiin` leží na kole celou položkou a jeho řádky z ní neberou nic.

**Co z toho plyne:**
- Shoda písmen mezi nápisem a řádky je sama malá: ze samotné položky nápisu jde 0 až 2 slova na blok (10 slov z 289). Náznak p 0,051 z oddílu 5 tedy nebyl ani poloha, ani písmena, a pod mírou s kontrolou zmizel.
- Bloky se liší tím, kolik jejich slov vůbec jde z NĚJAKÉHO místa kola s nápisy (`qotesy` 16 z 21, `saiin` 5 z 20), ne tím, kam ukazuje jejich nápis.

## Meze

- Verdikt „ne“ platí pro rodinu, jak je popsaná: po ruce je paprsek nebo paprsek ± jedno místo řady v místě, kam se znak postavil. Širší okna a čtení jinde než u postaveného znaku nejsou.
- Míra bere slovo, které se rozloží CELÉ na kusy po ruce; lavice s vysokým znakem jsou mimo kolo.
- Členství je „celá položka je ten znak“. Znak uvnitř delší položky se nepočítá.
- 195 jen jako 172; 195 jako znak mimo kolo nepuštěno.
- Rozdané kolo: značky `v`, `x`, 169 až 172 zůstávají na místě (`box.wheel.dealt_items`), řada se nerozdává.
- Zamíchání: f66r geo 80 sloupců a 25 kol na řádek (nejmenší p 0,012 a 0,038), ring 300 a 100, f49v geo 200 a 40.
- Kontrola „zasazený člen nahoře“ byla po sondě jen na zasazených textech povolena z „nejlepší hodnota“ na „do 5. místa“ (zasazený člen vycházel 1. až 3. z 1408); stojí to v registraci.
- Oddíl 5 a body (b), (c) tabulky jsou po prohlédnutí a bez zasazeného textu. Oddíl 6 má kontrolu, ale hypotéza i 32 členů vzešly z pohledu na nejlepšího člena na téže stránce.
- Oddíl 6: místo nápisu je položka prstence 1 s celým nápisem nebo jeho nejdelším kusem (aspoň dva znaky); nápis na prstencích 3 a 4 se nehledá. Druhá nula nechává stát i sousedy na prstenci 1.
- Sondy jsou ve workbench; `Wheel` (kolo jako hodnota, nakreslené i rozdané, bez instalace do procesu) a dávkové skórování množin po ruce by patřily do `box.wheel`.

## Příkazy

Z `data/`, W = `../workbench/b0/2026-11-24_sloupec_volba`, P = `../scripts:../workbench/b0/2026-11-24_sloupec:$W`:

```
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice_table.py > results/2026-11-24_column_ring_choice/table_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f66r --family geo --plants 8 --null-draws 80 --dealt 25 > results/2026-11-24_column_ring_choice/f66r_geo_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f66r --family ring --plants 10 --null-draws 300 --dealt 100 > results/2026-11-24_column_ring_choice/f66r_ring_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f49v --family geo --plants 10 --null-draws 200 --dealt 40 > results/2026-11-24_column_ring_choice/f49v_geo_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f49v --family ring --plants 10 --null-draws 300 --dealt 100 > results/2026-11-24_column_ring_choice/f49v_ring_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice.py --page f66r --family geo --dealt 0 --show > results/2026-11-24_column_ring_choice/f66r_geo_show.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice_word.py > results/2026-11-24_column_ring_choice/block_word_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice_word_test.py --plants 10 --null-draws 300 --dealt 100 > results/2026-11-24_column_ring_choice/block_word_test_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/ring_choice_word_test.py --dealt 0 --show > results/2026-11-24_column_ring_choice/block_word_test_show.txt
```

Časy na jednom jádře x86_64: f66r geo 14 min, nápis bloku s kontrolou 12 min, f49v geo 5 min, ostatní pod 3 min.
