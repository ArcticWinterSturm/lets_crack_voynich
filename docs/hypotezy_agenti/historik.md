# Historik: jakým postupem mohl text vzniknout (2. 10. 2026)

Četl jsem jen `VLASTNOSTI.md`, `docs/FAKTA.md` (oddíly L, P, řádky E12–E17, F16–F20, G9–G11) a začátek `gramatika/recepty_ruka3.md`. Nic jsem nepočítal. Historické údaje a letopočty jsou z hlavy, na webu jsem je neověřoval; u každého zdroje to platí. Tabulky v příkladech jsou vymyšlené, aby byl postup vidět, ne odhad skutečné tabulky.

Příkladová věta: *Recipe radicem ireos et coque in aqua pluviali donec tertia pars consumatur.*

## 0. Co z omezení 3 a 4 plyne dřív, než se cokoli navrhne

Souvislý text má mezi sousedními jednotkami vazbu, ať je jednotkou písmeno, slabika nebo slovo (naměřeno: písmena nejméně 0,22 bitu, slova nejméně 0,020). Každý postup, který jednotku textu převádí na slovo rukopisu stále stejně, tu vazbu přenese. Voynich má 0,005. Zbývají čtyři cesty a žádná pátá:

1. **Klíč, který se mění a není periodický po slovech** (mění se po řádku, po odstavci, nebo běží podle textu známého zpaměti).
2. **Zpráva je řídká:** většina slov je výplň, text nesou jen označená slova (víc než zkoušených 50 % nul).
3. **Zdroj sám nemá pořadí:** výčet položek, jejichž pořadí neurčuje tvar slova.
4. **Slovo rukopisu není jednotka:** jednotkou je řetězec znaků a mezery jsou položené volně. Pak se opakují řetězce znaků, ale ne řady „slov“. To je přesně to, co říká F18.

Návrhy níž jsou seřazené podle toho, jak dobře některou z těch cest poskytují postupem, který se ve 14.–15. století opravdu dělal. Řádkové jevy (omezení 6) beru jako společnou písařskou vrstvu a vykládám je zvlášť v oddíle A0.

## A0. Písařská vrstva, společná všem návrhům

Tyto zvyky jsou doložené a s šifrou nesouvisí:

- **První řádek ozdobným písmem.** Listiny papežské i císařské kanceláře píší první řádek protaženým písmem (litterae elongatae), stejná písmena v něm mají jiný, vysoký tvar. `p`/`f` soustředěné [v prvním řádku odstavce](../archiv/EXPERIMENTY_do_2026-10-29.md#znaci-zdobne-p-f-zacatek-odstavce) i uvnitř slov vypadají jako ozdobný tvar `k`/`t` pro první řádek, ne jako jiná písmena. Test: v prvním řádku odstavce nahraď `p→k`, `f→t` a změř, zda rozdělení jader a koncovek prvního řádku splyne s ostatními řádky.
- **Zkracování u pravého okraje.** Písaři u konce řádku zkracují víc (suspenze s vlnovkou místo `-m`, `-rum`). `-m`/`-g` [na konci řádku](../archiv/EXPERIMENTY_do_2026-10-29.md#am-a-g-na-konci-radku) tomu odpovídá. Proti: stojí i na konci krátkých řádků (recepty, třída M), takže značí konec úseku, ne nedostatek místa.
- **Značka na začátku řádku.** Ve veršovaných rukopisech a v seznamech stojí první písmeno řádku v odděleném sloupci. To je pozadí, ne výklad; výklad nabízí návrh 1.

## A. Postupy, seřazené

### 1. Kotouč s ukazatelem, který se mění po řádcích

**Z čeho roste.** Lullovy otočné kruhy (Ars brevis 1308, čtvrtá figura: tři soustředné kruhy s písmeny BCDEFGHIK, čtou se trojice). Giovanni Fontana, Padova a Benátky, asi 1420–1440: šifrovaný *Bellicorum instrumentorum liber* a *Secretum de thesauro experimentorum ymaginationis hominum* s otočnými kotouči a válci na skládání znaků; to je stejná doba a stejný kraj jako pergamen. Alberti, *De componendis cifris* (asi 1466–67): kotouč, jehož nastavení se po několika slovech mění a nové nastavení se **zapíše do šifrového textu jako jedno písmeno**. Alberti je o 30–60 let mladší než pergamen; návrh tvrdí, že stejná myšlenka byla v Padově dřív v ruce, ne že ji někdo popsal.
Zkracování slova na začátek a konec je starší a běžné: právnické *notae iuris* a suspenze (Cappelli, *Lexicon abbreviaturarum*).

**Postup.**
1. Písař má jednu tabulku tří sloupců (dá se nosit v hlavě): první souhláska slova → třída jádra; první samohláska → e-řada; poslední písmeno → třída koncovky se třemi tvary.
2. Na začátku řádku zvolí nastavení, jiné než na řádku nad ním, a zapíše ho jedním písmenem před první slovo (`y d s o t` …). Nastavení posune sloupec jader o daný počet míst.
3. Každé slovo předlohy zapíše jedním slovem: posunuté jádro, e-řada, jeden ze tří tvarů koncovky. Ze tří tvarů bere ten, který je [na tomto archu](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b) v oblibě a který se dobře váže na začátek dalšího slova.
4. Slova o dvou písmenech píše jen koncovkou.
5. Začátek `o-`/`qo-` přidá podle posledního znaku předchozího slova (po `-y` raději `qo-`).

**Tabulka (vymyšlená).**
Třídy jader v pořadí na kotouči: ∅, K (`k`/`t`), CH (`ch`/`sh`), KCH, LK, LCH, D. Volba `k`/`t` a `ch`/`sh` nic nenese.
První souhláska: c q g → K; p b f v → CH; t d → KCH; r l → LK; s x → LCH; m n → D; samohláska a h → ∅.
První samohláska: a → nic; e → `e`; i → `ee`; o → `eo`; u → `o`.
Poslední písmeno: samohláska → {`y`, `dy`, `al`}; m n → {`aiin`, `ain`, `am`}; s x → {`s`, `r`, `ar`}; t r l c d → {`ol`, `or`, `l`}.
Nastavení: `y` = posun 0, `d` = posun 1, `s` = posun 2.

**Příklad.** Řádek 1, nastavení `d` (posun o 1: ∅→K, K→CH, CH→KCH, KCH→LK, LK→LCH, LCH→D, D→∅):

| slovo | třída, samohláska, konec | po posunu | výsledek |
|---|---|---|---|
| Recipe | LK, e, samohláska | LCH + e + dy | `d·lchedy` (s písmenem nastavení) |
| radicem | LK, a, m | LCH + ain | `lshain` |
| ireos | ∅, ee, s | K + ee + s | `okees` |
| et | jen koncovka | ol | `ol` |
| coque | K, eo, samohláska | CH + eo + dy | `cheody` |
| in | jen koncovka | aiin | `aiin` |

Řádek 2, nastavení `s` (posun o 2: ∅→CH, K→KCH, CH→LK, KCH→LCH, LK→D, LCH→∅, D→K):

| slovo | třída, samohláska, konec | po posunu | výsledek |
|---|---|---|---|
| aqua | ∅, a, samohláska | CH + al | `s·chal` |
| pluviali | CH, o, samohláska | LK + o + dy | `lkody` |
| donec | KCH, eo, c | LCH + eo + l | `lcheol` |
| tertia | KCH, e, samohláska | LCH + e + dy | `olchedy` |
| pars | CH, a, s | LK + ar | `lkar` |
| consumatur | K, eo, r | KCH + eo + l | `qokcheol` |

Celé: `dlchedy lshain okees ol cheody aiin` / `schal lkody lcheol olchedy lkar qokcheol`.

**Co vysvětlí.** 1 a 2 (slovo je řada přihrádek z tabulky; plné tabulky, žádné nepravidelné slovo). 6: [písmeno navíc před prvním slovem řádku](../archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic) je zápis nastavení; vyhýbá se písmenu nad sebou, protože pravidlo zní „na novém řádku jiné nastavení“; „všechno se na konci řádku resetuje“. Vazba „písmeno navíc se vybírá podle slova, které následuje“ (E14) se tu čte obráceně: následující slovo je dané nastavením. 5: koncovku volí písař ze tří tvarů podle obliby na archu, proto ji neřídí soused, ale arch. 7 a 8 zčásti (krátká slova jsou koncovky; [popisky](../archiv/SIFRA_2026-10-13.md#popisky) jsou obyčejná slova).
**Jak splní 3 a 4.** Totéž slovo předlohy vyjde v každém nastavení jinak a tentýž tvar znamená v různých nastaveních různá slova, takže vazba měřená přes celý text se ředí. Při sedmi nastaveních sdílí nastavení sedmina dvojic řádků; [opakované čtveřice slov](../archiv/EXPERIMENTY_do_2026-10-29.md#opakovane-rady-tri-az-sesti-slov) by klesly zhruba na sedminu běžné hodnoty (medián textů 87 → asi 12 z 1000), dál je sníží volný tvar koncovky. Voynich má 0–5,6, pětiprocentní hranice textů je 13,8. Řádově to vychází, těsně.
**Co poruší.** Uvnitř jednoho řádku je převod pevný, takže vazba sousedních slov uvnitř řádků téhož nastavení musí být jako v jazyce. Jestli tam není, návrh je mrtvý. Hrozny častých slov (5, vlastnost 17) nevysvětlí nic jiného než obsah. E14 říká, že písmeno navíc se dá z 0,63–0,80 bitu určit z prvního znaku základu; to sedí jen tehdy, když první slovo řádku je samo silně určené nastavením, což je divné.
**Čtení.** Čtenář přečte písmeno nastavení, posune zpět a dostane kostru slova: třída první souhlásky, první samohláska, třída posledního písmene. To je čtení silné zkratky; jde tomu, kdo zná žánr (recept, herbář), a je mnohoznačné pro kohokoli jiného. `lk-e-samohláska` je `recipe`, ale i `lege`, `rege`, `leni`.
**Rozhodující test.** Rozděl řádky [podle prvního glyfu řádku](../archiv/EXPERIMENTY_do_2026-10-29.md#nesou-radky-se-stejnym-prvnim-pismenem-jina-slova) (třídy `y`, `d`, `s`, `o`, `t`, `q`, `sh`, ostatní). První slovo řádku vynech. (a) [Zisk z předchozího slova](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) počítej zvlášť v každé třídě, s kontrolou zamíchání pořadí slov uvnitř řádku; potvrzení: v třídách zisk ≥ 0,020, vyvrácení: zůstane kolem 0,005. (b) Změř vzájemnou informaci mezi třídou řádku a jádry slov na 3. a dalším místě řádku, proti zamíchání přiřazení tříd řádkům uvnitř stránky; potvrzení: zřetelně nad nulou. (c) Opakované čtveřice slov počítej jen mezi řádky stejné třídy a jen mezi řádky různé třídy; potvrzení: první číslo několikrát větší.

### 2. Řídká zpráva ve výplni

**Z čeho roste.** Nuly („nihil importantes“) jsou v italských šifrách od začátku 15. století: mantovská šifra 1401 s homofony pro samohlásky, benátské klíče z doby dóžete Michela Stena (1411), sbírka Tranchedino (Vídeň, Cod. 2398, asi 1450–1496); přehled Meister, *Die Anfänge der modernen diplomatischen Geheimschrift* (1902). Návody radí nuly sypat hustě. Výplň sama je to, co už umí `gen_d`: slova z přihrádek s oblibou podle archu.

**Postup.**
1. Písař píše výplň: skládá slova z přihrádek, jak mu jdou pod ruku, s oblibou koncovek toho dne (archu).
2. Když má zapsat písmeno zprávy, napíše slovo zvláštního tvaru, které se ve výplni samo nevyskytne. Kandidát: slovo s lavicí (`ckh`/`cth`), v receptech skoro neohebné a stojící uvnitř řádku.
3. Písmeno určuje stavba toho slova: začátek {`ch`, `sh`, nic} × `e` ano/ne × lavice {`ckh`, `cth`} × konec {`y`, `ey`} = 24 tvarů na 23 písmen.

**Tabulka (vymyšlená).** Pořadí písmen a b c d e f g h i k l m n o p q r s t u x y z = 0–22. Číslo = 8 × začátek (0 `ch`, 1 `sh`, 2 nic) + 4 × `e` + 2 × lavice (0 `ckh`, 1 `cth`) + konec (0 `y`, 1 `ey`).

**Příklad.** Z věty jen první slovo, zbytek stejně:

| písmeno | číslo | rozklad | slovo |
|---|---|---|---|
| R | 16 | nic, bez e, ckh, y | `ckhy` |
| E | 4 | ch, e, ckh, y | `checkhy` |
| C | 2 | ch, bez e, cth, y | `chcthy` |
| I | 8 | sh, bez e, ckh, y | `shckhy` |
| P | 14 | sh, e, cth, y | `shecthy` |
| E | 4 | ch, e, ckh, y | `checkhy` |

V řádku: `qokeedy chedy ckhy okain shedy qokal checkhy otedy …` Na dvanáct slov věty (64 písmen) by padlo několik set slov rukopisu.

**Co vysvětlí.** 1–8 všechno, co vysvětlí generátor bez obsahu, protože devět desetin textu generátor je. 3 a 4: výplň nemá pořadí; nosná slova jsou řídká a jejich vazbu měření přes všechna slova neuvidí. 8: popisky jsou výplň.
**Co poruší.** Tady používám `ch`/`sh` a `ckh`/`cth` jako nosiče, i když jsou to jinde volné varianty; tvrzení je, že volné jsou jen ve výplni. Zpráva je krátká: při 4 % nosných slov asi 1 500 písmen na celý rukopis (podíl slov s lavicí neznám, je třeba změřit). Drahý rukopis pro půl strany textu je slabý motiv; silnější je čtení „rukopis je obal“.
**Čtení.** Jednoznačné a rychlé pro toho, kdo ví, která slova platí. Nikdo jiný je nenajde.
**Rozhodující test.** Pro každou značku, která vyčleňuje 2–15 % slov (lavice `ckh`/`cth`; slova s `p`/`f` mimo první řádek odstavce; slovo hned po řádkovém `-m`; první slovo odstavce bez gallows; slova s `eee`; slova na `-g`), vyber proud označených slov v pořadí čtení. Změř (a) zisk z předchozího označeného slova proti zamíchanému proudu, (b) shodu tvaru četností s četnostmi písmen latiny a italštiny po seřazení (test na tvar rozdělení, 20–24 tříd), (c) index shody dvojic. Potvrzení: některý proud má zisk v pásmu písmen (≥ 0,2 bitu) a 20–24 tvarů s rozdělením jako abeceda. Vyvrácení: všechny proudy jsou jako zamíchané.

### 3. Paměťový zápis výčtu, který písař zná

**Z čeho roste.** Cisiojanus (13.–15. století, i český): kalendář zapsaný po slabikách, každá slabika je den, „slova“ jsou úlomky jmen svatých a pořadí slov nedává větu. *Barbara, Celarent* (Petrus Hispanus, Summulae logicales, asi 1240): umělá slova, kde každé místo ve slově nese jinou věc (samohlásky druh soudu, první souhláska cíl převodu, `s p m c` úkon). To je doložené středověké slovo z nezávislých přihrádek, které se nedá přečíst bez znalosti toho, co shrnuje. Guidonské názvy tónů (`G sol re ut`) jsou totéž.

**Postup.** Stejná tabulka jako v návrhu 1, bez kotouče. Písař nezapisuje větu, ale položky (jména bylin, hvězd, dnů, nemocí, přísad), každou jedním slovem: první souhláska → jádro, první samohláska → e-řada, poslední písmeno → třída koncovky, tvar koncovky volně podle archu a podle dalšího slova.

**Příklad** (tabulka z návrhu 1, bez posunu):

| slovo | rozklad | výsledek |
|---|---|---|
| Recipe | LK, e, samohláska | `olkedy` |
| radicem | LK, a, m | `lkaiin` |
| ireos | ∅, ee, s | `oees` |
| et | jen koncovka | `ol` |
| coque | K, eo, samohláska | `qokeody` |
| in | jen koncovka | `aiin` |
| aqua | ∅, a, samohláska | `al` |
| pluviali | CH, o, samohláska | `shody` |
| donec | KCH, eo, c | `kcheol` |
| tertia | KCH, e, samohláska | `otchedy` |
| pars | CH, a, s | `char` |
| consumatur | K, eo, r | `qokeol` |

**Co vysvětlí.** 1, 2, 5, 7, 8. Je to `head_ciphers.py` („první dvě + poslední“ s volnou koncovkou), který má naměřeno 16 z 21.
**Jak splní 3 a 4.** Jen když zdroj není věta. Nad souvislým textem dává zisk slova 0,11–0,78, to je změřeno a návrh tím nad větami končí. Nad výčtem bez pořadí dává 0,000.
**Co poruší.** Podíl jednorázových slov (0,34 proti 0,66), pokrytí deseti nejčastějšími slovy, ABA, hrozny častých slov. Řádkové jevy nechává písařské vrstvě.
**Čtení.** Nazpět se číst nedá. Je to pomůcka pro toho, kdo výčet zná, stejně jako Cisiojanus.
**Rozhodující test.** Vezmi skutečné středověké výčty s pořadím, které nesouvisí s tvarem slova (seznam přísad uvnitř receptů antidotáře bez „ana“ a měr; Cisiojanus; jména hvězd podle souhvězdí; seznamy stupňů z oddílu B), zapiš je tímto postupem a pusť [síto](../archiv/EXPERIMENTY_do_2026-10-29.md#sito-faktu). Potvrzení: některý skutečný výčet projde ≥ 18 z 21 bez míchání. Vyvrácení: každý skutečný výčet má zisk slova > 0,02 a nulu dá jen umělé zamíchání. Pak zdroj takový neexistoval.

### 4. Běžící klíč z modlitby

**Z čeho roste.** Kotouč jako v návrhu 1; klíčem není písmeno na začátku řádku, ale text, který písař umí zpaměti (Pater noster, Credo, žalm). Popsáno je to až u Bellasa (1553) a pak u Vigenèra; pro rok 1420 doklad není. Uvádím to, protože je to jediný ruční postup, který vazbu sousedů ruší úplně.

**Postup.**
1. Jednotkou je písmeno předlohy. Písař má tabulku 23 jader, očíslovanou.
2. K číslu písmene přičte číslo písmene modlitby (na kotouči: otočí vnitřní kruh na písmeno modlitby a čte).
3. Výsledné jádro zapíše jako slovo: začátek podle švu, koncovka podle obliby archu.
4. Na začátku odstavce nebo stránky začne modlitbu znovu.

**Tabulka (vymyšlená).** Písmena a–z = 0–22 jako v návrhu 2. Jádra: 0 ∅, 1 `k`, 2 `ch`, 3 `kch`, 4 `ke`, 5 `kee`, 6 `che`, 7 `chee`, 8 `ked`, 9 `keed`, 10 `ched`, 11 `cheed`, 12 `d`, 13 `kche`, 14 `kched`, 15 `chd`, 16 `kd`, 17 `kchd`, 18 `cho`, 19 `ko`, 20 `o`, 21 `ckhe`, 22 `chckh`.

**Příklad.** RECIPE s klíčem PATERN:

| písmeno + klíč | součet mod 23 | jádro | slovo |
|---|---|---|---|
| R 16 + P 14 | 7 | `chee` | `cheey` |
| E 4 + A 0 | 4 | `ke` | `qokey` |
| C 2 + T 18 | 20 | `o` | `or` |
| I 8 + E 4 | 12 | `d` | `daiin` |
| P 14 + R 16 | 7 | `chee` | `sheey` |
| E 4 + N 12 | 16 | `kd` | `okdy` |

Celá věta by dala 64 slov.

**Co vysvětlí.** 1, 2, 3, 4 (součet dvou textů nemá skoro žádnou vazbu sousedů a nic se neopakuje), 5 zčásti (koncovka podle archu), 7.
**Co poruší.** Doklad pro tu dobu chybí. Rychlost: sčítání u každého písmene. Celý rukopis by nesl jen asi 38 tisíc písmen, šest tisíc slov. Hrozny častých slov a opakování slova ob jedno (2,6×) z klíče nevzniknou. Bohatý slovník jader (2 219) se do tabulky 23 jader nevejde; zbytek by musel být šum písaře.
**Čtení.** Jednoznačné, když čtenář zná modlitbu a ví, kde se začíná znovu.
**Rozhodující test.** (a) Shoda jader slov vzdálených o L míst pro L = 41–600, zvlášť s počítáním od začátku odstavce a od začátku stránky; potvrzení: ostrý vrchol na jedné délce a jejích násobcích. (b) Vzájemná informace mezi jádrem a pořadovým číslem slova od začátku odstavce (1–60), proti zamíchání odstavců; potvrzení: nad nulou i po vynechání prvního řádku. Vyvrácení: obojí ploché.

### 5. Zápis vlastností místo vět (Lull, stupně léčiv)

**Z čeho roste.** Lull, *Liber principiorum medicinae* (asi 1274–78) a *Ars compendiosa medicinae*: léčiva a jejich stupně se zapisují písmeny (A teplo, B sucho, C vlhko, D chlad a složené komory). *Tacuinum sanitatis* (Ibn Butlán, latinsky 13. století): každá věc je řádek tabulky s povahou, stupněm, užitkem, škodou. *Circa instans*: u každé byliny „teplá a suchá ve druhém stupni“. Za textem je latina scholastické farmacie, ale zapsaná jako komory, ne jako věty.

**Postup.** Písař nepíše větu, ale u každé věci nebo úkonu jedno slovo složené z přihrádek: `q` = úkon (bez `q` věc), gallows = teplé (bez = studené), lavička `ch` = suché (bez = vlhké), e-řada = stupeň, `d` = vařené nebo složené, koncovka = druh věci (kořen, list, voda, víno …, asi 16).

**Příklad.** Kosatec je v *Circa instans* teplý a suchý ve druhém stupni (z hlavy, neověřeno).

| část věty | obsah | přihrádky | slovo |
|---|---|---|---|
| Recipe radicem ireos | úkon; teplé, suché, 2. stupeň; kořen (`-ar`) | q·o·k·ch·ee·ar | `qokcheear` |
| et coque in aqua pluviali | vařené; studené, vlhké, 1. stupeň; voda (`-ol`) | o·e·d·ol | `oedol` |
| donec tertia pars consumatur | míra: třetina (`-s`), tři | eee·s | `eees` |

**Co vysvětlí.** 1 a 2 úplně (komory jsou z definice plná tabulka). 8: popisky jsou věci, ne úkony, proto bez `qo-`; stejné slovo u různých předmětů je stejná povaha. 4: žádné formule, protože „vezmi“ a „vař“ nejsou slova, ale přihrádky. 3 zčásti: povahy po sobě jdoucích přísad na sobě závisí málo.
**Co poruší.** `k`/`t` a `ch`/`sh` by musely být volné, to sedí; ale koncovka by se řídila věcí, ne archem (5), a šev (konec → začátek dalšího) by neměl vzniknout vůbec. Slovník by byl malý a bez dvou třetin jednorázových slov. Stránka herbáře by měla mít jedno převládající jádro (povahu své rostliny), a naměřeno je, že jednotkou je arch, ne stránka.
**Čtení.** Jednoznačné v tom, co nese (povaha, stupeň, druh), ale věc samu nepojmenuje; jméno dává obrázek.
**Rozhodující test.** Na herbářových stránkách změř soustředění třídy jádra (gallows ano/ne × `ch` ano/ne × délka e-řady) po stránkách proti zamíchání slov mezi stránkami téhož archu. Potvrzení: stránka má svou převládající třídu zřetelně nad úrovní archu a rozdělení délky e-řady má čtyři stupně s poměry stálými napříč oddíly. Vyvrácení: stránka se od archu neliší (to čekám).

### 6. Slabičná těsnopisná písmena

**Z čeho roste.** Slabičné tironské noty v italských notářských listinách 9.–11. století (Schiaparelli, studie o *tachigrafia sillabica*, 1910–1915). Tironská nota má hlavní znak a pomocný znak pro koncovku na pevném místě (Schmitz, *Commentarii notarum Tironianarum*, 1893). Jan z Tilbury (*Ars notaria*, asi 1174) navrhl nové těsnopisné písmo se skládanými znaky. Znaky `9`, `4o`, `-rum` v rukopise jsou tvarem běžné latinské zkratky s pevným místem ve slově.

**Postup.** Jedno slovo rukopisu = jedna slabika: gallows a lavička = náslovná souhláska, e-řada a `o`/`a` = samohláska, koncovka = závěr slabiky. Slabiky jednoho slova píše písař někdy dohromady, někdy zvlášť.

**Příklad** (vymyšlená tabulka: r → `l`, c → `k`, p → `ch`, d → `t`; e → `e`, i → `ee`, a → `a`; otevřená slabika `-y`, zavřená na m → `-aiin`, na s → `-s`):

| slabika | slovo |
|---|---|
| re | `ley` |
| ci | `keey` |
| pe | `chey` |
| ra | `lal` |
| di | `teey` |
| cem | `keaiin` |

**Co vysvětlí.** 1, 2 (čínština po slabikách je jediný text s touto stavbou a s 2,1 bitu na znak), 7 (hranice slov jsou hranice slabik a kolísají).
**Co poruší.** 3 a 4 naplno: slabiky po sobě mají vazbu 0,45–0,59 i nad seznamem (změřeno). Samotné je to mrtvé. Uvádím to jako písmo, které by mohlo ležet pod návrhem 1 nebo 4 místo slovní zkratky.
**Čtení.** Plné a jednoznačné.
**Rozhodující test.** [Útok „slabika na slovo“](../archiv/EXPERIMENTY_do_2026-10-29.md#utok-na-slabika-na-slovo) podle FAKTA L nemá sílu, tedy nic nevyloučil. Náhradní test: v jazyce je rozdělení délky slova ve slabikách stálé (1–4) a první slabika slova má jiné rozdělení než poslední. Změř, zda se slova rukopisu dají rozdělit do dvou tříd „začíná slovo / pokračuje slovo“ tak, aby se zisk mezi sousedy uvnitř skupin zvedl (skrytý dvoustavový model nad slovy, stavy bez nápovědy). Potvrzení: model najde stavy s délkou běhu kolem 2–3 a zisk uvnitř běhu roste. Vyvrácení: stavy odpovídají jen místu v řádku.

### 7. Slovo jako číslo do rejstříku

**Z čeho roste.** Nomenklátor Gabriela de Lavinde (1379): slova a jména mají vlastní znaky. Cisterciácké číslice (13.–15. století; King, *The Ciphers of the Monks*, 2001): jedno číslo je jeden znak složený ze čtyř přihrádek (jednotky, desítky, stovky, tisíce). Řecké a hebrejské číslice písmeny mají pro každý řád vlastní sadu znaků, tedy pevné místo znaku ve slově.

**Postup.** Každé slovo rukopisu je číslo zapsané po řádech: `q`, `o`, `l` jsou vyšší řády (ano/ne), gallows a lavička střední, e-řada počítá 0–3, koncovka je řád jednotek (16 hodnot). Číslo ukazuje do rejstříku slov.

**Příklad** (rejstřík vymyšlený: recipe 9, radix 141, ireos 318; koncovky 0–15 v pořadí `y dy ey al ar ol or aiin ain am s r l in ir m`; e-řada × 16; `k` = +64; `ch` = +128; `o` = +256):

| slovo | číslo | rozklad | zápis |
|---|---|---|---|
| Recipe | 9 | koncovka 9 | `am` |
| radicem | 141 = 128 + 13 | `ch` + koncovka 13 | `chin` |
| ireos | 318 = 256 + 48 + 14 | `o` + `eee` + koncovka 14 | `oeeeir` |

**Co vysvětlí.** 1 a 2 lépe než cokoli jiného: čísla jsou plná tabulka bez výjimek, znaky řádů mají pevné místo, mezera je nadbytečná. Naměřeno: [text z římských číslic](../archiv/EXPERIMENTY_do_2026-10-29.md#text-z-cisel-psanych-rimskymi-cislicemi) trefí 1,8–2,0 bitu na znak, 8–10 konců, nulový zisk slova a 9 bitů na slovo, tedy to, co žádný jazyk. Pevnost pozic, na které římské číslice padají, by písmo s vlastní sadou znaků pro každý řád mělo.
**Co poruší.** Rejstřík se z hlavy nosit nedá. 3 a 4: číslo slova je pořád to slovo, vazba zůstane. Šev a obliba koncovek po arších nevzniknou, pokud jednotky nejsou volné.
**Čtení.** Jednoznačné s rejstříkem, nemožné bez něj.
**Rozhodující test.** Zopakuj `numerals.py` s číslicemi po řádech s vlastní sadou znaků (řecký vzor) nad čísly, která nepočítají (např. čísla slov latinského textu v abecedním rejstříku). Potvrzení stavby: pevnost pozic ≥ 0,75 a ostatní shody zůstanou. Vyvrácení postupu jako celku: zisk slova nad textem zůstane ≥ 0,02 (to čekám).

## B. Jaký původní text by omezení 3–5 dělal přirozenými

1. **Kniha losů.** *Experimentarius* (připisovaný Bernardu Silvestrovi), *Prenostica Socratis Basilei*, *Liber Alfadhol*, pozdější italské *libri delle sorti*. Odpovědi jsou schválně rozházené, aby je tazatel nenašel bez losu. Bez pořadí jsou ale řádky, ne slova v nich. Test: zisk mezi sousedními slovy uvnitř řádku by zůstal, mezi řádky nula; v rukopise je nula všude, takže jen s návrhem 3 navrch.
2. **Tabulky stupňů zvěrokruhu.** Seznamy, kde každý z 360 stupňů má vlastnost z malé sady (mužský, ženský, světlý, temný, kouřový, prázdný, studna, zvyšující štěstí); pořadí působí náhodně. To je skutečný středověký text bez vazby sousedů. Test: slovník by měl 8–12 slov; v zodiaku počítej různá slova v prstencích po 30 popiscích. Proti: popisky zodiaku mají slovník bohatý.
3. **Přísady receptu.** Uvnitř receptu je pořadí přísad volné a jména se v sousedních receptech vracejí (hrozny, opakování ob jedno). Test: z latinského antidotáře vyjmi jen jména přísad, zapiš návrhem 3, pusť síto; srovnej zvlášť hrozny častých slov a ABA.
4. **Cisiojanus a jiné paměťové verše po slabikách.** Slova jsou úlomky jmen, věta není. Test: zařaď latinský, německý a český Cisiojanus do korpusu 503 textů a změř zisk slova.
5. **Litanie a seznamy jmen.** Změřeno na Liber Iuratus: nepodobá se (slova se neopakují). Odpadá.
6. **Glosář.** Změřeno 0,15. Hildegardin glosář (asi 1 000 jmen řazených od Boha po hmyz, s rodinami koncovek) má pořadí věcné, ne abecední; test: zařadit ho do korpusu, čekám hodnotu pod 0,15, ale ne nulu.
7. **Záznam losování** (geomantické figury, hody kostkou). Šestnáct figur odpovídá počtu šestnácti koncovek a proud je z definice bez paměti. Test: figury z náhodných teček jsou stejně časté a nemají barvu podle archu; koncovky ji mají. Odpadá, pokud koncovku nevolí ruka.
8. **Verš.** Reset na konci řádku, značka začátku a konce řádku a ozvěny (`tedy otedy tedy`) mluví pro řádek jako verš. Verš ale vazbu sousedů má. Test: korpus už verše obsahuje; vyber jen je a ověř, že žádný neklesne pod 0,02.

Žádný druh textu sám omezení 3 nesplní na úrovni 0,005 bez zkratkového zápisu, který z položky nechá jen dvě tři přihrádky.

## C. Co bylo vyloučeno příliš rychle

1. **Klíč.** Vyloučen je jen [klíč posouvaný po slovech](../archiv/EXPERIMENTY_do_2026-10-29.md#klic-ktery-se-posouva-s-kazdym-slovem) s periodou 2–40. Nezkoušeno: [klíč po řádcích zapsaný prvním písmenem řádku](../archiv/EXPERIMENTY_do_2026-10-29.md#klic-po-radcich-zapsany-prvnim-znakem-radku) (návrh 1), klíč po odstavcích, [běžící klíč](../archiv/EXPERIMENTY_do_2026-10-29.md#bezici-klic-z-textu-znameho-zpameti) delší než 40 (Pater noster má asi 49 slov a přes 250 písmen), klíč po arších. Barva archu je přitom přímý náznak, že nějaké nastavení se s archem mění.
2. **Nuly.** Zkoušeno do 50 %. Nezkoušeno: 80–95 % výplně s nosnými slovy poznatelnými podle tvaru (návrh 2).
3. **„Jakýkoli pevný předpis padá na opakovaných řadách slov.“** Platí pro jeden předpis na celý text. Při k předpisech střídaných po řádcích klesne počet opakování asi k-krát; pro k = 7–15 to dává rozsah, který Voynich má. Tvrzení potřebuje test po třídách řádků.
4. **Opakování dlouhých řetězců znaků.** F18 říká, že řetězce 16 znaků bez mezer se opakují jako v textech, a přičítá to malému slovníku. Jestli `gen_d` dává stejných 71–122 z 1000, je to pravda. Jestli dává méně, je v rukopise opakovaný obsah, který jen kolísavé mezery a volné koncovky schovaly před počítáním po slovech. To je levný a rozhodující test a v souborech, které jsem četl, jeho výsledek nevidím.
5. **Slovo jako jednotka.** [Mezera jde z 94–96 % vrátit z okolí](../archiv/EXPERIMENTY_do_2026-10-29.md#je-mezera-dana-okolnimi-znaky) a hranice kolísají. Zisk 0,005 je měřen na slovech oddělených mezerou. Zopakoval bych ho na jednotkách řezaných pravidlem (řez před každým gallows; řez před každým `ch`/`sh`/gallows, kterému nepředchází `o`/`l`/`q`). Vazba částí uvnitř slova je 0,36 bitu, v pásmu písmen jazyků; že ji celou dělá stavba slova, je závěr z porovnání s `gen_a`, který měl stavbu naladěnou podle Voynichu.
6. **Slabika na slovo.** Útok „nemá sílu“, takže nevyloučil nic.
7. **Homofony.** Vyloučena je náhodná volba. Volba podle švu a obliby archu není náhodná a je to právě to, co dělá `head_ciphers.py` s 16 z 21.

## Pořadí testů podle ceny

1. C4: opakování šestnáctiznakových řetězců v `gen_d` proti rukopisu.
2. Návrh 1: zisk slova, jádra a opakované čtveřice po třídách prvního glyfu řádku.
3. Návrh 2: proudy označených slov.
4. A0: sloučení `p→k`, `f→t` v prvním řádku odstavce.
5. Návrh 4: shody na vzdálenost 41–600 a vazba na pořadí slova v odstavci.
