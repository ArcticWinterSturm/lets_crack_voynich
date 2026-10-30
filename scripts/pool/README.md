# Provoz poolu: `pool/`

Klient fronty a jejích příkazů, nasazení kódu na stroje, bootstrap stroje, dashboard a přehledy, stahování a úklid výstupů. Runner `lamac_queue.py` zůstává na toplevelu `scripts/` (systemd unity na strojích ho volají touto cestou).

Tenké vstupy na toplevelu `scripts/` (tři řádky, volají `main()` modulu tady) drží cesty, které volá něco mimo repo: `lamac_api.py` (cron controllera, pomocník slotů, který bootstrap píše na stroje, skilly), `lamac_dashboard.py` (timer na vps ze Syncthing kopie repa), `lamac_pull.py` (unit stahovače na rpi5). Ostatní se pouští `PYTHONPATH=scripts ~/voynich_venv/bin/python3 scripts/pool/<skript>.py` z kořene repa; import `from pool.lamac_api import Api`.

Balík kódu pro stroje (`lamac_api.build_bundle`, `lamac_bootstrap.code_files`) nese soubory toplevelu `scripts/` a složky `BUNDLE_SUBDIRS` (`box`, `analysis`, `bruteforcers`, `pool`: co runner a úlohy importují); `figures/` a `tools/` (web, refaktoring) na stroje nejdou.

| skript | co dělá |
|---|---|
| `box_bundle_probe.py` | Sonda po deployi: nese balík `scripts/box/` a přečte úloha na stroji data přes `box.sources`? Pouští se jako `try`. |
| `lamac_api.py` | Provozní nástroj poolu lamačů: zařazení úloh, kontrola stavu, vyzvednutí výsledků a zápis do checkpointů. Provoz se v repu nepopisuje. |
| `lamac_api_setup.py` | Jednorázové založení přístupu pro lamače; provozní nástroj, popis provozu není v repu. |
| `lamac_bootstrap.py` | Přidá nový počítač k lamačům jedním příkazem; jen standardní knihovna. Provozní nástroj. |
| `lamac_dashboard.py` | Přehledová stránka lamačů jako jedna statická HTML stránka, obnova po 30 s: rodiny úloh z rejstříku `docs/distributed/rodiny/rodiny.toml` (titulek, odkaz na stránku rodiny, postup, souhrnná čísla), hotové rodiny nakonec; data bere z `lamac_view`, bez nich ukáže poslední stav z lokálních checkpointů s upozorněním. |
| `lamac_deploy.py` | Provozní nástroj: nasadí scripty lamače na pracovní počítače lamačů načisto a ověří kopie. Provoz se v repu nepopisuje. |
| `lamac_metrics.py` | Čas jader pro přehledy lamačů; provozní nástroj. |
| `lamac_pull.py` | Stáhne výpisy běhů lamačů z počítačů mimo repo do `data/pool/`; provozní nástroj. |
| `lamac_put_aside.py` | Přečtené a zapsané úlohy odloží: checkpoint a stavové soubory do `zpracovano/`, teprve potom se úloha smaže ze společného úložiště. |
| `lamac_view.py` | Co čtou přehledy lamačů: checkpointy a jejich souhrny, sdílené `lamac_dashboard.py`, `lamac_hruba_rank.py`, `lamac_hruba_resplit.py` a `lamac_system_figures.py`. |
| `move_pool_outputs.py` | Přesune netrackované výstupy poolu z `data/` do `data/pool/` (výchozí dry run, `--apply`); trackované nechá, při kolizi jmen, trackovaném souboru v `pool/` nebo symlinkách odmítne. |
| `pool_outputs.py` | Kde leží výstupy poolu: `data/pool/` pro `lamac_*_run.txt`, `lamac_*.err`, `lamac_*.log` a `collect_*.txt` (netrackovaná složka = jeden symlink ve worktree); čtenáři hledají napřed v `pool/`, pak ve starém místě `data/`. |

Popisy jsou ze stránek [scripts/INDEX.md](../INDEX.md) (psali je agenti z docstringů, řádek po řádku je nikdo neověřil); co dělá skript přesně, říká jeho docstring.
