# 2026-10-26 page_turn_jump

```toml
jmeno = "page_turn_jump"
datum = 2026-10-26
datum_zdroj = "git: commit 4e0d2a63, který přidal nejstarší soubor"
rodina = ""
co = "Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)"
otazka = "Cipher setting against the scribe's habit or sitting: does the number of e at the gallows jump at the turn of a page?"
mira = "D = the squared difference of two block means; (alpha) neighbouring blocks inside a page (first-second and penultimate-last, so that a top block and a bottom block take part as in beta), (beta) the last block of a recto against the first block of the verso of the same folio (fNr -> fNv, both pages of the hand; the folios of foldouts with numbered parts left out), (gamma) the last block of a page against the first block of another page of the hand (every ordered pair, not the verso of the same folio). Jump ratio J = (beta - alpha) / (gamma - alpha): 0 continuity, 1 a jump."
nula = "nezapsáno"
kontrola = "Latin from every latin_* text of data/period in the fixed substitution of word_order_operations (plant W: seam start by rule phi 0.5, local errors) on the lines and pages of hand 1 and of hand 2 (their recto -> verso pairs); in a share 0.5 of the words with a high sign the e of the core set (ii) per page (gallows_e_setting.set_core_e), drift: a level walking along the lines in writing order across the pages (step DRIFT_STEP a line, reflected in 0..4, the number the level plus a normal of sd DRIFT_NOISE, rounded, 0..6), (iii) per word; the base. The base's cores have almost no e, so the variation is planted."
skript = "scripts/analysis/stranka/page_turn_jump.py"
skripty = ["scripts/analysis/stranka/page_turn_jump.py"]
commit = "4e0d2a63"
verdikt = ""
vysledek = "počet `e` je vlastnost stránky, ne řádku; nastavení, nebo slovník, nerozlišeno. Platí i pro totéž slovo bez `e`, posouvá různá slova stránky spolu a má paměť jen na sousední stránku; volba `k`/`t` jde s ním, stránka tedy nastavuje jádro jako celek. Obrátka listu není skok ani spojitost nad rozlišením."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)"
fakta = []
soubory = ["page_turn_jump_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Počet `e` u vysokého znaku jako nastavení, pokus 28 (I202)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [page_turn_jump_run.txt](page_turn_jump_run.txt).
