# Řádek jako řada způsobů: co kolo o třech discích napíše a co zbyde po škrtání (10. 11. 2026)

```toml
jmeno = "line_ways"
datum = 2026-11-10
co = "Bez programu: každé slovo dostane všechny způsoby, jak ho kolo `12|3|4` napíše z jednoho až tří kusů prstenců při jedné poloze (kus celý / před značkou / za ní, znak pod značkou se vynechá). Mezi sousedními slovy se smí otočit nejvýš jeden disk; způsob, ke kterému se od sousedů nedá dojít, se škrtá."
otazka = "Která slova mají jediný způsob (říkají, kde kolo stálo), co po škrtání zbyde a kde se řada přetrhne?"
mira = "Na zapojení (disk, jehož značka řeže každý z prstenců 1 až 4; šestnáct možností): způsoby před a po, slova bez způsobu, slova s jediným způsobem, přetržení uvnitř řádků. Jedno zapojení čtené řádek po řádku se znakem pod každým řezem."
nula = "Žádná: je to čtení, ne verdikt."
kontrola = "`tests/box/wheel/test_ways.py`: způsob proti skutečnému kolu, škrtání proti hledání přes všechny volby způsobů, ř. 5."
skript = "scripts/analysis/kolo/line_ways.py, modul scripts/box/wheel/ways.py"
commit = "da67f830"
verdikt = "nerozhodnuto"
vysledek = "f66r, 287 slov: se třemi kusy 64 až 93 slov nenapíše žádný způsob, škrtání ubere zhruba polovinu způsobů (zapojení 1,2,2,0: 4 324 na 1 991), slov s jediným způsobem je 26 a po škrtání 58. Řada se uvnitř řádků trhá na 128 až 167 z 255 míst. Na ř. 5 je v řadě šesti slov bez přetržení pět přišpendlených na jediný způsob (`qokar` uprostřed má sedm); souvislý přišpendlený úsek jsou tam tři slova, nejdelší na stránce je pět slov na ř. 11 (`qopchy qoty chedaiir chees kardy`)."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 10. 11. 2026; do FAKTA nezapsáno)"
```

## Co se zkoušelo

RemoteFox 10. 11. 2026: „ideálně bych chtěl nějaký constrain solver nebo nápady jak eliminovat možnosti až ti zbydou jen ty co je vidět že se v textu používají“; „ř 5 nebude náhoda, je to specifické chování … naopak to chce najít nastavení rotací takové, kdy ti to bude vycházet i u dalších řádků“.

Nevybírá se žádný program. Kolo `12|3|4` (prstence 1 a 2 základ, prstenec 3 a prstenec 4 dva disky), každý prstenec řeže značka jednoho ze dvou cizích disků (zapojení). Na místě značky na jejím disku nezáleží.

## Ř. 5 (zapojení 1,2,2,0)

```
f66r.54  qokeeody 1>1  qokeody 1>1  qokeody 1>1  qokar 22>7  sheky 23>1  qokeeody 1>1  // okedy 23>16  kodary 7>7
      qokeeody   qok = before r1 qokar[a]  +  eeody = after r4 oteeody[t]
      qokeody    qok = before r1 qokar[a]  +  eody = after r4 oteeody[e]
      qokeody    qok = before r1 qokar[a]  +  eody = after r4 oteeody[e]
      sheky      sheky = whole r4 sheky[e]
      qokeeody   qok = before r1 qokar[a]  +  eeody = after r4 oteeody[t]
```

- `qokeeody` a `qokeody` mají na celém kole jediný způsob; nikdo ho nevybral.
- `sheky` má 23 způsobů a po škrtání jediný: celá položka `sheky` prstence 4, která na kole stojí mezi `teodar` a `oteeody`.
- `qokar` zbyde sedm způsobů, mezi nimi `qok` z `qokar` + `ar` z `teodar`.
- Značka na prstenci 1 se u pěti určených slov nehne (stojí na `a` v `qokar`; ze sedmi způsobů `qokar` ji nechá stát `qok` + `ar` z `teodar`); pod druhou značkou se točí prstenec 4 přes sousední položky `oteeody`, `teodar`, `sheky`.
- Před `okedy` se řada trhá.

## Celá stránka

| | tři kusy | dva kusy |
|---|---|---|
| slov bez způsobu (z 287) | 64 až 93 | 112 až 128 |
| způsoby před a po škrtání (zapojení 1,2,2,0) | 4 324 → 1 991 | 2 088 → 1 342 |
| slov s jediným způsobem před a po | 26 → 58 | 24 → 45 |
| přetržení uvnitř řádků (z 255 míst) | 128 až 167 | 168 až 187 |

Řady bez přetržení při zapojení 1,2,2,0 a třech kusech: 39 o jednom slově, 17 o dvou, 19 o třech, 11 o čtyřech, 7 o pěti, jedna o šesti (ř. 5) a jedna o sedmi (ř. 19, `sair ol daiin daiin dal dol cheody`, tam ale skoro nic přišpendlené není).

## Co to říká a neříká

- Ř. 5 je zvláštní tím, že tři slova tam mají jediný způsob sama od sebe, bez sousedů. Nejdelší určený úsek to není: tři slova za sebou, pak `qokar` se sedmi způsoby, pak další dvě. Pět určených slov za sebou má ř. 11 (f66r.60), tam je ale určí až škrtání.
- Jinde se řada trhá zhruba na každém druhém místě a čtvrtinu až třetinu slov nenapíše žádný způsob. Tvar „slovo = až tři kusy při jedné poloze, mezi slovy jeden disk“ tedy stránku nepíše.
- Počty závisí na pravidle pro znak pod značkou (tady vynechat), na nejvyšším počtu kusů a na tom, že kratší složení nemá přednost.
- Žádná nula: není to tvrzení, že kolo píše víc než jiné kolo.

## Lavice jako pokyn (doplněno večer)

RemoteFox 10. 11. 2026: „o lavici mame nekolik teorii; mozna je to oznaceni skoku na jiny kvadrant v prstenci 2, mozna je to skok na jiny prstence, mozna je to nastaveni prstencu nekam jinam“. Lavice s vysokým znakem na kole není; čtení ji teď bere jako pokyn: slovo se píše z úseku před lavicí a z úseku za ní, každý při své poloze, a kolo se u lavice nastavuje znovu (`[cth]` ve výpisu). `--no-benches` čte postaru.

Čtyři stránky (f66r, f58r, f49v, f85r1), 53 lavic (`cth` 18, `ckh` 13, `cph` 10, `cfh` 3), zapojení 1,2,2,0:

- **Před lavicí** stojí `ch` 16×, `sh` 7×, `qo` 6×, konec předchozího slova nebo začátek řádku 11×, jinak delší kmeny (`sheo`, `cho`, …).
- `ch` před lavicí má jediný způsob: kus před značkou z prstence 3, značka na `e` hned za `ch` (položka `chety`, kde za tím `e` následuje `t`; stejná písmena dává i `chedaiin`). `qo` má jediný způsob: `qokar` prstence 1, značka na `k`.
- **Za lavicí** stojí `y` 18×, pak `dy`, `ey`, `edy`. To jsou konce se spoustou způsobů, takže poloha za lavicí skoro nikdy není určená.
- Dvě slova s lavicí jsou přesně položky kola, když se lavice přečte jako `e` + vysoký znak: `ch cth y` = `chety` (3×), `sh ckh y` = `sheky` (1×). `sh cth y` (3×) tak nevyjde.

Tři teorie se z toho rozlišit nedají: k tomu je potřeba znát polohu před lavicí i za ní, a ta za ní určená není. Co je vidět: lavice přichází po kmeni, který jde na kole jen z jednoho místa, a to místo má vysoký znak pod značkou nebo hned za ní.

## Další stránky (f80r, f85r1, f85r2; zapojení 1,2,2,0, tři kusy, lavice jako pokyn)

Zdroj: f85r1 je jeho čtení; f80r a f85r2 jeho čtení vyplněné nemají a jdou z přepisu ZL (hlavička výpisů: `not filled yet (= ZL)`). Co se o f80r říká níž, platí nad ZL.

| stránka | slov a úseků | bez způsobu | přetržení uvnitř řádků | s jediným způsobem, před → po | nejdelší řada bez přetržení |
|---|---|---|---|---|---|
| f66r | 287 | 65 | 128 z 255 | 26 → 58 | 7 |
| f80r | 473 | 63 | 173 z 430 | 32 → 80 | 11 |
| f85r1 | 355 | 70 | 146 z 320 | 36 → 64 | 11 |
| f85r2 | 112 | 23 | 39 z 90 | 8 → 13 | 6 |

(f66r je tu bez lavic jako pokynu, jak běžela první; s nimi má 4 lavice navíc jako místa nového nastavení.)

- f80r se drží nejlíp: bez způsobu 13 % a řada se trhá na 40 % míst (f66r 22 % a 50 %).
- Přišpendlené úseky jsou i tam krátké: čtyři slova na f80r (`shedy qol shedy qokain`, f80r.35; `okchey qoky chedy qokain`, f80r.29), pět na f85r1 ř. 23 (`yteody ypar ches aiin chol`), nejvýš dvě na f85r2. Tam ale žádné slovo nemá jediný způsob samo od sebe; určí je až škrtání.
- Stejná místa kola se vracejí na všech stránkách: `qokar` prstence 1 jako zdroj `q`, `qo`, `qok`, `qoka` (řez na `o`, `k`, `a`, `r`), `she` z `shes` prstence 3, `dy` z `dshdy` prstence 1, `ch` / `che` z `chety` a `chedaiin` prstence 3.

## Slova bez způsobu: co jim chybí (šest stránek, zapojení 1,2,2,0)

f66r, f80r, f85r1, f85r2, f58r, f49v: 338 slov a úseků nenapíše žádný způsob ze tří kusů. U každého zkoušeno: o kus víc, jeden znak vypuštěný, dva sousední znaky prohozené.

- 76 pomůže čtvrtý kus, 48 nepomůže nic z toho.
- Většině pomůže vypustit jeden znak, ale často kterýkoli z několika, což nic neurčuje. Právě jedna úprava pomůže 57 slovům:

| co pomůže | kolikrát |
|---|---|
| vypustit `ch` uvnitř slova | 17 |
| vypustit první `q` | 9 |
| vypustit první `ch` | 5 |
| vypustit `e` uvnitř | 4 |
| ostatní (po 1 až 3) | 22 |

- `q` a `ch` jsou znaky, které má kolo jen na pár místech (`q` jen v `qokar`, `ch` v šesti položkách). Slovo jako `qotchdy` (třikrát na třech stránkách) chce `q` z `qokar` a zároveň jiný kus z téhož prstence; jedna značka nemůže řezat prstenec na dvou místech najednou, takže při jedné poloze kola nevyjde.
- Čte se to jako mez tvaru „všechny kusy slova při jedné poloze“: u `q` a `ch` na začátku by šlo o zvláštní krok s vlastní polohou.

## `q` a `ch` na začátku slova s vlastní polohou (11. 11., šest stránek, zapojení 1,2,2,0)

Jedno uvolnění (`--heads q,ch`): slovo bez způsobu, které začíná `q` nebo `ch`, se čte jako dva členy řady, hlava a zbytek, každý při své poloze, a mezi nimi se smí otočit nejvýš jeden disk, stejně jako mezi dvěma slovy. Nic dalšího se neuvolnilo.

- Takových slov je 143. U 104 jde napsat hlava i zbytek, u 86 se kolo od hlavy ke zbytku dostane jedním diskem (44 s `q`, 42 s `ch`). Slov bez způsobu ubylo z 343 na 239 členů řady.
- **Spoj za `q` sám nic neurčuje.** U všech 44 slov se otočí disk 1, a to plyne z geometrie: `q` drží značku disku 1 na `o` v `qokar`, zbytek slova potřebuje jiný kus prstence 1 (jinak by slovo mělo způsob už bez uvolnění), takže se disk 1 pohnout musí. Ostatní dvě vzájemná otočení `q` nechává volná.
- **Kam disk 1 z `qokar` skočí, vzor nemá.** Zbytek se bere z `okal` (`qokalam`, `qokalor`, `qokail`), `oty` (`qokeedy`, `qotchy`), `otey` (`qotedy`, `qoteoly`), `opaiin` (`qopaiin`, `qopaim`), `dydas` (`qotchdy`), `dal` (`qotedal`), `saiin` (`qokeeodain`): pokaždé jinam.
- U 18 slov spoj nedrží, protože ho váže slovo před hlavou: `qotchdy` vyjde na f85r1 ř. 8 a ř. 32, na f85r2 ř. 9 ne.
- Počty „s jediným způsobem“ (132 → 286 před škrtáním) tímhle uvolněním rostou mechanicky: samotné `q` i samotné `ch` má vždy jediný způsob. Přišpendlené úseky se tím neprodlužují o nic, co by neurčila už hlava sama.

Co to říká: `q` jako kus uříznutý z `qokar` při vlastní poloze kola slova napíše, ale je to volnost, ne pravidlo; skok za ním nic nepředpovídá. Co to neříká: že `q` není zvláštní krok. Zbytek za `q` začíná skoro vždy `o` a je to obyčejné slovo prstence 1 (`okal`, `opaiin`, `otey`, `oty`); `qo` je i nejčastější věc před lavicí. Hypotéza k vyzkoušení (moje): `q` není kus, ale pokyn jako lavice, a to, co za ním stojí, by pak mělo jít číst bez něj z téže polohy jako sousední slova.

Výpis: `heads_six_pages_run.txt`.

## Nula: slova stránky rozdaná znovu (11. 11., šest stránek, zapojení 1,2,2,0, 20 losů)

Na podnět druhého vlákna. Slova každé stránky se rozdají znovu po místech té stránky, řádky drží délku, a čte je tentýž kód (`line_ways.py dealt`).

| | text | rozdané stránky (20 losů) |
|---|---|---|
| slova s jediným zbylým způsobem | 280 | 253 až 301 |
| způsoby po škrtání | 15 417 | 14 500 až 16 327 |
| přetržení uvnitř řádků | 624 | 653 až 700 |

- **Přišpendlená slova pořadí nenese.** Rozdaná stránka jich má stejně. Určené úseky tedy vybírá tvar solveru a slovník stránky, ne to, co stojí vedle čeho. Platí to i pro ř. 5 f66r jako „pevný bod“: tři slova s jediným způsobem mají jediný způsob kdekoli.
- **Přetržení je v textu míň než v kterémkoli losu**, asi o 7 %. Sousední slova se k sobě jedním diskem dostanou o něco častěji než náhodná. Nejlevnější vysvětlení je známé: sousedé jsou si podobní častěji než náhodná dvojice (stejné slovo, slovo lišící se znakem), a podobná slova mají společné způsoby. Že jde o krok kola, z toho neplyne.
- Mez: jedno zapojení, jedno pravidlo pro znak pod značkou, tři kusy; dvacet losů.

Výpis: `dealt_six_pages_run.txt`.

## Blízcí sousedé: udělá změnu jeden kus kola? (11. 11., šest stránek, zapojení 1,2,2,0)

Dvojice sousedních slov, která se liší nejvýš jedním znakem, vybralo druhé vlákno bez kola (`analysis.kolo.small_steps`, větev `kroky`; 73 dvojic textu a tytéž tabulky pro dvacet rozdání slov po stránkách). Tady se u každé dvojice ptám (`line_ways.py moved`): existuje způsob prvního slova a způsob druhého z týchž částí kola, které se liší jediným kusem, a dostane se kolo od jednoho k druhému otočením nejvýš jednoho disku? A je ten rozdíl řez posunutý o jeden znak?

| | text | rozdání (průměr, rozsah) |
|---|---|---|
| dvojic | 73 | 61,6 (46 až 76) |
| liší se jedním kusem | 32 | 28,2 (18 až 38) |
| z toho řez posunutý o jeden znak | 8 | 6,5 (3 až 11) |
| změněný kus na prstenci 1 / 2 / 3 / 4 | 22 / 5 / 17 / 16 | 18,2 / 5,1 / 18,2 / 12,6 |

- **Nic nad nulou.** Blízké sousedy kolo udělá jedním kusem stejně často v textu jako na rozdaných stránkách, a žádný druh změny nepadá na jeden prstenec. Záměna `k`↔`t` uvnitř: 4 z 9 dvojic, na prstencích 1, 3 i 4 (rozdání 2,0 ze 7,2).
- Řez posunutý o jeden znak v textu: `chdy`→`chedy`, `qokeeody`→`qokeody` (ř. 5, jen prstenec 4), `sheol`→`shol`, `okain`→`okaiin`, `ar`→`air`, `tal`→`al`, `chal`→`cheal`, `daiin`→`dain`. Většina jde na třech prstencích zároveň, takže prstenec neurčí.
- `qokedy`→`qokeedy`, `qokain`→`qotain`, `oty`→`qoty` nevyjdou vůbec: slova s `q` nemají v tomhle tvaru způsob nebo mají jediný.
- Mez: 73 dvojic je málo a rozdání jich dá skoro stejně; jedno zapojení, tři kusy. Je to „slabé“, ne „vyloučeno“.

Výpis: `moved_six_pages_run.txt` (tabulky dvojic leží ve větvi `kroky`, `data/results/2026-11-10_small_steps/near_pairs_six_pages*.tsv`).

## Soubory

- `moved_six_pages_run.txt`: blízké dvojice sousedů a kus kola, kterým se liší, text proti dvaceti rozdáním.
- `dealt_six_pages_run.txt`: text a dvacet rozdání slov po stránkách, tytéž počty.
- `heads_six_pages_run.txt`: každé slovo čtené jako hlava a zbytek, s diskem, který se mezi nimi otočil.
- `misses_six_pages_run.txt`: každé slovo bez způsobu s tím, co by ho napsalo.

- `read_f80r_wiring_1220_run.txt`, `read_f85r1_wiring_1220_run.txt`, `read_f85r2_wiring_1220_run.txt`: další stránky řádek po řádku.

- `benches_four_pages_run.txt`: každá lavice čtyř stránek s tím, co zbylo před ní a za ní.

- `wirings_f66r_run.txt`, `wirings_f66r_most2_run.txt`: šestnáct zapojení, tři a dva kusy.
- `read_f66r_wiring_1220_run.txt`: celá stránka řádek po řádku.
