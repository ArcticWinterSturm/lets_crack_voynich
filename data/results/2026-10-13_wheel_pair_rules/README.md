# 2026-10-13 wheel_pair_rules

```toml
jmeno = "wheel_pair_rules"
datum = 2026-10-13
datum_zdroj = "git: commit 3898f9e0, který přidal nejstarší soubor"
rodina = ""
co = "Primitivní přepisovací pravidla z párů značek kola"
otazka = "Primitive rewrite rules from the pairs of marks on the wheel (RemoteFox, 13 Oct 2026: \"úplně primitivní debilní rewrite rules, ala když narazíš na `o d` tak nahraď `o` za `d` ... ze začátku slova po koncovky ... s dalšími páry co jsou o ±6 boxů vedle ve stejném kole\")."
mira = "Of the words a rule changes, the share whose rewritten form is a word of the book (the types of the paragraphs of all hands). A rule that turns words of the book into other words of the book is a rule the text \"knows\"; one that turns them into nothing is not. Null: 200 random ordered pairs drawn from the fifteen commonest glyphs (the wheel's pairs are all common glyphs; with rare glyphs the null is skewed to zero) with the same statistic; the rank of the wheel's pair among them."
nula = "nezapsáno"
kontrola = "none needed for the null (it is the same statistic on random pairs); a planted check is the trivial rule A -> A (share 1.0 by construction) and is not run."
skript = "scripts/archive/analysis/wheel_pair_rules.py"
skripty = ["scripts/archive/analysis/wheel_pair_rules.py"]
commit = "3898f9e0"
verdikt = "ne"
vysledek = "ne. `d` → `o`, `s` → `y`, `m` → `l` v horních 10 % náhodných párů, ostatní uprostřed nuly; okna ±6 políček nepřidávají. · ne. Nejlepší `d` → `o` 0,50 (20. z 200 náhodných), `s` → `y` 0,55 (12.), `m` → `l` 0,61 (6., jen 105 slov); při 24 testech jsou dva pod 5 % čekané. Ostatní páry 0,01 až 0,28, uprostřed nuly (průměr 0,19). Okna ±6 políček nepřidávají."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Primitivní přepisovací pravidla z párů značek kola; remotefox/remotefox_analyza_kola_pokusy.md: Jsou páry značek kola primitivní přepisovací pravidla?"
fakta = []
soubory = ["wheel_pair_rules_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Primitivní přepisovací pravidla z párů značek kola

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_pair_rules_run.txt](wheel_pair_rules_run.txt).
