# Míry: co se na každém textu počítá

Druhý box [systému měření](../../SYSTEM.md). Jedna funkce (`measured` ve `scripts/metrics.py`) vezme text jako odstavce řádků slov a vrátí 38 čísel. Stejná funkce měří rukopis i výstup stroje. Hodnoty pro rukopis jsou v [tabulkách](tabulky.md).

Prvních 21 měr je síto faktů (`scripts/facts.py`), zbylých 17 pochází ze souhrnu strojů (`scripts/unglued_machines.py`). Kde míra odečítá náhodu, je řečeno jak.

## Znaky a slovo

| míra | co říká | jak se počítá |
|---|---|---|
| bity na znak | kolik informace nese jeden znak | entropie znaku při znalosti předchozího |
| pevnost pozic znaků | jak pevné místo ve slově má každý znak | podíl výskytů znaku na jeho nejčastějším místě |
| délka slova | průměrná délka | ve znacích přepisu |
| rozptyl délky slova | jak moc se délky liší | směrodatná odchylka, jednou na první části textu (síto), jednou na celém textu |
| délka dvaceti nejčastějších slov | jsou častá slova kratší? | průměrná délka dvaceti nejčastějších proti průměru textu; v jazycích pod 1 |
| mimo vzorec | kolik slov nejde zapsat jako přední kus + počet `e` + zadní kus | podíl slov |
| čtyři nejčastější jádra | jak moc text stojí na pár jádrech | podíl slov, která mají jedno ze čtyř nejčastějších jader |
| vazba předního a zadního kusu | jak moc zadní kus slova závisí na předním | bity nad textem zamíchaným po stránkách |

## Slovník

| míra | co říká | jak se počítá |
|---|---|---|
| různých slov v prvních 10 000 | velikost slovníku | pevná délka, aby šla srovnat půlka s celkem |
| z nich jednou | kolik různých slov se vyskytne jen jednou | podíl z různých slov |
| jednou ze všech slov | jak často čtenář takové slovo potká | podíl ze všech slov textu |
| podíl slov psaných jednou | totéž ze síta | na prvních 9 000 slovech |
| různých slov na slovo | bohatost slovníku | na prvních 9 000 slovech |
| entropie slov | jak rovnoměrně se slova střídají | na prvních 20 000 slovech |
| pokrytí deseti nejčastějšími slovy | kolik textu dělá deset slov | na prvních 12 000 slovech |
| slov známých z B | kolik slov textu se vyskytuje v jazyce B téhož korpusu | jen údaj, rozsah nemá |

## Šev mezi slovy

Konec slova a začátek dalšího na sobě v rukopisu závisí silněji než v jazycích.

| míra | co říká | jak se počítá |
|---|---|---|
| vazba přes mezeru | poslední znak slova → první znak dalšího | bity, ze síta |
| šev | totéž, jak se měří u strojů | bity nad textem zamíchaným po stránkách |
| vazba uvnitř řádku | šev jen mezi slovy téhož řádku | milibity nad zamíchanými dvojicemi |
| vazba přes konec řádku | šev mezi posledním slovem řádku a prvním dalšího | milibity; v rukopisu kolem nuly |
| poslední znak proti slovu | co předpoví začátek dalšího slova líp: poslední znak, nebo celé slovo? | poměr; nad 1 vede znak |
| `qok` po `-y` | jakou podobu má jádro na `k` po slově na `-y` | podíl `qok` mezi `k`, `ok`, `qok` |
| `ok` po `-n` | totéž po slově na `-n` | podíl `ok` |
| `ch` s předponou | jak často má jádro na `ch` před sebou `o` nebo `qo` | podíl slov |
| koncovka → další jádro | co koncovka slova říká o jádru dalšího | bity nad zamíchanými bloky |

## Pořadí slov

| míra | co říká | jak se počítá |
|---|---|---|
| návaznost slov | co předchozí slovo říká o dalším nad to, co řekne jeho první a poslední znak | bity na slovo na textu, který model neviděl |
| návaznost jader | totéž pro jádra slov | bity |
| opakované dvojice | kolik dvojic sousedních slov se v textu opakuje | poměr proti týmž slovům zamíchaným |
| řetěz ABA | jak často se slovo vrátí ob jedno | poměr proti řetězu, který zná jen poslední znak předchozího slova |
| shoda koncovek sousedů | mají sousední slova stejnou koncovku častěji než náhodou? | poměr proti stránce zamíchané; v jazycích se shodou 1,4 až 1,7 |

## Stránka a arch

| míra | co říká | jak se počítá |
|---|---|---|
| shluky častých slov | drží se častá slova v sousedních blocích? | bloky 200 slov, dvacet nejčastějších slov; hod mincí dá 1 |
| obliba koncovek | co blok sta slov říká o koncovce slova | milibity nad zamíchanými slovy |
| arch → zadní kus | totéž pro zadní kus slova a blok 300 slov | bity nad zamíchanými bloky |
| vlastní opakovaná slova | má úsek 90 slov slova, která se opakují jen v něm? | podíl úseků; měří téma |
| slova vázaná na odstavec | drží se slova svého úseku víc než při rozdání náhodou? | poměr; 1 znamená žádné téma |
| jednou: začátek řádku proti vnitřku | stojí slova psaná jednou častěji na začátku řádku? | poměr podílů u řádků s pěti a více slovy |

## Co o mírách vědět

- **Bloky místo archů.** Stroj nemá archy, takže „arch“ je tady blok 300 slov a „odstavec“ úsek 90 slov. Skutečné archy rukopisu měří jednorázové pokusy.
- **Délka textu.** Míry slovníku se berou na pevném počtu slov. Entropie a pokrytí berou první část textu, takže kratší vzorek (půlka A má 5 000 slov) vyjde jinak z důvodu délky, ne obsahu.
- **Půlky nejsou stejně velké.** Dělí se podle počtu odstavců; první půlka B má 13 580 slov, druhá 9 504.
- **Slučování variant.** Všechny míry čtou text se sloučenými volnými variantami znaků.
