# 2026-10-26 abbreviation_law_a_glyphs

```toml
jmeno = "abbreviation_law_a_glyphs"
datum = 2026-10-26
datum_zdroj = "git: commit c3b7e8c8, který přidal nejstarší soubor"
rodina = ""
co = "Zákon zkratky na rukopisu (I207)"
otazka = "Does frequency buy shortness in the manuscript (the law of abbreviation)? A code book with code words of a fixed shape gives the common words no shorter spelling; a language and every letter or syllable substitution of it does. codeword_grammar (7d74e12f): code words assigned by Zipf to the shortest come out short (2.8 to 3.4 units) with an independent frame; the hands write 4.3 to 4.5 units and choose the front and the back frame together."
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "POS every Latin text in letters has rho below its null (z < -3): the measure sees a law of abbreviation. NEG the null's mean rho is within 0.01 of 0 on every text: a length independent of the count gives 0."
skript = "scripts/analysis/slovo/abbreviation_law.py"
skripty = ["scripts/analysis/slovo/abbreviation_law.py"]
commit = "c3b7e8c8"
verdikt = "platí"
vysledek = "platí, předpověď voynich-24 nesplněna; pro jazyk to nesvědčí. Rukopis má zákon zkratky jako latina: ρ ruce −0,308 / −0,244 / −0,273 (z −16,1 / −10,7 / −13,6), latina v písmenech −0,277 [−0,366 −0,175], ve slabikách −0,256 [−0,337 −0,140], italianmed −0,257 / −0,244. Častá slova jsou krátká a bez zadního rámu (`daiin` a `ol` po 2 jednotkách, `aiin` 1), vzácná dlouhá s plným rámem (decil 1: 0,000 / 0,167 / 0,310; decil 10: 0,49 až 0,56). Bez hapaxů je zkratka slabší (ruce −0,18 až −0,20 proti latině −0,23 až −0,42); sd / průměr délky 0,44 až 0,45 proti latině 0,49 [0,38 0,55]. S rodinou `a` po glyfech (`--a-glyphs`, `aiin` = 4, `daiin` 5) ρ zesílí na −0,335 / −0,294 / −0,334, bez hapaxů −0,230 / −0,231 / −0,217 (na hraně latiny): zákon zkratky je vlastnost textu, ne kanonu. · I207: Rukopis má zákon zkratky jako latina, jako záměna latiny i jako generátory bez obsahu: ρ(log četnosti, délka) −0,24 až −0,31, latina −0,18 až −0,37, záměna latiny (garbled) −0,29, bigram jednotek −0,42, rozdané jednotky plantu −0,35. Zákon dává každý produktový generátor (krátké řetězce jsou pravděpodobnější, proto častá slova krátká); vylučuje jen kód, kde délka kódového slova s četností nesouvisí (pevný tvar), pro jazyk nesvědčí. Co rukopis sdílí s jazykem a s opicí ne, je tvar rozdělení délek: sd / průměr délky tokenů ruce 0,44 / 0,44 / 0,45, latina 0,49 [0,38 0,55], bigram jednotek 0,82 [0,81 0,83]; rozdané jednotky délky dědí (0,48 = base). S rodinou `a` po glyfech zkratka zesílí, vlastnost tex…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Zákon zkratky na rukopisu (I207); docs/fakta/fakta.toml I207"
fakta = ["I207"]
soubory = ["abbreviation_law_a_glyphs_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Zákon zkratky na rukopisu (I207)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [abbreviation_law_a_glyphs_run.txt](abbreviation_law_a_glyphs_run.txt).
