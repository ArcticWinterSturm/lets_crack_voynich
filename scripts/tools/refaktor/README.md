# Nástroje refaktoringu `scripts/` a `data/`

Plán a rozhodnutí: [plan.md](../../../docs/system/refaktor/plan.md). Všechno se pouští z kořene repa.

| nástroj | co dělá | spuštění |
|---|---|---|
| `rewrite_paths.py` | po přesunu přepíše cesty v `.md` a `.toml` (mimo `site/`, `docs/archiv/`, `scripts/archive/`, `tests/archive/`): cíle markdown odkazů a cesty v kódu (backticky, bloky, řetězce TOML); nanečisto vypíše změny, `--apply` zapíše | `python3 scripts/tools/refaktor/rewrite_paths.py --git-range <před>..<po> [--map přesuny.tsv] [--apply]` |
| `registers_from_markdown.py` | jednorázový: `fill` přepíše `docs/fakta/fakta.toml` a `docs/todo/todo.toml` doslova z tabulek `docs/FAKTA.md` a položek `TODO.md`; `switch` pak nahradí tabulky a seznamy direktivami (29. 10.) | `PYTHONPATH=scripts python3 -m tools.refaktor.registers_from_markdown fill \| switch` |
| `directive_parity.py` | rozvine direktivy `docs/FAKTA.md` a `TODO.md` a porovná je se stránkami v zadané revizi gitu (poslední ručně psané) po řádcích a ve vykresleném HTML; výpis `data/directive_parity_run.txt` | `PYTHONPATH=scripts python3 -m tools.refaktor.directive_parity <revize> > data/directive_parity_run.txt` |
| `manifest_check.py` | kontrola manifestu skriptů (`docs/system/refaktor/manifest.toml`) proti kódu: každý soubor toplevelu má záznam, uzávěr importů živé → archiv je 0 | `python3 scripts/tools/refaktor/manifest_check.py . ` |
| `data_manifest.py` | inventura `data/` pro přesun dat (D0): `data_manifest.toml` a statistiky do zadané složky | `python3 scripts/tools/refaktor/data_manifest.py . <výstupní složka>` |
| `data_manifest_check.py` | nezávislá kontrola `data_manifest.toml` proti kódu (řetězce a globy v `scripts/` a `tests/`); čísla, která mají být 0 | `python3 scripts/tools/refaktor/data_manifest_check.py . docs/system/refaktor/data_manifest.toml` |

Pravidla:

- Po každém přesunu `rewrite_paths.py` nanečisto, projít výpis, pak `--apply`; druhý běh musí přepsat 0. Cesty v próze (mimo kód a odkazy) nepřepisuje, jen je spočítá.
- Chybějící cíl markdown odkazu je chyba buildu webu (`scripts/build_site.py`), takže co přepis mine, build ukáže.
- Manifesty jsou záznam stavu v den, kdy vznikly; před přesunem dat se `data_manifest.toml` přepočítá (`data/` roste).
- Nástroje manifestů vznikly mimo repo 29. 10. a jsou tu beze změny.
