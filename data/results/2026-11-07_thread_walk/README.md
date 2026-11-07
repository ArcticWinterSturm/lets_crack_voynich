# 2026-11-07 thread_walk

```toml
jmeno = "thread_walk"
datum = 2026-11-07
co = "Krok 2b loupání posledního kroku (položka 10 vlákna kola; RemoteFox 7. 11.: „nepůjde jednou o 32° a podruhé o 84°. půjde po čtvrtkách a půlkách, nebo po znacích nadtím a podtím“, „to upřímně taky zapiš, že se krokovalo po znacích. dává mi to větší smysl.“, „počítej s tím, že může rotovat víc než jedno kolo“, slovo nese 2–4 písmena). Krok 2 (I292) ukázal, že kus z jednoho bloku na slovo nenapíše `qo-`, `ch-`/`sh-`, lavice ani dlouhá slova. Tohle zkouší nejjednodušší lidský postup, který to umí: nit chodí po sousedních znacích řady a písař opíše, co je pod ní na prstenci 1, 3 nebo 4. Zadání agentka kola z rozboru Fable."
otazka = "Chodí nit na kresleném kole kratší cestou než na rozdaném při stejném pokrytí? Je krok S (ve znacích řady), při kterém chůze napíše text bez výplně (pokrytí ≥ 0,95) a čtenář se stejným kolem ho přečte jednoznačně?"
mira = "Nit stojí na místě řady (68 míst, přes šev čtvrtin), mezi po sobě jdoucími kusy (ve slově i přes mezeru) se posune nejvýš o S míst, S = 0, 1, 2, 3, 5, ∞; kus pod nití z prstence 1, 3 nebo 4: celá položka, před nití (se znakem pod nití), za nití; bod niti ve znaku (začátek, střed, konec) je volba na kus; slovo 2–4 kusy; disk 12|34 (r3 + r4) drží řádek (f66r) nebo odstavec (f58r), 204 otočení zobáčkem na znak řady. Nejlepší cesta úseku: nejvíc napsaných slov (skluz = žádné slovo), mezi nimi nejméně ušlých míst. Pokrytí (souvislý text a popisky zvlášť), ušlá místa na napsané slovo, podíl kroků 0 / 1 / 2+, čtení na slovo z místa, kde cesta do slova vstoupila (podle pravidla) proti volnému čtení, remízy (víc nejkratších posloupností mezi vstupem a výstupem slova), špendlíky `q`, `p`, `ch`/`sh` na začátku kusu."
nula = "rozdané kolo (`angle_rings.dealt`, položky prstenců 1, 3, 4 rozdané mezi oblouky, řada stojí), týž model a S, nastavení vybrané znovu, 20 losů (u `best` 50); slova zamíchaná uvnitř řádku, 20 losů; `sign` (jeden glyf pod nití, libovolně kusů) jako negativní kontrola; S = ∞. Po kontrole přidaná kalibrace rozdané nuly: 5 cizích plantů (chůze S = 1 na rozdaných kolech mimo nulu, v tvaru měřeného textu), z kresleného kola proti týmž 20 rozdaným. Kritérium (do docstringu před rukopisem): rukopis platí jen tam, kde z kresleného kola proti rozdaným (pokrytí nahoru, cesta dolů) leží za z každého z pěti cizích plantů při témž S a nad zamíchanými slovy, a i pak nejvýš „slabé“."
kontrola = "plant chůze S = 1 na kresleném kole (tvar f58r po řádcích, 4 % lokálních chyb, bez výplně) prošel: S = 0 / 1 / 5 pokrytí 0,665 / 0,989 / 0,992, rozdané kolo při S = 1 0,70 až 0,76 (p 0,048), cesta při S = ∞ 1,0 místa na slovo proti 3,9 až 4,9; VM najde místo niti u 0,63 kusů (±1 u 0,88). Plant psaný rozdaným kolem neprošel: kreslené kolo ho přečte líp než 20 jiných rozdaných kol (I295), proto kalibrace cizími planty. I290: okno místa 42 až 55 ano, při −30° první čtyři slova z jedné niti; celý řádek až při S = 5 (8/8, 22 až 26 míst), Fable 10,1 kliku v jiné jednotce. VM2 a prohledání v numpy dávají stejnou hodnotu ve všech osách (test)."
skript = "scripts/bruteforcers/short_programs/thread_walk.py (`control`, `calibrate`, `measure`, `best`, `demo`); čtenář VM2 reading.py (`thread_walk_reader`, `thread_walk_model`)"
commit = "f34b8b4f"
verdikt = "ne"
vysledek = "Chůze niti po znacích vnější vrstvu nevysvětluje. Kreslené kolo nechodí kratší cestou než rozdané (f66r spíš delší, z +0,95 při S = 5 a +1,32 při S = ∞; f58r stejně), pokrytí 0,95 nedá žádné S ≤ 5 (f66r 0,83, f58r 0,76) a čtenář nečte jednoznačně (medián 9 čtení na slovo při S = 1, 108 při S = 5). Kritérium splní jen f58r při S = 5, jedna z 24 buněk, kde se délka cesty od nul neliší."
fakta = ["I294", "I295"]
soubory = ["control_run.txt", "calibrate_f66r_line.txt", "calibrate_f66r_line_34.txt", "calibrate_f58r_paragraph.txt", "calibrate_f58r_paragraph_34.txt", "measure_f66r_line.txt", "measure_f58r_paragraph.txt", "best_f66r_line_S1.txt", "best_f66r_line_S5.txt", "best_f58r_paragraph_S5.txt", "demo_S1.txt", "demo_S5.txt", "positions_f66r_line_S1.jsonl", "positions_f66r_line_S5.jsonl", "positions_f58r_paragraph_S5.jsonl"]
data_v_gitu = true
```

**Operace.** Písař otočí disk (prstence 3 a 4 spolu) tak, že zobáček míří na znak řady, a drží ho přes řádek nebo odstavec. Nit položí na místo řady, opíše kus pod ní (celou položku, nebo část před nití či za nití) z prstence 1, 3 nebo 4. Pak nit posune nejvýš o S znaků a opíše další kus. Slovo jsou 2 až 4 takové kusy. Nit jde dál i přes mezeru. Skluz (slovo, které nejde napsat) nit uvolní.

Ve VM2 je nit stav, písmeno je krok niti (−8 až +8), otočení je díra a bod a blok jsou volby písaře. Hodnota cesty je minus ušlá místa a minus 1000 za skluz. Prohledání 204 otočení počítá totéž v numpy, test drží shodu ve všech osách.

**Kontrola.**

| plant | čte | S = 0 | S = 1 | S = 5 | S = ∞ | cesta S = ∞ (místa na slovo) |
|---|---|---|---|---|---|---|
| chůze S = 1, kreslené kolo | kreslené | 0,665 | 0,989 | 0,992 | 0,995 | 1,0 |
| týž | 20 rozdaných | | 0,70 až 0,76 | | 0,954 až 0,995 | 3,9 až 4,9 |
| chůze S = 1, rozdané kolo | kreslené | | 0,812 | | 0,989 | 2,88 |
| týž | 20 jiných rozdaných | | 0,764 až 0,804 | | 0,973 až 0,989 | 2,90 až 4,03 |

Kreslené kolo s rovnoměrně rozloženými glyfy (konstrukce nuly bez zamíchání) přečte cizí plant stejně (0,812, 2,91), takže výhodu nenese šířka glyfů, ale rozmístění kusů (I295). Čtenář plantu najde pravé nastavení u 0,42 řádků, do 2° (uvnitř jednoho znaku) u 0,68.

**Kalibrace a rukopis.** z kresleného kola proti 20 rozdaným, vedle z pěti cizích plantů. Rozsahy jsou min .. průměr .. max.

f66r po řádcích (287 slov, 32 řádků):

| S | pokrytí | rozdané | z | z cizích plantů | zamíchaná (p) | místa na slovo | rozdané | z | z cizích plantů | popisky |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0,401 | 0,355 .. 0,382 .. 0,404 | 1,28 | −0,97 / 0,40 / 2,39 / 0,01 / 0,08 | 0,383 .. 0,418 (0,52) | 0 | 0 | – | – | 0,333 |
| 1 | 0,568 | 0,495 .. 0,544 .. 0,578 | 1,18 | 0,53 / 1,33 / 3,25 / 0,34 / 0,18 | 0,547 .. 0,578 (0,48) | 0,785 | 0,634 .. 0,79 .. 0,957 | −0,06 | 0,83 / −0,99 / −0,74 / 0,58 / 1,49 | 0,352 |
| 2 | 0,655 | 0,585 .. 0,639 .. 0,679 | 0,57 | 0,11 / 0,28 / 0,79 / 0,55 / 0,16 | 0,638 .. 0,669 (0,52) | 1,585 | 1,401 .. 1,75 .. 2,047 | −0,98 | −1,15 / −1,29 / −2,52 / 1,27 / 1,12 | 0,352 |
| 3 | 0,718 | 0,624 .. 0,713 .. 0,767 | 0,12 | 0,71 / 0,76 / 0,90 / 1,52 / 1,12 | 0,693 .. 0,735 (0,62) | 2,408 | 1,911 .. 2,716 .. 3,202 | −1,02 | 0,96 / 0,69 / −1,92 / 2,10 / 1,83 | 0,352 |
| 5 | 0,826 | 0,690 .. 0,806 .. 0,871 | 0,42 | 0,22 / 1,73 / 2,81 / 1,33 / 0,72 | 0,805 .. 0,843 (0,62) | 4,781 | 3,54 .. 4,358 .. 5,339 | 0,95 | −1,45 / 1,20 / 1,21 / 0,75 / 0,84 | 0,389 |
| ∞ | 0,976 | 0,781 .. 0,926 .. 0,976 | 0,76 | 0,58 / 1,58 / 0,94 / 1,31 / 1,37 | 0,976 (1,0) | 9,039 | 4,656 .. 7,541 .. 10,051 | 1,32 | 0,51 / −0,92 / −1,78 / −0,76 / 0,17 | 0,389 |

f58r po odstavcích (373 slov, 3 odstavce, nit na novém řádku volná):

| S | pokrytí | rozdané | z | z cizích plantů | zamíchaná (p) | místa na slovo | rozdané | z | z cizích plantů |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0,292 | 0,255 .. 0,273 .. 0,290 | 1,81 | 0,22 / 2,68 / 0,90 / −0,66 / −0,29 | 0,284 .. 0,314 (0,95) | 0 | 0 | – | – |
| 1 | 0,458 | 0,405 .. 0,432 .. 0,464 | 1,80 | −0,46 / 1,46 / 1,21 / 0,58 / 0,30 | 0,445 .. 0,464 (0,38) | 0,883 | 0,689 .. 0,818 .. 0,921 | 0,88 | −1,21 / 2,68 / −1,22 / 0,59 / 1,05 |
| 2 | 0,560 | 0,499 .. 0,542 .. 0,568 | 0,82 | 0,39 / 0,56 / 0,72 / 1,00 / 0,17 | 0,544 .. 0,574 (0,67) | 1,78 | 1,465 .. 1,774 .. 2,048 | 0,04 | 2,39 / −1,22 / −1,22 / −0,56 / 0,79 |
| 3 | 0,635 | 0,582 .. 0,618 .. 0,657 | 0,83 | 0,07 / 0,96 / 0,82 / 1,37 / 0,88 | 0,627 .. 0,660 (0,81) | 2,612 | 2,354 .. 2,7 .. 3,031 | −0,43 | −0,48 / −0,21 / −1,66 / 1,04 / 2,85 |
| 5 | 0,761 | 0,670 .. 0,718 .. 0,748 | 2,24 | −0,66 / 2,18 / −0,06 / 1,74 / 1,21 | 0,740 .. 0,759 (0,048) | 4,472 | 3,865 .. 4,389 .. 5,177 | 0,27 | 0,59 / −0,23 / −0,34 / 0,72 / 0,29 |
| ∞ | 0,941 | 0,826 .. 0,907 .. 0,944 | 1,02 | 1,66 / 2,04 / 1,44 / 1,34 / 0,42 | 0,941 .. 0,944 (1,0) | 1,889 | 0,939 .. 4,094 .. 7,455 | −1,62 | 1,40 / −0,01 / 1,57 / 0,78 / −0,41 |

Kritérium splní jen f58r při S = 5 v pokrytí: z 2,24 (2,39 při 50 losech, p 0,02) proti nejvýš 2,18 u cizích plantů, nad zamíchanými slovy těsně (p 0,048). Je to jedna z 24 buněk (2 texty × 6 S × pokrytí a cesta) a délka cesty se tam od nul neliší (z 0,27). U f58r při S = ∞ je cesta kratší než u rozdaných (z −1,62, za všemi cizími planty), ale ne než u zamíchaných slov (p 0,48).

Negativní kontrola `sign` (glyf po glyfu, libovolně kusů): f66r 0,42 / 0,79 / 0,91 / 0,99 / 1,0 / 1,0, f58r 0,35 / 0,72 / 0,90 / 0,96 / 1,0 / 1,0 při S = 0 / 1 / 2 / 3 / 5 / ∞. Samo pokrytí tedy nic nerozliší. Kusy 1–N místo 2–4 přidají 0,03 až 0,1 pokrytí a nad rozdané kolo se nedostanou.

**Čtenář a osy** (nejlepší běh, 50 losů rozdaného kola):

| text, S | pokrytí (rozdané p) | kroky 0 / 1 / 2+ | čtení na slovo (medián, jediné) | volně | remízy | nastavení v remíze na úsek |
|---|---|---|---|---|---|---|
| f66r po řádku, S = 1 | 0,568 (0,12) | 0,59 / 0,41 / 0 | 9, 0,117 | 60 429, 0 | 0,72 | 1 až 9 (průměr 1,9) |
| f66r po řádku, S = 5 | 0,826 (0,45) | 0,29 / 0,24 / 0,47 | 108, 0,008 | 63 770, 0 | 0,83 | 1 až 4 |
| f58r po odstavci, S = 5 | 0,761 (0,02) | 0,27 / 0,26 / 0,47 | 115,5, 0,007 | 76 431, 0 | 0,86 | 1 až 2 |

Osy (dvojice před + za jako celá položka, nit po skluzu stojí, jen střed znaku, 1–N kusů, u f58r nit přes řádek) nic nepřevrátí. Žádná nedá kreslenému kolu kratší cestu. Pokrytí nad z 2,18 mají jen osy téže buňky f58r při S = 5: dvojice jako položka 2,46 (10 losů), nit přes řádek 2,38, jen střed znaku 2,98 (pokrytí 0,58). Na f66r při S = 5 má střed znaku z 2,11, ostatní osy pod 1.

**Špendlíky.** `q` je jen na prstenci 1 v `qokar` (místa 52, 53). `p` je na prstenci 1 v `pchchy` (37, 38) a také v `opaiin` (41); zadání mělo jen `pchchy`. Kusy začínající `ch` dávají kromě `chedaiin` a `chety` (r3) i části za nití `soefchees` a `pchchy` (r1) a `ofchey` a `tchor` (r3).

Řádky 1 a 2 f66r jako jeden úsek s nití přes řádek, S = 5 (`demo_S5.txt`):
- Kreslené kolo: `p` řádku 1 leží na `r` q3 (37) a `qok` řádku 2 na `l`/`d` q4 (52, 53). Mezi posledním `p` (`ypches`) a prvním `q` (`qokeedar`) ujde nit 34 míst, předpověď byla ~16. Mezilehlá slova `okedals` (34–38), `sair` (29–34) a `shekey` (33–48) ji stáhnou do q2 a q3 a pak zase nahoru. Napíše 15/18 slov za 105 míst.
- Nejlepší z 20 rozdaných kol: `p` na `l` q1, `q` na `171` q1. Napíše 14/18 slov za 71 míst.
- Při S = 1 nit ke `qok` řádku 2 nedojde (8/18).

**Ukázka, f66r ř. 4 (I290), S = 5, kreslené kolo.** Nastavení 64: zobáček `v` prstence 4 míří na `170` q4, disk −28,57° = −5,4 znaku řady.
- `qokeeody`: nit na `d` q4 (místo 53, začátek znaku), r1 `qok` (z `qokar`, před nití); nit na `d` q4 (konec znaku), r4 `eeody` (z `oteeody`, za nití).
- `qokeody` (dvakrát): `qok` na `d` q4, nit o znak dál na `r` q4 (54), r4 `eody`.
- `qokar`: `qok` na `d` q4, pod touž nití r1 `ar`.
- `sheky`: nit o 4 zpět na `e` q3 (49), r4 `shek` (před nití); nit na `172` q3 (50), r4 `y`.
- `qokeeody`: zpět na `d` q4 (+3), `qok` + `eeody`.
- `okedy`: `y` q3 (48), r1 `oke` (z `okeey`); `s` q3 (45), r1 `dy` (z `karody`).
- `kodary`: `169v` q3 (43) r1 `k`; `p` q3 (42) r4 `o`; `169v` q3 r3 `dar` (z `kedar`); `s` q3 r1 `y`.

Řádek je 8/8 za 26 míst. Nejlepší z 20 rozdaných kol (`q` na `171` q1) ho píše za 57 míst. Přes celou stránku ale rozdíl mizí (rozdané p 0,45). Při −30° přesně napíše jedna nit na `d` q4 první čtyři slova bez kroku. Celý řádek je 8/8 až při S = 5 (22 míst), při S ≤ 3 jen 7/8 slov. Fable má 10,1 kliku. Jednotky se liší: Fable bere nit jako rozsah úhlů a mezi překrývajícími se rozsahy počítá 0, tady nit stojí na znaku a platí se každé místo. Totéž slovo po slovu pro ř. 1, 2 a f58r odst. 1, vedle nejlepšího rozdaného kola, je v `demo_S1.txt` a `demo_S5.txt`.

**Meze:**
- Neměřeno: f66r po odstavcích (špendlíky přes řádek jen v ukázce), otočení na hranice znaků (na I290 nic nemění: −31,16° a −25,57° dají totéž co −30°), dva otočné disky 12|3|4, otočení disku uvnitř řádku, 10 cizích plantů.
- Pět cizích plantů je na rozdělení málo. Kritérium proto nemá rozdělení a verdikt je nejvýš „slabé“.
- Osa `item` jen proti 10 losům (prohledání je desetkrát pomalejší).
- Čtení a remízy čtenáře se počítají pod nejlepším nastavením úseku, ne přes všechna nastavení.
- Nastavení jen zobáčky na znaky řady (204 otočení 12|34).
- Jeho čtení, `ch` a `sh` znaky kola, f66r textové řádky z papíru, popisky f66r zvlášť (každý svůj úsek).

**Soubory:**
- `control_run.txt`: plant na kresleném a rozdaném kole, I290;
- `calibrate_<text>.txt`, `calibrate_<text>_34.txt`: cizí planty 0–2 a 3–4;
- `measure_<text>.txt`: S po řadě proti rozdaným kolům, zamíchaným slovům, `sign`, popiskům;
- `best_<text>_S<k>.txt`: nejlepší běh s 50 losy, čtenář, špendlíky, osy;
- `demo_S1.txt`, `demo_S5.txt`: ukázka slovo po slovu, kreslené kolo vedle nejlepšího rozdaného;
- `positions_<text>_S<k>.jsonl`: posloupnost poloh, řádek na kus (místo, znak a čtvrtina, prstenec, řez, bod, kus, krok, nastavení, otočení).
