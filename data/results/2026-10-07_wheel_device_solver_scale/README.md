# 2026-10-07 wheel_device_solver_scale

```toml
jmeno = "wheel_device_solver_scale"
datum = 2026-10-07
datum_zdroj = "git: commit 97e5e41e, který přidal nejstarší soubor"
rodina = ""
co = "Stačilo by prvnímu lamači víc textu?"
otazka = "How much text does the breaker need to find the wheel? (follows wheel_device_solver.py, FAKTA I41)"
mira = "As in wheel_device_solver.py: the share of the placed text read as the plain unit, the order of the units read (information of neighbouring units over random pairing, millibits) next to that of the plain units and of the rests before breaking, and the entropy the breaker reaches next to the one the true wheel gives."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/wheel_device_solver_scale.py"
skripty = ["scripts/archive/wheel_device_solver_scale.py"]
commit = "97e5e41e"
verdikt = "nestačilo"
vysledek = "nestačilo. Při kolech točených naplno víc textu (12 až 96 tisíc slov) prvnímu lamači nepomůže (4 až 6 %, lamač 8,56 proti pravému kolu 8,27 bitu při 96 tisících, tedy už selhává hledání); při kolech točených málo pomáhá pomalu (11 → 21 %, návaznost přečtených jednotek 517 proti 474 tisícinám bitu). Svědectví na slovo s délkou textu neroste (medián 7 až 8 pootočení na zbytek). Tímhle lamačem se nedá říct, kolik textu by stačilo. · I49: Prvnímu lamači víc textu nepomůže při kolech točených naplno; při kolech točených málo pomáhá pomalu (11 → 21 % při osminásobku textu); jedno rozdání na délku (italština po slabikách, pomůcka s krokem 2, 12 / 24 / 48 / 96 tisíc napsaných slov: kola naplno správně přečteno 6 / 5 / 5 / 4 %, entropie lamače proti pravému kolu 7,82 / 7,82, 7,95 / 7,95, 8,25 / 8,12, 8,56 / 8,27; kola málo 11 / 11 / 20 / 21 %, 7,62 / 7,70 až 8,15 / 8,18)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Stačilo by prvnímu lamači víc textu?; docs/fakta/fakta.toml I49"
fakta = ["I49"]
soubory = ["wheel_device_solver_scale_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Stačilo by prvnímu lamači víc textu?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_device_solver_scale_run.txt](wheel_device_solver_scale_run.txt).
