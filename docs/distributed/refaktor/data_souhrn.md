# Reorganizace data/: souhrn manifestu (fáze D0)

Stav k 29. 10. 2026 (main `60ab226c`). Po souborech je všechno v `data_manifest.toml` vedle tohohle souboru. Zatím se nic nepřesunulo. Čísla jsou spočítaná skriptem; nezávislá kontrola (níž) vrací samé nuly.

## Dnes

Toplevel `data/`: 1 042 souborů (828 v gitu, 518 MB) a 60 podsložek.

| druh | souborů | navržený cíl |
|---|---|---|
| vysledek | 764 | `results/` |
| job_list | 132 | 88 do `results/`, 44 zůstává (čtou je `verify_collect.py` a testy) |
| input | 51 | 48 zůstává (mají čtenáře), 3 bez čtenáře |
| pool | 48 | 21 zůstává (dashboard, `results_log.jsonl`, `lamac_jobs_*`), 27 provozních snímků zahodit (11 MB) |
| err | 30 | `results/` k výpisu téhož běhu |
| odpad | 9 | zahodit (`pytest_*`) |
| cache | 8 | `cache/` |

Složky: 22 výsledkových jde do `results/` (13 z nich splyne s listem souborů téže skupiny), `cut_cache/` a `kostra_canon_sh_cache/` do `cache/`. Zahodit se navrhují `.ruff_cache/`, `diag_lost_messages/` a `kostra_purge_20261018/`. Ostatní zůstávají: vstupy, `checkpoints/`, `pool/`, `try/`, `lamac_status/` a 10 výsledkových složek, které čte další skript (vedené jako `input`: `controls/`, `extreme/`, `gibberish/`, `naibbe/`, `unglued/` …).

## Cíl

```
data/
  results/YYYY-MM-DD_jmeno/                       README.md + výpisy, obrázky, tsv, err, job list
  results/YYYY-MM-DD_rodina/YYYY-MM-DD_jmeno/     víc běhů jedné rodiny; README.md i v obalu
  results/README.md                               katalog generovaný z hlaviček README
  cache/                                          regenerovatelné, mimo git
  vstupy, job listy se čtenáři, provoz poolu      zůstávají na toplevelu
  checkpoints/ pool/ try/ lamac_status/           beze změny
```

- **V `results/` vznikne 460 položek za 30 dní** (29. 9. až 28. 10.). Nejvíc jich připadá na 26. 10. (52), 8. 10. (42) a 12. 10. (39). Je to 47 obalů rodin s 297 listy (a 28 souborů přímo v obalu: job list celé vlny), 404 samostatných listů ze souborů a 22 složek.
- **Rodina** se bere z `docs/distributed/rodiny/rodiny.toml` jen tehdy, když v ní je doklad běhu v poolu (job list, `.err`, `lamac_*`). Tak vzniká 11 obalů: `geo_readback2`, `geo_readback2e`, `geo_readback3`, `geo_readback3d`, `hruba_old`, `kostra_p2v2`, `kostra_p4c`, `label_readback`, `sito`, `solver`, `solverkolo`. Bez té podmínky rejstřík spolkne nesouvisející věci: vzor `f66r` chytal 45 různých analýz a vzor `kolo` chytal `table_solver`. Zbylých 36 obalů tvoří série téhož skriptu (≥ 2 skupiny). Rodina s jedinou skupinou obal nedostane.
- **Datum listu** je datum nejstaršího souboru. U verzovaných souborů je to commit, který soubor přidal. U neverzovaných (210) je to mtime. U 58 souborů z počátečního importu 3. 10. je mtime starší (29. 9. až 3. 10.), proto se bere mtime. Datum obalu je datum prvního běhu.
- **Po přesunu zůstane na toplevelu 113 souborů**: 48 vstupů, 44 job listů, 21 provozních souborů poolu.

## Vstupy: doporučuji je teď nestěhovat

51 vstupů, z toho 48 se čtenáři. Čte je dohromady 152 různých skriptů. Samotný `ZL3b-n.txt` otevírá napřímo 87 skriptů, přes `box.sources` jen 2. Dál `f57v_prstence.tsv` 20, `latin_caesar.txt` 14 a `italian_boccaccio.txt` 12. 16 dobových textů na toplevelu čte 30 skriptů. 20 souborů jsou mezivýstupy (výsledek, který čte další skript: `sieve_pool_survivors.txt`, `wheel_vm_known_run.txt`, `burst_scan.tsv` …). Ty zůstávají a manifest je vede jako `input`.

- **Doporučení:** složku `input/` nezakládat. Bez čtenáře jsou jen 3 soubory a vstupy beztak zůstanou jediným obsahem toplevelu.
- **Po refaktoru `scripts/`:** manifest přepočítat a čtenáře počítat jen mimo `archive/`. Jádro (ZL, prstence, sloupce f66r, `period/`) jde přes `box.sources.paths`, takže přesun je jeden řádek na soubor plus `DATA_PATTERNS` v `lamac_api_setup.py`. Pro přechod je v kódu hotový vzor `pool_outputs.find/glob`: napřed nové místo, pak staré.

## Odkazy v dokumentech

- **Markdown odkazy:** 92 odkazů na 40 přesouvaných souborů a všech 92 jde přes cestu se složkou, takže se rozbijí. `build_site` kvůli tomu nespadne, jen odkaz tiše vypíše jako text.
  - `docs/distributed/rodiny/*.md`: 60 (`geometricke_hledani` 20, `README` 11, `kostra` 9, `wheel_vm` 6, `hruba_sila` 4, `sito_stroju` 3, sedm souborů po 1)
  - **`remotefox/`: 27** (`remotefox_bruteforcer.md` 16, `remotefox_sifra_zjisteni.md` 11)
  - `docs/smer.md` 2; `docs/distributed/system.md`, `docs/archiv/KARTA_2026-10-29.md`, `TODO.md` po 1
- **Cesty v `kódu`:** navíc 1 368 cest, ze kterých `build_site` dělá odkazy. Po přesunu z nich zůstane holý text. Nejvíc jich je v `docs/archiv/EXPERIMENTY_do_2026-10-29.md` (312), `docs/FAKTA.md` (262), `ZMENY.md` (154), `remotefox/remotefox_analyza_kola_pokusy.md` (124), `docs/archiv/log_08.md` (83), `docs/fakta/fakta.toml` (77) a `scripts/INDEX.md` (47). **V `remotefox/` jich je 191**, z toho 18 v `remotefox_analyza_kola.md`, která se bez jeho pokynu nemění.
- **Jména, která nejsou jednoznačná:** 18 přesouvaných souborů nemá v repu jednoznačné jméno (`wheel_table_rules_*`, `line_start_run.txt` …). Holé jméno je proto po přesunu nenajde.
- **Doporučení:** dokumenty nepřepisovat. Stačí, když `build_site` dostane mapu přesunů z manifestu (stará cesta → nová) a starou cestu přesměruje. V `remotefox/` se tak nesáhne na nic, funguje to i pro `ZMENY.md`, `docs/archiv/log_08.md` a `docs/archiv/` a vyřeší to i nejednoznačná jména. Mechanický přepis cesty v `remotefox/` jen na jeho pokyn.

## Git: data ven, malé výsledky ano

- **Práh „malý výsledek“: list `results/…/` do 1 MB.**
  - Pod práh se vejde 701 z 729 listů (96 %). Medián je 12 kB, 90 % listů má do 141 kB, 95 % do 460 kB.
  - Nad prahem je 28 listů se 124 MB: `f66r_programs_c23_m5_k2/k4` 15 a 12 MB, `l2xd2_compl` 15 MB, `reverse_index` 14 MB, `wheel_letter_turn_counter_*` po 10 MB, `hruba_s3*` 1 až 3 MB …
  - U velkého listu jde do gitu jen `README.md`; data zůstanou vedle.
- **Vstupy** pod 1 MB zůstávají v gitu (ZL, `f57v_prstence.tsv`, `fRos_remotefox_readings.tsv`, `line_boxes_by_hand/`, `labels/` …). Platí to i pro malé job listy se čtenáři. Větší vstupy jdou z gitu ven.
- **Co opustí git** (`git rm --cached`, soubory zůstanou na disku): asi 5 290 souborů a 2,1 GB pracovního stromu.
  - 45 souborů z toplevelu (86 MB): 21 velkých job listů, 8 vstupů nad 1 MB, 8 velkých výsledků, 8 cache.
  - 5 241 souborů v 18 složkách (2 013 MB): `scans/` 1 056 MB, `kolo_pomucka_2026-10-09/` 323, `period/` 270, `plants/` 270, `metrics/` 54 …
- **Co nově přibude do gitu:** 95 malých neverzovaných výsledků (3,3 MB: 60 výpisů, 26 job listů, 9 `.err`). 13 souborů s cestami strojů (`/root/`, `/home/…`) do gitu nejde, důvod stojí v poli `poznamka`.
- **Historie gitu se nepřepisuje** (force-push je zakázaný). Balík repa má 2,56 GiB a menší nebude, jen přestane růst.
- **Co `git rm --cached` nerozbije** (ověřeno v kódu):
  - Datový balík poolu (`lamac_api_setup.build_data_bundle`) bere `data/period`, `corpus`, `metrics` a `data/*.txt|tsv|md|jsonl` z pracovního stromu, ne z gitu.
  - Deploy (`lamac_deploy`, code bundle) nese jen `scripts/`, včetně `scripts/box/sources/data/`, který v gitu zůstává.
  - `build_site` chodí po pracovním stromu. CI neexistuje.
- **Co rozbije:**
  1. **Worktree agentek.** `wt.py` linkuje jen `ls-files --others --exclude-standard`, takže co je v `.gitignore`, to worktree nevidí. Testy a skripty ve worktree by přišly o `period/`, `scans/` a další. Dnes takhle chybí `lamac_jobs_*`. Před `.gitignore` je potřeba v `wt.py` linkovat i ignorované položky.
  2. **Čerstvý klon z GitHubu** nebude mít korpusy, skeny ani velké výsledky. Testy, které čtou `data/` (`tests/box/test_control_examples.py`, `test_geo_readback*.py`, `test_lamac_sito.py`, `test_label_readback.py`, `tests/box` přes `box.sources`), na klonu spadnou. Dnes je nikdo jinde nepouští.
- Po přesunu výsledků do `results/` se zmenší i datový balík poolu, protože dnes bere každý toplevel `*_run.txt`.

Řádky do `.gitignore` (až po úpravě `wt.py`):

```
data/cache/
data/checkpoints/
data/pool/
data/try/
data/lamac_status/
data/lamac_fronta/
data/scans/
data/period/
data/plants/
data/metrics/
data/corpus/
data/line_boxes/
data/substitution/
data/sheet_period/
data/vyrezy/
data/*.tar.gz
data/lamac_dashboard*
data/results_log.jsonl
```

Velký list dostane vlastní `.gitignore` (`*` a pod tím `!README.md`). Tak je katalog v gitu celý a data zůstanou mimo. Velké vstupy na toplevelu (dobové texty nad 1 MB, velké job listy) se vyjmenují jménem; jejich seznam je v manifestu (`git = "ne"`).

## README výsledku

Hlavička je první blok `toml` v `README.md`. Na webu se ukáže jako blok a katalog i web ji přečtou přes `tomllib`.

````markdown
```toml
jmeno = "seam_table_canon"
datum = 2026-10-21
rodina = ""                       # id z docs/distributed/rodiny/rodiny.toml, prázdné = samostatně
skript = "scripts/analysis/sev/seam_table_canon.py"
commit = "ab12cd34"
prikaz = "--cuts 23 --reading remotefox"
otazka = "…"                      # z docstringu skriptu
mira = "…"
nula = "…"
kontrola = "…"                    # zasazený text: prošel? (rank, zisk)
zdroj_textu = "remotefox"         # remotefox / zl
verdikt = "platí"                 # platí / ne / slabé / zčásti / nerozhodnuto / staženo
vysledek = "…"                    # 1 až 3 věty s čísly
fakta = ["I145"]
soubory = ["seam_table_canon_run.txt"]
vyplneno = "auto"                 # auto (staré výsledky, strojově) / zapis (protokol)
```

Volný text: co z toho plyne, meze.
````

Obal rodiny má hlavičku `[rodina]` s poli `id`, `datum`, `title` a `description` z `rodiny.toml`. Seznam listů se generuje.

`results/README.md` je tabulka po dnech (datum, jméno, rodina, verdikt, FAKTA, skript) generovaná z hlaviček. Je to stejný vzor jako `fakta.toml` → `FAKTA.md`.

**Staré výsledky (vyplní se automaticky)**, 729 listů:

- `skript`: výrobce je znám u 670 listů. Z docstringu skriptu jde `otazka`, `mira`, `nula` a `kontrola`. Ze 401 skriptů má popisek „Measure“ 134, „Null“ 116, „Control“ 105 a „Question“ 75; jinde se do `otazka` vezme první odstavec.
- `vysledek` a `verdikt`:
  - u 230 listů z řádku FAKTA (věta, čísla, ✔ ⚠ ✖ → verdikt),
  - u 85 listů z `**Výsledek:**` v `docs/archiv/EXPERIMENTY_do_2026-10-29.md`, kde oddíl soubor jmenuje.
- `datum` a `commit` z gitu.
- **Bez výsledku:** 444 listů nemá ani FAKTA, ani EXPERIMENTY, takže dostanou `verdikt = ""` a `vyplneno = "auto, výsledek nezapsán"`. U 46 z nich chybí i výrobce. Tyhle listy katalog ukáže zvlášť.

**Nové výsledky:** README vyplní protokol zápisu. Krok 2 („výpis `data/<jmeno>_run.txt`“) se změní na „výpis v `results/<dnes>_<jmeno>/`“.

## Jak to vynutí kód (jen návrh)

- **`box.result`:** `with box.result.run("seam_table_canon", rodina=None) as out:` založí `data/results/<dnes>_<jmeno>/` (u rodiny `<datum rodiny>_<rodina>/<dnes>_<jmeno>/`). Zapíše kostru README s `skript` (`__file__` volajícího), `commit` (`git rev-parse HEAD`, případně dirty), `prikaz` (argv) a poli z docstringu. Stdout pustí do `out/<jmeno>_run.txt` i na konzoli a vrátí cestu pro tsv a png. „Run from data/: … > x_run.txt“ pak odpadne.
- **Pool:** `box.job` (zápis job listu) píše job list do obalu rodiny. Verdikt vlny (souhrnný skript nad `checkpoints/`) píše do téhož obalu. `checkpoints/` zůstává.
- **Rohatky (fail-loud):**
  - `pre-commit` (už existuje kvůli odkazům) odmítne nový soubor přímo v `data/` mimo seznam vstupů,
  - test v `tests/box` odmítne skript, který píše `*_run.txt` mimo `box.result` (seznam výjimek smí jen ubývat),
  - `build_site` odmítne list bez hlavičky README.

## Ručně ověřit

Poznámky jsou u každého souboru v poli `poznamka`. Hlavní sporné body:

- 161 souborů mířících do `results/` nemá výrobce (výstupy `try`, ručně spuštěné běhy).
- 5 souborů má víc zapisovatelů.
- `hruba_old` je jméno z rejstříku pro obal 32 listů hrubé síly.
- Složky `controls/`, `crib_read/`, `nospace_read/` a `kostra_p2v2/` zůstávají jen opatrně (skript je jmenuje, roli nevím jistě).
- Čtenáře, kteří skládají jméno za běhu (f-string), detekce nevidí.
- Manifest je snímek; během výpočtu přibyly 2 soubory. Před stěhováním ho přepočítat.
