# docs/todo

`todo.toml` je zkrácený přepis `TODO.md` pro rychlé čtení agentů (`tomllib`, grep): jeden `[[ukol]]` na položku v pořadí souboru, pole `id`, `priorita`, `oddil`, `nazev`, `remotefox`, `stav`, `pohled`, `co`, `fakta`.
Zdroj pravdy je zatím `TODO.md`; při zápisu do TODO (nová položka, změna stavu, smazání hotové) psát do obou souborů, nové `id` dostane další volné číslo `T120` a dál, stará se nepřečíslovávají.
Pole `priorita`, `stav`, `pohled` a `remotefox` chybí tam, kde je v `TODO.md` nemá ani položka, ani její oddíl; `co` je jedna věta, co je třeba udělat.
