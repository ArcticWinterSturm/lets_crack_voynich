# 2026-12-04 inserted_o_across_bodies

```toml
jmeno = "inserted_o_across_bodies"
datum = 2026-12-04
co = "Na f66r je `-eody` : `-edy` na řádcích .50 až .53 0 : 9 a na .54 a .55 7 : 1 (I371). Je vložené `o` před `dy` nastavení úseku textu (jiná položka kola pod značkou, platí pro všechna slova úseku), nebo jen dávka jednoho těla psaného znovu (`qokeeody qokeody qokeody qokeeody`)? Levnější vysvětlení, které mělo padnout první: dávka jednoho těla (I413, I415 po pohledu)."
otazka = "Mají `o` před `dy` i slova JINÝCH těl poblíž slova, které ho má, častěji, než dá stránka a dávky jednotlivých těl?"
mira = "Znak: slovo končí na běh `e` + (`o`) + `dy`; má `o`, nebo nemá. Tělo: kmen N4 slova po vyjmutí toho `o` (`qokeody`, `qokeeody`, `qokedy` = `k y`). Dvojice slov se znakem, těl psaných v jednotce oběma způsoby, na jedné stránce, 1 až 10 slov od sebe; hodnota `both` = podíl dvojic, kde mají `o` obě slova („obě bez“ se nepočítá). Hlavní: dvojice RŮZNÝCH těl. Zvlášť: dvojice TÉHOŽ těla. Tabulka podle vzdálenosti a hranice mezi slovy, poklesy na hranici řádku a odstavce a rozdávání jsou z nástroje I415 (`ending_common.py`), změněná je jen shoda dvojice."
nula = "Týmž kódem, těla zůstávají na místě. Nula c (verdikt u různých těl): nic se nerozdává, pořadí `o` u slov každého těla ve stránce se otočí o náhodný počet slov toho těla; drží dávky těla a bere jen to, kde stojí dávky různých těl proti sobě. Nuly rozdáním `o` mezi slovy téhož těla ve stránce: n (jen mezi slovy s týmž tělem slova za; verdikt u téhož těla a vedle c v každé tabulce), a (bez dalšího), s (poloha v řádku a šev), sn (oba sousedé). Nula b (posunuté hranice řádků a odstavců) pro poklesy. 1 000 losů pro rukopis, 200 pro zasazené texty."
kontrola = "`box.control`, třetí registrace (rule sha256 262642e6…), před měřením rukopisu. PROŠLA, 10 z 10: zasazené texty na slovech, tělech a tvaru B rukou 2 a 3, 5 % lokálních chyb, 20 od každého. Čteno jako nastavení: volba na slovo 0, dávka těla po řádku 0, po dvou řádcích 1, po odstavci 2 z 20; nastavení po řádku, po dvou řádcích a po odstavci 20, 20 a 20 z 20, dodržené napůl 20, 20 a 20 z 20. První registrace (verdikt nad nulou n) kontrolou neprošla, druhá měla chybnou bránu velikosti; rukopis se pod nimi neměřil."
skript = "workbench/b0/2026-12-04_vlozene_o/inserted_common.py (znak, tělo, dvojice, hodnoty, nuly, zasazené texty), inserted_held.py (registrace, části běhu, brány), inserted_probe.py (sondy síly před registrací), inserted_show.py (ukázka na slovech), inserted_beside.py (popis po pohledu), test_inserted_common.py, test_inserted_held.py; z workbench/b0/2026-12-04_konec/ending_common.py tabulka, poklesy a nula posunutých hranic, z workbench/b0/2026-12-04_kmen/stem_common.py kmen, z workbench/b0/2026-12-04_fraze/phrase_common.py rozdávání, z workbench/b0/2026-11-24_meze/meze_line_unit.py `pooled`"
commit = "viz git log"
verdikt = "Podle registrace NEROZHODNUTO (NIC SE NEDRŽÍ) na hlavní variantě (B ruce 2 a 3): nastavení přes těla tam není a dávku těla míra také nevidí. Po pohledu, bez verdiktu: na f66r je to dávka jednoho těla (`k y`), přes těla nic; jediné místo v B, kde `o` nesou různá těla pohromadě, je první odstavec f57r, rubu listu s kolem."
vysledek = "B ruce 2 a 3: z 5 786 dvojic různých těl má `o` v obou slovech 52, `both` 0,00899 proti nule c 0,00906 (p 0,555) a nule n 0,00896 (p 0,534); zasazené nastavení dává 0,013 až 0,053. Dvojice téhož těla: 6 z 1 441, 0,00416 proti nule n 0,00339 (p 0,271). Poklesy na hranicích +0,44 rozptylu nuly b (p 0,561). Vedle, celé B (s rukou 5, tedy s f66r a f57r): 115 z 6 316, 0,0182 proti c 0,0151 (p 0,025), proti n 0,0180 (p 0,416); slovo NEROZHODNUTO. Po pohledu: stránky B mimo ruce 2 a 3 (9 stránek) 50 z 297 proti c 0,112 (p 0,004); f57r sama 20 z 32 (0,625 proti 0,334, p 0,010); f66r sama 3 z 35 (0,086 proti 0,100, p 0,678), u téhož těla 17 z 33 (0,515 proti 0,343, p 0,101); ruka 5 bez f57r a f66r 10 ze 127 (p 0,131)."
fakta = ["I416"]
soubory = ["counts_run.txt", "probe_B_hand_2_run.txt", "probe_B_hand_3_run.txt", "probe_B_hands_2_and_3_run.txt", "probe_half_paragraph_run.txt", "probe_second_run.txt", "probe_third_run.txt", "first_registration_plants_1_run.txt", "plants_1_run.txt", "plants_2_run.txt", "plants_3_run.txt", "plants_4_run.txt", "plants_5_run.txt", "manuscript_run.txt", "beside_post_hoc_run.txt", "show_run.txt", "rows_plants-1.json", "rows_plants-2.json", "rows_plants-3.json", "rows_plants-4.json", "rows_plants-5.json", "rows_manuscript.json"]
data_v_gitu = true
vyplneno = "stavitelka (worktree vlozene_o_1204), 4. 12. 2026"
```

**Otázka.** I415 ukázal, že to, co se na f66r mezi řádky .53 a .54 přepne, není konec slova, ale `o` vložené před `dy`. Je to `o` nastavení úseku (pak ho v úseku mají i slova jiných těl), nebo dávka jednoho těla psaného znovu (pak se shoduje jen uvnitř těla)?

**Výsledek.** V B rukou 2 a 3 nastavení přes těla není: dvojic různých těl s `o` v obou slovech je 52, nula dá 52,4. Zasazené nastavení, i dodržené jen napůl, míra našla ve 20 textech z 20. Dávku těla tam míra také nevidí (6 dvojic téhož těla, p 0,27), takže slovo registrace je „nerozhodnuto (nic se nedrží)“, ne „jen dávka těla“. Na f66r samotné je to po pohledu dávka těla `k y` a přes těla nic. Jedno místo se ale chová jako nastavení: první odstavec f57r.

> !! Verdikt registrace platí pro B ruce 2 a 3, kde f66r ani f57r nejsou (ZL je vede jako ruku 5). Všechno o f66r, f57r a ruce 5 je popis po pohledu na jednotkách hluboko pod velikostí, na které prošla kontrola.

## Co se měří (zapsáno před měřením)

- **Znak:** slovo, jehož první čtení v `box.sources` končí na `e` `d` `y` (bez `o`) nebo na `e` `o` `d` `y` (s `o`). Jiná slova znak nemají (`okchody`, `qokeey`, `dy`).
- **Tělo:** kmen N4 (`stem_common`) slova po vyjmutí toho `o`. `qokeeody`, `qokeody`, `qokedy` → `k y`; `cheody`, `chedy` → `ch y`; `sheody` → `sh y`; `oteeody` → `t y` (test `test_sign_and_body_of_the_words_of_the_question`).
- **Volné tělo:** jednotka ho píše s `o` i bez. Dvojice se dělají jen ze slov volných těl.
- **Dvojice:** dvě slova se znakem na jedné stránce, 1 až 10 slov od sebe; zvlášť dvojice různých těl a dvojice téhož těla.
- **Slovo verdiktu** (B ruce 2 a 3): „nastavení přes těla“, když `both` různých těl má nad nulou c p ≤ 0,01; „jen dávka těla“, když má p > 0,05 a `both` téhož těla má nad nulou n p ≤ 0,01; „nerozhodnuto (nic se nedrží)“, když obě p > 0,05; jinak nerozhodnuto.
- **Brána velikosti** je na jednotce, ne na řádku tabulky: jednotka se měří, když má aspoň tolik dvojic různých těl jako nejmenší tvar (hlavní jednotka, každá její druhá stránka), na kterém byly všechny registrované zasazené texty čteny správně.

## Počty (`counts_run.txt`; bez pohledu na polohu)

| jednotka | slov, stránek | `-eody` : `-edy` | těl se znakem, volných | dvojic různých těl do 10 slov (řádek / hranice řádku / hranice odstavce) | z nich s `o` aspoň v jednom | dvojic téhož těla, s `o` |
|---|---|---|---|---|---|---|
| B ruka 2 | 10 843, 46 | 75 : 2 220 | 176, 14 | 3 178 (1 353 / 1 663 / 162) | 133 | 974, 36 |
| B ruka 3 | 10 967, 28 | 175 : 1 560 | 153, 23 | 2 056 (976 / 788 / 292) | 345 | 464, 60 |
| **B ruce 2 a 3** | 21 810, 74 | 250 : 3 780 | 251, 31 | **5 786** (2 553 / 2 736 / 497) | 514 | 1 441, 96 |
| B všechny ruce | 23 179, 83 | 312 : 4 000 | 259, 35 | 6 316 (2 781 / 2 996 / 539) | 677 | 1 563, 155 |

- **Po rukou** (`-eody` : `-edy`): ruka 3 175 : 1 560, ruka 2 75 : 2 220, ruka 5 53 : 145, bez ruky 9 : 71, ruka 4 0 : 4. Ruka 5 má `o` u 27 % slov se znakem, ruka 3 u 10 %, ruka 2 u 3 %.
- **Po tělech:** `k y` 79 : 971, `ch y` 65 : 575, `t y` 51 : 506, `sh y` 32 : 518, `p ch y` 11 : 159, `l k y` 10 : 68, `k ch y` 7 : 93, `o l k y` 5 : 71, `t ch y` 4 : 105, `p sh y` 4 : 13.
- **Po stránkách:** f104r 22 : 44, f66r 21 : 42, f113r 20 : 53, f105r 16 : 61, f86v3 14 : 33, f57r 13 : 11, f113v 12 : 45, f106v 10 : 52, f115r 9 : 71, f115v 9 : 66.
- **Jedna ruka nestačí** (sondy `probe_*_run.txt`, 6 textů od každého, 100 losů, jen zasazené texty): nastavení dodržené napůl bylo čteno jako nastavení v 1, 1 a 3 textech ze 6 na ruce 2 a ve 3, 2 a 1 na ruce 3; na obou rukou dohromady v 5, 6 a 4. Hlavní jednotka je proto B ruce 2 a 3.

## Kontrola (`plants_1_run.txt` až `plants_5_run.txt`)

Zasazené texty mají slova, těla a tvar B rukou 2 a 3 (21 810 slov, podíl `o` 0,062); slovo si drží tělo a jen dostane nebo ztratí `o`. Volba = `o` slova nuly n. Dávka = každý úsek a každé tělo losuje zvlášť. Nastavení = úsek losuje jednou pro všechna těla. 5 % slov si nechá `o` z textu volby (lokální chyba). Mediány přes 20 textů.

| zasazeno | `both` různých těl / nula c / nula n | `both` téhož těla / nula n | čteno jako: nastavení / dávka / nic / nerozhodnuto |
|---|---|---|---|
| volba na slovo | 0,0090 / 0,0091 / 0,0089 | 0,0035 / 0,0034 | **0** / 0 / 20 / 0 |
| dávka těla po řádku | 0,0048 / 0,0052 / 0,0046 | 0,0318 / 0,0182 | **0** / 19 / 1 / 0 |
| dávka těla po dvou řádcích | 0,0040 / 0,0044 / 0,0044 | 0,0381 / 0,0224 | **1** / 18 / 0 / 1 |
| dávka těla po odstavci | 0,0059 / 0,0056 / 0,0057 | 0,0569 / 0,0423 | **2** / 15 / 0 / 3 |
| nastavení po řádku | 0,0312 / 0,0081 / 0,0245 | 0,0201 / 0,0135 | **20** / 0 / 0 / 0 |
| nastavení po dvou řádcích | 0,0510 / 0,0122 / 0,0385 | 0,0468 / 0,0295 | **20** / 0 / 0 / 0 |
| nastavení po odstavci | 0,0532 / 0,0223 / 0,0426 | 0,0389 / 0,0295 | **20** / 0 / 0 / 0 |
| nastavení po řádku, napůl | 0,0132 / 0,0063 / 0,0112 | 0,0090 / 0,0060 | **20** / 0 / 0 / 0 |
| nastavení po dvou řádcích, napůl | 0,0153 / 0,0070 / 0,0127 | 0,0121 / 0,0085 | **20** / 0 / 0 / 0 |
| nastavení po odstavci, napůl | 0,0188 / 0,0091 / 0,0159 | 0,0153 / 0,0104 | **20** / 0 / 0 / 0 |

Vedle, bez kontroly:

| zasazeno | čteno jako: nastavení / dávka / nic / nerozhodnuto |
|---|---|
| dávka těla dodržená napůl: řádek, dva řádky, odstavec | 0 / 11 / 4 / 5; 0 / 15 / 4 / 1; 0 / 10 / 6 / 4 |
| každá druhá stránka (2 816 dvojic): volba; dávky | 0 / 0 / 20 / 0; 1 / 17 / 0 / 2, 0 / 19 / 0 / 1, 0 / 19 / 0 / 1 |
| každá druhá stránka: nastavení plná | 20, 20, 20 jako nastavení |
| každá druhá stránka: nastavení napůl (řádek, dva řádky, odstavec) | 18, 20, 17 jako nastavení |

- **Dosah.** Nastavení dodržené aspoň napůl a dlouhé řádek až odstavec míra na B rukou 2 a 3 pozná vždy. Dávku těla dodrženou plně pozná v 15 až 19 z 20, dodrženou napůl jen v 10 až 15: slovo „jen dávka těla“ má tedy menší dosah než slovo „nastavení“.
- **Brána velikosti:** na polovině stránek je nastavení po odstavci napůl čteno v 17 z 20, potřeba je proto 5 786 dvojic. Měří se B ruce 2 a 3 (5 786) a celé B (6 316). **B ruka 2 (3 178) a B ruka 3 (2 056) se neměřily.**

### Tři registrace (rukopis se měřil jen pod třetí, jednou)

1. **První** (rule sha256 2492935a…; verdikt nad nulou n, práh 0,025) **kontrolou neprošla** hned v první části: dávka těla po odstavci byla čtena jako nastavení ve 3 z 20 (smí 2). Výpis je `first_registration_plants_1_run.txt`. Příčina: slova psaná v dávkách rozprostřou shodu přes těla víc, než ukáže rozdání `o` (p dávky po odstavci nad nulou n šla od 0,005 do 0,995). Nástroj dostal nulu c, která dávky drží.
2. Sondy pod větším z p obou nul (`probe_second_run.txt`, `probe_third_run.txt`, 20 textů, 200 losů): nastavení po řádku napůl jen ve 14 a 17 z 20. Sílu bere nula n: hýbe jen slovy, která mají ve stránce jiné slovo téhož těla s týmž tělem za sebou (v rukopise 30 % slov dvojic). Nad nulou c samotnou má nastavení po řádku napůl p 0,005 ve 20 z 20, dávka po odstavci p 0,14 až 0,99, volba p 0,20 až 0,92. Verdikt se proto čte nad nulou c; nula n stojí vedle v každé tabulce.
3. **Druhá** (216bcfad…) kontrolou prošla, ale její brána velikosti srovnávala jednotku s mediánem dvojic ZASAZENÝCH textů (kolem 6 000, zasazené nastavení udělá volnými víc těl), ne s dvojicemi tvaru, na kterém stály (5 786); odmítla by jednotku, na které kontrola běžela. Rukopis se pod ní neměřil.
4. **Třetí** (262642e6…): změněna jen brána. Zasazené texty mají týž seed a jejich řádky vyšly do posledního čísla stejně jako pod druhou.

## Rukopis (`manuscript_run.txt`; změřeno jednou)

**B ruce 2 a 3 (hlavní varianta): NEROZHODNUTO (NIC SE NEDRŽÍ).**

| hodnota | rukopis | nula c (p) | nula n (p) | nula a (p) | nula s (p) |
|---|---|---|---|---|---|
| **`both`, různá těla** (52 z 5 786) | **0,00899** | **0,00906 (0,555)** | 0,00896 (0,534) | 0,00912 (0,548) | 0,00882 (0,452) |
| sousedé v řádku, různá těla | 0,01560 | 0,00970 (0,072) | 0,01419 (0,376) | 0,00960 (0,086) | 0,01290 (0,225) |
| `both` z dvojic s `o` aspoň v jednom | 0,1012 | 0,0951 (0,275) | 0,1003 (0,419) | 0,0959 (0,323) | 0,0958 (0,270) |
| pokles se vzdáleností | −0,00038 | +0,00039 (0,722) | −0,00010 (0,681) | +0,00051 (0,751) | +0,00037 (0,778) |
| `both`, totéž tělo (6 z 1 441) | 0,00416 | 0,00487 (0,738) | 0,00339 (0,271) | 0,00536 (0,799) | 0,00243 (0,097) |

- Poklesy `both` různých těl na hranici řádku a odstavce nad nulou b: +0,44 rozptylu (p 0,561).
- Nula sn (oba sousedé) pohne jen 5 % slov a nic neříká (p 1,000).
- Bez krajních slov řádku (4 157 dvojic): 0,00914 proti c 0,00967 (p 0,675). Bez prvních řádků odstavců (4 190): 0,00573 proti 0,00638 (p 0,771).

**B všechny ruce (vedle; s rukou 5, tedy s f66r a f57r): NEROZHODNUTO.** `both` různých těl 0,01821 (115 z 6 316) proti nule c 0,01511 (p 0,025), nule a 0,01515 (p 0,020), nule n 0,01802 (p 0,416). Totéž tělo 0,02431 (38 z 1 563) proti n 0,02121 (p 0,070), a 0,01791 (p 0,027). Devět stránek mimo ruce 2 a 3 přidá 63 dvojic k 52.

### Po pohledu (`beside_post_hoc_run.txt`; bez verdiktu, jednotky pod velikostí kontroly)

| jednotka | dvojic různých těl, s `o` v obou | `both` / nula c (p) | totéž tělo: dvojic, s `o` v obou, `both` / nula c (p) |
|---|---|---|---|
| B mimo ruce 2 a 3 (9 stránek, 1 369 slov) | 297, 50 | 0,168 / 0,112 (0,004) | 116, 32, 0,276 / 0,183 (0,008) |
| ruka 5 (7 stránek) | 242, 47 | 0,194 / 0,129 (0,003) | 101, 32, 0,317 / 0,209 (0,008) |
| ruka 5 bez f57r a f66r | 127, 10 | 0,079 / 0,059 (0,131) | 54, 4, 0,074 / 0,088 (0,743) |
| **f57r** (87 slov) | 32, 20 | **0,625 / 0,334 (0,010)** | 13, 11, 0,846 / 0,371 (0,010) |
| **f66r** (289 slov) | 35, 3 | **0,086 / 0,100 (0,678)** | 33, 17, 0,515 / 0,343 (0,101) |
| f104r | 26, 2 | 0,077 / 0,169 (0,958) | 6, 0 |
| f113r | 52, 6 | 0,115 / 0,136 (0,775) | 5, 0 |
| f105r | 81, 10 | 0,123 / 0,077 (0,087) | 15, 2, 0,133 / 0,088 (0,364) |
| f86v3 | 40, 2 | 0,050 / 0,085 (0,941) | 7, 0 |

Nula n tu neříká nic (na f57r nepohne žádným slovem). Dvojice různých těl s `o` v obou slovech po stránkách celého B: f57r 37, f105r 14, f66r 12, f104r 6, f113r 6, f115r 4, f41v 4, f66v 4, ostatní po 1 až 3 (ruka 5 59, ruka 3 39, ruka 2 13).

## Ukázka na slovech (`show_run.txt`)

`slovo[tělo|o]` = slovo se znakem a s `o`, `slovo[tělo|-]` = se znakem bez `o`; `P` = první řádek odstavce. Ve výpisu je f66r od .50 do konce z jeho čtení z papíru, pět stránek B s nejvíc `-eody` po řádcích (f104r, f113r, f105r, f86v3, f57r; z `box.sources`), okna a položky kola. Tady řádky, o které jde.

**f66r.50 až .57** (jeho čtení z papíru):

```
P f66r.50  pdaiin oteedy[t y|-] opchedy[p ch y|-] chap chefchy shddy ypches cholpchd okedals                  -eody:-edy 0:2
  f66r.51  sair shekey qokeedar okal okedy[k y|-] qokeedy[k y|-] qokal okedy[k y|-] qokshd                    0:3
  f66r.52  ykshedy[k sh y|-] chady cthdy qokees cheeo okchody chekeey chedy[ch y|-] chckhy                    0:2
  f66r.53  shdy qotedy[t y|-] chdy chedy[ch y|-] qotedal chcpheor ykady dar qotey kolar                       0:2
  f66r.54  qokeeody[k y|o] qokeody[k y|o] qokeody[k y|o] qokar sheky qokeeody[k y|o] okedy[k y|-] kodary      4:1
  f66r.55  ykeeody[k y|o] choekeey okeody[k y|o] chekeody[ch e k y|o] qokeey dyky chctho rotaiin              3:0
  f66r.56  dsheol okaiin sheodaiin                                                                            0:0
P f66r.57  tocpheey dol kaody qokeody[k y|o] qokshy qopaiin dair yko das okyd                                 1:0
```

Na řádcích .54 a .55 má `o` šestkrát tělo `k y` a jednou `ch e k y` (`chekeody`); `ch y`, `t y`, `sh y`, které stojí na řádcích .50 až .53 bez `o`, se na .54 a .55 se znakem vůbec nevyskytnou. Různá těla s `o` pohromadě má f66r až níž a řídce: .65 až .68 (`kcheody`, `shckheody`, `psheody`, `okeody`, `cheody` mezi čtyřmi `shedy` bez `o`), .70 a .71 (`keody keody … sheody … qokeody` vedle `shedy`, `kedy`, `chcthedy`).

**f57r** (ruka 5, `box.sources`; rub listu, na jehož líci je kolo f57v):

```
P f57r.1   poeeockhey odain cheop sheody[sh y|o] shocfhey dy sheep sheody[sh y|o] eodam                       2:0
  f57r.2   daiir air chety cheo ckhy chockhy cheotey sh kchey s odaiin shey                                   0:0
  f57r.3   qokeeody[k y|o] cheooky qokeody[k y|o] sheey okeody[k y|o] cheody[ch y|o] cheeody[ch y|o] cheekeody[ch e k y|o]   6:0
  f57r.4   dchos cheocthy cheody[ch y|o] qoteeody[t y|o] octhody okeeody[k y|o] chteody[ch t y|o] cheody[ch y|o] s           5:0
  f57r.5   qokcho daiin cheeodam                                                                              0:0
P f57r.6   tcheodal okam chckhey okchdy doctho opchey dy kedaiin oforam                                       0:0
  f57r.7   daiis sheedy[sh y|-] qokeedy[k y|-] chetey oteeod shekey tedy[t y|-] okaldg                        0:3
  f57r.8   tair sheedy[sh y|-] ochedy[ch y|-] ckhhhdy[ckh y|-] okchy chedy[ch y|-] dal qokedam                0:4
  f57r.9   adair sheeo ckhy sar al daiidy dcheckhey daiin chedy[ch y|-] cthedy[cth y|-]                       0:2
  f57r.10  qoetchey kedy[k y|-] shedaiin s cheos ykeos qcthhy tcfhy                                           0:1
  f57r.11  dshedy[d sh y|-] ctechy cphedam                                                                    0:1
```

První odstavec: 13 slov se znakem, všech 13 s `o`, šest těl (`sh y`, `k y`, `ch y`, `ch e k y`, `t y`, `ch t y`). Druhý odstavec: 11 slov se znakem, žádné s `o`, těla `sh y`, `k y`, `t y`, `ch y`, `ckh y`, `cth y`, `d sh y`. Tatáž těla (`sh y`, `k y`, `ch y`, `t y`) jsou v obou odstavcích.

**Místa, kde mají `o` slova aspoň tří různých těl do 10 slov od sebe.** V celém B jich je 7, která se nepřekrývají (deset neexistuje); oken s jedním tělem je 177, se dvěma 44.

| odkud kam, ruka | slov s `o`, těl | slova | řádek před / řádky okna / řádek po |
|---|---|---|---|
| f57r.3 až .4, 5 | 8 z okna, 5 | `okeody cheody cheeody cheekeody cheody qoteeody okeeody chteody` | výš celá stránka |
| f105r.13 až .14, 3 | 4, 4 | `qoteody keeody oekeody cheody` | `yaiir yteeo dy qoeeody qoeedy kchedy qotchdy otcheey chey teeor ykedy ry` / `dyteey qokdy chedy chedy dal qoked shedy >>qoteody<< cheedy ot` + `kesoar qoeeedy >>keeody<< dlls air shckhy >>oekeody<< >>cheody<< oeey >>qokeeody<< sheo lkeey` / `lksheey ol r aiin okeedy olkeeody lkaiin okeeol oteeol shod daiin aral` |
| f66r.66 až .67, 5 | 3, 3 | `shckheody psheody okeody` | `dorshedy okar shedy kcheody chxar daly fchdar cheor aly ry` / `shor >>shckheody<< dal shedy qokor al shes` + `>>psheody<< cfhol shofol >>okeody<< qokaldy ytarody shedy shedy dair` / `sair ol daiin daiin dal dol cheody dairaly dairal dolar shy dor` |
| f86v3.16 až .17, 2 | 3, 3 | `dcheody skeeody dsheody` | `tshdchey dalkshdy shocfhy saiin or airody chedaly` / `>>dcheody<< >>skeeody<< qokshey cheodain ykched sar aldy` + `>>dsheody<< qokchey dal or odaiin sar` / `pchedaiin dchedy qokchdy qopchol shol sheody solkam` |
| f104r.17 až .18, 3 | 3, 3 | `olkeeody chyteody dcheeokeody` | `ocheoithey qoctheody ykeeodey qoepchy opchey qoty sh tey yteedy shody` / `ykeeshedy >>olkeeody<< qotey qokar chedy qokedy oteechy >>chyteody<< okar ody` + `>>dcheeokeody<< qokain qolar or chockhar otalkshedy` / `toaiin chdar otar shd qotar olkchedy cheokeey kary opair otor airod lshd` |
| f113r.10, 3 | 3, 3 | `pcheody qokeody sheody` | `dchos aiin oteey qokaiin cho okaiin cheodaiin aky le chody chotaiin` / `>>pcheody<< >>qokeody<< cheoar chy kcheeor ety >>sheody<< sheodaiin qoteoar otam otchedy qoty` / `daiin cholchey okecheey chokeo l sheo qoaiin shoo keeeol keody chor chor kal laram` |
| f115r.21 až .22, bez ruky | 3, 3 | `cheody oeeody psheody` | `lcheod lkchedy chockhy chedy qokchedy qoky chor al alor cheey qol keo r shey` / `yches oaiin or al chy >>cheody<< rodaiin cheockhy >>oeeody<<` + `>>psheody<< chsho tchdy dar chedy okchdar chdor cheedy y?hy cheedy qepchey lkam` / `dchey keey qokeod chody qokcho s checthy qokeeey keeey lol chedy qokchedy ldy` |

Kromě f57r stojí v každém okně mezi slovy s `o` i slova týchž nebo jiných těl bez `o` (`chedy chedy … shedy` na f105r.13, `chedy qokedy` na f104r.17, `shedy shedy` na f66r.67).

**Položky kola na `…eody` / `…ody`** (`box.sources.wheel.rings()` a `centre()`; přiloženo k nové hypotéze, ne k verdiktu): prstenec 1, místo 34 z 51, `karody`, oblouk 182,7 až 192,2° (střed 187,4°); prstenec 4, místo 32 z 36, `oteeody`, oblouk 248,8 až 269,0° (střed 258,9°). Na `…eody` končí na celém kole jen `oteeody`.

## Kde se to láme a nová hypotéza

- V B rukou 2 a 3 (250 slov s `o`) nejde `o` přes těla nad nulu vůbec (52 proti 52,4) a v těle také ne (6 proti 4,9 až 7,0).
- Na f66r je skok z I371 dávka těla `k y`: uvnitř těla 17 dvojic z 33, přes těla 3 z 35.
- Na f57r stojí 13 slov šesti těl s `o` v prvním odstavci a 11 slov bez `o` ve druhém, s týmiž čtyřmi těly v obou. To je obraz, který hypotéza „nastavení“ předpovídala, a je na jediné stránce: na rubu listu s kolem.
- Ruka 5 má `o` u 27 % slov se znakem, ruka 3 u 10 %, ruka 2 u 3 %; kolo má jedinou položku na `…eody` (`oteeody`, prstenec 4).

> ?? Hypotéza stavitelky (neměřená, z jedné stránky po pohledu): vložené `o` není nastavení, které se v B běžně přepíná po úsecích. Je to stopa jedné položky kola, `oteeody` (prstenec 4, 249 až 269°): slovo dostane `…eody`, když se jeho konec opisuje z ní, a `…edy`, když se opisuje odjinud. V prvním odstavci f57r stála pod značkou po celý odstavec (13 z 13, šest těl), ve druhém ne (0 z 11); na f66r.54 a .55 se k ní písař vracel jen s jedním tělem (`qok` + `eeody` / `eody`, I290); v rukou 2 a 3 se na ni chodí jednotlivě, proto tam `o` nejde ani s tělem, ani přes těla. Zkouška, beze změny o odstavec dál: (1) první odstavec f57r složit jedním nastavením kola jako předek z položky vnějšího prstence + `eeody` / `eody` z `oteeody` (`box.wheel`, tvar I290) a spočítat, kolik z 13 slov jedno natočení napíše, proti kolu rozdanému `matched`; (2) totéž natočení nesmí psát slova druhého odstavce, ta mají chtít jinou položku pod značkou; (3) předpověď mimo f57r: slova s `o` mají mít před `eody` běh `e` délky 1 nebo 2 podle toho, kde značka na `oteeody` leží, a tělo slova má být předek položky, která na prstenci 1 nebo 3 stojí nad obloukem 249 až 269°. Když (3) platí pro 250 slov rukou 2 a 3 stejně jako pro f57r, je `o` čtení polohy, ne znak textu.

> ?? Druhá (neměřená): `o` před `dy` je vlastnost ruky a archu, ne úseku. Podíl `o` jde 3 % (ruka 2), 10 % (ruka 3), 27 % (ruka 5) a ruka 5 je ta, která psala list s kolem. Zkouška: podíl `-eody` po arších a složkách proti rozdání stránek mezi archy; „nastavení na arch“ předpovídá skok mezi archy téže ruky, „zvyk ruky“ ne.

## Meze

- Verdikt registrace je „nerozhodnuto (nic se nedrží)“. „Nastavení přes těla v rukou 2 a 3 není“ stojí na registrované kontrole (20 z 20 i napůl); „jen dávka těla“ registrace neřekla.
- Verdikt různých těl se čte nad nulou c, ne nad nulou n, kterou zadání určilo jako hlavní. Nula n je v každé tabulce; na hlavní variantě říkají obě totéž (p 0,555 a 0,534).
- Nula c drží dávky těla, ale ne šev; šev nese zasazená volba (0 z 20). Dávku po odstavci čte jako nastavení ve 2 z 20, na hraně povoleného.
- Všechny nuly rozdávají uvnitř stránky: nastavení, které drží celou stránku, vidět není.
- f66r, f57r a ruka 5 jsou po pohledu, na 32 až 297 dvojicích; kontrola prošla na 5 786. f57r je jedna stránka vybraná z 83 podle toho, co ukázala.
- Nastavení dodržené míň než napůl a kratší než řádek se nezkoušelo.
- B ruka 2, B ruka 3 samotné se neměřily (brána velikosti). A se neměřilo: `dy` za `e` tam skoro není (I406).
- Všechny stránky kromě jeho čtení jsou ZL; f66r je v jednotkách z `remotefox/cteni`, v ukázce z papíru.

## Jak to pustit

Z `data/`, jeden proces; každá část do 10 minut na jednom jádru, celé asi 45 minut (sondy dalších 30):

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec:../workbench/b0/2026-12-04_vlozene_o
R=results/2026-12-04_inserted_o_across_bodies
W=../workbench/b0/2026-12-04_vlozene_o
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest $W -q
~/voynich_venv/bin/python3 $W/inserted_held.py --part counts > $R/counts_run.txt
~/voynich_venv/bin/python3 $W/inserted_probe.py --unit "B hands 2 and 3" > $R/probe_B_hands_2_and_3_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-1 > $R/plants_1_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-2 > $R/plants_2_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-3 > $R/plants_3_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-4 > $R/plants_4_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part plants-5 > $R/plants_5_run.txt
~/voynich_venv/bin/python3 $W/inserted_held.py --part manuscript > $R/manuscript_run.txt
~/voynich_venv/bin/python3 $W/inserted_beside.py > $R/beside_post_hoc_run.txt
~/voynich_venv/bin/python3 $W/inserted_show.py --wheel > $R/show_run.txt
```

Části `plants-*` ukládají řádky do `rows_plants-*.json`; část `manuscript` je načte, ověří registraci, a když kontrola neprošla nebo jednotka nemá dost dvojic, rukopis nezměří. Sondy ruky 2 a 3 se pouštějí stejně s `--unit "B hand 2"` a `--unit "B hand 3"`; jeden druh na 20 textech `--texts 20 --draws 200 --kind "setting paragraph:0.5"`.

**Soubory:** `counts_run.txt` (počty `-eody` a `-edy` po jednotkách, rukou, tělech a stránkách, dvojice), `probe_B_hand_2_run.txt`, `probe_B_hand_3_run.txt`, `probe_B_hands_2_and_3_run.txt` (sonda síly před registrací, 6 textů od každého), `probe_half_paragraph_run.txt` (nejslabší druh na 20 textech, práh), `probe_second_run.txt`, `probe_third_run.txt` (sondy s nulou c po první registraci), `first_registration_plants_1_run.txt` (první registrace, kontrola neprošla), `plants_1_run.txt` (registrace; volba a tři dávky), `plants_2_run.txt` (tři nastavení plná), `plants_3_run.txt` (tři nastavení napůl), `plants_4_run.txt` (volba, dávky a nastavení na každé druhé stránce), `plants_5_run.txt` (nastavení napůl na každé druhé stránce, dávky napůl), `manuscript_run.txt` (brána velikosti, rukopis, tabulky po vzdálenosti, kontroly, brána verdiktu), `beside_post_hoc_run.txt` (po pohledu: stránky mimo ruce 2 a 3, ruka 5, jednotlivé stránky), `show_run.txt` (f66r z papíru, pět stránek, okna tří těl, položky kola), `rows_*.json` (řádky částí pro bránu).
