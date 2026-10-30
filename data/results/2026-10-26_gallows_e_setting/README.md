# 2026-10-26 gallows_e_setting

```toml
jmeno = "gallows_e_setting"
datum = 2026-10-26
datum_zdroj = "git: commit 8ef06b16, který přidal nejstarší soubor"
rodina = ""
co = "Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)"
otazka = "Is the number of e at the gallows a setting (held between words for a line or a page, the same word another core) or part of the page's vocabulary? A setting changes per line or per page and holds between words; content does not."
mira = "P(the same value) over pairs of words with a high sign: (a) next to each other in a line, (a2) the same line two or more words apart, (b) the same page, different lines, (c) the same hand, different pages (exact pair counts). Line excess = (a)/(b), at a distance (a2)/(b); page excess = (b)/(c). Added after the test run (see the changes of the tool): (b1) neighbouring lines of the page, (bp) the same paragraph in other lines; the line against its neighbour line (a2)/(b1), the drift of the page (b1)/(b), the paragraph (bp)/(b). Every ratio also over pairs of different words only (P(same feature, another word))."
nula = "line: the words dealt anew inside their page (NULL_DRAWS draws): the line goes, the page stays; the line excess is reported as real / null mean and z. page: the words dealt across the hand (NULL_DRAWS draws). Inner: the same with the first and the last word of every line left out (the place in the line)."
kontrola = "Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (as plant W of core_vocabulary: the seam start by rule phi 0.5, local errors) on the lines and pages of hand 2; in a share of the words with a high sign the e of the core replaced by a number drawn from the hands' pooled numbers of e in the core, set (i) per line, (ii) per page, (iii) per word; the e stand after the first high unit (the cut gives back exactly the number set). Shares SHARES; the pass rules on the first. Added after the test run: (iv) per paragraph (it must give (bp)/(b) and leave (a2)/(b1) at 1); (v) content: the number fixed per word type (the word without the e of its core), in…"
skript = "scripts/analysis/stranka/gallows_e_setting.py"
skripty = ["scripts/analysis/stranka/gallows_e_setting.py"]
commit = "8ef06b16"
verdikt = ""
vysledek = "počet `e` je vlastnost stránky, ne řádku; nastavení, nebo slovník, nerozlišeno. Platí i pro totéž slovo bez `e`, posouvá různá slova stránky spolu a má paměť jen na sousední stránku; volba `k`/`t` jde s ním, stránka tedy nastavuje jádro jako celek. Obrátka listu není skok ani spojitost nad rozlišením."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)"
fakta = []
soubory = ["gallows_e_setting_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [gallows_e_setting_run.txt](gallows_e_setting_run.txt).
