# Jazyky: skutečné texty jako zdroj

Jeden ze zdrojů textu v [systému měření](../system.md). Srovnání s jazyky se do 5. 10. 2026 dělalo vždy proti rukopisu, jak je psán, a texty jazyků systémem neprocházely vůbec. Teď jdou stejnou cestou jako stroje: stejné řádky, stejná sada měr, stejné srovnání. Výsledky jsou ve [výsledcích jazyků](vysledky_jazyku.md), rozbor v [krajních korpusech](../../pozorovani/krajni_korpusy.md#jazyky-stejnou-cestou).

## Které texty

Složka `data/period` (přehled v `docs/distributed/korpusy/jazyky_skupiny.md`). Z každého textu prvních 20 000 slov, malá písmena, bez diakritiky, v řádcích a odstavcích stejně dlouhých jako v jazyce B. Text musí mít aspoň 12 000 slov.

Změřen je největší text každé z 83 jazykových skupin (čtyři skupiny tak dlouhý text nemají: kornština, kumánština, lombardština, piemontština). Zbylých asi 590 textů se nestihlo; běh `metrics.py languages` na ně naváže, kde skončil.

## Tři podoby

1. **Jak je.** Čte se proti tabulce rukopisu „jak je psán“.
2. **Slepený zvykem rukopisu.** Mezera za slovem vypadne tak často, jak ji rukopis vynechává za slovem téže délky (1, 2, 3, 4 a víc znaků; zvlášť pro slovo, které je samo přilepené k předchozímu). Zvyk je odečtený z opatrného čtení rukopisu a vynechá asi 16 % mezer (rukopis 17 %). Čte se zase proti „jak je psán“, protože psaný rukopis je ten slepený text.
3. **Slepený a znovu rozdělený.** Slepený text projde opatrným řezem naučeným na něm samém. Místo vzorce slova, který jazyk nemá, stojí „jedna slabika“ (souhlásky, samohlásky, souhlásky). Jen texty latinkou. Čte se proti tabulce „opatrně rozdělený“.

Vlastní řezy rukopisu (podle vzorce jeho slova) na jiné písmo použít nejdou.

## Jazyk poškozený stejně jako rukopis

Podoby 2 a 3 jsou pokus se známou odpovědí. U jazyka víme, kde slova končí, takže jde změřit, co slepení a řez samy udělají s mírami, a kolik hranic se vrátí.

- **Druhé pravidlo slepování,** aby bylo vidět, jak moc výsledek visí na pravidle: nejčastější krátké slovo textu (do tří písmen) se lepí tak často jako nejčastější krátké slovo rukopisu, druhé jako druhé a tak dál; ostatní slova jako ostatní slova rukopisu. Obě pravidla dávají skoro stejná čísla.
- **Řez vrátí míň hranic než u rukopisu.** Na textech jazyků se vrátí 58 % vynechaných mezer (druhé pravidlo 50 %) a 5 % slov, která slepená nebyla, řez rozdělí. Kontrola řezu na rukopisu samém dávala 85 až 90 %; „jedna slabika“ je hrubší náhrada vzorce.
- **Kontroly:** tentýž text se slovy zamíchanými a se znaky zamíchanými uvnitř každého slova, stejnou cestou.

## Co o tom vědět

- **Jedenáct měr je šitých na znaky rukopisu** (`qok` po `-y`, `ok` po `-n`, `ch` s předponou, jádra, přední a zadní kus, obliba koncovek). Na latince se spočítají, ale znamenají málo; výsledky je označují a uvádějí počet i bez nich.
- **Řádky jsou umělé.** Text jazyka se láme po stejném počtu slov jako rukopis, ne tam, kde ho lámal jeho písař. Míry okraje řádku proto u jazyků říkají jen „nic tam není“.
- **Společná půda chybí.** Podoba, která by nezávisela na mezerách ani na vzorci slova (mezery nalezené znovu), [neprošla kontrolou](korpusy.md#co-se-korpusem-nestalo).
