# Kolo se hýbe uvnitř slova? Čtyři nápady za hodinu (11. 11. 2026)

```toml
jmeno = "inner"
datum = 2026-11-11
co = "Slova, která kolo `12|3|4` (zapojení 1,2,2,0, znak pod značkou se vynechá) nenapíše při jedné poloze (256 z 1 082 bez lavice), zkoušená čtyřmi tvary: řetěz úseků s autoklíčem uvnitř slova (tři klíče), dva úseky s pevným pootočením jednoho disku, `ch` za vysokým znakem jako rozepsaná lavice, a znak pod značkou jako samostatný kus."
otazka = "Čím je svázaný pohyb kola uvnitř slova, když volné pootočení napíše všechno?"
mira = "Počet slov napsaných daným tvarem vedle nuly týmž kódem (klíč tažený z téhož rozdělení; přeházená abeceda; ostatní úhly; ostatní znaky)."
nula = "Řetěz: klíč změněný slovo od slova na znak tažený tak často, jak klíče přicházejí (20 losů), vedle toho přeházená abeceda a nejlepší jeden držený znak. Pootočení: ostatní úhly mřížky; nula se slepenými slovy je vychýlená a nečte se. Znak pod značkou: ostatní znaky týmž kódem."
kontrola = "Zasazený text ne. `tests/analysis/test_line_ways.py` (řetěz proti ručnímu rozpisu), `tests/box/wheel/test_ways.py` (znak pod značkou proti skutečnému kolu)."
skript = "scripts/analysis/kolo/line_ways.py chain|turns|gain, přepínače --on a --on-signs; moduly scripts/box/wheel/ways.py (Wired on), scripts/box/wheel/knife.py (On, lain)"
commit = "322a50dd"
verdikt = "autoklíč uvnitř slova: ne pro tyhle tři klíče (slabé); pevné lidské pootočení: ne; rozepsaná lavice: ne; znak pod značkou jako kus: slabá stopa u `ch` a `sh` (čtení, malé počty, bez plantu)"
vysledek = "f66r, f58r, f49v, f85r1 v jeho čtení. Řetěz, 256 slov, podle prstence: klíč znak právě napsaný 109 / 67 / 97 / 77 proti 113,0 / 65,3 / 99,8 / 108,9. Pootočení o 1–4 znaky řady, čtvrtku, půlku nevyčnívá nad ostatní úhly. Znak pod značkou jako kus: slova s `ch` uvnitř celá 40 → 51 %, ostatní znaky +4 až +6 bodů; u 11 z 18 nově napsaných je tím kusem `ch`, u `sh` 4 ze 4, u sedmi dalších znaků 3 ze 110."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

RemoteFox 11. 11. 17:54: „zkus proste X napadu, mas time budget ~ hodinu a pak mi dej nejaky shrnuti“. Východisko: tvar „všechny kusy slova při jedné poloze kola“ má dno kolem pětiny slov (`../2026-11-11_between/`), volné pootočení uvnitř slova napíše všechno (`../2026-11-11_taken/`).

## 1. Autoklíč uvnitř slova (`chain`): ne

Slovo je dva až tři úseky po jednom kusu. První stojí kdekoli, každý další se píše se značkou jednoho prstence na znaku určeném klíčem. 256 slov, která se při jedné poloze nenapíšou. Napsáno | klíč tažený z téhož rozdělení (rozsah 20 losů) | nejlepší jeden držený znak:

| klíč | prstenec 1 | prstenec 2 | prstenec 3 | prstenec 4 |
|---|---|---|---|---|
| znak právě napsaný | 109 \| 113,0 (110–120) \| 123 | 67 \| 65,3 (59–72) \| 141 | 97 \| 99,8 (94–106) \| 130 | 77 \| 108,9 (101–117) \| 145 |
| znak, kterým úsek začíná | 125 \| 112,1 (109–117) \| 123 | 71 \| 81,5 (72–98) \| 141 | 92 \| 101,5 (95–106) \| 130 | 90 \| 125,5 (122–131) \| 145 |
| znak, který ležel pod značkou předchozího kusu | 98 \| 94,0 (87–103) \| 114 | 102 \| 105,6 (99–112) \| 131 | 105 \| 92,0 (85–98) \| 116 | 118 \| 121,2 (116–126) \| 131 |

- Odchylky jdou oběma směry. Dvě kladné (125 na prstenci 1, 105 na prstenci 3) mají triviální výklad: když je předchozí kus z téhož prstence, značka na jeho znaku už leží a kolo se nehne.
- Jeden držený znak píše skoro vždy víc než klíč.
- Značka jednoho prstence drží jen jednu vzájemnou polohu dvou disků; kusy z ostatních prstenců jsou volné. Test je proto slabý.

## 2. Pevné lidské pootočení (`turns`): ne

Slovo na dva úseky řezané kdekoli, mezi nimi jeden disk pootočený. Kolik z 256 slov napíše každé pootočení (mřížka půl stupně): nejlepší 144 až 147, medián 118 až 123. Pootočení o 1 až 4 znaky řady na obě strany, čtvrtka a půlka leží uprostřed rozložení (ze 33 hodnot dvě v horních 6 %: disk 1 o dva znaky a o čtvrtku). Nula se slepenými slovy (druhý úsek z jiného stejně dlouhého slova) vychází výš než text (166 až 173) a je vychýlená: slepenec může těžké místo slova ztratit. Nečtu ji.

## 3. `kch`, `tch` jako rozepsaná lavice: ne (sonda)

`ch` za vysokým znakem čtené jako `e`: celých 44 → 66 ze 109 slov (61 %). `ch` za jiným znakem: 21 → 31 z 57 (54 %). Vynechání `ch` dává v obou případech asi 75 %. Sousedství vysokého znaku nic nemění. Sonda nad `ways.Wired` a `line_ways.unbenched`, příkaz v repu není.

## 4. Znak pod značkou jako kus (`--on`): slabá stopa u `ch` a `sh`

Solver znak, na kterém leží značka, zahazuje. Tady je to samostatný kus o jednom znaku (`ways.Wired(on=True)`). Slova se znakem uvnitř napsaná celá při jedné poloze, bez toho kusu → s ním; a u kolika nově napsaných je tím kusem právě ten znak:

| znak | slov | bez | s kusem | nově napsaných, kde kusem je ten znak |
|---|---|---|---|---|
| `ch` | 164 | 65 (40 %) | 83 (51 %) | 11 z 18 |
| `sh` | 58 | 23 (40 %) | 27 (47 %) | 4 ze 4 |
| `k` | 237 | 156 (66 %) | 166 (70 %) | 1 z 10 |
| `t` | 162 | 108 (67 %) | 117 (72 %) | 0 z 9 |
| `e` | 355 | 233 (66 %) | 254 (72 %) | 0 z 21 |
| `o` | 420 | 260 (62 %) | 286 (68 %) | 1 z 26 |
| `d` | 289 | 184 (64 %) | 203 (70 %) | 0 z 19 |
| `l` | 174 | 97 (56 %) | 105 (60 %) | 0 z 8 |
| `a` | 441 | 349 (79 %) | 366 (83 %) | 1 ze 17 |

- Na stránkách (`wirings --on`, 1,2,2,0): členů bez způsobu 257 → 209, přetržení 454 → 371. Způsobů je ale čtyřikrát víc (17 779 → 69 487) a slov s jediným způsobem míň (92 → 27): je to volnější solver.
- Rozdíl mezi `ch`/`sh` a ostatními je v posledním sloupci. Střízlivý výklad: `k`, `t`, `e`, `o`, `d`, `l`, `a` stojí na kole i jako samostatné položky, takže je nový kus nepotřebuje; `ch` a `sh` samostatně skoro nestojí. Kus z prostředka mezi dvěma značkami dal holé `ch` také a přidal jen dvě slova; tenhle přidal osmnáct, protože drží jednu vzájemnou polohu místo dvou.
- Počty jsou malé. Čísla jsou z `line_ways.py gain --on` (`gain_on_four_pages_run.txt`); `taken --on` v limitu nedoběhl.

## 5. Pod značkou se píše jen `ch` a `sh`: slabé

Užší podoba bodu 4 (`line_ways.py gain --on --on-signs ch,sh`). U `ch` je novým kusem samo `ch` v 5 z 11 nově napsaných slov, u `sh` ve 3 ze 3, u ostatních znaků v žádném. Členů bez způsobu 257 → 230, přetržení 454 → 420, způsobů jen o osminu víc (17 779 → 19 933). Slova s `ch` uvnitř celá 40 → 46 %, se `sh` 40 → 45 %; ale i `k` 66 → 69 % a `t` 67 → 71 %, takže rozdíl proti ostatním znakům je malý. `qokchdy` a `okchdy` se nenapíšou dál.

Na slovech: `chotchy` a `chokchy` (po 3×) jdou napsat při jedné poloze jako `ch` pod značkou na `pchchy` + `ot` / `ok` z prstence 3 + `chy`, konec téhož `pchchy` od téže značky. Výpis `gain_on_ch_sh_four_pages_run.txt`.

## Hypotéza dál (agentka kola)

Pravidlo „znak pod značkou se vynechá“ nemusí platit vždy. Jeho věta z 8. 11. („pokud je tady v tomhle kruhu u zobacku neco, tak beres jednotlivy znaky. pokud ne, tak opisujes pravou cast. pokud jo, tak vynechas znak“) říká, že co se stane se znakem u značky, závisí na tom, co tam leží. K vyzkoušení: znak pod značkou se píše, jen když je to `ch` nebo `sh` (nebo jen na prstenci 3), jinak se vynechá. To je užší než `--on` a dá se měřit proti týmž slovům.

## Výpisy

- `chain_last_one_piece_run.txt`, `chain_first_one_piece_run.txt`, `chain_under_run.txt`
- `turns_four_pages_run.txt`
- `wirings_on_four_pages_run.txt`, `gain_on_four_pages_run.txt`, `gain_on_ch_sh_four_pages_run.txt`
