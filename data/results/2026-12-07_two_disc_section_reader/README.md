# 2026-12-07 two_disc_section_reader

```toml
jmeno = "two_disc_section_reader"
datum = 2026-12-07
co = "Kolo o dvou discích s geometrií: prstence 1 a 2 stojí, vnitřní disk (prstence 3 a 4) je pro úsek textu (odstavec, blok sloupce f66r) nastavený značkou na znak řady a stojí; písmeno se najde na řadě sedmnácti a opíše se, co leží na jeho paprsku: kus položky prstence 1 nad ním a kus položky prstence 3 nebo 4 pod ním. Šifrovač i dešifrovač z jedné tabulky (`box.wheel.two_discs`)"
otazka = "Napíše jedno natočení vnitřního disku na úsek slova úseku z jednotlivých paprsků, dělá to nakreslená geometrie (co leží pod čím), nebo by to udělalo každé kolo s těmito položkami, a dá se tak úsek rukopisu přečíst?"
mira = "popis: součet přes úseky z počtu slov, která napíše nejlepší natočení úseku, pro tvar opisu a značku disku; čtečka: C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech)"
nula = "týmž kódem, 20 losů každá: `matched` (položky prstenců 1, 3 a 4 rozdané mezi místa položek se stejným počtem znaků, položky se značkou stojí), hranice úseků posunuté po stránce (`shift`) a slova stránky rozdaná mezi úseky (`deal`); u čtečky `line` (vnitřní slova řádku v novém pořadí), `matched` (týž text čtený rozdaným kolem) a `borders` (posunuté hranice úseků)"
kontrola = "komponenta drží tabulku kola a řádek f66r.54 (I290) v testech; plant: latina psaná týmž šifrovačem na tvar rukopisu, natočení losované pro každý úsek. Plný plant (každé slovo je slovo šifrovače) je přečten (ruka 2, 12 stran: 62 z 62 natočení nalezeno, 0,99 písmen zpět, C i E nad všemi 20 losy tří nul). Řídký plant (šifrovač píše jen tolik slov úseku, kolik jich čtečka v rukopisu čte, 15 %) přečten není, ani když se nepřečtená slova přeskočí"
skript = "workbench/b0/2026-12-07_disky/disc_describe.py (popis), disc_show.py (ukázka, zlomy), disc_reader.py (čtečka, plant, nuly), disc_pool.py (díly pro pool), společné disc_common.py; komponenta scripts/box/wheel/two_discs.py"
commit = "viz git log"
verdikt = "jako celý postup ne: šifrovač napíše při jednom natočení na úsek 12 % slov (s hnízdem 19 %), kolo s rozdanými položkami 11 % (17 %), posunuté hranice úseků totéž; čtení rukopisu nerozhodnuto a nepuštěno, protože na podílu slov, který šifrovač v rukopisu umí, čtečka nenajde ani zasazenou latinu"
vysledek = "f57r + f88v + f66r (507 slov, 20 úseků), tvar hlava prstence 1 + konec prstence 3 nebo 4 měřené počtem znaků řady: 62 slov proti 55,7 na rozdaném kole (nejvýš 62, nad 19 z 20) a 61,2 při posunutých hranicích; s hnízdem jedné sousední položky 98 proti 87,8 (nejvýš 93, nad 20 z 20), rozdíl nesou `qokeody` a `qokeeody` z `qokar` + `oteeody` (I290). Bez ohledu na geometrii má hlavu na prstenci 1 a konec na prstenci 3 nebo 4 jen 40 až 47 % slov"
fakta = []
soubory = ["describe_run.txt", "show_lines_run.txt", "show_breaks_run.txt", "show_excess_run.txt", "profile_run.txt", "plant.jsonl", "gate_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev disky_1207), 7. 12. 2026"
```

**Odkud zadání.** Hypotéza vnější čtenářky ze 4. a 5. 12. 2026 (`remotefox/remotefox_otoceni_a_uprava.md`), není to teze RemoteFoxe. Jeho věta, ze které vychází (4. 12. 2026): „mno pokud hlavni cast zpravy vybira zaklad slova tak je to rotace na disku ne?“; 7. 12. večer k tomu, co čtenářka navrhla: „jo, zkus vsechno co chtela zkusit“. Všechno ostatní (dva disky `12|34`, natočení drží po úseku, co se z paprsku opíše) je osa. Navazuje na I290 (jedna poloha kola složí řádek `f66r.54`), I296 (tvar I290 není pravidlo řádku), I402 (postupy čtoucí položku jednoho kruhu podle znaku jiného), I417 a I418 (přepnutí `-eody` / `-edy`). Souběžně měřená tabulková podoba téže hypotézy (posun po úseku bez geometrie) je jiný výsledek; tady je jen to, co tabulka neumí: co leží pod čím při kterém natočení.

**Výsledek:** jako celý postup ne. Při jednom natočení vnitřního disku na úsek napíše šifrovač nejvýš 62 slov z 507 (12 %), kolo s rozdanými položkami 55,7 (nejvýš 62) a týž text s posunutými hranicemi úseků 61,2: úsek jako jednotka natočení v textu vidět není a nakreslená geometrie dává o šest slov víc než náhodná. S hnízdem (i sousední položka před a za paprskem) 98 slov proti 87,8 (nejvýš 93); ten rozdíl stojí nad všemi 20 rozdanými koly a nesou ho `qokeody` (7 proti 0,2) a `qokeeody` (3 proti 0,1), tedy `qok` z `qokar` + `eody` / `eeody` z `oteeody`: ukázka I290, tentokrát i na `f57r.1–5` a `f88v.15–20`. Čtení rukopisu nerozhodnuto a nepuštěno (sonda síly neprošla).

**Meze:** jen kolo `12|34` (prstenec 2 se proti prstenci 1 netočí); slovo nejvýš ze dvou kusů jednoho paprsku (tři kusy r1 + r3 + r4 jsou spočítané jen jako strop bez geometrie); první čtení slova z `box.sources`; lavice s vysokým znakem na kole není, slovo s ní šifrovač nenapíše; popis stojí na třech stránkách (507 slov), čtečka na ruce 2 (12 stran); nuly po 20 losech, jedno semínko plantu; pravidlo „nad všemi 20 losy“ má u jedné míry z mnoha slabou váhu (tady 21 řádků tvar × hnízdo).

## Šifrovač a dešifrovač

Komponenta `scripts/box/wheel/two_discs.py`, testy `tests/box/wheel/test_two_discs.py`.

- **Místo** je jeden ze 68 znaků řady (prstenec 2), místo mod 17 je písmeno, místo děleno 17 čtvrtina. **Paprsek** místa jde středem jeho znaku.
- **Natočení** vnitřního disku se zadává znakem, ne stupni: značka disku leží na středu znaku řady na místě `turn` (0 až 67). Značka je osa: `drawn` (bod disku, který na kresbě leží pod prvním `o`; natočení 0 je kresba), `v3` a `v4` (holé `v` prstence 3 a 4).
- **Co na paprsku leží** (`Lying`): položka, znak položky pod paprskem a dva počty na řadě, které přežijí překreslení kola: kolik znaků řady leží nad položkou po paprsek a kolik od paprsku do jejího konce. Paprsek v mezeře mezi položkami nepotká nic.
- **Tvar** (`Shape`) říká, co se opíše: z prstence 1 nic / znak řady sám / celá položka / hlava / konec; z vnitřního disku nic / celá položka / hlava / konec, z prstence 3, 4, nebo kteréhokoli. Hlava a konec se měří počtem na řadě (`row`), znakem pod paprskem včetně (`with`) nebo bez něj (`without`). Celkem 197 tvarů. Slovo = vnější kus + vnitřní kus.
- **Hnízdo** (`reach`): potká se i položka jednu (dvě) před a za paprskem, jako by paprsek ležel na jejím bližším krajním znaku.
- **Tabulka** jednoho natočení a tvaru: místo → slova. `write(písmeno, čtvrtina)` je šifrovač, `read(slovo)` dešifrovač: písmena, jejichž místa slovo píšou. Jedno písmeno = přečteno, víc = nejednoznačné.
- **Jednoznačnost** (podíl slov tabulky psaných na místech dvou a více písmen, `describe_run.txt`): řez podle řady 0,08, řez podle znaku pod paprskem 0,01, celá + celá 0,13, znak řady + konec 0,00; s hnízdem jedné položky 0,67, 0,29 a 0,78, se dvěma 0,79, 0,49 a 0,89. Hnízdo tedy píše víc, ale čtenář už písmeno nepozná.

## Popis na místě (bez verdiktu)

`describe_run.txt`. Úseky: dva odstavce `f57r`, tři odstavce `f88v`, patnáct bloků sloupce `f66r`; 507 slov. Pro tvar a značku si každý úsek vezme natočení, které napíše nejvíc jeho slov; míra je součet přes úseky.

| tvar (prstenec 3 nebo 4) | značka | nakreslené kolo | `matched` průměr / nejvýš | nad kolika z 20 | hranice posunuté |
|---|---|---|---|---|---|
| (a) celá položka + celá položka | `v4` | 25 | 19,5 / 28 | 14 | 23,5 |
| (b) hlava + konec, počtem na řadě | `drawn` | 62 | 55,7 / 62 | 19 | 61,2 |
| (b) hlava + konec, znak pod paprskem (tvar I290) | `v3` | 43 | 45,8 / 51 | 3 | 43,8 |
| (c) znak řady + konec | `drawn` | 36 | 35,3 / 41 | 11 | 35,0 |
| (c) znak řady + celá položka | `v4` | 32 | 34,2 / 36 | 1 | 31,5 |
| jen položka prstence 1 | `drawn` | 14 | 19,0 / 25 | 2 | 14,0 |
| jen položka prstence 3 nebo 4 | `drawn` | 40 | 40,0 / 40 | 0 | 40,0 |
| nejlepší ze všech 197 tvarů a 3 značek (každé kolo své) | | 62 | 58,7 / 62 | 19 | 61,3 |
| (b) počtem na řadě, hnízdo ± 1 | `drawn` | 98 | 87,8 / 93 | 20 | |
| (b) počtem na řadě, hnízdo ± 2 | `drawn` | 115 | 98,3 / 107 | 20 | |
| (b) znak pod paprskem, hnízdo ± 1 / ± 2 | `v3` | 82 / 93 | 79,4 / 84 a 89,1 / 96 | 14 a 18 | |
| (a) celá + celá, hnízdo ± 1 / ± 2 | `v4` | 42 / 44 | 42,5 / 44 a 44,2 / 45 | 2 a 4 | |

Strop rodiny (kterékoli natočení, tvar a značka pro každé slovo zvlášť): 219 slov z 507, rozdaná kola 199,8 (nejvýš 221).

Úsek → nejlepší natočení → pokrytí → totéž na `matched`, tvar (b) počtem na řadě, značka `drawn`; bez hnízda a s hnízdem ± 1:

| úsek | slov | `-eody` / `-edy` | natočení | napíše | `matched` průměr / nejvýš | natočení s hnízdem | napíše | `matched` průměr / nejvýš | co napíše s hnízdem |
|---|---|---|---|---|---|---|---|---|---|
| `f57r.1–5` | 41 | 13 / 0 | 2, 30 | 3 | 3,00 / 4 | 65 | 6 | 5,50 / 6 | `dy shey qokeeody qokeody sheey daiin` |
| `f57r.6–11` | 46 | 0 / 11 | 6, 20 | 4 | 4,10 / 5 | 6, 7, 16, 18, 19… | 5 | 5,40 / 6 | `dy dal sar al daiin` |
| `f88v.6–10` | 39 | 2 / 0 | 10, 42, 53 | 3 | 3,10 / 4 | 42 | 5 | 5,15 / 6 | `aiin`×2 `shor key dar` |
| `f88v.15–20` | 46 | 11 / 1 | 36, 50 | 5 | 3,85 / 5 | 1, 67 | 9 | 5,15 / 7 | `sheo`×2 `sheody qokeody`×3 `dal ol dy` |
| `f88v.21–26` | 46 | 3 / 2 | 19 | 6 | 4,80 / 7 | 16, 19, 20 | 8 | 8,75 / 11 | `ain qoky daiin`×3 `aiin saiin shy` |
| `f66r.50–51 rary` | 18 | 0 / 5 | 12, 14, 23, 25, 35 | 1 | 1,25 / 3 | 2, 3, 4, 12, 13… | 1 | 1,35 / 3 | `qokal` |
| `f66r.52–53 sals` | 19 | 0 / 4 | 5 | 2 | 1,45 / 2 | 0, 5, 27, 28, 29… | 2 | 2,00 / 2 | `shdy dar` |
| `f66r.54–56 qor` | 19 | 7 / 1 | 8, 65 | 2 | 1,15 / 2 | 65 | 4 | 2,05 / 4 | `qokeeody`×2 `qokeody`×2 |
| `f66r.57–58 dary` | 20 | 1 / 0 | 5 | 3 | 3,00 / 4 | 1, 62, 67 | 5 | 4,95 / 6 | `dol qokeody das shky dar` |
| `f66r.59–60 ykeol` | 18 | 0 / 2 | 6, 7, 9, 13, 16, 18… | 1 | 1,10 / 2 | 18 | 3 | 1,70 / 3 | `shor sheodal qoty` |
| `f66r.61–62 saly` | 18 | 0 / 3 | 19 | 3 | 2,95 / 4 | 6, 7, 8, 16, 18… | 3 | 3,05 / 4 | `daiin`×2 `ol` |
| `f66r.63–64 salf` | 19 | 0 / 1 | 34, 48, 53 | 2 | 1,55 / 2 | 51 | 3 | 2,55 / 4 | `dar sheol shed` |
| `f66r.65–66 fary` | 17 | 2 / 3 | 6 | 4 | 3,20 / 4 | 6, 7, 8, 14, 15… | 5 | 5,15 / 7 | `shedy`×2 `ry dal al` |
| `f66r.67–68 qotesy` | 21 | 3 / 2 | 6 | 5 | 4,70 / 6 | 6, 7 | 9 | 7,75 / 9 | `shedy`×2 `ol daiin`×2 `dal dol shy dor` |
| `f66r.69–71 ykaly` | 30 | 4 / 3 | 47 | 6 | 4,70 / 6 | 4, 5, 6, 49 | 8 | 8,15 / 10 | `oky ol qoky sheol shol`×2 `kal dal` |
| `f66r.72–73 doly` | 20 | 1 / 4 | 47 | 4 | 2,65 / 4 | 4, 15, 16, 36, 37… | 5 | 4,15 / 5 | `ol ld qoky shey dor` |
| `f66r.74–75 saiin` | 20 | 2 / 3 | 16, 19, 47 | 3 | 2,65 / 4 | 22 | 6 | 4,50 / 5 | `qoky daiin sheor ol ar rol` |
| `f66r.76–77 qokal` | 19 | 1 / 2 | 12, 16, 47, 51, 62 | 2 | 1,85 / 3 | 4, 6, 19, 20, 48… | 4 | 3,90 / 6 | `sheol ar qokal qoky` |
| `f66r.78–79 qolsa` | 17 | 0 / 7 | 4, 5, 10, 11, 15, 17… | 1 | 1,65 / 2 | 5, 6, 7, 8, 10… | 3 | 2,95 / 4 | `dor sheol kody` |
| `f66r.80–81 raral` | 14 | 0 / 2 | 10, 55, 56 | 2 | 1,65 / 2 | 18, 58 | 3 | 2,95 / 4 | `daiin shey raiin` |
| součet | 507 | | | 62 | 54,3 / 62 | | 97 | 87,1 / 93 | |

Odpovědi na otázky zadání:

- **Jiné natočení pro `-eody` než pro sousední `-edy`?** Bez hnízda ne v ničem, co by šlo číst: nejlepší natočení úseku píše 1 až 6 krátkých slov (`dy`, `dal`, `ol`, `daiin`) a rozdané kolo stejně. S hnízdem ano, ale úzce: všechny tři úseky režimu `-eody` (`f57r.1–5`, blok `qor` na `f66r`, `f88v.15–20`) berou natočení, při kterém `oteeody` leží pod `qokar` nebo hned vedle (značka na `y` čtvrté čtvrtiny, tedy vnitřní disk o tři znaky řady zpět: natočení 65, 65 a 67 / 1), sousední úseky s `-edy` jinde (6, 7, 16 až 20). To natočení ale napíše jen `qokeody` a `qokeeody`: 2 ze 13 slov na `-eody` v `f57r.1–5`, 4 ze 7 v bloku `qor`, 4 z 11 v `f88v.15–20`. `sheody`, `cheody`, `okeody`, `oteody`, `cheeody` nenapíše; `sheody` a `okeody` píše rozdané kolo dokonce častěji než nakreslené (3,6 proti 1 a 2,0 proti 0, `show_excess_run.txt`).
- **Leží při něm `oteeody` v dráze čtení?** Ano, každý napsaný konec `-eody` / `-eeody` je z `oteeody` (prstenec 4). Jenže z téže položky je i `dy` slov `shedy` a `shdy` v blocích bez `-eody` (`she|r` + `oteeo|dy`): `oteeody` je v dráze v obou režimech a režim nerozlišuje.
- **Souvisí natočení bloku `f66r` s okrajovým slovem?** Ne. Položkou kola jsou jen dvě okrajová slova (`saly`, prstenec 1 nad `l d` první čtvrtiny; `saiin`, prstenec 1 nad `172` čtvrté čtvrtiny) a nejlepší natočení jejich bloků (19; 16, 19, 47) na ta místa nepadne. Ostatních třináct není položkou ani hlavou položky.
- **Hranice úseků:** posunuté hranice dají 61,2 proti 62 (nejlepší tvar a značka pro každý los zvlášť: 61,3 proti 62). Že by slova psaná jedním natočením ležela pohromadě právě v úsecích, text neukazuje.

### Ukázka: co šifrovač napíše a co ne

`show_lines_run.txt`, tvar (b) počtem na řadě, značka `drawn`, bez hnízda; `[-]` = nenapíše. Za slovem znak řady a čtvrtina, položka prstence 1 a položka vnitřního disku.

- `f57r.1–5`, natočení 2 (značka na `d` první čtvrtiny), 3 slova ze 41: `sheody` (dvakrát; `169v` q4: `sh|keal` + `ot|eeody`), `dy` (`170` q2: `d|aiir` + `y`). Nenapíše: `poeeockhey odain cheop shocfhey sheep eodam daiir air chety cheo ckhy chockhy cheotey sh kchey s odaiin shey qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody dchos cheocthy qoteeody octhody okeeody chteody qokcho daiin cheeodam`.
- `f57r.6` (druhý odstavec, natočení 6), 1 slovo z 9: `dy`; nenapíše `tcheodal okam chckhey okchdy doctho opchey kedaiin oforam`.
- `f66r.50–51` (blok `rary`, natočení 12), 1 slovo z 18: `qokal` (`r` q4: `qok|ar` + `deeod|al`). Nenapíše `pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals sair shekey qokeedar okal okedy qokeedy okedy qokshd`.
- `f66r.52–53` (blok `sals`, natočení 5), 2 z 19: `shdy` (`y` q4: `sh|er` + `oteeo|dy`), `dar` (`m` q2: `d|dal` + `dked|ar`). Nenapíše `ykshedy chady cthdy qokees cheeo okchody chekeey chedy chckhy qotedy chdy chedy qotedal chcpheor ykady qotey kolar`.
- `f66r.54–55` (blok `qor`, natočení 8), 2 ze 16: `qokar`, `dyky`. Nenapíše `qokeeody qokeody qokeody sheky qokeeody okedy kodary ykeeody choekeey okeody chekeody qokeey chctho rotaiin`. S hnízdem (natočení 65): `qokeeody` (`r` q4: `qokar` + `oteeody`), `qokeody` dvakrát (`v` q4) a druhé `qokeeody`; `qokar`, `sheky` a řádek `.55` celý ne.

### Kde přesně se to láme

`show_breaks_run.txt`, bez geometrie: slovo potřebuje **hlavu** (začátek položky prstence 1) a **konec** (konec položky prstence 3 nebo 4). Jakákoli hlava s jakýmkoli koncem:

| | `f57r` + `f88v` + `f66r` | ruka 2, 12 stran | ruka 3, 12 stran |
|---|---|---|---|
| hlava + konec existují | 0,400 | 0,465 | 0,395 |
| celá jedna položka | 0,028 | 0,042 | 0,040 |
| hlava jen na prstencích 3 a 4 (`chedy`, `cheody`, `chol`, `cheey`, `oteedy`) | 0,124 | 0,092 | 0,131 |
| pro žádnou hlavu není konec (`qokeedy`, `qokedy`, `qokeey`, `qoteedy`, `lchedy`, `sheedy`, lavice s vysokým znakem) | 0,428 | 0,395 | 0,428 |
| hlava není na žádném prstenci | 0,020 | 0,006 | 0,006 |

- **Prstenec 1 nemá položku, která začíná `ch`** (první znaky jeho 51 položek: `o` 13, `d` 10, `s` 7, `v` 3, `r` 3, `sh` 3, `a`, `l`, `y`, `k` po 2, `m`, `f`, `p`, `q` po 1). `chedy` (128krát na 12 stranách ruky 2), `cheody`, `chol`, `cheey` proto vnější kmen nemají; `ch` začíná jen `chedaiin` a `chety` na prstenci 3.
- **Posloupnost `e d y` není v žádné položce kola.** Konce na `dy` jsou na vnitřním disku jen `dy`, `ody`, `eody`, `eeody` (všechny z `oteeody`). Slovo na `-edy` jde napsat jen řezem mezi `e` a `dy`, tedy hlavou končící na `e` (`she|r`, `oke|es`, `ote|y`). `qok-` má jedinou položku, `qokar`, a ta hlavu na `e` nedá: `qokedy` a `qokeedy` (po 103 na 12 stranách ruky 2) nejdou napsat vůbec. `qokeody` a `qokeeody` jdou. Kolo má pro `qok-` konce s `o` a nemá konce bez `o`.
- **Co by to spravilo, spočítáno jen jako strop bez geometrie:** konec i z konce položky prstence 1 zvedne podíl na 0,45 až 0,50 (přibude `qokeey`), tři kusy z jednoho paprsku (hlava r1 + konec r3 + konec r4) na 0,49 až 0,55 (`qokeey`, `qotar`, `qotaiin`, `lkaiin`). `chedy`, `qokedy` ani `qokeedy` nespraví ani jedno. Nic z toho není postavené ani změřené proti `matched`; je to hranice toho, co by rozšíření tvaru mohlo dát.

## Čtečka: sonda síly

`plant.jsonl`, `gate_run.txt`, `profile_run.txt`. Čtečka (`disc_reader.read`): pro každý úsek natočení, při kterém se nejvíc jeho slov čte jako právě jedno písmeno; slovo, které nepíše žádné místo nebo místa dvou písmen, je nepřečtené. Písmena jdou baterii jako `decrypt.Reading` (úsek = odstavec, přečtené slovo jedno místo), `decrypt.solve(shifts=False)` přeznačí 17 míst volně, `decrypt.segment` dělí na latinské tvary. Pravidlo: přečteno = C i E nad všemi 20 losy každé ze tří nul.

Jak se plant liší od rukopisu (ruka 2, 12 stran, 4 481 slov, 1 138 různých, průměr 4,94 znaku EVA; nejčastější `ol shedy qokain chedy qokeedy qokedy`):

| pohled | rukopis: slov přečtených při nejlepším natočení úseku | plant: různých slov | průměrná délka | slov plantu, která text má | slov se znakem, který text nepíše | řádek plantu |
|---|---|---|---|---|---|---|
| (a) celá + celá, `v4` | 0,044 | 850 | 7,53 | 0,021 | 0,173 | `sherokeeod dshdykedar sherf sardeeodal sherf dshdyotodal` |
| (b) počtem na řadě, `drawn` | 0,129 | 619 | 3,28 | 0,221 | 0,108 | `dr oodar dr ak dr oodar dar dd oodar dkodal` |
| (b) znak pod paprskem, `v3` | 0,100 | 814 | 5,04 | 0,124 | 0,121 | `okteeody dty aes dydal okteeody dty okteeody dty` |
| (c) znak řady + konec, `drawn` | 0,085 | 648 | 3,97 | 0,148 | 0,392 | `171o dsh 171n sf 171ody dt 171n tin dsh 172iin` |
| (b) počtem na řadě, hnízdo ± 1 | 0,110 | 823 | 3,49 | 0,162 | 0,139 | `oor ain so171' aiin oar dddar pchn dty ot oaiin` |

Plant téhož šifrovače se knize nepodobá: jen 2 až 22 % jeho slov jsou slova textu, 11 až 39 % nese znak, který text nikdy nepíše, a slova jsou krátká (3,3 znaku) nebo dlouhá (7,5) proti 4,9.

Sonda, ruka 2, 12 stran, pohled (b) počtem na řadě, `drawn`:

| plant | slov přečtených | písmen zpět | natočení nalezeno | C | E | `line` C / E nad | `matched` C / E nad | `borders` C / E nad | verdikt |
|---|---|---|---|---|---|---|---|---|---|
| plný | 0,992 | 0,992 | 62 z 62 | −3,198 | 0,789 | 20 / 20 | 20 / 20 | 20 / 20 | přečteno |
| řídký, nepřečtené slovo trhá běh | 0,156 | 0,986 | 0,919 | −4,039 | 0,014 | 8 / 11 | 9 / 20 | 20 / 12 | nepřečteno |
| řídký, nepřečtená slova přeskočena | 0,151 | 0,925 | 0,823 | −4,451 | 0,406 | 20 / 15 | 20 / 20 | 19 / 14 | nepřečteno |

Čtečka sama pracuje: natočení úseku najde i v řídkém plantu (92 % úseků) a zasazená písmena vrátí. Baterie z nich ale jazyk nepozná, protože 15 % přečtených slov dává 698 písmen v bězích po jednom až dvou. Při podílu slov, který šifrovač v rukopisu umí napsat, tedy tahle čtečka nenajde ani zasazenou latinu: **čtení rukopisu je nerozhodnuté a nepouštělo se**, registrace nevznikla. Na rukopis čtečka sáhla jen pro podíl přečtených slov (sloupec výš) a pro místa, kam řídký plant píše; C ani E rukopisu spočítané nejsou.

Ostatní čtyři pohledy mají řádky textu v `plant.jsonl` (plné planty čtou 62 z 62 natočení, 0,985 až 1,000 písmen zpět, C −3,17 až −3,40, E 0,71 až 0,82); řídké planty s trháním běhu mají E 0,000 (tři pohledy) a 0,027 a nad nulami stát nemohou. Jejich nuly: `gate_run.txt`.

## Co z toho plyne (hypotézy stavitelky, neměřeno)

> ?? Kolo má pro kmen `qok-` jedinou položku (`qokar`) a pro konec `-dy` jedinou položku (`oteeody`), a ta dává jen konce s `o`. `qokeody` a `qokeeody` jsou tedy jediná slova rodiny `qok-…-dy`, která jde z kola opsat jedním paprskem; `qokedy` a `qokeedy` z kola opsat nejdou žádným řezem. Jestli je kolo pomůcka, pak `-edy` vzniká krokem, který `o` z `oteeody` vynechá (jeho „pokud jo, tak vynechas znak“, 8. 11. 2026, o kroku podle stavu kola), ne jiným natočením: režim `-eody` by byl opis bez toho kroku, režim `-edy` opis s ním. To je předpověď, kterou jde zkusit na místě: v úsecích `-eody` by konce měly být `eody` / `eeody` z `oteeody` beze změny, v úsecích `-edy` tytéž kusy bez `o`.

> ?? Polovina slov nemá vnější kmen na prstenci 1 (`ch-`) a `ch` je jen na prstenci 3. Dělení „vnější prstenec dá kmen, vnitřní disk úpravu“ proto nesedí na rodinu `ch-`; pro ni by kmen ležel na vnitřním disku.

**Soubory:** `describe_run.txt` (popis, nuly, úseky, okrajová slova, hnízda), `show_lines_run.txt` (ukázka po slovech), `show_breaks_run.txt` (zlomy a stropy), `show_excess_run.txt` (slova, která nesou rozdíl proti `matched`), `profile_run.txt` (plant proti rukopisu), `plant.jsonl` a `gate_run.txt` (sonda síly).
