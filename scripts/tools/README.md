# Nástroje: `tools/`

Web, údržba a refaktoring. Import `from tools.site.cli import main`; z kořene repa `PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m tools.<…>` nebo `scripts/tools/<skript>.py`.

| co | kde |
|---|---|
| stavba webu (`index.html`, `site/`); vstup zůstává `scripts/build_site.py`, protože ho volají skilly | [site/](site/README.md) |
| nástroje refaktoringu `scripts/` a `data/` (manifesty, přesuny, přepis cest) | [refaktor/](refaktor/README.md) |

| skript | co dělá |
|---|---|
| `cteni_editor.py` | Editor jeho čtení v prohlížeči: sken stránky s textem řádků přes polohy z `data/line_boxes`, text v EVA (`{ch}`, `{sh}`, `{ckh}` …), u řádku převod ZL a zvýrazněné rozdíly, autosave zpět do souboru čtení v zápisu kola (převod `cteni_notation.py`). Jen stdlib: `python3 scripts/tools/cteni_editor.py [stránka]` z kořene repa. |
| `cteni_notation.py` | Převod zápisu souborů čtení na EVA v závorkách a zpět (bijektivní na lavicích kola) a soubor čtení jako editovatelné řádky, které se bez úpravy vrátí bajt po bajtu. |
| `clean_sync.py` | Maže konfliktní kopie Syncthingu, jejichž obsah už je v živém souboru nebo v gitu; ostatní vypíše. |
| `corpus_table.py` | Píše docs/distributed/korpusy/jazyky_skupiny.md: každá jazyková skupina z data/period s velikostí, písmem a odkazem na manifest zdroje. |

Popisy jsou ze stránek [scripts/INDEX.md](../INDEX.md) (psali je agenti z docstringů, řádek po řádku je nikdo neověřil); co dělá skript přesně, říká jeho docstring.
