# 2026-11-19 joint_pieces

```toml
jmeno = "joint_pieces"
datum = 2026-11-19
co = "Text rozsekaný na kusy kola (kus = běh znaků jedné položky prstenců 1 až 4, slovo na nejméně kusů) a hypotézy o použití kola zkoušené po kusech: na úhlech, v jednotkách, které přežijí překreslení kola, a jako počet znaků, po kterém se položka řeže."
otazka = "RemoteFox 19. 11. 2026 (chat agentky kola): „dobre, tak to rozsekej a zkus znova hypotezy“; uprostřed práce: „ted jsme zkouseli s vedlejsim threadem pocitat ze slova nemusi byt presne napsany; pokud to opises, coz musis, ptze nebudes rozrezavat knizku (a nikdo ji nerozrezal), tak to musi fungovat nejak bez presny zavislosti na uhlech“; k počtu: „jo, spis jakoze by ti neco reklo kde to mas rozriznout, ala treti znak zleva“; k čtvrtině: „nemohlo by ho urcovat ve ktery ctvrtine je kolo natoceno? jakoze pokud to dava 1-4 tak to koreluje s kvadrantama a prstencema a tak podobne ne?“; „velmi zajimavy, over a tak dal“"
mira = "`cut`: kusů na slovo, délky kusů, v kolika položkách kus stojí, nejčastější první, prostřední a poslední kusy. Na úhlech: `thread` (kus končí na paprsku, kde další začíná, nejlepší 1 / 2 / 4 / 8 natočení po 0,5°), `row_marks` a `row_marks_turned` (znak řady pod řezem uvnitř položky prstence 1), `row_piece` (znak řady + kus z jeho paprsku). V jednotkách: `items` (chůze o k položek po prstenci; položka pod položkou při pootočení o celé znaky řady, 68 poloh). Počet: `counts` (po kolikátém znaku se položka řeže, co mimo slovo počet určuje, v bitech), `count_quarters` a `count_purity` (řez proti čtvrtině a prstenci položky), `fixed_seam` (jeden pevný šev na položku, slovo = předek + konec)."
nula = "`thread`, `row_piece`, `items`: otáčený prstenec s položkami v novém pořadí (30 / 30 a 12 / 120 a 40 kol); `row_marks_turned`: prstenec 1 pootočený o každý jiný 0,5°; `counts`: tentýž sloupec rozdaný znovu uvnitř položky (200); `count_quarters`: čtvrtiny (prstence) rozdané mezi položky (2 000); `count_purity`: čtvrtiny rozdané mezi položky (4 000); `fixed_seam`: jeden šev na položku na náhodném místě (300, u tří dílů 60)."
kontrola = "Bez zasazeného textu: každé „ne“ je slabé."
skript = "scripts/analysis/kolo/joint_pieces.py cut | thread | row_marks | row_marks_turned | row_piece | items | counts | count_quarters | count_purity | fixed_seam"
commit = "viz git log"
verdikt = "rozsekání a místo řezu platí jako popis (slovo 2,07 až 2,25 kusu; hlava položky 3 znaky v 0,51 až 0,54); hypotézy na úhlech ne a podle jeho věty na přesných úhlech postup stát nemůže; v jednotkách položek a 68 poloh ne (slabé); místo řezu neurčuje nic mimo slovo, ani čtvrtina, ani prstenec (slabé ne); jeden pevný šev na položku nepíše víc než náhodné švy, takže „šev je vlastnost položky“ jako postup neobstálo"
vysledek = "2,25 / 2,07 / 2,15 kusu na slovo (čtyři stránky / A / B), třetina kusů je jeden znak, kusy o 2+ znacích stojí z 0,41 až 0,48 v jediné položce. Nit, řez nad řadou, znak řady + kus: nic nad nulu. Chůze a položka pod položkou: 36 zkoušek, nejlíp dvě 1 ze 40. Hlava položky 3 znaky v 0,53 / 0,51 / 0,54 (všechny řezy stejně 0,22 až 0,24). Čtvrtina = počet 8 z 33 / 7 z 35 / 8 z 37 (rozdané 8,5 až 9,6); čistota 15 z 33 / 17 z 35 / 15 z 37 (rozdané 15,3 / 16,8 / 16,0). Pevný šev: náhodné 0,37 / 0,44 / 0,41 slov, „po 2. znaku“ 0,42 / 0,51 / 0,47, „po 3. znaku“ 0,33 / 0,36 / 0,37."
fakta = ["I348", "I349", "I350", "I351", "I352", "I353"]
soubory = ["cut_run.txt", "thread_pages_run.txt", "thread_A_run.txt", "row_marks_run.txt", "row_marks_turned_run.txt", "row_piece_pages_run.txt", "items_run.txt", "counts_run.txt", "count_quarters_run.txt", "count_purity_run.txt", "fixed_seam_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 20. 11. 2026)"
```

## Proč

Písař opisuje kusy kola. Když se slovo rozseká na co nejméně kusů, z nichž každý je běh znaků uvnitř jedné položky, dají se hypotézy o tom, jak se kolo používá, zkoušet na sousedních kusech: kde na kole leží, jak daleko od sebe, po kolikátém znaku se položka uřízla. Napřed na úhlech, pak (po jeho větě, že kolo si čtenář překreslí a přesné úhly mít nebude) v jednotkách, které kopie zachová: pořadí položek a pootočení o celé znaky řady, a nakonec jako počet znaků. Text: jeho čtyři stránky (f66r, f58r, f49v, f85r1 v jeho čtení), zbytek rukopisu v přepisu ZL po jazycích A a B. Lavice s vysokým znakem je čtená jako holý vysoký znak.

> !! (RemoteFox, 19. 11. 2026 19:32, chat agentky kola) „neni to chyba, jen vec co je takova prakticka a musime ji brat v uvahu, kola imho porad rotuji, ale nejak se to musi pouzivat zpusobem co dovoluje priblizny prekresleni“

## Co vyšlo

**Výsledek:** rozsekání a místo řezu platí jako popis; všechny hypotézy, kde na kole kusy leží (úhly, pořadí položek, 68 poloh), ne (slabé, bez zasazeného textu); místo řezu je ve slově vidět, ale nic mimo slovo ho neurčuje a pevný šev na položku text nepíše.

### Rozsekání (`cut_run.txt`)

| | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| slov | 1 137 | 11 337 | 23 188 |
| kusů na slovo | 2,25 | 2,07 | 2,15 |
| slov o 1 / 2 / 3 / 4 kusech | 0,20 / 0,43 / 0,29 / 0,06 | 0,27 / 0,47 / 0,20 / 0,05 | 0,21 / 0,49 / 0,25 / 0,04 |
| kusů o 1 / 2 / 3 / 4 znacích | 0,36 / 0,33 / 0,19 / 0,08 | 0,41 / 0,32 / 0,17 / 0,06 | 0,35 / 0,33 / 0,18 / 0,10 |
| kusy o 2+ znacích v jediné položce | 0,44 | 0,48 | 0,41 |

První kus slova je nejčastěji jeden znak (čtyři stránky `ch` 142, `sh` 100, `q` 68, `o` 50, `y` 47, pak `qok` 37, `d` 33), poslední krátký konec (`dy` 128, `y` 79, `ol` 48, `ar` 40, `aiin` 38, `or` 37). Příklady rozsekání: `qok·eeody` (f66r ř. 5), `ot·ched·y`, `q·oke·dy`, `ch·eol`.

### Na úhlech

- **Nit** (`thread_pages_run.txt`, `thread_A_run.txt`): sousední kusy o 2+ znacích uvnitř slova a přes mezeru, první končí na paprsku, kde druhý začíná, na prstencích 1, 3, 4 (i týž prstenec), 1 až 8 nejlepších natočení. Čtyři stránky: nejlíp 2 ze 30 kol s položkami v novém pořadí (`3 > 1` uvnitř slova a `4 > 3` při čtyřech natočeních, `4 > 1` přes mezeru 3 ze 30); jazyk A nejlíp 8 ze 30. Jazyk B se nepouštěl.
- **Řez nad znakem řady** (`row_marks_run.txt`, `row_marks_turned_run.txt`): řezy uvnitř položky prstence 1 (čtyři stránky 328 řezů na 47 místech, A 2 700 na 57, B 5 451 na 65). Nad zobáčky `v`, `x` řez nikdy (čtyři stránky 0 z 328, A 17 z 2 700, B 11 z 5 451), ale při jiném pootočení prstence 1 je to tak u 68 ze 719 pootočení. Nad zvláštním znakem řady vůbec (`v`, `x`, 169v až 172) 0,14 / 0,13 / 0,16 řezů proti 0,25 všech míst, kde jde položka prstence 1 říznout; číslované znaky samy 45 řezů proti 63,7 u jiných pootočení (250 ze 719 stejně málo). Nad `d` 39 řezů proti 7,8 (31 ze 719 pootočení stejně), nese to jediný řez `qok|ar`.
- **Znak řady + kus z jeho paprsku** (`row_piece_pages_run.txt`, čtyři stránky): slovo začíná jedním znakem řady a další kus začíná na paprsku kopie toho znaku (nebo kus končí na paprsku znaku za ním). Prstenec 1 v nakreslené poloze 9 ze 149 (pootočený v průměru 8), 6 z 96 (5); prstenec 3 nejlíp 1 ze 30 jen u „kus + znak“ (51 ze 117 proti 42).

Podle jeho věty (rámeček nahoře) postup na přesných úhlech stát nemůže; „ne“ tady je hlavně potvrzení, že úhly nečtou nic.

### V jednotkách položek a 68 poloh (`items_run.txt`)

Sousední kusy o 2+ znacích stojící nejvýš ve třech položkách (čtyři stránky 172 dvojic uvnitř slova a 180 přes mezeru, A 1 275 a 2 272, B 2 420 a 3 643).

- **Chůze:** další kus je z položky o k dál po témž prstenci (k = −3 až +3): nad 120 pořadími jen prstenec 4 o jednu položku (A přes mezeru k −1: 11 proti 0, B uvnitř slova k +1: 8 proti 0), pár kusů; sousední položky prstence 4 přes šev jsou známé z I327 a I328.
- **Položka pod položkou:** další kus z položky jiného prstence, která leží nad týmiž znaky řady při některém z 68 pootočení (o celé znaky řady); 36 zkoušek (6 dvojic prstenců × uvnitř slova a přes mezeru × 3 texty), nejlíp dvakrát 1 ze 40 (B `3 > 4` uvnitř slova i přes mezeru).

### Počet: kde se položka řeže (`counts_run.txt`)

Kusy o 2+ znacích stojící v jediné položce: hlava = prvních n znaků položky, ocas = položka od n-tého znaku.

| | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| hlav / ocasů | 238 / 359 | 1 655 / 3 739 | 5 644 / 5 429 |
| hlava má 3 znaky | 0,53 (všechny řezy stejně 0,24) | 0,51 (0,24) | 0,54 (0,22) |
| hlava má 2 nebo 3 znaky | 0,89 | 0,91 | 0,80 |
| ocas má 2 nebo 3 znaky | 0,79 | 0,88 | 0,82 |

Položka má jedno převládající místo řezu a platí pro hlavu i ocas: `qok|ar`, `pch|chy`, `ok|eey`, `op|aiin`, `dai|ir`, `yt|y` (výjimky v B `qo|kar` 348 a `qoka|r` 350 vedle `qok|ar` 749). Co ubere nejistotu počtu (bity, v závorce týž sloupec rozdaný uvnitř položky):

- konec předchozího slova: A 0,050 a 0,038 (0,050 a 0,033), B 0,025 a 0,028 (0,022 a 0,023; 9 a 5 z 200 stejně vysoko), hlava a ocas; prakticky nic;
- první slovo řádku, místo v řádku: nic;
- kus vedle ve slově (za hlavou 0,39 až 0,50 bitu, před ocasem 0,26 až 0,30) a první znak slova u ocasu: hodně, ale je to pravopis téhož slova (kruh), ne nastavení.

### Řez proti čtvrtině a prstenci (`count_quarters_run.txt`, `count_purity_run.txt`)

- „Řez po n-tém znaku = číslo čtvrtiny položky“: 8 z 33 / 7 z 35 / 8 z 37 položek, čtvrtiny rozdané mezi položky 8,5 / 8,9 / 9,6. Ne.
- „n = číslo prstence“: čtyři stránky 13 z 33 (rozdané 8,9; 75 z 2 000 stejně), A 8 z 35 (7,3), B 11 z 37 (8,8). Ne.
- Čistota (pro každou čtvrtinu nejčastější počet, při jakémkoli přiřazení čtvrtina → počet, tedy nic vybraného po prohlédnutí): po položkách 15 z 33 / 17 z 35 / 15 z 37, rozdané 15,3 / 16,8 / 16,0. Po řezech jen v B s půlkami 13|24 47 ze 4 000, a s `ch`/`sh` jako dvěma tahy 4 000 ze 4 000: nese to pár častých položek. Vzor 2–3–2–3 po čtvrtinách, který byl vidět po prohlédnutí, tím padá.
- Volba řezu u položek s víc řezy (`qokar`, `lkeeol`, `tchor`, `oteeody`, `sheky`) na `p`/`f` v řádku nezávisí.

### Jeden pevný šev na položku (`fixed_seam_run.txt`)

Každá položka kola je předek a konec s jedním pevným švem; slovo je položka, předek, konec, nebo předek + konec. Podíl napsaných slov:

| šev | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| bez švu (jen celé položky) | 0,194 | 0,248 | 0,201 |
| náhodný šev na položku (průměr) | 0,369 | 0,441 | 0,412 |
| po 2. znaku | 0,416 (30 z 300 náhodných stejně) | 0,505 (35) | 0,468 (18) |
| po 3. znaku | 0,325 (265) | 0,358 (296) | 0,368 (278) |
| uprostřed (delší předek) | 0,451 (0) | 0,520 (17) | 0,487 (5) |
| šev, který text ukazuje nejčastěji | 0,358 | 0,492 | 0,442 |
| se třemi díly: po 2. znaku / náhodné | 0,688 / 0,603 | 0,707 / 0,643 | 0,759 / 0,637 |

Žádné jednoduché pravidlo švu nepíše o moc víc než švy položené náhodně a „po 3. znaku“ píše méně. Čtení agentky kola z 19. 11. 20:19, že místo řezu je vlastnost položky (předek | konec) a proměnné je jen to, který předek se spojí s kterým koncem, tím jako postup neobstálo: „3 znaky zleva“ popisuje kusy po rozsekání, text to dopředu nepíše. Nenapsaná slova jsou pořád tatáž: `ch` + konec (`chol`, `chor`, `chy`, `chey`), `-edy` (`qokeedy`, `qokedy`), `qot-`.

**Meze:** bez zasazeného textu; rozsekání je jedno (nejméně kusů, pak nejdelší kusy) a kus může stát na víc místech kola, u měr se berou jen kusy s jediným nebo nejvýš třemi místy; nit a řez nad řadou na úhlech po 0,5° (přesnost, kterou překreslená kopie nemá); `thread` na jazyku B nepuštěný; počty v bitech jsou malé a rozdání uvnitř položky je jediná nula.

**Soubory:** `cut_run.txt`, `thread_pages_run.txt`, `thread_A_run.txt`, `row_marks_run.txt`, `row_marks_turned_run.txt`, `row_piece_pages_run.txt`, `items_run.txt`, `counts_run.txt`, `count_quarters_run.txt`, `count_purity_run.txt`, `fixed_seam_run.txt`.

Sondy proběhly 19. 11. mimo repo (`pieces.py`, `pieces_marks_turn.py`, `pieces_row.py`, `pieces_items.py`, `counts.py`, `counts_quarters.py`, `counts_verify.py`, `seams.py`); skript v repu dává tatáž čísla, výpisy jsou shodné do znaku s jednou výjimkou: řádek „over a special sign of the row“ v `row_marks_run.txt` sonda počítala jen z `v` a `x`, protože číslované znaky řady jmenovala `169v`…`172`, kdežto kolo je má jako `@169;v`…`@172;`; v repu je opravené (0,14 / 0,13 / 0,16 řezů proti 0,25 míst místo 0,00 / 0,01 / 0,00 proti 0,08).

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py cut
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py thread --words pages
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py thread --words A
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_marks
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_marks_turned
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py row_piece --words pages
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py items
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py counts
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py count_quarters
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py count_purity
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/joint_pieces.py fixed_seam
```
