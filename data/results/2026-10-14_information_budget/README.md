# 2026-10-14 information_budget

```toml
jmeno = "information_budget"
datum = 2026-10-14
datum_zdroj = "git: commit e7b4cc58, který přidal nejstarší soubor"
rodina = ""
co = "Rozpočet informace slova: kolik bitů nese a kde"
otazka = "The information budget of a word (RemoteFox, 14 Oct 2026: \"něco co řekne, co tam teda je\"): how many bits a word of hands 2 and 3 carries, where in the word they sit, how much of them the context already gives, and what is left for content; beside it the same bits for the units of languages (letter, crude syllable, word)."
mira = "conditional entropies in bits per word, estimated on held-out words (every fifth) from the other words with Witten-Bell backoff down the context (the last element of the context dropped first) to an add-one unigram; an unseen test type counts as the unknown type. So every number is \"bits a reader needs\", not a plug-in entropy that rewards rare types, and a sparse context cannot cost more than no context."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/information_budget.py"
skripty = ["scripts/archive/analysis/information_budget.py"]
commit = "e7b4cc58"
verdikt = "platí"
vysledek = "platí. Slovo rukou 2 a 3 nese 10,0 bitu (rám 5,85 + jádro | rám 5,07); šev ubere rámu 0,17 bitu, jádru nic; slovo před nic. To je velikost slova jazyka (9,5 až 12 bitů samo), ne slabiky (7,8 až 9,3) ani písmena (4,0); jenže slovo jazyka v textu ztrácí 1 až 2 bity z předchozího slova, slovo rukopisu 0,2. · I119: Rozpočet informace slova: slovo nese 10 bitů, velikost slova jazyka, a sousedé z toho neumažou skoro nic (ruce 2 a 3, 22 064 slov, odhad na každém pátém slovu (Witten-Bell): H(slovo) 9,99; rám 5,85, jádro | rám 5,07; šev dá rámu 0,17 bitu, místo v řádku 0,11, rám slova před 0,07; jádru nedá kontext nic (jádro | jádro před 6,51 proti 6,30); volný obsah 10,75 bitu na slovo. Jazyky (odložený text): písmeno samo 4,0, v textu 3,0 až 3,3; slabika sama 7,8 až 9,3, v textu 6,1 až 7,7; slovo samo 9,5 až 12,0, v textu 8,2 až 11,2)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rozpočet informace slova: kolik bitů nese a kde; docs/fakta/fakta.toml I119"
fakta = ["I119"]
soubory = ["information_budget_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Rozpočet informace slova: kolik bitů nese a kde

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [information_budget_run.txt](information_budget_run.txt).
