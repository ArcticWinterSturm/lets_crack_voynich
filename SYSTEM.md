# Jak měříme

Od 4. 10. 2026 má měření jednu cestu. Rukopis existuje ve čtyřech podobách, na každou se pustí stejná sada měr, výsledkem je tabulka pro každou podobu a stroje se zkoušejí proti těm tabulkám. Každé políčko níž vede na stránku, která ho popisuje.

![Schéma měření: korpusy, jedna sada měr, tabulka pro každý korpus, stroje proti tabulkám](docs/system/system.svg)

## Proč to tak je

Dřív měl každý pokus vlastní čtení přepisu a vlastní čísla. Když se ukázalo, že [slitá slova jsou zvyk v psaní mezer](docs/pozorovani/odlity_korpus.md), muselo se 66 strojů přeměřit ručně psaným skriptem. Každá další úprava textu by znamenala totéž znovu. Teď je úprava textu jeden box vlevo a zbytek se přepočítá sám.

## Čtyři boxy

1. **[Korpusy](docs/system/korpusy.md).** Přepis se nemění. Všechna slova jsou v jedné tabulce (`data/corpus/tokens.tsv`) s polohou a s vrstvami úprav; korpus je seznam vrstev, které se zapnou. Teď jsou čtyři: jak je psán, očištěný, opatrně rozdělený, volně rozdělený.
2. **[Měření](docs/system/miry.md).** Jedna funkce vezme text (odstavce, řádky, slova) a vrátí 38 čísel: 21 faktů síta a 17 měr ze souhrnu strojů. Je jí jedno, jestli text napsal písař, nebo stroj.
3. **[Tabulky](docs/system/tabulky.md).** Pro každý korpus jedna: každá míra na jazyce A a B, na jejich půlkách a na rukách 1 až 3. K tomu rozsah, do kterého se musí stroj vejít. Rozsah se bere z toho, jak se liší dvě půlky téhož textu, ne od oka.
4. **[Stroje](docs/system/stroje.md).** Stroj napíše text, text projde stejnými vrstvami jako korpus, změří se stejnou sadou a porovná s tabulkou toho korpusu.

## Jak se to pouští

Všechno z adresáře `data/`, před příkazem `PYTHONPATH=../scripts uv run --project .. python`:

| krok | příkaz | co vznikne |
|---|---|---|
| postavit korpus | `../scripts/corpus.py build` | `data/corpus/tokens.tsv` |
| slovník po vrstvách | `../scripts/corpus.py table` | `data/corpus/table_run.txt` |
| změřit korpusy | `../scripts/metrics.py tables` | `data/metrics/tables/*.tsv` (asi minuta) |
| změřit stroje | `../scripts/metrics.py machines` | `data/metrics/machines.jsonl` (hodiny; navazuje, kde skončil) |
| seřadit stroje | `../scripts/metrics.py summary` | `data/metrics/machines_*.tsv` |
| stránky s tabulkami | `../scripts/metrics.py markdown` | `docs/system/tabulky.md`, `docs/system/vysledky_stroju.md` |
| schéma nahoře | `../scripts/system_diagram.py` | `docs/system/system.svg` (korpusy bere ze seznamu v `metrics.py`) |

## Jak přidat další věc

- **Nové rozdělení nebo úprava textu:** nový sloupec a vrstva v `scripts/corpus.py`, s kontrolou, jak často pravidlo zasáhne tam, kde nemá. Pak řádek do `STACKS` v `scripts/metrics.py` a znovu `tables`, `machines`, `summary`, `markdown`.
- **Nová míra:** řádek do funkce `measured` v `scripts/metrics.py` a český název do `CZECH`. Tabulky i stroje ji dostanou při dalším běhu.
- **Nový stroj:** zápis do seznamu `MACHINES` v `scripts/unglued_machines.py`; stačí funkce, která vrátí text jako odstavce řádků slov.

## Pojistky

- **Stejný text jako dřív.** Korpus „jak je psán“ dává do slova stejné odstavce jako starý čtenář přepisu (`tests/test_corpus.py`), takže 21 faktů síta vychází stejně jako před přestavbou.
- **Každá vrstva má kontrolu planých zásahů.** Znak navíc: 24,1 % prvních slov řádku proti 2,1 % u druhých slov. Řez slitých slov: 85 až 90 % hranic správně na textech, kde jsou hranice známé.
- **Škála má změřené reference.** Stejnorodý vzorek téhož textu (každá druhá stránka B) má 36 měr z 36, mimo vzorek 30 až 35; jiná část rukopisu (jiná ruka a oddíl) 21 až 28; jazyk A 17 až 24. Proti tomu se má číst každý počet u stroje.
- **Rozsahy jsou z dat.** Od nejnižší po nejvyšší hodnotu jazyka a jeho dvou půlek, na obě strany rozšířeno o jejich rozpětí, nejméně o 5 % hodnoty.

## Co v systému zatím není

- **Tabulka „co text žádá po zařízení“** z `docs/hypotezy_agenti/mechanismus.md` (kotouče, políčka tabulky, skutečné archy). Čte skutečné archy a složky, které stroj nemá; do sady měr se dostala jen její část (šev, vazba kusů, arch po blocích 300 slov).
- **Jednorázové pokusy** v `EXPERIMENTY.md` zůstávají, jak byly, se svým čtením a svým výpisem. Jsou to záznamy; přepisovat je by mohlo tiše posunout stará čísla.
- **Čtyři odvážnější vrstvy** (konec řádku, počet čárek, pravopis ruky, začátek slova podle předchozího konce) jsou popsané v [korpusech](docs/system/korpusy.md#co-jeste-neni-vrstva).
