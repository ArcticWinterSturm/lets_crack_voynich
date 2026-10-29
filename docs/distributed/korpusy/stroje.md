# Stroje: jak se zkouší proti tabulkám

Jeden ze zdrojů textu v [systému měření](../system.md). Stroj je cokoli, co umí napsat text podobný rukopisu: kotouče, mřížky, list se seznamem slov, šifra nad skutečným textem, návod pro písaře. Popsané jsou v [`docs/hypotezy_agenti/mechanismus.md`](../../hypotezy_agenti/mechanismus.md).

## Postup

1. **Stroj napíše text.** Většina strojů šifruje skutečné texty v jazycích; každý stroj se pouští na několik textů (4 až 25) a bere se medián.
2. **Text projde stejnou úpravou jako korpus.** Viz níž.
3. **Změří se stejnou sadou.** Týchž [38 měr](miry.md) jako rukopis, stejnou funkcí. S tabulkou se porovnává 36 z nich; počet slov a podíl slov známých z B rozsah nemají.
4. **Porovná se s tabulkou toho korpusu.** U každé míry: je medián stroje v rozsahu jazyka B?

## Stejná úprava jako korpus

Proti tabulce „opatrně rozdělený“ nejde postavit nerozdělený výstup stroje; srovnával by se rozříznutý rukopis s nerozříznutým strojem. Text stroje proto projde týmiž vrstvami:

| vrstva | u rukopisu | u stroje |
|---|---|---|
| šum | vynechají se slova se vzácným nebo nečitelným znakem | nic; stroj šum nepíše |
| volné varianty | sloučí se při čtení | sloučí se po ostatních vrstvách (do 5. 10. se u stroje neslučovaly; opraveno) |
| znak navíc | pravidlo naučené na rukopisu | totéž pravidlo, naučené na textu stroje |
| řez slitých slov | kusy naučené na rukopisu | kusy rukopisu, samostatná slova z textu stroje |
| řez na samostatná slova | slova, která rukopis píše samostatně aspoň desetkrát | slova, která samostatně aspoň desetkrát píše stroj |

Stroj, který znak navíc na začátku řádku nepíše, o nic nepřijde: pravidlo u něj zasáhne jen tak často jako u druhých slov řádku.

## Kdy stroj sedí

Tabulka má u každé míry rozsah pro jazyk B a pro jazyk A.

- **Odkud je rozsah:** od nejnižší po nejvyšší hodnotu jazyka a jeho dvou půlek, na obě strany rozšířeno o jejich rozpětí, nejméně o 5 % hodnoty. Říká, jak moc se liší dva kusy téhož rukopisu.
- **Co se počítá:** kolik z 36 měr má stroj v rozsahu B a které jsou mimo. Dvě míry rozsah nemají: počet slov a podíl slov známých z B.
- **Co je v téhle škále „sedí“:** tři reference, stránka s výsledky je u každého korpusu uvádí nahoře. (1) Stejnorodý vzorek téhož textu, každá druhá stránka B: 36 z 36 proti rozsahům z tabulky, 30 až 35 proti rozsahu jen z ostatních stránek. (2) Jiná část rukopisu, půlka B proti rozsahu z druhé půlky: 21 až 28; půlky jdou za sebou a liší se rukou a oddílem. (3) Jazyk A proti rozsahu B: 17 až 24. Stroj s 25 měrami je tedy tak blízko jako jiná část rukopisu, ne jako vzorek téhož textu ([recenze](../../pozorovani/recenze_2026-10-05_b.md) měřila referenci 2).
- **Pořadí strojů:** podle počtu měr v rozsahu. Výsledky jsou ve [výsledcích strojů](vysledky_stroju.md) (822 běhů: 66 strojů, dvě podoby šifry Naibbe, návod pro písaře a čtyři kontroly; přehled strojů v `docs/hypotezy_agenti/mechanismus.md` má 74 řádků, sedm z nich se takhle neměřilo a jeden je tam dvakrát).

## Co se u běhu ukládá

- **Míry po podobách.** Každý běh (stroj a text) má v `data/metrics/machines.jsonl` jeden řádek s mírami pro každou podobu. Když přibude podoba, `metrics.py machines` dopočítá jen ji; staré se nepočítají znovu.
- **Text stroje.** Leží v `data/metrics/texts/` (37 MB, mimo git) a příště se nevyrábí.
- **Ověření.** `metrics.py verify` text napíše znovu a změří ve starých podobách; čísla musí vyjít přesně. Vyšla u prvního textu každého ze 73 strojů (`data/metrics/verify_run.txt`).

## Jazyky stejnou cestou

Texty skutečných jazyků jdou od 5. 10. systémem stejně jako stroje; popisuje to [stránka o jazycích](jazyky.md), výsledky jsou ve [výsledcích jazyků](vysledky_jazyku.md).

## Co o tom vědět

- **Rozsah ze souvislého textu.** Výsledky uvádějí i počet měr v rozsahu vzatém jen ze souvislého textu B (řádky bez kresby v receptech, na stránkách s textem a v lázních). Pořadí strojů se tím skoro nemění.
- **Počet měr v rozsahu je hrubé číslo.** Míry nejsou nezávislé (šev se měří čtyřmi způsoby) a nejsou stejně důležité. Důležitější je seznam měr mimo rozsah.
- **Rozsah z půlek je úzký u měr, které se mezi půlkami neliší,** a široký u těch, které závisí na délce textu. Stroj tak může vypadnout na míře, kde je od rukopisu o vlas.
- **Řez stroje používá kusy rukopisu.** Šifry, jejichž tabulky jsou odečtené ze slitého rukopisu, se proto řežou víc, než by měly.
- **Dřívější srovnání:** [66 strojů proti rozdělenému rukopisu](../../pozorovani/odlity_korpus.md) z 4. 10. měřilo čtyři pásma zvolená ručně. Tenhle systém je nahrazuje rozsahy z dat.
