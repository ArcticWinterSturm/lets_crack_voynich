# 2026-11-14 paragraph_start

```toml
jmeno = "paragraph_start"
datum = 2026-11-14
co = "První řádek odstavce proti kolu: skládá se z celých slov kola a drobí se text až potom (RemoteFox 14. 11.), nebo ne? A výpis všech lavic s okolím."
otazka = "Jsou slova u začátku odstavce z kola složená z míň, větších kusů než slova dál?"
mira = "Na slovo (box.wheel.envelope, výstupní prstence 1, 3, 4): nejmenší počet kusů kola, ze kterých jde složit, na znak; slovo z jednoho kusu; slovo jako celá položka; slovo, které nese celou položku (3+ znaky) a nejvýš dva znaky navíc (`f` čteno jako `p`); slovo s úsekem 3+ znaků, který má na kole jediné místo. Podle řádku odstavce a podle pořadí slova od jeho začátku."
nula = "Tolik řádků každé stránky, kolik má odstavců, vylosovaných jako první řádky (2 000 losů): rozdíl první řádky minus ostatní proti losům. Slova řádku zůstávají spolu."
kontrola = "tests/analysis/test_paragraph_start.py; zasazený text ne (počty nad textem proti losům jeho vlastních řádků)"
skript = "scripts/analysis/kolo/paragraph_start.py"
commit = "viz git log"
verdikt = "ne, obráceně: první řádek odstavce je vůči kolu nejdrobnější; celá slova kola na něm nepřevažují ani s vloženým znakem"
vysledek = "První řádky berou o 0,042 kusu na znak víc než ostatní řádky (losy −0,003 ± 0,012, z +3,7, 0 z 2 000 losů tak daleko), v 17 odstavcích z 20. Slov z jednoho kusu 13 % proti 18 až 27 % (z −2,5), celých položek 6 % proti 9 až 14 % (z −2,3). Položka + nejvýš dva znaky navíc 21 % proti 24 až 27 % (z −1,6, od losů se neliší). Lavic je 53; `cph`/`cfh` stojí na prvním řádku odstavce 9× z 15, `ckh`/`cth` 1× z 38; co ve slově následuje po lavici, nezávisí na tom, je-li v ní `k`, nebo `t`."
fakta = ["I321"]
soubory = ["paragraph_start_run.txt", "paragraph_start_benches_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 14. 11. 2026)"
```

**Otázka.** RemoteFox 14. 11. 2026 (~01:45, chat agentky kola): „mozna zobacky ze zacatku ukazuji na cely slova? a teprve po par krocich vznikne nejaka fragmentace?“ S kresbou to sedí: v nakreslené poloze míří zobáček prstence 4 (305 až 309°) na začátek `daiin` prstence 3 (305,6°), na mezeru před začátkem prstence 1 a na první `o` řady, takže kus uříznutý tam je celá položka. Vedle toho věta agentky kola z téže noci, že první řádky odstavců f66r „jdou po úseku prstence“ (f66r.50 po `daiin otey ofchey`): viděná ve třech řádcích, tady změřená přes všechny.

**Verdikt: ne, obráceně.** První řádek odstavce je z kola složený nejdrobněji a celá slova kola přibývají až od druhého řádku. Věta agentky kola o prvních řádcích neplatí: sedí pro první tři slova f66r.50 (`daiin` + `p`, `otey` + `e d`, `ofchey` + `d`), ne pro první řádky.

**Čísla** (`paragraph_start_run.txt`; jeho čtyři stránky f66r, f58r, f49v, f85r1, 1 137 slov, 20 odstavců):

| řádek odstavce | slov | kusů na znak | slovo z jednoho kusu | celá položka | položka | + 1 znak | + 2 znaky | úsek s jediným místem |
|---|---|---|---|---|---|---|---|---|
| první | 188 | 0,508 | 0,13 | 0,06 | 0,04 | 0,07 | 0,10 | 0,38 |
| druhý | 198 | 0,460 | 0,27 | 0,14 | 0,10 | 0,09 | 0,07 | 0,42 |
| třetí | 161 | 0,472 | 0,18 | 0,09 | 0,06 | 0,12 | 0,10 | 0,41 |
| 4. až 6. | 296 | 0,465 | 0,24 | 0,14 | 0,08 | 0,06 | 0,13 | 0,43 |
| další | 294 | 0,466 | 0,20 | 0,13 | 0,09 | 0,05 | 0,10 | 0,41 |

Bez slov s `p` nebo `f` má první řádek 0,505 kusu na znak (ostatní 0,458 až 0,472). Není to drobení krok za krokem: slova 1 až 9 od začátku odstavce mají 0,505 až 0,531 kusu na znak, od desátého 0,455 až 0,477; je to schod na konci prvního řádku.

První řádky minus ostatní řádky proti 2 000 losům (tolik vylosovaných řádků stránky, kolik má odstavců):

| míra | text | losy | ± | z | losů stejně daleko |
|---|---|---|---|---|---|
| kusů na znak | +0,042 | −0,003 | 0,012 | +3,74 | 0 |
| slovo z jednoho kusu | −0,089 | +0,001 | 0,037 | −2,45 | 31 |
| celá položka | −0,067 | −0,009 | 0,026 | −2,27 | 45 |
| položka a nejvýš dva znaky navíc | −0,048 | +0,011 | 0,036 | −1,63 | 210 |
| úsek s jediným místem na kole | −0,034 | +0,003 | 0,042 | −0,89 | 785 |

První řádek bere víc kusů na znak než zbytek svého odstavce v 17 odstavcích z 20.

**Na slovech.** f66r.50: `pdaiin` = `p` + `daiin`, `oteedy` = `otee` + `dy`, `opchedy` = `op` + `ched` + `y`, `chap` = `ch` + `a` + `p`, `chefchy` = `ch` + `efch` + `y`, `ypches` = `y` + `pch` + `es`, `cholpchd` = `cho` + `l` + `pch` + `d`. f58r.1: `cholfy` = `cho` + `l` + `f` + `y`, `shofchy` = `sh` + `ofch` + `y`, `chofchol` = `ch` + `ofch` + `ol`. f85r1.26: `qopchedy` = `q` + `op` + `ched` + `y`, `opchdy` = `o` + `pch` + `dy`, `qofchdy` = `q` + `ofch` + `dy`. Celý výpis prvních řádků slovo po slově (kusy a položka se znaky navíc) je na konci `paragraph_start_run.txt`.

**Lavice** (`paragraph_start_benches_run.txt`; 53 na čtyřech stránkách: `ckh` 15, `cth` 23, `cph` 12, `cfh` 3; výpis každé s tím, co stojí před ní a za ní ve slově a v řádku). RemoteFox 14. 11. 2026: „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“.

Nové to není, je to totéž na jeho čtyřech stránkách v dnešním čtení (`ch` a `sh` znaky kola, lavice jeden znak): I215 (vysoký znak v lavici se chová jako vysoký znak s `e` za sebou, za lavicí chybí rodina `a` a `q`), I217 a I251 (u lavice kolo neskočí o čtvrtinu: „další kvadrant“ ani „přenastavení“ ne nad nakresleným kolem a obálkou), I241 (lavice nestojí na přepnutí prstence častěji než nula), I252 (lavice přerušuje běh jednotek) stojí od 26. 10. a 1. 11. nad celou knihou v ZL a ve čtení `ch` = `ee`.

- Před lavicí ve slově stojí `ch` 16×, `sh` 7×, `qo` 6×, nic 13×, zbytek jsou `ch`/`sh` s `e` nebo `o`. Za ní skoro vždy konec slova: `y` 18×, `ey` 8×, `dy` 7×, `edy` 6×, `ol` 4×.
- `k` proti `t` v lavici nemění, co ve slově následuje: po `ckh` je `y` v 7 z 15, po `cth` v 10 z 23; `dy` 2 a 3, `ey` 2 a 3.
- `cph`/`cfh` stojí na prvním řádku odstavce 9× z 15, `ckh`/`cth` 1× z 38 (na prvním řádku odstavce stojí 16,5 % slov). Vysoký znak v lavici se řídí stejným zákonem jako holý (`p`/`f` nese celý první řádek odstavce).
- Dvě lavice v jednom řádku má 11 řádků ze 134 (při rovnoměrném rozhození asi 8), smíšené `k` a `t` 5 ze 7: nic zvláštního.

**Čtení agentky kola (hypotéza, RemoteFox ji nepotvrdil).** Vysoký znak je v lavici tentýž znak jako mimo ni a zbytek slova na něm nezávisí; lavice je příznak navíc na kroku s vysokým znakem, a co říká, může být vidět až na tom, co se píše potom (zkouška: `data/results/2026-11-14_dial_quarters/`). První řádek odstavce je jiný režim: vysoký znak tam bere místo 9 řady (`p`/`f`, osa čtvrtiny) místo 7 a 11 (`k`, `t`) a slova jsou vůči kolu nejdrobnější.

**Meze.** Čtyři stránky, 20 odstavců (z toho dva „odstavce“ f66r jsou předěly sloupce bez `p` na začátku). „Kusy“ jsou přesné kusy výstupních prstenců: slovo kola s vloženým znakem míra počítá jako řezané, proto vedle ní sloupce „položka a znaky navíc“. Kolo se chová jako vzorek slov knihy (I295), takže „míň celých položek“ může říkat jen, že první řádky mají jiný slovník; že ho mají, je známé. Výpis lavic nemá nulu.

**Příkazy** (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/paragraph_start.py run --show > results/2026-11-14_paragraph_start/paragraph_start_run.txt`; `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/paragraph_start.py benches > results/2026-11-14_paragraph_start/paragraph_start_benches_run.txt`.
