# 2026-10-23 marker_position_seeded

```toml
jmeno = "marker_position_seeded"
datum = 2026-10-23
datum_zdroj = "git: commit 1cf09888, který přidal nejstarší soubor"
rodina = "marker_position"
co = "Setting markers in the manuscript: is a unit at a fixed place of the line or word written by the scribe as a mark of the wheel's setting rather than by the wheel?"
otazka = "for each position P (line_first: the first unit of a line; word_first: the first unit of a word that has a word before it in the line; word_last: the last unit of a word of two or more units) two things: (a) independence of the PREVIOUS context: I(X; previous), X the unit at P; (b) the marker determines what FOLLOWS: I(X; following). A pseudorandom marker: (a) about zero AND (b) above zero. A state marker: (a) above zero (the state it copies came from what was written before) and (b) above zero. Text without a marker: both as the language and the machine give, i.e. (a) and (b) above zero in a text with word structure. So the test separates \"pseudorandom\" from \"state or no marker\"; state and…"
mira = "mutual information in bits over the pooled pairs (line_start_state.mi), minus the mean of NULL_DRAWS nulls (excess), z against the nulls' spread."
nula = "permute X among positions of the same stratum, every context left in place: page = within (page, place: line_first first line of a paragraph or not, words the place in the line 1, 2, 3, 4+); holds the page (topic, a page's setting, a hand's habits) and the place in the line. For (b) also both = within (page, class of the symbol before the following context: line_first the last symbol of word 1 as line_start_state's null both, word_first the last symbol of the word before, i.e. the seam into X held); word_last's next context starts with the seam itself, so it has only the page null. The seam is NOT held in (a): for word_first (a) IS the seam (the seam is strong in the manuscript; read it as…"
kontrola = "planted texts of sieve_grammar.generate in the SHAPE OF EACH PAGE SET (its lines and words per line), latin, nulls F 0.3 inside words, the generator's 4 % scribe errors, program in2sign twin out4spoke, drivers line k1, word k1, prevword k1, each without a marker and with every marker x mode (sieve_grammar Setting), PLANT_REPS texts each, then transcription errors 3 % and r <-> s, i n <-> n swaps at 25 % (line_start_state.garble). Must read pseudorandom: a pseudorandom plant at P. Must not: a state plant at P where the driver carries the state from unit to unit (line_first: line; word_first, word_last: word, prevword), and a plant without a marker at word_first or word_last. A position of a…"
skript = "scripts/archive/analysis/marker_position.py"
skripty = ["scripts/archive/analysis/marker_position.py"]
commit = "1cf09888"
verdikt = "s výhradou"
vysledek = "I165: Značka nastavení (znak, který kolo nenapíše, jen nastaví): žádná poloha není pseudonáhodná značka; první a poslední znak slova jsou na pěti stránkách „řízené“ (stav, nebo žádná značka, nerozlišitelné), první znak řádku rozlišitelný až s 30 planty a nese jen zbytek prvního slova (nejspíš stavba slova, nerozhodnuto) (5 stránek dohromady: word_first a word_last rozlišitelné, `driven` 12 z 12 čtení; line_first s 30 planty rozlišitelné (síla 90 / 91 %), rukopis pseudonáhodně 8 z 12 čtení (ZL) / 7 z 12 (čtení RemoteFoxe), nese jen `rest_w1` (dřív s 20 planty nerozlišitelné, kontrola 78 %); síto (200 strojů, patra 1 až 3): bez značky projde 15, s některou značkou 31 (18 nových), nejvíc line_first pseudonáhodná 23 a stavová 17, word_last stavová 0)"
zdroj_vysledku = "docs/fakta/fakta.toml I165"
fakta = ["I165"]
soubory = ["marker_position_seeded_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Setting markers in the manuscript: is a unit at a fixed place of the line or word written by the scribe as a mark of the wheel's setting rather than by the wheel?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [marker_position_seeded_run.txt](marker_position_seeded_run.txt).
