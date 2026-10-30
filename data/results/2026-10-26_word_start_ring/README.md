# 2026-10-26 word_start_ring

```toml
jmeno = "word_start_ring"
datum = 2026-10-26
datum_zdroj = "git: commit 12b9edd5, který přidal nejstarší soubor"
rodina = ""
co = "Začátky slov z prstence 1 a zobáčky jako teleporty (I233)"
otazka = "RemoteFox (26 Oct 2026, through the controller): the start of a word (its first half) always comes from ring 1, the rest from elsewhere. It would explain `qo` (the only q of the wheel is `qokar` on ring 1), the density of `ok` (ring 1: 5 of its items of 3 or more glyphs begin with `ok`, ring 3 one, ring 4 none) and three `qo...` in a row (f76r.3) if the pointer on ring 1 stood still or moved little between words; the chain broke after `-d`, so the end of a word may move the pointer."
mira = "(1) for every word of a hand (canon readings with every alternative; words of fewer than 2 units out): its start = its first two units; does it read as the first two units of an item of ring 1, of ring 3, of ring 4 (items of 2 or more units, every reading)? share(ring) = the share of words whose start is an item start of that ring; value = share(ring 1) - share(rings 3 and 4 together). Two readings of q: as a sign (the q dropped before the start is taken) and as a piece (the q kept: only `qokar` can then match a qo- word). (2) for consecutive words of a line whose starts are both item starts of ring 1 (q dropped): the distance in items of ring 1, clockwise, from the first word's item to the…"
nula = "(1) the item starts dealt between the rings at random, the counts held (DRAWS deals): z; beside, the \"starts\" taken from inside the items at a random offset (every ring, the counts held): are the starts of words the starts of items, or any two units of them. (2) the words of every line dealt inside the line."
kontrola = "plant: hand 2 with PLANT_SHARE of its words given the start of a random item of ring 1 (the rest of the word kept); value must be above the dealt rings with z >= 3. Prediction (written before the run) the plant as the control says. (1) ring 1 above rings 3 and 4 in every hand (z >= 3): ring 1 carries `ok`, `ot`, `da`, `sa`, `so` starts, the book's commonest; but the beside row (starts from inside the items) will show the same, so it is ring 1's letters, not its item starts. q as a piece: shares near 0 (only qokar). (2) the distance does not depend on the last unit of the word before (|z| < 2 for every last unit); the share at distance 0 at its null."
skript = "scripts/analysis/kolo/word_start_ring.py"
skripty = ["scripts/analysis/kolo/word_start_ring.py"]
commit = "12b9edd5"
verdikt = "slabé"
vysledek = "slabé, spíš proti. (1) prstenec 1 proti 3+4 −0,06 / −0,05 / −0,10 (z −1,8 / −1,3 / −2,0, `q` jako značka). (2) prstenec 3 je stejně dobrý jako 1: ruka 1 −7,67 proti −7,74 bitu na slovo, ruka 2 −7,41 / −7,28, ruka 3 −7,46 / −7,43. (3) okna za zobáčky z −0,24 až +1,51 proti náhodným oknům. Kontrola neprošla: plant (30 % slov se začátkem položky prstence 1) z 1,21 a 1,37, práh 3."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Začátky slov z prstence 1 a zobáčky jako teleporty (I233)"
fakta = []
soubory = ["word_start_ring_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Začátky slov z prstence 1 a zobáčky jako teleporty (I233)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [word_start_ring_run.txt](word_start_ring_run.txt).
