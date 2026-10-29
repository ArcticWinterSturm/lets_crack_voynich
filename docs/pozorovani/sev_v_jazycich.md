# Šest jazyků se švem jako rukopis: je to totéž?

Námět RemoteFox z 5. 10. 2026 (`TODO.md`, bod 10). Skript `scripts/archive/analysis/seam_languages.py`, výpis `data/results/2026-10-05_seam_languages/seam_languages_run.txt`. Všechna čísla jsou opsaná z výpisu.

**Šev** je v projektu název pro to, že začátek slova jde za posledním znakem slova před ním ([co text dělá](../../VLASTNOSTI.md#sev-mezi-slovy)). Měří se v bitech: kolik poslední znak slova říká o prvním znaku dalšího, nad tentýž text se zamíchanými slovy. Podoba B rukopisu má 0,245 bitu, jazyky mediánem 0,077. V měření jednou cestou ([krajní korpusy](krajni_korpusy.md)) ale šest textů z 83 leží v rozsahu podoby B (0,221 až 0,277): amharština, ge'ez, maltština, sardština, tagalog a velština. Tady je srovnávám s rukopisem zblízka.

> !! **Krátce.** Číslo je stejné, věc ne. U velštiny, sardštiny a tagalogu nese šev pár častých slůvek a jejich krátké tvary (`a r`, `ed issu`, `sapagka t`); bez padesáti nejčastějších slov z něj zbude 39 až 49 %, v rukopisu 69 %. U maltštiny je to člen psaný se spojovníkem, který se připodobňuje k začátku jména (`it-total`, `is-sena`); mimo spojovníky má maltština 0,108 bitu. U amharštiny a ge'ezu je to vlastnost slabičného písma: po přepisu do hlásek zbude 0,02 až 0,06 bitu a úzké rozpětí délky slov zmizí taky. Ve všech šesti jde za předchozím slovem celé další slovo, ne jen jeho první znak: druhý znak nese 52 až 144 % toho, co první, v rukopisu 11 %. A žádný z šesti neztratil návaznost slov (19krát až 61krát nad horní mezí rukopisu). Šev rukopisu tedy obdobu mezi nimi nemá; co mají společné, je velikost čísla.

Co je čím podložené, stojí na konci v oddílu [Co je změřené a co usuzuji](#co-je-zmerene-a-co-usuzuji).

## Které texty

Systém měřil z každého jazyka největší text. Vedle něj jsem stejnými funkcemi změřila ostatní díla téhož jazyka, která máme (aspoň 12 000 slov), jako kontrolu mezi díly.

| text | šev (bity) | zamíchaná slova | znaků písma | délka slova | rozpětí délky |
|---|---|---|---|---|---|
| rukopis, podoba B | 0,244 | – | 25 | 4,50 | 1,58 |
| rukopis, podoba A | 0,137 | – | 25 | 4,01 | 1,52 |
| ruce 1 / 2 / 3 | 0,139 / 0,259 / 0,239 | – | 24 až 25 | 3,98 / 4,36 / 4,60 | 1,51 / 1,53 / 1,60 |
| amharština, Nový zákon **(měřený)** | 0,255 | 0,006 | 207 | 3,90 | 1,51 |
| ge'ez, Žalmy **(měřený)** | 0,258 | −0,003 | 185 | 4,13 | 1,35 |
| ge'ez, Genesis | 0,315 | 0,004 | 187 | 3,80 | 1,20 |
| ge'ez, Exodus | 0,332 | −0,001 | 189 | 3,93 | 1,29 |
| maltština, zprávy 2020 **(měřený)** | 0,229 | 0,001 | 27 | 4,83 | 2,71 |
| maltština, Wikipedie 2021 | 0,209 | 0,000 | 28 | 4,88 | 2,79 |
| sardština, Carta de Logu 1392 **(měřený)** | 0,245 | 0,000 | 26 | 4,69 | 2,63 |
| tagalog, Nový zákon 1905 **(měřený)** | 0,232 | 0,001 | 25 | 4,64 | 2,89 |
| velština, Mabinogion, Červená kniha **(měřený)** | 0,267 | 0,001 | 24 | 3,58 | 2,37 |
| velština, Mabinogion v novém pravopise | 0,192 | 0,001 | 23 | 3,77 | 2,47 |
| velština, Brut y Tywysogion | 0,274 | 0,001 | 25 | 4,02 | 2,76 |

- Moje čísla u měřených textů vyšla do tisíciny stejně jako uložená.
- Zamíchání slov šev zabije všude (nejvýš 0,006 bitu). Míra tedy měří pořadí slov, ne složení slovníku.
- **„V rozsahu rukopisu“ je vratké.** Druhá díla téhož jazyka vypadnou na obě strany: Genesis a Exodus jsou nad rozsahem, Mabinogion v novém pravopise a maltská Wikipedie pod ním. Silný šev má jazyk ve všech dílech (0,19 až 0,33; medián jazyků je 0,077), ale to, že se trefí do úzkého pásu rukopisu, je věc jednoho textu.
- Rozpětí délky slov v rozsahu rukopisu (1,447 až 1,709) má z těch šesti jen amharština.

## Co šev nese: příklady vedle sebe

Pro každý text jsem vypsala dvojice „poslední znak → první znak“, které drží nejvíc informace, a za každou nejčastější dvojice slov. „Čekáno“ je počet, který by vyšel náhodou. „Různých dvojic slov“ říká, na kolika různých dvojicích slov pár znaků stojí; „nejčastější“ je podíl té jedné nejčastější.

| text | pár znaků | kolikrát / čekáno | různých dvojic slov | nejčastější | příklady |
|---|---|---|---|---|---|
| **rukopis B** | `-y q-` | 2 999 / 1 746 | 1 760 | 2 % | `chedy qokain` 73, `chey qokain` 42, `chedy qokedy` 41 |
| | `-n ch-` | 1 483 / 920 | 847 | 3 % | `qokain chedy` 48, `qokain chckhy` 36 |
| | `-r a-` | 738 / 214 | 405 | 9 % | `or ain` 64, `ar ain` 36, `r ain` 31 |
| | `-s a-` | 208 / 34 | 121 | 20 % | `s ain` 41, `s ar` 9 |
| **velština** | `-a r-` | 263 / 84 | 26 | 82 % | *a r* 215 |
| | `-c y-` | 462 / 234 | 117 | 14 % | *ac yn* 63, *ac y* 59, *ac yna* 50 |
| | `-y g-` | 377 / 187 | 149 | 19 % | *y gwr* 72, *y gaer* 21 |
| | `-a c-` | 179 / 46 | 85 | 11 % | *a chymryt* 20, *a cherdet* 12, *a chledyf* 8 |
| **maltština** | `-t t-` | 394 / 144 | 295 | 3 % | *it-total* 11, *it-tnejn* 6, *fit-tieni* 6 |
| | `-s s-` | 184 / 30 | 128 | 7 % | *tas-saħħa* 13, *is-sena* 9 |
| | `-r r-` | 121 / 17 | 104 | 3 % | *ir-rebħa* 4, *għar-rebħ* 3 |
| | `-d d-` | 136 / 33 | 105 | 4 % | *fid-dar* 5, *id-dinja* 5 |
| **sardština** | `-t a-` | 631 / 188 | 136 | 52 % | *hat a* 326, *hant a* 136 |
| | `-d i-` | 221 / 32 | 69 | 11 % | *ed issu* 25, *ed issos* 24, *ed in* 24 |
| | `-h i-` | 146 / 9 | 21 | 18 % | *ch'illi* 27, *ch'in* 22, *ch'illu* 20 |
| | `-i h-` | 417 / 178 | 56 | 46 % | *chi hat* 192, *chi hant* 88 |
| **tagalog** | `-g m-` | 988 / 446 | 297 | 20 % | *ng mga* 201, *ang mga* 192, *kaniyang mga* 56 |
| | `-a t-` | 478 / 227 | 64 | 31 % | *sapagka't* 146, *datapuwa't* 141 |
| | `-a y-` | 296 / 142 | 32 | 34 % | *siya'y* 102, *sila'y* 70 |
| | `-i j-` | 143 / 12 | 27 | 40 % | *ni Jesus* 57, *si Jesus* 35 |
| **amharština** | `-ቀ መ-` | 121 / 7 | 18 | 26 % | ደቀ መዛሙርቱም 32, ደቀ መዛሙርቱ 25 |
| | `-ር ግ-` | 68 / 12 | 3 | 96 % | ነገር ግን 65 |
| | `-ታ ሆ-` | 36 / 1 | 3 | 94 % | ጌታ ሆይ 34 |
| **ge'ez** | `-የ ወ-` | 399 / 212 | 362 | 1 % | ሰማየ ወምድረ 5, አምላኪየ ወመድኀኒየ 4 |
| | `-ዎ ለ-` | 89 / 14 | 59 | 16 % | ሰብሕዎ ለእግዚአብሔር 14, ባርክዎ ለእግዚአብሔር 8 |
| | `-ለ ይ-` | 138 / 25 | 82 | 7 % | እለ ይነብሩ 9, እለ ይፈርህዎ 7 |

Už z tabulky je vidět rozdíl. V rukopisu stojí hlavní pár `-y q-` na 1 760 různých dvojicích slov a ta nejčastější dělá 2 %. Ve velštině stojí `-a r-` z 82 % na jediné dvojici *a r*. V rukopisu drží osm nejsilnějších párů víc než celou informaci (135 %: ostatní páry jsou naopak vzácnější, než by byly náhodou), v latinkových jazycích 50 až 82 %, v etiopském písmu 13 až 16 %.

Čtenář slov, kterým se texty čtou (`metrics.language_words`), dělí slovo na každém znaku, který není písmeno. Maltské *it-total*, tagalské *sapagka't* a sardské *ch'illi* proto čte jako dvě slova. Ve velštině Červené knihy je *a r* psané s mezerou už v našem souboru.

## Jazyk po jazyku

### Velština

Domněnka byla: velština mění první hlásku slova po určitých slovech (mutace). Z textu:

- **Šev nese pár slůvek.** Vzala jsem seznam slov, o kterých ze znalosti velštiny vím, že mutaci spouštějí nebo jsou členem (*y, yr, 'r, a, ac, o, i, yn, ar, am, gan, heb, wrth, na, ny, neu, pan, dy, vy* a další; seznam je ve skriptu). Dotýkají se 68 % hranic mezi slovy. Mezi zbylými hranicemi je šev 0,106 bitu místo 0,267; ta slova nesou 87 % švu. V novém pravopise 79 %, v Brutu 74 %. Deset nejčastějších slov textu, vybraných bez znalosti jazyka (*a, y, ac, yn, r, o, ar, ef, e, oed*), nese 82 %.
- **Mutace je v textu vidět:** totéž jméno je *Kei* 29krát (po *heby*, *oruc*) a *Gei* 26krát (po *y*, *ar*); po *a* začíná slovo na `ch` (*a chymryt*, *a cherdet*, *a chledyf*).
- **Stejně silně se ale mění i konec prvního slova podle začátku druhého:** *a* před souhláskou, *ac* před samohláskou (*ac yn* 63, *ac y* 59), *y* a *yr*. A člen *'r* po samohlásce je v souboru samostatné slovo (*a r* 215krát).
- Spouští to slovo, ne znak: celé předchozí slovo předpoví začátek dalšího 2,3krát líp než jeho poslední znak (poměr 0,43; rukopis 1,38, tam vede znak).

Domněnka tedy sedí zčásti: mutace tam je, ale šev dělá celý balík krátkých slůvek kolem jména a slovesa, ve kterém je mutace jedna ze tří věcí (mutace, *a*/*ac* a *y*/*yr*, odtržené *'r*).

### Maltština

Domněnka: člen se připodobňuje k začátku jména. Sedí, a je to skoro celý šev:

- Hranic psaných se spojovníkem nebo apostrofem bez mezery je 16 %. Šev jen na nich je 1,349 bitu, na všech ostatních 0,108. Spojovníky nesou 60 % švu (Wikipedie: 70 %, jinde 0,074).
- Na těch hranicích je na obou stranách **stejný znak** ve 24,8 % případů, jinde v 5,0 %: *tas-saħħa* 13, *it-total* 11, *is-sena* 9, *iz-zmien* 8.
- Před spojovníkem stojí člen a jeho tvary slité s předložkou: *l* 683, *tal* 384, *il* 366, *b* 227, *f* 168, *fil* 141, *mill* 117.

Kdyby se maltský člen četl dohromady se jménem, jak ho maltština píše, měla by maltština šev 0,11 bitu a v šestici by nebyla. Její šev je z větší části věc toho, jak čteme slova.

### Sardština

Domněnka (přizpůsobování hlásek na hranici) sedí jen zčásti. Carta de Logu je zákoník a šev v ní dělají tři věci:

- **Formule *hat a* a *hant a*** („má“, „mají“ něco udělat; 326 a 136krát): 22 % švu.
- **Tvary podle začátku dalšího slova:** *e* před souhláskou a *ed* před samohláskou (*ed issu* 25, *ed issos* 24, *ed in* 24), *a* a *ad* (*ad alcuna* 7), *chi* a *ch'* (*ch'illi* 27, *ch'in* 22). Slova *e, ed, et, chi, ch* nesou 44 % švu.
- Deset nejčastějších slov nese 61 %; bez padesáti nejčastějších zbude 0,100 bitu.

Obě sady slov jsem vybrala až po pohledu na páry, ne předem. Druhé dílo ve stejném jazyce nemáme.

### Tagalog

Domněnka: spojka má tvar podle konce předchozího slova (*na* po souhlásce, *-ng* po samohlásce). V textu:

- Spojka *na* tomu odpovídá: po slově na souhlásku (kromě *n*) následuje v 11,7 % případů, po samohlásce ve 4,1 %, po *-ng* v 0,6 %. Na *-ng* končí 20,6 % delších slov. Šev ale nedělá: bez hranic se slovy *na, ng, nang* zůstane 0,233 bitu, tedy všechno.
- **Šev dělají hlavně tři jiné věci.** Značky *ng* a *ang* před značkou množného čísla *mga* (*ng mga* 201, *ang mga* 192; pár `-g m-` drží 23 % informace). Krátké tvary *'t* a *'y* slov *at* a *ay* po samohlásce (*sapagka't* 146, *datapuwa't* 141, *siya'y* 102, *sila'y* 70); slova *t, y, at, ay* nesou 32 % švu. A jména po značkách *si* a *ni* (*ni Jesus* 57, *si Jesus* 35).
- Deset nejčastějších slov se dotýká 71 % hranic. Bez padesáti nejčastějších zbude 0,115 bitu, bez dvou set 0,077.

Krátké tvary *'t* a *'y* jsou jediné místo v celé šestici, kde se podle konce předchozího slova mění začátek dalšího, jako to projekt tvrdí o rukopisu. Jsou to ale dvě slova.

### Amharština a ge'ez

Obě se píšou etiopským písmem, kde jeden znak je souhláska se samohláskou. Naše texty mají 185 až 207 různých znaků; rukopis 25.

- **Páry znaků nic společného nemají s hláskami na hranici.** Osm nejsilnějších párů drží 13 až 16 % informace. V amharštině za nimi stojí ustálená spojení: ደቀ መዛሙርቱ (v Novém zákoně „učedníci“; ve čtyřech tvarech 80krát), ነገር ግን 65krát, ጌታ ሆይ 34krát, በዚያን ጊዜ 51krát. V ge'ezu stavba věty: sloveso s příponou a za ním jméno s předložkou `ለ` (ሰብሕዎ ለእግዚአብሔር 14krát), jméno a za ním slovo se spojkou `ወ`. Významy uvádím ze znalosti jazyků; změřené je jen to, že jde o opakované dvojice slov.
- Šev je tu rozložený přes slovník podobně jako v rukopisu: deset nejčastějších slov nese 26 až 28 % (dotýkají se 18 až 25 % hranic), bez padesáti nejčastějších zbude 67 až 81 %.
- **Je to ale vlastnost písma,** viz další oddíl.

## Amharština a ge'ez: písmo, nebo jazyk?

Každý znak jsem rozložila na souhlásku a samohlásku podle jeho jména v Unicode (`ETHIOPIC SYLLABLE HAA` = souhláska `H`, samohláska `AA`). Souhláska je jedno písmeno (38 různých; ráz a hrtanová hláska se počítají jako souhlásky, `W` po jiné souhlásce jako druhé písmeno). Samohláska je jedno písmeno podle řádu: `A` první, `U` druhý, `I` třetí, `AA` čtvrtý, `EE` pátý, `E` šestý, `O` sedmý. Šestý řád (39 % znaků) je souhláska sama, nebo s krátkou samohláskou; z písma se to nepozná. Měřila jsem proto obojí: „holý“ přepis píše jen souhlásku, „s e“ píše krátkou samohlásku pokaždé. Skutečná výslovnost leží mezi nimi. Příklad: ወለደ = `w-a-l-a-d-a`; ከሩት = `k-a-r-u-t` nebo `k-a-r-u-t-e`.

| text | podoba | znaků písma | šev | délka slova | rozpětí délky |
|---|---|---|---|---|---|
| amharština | znaky | 207 | **0,255** | 3,90 | **1,51** |
| | hlásky, holý | 39 | 0,054 | 6,21 | 2,52 |
| | hlásky, s e | 40 | 0,022 | 7,81 | 3,03 |
| ge'ez, Žalmy | znaky | 185 | **0,258** | 4,13 | 1,35 |
| | hlásky, holý | 31 | 0,058 | 6,68 | 2,28 |
| | hlásky, s e | 32 | 0,045 | 8,29 | 2,70 |
| ge'ez, Genesis | znaky / holý / s e | 187 / 32 / 33 | 0,315 / 0,083 / 0,066 | 3,80 / 6,25 / 7,62 | 1,20 / 2,08 / 2,40 |
| ge'ez, Exodus | znaky / holý / s e | 189 / 32 / 33 | 0,332 / 0,095 / 0,068 | 3,93 / 6,35 / 7,90 | 1,29 / 2,17 / 2,57 |

**Šev i úzké rozpětí délky slov po přepisu zmizí.** Šev spadne na pětinu až desetinu (na úroveň běžných jazyků, medián 0,077), rozpětí délky se zvedne na 2,1 až 3,0 jako u ostatních jazyků. Obojí je vlastnost slabičného písma, ne amharštiny.

Kde šev znaků sedí: souhláska posledního znaku proti souhlásce prvního dává 0,055 až 0,087 bitu, samohláska proti souhlásce 0,022 až 0,070, celý znak proti celému znaku 0,259 až 0,338. Vazba je tedy mezi celými znaky; znak s 200 možnostmi nese o svém slově tolik, že se z něj dá poznat, které slovo přijde.

Změřeno celou sadou měr má amharština ve znacích 8 měr z 36 v rozsahu rukopisu, v hláskách 3 (holý přepis) a 6; ge'ez 5, pak 2 a 3.

### Obrácený pokus: jazyk v latince psaný slabičnými znaky

Vzala jsem všech 70 textů v latince (největší z každé skupiny), rozdělila slova na slabiky (`syllable_id.syllabify`) a každou různou slabiku brala jako jeden znak. Kontrola: tytéž slabiky zamíchané uvnitř každého slova (délka slova zůstane, místo slabiky ve slově ne).

| | šev | délka slova | rozpětí délky |
|---|---|---|---|
| rukopis B (rozsah) | 0,244 (0,221 až 0,277) | 4,50 (4,17 až 4,87) | 1,58 (1,45 až 1,71) |
| 70 textů v písmenech, medián | 0,074 | 4,55 | 2,49 |
| tytéž ve slabičných znacích, medián | 0,567 | 1,78 | 0,88 |
| slabiky zamíchané uvnitř slov, medián | 0,371 | 1,78 | 0,88 |
| slova zamíchaná, medián | −0,002 | | |

- **Šev slabičným zápisem naroste u 68 textů ze 70, mediánem 7,7krát,** a to přes rozsah rukopisu: v rozsahu jsou 2 texty ze 70, nad ním 66. V písmenech jsou v rozsahu 4.
- **Rozpětí délky se zúží, ale příliš:** pod rozsahem rukopisu je 65 textů ze 70, v něm 2. Slovo má mediánem 1,78 znaku; rukopis 4,5. Šev i rozpětí zároveň v rozsahu rukopisu nemá žádný ze 70.
- Se slabikami zamíchanými uvnitř slov zůstanou dvě třetiny švu (medián 66 %). Většinu švu slabičných znaků tedy nedělá to, že jde o poslední a první slabiku, ale to, že jakákoli slabika slova prozradí, o které slovo jde, a slova na sebe navazují. U vietnamštiny, kde je slovo jedna slabika, je to totéž číslo (1,214 a 1,147).
- Latina a italština ve slabičných znacích mají v rozsahu rukopisu 7 a 9 měr z 36 (v písmenech má jazyk mediánem 7); bity na znak 3,70 a 3,74 proti 1,89, návaznost slov 0,437 a 0,170.

**Co z toho plyne pro rukopis.** Slabičné písmo dá šev „zadarmo“ a obvykle ho dá moc. Amharština se do rozsahu rukopisu trefila proto, že má asi 200 znaků a dlouhá slova (3,9 znaku); texty v latince s 301 až 5 157 různými slabikami a slovy o 1,8 slabiky ho přestřelí. „Znak rukopisu je slabika“ to nepodpírá: rukopis má 25 znaků a 1,89 bitu na znak, slabičné zápisy stovky až tisíce znaků a 3,7 až 3,9 bitu na znak (etiopské písmo a dva texty změřené celou sadou), a v rozsahu bitů na znak neleží žádný z 83 textů. Užitečné je to jinak: ukazuje, odkud se silný šev bere, když ho nedělá hláskové pravidlo. Bere se z toho, že jednotka na kraji slova nese hodně o tom, které slovo to je. Jestli v rukopisu tu roli hrají kusy z více znaků (začátek `qo`, koncovka `-dy`), jsem neměřila; to je úvaha.

## Tvar švu: čtyři vlastnosti

O švu rukopisu projekt tvrdí čtyři věci: mění se začátek dalšího slova (ne konec předchozího), sahá za první znak, na konci řádku se přetrhne a je rozložený přes slovník a přes všechny ruce. Každou jsem změřila na rukopisu i na jazycích stejnou funkcí.

### 1. Která strana se mění

Test projektu (`boundary_direction.py`): uvnitř jednoho typu slova hádám jeho tvar podle sousedního znaku; číslo říká, kolik chyb soused ubere proti „vždy nejčastější tvar“. Tvar je buď první (poslední) znak slova, nebo znak, který tam je či není (*y*/*yr*, *at*/*'t*, `okedy`/`qokedy`). Zamíchaná slova dávají −6 až +1 %.

| text | začátek podle konce předchozího (znak jiný / znak navíc) | konec podle začátku dalšího (znak jiný / znak navíc) |
|---|---|---|
| rukopis B | −0,4 % / +2,5 %; dělením projektu (`qo`, `o`, `y`, `d`, `s` před zbytkem) **+6,3 %** | +2,8 % / +6,4 % |
| rukopis A | −1,6 % / +0,1 %; dělením projektu −1,0 % | −0,2 % / +1,6 % |
| amharština | −0,2 % / +0,5 % | +2,1 % / +1,1 % |
| ge'ez, Žalmy | +0,6 % / +2,0 % | +0,9 % / +1,8 % |
| maltština | +1,1 % / +14,7 % | **+20,6 % / +29,9 %** |
| sardština | +5,7 % / +12,2 % | +6,2 % / **+25,8 %** |
| tagalog | +9,8 % / **+24,7 %** | +17,6 % / +14,8 % |
| velština | +3,6 % / +17,0 % | +7,8 % / **+25,1 %** |

- **Maltština a sardština mění hlavně konec prvního slova** (*tal* / *tas* / *tat* před *partit* / *saħħa* / *tim*; *e* / *ed*). To je opačný směr, než jaký projekt uvádí u rukopisu.
- **Tagalog mění hlavně začátek** (*at* / *'t*, *ay* / *'y*), velština obojí.
- **Amharština a ge'ez nemají směr žádný** (nejvýš pár procent), jak se čeká u věci, kterou nedělá hláskové pravidlo.
- **Rukopis je v tomhle testu slabý v obou směrech.** Dělením projektu vyjde dopředu +6,3 % a dozadu +2,8 %; když se za tvar bere „znak navíc“, vyjde dopředu +2,5 % a dozadu +6,4 %. Jazyky s hláskovým pravidlem mají 15 až 30 %. Řádek D6 („směr je dopředný“) se opírá o dělení na začátky, které zná jen rukopis; obecný test směr nerozhodne.
- Čtení „znak navíc“ bere za jeden typ i různá slova (sardské *si*, *sa*, *su* jsou pro něj tvary *s'*). Je to horní odhad: chytí hláskové střídání i obyčejnou stavbu věty.

### 2. Jak hluboko sahá

Kolik říká poslední znak slova o **druhém** znaku dalšího slova, když první už znám; a kolik říká **předposlední** znak o prvním znaku dalšího, když poslední už znám. V bitech nad zamíchaná slova.

| text | první znak | druhý znak navíc | předposlední navíc | druhý / první |
|---|---|---|---|---|
| rukopis B | 0,245 | 0,027 | 0,027 | **11 %** |
| rukopis A | 0,137 | 0,024 | 0,032 | 17 % |
| ruce 1 / 2 / 3 | 0,137 / 0,257 / 0,239 | 0,021 / 0,025 / 0,021 | 0,033 / 0,021 / 0,028 | 15 / 10 / 9 % |
| amharština | 0,257 | 0,237 | 0,249 | 92 % |
| ge'ez (tři díla) | 0,260 až 0,337 | 0,186 až 0,193 | 0,143 až 0,191 | 57 až 72 % |
| maltština (dvě díla) | 0,228 / 0,208 | 0,161 / 0,108 | 0,227 / 0,180 | 71 / 52 % |
| sardština | 0,244 | 0,189 | 0,229 | 78 % |
| tagalog | 0,233 | 0,160 | 0,200 | 69 % |
| velština (tři díla) | 0,197 až 0,269 | 0,272 až 0,323 | 0,187 až 0,252 | 102 až 144 % |

Tohle je nejostřejší rozdíl. **V jazycích jde za předchozím slovem celé slovo:** druhý znak je předpověditelný skoro stejně jako první a předposlední znak říká skoro tolik co poslední. **V rukopisu sedí šev na jednom znaku z každé strany;** hlouběji je desetina. Projekt dosud zdůrazňoval, že šev rukopisu „sahá za první znak“ (D18). Sahá, ale proti jazykům je mělký, ne hluboký.

Výhrada: druhý znak slova rukopisu je sám o sobě velmi předvídatelný (1,89 bitu na znak), takže o něm zbývá říct míň než v jazyce. Poměr „druhý / první“ tím rukopisu straní. Rozdíl v bitech (0,027 proti 0,11 až 0,32) ale stojí i tak.

### 3. Přetrhne se na konci řádku nebo věty?

Šev zvlášť podle toho, co mezi slovy stojí. V závorce počet hranic.

| text | mezera | čárka a jiné znaménko | tečka a konec věty | konec řádku |
|---|---|---|---|---|
| rukopis B | 0,244 (20 606) | – | – | **−0,002** (1 990); přes konec odstavce 0,011 (487) |
| ruce 1 / 2 / 3 | 0,137 / 0,258 / 0,239 | – | – | −0,004 / 0,001 / 0,003 |
| amharština | 0,313 | 0,148 (1 067) | 0,129 (2 993) | – |
| ge'ez (tři díla) | 0,326 až 0,359 | – | 0,006 až 0,019 | – |
| maltština, zprávy | 0,127; se spojovníkem 1,351 | 0,065 (886) | 0,020 (957) | – |
| sardština | 0,292 | 0,079 (3 359) | 0,119 (582) | 0,138 (668) |
| tagalog | 0,233; s apostrofem 0,417 | 0,039 (1 684) | 0,008 (1 274) | – |
| velština, Červená kniha | 0,297 | – | 0,003 (2 295) | **0,148** (1 540) |
| velština, Brut | 0,290 | – | 0,032 (1 849) | **0,182** (1 720) |

- **V jazycích se šev trhá na konci věty** (ge'ez, tagalog, maltština, velština: skoro na nulu; amharština a sardština na polovinu) a slábne na čárce. To je stavba věty.
- **Na konci řádku se v jazycích netrhá.** Velšské texty z Červené knihy a sardský zákoník mají v souboru řádky předlohy; šev přes ně drží z poloviny (0,138 až 0,182). Polovina, ne celý, zčásti proto, že řádky předlohy lámou slova v půli a čtenář pak čte dva zlomky.
- **V rukopisu je přes konec řádku nula** u všech rukou. Rukopis nemá interpunkci, takže nejde říct, jestli se trhá na konci řádku, nebo na konci věty, který by s řádkem splýval. Jazyk psaný do řádků bez ohledu na věty by ale šev přes konec řádku měl.
- Maltské texty jsou věty seřazené podle abecedy; hranice mezi řádky tam nic neznamená.

### 4. Pár slov, nebo celý slovník?

Šev mezi hranicemi, které se nedotýkají žádného z N nejčastějších slov, jako podíl švu celého textu. A kolik švu nese deset nejčastějších slov (v závorce kolika hranic se dotýkají).

| text | bez 10 nejčastějších | bez 50 | bez 200 | deset nejčastějších nese |
|---|---|---|---|---|
| rukopis B | 84 % | **69 %** | 63 % | 48 % (dotýkají se 39 %) |
| rukopis A | 111 % | 82 % | 61 % | 30 % (37 %) |
| ruce 1 / 2 / 3 | 109 / 77 / 83 % | 80 / 66 / 69 % | 65 / 53 / 69 % | 33 / 57 / 47 % |
| amharština | 89 % | 67 % | 55 % | 27 % (18 %) |
| ge'ez (tři díla) | 82 až 101 % | 65 až 96 % | 56 až 82 % | 18 až 35 % |
| maltština (dvě díla) | 98 / 100 % | 101 / 106 % | 75 / 52 % | 41 % (40 %) |
| sardština | 75 % | **41 %** | 34 % | 61 % (48 %) |
| tagalog | 91 % | **49 %** | 33 % | 73 % (71 %) |
| velština (tři díla) | 36 až 60 % | **33 až 45 %** | 24 až 36 % | 78 až 84 % (56 až 64 %) |

- **Velština, sardština a tagalog mají šev soustředěný v častých slovech.** Bez padesáti nejčastějších z něj zbude 33 až 49 %. V rukopisu 69 % (podle ruky 66 až 80 %), a i mezi hranicemi, kde se nepotká žádné z dvou set nejčastějších slov, drží 53 až 69 %.
- **Maltština a etiopské písmo jsou rozložené jako rukopis,** každé z jiného důvodu: v maltštině je to jedna gramatická hranice (člen a jméno) přes všechna jména, v etiopském písmu vlastnost znaku.
- Druhá míra téhož, kterou systém už měl: kolikrát líp předpoví začátek dalšího slova poslední znak než celé předchozí slovo. Rukopis 1,38; amharština 1,27 a ge'ez 1,50 (v rozsahu rukopisu); maltština 0,61, sardština 0,59, tagalog 0,53, velština 0,43.

### Dohromady

| | která strana | hloubka (druhý / první) | konec řádku | rozložení | stejná věc? |
|---|---|---|---|---|---|
| **rukopis B** | slabě obě; dělením projektu začátek | 11 % | trhá se (−0,002) | přes slovník (bez 50: 69 %) | |
| velština | obě, spouští slovo | 102 až 144 % | drží z poloviny; trhá se na tečce | v pár slůvkách (82 %) | ne |
| maltština | konec (člen) | 52 až 71 % | –; trhá se na tečce | přes jména, ale jen u členu se spojovníkem | ne |
| sardština | konec (*e*/*ed*, *chi*/*ch'*) a formule | 78 % | drží z poloviny | v častých slovech (bez 50: 41 %) | ne |
| tagalog | začátek (*'t*, *'y*) i konec | 69 % | –; trhá se na tečce | v častých slovech (bez 50: 49 %) | ne |
| amharština | žádná | 92 % | –; na tečce polovina | přes slovník | ne: vlastnost písma |
| ge'ez | žádná | 57 až 72 % | –; trhá se na tečce | přes slovník | ne: vlastnost písma |

Žádný z šesti se s rukopisem neshodne ve všech čtyřech. V hloubce se neshodne žádný.

## Míra po míře

Rukopis proti každému z šesti oběma směry (`metrics.similar`): kolik z 36 měr textu padne do rozsahu rukopisu, a kolik měr rukopisu do rozsahu textu (text a jeho dvě půlky). Pravítko: stejnorodý vzorek rukopisu proti sobě 35 až 36; jiná část rukopisu 23 až 26; podoba A proti B 24.

| text | podoba | v rozsahu B | B v jeho rozsahu | v rozsahu A | A v jeho rozsahu |
|---|---|---|---|---|---|
| amharština | jak je / slepená | 8 / 5 | 11 / 9 | 8 / 3 | 14 / 7 |
| ge'ez | jak je / slepený | 5 / 4 | 7 / 6 | 7 / 3 | 6 / 3 |
| maltština | jak je / slepená / rozdělená | 10 / 3 / 2 | 6 / 5 / 5 | 7 / 2 / 4 | 8 / 3 / 2 |
| sardština | jak je / slepená / rozdělená | 11 / 11 / 5 | 9 / 6 / 6 | 5 / 8 / 5 | 2 / 7 / 5 |
| tagalog | jak je / slepený / rozdělený | 12 / 11 / 5 | 8 / 8 / 4 | 6 / 9 / 9 | 2 / 8 / 7 |
| velština | jak je / slepená / rozdělená | 10 / 5 / 4 | 7 / 6 / 5 | 8 / 7 / 4 | 2 / 8 / 4 |
| *bez švu:* raná nová horní němčina (Rationale) | jak je | 13 | 8 | | |
| *bez švu:* židovská kastilština (Izajáš) | jak je | 11 | 9 | | |
| *bez švu:* franko-italština (Pampelune) | jak je | 11 | 8 | | |

„Slepená“ je text, kterému se mezery vynechají zvykem rukopisu, „rozdělená“ slepený text znovu rozřezaný (jen latinka; proti rukopisu po opatrném řezu).

- **Nejblíž je tagalog a sardština** (12 a 11 měr v rozsahu B; oběma směry dohromady 20), amharština 19.
- **Blíž než jazyky bez švu nejsou.** Nejbližší text bez švu, německý překlad Rationale, má 13 měr v rozsahu B a oběma směry 21. Mezi 83 texty stojí šestice na 2., 9., 13., 16., 32. a 61. místě. Šev k rukopisu jazyk nepřibližuje víc, než kolik sám jako míra přidá (šev se počítá ve třech z 36 měr).
- **Ve všech šesti sedí** jen tři míry: šev, šev uvnitř řádku (tatáž věc měřená podruhé) a shluky častých slov (ty má v rozsahu 79 textů z 83).
- **U amharštiny navíc** sedí rozpětí délky slov (obě míry), poslední znak proti slovu, slovo ob jedno a podíl slov psaných jednou. Rozpětí a poslední znak proti slovu jsou věc písma: po přepisu do hlásek má amharština poměr 0,44 nebo 0,18 místo 1,27 a ge'ez 0,46 nebo 0,36 místo 1,49. U latinkových čtyř sedí hlavně velikost slovníku a délka slova.
- Druhá díla: Genesis 5, Exodus 4, maltská Wikipedie 6, Mabinogion v novém pravopise 8, Brut 10.

Celá tabulka 36 měr s hodnotami je ve výpisu (oddíl MEASURES).

## Co zůstává jiné

**Návaznost slov** (co předchozí slovo říká o dalším nad jeho první a poslední znak). Rukopis B 0,0045 bitu, horní mez rozsahu 0,0073.

| text | jak je | slepený | rozdělený | zbude po slepení | po rozdělení | kolikrát nad mezí rukopisu |
|---|---|---|---|---|---|---|
| amharština | 0,299 | 0,206 | – | 69 % | – | 41krát |
| ge'ez | 0,139 | 0,089 | – | 64 % | – | 19krát |
| maltština | 0,187 | 0,146 | 0,184 | 78 % | 98 % | 26krát |
| sardština | 0,445 | 0,354 | 0,401 | 80 % | 90 % | 61krát |
| tagalog | 0,432 | 0,315 | 0,389 | 73 % | 90 % | 59krát |
| velština | 0,195 | 0,141 | 0,165 | 73 % | 85 % | 27krát |
| všech 83 textů, medián | 0,302 | | | 71 % | 94 % (70 textů) | |

- Žádný ji neztratí snáz než ostatní jazyky: v pořadí „kolik zbude po slepení“ stojí šestice mezi 83 texty na 22. až 74. místě. Po rozdělení jsou latinkové čtyři 4krát až 9krát nad horní mezí rozděleného rukopisu.
- **Všech šest drží mimo rozsah rukopisu 15 měr z 36,** z toho 7 z 25 měr, které nejsou šité na znaky rukopisu: bity na znak (2,80 až 3,93 proti 1,89), pevnost pozic znaků (0,60 až 0,68 proti 0,80), návaznost slov, vlastní opakovaná slova úseku (0,21 až 0,70 proti 0,016), slova vázaná na úsek (1,44 až 1,78 proti 1,10), šev přes konec řádku a slova psaná jednou na začátku řádku. Poslední dvě u jazyků nic neříkají: jazyk je do řádků rukopisu jen nalitý, skutečné řádky jsou změřené výš.

## Co je změřené a co usuzuji

**Změřené** (výpis, kontrola zamíchanými slovy, u čtyř jazyků druhé dílo):

- které páry znaků a které dvojice slov šev nesou; kolik švu zbude bez vyjmenovaných slov a bez N nejčastějších;
- maltský šev sedí na hranicích se spojovníkem (1,35 proti 0,11 bitu), ve dvou textech;
- amharština a ge'ez ztratí šev i úzké rozpětí délky po přepisu do hlásek, ve čtyřech textech a dvou čteních šestého řádu;
- slabičný zápis šev zvedne u 68 textů ze 70 a u 66 přes rozsah rukopisu;
- hloubka, zlomy na interpunkci a na řádcích, soustředění a test směru, rukopis a jazyky stejnou funkcí;
- počty měr oběma směry a návaznost slov ve třech podobách.

**Ze znalosti jazyků, neměřeno:** výběr velšských slov spouštějících mutaci a maltských tvarů členu; významy slov v příkladech; že *'t* a *'y* jsou krátké tvary *at* a *ay* (v textu je vidět jen, že stojí po samohlásce a s apostrofem).

**Vybráno až po pohledu na data:** sardské sady slov, tagalské *t, y, at, ay*.

**Úvaha:** že šev rukopisu může vznikat stejně jako u slabičného písma, tedy tím, že krajní kus slova nese hodně o slovu.

**Meze:**

- Jeden text na jazyk, u sardštiny a tagalogu bez druhého díla. Co říkám o jazyce, platí o tom textu. Tři z šesti textů jsou bible, jeden zákoník plný formulí, dva maltské jsou věty bez souvislosti.
- Čtení slov: klitika oddělená spojovníkem nebo apostrofem se počítají jako slova. U maltštiny to šev vyrábí, u tagalogu a velštiny přidává.
- Test směru s obecným dělením (první nebo poslední znak) rukopisu nesedí; dělení projektu zase nejde použít na jazyky. Srovnání směru je proto nejslabší ze čtyř.
- Bity závisí na počtu znaků písma. Šev jako podíl entropie prvního znaku slova: rukopis B 8,0 % (A 4,4 %), šestice 4,8 až 6,8 %, druhá díla až 7,0 %. V tomhle přepočtu je B nad všemi šesti, ale rozdíl je malý.
- Řádky velšských a sardského textu jsou řádky vydání nebo předlohy a lámou slova; šev přes ně je proto spíš podhodnocený.
- Slabikování je hrubé (dělí na samohláskách `aeiouy`) a dává uzavřené slabiky, tedy mnohem víc různých znaků než etiopské písmo.
