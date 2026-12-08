# 2026-12-08 two_letters_per_word

```toml
jmeno = "two_letters_per_word"
datum = 2026-12-08
co = "Čtečka „slovo nese dvě písmena téže abecedy sedmnácti: první je ve volbě kmene, druhé ve volbě úpravy, otevřený text je proložený proud L1(w1) L2(w1) L1(w2) L2(w2) …“. Osa A: dvě volné mapy mnoho-na-jedno (třída první půlky → písmeno, třída druhé půlky → písmeno) hledané společně, čtyři členění slova, obě pořadí. Osa B: L1 = abeceda[místo kotvy kmene na řadě prstence 2], L2 = abeceda[(místo + posun úpravy) mod 17]"
otazka = "Dá se souvislý úsek jedné ruky přečíst jako jazyk, když každé slovo nese dvě písmena, jedno kmenem a jedno úpravou? A existuje slepá skvrna, kterou hypotéza tvrdí: čtečky jednoho písmene na slovo takový text nevidí?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložených stránkách; vedle podíl nepřečtených písmen a nerozložených slov"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním a vlastním během řešiče: `line` (vnitřní slova řádku v novém pořadí), `adjust` (druhé půlky rozdané mezi slova téže první půlky na stránce), `halves` (druhé půlky posunuté o jedno slovo: L2 slova i se čte s L1 slova i + 1), u B navíc `r2_order` (17 míst řady v náhodném pořadí)"
kontrola = "sonda síly a brána se zasazenou latinou před rukopisem, plant psaný týmž pravidlem slovy rukopisu na jeho tvar, dvě semínka hledání: A přečten v obou rukou pod oběma semínky ve 23 z 32 pohledů na 12 stranách, na 6 a 3 stranách a na úsecích s f66r v žádném; B v žádném pohledu v obou rukou. Křížová kontrola: plant dvou písmen čtečky jednoho písmene (jen kmen, jen úprava, kotva + posun) nepřečtou, plant jednoho písmene čtečky dvou písmen nepřečtou"
skript = "workbench/b0/2026-12-08_dvojice/pair_run.py (společné pair_common.py; díly pro pool pair_pool.py, ukázka pair_show.py, dvojice bez slova pair_describe.py, kontrola hledání pair_search_check.py); komponenta scripts/box/battery/many_to_one_groups.py"
commit = "viz git log"
verdikt = "ne (A: 23 pohledů, 12 stran ruky 2 a ruky 3, latina, dvě semínka): žádný pohled nečte. 47 pohledů nerozhodnuto (plant nepřečten), mezi nimi celá osa B, kratší úseky a úseky s f66r. Slepá skvrna na plantech existuje a čtečka ji zavírá; rukopis v ní není"
vysledek = "rukopis: C i E nad všemi 20 losy všech nul ve 2 z 92 buněk, každá jen pod jedním semínkem a v jedné ruce; C samo nad všemi nulami ve 3 z 92, E samo v 6 z 92. C −3,46 až −4,04, E 0,18 až 0,52 (nuly C −3,48 až −4,48, E 0,21 až 0,49; planty C −3,32 až −3,65, E 0,28 až 0,66, zpět 0,73 až 1,00 písmen). Proti `halves` stojí C celých 20 losů ve 31 z 92 buněk, proti `adjust` v 6 z 92"
fakta = ["I430", "I431"]
soubory = ["registration.json", "plant.jsonl", "manuscript.jsonl", "entropy_run.txt", "search_check_run.txt", "gate_run.txt", "profiles_run.txt", "unwritten_pairs_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_stem_21_merge_run.txt", "show_stem_12_run.txt", "show_head_p2_21_cut_run.txt", "show_f66r_f57r_stem_12_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev dvojice_1208), 8. 12. 2026"
```

**Odkud zadání.** Hypotéza vnější čtenářky z 8. 12. 2026 a doplněné zadání; není to teze RemoteFoxe. Jeho je jen věta o počtu znaků na slovo (`remotefox/remotefox_loupani_obalky_skrtani.md`, 10. 11. 2026, ~19:45): „me se zda jeden znak hrozne malo, to by byl cely voynich realne par stranek textu. cekal bych spis 2-4“. Hypotéza k ní dodává, kde ta dvě písmena jsou (kmen, úprava), a tvrdí slepou skvrnu: čtečka jen z kmenů čte každé druhé písmeno, čtečka jen z úprav druhou půlku, čtečky (kmen, úprava) → jedno písmeno srazí dvojici do jednoho, a ve všech třech případech jazyk zmizí.

**Výsledek:** ne. Rukopis nestojí nad nulami v žádném z 23 pohledů, které brána poznala (0 z 23; 2 z 92 buněk projdou jedním semínkem a druhým ne). Planty téhož tvaru čtečka vrací z 0,73 až 1,00 písmen a čte je jako latinu. Slepá skvrna je skutečná na plantech: text psaný dvěma písmeny na slovo tři čtečky jednoho písmene nepřečtou (C −4,67 až −5,00 proti −3,38 a −3,43 u čtečky dvou písmen).

**Meze:**

- **Výhrada z I412, opravená.** I412 říká, že úprava při známém kmeni nese 1,8 až 1,9 bitu na slovo. Před měřením jsem z toho vyvozovala, že L2 při známém L1 má málo bitů na písmeno. To neplatí: 17 písmen je hrubá funkce stovek kmenů, takže málo bitů úpravy při známém KMENI nebrání mnoha bitům L2 při známém L1. Měřeno: bity druhé půlky při známé první, rukopis / plant téhož členění psaný vlastními slovy rukopisu, 12 stran: `stem` 1,39 / 1,37 (ruka 2) a 1,38 / 1,37 (ruka 3); `head_p2` 1,82 / 1,80 a 1,76 / 1,88; `mask` 2,77 / 2,85 a 3,26 / 3,19 (`profiles_run.txt`). Plant, který čtečka čte jako latinu, má tutéž podmíněnou entropii jako rukopis; vazba úpravy na kmen tedy hypotézu předem nevylučuje a rozhoduje až nula `adjust`.
- Jen latina; jeden klíč na úsek (klíč, který se mění po stránce nebo se stavem kola, čtečka nevidí); první čtení slova z `box.sources`.
- Členění slova jsou čtyři a žádné nemá obě půlky kolem 3,5 až 4 bitů kromě masky, která polovinu slov nerozloží (tabulka níž).
- Osa B, kratší úseky (6 a 3 strany) a úseky s f66r jsou nerozhodnuté, ne vyvrácené.
- Na textech o desítkách až stovkách písmen se řešič baterie rozhoduje na remízách a jiný stroj je láme jinak (oddíl Shoda poolu); verdikt stojí jen na 12 stranách.
- Nález o hledání (oddíl níž) platí pro tenhle tvar úlohy; starších výsledků se může týkat, ověřeno to není.

## Čím se to liší od změřeného

Čtečka, která z jednoho slova vydá dvě písmena, L1 z kmene a L2 z úpravy, do téže abecedy a proloženě, s plantem a bránou C + E, změřená nebyla. Nejblíž:

| co | co četlo | čím se liší |
|---|---|---|
| I419, `2026-12-05_homofon_reader` | třída slova (kmen N4 + úprava) → 1 písmeno, 48 nebo 64 nejčastějších tříd | jedno písmeno na slovo; dvojice se srazí do jednoho |
| I421, `2026-12-07_grouped_edit_reader` | jen úprava jako číslice, k = 2 až 4 slova → 1 písmeno | kmen zahozený; písmeno přes víc slov, ne dvě ve slově |
| I422 a I423, `2026-12-07_anchor_shift_reader` | abeceda[(pos(kmen) + delta(úprava)) mod 17] → 1 písmeno | kmen a úprava se sečtou do jednoho písmene |
| `2026-12-07_anchor_over_words` | k slov → 1 písmeno (kotva + posun), nebo slovo = znak na paprsku a prstenci | jedno písmeno na slovo nebo na víc slov |
| I398, `2026-11-24_wordwise_units` | každá jednotka kanonu = písmeno, jedna společná mapa, nuly `inside` a `chain` | víc písmen na slovo, ale jedna mapa přes jednotky, ne kmen proti úpravě |
| `per_page_unit_decoder.py`, `positional_slot_decoder.py` (`remotefox/remotefox_otoceni_a_uprava.md`) | 2 až 4 písmena na slovo po jednotkách s klíčem na stránku; tři poziční abecedy | kód mimo `main`, bez složky výsledků a bez brány C + E; jednotky slova, ne kmen N4 proti úpravě |
| I336, I337, I420, I424 až I427 | čtveřice na číselníku, výběr slov, dva disky, popisy | netýká se |

Zpřesnění 8. 12. 2026 k řádku `per_page_unit_decoder.py`: „bez brány C + E“ není přesné. Sonda C a E přes `box.battery.decrypt` počítá a proti nulám je srovnává; chybí jí pravidlo „nad všemi losy“ (hlásí z a počet losů), 20 losů na nulu (výchozí je 12) a registrace před během na rukopisu.

## Entropie půlek slova

`entropy_run.txt` (`pair_run.py entropy`). Cíl ze zadání: obě půlky kolem 3,5 až 4 bitů; půlka pod 2,5 bitu = slabé členění, označené předem.

| členění | první \| druhá půlka | ruka 2: tříd, bity první / druhá / druhá po první | ruka 3 | f66r + f57r | nerozloženo |
|---|---|---|---|---|---|
| `stem` | kmen N4 \| celá úprava (předpona, počet `e`, konec) | 762 a 55; 7,00 / 4,29 / 1,39 | 1 346 a 70; 8,06 / 4,63 / 1,38 | 7,19 / 4,28 / 0,71 | 0 |
| `head_p1` | předpona + hlava \| běh `e` + konec | 771 a 11; 7,05 / 2,77 / 1,35 | 1 435 a 12; 8,30 / 2,71 / 1,17 | 7,39 / 2,54 / 0,52 | 0 |
| `head_p2` | hlava \| předpona, běh `e` + konec | 689 a 42; 6,58 / 3,96 / 1,82 | 1 244 a 43; 7,71 / 4,07 / 1,76 | 7,08 / 3,67 / 0,83 | 0 |
| `mask` | nejdelší z 24 začátků (`qok`, `ok`, `ch`, …) \| konec, který napíše maska nad `e e o d y`, nebo jeden znak rodiny `a` (pravidlo I427) | 20 a 21; 3,17 / 3,29 / 2,77 | 22 a 29; 3,49 / 3,77 / 3,26 | 3,22 / 3,83 / 2,52 | 0,53 / 0,58 / 0,65 |

- Pod prahem 2,5 bitu není žádná půlka; `head_p1` je těsně nad ním (2,54 až 2,77) a jeho druhá půlka má 10 až 12 tříd, tedy méně než 17 písmen.
- První půlka má všude kromě masky 6,6 až 8,3 bitu, protože kmenů jsou stovky; pod hypotézou jsou to homofony. Jediné členění s oběma půlkami v cíli je maska, a ta nerozloží 49 až 65 % slov (ta čtečka hlásí jako nepřečtená, nezahazuje je).
- Osa `merge` (`-eody` a `-edy` jedna třída) v ruce 2 nic nemění, v ruce 3 ubere 13 tříd kmene; osa `cut` (úvodní vysoký znak odstavce jako nastavení) ubere až 44 tříd první půlky (u masky žádnou).

## Jak se čte

- **Text** z `box.sources`, první čtení slova. Ruka 2 f75r až f80v, ruka 3 f103r až f108v (12, 6 a 3 strany), f66r + f57r (učí se na f66r, čte se f57r) a f66r + f57r + f88v (učí se na f66r a f88v). Stránky střídavě: liché učení, sudé odložené.
- **Osa A.** Každá třída první půlky a každá třída druhé půlky dostane jedno ze 17 písmen (dvě mapy mnoho-na-jedno do téže abecedy), obě se hledají společně na proloženém proudu učicích stránek. Skóre je trigram latiny nad písmeny + kanál homofonů **zvlášť pro každou půlku** (`box.battery.many_to_one_groups`): se společným kanálem stojí písmeno psané napůl kmeny a napůl úpravami o bit na výskyt víc a hledání táhne ke klíči, kde každé písmeno patří jedné půlce slova. Pořadí `12` = L1 pak L2, `21` = L2 pak L1. Pořadí abecedy se nehledá, odpřehází ho řešič baterie.
- **Osa B.** Kotva = místo znaku kmene N4 na řadě prstence 2 (`box.battery.stem_runs`, pravidla `tall` / `first` / `last`), brané z kmene bez `y`, které v N4 zastupuje konec: `chedy` má kmen `ch y`, kotva se hledá v `ch` a nepadá do `y`. Kmen bez znaku řady (`ch`, `sh`, rodina `a`, lavice) má vlastní hledané místo. L1 = abeceda[místo], L2 = abeceda[(místo + posun úpravy) mod 17]; posuny, ta místa a pořadí abecedy se hledají (`box.battery.additive_key`, místa řady daná; první stupeň, volná písmena tříd, dvoustupňovým hledáním osy A).
- **Nepřečtené:** půlka, jejíž třídu učicí stránky neměly, a slovo, které členění nerozloží; oboje je pro baterii skluz a láme řetěz. Podíl je v každém řádku výpisů.
- **Konec je baterie:** odložená písmena jako `decrypt.Reading` (úsek = stránka, písmeno jedno místo), `decrypt.solve(shifts=False)`, `decrypt.segment`.
- **Přečteno** = C i E nad všemi 20 losy každé nuly osy. z je vedle a nerozhoduje.
- **Druhé semínko hledání** u každé buňky, která projde bránou: pohled jde na rukopis, jen když plant projde v obou rukou pod oběma semínky, a na rukopisu musí pod oběma číst.

## Nález o hledání: starý rozpočet pravý klíč nenajde, ač má lepší skóre

`search_check_run.txt` (`pair_search_check.py`): plant osy A (`stem`, pořadí 12, 12 stran), skóre v bitech na písmeno učicích stránek, tři semínka.

| | ruka 2 (488 tříd, 4 818 písmen) | podíl písmen jako zasazené | ruka 3 (700 tříd, 5 544 písmen) | podíl |
|---|---|---|---|---|
| zasazený klíč | −5,406 | 1 | −5,577 | 1 |
| všechny třídy naráz, start žíhání 6 bitů (rozpočet čteček z 5. a 7. 12.) | −5,578 / −5,643 / −5,607 | 0,14 / 0,10 / 0,15 | −5,844 / −5,812 / −5,782 | 0,10 / 0,03 / 0,05 |
| všechny třídy naráz, start 300 bitů, 16 restartů | −5,260 / −5,260 / −5,463 | 0,90 / 0,89 / 0,47 | −5,847 / −5,844 / −5,827 | 0,13 / 0,08 / 0,05 |
| dva stupně: napřed 80 nejčastějších tříd, pak celý proud (tahle sonda) | −5,260 / −5,260 / −5,261 | 0,89 / 0,89 / 0,89 | −5,499 / −5,438 / −5,501 | 0,76 / 0,88 / 0,76 |

- Se startem 6 bitů vrátí hledání klíč, který má **horší** skóre než zasazený, a čte 3 až 15 % písmen: čtečka je slepá z důvodu, který není v textu. Tah třídy viděné třistakrát stojí stovky bitů, takže časté třídy zamrznou tam, kam je položil náhodný start.
- Horký start stačí na 488 tříd, na 700 ne; dva stupně (časté třídy samy, vzácné lámou řetěz; pak celý proud s dožíháním z 10 bitů) najdou klíč v obou rukou.
- **Čeho se to může týkat:** jen nerozhodnutých buněk starších čteček, které hledají `many_to_one` nebo `additive_key` nad stovkami tříd se startem 6 bitů (I419, I421 až I423, `anchor_over_words`): buňka, kde plant nebyl přečten, mohla být nepřečtená kvůli hledání. Kde brána plant přečetla, se netýká: tam hledání klíč našlo a verdikt o rukopisu stojí. Ověřeno to není; je to rozhodnutí o dalším běhu, ne nález o rukopisu.

## Plant a brána

Plant: latina psaná týmž pravidlem na tvar úseku jeho vlastními slovy. Klíč téhož druhu se proloží tak, aby slova každé DVOJICE písmen dávala podíl té dvojice v jazyce; otevřený text se bere po dvou písmenech a každou dvojici píše slovo úseku, jehož půlky ji nesou, losované podle četnosti. Dvojice, kterou žádné slovo nenese, se vynechá (`skipped`). Knoflíky písaře (stejná třída pro opakovanou dvojici, zůstat na téže první půlce, slovo dvakrát) se nastaví na podíly stejných sousedů v rukopisu. Bez výplně, bez chyb písaře.

Profil, rukopis / plant, 12 stran, pořadí 12 (`profiles_run.txt`):

| | tříd slov | bity první půlky | bity druhé | druhá po první | stejné slovo vedle | stejná první půlka vedle | vynecháno dvojic |
|---|---|---|---|---|---|---|---|
| ruka 2, A `stem` | 1 116 / 786 | 7,00 / 7,13 | 4,29 / 4,85 | 1,39 / 1,37 | 0,013 / 0,015 | 0,038 / 0,040 | 0,04 |
| ruka 3, A `stem` | 1 904 / 1 268 | 8,06 / 7,82 | 4,63 / 4,95 | 1,38 / 1,37 | 0,011 / 0,012 | 0,033 / 0,035 | 0,00 |
| ruka 2, A `head_p2` | 1 129 / 791 | 6,58 / 6,75 | 3,96 / 4,48 | 1,82 / 1,80 | 0,013 / 0,013 | 0,049 / 0,043 | 0,10 |
| ruka 2, A `head_p1` | 1 129 / 718 | 7,05 / 6,80 | 2,77 / 3,19 | 1,35 / 1,47 | 0,013 / 0,011 | 0,030 / 0,027 | 0,25 |
| ruka 2, A `mask` | 155 / 145 | 3,18 / 3,75 | 3,29 / 3,69 | 2,77 / 2,85 | 0,038 / 0,036 | 0,138 / 0,119 | 0,22 |
| ruka 2, B `tall` | 1 116 / 703 | 7,00 / 6,78 | 4,29 / 4,72 | 1,39 / 1,46 | 0,013 / 0,013 | 0,038 / 0,036 | 0,27 |

Plant má o čtvrtinu až třetinu méně tříd slov než rukopis (dvojice písmen si vybírá častá slova) a druhou půlku o půl bitu bohatší; sousedy a podmíněnou entropii drží.

Brána (`gate_run.txt`):

| | sonda síly (C i E nad 20 losy `line`) | přečteno, semínko 1 | přečteno, semínko 2 | pohledů v obou rukou pod oběma semínky |
|---|---|---|---|---|
| A, 12 stran | 59 z 64 buněk | 54 | 52 z 54 | 23 z 32 (`stem` 6, `head_p1` 3, `head_p2` 7, `mask` 7) |
| A, 6 stran | 8 z 10 | 7 | 3 ze 7 | 0 z 5 |
| A, 3 strany rukou | 4 z 10 | 3 | 1 ze 3 | 0 z 5 |
| A, f66r + f57r a + f88v | 0 z 10 | 0 | | 0 z 10 |
| B, 12 stran | 4 z 28 | 3 | 0 ze 3 | 0 ze 14 |
| B, kratší a f66r | 0 z 6 | 0 | | 0 ze 4 |

- Přečtené planty A na 12 stranách: C −3,32 až −3,65, E 0,28 až 0,66, zpět 0,73 až 1,00 písmen; mediány nul C −3,74 až −4,60, E 0,20 až 0,50.
- Devět pohledů A na 12 stranách je nerozhodnutých: v jedné ruce nebo pod jedním semínkem plant neprošel sondou (hledání klíč nenašlo nebo jen zčásti, zpět od 0,01) nebo bránou (E nad 15 až 19 z 20 losů `adjust` či `halves`).
- Druhé semínko má smysl: u 11 buněk, které prošly prvním, druhé neprošlo (2 na 12 stranách A, 4 na 6 stranách, 2 na 3 stranách, 3 u B).
- S 5 % lokálních chyb (půl špatné slovo, půl prohozená sousední slova řádku), jen pro informaci: A přečten v 8 z 10 buněk, zpět 0,70 až 0,92; B v žádné ze 2.

## Křížová kontrola slepé skvrny

12 stran, proti nule `line` (`gate_run.txt`); C textu / medián C nuly, v závorce kolik z 20 losů je pod textem v C a v E.

| plant psaný | čtečka | ruka 2 | ruka 3 | |
|---|---|---|---|---|
| dvěma písmeny (A `stem` 12) | dvě písmena (A `stem` 12) | −3,43 / −3,94 (20, 20) | −3,38 / −4,04 (20, 20) | přečteno, zpět 0,90 a 0,91 |
| dvěma písmeny | jen kmen → písmeno | −4,80 / −4,76 (3, 20) | −4,69 / −4,72 (14, 17) | nepřečteno |
| dvěma písmeny | jen úprava → písmeno | −4,72 / −4,69 (4, 20) | −4,67 / −4,79 (19, 3) | nepřečteno |
| dvěma písmeny | kotva + posun → 1 písmeno (I422) | −5,00 / −4,90 (0, 10) | −4,87 / −4,98 (19, 4) | nepřečteno |
| jedním písmenem (kotva + posun) | dvě písmena, A `stem` 12 | −3,91 / −3,86 (2, 11) | −4,02 / −3,92 (1, 4) | nepřečteno |
| jedním písmenem | dvě písmena, B `tall` 12 | −3,83 / −3,80 (4, 11) | −3,94 / −3,83 (4, 15) | nepřečteno |

Slepá skvrna existuje: text psaný dvěma písmeny na slovo dosavadní druhy čteček nevidí, a naopak. Tahle čtečka ji zavírá pro osu A na 12 stranách.

## Rukopis

`verdict_run.txt`, `manuscript_run.txt`. Registrace `519faacb…` (`registration.json`) před prvním čtením rukopisu; 23 pohledů × 2 ruce × 2 semínka = 92 buněk, každá se třemi nulami po 20 losech. Předpověď zapsaná v registraci: nečte žádný pohled.

| členění | buněk | C rukopisu | E rukopisu | mediány nul C | mediány nul E | nepřečteno | C nad všemi 20 losy `halves` | C nad všemi 20 losy `adjust` |
|---|---|---|---|---|---|---|---|---|
| `stem` | 24 | −3,70 až −3,92 | 0,31 až 0,52 | −3,78 až −4,48 | 0,34 až 0,45 | 0,07 až 0,10 | 14 | 4 |
| `head_p1` | 12 | −3,46 až −3,90 | 0,35 až 0,52 | −3,48 až −3,86 | 0,39 až 0,49 | 0,07 až 0,11 | 5 | 1 |
| `head_p2` | 28 | −3,77 až −4,00 | 0,35 až 0,49 | −3,81 až −4,43 | 0,35 až 0,46 | 0,06 až 0,09 | 9 | 0 |
| `mask` | 28 | −3,66 až −4,04 | 0,18 až 0,31 | −3,67 až −4,11 | 0,21 až 0,31 | 0,54 až 0,58 | 3 | 1 |

- **Přečteno 0 z 23 pohledů.** Dvě buňky splní pravidlo pod jedním semínkem (ruka 2 `stem` 21 `cut`, semínko 1; ruka 3 `head_p1` 12 `merge cut`, semínko 1), pod druhým semínkem a v druhé ruce ne. Bez druhého semínka by se četly jako nález.
- Po nulách, přes všech 92 buněk: C nad všemi 20 losy `line` ve 13, `adjust` v 6, `halves` ve 31; E ve 20, 14 a 13. Medián z: C +0,5 / 0,0 / +1,1, E +1,0 / +0,3 / +0,2.
- Rukopis leží tam, kde jeho nuly (C kolem −3,8), plant o 0,3 až 0,5 bitu na písmeno výš.

## Ukázka

`show_f66r_f57r_stem_12_run.txt`: osa A, `stem`, pořadí 12, klíč hledaný na f66r, čtený f57r. Tenhle pohled je **nerozhodnutý** (plant čtečka na tak krátkém úseku nevrátí: zpět 0,11), řádky jsou ukázka toho, co klíč dělá, ne čtení; f66r je navíc učicí stránka.

```
f66r.54 (učicí stránka)
   qokeeody   keoy | qo/2/dy   -> i l
   qokeody    keoy | qo/1/dy   -> i s
   qokeody    keoy | qo/1/dy   -> i s
   qokar      kar | qo/0/-     -> o r
   sheky      sheky | -/1/y    -> u t
   qokeeody   keoy | qo/2/dy   -> i l
   okedy      ky | o/1/dy      -> o u
   kodary     kodary | -/0/y   -> c a
   čte se: ilisisorutilouca

f57r.3 až f57r.6 (odložená stránka; mezi f57r.5 a f57r.6 je hranice odstavce)
   f57r.3  qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody   il ?t is su iu se ss i?
   f57r.4  dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s  ?i ?t se al ?t in ?e se ?i
   f57r.5  qokcho daiin cheeodam                                            ?r lo ?o
   f57r.6  tcheodal okam chckhey okchdy doctho opchey dy kedaiin oforam     ?o ?n ct ap ?i im ?a ?d ?n
```

Na f66r.54 je vidět, co hypotéza od textu žádá: čtyři slova s kmenem `keoy` dají otevřený text s týmž písmenem ob jedno (`i?i?i?…i?`), a mění se jen druhé. Na f57r je nepřečtených 29 % písmen: kmeny, které f66r nemá (`cheooky`, `dchos`, `tcheodal`, …).

Tři nejlepší pohledy na 12 stranách ruky 2 (podle počtu nul, nad kterými stojí celých 20 losů), odložené stránky, jak je píše řešič, vedle plantu téže osy a prvního losu nuly `halves` (`show_stem_21_merge_run.txt`, `show_stem_12_run.txt`, `show_head_p2_21_cut_run.txt`; prvních ~150 písmen):

```
A stem, pořadí 21, merge
  rukopis  esresiref?tae?erorisercuorinutmaaligali?i?attuetcui?i?umdeusaffoorininenesumenreseofpousairiusiderunidutrenisieminesinesaoideiatuioridal??esortaarniumuereuei
  plant    isdee?iraniadisputantetaliganeonfidosifiomn?sde?ignitadefidosofie?reditiutauistotilesauicanng?tolomeunesomnesaliiueraciterfilosofantescettameniiueriiudigotorusdicuntu   (zpět 0,90)
  halves   iurumetum?dus?rpunedicuinmodicaumdelide?i?ireiscuin?i?itaatlateadmedisipuretaoramatdoiscaeeemradipesadicaamecetrulicusicuidnieureeamedide??comeuscuectaaaamaa?ilisuet

A stem, pořadí 12
  rukopis  reametam?cas?egabonicainmedicuamtebite?i?ireiscain?i?ituutruteocmodisigalutuneumutdeodcueeemludipumudicuumeretralicasicaoesieareeumodide??comoascaerpuuuumuu?ilisaet
  plant    dinomeliisdeopapiadiaputte?a?ilinecnon?ilosotiumneediglitate?ilosoliopreditiutaristotidita?inennaptocoreusetomne?abiiuerocitersilosopandessestamenuiueriiudicatoreica   (zpět 0,90)
  halves   mitaestn?ssx?tsarsteniasiotalistuesuui?u?iiiaultas?o?iuiitruituuixtesiriosurntiaisanmacpeteuosmtainrmtliitesectnascisscimsrbeieseuitmeui?uc?imsenteescititis?taimiese

A head_p2, pořadí 21, cut
  rukopis  igmanimabnori?etccitatlisuinusoratipati?i?aloieslii?i?umseubapbecuininamasumilmenesucuusaimiusitaculitusmetinieminesinesiuideiaruicuitanr?escuoramtiumuemeuei?inatnin
  plant    tetalibinecnonpisupiomnesmeri?nitatepisopiepreditiutaristotilesuuicennaptomeusetomnesuliiferaciterpis?ntessettameniuueriiudicutoresdidunturmatematiciumatesimediaprod   (zpět 0,94)
  halves   ifiiceticnfmo?ituusuipeeriscinumarefire?i?ireeonuer?i?inuatiureofiscidiresanuliacatisostueeecsusitamusinuacemettusitudituoidieumeeuisside?mtaismoleemtuauacau?isireet
```

V plantu je vidět latina i s chybami čtení (`…reditiutauistotilesauicanng?tolomeunesomnesaliiueraciterfilosofantes…`, ve třetím pohledu `…reditiutaristotilesuuicennaptomeusetomnes…`; čte se jako „…aristotiles auicenna ptolomeus et omnes alii ueraciter filosofantes…“). Z rukopisu řešič skládá slabiky latiny (`…ininenesumen…`, `…inesinesa…`, dál v témž výpisu `cuininininem`, `cuinusinusin`): je to opakování týchž dvojic, žvatlání přepsané do písmen, a nula `halves` dává totéž.

## Kde se to láme

- **Proti `adjust` rukopis nestojí.** Když se úpravy rozdají mezi slova téhož kmene na stránce, čte se text stejně dobře (C nad všemi 20 losy v 6 z 92 buněk, medián z 0,0). Která úprava stojí u kterého výskytu kmene, tedy pod pevnou mapou úprava → písmeno žádný jazyk nenese.
- **Proti `halves` C stojí často** (31 z 92 buněk, u členění `stem` 14 z 24), E ne (13 z 92). Čtečka tedy něco vidí, ale je to známá věc: které úpravy chodí s kterým kmenem uvnitř slova. Nula `adjust` tuhle vazbu drží a rukopis nad ní nestojí; z hypotézy tak zbývá jen vazba kmen a úprava, ne dvě písmena.
- **Maska:** v pěti buňkách ruky 2 je C rukopisu pod všemi 20 losy `halves` (z −2,6 až −5,3): vlastní párování začátku a konce slova je pro latinu horší než párování se sousedem. Přes všech 28 buněk masky je medián z 0,0, takže to neberu jako pravidlo, jen jako místo, kam se podívat.
- **Osa B se láme dřív než u čtečky, na slovech** (`unwritten_pairs_run.txt`, ruka 2, 12 stran). L1 = abeceda[místo kotvy] znamená, že každá kotva je JEDNO písmeno na začátku dvojice: kotva `k` má 28,8 % slov (`tall`; 23,3 % `first`, 26,0 % `last`), `o` 13,2 %, `t` 12,4 %, kdežto nejčastější písmena latiny v abecedě sedmnácti mají `i` 11,6 %, `e` 10,9 %, `u` 9,3 %. Pod proloženým klíčem má slovo jen 152 z 289 dvojic písmen (`tall`; 155 `first`, 178 `last`) a 27,7 % dvojic otevřeného textu žádné slovo nemá (22,1 % a 15,9 %): chybí třeba `tu`, `si`, `re`, `li`, `de`, `di`, `ur`, `ac`, `ar`, `ne`, `as`, `ss`, `un`, `pe`, `le` (`tall`), `nt`, `li`, `or`, `de`, `ni` (`first`). U osy A chybí 4,1 % (`an`, `ib` a vzácné). Plant B je proto děravá latina a volná mapa tříd na něm najde hlubší nesmysl (−5,0 bitu na písmeno) než zasazený klíč (−5,23; jednorázová diagnostika při stavbě, ruka 2 `tall`, bez vlastního výpisu); čtečka ho nevrátí a osa je nerozhodnutá. Samo o sobě to říká: pravidlem „kotva z řady = první písmeno“ latinu slovy rukopisu napsat nejde, dokud je `k` čtvrtina kotev.
- **Krátké úseky:** na 6 stranách projde jedním semínkem 7 z 10 buněk a oběma v obou rukou žádný pohled; na f66r + f57r se čte ~150 až 170 písmen a plant se nevrací (zpět 0,00 až 0,53).

> ?? Hypotéza z lomu (stavitelka, neměřená): pevná mapa úprava → písmeno je to, co neplatí. Rukopis nestojí nad `adjust`, ale vazbu kmene a úpravy čtečka vidí; úprava tedy není druhé písmeno téže abecedy čtené vždy stejně, nýbrž se čte ve stavu, který zanechalo slovo před (šev jako otisk stavu kola z konce předchozího slova). Zkouška týmiž komponentami: třída druhé půlky = (úprava, poslední znak předchozího slova), tedy L2 = g(úprava, šev), první půlka beze změny; nula `adjust` rozdává úpravy jen mezi slova téhož kmene se stejným švem. Když ani to nestojí nad `adjust`, úprava písmeno nenese v žádné pevné tabulce.

## Shoda poolu s lokálním během

Zkušební díl pod vlastním jménem, týž skript lokálně a na stroji jiné architektury: na 6 stranách ruky 2 (2 345 slov) sedí řádek textu i všech 20 losů nuly na číslici. Na textu o 62 čtených písmenech (`mask`, f66r + f57r + f88v) sedí řádek textu a `order` i `unread` všech losů, ale 5 z 20 losů se liší v C a E: písmena čtečky jsou stejná, rozchází se `decrypt.solve`, který u písmen, jež se v krátkém textu nevyskytnou, vybírá mezi remízami. Úseky s f66r jsou proto spočítané lokálně; všech 12 jejich buněk je nerozhodnutých.

## Rozhodnutí, která nejsou moje

- Jestli se kvůli nálezu o hledání mají znovu pustit nerozhodnuté buňky I419, I421 až I423 a `anchor_over_words` s horkým startem a dvěma stupni.
- Jestli se má zkoušet osa B s volnou kotvou (L1 = abeceda[hledané místo kmene]); s kotvou z řady latinu slovy rukopisu napsat nejde.
- Jestli jít po hypotéze z lomu (druhá půlka čtená švem).

**Soubory:** `registration.json` (registrace před rukopisem s otisky), `plant.jsonl` a `manuscript.jsonl` (řádek na text a na nulu buňky), `entropy_run.txt`, `search_check_run.txt`, `gate_run.txt` (sonda a brána, řádek na buňku), `profiles_run.txt`, `unwritten_pairs_run.txt`, `manuscript_run.txt`, `verdict_run.txt`, `show_*_run.txt`. Cena: planty 48,7, rukopis 28,3, dohromady 77 jádro-hodin (x86_64 a aarch64), k tomu necelá jádro-hodina lokálně. Z výpisů nebylo nic odstraněno (žádné varování interpretu ani místní cesta v nich není).
