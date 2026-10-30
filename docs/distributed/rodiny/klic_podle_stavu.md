# Klíč podle stavu

## Myšlenka

Slovo rukopisu nese stav (třídu slova, místo v řádku, šev od slova před). Kdyby každý stav měl vlastní jednoduchý klíč, glyf → písmeno, rozluštit by se dal stav po stavu jako „sudoku“: v každém políčku jiná záměna, dohromady jazyk. Kolo k tomu není potřeba; stav by mohl být právě to, co kolo nastavuje.

## Jak

- Text: 250 řádků rukou 2 a 3. Lamač hledá žíháním klíč zvlášť pro každý stav a měří bity na písmeno podle trigramů jazyka; za složitý klíč se platí.
- Stavy: třída slova × půlka nebo čtvrtina řádku × znak před (64 nebo 144 stavů); místo ve slově (248 tabulek); stav = stránka (12 celých stránek); klíč jiný v každém stavu. Glyf dává 0 až 3 písmena (lamač `lamac.py`), v první verzi přesně jedno písmeno s lavicí čtenou jako `e e` (`state_sudoku_fast.py`).
- Zvlášť: slovo = písmeno (7 000 druhů slov, každé jedno písmeno).
- **Nuly**: nejdřív stavy zamíchané volně; pak nula, která míchá stavy jen uvnitř třídy slova (nebo třídy × části slova). Ta druhá je ta správná: drží, co stav o slově prozrazuje už svým obsahem.

## Kontrola

Text jazyka zašifrovaný klíčem po stavech (základní klíč a 40 % políček jinak); lamač ho musí najít naslepo.

- Sudoku po stavech: prošla na bity v 7 ze 7 (zisk +0,26 až +1,50); kolik políček klíče se vrátilo, se neměřilo.
- Klíč po stavech: zisk +0,21 až +0,33, písmen správně 20 až 49 % (64 stavů), 18 až 28 % (144), stránka 35 až 59 %, místo ve slově 17 až 18 %.
- Homofony (`--cap 6`) kontrolu nevrátí (8 až 23 % písmen), ty jsou bez verdiktu.
- Slovo = písmeno: stará francouzština 79 % písmen, latina 1 % písmen při bitech v pořádku.

## Co vyšlo

| varianta | nad volnou nulou | nad nulou držící třídu |
|---|---|---|
| 64 stavů (ofr / latin / mhg) | +0,14 / +0,16 / +0,19 | −0,03 / +0,03 / +0,07 |
| 144 stavů | +0,20 / +0,14 / +0,19 | +0,06 / +0,06 / +0,05 |
| stav = stránka (12 stránek) | +0,05 / +0,02 / +0,02 | |
| místo ve slově (ofr / latin / oldczech) | | −0,02 / +0,03 / +0,02 (nula třída × část slova) |
| klíč jiný v každém stavu (ofr / mhg) | +0,16 / +0,19 | +0,01 / +0,01 |
| slovo = písmeno (latin / ofr), nula zpřeházená slova | +0,05 / +0,03 | |

Rozpětí nul do 0,08. Sudoku po stavech s lavicí `e e` dalo nad náhodnými stavy +0,06 až +0,13 bitu v pěti jazycích, s místem ve slově latina +0,15 a stará francouzština +0,24; slovník 0,22 až 0,52 sbíral odpad z krátkých slov (`sssiii`, `iiii`). Dřívější +0,33 u místa ve slově byla chyba nuly (míchala tabulku začátku s koncovkou).

Verdikt: **slabé, přepočítává se**: lavice a `ee` jako znaky, bez prohození dvou písmen ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) ř. 19). Zisk nad volnou nulou zmizí, jakmile nula míchá stavy jen uvnitř třídy slova: tabulka po stavech vyhrávala jen tím, že si přizpůsobila písmena znakům častým ve svém stavu.

## Co z toho plyne pro stroj

Stav slova (třída, část řádku, znak před, místo ve slově, stránka) není přepínač mezi jednoduchými záměnami glyf → písmeno. Ani slovo jako celek není písmeno. Obsah je buď ve větší jednotce, nebo ho stav mění jinak než výměnou tabulky.

## Meze

- 250 řádků; přesný klíč z tří až osmi výskytů na políčko nejde, kontrola proto vrací jen část písmen.
- Sudoku po stavech: nula z jednoho zamíchání, lavice čtená `e e` je alternativa, ne hlavní čtení.
- Homofony bez verdiktu (kontrola neprošla).

## Soubory a kódy

- Scripty: `scripts/archive/state_sudoku_fast.py`, `scripts/archive/lamac.py`, `scripts/archive/lamac_slovo.py`.
- Výpisy: `data/state_sudoku_fast_ee_*_run.txt`, `data/pool/lamac_states*_run.txt`, `data/pool/lamac_position_*_nullclasspart_*_run.txt`, `data/pool/lamac_slovo_*_run.txt`, `data/pool/lamac_page_*_run.txt`.
- FAKTA: I113, I115, I117 v [tabulkách měření](../../FAKTA.md).
- Zápisy: [sudoku po stavech](../../archiv/EXPERIMENTY_do_2026-10-29.md#sudoku-po-stavech-volny-klic-glyf-pismeno-pro-kazdy-stav-lavice-ctena-e-e), [klíč po stavech proti nule držící třídu](../../archiv/EXPERIMENTY_do_2026-10-29.md#lamac-znak-0-az-3-pismena-klic-po-stavech-proti-nule-drzici-tridu-slova), [místo ve slově, stránka, slovo = písmeno](../../archiv/EXPERIMENTY_do_2026-10-29.md#misto-ve-slove-volny-klic-po-stavech-stranka-a-slovo-pismeno-proti-spravnym-nulam), tabulka na [stránce lamače](../../archiv/remotefox_bruteforcer_2026-10-18.md#co-vyslo-i115).

Stav: **hotovo** (13. 10.).
