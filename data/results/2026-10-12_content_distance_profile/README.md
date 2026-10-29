# 2026-10-12 content_distance_profile

```toml
jmeno = "content_distance_profile"
datum = 2026-10-12
datum_zdroj = "git: commit 56a5f629, který přidal nejstarší soubor"
rodina = ""
co = "Má obsah slov v pořadí po řádku stavbu, bez jazyka?"
otazka = "The order found in the core of the word along the line (content_sequence_mi: the core as a number, loops x count of e, keeps 0.04 bits between neighbours beyond the seam and the drift): is it a chain from word to word, or a state that holds for several words, or the line as a whole? (RemoteFox, 12 Oct 2026 evening.)"
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/content_distance_profile.py"
skripty = ["scripts/archive/analysis/content_distance_profile.py"]
commit = "56a5f629"
verdikt = "ano, malá a robustní"
vysledek = "ano, malá a robustní. Nad nulou držící šev i místo, vzdálenost 1, ruky 1/2/3: smyčky × počet `e` 0,042/0,038/0,050 bitu (z +12/+10/+17), koncovka 0,029/0,051/0,038, jádro 0,030/0,047/0,046. Vazba plocho do čtyř slov v ruce 1, dvě slova a pak nic v rukách 2 a 3."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Má obsah slov v pořadí po řádku stavbu, bez jazyka?"
fakta = []
soubory = ["content_distance_profile_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Má obsah slov v pořadí po řádku stavbu, bez jazyka?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [content_distance_profile_run.txt](content_distance_profile_run.txt).
