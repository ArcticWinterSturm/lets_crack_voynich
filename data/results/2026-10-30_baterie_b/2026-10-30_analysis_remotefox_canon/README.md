# 2026-10-30 analysis_remotefox_canon

```toml
jmeno = "analysis_remotefox_canon"
datum = 2026-10-30
datum_zdroj = "běh baterie"
rodina = ""
co = "Baterie analýz (13), text remotefox, abeceda canon"
otazka = "Současný pohled analýzami na rukopis: každá analýza jednou větou s kontrolou, změny proti minulému běhu."
mira = "každá analýza svou (analysis_results.toml)"
nula = "každá analýza svou"
kontrola = "u každé analýzy zvlášť; neprošla u 4 z 13"
skript = "scripts/analysis/run_all.py"
skripty = ["scripts/analysis/run_all.py", "scripts/analysis/f66r/column_char_line_info.py", "scripts/analysis/popisky/label_state.py", "scripts/analysis/sev/seam_row_step.py", "scripts/analysis/sev/word_order_operations.py", "scripts/analysis/slovo/abbreviation_law.py", "scripts/analysis/slovo/codeword_grammar.py", "scripts/analysis/slovo/low_entropy_substitution.py", "scripts/analysis/stranka/gallows_e_setting.py", "scripts/analysis/stranka/page_autocorrelation.py", "scripts/analysis/stranka/page_colour_core_echo.py", "scripts/analysis/stranka/page_colour_slots.py", "scripts/analysis/stranka/page_e_given_skeleton.py", "scripts/analysis/stranka/page_turn_jump.py"]
commit = "f68562fa"
verdikt = "popis"
vysledek = "13 analýz, přehled v analysis.md"
zdroj_vysledku = "analysis.md"
fakta = ["I207", "I201", "I200", "I206", "I203", "I204", "I210", "A23", "I146", "I161"]
soubory = ["analysis_results.toml", "analysis.md", "gallows_e_setting_run.txt", "page_autocorrelation_run.txt", "page_turn_jump_run.txt", "abbreviation_law_run.txt", "page_colour_core_echo_run.txt", "page_colour_slots_run.txt", "word_order_operations_run.txt", "codeword_grammar_run.txt", "low_entropy_substitution_run.txt", "page_e_given_skeleton_run.txt", "column_char_line_info_run.txt", "seam_row_step_run.txt", "label_state_run.txt"]
data_v_gitu = true
vyplneno = "battery"
```

Přehled pro RemoteFoxe: [analysis.md](analysis.md). Čísla pro agenty: [analysis_results.toml](analysis_results.toml).
