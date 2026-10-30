# 2026-10-21 lamac_ramstav_cap1_castilian

```toml
jmeno = "lamac_ramstav_cap1_castilian"
datum = 2026-10-21
datum_zdroj = "git: commit 9f5c08bd, který přidal nejstarší soubor"
rodina = "lamac_ramstav"
co = "Rám je stav, jádro je obsah, cap1 (I149)"
otazka = "Is the sequence of the cores of the words (word order, lines whole) a language under a fixed key?"
mira = "nezapsáno"
nula = "the cores shuffled only among the words of one hand with the same front frame and the same place in the line (--place-cap: places past it are one place): the frames, the seam, the place in the line, the pages, the empty cores and the count of every core type (and of every class x core) stay. The run prints the share of cores the shuffle moves and asserts that the counts stay."
kontrola = "(--check) the real lines of the sample, their frames real, the cores replaced: a held-out plain text of the language, one letter a word with a core, through a fixed key letter -> core (the commonest cores of the manuscript, a random assignment), a share F of those words filler (a core drawn from the manuscript's cores, no letter), 4 % of the written cores wrong (another core of the key), 2 % of the letters left out (the scribe skips a word); the empty cores stay empty and carry nothing. F = 0.3 and 0.5, and the manuscript with its cores shuffled once as the null shuffles them (gain must be ~0). The breaker must give a gain clearly above 0 and at least ~12 of the 16 commonest letters back."
skript = "scripts/archive/lamac_ramstav.py"
skripty = ["scripts/archive/lamac_ramstav.py"]
commit = "9f5c08bd"
verdikt = "ne / platí"
vysledek = "ne. Kontrola najde zasazený klíč při 30 % výplně v 8 z 8 jazyků, při 50 % v 5 z 8, zamíchaný text nic. Rukopis: zisk −0,019 až +0,011 při rozpětí nul 0,003 až 0,011, všech 9 jazyků v rozpětí nul. · I149: Rám je stav, jádro je obsah (lamač jádro → písmeno v abecedě kola, varianta `cap1`): ne v 9 jazycích (kontrola: zasazený klíč při 30 % výplně 8 z 8 jazyků, při 50 % 5 z 8, zamíchaný text 0; rukopis zisk −0,019 až +0,011 při rozpětí nul 0,003 až 0,011, ve všech 9 jazycích v rozpětí nul)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rám je stav, jádro je obsah, cap1 (I149); docs/fakta/fakta.toml I149"
fakta = ["I149"]
soubory = ["lamac_ramstav_cap1_castilian_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Rám je stav, jádro je obsah, cap1 (I149)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [lamac_ramstav_cap1_castilian_run.txt](lamac_ramstav_cap1_castilian_run.txt).
