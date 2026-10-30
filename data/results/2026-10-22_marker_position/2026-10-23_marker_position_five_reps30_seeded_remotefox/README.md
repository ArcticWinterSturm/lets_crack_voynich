# 2026-10-23 marker_position_five_reps30_seeded_remotefox

```toml
jmeno = "marker_position_five_reps30_seeded_remotefox"
datum = 2026-10-23
datum_zdroj = "git: commit 1cf09888, který přidal nejstarší soubor"
rodina = "marker_position"
co = "Pevná náhoda na stránku a přepočet pod čteními RemoteFoxe (I174)"
otazka = "for each position P (line_first: the first unit of a line; word_first: the first unit of a word that has a word before it in the line; word_last: the last unit of a word of two or more units) two things: (a) independence of the PREVIOUS context: I(X; previous), X the unit at P; (b) the marker determines what FOLLOWS: I(X; following). A pseudorandom marker: (a) about zero AND (b) above zero. A state marker: (a) above zero (the state it copies came from what was written before) and (b) above zero. Text without a marker: both as the language and the machine give, i.e. (a) and (b) above zero in a text with word structure. So the test separates \"pseudorandom\" from \"state or no marker\"; state and…"
mira = "mutual information in bits over the pooled pairs (line_start_state.mi), minus the mean of NULL_DRAWS nulls (excess), z against the nulls' spread."
nula = "permute X among positions of the same stratum, every context left in place: page = within (page, place: line_first first line of a paragraph or not, words the place in the line 1, 2, 3, 4+); holds the page (topic, a page's setting, a hand's habits) and the place in the line. For (b) also both = within (page, class of the symbol before the following context: line_first the last symbol of word 1 as line_start_state's null both, word_first the last symbol of the word before, i.e. the seam into X held); word_last's next context starts with the seam itself, so it has only the page null. The seam is NOT held in (a): for word_first (a) IS the seam (the seam is strong in the manuscript; read it as…"
kontrola = "planted texts of sieve_grammar.generate in the SHAPE OF EACH PAGE SET (its lines and words per line), latin, nulls F 0.3 inside words, the generator's 4 % scribe errors, program in2sign twin out4spoke, drivers line k1, word k1, prevword k1, each without a marker and with every marker x mode (sieve_grammar Setting), PLANT_REPS texts each, then transcription errors 3 % and r <-> s, i n <-> n swaps at 25 % (line_start_state.garble). Must read pseudorandom: a pseudorandom plant at P. Must not: a state plant at P where the driver carries the state from unit to unit (line_first: line; word_first, word_last: word, prevword), and a plant without a marker at word_first or word_last. A position of a…"
skript = "scripts/archive/analysis/marker_position.py"
skripty = ["scripts/archive/analysis/marker_position.py"]
commit = "1cf09888"
verdikt = "žádný verdikt fakta se neobrátil / s výhradou"
vysledek = "žádný verdikt FAKTA se neobrátil. Proudy náhody se odvozují z (seed, stránka nebo skupina, účel), ne z jednoho proudu přes stránky; los stránky se nehne s textem jiné stránky (test: f49v vyříznutá, ostatní stránky bit po bitu stejně). Analýzy pěti stránek přepočítané pod ZL i pod čteními RemoteFoxe (f49v, f66r): posuny jen na prazích kontrol. I159: zasazený indikátor +0,0207 (dřív +0,0247), ruce 1 / 2 / 3 nad nulou švu +0,0044 až +0,0056 / +0,0071 až +0,0079 / +0,0005 až +0,0017 bitu, tedy pětina až dvě pětiny plantu. I164: přečteno 0,646 proti nulovým tabulkám 0,606 a náhodným klíčům 0,611 (čtení RemoteFoxe 0,646 / 0,607 / 0,611), zasazená latina plným klíčem z −0,37 (−0,40). I165: první znak řádku je s 30 planty na pěti stránkách rozlišitelný (síla 90 / 91 %), rukopis vyjde pseudonáhodný v 8 z 12 čtení (ZL) a 7 z 12 (čtení RemoteFoxe), ale nese ho jen zbytek prvního slova, takže nejspíš stavba slova, ne značka. I166: Mealy p 0,092 (0,089), vysoký znak K/FP/T v buňce z +12,5 (+13,0); HMM čtvrtin na f66r 18., 7. a 7. z 20, na f49v 5., 9. a 3. z 20 (nerozlišitelné). · I165: Značka nastavení (znak, který kolo nenapíše, jen nastaví): žádná poloha není pseudonáhodná značka; první a poslední znak slova jsou na pěti stránkách „řízené“ (stav, nebo žádná značka, nerozlišitelné), první znak řádku rozlišitelný až s 30 planty a nese jen zbytek prvního slova (nejspíš stavba slova, nerozhodnuto) (5 stránek dohromady: word_first a word_last rozlišitelné, `driven` 12 z 12 čtení; line_first…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Pevná náhoda na stránku a přepočet pod čteními RemoteFoxe (I174); docs/fakta/fakta.toml I165"
fakta = ["I165"]
soubory = ["marker_position_five_reps30_seeded_remotefox_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Pevná náhoda na stránku a přepočet pod čteními RemoteFoxe (I174)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [marker_position_five_reps30_seeded_remotefox_run.txt](marker_position_five_reps30_seeded_remotefox_run.txt).
