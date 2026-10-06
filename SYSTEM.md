# Jak měříme

Měření má jednu cestu. Text z kteréhokoli zdroje (kus rukopisu, stroj, skutečný jazyk) projde stejnou úpravou, změří se stejnou sadou měr a pak se dva takové texty srovnají: jeden dá rozsah, druhý se do něj má vejít. Každé políčko schématu vede na stránku, která ho popisuje.

![Schéma měření: zdroje textu, podoby textu, jedna sada měr, srovnání dvou zdrojů](docs/system/system.svg)

## Co se změnilo 5. 10. 2026 a proč

- **Mezery jsou nejméně spolehlivá věc v přepisu.** Slitá slova jsou zvyk písaře a za kresbou uprostřed řádku se začíná psát znovu jako na začátku řádku. Přibyla proto podoba textu rozdělená na samostatná slova, příznak řádku přerušeného kresbou a tři vzorky, které drží souvislý a přerušený text zvlášť.
- **Podoba textu si místo musí zasloužit.** [Čtvrtá recenze](docs/pozorovani/recenze_2026-10-06_b.md) ukázala, že po rozdělení slov „až do konce“ vyjde podíl slov psaných jednou stejně pro rukopis i pro jeho znaky v náhodném pořadí. Od té doby platí: než se proti nějaké podobě cokoli měří, musí v ní míry poznat rukopis od textu beze slov. Rozdělení do konce tím neprošlo a korpusem není; mezery nalezené znovu neprošly kontrolou na jazycích. Obojí je popsané v [korpusech](docs/system/korpusy.md#co-se-korpusem-nestalo).
- **Srovnává se cokoli s čímkoli.** Dřív uměl systém jen „stroj proti jazyku B“. Na přání RemoteFox je srovnání funkce dvou textů a do systému přibyly texty skutečných jazyků, i poškozené stejně jako rukopis (slepené, slepené a znovu rozdělené).

## Čtyři boxy

1. **Zdroje textu.** Kusy rukopisu (jazyk A a B, ruce, půlky, [souvislý a kresbou přerušený text](docs/system/korpusy.md#radky-prerusene-kresbou)), [stroje a šifry](docs/system/stroje.md) a [texty jazyků](docs/system/jazyky.md), jak jsou i slepené zvykem rukopisu.
2. **[Podoby textu](docs/system/korpusy.md).** Přepis se nemění. Všechna slova jsou v jedné tabulce (`data/corpus/tokens.tsv`) s polohou a s vrstvami úprav; podoba je seznam vrstev, které se zapnou. Je jich šest: jak je psán, očištěný, opatrně rozdělený, volně rozdělený, rozdělený na samostatná slova a od 6. 10. 2026 [bucket korpus](docs/system/korpusy.md#bucket-korpus), kde je každá jednotka jeden bucket začátek, jádro, koncovka. Text stroje projde týmiž vrstvami; proti bucket korpusu stroje zatím změřené nejsou.
3. **[Míry](docs/system/miry.md).** Jedna funkce vezme text (odstavce, řádky, slova) a vrátí 38 čísel. Je jí jedno, kdo text napsal. U každé podoby je změřeno, [které míry v ní poznají rukopis od textu beze slov](docs/system/miry.md#ktere-miry-plati-ve-ktere-podobe).
4. **[Srovnání](docs/system/srovnani.md).** Rozsah se bere z toho, jak se liší celek a dvě půlky téhož textu. Výsledkem je počet měr, které druhý text v rozsahu má, a seznam těch, které nemá; počítá se oběma směry. Hotové výsledky: [tabulky rukopisu](docs/system/tabulky.md), [stroje](docs/system/vysledky_stroju.md) (822 běhů: 66 strojů z [přehledu strojů](docs/hypotezy_agenti/mechanismus.md), dvě podoby šifry Naibbe, návod pro písaře a čtyři kontroly), [jazyky](docs/system/vysledky_jazyku.md).

## Jak se to pouští

Všechno z adresáře `data/`, před příkazem `PYTHONPATH=../scripts uv run --project .. python`:

| krok | příkaz | co vznikne |
|---|---|---|
| postavit korpus | `../scripts/corpus.py build` | `data/corpus/tokens.tsv` |
| slovník po vrstvách | `../scripts/corpus.py table` | `data/corpus/table_run.txt` |
| změřit kusy rukopisu | `../scripts/metrics.py tables` | `data/metrics/tables/*.tsv` (asi čtyři minuty) |
| změřit stroje | `../scripts/metrics.py machines` | `data/metrics/machines.jsonl`; dopočítá jen podoby, které u běhu chybí, a text stroje si nechá v `data/metrics/texts/` (mimo git) |
| ověřit uložené běhy | `../scripts/metrics.py verify` | text stroje napíše znovu a čísla musí vyjít do posledního místa |
| změřit jazyky | `../scripts/metrics.py languages` | `data/metrics/languages.jsonl` (hodiny; navazuje, kde skončil) |
| srovnat výběr zdrojů oběma směry | `../scripts/metrics.py compare` | `data/metrics/sources.jsonl`, výpis `data/metrics/compare_run.txt` |
| seřadit stroje a jazyky | `../scripts/metrics.py summary` | `data/metrics/machines_*.tsv`, `data/metrics/languages_summary.txt` |
| stránky s tabulkami | `../scripts/metrics.py markdown` | `docs/system/tabulky.md`, `vysledky_stroju.md`, `vysledky_jazyku.md` |
| kontrola podob | `../scripts/extreme_corpora.py earn` | které míry kde poznají rukopis od textu beze slov |
| schéma nahoře | `../scripts/system_diagram.py` | `docs/system/system.svg` (podoby bere ze seznamu v `metrics.py`) |

## Jak přidat další věc

- **Nová úprava textu:** nový sloupec a vrstva v `scripts/corpus.py`, s kontrolou na textu se známou odpovědí. Pak ji zapsat do `STUDIED` v `scripts/metrics.py`, pustit `tables` a `extreme_corpora.py earn`. Do `STACKS` (a tím ke strojům) patří, až když v ní míry poznají rukopis od jeho zamíchaných znaků.
- **Nová míra:** řádek do funkce `measured` v `scripts/metrics.py` a český název do `MEASURES`.
- **Nový stroj:** zápis do seznamu `MACHINES` v `scripts/unglued_machines.py`; stačí funkce, která vrátí text jako odstavce řádků slov.
- **Nové srovnání:** `metrics.source_of(název, text, podoba)` pro oba texty a `metrics.similar(reference, text, podoba)`.

## Pojistky

- **Stejný text jako dřív.** Korpus „jak je psán“ dává do slova stejné odstavce jako starý čtenář přepisu (`tests/test_corpus.py`). Staré sloupce tabulky slov jsou po přidání nových bajt po bajtu stejné a staré buňky tabulek měr také.
- **Uložené běhy strojů jdou zopakovat.** Stroje mají pevná semínka; při přidání nové podoby se staré podoby nepočítají znovu. Ověřeno na prvním textu každého ze 73 strojů ve starých podobách: každé číslo vyšlo stejně.
- **Každá vrstva má kontrolu na textu se známou odpovědí.** Znak navíc: 24,1 % prvních slov řádku proti 2,1 % u druhých slov. Opatrný řez: 85 až 90 % hranic správně. Řez na samostatná slova: 74 % slepených dvojic správně, 9 % jinak, 12 % nechá celé. Bucket korpus: 96,8 % pravých jednotek vrácených celých, 78,1 % slitých hranic nalezeno, 77,7 % zvlášť psaných kusů přilepeno; dvojici slepenou přes mezeru píše rukopis jinde jako jedno slovo v 64 %, u kontrolních slov ve 23 %.
- **Škála má změřené reference.** Stejnorodý vzorek téhož textu (každá druhá stránka B) má 36 měr z 36, mimo vzorek 30 až 35; jiná část rukopisu 21 až 28; jazyk A 17 až 24; dvě díla v téže skutečné řeči 18 až 25, nepříbuzné jazyky 8 až 12 ([srovnání](docs/system/srovnani.md#pravitko-mezi-jazyky)).
- **Rozsahy jsou z dat.** Od nejnižší po nejvyšší hodnotu textu a jeho dvou půlek, na obě strany rozšířeno o jejich rozpětí, nejméně o 5 % hodnoty.

## Co v systému zatím není

- **Tabulka „co text žádá po zařízení“** z `docs/hypotezy_agenti/mechanismus.md` (kotouče, políčka tabulky, skutečné archy). Čte skutečné archy a složky, které stroj nemá.
- **Jednorázové pokusy** v `EXPERIMENTY.md` zůstávají, jak byly, se svým čtením a svým výpisem.
- **Čtyři odvážnější vrstvy** (konec řádku, počet čárek, pravopis ruky, začátek slova podle předchozího konce) jsou popsané v [korpusech](docs/system/korpusy.md#co-jeste-neni-vrstva).
- **Stroje proti bucket korpusu.** Podoba má tabulku a prošla kontrolou se zamíchanými znaky, ale uložené běhy strojů ji ještě nemají: dopočítá je `metrics.py machines` (jen chybějící podobu), pak `summary` a `markdown`. Do té doby skripty, které čtou výsledky strojů po všech podobách (`scripts/machines_rerank.py`, `scripts/extreme_corpora.py machines`), na podobě bez běhů spadnou.
- **Společná půda pro rukopis a jazyky.** Podoba, která by nezávisela na písařových mezerách ani na vzorci slova (mezery nalezené znovu), kontrolou neprošla; jazyky se proto srovnávají s rukopisem, jak je psán, a jako poškozené stejným zvykem.
- **Kus psaní jako řádek.** Vzorky přerušeného textu berou řádek, jak je v přepisu; část řádku po jedné straně kresby se jako samostatný řádek neměří.
- **Oprava jedné míry.** „Koncovka → další jádro“ se měří proti zamíchání, které nedrží první a poslední slovo řádku; přepočet je v `TODO.md`.
