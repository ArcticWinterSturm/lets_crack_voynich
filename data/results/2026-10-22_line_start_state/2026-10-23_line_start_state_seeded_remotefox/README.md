# 2026-10-23 line_start_state_seeded_remotefox

```toml
jmeno = "line_start_state_seeded_remotefox"
datum = 2026-10-23
datum_zdroj = "git: commit 1cf09888, který přidal nejstarší soubor"
rodina = "line_start_state"
co = "The setting of a line from its start: can a reader who opens the book anywhere learn the wheel's setting at the start of a line from the text?"
otazka = "does the first unit of a line (or the extra glyph in front of its first word, I99, the letters layer of corpus.py) carry information about the REST of the line beyond what the seam and the place in the line give? A line written from one setting fixed by its start ties its first unit to the pieces of all its words."
mira = "mutual information I(X; rest symbol) in bits over the pooled pairs of a hand, minus the mean of the same over NULL_DRAWS nulls (excess), and z against the nulls' spread."
nula = "both permute X among lines, keeping every rest word at its place in its line (the place in the line held by construction): seam = within (first line of a paragraph or not, the last coarse symbol of the line's first word): holds the seam from word 1 to word 2 and the paragraph's opening line; page = within the page: holds what a page shares (topic, a page's setting, the hand's habits on that page); both = within (page, class of the last symbol of word 1: y, ...n, l, r, s, other): holds the two at once (added after the first run: each single null holds one path only, and a page-set plant passes the seam null at z 11). The condition asks for excess over all three: a line's own setting is neith…"
kontrola = "a planted text from sieve_grammar (shape of hand 2's even pages): the machine in2sign twin out4spoke with the indicator rule (a row sign glued in front of the line sets the turn, every word written from it), nulls F 0.3 inside words, the generator's scribe errors (4 % of letters), then transcription errors on the coarse symbols: 3 % replaced by a random symbol, r <-> s swapped at 25 %, i n <-> n at 25 %. It must be found (excess over both nulls, z > 3, hooks off and on); the same text with X shuffled across all lines must not; a machine with no setting at all (driver none) must not; a machine set by the page (driver page) must not pass the page null. What RemoteFox said vs what the agent ad…"
skript = "scripts/archive/analysis/line_start_state.py"
skripty = ["scripts/archive/analysis/line_start_state.py"]
commit = "1cf09888"
verdikt = "s výhradou"
vysledek = "I159: První znak řádku nese stav pro zbytek řádku: v rukou 1 a 2 slabě, v ruce 3 ne (jednotky slov 3 a dál nad nulou švu: ruka 1 +0,0045 až +0,0056 bitu (z 3,4 až 4,5), ruka 2 +0,0071 až +0,0079 (z 5,3 až 6,6), ruka 3 +0,0005 až +0,0017 (z 0,4 až 1,5); se čteními RemoteFoxe ruka 1 +0,0044 až +0,0056, jinak stejně; nad nulou stránky i oběma zároveň drží; síla pětina až dvě pětiny zasazeného indikátoru (+0,0207))"
zdroj_vysledku = "docs/fakta/fakta.toml I159"
fakta = ["I159"]
soubory = ["line_start_state_seeded_remotefox_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

The setting of a line from its start: can a reader who opens the book anywhere learn the wheel's setting at the start of a line from the text?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [line_start_state_seeded_remotefox_run.txt](line_start_state_seeded_remotefox_run.txt).
