# 2026-10-30 analysis_remotefox_canon

```toml
jmeno = "analysis_remotefox_canon"
datum = 2026-10-30
datum_zdroj = "battery run"
rodina = ""
co = "Battery of analyses (13), text remotefox, alphabet canon"
otazka = "Current view of the manuscript through the analyses: each analysis in one sentence with its check, changes against the previous run."
mira = "each analysis its own (analysis_results.toml)"
nula = "each analysis its own"
kontrola = "for each analysis separately; neprošla for 4 of 13"
skript = "scripts/analysis/run_all.py"
skripty = ["scripts/analysis/run_all.py", "scripts/analysis/f66r/column_char_line_info.py", "scripts/analysis/popisky/label_state.py", "scripts/analysis/sev/seam_row_step.py", "scripts/analysis/sev/word_order_operations.py", "scripts/analysis/slovo/abbreviation_law.py", "scripts/analysis/slovo/codeword_grammar.py", "scripts/analysis/slovo/low_entropy_substitution.py", "scripts/analysis/stranka/gallows_e_setting.py", "scripts/analysis/stranka/page_autocorrelation.py", "scripts/analysis/stranka/page_colour_core_echo.py", "scripts/analysis/stranka/page_colour_slots.py", "scripts/analysis/stranka/page_e_given_skeleton.py", "scripts/analysis/stranka/page_turn_jump.py"]
commit = "f68562fa"
verdikt = "popis"
vysledek = "13 analyses, overview in analysis.md"
zdroj_vysledku = "analysis.md"
fakta = ["I207", "I201", "I200", "I206", "I203", "I204", "I210", "A23", "I146", "I161"]
soubory = ["analysis_results.toml", "analysis.md", "gallows_e_setting_run.txt", "page_autocorrelation_run.txt", "page_turn_jump_run.txt", "abbreviation_law_run.txt", "page_colour_core_echo_run.txt", "page_colour_slots_run.txt", "word_order_operations_run.txt", "codeword_grammar_run.txt", "low_entropy_substitution_run.txt", "page_e_given_skeleton_run.txt", "column_char_line_info_run.txt", "seam_row_step_run.txt", "label_state_run.txt"]
data_v_gitu = true
vyplneno = "battery"
```

Overview for RemoteFox: [analysis.md](analysis.md). Numbers for agents: [analysis_results.toml](analysis_results.toml).
