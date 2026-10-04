# Co dál

Co chceme zkoušet, které hypotézy jsou otevřené a co by mezi nimi rozhodlo. Hotové pokusy jsou v `EXPERIMENTY.md`, co přibylo naposledy v `ZMENY.md`, stav hypotéz v `HYPOTEZY.md`. Co se spočítá, z tohohle seznamu mizí.

## Kde to stojí

Text nejlíp popisuje [postup bez čitelného obsahu](HYPOTEZY.md#postup-bez-citelneho-obsahu). [Hesla ve zkratce](HYPOTEZY.md#hesla-ve-zkratce) recenzí neprošla (skóre dá i šum bez jazyka, v jádrech slov by pořadí hesel zůstalo a rukopis ho nemá). [Popisky](VLASTNOSTI.md#popisky-a-obrazky) u kreseb se nechovají jako pojmenování věcí. Z „obsahu“ zbývá zápis se stavem a rozvláčná šifra, kde malý kus slova nese zprávu. Zápis se stavem je zúžený: šifry v pořadí řeči nechají návaznost slov, stav po každém slově nechá stopu nebo srovná jádra, kotouče se sedmnácti kusy umí nejvýš 867 různých slov, a stroje, kde je psané slovo celé slovo textu (W1 až W8), padají na délce slova. Ze [74 strojů](docs/hypotezy_agenti/mechanismus.md#souhrnna-tabulka-vsech-stroju-proti-rukopisu-jak-je-psan) je celku nejblíž list se seznamem slov, mřížka měněná po arších a pravidla opisu (S1); chybí mu slova stojící jednou (34 % proti 65 %) a obliba archu, jeho nulová návaznost plyne z přeházení slov samého a tvar slova, [šev](VLASTNOSTI.md#sev-mezi-slovy) a okraje řádku má z tabulek odečtených z rukopisu. Na lokalitě slov se od rukopisu odliší jen slabě; [návod pro písaře](docs/gramatika/navod_pisare.md) na ní padá. Nejslibnější stopa zůstává řada značek na f49v, f57v a f66r (`docs/pozorovani/rada_znacek.md`); f57v jako [tabulka čtená po paprsku](docs/pozorovani/f57v_kotouc.md) neobstála a [stupnice v kresbách](docs/pozorovani/skeny_dluhy.md#c-stupnice-v-kresbach) nepočítají. Rozhodnout může něco zvenku (obrázek, oprava, cizí rukopis), nebo mechanismus, který předpoví něco jiného než postup bez obsahu.

## 1. Záchytné body zvenku

> !! **Sloupec na f49v a kruh sedmnácti znaků na f57v.** Jediná dvě místa, kde vypadá, že si písař zapsal řadu značek s pevným pořadím. Ověřeno: řady sdílejí zásobu tvarů, pořadí ne; `e` a oblouček ze sloupce v kruhu protějšek nemají; řada `o r y e ɔ` se jinde v rukopisu neobjevuje; f57v není tabulka čtená po paprsku. Zbývá: kdo a kdy psal číslice 1 až 5 na f49v; proč sloupec bere z kruhu právě místa 1, 4, 9, 12 a 15; kde řada na f57v začíná vůči čtyřem postavám. Podklady: `docs/pozorovani/rada_znacek.md`, `docs/pozorovani/skeny_dluhy.md`, `docs/pozorovani/f57v_kotouc.md`, `docs/hypotezy_agenti/mechanismus.md` (test T5), `docs/pozorovani/cisla.md`.

![Sloupec znaků na f49v vedle kruhu na f57v](images/cisla/sloupec_kruh_srovnani.jpg)

- **[Páry „táž rostlina dvakrát“](EXPERIMENTY.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance) od lidí.** Na pěti párech, na kterých se shodne víc lidí, se popisek podobal slovu na herbářové stránce; na osmi párech vybraných strojem naslepo ne; rub listu taky ne. Test má sílu jen při většině pravých párů. Chce to dvacet a víc párů určených člověkem s jistotou, předem, bez pohledu na text. Podklady: `docs/reserse/pharma_herbal_matches.md`, `data/plants/rating/`.
- **Jak vypadají popisky ve skutečných rukopisech.** K obrázku se píšou jména, účel, části, ne běžná slova textu. V lázních je třetina popisků mezi sto nejčastějšími slovy oddílu. Chybí srovnání: sehnat dobové popsané obrázky (herbáře s popisky, hvězdné mapy, lázeňské spisy) a změřit, jak často je popisek běžné slovo textu, jak často se opakuje mezi stránkami a jestli stejné slovo stojí u různých druhů věcí. V projektu k tomu nejsou data.
- **Stáří arabských číslic 1–5 u sloupce na f49v.** Kdyby byly původní, písař psal čísla arabsky. Na skenu v plném rozlišení mají tvary jako foliace (vzpřímená čtyřka, pětka jako vlnovka s praporkem), odstín je ale bledší než foliace a blíž sloupci (`docs/pozorovani/skeny_dluhy.md`). Datování těch tvarů není ověřené v literatuře; chce to literaturu nebo paleografa.

![Číslice 1 až 5 na okraji f49v vedle foliace a značek složek](images/znacky/f49v_cislice_proti_foliaci.jpg)
- **Další listy herbáře stáhnout v plném rozlišení.** Většina herbáře je v `data/scans/` jen v šířce 1 500 bodů, služba dává dvojnásobek (u f49v 2 935 × 3 769). Co se o těch listech dřív psalo jako „na skenu nejde poznat“, se pak může změnit; foliace byla srovnávaná jen na pěti listech v polovičním rozlišení.
- **Je „[stav archu](VLASTNOSTI.md#stranka-arch-podoby-a-a-b)“ popsaný v literatuře dřív** (Sterneck, Polish a Bowern 2021)? Neověřeno.

- **Opravit tabulku `LINE` ve `scripts/glossary_f66r.py`** podle `data/f66r_sloupce.tsv`: u znaků 26 a 32 se liší od měření o jeden řádek. Na hlavní výsledek to vliv nemá.
- **Směr střídání prvního znaku řádku** ověřit zvlášť po rukách a oddílech a proti poloze řádku v odstavci (`scripts/setting_marks.py`, `docs/pozorovani/znacky_nastaveni.md`).

- **Písmeno na začátku řádku, zbytek:** první slovo po odtržení písmena vypadá jako slovo uvnitř řádku (změřeno, `docs/hypotezy_agenti/mechanismus.md`, skupina (c), oddíl „[Nastavuje písmeno první slovo? (změřeno)](docs/hypotezy_agenti/mechanismus.md#nastavuje-pismeno-prvni-slovo-zmereno)“). Otevřené: malý posun koncovek v ruce 3 (víc `-aiin`/`-ain`, méně `-edy` a `-al`/`-ar`), jestli drží na jiném dělení stránek; srovnání základu s popisky (slovo v klidové poloze pomůcky) se nedělalo.

## 2. Popisky

- Na skenech je nalezeno 878 popisků z 1 037 (`data/labels/`). Chybí 29 v rozetách a pár v ohybech. Přiřazení označená jako jen pravděpodobná (vybledlá slova u hřbetu, nápisy na nádobách) nikdo druhý nekontroloval. Slova, která na skenu jsou, ale přepis je má jako nečitelná, na [stránkách popisků](docs/popisky/PREHLED.md) chybějí.
- **Paralela f76r.17 ↔ f83r.24:** čtenář ji na skenu vidí o dva řádky jinde než `scripts/parallels.py`; ověřit čísla řádků. A spočítat, jak často se čtyři pět stejných slov sejde na kraji řádku náhodou.

![Paralela f76r.17 a f83r.24, dva řádky nad sebou](images/ocima/paralela_f76r17_f83r24.jpg)
- **Svislá vzdálenost mezi popiskem a řádkem s týmž slovem** (`olkeedy` a `olkol` na f82v stojí ve výšce své postavy): chce souřadnice řádků textu na skenech, ty nemáme.
- **Názvy hrubou silou s volnějším zápisem** (zkratky, slabiky), s rozetami a s popisky farmacie proti [jménům rostlin](EXPERIMENTY.md#utok-pres-jmena-rostlin). Prostá záměna je vyloučená (`scripts/label_crib.py`).

## 3. Postup bez obsahu a co proti němu zbývá

- **Nezávislá recenze dávky z 3. 10.** Stroje O, P, W, G a S, periody kol, dlužné testy a syntéza žádnou recenzí neprošly a jejich závěry už stojí v `KARTA.md`. Zadání jako u předchozích pěti: hledat chyby v kódu, slabé kontroly a tvrzení silnější než čísla. Zvlášť: které vlastnosti jsou do S1 vložené tabulkami z rukopisu, a jestli [test periody](docs/hypotezy_agenti/mechanismus.md#test-periody-jde-mrizka-poznat) opravdu nevidí mřížku měněnou po arších, nebo jen má práh nastavený moc vysoko.
- **Stroj, který lepí krátké kusy se stejnými podíly jako rukopis.** Stroje jsou [přeměřené proti rukopisu s rozdělenými slitými slovy](docs/pozorovani/odlity_korpus.md) a nesedí žádný. Nezkoušené: stroj, který píše plná slova a kusy (`l`, `ol`, `r`, `or`, `ar`, `al`) zvlášť a slévá je podle kusu (`l` 90 %, `ol` 71 %, `ar` 31 %), měřený proti rukopisu jak je psán i odlitému. Musí dát čtyři jádra 69 %, vazbu kus → slovo 0,033 bitu a nulu mezi plnými slovy.
- **Desetina slov mimo vzorec po opatrném řezu** (`odaiin`, `choky`, `choty`, `cheky`, `checkhy`): je z 87 % psaná jednou a vzorec tří částí ji nepopisuje. Rozhodnout, jestli je to čtvrtá část slova (`o` nebo `e` před vysokým znakem), nebo slití, které se zvlášť nepíše nikdy. Volný řez je bere jako slití a slova jednou pak spadnou z 63 na 55 %.
- **Řez „slovo + přívěsek“** (`ched+ar`, `qoked+aiin`) je nejistější než řez předního kusu; zkontrolovat ho na nejistých mezerách přepisu. A opatrný řez pustit opakovaně (zbytek po řezu se teď dál neřeže, asi dvacetina řezů chybí).
- **Pásma souhrnné tabulky jsou pro odlitý rukopis hrubá.** Pásmo návaznosti nevyřadí nic, o pořadí rozhodují čtyři jádra. Udělat míru vzdálenosti po rukách místo čtyř pásem z A a B dohromady; souhrn strojů proti odlitému rukopisu poslat do nezávislé recenze; volnou podobu spočítat pro všech 66 strojů.
- **Slova psaná jednou a chybějící téma naráz.** Stroj, který vzácná slova vstupu slévá (S1, S5a), má málo slov psaných jednou (34 až 42 %); stroj, který je drží (S8), má vlastní slova dokumentu jako text. Rukopis má 65 až 68 % slov jednou a skoro žádná vlastní opakovaná slova. Hledá se zdroj vzácných tvarů, který není slovo vstupu: přívěsek jako volná volba dá slovník (S5b 50 %), ale kazí jádra a čitelnost; zkusit volbu, která je pro čtenáře poznatelná (přívěsek z jiné sady než ty, které nesou).
- **Proč podíl slov psaných jednou drží i po normalizaci.** Změřeno ([A22](EXPERIMENTY.md#normalizovany-korpus-co-udelaji-vrstvy-se-slovnikem)): 65 % → 63 % (opatrný řez) → 53 % (volný), odhad 38 až 40 % nevyšel. Stroje říznout a očistit stejnými vrstvami a porovnat znovu; zkusit zbylé čtyři vrstvy z [normalizovaného korpusu](docs/pozorovani/normalizovany_korpus.md) (konec řádku, počet čárek, pravopis ruky, začátek slova podle předchozího konce), každou s kontrolou.
- **Dostat do sady měr tabulku „co text žádá po zařízení“.** Kotouče, políčka tabulky a skutečné archy čtou stránky a složky rukopisu, které stroj nemá; v [systému měření](SYSTEM.md) je z ní jen šev, vazba kusů a arch po blocích 300 slov. Přidat taky dosah švu na vysoký znak a lokalitu tématu s kontrolou.
- **Rozsahy z půlek prověřit.** Půlky B se dělí podle počtu odstavců (13 580 a 9 504 slov) a u měr závislých na délce textu je rozsah široký; zkusit čtvrtiny nebo náhodné půlky po stránkách.
- **Mřížka po řezu: je signál vázaný na řádek jen místo slova v řádku?** Test periody na rozděleném textu dává u rukou 2 a 3 z 9 až 17 pro bloky od druhého slova řádku (psaný text 6 až 10, zamíchaný 4 až 6, nejslabší zasazená mřížka 10,7), nejlepší velikost 8 až 9. Přidat kontrolu, která slova míchá jen mezi stejnými místy v řádku, a změřit, co místo v řádku říká o předním a zadním kusu slova v každém korpusu. Souvisí s vrstvou „konec řádku“.
- **Dopřeměřit vyloučení, která se po rozdělení slitých slov neměřila.** V [tabulce vyloučených tříd](SIFRA.md#co-je-jako-sifra-vyloucene) zůstává „nepřeměřeno“ u přeskládání (E7, E8, E15), výplně (A10), hesel ve zkratce a klíče po arších (H17). Jejich skripty čtou přepis po svém; pustit je na rozděleném textu přes `unglued.read_as_manuscript`.
- **Proč vzácná slova stojí na okrajích řádku.** První slovo řádku 14,8 %, poslední 12,3 %, uvnitř 5,7 %. Oddělit znak navíc na začátku řádku, slití na konci řádku a délku slova; zkusit, jestli po jejich odečtení okraj zmizí.
- **Obliba archu z volby písaře, jiné síly.** U S5b zkoušena jedna (dva oblíbené přívěsky, 2,5krát) a dala 0,007 bitu proti 0,076 až 0,100; přívěsek je navíc přední kus a na oblibu zadního kusu nedosáhne. Zkusit módu na zadním kusu u slov, kde má písař volbu mezi rovnocennými políčky.
- **Nezávislá recenze strojů S4 až S8** a kontrola s umělým vstupem bez jazykového rozdělení četností (kontrola se zamíchaným vstupem slovník od textu neoddělí).
- **Slova stojící jednou a obliba archu.** Dvě věci, které nesplní žádný z 74 strojů: 65 % různých slov jen jednou (S1 34 %) a obliba archu bez otáčení (S1 třetina). Zkratka jedním políčkem vzácná slova slévá, hláskování po slabikách dá dlouhá slova. K tomu nově: vzácné slovo se v rukopisu napíše a v okolí nevrátí (`docs/FAKTA.md` P43); stroj, který vzácná slova tvoří, je nesmí znovu používat.
- **[Šev](VLASTNOSTI.md#sev-mezi-slovy) za prvním znakem.** Konec slova řídí, jestli další slovo dostane vysoký znak (`docs/FAKTA.md` D18). Chybí: kontrola na srovnávacích textech (má to jazyk se spojováním hlásek?); kolik z toho je slovo psané s mezerou (`ol chedy`, `or ain`); jestli to řídí poslední znak, nebo celá koncovka; a jestli tím zmizí celý přebytek nad nulou se švem, tedy nula, která drží první znak, poslední znak a vysoký znak.
- **[Písmeno na slovo](EXPERIMENTY.md#utok-na-pismeno-na-slovo) s tabulkou homofonů.** Slepé hledání tříd na to nemá sílu (`scripts/class_seam.py`). Zbývá zápis podle pravidla, kde se symbol čte z částí slova: jednotlivé části jsou změřené a nenesou nic, společná funkce jádra a koncovky (políčko tabulky čtené po úhlopříčce) změřená není.
- **Lokalita slov bez obsahu.** Kolik vázaných slov dá samotná móda archu a ozvěna jádra, není změřeno: [návod pro písaře](docs/gramatika/navod_pisare.md) jako kontrola neposloužil, protože nová slova znovu používá (poměr 1,49 až 1,54 proti 1,08 až 1,15 v rukopisu). Chce to text bez obsahu, který slova znovu nepoužívá (slova losovaná z četností archu), a teprve proti němu číst rozdíl rukopisu a S1 (`scripts/topic_locality.py`).
- **Návod pro písaře opravit na lokalitě slov.** Vypnout opakované použití nově vyrobených slov a změřit, co to udělá se sítem (shluky častých slov, podíl slov stojících jednou).

- **[Mřížka, kterou test periody nevyloučí.](EXPERIMENTY.md#otocna-mrizka-a-test-periody-g1-az-g4)** Test (`scripts/grille_test.py`) vidí mřížku nad celými slovy se začátky čtverců na stránce, odstavci nebo řádku. Nezkoušené: přední kus proti přednímu a zadní proti zadnímu zvlášť; mřížka nad znaky nebo slabikami uvnitř řádku (místa ve znacích, s odečtením pevných míst znaků ve slově); mřížka, jejíž políčko je kus a slovo vzniká slitím dvou políček při opisu; mřížka se začátky uprostřed stránky. Mřížku s velikostí měněnou po arších test nevidí (změřeno na S1, `docs/hypotezy_agenti/mechanismus.md`, skupina (h)); chce to jiný test než periodu.
- **Kolo M10 se zadním kusem počítaným od jiného místa než od předního kusu.** M10 padá na tom, že slovo prozradí své druhé písmeno; kolo, kde se zadní kus počítá jinak, změřené není.

- **Návod pro písaře bez tabulek z Voynichu.** Návod (`scripts/gen_e.py`) i zkratka nad hesly (`scripts/keyword_cipher.py`) mají tabulky jader a koncovek spočítané z měřeného textu, takže část skóre je kruh. Sepsat obojí tak, aby se vešlo do hlavy (desítky pravidel, ne tabulky), a změřit na mírách, podle kterých se neladilo.
- **Tvary na konci řádku a směr v pořadí slov** v návodu chybí.
- **[Síto](EXPERIMENTY.md#sito-faktu), které zkouší i to, jestli slova existují.** Dnešních 21 faktů projde i generátor, jehož slova v rukopisu ze tří čtvrtin nejsou. Přidat podíl slov doložených v druhé půlce textu a míru návaznosti na jádrech.
- **Zodiak a názvy s volnějším zápisem:** test řady nevidí třetinu čísel mezi jinými slovy; hledání názvů nevidí jiné hláskování ani předponu `ot-`/`ok-` před názvem.
- **[Míra návaznosti](EXPERIMENTY.md#mira-navaznosti-slov-ktera-neoslepne-u-volnych-tvaru) pro písma s třemi a více tvary na písmeno a s variantami celých slov.** Dnešní míra (`scripts/todo_scripts.py order`) kryje jen jeden volný druhý tvar na znak.
- **Je herbář ruky 2 psaný jinou rukou než její lázně?** V několika rysech se podobá [ruce 5](PISARI.md#cim-se-lisi); rozhodlo by písmo na skenech.
- **Lamač, který zvládne slévání i štěpení písmen,** s kontrolou na jiné knize téhož jazyka; a kontrola [slepého čtení](EXPERIMENTY.md#slepe-cteni-vystupu-lamace-s-vice-znaky-na-pismeno) pro takový klíč. Dnešní lamač (`scripts/homophone_solver.py`) není spolehlivý.
- **[Lamač přísné záměny](EXPERIMENTY.md#lamac-prisne-zameny-proti-463-textum)** proti celému korpusu ve čtyřech děleních znaků doběhl jen na jednom textu z každé jazykové skupiny.

## 4. Obrázky očima

Text jsme [četli očima](docs/pozorovani/SOUHRN.md), obrázky zatím jen u [lázní](docs/pozorovani/obrazky_lazne.md) a [farmacie](docs/pozorovani/popisky_farmacie.md). Zbývá:

- **Herbář stránku po stránce:** co je to za rostlinu a které části jsou zdůrazněné; co se opakuje mezi stránkami (stejná rostlina nebo její kus jinde). Dalo by to páry pro test z bodu 1 od čtenářů, kteří text nevidí.
- **Vztah kresby a textu:** jestli text kresbu obtéká, nebo byl psán dřív; pořadí je vidět na lámání řádků.
- **Jaká kniha tak vypadá:** vedle sebe stránky dobových herbářů, lázeňských spisů a astrologických příruček. V projektu k tomu nejsou obrázky.
- **Co je divné:** rostliny složené z kusů různých rostlin, kořeny ve tvaru zvířat, postavy držící předměty.

Pravidlo: pozorování, ne závěry; čtenář nesmí znát hypotézy projektu ani to, co řekli ostatní.

## 5. Čísla

- [Hledání číslovek psaných slovy](EXPERIMENTY.md#daji-se-najit-cislovky-psane-slovy) má sílu jen 6–13 % (`docs/pozorovani/cisla.md`); chce to lepší metodu, nebo to vzdát.
- Kalibrace pravidla „začátek řádku se vyhýbá řádku nad sebou“ na rukopisných řádcích jiných textů: v projektu nejsou přepisy, které drží původní řádky.

## 6. Prezentace

- Prezentace `index.html` a složka `site/` jsou postavené před dnešními změnami dokumentů; znovu je staví `uv run python scripts/build_site.py`.
- Vzhled v prohlížeči nikdo nezkontroloval (tmavý režim, mobil, zvětšování obrázků).
- Kliknutí na obrázek vede na originál v `data/`, který se s HTML částí nešíří.

## 7. Údržba

- **`.venv` se synchronizuje Syncthingem** (jsou v něm jeho dočasné soubory), přestože se mezi stroji nepřenáší. Patří do seznamu vynechaných složek; nastavení Syncthingu je věc RemoteFox.
- **Dva stroje nesmí psát do stejných výstupů.** V noci 3. 10. vzniklo 77 konfliktních kopií u jedenácti souborů v `data/` a `scripts/`, protože se průběžně psané výpisy synchronizovaly během běhu.
- **`ruff` a `black` v projektu nejsou** (`uv run ruff` nenajde nic); nové skripty jdou bez kontroly stylu.
