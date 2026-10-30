# Nástroje refaktoringu `scripts/` a `data/`

Plán a rozhodnutí: [plan.md](../../../docs/distributed/refaktor/plan.md). Všechno se pouští z kořene repa.

| nástroj | co dělá | spuštění |
|---|---|---|
| `rewrite_paths.py` | po přesunu přepíše cesty v `.md` a `.toml` (mimo `site/`, `docs/archiv/`, `scripts/archive/`, `tests/archive/` a `data_manifest.toml`, který je záznamem stavu před přesunem): cíle markdown odkazů a cesty v kódu (backticky, bloky, řetězce TOML); nanečisto vypíše změny, `--apply` zapíše | `python3 scripts/tools/refaktor/rewrite_paths.py --git-range <před>..<po> [--map přesuny.tsv] [--apply]` |
| `registers_from_markdown.py` | jednorázový: `fill` přepíše `docs/fakta/fakta.toml` a `docs/todo/todo.toml` doslova z tabulek `docs/FAKTA.md` a položek `TODO.md`; `switch` pak nahradí tabulky a seznamy direktivami (29. 10.) | `PYTHONPATH=scripts python3 -m tools.refaktor.registers_from_markdown fill \| switch` |
| `directive_parity.py` | rozvine direktivy `docs/FAKTA.md` a `TODO.md` a porovná je se stránkami v zadané revizi gitu (poslední ručně psané) po řádcích a ve vykresleném HTML; výpis `data/directive_parity_run.txt` | `PYTHONPATH=scripts python3 -m tools.refaktor.directive_parity <revize> > data/directive_parity_run.txt` |
| `manifest_check.py` | kontrola manifestu skriptů (`docs/distributed/refaktor/manifest.toml`) proti kódu: každý soubor toplevelu má záznam, uzávěr importů živé → archiv je 0 | `python3 scripts/tools/refaktor/manifest_check.py . ` |
| `data_manifest.py` | inventura `data/` hlavního stromu pro přesun dat: `data_manifest.toml` a statistiky do zadané složky; `--hold` (regex jména běžící vlny) a `--hold-since` nechají soubory na místě | `python3 scripts/tools/refaktor/data_manifest.py <hlavní strom> <výstupní složka> --hold '^geo_readback3d_' --hold-since 2026-10-29T15:40` |
| `data_manifest_check.py` | nezávislá kontrola `data_manifest.toml` proti kódu mimo archiv (řetězce, globy, f-stringy ve čtecích voláních, modulové konstanty, které používá jiný soubor); čísla, která mají být 0 | `python3 scripts/tools/refaktor/data_manifest_check.py <hlavní strom> docs/distributed/refaktor/data_manifest.toml` |
| `data_move.py` | přesun podle manifestu (D1): `plan` (mapa `data_moves.tsv`), `branch` a `untrack` ve worktree, `replan` po přepočtu manifestu, `main` v hlavním stromu po slití (bez `--apply` jen vypíše) | `PYTHONPATH=scripts python3 -m tools.refaktor.data_move <krok> …` (docstring) |
| `floor_parity.py` | parita floorů vln po refaktoringu: `run` pustí floor s otiskem čtecí vrstvy připnutým na zdroje zapsané v checkpointu (jen v tom procesu; floory jinak starší checkpointy odmítnou), `compare` porovná dva výpisy kromě času a sha registrace; test `tests/box/score/test_score_floor_parity.py` | `cd data && PYTHONPATH=../scripts python3 -m tools.refaktor.floor_parity run --pin-from <checkpoint> ../scripts/bruteforcers/geo_readback/geo_readback3_floor.py --space 3aq4 checkpoints/geo_readback3d_3aq_*.json > po.txt`, pak `… compare před.txt po.txt` |
| `results_readme.py` | README každé složky `data/results/` (hlavička = první blok `toml`, vyplněná strojově, co nejde = „nezapsáno“) a katalog `data/results/README.md` jen z hlaviček | `PYTHONPATH=scripts python3 -m tools.refaktor.results_readme fill \| catalog` |

Pravidla:

- Po každém přesunu `rewrite_paths.py` nanečisto, projít výpis, pak `--apply`; druhý běh musí přepsat 0. Cesty v próze (mimo kód a odkazy) nepřepisuje, jen je spočítá.
- Chybějící cíl markdown odkazu je chyba buildu webu (`scripts/build_site.py`), takže co přepis mine, build ukáže.
- Manifesty jsou záznam stavu v den, kdy vznikly; před přesunem dat se `data_manifest.toml` přepočítá (`data/` roste).
- Nástroje manifestů vznikly mimo repo 29. 10.; pro D1 se rozšířily (pravidlo `git`, čtenáři přes f-string a konstanty, `--hold`).
- Po slití větve s přesunem dat do `main`: v hlavním stromu `PYTHONPATH=scripts python3 -m tools.refaktor.data_move main --before <main před slitím>` nanečisto, pak `--apply`. Merge z disku smaže, co odešlo z gitu; krok `main` to vrátí z `--before`, přesune neverzované soubory a smaže starou kopii toho, co merge přinesl.
