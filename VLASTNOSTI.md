# Co text dělá

Vlastnosti Voynichova textu, které musí vyrobit každé vysvětlení. Tahle kapitola je popisuje jednu po druhé, s příklady. Co z nich plyne pro to, čím rukopis je a není, je v `HYPOTEZY.md`. Přesná čísla, kontroly a skripty ke každému tvrzení jsou v `docs/FAKTA.md` (písmeno a číslo v závorce, třeba D1, je řádek tamtéž).

## Z čeho se měří

Rukopis má asi 240 stran pergamenu z let 1404–1438 a asi 35 tisíc slov. Nepracujeme s obrázky písma, ale s [přepisem](RUKOPIS.md#prepis): každý znak rukopisu je zapsaný písmenem latinky podle domluvené konvence (EVA, přepis ZL3b). Slovo `qokeedy` tedy není výslovnost, jen jméno pro sedm tahů perem. Kdo chce vidět písmo samo: každý sken má v galerii stránku, pod obrázkem je přepis listu a na 68 listech se přepis ukáže po najetí myší na řádek písma ([jak si rukopis prohlédnout](RUKOPIS.md#jak-si-rukopis-prohlednout); příklad [f76r](data/scans/f76r.jpg)).

Tři věci o rukopisu je dobré vědět předem:

- **Dvě podoby textu, A a B.** Liší se oblíbenými slovy a koncovkami (v A hodně `chol`, `daiin`, v B hodně `chedy`, `qokeedy`). Většina čísel níže je pro B, kterého je víc. Podrobně s příklady v `RUKOPIS.md`.
- **Pět písařů.** Většinu napsali tři: ruka 1 (herbář a farmacie, podoba A), ruka 2 (lázně, podoba B), ruka 3 (recepty). Podrobně v `PISARI.md`.
- **Oddíly podle kreseb:** herbář (rostlina a text na stránce), [lázně](docs/pozorovani/obrazky_lazne.md) (postavy v kádích a trubky), farmacie (nádoby a kusy rostlin s popisky), zodiak a kosmologie (kruhy), recepty (jen text v krátkých odstavcích).

Každé měření má stejné dvě pojistky. Nejdřív se pustí na textech, kde odpověď známe: 675 dobových textů v 87 jazykových skupinách (`data/JAZYKY.md`), od latinských herbářů po čínštinu a sanskrt. A pak na stejném textu se zamíchanými slovy, kde nesmí ukázat nic.

**Čtyři podoby téhož textu.** Čísla v téhle kapitole jsou měřená na textu, jak je psán, tedy s mezerami podle přepisu. Od 4. 10. 2026 se totéž měří ještě na třech upravených podobách: očištěné (bez slov se vzácným znakem a bez znaku navíc před prvním slovem řádku a odstavce), opatrně rozdělené a volně rozdělené (viz [slitá slova](#slovo) níž). Kde rozdělení vlastnost mění, je to u ní napsáno. Nemění se bity na znak, pevná místa znaků, okraje řádku, obliba archu ani návrat slova ob jedno. Popis podob je v `docs/system/korpusy.md`, všechny míry ve všech čtyřech podobách a po rukách v `docs/system/tabulky.md`.

## Znaky

**Po každém znaku je skoro jasné, co přijde.** Znak nese 1,9 bitu informace; texty v hláskových písmech mají 2,7 až 3,5. Jedinou výjimkou v celém korpusu je klasická čínština přepsaná po slabikách s tónem (2,1). (A2)

**[Znaky mají pevné místo ve slově](EXPERIMENTY.md#maji-znaky-pevne-misto-ve-slove).** `q` stojí na začátku (99,4 %), `n` a `m` na konci (98,8 % a 96,2 %), `i` a `e` jen uprostřed. V běžných písmech to tak není: písmeno `a` nebo `r` najdeš kdekoli. Podobnou pevnost mají jen jazyky psané po slabikách, tedy čínština a vietnamština. (A1, A3)

**Některé dvojice tvarů znamenají totéž.** `k` a `t`, `p` a `f`, `ch` a `sh` se v textu chovají jako jeden znak ve dvou podobách: stojí ve stejných slovech na stejných místech. Kterou podobu písař zvolí, nepředpoví nic (okolní znaky, slovo, sousední slova, oddíl). [Není to ale hod kostkou](EXPERIMENTY.md#voli-se-k-t-kostkou-nebo-rukou): ruka má setrvačnost a po `k` napíše spíš zase `k`. (B1–B3)

**Vysoký znak je ve slově nejvýš jeden.** Čtyři vysoké znaky se smyčkami (`k t p f`, říká se jim [gallows](EXPERIMENTY.md#je-vysoky-znak-gallows-obycejne-pismeno)) má asi polovina slov, a dva zároveň jen jedno slovo ze sta. Běžné písmeno se ve slově klidně zopakuje. (A7)

**`p` a `f` nestojí před `e`.** Po `k` následuje `e` ve 39 % případů, po `p` skoro nikdy; `p` stojí před `ch`, `o`, `a`. (A12)

## Slovo

**[Slovo má tři přihrádky: začátek, jádro, koncovka](EXPERIMENTY.md#ma-slovo-stavbu-predpona-jadro-koncovka).** Začátků je sedm (`qo`, `o`, `q`, `d`, `y`, `s` a nic), koncovek šestnáct (`edy eedy dy ey eey y ain aiin ol ar or al am n l r`). Mezi nimi je jádro. Slovo `qokeedy` je `qo` + `k` + `eedy`; `okain` je `o` + `k` + `ain`; `chedy` je nic + `ch` + `edy`. Celý rozpis je v `docs/gramatika/KATALOG.md`. (A4)

**Polovinu všech slov dělají čtyři jádra:** `k`, prázdné jádro, `ch` a `kch`. Na 80 % slov stačí 51 jader. [Tabulka „začátek × koncovka“](EXPERIMENTY.md#katalog-casti-slova-je-slovo-policko-v-mrizce) je u častého jádra skoro plná: u `k` je obsazeno 74 ze 112 políček. [Tři čtenáři, kteří si text rozebírali očima jako lingvisté](EXPERIMENTY.md#tri-lingviste-pokus-o-gramatiku), nenašli jediné nepravidelné slovo. Po rozdělení slitých slov dělají čtyři jádra v podobě B 70 % slov místo 54 % (volným řezem 73 %), protože odříznutý krátký kus má jádro prázdné. (G11, C6, A19)

**Koncovek je málo a jdou skoro na všechno.** 11 až 24 různých konců pokryje 90 % slov; texty jich potřebují 26 a víc. [Jeden kmen přitom bere dvě až tři různé koncovky](EXPERIMENTY.md#typologie-koncovek-kolik-je-koncu-a-kolik-jich-bere-jeden-kmen), víc než v kterémkoli jazyce. Tu kombinaci má v korpusu jen čínština po slabikách, kde je „koncovka“ rým a tón. (G5)

**Začátek a konec téhož slova o sobě skoro nevědí.** Jádro o koncovce něco říká, začátek o koncovce skoro nic. Přihrádky se plní každá zvlášť. To platí pro začátek a koncovku. V jiném řezu téhož slova (přední kus, počet `e`, zadní kus; `docs/pozorovani/krouzky.md`) o sobě přední a zadní kus vědí: 0,33 bitu v podobě B, a po rozdělení slitých slov 0,72 bitu. (G10, A19)

**Slova jsou skoro stejně dlouhá,** kolem 4,4 znaku, s malým rozptylem. A častá slova nejsou kratší než vzácná, což v jazycích platí vždycky; tady to platí jen pro jádra. Po rozdělení slitých slov je slovo kratší (v podobě B 4,5 → 3,7 znaku, volným řezem 3,6); rozptyl délky se nemění a častá slova kratší nejsou dál. (A6, C5, A19)

**[Slovo není nejmenší jednotka](EXPERIMENTY.md#slepena-slova-je-slovo-nejmensi-jednotka).** Čtyři z pěti běžných delších slov jdou rozříznout na dvě slova, která se každé běžně vyskytují samostatně (v textech jedno z osmi). Slova, která jsou v rukopisu jen jednou, jdou asi z poloviny rozdělit na dvě slova, která jinde stojí samostatně. Jestli jsou opravdu slitá, nebo jen dlouhá, z textu neplyne; po čtvrté recenzi je to nerozhodnuté (viz [Slovník](#slovnik)). Čtenáři to vidí i naopak: `otaram` vedle `otar am`, `cheol kain` vedle `cheo lkain`. (oddíl P, řádek P4; A17)

**[Slitá slova jsou zvyk v psaní mezer](EXPERIMENTY.md#jsou-slita-slova-chyba-pisare-nebo-zpusob-psani-mezer), ne nahodilá chyba.** Nově i s kontrolou ([gramatika po řezu](docs/gramatika/po_rezu.md), P48): táž dvojice kus + slovo se píše jednou dohromady a jindy zvlášť (`ol` + `shedy` 24krát slitě a 29krát zvlášť, `or` + `aiin` 25 a 49), a jak často, řídí hlavně první znak druhého slova. Kdyby to byla dlouhá slova, a ne dvě slova bez mezery, psala by se skoro vždy jednou cestou; jazyky jen rozříznuté naším pravidlem to tak mají (75 až 97 % jednou cestou, rukopis 25 %). A slévání neschová pořadí řeči: jazykům, kterým se slova slijí a zase rozdělí stejně jako rukopisu, pořadí zůstane. Krátký kus se píše dohromady s dalším slovem podle toho, který to je: `l` v 90 % případů, `r` v 78 %, `ol` v 71 %, `ar` v 31 %. Kde takový kus stojí zvlášť, váhali přepisovatelé u mezery ve 36 až 62 % míst (v celém textu v 8 %). [Slitá slova jdou rozdělit zpět](EXPERIMENTY.md#jak-rozdelit-slita-slova-zpet-a-kolik-jich-je-odlity-korpus) dvěma způsoby. Opatrný řez bere jen kusy, které rukopis píše i zvlášť (`l`, `ol`, `r`, `or`, `ar`, `al`, vzadu `aiin`, `dy`), a rozdělí 17,9 % slov; volný rozdělí každé slovo, které jde složit ze dvou slov běžné stavby, 24,0 % slov, a je to horní mez. Na textu se známými hranicemi vrátí opatrný řez 85 % hranic správně, volný 95 %, ale volný řeže i slova, která jsou jedno. Řádek f50r.4 končí `or ar alol keodaiin ols`; opatrně rozdělený `or ar al ol keodaiin ol s`. Co která vlastnost textu dělá po rozdělení, je v `docs/pozorovani/odlity_korpus.md`. (A17, A18, A19)

**Konec i začátek patří slovu míň než v jazycích.** [Když se stejný kmen objeví na jiném archu](EXPERIMENTY.md#drzi-si-kmen-svou-koncovku-a-zacatek-na-jinem-archu), má stejný konec jen ve 28–35 % toho, co je nad náhodu možné, a stejný začátek ve 32–51 %. Texty mají typicky 70 % a 95 %; i těch nejvolnějších pět procent textů má 48 % a 68 %. Slovo si tedy svou koncovku nenese s sebou tak, jako si ji nese slovo jazyka. (G12)

## Šev mezi slovy

**Začátek slova se řídí posledním znakem slova před ním.** Po slově na `-y` začíná další na `qo-` v 31 % případů, 1,7× častěji než jinde. Po `-n` přijde `ch-` nebo `o-` (75 %). Po `-s` a `-r` přijde slovo na `a` třikrát až šestkrát častěji. Totéž jádro tak má [tři podoby podle souseda](EXPERIMENTY.md#tri-podoby-jader-na-k-jadra-na-ch-bez-predpony): po `-y` nejčastěji `qok…`, po `-n` `ok…`, po `-o` holé `k…`. Souvislý výklad je v `docs/pozorovani/hranice_slov.md`. (D1, D2, D15)

**[Rozhoduje znak, ne slovo](EXPERIMENTY.md#rozhoduje-posledni-znak-nebo-to-jake-slovo-predchazi).** Poslední znak předpoví začátek dalšího slova líp než celé předchozí slovo. V jazycích je to obráceně; podobně se chová jen řecké pohyblivé ν a sanskrtské spojování hlásek. Platí to i u slov, která jsou v rukopisu jednou. Po rozdělení slitých slov se náskok znaku před slovem zmenší (v podobě B z 1,38násobku na 1,17) a u ruky 2 zmizí (1,00). (D5, D7; `docs/system/tabulky.md`)

**[Je to sklon, ne zákon](EXPERIMENTY.md#jak-prisny-je-sev).** Znalost posledního znaku zvedne úspěšnost odhadu začátku dalšího slova z 25 na 34 %. Nic dalšího (dva znaky, celá koncovka, místo v řádku) už nepřidá. V podobě A je šev mnohem slabší. (D14)

**[Po rozdělení slitých slov je šev silnější](EXPERIMENTY.md#ktere-vlastnosti-textu-byly-vec-slitych-slov).** Poslední znak říká o prvním znaku dalšího slova v podobě B 0,24 bitu; po opatrném řezu 0,35, po volném 0,41 (v podobě A 0,14 → 0,19). Odříznutý kus stojí před svým slovem a ta vazba byla dřív schovaná uvnitř slova. Přes konec řádku zůstává šev nulový. (A19)

**[I konec slova závisí na tom, co následuje](EXPERIMENTY.md#zavisi-koncovka-na-tom-jestli-za-slovem-neco-nasleduje).** Slovo, za kterým nic není (popisek, konec řádku), končí dvakrát častěji na `-y` a skoro nikdy na `-ey` nebo `-eey`. [Osamocené slovo](EXPERIMENTY.md#jaky-tvar-ma-slovo-o-samote-popisky) má výchozí podobu `ok-`. Totéž slovo tedy vychází jinak podle toho, co stojí před ním i za ním. (D16, D9)

**[Mezera je skoro daná okolními znaky](EXPERIMENTY.md#je-mezera-dana-okolnimi-znaky).** Když mezery smažu, dají se z dvou znaků vlevo a vpravo vrátit s přesností 94–96 %. Nestálá je mezera právě u krátkých kusů, které se jednou píšou zvlášť a jindy dohromady s dalším slovem (viz [slitá slova](#slovo)). (E11, A17)

## Řádek a odstavec

**Řádek písma je jednotka.** Na konci řádku se šev přeruší: vazba mezi posledním slovem řádku a prvním slovem dalšího je nulová. Přitom [řádky vyplňují šířku stránky](EXPERIMENTY.md#vyplnuji-radky-sirku-stranky) a lámou se podle kresby, takže to nejsou verše ani věty. Zalomená próza si vazbu přes konec řádku drží. (E1, E2, E6)

**[První slovo řádku má písmeno navíc](EXPERIMENTY.md#ma-prvni-slovo-radku-znak-navic).** Je to běžné slovo, před které se přidalo `y`, `d`, `s` nebo `o`. Které, to záleží na slově, ke kterému se lepí: před `t` je to `y` (93 %), před `l` je to `o` (84 %), před `a` je to `s`. [Pravidlo, které znak sejme](docs/pozorovani/normalizovany_korpus.md), jen když po něm zbyde běžné slovo, zasáhne u 24,1 % prvních slov řádku (`y` 237krát, `d` 214krát, `t` 157krát, `s` 156krát, `p` 37krát); u druhých slov řádku, kde žádný znak navíc být nemá, u 2,1 %. Spolehlivé je to u `y`, `d` a `s`; u `t` a `p` pravidlo začátek řádku od vnitřku skoro nerozliší ([druhá recenze](docs/pozorovani/recenze_2026-10-05_b.md)). (E3, E14, A21)

**Začátek slova patří ke svému slovu.** I když ho ovlivňuje konec slova před ním, s vlastním jádrem je svázaný třikrát až patnáctkrát silněji (0,57 bitu proti 0,04 až 0,15). Mezera tedy nestojí „o kus vedle“, až před jádrem. ([zápis](EXPERIMENTY.md#je-skutecna-mezera-az-pred-jadrem-dalsiho-slova), D19)

**Řádek začíná slovem, které má začátek.** První slovo řádku má na místě začátku `q`, `o`, `d`, `y` nebo `s` v 75 % případů a v dalších 9 % začíná vysokým znakem; slovo uvnitř řádku má začátek v 51 %. Holým `ch` nebo `sh` začíná desetina řádků, uvnitř řádku 27 % slov. Platí to stejně u všech tří rukou (75, 74 a 77 %). Podle [recenze](docs/pozorovani/recenze_2026-10-05_b.md) to ale není nový jev: `q` a `o` je na začátku řádku míň než uvnitř (30 % proti 39 %) a celý přebytek dělají `d`, `y` a `s` (45 % proti 12 %). Je to tedy tatáž čtvrtina řádků se znakem navíc, spočítaná jinak; „dělá se to u většiny řádků“ z čísel neplyne. Druhé slovo řádku má naopak začátků míň než jinde (39 %). ([zápis](EXPERIMENTY.md#cim-radek-zacina-slovem-se-zacatkem-nebo-holym), A25)

**Co ten znak navíc je a co není.** Změřeno jen na znacích skutečně přidaných navíc (508 ve 174 odstavcích, [zápis](EXPERIMENTY.md#jdou-znaky-navic-pred-radky-pod-sebou-v-pevnem-poradi), A23):

- **Není to řada.** Znaky pod sebou nejdou v žádném pevném pořadí, ani v pořadí kruhu z f57v. Test zasazenou řadu najde s odchylkou +11, rukopis má −1,8.
- **Nevyhýbá se znaku o řádek výš.** Stejný znak pod sebou stojí ve 29 % dvojic, tolik co náhodou.
- **Není to šev.** Uvnitř řádku končí slovo před `ch` na `y`, `n`, `l` nebo `r`. Jako znak navíc `n`, `l` a `r` nestojí nikdy.
- **Má oblibu podle slova za sebou, ale není jím určený.** Před `ch` bývá `y` (40 %) nebo `d` (33 %), před `o` bývá `s` (58 %), před `a` bývá `t` (57 %). Znak nese 2,16 bitu a začátek slova z toho vysvětlí 0,45; s rukou asi 0,6. Zbylých 1,6 bitu nevysvětluje nic, co jsme měřili.
- **Slovo za ním na něj nenavazuje jako na konec slova.** Po slově na `-y` začíná další slovo často na `q` (28 %); po znaku navíc `y` na `q` nikdy a na `ch` v 58 %.
- **Řádek skoro nezačíná holým `ch`, `sh` nebo `a`.** První slovo bez znaku navíc začíná na `ch` v 6 %, uvnitř řádku 18 %. Slovo s takovým začátkem dostane na začátku řádku znak před sebe.
- **Není to klíč ani spolu se stránkou.** Uvnitř jedné stránky ani archu si řádky se stejným znakem nejsou podobnější než řádky s různým ([zápis](EXPERIMENTY.md#dva-klice-naraz-znamena-znak-radku-neco-uvnitr-sve-stranky), A24).
- **Stojí tam, kde se začíná psát.** Na začátku řádku, kde se vazba mezi slovy přetrhne, a podle měření z 5. 10. nejspíš i za kresbou uprostřed řádku: první slovo za kresbou začíná na `d`, `y`, `s` skoro tak často jako první slovo řádku (42 proti 48 %, uvnitř týchž řádků 16 %); pravidlo znaku navíc tam zasáhne v 10 % proti 18 % (druhé slovo řádku 1 %). U ruky 1 je to stejně často jako na začátku řádku, u rukou 2 a 3 o něco míň (A35 po [čtvrté recenzi](docs/pozorovani/recenze_2026-10-06_b.md)).

Co z toho plyne, je výklad, ne měření. Jazyk o koncích řádků neví, takže věc vázaná na začátek řádku patří k psaní na stránku, ne k větě. Značka nastavení, která by se s řádkem posouvala, to není. A protože se skoro totéž děje za kresbou uprostřed řádku (A35), není to věc levého okraje stránky. Text vpravo od kresby má ale skoro vždy vlastní levý okraj přes několik řádků (718 ze 751 případů), takže sloupec značek podél kresby vyloučený není; z přepisu se nepozná, jestli se psalo přes kresbu, nebo po sloupcích. Zůstávají tři možnosti, mezi kterými měření zatím nerozhodlo: zvyk písaře při každém novém začátku; krátká jednotka textu (jednoznakové slovo), která se na začátku řádku lepí k prvnímu slovu; nebo znak zvolený náhodně, kterým písař řádek začne, když by jinak začínal na `ch`, `sh` nebo `a`. Ta třetí sedí na čísla nejlíp: vysvětlí, proč znak nic nepředpoví, proč netvoří řadu a proč stojí jen před některými začátky slov. Jestli se to dělá u většiny řádků, nebo jen u čtvrtiny, čísla nerozhodnou (A25 a oprava u něj).

**[Začátek řádku se vyhýbá začátku řádku nad sebou](EXPERIMENTY.md#opisoval-pisar-z-radku-nad-sebou).** Stejným znakem pod sebou řádky skoro nezačínají (v A 5,5 % místo 14 %), po řádku na `o` často přijde řádek na `q`. Platí to jen o jeden řádek; ob řádek už nic. Týká se to prvních znaků všech řádků, tedy hlavně obyčejných začátků slov; u znaků přidaných navíc vyhýbání není (A23). (E12)

**Okraje řádku jsou zvláštní, vnitřek ne.** Co místo v řádku říká o začátku, jádru a koncovce slova, je skoro celé na prvním a posledním slově; bez nich zbyde kolem setiny bitu. Poslední slovo řádku je psané jednou dvakrát až třikrát častěji než slovo uvnitř a slité dvakrát častěji. Druhé slovo řádku má začátků míň než slovo uvnitř (33 / 48 / 37 % proti 48 / 56 / 49 % u rukou 1 / 2 / 3). ([zápis](EXPERIMENTY.md#co-rika-misto-slova-v-radku-o-slove), A26, A27)

**Za kresbou se začíná znovu.** Když řádek přeruší kresba, první slovo za ní začíná skoro jako první slovo řádku: na `d`, `y`, `s` ve 41,7 % případů, první slovo řádku ve 47,9 %, slovo uvnitř týchž řádků v 15,9 % ([zápis](EXPERIMENTY.md#zacina-pisar-za-kresbou-znovu-jako-na-zacatku-radku), A35). Po rukou, začátek řádku / za kresbou / uvnitř týchž řádků: 42,1 / 42,9 / 17,4 % u ruky 1, 46,0 / 37,1 / 12,4 % u ruky 2 a 56,7 / 39,1 / 8,5 % u ruky 3, která má za kresbou jen 23 slov. Čísla 50 / 47 / 27 %, která tu stála 5. 10., byla špatně: skript počítal slova na `sh-` jako slova na `s` ([čtvrtá recenze](docs/pozorovani/recenze_2026-10-06_b.md)). Jev je jen na prvním slově za kresbou; druhé slovo je už jako slovo uvnitř. Zvláštnost začátku tedy není věc levého okraje stránky; jednotkou je souvislý kus psaní. Jestli se vpravo od kresby psalo přes kresbu, nebo jako do vlastního sloupce, změřeno není.

**Na konci řádku stojí víc slov s určitými konci.** Konce `am`, `m`, `ry`, `ly` má 30,8 % posledních slov řádku a 8,6 % předposledních. Nabízí se čtení, že se tam `y` přidává (`oly` místo `ol`) a `m` píše místo `r` nebo `l` (`okam`), ale test to neprokázal: slovo s takovým koncem jde na běžné slovo „opravit“ stejně často na konci řádku jako jinde ([recenze](docs/pozorovani/recenze_2026-10-05_a.md)). Zkrácení slova na konci řádku vidět není; pravidlo, které ho hledalo, by ho ale nevidělo, takže je to slabé. Test úbytku to nerozhodl ([dokument](docs/pozorovani/konec_radku_m.md), A30 až A33). V součtu běžných kmenů na konci řádku přibude tvarů na `-m` tolik, kolik ubude tvarů na `-r` a `-l` (114 a 113 na tisíc slov), ale je to součet dvou opačných posunů: slov na `-am` přibude 130, slov na `-ar` ubude jen 16 a slov na `-al` dokonce 12 přibude; ubývá hlavně slov na `-ol` a `-or`, která se konci řádku vyhýbají u všech rukou. Záměna `m` za `r` nebo `l` z toho neplyne a vyloučená taky není; u `y` vychází totéž. Jisté je, kde ta slova stojí: slova na `-m` hlavně u pravého okraje (172 na tisíc, na konci odstavce 89, před kresbou 27, jinde 8,5), slova na `-ly` a `-ry` všude, kde psaní končí (71, 63 a 52, jinde 8). Přebytek slov psaných jednou na konci řádku tím nezmizí; z větší části jsou to slepence. ([zápis](EXPERIMENTY.md#dela-se-na-konci-radku-se-slovem-neco-jako-na-zacatku), A28, A29)

**[Na konci řádku stojí](EXPERIMENTY.md#am-a-g-na-konci-radku) `-m`.** Na `-m` končí poslední slovo řádku v 11 % případů u jazyka A a ve 20 % u jazyka B, uprostřed řádku v 1,8 a 0,6 %. (E4)

**[První řádek odstavce je zdobený](EXPERIMENTY.md#znaci-zdobne-p-f-zacatek-odstavce).** První slovo odstavce začíná vysokým znakem (`p` 45 %, `t` 23 %), a `p` a `f` se hromadí v celém prvním řádku, i uvnitř slov. Pod zdobeným znakem je běžné slovo: stejné pravidlo sejme znak u 45,5 % prvních slov odstavce (`p` 182krát, `t` 94krát, `k` 34krát, `f` 14krát). (E5, E13, A21)

## Pořadí slov

**Předchozí slovo nenapovídá, jaké bude další.** Tohle je nejtvrdší vlastnost celého textu. V každém jazyce pomůže [znalost slova odhadnout slovo následující](EXPERIMENTY.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova); u 503 textů korpusu je ten zisk nejméně 0,020 bitu a typicky 0,25. Voynich má 0,005. Co mezi sousedy přece jen je, je celé ve švu (poslední znak → první znak) a v nestálých mezerách. Ob jedno slovo, pod sebou ani šikmo není nic. Souvislý výklad je v `docs/pozorovani/poradi_slov.md`. (F1, F4, F16, E15)

**[Po rozdělení slitých slov návaznost v podobě B vzroste, pořadí celých slov ale zůstává náhodné](EXPERIMENTY.md#ktere-vlastnosti-textu-byly-vec-slitych-slov).** Opatrný řez dá v B 0,033 bitu místo 0,005, volný 0,045; to už je nad nejnižším ze skutečných textů (0,020). Podoba A stoupne jen na 0,007. Celý vzrůst dělají odříznuté krátké kusy: `l` nebo `ol` je slovo se silnou vazbou na to, co následuje, a rukopis, jak je psán, tu vazbu schovává dovnitř slova. Když se odříznuté kusy vynechají, zůstane mezi plnými slovy 0,006 bitu (v A 0,004). Platí to pro tenhle řez; „bez kusů“ měří text s dírami. (A19)

**Platí to u každého písaře zvlášť,** v každém oddílu, na jádrech bez koncovek, a i když vyhodím častá slova a nechám jen vzácná. (F2, F13, H12)

**[Sousední slova se neshodují v koncovkách](EXPERIMENTY.md#shoduji-se-koncovky-sousednich-slov).** V románských a slovanských jazycích sdílí přídavné a podstatné jméno koncovku; tady sousedé sdílejí koncovku jen tolik, kolik dá náhoda. (G1, G2)

**Skoro žádná ustálená spojení ani formule.** [Opakovaných dvojic slov](EXPERIMENTY.md#opakovane-dvojice-slov) je nejméně ze všech textů (1,24krát víc než v zamíchaném textu; po rozdělení slitých slov 1,13krát). Řada čtyř slov se v rukopisu skoro nikdy nevrátí doslova (0–1 pozice z tisíce; texty typicky 87). [Výjimkou je ruka 2 v lázních](EXPERIMENTY.md#opakovane-rady-slov-ruky-2-co-to-je): když srovnám mezery a sloučím volné tvary, má opakovaných čtveřic jako slabší skutečné texty, ale jsou složené z šesti nejčastějších slov. (F5, F18, E10)

**[Slovo se rádo vrátí ob jedno](EXPERIMENTY.md#opakovani-slova-ob-jedno-aba)** (`chedy qokain chedy`), 2,6× častěji než náhodou. A [do tří čtyř slov se vrací stejné jádro](EXPERIMENTY.md#ozvena-vraci-se-stejne-jadro). To je všechno, co sousedé mají společného. (F6)

**[Míst, která se vracejí s obměnou](EXPERIMENTY.md#paralelni-mista-vraci-se-usek-se-zmenou),** je řádově míň než v kterémkoli skutečném textu, a doslova se v nich shodují nejvýš čtyři slova; latinský herbář má doslovné řady o třinácti. Ukázky s odkazy na skeny jsou v `docs/gramatika/PARALELY.md`.

## Slovník

**Bohatý jako u jazyka, když se čte, jak je psán.** Slovo nese asi 9 bitů informace, stejně jako slovo běžného textu. Dvě třetiny různých slov se vyskytnou jen jednou, deset nejčastějších pokryje 23 % textu, a nová slova přibývají celou dobu. [Lidé, kteří schválně píšou nesmysly](EXPERIMENTY.md#je-text-moc-nebo-malo-nahodny-lide-pisici-nesmysly), a [dobové „magické“ texty z vymyšlených slov](EXPERIMENTY.md#dobove-texty-z-neznamych-slov) vypadají jinak: slova se jim skoro neopakují. (C1–C4, C9)

Málo informace má tedy znak, ne slovo. To je častá záměna: text není „chudý“, je předvídatelný uvnitř slov.

**[Velikost slovníku je z velké části věc mezer](EXPERIMENTY.md#normalizovany-korpus-co-udelaji-vrstvy-se-slovnikem).** Prvních 20 000 slov podoby B:

| text | různých slov | z nich jednou | jednou ze všech slov |
|---|---|---|---|
| jak je psán | 3 342 | 65 % | 10,9 % |
| očištěný (bez šumu přepisu a znaků navíc) | 3 058 | 65 % | 9,9 % |
| opatrně rozdělený | 1 708 | 63 % | 5,4 % |
| volně rozdělený | 1 317 | 53 % | 3,5 % |

Slovník tedy spadne na polovinu až třetinu, ale podíl slov psaných jednou skoro ne: řez rozpustí i slova psaná víckrát a kusy po něm dají nová slova psaná jednou. Slovo po rozdělení nese 7,5 bitu místo 8,9 a deset nejčastějších slov dělá 34 % textu místo 23 %. (A19, A22)

**[Rozdělený rukopis má slovník velký jako slabiky; jistě ho od nich liší jen pořadí](EXPERIMENTY.md#je-slovo-slabika-kdyz-se-slita-slova-rozdeli).** V 10 000 slovech má 995 různých slov (volným řezem 834); slabiky 40 textů mají 545 až 1 362, slova týchž textů 1 149 až 3 455. Jednou je z nich ale psáno 62 % (55 %), u slabik nejvýš 47 %, a slovník roste dál: z 10 000 na 20 000 slov 1,72krát (1,58krát), u slabik nejvýš 1,47krát. Pořadí je přitom slabší než u slabik i u slov: dvojice sousedů se opakují 1,13krát až 1,15krát častěji než v zamíchaném textu, u slabik nejméně 1,57krát, u slov nejméně 1,35krát. [Druhá recenze](docs/pozorovani/recenze_2026-10-05_b.md) z toho nechala stát jen opakované dvojice. Proud slabik, kde se náhodně slije 3 až 10 % sousedů, má 48 až 64 % jednotek psaných jednou a roste 1,41 až 1,60krát, tedy jako rukopis; podíl slov psaných jednou a růst slovníku tak vysvětlí i pár procent slití, která řez nechal. A druhá míra pořadí (co jednotka říká o další: 0,286 a 0,350 bitu) leží v rozsahu slov. Dělení srovnávacích textů na slabiky je navíc hrubé. (C10)

**[Slova psaná jednou se hromadí na okrajích řádku](EXPERIMENTY.md#jsou-slova-psana-jednou-preklepy-slita-slova-nebo-vyjimky); že nejsou překlepy a že jsou to hlavně slitá slova, stojí na slabé kontrole.** V opatrně rozděleném rukopisu jich zbývá 3 765. Z nich 55 % jde rozdělit na dvě nebo tři slova běžné stavby, takže jsou to z větší části slití, která opatrný řez nechal (totéž ale platí i pro 12 % běžných slov, všech 55 % to tedy není); 16 % má vzácný nebo nečitelný znak; slovo složené z obvyklých kusů je jen 6 %. Jeden znak od běžného slova jich leží 51 %, ale stejně tolik dá i text složený z nezávislých kusů (53 %; zasazené překlepy 92 %), takže blízkost nic nerozhodne. Proti překlepům mluví místo: slovem psaným jednou je 14,8 % prvních slov řádku, 12,3 % posledních a 5,7 % slov uvnitř řádku; u prvních slov odstavce 35,5 %. A hromadí se na některých stránkách (rozptyl 4,6krát nad náhodou; zasazené překlepy 0,9). Kontrola se zasazenými překlepy je hrubá: písaře, který chybuje jen někde, nevylučuje. [Druhá recenze](docs/pozorovani/recenze_2026-10-05_b.md) k tomu našla dvě věci: v textu ze samých zasazených překlepů spadne do třídy „dvě slova vzorce“ 68 % slov (v rukopisu 45 %), takže ta třída slitá slova od překlepů neodliší; a rozptyl po stránkách uvnitř jedné ruky je 2,0 až 3,1, ne 4,6 (skutečné texty mají medián 3,5). Jisté je tedy místo na řádku, ostatní je slabé. (A20)

**Kolik slov psaných jednou dělá psaní mezer, není rozhodnuté** ([rozbor](docs/pozorovani/slova_jednou.md), A36 až A44; opraveno po [čtvrté recenzi](docs/pozorovani/recenze_2026-10-06_b.md)). Řez, o kterém je řeč výš, dělí slité slovo jen ve dví a podíl po něm skoro neklesl. V psaném textu nesedí 83 % slov psaných jednou do vzorce jednoho slova (2 696 z 3 262); jestli jsou slitá, nebo dlouhá slova, která vzorec nezná, z textu neplyne. Když se každé slovo mimo vzorec rozdělí na slova vzorce až do konce, zbude 41 až 42 % různých slov jednou; totéž ale vyjde z textu se zamíchanými znaky (38 až 45 %) a ze samotných slov vzorce bez dělení (43 %), a čtyři podoby textu se shodnou z konstrukce. Obdobný řez na slabiky srazí podíl i v textech jazyků (z 52 až 64 % na 37 až 49 %), kde žádné slovo jednou z mezer nevzniklo. Konečná sada 574 dílů se slepováním dá v psaném textu 70 až 80 % slov jednou (rukopis 66 %); seznam celých psaných slov dá 0 %. Podíl slov psaných jednou tedy nevylučuje stroj, který psaná slova skládá z dílů; proti stroji s celými slovy na políčkách platí dál. Co o těch slovech dál víme: slévání není jen vynechaná mezera (kusy uvnitř slitého slova na sebe navazují jinak než slova přes mezeru); kolem dlouhého slova psaného jednou nejsou kratší slova a na stránce se nevrací častěji než obyčejná trojice slov, takže čtení „jméno, které písař nechtěl rozdělit“ ve třech předpovědích ze čtyř neprošlo (u dvou z nich jen slabě: kontrola zkoušela nejsilnější podobu a čísla nemají rozptyl); čtvrtá vyšla silně: řetízek psaný jednou je 10,0 % prvních slov odstavce a 9,3 % popisků, uvnitř kusu psaní 1,1 %. Věrohodné písařské chyby nevyrobí víc než polovinu těch slov jednou, která sedí do vzorce; ostatní chybná slova řez rozdělí, takže o nich test nic neříká. Na skenech je 23 ze 30 dlouhých slov psaných jednou napsáno bez mezery; to říká, že přepis v tom čte stránku věrně, ne že jsou ta slova slitá. Všechno „do konce“ stojí na jednom vzorci slova; opatrnější dělení nechá 45 až 58 % a řez s vlastní kontrolou 63 %.

## Stránka, arch, podoby A a B

**[Častá slova se shlukují](EXPERIMENTY.md#shlukuji-se-casta-slova).** Na jednom místě je hodně `qokeedy`, o pár stránek dál skoro žádné. [Shlukují se celé rodiny tvarů](EXPERIMENTY.md#co-se-shlukuje-slova-nebo-rodiny-tvaru) se stejnou koncovkou, ne jednotlivá slova. (H3, H4)

**[Jednotkou je arch pergamenu](EXPERIMENTY.md#je-jednotkou-arch-pergamenu), ne obrázek.** Arch je velký list přeložený napůl, takže jeho dvě půlky leží v knize daleko od sebe. Stránky téhož archu jsou si přesto podobné koncovkami i vzácnými slovy víc než sousední stránky z jiného archu. [Text tedy jde za tím, jak se kniha vyráběla, ne za tím, co je nakresleno](EXPERIMENTY.md#jde-text-za-obrazkem-nebo-za-vyrobni-davkou). Rozdělení slitých slov na tom nic nemění. (H5, H6, A19)

**Obliba archu je obliba, ne klíč.** Mezi stránkami z obou konců osy obliby se nepřejmenuje žádná koncovka ani jádro: mění se, jak často se který tvar píše, ne co znamená. Po rozdělení slitých slov si dvě až pět podobných koncovek (`al`, `am`, `ar`, `ol`, `or`, `aiin`) mezi stranami obliby vymění místa. [Ověření z 5. 10.](docs/pozorovani/koncovky_strany_obliby.md) říká, že je to obliba slov, ne klíč nad celou stranou obliby nebo celým archem: koncovka si drží svou společnost (místo v řádku, sousední znaky) stejně jako v textu, kde je zasazená jen obliba, a délka řádku to nedělá. U ruky 2 je výměna jen mezi lázněmi a herbářem. Klíč na menší části vidí test u ruky 3 až od třetiny stránek jedné strany a u ruky 2 od poloviny; že by viděl klíč na jedné stránce z dvanácti, bylo špatně, protože síla se měřila proti jiné nule než rukopis ([čtvrtá recenze](docs/pozorovani/recenze_2026-10-06_b.md)). U dvojic s `am` nemůže být prohozeno víc než 6 % textu. Klíč, po kterém se šev teprve píše, a dvojici `aiin`/`ain` test nevidí, u ruky 1 skoro nic. (H17)

**[A a B jsou jeden slovník ve dvou podobách](EXPERIMENTY.md#jsou-a-a-b-dva-jazyky).** Jádra jsou stejná a drží si své oblíbené koncovky; část koncovek s `o` v A odpovídá koncovkám s `e` v B (`chol` ↔ `chedy`). [Přechod je plynulý, se dvěma hrby](EXPERIMENTY.md#je-prechod-a-b-plynuly-nebo-skokovy-prepinac-cho-che). (H1, H7)

**Část rozdílu mezi A a B může dělat rozvržení stránky.** Za kresbou se začíná znovu (A35) a stránky bylin mají kresbou přerušených 34 % řádků a 85 slov na stránku, recepty 0 % a 465. Text bylin, tedy hlavně podoba A, má proto na slovo víc začátků a konců psaní, a míry citlivé na okraje řádku se mezi oddíly liší už jen kvůli tomu. Kolik to dělá, změřeno není; do měření přibudou vzorky souvislého a přerušeného textu zvlášť ([podoby A a B](RUKOPIS.md#dve-podoby-textu-a-a-b)).

**Společné písmo, osobní styl.** [Pevná místa znaků a značky řádků mají všechny ruce stejné](EXPERIMENTY.md#pravidla-pisma-po-rukach). Liší se v síle švu a v drobných zvycích; viz `PISARI.md`. (H11)

## Popisky a obrázky

Stránku po stránce, s obrázky a s místy, kde se slova popisků vracejí v textu: `docs/popisky/PREHLED.md`.

**[Popisek je většinou jedno vzácné slovo](EXPERIMENTY.md#jsou-popisky-jedno-slovo)** v základní podobě `ok-` nebo `ot-`, bez `qo-`. Asi 60 % slov z popisků se dá najít někde v textu, ale [jen 16 % na vlastní stránce](EXPERIMENTY.md#odkazuji-popisky-na-text-vlastni-stranky). (I1, I2, I11)

![Stránka f99v s očíslovanými popisky u nádob a kusů rostlin](images/popisky/f99v.jpg)

**Druh věci se v popisku neprojeví.** [V lázních stojí tatáž slova u postav i u trubek](EXPERIMENTY.md#lazne-lisi-se-popisky-postav-a-popisky-vody). [Popisky zodiaku se v jednom prstenci opakují a nepočítají](EXPERIMENTY.md#jsou-popisky-zodiaku-cisla). (I12, I15)

**Popis kreseb jde zopakovat, o textu z něj nic nového neplyne.** [Šest čtenářů „z roku 1450“](docs/pozorovani/lazne_ctenari_1450.md) (šest běhů téhož modelu, každý s jiným řemeslem) dostalo dvacet zamíchaných listů lázní bez čehokoli z projektu. Počet postav na listu udali stejně nebo s rozdílem jedné na 16 listech z 20, barvu vody stejně na 18 z 20; proti skenu jsme počty nekontrolovaly. Z jejich předpovědí o písmu nevyšlo nic, co bychom nevěděly. (I30)

**[První slovo herbářové stránky není jméno rostliny](EXPERIMENTY.md#je-prvni-slovo-stranky-herbare-jmeno-rostliny).** Totéž první slovo (`pchor`) stojí nad třemi různými rostlinami. (E9, I16)

**[Táž rostlina dvakrát, podobné slovo?](EXPERIMENTY.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance)** U pěti rostlin, které jsou podle více lidí nakreslené ve farmacii i v herbáři, se popisek podobal slovu na herbářové stránce. [Na osmi nových párech vybraných předem jen podle obrázků](EXPERIMENTY.md#predregistrovany-test-paru-rostlin) se to nepotvrdilo. Test by ale signál viděl, jen kdyby byla většina párů pravá. (I4, I17)

## Co se těžko skládá dohromady

Tři věci najednou:

1. bohatý slovník jako u jazyka,
2. žádná návaznost slov, jako by to jazyk nebyl,
3. tuhá pravidla pod úrovní slova, jako by to byl stroj.

Každou dvojici jde vyrobit. [Všechny tři najednou nemá žádný z 503 skutečných textů](EXPERIMENTY.md#chova-se-nektery-skutecny-text-jako-voynich-sito-na-kazdem-textu): nejlepší projde 9 z 18 obecných měřítek (Voynich všemi). Čínština psaná po slabikách má znaky a stavbu slova, ale silnou návaznost a žádný šev. Sanskrt má šev řízený hláskou a slabou návaznost, ale běžné znaky. Keltské jazyky mají šev, ale spouští ho konkrétní slovo, ne znak.

Rozdělení slitých slov ten rozpor posune, ale nezruší. Slovník už není velký jako u slov jazyka, je velký jako u slabik; zůstává ale otevřený, s 53 až 63 % slov psaných jednou (kolik z toho dělá psaní mezer, není rozhodnuté; viz [Slovník](#slovnik)). Návaznost v podobě B už není nulová, ale dělají ji jen odříznuté krátké kusy; celá slova na sebe nenavazují dál. A pravidla pod úrovní slova jsou po rozdělení ještě tužší: čtyři jádra dělají 70 % slov, šev je silnější. Žádný ze strojů a šifer, které jsme zkoušeli, [nesedí ani na rozdělený rukopis](EXPERIMENTY.md#sedi-nektery-stroj-nebo-sifra-na-rukopis-s-rozdelenymi-slitymi-slovy).

Co z toho plyne, rozebírá `HYPOTEZY.md`.

## Co z toho je známé z literatury

Arch jako jednotka, přechod A→B, podobnost slov se slabikami, předvídatelnost mezer, vazba přes mezeru a vlastnosti popisků jsou publikované (Currier, Stolfi, Zandbergen, Layfield a Davis 2026, Rozanova a Temerev 2026, Ponzi). Naše je šíře srovnání na stovkách textů a několik testů. Přehled je ve `docs/FAKTA.md`, oddíl O, a v `docs/reserse/literatura_2026-10-01.md`.
