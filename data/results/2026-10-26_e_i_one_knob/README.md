# 2026-10-26 e_i_one_knob

```toml
jmeno = "e_i_one_knob"
datum = 2026-10-26
datum_zdroj = "git: commit 863bcd56, který přidal nejstarší soubor"
rodina = ""
co = "One setting of the page, or two knobs: does a page that shifts its number of e also shift its number of i?"
otazka = "One setting of the page, or two knobs: does a page that shifts its number of e also shift its number of i?"
mira = "Pearson r over the pages between the e shift and the i shift, both centred inside every hand, so the pooled unit \"hands 2+3\" never correlates the levels of the hands."
nula = "the i shifts permuted among the pages of every hand (the e shifts stay), NULL_DRAWS draws; excess = r - null mean, z = excess / null sd."
kontrola = "box.control, free flow, on the manuscript itself: in each hand the e values and the i values dealt inside every key (nothing of the page left), then planted, then 4 % scribal slips (bench_shape_page.slips) on both. \"one state s\": every page draws one rank q in [0, 1) and prefers the e value and the i value at that rank among the hand's distinct values; the minority page plant of I219 / I220 (bench_shape_page.page_plant, minority: share s of the tokens whose key has the value and where it is not the key's dominant one) with these coupled preferences. \"two states s\": the same with one rank for e and another for i. \"0 dealt\". Shares 0.2 and 0.4 (the page plants of I219 / I220). REPLICATES text…"
skript = "scripts/analysis/stranka/e_i_one_knob.py"
skripty = ["scripts/analysis/stranka/e_i_one_knob.py"]
commit = "863bcd56"
verdikt = "s výhradou"
vysledek = "I222: Posun počtu `e` a posun počtu `i` po stránkách spolu skoro nesouvisejí: jeden společný stav v síle I219 / I220 tam není, částečné sdílení test nevyloučí (slabé). (ruce 2+3 r +0,16 (z 1,38, síla 0,61), ruka 2 +0,26, ruka 3 +0,01, ruka 1 −0,02; plant jednoho stavu 0,4 r 0,64 až 0,86)"
zdroj_vysledku = "docs/fakta/fakta.toml I222"
fakta = ["I222"]
soubory = ["e_i_one_knob_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

One setting of the page, or two knobs: does a page that shifts its number of e also shift its number of i?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [e_i_one_knob_run.txt](e_i_one_knob_run.txt).
