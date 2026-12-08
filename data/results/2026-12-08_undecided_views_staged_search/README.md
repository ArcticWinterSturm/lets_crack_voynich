# 2026-12-08 undecided_views_staged_search

```toml
jmeno = "undecided_views_staged_search"
datum = 2026-12-08
co = "Nerozhodnuté pohledy čteček z 5. a 7. 12. (I419, I421, I422, I423, I428: plant nepřečten) znovu, s vyměněným hledáním klíče (nález I431): tentýž plant, táž čtečka, tytéž nuly a baterie, jen hledání z horkého startu. Inventura, vzorek se skóre nalezeného proti zasazenému klíči, brána odemčených pohledů, vlastní registrace, rukopis jednou"
otazka = "Byly ty buňky nerozhodnuté kvůli slabému hledání, nebo kvůli mezi (málo textu, příliš tříd)? A čte rukopis pod pohledy, které se novým hledáním stanou rozhodnutelnými, hlavně na úseku f57r + f66r (+ f88v)?"
mira = "plant: písmen zpět na odložené části, skóre nalezeného klíče proti skóre zasazeného na učicí části (bity na písmeno; záporný rozdíl = hledání klíč nenašlo, kladný = mez textu nebo skóre); plant i rukopis: C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložené části"
nula = "nuly os hotových čteček týmž kódem, 20 losů každá, každý los s vlastním hledáním (týmž, vyměněným): `line`, `adjust`, `r2_order`, u prstenců `matched`"
kontrola = "plant téhož pohledu v každé jednotce pod dvěma semínky hledání; staré hledání se semínkem 1 vrací uložený podíl písmen zpět hotového výsledku ve 33 buňkách vzorku z 35 (tentýž plant; dvě buňky I422 ruky 3 se liší); zkušební díl na poolu = lokální řádek; registrace před rukopisem jako vlastní soubory s otisky"
skript = "workbench/b0/2026-12-08_hledani/staged_gate.py (výměna hledání staged_common.py, adaptéry čteček staged_readers.py, inventura inventory.py, vzorek staged_sample.py, úsek s f66r staged_special.py a staged_stretch.py, registrace po částech staged_scope.py, díly pro pool staged_pool.py)"
commit = "viz git log"
verdikt = "ne: ze 125 nerozhodnutých pohledů I422 / I423 / I428 je po výměně hledání rozhodnutelných 36 (všechny I428: A 3, B 14, C 6, Q 2, R 9, S 2; 12, 6 a 3 strany ruky 2 a ruky 3) a žádný nečte; úsek s f66r je poprvé rozhodnutý (čtečka I422 s kotvou z kola, učit f57r + f88v, číst f66r: 3 buňky) a nečte. 89 pohledů zůstává nerozhodnuto: 61 klíč nevrací (volná kotva I422 a B `k2s8` hledáním, ostatní mezí textu nebo neurčeno), 11 klíč vrací a plant neprojde nulami (z toho 6 na 87 písmenech f57r), 17 jsou pohledy I423, které se nehnuly. I419, I421 a I423 jsou podle vzorku mez, ne hledání"
vysledek = "rukopis, 36 pohledů, 144 buněk (jednotka × semínko): C i E nad všemi 20 losy všech nul v 0 ze 144; C rukopisu −4,07 až −5,16, E 0,33 až 0,51 (nuly C −3,95 až −5,18, E 0,31 až 0,63; planty týchž pohledů C −3,11 až −3,58, E 0,67 až 0,85, zpět 0,91 až 1,00). Úsek s f66r: C −4,22 až −4,69, E 0,39 až 0,52, nad `line` nejvýš 19 z 20 v C a 19 v E, nikdy obojí (plant C −3,18 až −3,30). Hledání: dva stupně z I431 odemykají klíče mnoho-na-jedno nad znaky kola, sčítací klíč odemyká přímé horké žíhání, na krátkém úseku dva stupně škodí"
fakta = ["I432", "I433", "I434"]
soubory = ["inventory_run.txt", "sample_I419_run.txt", "sample_I421_run.txt", "sample_I422_run.txt", "sample_I423_run.txt", "sample_I428_run.txt", "sample_I428_addition_run.txt", "plant.jsonl", "gate_run.txt", "registration.json", "registration_b_s.json", "manuscript.jsonl", "verdict_run.txt", "verdict_b_s_run.txt", "stretch_run.txt", "special_plant_run.txt", "registration_special.json", "special_manuscript_run.txt", "special_show_tall_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev hledani_1208), 8. 12. 2026"
```

**Odkud zadání.** Otázka navazující na nález I431 (hledání se startem žíhání 6 bitů nenajde zasazený klíč, ač má lepší skóre): týká se to nerozhodnutých buněk starších čteček? Není to teze RemoteFoxe. Čtečky samy jsou hypotézy vnější čtenářky a obrázek z `remotefox/remotefox_otoceni_a_uprava.md`, oddíl 7; jejich původ je v jejich výsledcích.

**Výsledek:** ne, a rozdělené podle příčiny. Ze 125 nerozhodnutých pohledů I422, I423 a I428 se výměnou hledání stalo rozhodnutelnými 36 (plant přečten v obou rukou pod oběma semínky proti všem nulám osy), všechny u I428, a rukopis nečte pod žádným (0 ze 144 buněk). Úsek s f66r, o kterém dosud žádná čtečka nic neřekla, je rozhodnutý v dělení „učit f57r + f88v, číst f66r“: plant téhož tvaru čtečka přečte, rukopis ne (0 ze 3 buněk). Zbylé nerozhodnuté buňky nejsou jedna věc: u I419, I421, I423 a na krátkých úsecích je to mez textu nebo měřidla (nalezený klíč má lepší skóre než zasazený, nebo se klíč vrací celý a baterii nestačí délka), u volné kotvy I422 a B `k2s8` je to hledání, které neodemkne ani jedna ze tří variant.

**Meze:** jen pohledy, které byly nerozhodnuté; pohledy, které brány z 5. a 7. 12. poznaly, se nepouštěly znovu (jejich „ne“ stojí na hledání, které plant našlo). Jen latina. Čtečky, planty, nuly a baterie jsou hotové moduly beze změny, takže jejich meze platí dál (jeden klíč na úsek, kmen N4, první čtení slova z `box.sources`). Skóre zasazeného klíče sonda nemá u I421 a I423 (proud se mění s fází a s nastavením úseku) a u rodiny Q je jen přibližné (zasazená tabulka není vždy mezi hledanými: `consistent` 0,74). Vzorek je 35 plantů z 353 nepřečtených; I419, I421, I423 a volná kotva I422 stojí jen na něm a na prvním kole brány. Druhé semínko mění jen hledání, ne plant ani losy nul. Odhad potřebné délky úseku je z jedné čtečky (sčítací klíč s kotvou z kola). Řádky brány počítal pool, krátké úseky tento stroj.

## Inventura: co bylo nepřečteno a čím se hledalo

`inventory_run.txt` (`inventory.py`), z `plant*.jsonl`, `gate.jsonl` a `probe.jsonl` pěti výsledků; plant je přečtený, když C i E stojí nad všemi 20 losy každé nuly, která u něj běžela. „Zpět“ je podíl odložených písmen čtených jako zasazená; klíč nalezen = zpět ≥ 0,9.

| výsledek | hledání | nepřečtených plantů | z toho klíč nalezen | kde |
|---|---|---|---|---|
| I419 homofonní třídy | `many_to_one.search`, 48 a 64 symbolů | 97 ze 157 | 6 | osa `class` na všech délkách (zpět 0,00 až 0,34); osa `drop` na 6 a 3 stranách (0,17 až 0,92; učení 399 až 778 písmen); f57r + f66r (0,00 až 0,35; učení 119 až 289, odloženo 20 až 87) |
| I421 úpravy ve skupinách | `many_to_one.search`, 16 až 64 symbolů, jednou na fázi | 53 z 645 | 31 | jazyky: 24, všechny zpět 1,00 (nečte je latinská baterie); `k4ending` 10 (číslice daná kmenem); osa s přeskakovanými slovy 18 (zpět 0,00 až 0,97); plant s 5 % chyb 1 |
| I422 kotva + posun | `additive_key.search` (první stupeň `many_to_one.search` nad všemi třídami) | 37 ze 114 | 4 | volná kotva: 12 stran 16 (429 až 802 hledaných čísel, 811 až 1 380 tříd, zpět 0,32 až 0,69), 6 a 3 strany 12 (zpět 0,19 až 0,59); kotva z kola na 12 stranách 3 (jiný jazyk, jedna osa); f57r + f66r s kotvou z kola 6 (24 až 55 čísel, 175 až 192 tříd na 289 slov, zpět 0,21 až 1,00) |
| I423 nastavení po úseku | `additive_key.search` uvnitř hledání nastavení | 33 ze 75 | 5 | posun po odstavcích / řádcích 12 (zpět 0,05 až 0,09), režimy 5, f57r + f66r + f88v 9 (zpět 0,04 až 0,22), křížené planty 7 |
| I428 kotva přes slova | B, S, A: `additive_key.search`; C, Q, R: `many_to_one.search` nad znaky kola pro 96 tabulek | 133 ze 422 | 7 | B / S se součtem kotev 28 na 12 stranách (zpět 0,05 až 0,48); B / S s první kotvou 12; A 3, C 10, Q 24, R 9 na 12 stranách (zpět 0,01 až 0,97); kratší úseky 31; f57r + f66r 16 (odloženo 24 až 87 jednotek) |

Nerozhodnutých pohledů (délka × osa, plant nepřečten aspoň v jedné jednotce) je u I422, I423 a I428 dohromady 125 (17 + 17 + 91); u I428 to sedí na registrace (41 + 50).

## Tři hledání a co která umí (nález o měřidle, vedle I431)

`staged_common.py` dá pod jména `many_to_one.search` a `additive_key.search` jinou funkci na dobu jednoho čtení; staré zdroje se nemění.

- **`old`**: hledání hotových čteček (start žíhání 6 bitů). Se semínkem 1 vrací uložený podíl písmen zpět ve 33 buňkách vzorku z 35; dvě buňky I422 ruky 3 se liší (12 stran `sum free` 0,384 proti uloženým 0,438, 6 stran `sum near` 0,242 proti 0,186).
- **`staged`** (I431): `many_to_one_groups.staged_search` s jednou skupinou, start 300 bitů, konec 0,1, trojnásobek teplot; u sčítacího klíče jako první stupeň (volná písmena tříd), pak `fitted` a výstup, jak je skládá `wheel_search` z I430.
- **`direct`** (nové tady): sčítací klíč žíhaný přímo z náhodného klíče z 300 bitů (`Stream.climb`), bez stupně volných písmen; klíč mnoho-na-jedno jako `staged`.

Kdy která pomáhá (`sample_*_run.txt`; písmen zpět staré / dva stupně / přímé; v závorce skóre nalezeného minus zasazeného v bitech na písmeno):

| klíč | příklad | zpět | co to říká |
|---|---|---|---|
| mnoho-na-jedno nad znaky kola, desítky symbolů viděných stokrát (I428 C, R) | C podle `e`, ruka 3, 12 stran | 0,54 / 1,00 / 1,00 (−0,84 → 0,00) | staré hledání zamrzlo; dva stupně najdou zasazený klíč přesně |
| sčítací klíč s danou kotvou, málo čísel (28 až 65), tisíc tříd viděných jednou až dvakrát (I428 B, S se součtem kotev) | B `k3sum` součet, ruka 2 | 0,11 / 0,09 / 0,98 (−1,28 → +0,01) | volná písmena tříd tu nic neřeknou, takže dva stupně nepomohou; přímé žíhání klíč najde |
| totéž, rodina A (běhy na kotvě) | A `digits_e`, ruka 2 | 0,06 / 0,98 / 0,98 (−0,92 → +0,02) | pomáhají obě |
| sčítací klíč na krátkém úseku (289 slov, 190 tříd) | I422 `sum near tall`, f57r + f66r | 1,00 / 0,00 až 0,14 / 0,92 až 1,00 | dva stupně tu **škodí** (první stupeň dá náhodná písmena a `fitted` na ně klíč napasuje); `sum near first` 0,48 / 0,22 až 0,33 / 0,98 |
| sčítací klíč s volnou kotvou, stovky čísel (I422) | ruka 2 `whole near`, 12 stran | 0,67 / 0,69 / 0,37 až 0,45 (−0,10 až −0,14) | nalezený klíč je pod zasazeným u všech tří: hledání, a žádné z nich ho neodemkne |
| mnoho-na-jedno, 48 a 64 tříd slov (I419) | ruka 3, 3 strany | 0,18 / 0,13 až 0,14 (+0,39 až +0,49) | nalezený klíč je NAD zasazeným už se starým hledáním: mez textu, ne hledání |

Pravidlo, které z toho plyne: stupeň volných písmen má smysl, jen když je třída v učení vidět mnohokrát; kde je čísel klíče málo a tříd mnoho, hledá se rovnou v číslech klíče. Hrubý start (300 bitů) potřebují obě cesty.

## Vzorek: hledání, nebo mez

35 nepřečtených plantů (`staged_sample.py`), pod třemi hledáními a dvěma semínky. Čtení skóre: nalezený klíč pod zasazeným = klíč v textu je a hledání ho nenašlo; nad zasazeným = text zasazený klíč neurčuje (jiný klíč mu vyhovuje líp) a žádné hledání ho nevrátí.

| výsledek | buněk | co se stalo |
|---|---|---|
| I419 | 7 | nic: ve všech sedmi je nalezený klíč nad zasazeným už se starým hledáním (+0,08 až +2,0). Osa `class`, 3 a 6 stran, f57r + f66r jsou mez. Ruka 2 na 3 stranách vrací klíč z 0,92 a nečte baterie (149 písmen) |
| I421 | 3 | nic: osa s přeskakovanými slovy 0,42 → 0,36 až 0,49; 0,24 → 0,29 až 0,31; 0,00 → 0,00. Jazyky se vracely z 1,00 už dřív (mez latinské baterie) |
| I422 | 8 | volná kotva se neodemkne: na 12 stranách hledání (nalezený pod zasazeným, −0,05 až −0,29; u ruky 3 `whole free` přímé žíhání najde lepší skóre s jiným klíčem, +0,04), na 6 a 3 stranách mez (+0,03 až +0,27). f57r + f66r s kotvou z kola: klíč se přímým žíháním najde |
| I423 | 6 | nic: zpět 0,05 až 0,17 pod všemi třemi hledáními (posun po řádcích, `whole near`, režim M = 4, 6 stran, f57r + f66r + f88v). Skóre zasazeného tu sonda nemá; hledání klíče to není, zamyká se hledání nastavení úseků |
| I428 | 11 | odemyká se: C a R dvěma stupni (0,54 → 1,00; 0,31 → 1,00), A (0,06 → 0,98), B a S se součtem kotev přímým žíháním (0,11 → 0,98; 0,10 → 0,98), Q zčásti (0,06 → 0,57 až 0,60). Neodemyká se B `k2s8` (64 symbolů, −0,9) a B na 6 stranách (−0,5): hledání, které ani přímé žíhání nezvládne. B, S, A na f57r + f66r: mez (nalezený nad zasazeným, 24 až 81 jednotek) |

## Brána: co je po výměně hledání rozhodnutelné

`gate_run.txt` (`staged_gate.py table`), hledání `direct`, semínka 1 a 2. Kola: text; `line`, když se klíč vrátil (zpět ≥ 0,9) v každé buňce pohledu pod oběma semínky; ostatní nuly osy, když každá buňka stojí nad všemi losy `line`. Odemčený pohled = každá buňka přečtena (C i E nad všemi 20 losy každé nuly) pod oběma semínky.

| čtečka, rodina | nerozhodnutých pohledů | odemčeno | klíč se vrací, plant pod nulou | klíč se nevrací |
|---|---|---|---|---|
| I428 A (běh na kotvě) | 12 | 3 | 1 (3 strany, pod `line`) | 8 |
| I428 B (kotva + skupina) | 29 | 14 | 1 (3 strany, pod `line`) | 14 |
| I428 C (prstenec) | 12 | 6 | 3 (12 stran `ending last` a 3 strany `prefix` pod další nulou; f57r + f66r pod `line`) | 3 |
| I428 Q (prstenec + čtvrť) | 17 | 2 | 1 (3 strany, pod další nulou) | 14 |
| I428 R (prstenec, opravený plant) | 12 | 9 | 2 (f57r + f66r, pod `line`) | 1 |
| I428 S (dvojice ob slovo) | 9 | 2 | 0 | 7 |
| I422 | 17 | 0 | 3 (f57r + f66r, pod `line`) | 14 (12, 6 a 3 strany 11, `whole near` na f57r + f66r 3) |
| I423 | 17 | 0 | (1: `regime2` na 6 stranách vrací klíč z 0,94 až 1,00, nuly neběžely) | 12; 4 pohledy první kolo nedoběhly |

Odemčené pohledy mají planty se zpět 0,91 až 1,00, C −3,11 až −3,58 a E 0,67 až 0,85. I422 a I423 po prvním kole dál neběžely (podle vzorku mez nebo hledání, které výměna neřeší); čtyři pohledy I423 a jeden s nalezeným klíčem jsou proto vedeny, jak zůstaly. Pohledy, kde se klíč nevrací, nejsou tím rozhodnuté: u Q (14) a u B / S s první kotvou a `k2s8` je nalezený klíč dílem pod zasazeným (hledání), dílem nad ním (mez), po buňkách v `gate_run.txt` (`key` / `planted`).

**Registrace.** Dvě, obě po bráně a před prvním během na rukopisu, vlastní soubory s otisky 31 souborů a čtecí vrstvy: `registration.json` (sha256 `5ad3ebf4…`, rodiny A, C, Q, R: 20 pohledů) a `registration_b_s.json` (sha256 `620c75fb…`, rodiny B, S: 16 pohledů). Pravidlo čtení jako u původních výsledků a navíc obě semínka: C i E nad všemi 20 losy každé nuly osy, v každé jednotce pohledu. Předpověď stavitelky před oběma běhy: žádný pohled nečte (v registračních souborech zapsaná není).

**Rukopis** (`verdict_run.txt`, `verdict_b_s_run.txt`, `manuscript.jsonl`): **ne, 0 z 20 a 0 ze 16 pohledů.** Žádná ze 144 buněk (jednotka × semínko) není přečtena.

| rodina | buněk | C rukopisu | E rukopisu | C nuly | buněk s C nad všemi 20 losy `line` | horní medián losů `line` pod C / E |
|---|---|---|---|---|---|---|
| A | 12 | −4,20 až −4,79 | 0,38 až 0,50 | −4,04 až −4,90 | 1 | 14 / 10 |
| B | 56 | −4,71 až −5,16 | 0,34 až 0,47 | −4,53 až −5,18 | 1 | 7 / 9 |
| C | 24 | −4,07 až −4,81 | 0,35 až 0,51 | −3,99 až −4,91 | 2 | 15 / 11 |
| Q | 8 | −4,46 až −4,80 | 0,33 až 0,44 | −4,39 až −4,97 | 1 | 14 / 15 |
| R | 36 | −4,13 až −4,79 | 0,35 až 0,51 | −3,95 až −4,89 | 8 | 15 / 12 |
| S | 8 | −4,78 až −5,06 | 0,37 až 0,43 | −4,77 až −5,18 | 1 | 5 / 9 |

Rukopis leží v nulách a o bit a víc pod planty týchž pohledů. R stojí v C nad všemi losy `line` v 8 z 36 buněk, ale proti `adjust` jen ve 2 a proti `matched` v 1 (horní medián 9 a 8 losů): co tam je, nese pořadí slov v řádku spolu s úpravou na kmeni, ne kolo.

**Cena:** řádky brány a rukopisu dohromady 210 jádro-hodin (plant 112, rukopis 98, x86 i aarch64), k tomu asi 15 jádro-hodin dílů, jejichž výstup se uřízl nebo zdvojil; krátké úseky a úsek s f66r lokálně asi 4 hodiny jednoho jádra.

## f57r + f66r (+ f88v): klíč se najde, text nestačí; s obráceným dělením plant čte a rukopis ne

**Dělení jako dosud (učit f66r, číst f57r), 22 nerozhodnutých pohledů.** Klíč se nově vrátí celý (zpět 0,92 až 1,00 pod oběma semínky) v šesti: I422 `sum near` s kotvou `first`, `last`, `tall`; I428 C podle konce; R podle `e` a podle konce. Žádný z nich plant nepřečte: 87 odložených písmen dá C nad 16 až 20 z 20 losů `line` a E jen nad 6 až 18 (C −3,56 až −3,66, E 0,51 až 0,60). Zbylých 16 klíč nevrací a nalezený klíč má skóre nad zasazeným nebo u něj (B, S: 24 až 41 jednotek; A: 69 až 81; `whole near`: 80 až 87): mez textu. Síla sondy na 87 písmenech tedy nestačí a žádný z těch pohledů na rukopis nešel.

**Kolik textu by stačilo** (`stretch_run.txt`, `staged_stretch.py`): týž plant na úseku položeném k-krát za sebou (stejné strany, stejná slova jako zásoba, delší latinský text), osy `sum near tall` a `sum near first`, jen nula `line` (u 6× běželo `first` jen semínkem 1, u 8× jen `tall`):

| úsek | odložených písmen | C | E | nad `line` (C / E z 20), semínka 1 a 2 |
|---|---|---|---|---|
| 1× | 87 | −3,57 | 0,56 | 19 až 20 / 11 až 14 |
| 2× | 174 | −3,24 | 0,71 | 20 / 20 |
| 3× | 261 | −3,18 | 0,82 | 20 / 20 |
| 4× | 348 | −3,20 až −3,23 | 0,79 | 20 / 20 |
| 6× | 522 | −3,26 | 0,78 | 20 / 20 |
| 8× | 696 | −3,22 | 0,81 | 20 / 20 |

Stačí dvojnásobek: mezi 87 a 174 odloženými písmeny.

**Jiná dělení téhož úseku s f88v** (`special_plant_run.txt`, `staged_special.py`; čtečka I422 `sum near`, kotva z kola; čtečka učí 1. a 3. stranu jednotky a čte 2.):

| dělení | učení / odloženo (písmen) | plant: zpět | plant: C, E | plant nad nulami (C / E z 20) | plant |
|---|---|---|---|---|---|
| učit f57r + f88v, číst f66r | 218 / 286 až 289 | 0,84 (`tall`), 0,97 (`first`, `last`) | −3,18 až −3,30; 0,83 až 0,92 | `line` 20 / 20, `adjust` 20 / 20, `r2_order` 20 / 20, obě semínka, všechny tři kotvy | přečten |
| učit f66r, číst f88v | 289 / 131 | 0,20 až 1,00 | −3,65 až −3,92; 0,51 až 0,59 | `line` 17 až 20 / 14 až 20; `adjust` 19 / 10 | nepřečten |
| učit f66r + f57r, číst f88v | 376 / 131 | 1,00 | −3,65; 0,59 | `line` 20 / 16 až 20; `adjust` 13 až 18 / 12 | nepřečten |
| učit f66r + f88v, číst f57r | 420 / 86 až 87 | 1,00 | −3,35 až −3,57; 0,56 až 0,69 | `line` 18 až 20 / 12 až 20; `adjust` 20 / 18 (`last`) | nepřečten |

Klíč naučený a čtený na týchž stranách tu není (není to odložené čtení). Dělení s 131 odloženými písmeny (f88v) je ještě pod hranou, s 286 (f66r) nad ní s rezervou: plant stojí nad všemi 20 losy všech tří nul pod oběma semínky u všech tří kotev.

**Registrace a rukopis.** `registration_special.json` (sha256 `86128134…`), zapsaná po plantech a před rukopisem, s otisky souborů a čtecí vrstvy: buňka = dělení × pravidlo kotvy, na rukopis jde jen buňka s plantem přečteným pod oběma semínky, tedy tři (učit f57r + f88v, číst f66r; `first`, `last`, `tall`). Dělení stojí místo dvou rukou delších úseků; je to jiná volba učicích stran, ne jiný text. Předpověď stavitelky před během: ne (v registraci zapsaná není).

`special_manuscript_run.txt`, 287 odložených písmen f66r, klíč z 218 slov f57r + f88v:

| kotva | semínko | C | E | nad `line` (C / E z 20) |
|---|---|---|---|---|
| `first` | 1 / 2 | −4,69 / −4,48 | 0,43 / 0,39 | 1 / 7; 11 / 3 |
| `last` | 1 / 2 | −4,24 / −4,22 | 0,47 / 0,47 | 16 / 13; 18 / 16 |
| `tall` | 1 / 2 | −4,40 / −4,60 | 0,40 / 0,52 | 19 / 1; 4 / 19 |

**Verdikt podle registrace: ne, 0 ze 3 buněk.** Žádná neprojde ani nulou `line` (další nuly se proto nepouštěly); C rukopisu −4,22 až −4,69 leží o bit pod plantem téhož tvaru (−3,18 až −3,30) a mezi losy vlastní nuly. Těsné to není nikde: nejlepší buňka (`last`) má C nad 16 a 18 losy z 20 a E nad 13 a 16. Je to první čtení úseku s f66r, které je rozhodnuté: plant téhož tvaru a délky čtečka přečte, rukopis ne. Platí pro pravidlo „slovo = jedno písmeno na místě řady (místo kotvy kmene + součet posunů předpony, počtu `e` a konce v dosahu ±1)“, jeden klíč pro f57r + f88v i f66r.

**Ukázka** (`special_show_tall_run.txt`): každý řádek f66r (odložená strana) a f57r (učicí strana, čtená klíčem, který se na ní hledal) slovo po slovu: kmen, úprava, místo na řadě, písmeno klíče, písmeno řešiče, vedle písmeno klíče z losu 0 nuly `line`. Přes hranici odstavce na f57r (ř. 5 / 6) dá klíč `soc` / `usetirost` (řešič `icn` / `sieoilcio`; nula `oca` / `uolisopin`), stejně bez tvaru jako sloupec nuly. Okrajová slova f66r (`qor` a ostatní) v řádcích nejsou, čtečka čte jen text odstavců; hranice bloků leží mezi vypsanými řádky.

## Kde se to láme

- **Délka, ne hledání, drží f57r + f66r.** S klíčem nalezeným celým je hrana baterie mezi 87 a 174 odloženými písmeny (131 nestačí, 286 stačí). f66r jako odložená strana (289 slov) hranu překročí; f57r (87) a f88v (131) jako odložené ne.
- **Volná písmena tříd jsou slabé místo sčítacího klíče.** `additive_key.search` začíná volným klíčem mnoho-na-jedno nad všemi třídami; kde je tříd tisíc a každá je vidět jednou až dvakrát, ten stupeň nese šum a zbytek ho jen napasuje. Proto B / S se součtem kotev (17 × víc tříd než s první kotvou) byly celé nerozhodnuté a přímé žíhání je odemkne.
- **Volná kotva (I422) zůstává zamčená hledáním** na 12 stranách (nalezený klíč pod zasazeným pod všemi třemi hledáními) a mezí na kratších úsecích.
- **I419 a I423 nejsou věc hledání klíče**: u I419 text zasazený klíč neurčuje (48 až 64 tříd ze stovek, zbytek slov vypadne nebo splyne), u I423 se zamyká hledání nastavení úseků.

> ?? Hypotéza stavitelky, neměřená: hrana baterie (mezi 87 a 174 odloženými písmeny u latinského plantu) je vlastnost měřidla, ne úseku, a dá se obejít bez dalšího textu jen tím, že se odložená strana vymění za delší. Pak je f66r jediná strana úseku, na které se dá cokoli rozhodnout, a každá čtečka s klíčem o desítkách čísel (kotva z kola) má jít na dělení „učit f57r + f88v, číst f66r“; čtečky s klíčem o stovkách čísel se z 218 slov nenaučí a úsek pro ně zůstane mezí.

## Co čeká na rozhodnutí

- Jestli se dělení „učit f57r + f88v, číst f66r“ má stát standardním tvarem úseku pro další čtečky (C, R podle prstence a čtečky I430 ho nemají; tady běžela jen čtečka I422 s kotvou z kola).
- Jestli `direct` (přímé žíhání sčítacího klíče z horkého startu) má jít do `box.battery.additive_key` jako komponenta s testem; tady je složené v sondě z jeho veřejných funkcí.
- Jestli se má hledat silnější hledání pro volnou kotvu I422 a B `k2s8` (jediné třídy, kde je nalezený klíč pod zasazeným i po výměně).

**Soubory:** `inventory_run.txt` (nepřečtené planty pěti výsledků), `sample_*_run.txt` (vzorek pod třemi hledáními), `plant.jsonl` a `gate_run.txt` (brána), `registration.json`, `registration_b_s.json` (registrace před rukopisem s otisky), `manuscript.jsonl`, `verdict_run.txt`, `verdict_b_s_run.txt`, `stretch_run.txt` (úsek k-krát), `special_plant_run.txt`, `registration_special.json`, `special_manuscript_run.txt`, `special_show_tall_run.txt` (úsek s f88v).
