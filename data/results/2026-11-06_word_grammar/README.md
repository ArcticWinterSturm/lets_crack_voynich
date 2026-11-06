# 2026-11-06 word_grammar

```toml
jmeno = "word_grammar"
datum = 2026-11-06
co = "Skladba slova po krocích (`A:B:Z`): první písmeno slova opíše jedna operace, prostřední druhá, poslední třetí; operace = řez položky pod nití na vlastním výstupním prstenci (1, 3, 4). Operace VM, plant bez výplně touž gramatikou, kontrola, f58r a f66r na vzorku 96 gramatik s rodinovou nulou; pak vlna celého seznamu 4 962 gramatik v poolu (w5abz) s poziční a rodinovou nulou."
otazka = "Čte některá gramatika `A:B:Z` (vstup q1–q4, 0–1 společný krok, A a Z zúžené inventářem, B ze všech) f58r nebo f66r líp než nejlepší gramatika téže rodiny čte text s jednotkami rozdanými mezi slova?"
mira = "dW = přečtená slova textu − jeho jednotek rozdaných mezi slova (I281); plná přes `scoring.score_program` (s dV), plochá z plochého čtení (nejlepší nastavení na odstavec, bez rovnáku, ±0,02 od plné)."
nula = "Rodinová: nejlepší gramatika vzorku na 4 textech s rozdanými jednotkami. Volná (`atoms`, jednotky kamkoli ve slovech) a poziční (jednotky jen v rámci pozice ve slově: první, prostřední, poslední, jediná)."
kontrola = "Planty bez výplně psané pravou gramatikou (2 gramatiky, příznivý a platný los, čisté a se 4 % chyb písaře) proti falešným gramatikám téhož základu; planty psané bez gramatiky; pravá gramatika přimíchaná mezi 96 (rodinová míra), volná i poziční nula. Registrace `box.control` u `word_grammar_control.py`."
skript = "scripts/bruteforcers/short_programs/word_grammar.py, word_grammar_control.py, word_grammar_family.py"
commit = "a9b4aee5"
verdikt = "ne v prostoru: všech 4 962 gramatik `A:B:Z` s q1–q4 a 0–1 krokem, role `first1`/`first2`/`sign`/`item`/`before`/`after` na prstencích 1, 3, 4; pásmo „nic“ na obou stránkách, nad rodinovou nulou na obou 0 gramatik, nejlepší gramatika přečte jen 0,24–0,31 slov"
vysledek = "Kontrola: pravá gramatika na plantu dW +0,60 až +0,89 proti `atoms`, nad všemi falešnými gramatikami; v rodině 96 první (+0,82 volná, +0,65 poziční nula; nejlepší nula +0,06 / +0,04). Rukopis s poziční nulou: f58r nejlepší +0,040 (nuly do +0,032), f66r +0,070 (nuly do +0,038), na každé stránce jiná gramatika, nic nad +0,2. S volnou nulou vyhrála na obou stránkách `q2+opposite+abz1z:first1.r1:sign.r4:after.r4` (+0,18 / +0,31), poziční nula ji srazí na +0,02 / +0,05: sbírala, jak voynichská slova začínají a končí. Vlna (4 962 gramatik, poziční nula): f58r nejlepší +0,056 (nuly do +0,075), f66r +0,115 (nuly do +0,066, z +5,4), obojí pod pásmem +0,2; nad rodinovou nulou na obou stránkách 0; nejlepší přečtou 0,24–0,31 slov, latinka skoro samé mezery."
fakta = ["I284"]
soubory = ["word_grammar_control_clean_run.txt", "word_grammar_control_slips_run.txt", "word_grammar_family_plant_run.txt", "word_grammar_family_f58r_run.txt", "word_grammar_family_f66r_run.txt", "word_grammar_family_plant_positional_run.txt", "word_grammar_family_f58r_positional_run.txt", "word_grammar_family_f66r_positional_run.txt", "word_grammar_wave_floor_run.txt"]
data_v_gitu = true
```

**Hypotéza** (RemoteFox 6. 11.: „první znak, co tvoří první část bucketu slova ciphertextu, třeba opisuješ jen jedno písmeno ze začátku. druhej třeba opisuješ písmeno pod nití. třetí půlku slova“). Slovo jsou 2–4 písmena, každé opíše jiná operace podle toho, kolikáté ve slově je. Čtenář vidí hranice slov, takže pozici zná. Gramatika `A:B:Z`: první písmeno A, prostřední B, poslední Z, slovo o jednom písmeni A (`abz`) nebo Z (`abz1z`). Operace: niť od znaku písmena na řadě na výstupní prstenec role a z položky, kterou protne, `item` (celá), `sign` (znak pod nití), `first1` / `first2`, `before` (začátek po niť), `after` (niť do konce). Bez výplně: každý znak slova vyrobí jedna z rolí.

**Operace VM** (`word_grammar.py`). Role je registr čtení VM2: na začátku slova volba A / jediné písmeno, po A a B volba „další písmeno je poslední“, slovo, které neskončí rolí Z (nebo jediným písmenem), neexistuje (`FAIL` v bloku `word`), skluz slovo zavře. Kniha ze tří knih rolí; tentýž kód čte (Viterbi), plant píše a rovnák narovnává. `reading.py`, `steps.py`, `plant.py` beze změny. Plant: slovo délky slova stránky v jednotkách; A, pak B, dokud by kus Z písmene délku nedosáhl, pak Z; písmeno, jehož kus v roli padne do mezery, vypadne. Testy `tests/bruteforcers/test_word_grammar.py` (kulatá cesta až na duplikáty, pořadí rolí, jiná gramatika čte méně, poziční rozdání).

**Kontrola měřidla I281** (`word_grammar_control_*_run.txt`, pravidlo zapsané předem):

| plant | pravda dW / dV proti `atoms` | falešné gramatiky téhož základu dW |
|---|---|---|
| G1 `q1+abz:first1.r3:sign.r1:item.r4` příznivý / platný, čistě | +0,796 / +6 783, +0,601 / +4 609 | −0,13 až +0,72 / −0,04 až +0,55 |
| G1 platný, 4 % chyb | +0,845 / +7 043 | +0,09 až +0,76 |
| G2 `q2+opposite+abz:before.r3:first2.r4:after.r4` příznivý / platný, čistě | +0,764 / +7 115, +0,831 / +7 777 | −0,10 až +0,73 / −0,04 až +0,67 |
| G2 platný, 4 % chyb | +0,885 / +8 790 | +0,12 až +0,58 (jedna shozená) |

Pravda čte nejvíc slov a má nejvyšší V ve všech šesti plantech. Nejblíž jsou příbuzní: jednopísmenné slovo jako Z místo A (+0,55 až +0,76) a prohozené B a Z u G2 (+0,37 až +0,73). Nula `words` je pro gramatiky slepá (dW 0 všude: rozdává jen přečtená slova).

**Neprošlý nulový plant (mez míry, ne chyba nástroje).** Plant psaný bez gramatiky `q2+opposite+thread3+before` čte G2 na dW +0,257 (pravidlo předem: žádná gramatika nad +0,15). Role A gramatiky G2 je přesně ten program, takže čte jednopísmenná slova (140 z 373) a první písmena. Totéž obráceně: na plantu G1 čte program bez gramatiky `q1+thread4+item` (= role Z) +0,21. Plant `q1+thread4+item` čte G1 na +0,003. Gramatika se sdílenou rolí tedy dá +0,2 až +0,45, celá pravda +0,6 až +0,9. Pásma pro rukopis (agentka kola, předem): ≥ +0,6 a nad rodinovou nulou = kandidát na celou gramatiku; +0,2 až +0,45 = možná jedna role (pak role samotné jako programy); pod +0,2 nic.

**Rodinová míra** (`word_grammar_family.py`): 96 gramatik losovaných ze seznamu vlny (4 962 po sloučení stejných knih; vstup q1–q4, společný krok žádný, `opposite`, `find1`, `find3`, `find4`; A ∈ {`first1` r3, `before` r3, `first1` r1, `sign` r1}, Z ∈ {`item` r4, `after` r4, `sign` r4, `first1` r1}, B ze všech 18). Statistika = nejlepší plochá dW vzorku; nula = totéž na 4 textech s rozdanými jednotkami, každý proti vlastnímu rozdání. Na plantu G1 (platný los, 4 % chyb) je pravda první: volná nula +0,823 proti nejlepší nule +0,062, poziční +0,649 proti +0,043.

| text | volná nula: nejlepší gramatika, dW, nejlepší ze 4 nul | poziční nula: totéž |
|---|---|---|
| plant G1 | pravda +0,823, +0,062 | pravda +0,649, +0,043 |
| f58r (373 slov) | `q2+opposite+abz1z:first1.r1:sign.r4:after.r4` +0,169 (plná +0,177, dV +1 235), +0,040 | `q3+opposite+abz1z:sign.r1:sign.r3:after.r4` +0,040, +0,032 |
| f66r (287 slov) | `q2+opposite+abz1z:first1.r1:sign.r4:after.r4` +0,296 (plná +0,310, dV +1 246), +0,045 | `q1+abz:before.r3:first2.r1:item.r4` +0,070, +0,038 |

S volnou nulou vyhrála na obou stránkách tatáž gramatika (první písmeno = první znak položky na 1, prostřední = znak pod nití na 4, poslední = od niti do konce položky na 4). Její role samotné jako programy na f66r: A shozená (čte < 50 písmen), B −0,038, Z −0,042; na plantu G1 byla druhá (+0,50). Poziční nula ji srazí na +0,019 (f58r) a +0,045 (f66r). Volná nula rozbije, jak slova začínají a končí, a gramatika, která konec slova píše koncem položky prstence 4 a začátek jedním znakem, to sebere. Je to struktura voynichských slov, ne stopa kola. Pro programy, které rozlišují pozici ve slově, je správná nula poziční. Pod poziční nulou je na rukopisu nejlepší gramatika na každé stránce jiná a jen o +0,008 / +0,031 nad nejlepší ze čtyř nul, hluboko pod +0,2.

**Vlna celého seznamu** (w5abz, 4 962 gramatik, f58r a f66r, plochá dW s poziční nulou, rodinová nula ze 4 rozdaných textů; `scripts/bruteforcers/short_programs_wordgrammar.py`, registrace `box.control` s pásmy předem, `word_grammar_wave_floor_run.txt`):

| stránka | nejlepší gramatika, dW | medián | nejlepší ze 4 nul | nejlepší − max nula | přečtená slova nejlepších | pásmo |
|---|---|---|---|---|---|---|
| f58r | `q1+abz:before.r3:sign.r4:item.r4` +0,056 | −0,008 | +0,037 / +0,037 / +0,075 / +0,029 | −0,019 (z +0,6) | 0,29–0,31 | nic |
| f66r | `q1+abz:before.r3:first2.r3:item.r4` +0,115 | 0,000 | +0,049 / +0,045 / +0,031 / +0,066 | +0,049 (z +5,4) | 0,24–0,28 | nic |

Nad rodinovou nulou na obou stránkách: 0 gramatik. f66r je nad čtyřmi nulami (z +5,4), ale o +0,05 při pásmu stopy od +0,2; jedna role by dala +0,2 až +0,45 (kontrola výš). Nejlepší gramatiky obou stránek začínají `q1+abz:before.r3:…` a končí rolí z prstence 4: to je inventář začátků a konců slov (`step_ops`: začátky z prstence 3, konce z prstence 4), ne čtení. Bez výplně musí pravá gramatika napsat skoro každé slovo; nejlepší přečtou 0,24–0,31, takže padají i na nutné podmínce pokrytí (I287). Latinka nejlepších tří (plná míra s volnou nulou I281, dW +0,08 až +0,17): f58r `retu et … as … retu`, `fie … s … asin de … tp … mfa asme o`, f66r `neet … net`, `tsi … ti`; skoro samé mezery.

**Žvatlání stránek** (sousední slova stejná / lišící se o jednotku): f58r 2 / 18, f66r 3 / 10. Kandidát volné nuly čte obě slova u 1 / 2 a 2 / 18 (f58r), 2 / 3 a 3 / 10 (f66r). Latinka nejlepších nečitelná (f66r `ibiide umde uilie taliim ilon ilide taliide talon ilide`); na plantu s platným losem a chybami písaře není čitelná ani pravda (`ta ta co tq useca to ruei`, jako I272), latinka tu tedy nic nezamítá.

**Meze:** vzorek 96 ze 4 962 gramatik (2 %) a pak celý seznam, jen 0–1 společný krok před nití role, jedna niť na roli (`thread1/3/4`), řezy jen `item`, `sign`, `first1`, `first2`, `before`, `after`; jen 4 nulové texty (maximum rodiny nad nimi je hrubé); jedna stránka na běh (klíč na stránku); jeho čtení s `sh` jako lavicí (čtení kódu před T139); plná míra `score_program` má jen volnou nulu; model chyb písaře je náš. Vlna celého seznamu stála ~28 jádro-hodin.

**Soubory:** `word_grammar_control_clean_run.txt`, `word_grammar_control_slips_run.txt` (kontrola), `word_grammar_family_{plant,f58r,f66r}_run.txt` (volná nula), `word_grammar_family_{plant,f58r,f66r}_positional_run.txt` (poziční nula), `word_grammar_wave_floor_run.txt` (vlna 4 962 gramatik, floor, latinka nejlepších tří).
