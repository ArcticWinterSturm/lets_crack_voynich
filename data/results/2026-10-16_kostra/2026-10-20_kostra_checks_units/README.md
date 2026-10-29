# 2026-10-20 kostra_checks_units

```toml
jmeno = "kostra_checks_units"
datum = 2026-10-20
datum_zdroj = "git: commit 7acabcd0, který přidal nejstarší soubor"
rodina = "kostra"
co = "Kontroly pater kostry v abecedě jednotek (I139)"
otazka = "The skeleton of the wheel cipher (RemoteFox, 16 Oct 2026): one module that enciphers a plain text and unwinds a Voynich text for every branch of the skeleton read off the wheel of f57v, the floors 1 to 5 of the stateful breaker build on it (kostra_fingerprints, kostra_unwind, kostra_alphabet, kostra_inscription, kostra_anneal). Everything below is a hypothesis of RemoteFox: it sets the order of the runs, never what is ruled out; only a measurement with a passed control rules out."
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "check(skeleton): a plain text enciphered by the skeleton itself (random key and page settings) must unwind at its true settings with every word parsed and the true items among the candidates; run for every branch by tests/test_kostra.py."
skript = "scripts/archive/kostra.py"
skripty = ["scripts/archive/kostra.py"]
commit = "7acabcd0"
verdikt = "platí"
vysledek = "platí. Patro 1 (otisky) prošlo ve všech 13 větvích pro otočení po slově i po písmenu (síla 11 až 12 %, stejná jako ve starém čtení). Patro 2 (rozvinutí na místa kola, míra v2 bez pokuty) prošlo ve 13 ze 13: zasazený text 3,23 až 3,93 bitu na písmeno proti nulám 4,02 až 4,54, síla 100 % (jedna větev 75 %). Patro 3 (latinka na řadě, Viterbi) prošlo v 10 ze 13: zasazený text čte 44 až 57 % písmen správně a bity leží pod všemi nulami; neprošly tři větve (7 %, 33 %, a 44 % nad jednou nulou). Ve starém čtení prošlo patro 3 v 7 až 8 ze 13 (I132). Patro 1 odřízne jen 11 až 12 % špatných kroků (to je ta síla), takže se jako síto vynechává; do fronty jdou za hrubou sílu patro 2 nad všemi konfiguracemi (`--all`, 3 072 úloh, přípona `_sb`) a za ním patro 3 (1 776 úloh, bez tří větví švu, jejichž kontrola neprošla). · I139: Kontroly pater kostry v abecedě jednotek: patro 1 13 ze 13 větví (síla 11 až 12 %), patro 2 bez pokuty 13 ze 13 (3,23 až 3,93 bitu proti nulám 4,02 až 4,54, síla 100 %), patro 3 10 ze 13 (44 až 57 % písmen) (jedno zařízení, pokrytí plantu 1,0)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kontroly pater kostry v abecedě jednotek (I139); docs/fakta/fakta.toml I139"
fakta = ["I139"]
soubory = ["kostra_checks_units_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Kontroly pater kostry v abecedě jednotek (I139)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_checks_units_run.txt](kostra_checks_units_run.txt).
