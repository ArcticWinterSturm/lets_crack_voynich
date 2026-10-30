# Homofonní síto

## Myšlenka

[Síto programů](sito.md) šifruje každé písmeno vždy touž položkou kola. Na startovním kruhu se ale texty opakují (`l` stojí 5×, `r`, `s`, `y` 3×), takže písař mohl mít pro jedno písmeno víc položek a střídat je. Kdyby to byla ta šifra, francouzština zašifrovaná s homofony se musí rukopisu podobat víc než bez nich. Volba podle předchozího písmene nebo místa ve slově je zároveň nejmenší šifra se stavem: kolo stojí, ale co se napíše, závisí na tom, co bylo před tím. Otázku položil RemoteFox 16. 10.

## Jak

- Písmeno smí mít 2 (H2) nebo 3 (H3) položky startovního kruhu, vybrané z opakovaných textů kruhu.
- Položka se volí třemi způsoby: dokola (`cycle`), podle předchozího písmene (`prev`), podle místa ve slově (`pos`).
- Programy: 29 298 programů prvního seznamu síta, které vyšly nad nulou; řez 2/3, stará francouzština. To je 6 variant × 29 298 programů.
- Míra, brána a nula jako v sítu: 36 měr rukopisu a podíl slov knihy, nula je tentýž program na kole se zamíchanými texty prstenců.
- Pravidlo předem: varianta vyhrává, když nejlepší zisk měr nebo slov knihy převýší síto bez homofonů na týchž programech a řezu.

## Kontrola

Zasazená šifra s homofony dá 28 až 31 ze 36 měr (bez homofonů 23 v témže běhu). Měří se ale proti vlastní referenci (třetiny zasazeného textu), ne proti rukopisu: kontrola říká, že síto homofonní šifru pozná, ne že by mohla padnout do rozpětí rukopisu. Kontrola na neviděném textu (I127) prošla pro síto jako celek, ne zvlášť pro homofony.

## Co vyšlo

| varianta | nad nulou | nejlepší zisk měr | slova knihy nad nulou |
|---|---|---|---|
| H2 `cycle` | 6 896 z 19 968 | +8 (9 ze 36 proti 1) | +16,8 b. (18,6 % proti 1,8 %) |
| H2 `prev` | 5 900 z 19 187 | +7 (9 ze 36 proti 2) | +17,1 b. (20,2 % proti 3,1 %) |
| H2 `pos` | 5 690 z 18 612 | +8 (10 ze 36 proti 2) | +16,4 b. (22,4 % proti 5,9 %) |
| H3 `cycle` | 6 614 z 20 262 | +7 (7 ze 36 proti 0) | +17,8 b. (20,0 % proti 2,2 %) |
| H3 `prev` | 6 005 z 19 586 | +7 (10 ze 36 proti 3) | +17,8 b. (20,0 % proti 2,2 %) |
| H3 `pos` | 5 782 z 18 790 | +7 (11 ze 36 proti 4) | +21,6 b. (25,4 % proti 3,8 %) |
| bez homofonů, v1, řez 2/3 | 9 499 z 31 853 | +8 (10 ze 36 proti 2) | +26,1 b. (28,2 % proti 2,1 %) |

Žádná varianta síto bez homofonů nepřekoná: měr +7 až +8 proti +8, slova knihy o 4,5 až 9,7 bodu níž. Stav (`prev`, `pos`) nedá víc než prosté střídání (`cycle`).

Verdikt: **ne** pro rodinu „písmeno = jedna z 2 až 3 položek, kolo otočené jen na stránku a řádek“.

## Co z toho plyne pro stroj

Homofony na startovním kruhu ani nejmenší stav (volba podle předchozího písmene nebo místa ve slově) z francouzštiny text tvaru rukopisu nevyrobí. Chybějící tvar rukopisu tedy nedělá to, že by kolo mělo pro písmeno jen jednu položku; další krok je kolo, které se během psaní otáčí ([síto se stavem](sito_stavove.md)).

## Meze

- Jen řez 2/3, jen stará francouzština, jen programy prvního seznamu nad nulou.
- Homofony jen pro písmena, jejichž text se na startovním kruhu opakuje.
- U 5 773 až 6 324 programů na variantu neprojde branou vlastní nula; ty jsou bez verdiktu.
- 36 měr měří tvar textu, ne mechanismus (I128).

## Soubory a kódy

- Script: `scripts/archive/lamac_sito.py` (`--homophones`, `--choose`, `--tag`), seznam programů `data/wheel_programs_list_v1_nad_nulou.jsonl`.
- Výpisy: `data/pool/lamac_sito_*of30_ofr_c23_h*_run.txt`.
- FAKTA: I124 v [tabulkách měření](../../FAKTA.md).
- Zápis: [homofonní síto](../../archiv/EXPERIMENTY_do_2026-10-29.md#homofonni-sito-i124).

Stav: **hotovo** (16. 10.).
