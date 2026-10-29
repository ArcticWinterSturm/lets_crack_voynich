# Jádro slova jako písmeno nebo slabika

## Myšlenka

Slovo rukopisu má rám (začátek a koncovku) a jádro (vysoký znak a běh `e` mezi nimi). Rám je z velké části klíč, obsah je v jádru. Pak by posloupnost jader měla být jazyk: jedno jádro = jedno písmeno, nebo jedno jádro = slabika 1 až 3 písmen. Kolo k tomu není potřeba.

## Jak

- Z každého slova rukou 2 a 3 se vezme jádro (`word_parts`, volné tvary sloučené).
- Lamač hledá klíč jádro → 0 až 1 písmeno, nebo jádro → 0 až 3 písmena; jedno písmeno smí mít víc jader. Míra jsou bity na písmeno podle trigramů jazyka, za složitý klíč se platí.
- **Nula**: jádra zpřeházená přes celý text (tytéž četnosti, bez pořadí), tři nuly.
- Deset jazyků × písmeno a slabika = 20 běhů.

## Kontrola

Text jazyka napsaný jedno písmeno (slabika) na slovo, jádra přidělená podle četností; lamač musí dát aspoň 0,10 nad nulou a vrátit jádra k písmenům. Prošla v 15 z 20 běhů (zisk +0,20 až +0,69). V pěti (písmeno: střední francouzština, kastilština; slabika: kastilština, střední angličtina, raná nová horní němčina) dala kontrola zisk, ale klíč se k písmenům nevrátil; ty běhy jsou slabé.

## Co vyšlo

Rukopis dává −0,01 až +0,05 bitu nad nulou, v rozpětí nul (0,002 až 0,018) nebo těsně nad ním, pod prahem 0,10. Rozluštěný text má ve slovníku jazyka 3 až 16 % slov.

Verdikt: **slabé, přepočítává se**: jádro z `lines.GLYPHS` a `word_parts` nad EVA ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) ř. 20). V abecedě kola s nulou, která drží rámy, zkouší totéž [rám je stav](ram_stav.md): `cap1` ne.

## Co z toho plyne pro stroj

Jádro samo o sobě není písmeno ani slabika s pevným klíčem. Obsah je nejspíš v jádru jako celku spolu s tím, co nastavuje rám nebo řádek, nebo v jiné jednotce.

## Meze

- Nula drží jen četnosti jader, ne stránku ani šev.
- Klíč je jeden na celý text; jádro, jehož význam se mění se stavem (stránkou, rámem), tím testem neprošlo.

## Soubory a kódy

- Script: `scripts/archive/lamac_jadro.py`.
- Výpisy: `data/lamac_jadro_<jednotka>_<jazyk>_run.txt`.
- FAKTA: I121 v [tabulkách měření](../../FAKTA.md).
- Zápis s tabulkou všech 20 běhů: [jádro slova](../../archiv/EXPERIMENTY_do_2026-10-29.md#jadro-slova-jako-pismeno-nebo-slabika-i121).

Stav: **hotovo** (14. a 15. 10.).
