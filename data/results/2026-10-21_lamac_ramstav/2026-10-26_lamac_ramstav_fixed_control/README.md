# 2026-10-26 lamac_ramstav_fixed_control

```toml
jmeno = "lamac_ramstav_fixed_control"
datum = 2026-10-26
datum_zdroj = "git: commit 8b7debc5, který přidal nejstarší soubor"
rodina = "lamac_ramstav"
co = "Rám je stav, jádro čte klíč otočený po třídě rámu (I191)"
otazka = "Is the sequence of the cores of the words (word order, lines whole) a language under a fixed key?"
mira = "nezapsáno"
nula = "the cores shuffled only among the words of one hand with the same front frame and the same place in the line (--place-cap: places past it are one place): the frames, the seam, the place in the line, the pages, the empty cores and the count of every core type (and of every class x core) stay. The run prints the share of cores the shuffle moves and asserts that the counts stay."
kontrola = "(--check) the real lines of the sample, their frames real, the cores replaced: a held-out plain text of the language, one letter a word with a core, through a fixed key letter -> core (the commonest cores of the manuscript, a random assignment), a share F of those words filler (a core drawn from the manuscript's cores, no letter), 4 % of the written cores wrong (another core of the key), 2 % of the letters left out (the scribe skips a word); the empty cores stay empty and carry nothing. F = 0.3 and 0.5, and the manuscript with its cores shuffled once as the null shuffles them (gain must be ~0). The breaker must give a gain clearly above 0 and at least ~12 of the 16 commonest letters back."
skript = "scripts/archive/lamac_ramstav.py"
skripty = ["scripts/archive/lamac_ramstav.py"]
commit = "8b7debc5"
verdikt = "ne"
vysledek = "ne do 60 % slov výplně, nad tím je test slepý. Kontrola: shift po řadě čte zasazený text do 60 % slov výplně, se zamíchaným pořadím buněk přečte 1 ze 16 písmen (pořadí nese); prstenec 3 a mřížka na hraně. Rukopis je ve všech 29 bězích (ruce 1 až 3, ruce 2+3 v 9 jazycích, pět stránek, stránky zvlášť) v nule. Pevný klíč bez posunu (cap1 v téže kostře): nalezený klíč čte zasazený text do 50 % slov výplně (13 ze 16, 88 % písmen, +0,215 nad nulami s rozptylem 0,014), při 70 % ne. · I191: Rám je stav, jádro čte jeden klíč otočený po třídě předního rámu (`lamac_ramstav` shift: jeden klíč + 17 posunů, buňky po řadě / prstenci 3 / mřížce znak × počet `e`): rukopis nic nečte do 60 % slov výplně, nad tím je test slepý (kontrola: shift po řadě čte zasazený text do 60 % slov výplně, zamíchané pořadí buněk 1 ze 16 písmen (pořadí nese); prstenec 3 a mřížka na hraně; rukopis ve všech 29 bězích (ruce 1 až 3, ruce 2+3 v 9 jazycích, pět stránek, stránky zvlášť) v nule; cap1 v téže kostře: nalezený klíč čte zasazený text do 50 % slov výplně (13 ze 16, 88 % písmen, +0,215 nad nulami s rozptylem 0,014), 70 % ne)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rám je stav, jádro čte klíč otočený po třídě rámu (I191); docs/fakta/fakta.toml I191"
fakta = ["I191"]
soubory = ["lamac_ramstav_fixed_control_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Rám je stav, jádro čte klíč otočený po třídě rámu (I191)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [lamac_ramstav_fixed_control_run.txt](lamac_ramstav_fixed_control_run.txt).
