# 2026-10-21 kostra_p2v4

```toml
jmeno = "kostra_p2v4"
datum = 2026-10-21
datum_zdroj = "git: commit 642696ed, který přidal nejstarší soubor"
rodina = ""
co = "Floor 2 of the skeleton as a sieve, measure v4 (RemoteFox 21 Oct 2026: floor 2 only picks the configurations floor 3 reads)."
otazka = "Floor 2 of the skeleton as a sieve, measure v4 (RemoteFox 21 Oct 2026: floor 2 only picks the configurations floor 3 reads). Under which configurations (device x step x seam, turn vword, group 2-4, form B or A) does the manuscript unwind into fewer bits on the true wheel of f57v than on every shuffled wheel?"
mira = "bits per word of the text unwound by kostra.Unwinder (every word split into the pieces the device writes at the setting its place in the line gives it, the seam undone), the pages at the settings align_pages chooses: the description of the text in bits over its words. A cut letter costs -log2 of its candidate items under the item distribution of the text (kostra.item_em), an uncut word the group's mean letters at log2(items) each, a page with a setting of its own log2(settings). Every wheel reads the same words, so what the text itself carries (the seam, the pages, the make of the words) is the same on the true and on the null wheels; nothing is shuffled. Printed besides: coverage, pages on…"
nula = "NULLS shuffled wheels (kostra.shuffled_device, seeds 1..NULLS): every ring's texts shuffled among its arcs, the same text and procedure."
kontrola = "per seam of the job: a plain text (kostra.plain_language) through the true device into the shape of the first CONTROL_PAGES pages of the form, at a random step k0 > 0 of the grid (the k0 of v3's control) and random page settings, with nulls after a piece at share PLANT_NULLS (kostra_unwind.NullChunks: chunks of manuscript words the device cannot cut) and the scribe's errors at PLANT_ERRORS each: a wrong piece (another item's) for a letter, a word left out (written, the wheel turned, then dropped), a slipped turn (one place more or less). Measured on every wheel at every step of the grid as the manuscript is: passed = the true wheel at k0 stands out (below every null wheel and the best step)…"
skript = "scripts/archive/kostra_sieve.py"
skripty = ["scripts/archive/kostra_sieve.py"]
commit = "642696ed"
verdikt = ""
vysledek = "nezapsáno"
zdroj_vysledku = ""
fakta = []
soubory = ["kostra_p2v4_jobs.txt"]
data_v_gitu = true
vyplneno = "auto, výsledek nezapsán"
```

Floor 2 of the skeleton as a sieve, measure v4 (RemoteFox 21 Oct 2026: floor 2 only picks the configurations floor 3 reads).

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu. Výsledek ve FAKTA ani v zápisu pokusu, který by soubory jmenoval, není.

Soubory: [kostra_p2v4_jobs.txt](kostra_p2v4_jobs.txt).
