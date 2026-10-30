# 2026-10-26 word_order_operations

```toml
jmeno = "word_order_operations"
datum = 2026-10-26
datum_zdroj = "git: commit f72eef44, který přidal nejstarší soubor"
rodina = ""
co = "Kudy mizí návaznost slov (I200)"
otazka = "Which operation of a cipher wipes out the link word -> word (the manuscript has none: F1, F16, I171; Latin about 0.25 bits) and keeps what the manuscript has: a fixed spelling of the words, the seam (I145), the colour of the page (I112), the build of the word (slots start-end and core-end, entropy inside the word, I119) and a vocabulary of 1 650 to 2 200 types on 10 000 tokens after the start merge (core_vocabulary, M1)?"
mira = "nezapsáno"
nula = "for every measure its own (above); for the texts the plain words shuffled across the whole text and then enciphered the same way (\"null text\"), and every hand with its words shuffled across the hand."
kontrola = "written before the run, printed with the result: the base must show the link (else the measure is blind), the no-text candidates and the null must not (else the measure sees something that is not there), the page shuffle must keep the base's page colour and the null must lose it (else the shuffle is wrong)."
skript = "scripts/analysis/sev/word_order_operations.py"
skripty = ["scripts/analysis/sev/word_order_operations.py"]
commit = "f72eef44"
verdikt = "zčásti / s výhradou"
vysledek = "zčásti. Vazbu smaže jakékoli přeházení slov od řádku výš (F1 0,000 proti základně 0,070 a rukám 0,002), takže rozsah přeházení test nerozliší. Přepis slova stavem vazbu nezabije a nafoukne slovník i šev. Žádný kandidát z jazyka nevysvětlí entropii uvnitř slova (jazyky 3,1 až 3,4, ruce 2,06 až 2,22) ani barvu stránky (jazyky nejvýš 0,05, ruce 0,13 až 0,19): ty musí nést mechanismus. · I200: Kudy mizí návaznost slov (zasazená latina s pevnou záměnou a švem; přeházení slov v řádku / odstavci / na stránce, přepis slova stavem, režim I140, ne-text): zčásti: vazbu smaže jakékoli přeházení od řádku výš; entropii uvnitř slova a barvu stránky nevysvětlí žádný kandidát z jazyka (vazba F1 po jakémkoli přeházení od řádku výš 0,000 (g1 0,003 až 0,005), základna 0,070 (nejnižší latina 0,007), ruce 0,002; přepis slova stavem vazbu nezabije (nejvýš 0,162) a nafoukne slovník i šev (první písmeno stavem šev 2,51 proti 0,12 až 0,24); režim I140 s výplní ze slov knihy 13 z 15 měr (stavba slova z konstrukce), s výplní z rozdaných jednotek 5 z 15; entropie uvnitř slova jazyky 3,1 až 3,4 proti rukám 2,06 až 2,22; barva stránky jazyky ≤ 0,05 proti 0,13 až 0,19; italština přeházená po stránce 12 z 15)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kudy mizí návaznost slov (I200); docs/fakta/fakta.toml I200"
fakta = ["I200"]
soubory = ["word_order_operations_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Kudy mizí návaznost slov (I200)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [word_order_operations_run.txt](word_order_operations_run.txt).
