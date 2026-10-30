# 2026-10-26 page_autocorrelation

```toml
jmeno = "page_autocorrelation"
datum = 2026-10-26
datum_zdroj = "git: commit 8df8e394, který přidal nejstarší soubor"
rodina = ""
co = "Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)"
otazka = "Does the page's number of e at the gallows follow the order of the pages (a drift or sections) or is it free per page?"
mira = "r(L) = sum (m_i - mean)(m_i+L - mean) / (n - L) over sum (m_i - mean)^2 / n, for the distances L in LAGS (steps in the list of kept pages); n - L pairs at distance L."
nula = "the pages' means permuted inside the hand (NULL_DRAWS draws): z(L) = (r(L) - null mean) / null sd, and the fall z(1 - 16) = (r(1) - r(16) - null mean of the same) / its null sd."
kontrola = "Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (plant W: seam start by rule phi 0.5, local errors) on the lines and pages of each hand in its order; in a share 0.5 of the words with a high sign the e of the core set (ii) free per page, drift (page_turn_jump.drifted: a level walking along the lines in writing order, step 0.1 a line), (iii) per word. What is merged the numbers of e from 4 up."
skript = "scripts/analysis/stranka/page_autocorrelation.py"
skripty = ["scripts/analysis/stranka/page_autocorrelation.py"]
commit = "8df8e394"
verdikt = ""
vysledek = "počet `e` je vlastnost stránky, ne řádku; nastavení, nebo slovník, nerozlišeno. Platí i pro totéž slovo bez `e`, posouvá různá slova stránky spolu a má paměť jen na sousední stránku; volba `k`/`t` jde s ním, stránka tedy nastavuje jádro jako celek. Obrátka listu není skok ani spojitost nad rozlišením."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)"
fakta = []
soubory = ["page_autocorrelation_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [page_autocorrelation_run.txt](page_autocorrelation_run.txt).
