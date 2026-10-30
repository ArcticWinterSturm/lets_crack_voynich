# Obrázky: `figures`

Balík obrázků projektu. Ve fázi 1b refaktoringu (30. 10. 2026) v něm jsou jen pomocníci, které obrázky na toplevelu `scripts/` braly z archivovaných modulů (těla doslova); obrázky samotné se sem přestěhují ve fázi 3.

| modul | co | odkud |
|---|---|---|
| `f66r_signs` | znaky f66r, jak je obrázky kreslí: `tokens`, `Token`, `groups_of_signs`, `shown`, `glyphs` | `f66r_wheel_match.py` (archiv) |
| `ring_words` | `is_word`: položka prstence f57v se čte jako slovo | `f57v_ring_order.py` (archiv) |
| `device_tables` | tabulky zařízení s krokem 2: `start_table`, `rest_of` | `wheel_device_step2.py` (archiv) |
| `device_text` | krátký text, na kterém se zařízení zkoušelo: `PLAIN`, `MADE_UP`, `LINE`, `ROW`, `units_of` | `wheel_device_trial.py` (archiv) |

Příklad: `from figures.f66r_signs import groups_of_signs`.
