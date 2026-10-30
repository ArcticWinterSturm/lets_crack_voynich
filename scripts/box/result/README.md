# Co analýza vrací: krabička `box.result`

**Každá analýza baterie je `run(sources) -> Result` a modulová konstanta `COST` (`"light"` / `"heavy"`).** Analýza, které se profil abecedy netýká (čte zapsané EVA nebo atlas kola v pevném čtení), to říká `ALPHABET_AWARE = False`: pod jiným profilem než `canon` ji baterie vynechá a v `analysis.md` napíše, proč (kanonická čísla pod jménem jiného profilu by byla tichá lež); výchozí je `True`. `sources` jsou `box.sources` nastavené přepisem a profilem abecedy (`sources.using("remotefox", "canon")`, `box/sources/setting.py`); analýza z nich bere všechen text a sama nic jiného nevolí. Baterie `scripts/analysis/run_all.py` je všechny pustí a collector sebere výsledky do jedné složky `data/results/`.

Proč: RemoteFox 29. 10.: „ty analysis scripty by mozna melo jit nejak pustit vsechny. vsechny vrati nejaky vysledky. collector vezme vsechny vysledky a dumpne je do dvou souboru analysis_results.toml pro vas a analysis.md pro me“ ([plán, Baterie analýz](../../../docs/distributed/refaktor/plan.md#baterie-analyz-cil-faze-3a)). Vlastní krabička, ne `box.report`: `report` je živý průběh pro dashboard (hlava, 20 s, SIGTERM), `Result` konečný artefakt běhu.

## Smlouva

| pole | co nese |
|---|---|
| `name`, `title` | jméno skriptu (klíč diffu) a český název do `analysis.md` |
| `question` | otázka česky |
| `sentence` | **jedna česká věta s čísly** pro RemoteFoxe (bez závěru, který kontrola nedovoluje) |
| `numbers` | `Number(name, value, unit, label)`: `name` je klíč diffu mezi běhy (neměnit), `label` česky |
| `null` | čím se srovnává, jednou větou |
| `check` | `Check(passed, what, numbers)`: `passed` `True` / `False` / `None` (žádná kontrola, popis); `what` česky co kontrola byla a co dala |
| `verdict` | `VERDICTS`: platí, ne, slabé, zčásti, nerozhodnuto, popis, kontrola neprošla, spadla; z `box.control` přes `from_control` |
| `facts` | kódy FAKTA, které analýza měří |
| `reads`, `banner` | co přesně čte (a kde se profil abecedy neuplatní) a `sources.banner` textu |
| `script`, `transcription`, `alphabet`, `alphabet_sha`, `started`, `seconds`, `log` | doplní baterie (`stamped`) |

Z běhu `box.control`: `control_passed(verdict)`, `row_value(run, row, key)` (medián přes texty kandidáta).

## Losy: proud po jednotce

`box.result.draws.stream(SEED, *jednotka)` je `random.Random` jedné jednotky analýzy (ruka, text z `data/period`, stroj kontroly …), osévaný řetězcem: losy jednotky se nepohnou, když jiná jednotka přibude, odpadne nebo poběží v jiném pořadí, a jsou stejné z procesu do procesu (řetězec hashuje `random` přes sha512, ne solenou `hash`). Žádné losování přes `set` (pořadí podle solené `hash`); co se losuje ze sady, napřed `sorted`. Test `tests/box/result/test_draws.py`.

## Collector

`write(folder, run, results, previous)` píše `analysis_results.toml` (všechno, `load()` ho přečte zpět), `analysis.md` (nahoře co se pohnulo proti minulému běhu: číslo staré → nové, verdikt, kontrola; pak jedna odrážka = jedna analýza; neprošlá kontrola ⚠ a „čísla nejsou fakt“) a `README.md` s hlavičkou ```` ```toml ```` pro katalog. Složka `YYYY-MM-DD_analysis_<přepis>_<abeceda>` (`folder_name`). Minulý běh (`previous_run`): toml už ve složce (druhý běh téhož dne), jinak poslední dřívější složka téhož přepisu a abecedy, jinak poslední dřívější baterie vůbec.

**Reprodukovatelnost:** dva běhy téhož nastavení dají `analysis_results.toml` shodný do bitu kromě času běhu (`run.started`, `run.seconds`, `run.previous`, `started` a `seconds` analýz): žádné losování přes `set` / `dict` v hash pořadí a proudy po jednotce (`box.control` `streams="row"`, README krabičky). Porovnání: `python -m box.result compare A/analysis_results.toml B/analysis_results.toml` (vypíše rozdíly, kód 1, když nějaký je); test `tests/analysis/test_battery_repro.py` (integration: dva běhy pod jiným `PYTHONHASHSEED`).

## Jak to zavolat

```
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/run_all.py --transcription remotefox --alphabet canon
cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/run_all.py --transcription zl --alphabet rs_hook --fast --only seam_table_canon,q_origin
```

`--alphabet` je jméno profilu (`box.sources.alphabet.named`): `canon`, `rs_hook`, `bench=mark`, `rs_hook+merge_pf`, `sh_letters=s|r|d`. `--fast` vynechá `COST = "heavy"` (nad ~3 minuty lokálně). `--results` = složka, do které jde složka běhu (výchozí `results`, tedy `data/results/`; zkušební běh jinam). `--only` do složky, která už výsledky má, nahradí jen ty analýzy. Analýza, která spadne, má verdikt „spadla“ a traceback ve svém výpisu; baterie doběhne a skončí kódem 1.

Testy: `tests/box/result/`, `tests/box/sources/test_sources_setting.py`, `tests/analysis/test_battery.py`, `tests/analysis/test_battery_repro.py` (integration), `tests/box/test_control_streams.py`.
