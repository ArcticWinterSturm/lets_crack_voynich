# 2026-12-07 section_setting_reader

```toml
jmeno = "section_setting_reader"
datum = 2026-12-07
co = "Čtečka kotva a posun s NASTAVENÍM ÚSEKU: slovo nese jedno písmeno na místě (pos(kmen) + delta(úprava)) mod 17, pos dává řada prstence 2 kola f57v, a význam úpravy řídí nastavení úseku (odstavec, řádek, stránka, blok f66r): posun řady, nebo jedna z několika tabulek delta; nastavení hledané, dané vloženým `o` úseku, nebo čtené z prvního slova úseku (na f66r z okrajového slova)"
otazka = "Dá se souvislý úsek jedné ruky přečíst jako jazyk, když se sčítací klíč mezi úseky přenastavuje?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložených úsecích; vedle: kolik nastavení úseky dostaly a jestli je sousední úseky sdílejí častěji než losované"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním klíče i nastavení a vlastním během řešiče: `line`, `adjust`, `r2_order` (jako I422), nová `sections` (slova stránky otočená podél jejích úseků: velikosti a místa úseků i pořadí slov drží, pryč je jen to, která slova stojí ve kterém úseku) a u nastavení čteného ze znaku `signs` (znaky úseků rozdané mezi úseky)"
kontrola = "sonda síly a brána se zasazeným textem před rukopisem: latina psaná týmž pravidlem včetně přepínání nastavení po úsecích, na tvar rukopisu. Čtečka plant najde ve 48 ze 75 buněk, brána jich pozná 40 ze 43 (bez zkřížených a chybových); posun po řádcích, posun mimo hlavní osu a na 3 stranách, režim M = 4 a skoro celé f57r + f66r + f88v plant nenajdou"
skript = "workbench/b0/2026-12-07_usek/section_run.py (společné section_common.py; ukázka section_show.py, díly pro pool section_pool.py); komponenty scripts/box/battery/section_key.py a scripts/box/control/section_nulls.py"
commit = "viz git log"
verdikt = "ne (ruka 2 od f75r a ruka 3 od f103r, 12, 6 a 3 strany; posun po odstavcích a po stránkách, režim M = 2 a 3 po odstavcích a M = 2 po řádcích, režim daný vloženým `o` na ruce 3, posun a režim čtený z prvního slova odstavce; f57r + f66r + f88v jen posun daný okrajovým / prvním slovem): žádný z 20 pohledů, které brána poznala, nečte. 18 pohledů nerozhodnuto (plant čtečka nenašla, nebo ho nepřečetla brána: u režimu M = 2 po stránkách a na 6 stranách byl plant nalezen a brána neprošla), mezi nimi posun po řádcích a všechno ostatní na f57r + f66r + f88v"
vysledek = "rukopis: C i E nad všemi 20 losy všech nul v 0 z 36 buněk, samotné C v 0 z 36. Rukopis C −4,28 až −5,13 a E 0,35 až 0,47 uprostřed svých nul (z −3,2 až +3,4), planty C −3,15 až −3,99 a E 0,55 až 0,82. Čtečka na rukopisu žádné nastavení nedrží: po stránkách dá všem jedno, po odstavcích dá ruce 2 jeden posun v 90 % odstavců a sousední odstavce ho nesdílejí častěji než losované"
fakta = ["I423"]
soubory = ["registration.json", "plant.jsonl", "manuscript.jsonl", "gate_run.txt", "manuscript_run.txt", "verdict_run.txt", "profiles_run.txt", "show_special_sign_place_run.txt", "show_hand2_shift_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev usek_1207), 7. 12. 2026"
```

**Odkud zadání.** Linie vnější čtenářky ze 4. 12. 2026 (`remotefox/remotefox_otoceni_a_uprava.md`); RemoteFox k ní 7. 12. večer: „jo, zkus vsechno co chtela zkusit“. Hypotéza je její, ne jeho: význam úpravy není stálý, řídí ho nastavení úseku. Opora: I417, I418 (první odstavec f57r má `-eody` 15 z 15, druhý `-edy`), I290, I371. Navazuje na `2026-12-07_anchor_shift_reader` (I422), kde byl jeden klíč na 12 stran.

**Výsledek:** ne. Žádný z 20 pohledů, jejichž plant brána poznala, na rukopisu nečte: C ani E nestojí nad nulami v žádné z 36 buněk (losů pod textem je medián 9 a 10 z 20), přitom planty téhož tvaru s přepínáním čtečka vrací z 0,54 až 1,00 písmen a nastavení odložených úseků trefí z 0,93 až 1,00 na 12 stranách a z 0,67 až 0,89 u posunu ze znaku na 6 a 3 stranách. Nastavení, která čtečka na rukopisu dohledá, nejsou nastavení: stejná rozdá i otočeným úsekům.

**Meze:** kotva z kola a dosah `near` (volná kotva tu není); kmen N4 a úprava podle `stem_common`; první čtení slova z `box.sources`; jedno semínko na buňku, jeden plant na buňku; posun po řádcích, posun s `whole near`, s kotvou `first` / `last`, na 6 a 3 stranách, režim M = 4 a f57r + f66r + f88v (kromě jednoho pohledu) jsou nerozhodnuté, protože čtečka nenajde ani plant, a režim M = 2 po stránkách a na 6 stranách proto, že nalezený plant nepřečetla brána; plant s 5 % chyb najde jen režim M = 2 na ruce 2; baterie je latinská.

## Jak se čte

- **Základ** je čtečka I422 na její nejsilnější ose: kotva `tall` (první vysoký znak kmene, jinak první znak kmene na řadě), `delta` jako součet tří složek s dosahem −1 až 1 (`sum near`). Vedle `whole near` a kotvy `first`, `last` na užším výběru.
- **Úsek**: odstavec z `box.sources` (hlavní), řádek, stránka. Ruka 2 f75r až f80v (4 481 slov, 62 odstavců), ruka 3 f103r až f108v (5 589 slov, 157 odstavců), kratší úseky prvních 6 a 3 stran. Zvláštní jednotka f66r + f57r + f88v (507 slov; ruce a jazyky, jak je má `box.sources`): 15 bloků f66r (řádky u okrajového slova, `box.sources.f66r.blocks`), 2 odstavce f57r, 3 odstavce f88v.
- **Nastavení úseku** (`section_common.py`, Setting):
  - `shift`: písmeno = abeceda[(pos + delta + s(úsek)) mod 17]. `s` učicího úseku se hledá s klíčem; `s` odloženého úseku se dohledá z úseku samého při zmrazeném zbytku klíče (17 možností, bere se ta, pod kterou se úsek čte nejlíp), stejně u plantu i u každého losu každé nuly.
  - `regime`: M = 2, 3, 4 tabulek `delta`, úsek patří do jedné; hledané, na odloženém úseku dohledané při zmrazených tabulkách.
  - `o_regime`: dvě tabulky, tabulku úseku DÁVÁ vložené `o`. Pravidlo zapsané předem: slovo má znak, když končí na `e d y` nebo `e o d y` (znak sondy `2026-12-04_vlozene_o`); `half` = úsek má slovo s `o` a aspoň polovina jeho slov se znakem ho má; `any` = aspoň jedno. Ruka 2 f75r až f80v nemá jediné slovo s `o`, pravidlo tam dá jednu tabulku, proto jen ruka 3 (17 a 60 odstavců ze 157) a zvláštní jednotka.
  - `sign_shift`: `s` dává ZNAK úseku, jedno hledané `s` na znak; znak je první jednotka prvního slova (`char`), nebo místo kotvy prvního slova na řadě (`anchor`); na f66r okrajové slovo bloku. Odložený úsek se znakem, který učení nevidělo, je nepřečtený.
  - `sign_place`: `s` je DANÉ, místo kotvy prvního (okrajového) slova na řadě, týmž pravidlem jako u kmenů.
  - `sign_regime`: čtyři tabulky dané první jednotkou prvního slova (`p` nebo `f`, `t`, `k`, jiná).
- **Dělení**: stránky střídavě (1., 3., … učení). Zvláštní jednotka: ÚSEKY střídavě přes všechny tři stránky (1., 3., … učení), protože stránka tam má sto až tři sta slov; vzala jsem tohle dělení, ne stránky.
- **Klíč** je sčítací klíč `box.battery.additive_key` beze změny C jádra: posun úseku se složí do daného místa kotvy, režim do jména složky úpravy.
- **Hledání nastavení** (`section_common.read`): u posunu tři starty a nejlepší podle skóre učení: samé nuly (jeden klíč), semínko (klíč z největšího úseku, ostatní se k němu dohledají), profil (tabulky a zarovnání úseků bez klíče: seřazené četnosti míst proti seřazeným četnostem písmen jazyka). U režimu klíč jedné tabulky a dělení nejhůř čtených úseků, vedle tři shlukování úseků podle tříd slov. Pak se střídá „úsek vezme nejlepší nastavení“ a doladění klíče.
- **Konec je baterie**: odložená písmena jako `decrypt.Reading`, `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Plant** (`section_common.planted`): latina psaná týmž pravidlem VČETNĚ přepínání, na řádky, úseky a stránky rukopisu, se třídami a třemi knoflíky jako u I422. Posun úseku losovaný z 0 až 16; režimy losované po úsecích, další tabulky vyvážené na četnosti písmen tak, aby se od první lišily; daná nastavení berou znaky úseků rukopisu. Bez chyb písaře, vedle 5 %. Profil proti rukopisu (`profiles_run.txt`): entropie tříd rukopis / plant 8,39 / 7,98 až 8,42 (ruka 2) a 9,44 / 9,02 až 9,26 (ruka 3), stejná třída vedle 0,012 / 0,011 až 0,015 a 0,010 / 0,009 až 0,014, stejný kmen vedle 0,036 / 0,028 až 0,046 a 0,031 / 0,027 až 0,039.

## Sonda síly a brána

`plant.jsonl`, `gate_run.txt`. Sonda = jen text každého plantu (75 buněk); brána = všechny nuly tam, kde se vrátila aspoň polovina písmen (48 buněk, 210 dílů nul: 48 × 4 a 18 dílů `signs`; poznámka v registraci má 205). Písmen zpět = podíl přečtených odložených slov přečtených jako písmeno plantu (ruka 2 / ruka 3).

| nastavení | osa, délka | písmen zpět | nastavení odložených úseků | brána (C i E nad všemi losy) |
|---|---|---|---|---|
| posun po odstavcích | `sum near` `tall`, 12 stran | 1,00 / 1,00 | 1,00 / 1,00 | ano / ano |
| posun po stránkách | totéž | 1,00 / 1,00 | 1,00 / 1,00 | ano / ano |
| posun po řádcích | totéž | 0,07 / 0,08 | 0,08 / 0,09 | nenalezen |
| režim M = 2, 3 po odstavcích | totéž | 0,99 až 1,00 | 1,00 | ano / ano |
| režim M = 4 po odstavcích | totéž | 0,97 / 0,16 | 1,00 / 0,22 | ano / nenalezen |
| režim M = 2 po řádcích | totéž | 1,00 / 0,82 | 1,00 / 0,93 | ano / ano |
| režim M = 2 po stránkách | totéž | 1,00 / 1,00 | 1,00 / 1,00 | ne / ne (E nad 18 a 19 losy `sections`) |
| režim daný `o` (`half`, `any`) | totéž, jen ruka 3 | 1,00 | dané | ano |
| posun ze znaku (`char`, `anchor`) | totéž | 0,99 až 1,00 | 0,96 až 0,98 | ano / ano |
| posun daný místem znaku, režim ze znaku | totéž | 0,98 až 1,00 | dané | ano / ano |
| posun po odstavcích | `whole near`; kotva `first`, `last` | 0,07 až 0,09, jen `first` ruka 2 1,00 | | nenalezen |
| režim M = 2 po odstavcích | `whole near`; `first`; `last` | 0,89 až 1,00 | 1,00 | ano / ano |
| posun ze znaku `char`, režim `o` `any` | `whole near` | 0,99 | 0,97 až 1,00 | ano |
| posun po odstavcích | 6 stran; 3 strany | 0,99 / 0,09; 0,05 / 0,07 | | nenalezen (obě ruce naráz) |
| režim M = 2 po odstavcích | 6 stran; 3 strany | 1,00 / 0,73; 1,00 / 1,00 | 1,00 / 0,93; 1,00 | ano / ne; ano / ano |
| posun ze znaku `char` | 6 stran; 3 strany | 0,99 až 1,00 | 0,67 až 0,89 (nepřečteno 11 až 33 %) | ano / ano |
| f66r + f57r + f88v | 10 nastavení po úsecích | 0,04 až 0,22; `sign_place` 0,54 | | jen `sign_place` ano |

- **Čtečka s úsekem nevidí přepínání tam, kde není, a volnost navíc nestojí nic na písmenech:** plant psaný JEDNÍM klíčem čte čtečka `shift` i `regime2` z 1,00 v obou rukou; `shift` mu dá jedno nastavení na všech odstavcích.
- **Čtečka s jedním klíčem přepínání nevidí:** plant s posunem po odstavcích čte z 0,07 a 0,08, plant se dvěma režimy z 0,46 a 0,26. To je díra, kterou I419 až I422 měly.
- **Nula `sections` sama pořadím nerozhoduje.** U plantu psaného jedním klíčem vyjdou její losy o 0,005 až 0,015 bitu pod textem (otočení nechá na stránce šev), a pravidlo „nad všemi 20 losy“ tak prošlo v 1 ze 4 takových buněk. Planty s přepínáním, které brána poznala, stojí nad mediánem `sections` o 0,17 bitu a víc. Proto je před rukopisem zapsané vedlejší čtení **„dělení nese“**: C textu aspoň 0,10 bitu nad mediánem losů `sections`. Pohled, který by četl bez něj, čte jako text jednoho klíče a o nastavení úseku neříká nic.
- **5 % chyb:** posun po odstavcích čtečka nenajde (0,08), režim M = 2 jen na ruce 2 (1,00; ruka 3 0,18). Základ je plant bez chyb.
- **Posun po řádcích** nejde najít ani na plantu: řádek má kolem osmi slov a 17 možností posunu.

> ?? Vedlejší nález o měřidle: zarovnat úseky otáčením četností kotev (`section_key.aligned`, „odtáčeč“) zasazené posuny nenajde, trefí 0,24 a 0,11 slov (ta dvě čísla výpis ve složce nemají). Kotvy `tall` stojí jen na devíti místech řady a otočení se chytá na ten vzor míst, ne na posun; na četnostech skutečných míst (kotva + úprava) drží. Věta „rozložení kmenů se mezi odstavci neposouvá“ (`remotefox_otoceni_a_uprava.md`, oddíl 6) stojí na témž otáčení četností kmenů; jestli by posun viděla, tady změřené není.

## Registrace

`registration.json` (sha256 `3115bd89…`), zapsaná po bráně a před prvním během na rukopisu, s otisky 16 souborů a čtecí vrstvy; `section_run.py manuscript` a `verdict` ji ověřují. 20 pohledů (délka × osa × nastavení) s plantem přečteným v každé jednotce, 18 nerozhodnutých se na rukopisu nepouští. Vedlejší pravidlo „dělení nese“ je v ní.

## Rukopis

`manuscript.jsonl`, `manuscript_run.txt`, `verdict_run.txt`; 36 buněk, jednou.

**Verdikt podle registrace: ne, 0 z 20 pohledů.** C i E nad všemi losy všech nul v 0 z 36 buněk; jednotlivou nulu rukopis přeskočí všemi 20 losy v 7 (C) a 5 (E) ze 162 srovnání, nikdy všechny nuly buňky.

| nastavení (12 stran, `sum near`, `tall`) | ruka 2: C, nejméně losů pod textem | ruka 3 | kolik nastavení, sousedé stejně / náhodou (medián `sections`) |
|---|---|---|---|
| posun po odstavcích | −4,76, 2 | −5,00, 1 | 7 (90 % odstavců jedno), 0,82 / 0,82 (0,84); 10, 0,40 / 0,35 (0,47) |
| posun po stránkách | −4,67, 13 | −4,67, 19 | 1 a 1: všem stránkám totéž |
| režim M = 2 po odstavcích | −4,63, 11 | −4,78, 12 | 2, 0,90 / 0,91 (0,82); 2, 0,75 / 0,71 (0,67) |
| režim M = 3 po odstavcích | −4,85, 0 | −4,99, 0 | 2, 0,52 / 0,52 (0,74); 3, 0,38 / 0,41 (0,51) |
| režim M = 2 po řádcích | −4,55, 11 | −4,71, 5 | 2, 0,55 / 0,52 (0,55); 2, 0,51 / 0,52 (0,56) |
| režim daný `o` `half`, `any` | | −5,02, 0; −4,96, 8 | dané |
| posun ze znaku `char`, `anchor` | −4,81, 2; −4,80, 3 | −4,85, 12; −4,94, 1 | 2 a 1; 1 a 1: všem znakům totéž |
| posun daný místem znaku | −5,13, 1 | −4,94, 13 | dané |
| režim ze znaku | −5,00, 2 | −5,11, 0 | dané |
| f66r + f57r + f88v, posun daný místem znaku | −4,47, 8 (E 0,41, 6) | | dané |

- **Kolik nastavení čtečka rozlišila a jestli se drží.** Po stránkách žádné: všem 12 stranám obou rukou dá jeden posun. Ze znaku prvního slova žádné: všem znakům jeden posun (na ruce 2 dva). Po odstavcích na ruce 2 sedm posunů, ale 56 z 62 odstavců má týž a ze zbylých šesti jsou čtyři krátké (9 až 12 slov, f75r a f75v); na ruce 3 deset posunů, 57 % odstavců jeden. Sousední odstavce stránky mají stejné nastavení v 0,82 a 0,40 případů, losované podle četností by měly 0,82 a 0,35 a otočené úseky (nula `sections`) dostanou 0,84 a 0,47. U dvou režimů totéž: 0,90 a 0,75 proti 0,91 a 0,71. Nastavení se u sousedů nedrží víc, než dá náhoda a než dostane text s posunutými hranicemi.
- **„Dělení nese“ nikde s přečtením:** odstup C od mediánu `sections` je −0,20 až +0,26 bitu, v obou směrech; ve třech buňkách přes 0,10 (ruka 2 režim M = 2 +0,10, ruka 3 posun po stránkách +0,26, ruka 3 na 3 stranách posun ze znaku +0,15), žádná z nich nečte a druhá ruka téhož pohledu má +0,03, +0,09 a −0,10.
- Ruka 3 s posunem po stránkách stojí nejvýš (C nad 19 až 20 losy každé nuly, E nad 17 až 20); čtečka tam ale dá všem stránkám jeden posun, je to tedy čtení I422 a stejný horní kraj nul jako tam.

## Ukázka na slovech

`show_special_sign_place_run.txt` (jediný pohled, který brána na f66r + f57r + f88v poznala: posun daný místem okrajového / prvního slova), `show_hand2_shift_run.txt` (ruka 2, posun po odstavcích). `key` je písmeno čtečky, `solver` po přeznačení řešičem baterie, `null` jeden los `sections`. Písmena jsou třídy, ne tvrzení, že `a` je a. `*` odložený úsek, `|` hranice úseku.

```
f66r.50–.55, bloky rary | sals | qor (posuny 3 | 11 | 0)
            key          solver       null
f66r.50  |  ellcuoncu    aoocenice    otatmrato
f66r.51     ltteuttut    oiiaeiiei    aferisall
f66r.52 *|  attgbpser    piiludrau    ppnoulsue
f66r.53 *   toteocsnds   iniancritr   icebiieelm
f66r.54  |  orrorobo     nuununun     idasecin
f66r.55     iibidosb     ssustnru     supideco

f66r.54     kmen+úprava      key solver
            keoy+qo/e2/dy    o   n
            keoy+qo/e1/dy    r   u
            keoy+qo/e1/dy    r   u
            kar+qo/e-/-      o   n
            sheky+-/e1/y     r   u
            keoy+qo/e2/dy    o   n
            ky+o/e1/edy      b   u
            kodary+-/e-/y    o   n

f57r.1–.6, odstavec 1 (posun 8, okrajové slovo poeeockhey) | odstavec 2 (posun 10, tcheodal)
f57r.1 *|   g.ptbbgtt      l.diuulii      ntntgtglg
f57r.2 *    e.atdrs.mari   a.pitur.mpus   atp.rfgttmia
f57r.3 *    nmmdstim       immtrism       paupbeta
f57r.4 *    ertstmfta      auirimeip      iemdaemda
f57r.5 *    nbi            ius            g.m
f57r.6  |   ostsufcsa      nrireecrp      faesaudgd

ruka 2, odložená f75v, posun po odstavcích (odstavce s posuny 9 | 0 | 0 | 5 | 13 | 0)
f75v.1  *|  bapacucgf        oereusurm        ipesesiru
f75v.3  *|  ugeeobosisf      sriisostatm      nton.adosto
f75v.5  *|  osipeoosusa      starisstste      teeetdummso
f75v.7  *|  dd.nsicoppb      nn.dtausrro      muairegueuu
f75v.10 *|  fmcosp.rp.io     mlustr.pr.as     miaeeggiiiem
f75v.12 *|  icadadiugcneob   auenenasrudiso   ecurnuintaseau
```

Žvatlání `qokeeody qokeody qokeody qokar sheky qokeeody` na f66r.54 se i s posunem bloku čte jako `o r r o r o` (řešič `n u u n u n`): posun celého bloku posune všechna jeho slova stejně, takže tři skoro stejná slova zůstanou třemi skoro stejnými písmeny. Hranice bloku `qor` ani hranice odstavce na f57r v písmenech nic nezmění.

## Kde se to láme a hypotéza z místa

- Posun úseku i režim úseku jsou nastavení, které platí pro VŠECHNA slova úseku stejně. Žvatlavý řádek jím projde beze změny: `keoy+qo/e1/dy` dvakrát za sebou je totéž písmeno dvakrát, ať je posun jakýkoli. Co by žvatlání rozbilo, musí se měnit uvnitř řádku, slovo od slova.
- Na f57r je rozdíl mezi odstavci v jedné věci: `e o d y` proti `e d y` na týchž kmenech (I417). Čtečka s režimem daným `o` to na f57r + f66r + f88v nerozhodne (plant nenalezen: 507 slov je málo na dvě tabulky) a na ruce 3 nečte.
- > ?? Hypotéza (moje, neměřená): jestli vložené `o` něco přepíná, nepřepíná tabulku úprav celého úseku, ale platí pro to jedno slovo (jako další složka úpravy, kterou čtečka už má: konec `ody` proti `dy`), a úsek jen říká, jak často se bere. Zkouška na místě: na f57r.1–5 a f57r.6–11 vzít dvojice týchž kmenů (`sheody` / `shedy`, `qokeody` / `qokeedy`) a podívat se, jestli stojí na stejných místech řádku a mezi stejnými sousedy; kdyby ano, `o` nenese písmeno a je to vlastnost úseku, kdyby ne, nese ho slovo. Je to otázka sondy `2026-12-04_vlozene_o`, ne nový stroj.

## Co jsem neudělala nebo zúžila

- Volná kotva (pos hledané pro kmen) tu není; jiné jazyky než latina a jiné než jedno semínko ne.
- `whole near` a kotvy `first`, `last` jen na výběru nastavení; 6 a 3 strany jen posun, režim M = 2 a posun ze znaku `char`.
- Podosy řádek a stránka jen pro posun a režim M = 2; na zvláštní jednotce jen úseky (bloky a odstavce).
- Plant s 5 % chyb a zkřížené planty jen na 12 stranách hlavní osy.
- Hledání posunu stojí na třech startech; proč s 5 % chyb a na krátkých úsecích ruky 3 selže, jsem nerozebírala (zarovnání bez klíče tam nedrží).
- Kombinace posunu a režimu naráz ne.

## Jak to pustit

Z `data/`; každý příkaz zpracuje díly, které v `.jsonl` ještě nejsou, a po `--minutes` skončí:

```
X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva:../workbench/b0/2026-12-07_usek"
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py plant --set probe
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py plant --set gate
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py register --note '...'
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py manuscript
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_run.py verdict > results/2026-12-07_section_setting_reader/verdict_run.txt
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_show.py --unit special --pages 3 --kind sign_place --loci f57r.1-f57r.6 f66r.50-f66r.55
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_usek/section_pool.py bundle --mode gate --shards 32 --out <složka>
```

`section_pool.py` zabalí chybějící díly, moduly sondy a obě nové komponenty do jednoho skriptu pro rychlý běh na více strojích a `collect` přilije jeho výstupy.

Testy: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/test_control_section_nulls.py tests/box/battery/test_section_key.py -q` z kořene s `PYTHONPATH=scripts` (10) a z `data/` s cestami výš `../workbench/b0/2026-12-07_usek/` (10).

Výpočet: sonda a brána 22,6 jádro-hodiny, rukopis 16,2; celkem 38,8 jádro-hodiny podle časů v řádcích; k tomu ladění hledání před sondou (odhadem do 1 jádro-hodiny).
