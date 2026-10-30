# 2026-10-23 sieve_targets_bench_e

```toml
jmeno = "sieve_targets_bench_e"
datum = 2026-10-23
datum_zdroj = "git: commit 83e4100b, který přidal nejstarší soubor"
rodina = "sieve_targets"
co = "Holá lavice (ZL `ch`) jako `ee`, nebo `e` (I173)"
otazka = "what value does the manuscript give for each condition in the wheel's alphabet (the canon), and how far does it move between hands, stacks and halves, so that a sieve can cut machines whose text lies outside?"
mira = "measures() on pages of lines of coarse words, the same code for the manuscript and for a machine's text; every value with a null computed by the same code on the same text (deals inside a line, lines dealt inside a page or across pages). One row per condition in CONDITIONS (what it measures, its floor in the sieve, its direction). Not measured here, and why: M5 (the extra glyph of a line is a mark of the corpus's letters layer, which a generated text does not have; its share is printed as a target only), M10 (renaming per quire needs profiles of endings and cores per sheet, no cheap form), M12, M18, M25 (expensive, catalog), M17 (the grammar of the wheel has no transposition, catalog: drop)…"
nula = "nezapsáno"
kontrola = "none here: these are descriptions of the manuscript; the check of each condition is the planted machines of sieve_grammar.py."
skript = "scripts/archive/analysis/sieve_targets.py"
skripty = ["scripts/archive/analysis/sieve_targets.py"]
commit = "83e4100b"
verdikt = "rozhodnutí remotefoxe 23. 10 / s výhradou / platí"
vysledek = "kolo `ee` od `e` nerozliší; síto bere obojí a kontrola s tím prošla. Pět stránek (čtení RemoteFoxe f49v a f66r, jinde ZL; 418 lavic): zisk jednotek na kus kola nad nulou A (`ee`) +0,343, B (`e`) +0,287, C (vlastní jednotka) +0,296 (z 5,2 / 5,5 / 5,8), ale kontrola míry kola neprošla: pravé čtení vyjde navrch v 9 z 18 zasazených textů (v ZL 11 z 18, pod pevnou náhodou na stránku 11 a 10). Lavice stojí na začátku běhu `e`: v knize (ZL, 34 863 slov odstavců) 9 981 na začátku proti 158 dál v běhu (63 : 1), na pěti stránkách 412 : 5 (82 : 1). Volbu lavice proti `e e` předpovídá znak před během: po začátku slova lavicí 99 %, po `p`/`f` 96 až 100 %, po `k` 21 až 60 % a po `t` 39 až 86 % podle ruky. Jestli volba nese stav, na pěti stránkách nevyjde (žádný činitel nad z 3); v knize nese hlavně stránku (z 26,2), znak za během a předchozí volbu na řádku (z 12,8). Síto (lavice čtená po slově `ee` nebo `e`, pásmo = obal obou, 29 plantů): kontrola prošla, drží 16 podmínek (M2 M3a M3y M4 M6 M7 M8 M9e M9a M11 M13 M14b M15 M27h M27x M28), nové řidiče otočení zařazeny; plant čtený s lavicí `e` projde jen obalem (nejmenší společná propustnost obal 95 %, samotné `ee` 55 %, samotné `e` 15 %). · rozhodnutí RemoteFoxe 23. 10. M11 (shlukování 20 nejčastějších slov v blocích po 200) má ruka 2 vysoko (2,36; ruka 1 1,77, ruka 3 2,02; přes všechny podoby 1,66 až 2,51), a jako řez vyřízla v prvních dílech `l2x` skoro všechna jádra ruky 2. U ruky 2 proto M11 jen značí: verdikt jde přes ostatní podmínky,…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Holá lavice (ZL `ch`) jako `ee`, nebo `e` (I173); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Síto: M11 u ruky 2 jen značka (I175); docs/fakta/fakta.toml I173; docs/fakta/fakta.toml I175"
fakta = ["I173", "I175"]
soubory = ["sieve_targets_bench_e_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Holá lavice (ZL `ch`) jako `ee`, nebo `e` (I173)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [sieve_targets_bench_e_run.txt](sieve_targets_bench_e_run.txt).
