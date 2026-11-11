# `ch` uvnitř slova: slovo se napíše, až když se vynechá (11. 11. 2026)

```toml
jmeno = "left_out"
datum = 2026-11-11
co = "Pro každý znak zvlášť slova, která ho mají uvnitř (ne první, ne poslední, bez lavice): kolik se napíše celých, kolik s tím znakem vynechaným (zbytek jako jedno slovo), kolik jako dva úseky při jedné poloze, kolik s tím znakem přečteným jako něco jiného."
otazka = "Je `ch` (a `sh`) uvnitř slova kus opsaný z kola jako ostatní znaky, nebo něco přidaného k obyčejnému slovu kola?"
mira = "Podíl napsaných slov před vynecháním znaku a po něm; `ch` a `sh` proti ostatním znakům týmž kódem."
nula = "Žádná losovaná. Měřítkem jsou ostatní znaky (`k`, `t`, `e`, `o`, `d`, `l`, `a`, `r`) počítané stejně: kratší slovo se píše snáz u každého znaku."
kontrola = "Zasazený text ne. `tests/analysis/test_line_ways.py` (`describe_left_out`)."
skript = "scripts/analysis/kolo/line_ways.py left_out"
commit = "4e17b3f2"
verdikt = "`ch` a `sh` uvnitř slova se nechovají jako opsaný znak: bez nich je zbytek obyčejné slovo kola (čtení se srovnáním, bez losované nuly a bez zasazené kontroly)"
vysledek = "Čtyři stránky, `12|3|4`, zapojení 1,2,2,0: ze 164 slov s `ch` uvnitř se celých napíše 65 (40 %), bez `ch` 123 (75 %). `sh`: 23 z 58 (40 %) a 39 (67 %). Ostatní znaky: `k` 66 → 70 %, `t` 67 → 69 %, `e` 66 → 72 %, `o` 62 → 60 %, `d` 64 → 72 %, `l` 56 → 67 %, `a` 79 → 72 %. `ch` přečtené jako `ee` napíše 29 %, jako `e` 59 %. Stejný obraz bez f66r, se zapojením 2,2,2,0 a pod `1|23|4`."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

Jen stránky v jeho čtení: f66r, f58r, f49v, f85r1.

## Výsledek

Podíl napsaných slov: celé slovo → s tím znakem vynechaným.

| znak uvnitř | slov | `12|3|4` 1,2,2,0 | bez f66r | zapojení 2,2,2,0 | `1|23|4` 2,2,0,1, obě strany |
|---|---|---|---|---|---|
| `ch` | 164 | 40 → 75 % | 38 → 75 % | 33 → 66 % | 49 → 79 % |
| `sh` | 58 | 40 → 67 % | 41 → 66 % | 28 → 69 % | 43 → 71 % |
| `k` | 237 | 66 → 70 % | 59 → 65 % | 58 → 66 % | 68 → 72 % |
| `t` | 162 | 67 → 69 % | 65 → 68 % | 59 → 65 % | 70 → 75 % |
| `e` | 355 | 66 → 72 % | 59 → 68 % | 61 → 66 % | 71 → 77 % |
| `o` | 420 | 62 → 60 % | 56 → 60 % | 54 → 55 % | 64 → 63 % |
| `d` | 289 | 64 → 72 % | 58 → 71 % | 54 → 69 % | 66 → 75 % |
| `l` | 174 | 56 → 67 % | 54 → 66 % | 45 → 56 % | 55 → 72 % |
| `a` | 441 | 79 → 72 % | 78 → 72 % | 72 → 69 % | 81 → 75 % |

- U `ch` a `sh` přibude 25 až 41 procentních bodů, u ostatních znaků nejvýš 17 a u `o` a `a` nic nebo ubude.
- Po vynechání `ch` je zbytek stejně dobře napsatelný jako slova bez `k`, `e` nebo `d` (kolem 70 %): je to obyčejné slovo kola.

Vnitřní `ch` přečtené jinak (`12|3|4`, 1,2,2,0, 164 slov): vynecháno 75 %, jako `e` 59 %, jako `o` 45 %, jako `k` 43 %, jako `y` 40 %, jako samo sebe 40 %, jako `ee` 29 %.

## Ukázka na slovech

Slova, která se napíšou až bez `ch` (56 různých, 66 v textu): `qok[ch]dy` 4×, `chot[ch]y` 3×, `chok[ch]y` 3×, `chek[ch]y` 2×, `d[ch]eol` 2×, `ok[ch]dy` 2×, dál `ok[ch]ody`, `ke[ch]ody`, `yk[ch]dy`, `otal[ch]al`, `d[ch]ol`, `qot[ch]y`, `op[ch]dy`, `dor[ch]dy`, `lk[ch]edy`. Zbytek je pokaždé slovo, jaké kolo píše běžně: `qokdy`, `okdy`, `okody`, `otalal`, `dol`, `qoty`, `opdy`.

## Co to říká (čtení agentky kola)

- `ch` uvnitř slova není kus opsaný z kola spolu s okolím. Je to něco přidaného k obyčejnému slovu kola, tak jako lavice s vysokým znakem (`ckh`, `cth`), která je tentýž glyf s vloženým znakem.
- Staré čtení `ch` = `ee` to nevysvětlí: s ním se napíše nejmíň slov.
- Dohromady: `ch`, `sh`, `q` a lavice jsou znaky, které text píše často a kolo je jako jednotlivé znaky nenabízí. Řada sedmnácti má naopak šest zvláštních znaků (`v`, `x`, 169v, 170, 171, 172), které text nepíše nikdy.

## Co to neříká

- Že je `ch` pokyn. Říká to jen, že slovo kolem něj je obyčejné; co `ch` znamená, z toho neplyne.
- Zčásti je to totéž jako „kolo má `ch` na sedmi místech“: znak, který je na kole vzácný, se píše hůř a jeho vynechání pomůže víc. Nové je, že zbytek po vynechání je obyčejné slovo a že `ee` ani jiný znak ho nenahradí.
- Kam se při `ch` kolo pohne: `../2026-11-11_stepped/` pevný krok neukázalo.
- Rozhodnutí z 1. 11. (`ch` a `sh` jsou znaky kola) tím neměním; čtení textu zůstává.

## Hypotéza dál (agentka kola)

Text má sedm glyfů, které kolo jako jednotlivé znaky nedá (`q`, `ch`, `sh`, čtyři lavice), a řada má šest zvláštních znaků, které text nepíše. Jestli písař zvláštní znak pod značkou nepíše jeho tvarem, ale jako `ch`, `sh` nebo `q`, pak se slovo s `ch` napíše při poloze, kde značka leží na zvláštním znaku. Dá se zkusit geometricky: zvláštní znak řady číst jako `ch` a podívat se, která z nikdy nenapsaných slov se napíšou a jestli pokaždé týž zvláštní znak.

## Výpisy

- `left_out_four_pages_run.txt`, `left_out_without_f66r_run.txt`, `left_out_four_pages_wiring_2220_run.txt`, `left_out_four_pages_1_23_4_both_run.txt`
