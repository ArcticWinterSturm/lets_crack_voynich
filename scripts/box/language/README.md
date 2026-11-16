# Jazyk rukopisu: `box.language`

Rukopis v abecedě kola: jednotky, slova a řádky, jejich informace, šev a pořadí slov. Fáze 1b refaktoringu (30. 10. 2026) sem přenesla jména, která živý kód bral z analýz a archivovaných modulů; těla doslova. Fáze 2 sem dá celé moduly (`lines`, `word_parts`, `language_model`, `metrics`, `cipher_units` …).

## Jak to zavolat

```python
from box.language import word_order
from box.language.edit_distance import edit_distance

hands = word_order.manuscript_hands()          # ruce 1, 2, 3 v jednotkách (Written), prvních SIZE tokenů
print(edit_distance(("o", "k", "e"), ("o", "k")))  # 1
```

## Moduly

| modul | co | odkud |
|---|---|---|
| `word_order` | operace šifry, které smažou vazbu slovo → slovo: `BookWords`, `Cipher`, `Slot`, `build`, `lay_out`, `Written`, `with_errors`, `reorder`, `shuffled_across`, `manuscript_hands`, míry `measure_text`, `f1_gain`, `seam_bits`, `slot_links`, `page_colour`, `r_squared`, výpis `report_fit`, `print_summary` | `word_order_operations.py` |
| `bench_seam` | síto lavice na začátku slova (I330) pro cokoli, co píše text: `manuscript`, `starts_of`, `profile_of` (podíl lavic po `n`, `r`, `s`, po `y`, `o` a na začátku řádku), `passes`, `distance`, kontrola `planted` (lavice losované podle pravidla) a `shuffled` (slova stránky zamíchaná) | nové 16. 11. 2026 |
| `seam_table` | tabulka švu v abecedě kola: `Reader`, `Text`, `ring_items`, `groups`, `fit`, `FLOOR`, `show` (čte tabulku prstenců sám) | `seam_table_canon.py` |
| `link_bound` | vazba slov bez okrajů řádku: `Coded`, `deal`, `on_lines`, `trimmed`, `LETTERS17`, `FOLD17`, `ROW_PLACES` | `word_link_bound.py` |
| `e_state` | počet `e` jako vlastnost stránky: `Token`, `measure`, `controls`, `SHOW`, `SKELETON_SHARE` | `e_state_mark.py` |
| `e_words` | slova rozebraná na kostru a `e`: `parse`, `words_of`, `tokens_all`, `rs_merged` | `e_state_mark.py` |
| `i_tokens` | počet `i` rodiny `a` jako token: `tokens_of`, `FAMILY` | `i_state_mark.py` |
| `reading_units` | `Reading`, `core_span`, `unit_kind` | `lamac_ramstav.py` (archiv) |
| `unit_stream` | rukopis jako proud jednotek: `unit_stream`, `alphabet_words`, `plain_chunks`, `wheel` (čte `data/period` sám) | `sieve_grammar.py` (archiv) |
| `canonical_units` | `canonical_units` slova v kanonu | `sieve_targets.py` (archiv) |
| `edit_distance` | `edit_distance` dvou slov | `burst_structure.py` (archiv) |
| `word_classes` | třídy slov výměnným algoritmem: `exchange`, `fallback`, `K` | `class_search.py` (archiv) |
| `bigram_gain` | `gain` bigramu na vzdálenost nad unigramem | `ending_channel.py` (archiv) |
| `stream_bits` | `stream_bits` proudu jednotek bez a s kontextem | `information_budget.py` (archiv) |
| `padding` | dětský kód `la_ma` | `padding.py` (archiv) |

Moduly `seam_table` a `unit_stream` otevírají surový zdroj samy; rohatka `tests/box/test_sources_only_door.py` dnes `box/` neprochází (fáze 2: sken do hloubky).
