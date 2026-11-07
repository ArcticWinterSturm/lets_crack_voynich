# 2026-11-07 thread_point

```toml
jmeno = "thread_point"
datum = 2026-11-07
co = "Bod niti ve znaku řady jako volba písaře na každé písmeno (položka 10 vlákna kola; RemoteFox 7. 11. přes Fable: „souhlasím, že to není žádná nepřesnost“, „jo, má se rozšířit VM“). Písař položí nit na začátek, střed nebo konec oblouku znaku řady (znaky 1,5–6,9°, medián 2,6°, místa po 5,3°). VM to umí obecně: krátké programy `steps.Wheel(points=…)`, kus mezi nitěmi s `any` a s body, prstenec volený na kus `ring_span_book`, vrstva 1 `build_tables(row_points=…)`, Program 0 `Options(point=…)` jako CHOOSE na písmeno nebo stav slova či úseku. Krok 0 na f66r a f58r, tři síta, nula rozdaného kola."
otazka = "Napíše kolo s bodem niti jako volbou písaře slova f58r a f66r bez výplně (pokrytí ≥ 0,95) tak, aby je čtenář se stejným kolem přečetl jednoznačně? Nese bod text (žvatlání `qokeeody` / `qokeody` jako stopa volby), nebo jen přidá volnost?"
mira = "Tři síta, jeho čtení, nejlepší nastavení na odstavec (to, které napíše nejvíc slov), bez pravidla mezery: pokrytí (slova, která program napíše: `reading.Coverage.paths`, u kusu mezi nitěmi řetěz `spans.chain_paths`); čtení na napsané slovo (různé posloupnosti písmen, které čtenář s klíčem a nastavením dostane: `Coverage.readings`, `spans.chain_readings`), medián a podíl slov s jediným čtením; tvar plantu (latina programem, `sieves.py`: slova knihy, bigramy, `q` na začátku, začátky, konce, žvatlání) proti rukopisu a nule `kllmt`. Vždy s bodem na středu (dnešek) a se třemi body. K tomu po odstavcích, kolik slov napíše jeden bod sám a kolik jen směs bodů ve slově, a f66r ř. 4 slovo po slovu."
nula = "rozdané kolo (`box.wheel.angle_rings.dealt`): položky prstenců 1, 3, 4 rozdané mezi oblouky položek, znaky rovnoměrně v oblouku, bez běhů značek; tytéž programy se stejnými body, týž kód; 10 losů pro všechny programy, pro prstenec volený na kus 30"
kontrola = "brána: s bodem na středu se všechny knihy, tabulky vrstvy 1, světy VM2 a Program 0 shodují bit po bitu s kódem před bodem (`thread_point_gate.py`, 24 z 24 otisků); kulatá cesta: Program 0 přečte plant psaný body na slovo s volbou bodu 0,768 písmen, jen se středem 0,424, zamíchaný 0,556, s bodem jako stavem slova 0,841; plant kusu mezi nitěmi s kopiemi má pravá písmena mezi čteními u 100 % / 90 % slov (`any` × 3 body / q1 × 3 body), rozdané atomy čtenář přečte jen z 0,55 / 0,35 (testy `tests/bruteforcers/test_short_programs_points.py`); známá odpověď s bodem na středu sedí přesně: jeden prstenec r1 0,077 / 0,131, r3 0,108 / 0,174, r4 0,049 / 0,131 (Fableho `any_spans.py`), 10a `any+find3+opposite+thread1+sign` 0,969 / 0,938; prstenec na kus viz Meze"
skript = "scripts/bruteforcers/short_programs/thread_point.py (`known`, `measure`, `null`, `structure`); brána scripts/bruteforcers/short_programs/thread_point_gate.py; komponenty steps.py, spans.py, reading.py, sieves.py, box/wheel/angle_rings.py (dealt), box/wheel/geometry_vm.py, vm2/views.py, vm2/program0.py"
commit = "b049d8cf"
verdikt = "ne"
vysledek = "S bodem niti jako volbou písaře stoupne pokrytí (prstenec volený na kus s `any`, f66r 0,502 → 0,774, f58r 0,517 → 0,724), ale rozdané kolo se stejnými body dožene většinu (30 losů 0,676 ± 0,033 a 0,664 ± 0,029, z 3,0 a 2,1), čtení na slovo přibude (medián 10–11, jediné čtení 4–6 % slov) a bod nedrží přes odstavec. Řádek 4 f66r se při plné volnosti rozpadne na jeden glyf na písmeno (záměna s homofony). Jako pravidlo ne."
fakta = ["I291"]
soubory = ["known_run.txt", "thread_point_run.txt", "null_run.txt", "null_rings_run.txt", "structure_run.txt", "fable_rings_rerun.txt", "gate_before.json", "gate_after.json", "gate_after_middle.json"]
data_v_gitu = true
```

**Operace.** U každého písmena položí písař nit do znaku řady na jeden ze tří bodů: první buňka oblouku znaku, jeho střed, poslední buňka. Bod je volba jako čtvrtina u `any`: kódová kniha má volby čtvrtiny × body, skok do jiné čtvrtiny bod drží. U kusu mezi nitěmi je stav čtenáře kopie niti (písmeno × čtvrtina × bod), kus písmene běží od jeho niti k niti dalšího písmene. Prstenec volený na kus: kus písmene z prstence 1, 3 nebo 4 podle volby písaře (pravidlo `free`), jeden prstenec na slovo (`word`) nebo na odstavec (`section`).

**Pokrytí s nulou** (f66r / f58r; nula rozdané kolo se stejnými body; prstenec na kus 30 losů, ostatní 10):

| program | bod | kolo | rozdané kolo, průměr ± sd | max nuly | z |
|---|---|---|---|---|---|
| prstenec na kus `any`, ocas item | střed | 0,502 / 0,517 | 0,449 ± 0,029 / 0,461 ± 0,024 | 0,526 / 0,515 | 1,8 / 2,3 |
| prstenec na kus `any`, ocas item | tři | 0,774 / 0,724 | 0,676 ± 0,033 / 0,664 ± 0,029 | 0,742 / 0,718 | 3,0 / 2,1 |
| prstenec na kus `any`, ocas one | tři | 0,794 / 0,743 | 0,690 ± 0,033 / 0,673 ± 0,030 | 0,756 / 0,745 | 3,2 / 2,3 |
| `q1+next2+above+thread3+sign` | střed | 0,652 / 0,649 | 0,398 ± 0,078 / 0,390 ± 0,054 | 0,491 / 0,458 | 3,3 / 4,8 |
| `q1+next2+above+thread3+sign` | tři | 0,746 / 0,732 | 0,686 ± 0,058 / 0,693 ± 0,049 | 0,774 / 0,799 | 1,0 / 0,8 |
| `any+find3+opposite+thread1+sign` | tři | 0,976 / 0,962 | 0,819 ± 0,047 / 0,824 ± 0,031 | 0,885 / 0,877 | 3,3 / 4,5 |

Na f58r se třemi body a ocasem one jeden los z 30 kolo dorovná. U pevné čtvrtiny body dají rozdanému kolu víc (0,40 → 0,69) než skutečnému (0,65 → 0,74): je to volnost. Kus z jednoho prstence je 0,05–0,19 a leží u nuly.

**Čtení na napsané slovo** (medián / podíl slov s jediným čtením, f66r; f58r v `thread_point_run.txt`):

| program | střed | tři body |
|---|---|---|
| prstenec na kus `any`, ocas item | 4 / 0,174 | 10 / 0,059 |
| `q1+next2+above+thread3+sign` | 1 / 0,636 | 12 / 0,042 |
| `any+find3+opposite+thread1+sign` | 24 / 0,004 | 24 / 0,011 |

Na f58r má prstenec na kus se třemi body medián 11 (ocas item) a 13 (ocas one), jediné čtení 0,037 a 0,054.

**Tvar plantu** (f66r / f58r; prstenec na kus se třemi body, ocas item):

| | slova knihy | bigramy | začátky | konce | žvatlání |
|---|---|---|---|---|---|
| rukopis | 0,808 / 1,0 | 0,998 / 0,998 | 0,749 / 0,689 | 0,92 / 0,855 | 0,042 / 0,043 |
| nula `kllmt` | 0,038 / 0,061 | 0,679 / 0,674 | 0,288 / 0,29 | 0,319 / 0,32 | 0,003 / 0,003 |
| prstenec na kus, item | 0,597 / 0,618 | 0,905 / 0,902 | 0,339 / 0,358 | 0,696 / 0,702 | 0,102 / 0,108 |
| prstenec na kus, one | 0,636 / 0,634 | 0,733 / 0,726 | 0,351 / 0,306 | 0,339 / 0,353 | 0,435 / 0,458 |

Programy `sign` mají tvar `kllmt` a body ho nemění (slova knihy 0,03–0,08).

**Drží bod přes odstavec?** Prstenec na kus `any`, ocas item, tři body: z napsaných slov (222 / 270) napíše jeden bod sám pod nejlepším nastavením odstavce 112 / 115 / 89 (f66r: začátek / střed / konec) a 144 / 157 / 155 (f58r), jen směs bodů uvnitř slova 59 / 59. Jeden bod pevný na celý odstavec (s vlastním nejlepším nastavením) napíše 147 / 194 slov, tedy 0,512 / 0,520, skoro jako střed sám (0,502 / 0,517). Zisk tedy celý pochází z toho, že bod skáče mezi slovy a uvnitř slova. U q1 je to totéž: 102 / 184 slov napíše jen směs bodů.

**f66r ř. 4** (`qokeeody qokeody qokeody qokar`, prstenec na kus, tři body, nejlepší nastavení odstavce): první cesta píše jeden glyf na písmeno, `qokeeody` = q (místo 51, začátek, r1), o (52, konec, r1), k (53, začátek, r1), e e (r3), o (r4), d (r1), y (r3); `qokeody` totéž bez jednoho `e`; `qokar` celé z r1 po glyfech; cest 140 / 118 / 118 / 140. Pár `qokeeody` / `qokeody` se liší písmenem navíc, ne bodem.

**Meze:** dva výstupy kusu mezi nitěmi (`arc_item`, `arc_one`), nit z řady rovnou na prstenec (`threadK`), tři kódové knihy 10a; body jen tři (krajní buňky a střed oblouku), ne spojitě; čtení počítáno pod nejlepším nastavením odstavce, bez modelu jazyka (čtenář s klíčem); prstenec na kus se měří jen počtem cest (`chain_paths`), čtecí program VM2 pro knihu s více prstenci zatím není; nula rozdaného kola nemá běhy značek, takže výstup `run` v ní je položka. **Rozdíl proti Fableho `any_spans_rings.py`:** dvě různé nitě, mezi kterými na prstenci neleží střed žádného znaku, `span_book` nenapíše (jeden znak opíše jen zdvojené písmeno na téže niti, 6. 11.), Fable opíše jeden znak; s bodem na středu proto prstenec na kus 0,502 / 0,517 proti jeho 0,509 / 0,528 (s jeho pravidlem přesně 0,509 / 0,528, `fable_rings_rerun.txt` je jeho skript nad týmž kódem); jako osa `span_book` teď ne. Výsledky jsou nad čtením s `ch` a `sh` jako znaky kola (T139).

**Soubory:** `known_run.txt` (známá odpověď, bod na středu), `thread_point_run.txt` (tři síta, oba režimy bodu, rukopis a `kllmt`), `null_run.txt` (rozdané kolo, 10 losů, všechny programy), `null_rings_run.txt` (losy 10–29 pro prstenec na kus, pole `values`), `structure_run.txt` (body po odstavcích, f66r ř. 4), `fable_rings_rerun.txt` (Fableho prstenec na kus nad týmž kódem), `gate_before.json`, `gate_after.json`, `gate_after_middle.json` (brána).
