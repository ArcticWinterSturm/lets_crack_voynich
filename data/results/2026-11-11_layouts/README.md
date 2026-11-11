# Která rozvržení a zapojení kola napíšou ř. 5 a stránky (11. 11. 2026)

```toml
jmeno = "layouts"
datum = 2026-11-11
co = "Týž solver (slovo z jednoho až tří kusů při jedné poloze kola, mezi sousedními slovy se otočí nejvýš jeden disk) pod každým rozvržením kola o třech discích (`1|2|34`, `1|23|4`, `12|3|4`), každým z pěti pravidel pro znak pod značkou a každým ze 16 zapojení: 240 kombinací."
otazka = "Stojí dosavadní záporné výsledky na předpokladu `12|3|4` a na zapojení? Vybere ř. 5 f66r jako pevný bod rozvržení, které pak drží líp i jinde?"
mira = "Pro každou kombinaci počet slov bez způsobu a počet přetržení řady uvnitř řádků; na ř. 5 f66r, na čtyřech stránkách a bez f66r."
nula = "Žádná losovaná. Srovnávají se kombinace mezi sebou; kombinace vybraná jedním řádkem se ověřuje na ostatních řádcích."
kontrola = "Zasazený text ne. `tests/analysis/test_line_ways.py` (výpis rozvržení se shoduje se čtením řádku)."
skript = "scripts/analysis/kolo/line_ways.py layouts"
commit = "e8cc66cb"
verdikt = "rozvržení ani zapojení záporné výsledky nezpůsobuje; ř. 5 rozvržení nevybírá (čtení, bez nuly)"
vysledek = "f66r, f58r, f49v, f85r1 v jeho čtení, 1 175 členů řad. Nejlepší kombinace každého rozvržení nechá bez způsobu 223 (`1|2|34`), 230 (`1|23|4`) a 233 (`12|3|4`) členů a řada se trhá na 393 až 414 místech. Celý ř. 5 f66r napíše bez přetržení 6 kombinací z 240; čtyři z nich jsou na stránkách mezi nejhoršími."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

Skript `scripts/analysis/kolo/line_ways.py layouts`. Jen stránky v jeho čtení: f66r, f58r, f49v, f85r1.

## Otázka

Všechna záporná měření z 10. a 11. 11. (dva disky držené na řádek, hlavy `q` / `ch`, `q` jako pokyn, autoklíč) počítala s kolem `12|3|4` a většinou se zapojením 1,2,2,0. Obojí je předpoklad solveru, ne slovo RemoteFoxe (10. 11.: „ja nevim jaky disky jsou rozdeleny“). Kdyby byl špatně, škrtaly by se správné hypotézy na špatném kole.

Ř. 5 f66r (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`) je jediné místo, kde má několik slov jediný způsob sama od sebe. Vybere rozvržení?

## Ř. 5 f66r

- Všech osm slov má způsob pod 116 kombinacemi z 240.
- Celý řádek bez přetržení napíše 6 kombinací:

| rozvržení | znak pod značkou | zapojení | způsobů před → po škrtání |
|---|---|---|---|
| `1|23|4` | před | 1,2,0,1 | 39 → 16 |
| `1|23|4` | kde ho je víc | 1,2,0,1 | 44 → 15 |
| `1|23|4` | obě strany | 1,0,0,1 | 59 → 20 |
| `1|23|4` | obě strany | 1,2,0,1 | 61 → 26 |
| `1|23|4` | obě strany | 2,2,0,1 | 92 → 38 |
| `12|3|4` | obě strany | 1,2,2,0 | 96 → 32 |

- Dosavadní výchozí (`12|3|4`, vynechat, 1,2,2,0) píše všech osm slov, ale řada se jednou trhá.
- `1|2|34` řádek bez přetržení nenapíše při žádném zapojení a pravidle.

## Čtyři stránky a bez f66r

Členů řad bez způsobu | přetržení uvnitř řádků, nejlepší kombinace každého rozvržení (vždy pravidlo „obě strany“):

| rozvržení | čtyři stránky (1 175 členů) | bez f66r (873 členů) |
|---|---|---|
| `1|2|34` (zapojení 1,2,0,1) | 223 \| 394 | 185 \| 313 |
| `1|23|4` (zapojení 2,2,0,1) | 230 \| 400 | 190 \| 317 |
| `12|3|4` (zapojení 1,2,2,0) | 233 \| 414 | 193 \| 324 |

Průměr přes 16 zapojení, čtyři stránky, členů bez způsobu podle pravidla (před / za / kde ho je víc / obě / vynechat):

| rozvržení | před | za | víc | obě | vynechat |
|---|---|---|---|---|---|
| `1|2|34` | 349,8 | 345,8 | 343,5 | 288,2 | 323,2 |
| `1|23|4` | 323,2 | 320,8 | 318,9 | 268,8 | 298,2 |
| `12|3|4` | 322,6 | 323,8 | 319,4 | 271,1 | 302,8 |

Kde na stránkách stojí šest kombinací, které napsaly ř. 5 (pořadí z 240 podle členů bez způsobu, čtyři stránky):

| kombinace | bez způsobu | pořadí | přetržení |
|---|---|---|---|
| `1|23|4` před 1,2,0,1 | 390 | 221. | 576 |
| `1|23|4` víc 1,2,0,1 | 390 | 222. | 572 |
| `1|23|4` obě 1,0,0,1 | 313 | 140. | 477 |
| `1|23|4` obě 1,2,0,1 | 314 | 141. | 480 |
| `1|23|4` obě 2,2,0,1 | 230 | 2. | 400 |
| `12|3|4` obě 1,2,2,0 | 233 | 3. | 414 |
| dosavadní výchozí `12|3|4` vynechat 1,2,2,0 | 257 | 25. | 454 |

## Co to říká

- **Na rozvržení to nestojí.** Tři rozvržení se v nejlepší kombinaci liší o deset slov z 1 175. Každé nechá asi pětinu slov bez způsobu a řadu trhá na více než třetině míst.
- **Rozdíly dělá volnost.** Pravidlo „obě strany“ dává nejvíc způsobů a píše nejvíc; kombinace s víc způsoby mají míň slov bez způsobu. To je vlastnost solveru, ne kola.
- **Ř. 5 rozvržení nevybírá.** Ze šesti kombinací, které ho napíšou, jsou čtyři na stránkách mezi nejhoršími. Dvě nejlepší jsou z různých rozvržení a obě jsou nejvolnější.
- Mez je tedy v tvaru „všechny kusy slova při jedné poloze, nejvýš tři kusy“, ne v tom, které prstence drží spolu.

## Co to neříká

- Kolo o dvou a o čtyřech discích tu není (solver je pro tři).
- Losovaná nula není: je to srovnání kombinací mezi sebou.
- Zapojení dává každému prstenci jednu značku jednoho disku. Dvě značky na prstenec nebo značka, která se mění, tu nejsou.

## Hypotéza dál (agentka kola)

Pětina slov bez způsobu je pod každým rozvržením skoro táž. Jestli jsou to pod všemi rozvrženími tatáž slova, je to seznam míst, kde písař dělá něco, co tvar „kusy při jedné poloze“ neumí: víc poloh na slovo (jeho „2–4 nastavení“), nebo znak, který není z kola opsaný. Dá se spočítat průnikem přes kombinace.

## Výpisy

- `layouts_f66r_line5_run.txt`: ř. 5 f66r, 240 kombinací.
- `layouts_four_pages_run.txt`, `layouts_without_f66r_run.txt`: totéž nad stránkami.
