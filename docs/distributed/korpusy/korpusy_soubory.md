# Korpusy: s čím rukopis porovnáváme

Stav k 13. 10. 2026. Čísla jsou opsaná z disku a ze skriptů; konstanty jsou jmenované tak, jak stojí ve skriptu.

## Rukopis

| soubor nebo funkce | co to je | kdo to čte |
|---|---|---|
| `data/ZL3b-n.txt` | přepis ZL3b (23 753 slov podle `wc -w`, tj. i se značkami); nikdy se nepřepisuje | 77 skriptů (přímo), mj. `scripts/lines.py`, `scripts/corpus.py` |
| `data/ZL3b-n_normalized.txt` | kopie přepisu se znaky přečtenými ze skenů jako jiné znaky (`g`→`m`, holé `h`/`c`→`e`, `I`→`e`, `b`→`in`, `u`→`an`, `j`→`d`, `z`→`?`); vzniká `scripts/archive/normalized_transliteration.py` | `scripts/archive/analysis/hidden_space.py`, `scripts/archive/analysis/state_key_content.py` |
| `data/corpus/tokens.tsv` | všech 39 026 slov s polohou a vrstvami úprav; staví `scripts/corpus.py` | 81 skriptů přes `corpus` / `metrics` |
| `corpus.LAYERS` | `unreadable`, `noise`, `letters`, `careful`, `loose`, `pieces`, `standing`, `bucket`, `ends`, `merged` | `corpus.words_of(token, layers)` |
| `corpus.STACKS` | 10 složenin vrstev: jak je psán, bez šumu, bez znaků navíc, opatrně rozdělený, volně rozdělený, na samostatná slova, bucket korpus, do konce, jen opatrný řez, jen volný řez | `scripts/metrics.py` |

Podoby, vrstvy a jejich kontroly: [korpusy](docs/distributed/korpusy/korpusy.md), [normalizovaný korpus](docs/pozorovani/normalizovany_korpus.md), [bucket korpus](docs/pozorovani/bucket_korpus.md), [odlitý korpus](docs/pozorovani/odlity_korpus.md), [krajní korpusy](docs/pozorovani/krajni_korpusy.md), [audit verzí](docs/pozorovani/audit_verzi_korpusu.md).

## Srovnávací texty

- `data/period/`: 677 textů, 88 jazykových skupin, 40,4 milionu slov. Skupina = název souboru před prvním podtržítkem. Tabulka po skupinách: [JAZYKY](docs/distributed/korpusy/jazyky_skupiny.md) (generuje `scripts/tools/corpus_table.py`).
- Do skenů po jednotlivých textech (`scripts/archive/analysis/lm_scan.py`, `scripts/archive/analysis/burst_scan.py`, `MINIMUM` = 12 000 slov) jde 509 textů, 168 je pod prahem.
- Vzorky po skupinách (`period_battery.load_period_samples`): `SAMPLE` = 30 000 slov na skupinu v kusech po `CHUNK` = 2 000; text kratší než `CHUNK` se vynechá (29 textů).
- Mimo `data/period/` leží 13 starších textů: `data/italian_boccaccio.txt`, `latin_caesar.txt`, `spanish_lucanor.txt`, `czech_dalimil.txt`, `czech_babicka.txt`, `german_ackermann.html.txt`, `hungarian.txt`, `finnish.txt`, `basque_gero.txt`, `occitan.txt`, `catalan.txt`, `hebrew.txt`, `arabic.txt` (a `arabic.tar.gz`, `hebrew.tar.gz`). Čtou je mj. `scripts/lines.py` (Boccaccio), `scripts/archive/core_cipher.py`, `scripts/forward.py`, `scripts/real_scripts.py`.

| manifest | skupin | pozn. |
|---|---|---|
| [north](data/period/MANIFEST_north.md) | 9 | severní jazyky, mj. `oldczech`, `mhg`, `enhg`, `me`, `ofr`, `frm` |
| [iberia](data/period/MANIFEST_iberia.md) | 7 | |
| [orient](data/period/MANIFEST_orient.md) | 5 | |
| [candidates](data/period/MANIFEST_candidates.md) | 6 | |
| [italianmed](data/period/MANIFEST_italianmed.md) | 2 | |
| [italic](data/period/MANIFEST_italic.md) | 4 | |
| [mediterranean](data/period/MANIFEST_mediterranean.md) | 17 | |
| [apocope](data/period/MANIFEST_apocope.md) | 8 | |
| [exotic](data/period/MANIFEST_exotic.md) | 36 | |

Počet skupin vychází ze sloupce „manifest“ v `docs/distributed/korpusy/jazyky_skupiny.md`; `italian`, `occitan`, `lombard`, `greek`, `northitalian` jsou ve dvou až třech manifestech, součet (94) je proto větší než 88. Počty textů po souborech jsou v manifestech, oddíl „Stav k 13. 10. 2026“.

Omezení: stará čeština (`oldczech`, 90 textů, 1 070 061 slov) je z Vokabuláře webového ÚJČ, jen osobní užití, nešířit.

Doplňková data jazyků: `data/seam_languages/sources.jsonl` (zdroje pro `scripts/archive/analysis/seam_languages.py`: `SIX` = `amharic`, `geez`, `maltese`, `sardinian`, `tagalog`, `welsh`).

## Co berou dnešní pokusy

Texty skupiny čte `language_model.Language(group, "medieval")` a `f66r_column_languages.lexicon_of(group)`; `Language` drží poslední desetinu (`HELD_OUT` = 0,1) mimo trénink, lexikon bere slova s četností aspoň 2.

| skript | jazyky / soubory | vzorek (konstanta) |
|---|---|---|
| `scripts/archive/state_sudoku.py` | `LANGS`: `latin,ofr,frm,oldczech,mhg,italianmed` | `SAMPLE` = 400 řádků, ruka `HAND` = 2 a 3, `MOVES` = 20 000, `RESTARTS` = 2, `DRAWS` = 2 |
| `scripts/archive/state_sudoku_fast.py` | tytéž `LANGS` (importuje `state_sudoku`); v `data/` běhy pro `latin`, `ofr`, `frm`, `oldczech`, `mhg`, `position_latin`, `position_ofr`, `position_oldczech` | `MOVES` = 2 000 000, `RESTARTS` = 1, `DRAWS` = 2 |
| `scripts/archive/f66r_wheel_languages.py` | skupiny z příkazové řádky (běhy: `oldczech mhg italianmed latin`, zvlášť `ofr`) | 5 množin slov kola po 14 až 17 slovech, nula 10 množin, tolerance pětiny slov mimo lexikon, lexikon délky 2 až 8 |
| `scripts/archive/f66r_column_languages.py` | skupiny z příkazové řádky | sloupec 15 slov, nula 20 množin, kontrola 10 množin |
| `scripts/archive/f66r_column_latin.py` | `latin_*` (25 textů) | `NODE_LIMIT` = 40 000, sloupec 15 slov |
| `scripts/archive/analysis/f57v_centre_languages.py` | skupiny z příkazové řádky | střed 8 slov, `ALLOWED` = 2, `NULL_SETS` = 100, `CONTROL_SETS` = 10 |
| `scripts/archive/content_stream_climb.py` | `LANGUAGES`: `latin ofr frm oldczech mhg enhg italianmed castilian` | `WINDOW` = 3 000, `MIN_WORD` = 4, `NULL_DRAWS` = 2 (z prostředí), `MIN_GROUP` = 150 řádků |
| `scripts/archive/substitution_climb.py` | `LANGUAGES`: 21 skupin (`latin ofr frm oldczech mhg enhg italianmed italian occitan castilian aragonese portuguese catalan venetian northitalian francoitalian me mdu hungarian croatian`) | `MIN_GLYPHS` = 60, `ITERS` = 6 000, `RESTARTS` = 2, `NULL_DRAWS` = 3 |
| `scripts/archive/analysis/seam_languages.py` | `period/` + `SIX` (`amharic geez maltese sardinian tagalog welsh`) | `BLOCK` = 300, `ENOUGH` = 300, `SHUFFLES` = 5 |
| `scripts/period_battery.py` → `ending_typology.py`, `parts_hmm.py`, `bruteforce.py` | všech 88 skupin | `SAMPLE` = 30 000, `CHUNK` = 2 000 |
| `scripts/archive/analysis/lm_scan.py`, `scripts/archive/analysis/burst_scan.py` | každý text z `period/` | `MINIMUM` = 12 000; `CAP` = 24 000 (`lm_scan`), `WORDS` = 8 000 (`burst_scan`) |
| `scripts/archive/analysis/extreme_corpora.py` (`languages`) | největší text každé skupiny | `SIZE` = 20 000 slov |
| `scripts/archive/machine_prism.py` | `SOURCE` = `latin_herbarium_egerton747` | |
| `scripts/archive/analysis/hidden_wheel.py` | `letters_of(name)`: jednotlivé soubory `period/<name>.txt` | |

## Kontroly

- `data/controls/esperanto_fundamenta_krestomatio.txt`, `esperanto_sorcxisto_de_oz.txt`: 2 soubory (120 120 a 34 721 slov); žádný skript v `scripts/` je dnes nečte, zmiňuje je jen `docs/archiv/EXPERIMENTY_do_2026-10-29.md`.
- `data/controls/magic/`: 12 textů (`arsnotoria_*`, `enochian_*`, `magicnames_*`, `starnames_*`, `voces_*`), manifest [MANIFEST_magic](data/controls/magic/MANIFEST_magic.md); čte je `scripts/archive/analysis/small_texts.py` (`WORDS` = 2 000, text kratší se vynechá).
- `data/gibberish/`: 38 textů `Gibberish - D*_NN.txt` (lidský gibberish, Gaskell a Bowern 2022) + `gib.zip`; čte je `scripts/archive/analysis/human_randomness.py`.
- `data/naibbe/`: 15 souborů z repozitáře šifry Naibbe (kód, šifrované a otevřené příklady, tabulky `references/naibbe_tables.csv`), původ v [ZDROJ](data/naibbe/ZDROJ.md); čte je `scripts/archive/analysis/naibbe_tests.py` (`SOURCE` = `naibbe`).
- `data/extreme/`: výstupy `scripts/archive/analysis/extreme_corpora.py` a `scripts/archive/analysis/machines_rerank.py` (`earn.jsonl`, `glued.jsonl`, `selfsync.jsonl`, 3 výpisy), ne vstupní texty; čtyři kontrolní texty z B vznikají v běhu: znaky zamíchané uvnitř slov, znaky rozdané přes text, řetěz řádu 1, řetěz řádu 2.
- Zamíchané nuly: `language_model.shuffled` a `language_model.threshold`, `Language.control(n, rng)` (výřez z posledního desetiny textu jazyka); vlastní `shuffled` mají mj. `scripts/endings.py`, `scripts/archive/analysis/grille_test.py`, `scripts/archive/analysis/fixed_offset.py`, `scripts/archive/f57v_wheel.py`.

## Co v datech chybí nebo je slabé

- 35 skupin z 88 má jediný text (např. `hawaiian`, `maori`, `finnish`, `amharic`, `leonese`, `sardinian`).
- `ofr` má 3 texty (126 106 slov) a `frm` 5 (436 409), přitom obě jsou v `LANGS` sudoku.
- 168 textů z 677 je pod prahem 12 000 slov a do skenů nejde; skupiny `cornish`, `lombardapoc`, `piedmontese`, `cuman` nemají do skenů žádný text.
- 29 textů je pod `CHUNK` = 2 000 slov (nejkratší `mhg_weingartner_reisesegen` 82 slov, `oldczech_hus_devet_zlatych_kusu` 288) a do vzorků po skupinách se nedostanou.
- `oldczech` má 90 textů, ale jen 40 jde do skenů; zdroj nelze šířit.
- Esperanto je na disku, ale nic ho dnes nečte.
- `latin` (25 textů) je z velké části lékařství a astrologie, `castilian` (63) lékařství a herbáře (sloupec „poznámka“ v `docs/distributed/korpusy/jazyky_skupiny.md`); jazyk se tak porovnává i přes žánr.
- Každý soubor v `data/period/` je v některém manifestu zmíněný jménem (kontrola `grep`).
