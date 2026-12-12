# 2026-10-08 scribe_transitions

```toml
jmeno = "scribe_transitions"
datum = 2026-10-08
datum_zdroj = "git: commit a01451a8, which added the oldest file"
rodina = ""
co = "Can the transitions in the text of one scribe be found on the wheel?"
otazka = "What follows what in the text of one scribe, laid beside the wheel of f57v (RemoteFox, 8 Oct 2026, hypothesis 7 of remotefox_analyza_kola.md: \"run the output of the same scribe and make the statistics of the transitions, then try to find them in the wheels, whether I see something there once I see all the starts of the word, all the roots, all the endings\")"
mira = "For a cell: how many times it was seen over what the product of the shares of its row and column gives. A cell seen and expected fewer than FLOOR times is not shown. For a table: the bits its row and column share, above the same table with its columns dealt anew SHUFFLES times."
nula = "not written"
kontrola = "not written"
skript = "scripts/figures/scribe_transitions.py"
skripty = ["scripts/figures/scribe_transitions.py"]
commit = "a01451a8"
verdikt = "with reservations"
vysledek = "The groundwork (starts, cores and endings with counts, and heat maps of the transitions for hands 1, 2, 3 and 5, 86 pictures in `images/spojeni/`) is done; a diagonal in the row order is not there in the transitions. For the fourth ring the test does not see a planted rule even in half of the pairs (14.3 %), so it is open there. · I74: Transitions in the text of one scribe do not add up to a diagonal in the row order of the wheel (weak); for the fourth ring the test does not see (open); the groundwork for looking is in `docs/pozorovani/spojeni_prechody.md` (seam of hand 1 in the row order: on the best shifted diagonal 20.5 % of the excess, with a random order of signs along the row 21.7 %, as much or more 54.6 %; in the order of the 4th ring 7.7 % against 8.6 % (64.8 %); the rarest of 64 combinations 11.8 %. Between the signs of the row lies 46 % of the excess of the seam of hand 1 (hands 2 and 3: 22 and 28 %). A band of one place around the diagonal in the 4th ring: hand 2 14.7 % against 7.2 % (3.5 %; carried by `r`→`a` 37.9 %, `y`→`l` 16.3 %, `l`→`k` 10.8 %), hand 1 not (45 %). Pairs of marks inside the words of hand 1 (without the first lines of paragraphs, hence different counts than in I76): `od` 712 (expected 231), `ol` 1,586 (460), `ar` 400 (146), `ok` 1,080 (349); at the seam `o`→`l` 39 (4.1), `o`→`k` 70 (23.8). Of the 65 words of the wheel 22 have a core that hand 1 never writes)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Can the transitions in the text of one scribe be found on the wheel?; docs/fakta/fakta.toml I74"
fakta = ["I74"]
soubory = ["scribe_transitions_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Can the transitions in the text of one scribe be found on the wheel?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [scribe_transitions_run.txt](scribe_transitions_run.txt).
