# Na čem leží značky, když se slovo píše (11. 11. 2026)

```toml
jmeno = "marks"
datum = 2026-11-11
co = "Druhá hodina nápadů. U každého slova, kterému po škrtání zbyl způsob, se čte, na kterém znaku leží značka každého disku na každém prstenci jiného disku (kolo `12|3|4`, zapojení 1,2,2,0, znak pod značkou se vynechá). K tomu tři sondy: `q`-slova podle polohy disku prstence 4, jeden znak vložený do slova, které se nenapíše, a druhá značka na tom vloženém znaku."
otazka = "Dá se z napsaného slova přečíst, kde značky stály? Který disk se mezi slovy točí? Je `-eedy` konec `oteeody` s `o` přeskočeným pod druhou značkou?"
mira = "Členové přečtení na jeden znak pro každou značku a prstenec; podíl sousedů v řádku, kteří čtou týž znak; počet slov, kterým pomůže vložený znak, a kde při té poloze leží ostatní značky."
nula = "Pro sousedy: tatáž slova rozdaná znovu po stránce, stejným kódem (20 losů). Pro vložený znak: tatáž značka na jiném znaku téhož kusu. Pro víc značek: stejný počet značek na jiných znacích týchž disků (20 losů)."
kontrola = "Zasazený text ne. `tests/analysis/test_line_ways.py` (ř. 5 f66r: `x` na `d` řady u šesti slov), `tests/box/wheel/test_ways.py`."
skript = "scripts/analysis/kolo/line_ways.py marks|beaks, modul scripts/box/wheel/ways.py (Wired.pointing, Wired.lies, Wired more, writes); sondy v `put_in_probe_run.txt` příkaz nemají"
commit = "2211032a"
verdikt = "který disk se točí, je vlastnost solveru, ne textu; přeskočený znak pod druhou značkou: ne; všechny zvláštní znaky jako značky naráz: ne; `-eedy` na kole není (pozorování)"
vysledek = "f66r, f58r, f49v, f85r1 v jeho čtení, 918 členů se způsobem. Jednu značku na jednom prstenci přečte na jeden znak 75 až 228 členů. Sousedé čtoucí týž znak: text 8 až 91 % podle značky, rozdaná slova totéž (např. 78 % proti 78 %, rozsah 72–86). Vložený znak napíše 96 z 256 nenapsaných slov; uvnitř kusu je to `o` (18 slov) a `e` (14), hlavně `-ee[o]dy`. Žádný zvláštní znak třetího disku na vloženém znaku soustavně neleží (nejvýš 4 z 38 slov). Všechny zvláštní znaky disků jako značky naráz: 122 z 256 proti 121,8 (110–130) u značek kdekoli."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

RemoteFox 11. 11. 18:46: „ok, mas dalsi hodinu“. Navazuje na `../2026-11-11_inner/`.

## 1. Na čem leží značky (`marks`)

Výpis říká pro každé slovo, na kterém znaku leží značka kterého disku (`d1>r2:d` = značka disku 1 na `d` prstence 2), když se na tom shodnou všechny polohy, které po škrtání zbyly. Disk 0 nese prstence 1 a 2, disk 1 prstenec 3, disk 2 prstenec 4.

Ř. 5 f66r:

| slovo | disk 1 na prstenci 1 | disk 1 na řadě | disk 0 na prstenci 4 | disk 2 na řadě |
|---|---|---|---|---|
| `qokeeody` | `a` (`qokar`) | `d` | `t` (`oteeody`) | `t` |
| `qokeody` | `a` | `d` | `e` | 169v |
| `qokeody` | `a` | `d` | `e` | 169v |
| `qokar` | `a` | `d` | neurčeno | neurčeno |
| `sheky` | `a` | `d` | neurčeno | neurčeno |
| `qokeeody` | `a` | `d` | `t` | `t` |

Šest slov po sobě má značku disku prstence 3 na `d` řady; hýbe se disk prstence 4 o jeden znak tam a zpět (`t` a 169v jsou v řadě sousedé).

Přes čtyři stránky:

- **`q`-slova přišpendlí disk prstence 3.** `q` je na kole jen v `qokar`, takže značka, která `qo` nebo `qok` řeže, leží vždy na `k` nebo `a` z `qokar`, tedy nad `d` řady: `d` čte na řadě 66 z 218 přečtených členů. Zbytek `q`-slova pak určuje jen disk prstence 4.
- **Který disk se mezi slovy točí, z toho nepoznám.** Sousedé čtou týž znak u značky disku 0 na prstenci 4 v 54 ze 69 dvojic (78 %) a u značky disku 1 na prstenci 4 ve 3 z 37 (8 %). Rozdaná slova dávají totéž: 78 % (72–86) a 14 % (5–24). Je to vlastnost solveru. Jediná odchylka: značka disku 2 na řadě 70 % proti 80 % (73–86), bez f66r 64 % proti 78 % (69–83); malé počty, nečtu to.

## 2. `q`-slova podle polohy disku prstence 4 (sonda)

Ze 112 `q`-slov kolo při jedné poloze nenapíše 48, mezi nimi ta nejběžnější (`qokchdy` 4×, `qokeedy` 2×, `qotedy` 2×). Dalších 41 nechává polohu volnou. Zbylá leží po celém kruhu; sousední polohy s podobnými slovy jsou vidět jen u `oteeody`: `qokeeody` (značka na `t`), `qokeody` (na `e`), `qokaldy` (na `o`).

## 3. Vložený znak (sonda)

Kolo nemá položku končící na `-edy` ani `-eedy`; má `-eody` (`oteeody`), `-ody` (`karody`), `-dy` (`dshdy`). Vložení jednoho znaku napíše 96 z 256 nenapsaných slov. Když vložený znak stojí uvnitř kusu, je to `o` (18 slov) nebo `e` (14): `chee[o]dy` 3×, `shee[o]dy` 3×, `qokee[o]dy` 2×, `olkee[o]dy` 2×, `opche[o]dy`, `qokee[o]dar`.

RemoteFox 8. 11.: „pokud je tady v tomhle kruhu u zobacku neco, tak beres jednotlivy znaky. pokud ne, tak opisujes pravou cast. pokud jo, tak vynechas znak“. Zkouška: leží při poloze, která slovo s vloženým znakem píše, na tom znaku značka třetího disku? Se značkami solveru ne (0 ze 46 slov, značka neleží na té položce vůbec). S každým zvláštním znakem třetího disku jako značkou: nejlepší leží na vloženém znaku u 4 z 38 slov a u 3 až 4 na jiném znaku téhož kusu. **Ne.**

## 4. Všechny zvláštní znaky disku jako značky naráz (`beaks`): ne

`qokeedy` jde složit z kusů, které na kole jsou: `q` + `okee` (začátek `okeey` nebo `okees` na prstenci 1) + `dy`. Solver to nepustí, protože `q` i `okee` jsou z prstence 1 a jedna značka nemůže řezat dvě položky téhož prstence naráz. Disk ale nese víc zvláštních znaků (disk 0 27, disk 1 4, disk 2 5). Když jsou značkami všechny naráz, řeže se prstenec na několika místech současně a rozestupy jsou pevné, dané kresbou.

Z 256 slov, která jedna značka na disk nenapíše, napíšou všechny zvláštní znaky jako značky | stejný počet značek na jiných znacích týchž disků (20 losů):

| značky | napsáno | nula |
|---|---|---|
| disky 1 a 2 | 122 | 121,8 (110–130) |
| disky 0, 1 a 2 | 131 | 129,2 (123–135) |
| disky 1 a 2, bez f66r (209 slov) | 94 | 92,6 (84–101) |

Víc značek napíše asi polovinu zbylých slov, ale značky kdekoli stejně. Rozestupy zvláštních znaků tedy nic nenesou. Totéž v tužším tvaru vyšlo 10. 11. (`../2026-11-10_knife_sieve/`).

## Co to říká

- Výpis `marks` je nástroj na dívání: „kolo stálo takhle“ jde říct znakem pod každou značkou.
- Přeskočení znaku pod druhou značkou ani víc značek naráz tenhle model kola nepotvrzuje. `-eedy` zůstává jako místo, kde se text od kola liší o jeden znak.
- Za dvě hodiny padlo osm tvarů, jak se kolo hýbe nebo řeže uvnitř slova. Co drží, je jen dno: pětinu slov kolo při jedné poloze nenapíše, a hlavně ta nejběžnější (`qokeedy`, `qokchdy`, `chedy` s `ch` uvnitř, `-eedy`).

## 5. Jedno pootočení pro rodinu `-eedy` / `-edy` (sonda): ne

31 nenapsaných slov končí na `-edy` nebo `-eedy` (`cheedy` 3×, `sheedy` 3×, `qokeedy` 2×, `qotedy` 2×, `qotchedy` 2×, `olkeedy` 2×). Rozdělená před `dy`, začátek při jedné poloze, `dy` po pootočení jednoho disku. Nejlepší pootočení napíše 22 (disk 0), 19 (disk 1), 19 (disk 2) slov z 31. Táž `dy` za náhodnými začátky jiných nenapsaných slov: 21,1 (16–26), 20,3 (16–25), 20,8 (16–24). `dy` je na kole na tolika místech, že pevné pootočení nic neurčí.

## Kam dál (agentka kola)

Krátké kusy (`dy`, `y`, `o`, `ch` pod značkou) leží na kole všude, takže každý tvar, který je povolí při druhé poloze, napíše skoro cokoli, a každý, který je nepovolí, nenapíše pětinu slov. Mezi těmi dvěma zdmi jsem za dvě hodiny zkusila osm tvarů a žádný nedrží. Další tvar naslepo bych nezkoušela. Co mám, je výpis `marks`, kterým jde říct „kolo stálo takhle“ u každého slova, a seznam míst, kde se text od kola liší nejmíň: `-eedy` proti `-eody`, `ch` uvnitř slova. Ta místa stojí za to projít se skenem v ruce.

## Co to neříká

- Sondy 2, 3 a 5 nemají příkaz v repu; čísla jsou z `put_in_probe_run.txt`.
- Jedno zapojení a jedno pravidlo. Zasazená kontrola není.

## Výpisy

- `marks_four_pages_run.txt`, `marks_without_f66r_run.txt`
- `put_in_probe_run.txt`
- `beaks_discs_1_2_run.txt`, `beaks_discs_0_1_2_run.txt`, `beaks_discs_1_2_without_f66r_run.txt`
