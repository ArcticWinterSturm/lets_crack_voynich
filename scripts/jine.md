# Scripts: Other

7 scripts (what fell nowhere else); 6× measurement, 1× tool. State as of 13 Oct 2026. Back to the [overview](scripts/INDEX.md).

| script | kind | what it does | reads | writes | FAKTA | imported by |
|---|---|---|---|---|---|---|
| `scripts/archive/agent_samples.py` | tool | Produces blind samples (Voynich B, B with shuffled words, output of gen_d, a Latin herbal) in random alphabets so that a language model reads them and looks for grammar. | transcription, gen_d, lines | agent_grammar/sample_*.txt, agent_grammar_key.txt | - |  |
| `scripts/archive/analysis/agent_tests.py` | measurement | Three tests designed by the agents: order violated at long distance (up to 300 words), code in the lengths of runs of a free variant, and regularizing the spaces between glyphs. | ZL3b-n.txt | stdout | - |  |
| `scripts/archive/analysis/readers_1450.py` | measurement | Compares six readers of the year 1450 over the bath pages f75r to f84v: agreement of the number of figures and the colour of the water, the order of pages against the binding and their predictions of writing. | readers_1450/*.json, readers_1450/key.json | data/readers_1450_run.txt | I30 |  |
| `scripts/archive/analysis/todo_anchors.py` | measurement | Deferred questions about anchors: forms exclusive to the herbal pages against Egerton 747 and Macer, texts with bursts against lm_scan and repeated sections of words of hand 2. | ZL3b-n.txt, plants/identifications.tsv, burst_scan.tsv | todo_anchors.tsv | P39, P40, P41 | 2 |
| `scripts/archive/analysis/todo_debts.py` | measurement | Measurement debts from TODO section 9: writing rules of hand 4, seriation of folios, spread of facts by the sieve, similarity of A and B, share of labels in the text, unevenness of frequent syllables. | ZL3b-n.txt, period/*.txt, facts | todo_debts.tsv | H13, H14, H15 |  |
| `scripts/archive/analysis/todo_parallels.py` | measurement | Checks of the parallel places from parallels.py: the same search on real texts, on the output of the generator gen_e, agreement of places on one folio and what changes in imprecise pairs. | transcription, parallels, gen_e | stdout | F21 |  |
| `scripts/archive/analysis/todo_scripts.py` | measurement | Five deferred questions about writing systems, the cipher of the head and the sieve of facts: a measure of word order that does not go blind in a script with free forms, and a measure over the seam on hands 1 to 3. | transcription, facts, lm_gain | todo_scripts.tsv | - |  |
