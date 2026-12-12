# How to make a check: box 6, `box.control`

**Every new family, measurement or sieve does its check with planted text through here, not with its own skeleton.** The family supplies only the **measure** (data → numbers) and for a plant a **generator** (plaintext → ciphertext). The box does the rest: the plant in the manuscript mode, negative machines within the plant, nulls by the same code, the manuscript through `box.sources`, a verdict rule written in advance with a sha256, the power of the test and the verdict as a word.

Why: twice a check passed only by its construction. The brute force s3c drew foreign pieces outside the table and let a state slip through (FAKTA I199); the sieve selected the kept set by plants of the same scribe model and within the plant let a scrambled machine through, 9 of 23 (I205). The skeletons of plants, nulls and negative checks were written anew every time (plant W, K1–K4, NEG/POS/MOVE, RATIO).

- **Only local for now.** The code bundle for the pool does not carry the subfolder `scripts/box/`; a pool job must not stand on `box.control` until the runner can handle the subfolder (step 1 of the data architecture design).
- Data only from `box.sources` (manuscript, corpora); the default reading is RemoteFox's.

## What you supply, what you get

| you supply | you get |
|---|---|
| `measure(data, rng) -> dict` (or a dataclass): the numbers of one item; either with its own null and `z`, or only a value and the box makes the null (`value=`, `null_draws=`) | every row measured by the same code: plant, negative machines, nulls, manuscript, rows next to it (rs_hook), additional rows |
| `generate(plant, rng) -> Written`: what the mechanism of the family does with the plaintext (from `plant.plain`, `plant.layout` through `control.write(...)` with its own encoder, or by editing `plant.base`) | a plant in the shape of the manuscript: Latin (and other languages) from `box.sources.corpora` on the lines, paragraphs and pages of a hand, start of the seam in the share φ, ~4 % local errors of the scribe, optionally foreign pieces `F` |
| `Rule`: the condition of the verdict (`"z >= 3"`), checks (`Check`), power (`Power`), the prediction in words | the header of the printout BEFORE the measurement: the registration (rule, the measure and its sha256, the script and its sha256, seed, plant, fingerprint of the sources `sources.fingerprint()`: alphabet and the sha256 of the reading layer) with a sha256 and a UTC time; the verdict rejects another rule; a new canon or reading = a new registration, the checkpoint of the old one is not resumed |
| | a table (candidates as median [min max] over texts), checks pass / FAIL, power on every unit, **a verdict as a word** |

Verdicts (in English in the printout): `holds`, `no`, `weak`, `undecided`, `control failed`.

- **Unit** (hand, set of pages): `holds` when the condition holds; otherwise `no` only if the test has power (`Power`) on that unit, otherwise `weak`; without a declared power never `no`. NaN = `undecided`.
- **Overall:** if a check failed, `control failed` (the words of the units are printed but are not a verdict); otherwise the word of the units when they agree, otherwise `undecided`.
- **Power:** the effect to catch E = `share` × the median `effect` of the reference candidate (typically a plant); on a unit with a null sd s and a threshold t the power is Φ(|E|/s − |t|) and the effect visible with power 0.8 is (|t| + 0.84) · s, printed also as a share of the plant.

## Template of a new family

```python
"""Question, measure, null, control (box.control), what merges. Run from data/: PYTHONPATH=../scripts python ../scripts/my_family.py"""
from box import control
from box import sources

HOLDS = "z >= 3"
NEGATIVES = ("garbled", "blind", "noise", "book words")          # machines that MUST fail
RULE = control.Rule(
    holds=HOLDS,
    checks=control.standard_checks(HOLDS, NEGATIVES, nulls=("words",)),   # plant in >= 90 % of texts, the others in <= 10 %
    power=control.Power(effect="excess", sd="null sd", reference="plant", share=0.25),   # the box's null: null mean, null sd, excess, z
    show=("value", "excess", "z"),
    prediction="plant z >= 3, negatives under, the hands ...",           # in advance, in words
)

def measure(text: control.Written, rng) -> dict:                  # THE ONLY measure, the same everywhere
    return {"value": ...}

def encode(word: tuple[str, ...], place: control.Place) -> tuple[str, ...]:   # the family's mechanism: letters -> units
    return ...

SPEC = control.PlantSpec(language="latin", shape="hand 2")
hands = control.hands()                                           # box.sources, MDL reading by type, 10,000 tokens per hand
run = control.Control("my_family", RULE, measure, seed=1, spec=SPEC, script=__file__)
print(run.header(sources.banner(*hands.values())))               # NOTHING is measured before the header
book = control.Book.of(hands, run.rng)

def generate(plant: control.Plant, rng) -> control.Written:       # plaintext -> ciphertext
    return control.write(plant.plain, plant.layout, encode, plant.cipher, book, SPEC, rng)

control.standard(run, SPEC, generate, hands, book, NEGATIVES, ("words",), value="value", null_draws=19, null_kind="pages")
print(run.report())
```

What `standard()` does: for every text a plant, every negative machine **within the plant** (the same plaintext, lines, start of the seam and errors; only the mechanism differs), every null of the plant, then every hand. A measure that compares a text with a target (bands of the manuscript): `target=True` and `measure((text, target), rng)`; the box then measures within the plant (target = the plant's own text, a second draw of the same machine and scribe) and within the manuscript (target = the hand of the shape) and `standard_checks(..., target=True)` requires failure in both (I205). The rows of the manuscript for a measure with a target are added by the family itself (what a machine writes from which text is its question).

A freer flow (order by the old script, own candidates): `run.candidate(name, text, data)`, `run.manuscript(unit, data, verdict=True)`, `run.post_hoc(...)`, `run.null(row, null_data, value)`; the model is both examples.

## Parts

| what | call | note |
|---|---|---|
| hands of the manuscript | `control.hands(size=10000, which=("1","2","3"), alphabet=sources.CANON)` | `box.sources.pages` (layer noise), reading by type by the MDL inventory `cipher_units.segment` over the whole hand; `sources.RS_HOOK` next to it |
| plant | `control.PlantSpec(...)`, `control.Book.of(hands, rng)`, `control.plants(spec, book, hands, rng)` | plant W: letter → one of the 30 most frequent units, the start of the seam from the table of the manuscript fixed by the last unit, φ 0.5, errors 0.04 |
| writing with its own encoder | `control.write(plain, layout, encode, cipher, book, spec, rng)`; `encode(word, place) -> units`, `place.previous / page / paragraph / index` | the start of the seam, local errors and foreign pieces are added by the writing |
| negative machines | `control.negative(name, plant, book, spec, rng)`; `control.NEGATIVES` | `base` (plant W without the family's mechanism), `substitution`, `garbled`, `blind`, `noise`, `book words`, `bigram words` |
| nulls | `control.null_text(text, kind, rng)`; `control.NULL_KINDS` | `words`, `words in line`, `words in page`, `units`, `units in text`, `pages` |
| rule | `control.Rule`, `control.Check(name, candidates, "z >= 3", "median" / "every" / "at least 0.9" / "at most 0.1")`, `control.Power` | condition `key op number`, `|key|` = absolute value; `"*"` = all rows except the additional ones |
| run | `control.Control(name, rule, measure, seed, spec, script)`, `.header()`, `.verdict()`, `.report()` | `run.rng` = the stream of the family and of the box in the order of calls; `run.side_rng` for additional rows (they do not move the registered numbers) |
| streams per unit | `control.Control(..., streams="row")`, `run.stream(*parts)`, `box.control.streams` (`rng`, `np_rng`, `seed_of`) | every row and its null draw from their own stream derived by sha256 from the seed, the kind, the name and the text of the row: the numbers of a hand do not hang on the hands measured before it nor on the order (model `page_seed`); the family's own draws (the plant of a hand) from `run.stream("plant", d, hand)`. The mode `row` goes into the registration, the default `run` does not change the registration. The battery of analyses takes `row` (30 Oct). Salt: `with streams.salted(k):` draws everything again (both modes, `salted_seed(seed)` for a directly seeded generator; salt 0 = the registered draw unchanged, the salt goes into the registration); the battery thus repeats a check on the boundary (31 Oct, `box.result`, Borderline check) |
| verifying a printout | `control.verify_header(text)` | recomputes the sha256 of the registration from the header; an edited header = `ValueError` |

**Scribe errors only local** (canon `voynich`, "The scribe is a human without compute"): in the share `errors` of words one of thirds: a wrong unit, an omitted unit inside a word (the stream goes on, the start of the next word is read from what was written), a wrongly drawn start. `error_kind` other than `local` = `ValueError`. **Foreign pieces** only "as they fall" (`foreign_draw="any"`); `avoid` = `ValueError` (I199). A family of a partial cipher must give `foreign` explicitly in the band of the manuscript, the default is 0.

## What the box does not do

- it does not choose the measure or the prediction and does not check that the negative machines make sense for your measure: for the abbreviation law texts without content have the law too (an example below), so there the only negative is the null. Choose what must fail and write it into the rule;
- it does not check the order of computation (the manuscript may be measured before the plants, as in the night scripts); it checks that the rule is in the header before the first measurement and that the verdict takes exactly that rule;
- it does not compute progress for the dashboard or a checkpoint; the progress of a long run is reported by the script itself through `box.report` (`scripts/box/report/README.md`);
- it does not yet read its alternatives `{a|b}` beyond the main form of a word (like the night scripts): MDL takes one form per occurrence.

## Examples (regression of the night printouts)

| example | what is from the family | what is from the box | matches |
|---|---|---|---|
| `examples/abbreviation_law.py` | the measure (Spearman of the log frequency of a type × length, lengths permuted between types), word length | hands also with rs_hook, 25 Latin + 18 Italian texts from `box.sources.corpora`, POS (every Latin text from < −3) and NEG (|mean of the null| ≤ 0.01 everywhere), power, verdict | all numbers of the printout `data/abbreviation_law_run.txt`; verdict `holds` (hands from −16.1 / −10.7 / −13.6) |
| `examples/page_e_given_skeleton.py` | the measure I(count of `e` in the core; page \| word without `e`) with its own null, the generator of the setting `gallows_e_setting.set_core_e` | hands, plant W on the lines of hand 2 (25 Latin texts), K1–K4, power, verdict | all numbers of the printout `data/page_e_given_skeleton_run.txt`; verdict `holds` |

```
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.control.examples.abbreviation_law
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.control.examples.page_e_given_skeleton
```

Additionally (a side stream, outside the rule): for the abbreviation law plant W also has the law (ρ −0.28), `garbled` (−0.29), words from a bigram of units without content (−0.42) and plant W with units dealt across the text (−0.35); for `page_e` `book words` fails (z −0.1), as it should.

## Files

| file | what it does |
|---|---|
| `text.py` | `Written`, `hands()`, `lay_out()` |
| `plant.py` | `PlantSpec`, `Book`, `Cipher`, `plants()`, `write()`, `scribe()` (local errors, foreign pieces), `plain_words()` |
| `negatives.py` | negative machines within the plant, `null_text()` |
| `rule.py` | `Condition`, `Check`, `Power`, `Rule`, sha256 of the registration, `verify_header()` |
| `run.py` | `Control` (header, rows, checks, power, verdict, table), `standard()`, `standard_checks()` |
| `examples/` | two night measurements through the box |

Tests: `tests/box/test_control_rule.py` (a rule in advance cannot be overwritten, power, verdicts), `test_control_plant.py` (only local errors, plant W bit for bit like `word_order_operations`, nulls keep the shape, negatives within the plant), `test_control_standard.py` (the plant passes, negatives fail, a blind measure = `control failed`, both frames for a measure with a target), `test_control_examples.py` (integration: both examples on the numbers of the printouts).

## Pulled out in phase 1b of the refactoring (30 Oct 2026)

| module | what | from |
|---|---|---|
| `information` | `conditional_mi` (I(value; page \| word)), `conditional_entropy`, `cross_word_correlation` | `page_e_given_skeleton.py` |
| `page_value` | the value of a token as a property of the page: `Token`, `groups_of`, `options`, null `deal`, plant `page_plant`, scribal `slips` (`ERRORS`) | `bench_shape_page.py` |
| `null_readings` | null `permuted` (words shuffled within a page between words with the same margins), which the skill prescribes | `null_readings.py` (archive) |
| `dealt_values` | nulls "a value dealt among words of the same group (stem, body) with a held neighbour": `Words.of`, `groups` (within a page / paragraph / line; holds the stem before, the stem after, both, the position in the line, its own column as a seam), `dealt`, `turned` (turned batches), `shifted_breaks` (shifted boundaries of lines and paragraphs), `movable`; every draw carries `moved` | `workbench/b0/2026-12-04_{uprava,retez,fraze,konec,vlozene_o}` (a copy, 4 Dec 2026) |
| `line_nulls` | nulls for a reader "word = one value": `inner_order` (the words of a line in a new order, the first and the last in place), `dealt_classes` (classes dealt among word types, the sizes of classes hold; says whether anything stands on the cut into classes), `subset_like` (a random subset of types with the same number of types and the same frequency profile as the selected one; for a sieve that selects words by a feature) | `tests/box/test_control_line_nulls.py`; 5 Dec 2026 |
| `section_nulls` | nulls for a text cut into sections (paragraphs, lines, pages, blocks of f66r), when the measure gives a section its own setting: `turned` (the words of a page turned along its sections by a number of words that leaves the sections as few as possible the same; sizes and places of sections and the word order hold, only which words stand in which section is gone), `purity`, `dealt` (the signs of sections dealt among sections). On a text written with one key `turned` comes out a hair below the text (the seam of the turn), so next to the rank the distance from the median of the draws is read too | |
| `seam_shuffle` | null `seam_shuffle` (holds the seam: words shuffled within a page with the same first and last glyph) | `order_beyond_seam.py` (archive) |

Example: `from box.control.seam_shuffle import seam_shuffle; null = seam_shuffle(pages, random.Random(seed))`.
