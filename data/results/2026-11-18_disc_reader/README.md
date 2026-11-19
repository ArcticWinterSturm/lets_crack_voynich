# 2026-11-18 disc_reader

```toml
jmeno = "disc_reader"
datum = 2026-11-18
co = "Dva disky stavěné písmeny střídavě: čtenář pro takovou šifru, zkoušený na textu"
otazka = "Když písmena staví střídavě dva disky a disk zůstane, kde ho nechalo jeho minulé písmeno, závisí kus slova na rozdílu písmene a písmene ob jedno. Nese pořadí slov v řádku pod takovým čtením jazyk?"
mira = "Slovo rozřezané na jednotky a symboly jako v move_reader (schémata `core`, `front,ending`). Skrytý řetěz písmen v 17 třídách s bigramem latiny, tabulka [posun][symbol] učená EM ze šesti náhodných startů, posun = rozdíl písmene a písmene ob jedno. Log2 věrohodnost textu na symbol, vedle čtenář jednoho disku a čtenář písmen z move_reader na týchž řádcích."
nula = "Slova každého řádku v jiném pořadí (tři losy), učeno znovu stejným kódem. K tomu dva texty vylosované z řetězu symbolů rukopisu samého."
kontrola = "Latina mimo model zapsaná dvěma disky a jedním diskem, stejné řádky a druhy symbolů jako text. tests/analysis/test_disc_reader.py"
skript = "scripts/analysis/slovo/disc_reader.py"
commit = "viz git log"
verdikt = "ne: rukopis má pod čtenářem dvou disků +0,021 a +0,022 bitu na symbol, text vylosovaný jen z jeho vlastního řetězu symbolů +0,018 až +0,034; zasazená latina +0,50 a +0,54"
vysledek = "Bity na symbol nad slovy řádku v jiném pořadí, čtenář dvou disků: rukopis +0,021 (`core`) a +0,022 (`front,ending`), text z řetězu jeho symbolů +0,018 až +0,034, zasazená latina +0,501 a +0,540 (písmena zpátky 0,984 a 0,993)."
fakta = ["I339"]
soubory = ["disc_reader_core_run.txt", "disc_reader_front_ending_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 18. 11. 2026)"
```

**Otázka.** RemoteFox 18. 11. 2026 (chat agentky kola): „taky musíš počítat že tam nějak leze cleartext pořád, takže nějaká rotace se musí dělat co písmeno“; 10. 11.: „nastavíš něco … na písmeno co chceš zašifrovat“; kresba dole na f66r má dva disky na stojícím dílu. Čtenář posunů z `2026-11-18_move_reader` čte jeden disk (symbol = rozdíl písmene a písmene před ním). Tady dva: písmena staví disky střídavě, takže symbol = rozdíl písmene a písmene ob jedno. Že se disky střídají přísně a že řádek začíná s oběma na nule, doplnila agentka.

**Verdikt: ne.** Osm stránek (čtyři jeho čtení: f66r, f58r, f49v, f85r1; čtyři ZL: f111r, f76r, f80r, f85r2), latina. Bity na symbol nad slovy řádku v jiném pořadí:

| schéma | text | dva disky | jeden disk | písmena |
|---|---|---|---|---|
| `core` (3 815 symbolů, 46 druhů) | latina zapsaná dvěma disky | +0,501 (písmena zpátky 0,98) | +0,015 (0,08) | +0,021 (0,09) |
| | latina zapsaná jedním diskem | +0,007 (0,08) | +0,489 (0,98) | +0,026 (0,08) |
| | rukopis | +0,021 | +0,049 | +0,030 |
| | text z řetězu rukopisu, dva losy | +0,019, +0,020 | +0,053, +0,067 | +0,055, +0,054 |
| `front,ending` (7 638 symbolů, 49 + 53 druhů) | latina zapsaná dvěma disky | +0,540 (0,99) | +0,014 (0,08) | +0,004 (0,09) |
| | latina zapsaná jedním diskem | +0,005 (0,08) | +0,499 (0,99) | +0,005 (0,07) |
| | rukopis | +0,022 | +0,034 | +0,037 |
| | text z řetězu rukopisu, dva losy | +0,018, +0,034 | +0,022, +0,035 | +0,066, +0,061 |

- Kontrola prošla oběma směry: šifru o dvou discích čte jen čtenář dvou disků, šifru o jednom jen čtenář jednoho.
- Rukopis má pod čtenářem dvou disků pětadvacetinu toho, co zasazený text, a totéž dá text, ve kterém je jen vazba symbolu na předchozí symbol. Šifra tohohle tvaru to není.
- `front,ending` jsou dvě písmena na slovo: předek z jednoho disku, konec z druhého.

**Meze.**
- Abeceda leží na řadě popořadě (`abcdefghilmnorstu`, 17 tříd `box.plaintext.latin17`; posun a zrcadlo jsou totéž). Jiné pořadí se nehledá a hledat šplháním nejde: sonda téhož dne (mimo repo) na latině s tajným pořadím: jedna prohozená dvojice písmen 0,94 až 0,96 písmen zpátky, dvě dvojice 0,08 až 0,12.
- Jen latina; tři disky, nepřísné střídání a řádek navazující na předchozí nezkoušeno.
- Čtyři z osmi stránek jsou ZL.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/disc_reader.py run --scheme core
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/disc_reader.py run --scheme front,ending
```
