# 2026-12-08 f66r_stretch_all_readers

```toml
jmeno = "f66r_stretch_all_readers"
datum = 2026-12-08
co = "Úsek f57r + f66r + f88v v dělení, které 8. 12. prošlo bránou (učit f57r + f88v, 218 slov; číst odloženou f66r, 289 slov), pod všemi čtečkami posledních dnů s klíčem o desítkách čísel: I428 (prstenec na paprsku kotvy C / R, běh na kotvě A, kotva + číslice úprav B / S), I430 (dvě písmena na slovo, dvě volné mapy), I423 (nastavení po úseku: odstavce f57r a f88v, bloky f66r), I421 (písmeno z úprav 2 až 4 slov). Vedle druhé dělení (učit f66r, číst f57r + f88v) a kotva vzatá jinak: `-eody` sloučené s `-edy`, `e` není znak kotvy, `ch` / `sh` s vlastním místem"
otazka = "Které čtečky dokážou úsek, kde text sám ukazuje přepnutí `-eody` / `-edy`, rozhodnout, když je odloženou stranou f66r, a čte pod nimi rukopis? Kde plant neprojde: je to hledání, nebo mez, a kolik textu by stačilo?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložené straně; u plantu navíc podíl písmen zpět a skóre nalezeného klíče proti zasazenému na učicí části (bity na písmeno; nalezený pod zasazeným = hledání, jinak mez)"
nula = "nuly osy hotové čtečky týmž kódem, 20 losů každá, každý los hledán znovu: `line`, `adjust`, `r2_order`, u prstenců `matched`, u I430 `halves`, u I423 `sections` a `signs`, u I421 `stem` a `line`"
kontrola = "plant téže osy psaný tak, jak ho píše původní sonda čtečky, na témž dělení, pod dvěma semínky hledání; sonda síly proti `line`, pak ostatní nuly; registrace po rodinách před rukopisem (8 souborů na prvním dělení, 3 na druhém) s otisky souborů a čtecí vrstvy; zkušební díl na poolu proti lokálnímu řádku; textový řádek každé registrované buňky rukopisu přepočítán lokálně"
skript = "workbench/b0/2026-12-08_usek66/stretch_gate.py (jednotky stretch_units.py, rodiny stretch_families.py, rodina navíc a výjimka stretch_more.py, díly pro pool stretch_pool.py, ukázka stretch_show.py, souhrn stretch_summary.py)"
commit = "viz git log"
verdikt = "ne: bránou prošlo na prvním dělení 49 buněk (prstenec C 3, R 6, R se sloučeným `-eody` 6, R bez kotvy `e` 14, běh A 2, I423 se zadaným nastavením 6, I421 2; k tomu 10 opakování čtečky R pod jiným jménem buňky) a na druhém 8 (C 1, R 4, A 3) a rukopis nečte pod žádnou. Nerozhodnuto: B, S a I430 celé, I423 s hledaným posunem a hledaným režimem (domov hypotézy úseku) a většina os A a I421: plant se z 218 slov nevrátí"
vysledek = "rukopis, první dělení: C −4,75 až −3,61, E 0,34 až 0,61; losy první nuly C −4,76 až −3,41, E 0,25 až 0,68; planty týchž buněk C −3,84 až −3,13, E 0,63 až 0,92. C i E nad všemi 20 losy první nuly v 1 z 98 dvojic buňka × semínko (C: prstenec podle `e`, kotva `last`, semínko 2; pod semínkem 1 19 / 13 a pod nulou `matched` 16 / 19), medián losů pod C / E 10 / 8. Režim daný podílem `-eody` (`any`): plant čtený na sloučeném textu a bez kotvy `e`, rukopis C −4,52 až −4,59 proti plantu −3,23 až −3,84. Kotva `e`: 18,1 % slov f57r + f66r pod `first`, 11,2 % pod `tall`"
fakta = ["I436", "I437"]
soubory = ["gate_run.txt", "gate_learn_f66r_run.txt", "laid_x2_run.txt", "laid_x3_run.txt", "summary_run.txt", "plant.jsonl", "manuscript.jsonl", "manuscript_here_C_e_last.jsonl", "prediction.txt", "registration_C.json", "registration_R.json", "registration_A.json", "registration_grouped.json", "registration_section.json", "registration_R-anchor.json", "registration_section-anchor.json", "registration_R-noe.json", "registration_C_learn_f66r.json", "registration_R_learn_f66r.json", "registration_A_learn_f66r.json", "verdict_run.txt", "verdict_more_run.txt", "verdict_learn_f66r_run.txt", "texts_run.txt", "texts_second_run.txt", "texts_section_run.txt", "texts_noe_run.txt", "texts_learn_f66r_run.txt", "trial_run.txt", "show_C_e_last_run.txt", "show_C_e_tall_run.txt", "show_R_e_tall_run.txt", "show_R_merge_e_tall_run.txt", "show_R_noe_e_tall_run.txt", "show_A_digits_e_line_2_tall_run.txt", "show_section_merge_o_any_run.txt", "show_grouped_k2s4_paragraph_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev usek66_1208), 8. 12. 2026"
```

**Odkud zadání.** Navazuje na `2026-12-08_undecided_views_staged_search`: tam bylo dělení „učit f57r + f88v, číst f66r“ poprvé rozhodnutelné a běžela na něm jediná čtečka (I422). Tady jdou na totéž dělení ostatní čtečky. Není to teze RemoteFoxe; čtečky jsou hypotézy vnější čtenářky a obrázek z `remotefox/remotefox_otoceni_a_uprava.md`, oddíl 7. Osy s kotvou vzatou jinak přidal dohled vnější čtenářky během práce, před první registrací.

**Výsledek:** ne. Úsek je v tomhle dělení rozhodnutelný pro prstencové čtečky, dvě osy běhu na kotvě, I423 se zadaným nastavením úseku a dvě osy I421; rukopis nečte pod žádnou z 49 buněk prvního dělení ani pod žádnou z 8 druhého. Hledaný posun a hledaný režim po úseku (I423), B, S a I430 se z 218 učicích slov nenaučí ani plant a zůstávají nerozhodnuté.

**Meze:** jen latina. Čtečky, planty, nuly a baterie jsou hotové moduly beze změny (jeden klíč na úsek, kmen N4, první čtení slova z `box.sources`, f66r čtení RemoteFoxe). Hledání je vyměněné jako v `hledani` (`direct`), u I430 její vlastní. Losy nul a výjimečně i hledání vycházejí na jiném stroji jinak (níž), takže „20 z 20“ platí pro stroj, který řádek spočítal. Druhé semínko mění jen hledání; u I430 i losy. Rodiny s kotvou vzatou jinak běžely jen na prvním dělení. Položení úseku je kontrola nástroje na vybraných osách, ne text rukopisu. Skóre zasazeného klíče sonda nemá u I423.

## Dělení a kotva

- **První dělení** (`f57r+f88v>f66r`): učí se f57r a f88v (218 slov), čte se f66r (289 slov; čtečky čtou text odstavců, okrajová slova ne). **Druhé** (`f66r>f57r+f88v`): učí se f66r, čte se f57r + f88v jako jedna odložená strana (218 slov).
- **I423**: úsek je odstavec f57r a f88v (2 a 3) a blok f66r (15, řádky u okrajového slova); dělení je po stranách, takže nastavení všech 15 bloků f66r čtečka dohledává sama při zmrazeném klíči.
- **Režim daný podílem `-eody`** (osa `o_regime` čtečky I423, dvě tabulky posunů): ze slov úseku končících na `e d y` nebo `e o d y` podíl těch s `o`; `any` aspoň jedno, `third` aspoň třetina (přidáno tady), `half` aspoň polovina. Na f57r 13 z 13 a 0 z 11, na f66r `qor` 7 z 8, `rary` 0 z 5, `sals` 0 z 4.
- **Kotva.** Vložené `o` hýbe kotvou kmene: `cheody` má kmen `ch e o y` a padá na `e` (místo 16 řady, počítáno od 1), `chedy` má kmen `ch y` a padá na `y` (místo 15). Kotva `e`: 18,1 % slov f57r + f66r pod `first`, 11,2 % pod `tall`, 0,3 % pod `last` (s f88v 18,7 %, 13,0 %, 0,2 %). Proto vedle: text se sloučeným `-eody` (`merge`), `e` není znak kotvy (`noe`: 66 → 0 slov s kotvou `e` pod `tall`), `ch` / `sh` s vlastním hledaným místem (`own`: 66 → 4).

> !! **Nález o nástroji:** `spoj_more.read` předává rodinu R do `spoj_common.read_ringed` přes `ring_axis()` (`workbench/b0/2026-12-07_spoj/spoj_more.py`, ř. 537 a 554), která pole `variant` zahodí; variantu kotvy `own` / `noe` u R použije jen plant (ř. 679). Čtečka Q ji používá (ř. 486), A a S také. Zpětně se to výsledku `2026-12-07_anchor_over_words` netýká: R tam s variantou běželo jen jako `cut` (dělá se v textu), `own` / `noe` jen u Q a A / S. Tady proto buňky `R-anchor` s `own` / `noe` nejsou nová osa, ale čtečka R pod jiným jménem buňky (jiné losy nul); osu „`e` není kotva“ pro prstence nese rodina `R-noe`, kde je varianta v textu (kmen bez `e`).

## Brána: co se z 218 slov naučí

`gate_run.txt`, `summary_run.txt`. Buňka = osa čtečky na dělení; READ = C i E plantu nad všemi 20 losy každé nuly osy pod oběma semínky. „Nevrátil se“ = pod polovinou písmen zpět aspoň pod jedním semínkem; u těch je v závorce, kolikrát je nalezený klíč pod zasazeným o víc než 0,02 bitu (hledání) a kolikrát ne (mez).

| rodina | buněk | READ | pod další nulou | pod `line` | nevrátil se (hledání / mez) | READ: zpět, C, E |
|---|---|---|---|---|---|---|
| C prstenec (I428) | 9 | 3 | 2 | 2 | 2 (0 / 2) | 0,68 až 0,99; −3,57 až −3,31; 0,65 až 0,81 |
| R prstenec, opravený plant | 9 | 6 | 2 | 0 | 1 (1 / 0) | 0,65 až 1,00; −3,29 až −3,19; 0,84 až 0,92 |
| A běh na kotvě | 48 | 2 | 2 | 4 | 40 (7 / 21; 12 bez skóre) | 0,90 až 0,96; −3,52 až −3,38; 0,75 až 0,81 |
| B kotva + číslice k slov | 36 | 0 | 0 | 0 | 36 (0 / 36) | |
| S dvojice ob slovo | 18 | 0 | 0 | 0 | 18 (0 / 10; 8 bez skóre) | |
| I430 dvě písmena, dvě mapy | 32 | 0 | 0 | 0 | 32 (0 / 32) | |
| I423 nastavení po úseku | 33 | 1 | 4 | 2 | 26 (bez skóre) | 0,94; −3,23; 0,86 |
| I421 úpravy ve skupinách | 60 | 2 | 0 | 2 | 56 (3 / 53) | 0,74 až 0,83; −3,45 až −3,13; 0,68 až 0,83 |
| `R-anchor` (R, `own` / `noe` / sloučený text) | 45 | 16 | 6 | 2 | 21 (0 / 21) | 0,77 až 1,00; −3,41 až −3,18; 0,78 až 0,92 |
| `R-noe` (R, kmen bez `e`) | 18 | 14 | 3 | 0 | 1 (0 / 1) | 0,68 až 0,98; −3,35 až −3,18; 0,75 až 0,92 |
| `A-anchor`, `S-anchor`, `B-merge` | 20, 10, 4 | 0 | 0 | 1 | 19, 10, 4 (8 / 25) | |
| `section-anchor` (I423, text `merge` / `noe` / `own`) | 48 | 5 | 2 | 2 | 39 (bez skóre) | 0,56 až 0,99; −3,84 až −3,23; 0,63 až 0,86 |

Druhé dělení (`gate_learn_f66r_run.txt`; osm původních rodin): READ C 1, R 4, A 3; B, S, I430, I423 a I421 nic (I423: 5 buněk pod `line`, 2 pod další nulou, 26 se nevrátilo).

- **Prstence se z 218 slov naučí**, protože klíč je mnoho-na-jedno nad desítkami znaků kola a každý znak je v učení vidět mnohokrát. Mezi 9 osami R neprojdou `e last` a `ending last` (pod `adjust`) a jedna se nevrátí.
- **I423 (domov hypotézy úseku).** Hledaný posun po úseku se nevrátí (kotva `tall`: zpět 0,06 až 0,08; nastavení učicích úseků trefeno z 0,39, odložených bloků z 0,00 až 0,07; kotvy `first` a `last`: zpět 0,06 až 0,09, učicí úseky z 0,40 a 0,58, odložené bloky z 0,00 až 0,06), hledaný režim M = 2 také ne (kotva `tall`: zpět 0,12 až 0,18; nastavení 0,79 až 1,00 / 0,36 až 0,74; přes tři kotvy zpět 0,10 až 0,18), M = 3, 4 a znak z prvního slova (`sign_shift`, `sign_regime`) také ne. Projde jen nastavení DANÉ: posun daný místem okrajového / prvního slova (`sign_place`: kotva `first` na textu, jak je; `tall` a `first` na sloučeném; `tall` bez kotvy `e`) a režim daný podílem `-eody` `any`, ten ale až na textu se sloučeným `-eody` (kotva `tall`) a s kotvou bez `e` (kotva `first`); na textu, jak je, stojí `any` pod nulou `signs` (19 z 20 v C) a `half` pod `line`.
- **Jedna buňka I423 je vedena jako nepřečtená ručně** (`stretch_more.py`, `NOT_READ`): stroj sondy vrátil klíč pod oběma semínky (zpět 0,97), tři stroje brány pod semínkem 2 z 0,10 a plant pod `adjust` 7 / 14.
- **B, S, I430:** nalezený klíč má skóre nad zasazeným nebo u něj: mez textu, ne hledání. Třída slov je v 218 slovech vidět jednou až dvakrát.

## Kolik textu by stačilo

`laid_x2_run.txt`, `laid_x3_run.txt`, konec `summary_run.txt`: týž plant na úseku položeném K-krát (strany f57r, f66r, f88v, f66r za sebou; učicí text K-krát, odložený 2 K-krát), jen sonda síly proti `line`, vybrané osy. „Nad `line`“ = C i E nad všemi 20 losy pod oběma semínky (ve výpisech stav `in progress`: další nuly se tu nepouštěly).

| osa | 1× (218 slov) | 2× (436) | 3× (654) |
|---|---|---|---|
| B `k2s4`, součet kotev | zpět 0,01 / 0,09 (mez) | 0,18 / 0,06 (hledání) | 0,98 / 0,98, nad `line` |
| B `k3sum`, součet kotev | 0,07 / 0,12 | 0,10 / 0,07 | 0,07 / 0,11 (hledání) |
| S `k2s4`, součet kotev | 0,08 / 0,04 | 0,31 / 0,12 (hledání) | 0,14 / 1,00 |
| A `first`, řádek, jeden proud | 0,25 / 0,15 | 0,59 / 0,82, nad `line` | 0,95 / 0,95, nad `line` |
| I430 `stem`, `head_p1`, `head_p2`, `mask`, `stem` + `merge` | 0,10 až 0,62 (mez) | 0,11 až 0,48 (mez) | 0,10 až 0,60 (mez) |
| I423 hledaný posun | 0,06 / 0,08 | 0,07 / 0,08 | 0,08 / 0,10 |
| I423 hledaný režim M = 2 | 0,12 / 0,18 | 1,00 / 0,83, nad `line` | 0,67 / 0,17 |
| I423 režim daný `-eody` `half` | 0,58 / 0,62, pod `line` | 0,90 / 0,90, nad `line` | 1,00 / 1,00, nad `line` |
| I423 režim daný `-eody` `third` | 0,13 / 0,54 | 0,23 / 0,87 | 0,99 / 0,99, nad `line` |
| I421 `k2s4`, řádek | 0,55 / 0,96, pod `line` | 1,00 / 1,00, nad `line` | 1,00 / 1,00, nad `line` |
| I421 `k2s6`, řádek | 0,21 / 0,02 | 0,76 / 0,57, nad `line` | 0,98 / 0,98, nad `line` |
| I421 `k3sum`, řádek | 0,00 / 0,00 | 0,00 / 0,00 | 0,58 / 0,44 |

Dvojnásobek až trojnásobek učicího textu (440 až 650 slov) odemkne B `k2s4`, A, režim daný polovinou a třetinou `-eody` a I421 s dvojicemi. I430 a hledaný posun po úseku se neodemknou ani trojnásobkem: u I430 text zasazený klíč neurčuje (mez), u posunu se zamyká hledání nastavení úseků (trefeno 0,14 až 0,21 učicích úseků), ne délka.

## Rukopis

Registrace po rodinách, každá po bráně své rodiny a před jejím během na rukopisu (`registration_*.json`, s otisky souborů a čtecí vrstvy; předpovědi v `prediction.txt`: ne). Pravidlo: C i E nad všemi 20 losy každé nuly osy pod oběma semínky. Pod jedním semínkem se nula nepouští po té, nad kterou text nestojí, takže u většiny buněk je jen `line` (u I421 `stem`).

`verdict_run.txt`, `verdict_more_run.txt`, `verdict_learn_f66r_run.txt`: **ne, 0 z 49 a 0 z 8.**

| rodina (první dělení) | buněk | C rukopisu | E rukopisu | dvojic buňka × semínko s C / E nad všemi 20 losy první nuly | C plantu |
|---|---|---|---|---|---|
| C | 3 | −4,49 až −3,95 | 0,34 až 0,60 | 1 / 1 ze 6 | −3,57 až −3,31 |
| R | 6 | −4,43 až −4,04 | 0,35 až 0,50 | 0 / 1 z 12 | −3,29 až −3,19 |
| R, sloučený text (6 buněk `R-anchor`) | 6 | −4,40 až −4,04 | 0,34 až 0,56 | 1 / 1 z 12 | −3,23 až −3,19 |
| R pod jiným jménem buňky (10 buněk `R-anchor`) | 10 | −4,38 až −3,93 | 0,35 až 0,58 | 2 / 0 z 20 | −3,41 až −3,18 |
| `R-noe` | 14 | −4,44 až −3,97 | 0,35 až 0,58 | 2 / 0 z 28 | −3,35 až −3,18 |
| A | 2 | −4,09 až −3,97 | 0,39 až 0,53 | 0 / 0 ze 4 | −3,52 až −3,38 |
| I423, posun daný místem znaku | 1 | −4,62 až −4,53 | 0,35 až 0,39 | 0 / 0 ze 2 | −3,23 |
| I423 na textu `merge` / `noe` | 5 | −4,75 až −4,47 | 0,34 až 0,51 | 0 / 1 z 10 | −3,84 až −3,23 |
| I421 | 2 | −4,29 až −3,61 | 0,47 až 0,61 | 0 / 0 ze 4 | −3,45 až −3,13 |

Druhé dělení: C −4,37 až −3,80, E 0,36 až 0,55 (planty −3,65 až −3,30); C nad všemi 20 losy `line` v 1 z 16 dvojic, E v 1, obojí v žádné.

Rukopis leží v losech vlastních nul a o 0,37 až 1,48 bitu pod plantem téže buňky a téhož semínka (pod půl bitu jen nejtěsnější buňka C a obě buňky A pod semínkem 1; na druhém dělení o 0,32 až 1,07). Sloučení `-eody`, kotva bez `e` ani vlastní místo `ch` / `sh` na tom nic nemění. Režim daný podílem `-eody` (I423, `any`): na sloučeném textu C −4,52 / −4,56, E 0,43 / 0,51, nad `line` 12 / 8 a 12 / 19 z 20; bez kotvy `e` C −4,59 / −4,55, nad `line` 10 / 18 a 12 / 7.

**Nejtěsnější místo: prstenec podle počtu `e`, kotva `last`.** Buňka C: semínko 2 stojí nad všemi 20 losy `line` (C −3,95, E 0,60), nad všemi 20 `adjust` i `r2_order` a pod `matched` (16 / 19); semínko 1 má `line` 19 / 13. Podle registrace ne. Lokální přepočet celé buňky dal totéž (`manuscript_here_C_e_last.jsonl`). Táž čtečka pod jinými jmény buňky (jiné losy): `line` v C / E 18 / 7 a 19 / 12; 13 / 19 a 19 / 7; 13 / 19 a 20 / 12; na sloučeném textu 20 / 13 a 18 / 7; 20 / 8 a 19 / 14; s kmenem bez `e` 20 / 18 a 15 / 5, sloučeně 20 / 14 a 17 / 6 (to předpověď před během `R-noe` říkala). C tedy stojí u horního okraje `line` skoro pokaždé (13 až 20, ve 12 ze 16 běhů 18 až 20), E ne, a nula `matched` (kolo nahrazené jinými prstenci téhož tvaru) to dorovná: co tam je, nenese kolo f57v.

**Stroje.** Zkušební díl (`trial_run.txt`): texty stejné, 2 ze 40 losů `line` jiné (C o 0,02 a 0,09). Řádky proto počítal pool a textový řádek každé registrované buňky rukopisu je přepočítán lokálně (`texts_*_run.txt`): z 86 řádků spočítaných poolem vyšlo 83 stejně a 3 jinak (C o 0,003 až 0,007, E o 0,004 až 0,09). Žádný rozdíl verdikt nemění. Rukopis rodiny `R-noe` (28 řádků textu) počítal celý tento stroj: díly poslané na pool se do hodiny nevrátily. U plantů se text při novém výpočtu na jiném stroji lišil u jedné buňky (oba řádky), a to i v tom, jestli hledání klíč našlo (výš).

## Ukázka

`show_*_run.txt` (`stretch_show.py`): f66r ř. 50 až 56 přes bloky `rary | sals | qor` (odložená strana) a f57r ř. 5 a 6 přes hranici odstavce (UČICÍ strana: klíč se na ní hledal), slovo po slovu; `key` písmeno čtečky, `solver` po přeznačení řešičem baterie, `null` los 0 nuly `line`, pod tím plant téže buňky na téže řádce. Písmena jsou třídy, ne tvrzení, že `a` je a.

`show_R_merge_e_tall_run.txt` (R, prstenec podle `e`, kotva `tall`, sloučený text), f66r.54, blok `qor`:

```
  word        stem        edit        place  takes                 key  solver  null
  qokeeody    ky          qo/2/dy         7  ring 2 sign k         l    e       n
  qokeody     ky          qo/1/dy         7  ring 1 sign ar        u    i       t
  qokeody     ky          qo/1/dy         7  ring 1 sign ar        u    i       t
  qokar       kar         qo/0/-          7  ring 4 sign aiin      r    s       i
  sheky       sheky       -/1/y           7  ring 1 sign ar        u    i       t
  qokeeody    ky          qo/2/dy         7  ring 2 sign k         l    e       n
  okedy       ky          o/1/dy          7  ring 1 sign ar        u    i       t
  kodary      kodary      -/0/y           7  ring 4 sign aiin      r    s       i
  key:    luurulur      solver: eiisieis      null: nttitnti
  plant words:  tedy choeey shocfhey chedy cfhol qocthedy sholfosdaiin dol
  plant key:    ideirest
```

Osm slov řádku má kotvu na jednom místě řady (`k`, místo 7), takže písmeno určuje jen počet `e`: `2 1 1 0 1 2 1 0` se čte `l u u r u l u r`. Plant na téže řádce píše `ideirest` (z „fidei restamen“). Přes hranice bloků `rary | sals | qor` ani přes hranici odstavce f57r 5 / 6 se sloupec `key` neliší od sloupce `null` víc než jinde; u I423 (`show_section_merge_o_any_run.txt`) dostanou bloky `rary` a `sals` tabulku 0 a `qor` tabulku 1 a první řádky bloků se čtou `gcugunogt | liilru.ai | ouutnoue` (řešič `citctusci | ennemt.an | sttiuste`), stejně bez tvaru. Nejtěsnější buňka (`show_C_e_last_run.txt`) čte tytéž řádky `eus.siiei`, `aumasuase`, `siimcitsi`, `isiscciest`, `ussasusi` (řešič `sci.iuusu`, `rclricris`, `iuulaueiu`, `uiuiaausie`, `ciiriciu`).

## Kde se to láme

- **Úsek je rozhodnutelný jen pro čtečky, kterým stačí vidět desítky tříd mnohokrát** (prstence), nebo kterým je nastavení dáno. Hledané nastavení úseku, tedy to, co má úsek s přepnutím `-eody` / `-edy` ukázat, se z pěti učicích úseků (2 odstavce f57r, 3 f88v) nenaučí ani na plantu a položení textu to neřeší.
- **Režim daný `-eody` je rozhodnutelný jen pod `any`** a jen když vložené `o` nehýbe kotvou (sloučený text nebo kotva bez `e`): na textu, jak je, plant padá pod nulu `signs`. `half` a `third` chtějí 2× až 3× tolik textu, protože na učicí straně má tabulku „bez `o`“ jediný úsek (druhý odstavec f57r, 46 slov).
- **Jediné místo, kde rukopis stojí u horního okraje nul, je prstenec podle počtu `e` s kotvou `last`**, a to jen v C. Přežije `line`, `adjust` i `r2_order` a nepřežije `matched`: pořadí počtů `e` v řádcích f66r má strukturu, kterou nuly řádku a kmene nemají, a kolo k ní není potřeba.
- **Měřidlo není mezi stroji opakovatelné** v jednotlivých losech nul a výjimečně v hledání; buňky u hrany (19 až 20 z 20) se proto nedají číst z jednoho běhu.

> ?? Hypotéza stavitelky, neměřená, z lomu u prstence podle `e`: počet `e` slova na f66r není číslice textu, ale čítač polohy ve stopě bloku. Řádek `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary` má na jedné kotvě počty `2 1 1 0 1 2 1 0`: dvakrát klesne z 2 na 0 a vrátí se. Pokud to drží, pak (a) počet `e` závisí na pořadí slova od okrajového slova bloku a od začátku řádku, (b) nula, která pořadí slov v řádku drží a míchá jen řádky mezi bloky, C té čtečky nesníží, a (c) čtečka má `e` brát jako nastavení (krok kola mezi slovy), ne jako volbu prstence. Zkouška na místě: tabulka počet `e` × pořadí slova v řádku na 15 blocích f66r proti losům `line`; pak totéž beze změny na f57r a f88v.

## Co čeká na rozhodnutí

- Jestli se má `ring_axis` v `spoj_more.py` opravit v novém modulu čteček (starý soubor je v otiscích registrace dodatku I428 a nemění se).
- Jestli má baterie dostat pevné rozhodování remíz a hledání pevné pořadí operací, aby řádek vyšel na každém stroji stejně; do té doby patří buňky u hrany přepočítat na jednom stroji.
- Jestli hledání nastavení úseků (I423, hledaný posun) stojí za silnější hledání: je to jediná osa, kde úsek je domovem hypotézy a plant se nevrátí ani při trojnásobku textu.
- Jestli se rodiny s kotvou vzatou jinak mají pustit i na druhém dělení a na 12 stranách ruky 2 a 3 (tam `merge` hýbe kotvou 0 % a 0,6 % slov).

**Cena:** uložené řádky 38 jádro-hodin (planty 33,5, rukopis 4,7, z toho 1,3 lokálně; x86_64 a aarch64) a k tomu asi 8 jádro-hodin opakovaných textů a dílů, které spadly, zdvojily se nebo doběhly až po lokálním výpočtu; lokálně asi 4 hodiny jednoho jádra (zkoušky, rukopis `R-noe`, kontrola textů, ukázky).

**Soubory:** `gate_run.txt` a `gate_learn_f66r_run.txt` (brána obou dělení, buňka po buňce), `laid_x2_run.txt`, `laid_x3_run.txt` (úsek položený 2× a 3×), `summary_run.txt` (tabulky), `plant.jsonl`, `manuscript.jsonl`, `manuscript_here_C_e_last.jsonl` (lokální přepočet nejtěsnější buňky), `prediction.txt`, `registration_*.json` (11 registrací), `verdict_*_run.txt`, `texts_*_run.txt` (textové řádky rukopisu přepočítané lokálně), `trial_run.txt` (zkušební díl na dvou strojích), `show_*_run.txt` (ukázky).

**Jak pustit:** z `data/`, cesty a `PYTHONPATH` v docstringu `stretch_gate.py`; rodiny `R-noe` a `section` na prvním dělení přes `stretch_more.py` (jejich registrace nese i jeho otisk).
