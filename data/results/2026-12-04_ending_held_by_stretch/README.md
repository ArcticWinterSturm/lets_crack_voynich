# 2026-12-04 ending_held_by_stretch

```toml
jmeno = "ending_held_by_stretch"
datum = 2026-12-04
co = "Je konec slova (`dy` proti `y`) volba na slovo, nebo nastavení držené po úseku textu, které se přepíná skokem? Hypotéza (kolegyně, do té doby neměřená): konec je nastavení (který kus položky je pod značkou), držené po úseku a přepínané skokem, ne driftem; pak v konci zpráva není. Levnější vysvětlení, které muselo padnout první: konec jde s kmenem slova za (I414) a „úsek“ je úsek stejných sousedů."
otazka = "Shodují se dvě slova téhož kmene na stránce v konci častěji, než dá konec rozdaný mezi slovy téhož kmene s týmž kmenem za sebou; a když ano, padá ta shoda při stejné vzdálenosti právě na hranici řádku nebo odstavce (skok), nebo jen se vzdáleností (drift)?"
mira = "Dvojice slov téhož kmene (N4) na jedné stránce, 1 až 10 slov od sebe, podle toho, co mezi nimi leží: týž řádek / hranice řádku uvnitř odstavce / hranice odstavce. Tabulka i sloučení `pooled` jsou z nástroje, kterým se měřil I394 (`workbench/b0/2026-11-24_meze/meze_line_unit.py`), s kmenem jako podmínkou. Hodnoty: `hold` = podíl dvojic se stejným koncem na vzdálenosti 2 až 10; `line drop` = týž řádek minus přes hranici řádku při stejné vzdálenosti; `paragraph drop` = přes hranici řádku minus přes hranici odstavce (vzdálenosti 1 až 30 po třech); oba poklesy nad shodou, jakou by měla dvě slova toho kmene vzatá ze stránky; `drops` = větší z obou v rozptylech nuly; `distance fall` = shoda na 2 až 10 slovech minus na 21 až 60 slovech téže stránky. Dvě rodiny konců se nemíchají: hlavní `y` / `dy` (kmeny psané s oběma), vedle `ain` / `aiin`."
nula = "Týmž kódem, kmeny zůstávají na místě. Konce rozdané mezi slovy téhož kmene ve stránce: (a) nic dalšího se nedrží; (n) jen mezi slovy s týmž kmenem slova za (nad ní se čte držení); (s) jen mezi slovy téže polohy v řádku a téže první jednotky slova za; (sn) týž kmen před i za. Pro poklesy nula (b): nic se nerozdává, hranice řádků a odstavců každé stránky se posunou po jejích slovech o náhodný počet slov (drží, co se drží, a bere jen místo hranic). 1 000 losů pro rukopis, 200 pro zasazené texty; p = (1 + počet nul ≥ hodnota) / (1 + losů)."
kontrola = "`box.control`, registrace před měřením rukopisu (rule sha256 e0dfa775…, každá část tiskne tutéž). PROŠLA: zasazené texty na slovech, kmenech a tvaru B ruky 2, 5 % lokálních chyb, 20 od každého. Volba na slovo se sousedským opakováním 0,1 čtena jako volba v 19 z 20, držená v 0 z 20; skok po řádku, po třech řádcích a po odstavci čten jako skok ve 20, 20 a 20 z 20; drift s pamětí řádku, tří řádků a odstavce čten jako drift v 19, 19 a 19 z 20 a jako skok v 1, 1 a 1 z 20."
skript = "workbench/b0/2026-12-04_konec/ending_common.py (dvojice, tabulka, hodnoty, nuly, zasazené texty), ending_held.py (registrace, části běhu, tabulky, brána), ending_show.py (ukázka na slovech), ending_beside.py (post hoc řádky), test_ending_common.py; kmen a konec importem z workbench/b0/2026-12-04_kmen/stem_common.py a workbench/b0/2026-12-04_uprava/edit_common.py, rozdávání z workbench/b0/2026-12-04_fraze/phrase_common.py, tabulka a `pooled` z workbench/b0/2026-11-24_meze/meze_line_unit.py"
commit = "viz git log"
verdikt = "Podle registrace NEROZHODNUTO na hlavní variantě (B ruka 2, N4, `y` / `dy`): držení má p 0,014, tedy mezi prahem „drží“ (0,01) a „volba na slovo“ (0,05). Věcně: nastavení držené po řádku nebo odstavci a přepínané skokem to není. Pokles na hranici řádku ani odstavce není (p 0,62; zasazený skok dává 5 až 13 rozptylů nuly, rukopis 0,3) a shoda je o 1,6 bodu nad nulou, ne o 6 až 13 jako u zasazeného nastavení. Vedle, na obou rukou B dohromady: drift (držení p 0,001, pokles p 0,71, místní p 0,001)."
vysledek = "B ruka 2, 2 377 dvojic: `hold` 0,6012 proti nule n 0,5849 (p 0,014), nule a 0,5835 (p 0,049), nule s 0,5869 (p 0,062), nule sn 0,6000 (p 0,363; ta pohne jen 10 % slov); `line drop` −0,0096 proti nule b −0,0034 (p 0,584); `paragraph drop` +0,0031 proti −0,0034 (p 0,362); `drops` +0,33 (p 0,616); `distance fall` +0,0128 proti nule n −0,0036 (p 0,015). B ruce 2 a 3, 4 155 dvojic: `hold` 0,5845 proti 0,5670 (p 0,001), `drops` +0,12 (p 0,710), `distance fall` p 0,001. Post hoc (po pohledu): celý přebytek je u dvojic v jednom řádku do 4 slov v buňce „stejný konec i stejný běh `e`“ (ruka 2: 0,407 proti 0,360, p 0,001; B: 0,375 proti 0,333, p 0,001); „stejný konec, jiný běh `e`“ nad nulou není (0,238 proti 0,247). Přepnutí konce mezi dvěma po sobě jdoucími slovy téhož kmene: v řádku 0,379, přes hranici řádku 0,396, přes hranici odstavce 0,388."
fakta = ["I415"]
soubory = ["counts_run.txt", "plants_1_run.txt", "plants_2_run.txt", "plants_3_run.txt", "manuscript_run.txt", "beside_post_hoc_run.txt", "show_run.txt", "rows_plants-1.json", "rows_plants-2.json", "rows_plants-3.json", "rows_manuscript.json"]
data_v_gitu = true
vyplneno = "stavitelka (worktree konec_1204), 4. 12. 2026"
```

**Hypotéza.** Konec slova není volba na slovo, ale nastavení kola (který kus položky je pod značkou): drží se po úseku textu a přepíná skokem. Pak by v konci nebyla zpráva a byla by to stopa stavu kola.

**Výsledek.** Tak, jak je napsaná, hypotéza neobstála. Slova téhož kmene blízko sebe mají stejný konec jen o 1,6 bodu častěji, než dá konec rozdaný po stránce s drženým kmenem slova za (0,601 proti 0,585), a ta shoda na hranici řádku ani odstavce nepadá. Zasazené nastavení držené po řádku, třech řádcích nebo odstavci dává shodu 0,67 až 0,93 a pokles na hranici 5 až 13 rozptylů nuly; rukopis 0,3. Co se drží, drží se nakrátko: do čtyř slov v řádku, a jen tam, kde se shodne i běh `e`, tedy kde se slovo píše znovu skoro celé.

> !! Slovo registrace je „nerozhodnuto“ (p 0,014 leží mezi oběma prahy). „Není to nastavení po řádku ani odstavci“ stojí na registrované kontrole (zasazený skok čten 20 z 20) a na `drops`; „drží se celé slovo nakrátko“ je popis po pohledu, ne změřený výsledek.

## Co se měří (zapsáno před měřením)

- **Slovo** = (kmen, konec) ze `stem_common.stem` a `edit_common.parts_of`, první čtení slova z `box.sources`. `qokeedy` = kmen `k y`, konec `dy`; `qokeey` = kmen `k y`, konec `y`.
- **Dvě rodiny konců, nikdy dohromady:** `y` (kmen končí na `y`: krátký `y`, dlouhý `dy`) a `ain` (krátký `ain`, dlouhý `aiin`). Kmen je **volný**, když ho jednotka píše s oběma konci své rodiny. Hlavní varianta je jen `y` / `dy`.
- **Dvojice** = dvě slova téhož volného kmene na jedné stránce, 1 až 10 slov od sebe v pořadí čtení. Druh: týž řádek / hranice řádku uvnitř odstavce / hranice odstavce.
- **Co chybělo nástroji I394** a je doplněno vedle (`ending_common.py`, s testy): podmínka kmene, nuly rozdáním, nula posunutých hranic, tabulka po třech slovech pro hranici odstavce, pokles se vzdáleností.
- **Jak se čte slovo verdiktu** (B ruka 2, N4, `y` / `dy`): „volba na slovo“, když `hold` má nad nulou n p > 0,05; „drží po úseku se skokem“, když `hold` p ≤ 0,01 a `drops` nad nulou b p ≤ 0,01; „drift“, když `hold` p ≤ 0,01, `drops` p > 0,01 a `distance fall` nad nulou n p ≤ 0,05; jinak nerozhodnuto.
- **Co slova neříkají:** skok, jehož úseky nezačínají s řádkem, a nastavení dodržované volně čte míra jako drift (řádky `hidden` a `hold 0,5` / `0,3` níž). „Skok“ znamená skok na začátku řádku nebo odstavce.

## Počty (`counts_run.txt`; jen kmeny, žádný konec se neporovnává)

| jednotka, N4 | slov, řádků, odstavců, stránek | úseků s 5+ slovy jednoho kmene: řádek / odstavec / stránka | volných kmenů `y`, slov | dvojic do 10 slov: řádek / hranice řádku / hranice odstavce | dvojic do 30 slov přes hranici odstavce |
|---|---|---|---|---|---|
| B ruka 2 | 10 843, 1 228, 169, 46 | 8 / 113 / 46 | 129, 4 619 | 2 377: 1 038 / 1 236 / 103 | 944 |
| B ruka 3 | 10 967, 1 100, 285, 28 | 11 / 84 / 26 | 123, 3 680 | 1 776: 921 / 700 / 155 | 1 468 |
| B ruce 2 a 3 | 21 810, 2 328, 454, 74 | 19 / 197 / 72 | 214, 8 603 | 4 155: 1 959 / 1 938 / 258 | 2 414 |
| A ruka 1 | 10 573, 1 477, 227, 112 | 1 / 73 / 87 | 55, 1 947 | 469: 222 / 236 / 11 | 182 |

- **Řádků s pěti slovy jednoho kmene je v B 19** (ruka 2 má 8). Řádek se proto podle jednomyslnosti soudit nedá a míru nesou dvojice.
- Při N3 má ruka 2 1 410 dvojic, rodina `ain` 439 (ruka 2), 446 (ruka 3), 472 (A).
- **Kolik dvojic míra potřebuje** (zasazené texty na každé, každé druhé a každé čtvrté stránce ruky 2; správně čteno z 20):

| velikost | skok řádek | skok 3 řádky | skok odstavec | drift řádek | drift 3 řádky | drift odstavec |
|---|---|---|---|---|---|---|
| 2 376 dvojic | 20 | 20 | 20 | 19 | 19 | 19 |
| 1 210 | 19 | 20 | 20 | 16 | 19 | 16 |
| 602 | 13 | 6 | 20 | 7 | 11 | 7 |

Všech šest je správně v 18 z 20 jen na celé ruce 2. Podle registrace se proto měří jen jednotky s aspoň 2 376 dvojicemi: B ruka 2 a B ruce 2 a 3. **B ruka 3 (1 776), A ruka 1 (469), N3 a rodina `ain` se neměřily.**

## Kontrola (`plants_1_run.txt`, síla `plants_2_run.txt`, velikost `plants_3_run.txt`)

Zasazené texty mají slova, kmeny a tvar B ruky 2 (10 843 slov); kmen zůstává, slovo se přepíše slovem ruky s týmž kmenem a chtěným koncem. Medián přes 20 textů; `drops` v rozptylech nuly b.

| zasazeno | `hold` / nula n | p držení | `drops` | čteno jako: volba / skok / drift / nerozhodnuto |
|---|---|---|---|---|
| volba na slovo (slovo nuly n), konec slova před opakován v 0,1 | 0,585 / 0,584 | 0,33 | −0,4 | **19** / 0 / 0 / 1 |
| skok po řádku | 0,669 / 0,606 | 0,005 | +12,7 | 0 / **20** / 0 / 0 |
| skok po třech řádcích | 0,851 / 0,718 | 0,005 | +5,2 | 0 / **20** / 0 / 0 |
| skok po odstavci | 0,927 / 0,802 | 0,005 | +12,6 | 0 / **20** / 0 / 0 |
| drift, paměť řádku (8,8 slova) | 0,611 / 0,576 | 0,005 | +0,9 | 0 / 1 / **19** / 0 |
| drift, paměť tří řádků | 0,654 / 0,604 | 0,005 | +0,8 | 0 / 1 / **19** / 0 |
| drift, paměť odstavce (64 slov) | 0,676 / 0,625 | 0,005 | +0,6 | 0 / 1 / **19** / 0 |

Vedle, bez kontroly (síla):

| zasazeno | čteno jako: volba / skok / drift / nerozhodnuto |
|---|---|
| volba, opakování 0,3 / 0 | 17 / 0 / 0 / 3; 19 / 0 / 0 / 1 |
| skok po 25 slovech, slepý k řádkům (`hidden`) | 0 / 0 / **20** / 0 |
| skok po řádku, nastavení dodrženo v 0,5 / 0,3 | 7 / 6 / 3 / 4; 16 / 0 / 1 / 3 |
| skok po třech řádcích, 0,5 / 0,3 | 0 / 3 / 17 / 0; 9 / 2 / 6 / 3 |
| skok po odstavci, 0,5 / 0,3 | 1 / 18 / 0 / 1; 11 / 1 / 1 / 7 |
| drift s polovičním rozkmitem, řádek / 3 řádky / odstavec | 4 / 0 / 8 / 8; 3 / 0 / 14 / 3; 4 / 0 / 5 / 11 |

- **Dosah:** nastavení dodržené vždy (s 5 % chyb) míra pozná jako skok vždy; dodržené napůl jen u odstavce; dodržené ve třetině případů čte jako volbu na slovo. Slabé nastavení je tedy pod dosahem a skok od driftu se u něj nepozná.
- **Proč mají poklesy vlastní nulu.** Tři piloty na zasazených textech před registrací (jsou v ní vypsané): nad nulou rozdaných konců byl skok po třech řádcích čten v 15 z 20 a drift s pamětí řádku jako skok ve 4 z 20, protože co se drží, shlukuje shody a rozdání ukáže pokles užší, než je. Nula posunutých hranic to srovnala.

## Rukopis (`manuscript_run.txt`; změřeno jednou)

**B ruka 2, N4, `y` / `dy` (hlavní varianta), 2 377 dvojic.** Nula n pohne koncem 46 % slov, nula s 79 %, nula sn 10 %.

| hodnota | rukopis | nula n (p) | nula a (p) | nula s (p) | nula sn (p) |
|---|---|---|---|---|---|
| `near` (sousedé v řádku) | 0,6680 | 0,6455 (0,170) | 0,5858 (0,004) | 0,6239 (0,049) | 0,6733 (0,869) |
| **`hold`** | **0,6012** | **0,5849 (0,014)** | 0,5835 (0,049) | 0,5869 (0,062) | 0,6000 (0,363) |
| `distance fall` | +0,0128 | −0,0036 (0,015) | +0,0028 (0,203) | +0,0069 (0,275) | +0,0110 (0,319) |
| jednomyslné řádky (8 skupin) | 0,375 | 0,099 (0,013) | 0,095 (0,029) | 0,132 (0,067) | 0,314 (0,507) |
| jednomyslné odstavce (204 skupin) | 0,137 | 0,130 (0,317) | 0,121 (0,181) | 0,119 (0,117) | 0,133 (0,273) |

| pokles | rukopis | nula b (p) |
|---|---|---|
| `line drop` | −0,0096 | −0,0034 (0,584) |
| `paragraph drop` | +0,0031 | −0,0034 (0,362) |
| **`drops`** | **+0,33 rozptylu** | **(0,616)** |

Shoda podle vzdálenosti (podíl stejných konců / nula n / dvojic):

| vzdálenost | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| týž řádek | 0,67 / 0,65 / 247 | 0,67 / 0,61 / 227 | 0,60 / 0,57 / 174 | 0,62 / 0,57 / 145 | 0,55 / 0,57 / 93 | 0,71 / 0,63 / 75 | 0,39 / 0,44 / 41 | 0,50 / 0,50 / 20 | 0,46 / 0,40 / 13 | 0,67 / 0,56 / 3 |
| přes hranici řádku | 0,60 / 0,59 / 10 | 0,54 / 0,55 / 37 | 0,58 / 0,58 / 62 | 0,67 / 0,63 / 110 | 0,57 / 0,59 / 118 | 0,59 / 0,57 / 152 | 0,60 / 0,62 / 174 | 0,55 / 0,57 / 184 | 0,65 / 0,62 / 188 | 0,59 / 0,58 / 201 |

- **Slovo brány: NEROZHODNUTO.** `hold` p 0,014 není ani pod 0,01, ani nad 0,05.
- Přebytek sedí v jednom řádku na vzdálenosti 1 až 4 slov (793 dvojic). Přes hranici řádku je na té vzdálenosti jen 219 dvojic, takže „končí to řádkem“ se odtud říct nedá: `line drop` vidí jen vzdálenosti, kde jsou obě skupiny, a tam nic není.
- Nula sn (týž kmen před i za) držení bere, ale pohne jen desetinou slov; její mlčení je slabé.

**B ruce 2 a 3, N4, `y` / `dy` (vedle), 4 155 dvojic: DRIFT.** `hold` 0,5845 proti nule n 0,5670 (p 0,001), nule a 0,5642 (p 0,004), nule s 0,5677 (p 0,010), nule sn 0,5858 (p 0,718); `drops` +0,12 (p 0,710); `distance fall` +0,0110 proti −0,0045 (p 0,001); `near` 0,6499 proti 0,6094 (p 0,005). Jednomyslné řádky 5 z 18 (0,278 proti 0,148, p 0,055).

### Post hoc (`beside_post_hoc_run.txt`; po pohledu, bez verdiktu)

**B ruce 2 a 3 bez krajních slov řádku** (3 231 dvojic): `hold` 0,5927 proti nule n 0,5708 (p 0,001); `drops` +1,06 (p 0,262). **Bez prvních řádků odstavců** (3 208 dvojic): `hold` 0,5850 proti 0,5685 (p 0,006); `drops` −0,48 (p 0,903). Držení nedělají krajní slova (poučení z I394) ani první řádky odstavců (I395). Tytéž dva řádky pro ruku 2 samotnou hlavní skript vynechal: bránu velikosti uplatnil na každý řádek, ne na jednotku (1 771 a 1 998 dvojic); na ruce 2 se neměřily.

**Kde držení sedí: konec spolu s během `e`.** Dvojice téhož volného kmene; podíl dvojic řádku tabulky, v závorce nula n a p.

| dvojice | počet (ruka 2 / B) | stejný konec i `e` | stejný konec, jiné `e` | jiný konec, stejné `e` | totéž slovo celé |
|---|---|---|---|---|---|
| týž řádek, 1 až 4 slova, ruka 2 | 793 | **0,407 (0,360; 0,001)** | 0,238 (0,247; 0,820) | 0,172 (0,182; 0,897) | 0,270 (0,242; 0,002) |
| týž řádek, 1 až 4 slova, B | 1 465 | **0,375 (0,333; 0,001)** | 0,248 (0,253; 0,747) | 0,196 (0,205; 0,916) | 0,241 (0,218; 0,002) |
| týž řádek, 5 až 10, ruka 2 | 245 | 0,351 (0,335; 0,208) | 0,212 (0,217; 0,631) | 0,208 (0,209; 0,592) | 0,241 (0,232; 0,345) |
| přes hranici řádku, 1 až 4, ruka 2 | 219 | 0,338 (0,336; 0,495) | 0,283 (0,265; 0,218) | 0,119 (0,130; 0,807) | 0,247 (0,224; 0,122) |
| přes hranici řádku, 1 až 4, B | 307 | 0,326 (0,318; 0,368) | 0,290 (0,264; 0,088) | 0,156 (0,165; 0,759) | 0,215 (0,198; 0,149) |
| přes hranici řádku, 5 až 10, ruka 2 | 1 017 | 0,336 (0,338; 0,575) | 0,257 (0,253; 0,385) | 0,182 (0,184; 0,617) | viz výpis |

Nastavení konce by přidalo dvojice se stejným koncem bez ohledu na `e`. Přidává je jen buňka, kde se shodne konec i běh `e`; část z nich má i stejnou předponu (totéž slovo), část jinou (ruka 2: 0,137 proti 0,118, p 0,008).

## Ukázka na slovech (`show_run.txt`; popis)

f66r je z jeho čtení z papíru (`box.sources.f66r.lines("paper")`, soubor `papir_prepis.txt`), f75r jak ji dává `box.sources` (ZL). `[konec]` za slovem; `*` = konec jiný než u posledního slova téhož kmene N4 výš na stránce; `P` = první řádek odstavce. Celé stránky jsou ve výpisu; tady řádky, o které jde.

**f66r, řádky 50 až 55** (I371):

```
P f66r.50  pdaiin[aiin] oteedy[dy] opchedy[dy] chap chefchy[y] shddy[dy] ypches cholpchd okedals            dy:y 3:1, -eody:-edy 0:2
  f66r.51  sair shekey[y] qokeedar okal okedy[dy] qokeedy[dy] qokal okedy[dy] qokshd                        dy:y 3:1, -eody:-edy 0:3
  f66r.52  ykshedy[dy] chady[dy] cthdy[dy] qokees cheeo okchody[dy] chekeey[y] chedy[dy] chckhy[y]          dy:y 5:2, -eody:-edy 0:2
  f66r.53  shdy[dy] qotedy[dy] chdy[dy] chedy[dy] qotedal chcpheor ykady[dy] dar *qotey[y] kolar            dy:y 5:1, -eody:-edy 0:2
  f66r.54  qokeeody[dy] qokeody[dy] qokeody[dy] qokar sheky[y] qokeeody[dy] okedy[dy] kodary[y]             dy:y 5:2, -eody:-edy 4:1
  f66r.55  ykeeody[dy] choekeey[y] okeody[dy] chekeody[dy] *qokeey[y] dyky[y] chctho rotaiin[aiin]          dy:y 3:3, -eody:-edy 3:0
```

- **I371 není přepnutí konce.** `-eody` : `-edy` je 0 : 9 na řádcích 50 až 53 a 7 : 1 na řádcích 54 a 55, přesně jak fakt říká; konec `dy` : `y` je přitom po řádcích 3:1, 3:1, 5:2, 5:1, 5:2, 3:3. Co se na řádku 54 přepne, je `o` před `dy`, a to pravidlo kmene N4 počítá do kmene (`k e o y` proti `k y`), ne do konce. Skok, ze kterého hypotéza vzešla, je skutečný, ale leží v jiné části slova.
- Na celé f66r (32 řádků) se konec `y` / `dy` uvnitř téhož kmene přepne u 25 slov; na f75r (53 řádků) u 67.

**f75r, řádky 11 až 14:**

```
  f75r.11  qokeedy[dy] qokair oly[y] qokeedy[dy] dy[y] qokal okar *shedy[dy] dor chekam                     dy:y 3:2
  f75r.12  ssheckhy[y] qokal oly[y] *shey[y] r ol *cheey[y] shey[y] dy[y] olshedy[dy] *qoky[y]              dy:y 1:7
  f75r.13  pchedy[dy] *keedy[dy] qokedy[dy] qokedy[dy] qokedy[dy] qokedy[dy] qokain[ain] olshedy[dy]        dy:y 7:0
  f75r.14  sain[ain] al keishy[y] qokain[ain] dy[y] olshedy[dy] qokain[ain] chckhy[y] qokain[ain] otar aly[y]   dy:y 1:4
```

Řádek 12 je skoro celý `y`, řádek 13 celý `dy` (čtyřikrát `qokedy`), řádek 14 zase `y`. Takhle vypadá „řádek drží“; v počtu přes celou ruku to ale nad nulou nestojí.

**Deset nejdelších úseků v B, kde slova téhož kmene drží stejný konec** (rodina `y`; v závorce podíl dlouhého konce toho kmene v B):

| slov | kmen, konec | odkud kam | řádků, odstavců | slova |
|---|---|---|---|---|
| 17 | `k y`, `y` (0,55) | f103v.20 až .35 | 12, 4 | `qokeey qokey keey ykeey qokeey qokeey okeey okeey ykeey qokeey okeey qokeey qokeey qokeeey okey ykeey okeey` |
| 15 | `t y`, `dy` (0,58) | f76v.5 až .22 | 8, 3 | `otedy oteedy otedy otedy oteedy qoteedy qotedy qoteedy otedy otedy qoteedy otedy qoteedy qotedy teedy` |
| 14 | `sh y`, `dy` (0,61) | f75r.27 až .46 | 11, 2 | viz výpis |
| 13 | `k y`, `dy` | f76v.2 až .8 | 6, 1 | `keedy qokeedy qokeedy qokeedy kedy okedy okeedy okeedy qokedy qokeedy qokeedy okeedy okeedy` |
| 13 | `k y`, `dy` | f76v.11 až .23 | 10, 2 | `qokedy qokedy qokeedy okeeedy qokeedy qokedy qokedy qokedy qokedy qokeedy qokeedy qokedy qokeedy` |
| 13 | `k y`, `dy` | f78r.11 až .24 | 8, 1 | `okeedy qokedy kedy okedy kedy kedy qokedy okedy kedy okeedy okeedy qokeedy kedy` |
| 13 | `k y`, `y` | f103r.24 až .32 | 8, 3 | `oky okeeey okeey okeey qokeey qokeey qokeey okeey qokeeey qokeey qokeey qokey okeey` |
| 12 | `k y`, `dy` | f26r.3 až .9 | 7, 2 | `ykeedy qokedy qokedy qokeedy qokedy qokedy qokedy qokeedy qokeedy qokedy okedy okeedy` |
| 12 | `k e o y`, `dy` (0,95) | f66r.54 až .72 | 7, 4 | `qokeeody qokeody qokeody qokeeody ykeeody okeody qokeody okeody keody keody qokeody ykeeody` |
| 12 | `k y`, `dy` | f75r.37 až .41 | 5, 1 | viz výpis |

Nejdelší úseky jdou přes 2 až 4 odstavce a leží na stránkách s převahou jednoho konce (`dy` : `y` na f76v 154 : 84, na f78r 106 : 43, na f103v 84 : 156, na f103r 110 : 186). Podíl stránky všechny nuly drží, protože rozdávají uvnitř stránky; dlouhý úsek sám tedy nad nulou nic neříká.

**Kde se konec přepíná** (dvě po sobě jdoucí slova téhož kmene na stránce, celé B):

| mezi nimi | přepnutí z dvojic | podíl |
|---|---|---|
| nic, týž řádek | 591 z 1 559 | 0,379 |
| hranice řádku | 1 073 z 2 710 | 0,396 |
| hranice odstavce | 844 z 2 173 | 0,388 |

Rodina `ain`: 0,366 / 0,351 / 0,355. Konec se mezi dvěma slovy téhož kmene přepne ve čtyřech případech z deseti, ať mezi nimi leží cokoli.

**Deset skoků mezi nejdelšími úseky** (rodina `y`; slovo po skoku neotvírá řádek ani v jednom z deseti):

| kmen | před → po | hranic řádku mezi | hranice odstavce | řádek skoku začíná vysokým znakem | řádek před / řádek skoku |
|---|---|---|---|---|---|
| `sh y` | 7× `y` → 14× `dy`, f75r.25 → .27 | 2 | ano, první řádek odstavce | ano (`pdalshor`) | `dain ol sheol dain ol qoly dar ajy` / `pdalshor shtol qoty pshar >>shedy<< okaldy dar otar otody dy rol` |
| `k y` | 7× `y` → 7× `dy`, f81v.11 → .12 | 1 | ne | ne (`qol`) | `yshey qokeey okeey oky ykeey qoky oky lky olchy ky dsholyd` / `qol ol chdy shedy >>qokedy<< ytedy chetedy lkedey ytedy` |
| `ch y` | 9× `dy` → 6× `y`, f104v.16 → .17 | 1 | ne | ne (`ycheechy`) | `… chdy qokchedy olkchy qokain dadam` / `ycheechy >>cheey<< cheos ais otkchedy …` |
| `ch y` | 9× `dy` → 6× `y`, f111v.42 → .46 | 4 | ano | ne (`sol`) | `pollaiin okain sheal pchedain opchey …` / `sol >>chey<< lkeey rolkeey chckhy …` |
| `k y` | 6× `y` → 7× `dy`, f108v.28 → .29 | 1 | ne | ne (`dar`) | `paror aiin shedy qokey qol eees aiin …` / `dar chey o cheol chedeey >>qokeedy<< chea?` |
| `t y` | 6× `y` → 6× `dy`, f79r.28 → .32 | 4 | ano | ne (`sol`) | `polshey oltshedy sheol ykeey okeey …` / `sol cheedy >>qoteedy<< okaiin ol olaiin …` |
| `t y` | 6× `y` → 6× `dy`, f81r.8 → .9 | 1 | ne | ne (`qoteesy`) | `pchedy qokeey oty qotey oteey oly` / `qoteesy >>qotedy<< qokeedy chcphey` |
| `ch y` | 5× `y` → 9× `dy`, f111v.38 | 0 | ne | ne (`ycheey`) | `ycheey o aiin checkhey otain qotl chear >>chedy<< qokeey okeedy lkeey` |
| `ch y` | 7× `dy` → 5× `y`, f76r.24 → .25 | 1 | ne | ne (`qoloin`) | `… olain chedy shecthy qokey lor` / `qoloin >>chey<< qokeey lchedy chckhy chey ky chey …` |
| `k y` | 5× `dy` → 6× `y`, f115r.10 → .20 | 10 | ano | ne (`lcheod`) | `pcheodain qokchey qotchedy …` / `lcheod lkchedy chockhy chedy qokchedy >>qoky<< …` |

Pět z deseti skoků leží přesně na jedné hranici řádku (f81v.11 → .12 je nejčistší: sedm slov kmene `k y` s koncem `y` na jednom řádku, od dalšího řádku `dy`). To jsou vybraná místa; v počtu přes všechna přepnutí (tabulka výš) hranice řádku nic nepřidává.

## Kde se to láme a nová hypotéza

- Držení je krátké (do 4 slov), sedí v řádku a nese ho jen dvojice se stejným koncem i stejným během `e`.
- Řádků, kde stojí pět slov jednoho kmene, je málo (8 v ruce 2, 18 v B), ale jsou jednomyslné třikrát častěji, než dá nula (3 z 8 proti 0,10; 5 z 18 proti 0,15): f81v.11, f75r.13.
- Skok z I371 je v `o` před `dy`, tedy v kmeni podle N4, ne v konci.

> ?? Hypotéza stavitelky (neměřená): konec není nastavení úseku textu, ale vlastnost položky, na které prst právě stojí. Když se do čtyř slov vrátí slovo téhož kmene, píše se znovu skoro celé (konec i běh `e`, často i předpona): značka na položce zůstala, jak byla. Jakmile prst mezitím obejde víc položek, značka je položená znovu a konec je zase volný (přepne se ve 4 případech z 10). „Úsek“ je pak dávka návratů na tutéž položku, ne řádek ani odstavec. Zkouška: u dvojic téhož kmene do 4 slov rozdělit podle toho, kolik slov JINÝCH kmenů leží mezi nimi (0, 1, 2, 3). „Značka zůstává na položce“ dá shodu celého slova i přes cizí slova a pokles s počtem cizích kmenů, ne se vzdáleností ve slovech; „prst stojí“ (žvatlání) ji dá jen při 0. A zvlášť: zda dávka končí řádkem; v ruce 2 je na to 219 dvojic, v celém B 307, chce to B i A dohromady a vlastní zasazený text.

> ?? Druhá (neměřená): to, co I371 viděl jako přepnutí, je vložené `o` před koncem (`qokeody` proti `qokedy`). Úroveň N4 ho počítá do kmene. Otázka úseku se má položit znovu pro `o` před `dy`: drží se po řádcích (f66r.54 a .55 proti .50 až .53) a přepíná skokem? Kmenů s oběma tvary je míň, napřed počty.

## Meze

- Verdikt registrace je „nerozhodnuto“; práh „drží“ (0,01) hlavní varianta minula o 0,004.
- Nula n pohne koncem 46 % slov, takže proti ní je vidět jen asi polovina toho, co se drží.
- Nastavení dodržované ve třetině případů a skok, který nezačíná s řádkem, jsou pod dosahem: první se čte jako volba, druhý jako drift. „Není to skok“ platí pro nastavení dodržované aspoň napůl a zarovnané na řádek nebo odstavec.
- B ruka 3, A ruka 1, N3 a rodina `ain` / `aiin` se neměřily (málo dvojic). Řádky „bez krajních slov“ a „bez prvních řádků“ pro ruku 2 samotnou také ne; pro B dohromady jsou post hoc.
- Drift na B dohromady je vedlejší řádek, ne verdikt; ruka 3 v něm zvlášť souzená není.
- Prahy tvaru (0,05 pro volbu, žádné pásmo mezi skokem a driftem) byly nastavené po třech pilotech na zasazených textech, před rukopisem; je to v registraci.
- Všechny stránky B kromě f66r jsou ZL; f66r je v jednotkách z `remotefox/cteni`, v ukázce z papíru.
- Konec je čtený z prvního čtení slova; kmen N4 slučuje `-ey` a `-eey` s `-y`, takže „`y`“ tu znamená `qoky`, `qokey` i `qokeey`.

## Jak to pustit

Z `data/`, jeden proces, každá část do 10 minut na jednom jádru (dohromady asi 20 minut):

```
cd data
export PYTHONPATH=../scripts:../workbench/b0/2026-11-24_meze:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-04_uprava:../workbench/b0/2026-12-04_fraze:../workbench/b0/2026-12-04_konec
timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-04_konec/test_ending_common.py -q
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part counts > results/2026-12-04_ending_held_by_stretch/counts_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part plants-1 > results/2026-12-04_ending_held_by_stretch/plants_1_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part plants-2 > results/2026-12-04_ending_held_by_stretch/plants_2_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part plants-3 > results/2026-12-04_ending_held_by_stretch/plants_3_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_held.py --part manuscript > results/2026-12-04_ending_held_by_stretch/manuscript_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_beside.py > results/2026-12-04_ending_held_by_stretch/beside_post_hoc_run.txt
~/voynich_venv/bin/python3 ../workbench/b0/2026-12-04_konec/ending_show.py > results/2026-12-04_ending_held_by_stretch/show_run.txt
```

Části `plants-*` ukládají řádky do `rows_plants-*.json`; část `manuscript` je načte, ověří registraci, a když kontrola neprošla nebo jednotka nemá dost dvojic, rukopis nezměří.

**Soubory:** `counts_run.txt` (počty úseků a dvojic, jen kmeny), `plants_1_run.txt` (registrace a sedm kontrolovaných zasazených textů po 20), `plants_2_run.txt` (síla: slabší nastavení, slepý skok, slabší drift), `plants_3_run.txt` (velikost: každá druhá a čtvrtá stránka), `manuscript_run.txt` (brána počtů, rukopis, tabulky po vzdálenosti, brána verdiktu), `beside_post_hoc_run.txt` (post hoc: bez krajních slov, bez prvních řádků, konec s během `e`), `show_run.txt` (f66r a f75r po řádcích, nejdelší úseky, přepnutí, skoky s kontextem; obě rodiny), `rows_*.json` (řádky částí pro bránu).
