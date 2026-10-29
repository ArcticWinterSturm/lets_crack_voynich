# 2026-10-07 wheel_device_solver2

```toml
jmeno = "wheel_device_solver2"
datum = 2026-10-07
datum_zdroj = "git: commit 0684fd55, který přidal nejstarší soubor"
rodina = ""
co = "Druhý lamač: jde pomůcka rozlousknout z návaznosti?"
otazka = "Can the wheel device be broken from its own output by the order of the units? (second breaker, 7 Oct 2026)"
mira = "The likelihood of the pairs of neighbouring units in a line: every unit has its own distribution of the unit that follows, with a Dirichlet prior (BETA for every unit), and the measure is the logarithm of the marginal likelihood of the text, in nats. A rest not placed has each of its atoms as a unit of its own. Putting two atoms on one unit pays when they are followed and preceded by the same units."
nula = "nezapsáno"
kontrola = "The same text with the rests dealt anew among the places (solver.dealt_anew): the breaker must find no order on the odd lines. The breaker with a wrong rule of turning (the row read backwards) must do clearly worse."
skript = "scripts/archive/wheel_device_solver2.py"
skripty = ["scripts/archive/wheel_device_solver2.py"]
commit = "0684fd55"
verdikt = "zčásti"
vysledek = "zčásti. Lamač s mírou na návaznosti sousedních jednotek přečte na neviděných řádcích 35 až 90 % slov (latina málo 64,8 %, naplno 90,4 %; italština málo 35,4 %, naplno 80,1 %), ale jen se známou čtvrtinou stránky a kolem 48 tisíc slov; na 12 tisících a bez čtvrtiny 0,0 až 5,5 %. Míra je v pořádku (z návaznosti se kolo poznat dá, z četností ne), vázne hledání; kontroly prošly. Výsledek je křehký. Pro rukopis při 24 tisících slov: 27 a 48 % u kol málo, 1 až 2 % u kol naplno, bez čtvrtiny 2 %; pouštět nemá smysl. · I54: Druhý lamač (podle návaznosti) vlastní pomůcku zčásti rozlouskne: se známou čtvrtinou stránky a 48 tisíci slov; bez znalosti čtvrtiny ne (správně přečtených slov na lichých řádcích, čtvrtina známá, 12 / 24 / 48 tisíc slov: latina kola málo 16,8 / 26,9 / 64,8 %, naplno 0,0 / 2,3 / 90,4 %; italština málo 7,9 / 47,5 / 35,4 %, naplno 0,0 / 1,2 / 80,1 %; návaznost při 48 tisících přečtené / zbytky / otevřený text 1 083 / 339 / 1 292, 1 183 / 285 / 1 292, 808 / 256 / 1 073, 809 / 257 / 1 073 tisícin bitu. Čtvrtina neznámá: 0,0 až 5,5 % ve všech dvanácti případech)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Druhý lamač: jde pomůcka rozlousknout z návaznosti?; docs/fakta/fakta.toml I54"
fakta = ["I54"]
soubory = ["wheel_device_solver2_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Druhý lamač: jde pomůcka rozlousknout z návaznosti?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_device_solver2_run.txt](wheel_device_solver2_run.txt).
