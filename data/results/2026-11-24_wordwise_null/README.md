# 2026-11-24 wordwise_null

```toml
jmeno = "wordwise_null"
datum = 2026-11-24
co = "Holá hodnota E 0,60 až 0,62, kterou v rodinách untwist_sweep a untwist_tongues mají na rukopisu členové bez pootočení (`cut:… none`), souzená dvěma nulami, které vidí šifru slovo za slovo; nuly doplněné do `box.battery.decrypt` (`inside`, `chain`)"
otazka = "Je holá E 0,60 až 0,62 u členů `none` rukopisu čtení, nebo past (krátké symboly dají krátká latinská slova i z nesmyslu)?"
mira = "holé C_latin, d2, E_covered, E_bits a `long` (podíl písmen v latinských tvarech o 4 a více písmenech) po cestě člena: hledání řádků symbolů (untwist.searched, latina, trojice, 20 startů) a řešič baterie (decrypt.solve, jeden klíč, celý text jeden úsek); z proti nule (decrypt.z_against) a pořadí mezi losy; přečteno = C i E z >= 5 proti oběma nulám (zapsáno předem)"
nula = "týmž kódem, 20 losů každá, losovaná na symbolech před hledáním: `inside` (symboly uvnitř každého slova v novém pořadí) a `chain` (každý symbol losovaný podle symbolu před ním, zvlášť uvnitř slova a přes mezeru; délky slov drží)"
kontrola = "předpověď v `wordwise_null_plan.txt` před během. Kladná: latina slovo za slovo bez stavu přečteno (nižší z 13,9; nad 20 z 20 losů obou nul ve všech mírách); zasazená latina člena (tvar rukopisu, přes hranice slov, bez výplně, bez chyb písaře; 1,00 písmen zpátky) nad 20 z 20 losů obou nul v C, E, E_bits i `long`, z proti `chain` E 6,2 a C 4,2 (pod prahem 5: podle pravidla zapsaného předem těsně nepřečteno). Záporná: šum nepřečteno (z −2,4), text z řetězu dvojic nepřečteno (z proti `chain` −1,2). Texty mezí na cestě záměny: próza přečteno (12,7), šum ne, maďarština ne (E z 0,0), slabiky po 200 ne"
skript = "workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py; nuly scripts/box/battery/decrypt.py (Reading.shuffled_inside, Reading.drawn_by_pairs), testy tests/box/battery/test_decrypt.py"
commit = "viz git log"
verdikt = "ne: rukopisní členové `none` nejsou nad nulou `chain` tam, kde zasazená latina je; holá E 0,60 je past, dá ji každý text se stejnými dvojicemi symbolů"
vysledek = "rukopis (dva nejvyšší členové a jeden z mediánu): E 0,600 / 0,608 / 0,593 proti mediánu nuly `chain` 0,587 / 0,607 / 0,596, z +0,5 / 0,0 / −0,1; C z +0,3 / +0,3 / +0,8; nad 15 / 11 / 9 z 20 losů. Zasazená latina téhož člena: E 0,826 proti 0,588 (nejvyšší los 0,622), z +6,2, nad 20 z 20. Písmena v tvarech o 4 a více písmenech: rukopis 0,34 až 0,38, jeho nula `chain` 0,36 až 0,39, zasazená latina 0,70. Holá E týchž uložených řádků se jen semínkem řešiče hýbe až o 0,11 (hodnoty 0,52 až 0,65); odstup nejvyšších členů od mediánu je 0,06"
fakta = ["I397", "I386"]
soubory = ["wordwise_null_plan.txt", "wordwise_null_run.txt", "wordwise_null_part0.jsonl", "wordwise_null_part1.jsonl", "wordwise_null_limits.jsonl", "wordwise_null_fitted.jsonl", "wordwise_null_spread.jsonl"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree slovo_1124), 24. 11. 2026 07:34 CET"
```

**Otázka.** RemoteFox 20. 11. 2026: „jak doprdele poznate ze jste neco nasly nebo ne?“; 13. 11.: „chci mit potvrzene ze to budeme schopni najit kdyz to najdeme“. Baterie s nulou `words` (slova řádku v jiném pořadí) nepozná ani dokonale přečtenou latinu, když šifra drží slovo otevřeného textu jako slovo šifry (`data/results/2026-11-24_battery_limits/`). Členové bez pootočení jsou přesně taková šifra a v obou rodinách drží nejvyšší holou E rukopisu (0,59 až 0,62; zasazená latina, která se vrátí, 0,74). Otázka je jedna: je to čtení, nebo past.

**Cesta** (táž pro text i každý los nuly). Text jsou řádky slov ze symbolů; u těchto řezů je slovo první a druhý kus (`cut:Pbt|Beaidy`: 7 638 symbolů 85 druhů, 2 848 slov, z toho 1 958 o dvou symbolech, 813 o čtyřech). Hledání položí každý symbol na jeden ze 17 řádků, místa jdou do řešiče baterie a do testů. Nula se losuje na symbolech před hledáním, takže každý los je na latinu laděný stejně jako text.

**Výsledek** (`wordwise_null_run.txt`; text | medián nuly `chain` | z | nad kolika z 20 losů):

| text | C_latin | E_covered | `long` (tvary ≥ 4) | přečteno |
|---|---|---|---|---|
| latina slovo za slovo (kontrola) | −3,151 \| −3,817 \| +13,9 \| 20 | 0,818 \| 0,525 \| +20,8 \| 20 | 0,691 \| 0,272 \| +33,7 \| 20 | ano |
| zasazená latina člena `Pbt\|Beaidy` | −3,154 \| −3,511 \| +4,2 \| 20 | 0,826 \| 0,588 \| +6,2 \| 20 | 0,697 \| 0,371 \| +10,8 \| 20 | těsně ne (C z 4,2) |
| šum (symboly člena v náhodném pořadí) | −4,911 \| −4,786 \| −2,0 \| 0 | 0,371 \| 0,413 \| −2,4 \| 0 | 0,130 \| 0,149 \| −1,5 \| 0 | ne |
| text z řetězu dvojic | −3,461 \| −3,470 \| +0,1 \| 13 | 0,557 \| 0,595 \| −1,2 \| 1 | 0,324 \| 0,365 \| −1,0 \| 2 | ne |
| rukopis `cut:Pbt\|Beaidy none` (nejvyšší v untwist_tongues, uložená E 0,617) | −3,461 \| −3,490 \| +0,3 \| 11 | 0,600 \| 0,587 \| +0,5 \| 15 | 0,341 \| 0,364 \| −0,7 \| 4 | ne |
| rukopis `cut:tBea\|idcy none` (nejvyšší v untwist_sweep, uložená E 0,615) | −3,360 \| −3,405 \| +0,3 \| 13 | 0,608 \| 0,607 \| 0,0 \| 11 | 0,361 \| 0,388 \| −0,7 \| 5 | ne |
| rukopis `cut:PbtB\|eicy none` (medián, uložená E 0,555) | −3,437 \| −3,525 \| +0,8 \| 19 | 0,593 \| 0,596 \| −0,1 \| 9 | 0,379 \| 0,366 \| +0,5 \| 13 | ne |

Proti nule `inside` stojí rukopis výš (C z 7,0 až 10,6, E z 4,5 až 5,9), ale stejně tam stojí i text z řetězu dvojic (C z 9,9, E z 4,2): říká to jen, že dvojice symbolů ve slově mají pořadí. Proto se soudí proti oběma nulám.

- **Rukopis je od svého řetězu dvojic k nerozeznání.** E, C, skóre hledání i rozložení délek latinských tvarů má stejné jako text, který ze symbolů rukopisu drží jen dvojice. Zasazená latina ve stejném tvaru nad tím stojí celá (nad všemi 20 losy, E o 0,24 výš).
- **Rozložení délek tvarů** (podíl písmen podle délky latinského tvaru, do kterého E text rozdělí; text / medián nuly `chain`): rukopis `Pbt|Beaidy` mimo tvary 0,15 / 0,14, tvary o 2 písmenech 0,25 / 0,27, o 3 0,26 / 0,23, o 4 0,22 / 0,23, o 5 0,10 / 0,10, o 6 a více 0,02 / 0,03. Zasazená latina má v tvarech o 6 a více písmenech 0,48 (nula 0,03).
- **Co řešič čte na f66r** (první řádek textu je v tomhle čtení `f66r.50`; zadání jmenovalo `.54` a `.55`, vypsané jsou oboje):
  - `Pbt|Beaidy`: `.50` „inal is is otim opeb eg is orig itatum“, `.51` „ud epen isat it in is it in is“, `.54` „is id id it epec is in esab“, `.55` „is oraper id oped ir acec er amil“
  - `tBea|idcy`: `.50` „more gi gi romo domi li gu capo corapo“, `.51` „ne doci sore sa ci si sa ci so“, `.54` „pi ni ni se dosi pi ci moru“, `.55` „pi codosi ni doni si lisi co tete“
  - `PbtB|eicy`: `.50` „cosa pa me noco nume pe do nido tusido“, `.51` „di tume rusi ti te ra ri te ro“, `.54` „ra re re ri tume ra te mosu“, `.55` „ca nosuma te nume ra leme fo sipa“
  - text z řetězu dvojic čte stejným hlasem: „rise de to lana gime co lu limi cumano / pi tuos rise to ta ti se ca tu“.
- **Holá E není pevné číslo.** Uložené řádky patnácti členů (šest nejvyšších z každé rodiny, tři z mediánu) znovu řešičem s pěti semínky: táž čtení dají 0,518 až 0,627 (`btB|eaicy`), 0,544 až 0,641 (`bt|Beidcy`); členové z mediánu (uložená E 0,555) tady 0,54 až 0,62. Pořadí „šest nejvyšších“ je výběr z rozptylu řešiče.

**Texty mezí na cestě záměny** (`meze_battery_limits.py` z větve `meze_1124`, bez hledání, `decrypt.measure` s novými nulami, 20 losů, celý text jeden úsek; nižší z přes C a E a obě nuly):

| text | `inside`: C z, E z | `chain`: C z, E z | přečteno |
|---|---|---|---|
| prose | 28,7; 12,7 | 16,1; 21,3 | ano |
| noise | 0,1; 0,0 | −1,7; −0,1 | ne |
| hungarian | 26,7; 2,0 | 6,8; 0,0 | ne |
| syll200 | 8,3; 2,4 | −0,3; 0,8 | ne |

Próza, kterou nula `words` neviděla (C z 0,2, E z 0,2), je nad novými nulami přečtená. Maďarština má C nad oběma nulami (má vlastní stavbu slov), ale E na nule: latinské tvary v ní nejsou. Nové nuly ji tedy za latinu nevezmou, na rozdíl od nuly `words` na cestě přes hranice slov.

**Nuly v komponentě.** `decrypt.NULLS` má navíc `inside` a `chain` (`measure(null=…)`, `Reading.null`); `dealt` a `words` beze změny, výchozí je dál `dealt`. Registrace běžící rodiny `last_orders` se nepohnula (hashuje `untwist.py` a čtecí vrstvu, ne `decrypt.py`; před změnou i po ní `726c05e4867400d3`).

**Meze.**
- Dva nejvyšší členové (po jednom z každé rodiny) a jeden z mediánu, ne dvanáct a tři: text a jeho 40 losů stojí 13 minut jádra. Zasazená latina a záporné kontroly jen na řezu `Pbt|Beaidy` (zasazený text vychází v uložených výsledcích u všech řezů stejně, 0,7401).
- Pro řezy obou rodin hledání trojicemi (untwist_tongues); untwist_sweep hledal dvojicemi a zasazená latina se mu u těchto řezů nevrátila (0,05 až 0,24).
- Řešič dostal celý text jako jeden úsek, rodiny řádek jako úsek (řešič jde přes úseky ve smyčce, 110 s proti 2,3 s). Holá E se tím hýbe: zasazená latina 0,826 tady, 0,740 v uložených výsledcích; rukopis 0,600 tady, 0,617 uložená.
- Zasazená latina podle pravidla zapsaného předem těsně neprošla v jedné ze čtyř buněk (C proti `chain` z 4,2): nula C má u ní rozpětí 0,19 bitu, text je 0,25 bitu nad nejvyšším losem. Práh 5 je převzatý z `round_trip` (tam 3 losy nuly `words`); neměnila jsem ho po běhu, vedle něj je pořadí mezi losy.
- Jedno semínko. Výsledek je záporný, opakování s jiným semínkem zadání chtělo jen pro kandidáta.
- Čekala jsem, že nula losovaná až na místech, která hledání našlo, uzná i šum. Neuzná (`fitted`: šum po hledání, C z +0,4 a −1,0, E z −1,6 a −1,6). Losování před hledáním je přísnější cesta, ne nutná.
- Tyhle řezy dělají ze slova dva symboly, takže slovo rukopisu tu nemůže být latinské slovo (to nemá dvě písmena); latina by v nich musela běžet přes hranice slov, a tu nula `words` vidí. Test říká, že holá E 0,60 není čtení. Neříká nic o šifře slovo za slovo s řezem, kde slovo drží tolik symbolů jako latinské slovo písmen.

**Z anomálie.** Rukopis má pod těmito řezy přesně tolik latiny, kolik jeho vlastní řetěz dvojic (první kus → druhý kus → první kus dalšího slova), a o nic víc. Hypotéza (moje, ne jeho): co hledání na členech `none` vidí, je šev (závislost druhého kusu slova na prvním a prvního kusu dalšího slova na druhém), ne text; zkouška by byla tatáž cesta s řezem, kde slovo drží víc symbolů (po jednotkách), proti nule `chain`, kde by se latina slovo za slovo ukázat mohla (kontrola `wordwise` ji tam vidí se z 13,9).

**Soubory.** `wordwise_null_plan.txt` (úlohy a předpověď, před během), `wordwise_null_run.txt` (tabulka), `wordwise_null_part0.jsonl` a `part1.jsonl` (každá úloha: text, 20 + 20 losů, z, čtení), `wordwise_null_limits.jsonl`, `wordwise_null_fitted.jsonl`, `wordwise_null_spread.jsonl`. Výpočet 2 procesy, dohromady asi 2 jádro-hodiny (x86).
