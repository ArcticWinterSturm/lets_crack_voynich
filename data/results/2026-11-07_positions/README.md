# 2026-11-07 positions

```toml
jmeno = "positions"
datum = 2026-11-07
co = "Krok 2 loupání posledního kroku (položka 10 vlákna kola, plán šesti kroků; RemoteFox 7. 11.: „matchujeme ciphertext na mista kola a hledame v tom pattern“, „nepůjde jednou o 32° a podruhé o 84°. půjde po čtvrtkách a půlkách, nebo po znacích nadtím a podtím“). Úsek (f58r po odstavcích, f66r po řádcích i po odstavcích) čtený najednou VM2, výstup posloupnost poloh. Napřed volné čtení s polohou jako volbou na písmeno; kontrola neprošla. Pak pravidlo dané čtenáři jako program: posun O (písmeno x na místě (x + O) mod 68 řady) drží k slov a pak krokuje. Rodiny zvlášť: R1 jeden blok (prstenec a řez, mezi nimi blok I290: jedna nit, r1 po nit + r4 od niti), R2 bloky na kus pravidlem (`word`, `section`, dvojice I290 `first_rest`), R3 kus mezi nitěmi. VM2 rozšířená o čtenáře knih s víc prstenci a o pravidla posunu, střed kola jako výstup."
otazka = "Bere písař místa kola podle pravidla, které drží přes odstavec, kroky v lidských jednotkách (týž znak, sousední znak, čtvrtina, půlka) a které rozdané kolo ani zamíchaná slova nedají? Nebo jak se zrovna hodilo?"
mira = "Volné čtení: statistiky poloh (a) sdílená poloha sousedních slov, (b) entropie kroků v lidských jednotkách, (c) stálost bodu, čtvrtiny a bloku, (d) pokrytí, čtení na slovo, remízy (losem). Pravidla: 46 pravidel (k = 1–8 nebo řádek × krok +1, −1, +17, −17, +34, a statické), pokrytí bez výplně s nejlepším startem na úsek (`Coverage.written` nad tabulkami posunu; VM čte totéž, test), nejlepší (konfigurace, pravidlo) rodiny; pak VM pod pravidlem: čtení na slovo a remízy proti volnému čtení téže konfigurace; hladově druhé pravidlo nad zbytkem; nepokrytá slova po třídách a rozkladech obálky."
nula = "rozdané kolo (`angle_rings.dealt`: položky prstenců 1, 3, 4 rozdané mezi oblouky; střed a řada stojí) se stejnou rodinou pravidel a týmž výběrem nastavení, 20 losů, u nejlepšího pravidla rodiny 50 (f66r po odstavcích u R3 20); slova zamíchaná uvnitř úseku (pravidlo závisí na pořadí), 20 losů, hladově 50. Pravidlo platí jen nad oběma nulami a nad statickým pravidlem téže konfigurace."
kontrola = "volné čtení: planty tvaru f58r (latina, 4 % slov s lokální chybou, bez výplně) `held` (čtvrtina, bod a blok drží 4 slova, pak čtvrtina dál) a `random` se přečtou stejně, neprošlo (remíza rozhodne 52–81 % poloh, 249–266 z 273 nastavení napíše celý odstavec plantu). Pravidla: plant `held` = pravidlo k = 4, +17; pravé pravidlo první ve své konfiguraci a nad oběma nulami v R1, R2, R3; plant `random` nad zamíchanými slovy v žádné rodině; VM pod pravidlem přečte přesně tolik slov, kolik spočítá prohledání (test, 4 konfigurace × 3 pravidla)"
skript = "scripts/bruteforcers/short_programs/positions.py (`control`, `demo`, `rules-control`, `rules`, `rules-greedy`, `rules-uncovered`, `rules-read`, `rules-demo`, `i290`); čtenáři VM2 reading.py (`blocks_reader`, `offset_reader`, `Coverage.written`), spans.py (`ring_copies_reader`, `offset_span_reader`); střed kola box/wheel/angle_rings.py (`centre`), steps.py (`Wheel(centre=True)`, `thread0`, `ray0`)"
commit = "279e820a"
verdikt = "ne"
vysledek = "Krokující pravidlo posunu (±1, ±17, +34 po k slovech nebo po řádku) nepřekoná na f58r ani f66r statické pravidlo nad oběma nulami v žádné ze tří rodin; nejlepší je všude statické (jeden posun a bod na úsek), pokrytí 0,12–0,41, a i to je nad rozdaným kolem jen u kusu mezi nitěmi na f58r (0,169 proti max 0,161, p 0,02). Pod pravidlem čtenář čte jednoznačně (dvojice I290 na f66r: medián 1 čtení na slovo, 51 % jediné, proti 288 a 0 % volně), ale napíše jen 0,1–0,4 slov; nepokrytá je táž třída jako v 10a (`qo-`, `ch-`/`sh-`, lavice, dlouhá slova)."
fakta = ["I292"]
soubory = ["control_run.txt", "demo_run.txt", "rules_control_R1R2_run.txt", "rules_control_R3_run.txt", "rules_f58r_paragraph_R1.txt", "rules_f58r_paragraph_R2.txt", "rules_f58r_paragraph_R3.txt", "rules_f66r_line_R1.txt", "rules_f66r_line_R2.txt", "rules_f66r_line_R3.txt", "rules_f66r_paragraph_R1.txt", "rules_f66r_paragraph_R2.txt", "rules_f66r_paragraph_R3.txt", "greedy_f58r_paragraph_R1.txt", "greedy_f58r_paragraph_R2.txt", "greedy_f58r_paragraph_R3.txt", "greedy_f66r_line_R1.txt", "greedy_f66r_line_R2.txt", "greedy_f66r_line_R3.txt", "greedy_f66r_paragraph_R1.txt", "greedy_f66r_paragraph_R2.txt", "greedy_f66r_paragraph_R3.txt", "uncovered_f58r_paragraph_R1.txt", "uncovered_f58r_paragraph_R2.txt", "uncovered_f66r_line_R1.txt", "uncovered_f66r_line_R2.txt", "uncovered_f66r_paragraph_R1.txt", "uncovered_f66r_paragraph_R2.txt", "read_f58r_paragraph_R2.txt", "read_f66r_line_R2.txt", "read_f66r_paragraph_R2.txt", "read_f66r_line_pair.txt", "read_f58r_paragraph_pair.txt", "rules_demo_pair.txt", "rules_demo_R2.txt", "i290_run.txt", "positions_rules.jsonl"]
data_v_gitu = true
```

**Operace.** Písař položí nit písmene x na místo (x + O) mod 68 řady: O = 17q je kopie q (týž znak v jiné čtvrtině), O + 1 je sousední znak. Bod niti ve znaku (začátek, střed, konec) drží úsek. O drží k slov (nebo řádek) a pak se posune o krok. Statické pravidlo O nemění. Kus písmene bere blok (prstenec a řez) podle rodiny:
- R1 jeden blok: nit na r1, r3, r4 nebo oblouk středu s výstupem celá položka, po nit nebo od niti; paprsek středu celý; blok I290 = r1 po nit + r4 od niti jako jeden kus.
- R2 blok na kus pravidlem: 13 bloků R1 jeden na slovo nebo na odstavec; dvojice I290 `first_rest` (první kus slova r1 před nití, zbytek r4 od niti).
- R3 kus mezi nití písmene a nití dalšího, jeden prstenec nebo prstenec na slovo či odstavec.

Ve VM2 jsou nastavení a bod díry, krok díra, okamžik kroku vstup WORD0, posun stav.

**Kontrola volného čtení (neprošla).** Volba čtvrtiny a bodu na písmeno (`any` × 3 body, 12 kopií). Plant f58r `held` / `random`, (a) sdílená poloha přečteno proti nule rozdaného kola (5 losů):

| rodina | pravda held / random | přečteno held / random | rozdané kolo held / random | remízy |
|---|---|---|---|---|
| R1 r4 celá položka | 0,205 / 0,054 | 0,24 / 0,164 | 0,277 / 0,164 | 0,81 / 0,77 |
| R3 r1/3/4 po slovech, mód kroku mezi slovy | 0,703 / 0,07 | 0,148 / 0,085 | 0,078 / 0,07 (p 0,167) | 0,63 / 0,60 |
| NEG r4 `sign` | 0,459 / 0,184 | 0,581 / 0,527 | 0,616 / 0,595 | 0,76 / 0,80 |

Rozdané kolo přečte plant R1 a NEG stejně dobře jako skutečné (pokrytí 0,995 / 0,995 a 1,0 / 1,0). Polohy volného čtení proto o písaři nic neříkají a rukopis se jimi neměřil.

**Kontrola pravidel (prošla).** Plant f58r, pokrytí pravého pravidla (k = 4, +17), max rozdaného kola / max zamíchaných slov (20 losů, p 0,048):

| rodina, konfigurace plantu | held | pořadí v konfiguraci / rodině | nula | random: nejlepší pravidlo |
|---|---|---|---|---|
| R1 blok I290 | 0,322 (statické 0,217) | 1 / 1 | 0,268 / 0,225 | statické 0,201, p 0,24 / 1,0 |
| R2 dvojice I290 | 0,44 (statické 0,271) | 1 / 2 (první 13 bloků po slovech, týž krok, 0,464) | 0,397 / 0,349 | k = 2, +34 0,252, p 0,33 / 0,14 |
| R3 po slovech | 0,877 (statické 0,544) | 1 / 2 (první r4, týž krok, 0,89) | 0,536 / 0,566 | k = 1, −17 0,496, p 0,048 / 1,0 |

Plant `random` R3 je nad rozdaným kolem, protože je psaný skutečným kolem. Rozdané kolo tak měří shodu textu s kolem a pravidlo měří zamíchaná slova.

**Rukopis, nejlepší pravidlo rodiny.** Rozdané kolo i zamíchaná slova po 50 losech, f66r po odstavcích u R3 po 20:

| text | rodina | nejlepší | pokrytí | statické | rozdané kolo p (max) | zamíchaná p |
|---|---|---|---|---|---|---|
| f58r | R1 | statické | 0,271 | 0,271 | 0,18 (0,327) | 1,0 |
| f58r | R2 | statické | 0,346 | 0,346 | 0,24 (0,416) | 1,0 |
| f58r | R3 | statické | 0,169 | 0,169 | 0,02 (0,161) | 1,0 |
| f66r po řádku | R1 | statické | 0,247 | 0,247 | 0,59 (0,331) | 1,0 |
| f66r po řádku | R2 | k = 6, +34 | 0,411 | 0,404 | 0,33 (0,463) | 0,69 |
| f66r po řádku | R3 | k = 1, −17 | 0,150 | 0,139 | 0,078 (0,153) | 0,63 |
| f66r po odstavcích | R1 | statické | 0,181 | 0,181 | 0,69 (0,279) | 1,0 |
| f66r po odstavcích | R2 | statické | 0,282 | 0,282 | 0,59 (0,408) | 1,0 |
| f66r po odstavcích | R3 | k = 5, −17 | 0,118 | 0,101 | 0,095 (0,118) | 0,71 |

Krok nad statické pravidlo přidá nejvýš 0,017. Zamíchaná slova statické pravidlo nezmění, proto u něj p 1,0. Druhé pravidlo nad zbytkem (hladově) je všude statické: f58r R2 dohromady 0,45, f66r po řádku R2 0,547, vše v pásmu nul. Ve dvojici I290 je na f66r po řádku nejlepší krok o sousední znak po každém slově (k = 1, +1): 0,286 proti statickému 0,275.

**Pod pravidlem proti volnému čtení** (pokrytí, medián čtení na slovo, podíl slov s jediným čtením, remízy):

| text, konfigurace, pravidlo | pod pravidlem | volně |
|---|---|---|
| f66r po řádku, dvojice I290, k = 1, +1 | 0,286, 1, 0,512, 0 | 0,638, 288, 0, 0,514 |
| f58r, dvojice I290, statické | 0,172, 3, 0,141, 0 | 0,582, 212, 0, 0,581 |
| f58r, R2 13 bloků po slovech, statické | 0,338, 15, 0,079, 0,585 | 0,885, 1001, 0,003, 0,55 |
| f66r po řádku, R2 13 bloků po slovech, k = 6, +34 | 0,411, 9, 0,076, 0,383 | 0,882, 1001, 0, 0,469 |

**Co pravidla nepokryjí.** f58r, R2 statické, podíl napsaných slov ve třídě:

| třída | slov | napsáno |
|---|---|---|
| vše | 373 | 0,338 |
| `qo-` | 28 | 0 |
| `ch-` / `sh-` | 104 | 0,106 |
| lavice | 11 | 0 |
| ≤ 3 glyfy | 97 | 0,608 |
| ≥ 7 glyfů | 54 | 0,019 |
| začátek řádku | 41 | 0,39 |

Nepokrytá slova obálka rozloží do 2,6–2,7 kusu, pokrytá do 1,6. Kusy nepokrytých jsou častěji řezy (celá položka 0,34–0,41 proti 0,46–0,57). `qo-` začíná 12–25 % z nich a `ch-`/`sh-` 33–44 %. Příklady (nejlevnější rozklad):
- `cholfy` = `cho` (r3 t·cho·r) + `l` + `f` + `y`;
- `shofchy` = `sh` + `ofch` (r3 ofch·ey) + `y`;
- `chofchol` = `ch` (r1 soef·ch·ees, pch·ch·y) + `ofch` + `ol`;
- `otoralchy` = `oto` (r4 oto·dal) + `r` + `al` + `chy` (r1 pch·chy).

Druhé pravidlo bere na f58r spíš slova `ch-`/`sh-` (0,15 proti 0,10 celkem). Začátek ani konec řádku, konec předchozího slova ani znak sloupce f66r první od druhého ani od nepokrytých zřetelně neodliší. Popisky f66r (54, `kind L`, každý zvlášť, bez pořadí) napíše statické pravidlo z 0,87. f58r popisky nemá. Čísla výš jsou čistě souvislý text.

**f66r ř. 4** (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`):
- Dvojice I290 pod pravidlem k = 1, +1, kolo jak je nakreslené: `qokeody` = r1 `qok` (nit na `d`, místo 53, začátek znaku) + r4 `eody` (nit na `169v`, místo 60). Druhé `qokeody` jde z týchž dvou nití, posun je o 1 dál a tytéž nitě nesou jiná písmena (k → x, 171 → 170). `qokar` = r1 celé `qokar` (nit na `r`, místo 54), `sheky` = r1 `she` (`e`, místo 66) + r4 `ky` (`x`, místo 56). `qokeeody`, `okedy`, `kodary` pravidlo nenapíše.
- Volně pod nastavením I290 (řez 12|34, disk −33,75°): `qokeeody` = r1 `qok` (`d` 53, začátek) + r4 `eeody` (`l` 52, střed), `qokeody` totéž s nití na konci `l`. Rozdíl jednoho `e` je bod niti v témže znaku.
- `sign` (r4 znak pod nití) slova `qo-` nenapíše a `okedy` čte po glyfu ze značek r4.

Statistiky (a), (b) volného čtení pod nastavením I290 (dvojice I290, blok I290, `sign`; 20 losů rozdaného kola, 10 zamíchání) leží v pásmu nul: z 24 testů jeden p 0,048 (mód kroku mezi slovy, f66r po řádku), který u zamíchaných slov nevyjde. Dvojice napíše volně 0,58–0,64 slov, `sign` 0,60–0,62, blok I290 0,05–0,06.

**Meze:**
- Volné čtení neprošlo kontrolou a jeho statistiky (a) až (c) se na rukopisu neměřily.
- `first_rest` je jen dvojice I290. Přes 13 bloků by tabulka bloku SEGMENT ve VM2 měla miliardy položek.
- Pokrytí pravidel 0,1–0,4 je kus vnější vrstvy, ne pravidlo písaře. Pravidlo písaře musí bez výplně napsat ≥ 0,95 a podmínka platí pro všechna pravidla vnější vrstvy dohromady.
- Bod drží úsek. Krok je jen v posunu, jedna z pěti hodnot po k slovech nebo po řádku. Nastavení se vybírá ze 3 nejlepších podle pokrytí s volnými volbami (u kusu mezi nitěmi z 1).
- Statické pravidlo zamíchaná slova nerozliší.
- Nula rozdaného kola nechává střed a řadu na místě.
- Rozklady nepokrytých slov jsou jen pro R1 a R2.
- Čtení s `ch` a `sh` jako znaky kola (T139), jeho čtení.

**Soubory:**
- `control_run.txt`: kontrola volného čtení;
- `demo_run.txt`: volné čtení, ř. 4 a f58r ve čtyřech rodinách;
- `rules_control_*_run.txt`: kontrola pravidel;
- `rules_<text>_<rodina>.txt`: prohledání 46 pravidel s nulami, 20 losů;
- `greedy_<text>_<rodina>.txt`: první a druhé pravidlo, nuly 50 losů, přepínání;
- `uncovered_<text>_<rodina>.txt`: třídy a rozklady nepokrytých slov, popisky;
- `read_*.txt`: pod pravidlem proti volnému čtení;
- `rules_demo_pair.txt`, `rules_demo_R2.txt`: ukázka pod pravidlem;
- `i290_run.txt`: nastavení I290;
- `positions_rules.jsonl`: posloupnost poloh pod pravidlem, řádek na písmeno (místo řady, čtvrtina, bod, prstenec, výstup, kus, nastavení, remíza).
