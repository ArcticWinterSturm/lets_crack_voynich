# Odkud se bere `ch` uvnitř slova, když je z kola (11. 11. 2026)

```toml
jmeno = "taken"
datum = 2026-11-11
co = "Znak uvnitř slova se bere z kola jako každý jiný. U slov, která kolo `12|3|4` (zapojení 1,2,2,0, znak pod značkou se vynechá) nenapíše při jedné poloze, se zkouší dva úseky, každý při vlastní poloze, kolo otočené těsně před znakem nebo těsně za ním. U každého způsobu se čte, ze které položky kola je kus se znakem opsaný."
otazka = "Když se `ch` bere z kola, ze kterých míst a pohne se kolo uvnitř slova právě u něj?"
mira = "Pro každý znak zvlášť: slova napsaná při jedné poloze, jen s otočením před znakem, jen za ním, obojím, ničím; položky, ze kterých je kus se znakem; disky, které otočení samy udělají."
nula = "Žádná losovaná. Měřítkem jsou ostatní znaky (`sh`, `k`, `t`, `e`, `o`, `d`, `l`, `a`) týmž kódem."
kontrola = "Zasazený text ne. `tests/box/wheel/test_ways.py` (`sources` proti kolu: `tch` je z `tchor`, holé `ch` jen z `chedaiin` a `chety`), `tests/analysis/test_line_ways.py`."
skript = "scripts/analysis/kolo/line_ways.py taken, moduly scripts/box/wheel/ways.py (sources, item), scripts/box/wheel/knife.py (cuts)"
commit = "ce507757"
verdikt = "nerozhoduje (čtení, bez nuly): dva úseky napíšou skoro každé slovo u každého znaku; místo holého `ch` určuje mez solveru, ne písař"
vysledek = "f66r, f58r, f49v, f85r1 v jeho čtení. `ch` uvnitř: 164 slov, při jedné poloze 65 (40 %), s jedním otočením ve slově dalších 93, nic 6. Stejně u měřítek: `k` 73 z 81 zbylých, `t` 49 z 54, `e` 106 ze 122. Kde se slovo píše při jedné poloze, jde `ch` v 60 z 65 slov opsat i se sousedem (`tch` z `tchor`, `pch` a `chy` z `pchchy`, `che`/`ched` z `chety` a `chedaiin`, `chey` z `ofchey`)."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

Skript `scripts/analysis/kolo/line_ways.py taken`, nad `box.wheel.ways` (`Wired.sources`, `Wired.item`, `steps`). Jen stránky v jeho čtení: f66r, f58r, f49v, f85r1.

## Otázka

`../2026-11-11_left_out/` ukázalo, že slovo s `ch` uvnitř se celé napíše ve 40 %, bez `ch` v 75 %. Agentka kola to četla jako „`ch` je přidané, ne opsané“. RemoteFox 11. 11. 17:13: „mno, ja nevim, jsou na kole, tak proste imho se z kola berou ne?“ Druhý výklad téhož čísla: `ch` je z kola, ale z jiné polohy než zbytek slova, kolo se uvnitř slova pohne. Kolo má `ch` na sedmi místech šesti položek: `soefchees` a `pchchy` (prstenec 1), `ofchey`, `chedaiin`, `chety`, `tchor` (prstenec 3).

## Výsledek

Slova se znakem uvnitř (ne první, ne poslední, bez lavice). Při jedné poloze | ze zbylých: otočení jen před znakem | jen za ním | obojí jde | nic:

| znak | slov | jedna poloha | jen před | jen za | obojí | nic | zbylých napsaných s otočením |
|---|---|---|---|---|---|---|---|
| `ch` | 164 | 65 (40 %) | 22 | 8 | 63 | 6 | 93 z 99 |
| `sh` | 58 | 23 (40 %) | 5 | 1 | 26 | 3 | 32 z 35 |
| `k` | 237 | 156 (66 %) | 10 | 20 | 43 | 8 | 73 z 81 |
| `t` | 162 | 108 (67 %) | 4 | 6 | 39 | 5 | 49 z 54 |
| `e` | 355 | 233 (66 %) | 9 | 20 | 77 | 16 | 106 ze 122 |
| `o` | 420 | 260 (62 %) | 15 | 13 | 105 | 27 | 133 ze 160 |
| `d` | 289 | 184 (64 %) | 35 | 2 | 48 | 20 | 85 ze 105 |
| `l` | 174 | 97 (56 %) | 8 | 12 | 50 | 7 | 70 ze 77 |
| `a` | 441 | 349 (79 %) | 25 | 3 | 42 | 22 | 70 z 92 |

Bez f66r `ch`: 133 slov, 51 (38 %) | 18 | 8 | 52 | 4.

Disky, které otočení před `ch` samy udělají: disk 0 u 75 slov, disk 1 u 82, disk 2 u 65 z 85. Žádný se nevyděluje.

## Odkud je `ch`

- **Slova psaná při jedné poloze (65):** `che` z `chety` 17, `tch` z `tchor` 17, holé `ch` z `chety` 17, `ched` z `chedaiin` 12, holé `ch` z `chedaiin` 12, `pch` z `pchchy` 10, `chey` z `ofchey` 9, `che` z `chedaiin` 7, `chy` z `pchchy` 7, `tcho` z `tchor` 5, `chor` z `tchor` 3, `ofch` z `ofchey` 2 (slovo se počítá u každé možnosti). Jen holé `ch` má 5 slov z 65. `soefchees` nedá nic.
- **Slova psaná s otočením před `ch` (85):** holé `ch` z `chety` 66 a z `chedaiin` 65, `che` 26, `chy` z `pchchy` 17, `ched` 9. U 41 slov je holé `ch` jediná možnost.
- Na slovech: `qok|chdy` 4×, `chot|chy` 3×, `chok|chy` 3×, `chek|chy` 2×, `d|cheol` 2×, `qot|chedy` 2×, `qot|chdy` 2×, `ok|chdy` 2×.

## Co to říká

- **Kde kolo napíše slovo při jedné poloze, jde `ch` skoro vždy opsat i s okolím** z pěti položek (`tchor`, `pchchy`, `chety`, `chedaiin`, `ofchey`). To sedí s tím, že se `ch` z kola bere.
- **Mezi dvěma výklady to nerozhodne.** Jedno otočení ve slově napíše 94 % zbylých slov s `ch`, ale i 90 % s `k`, 91 % s `t` a 87 % s `e`. Dva úseky po třech kusech jsou volný tvar: napíšou skoro všechno a nic neurčí.
- **„Holé `ch` je z `chety` nebo `chedaiin`“ je mez solveru, ne nález.** Solver umí z položky celek, začátek po značku a konec od značky. Kus z prostředka položky neumí, takže `ch` z `tchor`, `pchchy`, `ofchey` a `soefchees` dostane jen i se sousedem. Holé `ch` mu zbývá jen tam, kde položka na `ch` začíná.

## Hypotéza dál (agentka kola)

Slovům jako `qokchdy`, `okchdy`, `chotchy` chybí kus z prostředka položky. Kolo o třech discích ho umí samo: každý prstenec leží mezi značkami dvou jiných disků, a co je mezi dvěma značkami, je kus z prostředka (`ch` z `tchor` mezi značkou na `t` a značkou na `o`). Solver dnes dává každému prstenci značku jednoho disku. Se dvěma značkami na prstenec by poloha kola byla určená celá (všechny tři vzájemné polohy), takže by se škrtalo víc, ne míň. K ověření: dřívější běhy s kusem mezi dvěma nitěmi (do 9. 11.) jsou z doby, které se nevěří, a nůž tenhle druh kusu nemá.

## Co to neříká

- Losovaná nula ani zasazená kontrola není.
- Řez je jen těsně před znakem nebo těsně za ním; kus, který znak drží uprostřed úseku jinak rozděleného, tu není.
- Počty „odkud“ sčítají všechny možné způsoby, ne ten, který písař použil.
- Jedno zapojení (1,2,2,0), jedno rozvržení, pravidlo „vynechat“.

## Výpisy

- `taken_four_pages_run.txt`, `taken_without_f66r_run.txt`
