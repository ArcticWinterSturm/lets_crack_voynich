# 2026-10-16 kostra_p1

```toml
jmeno = "kostra_p1"
datum = 2026-10-16
datum_zdroj = "git: commit e807ec09, který přidal nejstarší soubor"
rodina = ""
co = "Kontroly pater kostry v abecedě jednotek (I139)"
otazka = "Floor 1 of the stateful breaker with the skeleton of the wheel (kostra.py): the fingerprints of the mechanism, without a key search. Which configurations of the skeleton write a text whose fingerprints lie as close to the manuscript as the manuscript lies to itself?"
mira = "fingerprints.measure, eight of the ten: seam bits, tall after -y -n vs -l, seam across line end, A drift (e -> a along the line), t drift (k -> t), t by run of a class (I101), colour by paragraph A and e; without `q after -y` (the wheel writes no q) and `t drift inside a class` (the planted cipher cannot have it, fingerprints_report_run.txt). Distance = root mean square of the z over the eight, in units of the reference's spread (|z| = NAN_Z where a text cannot have a fingerprint). Reference the pages of the form (B: hands 2 and 3, A: hand 1; kostra.manuscript, q, pf and rs applied) in GROUPS groups by stride; mean and spread over the groups. Threshold: the manuscript against itself, the la…"
nula = "the same configuration on the shuffled wheel (lamac_sito.shuffled_wheel, same key and settings) and the same branch at k = 0; printed beside, they rule nothing out."
kontrola = "per branch (turn x empty x seam, pf and rs asis): the plant = the branch at a random k0 with one key, enciphered into the GROUPS layouts with fresh plain windows, is the reference; its threshold is the plant against itself. Sound: SOUND_WINDOWS fresh trials of the same configuration, each scored as a candidate (the closest of KEYS new random keys with new page settings), must all lie within the plant's threshold, or the branch and seam rule nothing out. Power (printed): the share of 8 other steps and k = 0 beyond it."
skript = "scripts/archive/kostra_fingerprints.py"
skripty = ["scripts/archive/kostra_fingerprints.py"]
commit = "e807ec09"
verdikt = "platí"
vysledek = "platí. Patro 1 (otisky) prošlo ve všech 13 větvích pro otočení po slově i po písmenu (síla 11 až 12 %, stejná jako ve starém čtení). Patro 2 (rozvinutí na místa kola, míra v2 bez pokuty) prošlo ve 13 ze 13: zasazený text 3,23 až 3,93 bitu na písmeno proti nulám 4,02 až 4,54, síla 100 % (jedna větev 75 %). Patro 3 (latinka na řadě, Viterbi) prošlo v 10 ze 13: zasazený text čte 44 až 57 % písmen správně a bity leží pod všemi nulami; neprošly tři větve (7 %, 33 %, a 44 % nad jednou nulou). Ve starém čtení prošlo patro 3 v 7 až 8 ze 13 (I132). Patro 1 odřízne jen 11 až 12 % špatných kroků (to je ta síla), takže se jako síto vynechává; do fronty jdou za hrubou sílu patro 2 nad všemi konfiguracemi (`--all`, 3 072 úloh, přípona `_sb`) a za ním patro 3 (1 776 úloh, bez tří větví švu, jejichž kontrola neprošla)."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kontroly pater kostry v abecedě jednotek (I139)"
fakta = []
soubory = ["kostra_p1_jobs.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Kontroly pater kostry v abecedě jednotek (I139)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_p1_jobs.txt](kostra_p1_jobs.txt).
