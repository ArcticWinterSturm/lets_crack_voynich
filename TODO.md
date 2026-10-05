# Co dál

Co chceme zkoušet, které hypotézy jsou otevřené a co by mezi nimi rozhodlo. Hotové pokusy jsou v `EXPERIMENTY.md`, co přibylo naposledy v `ZMENY.md`, stav hypotéz v `HYPOTEZY.md`. Co se spočítá, z tohohle seznamu mizí.

## Kde to stojí

Text nejlíp popisuje [postup bez čitelného obsahu](HYPOTEZY.md#postup-bez-citelneho-obsahu). [Hesla ve zkratce](HYPOTEZY.md#hesla-ve-zkratce) recenzí neprošla a [popisky](VLASTNOSTI.md#popisky-a-obrazky) u kreseb se nechovají jako pojmenování věcí. Od 4. 10. se měří proti čtyřem podobám rukopisu (jak je psán, očištěný, opatrně a volně rozdělený; [Jak měříme](SYSTEM.md)). Velikost slovníku a nulová návaznost slov v podobě B byly z velké části věc slitých slov; podíl slov psaných jednou, obliba archu a okraje řádku drží i po rozdělení (A19, A22). Ze [74 strojů](docs/hypotezy_agenti/mechanismus.md#souhrnna-tabulka-vsech-stroju-proti-rukopisu-jak-je-psan) nevyrobí celý rukopis žádný, proti psanému ani proti rozdělenému textu, a žádný nemá zároveň slova psaná jednou a oblibu archu. Vyloučené třídy šifer po rozdělení drží, tři z jiného důvodu než dřív, a několik jich není přeměřených ([tabulka](SIFRA.md#co-je-jako-sifra-vyloucene)). Nejslibnější stopa zvenku zůstává řada značek na f49v, f57v a f66r (`docs/pozorovani/rada_znacek.md`). Rozhodnout může něco zvenku (obrázek, oprava, cizí rukopis), nebo mechanismus, který předpoví něco jiného než postup bez obsahu.

## Teď

V tomhle pořadí.

1. **Stroj, kde pravidla padají z postupu sama: tři věci, které se perou.** Dvě kola jsou změřená ([první](EXPERIMENTY.md#padaji-pravidelnosti-rukopisu-samy-z-sifry-ktera-se-srovnava-podle-posledniho-znaku), [druhé](EXPERIMENTY.md#da-stroj-se-samosrovnanim-zacatek-radku-oblibu-archu-a-slova-psana-jednou-jako-vedlejsi-ucinek-druhe-kolo), [dokument](docs/pozorovani/stroj_samosrovnani.md)). Šev a jeho přetržení na konci řádku padají samy; oblibu archu dá jiný list seznamu na každý arch, ale rozbije četnosti slov; slova psaná jednou, okraje řádku a pořadí řeči nepadají. Zbývá: najít rovnováhu mezi oblibou archu a četnostmi (dva zápisy, list lišící se jen u části jednotek); zdroj vzácných slov, který není víc zápisů (slití? chyby?); konec řádku (`m`); psaní na přeskáčku proměřit testy přeskládání; nezávislá recenze obou kol; stroje zapsat do `docs/hypotezy_agenti/mechanismus.md` a do seznamu strojů, ať jdou běžnou cestou měření.
2. **Co je znak navíc na začátku řádku.** Řada to není a šev prvního slova taky ne (A23): jde za prvním znakem slova, před kterým stojí, ale jinak než konce slov uvnitř řádku. Oddělit skutečné znaky navíc (`y`, `d` před `ch`, `sh`) od možných obyčejných slov na `to-`, `so-`, `ta-`, zkusit totéž u znaku před odstavcem a projít f49v řádek po řádku. Kroky jsou ve spisu [Řada značek](ZNACKY.md#co-dal).
3. **Popisky: klíč nad celým slovem.** Hotovo 5. 10.: průchod očima (I28) a hledání převodního pravidla ([zápis](EXPERIMENTY.md#jsou-popisky-jmena-veci-zapsana-klicem-podle-stranky), I29). Klíč podle stránky nad koncovkou, začátkem nebo vysokým znakem je vyloučen, pravidlo se nenašlo a sdílené popisky vypadají jako obecná slova. Zbývá, co test nevidí: klíč, který mění celé slovo, a jiný seznam věcí na každé stránce. K tomu by pomohly popisky, kde je věc jistá (dvojice „táž rostlina dvakrát“ určené lidmi, zatím 5 silných), a nezávislá recenze `scripts/label_key.py`.
4. **Po třetí recenzi: tři dluhy v měření.** Recenze dávek z 3. 10. je hotová ([recenze](docs/pozorovani/recenze_2026-10-06.md)) a věty v přehledech jsou opravené. Zbývá: (a) přepočítat míru „koncovka → další jádro“ s nulou, která drží okraje řádku, u rukopisu i u všech strojů (z recenze zatím A 0,054 a B 0,112 místo 0,030 a 0,082, pět zamíchání), a opravit čísla v `docs/FAKTA.md` a `docs/hypotezy_agenti/mechanismus.md`; (b) pustit test periody skládaný od začátku archu na rukopisu, s nulou, která drží místo v řádku, a nejdřív s kontrolou síly (8 až 28 archů na ruku je na hraně); (c) přepsat v `mechanismus.md` shrnutí a rámeček syntézy podle upozornění nahoře. Neprověřené zůstaly vnitřky strojů O, P, W a dlužné testy T1 až T7.
5. **Konec řádku: záměna, nebo jiná slova?** Stav po 5. 10. ([dokument](docs/pozorovani/konec_radku_m.md), A30 až A33): na konci řádku přibývá slov na `-am` (135 proti 5 na tisíc) a ubývá slov na `-ol` a `-or`; slova na `-ly`, `-ry` stojí všude, kde psaní končí. Jestli se tam znak mění, nebo tam stojí jiná slova, z počtů rozhodnout nejde. Zbývá najít test, který to rozliší jinak než počty: slova před koncem řádku (má slovo na `-am` stejné sousedy jako totéž slovo na `-ar` uvnitř řádku?), táž věta na dvou místech s jiným lámáním ([paralelní místa](docs/gramatika/PARALELY.md)), a pohled na skeny, jestli je `m` na konci řádku psané jinak. Vrstva `ends` v korpusu slovo jen označí.
6. **Koncovky, které si po řezu mění místa mezi stranami obliby.** Čtyři vyloučení jsou přeměřená ([zápis](EXPERIMENTY.md#drzi-ctyri-vylouceni-sifer-i-po-rozdeleni-slitych-slov)) a drží; jediná nová věc je, že po rozdělení slitých slov si mezi stranami obliby archu vymění místa dvě až pět podobných koncovek (`al`, `am`, `ar`, `ol`, `or`, `aiin`), u volného řezu nad náhodou u rukou 2 a 3 a silně na stránkách bez kreseb u ruky 3 (`al` ↔ `am`). Postavit kontrolu, která prohodí jen dvě podobné koncovky, a říct, jestli je to obliba kusů, nebo malý klíč. Šifru hesel, která by krátké kusy slévala sama, nikdo nestavěl.
7. **Proč podíl slov psaných jednou drží i po normalizaci.** Vrstvy zmenší slovník, podíl slov psaných jednou skoro ne (A22), a žádný stroj ho nemá. Stroje teď procházejí stejnými vrstvami jako korpus, proti kterému se měří; až doběhne bod 1, porovnat podíl slov psaných jednou u stroje a rukopisu v každém ze čtyř korpusů zvlášť a říct, kterou vrstvou se rozdíl mění.

## 1. Korpusy a systém měření

- **Zbylé odvážnější vrstvy korpusu:** počet čárek (`aiin` proti `aiiin`, `ee` proti `eee`), pravopis ruky (`ain`, `or`, `cho` proti `aiin`, `ol`, `cheo`) a začátek slova podle předchozího konce (`k`, `ok`, `qok`). Každá je sama hypotézou o tom, co písař dělal, a potřebuje vlastní kontrolu planých zásahů, než se stane korpusem a řádkem ve `STACKS` ([co ještě není vrstva](docs/system/korpusy.md#co-jeste-neni-vrstva)). Vrstva „konec řádku“ je v oddílu Teď.
- **Tabulka „co text žádá po zařízení“ do sady měr.** Kotouče, políčka tabulky a skutečné archy čtou stránky a složky rukopisu, které stroj nemá; v sadě měr je z ní jen šev, vazba kusů a arch po blocích 300 slov (`SYSTEM.md`, oddíl „Co v systému zatím není“). Přidat taky dosah švu na vysoký znak (D18).
- **Rozsahy na víc než jednom rozdílu.** Rozsah každé míry stojí na rozdílu dvou půlek B; kus rukopisu mimo vzorek jím projde jen z 21 až 28 měr z 36 ([recenze](docs/pozorovani/recenze_2026-10-05_b.md)). Postavit rozsahy z víc kusů (čtvrtiny, náhodné půlky po stránkách, ruce 2 a 3) tak, aby kus mimo vzorek prošel skoro vším, a pořadí strojů přepočítat z uložených hodnot (`data/metrics/machines.jsonl`; stroje se znovu pouštět nemusí). U devíti měr braných na prvních 9 000 až 12 000 slovech je hodnota celku stejná jako hodnota první půlky.
- **Síto, které zkouší i to, jestli slova existují.** Míra „slov známých z B“ a návaznost jader už v sadě jsou, první ale jen jako údaj bez rozsahu. Dát jí rozsah (druhá půlka rukopisu proti první), aby stroj, jehož slova v rukopisu nejsou, na ní padl.
- **Desetina slov mimo vzorec po opatrném řezu** (`odaiin`, `choky`, `choty`, `cheky`, `checkhy`). Vzorec tří částí ji nepopisuje a kontroly řezu o ní neříkají nic (A18). Rozhodnout, jestli je to čtvrtá část slova (`o` nebo `e` před vysokým znakem), nebo slití, které se zvlášť nepíše nikdy; volný řez ji bere jako slití.
- **Řez „slovo + přívěsek“ a opakovaný řez.** Řez vzadu (`ched+ar`, `qoked+aiin`) je nejistější než řez předního kusu; zkontrolovat ho na nejistých mezerách přepisu. Opatrný řez zbytek dál neřeže, takže asi dvacetina řezů chybí (A18); pustit ho opakovaně jako variantu vrstvy.
- **[Míra návaznosti](EXPERIMENTY.md#mira-navaznosti-slov-ktera-neoslepne-u-volnych-tvaru) pro písma se třemi a více tvary na písmeno a s variantami celých slov.** Dnešní míra (`scripts/todo_scripts.py order`) kryje jen jeden volný druhý tvar na znak.

## 2. Řádek a jeho začátek

- **Písmeno na začátku řádku, zbytek.** Znak navíc je dnes vrstva korpusu (A21) a první slovo po jeho sejmutí vypadá jako slovo uvnitř řádku ([změřeno](docs/hypotezy_agenti/mechanismus.md#nastavuje-pismeno-prvni-slovo-zmereno)). Otevřené: malý posun koncovek v ruce 3, jestli drží na jiném dělení stránek; a srovnání základu s popisky (slovo v klidové poloze pomůcky), které se nedělalo.
- **Směr střídání prvního znaku řádku** ověřit zvlášť po rukách a oddílech a proti poloze řádku v odstavci (`scripts/setting_marks.py`, `docs/pozorovani/znacky_nastaveni.md`).
- **Kalibrace pravidla „začátek řádku se vyhýbá řádku nad sebou“** na rukopisných řádcích jiných textů. V projektu nejsou přepisy, které drží původní řádky.

## 3. Stroje a šifry

Nový stroj se zapisuje do `MACHINES` ve `scripts/unglued_machines.py` a měří přes `scripts/metrics.py machines` proti tabulkám všech čtyř korpusů, ne vlastním skriptem (`SYSTEM.md`).

- **Stroj, který lepí krátké kusy stejně jako rukopis.** Nezkoušené: stroj, který píše plná slova a kusy (`l`, `ol`, `r`, `or`, `ar`, `al`) zvlášť a slévá je podle kusu s podíly rukopisu (A17). Měl by se vejít do rozsahů tabulky „jak je psán“ i obou rozdělených, hlavně ve čtyřech jádrech, ve vazbě kusů a v návaznosti slov s kusy a bez nich (`docs/pozorovani/odlity_korpus.md`).
- **Zdroj vzácných tvarů, který není slovo vstupu.** Stroj, který vzácná slova vstupu slévá (S1, S5a), má málo slov psaných jednou; stroj, který je drží (S8), vrátí téma stránky, které rukopis nemá. Vzácné slovo se navíc v rukopisu napíše a v okolí nevrátí (P43). Zkusit volbu, která je pro čtenáře poznatelná (přívěsek z jiné sady než ty, které nesou), a měřit ve všech čtyřech korpusech ([S4 až S8](EXPERIMENTY.md#zavre-velky-list-privesek-nebo-delsi-kotouc-diry-stroje-s1)).
- **Obliba archu z volby písaře, jiné síly.** U S5b byla zkoušená jedna síla módy a obliba z ní nevznikla; přívěsek je navíc přední kus a na oblibu zadního kusu nedosáhne. Zkusit módu na zadním kusu u slov, kde má písař volbu mezi rovnocennými políčky.
- **Kontrola s umělým vstupem bez jazykového rozdělení četností.** Kontrola se zamíchanými slovy vstupu slovník od textu neoddělí, protože četnosti slov zůstanou. Chybí u strojů se seznamem slov (S1, S4 až S8).
- **Lokalita slov bez obsahu.** Kolik vázaných slov dá samotná obliba archu a ozvěna jádra, změřeno není; [návod pro písaře](docs/gramatika/navod_pisare.md) jako kontrola neposloužil, protože nová slova znovu používá. Chce to text bez obsahu, který slova znovu nepoužívá (slova losovaná z četností archu), a teprve proti němu číst rozdíl rukopisu a S1 (`scripts/topic_locality.py`).
- **[Šev](VLASTNOSTI.md#sev-mezi-slovy) za prvním znakem.** Konec slova řídí, jestli další slovo dostane vysoký znak (D18). Chybí: kontrola na srovnávacích textech (má to jazyk se spojováním hlásek?); jestli to řídí poslední znak, nebo celá koncovka; a jestli tím zmizí celý přebytek nad nulou, která drží první znak, poslední znak a vysoký znak. Otázku, kolik z toho je slovo psané s mezerou (`ol chedy`, `or ain`), položit znovu na rozdělených korpusech.
- **[Písmeno na slovo](EXPERIMENTY.md#utok-na-pismeno-na-slovo) s tabulkou homofonů.** Slepé hledání tříd na to nemá sílu (`scripts/class_seam.py`). Symbol čtený z jedné části slova i z políčka jádro × koncovka je změřený; zbývá symbol ze tří rysů a výběr podle slova před (`SIFRA.md`, oddíl „Co šifra ještě být může“).
- **[Mřížka, kterou test periody nevyloučí.](EXPERIMENTY.md#otocna-mrizka-a-test-periody-g1-az-g4)** Test (`scripts/grille_test.py`) vidí mřížku nad celými slovy se začátky čtverců na stránce, odstavci nebo řádku. Nezkoušené: přední kus proti přednímu a zadní proti zadnímu zvlášť; mřížka nad znaky nebo slabikami uvnitř řádku; mřížka, jejíž políčko je kus a slovo vzniká slitím dvou políček při opisu; mřížka se začátky uprostřed stránky. Mřížku s velikostí měněnou po arších test nevidí a chce jiný test než periodu.
- **Kolo M10 se zadním kusem počítaným od jiného místa než od předního kusu.** M10 padá na tom, že slovo prozradí své druhé písmeno; kolo, kde se zadní kus počítá jinak, změřené není.
- **Návod pro písaře opravit na lokalitě slov.** Vypnout opakované použití nově vyrobených slov a změřit přes `metrics.py machines`, co to udělá se shluky častých slov a s podílem slov psaných jednou.
- **Návod pro písaře bez tabulek z Voynichu.** Návod (`scripts/gen_e.py`) i zkratka nad hesly (`scripts/keyword_cipher.py`) mají tabulky jader a koncovek spočítané z měřeného textu, takže část skóre je kruh. Sepsat obojí tak, aby se vešlo do hlavy (desítky pravidel, ne tabulky), doplnit tvary na konci řádku a směr v pořadí slov, které v návodu chybí, a změřit na mírách, podle kterých se neladilo.
- **Lamač, který zvládne slévání i štěpení písmen,** s kontrolou na jiné knize téhož jazyka; a kontrola [slepého čtení](EXPERIMENTY.md#slepe-cteni-vystupu-lamace-s-vice-znaky-na-pismeno) pro takový klíč. Dnešní lamač (`scripts/homophone_solver.py`) není spolehlivý.
- **[Lamač přísné záměny](EXPERIMENTY.md#lamac-prisne-zameny-proti-463-textum)** proti celému korpusu ve čtyřech děleních znaků doběhl jen na jednom textu z každé jazykové skupiny.

## 4. Záchytné body zvenku

> !! **Sloupec na f49v a kruh sedmnácti znaků na f57v.** Jediná dvě místa, kde vypadá, že si písař zapsal řadu značek s pevným pořadím. Zbývá: proč sloupec bere z kruhu právě místa 1, 4, 9, 12 a 15; kde řada na f57v začíná vůči čtyřem postavám; kdo a kdy psal číslice 1 až 5 na f49v. Podklady: `docs/pozorovani/rada_znacek.md`, `docs/pozorovani/skeny_dluhy.md`, `docs/pozorovani/f57v_kotouc.md`, `docs/hypotezy_agenti/mechanismus.md` (test T5), `docs/pozorovani/cisla.md`. Všechno k těmhle místům je v pracovním spisu [Řada značek](ZNACKY.md).

![Sloupec znaků na f49v vedle kruhu na f57v](images/cisla/sloupec_kruh_srovnani.jpg)

- **Stáří arabských číslic 1–5 u sloupce na f49v.** Kdyby byly původní, písař psal čísla arabsky. Tvary mají jako foliace, odstín je bledší a blíž sloupci, takže sken nerozhodl (`docs/pozorovani/skeny_dluhy.md`). Datování těch tvarů není ověřené v literatuře; chce to literaturu nebo paleografa.

![Číslice 1 až 5 na okraji f49v vedle foliace a značek složek](images/znacky/f49v_cislice_proti_foliaci.jpg)

- **Další listy herbáře stáhnout v plném rozlišení.** Většina herbáře je v `data/scans/` jen v šířce 1 500 bodů, služba dává dvojnásobek. Co se o těch listech dřív psalo jako „na skenu nejde poznat“, se pak může změnit; foliace byla srovnávaná jen na pěti listech v polovičním rozlišení.
- **[Páry „táž rostlina dvakrát“](EXPERIMENTY.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance) od lidí.** Test má sílu jen při většině pravých párů. Chce to dvacet a víc párů určených člověkem s jistotou, předem, bez pohledu na text. Podklady: `docs/reserse/pharma_herbal_matches.md`, `data/plants/rating/`.
- **Jak vypadají popisky ve skutečných rukopisech.** K obrázku se píšou jména, účel, části, ne běžná slova textu. Sehnat dobové popsané obrázky (herbáře s popisky, hvězdné mapy, lázeňské spisy) a změřit, jak často je popisek běžné slovo textu, jak často se opakuje mezi stránkami a jestli stejné slovo stojí u různých druhů věcí. V projektu k tomu nejsou data.
- **Je „[stav archu](VLASTNOSTI.md#stranka-arch-podoby-a-a-b)“ popsaný v literatuře dřív** (Sterneck, Polish a Bowern 2021)? Neověřeno.
- **Opravit tabulku `LINE` ve `scripts/glossary_f66r.py`** podle `data/f66r_sloupce.tsv`: u znaků 26 a 32 se liší od měření o jeden řádek. Na hlavní výsledek to vliv nemá.

## 5. Popisky a názvy

- **Popisky na skenech dohledat a zkontrolovat.** Nalezeno je 878 popisků z 1 037 (`data/labels/`); chybí 29 v rozetách a pár v ohybech. Přiřazení označená jako jen pravděpodobná (vybledlá slova u hřbetu, nápisy na nádobách) nikdo druhý nekontroloval. Slova, která na skenu jsou, ale přepis je má jako nečitelná, na [stránkách popisků](docs/popisky/PREHLED.md) chybějí.
- **Paralela f76r.17 ↔ f83r.24:** čtenář ji na skenu vidí o dva řádky jinde než `scripts/parallels.py`; ověřit čísla řádků. A spočítat, jak často se čtyři pět stejných slov sejde na kraji řádku náhodou.

![Paralela f76r.17 a f83r.24, dva řádky nad sebou](images/ocima/paralela_f76r17_f83r24.jpg)

- **Svislá vzdálenost mezi popiskem a řádkem s týmž slovem** (`olkeedy` a `olkol` na f82v stojí ve výšce své postavy): chce souřadnice řádků textu na skenech, ty nemáme.
- **Názvy hrubou silou s volnějším zápisem** (zkratky, slabiky), s rozetami a s popisky farmacie proti [jménům rostlin](EXPERIMENTY.md#utok-pres-jmena-rostlin). Prostá záměna je vyloučená (`scripts/label_crib.py`).
- **Zodiak a názvy s volnějším zápisem:** test řady nevidí třetinu čísel mezi jinými slovy; hledání názvů nevidí jiné hláskování ani předponu `ot-`/`ok-` před názvem.

## 6. Obrázky očima

Text jsme [četli očima](docs/pozorovani/SOUHRN.md), obrázky zatím jen u [lázní](docs/pozorovani/obrazky_lazne.md) a [farmacie](docs/pozorovani/popisky_farmacie.md). Zbývá:

- **Herbář stránku po stránce:** co je to za rostlinu a které části jsou zdůrazněné; co se opakuje mezi stránkami (stejná rostlina nebo její kus jinde). Dalo by to páry „táž rostlina dvakrát“ z oddílu 4 od čtenářů, kteří text nevidí.
- **Vztah kresby a textu:** jestli text kresbu obtéká, nebo byl psán dřív; pořadí je vidět na lámání řádků.
- **Jaká kniha tak vypadá:** vedle sebe stránky dobových herbářů, lázeňských spisů a astrologických příruček. V projektu k tomu nejsou obrázky.
- **Co je divné:** rostliny složené z kusů různých rostlin, kořeny ve tvaru zvířat, postavy držící předměty.
- **Je herbář ruky 2 psaný jinou rukou než její lázně?** V několika rysech se podobá [ruce 5](PISARI.md#cim-se-lisi); rozhodlo by písmo na skenech.

Pravidlo: pozorování, ne závěry; čtenář nesmí znát hypotézy projektu ani to, co řekli ostatní.
- **Vyprávěcí hypotézy z obrázků (námět RemoteFox, 5. 10.).** První kolo je hotové: šest čtenářů z roku 1450 nad lázněmi ([dokument](docs/pozorovani/lazne_ctenari_1450.md), I30). Popis kreseb je opakovatelný, hypotézy o textu nevyšly, pořadí se nezměřilo. Pro další kolo: snímky oříznout na samotnou stranu (jinak čtenáři skládají pořadí z okrajů), chtít jen popis a předpovědi, vzít růžice, kosmologické kruhy nebo nádoby ve farmacii; počty postav a barvu vody z prvního kola zkontrolovat proti skenu a dát do tabulky po listech. Původní zadání: Dát mnoha subagentům jen stránku s kresbami (případně pár dalších) a žádné informace z projektu, nechat každého napsat, co na obrázcích je a co se tam děje, třeba padesát čtení, a na konci hledat, v čem se shodnou. Podmínky, aby to mělo cenu: (1) agenti rukopis poznají a budou opakovat, co se o něm píše, takže shoda sama nic nedokazuje; zadat proto různé role (lazebník, lékárník, hvězdář, alchymista, padělatel) a chtít nejdřív popis toho, co je nakresleno a dá se spočítat, teprve potom výklad; text na výřezech zakrýt. (2) Každé čtení musí končit předpovědí, kterou jde změřit na textu: které stránky patří k sobě, v jakém pořadí jdou, kde se má vracet stejné slovo, která věc na kresbě by měla mít stejný popisek. (3) Vyhodnotit proti tomu, co už víme: pořadí archů, podobnost textu stránek, popisky (I28). Hodnotu má hlavně tam, kde jsme se dívaly nejmíň: lázně jako sled dějů, růžice (fRos), kosmologické kruhy, nádoby ve farmacii.

## 7. Čísla

- **[Hledání číslovek psaných slovy](EXPERIMENTY.md#daji-se-najit-cislovky-psane-slovy)** má sílu jen 6–13 % (`docs/pozorovani/cisla.md`); chce to lepší metodu, nebo to vzdát.

## 8. Prezentace

- **Vzhled v prohlížeči** nikdo nezkontroloval (tmavý režim, mobil, zvětšování obrázků).
- **Kliknutí na obrázek** vede na originál v `data/`, který se s HTML částí nešíří.
- **Galerie: doplnit původ obrázků, kde není zapsán.** Stránka obrázku říká „původ není v projektu zapsán“ u složek `images/znacky`, `images/sanskrt`, `images/paralely`, `images/opravy`, `images/cisla` (20 z 22), `images/ocima`, části `images/glyphs` a čtyř obrázků v `images/`. Doplnit do tabulky `IMAGE_ORIGINS` v `scripts/build_site.py` z dokumentů, které je používají. Pět obrázků ze skládačky listů 85 a 86 nemá přiřazený sken: určit očima, který ze čtyř skenů nese který panel.
- **Přepis nad skenem: zbylé listy.** Řádky písma má 68 listů z 220 (`scripts/line_boxes.py`). Neprošlo 99, většinou o jeden až čtyři nalezené pásy navíc (kresby, hvězdy, titulky); nezkoušeno 53 (skládačky s více listy na snímku, sloupce, kruhový text). Další krok: krátké titulky a vycentrované řádky (f1r), text ve sloupcích, a rozdělit snímky skládaček na listy. Vedlejší otázka pro výzkum: u devíti listů našla detekce o řádek míň než přepis (seznam v `docs/log.md`); podívat se očima, jestli přepis nedělí řádek jinak než sken. A ověřit vrstvu v prohlížeči na telefonu.

## 9. Údržba

- **`.venv` se synchronizuje Syncthingem** (jsou v něm jeho dočasné soubory), přestože se mezi stroji nepřenáší. Patří do seznamu vynechaných složek; nastavení Syncthingu je věc RemoteFox.
- **Konfliktní kopie, které úklid nechal, porovnat ručně.** `scripts/clean_sync.py` maže jen kopie shodné s živým souborem, s obsahem v gitu, nebo starší a celé obsažené v živém souboru; ostatní mohou nést úpravu z jiného zařízení. Příčina trvá: projekt leží ve dvou Syncthing složkách zároveň a dva stroje ani dva agenti nesmí psát do stejných výstupů.
- **`ruff` a `black` v projektu nejsou** (`uv run ruff` nenajde nic); nové skripty jdou bez kontroly stylu.
