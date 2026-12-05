# 2026-12-05 selection_sieve

**Tohle je osa proti stálému předpokladu projektu „bez výplně“:** zkouší, jestli se čte jen podmnožina slov a zbytek jsou vodicí kroky. Stavěná je jako vědomě odlišná osa, ne jako nový standard.

```toml
jmeno = "selection_sieve"
datum = 2026-12-05
co = "Výběrové síto: čtečka mnoho-na-1 z `2026-12-05_homofon_reader` jen nad slovy, která projdou filtrem (na `qo-`, se šibenicí, s lavicí, na `-dy`, za `daiin` / `dal` / `ol` / `ar` / `aiin`)"
otazka = "Čte se jen podmnožina slov (každé vybrané slovo jedno písmeno podle své třídy) a zbytek jsou vodicí kroky?"
mira = "jako u čtečky: C a E baterie na odložených stránkách proudu vybraných slov"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním a řešičem: `order` (vybraná slova řádku mezi sebou v novém pořadí), `subset` (náhodná množina typů se stejným počtem typů a stejným profilem četností, týž režim)"
kontrola = "brána na vyfiltrované délce: latina zapsaná jen do vybraných slov, ostatní slova rukopisná. V obou rukou projde jediný pohled z deseti: šibenice, K48"
skript = "workbench/b0/2026-12-05_homofon/sieve_run.py (společné sieve_common.py, čtečka homofon_common.py; ukázka sieve_show.py); nula `subset_like` v scripts/box/control/line_nulls.py"
commit = "viz git log"
verdikt = "ne pro filtr „šibenice“ (K48, 12 stran, obě ruce); nerozhodnuto pro `qo-`, lavici, `-dy` a „za `daiin` …“ (brána neprošla, na rukopisu neměřeno)"
vysledek = "šibenice K48: ruka 2 C −4,73 (z −0,8 / −0,6, nad 1 a 4 z 20 losů), E 0,34 (nad 0 a 0); ruka 3 C −4,61 (z +0,5 / +0,8, nad 16 a 16), E 0,38 (nad 4 a 5). Plant téhož pohledu: C −3,80 a −4,00 (z 5,5 / 4,2 a 5,4 / 3,3), E 0,58 a 0,55, vše nad 20 z 20"
fakta = ["I420"]
soubory = ["registration.json", "gate.jsonl", "manuscript.jsonl", "manuscript_run.txt", "show_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev homofon_1205), 5. 12. 2026"
```

**Odkud zadání.** Zadání převzaté přes vnější čtenářku, znění neověřeno.

## Filtry a proud

Každý filtr zvlášť, na prvním čtení `box.sources`; text 12 stran každé ruky jako u čtečky (ruka 2 f75r až f80v, 4 481 slov; ruka 3 f103r až f108v, 5 589 slov), dělení po stránkách střídavě, osa „slova mimo K vynechat“, K48 a K64, jednotka dvojice (kmen N4, úprava), latina.

| filtr | co vybírá | ruka 2: slov / typů | ruka 3: slov / typů |
|---|---|---|---|
| `qo` | slovo začíná `q o` | 1 070 / 157 | 964 / 234 |
| `gallows` | slovo má `k t p f` (lavice s vysokým znakem je jiná jednotka a nepočítá se); prvnímu slovu odstavce se úvodní vysoký znak napřed odřízne | 1 956 / 571 | 2 784 / 1 057 |
| `bench` | slovo má `ch`, `sh`, `cth`, `ckh`, `cph` nebo `cfh` | 1 675 / 570 | 2 144 / 952 |
| `dy` | slovo končí `d y` | 1 249 / 241 | 1 128 / 313 |
| `after` | slovo stojí v řádku hned za `daiin`, `dal`, `ol`, `ar` nebo `aiin` | 250 / 125 | 305 / 191 |

Počty slov jsou rukopisné u všech filtrů. Počty typů jsou rukopisné jen u šibenic (`manuscript_run.txt`); u ostatních čtyř filtrů, které na rukopisu neběžely, jsou z řádků brány K48 (`gate.jsonl`), tedy z textu s plantem, kde tváře tříd pár typů slijí (u šibenic tam vychází 569 a 1 055 místo 571 a 1 057).

Proud = vybraná slova v pořadí, po řádcích a stránkách; čtečka ho čte jako text (třídy = K nejčastějších mezi vybranými slovy učicích stránek).

## Nuly

- **`order`:** tatáž podmnožina, vybraná slova každého řádku mezi sebou v novém pořadí. Jinde než předtím skončí 52 až 79 % slov (u `after` jen 24 až 27 %: na řádek vychází jedno až dvě vybraná slova).
- **`subset`:** náhodná množina typů se stejným počtem typů a profilem četností jako množina filtru (`line_nulls.subset_like`), v tomtéž režimu (u `after` pět jiných spouštěcích typů se stejnými četnostmi). Drží počet typů i jejich četnosti a počet tokenů (u `qo`, lavice a `-dy` přesně, u šibenic 1 992 proti 1 956).
- > !! **Mez nuly `subset`, viděná na bráně před rukopisem.** Nejčastější typy mají četnost, jakou nemá žádný jiný typ, takže los je bere z filtru samého: nula si nechává 42 až 75 % tokenů filtru (u šibenic 65 až 70 %). Je to tedy „zčásti tatáž podmnožina“. Hlídá, co má (filtr nevyhrává tím, že vybere méně nebo častější typy), a je těžší než podmnožina bez překryvu; plant u šibenic ji přesto porazil a žádná buňka brány nepadla jen na ní. Podmnožinu bez překryvu jsem nestavěla (u nejčastějších typů by neseděly četnosti).

## Brána na vyfiltrované délce

`gate.jsonl`: latina zapsaná jen do vybraných slov (`sieve_common.planted`), ostatní slova rukopisná; pravidlo jako u čtečky (C i E nad všemi 20 losy obou nul). Text | z proti `order` / `subset` | nad kolika z 20:

| filtr, K | ruka | odložených písmen | písmen zpět | C | E | přečteno |
|---|---|---|---|---|---|---|
| `qo` 48 | 2 | 424 | 0,88 | −4,23 \| +1,6 / +0,8 \| 20 / 19 | 0,52 \| 19 / 20 | ne |
| `qo` 48 | 3 | 359 | 0,79 | −4,32 \| +0,8 / +0,7 \| 18 / 19 | 0,44 \| 14 / 14 | ne |
| `qo` 64 | 2 / 3 | 432 / 363 | 0,93 / 0,68 | 17 / 20 a 20 / 20 | 9 / 7 a 9 / 11 | ne / ne |
| `gallows` 48 | 2 | 542 | 0,84 | −3,80 \| +5,5 / +4,2 \| 20 / 20 | 0,58 \| 20 / 20 | **ano** |
| `gallows` 48 | 3 | 571 | 0,79 | −4,00 \| +5,4 / +3,3 \| 20 / 20 | 0,55 \| 20 / 20 | **ano** |
| `gallows` 64 | 2 / 3 | 571 / 661 | 0,89 / 0,77 | 20 / 20 a 20 / 20 | 20 / 20 a 17 / 14 | ano / ne |
| `bench` 48 | 2 / 3 | 410 / 422 | 0,82 / 0,85 | 20 / 20 a 20 / 20 | 19 / 17 a 19 / 16 | ne / ne |
| `bench` 64 | 2 / 3 | 425 / 457 | 0,81 / 0,66 | 20 / 20 a 20 / 20 | 19 / 17 a 20 / 19 | ne / ne |
| `dy` 48 | 2 / 3 | 478 / 345 | 0,71 / 0,92 | 20 / 20 a 20 / 20 | 18 / 16 a 20 / 20 | ne / ano |
| `dy` 64 | 2 / 3 | 490 / 367 | 0,83 / 0,79 | 20 / 20 a 20 / 20 | 19 / 18 a 14 / 11 | ne / ne |
| `after` 48 a 64 | 2 / 3 | 65 až 74 | 0,00 až 0,20 | 3 až 17 | 9 až 20 | ne |

- Hledání klíč vrací skoro všude (0,66 až 0,93), kromě `after`. Brána padá na baterii: 345 až 490 odložených písmen je pro E málo (u čtečky prošla až na ~1 000 písmenech). **Měřidlo je na délce proudů `qo`, `bench`, `dy` a `after` slepé**; ty filtry se na rukopisu nepouštějí a verdikt pro ně je „nerozhodnuto“.
- V obou rukou projde jen `gallows` K48. Rodina, kterou jsem chtěla soudit jako celek (5 filtrů × 2 K = 10 pohledů), se tím smrskla na jeden pohled.

## Registrace a verdikt předem

`registration.json` (sha256 `3b0f2b1f…`, po bráně, před rukopisem, s otisky souborů). Počet pohledů řečený předem: 10 (20 buněk). Čte jen pohled přečtený proti oběma nulám v obou rukou, jehož nejnižší z je navíc odlehlé proti celé rodině (aspoň 3,5 robustní odchylky nad mediánem); nejlepší filtr se po pohledu nevybírá. Protože na rukopis jde jediný pohled, rodina nemá rozptyl a kritérium odlehlosti splnit nejde: verdikt může být jen „ne“ (nepřečteno v obou rukou), nebo „nerozhodnuto“ (přečteno, ale rodina příliš malá). To je v registraci zapsané před během.

## Rukopis

`manuscript.jsonl`, `manuscript_run.txt`; filtr `gallows`, K48:

| ruka | vybraných slov / typů | odložených písmen | C \| z `order` / `subset` \| nad | E \| z \| nad | `order` čtečky |
|---|---|---|---|---|---|
| 2 | 1 956 / 571 | 550 | −4,73 \| −0,8 / −0,6 \| 1 / 4 | 0,34 \| −1,2 / −1,1 \| 0 / 0 | z +0,2 / +0,3, nad 15 / 13 |
| 3 | 2 784 / 1 057 | 565 | −4,61 \| +0,5 / +0,8 \| 16 / 16 | 0,38 \| −0,4 / −0,3 \| 4 / 5 | z +0,3 / +0,1, nad 13 / 11 |

**Verdikt podle registrace: ne** („not so, and the gate read the plant of that view in both hands“) pro slova se šibenicí, K48, 12 stran, obě ruce. Proud slov se šibenicí leží v nulách, v ruce 2 dokonce pod nimi (E pod všemi 40 losy): pořadí slov se šibenicí uvnitř řádku ani výběr právě těchto slov nedává baterii nic, co nedá jiná podmnožina stejného tvaru. Pro `qo-`, lavici, `-dy` a „za `daiin` …“: **nerozhodnuto**, neměřeno.

Co řešič píše (ruka 2): „ueuatostrcdmamdueuccuadaeeuittatccoauocitttutaiimstiiiieuieettteeoiacmereuericuortassre“.

## Ukázka na slovech

`show_run.txt`: tři řádky f66r, klíč ruky 2 (šibenice, K48), vedle klíč jednoho losu nuly `order`. `-` = slovo filtr nečte (pod touhle osou vodicí krok), `.` = filtr ho čte, ale jeho třída není mezi 48 třídami klíče. f66r není stránka ruky 2; na f66r se nehledalo.

```
f66r.54   slovo      čte filtr   třída                  klíč  nula
          qokeeody   ano         keoy + qo/e2/dy        .     .
          qokeody    ano         keoy + qo/e1/dy        .     .
          qokeody    ano         keoy + qo/e1/dy        .     .
          qokar      ano         kar + qo/e-/-          s     u
          sheky      ano         sheky + -/e1/y         n     f
          qokeeody   ano         keoy + qo/e2/dy        .     .
          okedy      ano         ky + o/e1/edy          c     d
          kodary     ano         kodary + -/e-/y        .     .
          klíč: ...sn.c.      nula: ...uf.d.
f66r.55   ykeeody choekeey okeody chekeody qokeey dyky chctho rotaiin
          čte filtr: ano ano ano ano ano ano NE ano   (`chctho` má jen lavici s vysokým znakem)
          klíč: ....s.-.      nula: ....u.-.         (jen `qokeey`)
f66r.56   dsheol okaiin sheodaiin
          čte filtr: NE ano NE
          klíč: -r-           nula: -u-
```

Filtr „šibenice“ na `f66r.54` vybere všech osm slov, takže tam nic neprosívá; klíč lázní z nich přečte tři a z `f66r.55` jedno ze sedmi vybraných.

## Kde se to láme a jedna hypotéza z místa textu

- Síto stojí na tom, že vybraná slova jsou řídká a zbytek kroky. Na `f66r.54` a `.55` má šibenici 15 slov ze 16: v žvatlavých řádcích filtr „šibenice“ žádným sítem není, a `f66r.56` (`dsheol okaiin sheodaiin`) naopak nechá jedno slovo ze tří. Výběr se tedy po řádcích mění od „všechno“ po „skoro nic“.
- > ?? Hypotéza (moje, neměřená): jediné slovo `f66r.55`, které filtr nečte, je `chctho`, a to šibenici má, jen vepsanou do lavice (`cth`). Počítá-li se i ta, nese šibenici každé slovo řádků `.54` a `.55`; lavice s vysokým znakem by pak nebyla „slovo bez šibenice“, ale tatáž šibenice v jiném stavu (jiný disk nebo kvadrant). Zkouška na místě: projít řádky f66r a zapsat, kde stojí slova úplně bez šibenice (`dsheol` a `sheodaiin` na `.56`). Kdyby stála jen na kraji řádku nebo u švu odstavce, je „slovo bez šibenice“ značka místa v řádku, ne krok ani písmeno; kdyby stála kdekoli, hypotéza padá.

## Co jsem neudělala nebo zúžila

- **Délka a osy** podle zúžení koordinátorky po zkoušce 1: jen 12 stran, osa „vynechat“, K48 / K64, jednotka dvojice bez sjednocení, latina. Delší text (20 stran), na kterém by proudy `qo`, `bench` a `dy` měly ~1,7× víc písmen a brána by možná prošla, jsem nepouštěla.
- **Čtyři filtry z pěti nejsou na rukopisu měřené** (brána). Rodinový verdikt se proto nekonal; zbyl jeden pohled.
- **Nula `subset` se s filtrem překrývá** (výš).
- **Plant u `after`:** vybrané slovo, které je samo jedním z pěti spouštěčů, zůstává rukopisné (jeho změna by posunula, co je vybráno za ním) a čte se jako šum.
- **Plant u šibenic:** tvář třídy, která má šibenici jen na začátku, na místě prvního slova odstavce filtrem neprojde (ztracené písmeno, lokální chyba; pár míst na úsek).
- Jedno semínko, jeden plant na buňku, jen podoba plantu `free` bez chyb.

## Jak to pustit

Z `data/`, jeden proces; buňky se připisují do `.jsonl`, hotové se přeskakují, po `--minutes` konec (pustit znovu):

```
X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon"
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py gate
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py register --note '...'
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py manuscript
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_run.py table --file manuscript > results/2026-12-05_selection_sieve/manuscript_run.txt
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/sieve_show.py > results/2026-12-05_selection_sieve/show_run.txt
```

Testy z `data/` s cestami výš: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest ../workbench/b0/2026-12-05_homofon/test_sieve_common.py -q` (7).

Výpočet: brána 48 min, rukopis 5,5 min, jeden proces; asi 0,9 jádro-hodiny (x86).
