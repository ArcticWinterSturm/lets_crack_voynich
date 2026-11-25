# 2026-11-25 margin_examples

```toml
jmeno = "margin_examples"
datum = 2026-11-25
co = "Patnáct nápisů na okraji f66r jako VZOROVÉ PŘÍKLADY kola f57v: nápis je to, co kolo vydá při nastavení, které říkají znaky bloku (nápis + dva, někde tři znaky sloupce). Tabulka skladeb každého nápisu z nejvýš tří kusů položek kola; rodina pravidel „znaky bloku → natočení → nápis“ (4,7 milionu členů); zvlášť varianta, kde nápis není výstup, ale jméno nastavení řady proti prstenci 1"
otazka = "Vydá jedno pravidlo (nastavení podle znaků bloku + opis z niti) víc z patnácti nápisů než totéž hledání se znaky přeházenými mezi bloky, na rozdaném kole a na slovech knihy stejných délek?"
mira = "Jeden člen (nastavení + opis) pro všech 15 bloků: kolik nápisů napíše přesně; vedle kolik znaků dá na správném místě (znaky napsané přes délku nápisu se odečítají). Nejlepší člen rodiny pro každé z obou čísel."
nula = "Nejlepší člen celé rodiny týmž kódem (1) s dvojicemi a trojicemi znaků přeházenými mezi bloky, (2) na kole rozdaném `matched` (`box.wheel.dealt_items`, prstence 1, 3, 4; řada a značky stojí), (3) místo nápisů 15 slov z řádků f66r stejných délek. p max = největší ze tří p, na přesných nápisech."
kontrola = "Zasazené nápisy: jeden člen rodiny napíše 15 „nápisů“ ze skutečných znaků bloků, ve dvou z nich jeden glyf opsaný špatně. Registrováno přes `box.control` před během: zasazeného člena nikdo nepřekoná a p max ≤ 0,05 v ≥ 0,8 textů (vyšlo 3 ze 3 a 3 ze 3); zasazeno jen 8 bloků z 15, ostatní se skutečnými nápisy, p max ≤ 0,05 v ≥ 0,8 (2 ze 2); nápisy zasazené ze znaků přeházených mezi bloky p max ≤ 0,05 v ≤ 0,2 (0 z 1). Prošla celá."
skript = "workbench/b0/2026-11-25_okraj/margin_common.py (stav kola ze znaků, opis, míra, hledání), margin_test.py (test s kontrolou a ukázka), margin_table.py (tabulka skladeb a tři pozorování okem), margin_name.py (varianta: jméno nastavení); staví na workbench/b0/2026-11-24_sloupec_volba/ring_choice_common.py"
commit = "viz git log"
verdikt = "Nápis jako výstup kola při nastavení podle znaků bloku: ne (kontrola prošla, síla 1,00). Varianta „nápis = kotva na prstenci 1 + znak řady pod jejím řezem“: slabé, jen náznak (po prohlédnutí, bez zasazené kontroly)."
vysledek = "Rodina 2376 nastavení × 1992 opisů: rukopis 2 nápisy z 15 přesně (`saly`, `saiin`, obě celé položky prstence 1), nuly dohromady 1,13 ± 0,34; p 0,20 proti přeházeným znakům, 0,10 proti rozdanému kolu, 0,17 proti slovům knihy. Znaky: 18 z 67 proti 16,0 (p 0,70). Zasazený člen: 13 z 15 proti nule 1,8 až 3,4; zasazeno 8 z 15: 6 přesně proti 2,1. Tabulka: `qotesy` a `qolsa` nejdou z nejvýš tří kusů vůbec, jedním kusem jdou jen `saly` a `saiin`; `ary`, `yk` a `rar` na kole jako kus nejsou. Varianta: 8 z 15 nápisů je kotva prstence 1 nebo její začátek + jeden znak (slova knihy 4,4 ± 1,5; p 0,018); znak bloku stojí pod řezem kotvy u 4 (`saly`/`d`, `saiin`/172, `qor`/`d`, `qokal`/`r`) proti 1,9 při přeházených znacích (p 0,068), 1,2 na rozdaném kole (p 0,025), 0,8 u slov knihy (p 0,004)."
fakta = ["I401"]
soubory = ["table_run.txt", "margin_test_run.txt", "margin_show.txt", "margin_name_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree okraj_1125), 25. 11. 2026"
```

**Hypotéza je agentky kola, ne jeho slova:** patnáct nápisů na okraji f66r jsou vzorové příklady; nápis je to, co kolo vydá při nastavení, které říkají znaky sloupce vedle něj. Opačný směr než I400 (tam se z místa nápisu psaly řádky bloku).

**Jeho věty, o které se opírá** (RemoteFox, doslova):
- 10. 11. 2026 ~20:00: „ten druhej text ma mozna pointu ze to slovo tam muze byt slozeny z dvou veci, jako fary f+ary. je na disku 1 ary?“; „hm, na prstenci 4 je taky ar (171 ar / 171ar)“; „ja nevim jak bys nastavovala ten disk podle slov, ale chtelo by to zkusit“.
- 24. 11. 2026: „tohle bylo msleno tak ze na 66 je v ty rade pred textem pouzit znak x. tudiz vis ze se tim musi nastavovat kolo, ktery ma x, ne jiny kolo.“; „jo, jako pokud projdes ty znaky v f66 tak by ti melo byt jasny ktery kruhy to budou ne? a jsou tam pro kazdy napis nalevo dva znaky“; „2 se taky může točit vůči 1“; k zobáčkům: „počítal bych prostě obojí. nebo že se točí všechny disky že. idk. nebo to taky třeba nejsou zobáčky a kolo vůbec žádné zobáčky nemá.“
- 24. 11. 2026 (tvar díry): „myslim si ze vstup je nejak natoceni zobacku, pravdepodobne na kole 2. do toho jsou zamichany disky.“
- 25. 11. 2026: „to slovo nalevo neumim interpretovat. znak pred kazdym radkem je bud a) nastaveni jednoho kruhu pro ten radek, nebo b) tim ze tam jsou dva, nastaveni dvou kruhu. cleartext do kola vstupuje tak, ze nastavis nejaky znak (zobacek, mozna, kruhu 3) na znak odpovidajici znaku z cleartextu na kruhu 2.“ a „co dela to slovo nalevo v 66? vypada to skoro jakoze se nejak transformuje, nechapu jak.“

**Čím se to liší od dřívějška.** I77 (šablona sedmi slov, poslední souhláska mezi znaky), I86, pravidla P1 až P6 a dvoukusové programy na `dary`, `fary`, `rary` kolo podle znaků bloku netočily. Tady znaky bloku staví prstence a nit a nápis se z toho stavu opisuje.

## 1. Tabulka skladeb (`table_run.txt`, ukázka bez statistiky)

Kus = začátek položky, její konec, nebo celá položka (jednoznaková značka jen celá); prstence 1, 3, 4 a řada; nejvýš tři kusy, každý z jiného prstence. U každé skladby je, o kolik by se který prstenec musel pootočit, aby kusy ležely na jednom paprsku, a který znak řady pod paprskem stojí (`*` = je mezi znaky bloku).

| nápis | znaky | skladeb | bez otočení | do jednoho místa řady | znak bloku na paprsku | kusů 1 / 2 / 3 |
|---|---|---:|---:|---:|---:|---|
| `rary` | `y o` | 1259 | 2 | 2 | 359 | 0 / 0 / 1259 |
| `sals` | `s sh` | 2013 | 1 | 5 | 1084 | 0 / 24 / 1989 |
| `qor` | `y d o` | 132 | 0 | 0 | 35 | 0 / 12 / 120 |
| `dary` | `f` 169 | 2749 | 2 | 4 | 175 | 0 / 94 / 2655 |
| `ykeol` | `x air` | 106 | 0 | 0 | 0 | 0 / 0 / 106 |
| `saly` | `d sh` | 2100 | 1 | 1 | 46 | 1 / 26 / 2073 |
| `salf` | `y f` | 550 | 0 | 1 | 306 | 0 / 4 / 546 |
| `fary` | `f y o` | 394 | 0 | 0 | 289 | 0 / 0 / 394 |
| `qotesy` | `d s` | 0 | – | – | – | – |
| `ykaly` | `f e` 172 | 327 | 0 | 0 | 0 | 0 / 0 / 327 |
| `doly` | `x t o` | 486 | 1 | 1 | 49 | 0 / 0 / 486 |
| `saiin` | 195 `l` | 823 | 4 | 4 | 151 | 1 / 162 / 660 |
| `qokal` | `r t` | 92 | 2 | 2 | 0 | 0 / 20 / 72 |
| `qolsa` | `o x` | 0 | – | – | – | – |
| `raral` | `p d` | 391 | 0 | 1 | 24 | 0 / 0 / 391 |

- **`qotesy` a `qolsa` nejdou z nejvýš tří kusů vůbec.** Jedním kusem jdou jen `saly` a `saiin` (celé položky prstence 1).
- Šest nápisů (`rary`, `ykeol`, `fary`, `ykaly`, `doly`, `raral`) jde jen ze tří kusů, typicky dvě jednoznakové značky a jeden kus položky. Skladeb je pak stovky až tisíce, protože `r`, `y`, `d`, `o`, `l`, `s` jsou na kole mnohokrát; skladba sama nic neříká.
- Kde se zdroje liší: papírový přepis (použitý) proti tabulce výšek na skenu dává jiné znaky u 10 bloků z 15 (`ykeol`, `saly`, `salf`, `fary`, `qotesy`, `ykaly`, `doly`, `saiin`, `qolsa`, `raral`; výpis v hlavičce `table_run.txt`).

**Tři pozorování agentky kola okem, ověřená z dat:**
1. **Řez `sal|y` u `d`: sedí.** Nit přes `d` první čtvrtiny řady (319,2°) leží na prstenci 1 v glyfu `y` položky `saly`, vlevo od ní je `sal`. Blok `saly` má znak `d`. Znak `d` mají ale i bloky `qor`, `qotesy`, `raral`.
2. **Sousedé `f s y` na prstenci 4: sedí** (položky 9, 10, 11 na 17,0°, 24,2°, 31,8°). Pod nit přes `d` by je postavilo otočení čtyřky o −57,8°, −65,1°, −72,6°. Poslední znak nápisu je mezi znaky bloku u `sals` (`s`) a `salf` (`f`), u `saly` ne (`d`, `sh`).
3. **Řady: `sal` je na kole jen jako začátek `saly`, `qo` jen jako začátek `qokar`; `ary`, `yk` a `rar` na kole jako kus nejsou.** `ar` je celou položkou na prstenci 1 (místo 4) a 4 (místo 18) a koncem `sar`, `qokar`, `dkedar`, `kedar`, `teodar`. Řada `-ary` tedy z kola nejde jinak než `r`/`d`/`f` + `ar` + `y` ze tří míst.

## 2. Rodina „znaky bloku → natočení → nápis“ (`margin_test_run.txt`)

**Stav** = otočení čtyř prstenců a úhel niti. **Nastavení** (2376, žádná osa nerozhodnutá předem):
- disky: 1|2|34, 1|2|3|4 (řada se točí i proti prstenci 1), 12|3|4;
- znak na víc prstencích staví všechny / řadu jen když ho má sama / řada se netočí;
- co znak dělá s prstencem, který ho má jako položku: postaví ho pod nit (nit začíná na nulové čáře) / k zobáčku prstence 3 / k zobáčku prstence 4 (disk, který zobáček nese, míří zobáčkem na kopii znaku v řadě) / proti témuž znaku řady;
- role znaků bloku: všechny točí a nit skončí na paprsku posledního / prvního; poslední znak míří nit na svou kopii v řadě a ostatní točí; první míří a ostatní točí; první jmenuje prstence a staví se proti kopii posledního v řadě, a obráceně;
- výskyt znaku: první od nulové čáry / nejmenší pohyb;
- stav nesený z bloku do bloku / každý blok z nakreslené polohy;
- krok o položku: žádný / prstenec 1 nebo 4, po směru nebo proti (nesený stav: o jednu položku na blok; nenesený: o tolik položek, kolikátý je blok).

**Opis** (1992): jeden až tři kusy z různých prstenců (1, řada, 3, 4) v pořadí; kus položky pod nití: vlevo od glyfu pod nití, vlevo i s ním, od něj doprava, vpravo za ním, celá položka, jen ten glyf. 195 se čte jako 172.

| řádek | přesně z 15 | nuly dohromady | p znaky | p kolo | p slova knihy | znaků | kontrola |
|---|---:|---|---:|---:|---:|---|---|
| zasazený člen bez nesení (2 texty) | 13 | 2,9 až 3,4 | 0,05 | 0,05 | 0,05 | 43 proti 16,5 | nikdo ho nepřekoná |
| zasazený člen nesený s krokem (1) | 13 | 1,8 | 0,05 | 0,05 | 0,05 | 56 proti 14,5 | nikdo ho nepřekoná |
| zasazeno 8 bloků z 15 (2) | 6 | 2,1 | 0,05 | 0,05 | 0,05 | 20 a 24 proti 14 | |
| zasazeno ze znaků přeházených (1) | 2 | 2,8 | 1,0 | 1,0 | 1,0 | 13 proti 12,5 | má padnout, padl |
| **rukopis** | **2** | 1,13 ± 0,34 | 0,20 | 0,10 | 0,17 | 18 z 67 proti 16,0 (p 0,70) | |

- p 0,05 je dno dosažitelného při 19 losech na nulu; rukopis má 29 losů znaků a slov knihy a 19 rozdaných kol.
- **Kontrola prošla celá, verdikt: ne**, při síle 1,00. Člen, který by psal 8 nápisů z 15, by byl vidět (zasazený dává 6 přesně proti nule 2,1).
- Žádný člen nepíše 8 nápisů, takže se nic nepouštělo na řádky f66r (bod zadání podmíněný osmi nápisy).

**Dva nápisy, které jdou** (401 členů se dvěma, všichni týmž způsobem): `saly` a `saiin` jsou celé položky prstence 1; řada stojí proti prstenci 1, jak je nakreslená, a nit u `saly` leží na `d` první čtvrtiny (319,2°), u `saiin` na 307,1° u nulové čáry. Je to totéž, co už stojí v `column_ring_choice`, ne nový mechanismus.

## 3. Ukázka na osmi blocích (`margin_show.txt`)

**Člen jmenovaný před během** (disky 1|2|34, řada stojí; první znak bloku míří nit na svou nejbližší kopii v řadě, ostatní znaky postaví pod nit prstence, které je mají; opíše se celá položka prstence 1 pod nití a znak prstence 4 pod nití):

| blok | jak kolo stojí | nit | pod nití: prstenec 1 / řada / 3 / 4 | opíše | nápis |
|---|---|---|---|---|---|
| `sals` (`s`, `sh`) | r1 −143,6°, r3 a r4 +72,2° (`sh` jedničky i trojky pod nit) | 273,4° (`s` čtvrté čtvrtiny) | `s[h]` / `s` / `s[h]` / `[o]todal` | `sho` | ne |
| `saly` (`d`, `sh`) | r1 −97,8°, r3 a r4 +118,0° | 319,2° (`d` první čtvrtiny) | `s[h]` / `d` / `s[h]` / `[o]todal` | `sho` | ne |
| `salf` (`y`, `f`) | r1 −107,6°, r3 a r4 −86,1° (`f` jedničky i čtyřky pod nit) | 290,9° (`y` čtvrté čtvrtiny) | `f` / `y` / `okee[o]d` / `f` | `ff` | ne |
| `rary` (`y`, `o`) | r1 +8,6°, r3 a r4 −65,9° (`o` pod nit) | 290,9° | `o` / `y` / `o` / `d` | `od` | ne |
| `dary` (`f`, 169) | jak je nakreslené (169 má jen řada) | 350,1° (`f` první čtvrtiny) | `okee[s]` / `f` / `sh[e]s` / `aii[n]` | `okeesn` | ne |
| `fary` (`f`, `y`, `o`) | r1 −51,0°, r3 a r4 −37,6° | 350,1° | `o` / `f` / `o` / `s` | `os` | ne |
| `qor` (`y`, `d`, `o`) | r1 +38,7°, r3 a r4 −65,9° | 290,9° | `o` / `y` / `o` / `d` | `od` | ne |
| `saiin` (195, `l`) | r1 +43,1°, r3 a r4 −84,9° (`l` pod nit) | 298,6° (172 čtvrté čtvrtiny) | `l` / 172 / `l` / `s` | `ls` | ne |

0 nápisů přesně, 2 znaky na místě.

**Nejlepší člen podle přesných nápisů** (disky 12|3|4; prstence, které znak mají, k zobáčku prstence 4, nit na paprsku prvního znaku; opíše se prstenec 1 od začátku položky po glyf pod nití):

| blok | jak kolo stojí | nit | pod nití: prstenec 1 / řada / 3 / 4 | opíše | nápis |
|---|---|---|---|---|---|
| `sals` | r3 +169,1°, r4 +63,1° | 10,2° (`s` první čtvrtiny) | `l` / `s` / `s[h]` / `v` | `l` | ne |
| `saly` | r3 +118,0°, r4 +12,1° | 319,2° (`d` první čtvrtiny) | `sal[y]` / `d` / `s[h]` / `v` | `saly` | **ano** |
| `salf` | r3 −68,1°, r4 +43,0° | 29,6° (`y` první čtvrtiny) | `[d]efo` / `y` / `y` / `aii[n]` | `d` | ne |
| `rary` | r3 −47,5°, r4 +2,2° | 29,6° | `[d]efo` / `y` / `[a]ros` / `s` | `d` | ne |
| `dary` | r4 +43,0° | 350,1° (`f`) | `okee[s]` / `f` / `sh[e]s` / `v` | `okees` | ne |
| `fary` | r3 −47,5°, r4 +2,2° | 350,1° | `okee[s]` / `f` / `l[k]eeol` / `aii[n]` | `okees` | ne |
| `qor` | r3 −47,5°, r4 +2,2° | 29,6° | `[d]efo` / `y` / `[a]ros` / `s` | `d` | ne |
| `saiin` | r3 −69,7°, r4 +6,7° | 307,1° | `saii[n]` / `o` / `okee[o]d` / `o` | `saiin` | **ano** |

Nejlepší člen podle znaků (18 z 67) píše u 13 bloků z 15 totéž `dar` (začátek `daro` prstence 3) a sbírá znaky z `dary`, `rary`, `fary`, `raral`; na znacích bloku nezáleží.

## 4. Kde se to láme

1. **Znak staví pod nit značku, nápis chce kus nápisu.** Prstenec, který znak „má“, ho má jako jednoznakovou položku; postavím-li ji pod nit, opíšu `o`, `d`, `sh`, `f`. Nápisy potřebují `sal`, `qo`, `dar`, `ar`. Stejný lom jako u řádků v `column_ring_choice`.
2. **Šest nápisů z patnácti jde jen ze tří kusů, dva nejdou vůbec.** `ary`, `yk`, `rar` na kole nejsou; `rary` je `r` + `ar` + `y` ze tří míst. Jeden paprsek je nedá, ať se točí cokoli.
3. **Kde nit míří první znak, dostanou bloky se stejným prvním znakem stejnou nit**, ale mají různé nápisy: `rary`, `qor`, `salf` (první znak `y`), `dary`, `fary`, `ykaly` (`f`), `saly`, `qotesy` (`d`). Druhý a třetí znak by musel nést celý rozdíl, a u žádného člena rodiny ho nenese.
4. **Co jde, jde bez točení:** `saly` a `saiin` leží pod znakem svého bloku v nakreslené poloze řady proti prstenci 1.

## 5. Z lomu: nápis jako jméno nastavení řady proti prstenci 1 (`margin_name_run.txt`, po prohlédnutí)

Varianta agentky kola (25. 11., ne jeho slova): nápis není výstup, ale jméno nastavení: **kotva na prstenci 1 (položka nebo její začátek) + znak řady, který se postaví pod její řez.**

Počítáno z úhlů (čtvrtiny řady nejsou stejně dlouhé). Kotva = položka prstence 1 o dvou a více glyfech, nebo dvě až tři sousední značky čtené dohromady (`d o l`). „Pod řezem“ = střed kopie znaku v řadě (řada, jak je nakreslená) do 2,65° (půl místa řady) od konce posledního glyfu začátku; u celé kotvy kdekoli pod ní.

| nápis | znaky | kotva na prstenci 1 | přidaný znak | znak bloku pod řezem |
|---|---|---|---|---|
| `sals` | `s sh` | `saly`: `sal` | `s` (znak bloku) | – |
| `saly` | `d sh` | `saly` celá | – | `d` |
| `salf` | `y f` | `saly`: `sal` | `f` (znak bloku) | – |
| `qor` | `y d o` | `qokar`: `qo` | `r` | `d` |
| `qokal` | `r t` | `qokar`: `qoka` | `l` | `r` |
| `dary` | `f` 169 | `daram`: `dar` | `y` | – |
| `doly` | `x t o` | značky `d o l` | `y` | – |
| `saiin` | 195 `l` | `saiin` celá | – | 172 |

Bez kotvy: `rary`, `fary`, `raral` (`ar` není začátek nápisu), `ykeol`, `ykaly`, `qotesy`, `qolsa`.

| počet z 15 | rukopis | znaky přeházené (2000×) | rozdané kolo (200×) | slova knihy (2000×) |
|---|---:|---|---|---|
| tvar (kotva nebo její začátek + jeden znak) | 8 | 8 (nemění se) | 7,0 (kotvy zůstávají, mizí jen `d o l`) | 4,4 ± 1,5; p 0,018 |
| a přidaný znak je znak bloku | 4 | 3,0 ± 0,9; p 0,28 | nemění se | 1,8 ± 1,2; p 0,083 |
| znak bloku pod řezem kotvy | 4 | 1,9 ± 1,1; p 0,068 | 1,2 ± 0,9; p 0,025 | 0,8 ± 0,8; p 0,004 |
| přidaný znak sám pod řezem | 2 | 0,5 ± 0,6; p 0,040 | 0,7 ± 0,7; p 0,114 | 0,3 ± 0,5; p 0,035 |

**Slabé, jen náznak.**
- Kotvy, tvar i tolerance byly zvoleny po pohledu na těch patnáct nápisů; čtyři počty vedle sebe; zasazená kontrola není.
- Tolerance 2,65° je víc než jeden glyf prstence 1, „pod řezem“ je tedy volné: u `qor` leží nit přes `d` čtvrté čtvrtiny uvnitř `qokar` za `qo`, u `qokal` nit přes `r` na konci `qoka`.
- Co sedí pevně: `saly` a `saiin` (známo z I400 a `column_ring_choice`). Nové jsou jen `qor` a `qokal`, oba nad jednou položkou `qokar` a jejími sousedními znaky řady `d` a `r`.
- Přidaný znak jako znak bloku (`sals`, `salf`) nad nulou není (p 0,28); to je I77 jinými slovy.

**Natočení řady proti prstenci 1 a skladby.** Potvrzeno s výhradou: u skladeb, které z řady neberou žádný kus, natočení řady nemění, která slova jdou složit; to určuje jen vzájemná poloha prstenců 1, 3 a 4 a řada jen říká, kterému znaku který paprsek patří. Takových skladeb je v tabulce 4932 z 11 422 a má je všech třináct nápisů, které vůbec jdou. Zbylých 6490 skladeb bere jednoznakový kus z řady a u nich natočení řady rozhoduje, jestli ten znak na paprsku je.

**Nová hypotéza z lomu** (naše, nezkoušená): nápis a znaky bloku nejsou vstup a výstup téhož kroku. Nápis jmenuje, KDE na prstenci 1 se stojí (kotva a řez), znaky říkají, co je v řadě pod tím řezem, tedy jak je řada proti prstenci 1 natočená. Dá se zkusit bez nové statistiky nad patnácti slovy: pro každý blok postavit řadu znakem bloku pod řez jeho kotvy a ptát se, jestli řádky bloku čtou z řady v tom natočení jinak než v nakresleném (vstup podle jeho věty z 25. 11.: znak na znak řady). Sedm bloků bez kotvy na to neodpoví.

## Meze

- Rodina je zmenšená kvůli času (jeden proces, 18 minut): opis ze tří kusů bere čtyři druhy kusu ze šesti (vlevo bez glyfu pod nití, od něj doprava, celá položka, glyf); krok o položku jen na prstencích 1 a 4, ne na 3; okno „paprsek ± jedno místo řady“ je jen v tabulce, v rodině ne.
- Krok o položku jde po pořadí bloků na stránce, ne po řadách nápisů (`sals`, `saly`, `salf` na stránce nesousedí).
- Glyf pod nití: padne-li nit do mezery, bere se nejbližší glyf. Opis nikdy nebere víc než jednu položku z prstence a nic ze středu kola.
- Míra znaků počítá jen znak na správném místě od začátku nápisu; vynechaný znak uprostřed posune zbytek.
- Nuly mají 19 až 29 losů (p nejméně 0,05 a 0,033); u rukopisu to stačí, leží uvnitř nul.
- Slova knihy pro nulu: jen slova řádků f66r psaná jednotlivými glyfy kola (bez lavic `ch`, `sh`), stejné délky.
- 195 jen jako 172; `air` nemá žádný prstenec a nenastavuje nic.
- Nápis s jedním čtením v abecedě kola; `r` a `s` zvlášť, čtení se zaměněným háčkem nepuštěno.
- Oddíl 5 je po prohlédnutí a bez zasazené kontroly.
- Kód je ve workbench bez vlastních testů; stav kola ze znaků (`margin_common.states`) a kus položky pod nití by patřily do `box.wheel`.

## Příkazy

Z `data/`, W = `../workbench/b0/2026-11-25_okraj`, P = `../scripts:../workbench/b0/2026-11-24_sloupec:../workbench/b0/2026-11-24_sloupec_volba:$W`:

```
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/margin_table.py > results/2026-11-25_margin_examples/table_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/margin_test.py --plants 2 --null-draws 19 --dealt 19 --manuscript-draws 29 > results/2026-11-25_margin_examples/margin_test_run.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/margin_test.py --show > results/2026-11-25_margin_examples/margin_show.txt
PYTHONPATH=$P ~/voynich_venv/bin/python3 $W/margin_name.py > results/2026-11-25_margin_examples/margin_name_run.txt
```

Časy na jednom jádře x86_64: test 18 min, ostatní pod 2 min.
