# Refactoring scripts/: manifest (phase 0)

State of 29 Oct 2026. Nothing has been moved; this is only sorting. Every file in the top level of `scripts/` (605 `.py`, 4 `.c`, 14 `.json`, 13 `.md`) and the folders `dev/`, `wheels_decryption/` has a row in `docs/distributed/refaktor/manifest.toml` (target, reason, last change, importers, pool, tests, FAKTA, borderline, what to pull out into the box); tests are there too as `[[test]]`. The import graph comes from the AST and counts only the names that are really used.

## Counts by target

| target | files |
|---|---|
| `archive/analysis` (old measurements) | 283, of which 16 with `prepsat = true` |
| `archive` (crackers, generators, tools, dead families, their data) | 178 |
| `figures` | 41 |
| `analysis/*` | 55 |
| `box/*` (whole modules) | 36 |
| `toplevel` | 14 (`lamac_queue.py` and 13 `.md` registers) |
| `pool` | 12 |
| `wheel_vm` | 11 |
| `bruteforcers/*` | 5 |
| `tools` | 3 |
| `smazat` | 0 (there is no empty or duplicate file here) |

There are 62 borderline cases (of which 13 are `.md` registers).

## analysis/ (55)

- **stranka** (14): `bifolio_page_memory`, `e_i_one_knob`, `e_state_mark`, `f66r_column_e`, `gallows_e_setting`, `i_state_mark`, `minim_agreement`, `page_autocorrelation`, `page_colour_core_echo`, `page_colour_slots`, `page_e_given_skeleton`, `page_turn_jump`, `peel_page_layer`, `wheel_e_inverse`
- **kolo** (13): `beak_window_words`, `f76r_ruler_line`, `jump_map`, `wheel_atlas`, `wheel_atlas_page_turn`, `wheel_atlas_rules`, `wheel_coverage_bound`, `wheel_inversion_seam`, `wheel_letter_turn`, `wheel_ring_state`, `word_start_beaks`, `word_start_likelihood`, `word_start_ring`
- **lavice** (8): `bench_event`, `bench_neighbours`, `bench_reading_axis`, `bench_shape_page`, `bench_switch`, `bench_three_forms`, `bench_written_out`, `neighbour_wheel_steps`
- **sev** (5): `seam_row_step`, `seam_table_canon`, `seam_without_state`, `word_link_bound`, `word_order_operations`
- **slovo** (4): `abbreviation_law`, `codeword_grammar`, `icount_instruction`, `low_entropy_substitution`
- **q** (4): `q_anchor_sieve`, `q_origin`, `q_quarter_sign`, `qo_after_y_pages`
- **popisky** (4): `label_state`, `rosette_known_text`, `rosette_path_reverse`, `rosette_roman_read`
- **f66r** (3): `column_char_line_info`, `line_sign_turn`, `qline_moves`

All 55 read through `box.sources`, `canon_alphabet`, `page_readings` or `cipher_units` / `core_vocabulary` (over the canon), were changed after 19 Oct, and their FAKTA stand in `smer.md`, `remotefox_sifra_zjisteni.md` or are ✔ from the last few days.

## box/

Whole modules (36):

- **sources** (8): `canon_alphabet`, `corpus`, `q_marker`, `pages`, `page_readings` (+ `page_readings.json`), `reading_templates`, `f57v_glyph_angles` (measures the data that `box.sources.wheel` reads)
- **wheel** (3): `f57v_reading`, `f57v_drawing`, `figure_parts`
- **language** (17): `lines`, `word_parts`, `language_model`, `lm_gain`, `metrics`, `markov_match`, `variants`, `merge_test`, `kt_rule`, `substitute`, `word_link`, `cipher_units`, `cipher_units_slots`, `core_vocabulary`, `syllable_id`, `endings`, `burst`
- **plaintext** (4): `period_battery`, `real_scripts`, `forward`, `self_citation` (Timm)
- **score** (3): `geo_readback_floor`, `geo_readback2_floor`, `geo_readback3_floor` (`wheel_vm_power_merge` stays in `wheel_vm/`, see borderline)
- **control** (1): `page_seed`
- **job, native, memory**: no whole module at all. `box/job` gets the job helpers pulled out of `lamac.py` (checkpoint, status, `bundle_file`, `pid_alive`); `box/native` and `box/memory` are new code (of the four patterns `X.c + X_lib.py + build_X.py`, one is locked in `wheel_vm/` and three belong to dead families).

Names pulled out (field `vytahnout`; the module then goes to its target without them): into **wheel** from `geo_readback` (41: `World`, `Page`, `WheelTable`, `Machine`…), `geo_readback2` (14), `icount_instruction`, `wheel_atlas`, `lamac_kolo.load_rings`, `wheel_programs.Wheel`, `f57v_device.fold`; into **language** from `word_order_operations` (25), `seam_table_canon`, `word_link_bound`, `e_state_mark`, `sieve_grammar`, `lamac_ramstav` (`core_span`, `unit_kind`, `Reading`), `class_search` and five others one name each; into **sources** from `unglued` (6, splitting of glued words in `corpus`), `label_pages.read`, `slot_rings.cut`; into **plaintext** from `geo_readback` (`LatinModel`, `PLANT_TEXT`, `fold`, `letters_back`…); into **score** from `geo_readback`, `wheel_e_inverse` (sigma bands), `lamac_view.piece_verdict`; into **control** from `page_e_given_skeleton`, `bench_shape_page` and the nulls that the skill prescribes: `order_beyond_seam.seam_shuffle`, `null_readings.permuted`; into **figures** the helpers of the figure libraries from `wheel_device_trial`, `wheel_device_step2`, `f66r_wheel_match`.

## Live outside analysis and box

- **bruteforcers/geo_readback**: `geo_readback`, `geo_readback2`, `geo_readback3`, `geo_readback_qonly_probe`; **bruteforcers/label_readback**: `label_readback`
- **wheel_vm** (11, unchanged until VM2): `wheel_vm`, `wheel_vm.c`, `wheel_vm_lib`, `build_wheel_vm`, `wheel_vm_power`, `wheel_vm_power_merge`, `wheel_vm_power_rerank`, `wheel_vm_power_rerank_probe`, `wheel_vm_known`, `wheel_vm_known_scribe`, `wheel_vm_bench`
- **pool** (12): `lamac_api`, `lamac_api_setup`, `lamac_bootstrap`, `lamac_dashboard`, `lamac_deploy`, `lamac_put_aside`, `lamac_view`, `lamac_metrics`, `lamac_pull`, `move_pool_outputs`, `pool_outputs`, `box_bundle_probe`
- **tools** (3): `build_site`, `clean_sync`, `corpus_table`
- **figures** (41): figure libraries (`f57v_turntable`, `f66r_figure`, `theory_page_figures`, `f57v_virtual_wheel`, `label_pages`) and the pictures that stand only on them, on the box and on `f57v_strips`. 16 further pictures go to the archive together with the measurement they draw.

## Closure

Check (`manifest_check.py`, outside the repo; it recomputes the graph from the code): 638 entries for 638 files, **0 edges from live code into the archive** apart from the pulled-out names, **0 edges between target folders** apart from `box/`, 15 edges that phase 1 cuts (field `rez`: `metrics` drops 9 imports of machine tables, three `*_floor` imports of their family). Test of the opposite: `lines.py` rewritten to `archive` in a copy of the manifest gives 11 violations and exit 1.

Exceptions in the check: `toplevel` ↔ `pool` (the runner and its client), the import from `wheel_vm/` (VM2 is not touched; `q_anchor_sieve` takes its interpreter from there) and `box/control/examples`, which today import the analyses `abbreviation_law` and `page_e_given_skeleton` (in phase 1 they move next to them).

## Top 20 borderline

1. `lamac.py` → archive. It is the cracker of 13 Oct, but also the default script of a job without a prefix in `lamac_queue` and the source of `pull_checkpoint`, `put_status`, `bundle_file`, `pid_alive` for the runner, `geo_readback` and `box.report` → those go to `box/job`.
2. `geo_readback.py` → bruteforcers. At the same time it is de facto the library of the wheel world for `wheel_vm`, `label_readback` and eight analyses: of its 131 names, 51 go to the box (38 %). The other option: the whole module into `box/wheel` and wave 1 separately.
3. `metrics.py` → box/language. Only with a cut: the machine tables (`machines_*`, `cipher_family`, `facts`, `core_gain`…) go to the archive.
4. `wheel_vm_power_merge.py` → wheel_vm. The brief wants it in `box/score`, but `wheel_vm*` is locked until VM2.
5. `verify_collect.py` → archive. The brief puts it in pool, but it verifies only checkpoints of the sieve (`sieve_axes`, `sieve_pool`).
6. `word_order_operations.py` → analysis/sev. Eight page analyses take 25 of its 58 names; maybe straight into `box/language` as a whole.
7. `fingerprints.py` → archive. The voynich skill (Canon, point 3) names it as the canonical reader, but live code does not import it and `box.sources` replaced it.
8. `facts.py` → archive. The sieve of facts (FAKTA section M, `test_facts.py`); only `metrics` used it live and that is being cut.
9. `canon_recount.py` → archive/analysis (`prepsat`). It carries I169 to I171 (in `smer.md`), but stands on eight old measurements.
10. `quarter_automaton.py` → archive/analysis (`prepsat`), stands on the dead `solver_kolo` (its `Wheel` and its own `Progress`).
11. `seam_ring_place.py`, `seam_physics.py` → archive/analysis (`prepsat`), stand on the internals of `lamac_hruba` and on `solver_kolo`.
12. `order_beyond_seam.py`, `null_readings.py` → archive/analysis. The nulls `seam_shuffle` and `permuted`, which the skill prescribes, go to `box/control`.
13. `wheel_e_inverse.py` → analysis/stranka. Its sigma bands are taken by wave 2 and its floor; they go to `box/score`.
14. `label_pages.py` → figures. Its label reader `read()` reads ZL directly and belongs in `box/sources`.
15. `f57v_virtual_wheel.py` → figures. It overlaps with `box.wheel`, today only figures import it.
16. `figure_parts.py` → box/wheel. Drawing primitives under `f57v_drawing`; no other box fits.
17. `reading_templates.py` → box/sources. It is a tool (templates of his reading), but `page_readings` reads pages from it.
18. `page_seed.py` → box/control. Fixed randomness by pages; it belongs rather in control than in sources.
19. `box_bundle_probe.py` → pool. A deployment probe, nobody imports it.
20. Measurements over dead families with FAKTA in `smer.md` / `sifra_zjisteni` (16, e.g. `hruba_replace_strength` = I199, `sieve_grammar` = I205) → archive/analysis, not archive. Including 4 pictures named by the origin table in `build_site` (`grille_figures`, `mark_figures`, `mechanism_figures`, `synthesis_figures`), and 13 `.md` registers, which are regenerated after the move.

## Tests

Of the 129 files in `tests/` (1,774 tests in `--collect-only`, 93 more integration; `test_lamac_native.py` fails at collection without docker):

- **delete 59 files, 534 tests**, from the measurement of 26 Oct altogether ~580 s: all `test_kostra*`, `test_sieve*`, `test_sito*`, `test_lamac*` except `test_lamac_api`, `_bootstrap`, `_dashboard`, `_metrics`, `_queue`, `_try`, `_view`, `test_solver_kolo*`, `test_reverzni_solver`, `test_wheel_programs`, `test_key_cap`, `test_night`, `test_facts`, `test_fingerprints*`, `test_f66r_stateful_wheel`, `test_inverse_sieve`, `test_native_sieve`, `test_seam_constraints`, `test_marker_position`, `test_quarter_automaton`, `test_wheel_part_gate`, `test_wheel_ring3_parts`, `test_wheel_assembly`, `test_bench_reading`, `test_verify_collect`
- **51 stay** (they move with their subject), **9 go to the box** (`test_canon_alphabet`, `test_page_readings` → box/sources; `test_language_model*`, `test_cipher_units_slots` → box/language; `test_geo_readback_floor` → box/score; three from `tests/box`)
- **split 10**: a test of a live module that also reaches into the archive: `test_lamac_queue` (`lamac.PUSH_EVERY`…, runs `lamac_verdict.py`), `test_bundle_subdir`, `test_lamac_view` (`lamac_hruba_rank`), `test_move_pool_outputs` (`verify_collect`), `test_page_seed` (`marker_position`, `quarter_automaton`), `test_corpus` (`words_once`), `test_word_link` (`lamac_hruba.read_lines`), `test_label_readback` and `box/test_report_progress` (`lamac` as a module), `box/test_sources_parity` (comparison with `fingerprints.readings` and `f66r_wheel_match`)

Future `tests/` by groups. The times are from one measurement of 26 Oct (x86, while other agents were running); tests written later have not been measured.

| group | files | tests | unit s | integration s | unmeasured files |
|---|---|---|---|---|---|
| box (today's `tests/box`) | 13 | 100 | ? | ? | 13 |
| box/sources | 3 | 50 | 11.3 | 0 | 0 |
| box/language | 4 | 35 | 2.7 | 43 | 0 |
| box/control | 1 | 3 | 3.6 | 22 | 0 |
| box/score | 1 | 2 | ? | ? | 1 |
| bruteforcers/geo_readback | 5 | 111 | ? | ? | 5 |
| bruteforcers/label_readback | 1 | 4 | ? | ? | 1 |
| wheel_vm | 4 | 41 | ? | ? | 4 |
| pool | 6 | 438 | 4.7 | 0 | 1 |
| toplevel (runner) | 2 | 179 | 0.7 | 0 | 1 |
| tools | 1 | 6 | 0.2 | 0 | 0 |
| analysis (8 topics) | 27 | 262 | 1.1 | 0 | 23 |

No measured test that stays is over 60 s on its own; the longest are `test_language_model` (integration 43 s) and `test_page_seed` (integration 22 s). Only tests slated for deletion are over 60 s: `test_sito_stateful` (integration 174 s) and `test_lamac_sito` (73 s). 502 tests in 48 files that were not measured after 26 Oct need one `--durations` run by groups before a decision about a slow marker (I did not run it today, the pool is running).

## Links in documents

- **Markdown links into the files being moved: 0.** All 182 md links into `scripts/` point at `INDEX.md` and 12 topic pages. Those stay in place, they are only regenerated.
- **Code paths `scripts/X.py` in md: 3,438 (in 612 files)**: 1,413 in ordinary documents, 309 in `remotefox/`, 1,076 in `docs/archiv`, 640 in the topic pages. `build_site` makes links of them through the exact path; after the move they stop linking, which throws no error. Instead of rewriting, one rule in `build_site` is enough: find `scripts/X.py` by file name in the new tree. `remotefox/` is thereby left alone (nothing is written there without his instruction).
- Strings `scripts/X` in code: 216 (97 files), of which 20 in the origin table of pictures in `build_site`.

## Against the lists of 26 Oct

- Scripts: of the 535 at that time, archive → archive agrees for 301. **86 that were live then go to the archive**: mainly the families of brute force, skeletons, sieves and solver that were running then, and the generators that `metrics` pulled in (now a cut). **38 that were archive then are live**: 34 figures and figure libraries (on 26 Oct figures were taken as archive unless `build_site` table named them), `clean_sync`, `corpus_table`, `label_state`, `self_citation` (Timm, the floor of the geometric search). 70 scripts are newer than the list.
- Tests: 32 that were live then are deleted (the same families), 5 that were archive then stay (`test_cipher_units_slots`, `test_seam_row_step`, `test_seam_table_canon`, `test_wheel_atlas`, `test_wheel_letter_turn`), 37 tests are newer.

## What follows for phase 1

- Flat imports (`import lines`) stop working after the move into subfolders: 469 import edges in 271 live files and 359 in tests change. Either packages (`from box.language import lines`), or `PYTHONPATH` across all folders; this is a decision, not mechanics.
- The code bundle for the pool carries only `scripts/*.py`, `scripts/*.json` and `scripts/box/`, so `bruteforcers/` and `wheel_vm/` are not in it. `lamac_queue.SCRIPTS` builds the path as `"../scripts/" + name` and a job without a prefix runs `lamac.py` (archive).
- The origin table of pictures in `build_site` names 10 scripts that go to the archive (`grille_figures`, `mark_figures`, `mechanism_figures`, `synthesis_figures`, `machine_prism`, `machines_*`, `f57v_device`, `wheel_periods`), and seven more that go to `figures/` and `box/`: 20 paths to rewrite, the pictures stay.
