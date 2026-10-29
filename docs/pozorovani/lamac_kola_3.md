# Druhý lamač s posunem stránky jako neznámou a s mírou váženou proti náhodě (7. 10. 2026)

**Výsledek: zčásti.** Posun stránky se dá najít a s ním se lamač bez znalosti čtvrtiny dostane přesně na čísla případu se známou čtvrtinou, ale spolehlivě jen na nejdelších textech a ne při každém rozdělení řádků (3 případy ze 4 na 48 000 slovech; při jiném rozdělení týchž řádků 64,8 % → 8,1 a 2,4 %). Míra vážená četností jednotky nepomohla: mimo případ, na kterém jsem ji ladila, je horší než míra druhého lamače.

Skript `scripts/archive/wheel_device_solver3.py`, výpis `data/results/2026-10-07_wheel_device_solver3/wheel_device_solver3_run.txt`. Navazuje na `docs/pozorovani/lamac_kola_2.md`. Čísla jsou z výpisu, pokud není řečeno jinak. Na rukopis lamač puštěn nebyl.

## Co se přidalo

**Posun stránky (blok „pages“).** Když lamač nezná čtvrtinu, vidí jen polohu vnitřního kola; zbytek na místě c, napsaný při viděném pootočení t na stránce s posunem z, je jednotka c − t − z. Lamač zná pravidlo (stránka o 30 řádcích má jedno ze čtyř nastavení, o čtvrtinu kola od sebe), nezná nastavení žádné stránky. Postup:

1. Stránky roztřídí do čtyř skupin podle toho, které zbytky při kterém viděném pootočení píší (bez kola; šest začátků z navzájem nejvzdálenějších stránek, bere se nejvěrohodnější roztřídění).
2. Najde kolo úplně bez posunů (rozmazané), podle něj dá skupinám nastavení v nejvěrohodnějším z 24 pořadí a nechá jednotlivé stránky přejít jinam.
3. Hledá kolo s těmi posuny, znovu nastaví stránky, a tak dál, nejvýš pětkrát, dokud se nějaká stránka hýbe.

Kolo se tu hledá mírou druhého lamače beze změny, aby se otázka posunu stránky nemíchala s otázkou míry.

**Míra vážená proti náhodě (blok „frequency“).** Apriorní rozdělení toho, co následuje po jednotce, je úměrné četnosti následující jednotky (α = 300 krát její podíl) a odečítá se věrohodnost jednotek samotných: míra říká, o kolik líp text předpovídají dvojice než četnosti. Opakovaná dvojice váží hodně, když je následující jednotka vzácná, a málo, když je častá. Hledání je stejné jako u druhého lamače, jen ostrov při přesunu smí pustit osminu zbytků, které by dopadly na obsazená místa (bez toho jeden špatně položený zbytek blokoval pravé slití). Čtvrtina je v tomhle bloku známá.

**Parametry.** α a prahy (10 → 1,2 natu) jsem volila na jediném případu: latina, kola málo, 24 000 slov, čtvrtina známá, sudé a liché řádky. Všechny ostatní případy jsou měřené s nimi beze změny. Blok „pages“ žádný nový laděný parametr kola nemá.

## Posun stránky: čtvrtina neznámá

„Stránky“ je podíl stránek s pravým nastavením (až na společný posun; náhoda je 25 %). V posledním sloupci je pro srovnání „správně“ druhého lamače se známou čtvrtinou (z `lamac_kola_2.md`).

| jazyk, kola | slov | stránky | správně | návaznost: přečtené / zbytky / otevřené | zamíchané | minule bez čtvrtiny | se známou čtvrtinou |
|---|---|---|---|---|---|---|---|
| latina, málo | 12 000 | 26,7 % | 0,5 % | 167 / 162 / 767 | −6 | 0,5 % | 16,8 % |
| latina, málo | 24 000 | 100,0 % | 26,9 % | 731 / 233 / 1 027 | 1 | 1,8 % | 26,9 % |
| latina, málo | 47 740 | 100,0 % | 64,8 % | 1 083 / 339 / 1 292 | 0 | 4,0 % | 64,8 % |
| latina, naplno | 12 000 | 51,1 % | 0,0 % | 115 / 115 / 767 | −1 | 0,0 % | 0,0 % |
| latina, naplno | 24 000 | 50,6 % | 1,1 % | 203 / 194 / 1 027 | 1 | 1,0 % | 2,3 % |
| latina, naplno | 47 740 | 25,4 % | 5,6 % | 326 / 285 / 1 292 | 2 | 3,9 % | 90,4 % |
| italština, málo | 12 000 | 26,7 % | 1,2 % | 120 / 103 / 576 | 12 | 1,0 % | 7,9 % |
| italština, málo | 24 000 | 50,6 % | 3,9 % | 202 / 155 / 782 | 5 | 1,9 % | 47,5 % |
| italština, málo | 48 000 | 100,0 % | 35,4 % | 808 / 256 / 1 073 | 4 | 4,1 % | 35,4 % |
| italština, naplno | 12 000 | 26,7 % | 0,0 % | 95 / 95 / 576 | 8 | 0,0 % | 0,0 % |
| italština, naplno | 24 000 | 25,8 % | 0,4 % | 160 / 155 / 782 | −5 | 0,6 % | 1,2 % |
| italština, naplno | 48 000 | 100,0 % | 80,1 % | 809 / 257 / 1 073 | 5 | 5,5 % | 80,1 % |

- **Kde lamač najde nastavení všech stránek, je výsledek do desetiny stejný jako se známou čtvrtinou** (26,9; 64,8; 35,4; 80,1 %). Neznámá čtvrtina tedy sama o sobě není překážka; překážka je najít ji.
- **Najde ji ve 4 případech z 12:** u kol točených málo od 24 000 slov v latině a od 48 000 v italštině, u kol naplno jen v italštině na 48 000. Na 12 000 slovech nikde.
- **Latina naplno na 47 740 slovech neprošla** (25,4 % stránek, 5,6 % správně, se známou čtvrtinou 90,4 %).
- **Kde vázne.** Třídění stránek do skupin bez kola funguje dobře (ve vývojových bězích, které nejsou ve výpisu, vyšly skupiny u kol naplno bezchybně už na 12 000 slovech). Neurčené zůstává, která skupina má které nastavení: jedna z 24 možností. U kol málo to rozhodnou atomy samy nebo rozmazané kolo; u kol naplno se jednotky různých čtvrtin bez kola vůbec nepotkají (posun o 17 míst, vnitřní kolo má 17 poloh), takže pořadí může rozhodnout jen kolo, a kolo se bez pořadí hledá špatně. S pravým kolem v ruce jde nastavení všech stránek najít ze 100 % z jakéhokoli začátku (vývojový běh).

## Míra vážená proti náhodě: čtvrtina známá

| jazyk, kola | slov | správně | každý ostrov vlastní posun | návaznost: přečtené / zbytky / otevřené | zamíchané | řada pozpátku: správně / návaznost | druhý lamač: správně / návaznost |
|---|---|---|---|---|---|---|---|
| latina, málo | 12 000 | 6,3 % | 46,8 % | 294 / 162 / 767 | −3 | 1,0 % / 161 | 16,8 % / 306 |
| **latina, málo (laděno zde)** | 24 000 | 44,0 % | 60,4 % | 821 / 233 / 1 027 | 2 | 1,3 % / 290 | 26,9 % / 731 |
| latina, málo | 47 740 | 22,3 % | 22,3 % | 1 085 / 339 / 1 292 | 13 | 1,0 % / 454 | 64,8 % / 1 083 |
| latina, naplno | 12 000 | 2,1 % | 7,6 % | 123 / 115 / 767 | 0 | 0,5 % / 125 | 0,0 % / 115 |
| latina, naplno | 24 000 | 4,4 % | 10,1 % | 231 / 194 / 1 027 | −0 | 0,8 % / 230 | 2,3 % / 203 |
| latina, naplno | 47 740 | 7,7 % | 12,9 % | 404 / 285 / 1 292 | 12 | 1,2 % / 391 | 90,4 % / 1 183 |
| italština, málo | 12 000 | 3,5 % | 31,3 % | 165 / 103 / 576 | 0 | 1,1 % / 128 | 7,9 % / 189 |
| italština, málo | 24 000 | 4,0 % | 43,9 % | 294 / 155 / 782 | 9 | 1,4 % / 228 | 47,5 % / 496 |
| italština, málo | 48 000 | 13,2 % | 62,3 % | 795 / 256 / 1 073 | 18 | 1,1 % / 431 | 35,4 % / 808 |
| italština, naplno | 12 000 | 2,6 % | 9,5 % | 106 / 95 / 576 | 11 | 0,6 % / 107 | 0,0 % / 95 |
| italština, naplno | 24 000 | 3,9 % | 15,1 % | 195 / 155 / 782 | −0 | 0,8 % / 196 | 1,2 % / 160 |
| italština, naplno | 48 000 | 9,5 % | 14,2 % | 385 / 257 / 1 073 | 10 | 1,1 % / 386 | 80,1 % / 809 |

- **Nepomohla.** Na případu, kde jsem ji ladila, dává 44,0 % proti 26,9 %; na všech ostatních případech od 24 000 slov je horší, u kol naplno propastně (7,7 a 9,5 % proti 90,4 a 80,1 %).
- **Ubylo špatných slití ostrovů? Jednoznačně ne.** Správně s vlastním posunem každého ostrova vychází někde líp a někde hůř než u druhého lamače (latina málo 12 000: 46,8 proti 36,5 %; italština málo 12 000 / 24 000 / 48 000: 31,3 / 43,9 / 62,3 proti 31,0 / 54,3 / 41,2 %), a ostrovy se nespojí do jednoho kola, takže „správně“ je nízko. Na latině 47 740 se naopak slije všechno do jednoho ostrova se špatnými posuny (22,3 %).
- **Nemonotónnost nezmizela, jen se přestěhovala:** italština málo teď roste (3,5 / 4,0 / 13,2 %), ale latina málo má 6,3 / 44,0 / 22,3 %.
- **Míra sama je i tady v pořádku co do pravdy:** celé pravé kolo má vždy nejlepší hodnotu (latina málo 47 740: nalezené 10 302, pravé 11 078; latina naplno 47 740: 8 021 proti 11 117). U kol naplno ale nalezené kolo skóruje líp než tytéž zbytky na pravých místech (8 021 proti 7 822; italština 6 740 proti 4 937): částečně poskládané pravé kolo je v téhle míře horší než špatné, a hledání se k pravdě nemá jak dostat.
- **Proč to tak je (výklad, ne měření):** vyvážená míra bere pryč zisk z náhodných shod častých jednotek, a ten zisk u druhého lamače zjevně pomáhal přes práh zárodku. Poctivý doklad je menší, než jak vypadal; s prahy dost nízkými, aby se na 24 000 slovech něco spojilo, se na 48 000 spojí i smetí.

## Rozptyl: tři rozdělení řádků na poloviny

Sudé a liché řádky, a dvě náhodná rozdělení týchž řádků na poloviny. Text a rozdání pomůcky jsou stejné (zrno pomůcky je ve skriptu pomůcky pevné a na ten jsem nesahala).

| případ | sudé a liché | náhodné 1 | náhodné 2 |
|---|---|---|---|
| latina, málo, 47 740, čtvrtina neznámá: správně (stránky) | 64,8 % (100,0 %) | 8,1 % (50,3 %) | 2,4 % (25,4 %) |
| italština, naplno, 48 000, čtvrtina neznámá: správně (stránky) | 80,1 % (100,0 %) | 83,6 % (100,0 %) | 53,1 % (74,7 %) |
| latina, málo, 24 000, míra vážená, čtvrtina známá (ladicí případ) | 44,0 % | 23,3 % | 27,3 % |
| italština, málo, 48 000, druhý lamač beze změny, čtvrtina známá | 35,4 % | 27,9 % | 65,9 % |

- **Čísla skáčou o desítky procentních bodů.** Druhý lamač beze změny dá na týchž 48 000 slovech 27,9 až 65,9 % podle toho, které řádky dostane. Rozdíly mezi řádky tabulek v téhle i v minulé zprávě menší než zhruba 30 bodů tedy nic neznamenají, včetně minulé „nemonotónnosti“ italštiny (47,5 a 35,4 %).
- **Návaznost je stabilnější než podíl správně přečtených:** u italštiny málo 803 až 849 při 27,9 až 65,9 % správně.
- **Hledání posunu stránky je na rozdělení řádků citlivé nejvíc:** latina málo spadne ze 100 % stránek na 50 a 25 %. Při náhodném rozdělení má stránka nestejný počet učebních řádků (při sudých a lichých vždy 15), některé jen pár; to je nejspíš příčina, neověřovala jsem ji.
- **Zisk 44,0 % na ladicím případu byl z velké části štěstí toho rozdělení** (23,3 a 27,3 % jinde; druhý lamač tam měl 26,9 %).

## Kontroly

- **Zbytky rozdané znovu, blok s posunem stránky: prošla.** Návaznost přečtených jednotek −6,5 až 12,1 tisíciny bitu ve všech 12 případech (zamíchané zbytky samy −11,2 až 8,5), správně 0,0 až 0,6 %.
- **Zbytky rozdané znovu, míra vážená: prošla s výhradou.** −2,8 až 18,1; horní konec (18,1 u italštiny málo 48 000, 13 a 12 u latiny) je nad rozsahem zamíchaných zbytků samých. Proti 795 až 1 085 u pravého textu je to málo, ale nula to není; správně 0,0 až 0,2 %.
- **Řada pozpátku, míra vážená, kola málo: prošla** (správně 1,0 až 1,4 %; návaznost 454 proti 1 085, 290 proti 821, 431 proti 795).
- **Řada pozpátku, míra vážená, kola naplno: neprošla.** Návaznost se špatným pravidlem je stejná jako se správným (391 proti 404, 386 proti 385, 230 proti 231, 196 proti 195). Lamač s touhle mírou u kol naplno pravidlo otáčení nevyužívá; to málo, co tam najde, není čtení pomůcky.
- V bloku s posunem stránky jsem řadu pozpátku nepouštěla (minule se měřila jen se známou čtvrtinou); kolo se tam hledá druhým lamačem, který touhle kontrolou prošel.

## Co z toho plyne

1. **Neznámé nastavení stránky není zásadní překážka, je to otázka množství textu a pořadí skupin.** Kde se najde, čte lamač stejně jako se znalostí čtvrtiny.
2. **Míru druhého lamače nechat.** Vyvážená míra je teoreticky čistší a prakticky horší. Jestli se k ní vracet, tak jen jako k míře pro závěrečné ověření, ne pro hledání.
3. **Největší dluh je rozptyl.** Jedno číslo z jednoho rozdělení neříká skoro nic; každé další měření lamače chce aspoň tři rozdělení a jako výsledek rozsah.
4. **Pro rukopis:** v jeho délce (23 000 až 35 000 slov) najde lamač nastavení stránek jen u latiny s koly málo a čte pak 26,9 %; jinde nic. Na rukopis bych ho v tomhle stavu nepouštěla.

Co by to mohlo odemknout: u kol naplno rozhodnout pořadí skupin hledáním kola, které má pro každou skupinu stránek vlastní počty (jednotky různých skupin se nesmí míchat, dokud pořadí není známé; dnešní stavba lamače to neumí bez čtyřnásobné paměti); a spojit několik běhů z různých rozdělení řádků hlasováním o vzdálenostech zbytků.

## Meze

- Latina a italština po slabikách, krok 2 „dealt“, jedno rozdání pomůcky. Rozptyl je jen přes rozdělení řádků a jen u čtyř případů.
- Lamač zná pravidlo stránky (30 řádků, čtyři nastavení, krok čtvrtiny). Kdyby neznal délku stránky nebo počet nastavení, je úloha těžší a neměřila jsem ji.
- Zisk tahu u vyvážené míry je přibližný v jednom členu (buňky už stojící ve sloupci, jehož četnost tah mění, se berou jako viděné dvakrát); hodnoty míry v tabulkách jsou počítané přesně.
- Odmítnuté cesty (vývojové běhy, nejsou ve výpisu): podmínka, aby každý tah získal i na čtvrtině učebních řádků stranou (neprojdou ani pravé tahy); volba konečného prahu podle řádků stranou (ladicí případ 11 %); pořadí skupin hrubou silou přes 24 krátkých hledání kola (u italštiny vyhrálo pořadí se 75 % stránek, u kol naplno se nepoloží nic; 10 minut na případ).
- Výpis je složený z 11 částí pouštěných zvlášť, nejvýš dvě naráz (blok × jazyk × varianta; dohromady 112 minut jednoho jádra) a spojených za sebou v pořadí: míra vážená, posun stránky, rozptyl. Bez argumentů skript vyrobí totéž jedním během, jen v pořadí po případech; souhrnná tabulka je ve výpisu po částech.
- Bez recenze.
