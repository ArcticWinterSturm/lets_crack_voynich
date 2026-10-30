# 2026-10-26 codeword_grammar

```toml
jmeno = "codeword_grammar"
datum = 2026-10-26
datum_zdroj = "git: commit 7d74e12f, který přidal nejstarší soubor"
rodina = ""
co = "Kódová slova z poziční gramatiky: kódový plant (I206)"
otazka = "Can a coding of Latin built from a grammar that does NOT come out of the manuscript write text with the build of the manuscript? The words of the manuscript carry about 10 bits as types (I119, as Latin) but are spelled almost without rest by a positional grammar (spelling / H type 1.22 to 1.25, the ceiling of words drawn from the unit bigram; about 0.4 bits over H type a transition), and no letter-by-letter substitution gives that (1.2 to 1.8 bits a transition, low_entropy_substitution). Two candidates, one run, the whole profile, a pass rule fixed before the run."
mira = "nezapsáno"
nula = "grammar B (the same code-word machine with the wheel's geometry taken out); the hands are not compared with a null, only with the candidates."
kontrola = "N0 (letter -> unit, low_entropy_substitution) through this writer and these measures must NOT fit; the words drawn from the hands' unit bigram (low_entropy_substitution.bigram_words, the check of the ratio) must give bits/tr inside the hands' range widened by NEAR (0.1). The letter codes N0, P+, K1 to K5 of low_entropy_substitution (imported, its encoders and unit classes) go through this writer (seam table, PHI 0.25, the manuscript's units for the errors, as there) into the same table."
skript = "scripts/analysis/slovo/codeword_grammar.py"
skripty = ["scripts/analysis/slovo/codeword_grammar.py"]
commit = "7d74e12f"
verdikt = "ne"
vysledek = "ne. Žádný bod mřížky nesedí ve všech 11 sloupcích (barva stránky padá z konstrukce, zapsáno předem). Gramatičnost 0,33 až 0,47 bitu nad H typu na přechod jako ruce (0,40 až 0,42; záměny po písmenech 0,86 až 1,75) dá každá poziční gramatika: rámy kola a náhodná gramatika se shodují v 7 až 10 sloupcích z 11, takže geometrie kola nic nenese. Při přiřazení Zipfem podle délky vyjdou kódová slova krátká (2,8 až 3,4 jednotky proti 4,3 až 4,5), s H uvnitř 2,8 (ruce 2,06 až 2,22) a nezávislým rámem (s-e 0,09 až 0,11 proti 0,18 až 0,23); slabika bezztrátově 3 724 typů, H typu 10,9, 9 jednotek. Rozhoduje přiřazení (délka ↔ četnost) a rám jako pár, ne skladba z kola. · I206: Kódová slova z poziční gramatiky (rámy kola / náhodná, 12 bodů) a slabika → strukturovaná jednotka (2 body): žádný bod nesedí ve všech 11 sloupcích; gramatičnost 0,33 až 0,47 bitu na přechod jako ruce dá každá poziční gramatika a rámy kola proti náhodné nic nenesou; při přiřazení Zipfem podle délky vyjdou kódová slova krátká (2,8 až 3,4) s H uvnitř 2,8 a nezávislým rámem (s-e 0,09 až 0,11); slabika bezztrátově 3 724 typů, H typu 10,9, 9 jednotek. Rozhoduje přiřazení (délka ↔ četnost) a rám jako pár, ne skladba z kola (ruce: H uvnitř 2,214 / 2,060 / 2,219, délka 4,32 / 4,49 / 4,49, typy M1 2 278 / 1 678 / 2 304, H typu 9,55 / 9,05 / 9,96, bity na přechod 0,421 / 0,411 / 0,404, s-e 0,197 / 0,225 / 0,179; A rámy kola (6 bodů, mediány latiny): H uvnitř 2,80 až 2,86 (nad), délka 2,83 až 3,39 (pod), bity na přechod 0,33 a…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kódová slova z poziční gramatiky: kódový plant (I206); docs/fakta/fakta.toml I206"
fakta = ["I206"]
soubory = ["codeword_grammar_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Kódová slova z poziční gramatiky: kódový plant (I206)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [codeword_grammar_run.txt](codeword_grammar_run.txt).
