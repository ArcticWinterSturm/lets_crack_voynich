# Dvě značky jako nože, bez niti (10. 11. 2026)

```toml
jmeno = "knife_sieve"
datum = 2026-11-10
co = "Program o dvou částech bez niti: značka na jednom disku řeže položku prstence na jiném disku, slovo = kus první části + kus druhé při jednom otočení vnitřního disku; tytéž dvě části pro každé slovo. Kolo o dvou discích (`1|234`, `12|34`, `123|4`), značky = 36 zvláštních znaků a zobáčků (`v`, `x`, 169v, 170, 171, 171', 172), znak pod značkou před ni / za ni / vynechat."
otazka = "Napíše nějaká dvojice značek kola slova stránek, slovo za slovem, a dělají to zvláštní znaky lépe než značky stojící kdekoli?"
mira = "Na program počet slov (tokenů), která napíše při nějakém otočení (mřížka 0,05°, otočení volné pro každé slovo); nejlepší program pak řádek po řádku přesnými oblouky: nejdelší řada v řádku, kolik sousedních napsaných slov sdílí otočení"
nula = "Týž kód, každá značka posunutá na úhel losovaný rovnoměrně na svém prstenci (20 losů na rozložení a pravidlo); nejlepší program skutečných značek vedle nejlepšího programu každého losu"
kontrola = "Bez plantu: síto je proti přesným obloukům `box.wheel.knife.writes` (test `tests/analysis/test_knife_sieve.py`), nůž proti jádru řezu (`tests/box/wheel/test_knife.py`)"
skript = "scripts/analysis/kolo/knife_sieve.py sieve, modul scripts/box/wheel/knife.py"
commit = "dcd3a813"
verdikt = "ne"
vysledek = "Nejlepší dvojice zvláštních znaků napíše 90 až 114 z 1 135 slov (f66r, f58r, f49v, f85r1), nejlepší dvojice značek na náhodných úhlech 77 až 116 (mediány 88 až 113); v žádném z devíti běhů skutečné značky náhodné nepřevyšují. S kusy o dvou a více znacích 43 až 52 proti 37 až 52. Nejdelší řada v řádku 3 až 4 slova, sousední napsaná slova sdílejí otočení ve 2 z 10."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 10. 11. 2026; do FAKTA nezapsáno)"
```

## Co se zkoušelo

RemoteFox 10. 11. 2026: „mozna zadna nit neni … mozna jak rotujes tak mas na necem zobacek a uriznes nejakou cast podle toho kde je zobacek?“; „to nemusi byt zobacek. treba je to pismeno co oznacujeme jako "x", nebo 169v; zadani neni jestli tam sedi zobacek, ale jestli tam sedi neco“; „no tak to zkus na vic radcich“.

Nejtužší podoba toho nápadu: dvě pevné značky, každá řeže jeden pevný prstenec a bere pevný druh kusu (celou položku, kus před značkou, kus za ní), a mezi slovy se smí jen otočit jeden disk. Odkud to vzešlo: na ř. 5 f66r položí zobáček `vo` prstence 3 na `a` v `qokar` nulový zobáček `v` prstence 1 na `t e e` v `oteeody`, takže `qok` + `eeody` / `eody` vyjde z jednoho otočení o necelé 3° (`tests/box/wheel/test_knife.py`).

## Co vyšlo

Stránky v jeho čtení, 1 135 slov ve 134 řádcích. Sloupec „nula“ je nejlepší program losu značek na náhodných úhlech (nejmenší až největší, medián); „losů ≥“ je, kolik z 20 losů dosáhlo na nejlepší program skutečných značek.

| disky | znak pod značkou | programů | nejlepší skutečný | nula | losů ≥ |
|---|---|---|---|---|---|
| `1\|234` | před | 15 876 | 103 | 102 až 116, 108 | 19 |
| `1\|234` | za | 15 876 | 113 | 101 až 113, 109 | 5 |
| `1\|234` | vynechat | 15 876 | 112 | 105 až 112, 112 | 14 |
| `12\|34` | před | 46 656 | 106 | 95 až 116, 113 | 17 |
| `12\|34` | za | 46 656 | 114 | 99 až 114, 112 | 2 |
| `12\|34` | vynechat | 46 656 | 103 | 98 až 112, 109 | 18 |
| `123\|4` | před | 19 044 | 90 | 80 až 107, 93 | 14 |
| `123\|4` | za | 19 044 | 101 | 81 až 101, 88 | 1 |
| `123\|4` | vynechat | 19 044 | 98 | 77 až 112, 93 | 3 |

Dva běhy, kde skutečné značky stojí na horním okraji nuly (`123|4` za, `12|34` za), jsou při devíti bězích to, co dá náhoda. S kusy o dvou a více znacích (`sieve_four_pages_min2_run.txt`) je strop 43 až 52 slov a nula ho dosáhne skoro vždy; 47 z toho jsou slova, která jsou celou položkou prstence 3 (program „kus před + kus za touž značkou“ je celá položka, na značce nezáleží).

Co programy píšou, jsou hlavně častá krátká slova (`shedy`, `dar`, `daiin`, `ol`, `qoky`), pokaždé ze stejného místa. Řada v řádku nepřesáhne 4 slova.

## Co to říká a co ne

- **Říká:** dvě pevné značky s jedním otočným diskem text nenapíšou a zvláštní znaky v té roli nejsou lepší než značka kdekoli. Je to další tuhý tvar, stejná zeď jako jedna nit na slovo.
- **Neříká nic o třech discích.** RemoteFox 10. 11.: „s dvema diskama to das asi jen tezko, ta ilustrace dole na 66 naznacuje ze disky jsou 3; jeden staticky, a dva na tom“. Tři díly mají dvě volná otočení; `box.wheel.knife.turns` je zatím neřeší.
- **Neříká nic o značce, která se mění podle stavu** (jiný nůž podle toho, co leží jinde), ani o slově ze tří kusů nebo z jednoho.
- Počet s volným otočením na každé slovo je nutná podmínka, ne čtení; proto je vedle něj řada v řádku a sdílené otočení.

## Soubory

- `sieve_four_pages_run.txt`: všech devět běhů, kusy od jednoho znaku, nejlepší program každého běhu čtený řádek po řádku.
- `sieve_four_pages_min2_run.txt`: totéž s kusy od dvou znaků.

Spuštění (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/knife_sieve.py sieve --pages f66r,f58r,f49v,f85r1 --read 1`
