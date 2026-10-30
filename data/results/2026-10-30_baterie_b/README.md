# 2026-10-30 baterie_b

```toml
jmeno = "baterie_b"
datum = 2026-10-30
datum_zdroj = "běh baterie"
rodina = "baterie_b"
co = "Část B baterie analýz: 13 analýz na box.sources a smlouvě Result, parita staré číslo → ZL → jeho čtení"
otazka = "Dají analýzy, které četly přes MDL čtečku cipher_units_slots (a seam_row_step, column_char_line_info, label_state), po přepisu na box.sources stejná čísla jako dřív, a co se pohne pod jeho čtením?"
mira = "každá analýza svou (analysis_results.toml v obou bězích); parita čtečky testy přesné shody"
nula = "každá analýza svou"
kontrola = "čtečka: tests/test_mdl_reader_parity.py (pod ZL s sh = s, r, d přesně staré dokumenty; pod jeho čtením přesně stará corpus remotefox), tests/test_seam_row_step.py, tests/test_column_char_line_info.py, tests/test_label_state.py (pod ZL přesně staré kusy, sada A23, popisky); analýzy: kontrola u každé zvlášť, neprošla u 4 ze 13 v obou bězích"
skript = "scripts/analysis/run_all.py"
skripty = ["scripts/analysis/run_all.py", "scripts/cipher_units_slots.py", "scripts/analysis/stranka/gallows_e_setting.py", "scripts/analysis/stranka/page_autocorrelation.py", "scripts/analysis/stranka/page_turn_jump.py", "scripts/analysis/stranka/page_colour_core_echo.py", "scripts/analysis/stranka/page_colour_slots.py", "scripts/analysis/stranka/page_e_given_skeleton.py", "scripts/analysis/slovo/abbreviation_law.py", "scripts/analysis/slovo/codeword_grammar.py", "scripts/analysis/slovo/low_entropy_substitution.py", "scripts/analysis/sev/word_order_operations.py", "scripts/analysis/sev/seam_row_step.py", "scripts/analysis/f66r/column_char_line_info.py", "scripts/analysis/popisky/label_state.py"]
commit = "f68562fa"
verdikt = "popis"
vysledek = "Čtečka je pod ZL přesně stará (i pod jeho čtením stará corpus remotefox). Čísla rukou drží na 2. až 3. desetinném místě; co se hýbe, jde z kanonu (sh i s y, 12 čtení místo 9) a z losů po jednotce, ne ze čtečky. Pod jeho čtením se proti ZL hýbe jen ruka 1 (f49v) a label_state (+9 popisků z jeho f66r a f49v). Kontrola neprošla u page_turn_jump (i dřív), page_colour_slots (i dřív), page_colour_core_echo (o vlas, K2r) a word_order_operations (C1 o vlas)."
zdroj_vysledku = "README.md"
fakta = ["I146", "I161", "I200", "I201", "I203", "I204", "I206", "I207", "I210"]
soubory = ["2026-10-30_analysis_zl_canon/analysis.md", "2026-10-30_analysis_remotefox_canon/analysis.md"]
data_v_gitu = true
vyplneno = "ručně"
```

Dva běhy baterie (`run_all.py --only …`, kanon, 30. 10. 2026) nad stejným kódem: [pod ZL](2026-10-30_analysis_zl_canon/analysis.md) a [pod jeho čtením](2026-10-30_analysis_remotefox_canon/analysis.md); výpis každé analýzy leží vedle jako `<jméno>_run.txt`. Staré číslo je z výpisu před přepisem (`corpus.use_reading("remotefox")`, `sh` jako `s`, `r`, `d`, jeden proud losů na celý běh).

**Výsledek:** čtečka MDL na `box.sources` je pod ZL se starou abecedou (`sh` = `s`, `r`, `d`) přesně stará, pod jeho čtením přesně stará `corpus` remotefox; tytéž přesné shody pod ZL drží kusy `seam_row_step`, sada A23 `column_char_line_info` (508 řádků) a popisky `label_state` (1 037). Čísla rukou se proti starým hýbou o tisíciny až setiny (kanon s `y`, losy po jednotce); verdikty drží, kromě dvou hraničních (níž). Popis.

**Meze:** staré a nové číslo se liší najednou čtečkou (žádný rozdíl, testy), kanonem (`sh` i s `y`) a losy (proud po jednotce místo jednoho proudu); z a kontroly se hýbou hlavně losem. Jeho čtení je zatím f49v a f66r: v rukách 2 a 3 se nemění nic, v ruce 1 jen f49v.

| analýza | číslo | staré | ZL | jeho čtení | verdikt staré → nové |
|---|---|---|---|---|---|
| gallows_e_setting | přebytek stránky (e v jádru), ruce 1 / 2 / 3 | 1,051 / 1,134 / 1,122 | 1,051 / 1,136 / 1,120 | 1,051 / 1,136 / 1,120 | stránka, ne řádek → platí |
| page_autocorrelation | r(1) e, ruce 1 / 2 / 3 | 0,309 / 0,381 / 0,397 | 0,309 / 0,377 / 0,367 | 0,312 / 0,377 / 0,367 | ruka 1 klesá, 2 a 3 nerozhodnuto (ruka 3 dřív korelovaná) → zčásti |
| page_turn_jump | z listu e, ruce 1 / 2 / 3 | 1,4 / 1,7 / 1,0 | 1,9 / 1,4 / 1,0 | 1,9 / 1,4 / 1,0 | K5 tvaru ruky 2 neprošla (2,7 → 2,8) → kontrola neprošla |
| page_colour_core_echo | barva jádra, která zůstane (ramstav), ruce 1 / 2 / 3 | 0,258 / 0,220 / 0,203 | 0,246 / 0,209 / 0,180 | 0,320 / 0,209 / 0,180 | platí → kontrola neprošla: K2r o vlas (rám jádrového plantu +0,0001, má být < 0; dřív −0,018) |
| page_colour_slots | přebytek jádra (units2), ruce 1 / 2 / 3 | 0,044 / 0,018 / 0,062 | 0,037 / 0,022 / 0,061 | 0,044 / 0,022 / 0,061 | K4 neprošla i dřív (0,014; teď 0,012) → kontrola neprošla |
| page_e_given_skeleton | z nad nulou, ruce 1 / 2 / 3 | 3,2 / 4,1 / 8,2 | 2,8 / 4,0 / 4,9 | 2,8 / 4,0 / 4,9 | ruka 1 přes práh 3 dolů → zčásti |
| abbreviation_law | ρ, ruce 1 / 2 / 3 | −0,308 / −0,244 / −0,273 | −0,308 / −0,246 / −0,274 | −0,310 / −0,246 / −0,274 | platí → platí |
| codeword_grammar | bity nad H typu na přechod, ruce 1 / 2 / 3 | 0,421 / 0,411 / 0,404 | 0,430 / 0,419 / 0,414 | 0,437 / 0,419 / 0,414 | ne → ne (nejbližší bod top 800 → top 2000, 7 z 11) |
| low_entropy_substitution | H uvnitř, ruce 1 / 2 / 3 | 2,214 / 2,060 / 2,219 | 2,227 / 2,068 / 2,228 | 2,228 / 2,068 / 2,228 | ne → ne (nejlepší kandidát P+ → K5, 1 ze 3) |
| word_order_operations | barva stránky, ruce 1 / 2 / 3 | 0,191 / 0,129 / 0,147 | 0,189 / 0,124 / 0,145 | 0,186 / 0,124 / 0,145 | zčásti → kontrola neprošla: C1 medián F1 latiny 0,070 → 0,048 (práh 0,05) |
| seam_row_step | d = 1 (standing), ruka 3: podíl, z nad (b) | 5,4 %, 3,3 | 5,5 %, 3,1 | 5,5 %, 3,1 | ne → ne (d = 1 nad (b) i (c) nikde) |
| column_char_line_info | S nad nulou stránky (A23) | +0,095, z 5,1 | +0,093, z 5,3 | +0,093, z 5,3 | s výhradou → slabé (S3 nad nulou (4) z 1,4) |
| label_state | vzdálenost bez stavu / stránka / oddíl / výskyt | 6,1 / 19,8 / 12,3 / 34,5 | 6,1 / 19,8 / 12,3 / 34,5 | 6,7 / 19,9 / 10,9 / 43,2 | popisky stav nepotřebují → ne (pod jeho čtením 1 046 popisků místo 1 037) |

`low_entropy_substitution` a `codeword_grammar` měří typy M1 jinak i v jednom běhu (ruka 3 2 166 proti 2 323): sloučení začátků `core_vocabulary.derive` závisí na losech; staré 2 304.

**Soubory:** `2026-10-30_analysis_zl_canon/`, `2026-10-30_analysis_remotefox_canon/` (výstup baterie: `analysis.md`, `analysis_results.toml`, `<jméno>_run.txt`).
