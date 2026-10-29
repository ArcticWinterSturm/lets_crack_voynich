# 2026-10-17 silent_letters_detector

```toml
jmeno = "silent_letters_detector"
datum = 2026-10-17
datum_zdroj = "git: commit 09353142, který přidal nejstarší soubor"
rodina = ""
co = "Fixed silent letters (RemoteFox, 17 Oct 2026): the scribe drops a fixed small set of letters (say the vowels) before enciphering the rest with the wheel."
otazka = "Fixed silent letters (RemoteFox, 17 Oct 2026): the scribe drops a fixed small set of letters (say the vowels) before enciphering the rest with the wheel. Does our language detector still see such a text as a language?"
mira = "per window: gap = mean null bits - real bits, z = gap / sd of the null draws. Over the windows: mean gap, median z, the 5th percentile of z, and the share of windows the p3 verdict would pass (real below each of 3 null draws by MARGIN 0.05, `p3ok`) and below all NULL_DRAWS draws by MARGIN (`all`, the best of 30 wrong keys or shuffles). Reliable from = the shortest length from which on (to 4000) at least 95 % of windows have z >= 3."
nula = "per window NULL_DRAWS draws of each: `inword` = the same modified window with the letters shuffled inside every word (keeps the letters and the word lengths, loses the order); `subst` = the window under a random permutation of the model's alphabet (what a wrong key gives; floor 3's null of random letter orders on the row). Under (a) the permutation runs over all 17 letters, so it can put vowels back into the text."
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/silent_letters_detector.py"
skripty = ["scripts/archive/analysis/silent_letters_detector.py"]
commit = "09353142"
verdikt = ""
vysledek = "nezapsáno"
zdroj_vysledku = ""
fakta = []
soubory = ["silent_letters_detector_run.txt"]
data_v_gitu = true
vyplneno = "auto, výsledek nezapsán"
```

Fixed silent letters (RemoteFox, 17 Oct 2026): the scribe drops a fixed small set of letters (say the vowels) before enciphering the rest with the wheel.

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu. Výsledek ve FAKTA ani v zápisu pokusu, který by soubory jmenoval, není.

Soubory: [silent_letters_detector_run.txt](silent_letters_detector_run.txt).
