# 2026-10-26 seam_without_state

```toml
jmeno = "seam_without_state"
datum = 2026-10-26
datum_zdroj = "git: commit adf78dc3, který přidal nejstarší soubor"
rodina = ""
co = "Šev bez stavu (I214)"
otazka = "Is the manuscript's seam (the link of the last unit of a word to the first unit of the next word, I145 / D18) stronger than what Latin carries through a cipher WITHOUT state? (RemoteFox, 26 Oct 2026: \"the seam you get even if you do not turn, don't you? you just go on by the same rules\".) A stateless cipher (a fixed exchange letter -> unit or letter -> item of the wheel, with or without homophones, a setting fixed per page) only passes on the link of Latin \"last letter of a word -> first letter of the next\"; by the data processing inequality its seam is at most that link (the last unit is a function of the last letter and of a draw independent of the text, the first unit likewise). A seam s…"
mira = "the edge of word_link_bound (I208), its code imported, so the same estimator: the plug-in mutual information (bits) of the last unit of a word and the first unit of the next word, pairs inside a line, on the lines WITHOUT their first and last word (the rule of measuring, I208: the line's edge words bias the word link), minus the mean of DRAWS in-line nulls (the bias correction); 10,000 tokens a row (the size of a hand). Nothing across a line break (E1)."
nula = "nezapsáno"
kontrola = "box.control: the rule registered in the header before any measurement. The ceiling of stateless is CEILING = 0.15 bit, fixed before this run from I208 (the highest Latin text there, raw letters, 0.145). holds = \"ceiling z >= 3\": the hand's edge over the ceiling by 3 sd of its in-line null. Checks: K d, the carrying machine (d) clearly over the ceiling (ceiling z >= 3 in at least 0.9 of the texts; otherwise the measure does not see state and the verdict is \"under resolution\"); K ceiling, every stateless machine and the Latin letters under the ceiling in every text (otherwise the registered ceiling is wrong); K null, the permuted (d) texts edge z >= 3 in at most 0.1. Power: 0.25 of the median…"
skript = "scripts/analysis/sev/seam_without_state.py"
skripty = ["scripts/analysis/sev/seam_without_state.py"]
commit = "adf78dc3"
verdikt = "platí"
vysledek = "platí pro ruce 2 a 3, ruka 1 nerozhodnuto. Šev rukou 0,106 / 0,221 / 0,240 bitu. Latina 17 písmen 0,031 [0,008 0,110], záměna na místo řady 0,024, s nastavením po stránce 0,008, homofony z kola 0,024, celé položky 0,002; nejvyšší latina syrová 0,145. Ruce 2 a 3 jsou nad vším včetně veršů a glosáře (1,5× až 1,7× nejvyšší latina, 7× až 10× medián): žádná šifra bez stavu po písmenech šev nevyrobí. Ruka 1 je pod veršovaným Macerem floridem (0,111), těsně nad glosářem Alphita (0,099, z ~2), nad ostatní prózou. Kontrola prošla: stroj s polohou přenesenou přes slovo 0,282 [0,224 0,392], tentýž s resetem na slově 0,011; jeho axiom „šev = stav kola z konce předchozího slova“ v číslech. Celé položky bez stavu šev smažou (0,002): „celá slova“ žijí jen se stavem přeneseným přes hranici slova. · I214: Šev rukou 2 a 3 nevyrobí žádná šifra bez stavu po písmenech: je nad stropem všech záměn, homofonů z kola, nastavení po stránce i celých položek, nad latinou včetně veršů a glosáře; stroj s polohou přenesenou přes slovo ho dá. Ruka 1 nerozhodnuto. Šifra se slabičnou nebo kódovou jednotkou bez stavu šev unese. (šev (`edge`, bez okrajových slov řádku, 10 000 tokenů) ruce 0,106 / 0,221 / 0,240; strop registrovaný předem 0,15 (latina syrová max 0,145); latina 17 písmen 0,031 [0,008 0,110], záměna na řadu 0,024, nastavení po stránce 0,008, homofony z kola 0,024, celé položky 0,002; poloha přenesená přes slovo 0,282 [0,224 0,392], reset na slově 0,011; ruka 1 pod Macerem floridem (verše, 0,111), n…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Šev bez stavu (I214); docs/fakta/fakta.toml I214"
fakta = ["I214"]
soubory = ["seam_without_state_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Šev bez stavu (I214)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [seam_without_state_run.txt](seam_without_state_run.txt).
