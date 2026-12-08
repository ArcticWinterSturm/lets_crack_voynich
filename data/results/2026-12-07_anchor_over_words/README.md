# 2026-12-07 anchor_over_words

```toml
jmeno = "anchor_over_words"
datum = 2026-12-07
co = "Tři rodiny čtení „kmen je kotva na kole, úpravy slov říkají, kam od ní“: A běh sousedních slov na jedné kotvě jako jednotka (v prvním běhu jen změřeno, čtečka je v dodatku z 8. 12.), B písmeno = abeceda[(místo kotvy + posun z číslic úprav k slov) mod 17] pro k = 2, 3, C kmen dá paprsek, složka úpravy prstenec a slovo je znak, který na tom paprsku a prstenci leží v nakreslené poloze kola f57v; dodatek: S dvojice slov ob jedno, P rodina B s hledanou fází, Q čtvrť kola z druhé složky úpravy, R rodina C s opraveným plantem, varianty kotvy a popis stejné kotvy ob slovo"
otazka = "Dá se souvislý úsek jedné ruky přečíst jako jazyk, když (B) k sousedních slov nese jedno písmeno na místě kotva + posun daný číslicemi jejich úprav, nebo (C) každé slovo je znak pod paprskem své kotvy na prstenci, který jmenuje jeho úprava? A stojí sousední slova na jedné kotvě častěji, než dá náhoda (A)?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložených stránkách; u A podíl sousedů řádku se stejnou kotvou a podíl slov v bězích délky 1 až 5+; v dodatku podíl dvojic slov řádku se stejnou kotvou ve vzdálenosti 1, 2 a 3"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním a vlastním během řešiče: `line` (vnitřní slova řádku v novém pořadí), `adjust` (úpravy rozdané mezi slova téhož kmene na stránce), `r2_order` (17 míst řady v náhodném pořadí), u C navíc `matched` (položky prstenců 1, 3, 4 rozdané mezi místa položek se stejným počtem znaků); u A 500 losů slov řádku v novém pořadí; u popisu ob slovo 500 losů `inner`, `column` (slovo drží své pořadí v řádku) a `class` (místa si mění jen slova téže třídy kmene)"
kontrola = "sonda síly a brána se zasazenou latinou před rukopisem, plant psaný týmž pravidlem slovy rukopisu na jeho tvar: B přečten v 46 ze 72 buněk na 12 stranách (obě ruce u 17 z 36 os), C ve 12 z 18 (obě ruce u 4 z 9 os); na 6 a 3 stranách projde 4 ze 14 pohledů, na f57r + f66r žádný. Dodatek s vlastní registrací: přečteno 125 ze 128 buněk A na 12 stranách, 36 ze 48 S, 12 z 12 P, 6 ze 30 Q, 11 z 20 R, na f57r + f66r 0 z 9; registrované pohledy vrací 0,77 až 1,00 písmen. Popis ob slovo je bez registrace a bez plantu"
skript = "workbench/b0/2026-12-07_spoj/spoj_run.py (společné spoj_common.py a spoj_text.py; běhy run_lengths.py, mez entropie ring_entropy.py, ukázka spoj_show.py, díly pro pool spoj_pool.py); komponenty scripts/box/battery/stem_runs.py a scripts/box/wheel/rays.py"
commit = "viz git log"
verdikt = "ne (první běh: B 19 pohledů, C 6 pohledů; dodatek z 8. 12.: A běh na kotvě 64 pohledů, dvojice ob slovo 18, B s hledanou fází 6, C se čtvrtí z úpravy 1, C s opraveným plantem 5; 12, 6 a 3 strany ruky 2 a ruky 3, latina): žádný ze 119 pohledů, které brána poznala, nečte. Nerozhodnuto 41 + 50 pohledů (plant nepřečten), mezi nimi celé f57r + f66r; u čtyř pohledů C z prvního běhu (tři na 12 stranách, jeden na 6) opravený plant bránou neprojde, jejich „ne“ stojí jen na bráně s prvním plantem. Popis vedle čteček: stejná kotva ob jedno slovo je v obou rukou nad zamíchaným řádkem, zčásti (I429)"
vysledek = "rukopis: C i E nad všemi 20 losy všech nul v 0 z 50 buněk; C samo nad všemi nulami v 0 z 50, E samo v 0 z 50. Na 12 stranách B: C −4,62 až −5,08, E 0,34 až 0,47 (nuly C −4,61 až −5,04, E 0,39 až 0,44; planty C −3,19 až −3,77, E 0,65 až 0,85). C: C −4,28 až −4,70, E 0,37 až 0,42 (nuly C −4,22 až −4,73; planty C −3,15 až −3,23, E 0,74 až 0,82). Běhy: stejná kotva `tall` u sousedů řádku 0,166 v ruce 2 (nula 0,181, z −3,0) a 0,198 v ruce 3 (nula 0,187, z +2,5). Dodatek: C i E nad všemi losy všech nul v 0 ze 188 buněk, C samo v 0, E samo ve 2; A: C −4,11 až −5,00, E 0,36 až 0,51 (mediány nul C −4,09 až −4,92, E 0,39 až 0,50; planty C −3,15 až −3,74, E 0,60 až 0,83). Stejná kotva `tall` ob jedno slovo 0,198 proti 0,179 (z +3,5) v ruce 2 a 0,204 proti 0,187 (z +3,6) v ruce 3, ob dvě 0,184 proti 0,176 a 0,182 proti 0,184; proti nule, která drží pořadí slova v řádku, z +4,9 a +6,9"
fakta = ["I428", "I429"]
soubory = ["registration.json", "plant.jsonl", "manuscript.jsonl", "run_lengths_run.txt", "ring_entropy_run.txt", "gate_run.txt", "profiles_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_A_runs_run.txt", "show_B_k2s4_line_first_tall_run.txt", "show_B_k3e_line_first_tall_run.txt", "show_C_e_tall_run.txt", "registration_addition.json", "registration_addition_void_1.json", "plant_addition.jsonl", "manuscript_addition.jsonl", "gate_addition_run.txt", "profiles_addition_run.txt", "manuscript_addition_run.txt", "verdict_addition_run.txt", "anchor_lags_run.txt", "anchor_places_run.txt", "ring_entropy_quarter_run.txt", "show_A_digits_e_line_tall_run.txt", "show_A_first_line_two_streams_tall_run.txt", "show_A_length_page_last_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev spoj_1207), 7. a 8. 12. 2026"
```

**Odkud zadání.** Obraz vnější čtenářky ze 7. 12. 2026 (`remotefox/remotefox_otoceni_a_uprava.md`, oddíl 7): písař nechá prst na nosném kmeni a na slovech za sebou nakliká drobné úpravy, kmen dá výchozí místo na kole a úprava říká, „o kolik míst (nebo na který prstenec)“ se od něj posunout. Není to teze RemoteFoxe; ten k obrazu 7. 12. napsal „jo, souhlasim; tohle je moje intuice dva mesice, jen nevim jak“ a dal slovo ho zkusit. Navazuje na dvě čtečky téhož dne, každou s polovinou obrazu: `2026-12-07_grouped_edit_reader` (I421: písmeno v úpravách 2 až 4 slov, kmen zahozený) a `2026-12-07_anchor_shift_reader` (I422: jedno písmeno na slovo na místě kotva + posun). Tady je spojení obou a druhá půlka věty o prstenci.

**Výsledek:** ne. Rukopis nestojí nad nulami v žádné z 50 buněk (25 pohledů × obě ruce); planty téhož tvaru čtečka B vrací z 0,93 až 1,00 písmen a brána je pozná. Rodina A se v prvním běhu nestavěla (běhy nejsou nad zamíchaným řádkem); dodatek níž ji postavil a změřil čtečkou, se stejným výsledkem.

**Meze:** jen latina; jeden klíč na úsek (klíč, který se mění po stránce, čtečky nevidí); kmen N4 a úprava podle `box.battery.edit_digits`, první čtení slova z `box.sources`; fáze skupin pevně nula na začátku řádku nebo odstavce; u C jedna čtvrť kola na úsek a pevná poloha disků; f57r + f66r, osy se součtem kotev při k = 3 a pohled `k2s8` nerozhodnuto; jedno semínko na buňku.

## A. Běh na kmeni: napřed jen změřeno (čtečka je v dodatku)

`run_lengths_run.txt` (`run_lengths.py`, bez čtečky). Sousedé uvnitř řádku; nula = 500 losů slov řádku v novém pořadí (`line` všechna, `inner` krajní slova na místě). Kotva je místo znaku kmene na řadě prstence 2 (`box.battery.stem_runs`, pravidla jako I422).

| | ruka 2 (4 481 slov) | nula `inner` | z | ruka 3 (5 589 slov) | nula `inner` | z | f57r + f66r (376) | nula `inner` | z |
|---|---|---|---|---|---|---|---|---|---|
| stejný kmen N4 | 0,038 | 0,041 | −1,2 | 0,033 | 0,032 | +0,9 | 0,021 | 0,021 | −0,0 |
| stejná kotva `tall` | 0,166 | 0,181 | −3,0 | 0,198 | 0,187 | +2,5 | 0,234 | 0,236 | −0,1 |
| stejná kotva `first` | 0,145 | 0,160 | −3,3 | 0,160 | 0,152 | +1,9 | 0,189 | 0,193 | −0,3 |
| stejná kotva `last` | 0,300 | 0,320 | −4,2 | 0,259 | 0,249 | +2,6 | 0,399 | 0,370 | +1,9 |

Podíl slov v bězích délky 1 / 2 / 3 / 4 / 5+ (kotva `tall`): ruka 2 0,738 / 0,180 / 0,056 / 0,019 / 0,007 proti nule 0,714 / 0,198 / 0,060 / 0,019 / 0,008; ruka 3 0,695 / 0,181 / 0,075 / 0,032 / 0,017 proti 0,707 / 0,187 / 0,065 / 0,025 / 0,016.

- Sousedů se stejnou kotvou je pětina až třetina, ale tolik jich dá samo složení řádku. V ruce 2 jich je **méně** než v zamíchaném řádku (z −3,0 až −4,2 proti `inner`), v ruce 3 o 1 až 2 procentní body víc (z +1,9 až +2,6), na f57r + f66r stejně (jen u `last` z +1,9).
- Proto se čtečka s během jako jednotkou v prvním běhu nestavěla (podmínka ze zadání: běhy nad zamíchaným textem). Podmínka byla špatně položená: když je běh jedno písmeno, kotva se střídá s každým písmenem a četnost stejných sousedů nad nulou být nemusí. Čtečka je v dodatku. Že by písař držel prst na kmeni a jen klikal úpravy, v pořadí slov vidět není; `f66r.54` (osm slov na kotvě `k`, `show_A_runs_run.txt`) je řádek složený skoro jen ze slov s `k`, ne stopa pravidla.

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

Plant B drží profil rukopisu (méně tříd, protože vzácné skupiny se losují s vracením). Plant C ho nedrží. Z větší části to byla chyba plantu, ne nutnost (oprava a nová brána v dodatku, rodina R): knoflík „prst zůstane“ se ladil na celý kmen místo na kotvu a chamtivé přiřazení nechalo 2 až 6 písmen ze 17 bez znaku. Zbytek je vlastnost pravidla: kotva je u C skoro celé písmeno, takže latina si četnosti kotev vynutí (odchylka přes devět os 0,10 až 1,05 = součet rozdílů mezi slovy písmene a jeho podílem v jazyce, v podílu slov; stejná kotva vedle 0,05 až 0,14 proti 0,14 až 0,30).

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

- **A** v prvním běhu jen změřeno; čtečka je v dodatku (varianta „n − 1 písmen“ nestojí: jednoslovné běhy, tři čtvrtiny slov, by nenesly nic).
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

## Dodatek (8. 12. 2026): běh na kotvě, dva proložené proudy, čtvrť z úpravy, opravený plant C

Přidáno po prvním běhu podle doplněného zadání a z dohledu vnější čtenářky; žádný bod není věta RemoteFoxe. Vlastní registrace `registration_addition.json` (sha256 `2e897ba1…`), první registrace a její soubory zůstaly beze změny. Kód: `spoj_more.py`, `spoj_more_run.py`, ukázka `spoj_more_show.py`; popisy `anchor_lags.py`, `anchor_places.py`, `ring_entropy_quarter.py`.

**Výsledek dodatku:** ne. Čte 0 z 94 pohledů (188 buněk); C i E nad všemi losy všech nul v žádné buňce, C samo v žádné, E samo ve dvou. Planty týchž os čtečky vrací z 0,77 až 1,00 písmen.

### Co se měřilo navíc

- **A, běh na kotvě.** Slova úseku se rozřežou na běhy sousedů se stejnou kotvou (kmen bez znaku řady je vždy sám) a běh je jedno písmeno: abeceda[(místo kotvy + posun(symbol)) mod 17]. Kotva je v čtení vždy; symbol běhu je úprava prvního slova (`first`), posledního slova (`last`), počty `e` všech slov běhu (`digits_e`, u delšího běhu první tři), nebo délka běhu s úpravou prvního slova (`length`). Běh uvnitř řádku, nebo přes hranici řádku (`page`). Žádné slovo se nevynechává.
- **A ve dvou proudech.** Slova řádku (nebo odstavce) na sudých a lichých místech jsou dva proložené proudy, běh se řeže uvnitř proudu (soused = slovo ob jedno); proudy mají společný klíč, nebo každý vlastní.
- **S, dvojice ob slovo.** Rodina B s k = 2, skupina jsou slova i a i + 2.
- **P, hledaná fáze.** Rodina B, první skupina úseku začíná na slově 0 až k − 1; jedna fáze na text, bere se ta s nejlepším skóre učicích stránek, stejně u každého losu každé nuly. Totéž u S (fáze 0 až 3). U běhů fáze jen přejmenuje proudy.
- **Q, čtvrť z úpravy.** Rodina C, čtvrť kola určuje druhá složka úpravy; hledají se dvě tabulky (24 × 24, střídavě). Mez entropie předem (`ring_entropy_quarter_run.txt`): pod pravidlem `last` zůstávají znaky v ruce 2 pod latinou (3,62 až 3,79 bitu proti 3,85), to se nepouštělo; `tall` a `first` projdou (3,95 až 4,26).
- **R, rodina C s opraveným plantem** (čtečka beze změny).
- **Varianty kotvy** na užším výběru os: `own` (`ch` a `sh` jsou znaky kotvy, každý s jedním hledaným místem), `noe` (`e` není znak kotvy), `cut` (úvodní vysoký znak prvního slova odstavce odříznutý jako nastavení), a všechny tři naráz.

### Kolik míst řady kotva obsazuje (mez i pro I422 a první běh)

`anchor_places_run.txt`. Řada má 17 míst; na sedmi (`v x m 169v 170 171 172`) v ruce 2 nestojí kotva žádného slova (`m` jen pod `last`, 0,3 %).

| pravidlo | ruka 2: míst, entropie, nejplnější | ruka 3 | f57r + f66r |
|---|---|---|---|
| `tall` | 10; 3,01 bitu; `k` 0,29, `y` 0,16, `o` 0,13, `t` 0,12 | 12; 3,03; `k` 0,30, `t` 0,15, `o` 0,11, `y` 0,11 | 11; 2,99; `k` 0,30, `d` 0,14 |
| `first` | 10; 3,10; `k` 0,23, `o` 0,17, `y` 0,16 | 12; 3,16; `k` 0,24, `t` 0,14, `o` 0,14 | 11; 3,07; `k` 0,23, `e` 0,18 |
| `last` | 11; 2,36; `y` 0,52, `l` 0,12, `k` 0,11 | 12; 2,79; `y` 0,42 | 12; 2,29; `y` 0,55 |

Sedmnáct rovnoměrně obsazených míst by dalo 4,09 bitu; kotva jich nese 2,3 až 3,2.

- **Náhradní kotva `y`:** kmen začínající `ch` / `sh` bez vysokého znaku padá na své koncové `y`: 14,7 % slov ruky 2, 9,2 % ruky 3. Varianta `own` přesune 21 % slov obou rukou (`tall`).
- **`e` jako kotva:** 4,8 a 6,7 % slov rukou pod `tall`, 6,9 a 8,3 % pod `first`, na f57r + f66r 11 a 18 %. Sjednocení vloženého `o` (`-eody`) to neřeší: takových slov je v ruce 2 nula a v ruce 3 1,8 % (f57r + f66r 9 %), kotvou pohne u 0 % / 0,6 % / 2,7 % slov. Proto je osou `noe`, ne `merge`.
- **Úvodní vysoký znak odstavce:** 45 z 62 prvních slov odstavců ruky 2 a 136 ze 157 v ruce 3 (`pdalshor`, `pchedar`, `polshy` …); `cut` pohne kotvou u 1,0 a 2,4 % slov.
- Tyto tři věci jsou mezemi i u I422 (kotva a posun) a u rodin B a C prvního běhu: tam běžely bez variant.

### Stejná kotva ob slovo (popis, bez verdiktu)

`anchor_lags_run.txt` (z výpisu bylo odstraněno varování interpretu s místní cestou, čísla jsou beze změny). Dvojice slov řádku vzdálených o 1, 2, 3; nuly po 500 losech: `inner` (vnitřní slova řádku v novém pořadí), `column` (slovo zůstane na svém pořadí v řádku a jde do jiného řádku stránky), `class` (slova řádku si mění místa jen uvnitř své třídy: kmen začíná vysokým znakem / `ch`, `sh` / jinak).

| kotva `tall` | text | `inner` | z | `column` | z | `class` | z |
|---|---|---|---|---|---|---|---|
| ruka 2, sousedé | 0,166 | 0,181 | −3,2 | 0,169 | −0,6 | 0,159 | +1,7 |
| ruka 2, ob jedno | 0,198 | 0,179 | +3,5 | 0,169 | +4,9 | 0,185 | +2,9 |
| ruka 2, ob dvě | 0,184 | 0,176 | +1,3 | | | | |
| ruka 3, sousedé | 0,198 | 0,188 | +2,3 | 0,170 | +6,1 | 0,184 | +3,6 |
| ruka 3, ob jedno | 0,204 | 0,187 | +3,6 | 0,172 | +6,9 | 0,190 | +3,3 |
| ruka 3, ob dvě | 0,182 | 0,184 | −0,3 | | | | |

- **Velikost:** ob jedno slovo je stejná kotva o 1,9 procentního bodu častější než v zamíchaném řádku v ruce 2 a o 1,7 bodu v ruce 3 (z asi pětiny slov); ob dvě už ne. U přímých sousedů má ruka 2 o 1,5 bodu méně, ruka 3 o 1,0 bodu více.
- **Není to poloha v řádku:** proti nule `column` přebytek ob jedno slovo drží (o 2,9 a 3,2 bodu, z +4,9 a +6,9).
- **Zčásti je to střídání dvou tříd, zčásti konkrétní kotvy.** Třída sama: v ruce 2 mají sousedé stejnou třídu v 0,321 proti 0,353 (z −5,0) a slova ob jedno v 0,372 proti 0,352 (z +2,9); v ruce 3 sousedé 0,376 proti 0,374 (z +0,3), ob jedno 0,393 proti 0,373 (z +3,4). Když se pořadí tříd podrží (nula `class`), úbytek u sousedů v ruce 2 zmizí (z +1,7), přebytek ob jedno slovo zbyde zhruba ze dvou třetin (o 1,3 bodu v ruce 2, o 1,4 v ruce 3; z +2,9 a +3,3).
- **Trojice A · B · A′** (krajní slova na jedné kotvě, prostřední na jiné): 544 z 3 483 trojic ruky 2 a 623 ze 4 467 ruky 3. Podle tříd v ruce 2: vysoký · `ch/sh` · vysoký 19,7 %, `ch/sh` · vysoký · `ch/sh` 13,2 %, vysoký · jiné · vysoký 12,3 %; v ruce 3 22,2 %, 6,1 % a 13,6 %. Opakují se nejvýš dvakrát; v ruce 2 `shey qokain chedy`, `shedy qokain shey`, `ol chedy qol`, `qol chedy qol`, `qokain olshey qokain`, `sheedy qokedy chedy`, `chedy qokain chckhy`, `shedy qol shedy`, `qokal chcthy qokain`; v ruce 3 jen `shedy qokaiin chedy`. Vzor tedy nedělá pár opakovaných frází, je rozprostřený.

### Oprava plantu C a co mění na síle

Dvě chyby v plantu rodiny C prvního běhu, obě potvrzené: (1) chamtivé přiřazení znaků písmenům nechalo 2 až 6 písmen ze 17 bez znaku (v průměru 3 až 4) a pisatel plantu je z latiny vypouštěl; opravené přiřazení dá znak všem sedmnácti, kde je v úseku aspoň 17 znaků v užití (u předpony jich bývá méně); (2) knoflík „prst zůstane“ se ladil na kmen N4 místo na kotvu.

| ruka 2, stejná kotva vedle | rukopis | první plant | opravený plant |
|---|---|---|---|
| počet `e`, `tall` | 0,166 | 0,114 | 0,159 |
| konec, `first` | 0,145 | 0,111 | 0,137 |
| předpona, `first` | 0,145 | 0,085 | 0,142 |
| předpona, `last` | 0,300 | 0,136 | 0,251 |

Věta prvního běhu, že plant C profil rukopisu „držet nemůže“, byla z větší části chyba plantu; u `tall` a `first` ho opravený plant drží, u `last` ne.

Brána s opraveným plantem (12 stran, obě ruce): projde `ending first` (jako dřív), nově `e first` a `ending tall`, a `e tall` s variantou `cut`. Už neprojde `prefix first`, `prefix last` a `e tall` (a na 6 stranách `ending tall`): jejich „ne“ z prvního běhu stojí na bráně, která četla plant bez tří až čtyř písmen, a je proto slabší (pohledy samotné na rukopisu v nulách ležely). Kde opravený plant projde, vrací se skoro celý (0,78 až 1,00 písmen, C −3,15 až −3,32), ale nejnižší z zůstává malé (C 2,8, E 2,6): nuly `r2_order` a `matched` leží blízko, pevná poloha kola je pevná záměna. Síla C se opravou nezvedla, jen se přesunula na jiné osy.

### Sonda a brána dodatku

`plant_addition.jsonl`, `gate_addition_run.txt`, `profiles_addition_run.txt`.

| rodina | buněk | sonda | přečteno | písmen zpět (přečtené) | nejnižší z (C / E) registrovaných |
|---|---|---|---|---|---|
| A, jeden proud, 12 stran | 48 | 48 | 47 | 0,82 až 1,00 | 2,2 / 2,2 |
| A, dva proudy, 12 stran | 48 | 48 | 46 | 0,86 až 1,00 | |
| A, varianty kotvy | 32 | 32 | 32 | 0,89 až 1,00 | |
| A, 6 a 3 strany | 16 | 16 | 11 | 0,85 až 0,99 | |
| S, 12 stran | 36 | 28 | 24 | 0,53 až 1,00 | 1,7 / 2,2 |
| S, 6 a 3 strany | 4 | 3 | 3 | 0,97 až 1,00 | |
| S a P, fáze a varianty | 24 | 24 | 24 | 0,98 až 1,00 | 2,6 / 5,0 (P) |
| Q, 12 stran | 24 | 23 | 6 | 0,88 až 1,00 | 5,0 / 4,0 |
| Q, varianty a krátké úseky | 10 | 10 | 0 | | |
| R, 12 stran | 18 | 18 | 9 | 0,78 až 1,00 | 2,8 / 2,6 |
| R, 6 a 3 strany, `cut` | 14 | 14 | 10 | 0,67 až 1,00 | |
| f57r + f66r (vše) | 9 | 2 | 0 | | |

- Čtečka běhů má sílu skoro všude (nepřečteny tři buňky ruky 2 pod `last`). Plant drží tvar úseku přesně; profil: stejná kotva vedle 0,166 / 0,147 (ruka 2, `first` řádek `tall`), slov v jednoslovných bězích 0,74 / 0,76.
- **Plant A nenese přebytek ob slovo:** stejná kotva ob jedno 0,198 v rukopisu proti 0,141 v plantu s jedním proudem a 0,150 se dvěma proudy (ruka 2; ruka 3 0,204 proti 0,142 a 0,158). Ani dva proudy psané nezávisle ho nevyrobí; je to rozdíl proti rukopisu, který čtečka nevysvětluje. Čísla plantu ob jedno ve výpisech složky nejsou (`profiles_addition_run.txt` má jen sousedy: 0,147 a 0,138 v ruce 2).
- Q projde jen u jednoho pohledu v obou rukou (`ending` → prstenec, `prefix` → čtvrť, `first`); u ostatních hledání dvou tabulek po střídavých krocích plant nenajde (0,01 až 0,87 písmen).
- Čtyři buňky pravidlem projdou s 0,53 až 0,78 písmen zpět (dvě u S s vlastními klíči proudů, dvě u R); registrované pohledy mají nejméně 0,77.
- Jeden řádek z poolu se od lokálního lišil ve druhém řádu skóre učení a v profilu plantu (jiný stroj), míry C, E a písmena zpět seděly; tři ostatní ověřené řádky sedí na číslici.

### Registrace a rukopis dodatku

94 pohledů: A 64 (61 na 12 stranách, 3 na 6), S 18, P 6, Q 1, R 5. Nerozhodnuto 50. `registration_addition_void_1.json` je neplatná: pohled R s variantou `cut` vzala za už běžený jako C; rukopis pod ní neběžel. Dva pohledy R, které první registrace pustila jako C a opravený plant je bránou pozná (`ending first` na 12 stranách, `e tall` na 6), se znovu nepouštěly.

`manuscript_addition.jsonl`, `manuscript_addition_run.txt`, `verdict_addition_run.txt`; 188 buněk, jednou. Kolik z 20 losů každé nuly leží pod rukopisem (nejméně / medián / nejvíc) a z, 12 stran:

| rodina, ruka | buněk | C | E | C losů pod | z u C | E losů pod | z u E |
|---|---|---|---|---|---|---|---|
| A jeden proud, ruka 2 | 35 | −4,11 až −4,85 | 0,36 až 0,51 | 0 / 10 / 20 | −2,9 až +3,7 | 0 / 10 / 20 | −3,2 až +3,3 |
| A jeden proud, ruka 3 | 35 | −4,47 až −4,93 | 0,39 až 0,49 | 0 / 8 / 20 | −3,2 až +2,5 | 1 / 9 / 20 | −1,5 až +2,4 |
| A dva proudy, ruka 2 | 26 | −4,33 až −4,88 | 0,37 až 0,46 | 0 / 11 / 20 | −2,2 až +2,6 | 1 / 10 / 20 | −2,2 až +2,2 |
| A dva proudy, ruka 3 | 26 | −4,38 až −5,00 | 0,36 až 0,45 | 0 / 9 / 20 | −2,9 až +4,9 | 0 / 10 / 20 | −2,4 až +2,4 |
| S, ruka 2 | 17 | −4,56 až −5,03 | 0,37 až 0,44 | 0 / 11 / 20 | −1,7 až +2,6 | 0 / 12 / 19 | −1,7 až +1,4 |
| S, ruka 3 | 17 | −4,60 až −5,14 | 0,32 až 0,47 | 0 / 11 / 20 | −2,4 až +2,8 | 0 / 10 / 20 | −3,2 až +1,9 |
| P, ruka 2 | 6 | −4,65 až −4,94 | 0,36 až 0,45 | 0 / 8 / 19 | −2,0 až +1,6 | 0 / 9 / 18 | −1,8 až +1,2 |
| P, ruka 3 | 6 | −4,67 až −4,98 | 0,40 až 0,45 | 0 / 10 / 19 | −2,4 až +1,4 | 4 / 13 / 18 | −0,6 až +1,4 |
| Q, ruka 2 / ruka 3 | 1 / 1 | −4,50 / −4,57 | 0,44 / 0,39 | 14 až 17 / 17 až 20 | +0,4 až +1,5 | 15 až 18 / 6 až 9 | −0,5 až +1,2 |
| R, ruka 2 | 3 | −4,49 až −4,59 | 0,39 až 0,43 | 2 / 11 / 19 | −1,2 až +1,3 | 2 / 7 / 18 | −0,9 až +1,2 |
| R, ruka 3 | 3 | −4,67 až −4,72 | 0,43 až 0,47 | 2 / 6 / 12 | −1,2 až +0,4 | 9 / 18 / 20 | −0,1 až +3,5 |

Nuly leží tamtéž (A: C −4,09 až −4,92, E 0,39 až 0,50); planty C −3,15 až −3,74, E 0,60 až 0,83. Krátké úseky (A a S na 6 stranách, R na 3) v nulách.

- **Nejblíž jsou čtyři buňky, vždy bez druhé ruky: tři v ruce 2 a jedna v ruce 3.** `length` přes stránku, `last`: C nad 20 / 20 / 19 losy a E nad 20 / 19 / 20 (C −4,15, E 0,51; z +0,9 až +2,9); táž osa v ruce 3: E nad 3 / 4 / 2. `last` po řádku, `first`: 20 / 19 / 18 a 20 / 19 / 20; ruka 3 uprostřed nul. `last` přes stránku, `tall`: 20 / 20 / 19 a 19 / 18 / 19; ruka 3 E nad 4 / 2 / 5. V ruce 3 dvojice ob slovo `k2s4` po řádku s hledanou fází: C nad 20 / 20 / 19 a E nad 18 / 18 / 19 (C −4,60, E 0,47); ruka 2 téhož pohledu E nad 11 / 5 / 10. U tří buněk ruky 2 je to známý tvar: ruka 2 leží při horním kraji nul a ruka 3 ne (I419 až I422, první běh); u 188 buněk se pár míst o jeden los čeká. Falešný průchod pravidla z losů: 8 z 11 520.
- **Varianty kotvy nepomohly:** žádná z 50 buněk s `own`, `noe`, `cut` nebo se všemi třemi nemá C ani E nad všemi losy svých nul; s hledanou fází také ne (P a S, 16 buněk).
- **Geometrie kola nepomáhá ani tady:** proti `r2_order` rukopis nestojí.

### Ukázka dodatku

`show_A_digits_e_line_tall_run.txt`, `show_A_first_line_two_streams_tall_run.txt`, `show_A_length_page_last_run.txt` (klíč ruky 2; čtečka | řešič | nula `line`).

A, `digits_e` po řádku, `tall` (doslovný obraz: běh na kotvě, číslice = počty `e`):

```
f66r.54   word      edit     place  takes                            key  solver  null
          qokeeody  qo/2/dy      7  run of 8, 7 + shift 11 -> 1      f    l       a
          qokeody … kodary       7  (týž běh)
f57r.3    ferri    / lsiia    / aosrn
f57r.4    aduuruim / tiuuiuai / uamtriao
```

Osm slov `f66r.54` stojí na kotvě `k`, takže celý řádek je jeden běh a jedno písmeno; z osmi úprav čtečka vidí první tři počty `e` (2, 1, 1).

| | `f66r.54` | `f57r.3` | `f57r.4` |
|---|---|---|---|
| A `first`, dva proudy | `ae` / `su` / `ia` | `aocnri` / `snteoi` / `iieiue` | `usnnaulnm` / `ereesemec` / `uuirsilis` |
| A `length` přes stránku, `last` | `pra` / `ora` / `cul` | (běh z řádku výš) | `gag` / `cac` / `tlt` |

Řešič z odložených stránek ruky 2 (od f75v):

- A `digits_e`: „iiitusiietotreritreoetsuscetuucsalisrnturoueiiususiiitctuasetacsuapiseieiuioeseicupeausuaiaeacirnuetiucordiausiseuseuadettituseuises…“
- A `first`, dva proudy: „tumocueunereeoeedaesrseeuine?sseiuatcusucciasctrrroeispaincipipeticuiciouituioiatceoriicsirutuiuesnoiseasasoicisiu…“
- A `length` přes stránku, `last` (buňka nejblíž pravidlu): „saroassantetelemuesantuirtuasttlitatiuauaruarte?arreiuasicmaserenitiniseuatcs?atdierpuatanasuaparsaruientpaminucenatuauiuiusuuenssas…“

### Kde se láme a hypotéza z místa

- **Běh jako písmeno ztrácí úpravy.** `f66r.54` je jeden běh; aby osm slov neslo víc než jedno písmeno, musela by se číst každá úprava (to je I422, jedno písmeno na slovo, ✖), nebo dvojice (B, ✖). Mezi tím místo není: běh buď zahodí sedm úprav z osmi, nebo se rozpadne na slova.
- > ?? Hypotéza (moje, neměřená): přebytek stejné kotvy ob slovo není dva nezávislé proudy zprávy (plant se dvěma proudy ho nevyrobí, 0,150 proti 0,198), ale vazba mezi slovem a slovem ob jedno. Kandidát je krok tam a zpět: písař jde z kotvy A na B a vrací se na A′, tedy slovo ob jedno je „totéž místo s jinou úpravou“ a prostřední slovo je odskok. Zkouška na místě: v trojicích A · B · A′ porovnat úpravy krajních slov (`shedy qokain shey`: `dy` proti `y`; `qol chedy qol`: stejné) proti trojicím bez shody kotvy; když se krajní slova liší úpravou méně, než dá nula `class`, je A′ návrat na A a čtená jednotka je trojice, ne běh. Je to nový směr, patří RemoteFoxovi.

### Co jsem v dodatku neudělala nebo zúžila

- Varianty kotvy jen na sedmi osách a 12 stranách; `own` u Q znamená „`ch` / `sh` nemají paprsek“, u R jde jen `cut` (čtečka R je čtečka prvního běhu).
- Hledaná fáze jen na čtyřech osách; u A se fáze nehledá (proudy jen přejmenuje).
- Q se všemi třemi variantami se nepouštěla (znaky 3,835 a 3,838 bitu, pod latinou 3,845); `last` u Q také ne.
- Planty dodatku bez 5 % chyb; S a P bez knoflíků písaře. Plant A vynechal nejvýš 69 písmen na text (písmeno, které žádný běh v daném místě napsat nemůže).
- Symbol `digits_s4` (číslice pohledu `k2s4` místo počtu `e`) jsem postavila a před bránou vyřadila kvůli rozsahu.
- Jazyky jen latina; jedno semínko na buňku.

### Jak pustit dodatek

```
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/anchor_lags.py > results/2026-12-07_anchor_over_words/anchor_lags_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/anchor_places.py > results/2026-12-07_anchor_over_words/anchor_places_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/ring_entropy_quarter.py > results/2026-12-07_anchor_over_words/ring_entropy_quarter_run.txt
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_run.py plant        # pak register, manuscript, verdict
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_more_show.py --family A --symbol digits_e --segment line
env $X ~/voynich_venv/bin/python3 $W/2026-12-07_spoj/spoj_pool.py bundle --mode plant --addition --shards 26 --out <složka>
```

Testy dodatku: `$W/2026-12-07_spoj/test_spoj_more.py` z `data/` (12). Výpočet dodatku: sonda a brána 45,7 jádro-hodiny, rukopis 31,3; celkem 77,0 (x86), s prvním během 99,2.
