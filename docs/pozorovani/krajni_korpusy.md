# Krajní korpusy, souvislý text a jazyky stejnou cestou

*5. 10. 2026. Námět RemoteFox: mezery jsou nejméně spolehlivá věc v přepisu, takže přidat krajní podoby textu (rozdělený co nejvíc; mezery vyhozené a nalezené znovu), měřit souvislý text zvlášť a všechno pustit znovu. Během práce přibyly tři věci: [čtvrtá recenze](recenze_2026-10-06_b.md) ukázala, že rozdělení „do konce“ nerozliší rukopis od šumu; RemoteFox chtěl do systému texty skutečných jazyků, slepené stejně jako rukopis; a chtěl srovnání jako funkci dvou textů. Skripty `scripts/corpus.py`, `scripts/metrics.py`, `scripts/archive/analysis/extreme_corpora.py`, `scripts/archive/analysis/found_spaces.py`; výpisy `data/extreme/`, `data/results/2026-10-05_found_spaces/found_spaces_run.txt`, `data/metrics/`.*

> !! **Pátá recenze (5. 10. 2026) tenhle dokument prošla. Body v „Krátce“ jsou podle ní opravené, rozbor níž je v původním znění.** ([recenze](recenze_2026-10-05_e.md); `docs/FAKTA.md` A46, A48, C12 až C15.) Stojí a je pevnější: slepení nedělá z jazyka rukopis. Jinak, než se tu psalo: čísla „klesne na 71 %“ a „řez vrátí 94 %“ říkají míň, než vypadají (první dělá hlavně losování při slévání, druhé platí jen pro slévání losem); návaznost 0,031 bitu po opatrném řezu z části vyrábí řez sám; „text beze slov“ z řetězu znaků píše z 84 % skutečná slova rukopisu; šest jazyků se švem ho nemá téhož druhu jako rukopis ([rozbor](sev_v_jazycich.md)); pásma pravítka pro A a B se překrývají; a z rozdílů A proti B při stejném rozvržení drží šev a délka slova, `qok` po `-y` ne.

## Krátce

- **Rozdělení „do konce“ není korpus.** Po něm má rukopis 44,8 % různých slov psaných jednou a text se znaky zamíchanými uvnitř slov 43,6 %; všech sedm měr slovníku leží u čtyř textů beze slov v rozsahu rukopisu. Stroje se proti němu neměřily. Zůstává jako vrstva a studie.
- **Rozdělení na samostatná slova korpusem je.** Dělí jen slovo, které je celé řetízkem slov psaných samostatně aspoň desetkrát. Podíl slov jednou v něm rukopis od textů beze slov odliší, ale těsně: rukopis 54 % (rozsah do 59 %), texty beze slov 63 až 81 %; rukopis vedený cestou stroje má 60 %, slova losovaná podle dvou znaků 63 %. Všech 822 běhů strojů je proti němu změřeno.
- **Mezery nalezené znovu korpusem nejsou.** Zvolený model na jazycích vrátí 83 % hranic, ale jen 48 % nalezených hranic je správně. Jako studie říká: písařovy mezery nejsou sekání na stejně dlouhé kusy (rukopis 68 % a 85 %, sekaný jazyk 30 % a 55 %), ale stejně dobře se najdou „mezery“ ve slovech losovaných znak po znaku (58 až 64 % a 96 až 98 %). Dobře nalezené mezery tedy neříkají, že jsou to slova jazyka. Jestli na ně stačí tuhý tvar slova, rozhodnuté není: slova řetězu jsou z 84 % skutečná slova rukopisu, takže stačit může slovník rukopisu bez pořadí (pátá recenze; odvozeno čtením, model mezer nepouštěla).
- **Šev a délku slova rozvržení stránky nedělá.** Při stejné délce se řádky A s kresbou a bez kresby liší v 5 mírách z 38. Srovnání A bez kresby se souvislým B (šev 0,149 proti 0,246 bitu, délka slova 3,76 proti 4,42) ale srovnává zároveň oddíl: souvislý vzorek B je z lázní a receptů. Na herbáři obou podob (po 3 406 slovech, přepočet recenze) je šev 0,147 proti 0,217 a délka slova 3,76 proti 4,21. `qok` po `-y` (29 proti 35 %, ne 70 %) a koncovka → další jádro (0,028 proti 0,013) jsou rozdíl oddílů, ne podob (A48).
- **Kotouče a seznamy blíž nejsou.** V podobě „na samostatná slova“ mají kotouče M7 11 % různých slov psaných jednou, list S1 32 %, S5a 44 %, rukopis 54 %; v rozsahu jsou čtyři stroje ze 73 (obě podoby Naibbe, list S8 a jeho kontrola se zamíchanými slovy). Když se text stroje slepí zvykem rukopisu, má slov jednou víc než rukopis každý stroj, i kontrola ze zamíchaných písmen; to srovnání tedy nerozlišuje nic.
- **Slepení nedělá z jazyka rukopis.** Jazyk má v rozsahu rukopisu 7 měr z 36 (medián 83 textů), slepený 4, slepený a znovu rozdělený 2; žádný z 83 slepených textů se nedostal do rozsahu návaznosti rukopisu (nejníž 0,008 proti horní mezi 0,007; sanskrtský verš, jedno semínko). Recenze to potvrdila i pro pravidlo, které domněnka čeká: nejčastější pomocná slova slitá vždy nechají návaznost na 0,11 až 0,37 bitu (šest textů), dvojice s největší vazbou slité vždy nejníž na 0,018; hebrejština, arabština a syrština slévají pravopisem a mají 0,16 až 0,58 (C12). Návaznost 0,031 bitu, kterou má rukopis po opatrném řezu, z části vyrábí řez sám: text se zamíchanými znaky má 0,022 až 0,027 (C13).
- **Jazyky A a B jsou si aspoň tak blízko jako běžná dvojice děl v jedné řeči; víc pravítko neřekne:** 24 a 25 měr z 36. Šest dvojic tohoto dokumentu (dvě latinská díla 25 a 23, dvě italská 18 a 20, příbuzné jazyky 13 až 21, nepříbuzné 8 až 12) recenze doplnila devatenácti dalšími a pásma se překryla: tatáž řeč 14 až 31, příbuzné 13 až 25, vzdálené a nepříbuzné 8 až 20; hebrejština proti arabštině 23 a 25, stejně jako A proti B (C15).

## Co se během práce změnilo v plánu

1. Rozdělení do konce mělo být korpusem, proti kterému se změří všechny stroje. Recenze ukázala, že jeho 41 až 42 % dá i šum. Kontrolu jsem zopakovala uvnitř systému všemi 36 mírami (níž); vrstva zůstala, do korpusů měření nepatří a stroje proti ní neběžely.
2. Stejnou kontrolou musely projít i opatrnější podoba a mezery nalezené znovu.
3. Místo „stroje po řezu do konce“ jsem slova psaná jednou u strojů měřila tak, že text stroje slepím zvykem rukopisu a čtu ho v podobách, které kontrolu mají.
4. Přibyly jazyky jako zdroj textu a srovnání dvou zdrojů oběma směry.
5. Vyloučení šifer se přepočítala jen na podobě „na samostatná slova“, ne na rozdělení do konce.

## Řádek přerušený kresbou

Tabulka slov má čtyři nové sloupce: jestli řádek přerušuje kresba, kolikátý kus psaní v řádku to je, místo slova v kusu a délka kusu. Starých 26 sloupců je bajt po bajtu stejných.

- Za přerušení se bere `<->` (746krát v textu odstavců) i `<~>` (6krát). Přerušených je 616 řádků z 4 130.
- První slovo za kresbou začíná na `d`, `y`, `s` ve 41,6 %, první slovo řádku 48,3 %, slovo uvnitř týchž řádků 15,6 % (po glyfech, `sh` není `s`, začátky odstavců podle příznaku korpusu). Recenze má jinou cestou 41,5 / 48,5 / 15,7 %.
- Značka někdy dělí jedno slovo: f34r.9 `qod<->ar<->ch…` se čte jako tři slova ve třech kusech. Kusů o jednom slově je 193.

Tři nové vzorky v tabulkách: **B souvislý** (řádky bez kresby v receptech, na stránkách s textem a v lázních; 18 490 slov očištěného textu), **A nepřerušené** (7 627) a **A přerušené** (3 358). Řádek zůstává řádkem, vzorek je výběr řádků.

### Dělá rozdíl A a B rozvržení stránky?

Všech pět vzorků zkrácených na 3 358 slov, očištěný text. „Věc rozvržení“ je míra, u které se A přerušené liší od A nepřerušeného víc než A nepřerušené od souvislého B.

| míra | A nepřerušené | A přerušené | B souvislý |
|---|---|---|---|
| šev | 0,149 bitu | 0,124 | 0,246 |
| šev přes konec řádku | 12 mbit | 74 | 18 |
| délka slova | 3,76 | 3,84 | 4,42 |
| `qok` po `-y` | 29 % | 27 % | 70 % |
| koncovka → další jádro | 0,018 bitu | 0,021 | 0,125 |
| z různých slov jednou | 68 % | 68 % | 66 % |
| bity na znak | 2,05 | 2,10 | 1,71 |

- Věc rozvržení je 5 měr z 38: šev přes konec řádku, návaznost slov, obliba koncovek, slova vázaná na úsek, slovo jednou na začátku řádku. Ostatní rozdíly mezi A a B zůstávají, i když se vezme jen souvislý text.
- Šev přes konec řádku v přerušených řádcích (74 mbit proti 12) stojí za pozornost, ale vzorek má 3 358 slov a rozsah té míry je ±30.
- Meze: vzorky jsou krátké; přerušený řádek se měří jako jeden řádek, ne jako dva kusy psaní.

### Co se stane, když se rozsah vezme jen ze souvislého B

Skoro nic. Celé B má v rozsahu ze souvislého B 35 až 36 měr z 36, souvislé B v rozsahu B 34 až 35. Jazyk A proti rozsahu ze souvislého B: 23 / 23 / 18 / 15 / 19 měr v pěti podobách, proti rozsahu B 24 / 23 / 18 / 17 / 20. U strojů se počet mění nejvýš o pár měr (návod pro písaře 25 / 25 / 29 / 30 / 24 proti 25 / 22 / 29 / 29 / 25).

## Nové podoby textu

Řádek f111r.10 (ruka 3) ve všech podobách:

| podoba | text |
|---|---|
| jak je psán | `ykeedaiin shekain shedy qokear ochey reeey qokeey olaiiin chedy lkeeody oraiin oty` |
| očištěný | `ykeedaiin shekain shedy qokear ochey reeey qokeey olaiiin chedy lkeeody oraiin oty` |
| opatrně rozdělený | `y keed aiin shek ain shedy qokear ochey r eeey qokeey ol aiiin chedy l keeody or aiin oty` |
| volně rozdělený | `ykeed aiin she kain shedy qokear ochey r eeey qokeey ol aiiin chedy l keeody or aiin oty` |
| na samostatná slova | `ykeedaiin shekain shedy qokear ochey reeey qokeey olaiiin chedy l keeody oraiin oty` |
| do konce (jen studie) | `ykee daiin she kain shedy qokear ochey r eeey qokeey ol aiiin chedy l keeody or aiin oty` |

Jak se dělí, kolik slov a jaké mají kontroly, je v [korpusech](../distributed/korpusy/korpusy.md).

### Kontrola: pozná míra rukopis od textu beze slov?

Čtyři texty z jazyka B (řádky a počty slov v nich zůstávají): znaky zamíchané uvnitř každého slova; znaky rozdané přes celý text; slova losovaná znak po znaku podle jednoho a podle dvou předchozích znaků. Každý dvakrát, každý prošel vrstvami podoby stejně jako stroj. Míra v podobě platí, když žádný z nich neleží v rozsahu B.

Podíl různých slov psaných jednou (prvních 9 000 slov):

| podoba | rukopis B | rozsah B | zamíchané ve slovech | rozdané přes text | podle jednoho znaku | podle dvou znaků |
|---|---|---|---|---|---|---|
| očištěný | 65,3 % | 62,1 až 69,8 % | 80,5 % | 90,8 % | 78,1 % | **69,2 %** |
| do konce | 44,8 % | 41,2 až 47,0 % | **43,6 %** | **45,5 %** | **44,8 %** | **42,5 %** |

Tučně jsou texty beze slov, které leží v rozsahu rukopisu. Po řezu do konce jsou tam všechny, a stejně tak u počtu různých slov, entropie slov, podílu slov jednou ze všech slov a pokrytí deseti nejčastějšími slovy (tam tři ze čtyř).

Kolik měr z 36 v které podobě platí:

| podoba | proti všem čtyřem textům | jen proti znakům zamíchaným ve slovech | kolik měr mají texty beze slov v rozsahu B |
|---|---|---|---|
| jak je psán | 11 | 24 | 12 / 8 / 15 / 19 |
| očištěný | 11 | 25 | 11 / 9 / 15 / 22 |
| opatrně rozdělený | 14 | 29 | 7 / 5 / 13 / 19 |
| volně rozdělený | 16 | 32 | 4 / 5 / 13 / 19 |
| na samostatná slova | 14 | 27 | 9 / 9 / 16 / 21 |
| do konce | 10 | 22 | 14 / 8 / 20 / 23 |

- **Co platí ve všech podobách** (vlastnost textu): šev uvnitř řádku ve třech mírách, `qok` po `-y`, `ok` po `-n`, obliba koncovek, arch → zadní kus.
- **Co platí jen někde** (vlastnost mezer nebo řezu): podíl slov jednou platí po opatrném a volném řezu a po řezu na samostatná slova; v psaném a očištěném textu ho dá i text losovaný podle dvou znaků; po řezu do konce ho dá cokoli. Návaznost slov platí až po řezu.
- **Nová věc mimo zadání:** slova losovaná podle dvou předchozích znaků mají v rozsahu rukopisu 19 až 23 měr z 36, tedy tolik co jiná část rukopisu a víc než kterýkoli stroj kromě návodu pro písaře. Škála „kolik měr sedí“ sama o sobě nepozná text bez obsahu a bez pořadí; rozhoduje, které míry to jsou.
- Řez do konce si šev zčásti vyrábí: text se zamíchanými znaky má po něm šev 0,21 bitu (rukopis 0,41).
- Podmínku jsem si stanovila předem jako „podoba si udrží dvě třetiny měr platných v očištěném textu“; tu splní všechny podoby, i řez do konce (9 z 11). Vyřadila jsem ho přesto, protože ztrácí právě ty míry, kvůli kterým vznikl (slovník), a žádnou nepřidává. Je to rozhodnutí po měření, ne podle předem daného prahu.

### Totéž na jazycích

Obdoba řezu do konce na 56 textech latinkou (vzorec = jedna slabika). Podíl slov jednou klesne z 56,8 % na 41,0 % (medián), i když v nich žádné slovo jednou z mezer nevzniklo; to potvrzuje recenzi. Rozdíl proti rukopisu: u jazyků řez pořád odliší text od jeho zamíchaných písmen (41 % proti 81 %, různých kusů 1 574 proti 6 679). U rukopisu ne. Vzorec voynichového slova pustí i zamíchané znaky, slabika jazyka ne.

## Mezery vyhozené a nalezené znovu

**Metoda,** jedna a zvolená před pohledem na rukopis: řádek je řetěz slov losovaných nezávisle; šance slova je (kolikrát už stálo + 20 × šance, že se vyhláskuje nově) / (počet slov + 20); nové slovo se hláskuje znak po znaku a po každém znaku skončí s šancí 0,5. Hodnoty 20 a 0,5 jsou z práce Goldwater, Griffiths a Johnson (2009), neladila jsem je. Konce řádků jsou dané. Počítá se jen uvnitř řádků: přesnost je podíl nalezených hranic, které jsou mezerami; úplnost podíl mezer, které se našly.

**Kontrola na jazycích** (76 textů, jeden z každé skupiny, 10 000 slov, řádky dlouhé jako v rukopisu):

| text | přesnost | úplnost | hranic na jednu mezeru |
|---|---|---|---|
| jazyk, jak je | 0,48 (0,32 až 0,61) | 0,83 (0,71 až 0,92) | 1,73 |
| tentýž se slovy zamíchanými | 0,51 | 0,95 | 1,87 |
| tentýž se znaky zamíchanými ve slovech | 0,25 | 0,83 | 3,35 |
| tentýž posekaný asi po 4,7 znaku (63 textů latinkou) | 0,30 | 0,55 | 1,85 |
| hranice náhodně | 0,20 | | |

Předpověď před během byla přesnost 0,8 až 0,95 a úplnost 0,5 až 0,7. Nevyšla: model slova řeže na kusy (1,7 hranice na mezeru). Práh pro korpus (obojí aspoň 0,85, jako opatrný řez) nesplnil, takže **mezery nalezené znovu korpusem nejsou** a stroje ani jazyky se v té podobě neměřily.

**Rukopis** (text odstavců, očištěný):

| text | přesnost | úplnost | hranic na mezeru |
|---|---|---|---|
| jazyk B, celý | 0,68 | 0,85 | 1,25 |
| jazyk B, prvních 10 000 slov | 0,68 | 0,88 | 1,29 |
| jazyk A, celý | 0,61 | 0,86 | 1,42 |
| B se slovy zamíchanými | 0,66 | 0,98 | 1,48 |
| B se znaky zamíchanými ve slovech | 0,34 | 0,79 | 2,33 |
| slova losovaná podle jednoho znaku | 0,58 | 0,96 | 1,65 |
| slova losovaná podle dvou znaků | 0,64 | 0,98 | 1,53 |
| B proti mezerám volného řezu / řezu do konce | 0,79 / 0,82 | 0,77 / 0,77 | |

- **Mezery nejsou sekání na stejně dlouhé kusy.** Sekaný jazyk má 0,30 a 0,55; rukopis 0,68 a 0,85. Písařovy mezery stojí tam, kde je najde i model, který o písmu nic neví, a přesněji než u 75 ze 76 jazyků (víc má jen čínština psaná latinkou po slabikách, 0,74).
- **Neříká to ale, že jsou to slova jazyka.** Slova losovaná znak po znaku, která žádným slovníkem nejsou, mají mezery nalezené skoro stejně dobře. Tuhý tvar slova stačí.
- **Kde se rozcházejí.** Model rozdělí 31,5 % psaných slov: slovo psané jednou v 98,5 % (se sedmi a více znaky 823 z 824), slovo mimo vzorec v 68 %, slovo vzorce v 18 %, poslední slovo řádku ve 46 %, slovo uvnitř řádku ve 29 %. Z hranic, které udělal uvnitř psaných slov, leží 45 % tam, kde dělí i řez do konce.
- **Které mezery nenajde.** Celkem najde 84,5 %. Mezeru, kterou přepis značí jako nejistou, v 62 %, jistou v 86 %; mezeru u slova o jednom nebo dvou znacích v 73 %. Nejčastěji slepí `or`+`ain`, `chedy`+`qokedy`, `ol`+`chedy`.
- Slovník po nalezených hranicích (504 různých slov v 20 000, 3 % jednou) je vlastnost modelu, ne textu: model nové slovo skoro nepřipustí.

## Tři reference škály v každé podobě

Kolik měr z 36 má kus rukopisu v rozsahu z jiného kusu:

| co proti čemu | jak je psán | očištěný | opatrně | volně | na samostatná slova | do konce (studie) |
|---|---|---|---|---|---|---|
| liché stránky B proti rozsahu B z tabulky | 36 | 36 | 36 | 36 | 34 | 35 |
| liché proti sudým, sudé proti lichým | 35, 35 | 34, 32 | 34, 33 | 30, 34 | 33, 34 | 31, 30 |
| půlky B proti sobě | 23, 26 | 25, 28 | 26, 21 | 25, 21 | 21, 23 | 26, 22 |
| jazyk A proti B | 24 | 23 | 18 | 17 | 20 | 19 |

V nové podobě nemá stejnorodý vzorek 36 z 36, ale 34. Staré čtyři podoby vyšly do čísla stejně jako před přestavbou.

## Stroje

822 uložených běhů se nepočítalo znovu; ke každému se dopočítala jen nová podoba (89 minut ve dvou procesech). Texty strojů leží v `data/metrics/texts/` (37 MB, mimo git). Před tím ověření: první text každého stroje napsaný znovu a změřený ve starých podobách dal u všech ověřených strojů každé číslo stejné jako uložené.

Měr v rozsahu B z 36 (v závorce v rozsahu ze souvislého B), mediány přes texty stroje:

| stroj | jak je psán | očištěný | opatrně | volně | na samostatná slova |
|---|---|---|---|---|---|
| návod pro písaře | 25 (25) | 25 (22) | 29 (29) | 30 (29) | 24 (25) |
| Naibbe | 19 (19) | 18 (13) | 16 (15) | 17 (17) | 18 (14) |
| S5a, velký list s přívěskem | 17 (14) | 19 (15) | 14 (12) | 15 (14) | 20 (19) |
| S1, list se seznamem | 15 (10) | 15 (14) | 15 (12) | 14 (14) | 16 (16) |
| P4, samosrovnávací | 19 (17) | 16 (16) | 21 (21) | 23 (21) | 18 (18) |
| M7 A, dva kotouče | 10 (9) | 9 (11) | 8 (11) | 6 (11) | 8 (8) |
| obvyklý stroj (medián 73) | 10 | 10 | 10 | 11 | 11 |
| kontrola: zamíchaná písmena | 9 | 11 | 16 | 17 | 14 |
| kotouče a tabulky (26 strojů), medián | 10 | 9 | 9 | 12,5 | 10,5 |
| listy S (9 strojů), medián | 15 | 15 | 13 | 13 | 16 |

Na čem padají v nové podobě: skoro všechny na švu (vazba přes mezeru, šev uvnitř řádku), na `qok` po `-y` a `ok` po `-n`, na oblibě koncovek, na podílu slov jednou a na slově ob jedno. Návod pro písaře šev a oblibu má; padá na slovech jednou, na návaznosti jader, na slovech vázaných na úsek a na slově ob jedno. Úplné seznamy jsou ve [výsledcích strojů](../distributed/korpusy/vysledky_stroju.md).

### Slova psaná jednou: stroj proti rukopisu

Podíl z různých slov v prvních 9 000 slovech; hvězdička = v rozsahu B té podoby.

| | jak je psán | očištěný | opatrně | volně | na samostatná slova |
|---|---|---|---|---|---|
| rukopis B | 65,8 % | 65,3 % | 61,3 % | 54,0 % | 53,6 % |
| rozsah B | 62,5 až 69,5 | 62,1 až 69,8 | 58,3 až 65,0 | 51,2 až 56,7 | 50,8 až 59,3 |
| návod pro písaře | 53,6 | 52,2 | 51,1 | 45,3 | 46,2 |
| Naibbe | 53,4 | 53,4 | 49,3 | 44,8 | 54,1* |
| S5a | 48,1 | 47,2 | 45,5 | 32,5 | 43,7 |
| S1 | 38,7 | 35,7 | 33,9 | 27,5 | 32,5 |
| P4 samosrovnávací | 52,5 | 52,6 | 48,9 | 44,9 | 43,7 |
| M7 A | 10,6 | 10,6 | 10,6 | 10,6 | 10,6 |
| medián všech strojů | 36,2 | 33,2 | 32,0 | 24,2 | 28,3 |
| strojů v rozsahu | 1 ze 73 | 2 | 1 | 0 | 4 |

Počet různých slov má v rozsahu 24 až 34 strojů ze 73; chybí právě slova psaná jednou. V žádné podobě s vlastní kontrolou se kotouče ani listy rukopisu nepřiblížily.

### Totéž, když se text stroje slepí zvykem rukopisu

Text stroje se slepí tak, že mezera za slovem vypadne stejně často, jako ji rukopis vynechává za tímtéž slovem (opatrné čtení: 19 % mezer). Tím se stroji přidává pravidlo odečtené z rukopisu.

| | jak ho stroj napsal | slepený, čtený jak je psán | slepený a opatrně rozdělený |
|---|---|---|---|
| rukopis B | 65,8 % (1 732 různých) | | 61,3 % (941) |
| M7 A | 10,6 % (515) | 69,5 % (1 704) | 57,1 % (1 100) |
| S1 | 38,7 % (1 259) | 68,0 % (2 311) | 59,9 % (1 327) |
| S5a | 48,1 % (1 672) | 70,3 % (2 706) | 63,3 % (1 710) |
| Naibbe | 53,4 % (2 222) | 71,5 % (3 118) | 65,8 % (1 920) |
| návod pro písaře | 53,6 % (1 436) | 71,4 % (2 217) | 66,1 % (1 199) |
| kontrola: zamíchaná písmena | 3,0 % (297) | 76,6 % (1 508) | 64,7 % (763) |

Po slepení má podíl slov jednou jako rukopis nebo vyšší všech 73 strojů, i kontrola, která píše 297 různých slov. Míra tedy po slepení nerozlišuje vůbec: slepování samo vyrobí tolik jedinečných dvojic, že na zásobě nezáleží. Potvrzuje to užší větu recenze: podíl slov jednou v psaném textu nevylučuje stroj, který psaná slova skládá z dílů. Proti stroji, který píše celá slova a nic neslévá, platí dál. Opatrný řez u stroje slepence nevrátí (řeže podle kusů rukopisu), takže třetí sloupec není „stroj bez slepenců“.

## Jazyky stejnou cestou

Největší text každé z 83 jazykových skupin, prvních 20 000 slov, ve třech podobách ([popis](../distributed/korpusy/jazyky.md)). Zbylých asi 590 textů se nestihlo.

Měr z 36 v rozsahu rukopisu (B):

| | jak je | slepený | slepený a znovu rozdělený (70 textů latinkou) |
|---|---|---|---|
| jazyk, medián | 7 | 4 | 2 |
| devět textů z deseti | 2 až 11 | 1 až 11 | 0 až 6 |
| nejvíc | 13 (raná nová němčina) | 12 | 10 |
| slepeno druhým pravidlem | | 4 | 2 |
| tentýž text se slovy zamíchanými | 9 | 5 | 6 |
| tentýž se znaky zamíchanými ve slovech | 6 | 5 | 4 |

Pro srovnání: jiná část rukopisu 21 až 28, jazyk A 17 až 24, návod pro písaře 25, obvyklý stroj 10. **Jazyk je od rukopisu dál než obvyklý stroj a slepením se ještě vzdálí.** Jazyk se zamíchanými slovy je rukopisu o dvě míry blíž než jazyk sám.

Míra po míře (mediány 83 textů; opatrný řez B v závorce):

| míra | rukopis B | jazyk, jak je | slepený | slepený a rozdělený | slova zamíchaná: jak je / slepený / rozdělený |
|---|---|---|---|---|---|
| návaznost slov (bity) | 0,005 (0,031) | 0,302 | 0,206 | 0,288 | 0 / 0 / 0,002 |
| různých slov v 9 000 | 1 732 (941) | 2 303 | 3 304 | 2 336 | 2 429 / 3 596 / 2 540 |
| z nich jednou | 65,8 % (61,3 %) | 63,0 % | 71,6 % | 67,1 % | 64 / 74 / 69 % |
| délka slova | 4,50 (3,71) | 4,54 | 5,34 | 4,59 | |
| rozptyl délky | 1,58 (1,63) | 2,47 | 2,72 | 2,73 | |
| šev (bity) | 0,245 (0,352) | 0,077 | 0,067 | 0,079 | 0,000 / 0,000 / 0,009 |
| deset nejčastějších slov | 23,4 % (33,9 %) | 22,4 % | 15,6 % | 23,8 % | |
| entropie slov | 8,91 (7,50) | 9,35 | 10,45 | 9,13 | |

### Pokus 1: začne slepený jazyk vypadat jako rukopis?

Ne. Slepení vynechá 16 % mezer (rukopis podle opatrného čtení 17 %).

- **Návaznost slov** klesne na 71 % (z 0,30 na 0,21 bitu). Nejnižší slepený text má 0,008, horní okraj rozsahu rukopisu je 0,007; je to sanskrtský lékařský text ve verších, který má málo už neslepený (0,012). Druhý nejnižší neslepený jazyk má 0,075. Vazba „krátké slovo → další slovo“ se slepením schová dovnitř slova jen zčásti.
- **Slovník** naroste (2 303 → 3 304 různých slov) a podíl slov jednou stoupne z 63 na 72 %. Rukopis má slovník menší než neslepený jazyk; slepení jazyk od rukopisu vzdaluje.
- **Délka slova a její rozptyl** narostou (4,5 → 5,3; 2,5 → 2,7); rukopis má rozptyl 1,6. Úzkou délku slova slepení nevyrobí, naopak.
- **Šev** se nezmění (0,077 → 0,067); rukopis 0,245.
- **Deset nejčastějších slov** pokryje míň textu (22 → 16 %), rukopis 23 %.

Druhé pravidlo slepování (podle pořadí častých krátkých slov) dává totéž na dvě platné číslice. Odpověď na pravidle nevisí.

### Pokus 2: vrátí řez jazyku, co slepení vzalo?

Skoro všechno, i když vrátí jen 58 % vynechaných mezer (druhé pravidlo 50 %; 5 % neslepených slov rozdělí). Na rukopisu samém vracel opatrný řez 85 až 90 %.

- **Návaznost slov** se vrátí na 94 % původní hodnoty (0,29 z 0,30). Do rozsahu opatrně rozděleného rukopisu (nejvýš 0,044) se dostal jeden text ze 70, zase ten sanskrtský.
- **Jazyk se zamíchanými slovy** má po slepení a řezu návaznost 0,002 bitu. Řez tedy v textu bez pořadí návaznost nevyrábí.
- Věta projektu „po řezu je vazba mezi plnými slovy pořád skoro nula“ tímhle obstála: jazyk, kterému řez vrátí míň hranic než rukopisu, má návaznost zpátky. Rukopis po opatrném řezu má 0,031 bitu, jazyk 0,29, tedy desetkrát víc.
- Mez: 0,031 bitu rukopisu po řezu je víc než 0,002, které řez udělá v jazyce bez pořadí. Jestli je to vazba krátkého kusu na slovo za ním, kterou řez odkryl, nebo něco, co vyrábí vzorec slova, tenhle pokus neřekne; jazyk se řeže podle slabiky, rukopis podle vzorce.
- **Sám proti sobě:** slepený a rozdělený jazyk má v rozsahu neslepeného sebe 22 až 31 měr z 36 (deset textů latinkou). Slepení a řez tedy pokazí pět až čtrnáct měr i tam, kde odpověď známe.

### Která tvrzení „tohle žádný jazyk nemá“ obstála

Proti čemu: 83 textů (jeden z každé skupiny), rozsah B.

| tvrzení | jak je | slepený | slepený a rozdělený |
|---|---|---|---|
| slova na sebe nenavazují | 0 textů z 83 v rozsahu | 0 z 83 | 1 ze 70 |
| šev | 6 z 83 v rozsahu | 3 z 83 | 1 ze 70 |
| úzká délka slova (rozptyl) | 6 z 83 | 1 z 83 | 3 ze 70 |
| podíl slov psaných jednou | 27 z 83 | 24 z 83 | 16 ze 70 |
| slovo jednou stojí na začátku řádku | 0 z 83 | 0 z 83 | 2 ze 70 |
| bity na znak | 0 z 83 | 0 z 83 | 0 ze 70 |
| obliba koncovek po blocích | 0 z 83 | 0 z 83 | 0 ze 70 |

- **Drží všude:** slova nenavazují; bity na znak; obliba koncovek (ta je ale šitá na znaky rukopisu a na latince říká málo).
- **Nedrží jako „žádný jazyk“:** šev jako číslo. V rozsahu B ho má šest textů: amharština, ge'ez, maltština, sardinština, tagalog, velština. „Žádný jazyk nemá tak silný šev“ tedy neplatí; platí, že ho nemá většina (medián 0,077 proti 0,245).
- **Úzkou délku slova** má šest textů (amharština, hebrejština, židovská arabština, perština, syrština, vietnamština), vesměs písma bez samohlásek nebo slabičný zápis.
- **Podíl slov psaných jednou** má jako rukopis třetina jazyků; to nikdy nebylo „žádný jazyk“, ale teď je to změřené stejnou cestou.
- **Nejnižší návaznost** mezi neslepenými jazyky je 0,012 bitu (sanskrt), ne 0,020, jak stojí v přehledech; ty měřily jinou sadu textů (503) jinou délkou vzorku.
- Slovo jednou na začátku řádku jazyk mít nemůže: jeho řádky jsou tu umělé.

## Srovnání oběma směry

`metrics.similar(reference, text, podoba)`: kolik měr textu leží v rozsahu reference. Jak je psán, 36 měr:

| text | v rozsahu B | v rozsahu A | B v jeho rozsahu | A v jeho rozsahu |
|---|---|---|---|---|
| A | 24 | | 25 | |
| ruka 1 | 24 | 36 | 21 | 35 |
| ruka 2 | 36 | 24 | 30 | 20 |
| ruka 3 | 35 | 24 | 29 | 22 |
| návod pro písaře | 26 | 15 | 20 | 10 |
| S5a | 17 | 18 | 15 | 13 |
| Naibbe | 16 | 18 | 8 | 10 |
| S1 | 14 | 18 | 10 | 11 |
| M7 A | 11 | 9 | 10 | 7 |
| latina (dva texty) | 7, 7 | 7, 9 | 6, 7 | 9, 8 |
| italština (dva texty) | 9, 8 | 9, 7 | 7, 4 | 8, 3 |
| raná nová němčina | 13 | 11 | 8 | 7 |
| stará čeština | 9 | 9 | 5 | 10 |
| hebrejština | 6 | 10 | 6 | 10 |
| arabština | 5 | 9 | 5 | 6 |

- Stroje jsou tu po jednom textu (první text stroje), proto se čísla o něco liší od mediánů výš.
- **Nejbližší sousedé rukopisu mimo rukopis:** jazyku B návod pro písaře (26 a 20), pak S5a; jazyku A stroje S5a, S1 a Naibbe (18) a z jazyků okcitánština (A v jejím rozsahu 12). Žádný jazyk není B blíž než 13.
- Po opatrném řezu (jazyky slepené a rozdělené): návod pro písaře 28 a 28, jazyky 0 až 5.
- Stroje S1, S5a a Naibbe jsou blíž jazyku A než B, ačkoli jejich tabulky jsou odečtené z B.
- Tabulka je ve výpisu `data/metrics/compare_run.txt`.

Pravítko mezi skutečnými texty a co z něj plyne pro A a B je ve [srovnání](../distributed/korpusy/srovnani.md#pravitko-mezi-jazyky): A a B mají 24 a 25, dvě díla v téže řeči 18 až 25, příbuzné jazyky 13 až 21, nepříbuzné 8 až 12. A a B se tedy liší jako dva texty v jedné řeči od dvou autorů o dvou věcech, ne jako dva jazyky. Šest dvojic a míry šité na rukopis jsou slabé pravítko; víc z něj nečtu.

## Vyloučení šifer v nové podobě

Tři ze čtyř tříd z [vyloučení po řezu](vylouceni_po_rezu.md) jsem pustila na podobě „na samostatná slova“ (`scripts/archive/analysis/recheck_exclusions.py --forms standing`, výpisy `data/results/2026-10-04_recheck/*_standing.txt`). Staré skripty opravdu četly rozdělený text: v podobě B vidí 26 109 slov místo 23 188. Žádný z nich si výsledky neukládá. Rozdělení do konce se neměřilo, korpusem není.

| třída | míra | jak je psán | opatrně | na samostatná slova | kontrola |
|---|---|---|---|---|---|
| přeskládání slov | vazba slov vedle sebe / pod sebou (tisíciny bitu), B | 178 / 20 | 372 / 40 | 275 / 30 | latina v řádcích 207 / 4, po sloupcích 8 / 166 |
| přeskládání slov | vazba v řádku na vzdálenost 1 / 2 / 3 / 4, B | 138 / 23 / 10 / −1 | 283 / 38 / 3 / −3 | 204 / 23 / 2 / −9 | tentýž text zamíchaný v řádku 8 až 17 |
| přeskládání sloupců | slovo nad → slovo pod, všechny posuny | −0,009 až 0,008 | −0,015 až 0,012 | −0,014 až 0,015 | texty po sloupcích nejméně 0,068 |
| výplň | skoro jisté znaky | 9,6 % | 9,6 % | 9,6 % | jazyky 0 až 3 % |
| klíč po stránkách | strany obliby uvnitř ruky, přesunuto koncovek | 0 / 0 / 0 | 2 / 5 / 2 | 0 až 2 ve výpisu | zasazené pootočení osmi koncovek: z nad +400 |

- **Všechna tři vyloučení drží i v téhle podobě,** stejnou vahou jako po opatrném řezu. Slova navazují vedle sebe, pod sebou ne; podíl skoro jistých znaků se řezem nemění; zasazený klíč test vidí a rukopis ho nemá.
- Čísla leží mezi psaným textem a opatrným řezem, jak má být: tahle podoba řeže míň.
- **Hesla ve zkratce** jsem nepřeměřila (asi 500 zápisů šifry navíc). Už po opatrném řezu ten test na celém rozděleném textu sílu neměl.
- Řádky „zamíchaný v řádku“ ve výpisu `line_order.txt` vyšly u starých podob jinak než minule (jeden generátor náhody pro celý výpis, přibyla podoba); skutečné řádky jsou stejné.

## Co je slabé nebo nedodělané

- **Jazyky:** změřen jeden text na skupinu (83), ne všech asi 670; nulové podoby u 147 ze 166 textů.
- **Ověření uložených běhů** je jen na jednom textu stroje: všech 73 strojů (první text každého) napsáno znovu a změřeno; každé číslo vyšlo stejně jako uložené (`data/metrics/verify_run.txt`). Ostatní texty strojů (749 běhů) ověřené nejsou.
- **Srovnání se starým počtem:** funkce `similar` dá u 814 z 822 uložených běhů stejný seznam měr jako starý výpočet; osm se liší, nejspíš zaokrouhlením tabulky na čtyři číslice. Neověřeno po jednom.
- **Kontrola `earn`:** dva texty od každé kontroly; třetí platné místo neberu vážně. Míra na hraně rozsahu může při jiném semínku přepadnout.
- **Hledání mezer:** jeden model, jedno nastavení. Jiný model by na jazycích mohl vyjít líp a korpus by pak šel přidat; tenhle ne.
- **Slepování jazyka podle délky slova** je náhrada: rukopis slévá podle toho, který kus to je, a jazyk takové kusy nemá.
- **Řez jazyka** používá slabiku místo vzorce a vrací 58 % hranic proti 85 až 90 % u rukopisu; pokusy 1 a 2 jsou proto přísnější k jazyku než k rukopisu, což závěru o návaznosti pomáhá, ne škodí.
- **Vzorky přerušeného textu** berou řádek, jak je v přepisu; kus psaní jako samostatný řádek se neměřil.
- **Řez na samostatná slova u stroje** bere slova stojící samostatně z textu stroje (20 000 slov), u rukopisu z celého textu odstavců (34 000). Proto má „rukopis jako stroj“ v té podobě 33 měr z 36, ne 36.
