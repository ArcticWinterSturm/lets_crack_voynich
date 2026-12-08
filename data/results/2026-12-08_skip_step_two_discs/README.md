# 2026-12-08 skip_step_two_discs

```toml
jmeno = "skip_step_two_discs"
datum = 2026-12-08
co = "Kolo o dvou discích (`box.wheel.two_discs`) s krokem opisu, který z vnitřního kusu vynechá znak: `-edy` jako opis, který píše `-eody`, jen bez `o`. K tomu osy šířky paprsku (hnízdo s dvojím počtem, jen vnitřní / jen vnější, tolerance ± půl místa řady), dvě nuly, které hnou položkou `oteeody`, a druhá podoba postupu se dvěma ukazateli (kmen kdekoli po obvodu, vnitřní kus z úzkého okna). Jen popis, bez čtečky"
otazka = "Napíše natočení, které píše `qokeody` / `qokeeody`, s krokem vynechání i `qokedy` / `qokeedy`, přibude tak slov na `-edy` víc než na kole s rozdanými položkami, liší se sousední úseky `-eody` a `-edy` jen krokem při stejném natočení a dá se `o` předpovědět ze stavu kola?"
mira = "součet přes úseky z počtu slov, která napíše nejlepší natočení úseku, a slova na `-edy` a `-eody` mezi nimi při tomtéž natočení; zisk kroku = součet s krokem minus součet bez kroku na témže kole; u dvojic sousedů nejvíc slov, která napíše jedno společné natočení"
nula = "týmž kódem, 20 losů každá: `matched` (položky rozdané mezi místa položek o stejném počtu znaků; `oteeody` stojí), `slip` (`matched` a prstenec 4 jako celek posunutý o náhodný úhel proti prstenci 3; hne `oteeody`, šířky drží), `ring` (položky rozdané v prstenci bez ohledu na délku; hne `oteeody`, mění šířky znaků), `shift` (hranice úseků posunuté po stránce na nakresleném kole). Nuly kol jen pro značku `drawn`"
kontrola = "komponenta drží krok, osy hnízda, toleranci a obě nuly v `tests/box/wheel/test_two_discs.py` (16 testů); mapa sondy souhlasí s tabulkami komponenty ve všech osmi režimech (`test_skip_common.py`), sonda dvou ukazatelů se slovy složenými ručně z kusů komponenty (`test_two_pointers.py`). Zasazený text se nepouštěl: je to popis, čtečka postavená není"
skript = "workbench/b0/2026-12-08_vynech/skip_measure.py (součty), skip_describe.py (tabulky), skip_show.py (ukázky), two_pointers.py (dva ukazatele, lavice), skip_extra.py (kmeny, dvojznačnost, součty s nejvyšším losem), společné skip_common.py; komponenta scripts/box/wheel/two_discs.py"
commit = "viz git log"
verdikt = "krok jako pravidlo ne: natočení, které píše `qokeody` a `qokeeody`, s vynechaným `o` píše `qokedy` a `qokeedy` (z téhož paprsku), jiná slova na `-edy` ne; sousední úseky `-eody` a `-edy` společné natočení nesdílejí lépe než kolo s rozdanými položkami a než posunuté hranice; ze stavu kola se `o` předpovědět nedá, obě podoby píše tentýž paprsek. Na rukou 2 a 3 píše nakreslené kolo s krokem víc slov na `-edy` než rozdaná kola, ale celý rozdíl jsou `qokedy` a `qokeedy`, tedy jeden řez `qok|ar` nad `oteeody` (I290) spočítaný stokrát"
vysledek = "řez podle řady, značka `drawn`, tolerance ± půl místa: ruka 2 (12 stran, 1 071 slov na `-edy`) s krokem 214 slov na `-edy` proti 132,8 (`matched`) a 127,0 (`slip`), nad 20 z 20 obou; z toho `qokedy` 64 a `qokeedy` 57, na rozdaných kolech 0; `shedy` 89 proti 115,8. Ruka 3: 119 proti 60,2 a 56,9. f57r + f88v + f66r (56 slov na `-edy`): 7 proti 9,2 a 8,4. Zisk kroku ve všech slovech: ruka 2 +61 proti +30,0 (nad 17 z 20), ruka 3 +9 proti −4,8, 507 slov −11 proti −6,5. Kmen `qok` dá řez podle řady na nakresleném kole a na 1 z 20 rozdaných"
fakta = ["I425"]
soubory = ["describe_run.txt", "show_standing_run.txt", "show_lines_run.txt", "show_excess_run.txt", "show_state_run.txt", "pointers_run.txt", "stems_run.txt", "ambiguity_run.txt", "sums_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev vynech_1208), 8. 12. 2026"
```

**Odkud zadání.** Hypotéza stavitelky dvou disků ze zlomu výsledku `2026-12-07_two_disc_section_reader` (posloupnost `e d y` není v žádné položce kola, konce `-dy` jsou jen z `oteeody`): `-edy` vzniká týmž opisem jako `-eody`, jen s krokem, který znak vynechá. Není to teze RemoteFoxe. Jeho slova jsou jen ta o kroku podle stavu kola (8. 11. 2026): „pokud je tady v tomhle kruhu u zobacku neco, tak beres jednotlivy znaky. pokud ne, tak opisujes pravou cast. pokud jo, tak vynechas znak“. Že se to týká `o` v `oteeody`, je výklad; proto jsou který znak se vynechá a kdy osy. Druhá půlka (dva ukazatele, okno, lavice jako přepínač, osy hnízda a tolerance) je návrh vnější čtenářky z dohledu nad komponentou 8. 12. 2026, taky ne jeho. K lavici jeho věta z `remotefox/loupani_obalky_teorie.toml` (14. 11. 2026): „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“; co lavice dělá tady, je osa. Navazuje na I290, I416 (vložené `o` jako nastavení úseku přes různá těla: ne), I417, I418.

**Výsledek:** krok vynechání jako pravidlo opisu ne. Jediné, co nakreslené kolo s krokem umí navíc proti rozdaným kolům, jsou `qokedy` a `qokeedy`: píše je tentýž paprsek (`r` čtvrté čtvrtiny, natočení 65) jako `qokeody` a `qokeeody`, `qok` z `qokar` + `eody` / `eeody` z `oteeody` bez `o`. Na rukou 2 a 3 to dělá velký počet (ta dvě slova jsou tam po 103 a 40 až 80), ale je to jeden fakt geometrie, ne pravidlo: z ostatních slov na `-edy` píše nakreslené kolo s krokem `okedy`, `okeedy`, `sheedy`, `otedy` hůř než rozdané (0 proti 2 až 13), `chedy` nepíše žádné kolo, `shedy` v ruce 2 hůř (89 proti 115,8) a v ruce 3 líp (54 proti 42,4), `pchedy` v ruce 2 dvakrát proti 0,0 (`show_excess_run.txt`); úsek jako jednotka natočení v tom vidět není (posunuté hranice dají skoro totéž, oddíl Dva ukazatele) a sousední úseky režimu `-eody` a `-edy` jedno natočení nesdílejí. Ze stavu kola (co leží na paprsku v prstenci 1, 3, 4) se `o` nepředpoví: obě podoby píše stejný paprsek ve stejném stavu.

**Meze:** jen kolo `12|34`; slovo ze dvou kusů; první čtení slova z `box.sources`; nuly kol jen pro značku `drawn` (nakreslené kolo je spočítané i pro `v3` a `v4`, bez nul); dva tvary opisu (řez podle řady, řez podle znaku pod paprskem); nuly po 20 losech, u ukázky slov a stavu po 5; „nad kolika z 20“ je u jedné míry z mnoha slabé (tady 82 pravidel × 8 režimů × 3 texty). Nula `ring` mění šířky znaků (krátká položka natažená přes dlouhé místo) a nakreslené kolo nad ní stojí skoro vždy; hlásí se, ale neváží. Zasazený text nebyl, čtečka není postavená (oddíl Čtečka).

## Co přibylo v komponentě

`scripts/box/wheel/two_discs.py`, testy `tests/box/wheel/test_two_discs.py`.

- **Krok vynechání** (`Skip(what, when)`), jen na vnitřním kusu. Co: `under` znak položky pod paprskem, `first` první znak kusu, `o` každé `o` kusu, `beak` znaky kusu pod středem `v` jiného prstence při daném natočení, `row` znaky kusu shodné se znakem řady na paprsku. Kdy: `always`, nebo podle stavu `on1 on3 on4 off1 off3 off4` (paprsek leží na položce toho prstence / v mezeře). Znak mimo kus se nevynechá, kus, ze kterého nic nezbude, není kus. Nastavení úseku jsou dvě tabulky (s krokem a bez).
- **Hnízdo, osa `count`** (bod 1 dohledu, potvrzeno). U sousední položky se bral paprsek na jejím bližším kraji, takže vzdálený kus počítal všechny znaky řady nad celou položkou: `place=50, off=+1` dá u `qokar` `row_after=3` a `tail.row` = `kar`. Totéž z druhé strany: `qok` z `qokar` řízne paprsek `v` čtvrté čtvrtiny, který se `qokar` nedotýká. Podle popisu v modulu to chyba není (počet je definovaný takhle), ale právě tím vznikalo `qokeody` z včerejšího rozdílu. Nová hodnota `count="edge"`: soused se počítá jako jeden znak řady z obou stran.
- **Hnízdo, osa `nest`** (bod 2): `both` / `outer` / `inner`.
- **Tolerance `slack`** (bod 3, potvrzeno): tvar I290 (`head.without` + `tail.with`) bez hnízda nenapíše `qokeeody` při žádném z 68 natočení a žádné ze tří značek; včerejší test to kryl sjednocením dvou tvarů přes natočení 61 až 66 a je přepsaný na každý tvar zvlášť. `slack=0.5`: paprsek místa se bere i o půl cesty ke středu sousedního znaku řady na obě strany, na každém prstenci zvlášť.
- **Nuly** `Discs.dealt(seed, matched=False)` a `Discs.dealt(seed, slip=True)`.

Co která šířka paprsku udělá s řádkem `f66r.54` (řez podle řady, značka `drawn`):

| šířka paprsku | `qokeeody` | `qokeody` | s vynechaným `o` |
|---|---|---|---|
| holý paprsek | natočení 65, `r` q4 | při žádném | `qokeedy` |
| hnízdo, počet přes celou položku (7. 12.) | 65, `r` q4 | 1, 65, 66, 67 (`v` a `r` q4) | `qokeedy`, `qokedy` |
| hnízdo, soused = jeden znak řady | 65, `r` q4 | při žádném | `qokeedy` |
| hnízdo jen vnitřní / jen vnější | 65 | 66, 67 / 65, 66 | obojí |
| tolerance ± půl místa | 65, `r` q4 | 65, `r` q4 (tentýž paprsek) | `qokeedy`, `qokedy` |
| tolerance jen vnější | 65 | při žádném | `qokeedy` |

Obě slova z jednoho paprsku bez skoku o položku dá jen tolerance (stačí na vnitřním disku). Tvar I290 je dá s tolerancí na značce `v3` při natočení 61.

**Včerejší čísla s hnízdem, stará a nová** (507 slov, řez podle řady, značka `drawn`, bez kroku):

| šířka paprsku | nakreslené kolo | `matched` průměr / nejvýš | nad | `slip` | nad | hranice posunuté | slov na `-eody` (kolo / `matched`) | dvojznačných slov tabulky |
|---|---|---|---|---|---|---|---|---|
| holý paprsek | 62 | 54,7 / 62 | 19 | 54,0 | 20 | 60,6 | 2 / 3,0 | 0,08 |
| hnízdo, počet přes položku (7. 12.) | 97 | 87,4 / 93 | 20 | 86,0 | 20 | 97,5 | 11 / 7,8 | 0,68 |
| hnízdo, soused = jeden znak | 91 | 79,5 / 87 | 20 | 77,8 | 20 | 90,0 | 5 / 4,8 | 0,48 |
| hnízdo jen vnitřní | 83 | 74,3 | | 74,2 | | 80,8 | 5 / 6,2 | 0,18 |
| hnízdo jen vnější | 82 | 77,1 | | 76,8 | | 83,1 | 5 / 5,5 | 0,24 |
| tolerance ± půl místa | 82 | 73,4 / 80 | 20 | 73,2 | 20 | 81,8 | 7 / 5,2 | 0,40 |
| tolerance jen vnitřní | 72 | 65,8 | | 65,7 | | 72,1 | 6 / 4,4 | 0,15 |
| tolerance jen vnější | 69 | 66,7 | | 65,8 | | 71,0 | 2 / 3,9 | 0,18 |

Včera 98 proti 87,8 (každé kolo svou značku), „rozdíl nesou `qokeody` a `qokeeody`“. Po opravě počtu rozdíl proti `matched` zůstává (91 proti 79,5, nad 20 z 20), ale slova na `-eody` ho nenesou (5 proti 4,8). Nese ho to, že řez podle řady dá na nakresleném kole kmeny `qok` a `she` (oddíl Dva ukazatele). Hranice úseků v téhle tabulce (507 slov) nedělají nic v žádném řádku; na rukou 2 a 3 jednotlivé řádky nad posunutými hranicemi stojí (`sums_run.txt`, sloupec `shift`; oddíl Dva ukazatele). Sloupce „nejvýš“ a „nad“ pro všechny šířky a texty: `sums_run.txt`; dvojznačná slova tabulky: `ambiguity_run.txt` (průměr podílu přes 68 natočení; tři hodnoty vycházejí níž než v tabulce výš: hnízdo ze 7. 12. 0,674 proti 0,68, hnízdo jen vnější 0,224 proti 0,24, tolerance jen vnitřní 0,140 proti 0,15; ostatní sedí na dvě místa). Věta včerejšího README o tom, co rozdíl nese, platí jen pro hnízdo s počtem přes celou položku.

## Krok vynechání: popis

`describe_run.txt` (první tabulka `summary` je všechno na jedné straně). Řez podle řady, značka `drawn`, krok = vynechat každé `o` vnitřního kusu, při každém slově (`o always`). Zisk = součet s krokem minus bez kroku na témže kole; v závorce nad kolika z 20 losů stojí nakreslené kolo.

| text | šířka paprsku | bez kroku | s krokem | zisk | zisk `matched` | zisk `slip` | `-edy` s krokem | `matched` | `slip` | hranice posunuté |
|---|---|---|---|---|---|---|---|---|---|---|
| 507 slov (56 na `-edy`) | holý | 62 | 56 | −6 | −2,4 (0) | −2,0 (0) | 6 | 6,0 (9) | 6,1 (11) | 6,8 (3) |
| | hnízdo 7. 12. | 97 | 81 | −16 | −7,8 (0) | −7,2 (0) | 11 | 13,4 (2) | 12,8 (2) | 11,6 (4) |
| | hnízdo, jeden znak | 91 | 79 | −12 | −7,7 (0) | −6,8 (2) | 9 | 10,6 (3) | 9,7 (5) | 9,4 (3) |
| | tolerance | 82 | 71 | −11 | −6,5 (3) | −6,3 (0) | 7 | 9,2 (3) | 8,4 (5) | 6,7 (10) |
| ruka 2 (1 071 na `-edy`) | holý | 615 | 653 | +38 | +27,0 (13) | +37,4 (10) | 138 | 89,3 (18) | 89,9 (20) | 133,8 (12) |
| | hnízdo 7. 12. | 1 007 | 1 081 | +74 | +52,9 (14) | +51,3 (14) | 239 | 165,1 (20) | 162,9 (19) | 245,8 (4) |
| | hnízdo, jeden znak | 988 | 989 | +1 | +35,5 (4) | +30,1 (2) | 163 | 149,2 (13) | 141,4 (16) | 167,0 (4) |
| | tolerance | 855 | 916 | +61 | +30,0 (17) | +25,8 (18) | 214 | 132,8 (20) | 127,0 (20) | 203,9 (18) |
| ruka 3 (828 na `-edy`) | holý | 636 | 641 | +5 | +13,6 (6) | +12,3 (6) | 62 | 40,5 (17) | 37,6 (18) | 65,3 (7) |
| | hnízdo 7. 12. | 984 | 1 005 | +21 | −0,5 (19) | −5,1 (18) | 129 | 90,0 (20) | 86,2 (19) | 129,8 (7) |
| | hnízdo, jeden znak | 934 | 923 | −11 | −10,3 (9) | −14,9 (14) | 98 | 70,0 (20) | 66,0 (20) | 93,0 (17) |
| | tolerance | 839 | 848 | +9 | −4,8 (18) | −4,7 (17) | 119 | 60,2 (20) | 56,9 (20) | 109,2 (20) |

Ostatní varianty toho, co se vynechá (507 slov, hnízdo ze 7. 12.; bez kroku 97): `under` vždy 87, `first` vždy 72, `beak` vždy 97, `row` vždy 101 (zisk +4 proti +1,4 na `matched`, nad 18 z 20; slova na `-edy` 6 proti 3,4). Žádná nepíše `-edy` z `-eody`: `under` a `first` slova ubírají, `beak` a `row` skoro nic nemění.

Druhý tvar (řez podle znaku pod paprskem, I290), tolerance: ruka 2 s krokem 123 slov na `-edy` proti 160,2 na `matched`, ruka 3 88 proti 110,1. Přebytek na `-edy` má jen řez podle řady.

### Odpovědi na otázky zadání

**1. Napíše natočení `qokeody` s krokem i `qokedy` / `qokeedy` a další?** `show_standing_run.txt`. S tolerancí je jediné natočení, které píše `qokeody` nebo `qokeeody`, 65 (značka na `y` čtvrté čtvrtiny), a píše obě z jednoho paprsku, bez kroku i s krokem:

```
turn 65 (dial on y q4): qokeody qokeeody | qokedy qokeedy
  qokeody   @54  r q4 | r1:qokar r3:daiin r4:oteeody | qok<qokar + eody<oteeody r4  | o kept
  qokeeody  @54  r q4 | r1:qokar r3:daiin r4:oteeody | qok<qokar + eeody<oteeody r4 | o kept
  qokedy    @54  r q4 | r1:qokar r3:daiin r4:oteeody | qok<qokar + eody<oteeody r4  | o out
  qokeedy   @54  r q4 | r1:qokar r3:daiin r4:oteeody | qok<qokar + eeody<oteeody r4 | o out
```

`chedy`, `okedy`, `otedy` nenapíše s krokem žádné natočení (`ch-` na prstenci 1 není; `ok` a `ot` nad `oteeody` nikdy neleží). `shedy` píšou natočení 6 až 8 i bez kroku (`she|r` + `oteeo|dy`, v kusu `dy` žádné `o` není); s krokem ho z `sheody` udělají ještě natočení 2, 9 a 30. Kolik slov na `-edy` přibude: tabulka výš. Co ten počet nese (`show_excess_run.txt`, tolerance, krok vždy, slova psaná nejlepším natočením svého úseku; nuly po 5 losech):

| slovo | ruka 2: v textu | nakreslené kolo | `matched` | `slip` | ruka 3: v textu | nakreslené kolo | `matched` | `slip` |
|---|---|---|---|---|---|---|---|---|
| `qokedy` | 103 | 64 | 0,0 | 0,0 | 40 | 20 | 0,0 | 0,0 |
| `qokeedy` | 103 | 57 | 0,0 | 0,0 | 80 | 43 | 0,0 | 0,0 |
| `shedy` | 148 | 89 | 115,8 | 121,2 | 72 | 54 | 42,4 | 42,4 |
| `sheedy` | 29 | 0 | 8,0 | 5,4 | 10 | 0 | 3,0 | 2,6 |
| `okedy` | 20 | 0 | 5,0 | 5,2 | 22 | 0 | 9,2 | 13,2 |
| `okeedy` | 24 | 0 | 2,4 | 4,8 | 24 | 0 | 5,6 | 7,2 |
| `otedy` | 29 | 0 | | | 38 | 0 | 2,2 | 0,6 |
| všechna na `-edy` | 1 071 | 214 | 134,0 | 140,4 | 828 | 119 | 64,8 | 68,4 |

Natočení 65 si v ruce 2 bere 16 odstavců z 62, v ruce 3 14 ze 157. Na 507 slovech je `qokedy` jednou a `qokeedy` dvakrát, proto tam přebytek není.

**2. Liší se úseky `-eody` od sousedů `-edy` jen krokem při stejném natočení?** Ne. Krok jako nastavení úseku (`o section`: úsek celý vynechává, nebo ne), tolerance, 507 slov: 83 slov proti 82 bez kroku; krok si vezmou 2 úseky z 20 (`f57r.6–11` a blok `fary`) a ani jeden tím nenapíše slovo, jehož kus má `o`. Dvojice sousedů při jednom společném natočení (17 dvojic, součet): každý svoje 142, společně 122, cena 20; na `matched` cena 15,7 (nakreslené kolo levnější jen proti 1 z 20), při posunutých hranicích 18,6 (proti 4 z 20). S hnízdem ze 7. 12.: 172 a 153, cena 19 proti 16,1 a 17,2. Na místě:

```
f57r.1-5 | f57r.6-11: own best 4 + 5, at one turn 8 (turns 7,8,19,30,65)
    f57r.1-5   -eody 13 -edy  0 | own best turns 8,30,65 (copies)      | at turn 7: copies, writes 3: dy shey daiin
    f57r.6-11  -eody  0 -edy 11 | own best turns 7,19,20,21            | at turn 7: leaves out, writes 5: dy dal sar al daiin
f66r.52-53 sals | f66r.54-56 qor: own best 2 + 4, at one turn 5 (turns 8,65)
```

Blok `qor` má jediné nejlepší natočení 65 (`qokeeody`×2, `qokeody`×2). Při témže natočení napíše sousední blok `rary` s krokem jen `qokeedy` (`show_lines_run.txt`, část B), `sals` nic na `-edy`, `f57r.6–11` (11 slov na `-edy`) nic na `-edy`.

**3. Dá se `o` předpovědět z toho, co leží na paprsku?** Ne. Slovo po slovu při natočení 65 (`show_lines_run.txt`):

| řádek | slovo | místo řady | prstenec 1 | prstenec 3 | prstenec 4 | kusy | v textu | pravidlo podle stavu |
|---|---|---|---|---|---|---|---|---|
| `f66r.54` | `qokeeody` | `r` q4 | `qokar` | `daiin` | `oteeody` | `qok` + `eeody` | `o` je | stejný stav |
| `f66r.54` | `qokeody` (2×) | `r` q4 | `qokar` | `daiin` | `oteeody` | `qok` + `eody` | `o` je | stejný stav |
| `f66r.51` | `qokeedy` | `r` q4 | `qokar` | `daiin` | `oteeody` | `qok` + `eeody` bez `o` | `o` není | stejný stav |
| `f57r.3` | `qokeeody`, `qokeody` | `r` q4 | `qokar` | `daiin` | `oteeody` | `qok` + `eeody` / `eody` | `o` je | stejný stav |
| `f66r.51` | `okedy` (2×), `f66r.54` `okedy` | | | | | nenapíše | `o` není | |
| `f66r.55` | `ykeeody okeody chekeody` | | | | | nenapíše | `o` je | |
| `f57r.3–4` | `okeody cheody cheeody qoteeody okeeody chteody` | | | | | nenapíše | `o` je | |
| `f57r.6` | `tcheodal okchdy kedaiin` … | | | | | nenapíše | | |

Všechna čtyři slova rodiny píše jeden paprsek při jednom natočení, v prstencích 1, 3 a 4 na něm leží pokaždé totéž; pravidlo „něco leží v prstenci X → vynech“ proto dá všem čtyřem stejnou odpověď. Aby pravidlo podle stavu psalo obojí, musel by úsek `-edy` stát jinak, a jiné natočení `qok` nad `oteeody` nemá. V číslech (`show_state_run.txt`, slova na `-edy` / `-eody`, která natočení jejich úseku napíše): ruka 2, paprsek na položce prstence 1 / 3 / 4: `o` ponecháno 45 / 38 / 45, `o` vynecháno 170 / 170 / 169; v mezeře 0 / 7 / 0 a 0 / 7 / 2. Žádný řádek není jednostranný. Pravidla podle stavu na 507 slovech (hnízdo 7. 12.): `on3` 93 slov (bez kroku 97), `-edy` 11 a `-eody` 6 proti 12,7 a 6,5 na `matched`; `off3` 97, `-edy` 8 a `-eody` 2 proti 9,9 a 7,1.

**4. Kolik stojí volnost.** Krok napíše víc slov i na rozdaném kole. Každé kolo si vezme své nejlepší pravidlo ze všech 82 (oba tvary, všechno co / kdy), značka `drawn`:

| text | šířka paprsku | nakreslené: bez kroku → s krokem | zisk | `matched`: zisk průměr / nejvýš | nad | `slip` | nad |
|---|---|---|---|---|---|---|---|
| 507 slov | holý | 62 → 63 | +1 | +2,4 / +5 | 0 | +2,8 | 0 |
| | hnízdo 7. 12. | 97 → 101 | +4 | +7,2 / +13 | 1 | +7,5 | 1 |
| | tolerance | 85 → 88 | +3 | +3,8 / +7 | 4 | +3,8 | 3 |
| ruka 2 | holý | 615 → 658 | +43 | +39,3 / +108 | 11 | +45,2 | 9 |
| | hnízdo 7. 12. | 1 007 → 1 103 | +96 | +86,3 / +131 | 10 | +75,5 | 16 |
| | tolerance | 924 → 985 | +61 | +61,8 / +102 | 12 | +64,8 | 9 |
| ruka 3 | holý | 636 → 663 | +27 | +27,9 / +51 | 9 | +28,2 | 7 |
| | hnízdo 7. 12. | 984 → 1 042 | +58 | +48,5 / +79 | 15 | +42,0 | 18 |
| | tolerance | 983 → 1 023 | +40 | +56,9 / +100 | 1 | +53,1 | 5 |

Jakmile si každé kolo smí vybrat pravidlo, zisk nakresleného kola od rozdaných rozeznat nejde. Přebytek z první tabulky je přebytek jednoho pravidla (`o` vždy, řez podle řady) na jednom slovním páru.

## Dva ukazatele

`pointers_run.txt`, `two_pointers.py`. Vnější kmen a vnitřní kus nemusí ležet na témže paprsku: první ukazatel chodí po obvodu a bere kmen (hlavu položky prstence 1 na svém paprsku, nebo znak řady), druhý je úzké okno a pod ním stojí vnitřní disk natočený jednou na úsek. Dvě podoby.

**Okno po místech řady** (1 až 5 míst u počátku řady, místo 0; natočení vnitřního disku = nastavení úseku; místo v okně = druhé písmeno; řez podle řady). Ruka 2, tolerance:

| šířka okna | krok | nakreslené kolo | `-edy` | `matched` průměr / nejvýš | nad | `slip` | nad | hranice posunuté | nad |
|---|---|---|---|---|---|---|---|---|---|
| 1 | bez | 744 | 10 | 615,1 / 719 | 20 | 607,8 | 20 | 742,8 | 12 |
| 1 | vždy | 783 | 152 | 626,2 / 733 | 20 | 615,6 | 20 | 781,3 | 10 |
| 1 | nastavení úseku | 791 | 147 | 639,5 / 735 | 20 | 629,7 | 20 | 788,2 | 13 |
| 3 | nastavení úseku | 963 | 276 | 767,0 / 922 | 20 | 760,6 | 20 | 956,2 | 18 |
| 5 | nastavení úseku | 1 045 | 207 | 855,1 / 990 | 20 | 885,4 | 20 | 1 034,3 | 18 |

507 slov: okno 1 bez kroku 68 proti 58,2 (nad 20 z 20), hranice posunuté 68,2; okno 5 s nastavením úseku 90 proti 75,8 (19), hranice 88,0. Ruka 3: okno 1 bez kroku 722 proti 653,6 (18), hranice 713,8.

Nakreslené kolo tu stojí nad rozdanými o pětinu, i bez kroku. Hranice úseků dělají málo a ne všude stejně: ruka 2 při šířce 1 nic (744 proti 742,8, nad 12 z 20), ale ruka 2 při šířce 5 bez kroku 978 proti 968,3 (nad 20 z 20) a ruka 3 při šířce 1 bez kroku 722 proti 713,8 (nad 20 z 20); z 30 řádků rukou 2 a 3 (šířka × krok, tolerance) stojí nad všemi 20 posunutími tyhle dva, rozdíl je kolem 1 % slov. Rozdíl proti rozdaným kolům je v kmenech (`stems_run.txt`): řez podle řady dá na nakresleném kole 25 různých kmenů (s tolerancí 27) a mezi nimi `q`, `qo`, `qok` (nad `qokar` leží tři znaky řady, `l d r` čtvrté čtvrtiny) a `sh`, `she`; na 20 kolech `matched` je kmen `qok` na jednom a `she` na třech (`slip` stejně, `ring` na jednom a na pěti). V ruce 2 začíná `qok` 706 slov ze 4 481. Je to tedy zase jedna položka: `qokar` leží tak, že ji počet na řadě řeže za `qok`.

Jednoznačnost čtení zpět (podíl slov tabulky jednoho natočení, která napíše víc dvojic písmeno prvního ukazatele × místo v okně): řez podle řady 0,27 (okno 1) až 0,39 (okno 5), s tolerancí 0,56 až 0,82; řez podle znaku 0,07 až 0,15 a 0,59 až 0,80; znak řady + konec 0,00 až 0,14 a 0,00 až 0,60. S tolerancí čtenář druhé písmeno většinou nepozná.

Pozor na kotvu okna: na místě 0 řez podle řady z `oteeody` vydá jen `ody`, nikdy `eody` (jiný počet znaků řady nad položkou než ve čtvrté čtvrtině), takže okno o jednom místě tam `-eody` nenapíše. Kotva je osa, která změřená není.

**Okno po položkách** (čtenářčino znění: 1 až 5 sousedních položek prstence 3 nebo 4, začátek okna = nastavení úseku, řez položky volný, kmen jakákoli hlava položky prstence 1). Bez paprsků. Na prstenci 4 leží dlouhé položky opravdu vedle sebe: `… d as teodar otodal sheky oteeody x s l` (nad místy řady 42 až 46, 48 až 52, 54 až 56, 59 až 61).

| text | šířka | krok | nakreslené kolo | `-edy` | `-eody` | `matched` | nad | `ring` | nad | hranice posunuté | nad |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 507 slov | 1 | bez | 87 | 7 | 25 | 87,0 | 0 | 87,0 | 0 | 86,3 | 12 |
| | 1 | nastavení úseku | 94 | 17 | 25 | 94,0 | 0 | 94,0 | 0 | 89,6 | 19 |
| | 3 | nastavení úseku | 123 | 16 | 24 | 131,2 | 0 | 126,2 | 6 | 119,0 | 17 |
| ruka 2 | 1 | bez | 718 | 86 | | 718,0 | 0 | 718,0 | 0 | 715,0 | 13 |
| | 1 | vždy | 906 | 496 | | 906,0 | 0 | 906,0 | 0 | 906,4 | 10 |
| | 3 | nastavení úseku | 1 420 | 403 | | 1 612,5 | 4 | 1 421,8 | 10 | 1 418,3 | 12 |
| ruka 3 | 1 | nastavení úseku | 975 | 232 | 13 | 975,0 | 0 | 975,0 | 0 | 979,7 | 6 |
| | 3 | nastavení úseku | 1 503 | 194 | 7 | 1 614,6 | 5 | 1 481,2 | 13 | 1 497,2 | 12 |

Okno o jedné položce je na každém kole stejné (položky jsou tytéž, geometrie v tom není), takže nuly kol neříkají nic; s krokem píše skoro polovinu slov na `-edy` ruky 2 (496 z 1 071), ale to je jen „slovo jde složit z hlavy a konce `oteeody` bez `o`“. Širší okno je na nakresleném kole **horší** než na rozdaných (ruka 2, šířka 3: 1 420 proti 1 612,5): sousedé `oteeody` na prstenci 4 (`sheky`, `x`) přidají míň než náhodní sousedé. Že dlouhé konce leží na prstenci 4 pohromadě, postupu nepomáhá. Jednoznačnost: 0,02 (šířka 1) až 0,12 (šířka 5), čtenář by dvojici poznal, ale tabulka má 238 až 1 094 slov na nastavení.

Jediné, kde hranice úseků něco dělají, je krok jako nastavení úseku na 507 slovech: 94 proti 89,6 (nad 19 z 20), okno 4: 137 proti 132,5 (20 z 20). To je známé shlukování `-eody` / `-edy` po úsecích (I417), ne nová vazba. Na místě (okno 3 položek): `f57r.1–5` okno `otodal sheky oteeody`, `o` ponecháno, 9 slov, z toho 7 na `-eody`; `f57r.6–11` totéž okno, `o` vynecháno, 9 slov, 5 na `-edy`; `f66r.50–51` totéž okno, `o` vynecháno, 6 slov, 4 na `-edy`; blok `qor` totéž okno, `o` ponecháno, 8 slov, 5 na `-eody`. Okno je ale u 12 úseků z 20 stejné, nastavením úseku tedy není okno, jen krok.

**Lavice jako přepínač.** Slovo s lavicí (`cth ckh cph cfh`) se čte bez ní (`shckheody` jako `sheody`). Ruka 2, okno po místech, tolerance, šířka 1 (209 slov s lavicí):

| co lavice dělá | slov | z toho s lavicí | značky jinde: slov průměr / nejvýš | nad | s lavicí průměr | nad |
|---|---|---|---|---|---|---|
| nic (krok nastavení úseku) | 856 | 67 | 856,0 | | 38,6 | 20 |
| přepne krok a zůstane | 807 | 68 | 814,8 / 818 | 0 | 36,6 | 20 |
| slovo s lavicí vezme druhé nastavení | 851 | 62 | 849,6 / 856 | 12 | 32,3 | 20 |
| nové natočení od lavice | 983 | 69 | 998,5 / 1 015 | 0 | 54,4 | 20 |

Slova s lavicí čtená bez ní jdou napsat častěji než jiná slova (67 proti 38,6), a to v každém řádku včetně „nic“; přepínač k tomu nepřidá nic: přepnutí kroku slova ubírá (807 a 851 proti 856), nové natočení od lavice dá míň než nové natočení od náhodného slova (983 proti 998,5). Ruka 3 a okno po položkách stejně (ruka 2, položky, šířka 1: 980 / 891 / 976 / 1 100 proti 1 115,0). Na středu `f66r` (okno 5 položek): blok `fary`, `o` ponecháno: `shedy[KO] … shckheody*[K] dal shedy[KO]`. `shedy` vedle `shckheody` přepnutí kroku nepotřebuje: `shedy` je `she` + `dy` a v kusu `dy` žádné `o` není, takže ho píše obojí nastavení.

## Čtečka

Nepostavená. Zadání ji váže na to, že vázaný postup píše zřetelně víc než nuly. Okno po místech nad nulami kol stojí, ale (a) celý rozdíl je kmen `qok` (jedna položka, na 1 z 20 rozdaných kol), (b) proti posunutým hranicím nestojí, takže natočení po úseku, které by čtečka hledala, v textu vidět není, (c) píše 17 až 23 % slov a s tolerancí je 56 až 82 % slov tabulky dvojznačných; jednoznačně čitelný podíl vychází pod rozsahem (5 až 16 % slov), na kterém včerejší čtečka zasazenou latinu nenašla. Sonda síly pro tenhle šifrovač puštěná není, je to odhad z včerejška, ne měření.

## Kde se to láme

- **Krok píše jen to, co už psal jeden paprsek.** `-edy` z `-eody` vynecháním vyjde tam, kde stojí `-eody`: nad `oteeody`, a nad ním leží jediný kmen, `qok`. `shedy` (148 v ruce 2) krok nepotřebuje a s krokem ho nakreslené kolo píše míň než rozdaná (89 proti 115,8). `chedy` (128), `okedy`, `otedy`, `okeedy`, `sheedy` nenapíše: `ch-` na prstenci 1 není, `ok` a `ot` nad `oteeody` neleží a `shee` jako hlava nevznikne.
- **V `f57r.1–5` má `-eody` sedm různých kmenů** (`sheody qokeeody qokeody okeody cheody qoteeody chteody`) a jeden paprsek z nich napíše dva. Dva ukazatele ten zlom obejdou jen za cenu, že kmen už nic neváže, a pak nakreslené kolo od rozdaného odliší zase jen `qok`.
- **Úsek jako jednotka natočení skoro vidět není** v žádné z podob (jeden paprsek, okno po místech, okno po položkách bez kroku): posunuté hranice dají totéž nebo o málo míň (nejvíc okno po místech, ruka 2 šířka 5: 978 proti 968,3; ruka 3 šířka 1: 722 proti 713,8, obojí nad 20 z 20). Úsek je vidět jen v tom, jestli slova mají `o`.
- **Tolerance stojí jednoznačnost.** Obě slova `f66r.54` z jednoho paprsku dá až tolerance ± půl místa, a s ní je 40 % slov tabulky dvojznačných (holý paprsek 8 %).

## Co z toho plyne (hypotézy stavitelky, neměřeno)

> ?? `qokar` je jediná položka kola na `q` a leží přesně tak, že ji počet na řadě řeže za `q`, `qo` i `qok` (nad ní tři znaky řady `l d r`) a pod jejím `r` stojí při jednom natočení `oteeody`; rozdané kolo to má jednou z dvaceti. Jestli to není náhoda, pak `qok-` není kmen jako ostatní, ale jedno pevné místo kola: slova `qok…` by se psala vždy z téhož paprsku (`r` čtvrté čtvrtiny) a měnilo by se jen to, co pod ním stojí na vnitřním disku. Předpověď, kterou jde zkusit na místě: konce slov na `qok-` (`-eedy`, `-edy`, `-ain`, `-aiin`, `-al`, `-ar`, `-eey`, `-y`) by měly být konce položek prstenců 3 a 4, které se pod `r` čtvrté čtvrtiny dostanou natočením, v pořadí, v jakém na disku leží; a slova na `ok-` a `ot-`, která mají tytéž konce, by k nim musela mít vlastní pevné místo, které kolo jako položku nemá (`ok` je hlava `okal` a `okees`, `ot` jen `otey`).

> ?? `-edy` a `-eody` se neliší krokem opisu, ale tím, co se opisuje: `e d y` v žádné položce není a vynechání `o` píše jen `qok-` slova. Zbývá, že `-edy` je složené ze dvou kusů se švem mezi `e` a `dy` (`she|dy`, `oke|dy`, `ote|dy`: hlava končící na `e` + `dy` z `oteeody`), kdežto `-eody` je jeden kus `eody` z `oteeody`. Rozdíl mezi režimy by pak byl v tom, kde stojí šev (před `e`, nebo za ním), ne v `o`.

**Soubory:** `stems_run.txt` (kmeny řezu podle řady na nakresleném a rozdaných kolech, slova na `q-`, `qo-`, `qok-`, `sh-`, `she-`), `ambiguity_run.txt` (dvojznačná slova tabulky po šířkách paprsku), `sums_run.txt` (součty bez kroku: průměr nuly, nejvyšší los, nad kolika z 20; z `sums.npz`), všechny tři z `skip_extra.py`; `describe_run.txt` (souhrn, pravidla, cena volnosti, dvojice sousedů, přepnutí, úseky), `show_standing_run.txt` (natočení `qokeody` s krokem), `show_lines_run.txt` (řádky slovo po slovu, A vlastní natočení úseku, B natočení 65), `show_excess_run.txt` (která slova na `-edy` nesou rozdíl), `show_state_run.txt` (stav kola × `o`), `pointers_run.txt` (dva ukazatele, okna, jednoznačnost, lavice). Součty `sums.npz` (11 MB) v gitu nejsou, vyrobí je `skip_measure.py` (~25 min).
