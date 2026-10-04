# Voynichův rukopis: kde to stojí

Stav k 4. 10. 2026. Hobby výzkum RemoteFox a Claude: neluštíme, vyškrtáváme, co to být nemůže, a měříme, co text dělá. Každý test nejdřív musí ukázat správnou odpověď na textu, kde ji známe.

> !! **Vysoká priorita: dvě místa, kde si písař nejspíš zapsal řadu značek.** Na okraji f49v stojí před řádky řada `p o r y e ɔ`, třikrát přesně ve stejném pořadí, a někdo k ní připsal arabské 1 až 5. Na f57v je v kruhu řada sedmnácti jednotlivých znaků čtyřikrát dokola. Náhodná písmena si nikdo na okraj nepíše; je to kandidát na zapsané nastavení pomůcky. Obě řady berou ze společné zásoby tvarů (kruh i sloupec rozlišují stejné dva tvary znaku `r`); pořadí kruhu sloupec nedrží. Na skenu f49v ve dvojnásobném rozlišení je vidět, že `e` a oblouček ze sloupce v kruhu protějšek nemají a že číslice mají tvary jako čísla listů, i když odstínem jsou blíž sloupci (`docs/pozorovani/skeny_dluhy.md`). Na f66r je třetí sloupec značek z téže zásoby a vedle něj sloupec slov, který vypadá jako tabulka. V ostatních prstencích f57v je třetina kusů jednotlivý znak (jinde 3 %) a znaky jdou po dvou, za nimi slovo. Proměření skenu ukázalo, že prstence vůči sobě zarovnané nejsou, takže to není tabulka čtená po paprsku; je to spíš text, který značky vyjmenovává vedle slov (`docs/pozorovani/f57v_kotouc.md`; nákres stránky s přepisem do latinky je `images/cisla/f57v_prepis.svg`). [Stupnice uvnitř kreseb](EXPERIMENTY.md#pocitaji-stupnice-uvnitr-kreseb) (čárky, rámečky, kroužky na f67r2, f67v, rozetách, f70r1 a f69r) jsou spočítané: žádná neroste jako počítadlo a sedmnáctka v nich není. Všechno pohromadě: `docs/pozorovani/rada_znacek.md`. Dál `docs/hypotezy_agenti/mechanismus.md` (skupina (b), test T5) a `docs/pozorovani/cisla.md`.

![Okraj f49v: sloupec značek před řádky a připsané číslice 1 až 5](images/znacky/f49v_sloupec_a_cislice.jpg)

![Sedmnáct znaků kruhu f57v ve čtyřech průchodech](images/znacky/f57v_rada_17x4.jpg)

![Sloupec značek na f66r vedle sloupce slov](images/znacky/f66r_sloupce_polohy.jpg)

## Jak to číst

1. **Tahle stránka:** shrnutí. Co přibylo naposledy, je v `ZMENY.md`.
2. **`RUKOPIS.md`: rukopis, písmo a přepis.** Pro ty, kdo rukopis neznají: historie, ukázky znaků, jak se čte přepis, [podoby A a B](RUKOPIS.md#dve-podoby-textu-a-a-b).
3. **`VLASTNOSTI.md`: co text dělá.** Vlastnosti jednu po druhé, s příklady.
4. **`HYPOTEZY.md`: co to není a co to může být,** a proč.
5. **`SIFRA.md`: vlastnosti šifry.** Co víme o pomůcce, kdyby to šifra byla: jednotka, stav, klíč, pořadí, co je vyloučené a kde testy nevidí.
6. **`PISARI.md`: pět písařů,** co mají společné a čím se liší.
7. **`TODO.md`: co dál.** Otevřené otázky a co by rozhodlo.
8. **`EXPERIMENTY.md`: seznam všech pokusů** s výsledkem a odkazy na skripty.

Podklady pro toho, kdo chce čísla: `docs/FAKTA.md` (tabulky všech měření), `docs/log.md` (jak šla práce za sebou), [čtení očima](docs/pozorovani/SOUHRN.md) v `docs/pozorovani/`, [pokusy o gramatiku](docs/gramatika/SYNTEZA.md) a [paralelní místa](docs/gramatika/PARALELY.md) v `docs/gramatika/`, rešerše a literatura v `docs/reserse/`, popisky u kreseb s obrázky v `docs/popisky/PREHLED.md`, náměty na články v `docs/clanky/NAMETY.md`.

## Pět vět

1. **Text má bohatý slovník jako jazyk, ale [slova na sebe nenavazují](VLASTNOSTI.md#poradi-slov).** Předchozí slovo neříká nic o dalším; to nemá žádný z 503 srovnávacích textů v 84 jazykových skupinách. Po [rozdělení slitých slov](docs/pozorovani/odlity_korpus.md) je v podobě B vidět vazba krátkého kusu na slovo za ním (0,033 bitu, texty nejméně 0,020); mezi plnými slovy zůstává nula, a slovník je skoro poloviční.
2. **Pod úrovní slova jsou tuhá pravidla.** [Slovo je začátek + jádro + koncovka](EXPERIMENTY.md#ma-slovo-stavbu-predpona-jadro-koncovka), čtyři jádra dělají polovinu slov, znaky mají pevná místa, [začátek slova se řídí posledním znakem slova před ním](VLASTNOSTI.md#sev-mezi-slovy).
3. **Jednotkou je řádek písma a [arch pergamenu](EXPERIMENTY.md#je-jednotkou-arch-pergamenu),** ne věta a ne obrázek.
4. **[Popisky u kreseb](VLASTNOSTI.md#popisky-a-obrazky) věci nepojmenovávají:** jsou to slova v módě své stránky, tatáž slova stojí u postavy, trubky i kořene, a nejsou to čísla ani známé názvy.
5. **Nejlíp text popisuje postup bez čitelného obsahu.** Zápis hesel ve zkratce recenzí neprošel. Ze 74 vyzkoušených strojů a šifer nevyrobí rukopis celý žádný: šifra psaná v pořadí řeči nechá návaznost slov, stav měněný po každém slově nechá stopu nebo srovná četnosti jader, kotouče se sedmnácti kusy umí nejvýš 867 různých slov, a kde je psané slovo celé slovo textu, nesedí délka slova. Celku je nejblíž list se seznamem slov, mřížka měněná po arších a pravidla opisu (S1); chybí mu slova psaná jednou a obliba archu. Proti rukopisu s rozdělenými slitými slovy nesedí taky nic a S1 první místo ztrácí. [Klíč, který by se přepínal po řádcích, stránkách nebo arších](HYPOTEZY.md#klic-ktery-se-prepina-po-radcich-strankach-nebo-arsich), v textu není: obliba archu mění, jak často se který tvar píše, ne co znamená. Řada značek na f49v, f57v a f66r je společná zásoba tvarů, ale jako klíč nikam nevede. Co o pomůcce víme, je sepsané v `SIFRA.md`.

## Co je vyloučeno

- **Záměna jeden znak ↔ jedno písmeno.** [Lamač rozlomí každý ze 463 srovnávacích textů](EXPERIMENTY.md#lamac-prisne-zameny-proti-463-textum), Voynich pod žádným jazykem.
- **Jazyk psaný v pořadí řeči pevným zápisem** (slovo za slovo, kódová kniha, zkratky podle pravidla, index do slovníku): hesla na sebe nenavazují a u rukou 1 a 3 chybějí opakované řady slov.
- **Jazyk jakéhokoli typu z 84 skupin** včetně tónových, se spojováním hlásek a s mutacemi: žádný nemá dvě z těžkých vlastností najednou.
- **Přeskládání:** písmena ve slově, slova v řádku, po sloupcích, svisle, šikmo, na dálku do 300 slov.
- **[Klíč, který se posouvá](HYPOTEZY.md#klic-ktery-se-posouva)** po slovech nebo po řádcích.
- **Klíč, který se přepíná** po řádcích, stránkách nebo arších nad koncovkami a jádry: mezi skupinami se tvary nepřejmenovávají, první znak řádku nemění četnosti ani vztahy v řádku, poslední znak slova nepřepíná abecedy.
- **[Nuly poznatelné od oka](HYPOTEZY.md#nuly-poznatelne-od-oka-a-symbol-z-casti-slova)** podle jednoho nebo dvou rysů slova se symbolem v jádru, koncovce nebo políčku jádro × koncovka (v rozsahu 1 256 zkoušených čtení).
- **[Řídká zpráva](HYPOTEZY.md#ridka-zprava-schovana-ve-vyplni)** v délkách běhů volných tvarů, v proudu koncovek, v počítané řadě.
- **Slabika jako slovo, výplň typu la/ma, verš, seznam nebo tabulka s pořadím, vymyšlená slova.**
- **[Opisování s obměnou](HYPOTEZY.md#opisovani-s-obmenou-mrizky-hotove-generatory):** míst, která se vracejí se změnou, je řádově míň než v kterémkoli skutečném textu, a text bez obsahu jich má stejně.
- **[Gramatika jazyka](docs/gramatika/SYNTEZA.md):** tvarosloví ano, skladba ne; jméno od slovesa odlišit nejde, koncovka slovo do třídy neřadí.
- **[Popisky jako čísla, názvy nebo jména věcí](HYPOTEZY.md#popisky-jako-jmena-cisla-nebo-nazvy):** popisky zodiaku nejsou jednotně psaná řada 1–30 (třetinu čísel mezi jinými slovy by test neviděl); popisky hvězd a znamení nejsou známé názvy zapsané záměnou znaků v běžném hláskování a bez předpony (jedenáct jazyků včetně hebrejštiny a arabštiny); první slovo odstavce není nadpis ani jméno rostliny.
- **[Číslice jako zvláštní znaky](EXPERIMENTY.md#jsou-v-rukopisu-cislice-jako-zvlastni-znaky)** v textu nejsou.

Jen slabě (test má malou sílu): akrostich v prvních znacích řádků, bit na slovo ve volných tvarech, zpráva v označených slovech, jméno rostliny na stránce, číslovky psané slovy.

## Co víme jistě

- **Slovo je mřížka přihrádek** (začátek, jádro, koncovka) bez jediné nepravidelnosti. Kusy slova chodí i samostatně a [dlouhá vzácná slova jsou často dvě slova bez mezery](EXPERIMENTY.md#slepena-slova-je-slovo-nejmensi-jednotka).
- **[Šev](VLASTNOSTI.md#sev-mezi-slovy):** začátek slova se řídí posledním znakem slova před ním. To je jediná vazba mezi sousedními slovy; k ní [ozvěna](EXPERIMENTY.md#ozvena-vraci-se-stejne-jadro) (do tří čtyř slov se vrací stejné jádro, a stejný tvar se na řádku opakuje častěji než náhodou). Šev sahá i za první znak: po `-y` a `-n` má další slovo častěji vysoký znak, po `-l`, `-r`, `-s` méně.
- **[Řádek písma](VLASTNOSTI.md#radek-a-odstavec) je jednotka:** písmeno navíc na začátku, `-m` na konci, `p`/`f` v prvním řádku odstavce. Řádky se přitom lámou podle kresby.
- **[Arch je jednotka](EXPERIMENTY.md#je-jednotkou-arch-pergamenu):** každý má svou módu koncovek a oblíbená slova. Popisky u kreseb ji nosí taky. Je to obliba, ne klíč: tvary si mezi archy drží roli.
- **Vzácné slovo se nevrací.** Stránka ani odstavec nemají vlastní slovo; skutečné texty i [náš návod pro písaře](docs/gramatika/navod_pisare.md) se ke svým vzácným slovům vracejí.
- **Konec i začátek patří slovu míň než v jazycích.**
- **[Popisky](VLASTNOSTI.md#popisky-a-obrazky):** většinou jedno vzácné slovo; tři čtvrtiny slov, která jsou popiskem víckrát, stojí u více druhů věcí; text stránky o svých popiscích nemluví víc, než kolik dá móda stránky.
- **[Pět písařů](PISARI.md#co-maji-vsichni-stejne) píše podle stejných pravidel,** každý s vlastním stylem; styl jde za rukou, ne za podobou A nebo B.

## Co zůstává ve hře

| možnost | stav |
|---|---|
| [postup bez čitelného obsahu](HYPOTEZY.md#postup-bez-citelneho-obsahu): pár pravidel a malých tabulek, obliby po arších | popisuje text nejlíp a nepotřebuje nic navíc; sepsán jako návod (`docs/gramatika/navod_pisare.md`). Jeho „19–21 z 21“ je z větší části kruh; [osm z devíti čtenářů ho od rukopisu rozezná](EXPERIMENTY.md#slepe-srovnani-rukopis-navod), a na lokalitě slov padá (nová slova znovu používá, rukopis ne). Nevysvětluje cenu zakázky |
| rozvláčná šifra: malý kus slova nese zprávu, zbytek volí písař ([Naibbe a dva kralykovy návrhy](HYPOTEZY.md#rozvlacna-sifra-naibbe-a-dva-kralykovy-navrhy)) | Naibbe s Greshkovými tabulkami změřena: trefí pořadí, jádra a velikost slovníku, nemá šev a má málo slov psaných jednou; rukopis rozložený jejími tabulkami sled písmen nenese. Řídká šifra s pevným odstupem: přeskok podle rysu slova poznatelného od oka v rukopisu není, vata psaná opisem taky ne; přeskok podle celého slova testy nevidí. Rozbor v `docs/hypotezy_agenti/kralyk.md`. Sedělo by na oblibu archu a na to, že se vzácné slovo nevrací; jednotlivé části slova ani jejich dvojice ale pořadí nenesou |
| [hesla ve zkratce](HYPOTEZY.md#hesla-ve-zkratce): běžná slova psaná pár značkami, ostatní zkrácená do jádra a třídy koncovky, v pořadí, jak jdou | [recenzí neprošlo](EXPERIMENTY.md#pata-recenze-hesla-ve-zkratce-strom-zodiak-nazvy). Skóre „17 z 21“ nic neříká: tatáž zkratka nad náhodnými řetězci bez jazyka dá 18. Návaznost slov nezmizí, jen spadne pod práh míry; v samotných jádrech jí zůstává medián 0,047 bitu přes 63 jazyků (nejméně 0,009), rukopis má 0,000–0,003. Tři čtvrtiny slov, která zkratka napíše, v rukopisu nejsou |
| [zápis se stavem](HYPOTEZY.md#zapis-se-stavem) (kotouče, tabulky po arších): totéž vychází pokaždé jinak podle místa | sedělo by na popisky a na módu archu. Osmnáct vyzkoušených úsporných šifer nad souvislým textem padá. Sedmnáct buď nechá pořadí řeči, nebo stopu po stavu, nebo srovná četnosti jader, a rukopis má nerovné četnosti a žádné pořadí zároveň. Dva kotouče po sedmnácti a počítadlo `e`, oba pootočené po každém slově, sedí ve čtyřech mírách (návaznost slov 0,003, jader 0,002, koncovka → další jádro 0,072, čtyři nejčastější jádra 51 % slov), ale píšou nejvýš 867 různých slov a jen 2 % z nich stojí jednou; rukopis má na 20 000 slovech 3 290 a 65 %. Velikost a tvar slovníku rukopisu vyjde, když je psané slovo celé slovo textu složené z nastavení slabik (3 425 a 57 %, s volnými tvary 5 396 a 65 %). Takové šifry jsou změřené (stroje W1 až W8): slovník vyjde, ale slovo složené z nastavení slabik je moc různě dlouhé (rozptyl délky 3,7 proti 1,6 v rukopisu) a píše v pořadí řeči (návaznost 0,168); když se k tomu přidá otočení po slově nebo mřížka, pořadí zmizí (0,000 až 0,008), ale čtyři jádra dělají jen 23 % slov a různých slov je 8 až 11 tisíc. Nejblíž z nich je seznam běžných slov se zkratkou, mřížkou a švem při opisu (W8: návaznost 0,001, čtyři jádra 40 %), a padá na délce slova (rozptyl 2,68). Délku spraví až jedno políčko tabulky na slovo (S1, rozptyl 1,43), za cenu slov psaných jednou (34 % proti 65 %). Z testů mechanismů: [šev jako klíč neplatí](EXPERIMENTY.md#je-sev-klic-t3), kotouč pootáčený po archu ani po řádku se nepotvrdil, [třídy koncovek pro zkratku hesla se nenašly](EXPERIMENTY.md#maji-koncovky-tridy-t4). Mechanismy, měření a testy jsou v `docs/hypotezy_agenti/mechanismus.md` |
| [skutečný jazyk psaný písmem s více tvary na písmeno](HYPOTEZY.md#jazyk-psany-pismem-s-vice-tvary-na-pismeno) | nepřečteno (12 slepých čtení, vždy „ne-jazyk“). Pro písmo s jedním volným druhým tvarem na znak už vyloučeno: míra, která tvary nejdřív sloučí, vidí návaznost u všech 35 jazyků a u rukopisu ne. Otevřené jsou tři a více tvarů a varianty celých slov |
| [pevný předpis u ruky 2](HYPOTEZY.md#pevny-predpis-u-ruky-2) | slabé: opakované řady slov má, ale jsou to návraty několika častých slov na pár stránkách lázní, ne formule |

## Co by rozhodlo

[Záchytný bod zvenku](TODO.md#1-zachytne-body-zvenku) (táž věc nakreslená dvakrát a slovo u obou kreseb, s páry určenými lidmi; [písařské opravy na skenech](docs/pozorovani/opravy.md)), nebo mechanismus, který předpoví něco jiného než postup bez obsahu. Podrobně v `TODO.md`.
