# fakta.toml

`fakta.toml` je zkrácený přepis tabulek z `docs/FAKTA.md` pro rychlé čtení (agenti, `grep`, `tomllib`): jeden záznam `[[fakt]]` na řádek tabulky, v pořadí souboru, s jednou větou, klíčovými čísly, kontrolou a odkazem.
Zdroj pravdy je zatím `docs/FAKTA.md`; čísla a jména souborů jsou z něj opsaná, při rozporu platí FAKTA.md. Úplná čísla, meze a kontrola jsou jen tam.
Čtení: `tomllib.load(open('docs/fakta/fakta.toml','rb'))['fakt']` dá seznam slovníků s poli `kod`, `stav` (`✔` `⚠` `✖` a další značky; chybí, když ho řádek nemá), `sekce`, `stazeno` (jen oddíl N), `fakt`, `cisla`, `kontrola`, `odkaz`.
Řádky oddílu O (porovnání s literaturou) mají `kod` s předponou `O/`, protože jejich první sloupec je výčet odkazů na kódy A až I, ne vlastní kód.
