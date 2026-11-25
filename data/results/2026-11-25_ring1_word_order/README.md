# 2026-11-25 ring1_word_order

```toml
jmeno = "ring1_word_order"
datum = 2026-11-25
co = "Brána před stavbou postupu „písmeno = krok po prstenci 1“: stojí začátky po sobě jdoucích slov řádku na sousedních položkách prstence 1 kola f57v?"
otazka = "Je mezi dvojicemi po sobě jdoucích slov řádku f66r, které se na prstenci 1 pohnou, víc kroků o 1 nebo 2 položky než na kole se stejnými položkami jinde?"
mira = "Každému slovu množina položek prstence 1, se kterými má společný začátek aspoň 2 jednotek (osy: aspoň 1, aspoň 3, nejdelší společný začátek; slovo bez položky přeskoč / přeruš). Dvojici po sobě jdoucích slov řádku nejmenší kruhový krok v položkách mezi množinami, se znaménkem. Krok 0 (tatáž položka) zvlášť. Hodnota = podíl kroků 1 nebo 2 mezi kroky aspoň 1."
nula = "Stejným kódem: N1 kolo rozdané `matched` (`box.wheel.dealt_items`), 500 losů; N2 položky prstence 1 v náhodném pořadí, 500 losů; N3 slova zamíchaná v řádku, 200 losů. Verdikt jen proti N1 a N2. N1 i N2 drží množiny slov, tedy i každý krok 0."
kontrola = "`box.control`, registrace před měřením rukopisu (sha256 pravidla ve výpisu `walk_run.txt`). Zasazené texty tvaru f66r, 20 od každého: P1 prst jde po prstenci 1 krokem −2 až +2 položky po slově, slovo = začátek položky (2 až 4 jednotky) + konec položky prstence 4; P2 prst skáče náhodně; chůze jen u poloviny, třetiny a pětiny slov. PROŠLA: P1 nalezen ve 20 z 20, P2 v 0 z 20. Práh citlivosti: chůze u poloviny slov 18 z 20, u třetiny 6 z 20, u pětiny 3 z 20."
skript = "workbench/b0/2026-11-25_poradi/order_common.py (míra, nuly, zasazený text), order_walk.py (registrace, kontrola, rukopis, osy, kroky, řádky), order_break.py (post hoc pohled na lom), test_order_common.py"
commit = "viz git log"
verdikt = "Ne (kontrola prošla): začátky slov po prstenci 1 nechodí. „Ne“ sahá po chůzi u poloviny slov; chůzi u třetiny slov a slabší míra nevidí."
vysledek = "f66r: 0,225 (16 kroků o 1 nebo 2 ze 71 dvojic, které se pohnou; 27 dvojic stojí na téže položce), N1 0,160 ± 0,090 (p 0,279), N2 0,172 ± 0,097 (p 0,331), N3 0,222 (p 0,458). Po směru 7, proti směru 9. Zasazená chůze P1 0,64 až 0,86. Další stránky: f80r 0,119, f85r1 0,152, f85r2 0,053, f58r 0,045, f49v 0,000 (jen 2 dvojice), žádná nad průměrem obou nul. Prstenec 3 na f66r: 0,206 (N1 0,175, p 0,257; N2 0,220, p 0,545)."
fakta = ["I404"]
soubory = ["walk_run.txt", "break_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (worktree poradi_1125), 25. 11. 2026"
```

**Odkud to je.** RemoteFox 25. 11. 2026 (chat agentky kola): „mozna mas nejaky specificky vystupni slova, takze z qokaru opisujes qo nebo qok obcas vickrat, protoze po kruhu 1 neskaces nahodne.“ Že by písař chodil po sousedních položkách a písmeno otevřeného textu bylo krok, je hypotéza agentky kola, ne jeho. Všechny osy níž jsou volby agentek.

**Výsledek:** Ne. Na f66r je podíl krátkých kroků 0,225 proti 0,160 (N1, p 0,279) a 0,172 (N2, p 0,331); zasazená chůze dává 0,64 až 0,86 a kontrola prošla. Žádná z pěti dalších stránek není nad průměrem obou nul.

## Text a zdroje

- f66r: papírový přepis (`box.sources.f66r.lines("paper")`), 32 řádků textu, 287 slov; sloupec a okraj ne.
- f85r1, f58r, f49v: jeho čtení (`remotefox/cteni`). **f80r a f85r2 jeho čtení v `box.sources` nemají** (šablona nevyplněná), měří se ZL.
- Čtení v abecedě kola podle kanonu (`ch`, `sh` znaky kola), každé čtení slova se počítá.

## Kontrola a rukopis (`walk_run.txt`)

Hlavní varianta: společný začátek aspoň 2 jednotek, slovo bez položky přeskoč.

| text | hodnota | pohne se / stojí | N1 (p) | N2 (p) | N3 (p) | po / proti směru |
|---|---|---|---|---|---|---|
| P1 chůze (20 textů, medián) | 0,767 | 101 / 47 | 0,229 (0,002) | 0,217 (0,002) | 0,640 (0,005) | 38 / 36,5 |
| P2 skoky | 0,161 | 141 / 9 | 0,199 (0,853) | 0,208 (0,883) | 0,169 (0,535) | 10,5 / 10,5 |
| chůze u poloviny slov | 0,400 | 128 / 25 | 0,205 (0,002) | 0,210 (0,002) | 0,256 (0,005) | |
| chůze u třetiny slov | 0,300 | 134 / 19 | 0,194 (0,017) | 0,199 (0,021) | 0,208 (0,005) | |
| chůze u pětiny slov | 0,241 | 134 / 13,5 | 0,195 (0,165) | 0,206 (0,222) | 0,186 (0,020) | |
| **f66r** | **0,225** | 71 / 27 | 0,160 (0,279) | 0,172 (0,331) | 0,222 (0,458) | 7 / 9 |
| f80r (ZL) | 0,119 | 135 / 54 | 0,139 (0,599) | 0,168 (0,667) | 0,152 (0,975) | 6 / 10 |
| f85r1 | 0,152 | 92 / 24 | 0,174 (0,601) | 0,188 (0,663) | 0,147 (0,443) | 9 / 5 |
| f85r2 (ZL) | 0,053 | 19 / 7 | 0,096 (0,665) | 0,137 (0,778) | 0,041 (0,662) | 0 / 1 |
| f58r | 0,045 | 88 / 16 | 0,183 (0,972) | 0,187 (0,988) | 0,065 (0,905) | 2 / 2 |
| f49v | 0,000 | 2 / 2 | 0,112 (1,000) | 0,117 (1,000) | 0,000 (1,000) | 0 / 0 |

**Co N3 neodliší.** Zamíchání slov v řádku nechá v řádku tatáž slova. Zasazená chůze na něm dá 0,640 (skoro tolik co nezamíchaná, 0,767), protože prst zůstává v řádku blízko. N3 tedy neodliší chůzi od řádku, jehož slova prostě začínají podobně; proto verdikt stojí jen na N1 a N2.

Výpis `box.control` končí slovem `weak`: krabička bez deklarované síly „ne“ nedává. Brána zapsaná v registraci (ne, když f66r nevyjde a kontrola projde; sahá jen tak daleko, jak slabou chůzi zasazené texty ukážou) dává NE.

### Osy na f66r (bez verdiktu)

| prstenec, množina, mezera | hodnota | pohne se / stojí | N1 (p) | N2 (p) |
|---|---|---|---|---|
| 1, aspoň 1, přeskoč | 0,673 | 153 / 46 | 0,595 (0,172) | 0,618 (0,212) |
| 1, aspoň 1, přeruš | 0,669 | 121 / 40 | 0,596 (0,184) | 0,618 (0,234) |
| 1, aspoň 2, přeskoč (hlavní) | 0,225 | 71 / 27 | 0,160 (0,279) | 0,172 (0,331) |
| 1, aspoň 2, přeruš | 0,275 | 40 / 16 | 0,179 (0,220) | 0,180 (0,240) |
| 1, aspoň 3, přeskoč | 0,714 | 14 / 12 | 0,241 (0,186) | 0,217 (0,152) |
| 1, aspoň 3, přeruš | 0,857 | 7 / 6 | 0,265 (0,130) | 0,245 (0,112) |
| 1, nejdelší, přeskoč | 0,276 | 156 / 43 | 0,272 (0,473) | 0,289 (0,611) |
| 1, nejdelší, přeruš | 0,298 | 124 / 37 | 0,288 (0,437) | 0,302 (0,509) |
| 3, aspoň 2, přeskoč | 0,206 | 68 / 16 | 0,175 (0,257) | 0,220 (0,545) |

Žádná osa pod p 0,1. „Aspoň 3“ má vysokou hodnotu na 14 a 7 dvojicích; je to táž trojice položek jako níž.

### Kroky na f66r (hlavní varianta)

| krok | −3 | −2 | −1 | 0 | +1 | +2 | +3 | dál |
|---|---|---|---|---|---|---|---|---|
| f66r | 0 | 0 | 9 | 27 | 7 | 0 | 0 | 55 |
| N1 (průměr) | 2,0 | 2,1 | 3,3 | 27 | 3,4 | 2,5 | 2,1 | 55,6 |
| N2 (průměr) | 2,3 | 2,8 | 3,2 | 27 | 3,2 | 3,0 | 2,4 | 54,1 |
| zasazená chůze (jeden text) | 3 | 13 | 20 | 41 | 37 | 8 | 4 | 25 |

### Jak chůze nevypadá: dva řádky

```
f66r.54
  qokeeody  -> 39:qokar                                  -> start
  qokeody   -> 39:qokar                                  -> 0
  qokeody   -> 39:qokar                                  -> 0
  qokar     -> 39:qokar                                  -> 0
  sheky     -> 49:sher                                   -> +10
  qokeeody  -> 39:qokar                                  -> −10
  okedy     -> 5:okees 12:okey 37:okeey 40:okal 41:okal  -> +1
  kodary    -> bez položky
f66r.55
  ykeeody   -> bez položky
  choekeey  -> bez položky
  okeody    -> 5:okees 12:okey 37:okeey 40:okal 41:okal  -> start
  chekeody  -> bez položky
  qokeey    -> 39:qokar                                  -> −1
  dyky      -> 46:dydas                                  -> +7
  chctho    -> bez položky
  rotaiin   -> bez položky
```

Písař na `qokar` stojí, odskočí o deset položek na `sher` a vrátí se. Zasazená chůze pro srovnání: `yts ytyar … otv` (21:`yty` → +4 na `otey`), `daiirk … sar ddy` (24:`daiir` → −5 → +1).

## Kde se to láme (`break_run.txt`, po pohledu, bez registrace a bez zasazeného textu)

- **Všech 16 krátkých kroků je uvnitř jedné trojice sousedů**: `daram` (38), `qokar` (39), `okal` (40). Jedenáct jich je `qok…` vedle `ok…`, pět se týká `dar…`. Krok o 2 není na f66r žádný (nuly jich čekají 4,6 až 5,8).
- **Začátků je málo.** Položku prstence 1 má 130 z 287 slov; 44 stojí na `qokar`, 32 na `sher`, 16 na `ok…`. Na ostatních stránkách totéž (`qokar` 109 z 232 na f80r), jen f58r stojí nejvíc na `otey` a `oty`.
- Okno pěti sousedních položek, kterého se dotkne nejvíc slov, není nad rozdaným kolem na žádné stránce (f66r 65 ze 130, N1 63,8, p 0,375; ostatní p 0,46 až 0,90). Začátky tedy nesedí ani v jednom úseku prstence víc, než kolik dá náhoda.

> ?? Hypotéza stavitelky (ne jeho): prst na prstenci 1 se s písmenem nehýbe. Stojí a mění se počet opsaných jednotek (`qo` / `qok`, jak říká jeho věta) a to, která ze sousedních položek `daram` | `qokar` | `okal` se čte. Písmeno by pak nesl počet a volba v trojici, ne krok. Zkouška: slova stojící na téže položce po sobě (27 dvojic) by se musela lišit počtem opsaných jednotek častěji než slova rozdaná mezi řádky; a 157 slov bez položky prstence 1 by muselo mít stejnou trojici sousedů na prstenci 3.

**Meze:**
- Položku prstence 1 (aspoň 2 jednotky) má jen 130 z 287 slov f66r, takže brána stojí na 98 dvojicích, z nichž se 71 pohne; f49v má 4 dvojice a neříká nic.
- Citlivost: chůzi u poloviny slov míra vidí (18 z 20), u třetiny ne (6 z 20). Slabší chůzi tenhle test nevyvrací.
- Zasazený text je čistý (bez chyb písaře) a jeho slova mají položku častěji než rukopis.
- N1 nechává na místě položky se zvláštní značkou a přesouvá jen mezi místy stejného počtu znaků; N2 je volné pořadí. Obě dávají totéž.
- Vzdálenost se počítá v položkách včetně jednoznakových značek prstence 1.
- f80r a f85r2 jsou ZL, ne jeho čtení.
- Pohled na lom je post hoc; hypotéza z něj není změřená.

**Soubory:** `walk_run.txt` (registrace, kontrola, rukopis, osy, kroky, řádky), `break_run.txt` (post hoc lom).
