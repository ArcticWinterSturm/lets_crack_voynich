# 2026-11-08 thread_envelope

```toml
jmeno = "thread_envelope"
datum = 2026-11-08
co = "Obálka pod nití pro celý rukopis: každé slovo rozložené na kusy, které nit vyřízne z položek prstenců 1, 2 (řada), 3, 4, středu a `dairal` (celá položka, levý řez k niti, pravý od niti, jeden znak, vnitřek), s přesnými natočeními disku, při kterých jde slovo z jedné niti, a s nejmenším počtem poloh niti na řádek; z toho poslední layer: tvar I290 přenesený beze změny o řádek níž, proč levá / pravá / jeden znak, módy natočení stránek"
otazka = "Drží tvar I290 (jedna nit na slovo, `qok` z r1 `qokar` levý řez + `eeody` z r4 `oteeody` pravý, disk natočený na řádek nebo odstavec) beze změny i o řádek níž a na dalších řádcích a stránkách? Co z obálky říká, proč písař uřízne levou část, proč pravou, proč jen jeden znak?"
mira = "12|34 (r1, r2 a `dairal` stojí, r3, r4 a střed se točí o δ; δ = střed místa řady − 308,55°, −24,0° = střed 171 q4). Slovo z jedné niti = všechny kusy rozkladu pod jednou nití, nejvýš jeden kus z položky (čistě); oblast natočení přesně z intervalů niti (A na pevném disku, B na otočném: δ ∈ [A.lo − B.hi, A.hi − B.lo]). Na řádek a natočení: slova z jedné niti (přesný profil), řešič nejmenšího počtu poloh niti po 1° (nit smí zůstat přes hranici slova), co drží ve všech nejjednodušších řešeních. Řezy celá / levá / pravá (wlr, jako prototyp Fable); vnitřek (wlri) jen jako horní mez; přeskok glyfu pod nití a sendvič (dva kusy téže položky u jedné niti) jako osy zvlášť."
nula = "H2: každému typu slova náhodně pootočit oblouky natočení (100 losů); okna a pořadí přeneseného natočení: slova rozdaná mezi řádky téže stránky při zachovaných délkách řádků (100 losů, řádek proti stránce); H1: řádky v zamíchaném pořadí; módy stránek: oblouky pootočené po typech (jeden posun pro všechny výskyty typu, 100 losů); H5: dvojice téhož druhu z různých řádků při témže natočení; přeskok: glyf vynechaný na náhodném místě, položky s přeházenými glyfy; dva disky: plant 12|34 čtený dvěma disky"
kontrola = "unittest tests/box/wheel/test_thread.py (I290 v konvenci glyfů, intervaly, malý plant, shoda s prototypem Fable u f66r ř. 2 a 5 při −24°: kliky 24,3 a 8,7, táž slova z jedné niti); plant s natočením na odstavec (tvar I290, 4 % chyb, délky slov jako rukopis) našel všech pět natočení, pravidlo řezu i přenos (25 z 31 sousedních řádků proti 6,78); plant s natočením na řádek přenos nedal (1 z 31); plant se dvěma polohami niti na slovo: přenos nenajde (síla jen pro jednu nit na slovo)"
skript = "scripts/analysis/kolo/thread_extract.py, scripts/analysis/kolo/thread_tables.py, scripts/bruteforcers/thread_envelope/thread_envelope.py (pool), modul scripts/box/wheel/thread.py"
commit = "992c3069"
verdikt = "ne"
vysledek = "Tvar I290 není pravidlo posledního layeru (ne): o řádek níž (ř. 6) je −30° až 84. z 360; na míře slov z jedné niti drží −30° f66r 2 z 32 řádků proti 2,87 při slovech rozdaných mezi řádky; při natočení zvoleném pro řádek jde z jedné niti 66,8 % slov, o 150 až 190 slov nad oběma nulami (0,4 až 0,5 bodu, 5 sd, nesou to podobná slova v řádku); natočení se nepřenáší (rukopis 1 390 / 3 923 proti 1 360,7). Řez podle pozice ve slově je vlastnost položek, jednoznakové kusy jsou víc než polovina kusů nejjednodušších řešení, vnitřní kus je žolík, přeskok glyfu pod nití slova nevysvětlí (s výhradou). Módy natočení stránek (−113°: 51 z 207 proti maximu nul 48) jsou jedna až dvě shody kusů nejčastějších slov (`shedy`, `qokain`): slabé"
fakta = ["I296", "I297", "I298"]
soubory = ["thread_tables_window_run.txt", "addendum_f66r_manuscript_i290_run.txt", "addendum_f58r_manuscript_i290_run.txt", "addendum_f66r_manuscript_single_run.txt", "addendum_f58r_manuscript_single_run.txt", "addendum_f66r_manuscript_inner_run.txt", "addendum_f58r_manuscript_inner_run.txt", "addendum_f66r_manuscript_twodisc_run.txt", "addendum_f58r_manuscript_twodisc_run.txt", "addendum_f66r_plant_paragraph_twodisc_run.txt", "addendum_f66r_plant_two_plant_h1_run.txt", "thread_tables_nulls_run.txt", "thread_tables_run.txt", "thread_extract_f66r_run.txt", "thread_extract_f58r_run.txt", "thread_extract_plant_paragraph_run.txt", "thread_extract_plant_line_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka obálky, 8. 11. 2026, podle zadání agentky kola a oponentury Fable)"
```

**Otázka.** RemoteFox 8. 11.: „chceme najit vrchni level algoritmu, to co se stane pred tim a ve chvili kdy pisar opisuje z kola neco“; „kdyz navrhnes algoritmus ze to nejak otocis, nekam das nit, tak proste to samy musi platit i o radek niz; neni to cely algoritmus, je to posledni layer“; „proc tady urizne levou cast, proc tady pravou, proc tady jen jeden znak“. Data: obálka s nití nad celým rukopisem (pool, 40 dílů, ~17 jádro-hodin), přepočtená lokálně načisto (jeden kus z položky u jedné niti).

**Co je vidět, v abecedě kola** (r1–r4 prstence, rc střed, nit = místo řady v kresleném registru, `levá` / `pravá` = část položky před nití / za nití):

f66r ř. 5 při −30° (zobáček na 170 q4), 6 poloh niti na 8 slov:

| slovo | kusy | nit |
|---|---|---|
| `qokeeody` | `qok` (r1 `qokar` levá) + `eeody` (r4 `oteeody` pravá) | 1: `d` q4 |
| `qokeody` | `qok` + `eody` (glyf pod nití nahoře) | 1: `d` q4 |
| `qokeody` | totéž | 1: `d` q4 |
| `qokar` | celá položka r1 | 1: `d` q4 |
| `sheky` | celá položka r4 | 2: 171 / `y` / `e` q3 |
| `qokeeody` | `qok` + `eeody` | 3: `d` q4 |
| `okedy` | `oke` (rc `okear` levá) + `dy` (r1 `karody` pravá) | 4: `t` q3 |
| `kodary` | `k` (r3 `kedar` levá) + `o` (r4 `otodal` levá) + `dar` (r3 `kedar` pravá) + `y` (rc `oparairdly` pravá) | 5: 169v q3, 6: `y` / `e` q2 |

Totéž natočení −30° beze změny na ostatních řádcích (`addendum_f66r_manuscript_i290_run.txt`, `addendum_f58r_manuscript_i290_run.txt`): o řádek níž (ř. 6) má pořadí 84 z 360 (14 poloh na 8 slov proti nejlepším 11, z jedné niti jen `okeody rotaiin`). Na míře poloh niti je nejlepší ještě na ř. 12 a 13 f66r (ř. 8 druhé), jinde má pořadí 10 až 300; na f58r není nejlepší nikde (ř. 25 druhé, ř. 7 a 9 čtvrté). Ř. 12 a 13 nejsou stopa: očekávání ze šířek nejlepších remíz je bez ř. 5 0,34 řádku, ale +84° dá na f66r totéž (ř. 2 a 6, 2 proti 0,36; `thread_tables_window_run.txt`), takže očekávání je podhodnocené kvůli atraktorům kola. Ř. 13 f66r při −30° (8 poloh na 9 slov): `daiir` celá r1 a `chky` = `ch` (r3 `chety` levá) + `ky` (r4 `sheky` pravá) na niti 170 q2; `axor` = `a` (r1) + `x` (r2, znak řady pod nití) + `or` (r3 `tchor` pravá) na `x` q3; `sh` `y` `daiin` (= `d` z r2 + `aiin` z r4) tři slova na jedné niti `d` q1.

Jeden znak (f66r, nejjednodušší řešení při natočení řádku, `addendum_f66r_manuscript_single_run.txt`): `e` z řady uprostřed slova 30× (`opchedy`, `qokeedar`), `o` ze středu uprostřed 29× (`cholpchd`, `kodary`), `ch` z r3 `chedaiin` na začátku 18× (`chap`, `chady`), `y` z r1 na konci 18× (`chedy`, `qotedy`). Kus z řady je znak místa, na které nit míří.

Mód −113° (51 stránek, `thread_tables_nulls_run.txt`, jen slova s obloukem natočení): `shedy` 245× = `she` (r4 `sheky` levá) + `dy` (r1 `dshdy` pravá); `qokain` 218× = `qoka` (r1 `qokar` levá) + `in` (r4 `aiin` pravá); `shey` 145× = `she` + `y` (r1 `dshdy`). `chedy`, `ol`, `daiin`, `aiin`, `chey` jdou z jednoho disku a natočení nevidí. Módy −73° a −43° dělá `chol` = `ch` (r3) + `ol` (r1 `ofol` pravá), +27° `dol` = `d` (řada) + `ol` (střed `olkeedal`).

**Výsledek.**
- I296, ne: tvar I290 o řádek níž nedrží (ř. 6 pořadí 84). Slova z jedné niti při natočení řádku 23 420 z 35 048 (0,668) proti 23 228 (sd 32,8) s oblouky pootočenými po typech a 23 269,9 (sd 28,7) se slovy rozdanými mezi řádky každé stránky (`thread_tables_nulls_run.txt`; Fable ověřila vlastním výpočtem, 23 268,0): o 150 až 190 slov, 0,4 až 0,5 bodu, 5 sd. Převis je malý a rozprostřený po knize (nad nulou 142 z 207 stránek, f66r 181 proti 178,9, f58r 240 proti 239,1), nesou ho podobná, ne stejná slova v řádku, která sdílejí kusy (`qokeeody` / `qokeody`, `shedy` / `shey`): stopa, že nastavení drží spíš uvnitř řádku než mezi řádky. Natočení se nepřenáší (f66r 4 z 31 proti 6,58, f58r 13 ze 40 proti 13,25, rukopis 1 390 z 3 923 proti 1 360,7). −30° a +84° na každém řádku proti slovům rozdaným mezi řádky (1 000 losů): f66r 2 z 32 proti 2,87 (p 0,85) a 4 proti 4,29, f58r 2 ze 41 proti 2,71 a 5 proti 3,67 (p 0,27); totéž spočítala nezávisle Fable.
- I297, s výhradou: první kus levý (f66r 120 ze 170), poslední pravý (104 ze 149) je vlastnost položek; jednoznakové kusy f66r 449 z 806, f58r 564 z 1 037; vnitřní kus je žolík; přeskok 57 typů proti 70,8 při vynechání na náhodném místě.
- I298, slabé: mód −115…−111° 51 z 207 stránek proti maximu nul 48, ve `wlri` pod maximem nul; nesou ho dvě shody kusů (`shedy`, `qokain`).

**Meze.**
- Platí pro slova z jedné polohy niti. Pro slova o dvou polohách je to otevřené: plant s natočením na odstavec a dvěma polohami na slovo dal pravé natočení na 5 z 32 řádků a přenos nenašel (5 z 31 proti 4,44). Měřidlo samo je ostré (remízy 1 až 20°, medián 3°, plant s jednou polohou 25 z 31); slepotu dělá druhá poloha niti, kterou v plantu nic neváže.
- −30° na míře poloh niti (řešič): nejlepší na ř. 12 a 13 f66r proti očekávání 0,34 ze šířek remíz (předpokládá náhodné natočení), f58r 0 proti 0,72; +84° dá totéž (f66r ř. 2 a 6, 2 proti 0,36), očekávání je tedy podhodnocené kvůli atraktorům kola. Férová nula na téhle míře chybí (řešič 13 min na los a stránku), na míře slov z jedné niti nic: žádná stopa.
- Seskupení disků test nerozliší: dva disky přidají slova z jedné niti (f66r +28 až +47 z 287, f58r +33 až +65 z 373 na mřížce 2°), jak se od volnosti čeká; plant 12|34 jako nula nesedí, protože je z jedné niti skoro celý (+6 / +7, z toho 6–7 z 8 písařských chyb).
- Střed s nejvnitřnějším diskem a `dairal` s r1 jsou naše volba (osa).
- H5: zdvojená sousední slova sdílejí nit 0,777 proti 0,805 u týchž dvojic z jiných řádků téže stránky, skoro stejná 0,498 proti 0,429. Dvojice z jiných řádků se počítají při nejlepším natočení řádku prvního slova (prostřední stupeň nejlepších), týmž kódem jako sousedé.
- Vnitřek (`wlri`, jedno nejjednodušší řešení na řádek při nejlepším natočení řádku, počítáno po glyfech, `addendum_*_inner_run.txt`): f66r 109 kusů, 62 o dvou glyfech (kraj je jediná možnost); u kusů o 3+ glyfech leží společný oblouk niti uvnitř mimo krajní glyfy 7× proti 5,6, když se oblouk své šířky w položí kamkoli, kde kus potká (max(0, b[n−1] − b[1] − w) / (b[n] − b[0] + w) na kus, b hranice glyfů kusu); f58r 149 kusů, 101 o dvou glyfech, uvnitř 3× proti 5,6. Nit tedy padá kamkoli, vnitřek je žolík. Fable počítala po znacích kola (`ch` jeden znak): 86 ze 113 a 158 ze 179 o dvou znacích.
- Jednoznakové kusy popisují nejjednodušší řešení (řešič šetří polohy niti), pravidlo to není. Přeskok je měřený jen na celých slovech (EVA) a nula s kraji ho srovnává s řezy; férová by byla s pseudopoložkami bez vnitřního glyfu.
- Mód −113° je v košících po 5°, těsně nad maximem nul.

**Soubory.**
- Načisto (jeden kus z položky u jedné niti): `thread_tables_window_run.txt` (−30° a +84° na každém řádku f66r a f58r: nula slov rozdaných mezi řádky, očekávání ze šířek remíz řešiče), `addendum_<stránka>_<text>_<úloha>_run.txt` (`i290`: −30° na každém řádku a slovo po slovu, kde je nejlepší; `single`: jednoznakové kusy; `inner`: kde v kusu padá nit; `twodisc`: dva disky proti 12|34; `plant_two plant_h1`: síla H1 pro dvě polohy niti), `thread_tables_nulls_run.txt` (body 1 a 2: čísla načisto, nuly, H5, přeskok, módy se slovy).
- **Kusy téže položky povolené** (dva nepřekrývající se kusy jedné položky u jedné niti, jako prototyp Fable; nepřepočítává se, rozdíl nejvýš 36 párů z ~800 kusů f66r): `thread_extract_f66r_run.txt`, `thread_extract_f58r_run.txt` (řešič po řádcích, H1–H5, řezy a kontext, sloupec f66r), `thread_extract_plant_paragraph_run.txt`, `thread_extract_plant_line_run.txt`, `thread_tables_run.txt` (tabulky poolu přečtené pro celý rukopis). Čísla řezů podle pozice, prstence a plantu jsou z nich.
- Tabulky poolu (checkpointy `thread_envelope_0000–0039`, 150 MB) a keš řešiče (`solver/`) nejsou v gitu.
