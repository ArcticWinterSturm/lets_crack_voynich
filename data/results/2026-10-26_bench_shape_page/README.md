# 2026-10-26 bench_shape_page

```toml
jmeno = "bench_shape_page"
datum = 2026-10-26
datum_zdroj = "git: commit 6b88f33f, který přidal nejstarší soubor"
rodina = ""
co = "Is the shape of a high sign (bare, written into a bench, beside a ch, beside an sh) a property of the page, and does it tell the page beyond the number of e around the sign?"
otazka = "Is the shape of a high sign (bare, written into a bench, beside a ch, beside an sh) a property of the page, and does it tell the page beyond the number of e around the sign?"
mira = "plug-in I(shape; page | core) in bits over the tokens (page_e_given_skeleton.conditional_mi), only cores with >= 2 shapes and >= 2 pages in the hand; normed = excess / H(shape | core). Cross-word correlation (I202) on the 0/1 variables. (a) I(shape; page | core): beside, it carries I202 (the bench brings 2 e, and the number of e goes with the page), so above the null by I202 alone. (b) I(shape; page | core, number of e): the verdict. Spelling says nothing beyond the number of e, state says more. Beside: bench / not, ch next to the sign (ee+K or K+ee) / not, sh / not, as 0/1; and I202 in this parse, I(number of e; page | core). (c) only the benches: I(k or t against p or f; page | the bench…"
nula = "the hand's words dealt (I202): pages permuted among the tokens of every core (every core and number of e in (b), (c)), NULL_DRAWS draws; excess = real - null mean, z. (c2): the 0/1 dealt among the benches of every blanked core and number of e, the page means of e fixed."
kontrola = "box.control, free flow; on the manuscript itself: in each hand the shape dealt among the tokens of every core and number of e (no page left beyond the number of e), then a page binding planted: every page draws a preferred shape from the hand's shapes, in a share SHARES of the tokens whose core has that shape the token takes it; then 4 % scribal slips (a token takes another shape of its core at random). Negatives: the dealt text, and \"word 0.2\" (in a share 0.2 a random shape of the core, no page). The same for (c) with k-t / p-f, and for (c2) \"corr\" (in a share a bench takes p-f when its page's mean e shift is above the hand's median, k-t below). REPLICATES draws per hand, so a candidate's…"
skript = "scripts/analysis/lavice/bench_shape_page.py"
skripty = ["scripts/analysis/lavice/bench_shape_page.py"]
commit = "6b88f33f"
verdikt = "s výhradou"
vysledek = "I216: Tvar vysokého znaku je po stránkách vázaný nad počet `e` (holý / lavice / `ee` spojené či rozepsané / `sh`), nese to hlavně spojené `ch` proti rozepsanému `ee` (kresba pod kanonem). Přechod proti poloze (T1b) je tímhle měřidlem nerozlišitelný. (tvar nad počet `e` z 5,8 / 8,7 / 6,3; `ch` u znaku z 5,3 / 7,1 / 4,1; lavice ano/ne z 4,3 / 2,4 / 2,1; T1b I(lavice; stránka | jádro, počet `e`, třída pokračování) z 1,0 / 1,5 / 2,6, s prvním znakem za 1,3 / 1,3 / 2,9)"
zdroj_vysledku = "docs/fakta/fakta.toml I216"
fakta = ["I216"]
soubory = ["bench_shape_page_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Is the shape of a high sign (bare, written into a bench, beside a ch, beside an sh) a property of the page, and does it tell the page beyond the number of e around the sign?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [bench_shape_page_run.txt](bench_shape_page_run.txt).
