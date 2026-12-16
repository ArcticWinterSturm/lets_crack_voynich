# Language of the manuscript: `box.language`

The manuscript in the wheel alphabet: units, words and lines, their information, the seam and the word order. Phase 1b of the refactoring (30 Oct 2026) brought here the names that live code took from analyses and archived modules; bodies verbatim. Phase 2 will put whole modules here (`lines`, `word_parts`, `language_model`, `metrics`, `cipher_units` …).

## How to call it

```python
from box.language import word_order
from box.language.edit_distance import edit_distance

hands = word_order.manuscript_hands()          # hands 1, 2, 3 in units (Written), the first SIZE tokens
print(edit_distance(("o", "k", "e"), ("o", "k")))  # 1
```

## Possible extra letters at paragraph and line starts

To find `pdaiin` and `ydaiin` beside independent `daiin`, run this from the repository with `PYTHONPATH=scripts`.

```python
from box import sources
from box.language import attached

hits = attached.candidates(page="f66r", base="daiin")
print(sources.banner(hits))
rows = attached.evidence()
for hit in hits:
    row = rows[hit.location]
    print(hit.location, hit.scope, hit.word.written, hit.letter, hit.base)
    print(row["gallery"], row["base_gallery"])
```

- `attached.candidates()` reads the existing A21 marks from unmodified ZL words through `box.sources`. Optional filters are `page`, `letter`, `base` and `scope`. Use `scope="paragraph"` for the 324 paragraph starts or `scope="line"` for the 801 other line starts. The split is a hypothesis. The original `hit.word` retains its spelling, readings and source.
- `attached.evidence()` needs the full repository. It indexes the [published table and field guide](../../../data/results/2026-12-16_attached/README.md) by location. Load it once per analysis. All values are strings. Use `row["place"] == "1"` for the 4,130 original openings, including non-matches. E14 also checks 44 later positions after unreadable words. Compare `row["a21"] == "1"` and `row["e14"] == "1"` separately.
- A sign on a RemoteFox word refers to ZL at the same locus. For example, ZL has `saiir` at `f66r.71.1` and RemoteFox gives `{r|s}aiir`. Never strip the sign from a different transcription or from an already shortened word.

## Modules

| module | what | from |
|---|---|---|
| [`attached`](attached.py) | Possible extra letters at paragraph and line starts. Use `candidates()` for A21 and `evidence()` for the A21 and E14 comparison with gallery links. | `box.sources.Word.sign` and the published opening table |
| `word_order` | cipher operations that erase the word → word link: `BookWords`, `Cipher`, `Slot`, `build`, `lay_out`, `Written`, `with_errors`, `reorder`, `shuffled_across`, `manuscript_hands`, measures `measure_text`, `f1_gain`, `seam_bits`, `slot_links`, `page_colour`, `r_squared`, printout `report_fit`, `print_summary` | `word_order_operations.py` |
| `bench_seam` | bench-gallows sieve at the start of a word (I330) for anything that writes a text: `manuscript`, `starts_of`, `profile_of` (share of benches after `n`, `r`, `s`, after `y`, `o` and at the start of a line), `passes`, `distance`, check `planted` (benches drawn by the rule) and `shuffled` (words of the page shuffled) | new 16 Nov 2026 |
| `seam_table` | table of the seam in the wheel alphabet: `Reader`, `Text`, `ring_items`, `groups`, `fit`, `FLOOR`, `show` (reads the ring table itself) | `seam_table_canon.py` |
| `link_bound` | word linkage without line margins: `Coded`, `deal`, `on_lines`, `trimmed`, `LETTERS17`, `FOLD17`, `ROW_PLACES` | `word_link_bound.py` |
| `e_state` | the count of `e` as a property of the page: `Token`, `measure`, `controls`, `SHOW`, `SKELETON_SHARE` | `e_state_mark.py` |
| `e_words` | words parsed into skeleton and `e`: `parse`, `words_of`, `tokens_all`, `rs_merged` | `e_state_mark.py` |
| `i_tokens` | the count of `i` of the `a` family as a token: `tokens_of`, `FAMILY` | `i_state_mark.py` |
| `reading_units` | `Reading`, `core_span`, `unit_kind` | `lamac_ramstav.py` (archive) |
| `unit_stream` | the manuscript as a stream of units: `unit_stream`, `alphabet_words`, `plain_chunks`, `wheel` (reads `data/period` itself) | `sieve_grammar.py` (archive) |
| `canonical_units` | `canonical_units` of a word in the canon | `sieve_targets.py` (archive) |
| `edit_distance` | `edit_distance` of two words | `burst_structure.py` (archive) |
| `word_classes` | word classes by the exchange algorithm: `exchange`, `fallback`, `K` | `class_search.py` (archive) |
| `bigram_gain` | `gain` of a bigram at a distance over the unigram | `ending_channel.py` (archive) |
| `stream_bits` | `stream_bits` of the unit stream without and with context | `information_budget.py` (archive) |
| `padding` | child code `la_ma` | `padding.py` (archive) |

The modules `seam_table` and `unit_stream` open the raw source themselves; the tripwire `tests/box/test_sources_only_door.py` does not walk through `box/` today (phase 2: a deep scan).
