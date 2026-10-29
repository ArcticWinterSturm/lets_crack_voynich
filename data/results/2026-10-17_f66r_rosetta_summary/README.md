# 2026-10-17 f66r_rosetta_summary

```toml
jmeno = "f66r_rosetta_summary"
datum = 2026-10-17
datum_zdroj = "git: commit 8ac098a7, který přidal nejstarší soubor"
rodina = ""
co = "Stateful Wheel na f66r (I129)"
otazka = "Over the whole space (rings 2 and 4, cut 2/3, every program, every turning rule, every start), does any configuration encipher the Latin `u en mue clef` into the inscription `otcheodaiin chty ykeeschem` (or `ykeischem`), merged or by words, and does the manuscript compose more often than the nulls?"
mira = "configurations that compose the target (`configs`), summed over the shards, against `configs_tried`; per ring x target x mode (merged / words)."
nula = "the same programs on three shuffled wheels (`shuffled wheel N <target>`) and the real wheel against five random manuscript targets (`random target N`); the verdict is the manuscript count against theirs."
kontrola = "the shards carry no control; the planted configuration (`plant` in f66r_stateful_wheel_run.txt) is the control of this code. A shard that carries one (record label with `plant`) is counted here."
skript = "scripts/archive/f66r_rosetta_summary.py"
skripty = ["scripts/archive/f66r_rosetta_summary.py"]
commit = "8ac098a7"
verdikt = "rosetta ne / s výhradou"
vysledek = "Rosetta ne. Plný běh (715 kusů ze 715: kruh 2 625, kruh 4 90; řez 2/3): 0 skládajících konfigurací rukopisu ze 3 881 740 016 zkoušených slitě a 7 309 770 160 po slovech (na každý cíl `ykeeschem` / `ykeischem` 1 940 870 008 / 3 654 885 080), zamíchaná kola 0 z 11 645 220 048 / 21 929 310 480, náhodné cíle 0 z 9 704 350 040 / 18 274 425 400. Rosetta: kontrola našla zasazenou konfiguraci (`k2 below whole`, `char+17`, start 5) mezi 89 skládajícími; vzorek každý 2000. program (slitě, kruh 2: 544 544 konfigurací na cíl, kruh 4: 434 588) 0 zásahů na rukopisu, zamíchaných kolech i náhodných cílech; polovina po slovech nedoběhla. Parallel Line: kontrola prošla, vzorek (44 dvojic program × pravidlo) 0 párů na rukopisu, 0 na nule. Page Key: jazykový soudce kontrolou neprošel (zasazený klíč nenajde: 5,95 bitu na písmeno proti 3,06 otevřeného textu, 9 písmen správně ze 120). · I129: Stateful Wheel na f66r Rosetta ne: 370 678 programů (kruh 2 i 4, cesty do 5 tahů) × 77 / 145 pravidel otáčení × 68 startů; Rosetta (`u en mue clef` → `ykeeschem` / `ykeischem`) plný běh 715/715 kusů: rukopis 0 z 3 881 740 016 slitě / 0 z 7 309 770 160 po slovech, zamíchaná kola 0 / 0, náhodné cíle 0 / 0; Parallel Line (13 párů řádků) vzorek 0 / 0; Page Key bez prošlé kontroly (Rosetta: kontrola našla zasazenou konfiguraci (běh `plant`); Parallel Line: kontrola prošla; jazykový soudce Page Key zasazený klíč nenajde (5,95 bitu proti 3,06))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Stateful Wheel na f66r (I129); docs/fakta/fakta.toml I129"
fakta = ["I129"]
soubory = ["f66r_rosetta_summary_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Stateful Wheel na f66r (I129)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [f66r_rosetta_summary_run.txt](f66r_rosetta_summary_run.txt).
