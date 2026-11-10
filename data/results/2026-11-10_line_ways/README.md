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
vysledek = "f66r, 287 slov: se třemi kusy 64 až 93 slov nenapíše žádný způsob, škrtání ubere zhruba polovinu způsobů (zapojení 1,2,2,0: 4 324 na 1 991), slov s jediným způsobem je 26 a po škrtání 58. Řada se uvnitř řádků trhá na 128 až 167 z 255 míst. Ř. 5 je jediný řádek, kde je šest slov za sebou přišpendlených na jediný způsob."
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
- Značka na prstenci 1 se šest slov nehne (stojí na `a` v `qokar`); pod druhou značkou se točí prstenec 4 přes sousední položky `oteeody`, `teodar`, `sheky`.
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

- Ř. 5 je na stránce výjimka: jediné místo, kde kotvy a škrtání určí polohu kola šest slov za sebou.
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

| stránka | slov a úseků | bez způsobu | přetržení uvnitř řádků | s jediným způsobem, před → po | nejdelší řada bez přetržení |
|---|---|---|---|---|---|
| f66r | 287 | 65 | 128 z 255 | 26 → 58 | 7 |
| f80r | 473 | 63 | 173 z 430 | 32 → 80 | 11 |
| f85r1 | 355 | 70 | 146 z 320 | 36 → 64 | 11 |
| f85r2 | 112 | 23 | 39 z 90 | 8 → 13 | 6 |

(f66r je tu bez lavic jako pokynu, jak běžela první; s nimi má 4 lavice navíc jako místa nového nastavení.)

- f80r se drží nejlíp: bez způsobu 13 % a řada se trhá na 40 % míst (f66r 22 % a 50 %).
- Přišpendlené úseky jsou i tam krátké, nejvýš čtyři slova: `shedy qol shedy qokain` (f80r.35), `okchey qoky chedy qokain` (f80r.29). Tam ale žádné slovo nemá jediný způsob samo od sebe; určí je až škrtání.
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

## Soubory

- `misses_six_pages_run.txt`: každé slovo bez způsobu s tím, co by ho napsalo.

- `read_f80r_wiring_1220_run.txt`, `read_f85r1_wiring_1220_run.txt`, `read_f85r2_wiring_1220_run.txt`: další stránky řádek po řádku.

- `benches_four_pages_run.txt`: každá lavice čtyř stránek s tím, co zbylo před ní a za ní.

- `wirings_f66r_run.txt`, `wirings_f66r_most2_run.txt`: šestnáct zapojení, tři a dva kusy.
- `read_f66r_wiring_1220_run.txt`: celá stránka řádek po řádku.
