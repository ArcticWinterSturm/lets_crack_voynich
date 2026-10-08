# Spojení dokumentů: kolo (f57v) a list naproti (f66r)

Pracovní stránka. Kolo na f57v a list f66r jsou jeden kus pergamenu a list používá znaky, které jinde než na kole nejsou. Tady se sbírají teorie o tom, **jak** k sobě patří, a zkoušejí se jedna po druhé. U každé stojí, co říká, čím se zkouší a jak dopadla. Čísla a meze jsou ve spisu [ZNACKY.md](ZNACKY.md) a v `docs/pozorovani/`, tady jen výsledek.

Zadání RemoteFox (8. 10. 2026, 4:50): rozkládat slova na předložku, kořen a koncovku, hledat jejich písmena na kole, dívat se, co se stane, když se prstence pootočí tak, aby se srovnaly různé věci (třeba současný znak a poslední znak předchozího slova), a hledat pravidlo, které řádky listu dělá. „Bude to možná souviset s tím přechodovým grafem a buď se nějak vybere souhláska, nebo tak.“

## Co je dané

- **List:** vlevo sloupec 15 slov, vedle něj sloupec 34 znaků (jeden u každého řádku), vpravo 32 řádků textu. Obrázek se čtením a přepis jsou v [analýze kola](remotefox_analyza_kola.md#list-naproti-kolu-f66r).
- **Sloupec slov jde po čtvrtém prstenci kola proti směru hodin:** 8 slov z 15 začíná nebo končí položkou, na kterou vyšlo ([obrázek a čísla](remotefox_analyza_kola.md#sloupec-slov-jde-po-ctvrtem-prstenci), I70). Stopa, asi jedna ku deseti, že je to náhoda z hledání.
- **Sloupec znaků bere ze značek prstenců 1 a 3:** `sh`, 169 a 172 jsou na kole jen tam ([čísla](remotefox_analyza_kola.md#cislovane-znaky-na-listu-a-na-kole), I71).
- **Tři slova sloupce jsou znak čtvrtého prstence, střed a znak stojící vedle slova:** `rary` = `r` `ar` `y`, `fary` = `f` `ar` `y`, `salf` = `s` `al` `f`.

## Teorie

| č. | teorie | čím se zkouší | stav |
|---|---|---|---|
| 1 | **Znak z kola říká, co se v řádcích vedle slova nepíše.** V řádcích u slova sloupce chybí slova končící jeho položkou čtvrtého prstence (rychlý počet: 11 proti 23). | Rozložit slova řádků na začátek, jádro a koncovku a pro každý znak sloupce a každou položku prstence spočítat, které části v jeho řádcích chybějí a které přebývají; proti přeházeným řádkům; totéž na f49v. | běží (agent) |
| 2 | **Šev je pootočení prstence.** Začátek slova se najde tak, že se prstence pootočí podle posledního znaku předchozího slova (a možná podle znaku řádku). | Hrubou silou: všechny dvojice prstenců, všechny dvojice „co s čím srovnat“, na řádcích listu i na textu téže ruky; proti přeházeným slovům; se zasazeným pravidlem jako kontrolou. | běží (agent) |
| 3 | **Shoda sloupce slov se čtvrtým prstencem není náhoda z hledání.** | Totéž hledání pustit na jiné sloupce patnácti slov (popisky jiných stránek, náhodná slova knihy) a podívat se, jak často najde stejně dobrou shodu. Nezávislá kontrola skriptu. | běží (agent) |
| 4 | **Slova sloupce jsou poskládaná z kola:** znak čtvrtého prstence, střed, znak ze sloupce znaků; u slov, kde položka prstence není písmeno, kterým slovo může začínat nebo končit (`x`, `k`, `c`, 170, `m`), platí jiné pravidlo. | Rozklad všech patnácti slov, co mají společného ta, která nesedí, a jestli středy (`ar`, `al`) jsou slova z kola. | dělám |
| 5 | **Čtvrtiny a přechodový graf středu:** odstavce nebo bloky listu odpovídají čtvrtinám kola a nápisy středu říkají, kam se jde dál. | Kde na kole leží položky jednotlivých bloků, kolik bloků padne do které čtvrtiny, a jestli se text listu po blocích liší tak, jak se liší čtvrtiny kola. | čeká |
| 6 | **Řádek je rozvinutí toho, co stojí na kole na paprsku jeho slova.** | Slova řádků proti slovům prstenců 1 a 3 na stejném paprsku: stejná jádra, stejné začátky. | čeká |

## Deník

- **04:51** Stránka založena. Tři agenti dostávají teorie 1, 2 a 3; každý píše vlastní skript, vlastní výpis a vlastní poznámky do `docs/pozorovani/`. Teorie 4 až 6 dělám sama.
