# 2026-10-19 wheel_ring3_parts_old_reading

```toml
jmeno = "wheel_ring3_parts_old_reading"
datum = 2026-10-19
datum_zdroj = "git: commit e3111cad, který přidal nejstarší soubor"
rodina = ""
co = "Co nese stopa prstence 3 v bráně částí slov (I138)"
otazka = "1. Which parts (starts, cores, endings; word_parts.split) make the excess, written by which items of ring 3 (index on the ring, text), and is it a few items or spread over the ring? 2. Does it hold under a second null, in both halves of the pages, in all five forms of the corpus? 3. Are the parts ring 3 covers the parts of the seam (ending of a word -> start of the next, I90)? Prediction (written before the first run) The excess is three to five one-glyph items, the I90 marks `k`, `sh` (= `ch`), `y`, `l`, `o`, `d`, plus the item `aiin`: they give the cores `k`, `ch` and the endings `y`, `l`, `ain` that dominate the tokens. The I137 null loses them because it deals the glyphs of ring 3's lon…"
mira = "word coverage as in I137 (wheel_part_gate.word_coverage): the share of tokens whose every non-empty part is the text of an item of ring 3 (level canon) or of an item or two neighbouring items (level pair). Excess = coverage minus the null mean, z in null standard deviations. Contribution of a part p: the tokens lost when p is taken out of the inventory (words otherwise covered that have p as a part), minus the same loss averaged over the null inventories, as a share of all tokens. Contributions do not add up to the excess exactly (a word needs all its parts); the sum is printed beside it. Knock-out of an item: coverage with the item (and the pairs touching it) left out."
nula = "1. I137: the glyph units of ring 3 pooled, shuffled, dealt back with the item lengths (wheel_part_gate.shuffled_rings), NULLS draws. 2. Ring 3 replaced item by item by items of rings 1, 2, 4 of the same length in glyph units (drawn without replacement inside a draw; when a length runs out, the nearest length), NULLS draws: asks whether ring 3 is special or any wheel items of its lengths would do. Added after the first run (null 2 came out far below the real ring, against the prediction): every ring under both nulls, null 2 drawn from the other three rings, to see whether ring 3 is the only one above them. Halves: the pages of the form in their order, alternately into two halves (held out fr…"
kontrola = "a planted ring: ring 3 with its one-unit items replaced by the commonest parts of form B (as many as there are one-unit items). It must stand above both nulls in both halves; that shows the nulls and the halves can see a ring that really carries parts of the book."
skript = "scripts/archive/analysis/wheel_ring3_parts.py"
skripty = ["scripts/archive/analysis/wheel_ring3_parts.py"]
commit = "e3111cad"
verdikt = "zčásti"
vysledek = "zčásti. Stopa drží, ale je triviální: dělá ji osm jednoznakových položek, sedm značek I90 (`l` 7, `d` 5, `y` 14, `o` 4 a 8, `s` 13, `k` 16, `sh` 22) a položka `aiin` 27; příspěvky (opatrný přepis, kanon, A / B) `ain` +0,062 / +0,059, `y` +0,044 / +0,020, `l` +0,023 / +0,064, `o` +0,028 / +0,042, `d` +0,040 / +0,011, `s`, `ch`, `k` +0,009 až +0,020, dvojicí `ol` (položky 8 + 7) +0,065 / +0,015; 90 % přebytku v 6 až 8 částech, vyřazení `aiin` srazí z na 0,1 / −0,1, dlouhá slova prstence (19 položek) nenesou nic (každé ≤ 0,002). Nula 1: A z 1,8 až 2,6, B 1,2 až 1,4 ve všech pěti podobách i v obou půlkách (půlky se liší o ≤ 0,1); nula 2: A z 4,5 až 7,2, B 2,5 až 4,2 (předpověď „padne“ nevyšla, prstenec 1 z 0,7 až 1,7, prstenec 4 z 1,2 až 2,2), syrové pokrytí ale má prstenec 4 vyšší (0,290 / 0,348 proti 0,277 / 0,264). Kontrola: zasazený prstenec v A jen z 2,2 až 2,9 nad nulou 1 (nula 1 je široká), v B 4,0 až 6,5. Šev: ne, buňky (koncovka → začátek), které prstenec 3 pokrývá, nesou A 0,263 informace švu při 0,477 dvojic (z −1,3), B 0,549 při 0,411 (z 0,6); nejsilnější buňky švu (`edy`, `eedy`, `ey`, `y` → `qo`) nepokrývá, `qo` na prstenci není."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Co nese stopa prstence 3 v bráně částí slov (I138)"
fakta = []
soubory = ["wheel_ring3_parts_old_reading_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Co nese stopa prstence 3 v bráně částí slov (I138)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_ring3_parts_old_reading_run.txt](wheel_ring3_parts_old_reading_run.txt).
