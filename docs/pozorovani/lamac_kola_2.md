# Druhý lamač kola: hledání podle návaznosti (7. 10. 2026)

**Výsledek: zvládl zčásti.** Když zná čtvrtinu stránky a má kolem 48 000 napsaných slov, přečte druhý lamač na řádcích, které při hledání neviděl, správně 35 až 90 % slov a vrátí 75 až 92 % návaznosti otevřeného textu; na 12 000 slovech a bez znalosti čtvrtiny stránky pomůcku nerozlouskne.

Skript `scripts/archive/wheel_device_solver2.py`, výpis `data/results/2026-10-07_wheel_device_solver2/wheel_device_solver2_run.txt`. Všechna čísla níž jsou z výpisu, pokud není řečeno jinak. Na rukopis lamač puštěn nebyl.

## Jak lamač pracuje

Lamač vidí jen to, co vrací `solver.observed()`: u každého slova jeho zbytek (slovo bez začátku) a pootočení, při kterém bylo napsáno, a pořadí slov v řádcích. Pravé kolo, pořadí slov na kole ani to, že pokusná pomůcka dává jednotce místo podle četnosti, nepoužívá. Pravda slouží jen k vyhodnocení.

- **Model.** Zbytek stojící na místě c, napsaný při pootočení s, je jednotka c − s. „Atom“ je zbytek při jednom pootočení. Dva atomy téhož zbytku jsou jednotky vzdálené přesně o rozdíl pootočení, takže neznámé jsou jen vzdálenosti mezi zbytky.
- **Míra.** Věrohodnost dvojic sousedních jednotek v řádku: každá jednotka má vlastní rozdělení toho, co po ní následuje (Dirichletovo apriorní rozdělení, β = 0,15 na jednotku), a míra je logaritmus věrohodnosti celého textu v natech. Nepoložený zbytek má každý atom jako vlastní jednotku. Slít dva atomy do jedné jednotky se vyplatí, když po nich a před nimi stojí tytéž jednotky. Proti prvnímu lamači tedy míra neměří, jak nerovně časté jednotky jsou, ale jak na sebe navazují.
- **Hledání.** Nejčastější zbytky začnou každý jako vlastní „ostrov“. Lamač zkouší posouvat celé ostrovy na sebe a připojovat k ostrovům jednotlivé zbytky. Tah přijme jen tehdy, když jeho zisk převyšuje o práh druhý nejlepší posun i možnost zůstat stranou; bere nejsilnější spojení napřed a práh snižuje po krocích (28 → 5 natů). Po každém kole smí každý položený zbytek přejít na lepší místo. Zbytek, pro který doklad nestačí, zůstane nepoložený a jeho slova se nečtou.
- **Vyhodnocení.** Kolo se hledá na sudých řádcích, měří se na lichých. „Správně“ znamená: slovo přečtené jako pravá jednotka až na jeden společný posun; nepřečtená slova se počítají jako špatně.

Parametry (β a prahy) jsem volila na latině s koly točenými málo podle podílu správně přečtených, tedy s pohledem na pravdu. Kontroly níž hlídají, že si lamač návaznost nevymýšlí; nehlídají, že by jinde nevyšlo jiné nastavení líp.

## Výsledky na lichých řádcích

Návaznost v tisícinách bitu (`solver.order`): přečtené jednotky / zbytky před lámáním / otevřené jednotky. „Kolo“ je podíl slov, jejichž zbytek stojí na kole v pravé vzdálenosti (nezávisí na čtvrtině stránky). „Zamíchané“ je návaznost přečtených jednotek na textu se zbytky rozdanými znovu.

Čtvrtina stránky známá:

| jazyk, kola | slov | přečteno | správně | kolo | návaznost: přečtené / zbytky / otevřené | zamíchané | řada pozpátku: správně / návaznost |
|---|---|---|---|---|---|---|---|
| latina, málo | 12 000 | 48,0 % | 16,8 % | 17,3 % | 306 / 162 / 767 | −7 | 0,9 % / 158 |
| latina, málo | 24 000 | 77,7 % | 26,9 % | 27,1 % | 731 / 233 / 1 027 | 5 | 1,5 % / 281 |
| latina, málo | 47 740 | 83,7 % | 64,8 % | 65,7 % | 1 083 / 339 / 1 292 | −11 | 3,3 % / 365 |
| latina, naplno | 12 000 | 0,0 % | 0,0 % | 0,0 % | 115 / 115 / 767 | −1 | 0,0 % / 115 |
| latina, naplno | 24 000 | 8,1 % | 2,3 % | 2,3 % | 203 / 194 / 1 027 | 1 | 0,7 % / 203 |
| latina, naplno | 47 740 | 91,5 % | 90,4 % | 91,0 % | 1 183 / 285 / 1 292 | −3 | 2,3 % / 302 |
| italština, málo | 12 000 | 38,9 % | 7,9 % | 7,9 % | 189 / 103 / 576 | 3 | 2,2 % / 117 |
| italština, málo | 24 000 | 65,8 % | 47,5 % | 48,1 % | 496 / 155 / 782 | −5 | 2,0 % / 195 |
| italština, málo | 48 000 | 82,6 % | 35,4 % | 35,6 % | 808 / 256 / 1 073 | −2 | 3,4 % / 295 |
| italština, naplno | 12 000 | 0,0 % | 0,0 % | 0,0 % | 95 / 95 / 576 | 8 | 0,0 % / 95 |
| italština, naplno | 24 000 | 2,5 % | 1,2 % | 1,2 % | 160 / 155 / 782 | −5 | 0,4 % / 160 |
| italština, naplno | 48 000 | 87,1 % | 80,1 % | 80,4 % | 809 / 257 / 1 073 | −11 | 2,8 % / 281 |

Čtvrtina stránky neznámá:

| jazyk, kola | slov | přečteno | správně | kolo | návaznost: přečtené / zbytky / otevřené | zamíchané |
|---|---|---|---|---|---|---|
| latina, málo | 12 000 | 2,9 % | 0,5 % | 1,7 % | 167 / 162 / 767 | −6 |
| latina, málo | 24 000 | 37,5 % | 1,8 % | 5,4 % | 285 / 233 / 1 027 | 1 |
| latina, málo | 47 740 | 58,2 % | 4,0 % | 12,1 % | 399 / 339 / 1 292 | 0 |
| latina, naplno | 12 000 | 0,0 % | 0,0 % | 0,0 % | 115 / 115 / 767 | −1 |
| latina, naplno | 24 000 | 12,2 % | 1,0 % | 2,3 % | 214 / 194 / 1 027 | 1 |
| latina, naplno | 47 740 | 70,2 % | 3,9 % | 12,5 % | 326 / 285 / 1 292 | 2 |
| italština, málo | 12 000 | 14,1 % | 1,0 % | 2,3 % | 120 / 103 / 576 | 12 |
| italština, málo | 24 000 | 41,4 % | 1,9 % | 3,8 % | 191 / 155 / 782 | −0 |
| italština, málo | 48 000 | 63,1 % | 4,1 % | 8,6 % | 342 / 256 / 1 073 | 4 |
| italština, naplno | 12 000 | 0,0 % | 0,0 % | 0,0 % | 95 / 95 / 576 | 8 |
| italština, naplno | 24 000 | 5,6 % | 0,6 % | 1,5 % | 164 / 155 / 782 | −5 |
| italština, naplno | 48 000 | 64,0 % | 5,5 % | 5,5 % | 286 / 257 / 1 073 | 5 |

Latina má jen 47 740 slabik, proto ne 48 000.

Co z tabulek čtu:

- **Se známou čtvrtinou a nejdelším textem se návaznost vrací.** Přečtené jednotky na sebe navazují 3,1× až 4,2× víc než zbytky před lámáním (1 083 proti 339; 1 183 proti 285; 808 proti 256; 809 proti 257) a dosahují 75 až 92 % návaznosti otevřeného textu.
- **Kola točená naplno jdou při dost textu líp než kola točená málo** (90,4 a 80,1 % proti 64,8 a 35,4 %), ale mají ostřejší práh: na 24 000 slovech u nich lamač nepoloží skoro nic (2,3 a 1,2 %), kdežto u kol točených málo už čte 26,9 a 47,5 %.
- **Na 12 000 slovech lamač pomůcku nerozlouskne** (0 až 16,8 %). U kol točených málo aspoň zvedne návaznost (306 proti 162; 189 proti 103), protože najde malé správné ostrovy, které neumí spojit.
- **Výsledek není monotónní ani stabilní:** italština s koly točenými málo má na 24 000 slovech 47,5 % a na 48 000 jen 35,4 %. Viz „Na čem uvízl“.
- **Bez znalosti čtvrtiny stránky lamač nečte** (0 až 5,5 % správně; kolo samo z 0 až 14,3 %) a návaznost zvedne jen málo (399 proti 339 v nejlepším případě).

## Kontroly

- **Zbytky rozdané znovu (`dealt_anew`): prošla.** Na lichých řádcích je návaznost přečtených jednotek −11,1 až 12,1 tisíciny bitu ve všech 24 případech, stejně jako návaznost zamíchaných zbytků samých (−11,2 až 8,5). Lamač si návaznost nevymýšlí. Je ale dobré vědět, že i na zamíchaném textu skládá ostrovy (až 187 zbytků v jednom) a jeho míra na sudých řádcích při tom roste (latina, kola málo, 47 740 slov: −162 883 → −154 776 natů). Míra na učebních řádcích tedy sama o sobě nic nedokazuje; rozhodují liché řádky.
- **Špatné pravidlo otáčení (řada pozpátku): prošla.** Na nejdelších textech správně přečteno 2,3 až 3,4 % proti 35,4 až 90,4 % se správným pravidlem (kde lamač nic nenajde ani se správným pravidlem, tedy u kol naplno na 12 000 slovech, kontrola nic neříká); návaznost zůstává u návaznosti zbytků (365 proti 339, 302 proti 285, 295 proti 256, 281 proti 257 na nejdelších textech), kdežto se správným pravidlem je 808 až 1 183. Lamač pravidlo otáčení využívá.

## Na čem uvízl

Hodnota míry na sudých řádcích (naty; vyšší je lepší), čtvrtina známá:

| případ | nalezené kolo | tytéž zbytky na pravých místech | celé pravé kolo | nic nepoloženo |
|---|---|---|---|---|
| latina, málo, 12 000 | −32 232 | −32 105 | −30 331 | −33 450 |
| latina, málo, 24 000 | −66 410 | −65 888 | −64 130 | −72 900 |
| latina, málo, 47 740 | −134 537 | −134 232 | −131 325 | −153 532 |
| latina, naplno, 47 740 | −148 991 | −149 215 | −147 799 | −173 637 |
| italština, málo, 48 000 | −131 867 | −129 906 | −127 320 | −148 313 |
| italština, naplno, 48 000 | −146 520 | −143 582 | −142 019 | −166 755 |

- **Míra je v pořádku, vázne hledání.** Celé pravé kolo má ve všech případech nejlepší hodnotu a nalezené kolo je pod ním. To je proti prvnímu lamači obrat: tam nepravé kolo skórovalo líp než pravé. (U latiny naplno je nalezené kolo o 224 natů nad „týmiž zbytky na pravých místech“; celé pravé kolo je pořád lepší.)
- **První potíž: práh zárodku.** Dokud nejsou sousedé rozluštění, vypadají dva atomy téže jednotky jako různé jednotky a míra jejich slití trestá. Doklad pro pravé místo zbytku je slabý nebo záporný, dokud na kole nestojí správně 20 až 40 zbytků; pak je silný. Proto prosté chamtivé kladení, žíhání i postupné přidávání pokuty skončily u ostrůvků po sedmi zbytcích a 4 až 7 % (vývojové běhy, nejsou ve výpisu). Na 12 000 slovech a u kol točených naplno na 24 000 slovech se přes práh nedostane ani tenhle lamač.
- **Druhá potíž: špatná slití ostrovů.** Malé ostrovy jsou skoro vždy správné, chyba vzniká, když se dva správné ostrovy spojí ve špatném posunu a už se nerozpojí. Vidět je to na rozdílu mezi „správně“ a „správně, když má každý ostrov vlastní posun“: latina málo 24 000 má 26,9 proti 54,6 %, italština málo 12 000 má 7,9 proti 31,0 %. Příčina je v míře: náhodnou shodu dvou častých jednotek cení stejně jako shodu dvou vzácných, takže velké ostrovy sbírají náhodný zisk.
- **Křehkost.** Na latině s koly točenými málo dávala sousední nastavení (β 0,15 a 0,3, konečný práh 5 a 8) na 24 000 slovech 36 až 64 % a na 48 000 slovech 20 až 65 % (vývojové běhy, nejsou ve výpisu). Jedno rozdání textu, jedno rozdělení na sudé a liché řádky; rozptyl jsem neměřila.
- **Neznámá čtvrtina.** Lamač s ní nepočítá: čte jednotku jako c − s, kde s je jen poloha vnitřního kola, takže každý atom je směs čtyř jednotek podle stránky. To není selhání hledání, ale chybějící kus modelu.

## Co dál

1. **Posun stránky jako další neznámá.** Kolo je při neznámé čtvrtině totéž, jen každá stránka čte o svůj posun jinde. Střídat hledání kola a odhad posunu každé stránky (pár hodnot na stránku, 270 slov dokladu) je nejspíš největší jednotlivý zisk, a je to případ nejbližší rukopisu.
2. **Míru vážit proti náhodě:** apriorní rozdělení následníků úměrné četnosti jednotky místo rovnoměrného. Mělo by ubrat špatných slití velkých ostrovů a zmenšit křehkost.
3. **Tah, který ostrov zase rozdělí,** nebo několik běhů z různých zrn a shoda mezi nimi.
4. **Délka textu.** Jazyk B má kolem 23 000 slov, celý rukopis kolem 35 000. V té délce lamač na pomůcce se známým nastavením čte 27 až 48 % u kol točených málo a skoro nic u kol točených naplno. Bez bodů 1 a 2 bych ho na rukopis nepouštěla; a i potom jen s kontrolou na zamíchaném textu a s měřením na odložených řádcích.

## Meze

- Latina a italština po slabikách, krok 2 „dealt“, jedno rozdání, jedno rozdělení řádků. Slova jako jednotky jsem nezkoušela.
- Parametry volené s pohledem na pravdu na jednom z vyhodnocovaných případů (latina, kola málo).
- Kladou se jen zbytky viděné na sudých řádcích aspoň třikrát; zbytky bez dost dokladu zůstávají nepřečtené (na nejdelších textech se známou čtvrtinou je přečteno 82,6 až 91,5 % slov).
- Celý běh trvá asi 26 minut, proto je výpis složený ze čtyř částí (jazyk × varianta, každá 5 až 7 minut), pouštěných `… wheel_device_solver2.py latin small` atd. a spojených za sebou; souhrnná tabulka je proto ve výpisu čtyřikrát, pokaždé pro jednu část.
- Bez recenze.
