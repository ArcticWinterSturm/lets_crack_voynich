# 2026-10-06 word_bits

```toml
jmeno = "word_bits"
datum = 2026-10-06
datum_zdroj = "git: commit 4b290a30, který přidal nejstarší soubor"
rodina = ""
co = "Bucket korpus: kolik z úbytku jádra po řezu dělá řez?"
otazka = "How many bits does one unit of the text carry, form by form, and how much of the small core is made by the cut? (RemoteFox, 6 Oct 2026)"
mira = "The entropy of the unit in bits and its chain by scripts/word_parts.parts: the beginning; the core when the beginning is known; the ending when the beginning and the core are known. The three add up to the entropy of the unit. For every part 2^H (the number of equally common choices with the same uncertainty) and the number of different values; the three commonest cores; the share of units without a core (\"-\" of word_parts.parts; a beginning that stands alone counts as a core there)."
nula = "None: this is a description, not a test. It says nothing about whether a unit is a bucket; the bucket form is built on that model, so the question is circular there (docs/pozorovani/bucket_korpus.md)."
kontrola = "(1) The five rows of the quick count for B must come out (REFERENCE, to TOLERANCE). (2) The size of the sample: the entropy counted from frequencies is too low, more so with more different values. It is counted again with the correction of Miller and Madow (+ (K - 1) / (2 N ln 2); for a part of the chain the difference of two corrected entropies) and with every text cut down to the same number of units, the smallest in its table. The script says whether a difference between forms changes."
skript = "scripts/archive/analysis/word_bits.py"
skripty = ["scripts/archive/analysis/word_bits.py"]
commit = "4b290a30"
verdikt = "šest desetin"
vysledek = "šest desetin. Jádro má po řezu na samostatná slova 13 stejně častých voleb místo 25, v bucket korpusu 19. Po rukách zmizí z poklesu jádra 37 / 59 / 55 %. · A49: Bucket korpus (šestá podoba: slovo ze dvou bucketů rozdělené, kusy bez jádra přilepené k dalšímu slovu): jednotka nese 8,57 bitu a jádro se chová jako 19 stejně častých voleb; z poklesu jádra po řezu (25 → 13 voleb) dělají šest desetin kusy bez jádra (B, prvních 20 000 jednotek, jednotka / začátek / jádro / koncovka v bitech, voleb jádra, jednotek bez jádra: psaný 8,91 / 2,05 / 4,64 / 2,22, 25, 16,3 %; očištěný 8,72 / 2,01 / 4,48 / 2,23, 22, 16,8 %; opatrný 7,50 / 1,92 / 3,41 / 2,16, 11, 31,2 %; volný 7,38 / 2,00 / 3,15 / 2,24, 9, 29,8 %; na samostatná slova 7,94 / 1,97 / 3,68 / 2,29, 13, 23,0 %; bucket 8,57 / 2,06 / 4,26 / 2,25, 19, 14,8 %. Ruce 1 / 2 / 3, voleb jádra: psaný 35 / 17 / 34, na samostatná slova 17 / 10 / 17, bucket 22 / 14 / 25. Text odstavců: 34 730 jednotek (psaný 34 390, na samostatná slova 38 717); 12 kusů (`d o l qo r s ol sol sal al y sor`). Hutný text (řádky bez kresby): 27 / 13 / 20 voleb. Slabiky 40 textů 7,38 až 8,69 bitu, slova 7,83 až 10,51)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Bucket korpus: kolik z úbytku jádra po řezu dělá řez?; docs/fakta/fakta.toml A49"
fakta = ["A49"]
soubory = ["word_bits_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Bucket korpus: kolik z úbytku jádra po řezu dělá řez?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [word_bits_run.txt](word_bits_run.txt).
