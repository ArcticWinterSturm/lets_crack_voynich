# 2026-12-05 homofon_reader

```toml
jmeno = "homofon_reader"
datum = 2026-12-05
co = "Čtečka mnoho-na-1: každé slovo nese jedno písmeno určené třídou slova (kmen N4 + úprava, nebo typ slova), K nejčastějších tříd se skládá do 17 písmen; klíč hledaný na lichých stránkách úseku, čtení sudých stránek přes baterii"
otazka = "Dá se souvislý úsek jedné ruky přečíst jako jazyk, když každé slovo nese jedno písmeno a K = 48 nebo 64 nejčastějších tříd slov stojí mnoho-na-1 za 17 písmen?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložených stránkách; vedle vlastní hodnota čtečky `order` (trigram minus unigram na odložené písmeno), která nerozhoduje"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním klíče a vlastním během řešiče: `line` (slova uvnitř řádku v novém pořadí, první a poslední na místě), `deal` (třídy rozdané mezi typy slov při zachovaných velikostech tříd); doplněk `all` (celý úsek zamíchaný), na kterém verdikt nestojí"
kontrola = "sonda síly a brána se zasazeným textem před rukopisem: latina na tvaru rukopisu projde od 12 stran (4 481 a 5 589 slov), na 3 stranách a na 376 slovech ne; osa „slova mimo K jako společná třída“ neprojde nikdy"
skript = "workbench/b0/2026-12-05_homofon/homofon_run.py (společné homofon_common.py; ukázka homofon_show.py); komponenty scripts/box/battery/many_to_one.py, scripts/box/control/line_nulls.py, scripts/box/plaintext/folded17.py"
commit = "viz git log"
verdikt = "ne (na 12 stranách ruky 2 a ruky 3, osa „vynechat“, latina; italština, okcitánština a středohornoněmčina na K64): žádný z 11 registrovaných pohledů nečte, obě ruce leží v nulách; f57r + f66r a délky 1 000 až 1 500 slov nerozhodnuto (brána tam neprošla, neměřeno)"
vysledek = "rukopis: C nad všemi 20 losy obou nul a zároveň E nad všemi 20 losy ani v jedné z 22 buněk; z proti `line` u C −1,4 až +2,5, u E −0,9 až +2,1 (nejslabší poznaný plant: C 3,9 a 5,2, E 1,4 a 1,6). Ruka 2 leží při horním kraji nul (C nad 16 až 20 losy `line` v 7 z 8 latinských pohledů), ruka 3 uprostřed (0 až 11)"
fakta = ["I419"]
soubory = ["registration.json", "registration_void_1.json", "probe.jsonl", "gate.jsonl", "manuscript.jsonl", "verdict_run.txt", "show_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev homofon_1205), 5. 12. 2026"
```

**Odkud zadání.** Zadání převzaté přes vnější čtenářku, znění neověřeno. Na pozadí stojí: F27 / F29 / F30 (tabulka typ slova → písmeno s volným klíčem nic nad zamíchaným textem), I117 (7 000 typů), I398 (slovo za slovo po jednotkách), I386 / I397 (k čemu je slepá nula `words`), I412 (úprava slova unese ~0,4 písmene na slovo). Nové tu je jen pevné malé K a klíč mnoho-na-1 do 17 písmen.

**Otázka.** Slovo → třída → písmeno. Třída je dvojice (kmen N4, úprava) podle `workbench/b0/2026-12-04_kmen/stem_common.py` (úprava = předpona, běhy `e`, konec), nebo celý typ slova. K nejčastějších tříd nese písmena abecedy `a b c d e f g i l m n o p r s t u` (`j y` → `i`, `v w` → `u`, `k q` → `c`, `x z` → `s`, bez `h`), víc tříd smí nést totéž písmeno.

## Jak se čte

- **Text** jen z `box.sources`, první čtení slova (`ch`, `sh` znaky kola, lavice s vysokým znakem jedna jednotka). Ruka 2: f75r až f80v (12 stran složky s lázněmi, 4 481 slov). Ruka 3: f103r až f108v (12 stran oddílu s hvězdami, 5 589 slov); ruka 3 ve složce s lázněmi žádnou stránku nemá.
- **Dělení** po stránkách střídavě: 1., 3., 5. … stránka úseku je učení, 2., 4., … odložená část. K tříd je K nejčastějších tříd učení. Slovo odložené části, jehož třída mezi nimi není, je slovo mimo K jako každé jiné (pravidlo stejné pro rukopis, plant i nuly).
- **Osy** (16): K 48 / 64; jednotka dvojice / typ; slova mimo K vynechat / jedna společná třída s vlastním písmenem; se sjednocením `e o d y` → `e d y` (vyjmuté vložené `o`, pravidlo sondy `2026-12-04_vlozene_o`) / bez.
- **Hledání** (`box.battery.many_to_one`): skóre = trigram jazyka nad písmeny + kanál homofonů (třída podle své četnosti mezi třídami téhož písmene); 20 startů, žíhání po jednom tahu (100 teplot, 40 tahů na třídu), stoupání, 10 kopanců. Stejný rozpočet pro rukopis, planty i každý los každé nuly.
- **Konec je baterie.** Odložená písmena jdou jako `decrypt.Reading` (úsek = odložená stránka, každé přečtené slovo rukopisu je slovo o jednom místě) do `decrypt.solve(shifts=False)`, který 17 tříd písmen volně přeznačí (pořadí abecedy je věc řešiče), a `decrypt.segment`. Na samotném textu ještě `decrypt.measure(null="words")`.
- **Jak se vyrovnávám se slepotou nuly `words`** (I386 / I397): tam nula `words` nechává řešiči celá latinská slova. Tady má každé slovo jedno místo, takže `words` rozhází jednotlivá písmena: slepá není, je naopak shovívavá (projde jí jakékoli pořadí). Verdikt proto stojí na nulách tohoto pokusu, které drží slova každého řádku a jdou toutéž cestou včetně řešiče.
- **Plant** (`homofon_common.planted`): odložený text jazyka zapsaný na tvar rukopisu. Homofony jsou K nejčastějších tříd úseku se svými četnostmi; písmena dostanou tak, aby součty seděly na jazyk. Slovo úseku, které je v K, nese další písmeno; slovo mimo K zůstává, jak ho má rukopis. Řádky, stránky, místa slov mimo K i entropie tříd jsou rukopisné (ruka 2, K48: 5,30 bitu rukopis, 5,26 plant). Opakované písmeno píše táž třída a slovo se navíc zdvojuje tak často, aby podíl stejných sousedů mezi čtenými slovy seděl na rukopis (ruka 2: rukopis 0,054, plant 0,048). Podoby: třída losovaná četností (`free`) / přednostně nejbližší po třídě před ní na pevném kruhu (`near`); čistý / 5 % lokálních chyb (půl špatná třída, půl prohozené sousední slovo).

## Sonda síly a brána

Sonda (`probe.jsonl`, jen hledání a nula `line`, latina; „projde“ = `order` nad všemi 20 losy a z ≥ 5):

| délka | osa mimo K | ruka 2 | ruka 3 | písmen zpět | odložených písmen |
|---|---|---|---|---|---|
| f57r + f66r, 376 slov | vynechat | 0 z 8 | | 0,00 až 0,35 | 20 až 25 |
| f57r + f66r, 376 slov | společná třída | 0 z 8 | | 0,00 až 0,21 | 87 |
| 3 strany, 1 303 / 1 434 slov | vynechat | 1 z 8 | 0 z 8 | 0,24 až 0,91 | 149 až 220 |
| 6 stran, 2 345 / 2 689 slov | vynechat | 6 z 8 | 1 z 8 | 0,22 až 0,90 | 418 až 554 |
| 12 stran, 4 481 / 5 589 slov | vynechat | 8 z 8 | 8 z 8 | 0,91 až 1,00 | 941 až 1 145 |
| 3, 6 i 12 stran | společná třída | 0 z 8 | 0 z 8 | 0,00 až 0,34 | 324 až 2 817 |

Brána přes baterii (`gate.jsonl`, obě nuly; 45 buněk):

- **376 slov:** ne. Písmen zpět 0,09, odložená část 23 písmen, C a E pod mediánem nul. **f57r + f66r se jako samostatný text neměří.**
- **3 strany:** ne. U ruky 2 hledání klíč vrátí (0,92), ale baterie na 149 písmenech nevidí (E nad 3 a 1 z 20 losů). **Délky 1 000 až 1 500 slov z původního zadání brána nepoznala**, verdikt se pro ně nedává.
- **12 stran, „vynechat“:** základní plant přečten v 16 ze 16 buněk (C −3,53 až −3,98 proti nulám kolem −4,6; E 0,50 až 0,70 proti 0,42). Podoby `near` a 5 % chyb: 11 z 12 (ruka 2, K48, `free` s chybami: E nad 19 z 20 losů `deal`). Jiné jazyky: ruka 2 6 z 6, ruka 3 jen K64 (u K48 E nad 19 z 20). Proto jsou italština, okcitánština a středohornoněmčina registrované jen na K64.
- **12 stran, „společná třída“:** ne (písmen zpět 0,22 a 0,07; C nad 18 a 15 losy). Ta osa si odporuje sama: slova mimo K jsou 41 až 59 % slov, takže by text měl skoro polovinu písmen stejnou; latinu tak zapsat nejde a plant jí nese zprávu jen ve slovech v K. Na rukopisu se nepouští.

> !! **Změna pravidla brány, udělaná na plantech před registrací a před rukopisem.** Do kódu jsem předem dala pravidlo z `2026-11-24_wordwise_units`: přečteno = C i E nad všemi losy a z ≥ 5 proti oběma nulám. Na plantech se ukázalo, že E stojí nad všemi 20 losy, ale s malým z (losy E mají velký rozptyl): pravidlo by přečetlo 7 ze 16 základních plantů, přestože se klíč vrací z 0,91 až 1,00. Vzala jsem pořadové pravidlo: **přečteno = C i E nad všemi 20 losy obou nul**. Falešný průchod odhadnutý z uložených losů (každý los jako text proti ostatním losům obou nul): 4 z 1 680. Staré pravidlo zůstává v každém řádku jako `read_z5`.

## Registrace

`registration.json` (sha256 `e424f716…`, zapsaná po bráně a před prvním během na rukopisu, s otisky osmi souborů a čtecí vrstvy; běh rukopisu ji ověřuje a po změně souboru odmítne). `registration_void_1.json` je neplatná: shell z její poznámky vymazal jedno slovo; pravidla, buňky i otisky má stejné a rukopis pod ní neběžel.

Verdikt předem: „čte“ = pohled (osa × jazyk) přečtený v obou rukou a každé z (C a E proti `line` a `deal`) aspoň takové, jaké má na té ruce nejslabší plant, který brána poznala; „ne“ = ruce přečtené nejsou a brána plant téhož pohledu, ruky a délky poznala; „nerozhodnuto“ = brána tam neprošla, a takové osy a délky se na rukopisu nepouštějí. Pohledů je 11 (8 os „vynechat“ v latině, tři další jazyky na K64), každý potřebuje obě ruce.

## Rukopis

`manuscript.jsonl`, `verdict_run.txt`; 22 buněk. Text | z proti `line` / `deal` | nad kolika z 20 losů:

| pohled | ruka 2 C | ruka 2 E | ruka 3 C | ruka 3 E |
|---|---|---|---|---|
| K48 dvojice, latina | −4,52 \| +0,8 / +1,9 \| 18 / 20 | 0,45 \| +0,7 / +0,7 \| 18 / 19 | −4,73 \| −0,1 / +0,4 \| 8 / 15 | 0,39 \| −0,2 / −0,4 \| 8 / 6 |
| K48 dvojice se sjednocením | −4,57 \| +1,1 / +1,4 \| 18 / 20 | 0,45 \| +0,9 / +0,6 \| 20 / 16 | −4,74 \| −0,2 / +0,8 \| 8 / 17 | 0,44 \| +0,7 / +0,6 \| 16 / 16 |
| K48 typ | −4,60 \| +0,6 / +1,6 \| 17 / 20 | 0,43 \| +0,3 / +0,6 \| 16 / 16 | −4,81 \| −0,5 / −0,2 \| 5 / 6 | 0,44 \| +0,7 / +0,5 \| 16 / 14 |
| K48 typ se sjednocením | −4,47 \| +2,5 / +2,5 \| 20 / 20 | 0,42 \| +0,4 / +0,0 \| 14 / 10 | −4,73 \| +0,1 / +0,5 \| 11 / 16 | 0,43 \| +0,5 / +0,1 \| 15 / 11 |
| K64 dvojice, latina | −4,65 \| +0,6 / +0,8 \| 16 / 17 | 0,44 \| +1,0 / +0,2 \| 17 / 13 | −4,82 \| −1,4 / −0,2 \| 0 / 9 | 0,43 \| +1,0 / +0,6 \| 18 / 17 |
| K64 dvojice se sjednocením | −4,63 \| +1,3 / +1,4 \| 19 / 19 | 0,41 \| +0,2 / +0,0 \| 11 / 10 | −4,80 \| −1,0 / +0,1 \| 2 / 12 | 0,40 \| −0,3 / −0,4 \| 8 / 5 |
| K64 typ | −4,77 \| −0,9 / −0,2 \| 3 / 4 | 0,39 \| −0,7 / −0,5 \| 3 / 5 | −4,84 \| −0,8 / −0,5 \| 3 / 3 | 0,37 \| −0,9 / −1,5 \| 3 / 1 |
| K64 typ se sjednocením | −4,59 \| +0,9 / +1,2 \| 20 / 20 | 0,41 \| +0,0 / −0,2 \| 10 / 8 | −4,83 \| −0,6 / −0,2 \| 5 / 6 | 0,39 \| −0,1 / −0,7 \| 9 / 3 |
| K64 dvojice, italština | z +0,1 / +0,3 \| 11 / 12 | z −0,6 / −0,5 \| 7 / 7 | z −0,6 / −0,2 \| 3 / 9 | z +0,8 / +1,1 \| 18 / 19 |
| K64 dvojice, okcitánština | z −0,1 / +0,1 \| 8 / 10 | z +2,1 / +1,7 \| 20 / 20 | z −1,4 / −0,5 \| 0 / 7 | z +0,2 / +0,0 \| 13 / 10 |
| K64 dvojice, středohornoněmčina | z −0,3 / +0,3 \| 9 / 12 | z −0,1 / −0,4 \| 9 / 6 | z −0,6 / +0,1 \| 2 / 14 | z +1,7 / +1,9 \| 20 / 20 |

Nejslabší plant, který brána poznala (z): ruka 2 C 3,9 / 2,4 a E 1,4 / 1,7; ruka 3 C 5,2 / 3,0 a E 1,6 / 1,1. Planty mají C −3,5 až −4,0 a E 0,50 až 0,70.

**Verdikt podle registrace: ne.** Doslova: „no: the hands are not read and the gate read the plant of that axis, language, hand and length“. Čte 0 z 11 pohledů. Platí pro 12 stran každé ruky, osu „vynechat“ a čtyři jazyky hledání; pro f57r + f66r a pro úseky 1 000 až 1 500 slov je to **nerozhodnuto** (měřidlo je na té délce slepé).

- **Levnější vysvětlení napřed:** kolik dá samotné rozložení četností K tříd bez pořadí, říká nula `all`. Ruka 2, K48: text C −4,52, `all` −4,66, `line` −4,62; E 0,45 / 0,41 / 0,41. Ruka 3: text −4,73, `all` −4,65, `line` −4,72; E 0,39 / 0,43 / 0,40. Nuly `all` a `line` leží na sobě: skoro všechno, co baterie v rukopisu vidí, dají četnosti tříd, a klíč mnoho-na-1 je srovná s latinou zadarmo (C kolem −4,6 a E kolem 0,41 má i úplně zamíchaný text).
- **Ruka 2 není přesně uprostřed nul.** C je nad 16 až 20 losy `line` v 7 z 8 latinských pohledů a vlastní `order` nad 17 až 20 losy v 7 z 8; ruka 3 leží uprostřed. Posun je malý (C o 0,04 až 0,21 bitu nad mediánem nuly, plant o 0,7 až 1,0) a nedrží v E. Je to pořadí slov uvnitř řádku ruky 2, které nula `line` ruší; jazyk podle baterie ne.
- **Baterie na samotném čtení** (`measure(null="words")`, shovívavá nula): ruka 2 K48 C z 2,1, E z 1,1, nejlepší jazyk ve 27 „katalánština“ z 2,3; ruka 3 C z 0,1, E z 0,0. Nejlepší jazyk je v každé buňce jiný (katalánština, navarrština, dolnoněmčina, leonština, lombardština …), z 0,8 až 2,5.
- **Co řešič píše** (ruka 2, K48, odložené stránky): „iaacummiariucercdstueecsiusespsueruascuiitseetaaurauemauuuseeoacuuenenaraieieis…“. Podíl písmen v latinských tvarech o 3 a více písmenech 0,45 (nuly 0,41, plant 0,54).

## Nález o zadání: dvě osy jsou skoro prázdné

- **Jednotka.** Dvojice (kmen N4, úprava) a typ slova dávají skoro tytéž třídy: ruka 2 (3 strany) 452 proti 454, ruka 3 665 proti 667, f57r + f66r 282 proti 282. Úprava spolu s kmenem slovo určuje až na `f` / `p`. „Dvojice“ a „typ“ nejsou dva pohledy, ale skoro jeden dvakrát.
- **Sjednocení `e o d`.** V ruce 2 mezi K nejčastější třídy nesáhne (pokrytí K48 0,537 s ním i bez něj); v ruce 3 zvedne pokrytí z 0,414 na 0,421. Slova na `-eody` v lázních a hvězdách mezi častými nejsou.

## Ukázka na slovech

`show_run.txt`. f57r a f66r nejsou stránky rukou, na kterých se klíče hledaly: klíč je třída → písmeno a čte každé slovo, jehož třída je mezi K; ostatní jsou mimo K (`.`). Na f57r + f66r se nehledalo. Písmena jsou třídy písmen (řešič je přeznačuje), ne tvrzení, že `a` je a. Vedle klíč jednoho losu nuly `line` téže buňky.

Klíč ruky 2 (K48, dvojice, latina; nejvyšší nejnižší z ruky 2, 0,69):

```
f66r.54   slovo      třída (kmen + úprava)   klíč  nula
          qokeeody   keoy + qo/e2/dy         .     .
          qokeody    keoy + qo/e1/dy         .     .
          qokeody    keoy + qo/e1/dy         .     .
          qokar      kar + qo/e-/-           u     n
          sheky      sheky + -/e1/y          .     .
          qokeeody   keoy + qo/e2/dy         .     .
          okedy      ky + o/e1/edy           .     .
          kodary     kodary + -/e-/y         .     .
          klíč: ...u....      nula: ...n....
f57r.1    poeeockhey odain cheop sheody shocfhey dy sheep sheody eodam
          klíč: .....t...     nula: .....r...        (jen `dy`)
f57r.2    daiir air chety cheo ckhy chockhy cheotey sh kchey s odaiin shey
          klíč: ...........i  nula: ...........e     (jen `shey`)
f57r.3    qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
          klíč: ...m....      nula: ...d....         (jen `sheey`)
f57r.4    dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s
          klíč: .........     nula: .........
f57r.5    qokcho daiin cheeodam
          klíč: .e.           nula: .i.              (jen `daiin`)
```

Klíč ruky 3 (K48, typ se sjednocením, latina; nejvyšší nejnižší z ruky 3, 0,07), kde se `qokeody` čte jako třída `qokedy`:

```
f66r.54   qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
          klíč: tssr.tu.      nula: orro.ou.
f57r.1    klíč: ...e...e.     nula: ...e...e.        (`sheody` dvakrát)
f57r.3    qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
          klíč: t.suue..      nula: o.rtui..
```

Klíč lázní ze 49 slov těchto šesti řádků přečte 5. Ne proto, že by nesedělo písmeno, ale proto, že slova na `-eody` nejsou mezi 48 třídami lázní vůbec. Se sjednocením se řádek `f66r.54` přečte jako „t s s r . t u .“: žvatlání přepsané do písmen, stejně jako u I398.

## Kde se to láme a jedna hypotéza z místa textu

- Čtečka stojí na tom, že třída slova je stálá jednotka napříč stránkami. `f66r.54` ukazuje, že není: `qokeeody qokeody qokeody qokar sheky qokeeody` má v lázních dvojče `f75r.38` `qokeedy qokeedy qokedy qokedy qokeedy ldy`. Po vyjmutí `o` je to tentýž rám (dvě `e`, jedno, jedno, …, dvě `e`), jen f66r má před `dy` na každém slově `o` a lázně na žádném.
- > ?? Hypotéza (moje, neměřená): vložené `o` před `dy` není součást jednotky, která by nesla písmeno, ale nastavení úseku; jednotka je kmen s počtem `e`, a žvatlavý rám `ee e e … ee` je táž posloupnost kroků psaná na f66r s `o` a na f75r bez něj. Zkouška na místě, ne statistika: vzít rám `f75r.38` a `f66r.54` slovo po slově a ve VM najít nastavení, při kterém tentýž program o třech krocích napíše oba řádky a liší se jen jedním přepínačem (`o` před `dy`); pak totéž beze změny o řádek níž (`f66r.55`, `f75r.39`). Kdyby přepínač musel být jiný pro každé slovo, hypotéza padá.

## Co jsem neudělala nebo zúžila

- **Délka.** Zadání chtělo 1 000 až 1 500 slov na ruku; brána tam neprošla, verdikt je pro 12 stran (4 481 a 5 589 slov). Bránu přes baterii na 6 stranách jsem nepouštěla (jen sondu).
- **Ruka 3** není ze složky s lázněmi (nemá tam stránku), ale z hvězd.
- **f57r + f66r** neměřeno (brána na 376 slovech neprošla); ukázka je čte cizími klíči.
- **Nula držící oba sousedy přes `dealt_values`** z prvního znění zadání není: opravené zadání ji nahradilo nulami `line` a `deal`. `dealt_values` by rozdávalo úpravu mezi slovy téhož kmene; u jednotky, která je skoro typ slova, by to byla skoro nula `deal`.
- **Jiné jazyky** než latina jen na K64 dvojice; baterie (řešič a slovník) je latinská, ostatní jazyky vidí jen její test A.
- **Jedno semínko** hledání na buňku, jeden plant na buňku brány. Pravidlo „nad všemi 20 losy“ má rozlišení 1 / 21.
- **Úsek jako jeden klíč:** klíč je jeden na 12 stran. Klíč, který se mění po stránce nebo odstavci (nastavení kola), tahle čtečka nevidí; to je mez verdiktu, ne jeho část.
- 17 písmen a skládání jazykového modelu: nápad převzatý ze sondy jiné agentky (`disc_offset_unrotator.py`), napsaný znovu jako `box.plaintext.folded17` s testy; její čísla nepoužita.

## Jak to pustit

Z `data/`, jeden proces; každý příkaz zpracuje buňky, které v `.jsonl` ještě nejsou, a po `--minutes` skončí (pustit znovu):

```
X="PYTHONPATH=../scripts:../workbench/b0/2026-11-25_poradi:../workbench/b0/2026-12-04_kmen:../workbench/b0/2026-12-05_homofon"
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py probe
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py gate --pages 12 --short
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py register --pages 12 --note '...'
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py manuscript
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_run.py verdict > results/2026-12-05_homofon_reader/verdict_run.txt
env $X ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-05_homofon/homofon_show.py > results/2026-12-05_homofon_reader/show_run.txt
```

Testy: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/battery/test_many_to_one.py tests/box/test_control_line_nulls.py -q` z kořene s `PYTHONPATH=scripts` (11), a z `data/` s cestami výš `../workbench/b0/2026-12-05_homofon/test_homofon_common.py` (9). Po změně `many_to_one_native.c` znovu postavit: `python -c "from box.battery import many_to_one; many_to_one.build()"`.

Výpočet: sonda 57 min, brána 175 min, rukopis 121 min, jeden proces; asi 5,9 jádro-hodiny (x86).
