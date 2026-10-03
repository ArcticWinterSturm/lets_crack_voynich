# Písařské opravy na skenech

Otázka: co jsou opravy v rukopisu. Oprava jednoho běžného slova na jiné běžné slovo by mluvila pro to, že písař zapisoval obsah. Oprava nepovedeného tahu nebo kaňka neříká nic.

## Podklady a postup

- Přepis `data/ZL3b-n.txt`. Vzal jsem všechny komentáře `<!…>` v řádcích, které mluví o opravě, mazání, znaku nad řádkem nebo divném znaku, a komentáře `#` o dopsaném textu. Je jich 34 míst (20× `<!corr?>`, 1× `<!erased?>`, 11 dalších poznámek ke znaku, 2 poznámky `#` na f58v).
- Skeny `data/scans/`. Řádek jsem našel podle pořadí v přepisu a ověřil čtením znaků. Každé místo jsem vyřízl dvakrát: slovo s okolím a těsný výřez s mírně zvýšeným kontrastem.
- Četnosti slov z `data/cteni/cast_*.txt` (42 030 slov, 8 171 různých).
- Výřezy: `images/opravy/<lokus>.jpg`. Horní pruh je okolí, dolní těsný výřez.

Omezení: skeny herbáře mají šířku stránky jen kolem 1500–2800 px, znak má na výšku 20–40 px. Pod kaňkou ani pod přepsaným znakem se z toho původní tah většinou přečíst nedá. Kde píšu „možná“, je to dohad z tvaru, ne čtení.

## Soupis míst

Jistota se týká toho, co se na místě stalo (ne toho, co tam stálo předtím).

| lokus | slovo v přepisu | co je vidět na skenu | druh | jistota |
|---|---|---|---|---|
| f1v.7 | `lchiody` | Mezi `ch` a `o` je plná tmavá oválná skvrna na místě znaku `i`, následující `o` je také tmavší. Co je pod skvrnou, nejde poznat. | kaňka / zalitý znak | střední |
| f1v.7 | `qo` (`bar over o`) | Začátek řádku jsem na skenu spolehlivě nenašel (text obtéká kresbu). | neověřeno | – |
| f2v.5 | `kchor` (`mark above o`) | Nad slovem je malá značka výrazně tmavším inkoustem, tvarem jako latinské písmeno, ne znak rukopisu. | značka nad řádkem, zřejmě jiná ruka | vysoká |
| f6v.1 | `cheekar` (`funny o`) | První znak slova je plná tmavá skvrna místo otevřeného oblouku. | kaňka / zalitý znak | střední |
| f16r.2 | `otey` | Třetí znak je hranatý, s dlouhým tahem dolů doleva, který `e` nemá. Vypadá to jako `e` napsané přes znak s ocasem (`l` nebo `s`), nebo naopak. | přepsaný znak | střední |
| f19r.2 | `@241;` | Velká tmavá skvrna, pod ní zbytky jednoho znaku. Znak nejde přečíst. | kaňka nebo zamazaný znak | vysoká, že jde o skvrnu |
| f24v.3 | `oesearies` (`small e`) | Jeden oblouk je menší než ostatní. Žádná stopa po opravě. | nic zvláštního | střední |
| f24v.6 | `cfarsa,r` (`s above last a`) | Znak podobný `s` stojí nad řádkem nad koncem slova, ne v řádku. | znak vepsaný nad řádek | střední |
| f27r.6 | `chol{oh}aiin` | První půlka slova je tmavším inkoustem, `o` je hranaté a za `l` je neobvyklé spojení s vodorovnou čárkou. Konec `aiin` je světlý. | přepsaný nebo dotažený znak | nízká |
| f39r.12 | `tolchda[iin:ii?]` | Poslední znak slova je kulatá tmavá skvrna. | kaňka na konci slova | vysoká |
| f41r.3 | `sa[y:?]` (`unclear`) | Vybledlé místo, ze znaků zbyly tečky a kousky tahů. | setřený nebo vybledlý inkoust | střední |
| f42r.19 | `{ck@191;h}y` | Smyčka gallows je zalitá tmavým inkoustem. Totéž mají dva gallows o řádek výš. | zalitá smyčka | vysoká |
| f46v.3 | `sh[?:d]y` (`funny d`) | Na skenu nic neobvyklého nevidím. | nic zvláštního | nízká |
| f50v.8 | `qo'd` | `d` na konci řádku je zvednuté a nad ním je tmavá skvrna spojená s tahem. | kaňka na znaku | střední |
| f58v.3 | `sho{…}y` | Uprostřed slova je hustý shluk křížících se tahů: gallows napsaný přes jiný znak nebo dva gallows přes sebe. | přepsaný znak | vysoká |
| f58v.11 | poslední tři slova | Konec řádku je světlejší, stoupá nahoru a tlačí se nad ozdobný tah gallows z dalšího řádku. | dopsáno dodatečně nebo vtěsnáno | střední |
| f58v.33 | celý řádek `qoa[ir:is] chol,ar chey` | Krátký řádek světlejším inkoustem, menším písmem, vmáčknutý před další odstavec. | dopsaný řádek | střední |
| f67r1.7 | `y` (`subscript`) | Znak pod řádkem jsem v kruhovém textu spolehlivě nenašel. | neověřeno | – |
| f67v2.4 | `okor` | Nad posledním `r` je slabý světlý stín druhého obloučku. | možný slabý dvojí tah | nízká |
| f68v1.8 | `chek` (`k on top of e`) | Gallows je napsaný přímo přes oblouky `e`. | znak přes znak | střední |
| f78r.29 | mezera před `ol` | Mezi `chy` a `ol` je šedá setřená plocha se zbytky tahů, velká asi jako slovo o dvou až třech znacích. | vymazané slovo | vysoká |
| f79r.21 | `okaos` | Předposlední znak je silně obtažený kroužek a z něj vede ocas dolů doleva, jaký má `l`. Buď `o` přes `l`, nebo `l` s vyplněnou smyčkou. | přepsaný znak | střední |
| f81v.13 | `dch[s:]ed` (`s above e`) | Nad slovem mezi řádky je vepsaný malý znak ze dvou obloučků. | znak vepsaný nad řádek | vysoká |
| f85r1.12 | `dlar.am` (`raised`) | `l` je tmavá skvrna, `am` je zvednuté a na konci tahu má tmavou kapku. | dotažení tmavším inkoustem | střední |
| f85r1.13 | `daldy` | `l` a horní smyčka druhého `d` jsou výrazně tmavší než zbytek slova. | dotažení tmavším inkoustem | střední |
| f86v6.20 | `pdaiiiy` | Velký ozdobný gallows s dlouhým dvojitým břevnem, pod ním `daiin` s neobvyklým koncem. Stopa po opravě žádná. | nic zvláštního | střední |
| f87r.7 | `ko[o:l]` | Gallows `k` je tmavý a silný, zbytek řádku světlý. | dotažení tmavším inkoustem | střední |
| f88v.20 | `[s:]qokeodaiin` | Před `q` je drobná slabá čárka. Může to být začatý a opuštěný tah. | nejasná čárka | nízká |
| f93v.6 | `ytch[?:o]l` | Hnědá skvrna s tmavými tečkami přes dva znaky. Vypadá jako poškození pergamenu, ne inkoust písaře. | skvrna | vysoká |
| f102v2.31 | `sheshe` | Druhá půlka slova má tlustý rozmazaný tah po základně. | rozmazaný tah | střední |
| f107v.44 | `kaich` | Konec slova je tmavším inkoustem: dva oblouky s břevnem navazují na `kai`. Vypadá to jako konec slova změněný dodatečně. | přepsaný konec slova | nízká až střední |
| f108r.43 | `cheam` | Oranžovohnědá skvrna a šedý stín přes začátek slova. | skvrna, možná setřené místo | nízká |
| f112r.1 | `ykair` | Slovo je čisté. Následující slovo leží ve světlé skvrně po vodě. | nic zvláštního | střední |
| f112r.1 | `chcphy` (`erased?`) | Za slovem na konci řádku jsou dvě kulaté vybledlé hnědé stopy ve výšce písma. | možná dva smazané znaky | nízká |

Neprohlížel jsem tři poznámky, které se netýkají oprav, ale tvaru nebo jazyka: `separated ch` f44r.8, `bar interrupted` f54v.1, `rare 'ed' in A language` f58r.15. Poznámky `# Added from v101` u f71v.1 a f72v2.1 jsou doplňky přepisovatele z jiného přepisu, ne zásah písaře.

## Obrázky zajímavých míst

Vymazané slovo, f78r.29:

![f78r.29, setřená plocha mezi chy a ol](../../images/opravy/f78r.29.jpg)

Znak vepsaný nad řádek, f81v.13 a f24v.6:

![f81v.13, znak nad slovem dched](../../images/opravy/f81v.13.jpg)

![f24v.6, znak nad koncem slova](../../images/opravy/f24v.6.jpg)

Přepsaný znak, f79r.21, f16r.2, f58v.3, f107v.44, f27r.6, f68v1.8:

![f79r.21, okaos, obtažený kroužek s ocasem](../../images/opravy/f79r.21.jpg)

![f16r.2, otey, třetí znak s ocasem](../../images/opravy/f16r.2.jpg)

![f58v.3, shluk tahů uprostřed slova](../../images/opravy/f58v.3.jpg)

![f107v.44, kaich, tmavý konec slova](../../images/opravy/f107v.44.jpg)

![f27r.6, cholchaiin](../../images/opravy/f27r.6.jpg)

![f68v1.8, gallows přes e](../../images/opravy/f68v1.8.jpg)

Kaňky a zalité znaky, f19r.2, f1v.7, f39r.12, f50v.8, f6v.1, f102v2.31:

![f19r.2, velká skvrna přes znak](../../images/opravy/f19r.2.jpg)

![f1v.7, lchiody](../../images/opravy/f1v.7.jpg)

![f39r.12, skvrna na konci slova](../../images/opravy/f39r.12.jpg)

![f50v.8, qod](../../images/opravy/f50v.8.jpg)

![f6v.1](../../images/opravy/f6v.1.jpg)

![f102v2.31, sheshe](../../images/opravy/f102v2.31.jpg)

Dotažení tmavším inkoustem, f85r1.12, f85r1.13, f87r.7:

![f85r1.12, dlar am](../../images/opravy/f85r1.12.jpg)

![f85r1.13, daldy](../../images/opravy/f85r1.13.jpg)

![f87r.7](../../images/opravy/f87r.7.jpg)

Dopsaný text, f58v.11 a f58v.33:

![f58v.11, konec řádku stoupá](../../images/opravy/f58v.11.jpg)

![f58v.33, krátký světlý řádek](../../images/opravy/f58v.33.jpg)

Ostatní: cizí značka f2v.5, skvrny f93v.6 a f108r.43, stopy za slovem f112r.1, stín f67v2.4:

![f2v.5, tmavá značka nad slovem](../../images/opravy/f2v.5.jpg)

![f93v.6, skvrna](../../images/opravy/f93v.6.jpg)

![f108r.43](../../images/opravy/f108r.43.jpg)

![f112r.1, dvě vybledlé stopy za chcphy](../../images/opravy/f112r.1.jpg)

![f67v2.4](../../images/opravy/f67v2.4.jpg)

## Shrnutí

### Kolik čeho

| druh | počet | místa |
|---|---|---|
| přepsaný znak (znak přes znak) | 6 | f16r.2, f27r.6, f58v.3, f68v1.8, f79r.21, f107v.44 |
| znak nebo značka nad řádkem | 3 | f24v.6, f81v.13, f2v.5 (cizí značka) |
| vymazané místo | 2 | f78r.29 (jisté), f112r.1 `chcphy` (možné) |
| kaňka, zalitý nebo rozmazaný znak | 7 | f1v.7, f6v.1, f19r.2, f39r.12, f42r.19, f50v.8, f102v2.31 |
| dotažení tmavším inkoustem | 3 | f85r1.12, f85r1.13, f87r.7 |
| dopsaný text | 2 | f58v.11, f58v.33 |
| skvrna nebo vybledlé místo, ne zásah písaře | 4 | f41r.3, f93v.6, f108r.43, f112r.1 `ykair` |
| nic zvláštního nebo neověřeno | 7 | f1v.7 `qo`, f24v.3, f46v.3, f67r1.7, f67v2.4, f86v6.20, f88v.20 |

Celkem 34 míst. Zásah do textu (přepsání, vepsání, vymazání, dopsání) je možný u 13 z nich, s vysokou jistotou jen u tří: f78r.29, f81v.13, f58v.3.

### Mění některá oprava slovo na jiné slovo?

Žádná oprava prokazatelně nemění jedno běžné slovo na jiné běžné slovo. Jsou čtyři kandidáti, všichni nejistí:

- **f79r.21 `okaos`** (1×). Tvar dovoluje čtení `okals` (0×) nebo to, že pod `o` bylo `l`. Blízká běžná slova: `okal` 156×, `okar` 140×. Směr změny nejde poznat.
- **f107v.44 `kaich`** (1×). Pokud je konec přepsaný, mohlo tam stát `kain` (43×) nebo `kair` (12×). To by byla změna z běžného slova na ojedinělé, tedy opačně, než by oprava opisu čekala. Původní konec není čitelný.
- **f16r.2 `otey`** (60×). Výsledné slovo je běžné. Co stálo pod třetím znakem, nejde poznat; ocas ukazuje na `l` nebo `s`.
- **f81v.13 `dched` + znak nad řádkem**. `dched` 1×, `dchsed` 1×, `dchedy` 29×. Vepsaný znak dělá ze vzácného slova jiné vzácné slovo.

U f78r.29 je vymazané celé krátké slovo a nic na jeho místo napsáno není. To je jediné místo, kde písař zjevně odstranil kus textu. Co tam stálo, ze skenu přečíst nejde.

Ostatní přepsání (f58v.3, f27r.6, f68v1.8) dávají slova, která se v textu jinde nevyskytují (`cholchaiin` 0×, `cholaiin` 4×, `chek` 6×).

### Namátková prohlídka

Šest stránek v plném rozlišení po dlaždicích: f9r, f33v (herbář), f75r, f82v (lázně), f104r, f111v (recepty). Hledal jsem přeškrtnutá slova, znaky nad řádkem a přepsané tahy, které přepis neznačí.

| stránka | řádků | nález |
|---|---|---|
| f9r | krátké sloupce | nic |
| f33v | krátké sloupce | nic |
| f75r | 53 lokusů | nic jistého |
| f82v | 48 lokusů | dva znaky se silně zalitým inkoustem, nic přepsaného |
| f104r | 45 | f104r.20: slovo `ar` výrazně tmavším inkoustem než okolí (dotažení) |
| f111v | 51 | f111v.10: v `qoksheo` setřená skvrna s hnědým okrajem a přes ni tmavý znak; dole jedno `d` silně obtažené |

![f111v.10, setřená skvrna a znak přes ni](../../images/opravy/f111v.10.jpg)

![f104r.20, tmavé ar](../../images/opravy/f104r.20.jpg)

Výsledek: žádné přeškrtnuté slovo, žádné slovo vepsané nad řádek. Na stránku vychází 0 až 2 neoznačená místa a všechna jsou typu kaňka, setření nebo dotažení tahu. Jediný nový kandidát na skutečnou opravu znaku je f111v.10. Stránky herbáře mají menší skeny, drobný přepsaný tah by tam mohl uniknout.

### Co z toho plyne a co ne

Plyne:

- Opravy v rukopisu existují, ale je jich velmi málo: v přepisu 34 označených míst na 5 225 řádků a popisků, z toho jen asi 13 možných zásahů do textu. Namátka říká, že neoznačených není o řád víc.
- Chybí celé druhy oprav, které opisovač běžně dělá: přeškrtnuté slovo, slovo vepsané nad řádek, vytečkované slovo. Nenašel jsem ani jeden případ. Nad řádkem jsou jen jednotlivé znaky (f81v.13, f24v.6).
- Písař se k textu vracel: mazal (f78r.29), vepisoval znak (f81v.13), dotahoval znaky tmavším inkoustem (f85r1, f87r.7, f104r.20), možná dopisoval konce řádků (f58v). Záleželo mu tedy na tom, jaký znak na místě stojí.
- Většina označených míst (kaňky, zalité smyčky, skvrny) jsou nehody pera nebo poškození a o obsahu neříkají nic.

Neplyne:

- Neplyne z toho, že text má obsah. Žádná oprava nemění běžné slovo na jiné běžné slovo. Opravy jednoho znaku jsou stejně dobře vysvětlitelné tím, že písař opravil tvar, který se mu nepovedl, nebo že hlídal pravidla skladby slova.
- Neplyne z toho ani opak. Málo oprav sedí na [text bez obsahu](../../HYPOTEZY.md#postup-bez-citelneho-obsahu), ale také na čistopis opsaný pečlivě z konceptu, kde se chyby řešily jinde. Vymazané slovo f78r.29 a vepsaný znak f81v.13 ukazují, že písař měl nějakou představu o tom, co je na místě správně; jestli ta představa pocházela z předlohy, nebo z pravidel tvoření slov, ze skenu poznat nejde.
- Čtení původních znaků pod opravami není spolehlivé. Na to by byly potřeba multispektrální snímky, ne tyto skeny.
