# 2026-12-07 anchor_shift_reader

```toml
jmeno = "anchor_shift_reader"
datum = 2026-12-07
co = "Čtečka kotva a posun: každé slovo nese jedno písmeno, kmen N4 říká místo na řadě sedmnácti, úprava posun od něj, písmeno = abeceda[(pos(kmen) + delta(úprava)) mod 17]; žádné slovo se nezahazuje. Kotva volná (místo hledané pro každý kmen) nebo daná řadou prstence 2 kola f57v"
otazka = "Dá se souvislý úsek jedné ruky přečíst jako jazyk, když slovo nese písmeno na místě (pos(kmen) + delta(úprava)) mod 17 a pořadí abecedy na řadě je neznámé?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložených stránkách; vedle vlastní `order` čtečky a podíl nepřečtených slov"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním klíče a vlastním během řešiče: `line` (slova uvnitř řádku v novém pořadí, okrajová na místě), `adjust` (úpravy rozdané mezi slova téhož kmene na stránce), u kotvy z kola navíc `r2_order` (17 míst řady v náhodném pořadí před součtem); `all` (celý text zamíchaný) jen vedle"
kontrola = "sonda síly a brána se zasazeným textem před rukopisem: latina psaná týmž pravidlem na tvar rukopisu. Kotva z kola: plant přečten na 12, 6 i 3 stranách (59 z 60 buněk), na f57r + f66r ne. Volná kotva: C nad všemi losy v 16 z 16 buněk na 12 stranách, E jen někde; obě ruce projdou jen na ose `sum near`"
skript = "workbench/b0/2026-12-07_kotva/anchor_run.py (společné anchor_common.py; ukázka anchor_show.py, strop anchor_ceiling.py, díly pro pool anchor_pool.py); komponenta scripts/box/battery/additive_key.py"
commit = "viz git log"
verdikt = "ne (12, 6 a 3 strany ruky 2 a ruky 3; kotva z kola ve třech pravidlech i volná kotva na ose `sum near`; latina, na užším výběru italština, okcitánština, středohornoněmčina): žádný z 31 pohledů, které brána poznala, nečte. f57r + f66r nerozhodnuto (brána tam neprošla), vedlejší pravidlo tam nestojí"
vysledek = "rukopis: C nad všemi 20 losy všech nul v 0 z 80 buněk, C i E v 0 z 80; ani slabší čtení (jen C) nestojí v žádném ze 41 pohledů. Planty kotvy z kola mají C −3,15 až −3,92 a E 0,52 až 0,82, rukopis C −4,14 až −5,05 a E 0,21 až 0,57, uprostřed svých nul"
fakta = ["I422"]
soubory = ["registration.json", "plant.jsonl", "manuscript.jsonl", "gate_run.txt", "manuscript_run.txt", "verdict_run.txt", "profiles_run.txt", "ceiling_run.txt", "show_hand2_sum_near_tall_run.txt", "show_f66r_sum_near_tall_run.txt", "plant_sum_doubled_e.jsonl"]
data_v_gitu = true
vyplneno = "stavitelka (větev kotva_1207), 7. 12. 2026"
```

**Odkud zadání.** Hypotéza vnější čtenářky; RemoteFox dal 7. 12. slovo ji zkusit, není to jeho věta. Navazuje na `2026-12-05_homofon_reader` (I419): tam měla každá dvojice (kmen, úprava) volné písmeno a 41 až 59 % slov se zahazovalo. Sčítací klíč je její zvláštní případ s málo parametry, takže čte každé slovo, jehož kmen i úprava se v učení vyskytly. Před registrací přibyla na návrh vnější čtenářky pevná kotva z kola, nula `r2_order`, čisté složky součtu a vedlejší pravidlo pro f57r + f66r.

**Výsledek:** ne. Rukopis nestojí nad nulami v žádné z 80 buněk (C nad všemi 20 losy všech nul: 0; počet losů pod textem má medián 8 až 17 z 20), přitom planty téhož tvaru čtečka s kotvou z kola vrací z 0,79 až 1,00 písmen a brána je pozná. Podíl nepřečtených slov je malý, jak měl být: 0 až 2,5 % s kotvou z kola (7,5 % u ruky 3, když se kmen bez znaku řady nečte), 13 až 20 % s volnou kotvou.

**Meze:** jeden klíč na 12 stran (klíč, který se mění po stránce, tahle čtečka nevidí); kmen N4 a úprava podle `stem_common`; první čtení slova z `box.sources`; volná kotva má slabé hledání (strop níž) a na obou rukou projde bránou jen na jedné ose; f57r + f66r nerozhodnuto; jedno semínko na buňku.

## Jak se čte

- **Text** z `box.sources`, první čtení slova. Ruka 2 f75r až f80v (4 481 slov), ruka 3 f103r až f108v (5 589 slov), stejných 12 + 12 stran jako I419; krátké úseky jsou prvních 6 a 3 strany a f57r + f66r (376 slov; klíč se učí na f66r, čte se f57r).
- **Dělení** po stránkách střídavě: 1., 3., … učení, 2., 4., … odložená část. Odložené slovo se čte, když se všechny jeho parametry v učení vyskytly; jinak je nepřečtené (pro baterii skluz, který přeruší běh písmen).
- **Osy.** `delta`: `whole` (jeden posun na celou úpravu) / `sum` (posun = předpona + počet `e` + konec). `reach`: `free` (posun kterýkoli ze 17) / `near` (celý posun −3 až 3, každá ze tří složek −1 až 1). `merge`: se sjednocením `e o d y` → `e d y` / bez. `anchor`: `free` (pos hledané pro každý kmen, obálka „libovolná kotva“) / `tall`, `first`, `last` (pos dané místem znaku kmene na řadě prstence 2 z `box.sources.wheel.row`: `o l d r v x k m f/p 169v t s 170 171 y e 172`; první vysoký znak kmene, jinak první znak kmene, který na řadě je / první takový / poslední takový). `bare`: kmen bez znaku řady (`ain`, `ar`, `al`, `chal` …; 2,8 % slov ruky 2, 7,3 % ruky 3) má jedno společné hledané místo / je nepřečtený.
- **Složky součtu jsou čisté.** První podoba osy `sum` brala běhy `e` a konec i s jeho `e` (`qokeedy` = `qo/e2/eedy`), takže `e` počítala dvakrát. Před registrací nahrazeno složkami `box.battery.edit_digits` (předpona, počet `e` nejvýš 3, konec bez `e`); řádky staré podoby jsou odložené v `plant_sum_doubled_e.jsonl` a nic na nich nestojí.
- **Hledání** (`box.battery.additive_key`): stejné skóre jako `many_to_one` (trigram jazyka + kanál homofonů). Pořadí abecedy na řadě se hledá s hodnotami (tah = prohození dvou míst): skóre je jazykový model nad písmeny, takže nějaké pořadí hledání držet musí, a s omezeným dosahem je pořadí součást hypotézy, kterou přeznačení hotového čtení nevrátí. Řešič baterie pak 17 písmen stejně přeznačí volně. Tři stupně: volný klíč mnoho-na-1 nad všemi třídami, proložení sčítacího klíče na jeho písmena (C, 10 000 startů, třikrát), stoupání na plném skóre s kopanci. Žíhání sčítacího klíče z náhodného startu zasazený klíč nenajde.
- **Konec je baterie:** odložená písmena jako `decrypt.Reading` (úsek = stránka, přečtené slovo jedno místo, nepřečtené skluz), `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Plant** (`anchor_common.planted`): latina psaná týmž pravidlem na tvar rukopisu, písmeno na slovo. Třídy jsou dvojice (kmen, úprava) úseku s četnostmi; klíč téhož druhu (hodnoty v dosahu, kotva z kola daná) se proloží tak, aby součty četností tříd na písmeno seděly na jazyk. Tři knoflíky (opakované písmeno píše táž třída, prst zůstane na kmeni, slovo dvakrát) se nastaví na podíly stejných sousedů rukopisu. Bez chyb písaře; vedle podoba s 5 % lokálních chyb.

Jak moc se plant liší od rukopisu (`profiles_run.txt`; rukopis / plant, 12 stran):

| | tříd | entropie tříd | entropie kmenů | entropie úprav | stejná třída vedle | stejný kmen vedle | nepřečteno | odchylka součtů na písmeno |
|---|---|---|---|---|---|---|---|---|
| ruka 2, volná kotva `whole free` | 1 120 / 803 | 8,39 / 8,11 | 7,00 / 6,80 | 4,46 / 4,43 | 0,012 / 0,013 | 0,036 / 0,037 | 0,138 / 0,092 | 0,001 |
| ruka 3, volná kotva `whole free` | 1 907 / 1 380 | 9,44 / 9,15 | 8,06 / 7,81 | 4,87 / 4,84 | 0,010 / 0,008 | 0,031 / 0,026 | 0,202 / 0,141 | 0,001 |
| ruka 2, `sum near` kotva `tall` | 1 120 / 811 | 8,39 / 8,16 | 7,00 / 6,84 | 4,46 / 4,39 | 0,012 / 0,014 | 0,036 / 0,036 | 0,000 / 0,000 | 0,066 |
| ruka 3, `sum near` kotva `tall` | 1 907 / 1 381 | 9,44 / 9,18 | 8,06 / 7,87 | 4,87 / 4,84 | 0,010 / 0,011 | 0,031 / 0,033 | 0,000 / 0,000 | 0,072 |

Plant má méně tříd (vzácné dvojice se losují s vracením) a o 0,2 až 0,3 bitu nižší entropii; s kotvou z kola a úzkým dosahem součty na písmeno nesedí o 7 % slov (klíč některá písmena píše málo).

> ?? Nález o rukopisu, vedlejší: knoflík „prst zůstane na kmeni“ vyšel na 12 stranách 0,004 až 0,254 (`profiles_run.txt`). Sousední slova mají stejný kmen N4 jen ve 3,6 % (ruka 2) a 3,1 % (ruka 3); zasazený text s četnostmi kmenů rukopisu má 2,9 až 4,4 % a 2,6 až 4,1 %, tedy stejně. Srovnání se samotnými četnostmi kmenů (zamíchaný text) tu spočítané není. Představa, že písař drží prst na kmeni a mění jen úpravu, na úrovni kmene N4 v těchto dvou úsecích oporu nemá.

## Sonda síly a brána

`plant.jsonl`, `gate_run.txt`. Písmen zpět = podíl přečtených odložených slov přečtených jako písmeno plantu.

| kotva | délka | písmen zpět | nepřečteno (plant) | C nad všemi losy | přečteno (C i E) |
|---|---|---|---|---|---|
| volná | 12 stran | ruka 2 0,55 až 0,76; ruka 3 0,38 až 0,63 | 8 až 15 % | 16 z 16 | ruka 2 5 z 8, ruka 3 3 z 8; obě ruce jen `sum near` a `sum near merge` |
| volná | 6 a 3 strany | 0,24 až 0,59 | 8 až 21 % | 4 z 8 | 0 z 8 |
| z kola | 12 stran | 0,79 až 1,00 | 0 až 1 % (`bare unread` 2,5 a 7,5 %) | 29 z 30 | 29 z 30 (ne: `whole free` kotva `last`, ruka 2, C nad 19 losy `r2_order`) |
| z kola | 6 a 3 strany | 0,78 až 1,00 | 0 až 2,5 % | 24 z 24 | 24 z 24 |
| z kola | f57r + f66r | `sum near` `tall` a `last` 1,00; ostatní 0,21 až 0,48 | 0 až 8 % | 0 z 6 | 0 z 6 |

- **Volná kotva má málo síly.** C stojí nad nulami vždy (z 2,6 až 11 v σ nul), E prochází nebo neprochází o jeden dva losy. Strop (`ceiling_run.txt`): s pravými posuny a abecedou se kmeny vyžíhají na 0,81 až 0,90 písmen; hledání čtečky končí na 0,47 až 0,73 a se skóre pod povodím pravdy (−7,37 proti −7,13 bitu na slovo). Těžký je malý vnější prostor (posuny + pořadí abecedy); víc startů, teplé dožíhání, vážené kopance, střídání bloků ani vnější hladové hledání ho nepřekonaly.
- **Kotva z kola sílu má**, i na 3 stranách (1 303 a 1 434 slov), kde I419 ani volná kotva nevidí nic. Nula `r2_order` plant od přeházené řady odliší (C plantu −3,15, nuly −3,7 až −4,5).
- **f57r + f66r:** čtečka na ose `sum near` vrátí všech 87 písmen, ale řešič baterie na 87 písmenech sílu rozmaže (C nad 14 až 18 losy). Pod hlavním pravidlem je úsek nerozhodnutý.
- **5 % chyb:** kotva `tall` `sum near` přečtena v obou rukou (0,98 písmen); volná `sum near` ne (ruka 3 0,33 písmen).
- **Jiné jazyky** (`sum near`): kotva `tall` italština a okcitánština přečteny v obou rukou, středohornoněmčina ne; volná kotva středohornoněmčina v obou, italština a okcitánština jen v jedné ruce.

> !! **Dvě vedlejší pravidla, registrovaná před rukopisem; verdikt na nich nestojí.** (1) „Jen C nad všemi losy všech nul“: slabší čtení pro osy, kde brána plant na E nepoznala, aby rukopis něco řekl i tam. (2) Jen pro f57r + f66r: vlastní `order` čtečky nad všemi 20 losy každé ze tří nul. Nejde přes baterii, takže průchod by znamenal „stojí za druhý běh“, ne „čte“. Plant ho pozná na osách `sum near` s kotvou `tall` a `last`; odhad falešného průchodu z losů (každý los jako text proti ostatním) je 6 z 360, tedy jeden ze 60 na buňku, víc ta míra nerozliší.

`z` je `decrypt.z_against` v σ nul (od `ef029ab7`), asi 1,41× větší než z ve FAKTA do I420; s čísly I419 se bez přepočtu nesrovnává a o ničem nerozhoduje.

## Registrace

`registration.json` (sha256 `5f9e455c…`), zapsaná po bráně a před prvním během na rukopisu, s otisky 13 souborů a čtecí vrstvy (`box.sources.fingerprint`); `anchor_run.py manuscript` a `verdict` ji ověřují a po změně souboru odmítnou. Vlastní soubor s otisky jako u I419, ne `box.control.rule.Registration`: buněk je 80 a každá má vlastní nuly. 41 pohledů (osa × jazyk × délka): 31 s prošlou bránou v každé jednotce (19 na 12 stranách, 6 na 6, 6 na 3), 8 jen pro vedlejší čtení C (volná kotva), 2 pro vedlejší pravidlo f57r + f66r.

## Rukopis

`manuscript.jsonl`, `manuscript_run.txt`, `verdict_run.txt`; 80 buněk, jednou.

**Verdikt podle registrace: ne.** Čte 0 z 31 pohledů; vedle: C stojí v 0 ze 41 pohledů; vedlejší pravidlo na f57r + f66r nestojí (`order` nad 0 až 6 z 20 losů).

Kolik z 20 losů každé nuly leží pod rukopisem (nejméně / medián / nejvíc přes osy a nuly) a z:

| kotva, úsek | C | E | nepřečteno |
|---|---|---|---|
| z kola, ruka 2, 12 stran | 0 / 14 / 20, z −2,4 až +3,8 | 0 / 13 / 20, z −2,0 až +2,6 | 0 až 2,5 % |
| z kola, ruka 3, 12 stran | 0 / 8 / 20, z −2,4 až +3,0 | 0 / 10 / 18, z −1,6 až +1,2 | 0 až 7,5 % |
| z kola, ruka 2, 6 a 3 strany | 0 / 10 a 11 / 20 | 0 / 8 a 11 / 20 | 0 až 2,2 % |
| z kola, ruka 3, 6 a 3 strany | 0 / 10 a 15 / 20 | 0 / 7 a 13 / 19 | 0 až 2,4 % |
| z kola, f57r + f66r | 3 / 4 / 9 | 0 / 1 / 2 | 1,1 a 2,3 % |
| volná, ruka 2, 12 stran | 1 / 17 / 20, z −2,0 až +2,7 | 1 / 12 / 20 | 13 až 14 % |
| volná, ruka 3, 12 stran | 3 / 9 / 17, z −0,9 až +1,1 | 1 / 9 / 20 | 20 % |

Nejslabší latinský plant na 12 stranách, který brána poznala, má nejnižší z 2,5 (C) a 2,1 (E) u kotvy z kola a 4,0 a 2,2 u volné; jednotlivé nuly rukopis občas přeskočí všemi 20 losy (C u kotvy z kola v 7 ze 174 srovnání), nikdy všechny nuly jedné buňky naráz.

- **Levnější vysvětlení napřed:** nula `all` (celý text zamíchaný, volná kotva): ruka 2 `whole free` C −4,62 proti `all` −4,66 a `line` −4,70; ruka 3 −4,72 proti −4,63 a −4,68. Co baterie vidí, dají četnosti tříd; pořadí slov nepřidá nic.
- **Ruka 2 leží při horním kraji nul, ruka 3 uprostřed**, stejně jako u I419: vlastní `order` ruky 2 stojí nad všemi losy jedné nuly v 16 ze 68 srovnání, u ruky 3 v 4 ze 68. Je to pořadí slov uvnitř řádku ruky 2, jazyk podle baterie ne.
- **Geometrie řady nepomáhá:** proti nule `r2_order` (řada přeházená) rukopis nestojí; s pravou řadou kola se nečte líp než s náhodnou.

## Ukázka na slovech

`show_hand2_sum_near_tall_run.txt` (klíč ruky 2, `sum near`, kotva `tall`), `show_f66r_sum_near_tall_run.txt` (klíč naučený na f66r). Sloupec `place` je místo na řadě (1 až 17), `key` písmeno čtečky, `solver` písmeno po přeznačení řešičem baterie, `null` klíč jednoho losu nuly `line`. Písmena jsou třídy, ne tvrzení, že `a` je a.

```
f66r.54   word      stem   adjustment  place  key  solver  null     (klíč ruky 2)
          qokeeody  keoy   qo/e2/dy        5  u    u       r
          qokeody   keoy   qo/e1/dy        7  r    i       o
          qokeody   keoy   qo/e1/dy        7  r    i       o
          qokar     kar    qo/e-/-         8  e    e       e
          sheky     sheky  -/e1/y          9  i    t       o
          qokeeody  keoy   qo/e2/dy        5  u    u       r
          okedy     ky     o/e1/edy        7  r    i       o
          kodary    kodary -/e-/y          9  i    t       r
          key: urreiuri   solver: uiietuit   null: rooeoror
```

Klíč naučený na f66r čte týž řádek jako `taaectes` (řešič `issrmirn`, nula `ssssssis`) a řádky f66r.50 až .55 jako `amtaebaac / gseseteee / apperasru / pmproutios / taaectes / tseaesno`; odložený f57r.1 až .6 jako `a.eppiapu / iatuunoacgnf / tcauepna / iupfiagpg / eir / tsfaieica` (tečka = nepřečtené `odain`: některá jeho složka se na f66r nevyskytla).

Klíč ruky 2, první řádky odložené stránky f75v a učicí f76r (čtečka | řešič | nula):

```
f75v.1   miriiupns     | ltittuori     | crorenfaa
f75v.3   lieeubunino   | nteeudurtri   | aoeensnscso
f75v.5   uniaeuutitc   | urtaeuustsi   | nsctennipiu
f76r.1   mtimntffilln  | lstlrspptnnr  | fmefsmcfeaat
f76r.2   csimueetaido  | iitlueesatci  | laicneriuisc
f76r.3   goeorimmasatn | mieiitllaiasr | mcgeoreeuiuis
```

Žvatlání `qokeeody qokeody qokeody` se čte jako `u r r`: tři slova téhož kmene jsou tři místa vedle sebe (5, 7, 7), tedy opakované písmeno, a klíč nuly píše totéž jinými písmeny (`r o o`). Pravidlo žvatlání na písmena převede, ale jazyk z nich nevznikne.

## Kde se to láme a hypotéza z místa

- Čtečka stojí na tom, že kmen je kotva a úprava posun, obojí stálé na 12 stran. Na `f66r.54` dá `qokeeody qokeody qokeody qokar sheky qokeeody` místa 5 7 7 8 9 5: úprava hýbe místem o jedno dvě, kmen `keoy` / `kar` / `sheky` skoro vůbec (kotva `tall` je u všech `k`, místo 7). Písmeno by tu nesla skoro jen úprava, a ta má v úseku entropii 4,4 až 4,9 bitu při velmi nerovném rozložení (`-/e-/-` čtvrtina slov).
- > ?? Hypotéza (moje, neměřená): jestli kmen nese místo, není to místo jednoho znaku kmene na řadě, ale položka prstence, ze které se kmen opsal (kmen jako celek, ne jeho první nebo vysoký znak). Zkouška na místě: pro `f66r.54` a `f75r.38` vzít položky prstenců, jejichž kmen N4 se shoduje s kmenem slova, a podívat se, jestli sousední slova řádku stojí na sousedních položkách téhož prstence; kdyby `keoy`, `kar`, `sheky` ležely každé jinde bez pořádku, hypotéza padá. Je to směr sondy `2026-12-04_kmen` (I-kódy tam), ne nový stroj.

## Co jsem neudělala nebo zúžila

- Kotva z kola bez sjednocení `e o d y` (osa `merge` jen u volné kotvy); `bare unread` jen na ose `sum near`.
- Krátké úseky jen s kotvou z kola a dosahem `near` (6 os) a u volné kotvy na dvou osách; na rukopisu z nich volná kotva jen `whole free` na 6 stranách (jen pro čtení C).
- Jiné jazyky a 5 % chyb jen na ose `sum near` (volná kotva a kotva `tall`); baterie (řešič a slovník) je latinská.
- V dělení f57r + f66r se klíč učí na f66r a čte se f57r; opačné dělení (klíč z f57r, 87 slov) jsem nepouštěla.
- Jedno semínko hledání na buňku, jeden plant na buňku brány. Pravidlo „nad všemi 20 losy“ má rozlišení 1 / 21.
- Volná kotva: hledání nedosáhne povodí pravého klíče (strop výš), její „ne“ je proto slabší než u kotvy z kola.

## Jak to pustit

Z `data/`; každý příkaz zpracuje díly, které v `.jsonl` ještě nejsou, a po `--minutes` skončí:

```
X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon:../workbench/b0/2026-12-07_kotva"
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py plant --set probe
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py plant --set gate
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py register --note '...'
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py manuscript
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_run.py verdict > results/2026-12-07_anchor_shift_reader/verdict_run.txt
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_show.py --unit "hand 2" --delta sum --reach near --anchor tall
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_kotva/anchor_pool.py bundle --mode gate --shards 30 --out <složka>
```

`anchor_pool.py` zabalí chybějící díly a moduly sondy do jednoho skriptu pro rychlý běh na více strojích a `collect` přilije jeho výstupy; řádek z takového běhu je na číslici stejný jako lokální (ověřeno na jednom dílu).

Testy: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/battery/test_additive_key.py -q` z kořene s `PYTHONPATH=scripts` (11) a z `data/` s cestami výš `../workbench/b0/2026-12-07_kotva/` (21). Po změně `additive_key_native.c` znovu postavit: `python -c "from box.battery import additive_key; additive_key.build()"`.

Výpočet: sonda a brána 13,8 jádro-hodiny, rukopis 11,8, odložená první podoba osy `sum` 1,7; celkem 27,3 jádro-hodiny (x86) podle časů v řádcích; k tomu ladění hledání před sondou, které v řádcích není (odhadem do 2 jádro-hodin).
