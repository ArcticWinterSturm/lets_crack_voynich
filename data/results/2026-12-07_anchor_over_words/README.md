# 2026-12-07 anchor_over_words

```toml
jmeno = "anchor_over_words"
datum = 2026-12-07
co = "Tři rodiny čtení „kmen je kotva na kole, úpravy slov říkají, kam od ní“: A běh sousedních slov na jedné kotvě jako jednotka (jen změřeno, nepostaveno), B písmeno = abeceda[(místo kotvy + posun z číslic úprav k slov) mod 17] pro k = 2, 3, C kmen dá paprsek, složka úpravy prstenec a slovo je znak, který na tom paprsku a prstenci leží v nakreslené poloze kola f57v"
otazka = "Dá se souvislý úsek jedné ruky přečíst jako jazyk, když (B) k sousedních slov nese jedno písmeno na místě kotva + posun daný číslicemi jejich úprav, nebo (C) každé slovo je znak pod paprskem své kotvy na prstenci, který jmenuje jeho úprava? A stojí sousední slova na jedné kotvě častěji, než dá náhoda (A)?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložených stránkách; u A podíl sousedů řádku se stejnou kotvou a podíl slov v bězích délky 1 až 5+"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním a vlastním během řešiče: `line` (vnitřní slova řádku v novém pořadí), `adjust` (úpravy rozdané mezi slova téhož kmene na stránce), `r2_order` (17 míst řady v náhodném pořadí), u C navíc `matched` (položky prstenců 1, 3, 4 rozdané mezi místa položek se stejným počtem znaků); u A 500 losů slov řádku v novém pořadí"
kontrola = "sonda síly a brána se zasazenou latinou před rukopisem, plant psaný týmž pravidlem slovy rukopisu na jeho tvar: B přečten v 46 ze 72 buněk na 12 stranách (obě ruce u 17 z 36 os), C ve 12 z 18 (obě ruce u 4 z 9 os); na 6 a 3 stranách projde 4 ze 14 pohledů, na f57r + f66r žádný"
skript = "workbench/b0/2026-12-07_spoj/spoj_run.py (společné spoj_common.py a spoj_text.py; běhy run_lengths.py, mez entropie ring_entropy.py, ukázka spoj_show.py, díly pro pool spoj_pool.py); komponenty scripts/box/battery/stem_runs.py a scripts/box/wheel/rays.py"
commit = "viz git log"
verdikt = "ne (B: 19 pohledů, C: 6 pohledů, 12, 6 a 3 strany ruky 2 a ruky 3, latina): žádný z 25 pohledů, které brána poznala, nečte. A nepostaveno: běhy na jedné kotvě nejsou nad zamíchaným řádkem (ruka 2 je pod ním, ruka 3 o 1 až 2 procentní body nad). 41 pohledů nerozhodnuto (plant nepřečten), mezi nimi celé f57r + f66r"
vysledek = "rukopis: C i E nad všemi 20 losy všech nul v 0 z 50 buněk; C samo nad všemi nulami v 0 z 50, E samo v 0 z 50. Na 12 stranách B: C −4,62 až −5,08, E 0,34 až 0,47 (nuly C −4,61 až −5,04, E 0,39 až 0,44; planty C −3,19 až −3,77, E 0,65 až 0,85). C: C −4,28 až −4,70, E 0,37 až 0,42 (nuly C −4,22 až −4,73; planty C −3,15 až −3,23, E 0,74 až 0,82). Běhy: stejná kotva `tall` u sousedů řádku 0,166 v ruce 2 (nula 0,181, z −3,0) a 0,198 v ruce 3 (nula 0,187, z +2,5)"
fakta = []
soubory = ["registration.json", "plant.jsonl", "manuscript.jsonl", "run_lengths_run.txt", "ring_entropy_run.txt", "gate_run.txt", "profiles_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_A_runs_run.txt", "show_B_k2s4_line_first_tall_run.txt", "show_B_k3e_line_first_tall_run.txt", "show_C_e_tall_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev spoj_1207), 7. 12. 2026"
```

**Odkud zadání.** Obraz vnější čtenářky ze 7. 12. 2026 (`remotefox/remotefox_otoceni_a_uprava.md`, oddíl 7): písař nechá prst na nosném kmeni a na slovech za sebou nakliká drobné úpravy, kmen dá výchozí místo na kole a úprava říká, „o kolik míst (nebo na který prstenec)“ se od něj posunout. Není to teze RemoteFoxe; ten k obrazu 7. 12. napsal „jo, souhlasim; tohle je moje intuice dva mesice, jen nevim jak“ a dal slovo ho zkusit. Navazuje na dvě čtečky téhož dne, každou s polovinou obrazu: `2026-12-07_grouped_edit_reader` (I421: písmeno v úpravách 2 až 4 slov, kmen zahozený) a `2026-12-07_anchor_shift_reader` (I422: jedno písmeno na slovo na místě kotva + posun). Tady je spojení obou a druhá půlka věty o prstenci.

**Výsledek:** ne. Rukopis nestojí nad nulami v žádné z 50 buněk (25 pohledů × obě ruce); planty téhož tvaru čtečka B vrací z 0,93 až 1,00 písmen a brána je pozná. Rodina A se nestavěla: jednotka „běh na jedné kotvě“ se v textu nevyskytuje častěji, než dá pořadí slov řádku rozdané náhodně.

**Meze:** jen latina; jeden klíč na úsek (klíč, který se mění po stránce, čtečky nevidí); kmen N4 a úprava podle `box.battery.edit_digits`, první čtení slova z `box.sources`; fáze skupin pevně nula na začátku řádku nebo odstavce; u C jedna čtvrť kola na úsek a pevná poloha disků; f57r + f66r, osy se součtem kotev při k = 3 a pohled `k2s8` nerozhodnuto; jedno semínko na buňku.

## A. Běh na kmeni: změřeno, nepostaveno

`run_lengths_run.txt` (`run_lengths.py`, bez čtečky). Sousedé uvnitř řádku; nula = 500 losů slov řádku v novém pořadí (`line` všechna, `inner` krajní slova na místě). Kotva je místo znaku kmene na řadě prstence 2 (`box.battery.stem_runs`, pravidla jako I422).

| | ruka 2 (4 481 slov) | nula `inner` | z | ruka 3 (5 589 slov) | nula `inner` | z | f57r + f66r (376) | nula `inner` | z |
|---|---|---|---|---|---|---|---|---|---|
| stejný kmen N4 | 0,038 | 0,041 | −1,2 | 0,033 | 0,032 | +0,9 | 0,021 | 0,021 | −0,0 |
| stejná kotva `tall` | 0,166 | 0,181 | −3,0 | 0,198 | 0,187 | +2,5 | 0,234 | 0,236 | −0,1 |
| stejná kotva `first` | 0,145 | 0,160 | −3,3 | 0,160 | 0,152 | +1,9 | 0,189 | 0,193 | −0,3 |
| stejná kotva `last` | 0,300 | 0,320 | −4,2 | 0,259 | 0,249 | +2,6 | 0,399 | 0,370 | +1,9 |

Podíl slov v bězích délky 1 / 2 / 3 / 4 / 5+ (kotva `tall`): ruka 2 0,738 / 0,180 / 0,056 / 0,019 / 0,007 proti nule 0,714 / 0,198 / 0,060 / 0,019 / 0,008; ruka 3 0,695 / 0,181 / 0,075 / 0,032 / 0,017 proti 0,707 / 0,187 / 0,065 / 0,025 / 0,016.

- Sousedů se stejnou kotvou je pětina až třetina, ale tolik jich dá samo složení řádku. V ruce 2 jich je **méně** než v zamíchaném řádku (z −3,0 až −4,2 proti `inner`), v ruce 3 o 1 až 2 procentní body víc (z +1,9 až +2,6), na f57r + f66r stejně (jen u `last` z +1,9).
- Proto se čtečka s během jako jednotkou nestavěla (podmínka ze zadání: běhy nad zamíchaným textem). Že by písař držel prst na kmeni a jen klikal úpravy, v pořadí slov vidět není; `f66r.54` (osm slov na kotvě `k`, `show_A_runs_run.txt`) je řádek složený skoro jen ze slov s `k`, ne stopa pravidla.

## Jak se čte (B a C)

- **Text** z `box.sources`, první čtení slova. Ruka 2 f75r až f80v, ruka 3 f103r až f108v; krátké úseky prvních 6 a 3 strany a f57r + f66r. Stránky střídavě: liché učení, sudé odložené.
- **Kotva** = místo (1 až 17) znaku kmene N4 na řadě prstence 2 (`o l d r v x k m f/p 169v t s 170 171 y e 172`): `tall` první vysoký znak kmene, jinak první znak, který na řadě je; `first`; `last`. Kmen bez znaku řady (`ch`, `sh`, rodina `a`, lavice; 2,8 % slov ruky 2, 7,3 % ruky 3) má u B jedno hledané místo, u C vlastní znak na každý prstenec.
- **B, kotva + seskupení.** Slova řádku nebo odstavce (osa `reset`, fáze nula na jeho začátku) se berou po k; slova, která na konci zbydou, nic nenesou (0,6 až 12 % slov, sloupec `idle`). Skupina je jedno písmeno: abeceda[(místo + posun(symbol)) mod 17]. Symbol je k číslic úprav podle pohledu `box.battery.edit_digits` (pohledy ruky z jejích učicích stránek; `k2s4` konec `-` | `y` | `dy` | `ain aiin`, `k3e` počet `e` 0 | 1 | 2 a víc, …). Místo je kotva prvního slova (`first`), nebo součet míst kotev všech k slov mod 17 (`sum`). Posun každého symbolu (kterýkoli ze 17), místo holého kmene a pořadí abecedy na řadě se hledají (`box.battery.additive_key`, kotvy dané).
- **C, na který prstenec.** Kotva dá paprsek (střed položky řady v jedné ze čtyř čtvrtí kola), jedna složka úpravy dá prstenec (osa `part`: předpona `- o qo y`, počet `e` 0 1 2 3, nebo konec `- y dy ain/aiin`; čtyři hodnoty, čtyři prstence) a slovo je znak, který na tom paprsku a prstenci leží v nakreslené poloze (`box.wheel.rays`; prstenec 2 je řada sama). Tabulka hodnota → prstenec (24) a čtvrť (4) se hledají: pro každou z 96 možností klíč znak → jedno ze 17 písmen (`box.battery.many_to_one`), bere se nejlepší skóre učicích stránek počítané přes třídy (místo, hodnota), aby šlo pod každou tabulkou o týž text. Nejdřív rychlé hledání všech 96, plné jen šesti nejlepších.
- **Konec je baterie:** odložená písmena jako `decrypt.Reading` (úsek = stránka, jednotka jedno místo, nepřečtená skluz), `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Přečteno** = C i E nad všemi 20 losy každé nuly osy. z (`decrypt.z_against`, v σ nul) je vedle a nerozhoduje.
- **Plant:** latina psaná týmž pravidlem na tvar úseku jeho vlastními slovy (vazba úpravy na kmen zůstává). B: zásobou jsou skupiny úseku, klíč téhož druhu se proloží tak, aby skupiny každého písmene dávaly podíl písmene v jazyce, písmeno píše skupina losovaná podle četnosti. C: náhodná tabulka a čtvrť, klíč znak → písmeno (znaky od nejčastějšího, každý písmenu, kterému nejvíc chybí). Knoflíky písaře (stejná třída pro opakované písmeno, prst zůstane, jednotka dvakrát) se nastaví na podíly stejných sousedních jednotek v rukopisu. Vedle: 5 % lokálních chyb (půl špatná jednotka, půl prohozená sousední slova řádku).

Jak moc se plant liší od rukopisu (`profiles_run.txt`; rukopis / plant, 12 stran):

| | tříd slov | entropie tříd | entropie úpravy po kmeni | entropie jednotek čtečky | stejné slovo vedle | stejná kotva vedle | odchylka písmen |
|---|---|---|---|---|---|---|---|
| ruka 2, B `k2s4` řádek `first` `tall` | 1 116 / 831 | 8,38 / 8,17 | 1,39 / 1,34 | 6,49 / 6,46 | 0,013 / 0,010 | 0,166 / 0,163 | 0,03 |
| ruka 3, B `k2s4` řádek `first` `tall` | 1 904 / 1 399 | 9,44 / 9,20 | 1,38 / 1,30 | 6,22 / 6,22 | 0,011 / 0,007 | 0,198 / 0,176 | 0,05 |
| ruka 2, B `k3e` řádek `first` `tall` | 1 116 / 893 | 8,38 / 8,27 | 1,39 / 1,32 | 6,95 / 6,84 | 0,013 / 0,011 | 0,166 / 0,159 | 0,03 |
| ruka 2, C počet `e`, `tall` | 1 116 / 816 | 8,38 / 8,32 | 1,39 / 1,28 | 4,22 / 4,40 | 0,013 / 0,013 | 0,166 / 0,114 | 0,44 |
| ruka 3, C počet `e`, `tall` | 1 904 / 1 308 | 9,44 / 9,08 | 1,38 / 1,25 | 4,29 / 4,49 | 0,011 / 0,014 | 0,198 / 0,074 | 0,37 |
| ruka 2, C předpona, `first` | 1 116 / 804 | 8,38 / 8,34 | 1,39 / 1,41 | 3,68 / 3,98 | 0,013 / 0,016 | 0,145 / 0,085 | 0,48 |

Plant B drží profil rukopisu (méně tříd, protože vzácné skupiny se losují s vracením). Plant C ho nedrží a držet nemůže: kotva je u C skoro celé písmeno, takže latina si četnosti kotev vynutí (odchylka přes devět os 0,10 až 1,05 = součet rozdílů mezi slovy písmene a jeho podílem v jazyce, v podílu slov; stejná kotva vedle 0,05 až 0,14 proti 0,14 až 0,30).

> ?? Levnější vysvětlení u C, spočítané před čtečkou (`ring_entropy_run.txt`, `ring_entropy.py`): znak pod paprskem je funkce třídy (místo kotvy, hodnota složky), takže entropie znaků nemůže být větší než entropie těch tříd, a písmeno je funkce znaku. Latina má na 17 písmenech 3,85 bitu (italština 3,81, okcitánština 3,80, středohornoněmčina 3,76). Rukopis má přes všech 96 tabulek a čtvrtí nejvýš 3,10 až 3,86 bitu na znak v ruce 2 a 3,47 až 3,92 v ruce 3; nad 3,85 se dostanou jen osy konec × `first` (obě ruce) a konec × `tall` (ruka 3). Pevná poloha kola s jedním znakem na slovo tedy na většině os nemá čím jazyk nést.

## Sonda síly a brána

`plant.jsonl`, `gate_run.txt`. Sonda = text plantu a nula `line`; buňka, jejíž C nestojí nad všemi losy `line`, dál nejde. Písmen zpět = podíl přečtených odložených jednotek přečtených jako písmeno plantu.

| rodina, délka | buněk | sonda | přečteno | písmen zpět (přečtené) | C / E přečtených |
|---|---|---|---|---|---|
| B, 12 stran | 72 | 59 | 46 | 0,11 až 1,00 | −3,19 až −4,77 / 0,48 až 0,85 |
| B, 6 a 3 strany | 16 | 8 | 5 | 0,99 až 1,00 | −3,11 až −3,34 / 0,76 až 0,91 |
| B, f57r + f66r | 4 | 1 | 0 | (0,03 až 0,21) | |
| B, 12 stran, 5 % chyb | 8 | 8 | 6 | 0,78 až 0,94 | −3,46 až −4,13 / 0,54 až 0,72 |
| C, 12 stran | 18 | 18 | 12 | 0,64 až 1,00 | −3,15 až −3,23 / 0,72 až 0,82 |
| C, 6 a 3 strany | 12 | 12 | 6 | 0,32 až 1,00 | −3,19 až −3,39 / 0,71 až 0,78 |
| C, f57r + f66r | 3 | 1 | 0 | (0,28 až 0,99) | |
| C, 12 stran, 5 % chyb | 6 | 6 | 2 | 0,93 | −3,39 až −3,42 / 0,68 až 0,69 |

- **B s kotvou prvního slova má sílu** u `k2s4`, `k2s6`, `k3prefix`, `k3e` a na odstavci i `k3ending`, `k3sum`: 34 buněk registrovaných pohledů vrací 0,93 až 1,00 písmen, nejnižší z 3,6 (C) a 4,1 (E).
- **Součet kotev** projde jen tam, kde je tříd málo (`k2s4`, `k3prefix` po řádku); jinde čtečka klíč nenajde (písmen zpět 0,05 až 0,18): součet rozprostře skupiny po všech 17 místech a volná první fáze hledání má na třídu příliš málo slov. `k2s8` (64 symbolů) nenajde ani s kotvou prvního slova. To je mez hledání, ne výpověď o rukopisu.
- **C:** plant se vrací (0,64 až 1,00), ale nuly `r2_order` a `matched` leží blízko (C nul −3,43 až −4,16 proti −3,2 u plantu): pevná poloha kola je pevná záměna, kterou hledání zčásti dožene i na rozdaném kole. Čtyři osy z devíti projdou v obou rukou; nejslabší registrovaný plant má z 2,0 (C) a 2,2 (E) na 12 stranách a 0,9 a 1,0 na 6 stranách.
- **f57r + f66r:** 26 až 41 odložených jednotek u B, 87 slov u C; plant nepřečten nikde, úsek je nerozhodnutý a na rukopisu se nepouštěl.
- Jedna buňka B projde pravidlem s 0,11 písmen zpět (`k3ending` odstavec `sum`, ruka 3; C −4,77 těsně nad nulami); její druhá ruka neprošla, pohled registrovaný není. Pravidlo samo tedy občas pustí i nečtený plant; proto se chtějí obě ruce.

## Registrace

`registration.json` (sha256 `bb586ed0…`), zapsaná po bráně a před prvním během čteček na rukopisu, s otisky 18 souborů a čtecí vrstvy; `spoj_run.py manuscript` a `verdict` ji ověřují. Vlastní soubor s otisky jako u I422. 25 pohledů (osa × délka), každý s plantem přečteným ve všech jednotkách délky: B 17 na 12 stranách, 1 na 6 a 1 na 3; C 4 na 12 stranách a 2 na 6. 41 pohledů nerozhodnuto (seznam v poli `undecided`). Měření běhů (A) proběhlo před stavbou čteček a rozhodlo jen o tom, že se A nestaví.

## Rukopis

`manuscript.jsonl`, `manuscript_run.txt`, `verdict_run.txt`; 50 buněk, jednou.

**Verdikt podle registrace: ne.** Čte 0 z 25 pohledů.

Kolik z 20 losů každé nuly leží pod rukopisem (nejméně / medián / nejvíc přes osy a nuly) a z:

| rodina, úsek | buněk | C | z u C | E | z u E | nepřečteno |
|---|---|---|---|---|---|---|
| B, ruka 2, 12 stran | 17 | 1 / 14 / 19 | −1,8 až +1,7 | 2 / 12 / 20 | −1,3 až +2,4 | do 0,5 % |
| B, ruka 3, 12 stran | 17 | 0 / 8 / 20 | −3,0 až +1,8 | 0 / 8 / 17 | −2,9 až +1,1 | do 0,2 % |
| B, ruka 2, 6 a 3 strany | 2 | 8 / 12 / 17 | −0,2 až +0,7 | 12 / 13 / 15 | +0,4 až +1,1 | 0 |
| B, ruka 3, 6 a 3 strany | 2 | 1 / 2 / 6 | −1,7 až −0,6 | 0 / 4 / 14 | −3,1 až +0,6 | 0 |
| C, ruka 2, 12 stran | 4 | 1 / 15 / 20 | −1,4 až +2,0 | 0 / 9 / 14 | −2,1 až +0,6 | 0 |
| C, ruka 3, 12 stran | 4 | 4 / 13 / 19 | −0,7 až +1,8 | 0 / 11 / 17 | −1,4 až +1,1 | 0 |
| C, ruka 2, 6 stran | 2 | 3 / 4 / 13 | −1,0 až +0,2 | 1 / 2 / 12 | −1,7 až +0,1 | 0,1 % |
| C, ruka 3, 6 stran | 2 | 17 / 19 / 20 | +1,2 až +3,1 | 10 / 13 / 14 | +0,0 až +0,7 | 0,2 % |

- Jednotlivou nulu rukopis přeskočí všemi 20 losy v 5 z 324 srovnání (C třikrát ze 162, E dvakrát ze 162), všechny nuly jedné buňky ani v jedné míře nikdy. Falešný průchod pravidla odhadnutý z losů rukopisu (každý los jako text proti ostatním): 0 z 3 240.
- Nejblíž je C na 6 stranách ruky 3 (z u C +1,2 až +3,1, nad 17 až 20 losy), E ale leží v nulách (nad 10 až 14) a ruka 2 téhož pohledu je pod mediánem nul.
- **Geometrie kola nepomáhá:** proti `r2_order` (řada přeházená) ani proti `matched` (kolo rozdané) rukopis nestojí; s nakresleným kolem se nečte líp než s náhodným.
- Ruka 2 leží u B při horním kraji nul (medián 14 z 20 u C), ruka 3 pod středem (8 z 20), stejně jako u I419, I421 a I422.

## Ukázka na slovech

`show_A_runs_run.txt`, `show_B_k2s4_line_first_tall_run.txt`, `show_B_k3e_line_first_tall_run.txt`, `show_C_e_tall_run.txt` (klíč ruky 2; f66r a f57r nejsou její stránky, čtou se jejím klíčem). `key` je písmeno čtečky, `solver` písmeno po přeznačení řešičem baterie, `null` klíč jednoho losu nuly `line`. Písmena jsou třídy, ne tvrzení, že `a` je a.

A, běhy na kotvě (místa na řadě, délky běhů):

```
f66r.54  qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
  tall   7 7 7 7 7 7 7 7          běhy 8
  first  7 7 7 7 16 7 7 7         běhy 4 1 3
  last   15 15 15 7 15 15 15 15   běhy 3 1 4
f57r.3   qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
  tall   7 7 7 15 7 16 16 7       běhy 3 1 1 2 1
f57r.4   dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s
  tall   3 16 16 11 1 7 11 16 12  běhy 1 2 1 1 1 1 1 1
```

B `k2s4` po řádku, kotva prvního slova, `tall` (číslice = konec: `-` 0 | `y` 1 | `dy` 2 | `ain aiin` 3):

```
f66r.54   word      edit      place  digit  takes                key  solver  null
          qokeeody  qo/2/dy       7      2  7 + shift 11 -> 1    i    i       i
          qokeody   qo/1/dy       7      2
          qokeody   qo/1/dy       7      2  7 + shift 11 -> 1    i    i       r
          qokar     qo/0/-        7      0
          sheky     -/1/y         7      1  7 + shift 13 -> 3    o    u       e
          qokeeody  qo/2/dy       7      2
          okedy     o/1/dy        7      2  7 + shift 6 -> 13    u    e       s
          kodary    -/0/y         7      1
          key: iiou   solver: iiue   null: ires
f57r.3    key: uuif   solver: eeia   null: ssit
f57r.4    key: cfdt   solver: aans   null: utfu
```

B `k3e` po řádku (číslice = počet `e`: 0 | 1 | 2 a víc): `f66r.54` klíč `bf`, řešič `nm`, nula `ub`; `f57r.3` `br` / `na` / `uo`; `f57r.4` `srs` / `iai` / `ctp`.

C, prstenec podle počtu `e`, `tall` (nalezeno: 0 → prstenec 1, 1 → 2, 2 → 3, 3 → 4, čtvrtá čtvrť):

```
f66r.54   word      place  takes            key  solver  null
          qokeeody      7  ring 3 sign d    u    u       n
          qokeody       7  ring 2 sign k    t    t       u
          qokeody       7  ring 2 sign k    t    t       u
          qokar         7  ring 1 sign al   i    i       s
          sheky         7  ring 2 sign k    t    t       u
          qokeeody      7  ring 3 sign d    u    u       n
          okedy         7  ring 2 sign k    t    t       u
          kodary        7  ring 1 sign al   i    i       s
          key: uttituti   solver: uttituti   null: nuusunus
f57r.3    key: uttltdls   solver: uttntnns   null: nuusueep
f57r.4    key: addmeupds  solver: annceuuns  null: eeemunoei
```

Co řešič píše z odložených stránek ruky 2 (od f75v):

- B `k2s4`: „rinrcimtlaiimsiscuseuenmmeeeueiaaeerseitectneeienaiuittrreseilttaeusursuessuiusneeuntueussauraaecsnaleesneidiiaidesuaumeiaimuiiusutu…“
- B `k3e`: „aditettapiauitantaeusemausoteuaisteteeetiseiiepitsarclaiuiuaeanalneatieucteiulutiitaidisuieieuiasnt…“
- C počet `e`: „lltleausistiiacadidaadiciaascsoiiaeuosnuuiusiteaeuacuitresesustatiaenniauipuuuienttissiiiseetciisiioeceiimeseuisniinosdeuiateticitutuientniesiemuiaeeennaeniessiseesesienoeneonciie…“
- plant téže osy B `k2s4` (ruka 2): „…detranslatoresaristotilisnescientesperfectepotestatemscienciarum…“

Žvatlání `qokeeody qokeody qokeody qokar` dá u B dvě stejná písmena (`i i`: dvakrát tatáž kotva a tatáž dvojice konců) a u C `u t t i`; klíč nuly píše totéž jinými písmeny. Pravidla slova na písmena převedou, jazyk z nich nevznikne.

## Kde se to láme a hypotéza z místa

- **B:** na `f66r.54` nese písmeno jen číslice. Kotva je u osmi slov táž (`k`, místo 7) a z úpravy pohled bere jednu složku; dvě dvojice za sebou mají stejné konce (`dy dy`, pak `dy -`), takže řádek je `i i o u`. Co se v řádku mění (počet `e`: 2 1 1 0 1 2 1 0), pohled s koncem nevidí, a pohled s počtem `e` zase nevidí konec. Je to táž mez jako u I421: číslice z hodnoty jedné složky nese hlavně to, co se drží.
- **C:** tři čtvrtiny slov `f66r.54` padnou na dva znaky (`k`, `d`); kotva `k` má na paprsku jen čtyři znaky a úsek s převahou `k` tak má abecedu o čtyřech písmenech. Entropie znaků pod jazykem (výš) říká totéž číslem.
- > ?? Hypotéza z běhů (moje, neměřená): v ruce 2 je sousedů na stejné kotvě méně, než dá složení řádku (0,166 proti 0,181 u `tall`, 0,300 proti 0,320 u `last`). Jestli kotva znamená místo prstu, pak písař ruky 2 prst mezi slovy spíš přesouvá, než drží, opak obrazu, ze kterého zadání vychází. Zkouška na místě: spočítat totéž pro dvojice ob jedno slovo. Když úbytek drží jen u přímých sousedů, je to pravidlo kroku mezi slovy (další slovo bere jinou kotvu) a má smysl hledat, o kolik míst se kotva mezi sousedy posouvá; když drží i ob slovo, je to rozložení slov po řádku (slova s `k` mají své místo v řádku) a o kroku nic neříká. Ruka 3 má opačné znaménko, takže by pravidlo nebylo společné.

## Co jsem neudělala nebo zúžila

- **A** jen změřeno; čtečka s během jako jednotkou (běh = jedno písmeno, n nebo n − 1 písmen) nestojí. Samotná ruka 3 má běhů o 1 až 2 body víc než nula; jestli ji zkusit zvlášť, je rozhodnutí RemoteFoxe.
- **Jazyky** jen latina (plant, hledání klíče i baterie).
- **B:** fáze skupin pevně nula na začátku řádku nebo odstavce, nehledá se; pravidla `first` a `last` jen na `k2s4` a `k3sum` po řádku; posun je volná hodnota na symbol (ne součet posunů číslic); krátké úseky jen na čtyřech osách.
- **C:** jedna čtvrť kola na celý úsek (čtvrť daná druhou složkou úpravy nezkoušena); tabulka jen vzájemně jednoznačná (čtyři hodnoty na čtyři prstence); znak pod paprskem je jednotka kánonu pod středem položky řady, celá položka prstence jako znak nezkoušena; krátké úseky jen s `tall`.
- **5 % chyb** jen vedle, na sedmi osách; verdikt na nich nestojí.
- Jedno semínko hledání a jeden plant na buňku; na 3 stranách je hledání u B citlivé na semínko (týž plant vrací 0,22 až 0,99 písmen podle semínka). Pravidlo „nad všemi 20 losy“ má rozlišení 1 / 21.

## Jak to pustit

Z `data/`; každý příkaz zpracuje díly, které v `.jsonl` ještě nejsou, a po `--minutes` skončí:

```
W=../workbench/b0; X="PYTHONPATH=../scripts:$W/2026-11-25_poradi:$W/2026-12-04_kmen:$W/2026-12-05_homofon:$W/2026-12-07_kotva:$W/2026-12-07_spoj"
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/run_lengths.py > results/2026-12-07_anchor_over_words/run_lengths_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/ring_entropy.py > results/2026-12-07_anchor_over_words/ring_entropy_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py plant
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py register --note '...'
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py manuscript
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_run.py verdict > results/2026-12-07_anchor_over_words/verdict_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_show.py --family B --view k2s4 --reset line --anchors first
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_pool.py bundle --mode plant --shards 14 --out <složka>
```

`spoj_pool.py` zabalí chybějící díly, moduly sondy a obě nové komponenty do jednoho skriptu pro rychlý běh na více strojích a `collect` přilije jeho výstupy; řádek z takového běhu je na číslici stejný jako lokální (ověřeno na jednom řádku). Plant jde ve dvou kolech: text a nula `line` (sonda), pak zbylé nuly.

Testy: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/battery/test_stem_runs.py tests/box/wheel/test_rays.py -q` z kořene s `PYTHONPATH=scripts` (9) a z `data/` s cestami výš `$W/2026-12-07_spoj/test_spoj_common.py` (9).

Výpočet: sonda a brána 16,4 jádro-hodiny, rukopis 5,8; celkem 22,2 jádro-hodiny (x86) podle časů v řádcích, k tomu ladění před sondou (do půl jádro-hodiny).
