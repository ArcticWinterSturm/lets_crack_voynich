# Lázně očima šesti čtenářů z roku 1450

Malý pokus z 5. 10. 2026, námět RemoteFox: dát subagentům jen obrázky a žádné informace z projektu a zeptat se „žiješ v roce 1450 s tehdejším poznáním světa, co tohle pro tebe znamená?“. Zkoušela se forma, ne padesát čtení.

## Co dostali

- **Šest čtenářů**, každý s řemeslem a krajem: lazebník z Norimberka, lékař z Padovy, apatykář z Benátek, hvězdář z Prahy, alchymista z Porýní, porodní bába z Florencie.
- **Dvacet listů lázní** (f75r až f84v), zamíchaných, pod náhodnými jmény `list_01` až `list_20`, se zakrytým číslem listu. Z projektu nic.
- **Úkol:** popsat, co je nakresleno a dá se spočítat; říct, co je to za knihu; seřadit listy; napsat tři věci, které by musely platit o písmu, kdyby čtení bylo správné.

Zadání je v `data/readers_1450/zadani.txt`, odpovědi v `data/readers_1450/<čtenář>.json`, klíč jmen v `data/readers_1450/key.json`. Vyhodnocení dělá `scripts/archive/analysis/readers_1450.py`, výpis je v `data/results/2026-10-05_readers/readers_1450_run.txt`.

## Co vyšlo

### Popis kreseb je opakovatelný

Počet postav na listu udalo všech šest čtenářů stejně nebo s rozdílem jedné postavy na 16 listech z 20. Liší se jen přeplněné nádrže (f75v 26 až 28, f84r 31 až 33, f82r 14 až 16, f78r 15 až 17). Barvu vody udali stejně na 18 listech z 20.

Pozor: šest čtenářů je šest běhů téhož modelu. Shoda říká, že popis jde zopakovat, ne že je správně. Proti skenu jsme počty nekontrolovaly.

### Pořadí listů tenhle pokus neměří

Čtenáři složili pořadí skoro správně (11 až 17 sousedství z 19 jako ve vazbě), ale všichni sami píšou, že ne z děje: na okraji každého snímku je vidět proužek protější strany a na rubu prosakuje barva. Zakrýt číslo listu nestačilo. Kdo chce měřit, jestli kresby vyprávějí děj v nějakém pořadí, musí snímky oříznout na samotnou stranu.

### Co je to za knihu: dvě čtení a stejné námitky

Všech šest došlo ke stejným dvěma čtením a nerozhodlo mezi nimi:

1. **Kniha o lázních a vodách pro ženy.** Zelená voda je bylinný odvar nebo minerální voda, modrá čistá. Patřila by lékaři bohaté paní, ne lazebníkovi.
2. **Podobenství vnitřku těla.** Trubky se větví jako žíly a kroutí jako střeva, končí váčky a koulemi. Lékař a bába v nich vidí dělohu a cesty krve a šťáv; apatykář a alchymista destilaci (dvě baně hrdlem k sobě na f83v, stočená roura jako chladič na f77v).

A stejné námitky proti obojímu: není tu jediný muž, dítě, nemocný ani lazebník; žádný oheň, pec, kotel, bylina ani nářadí; ženy jsou proti nádobám příliš malé; nikde není číslo, znamení ani měsíc. Nikomu nesedí zvířata a žena v rybě na f79v, duhy na f82v a hvězdy na šňůře na f82r.

Tahle shoda nejspíš říká víc o modelu než o rukopisu: totéž stojí v literatuře o rukopisu a model ji zná, i když ji měl zapomenout. Rámec roku 1450 pomohl v tom, že čtenáři mluvili o řemesle a o tom, co jim chybí, místo aby vypočítávali novodobé teorie.

### Předpovědi o písmu

| předpověď | kdo | výsledek |
|---|---|---|
| existuje slovo, které je na každém listu se zelenou vodou a na listech jen s modrou je aspoň třikrát řidší | lazebník, apatykář, bába, alchymista | **neprůkazné.** Tři taková slova jsou (`chckhy`, `dy`, `okar`), ale když se týchž jedenáct listů rozdělí náhodně 7 ku 4, vyjdou aspoň tři v 7,5 % případů. Navíc zelené listy leží na arších 1 a 4 a modré hlavně na arších 2 a 3, takže rozdíl může být obliba archu |
| nápisy u postav na f75v jsou navzájem různé | všichni | **neplatí.** Z 36 slov se šest opakuje (`dal`, `daldy`, `ykedy`, `okeey`, `l`, `s`) |
| aspoň dva nápisy z f75v se vrátí mezi nápisy na f84r | pět čtenářů | **platí, ale nic neříká.** Vrací se `okedy` a `okoly`; `okedy` je jedno z nejčastějších slov oddílu a jako popisek stojí na čtyřech z dvaceti listů |
| víc než polovina nápisů začíná stejným znakem | lékař, bába | **platí** (`o` u 76 slov ze 134) a víme to dávno: popisky jsou slova na `ok-` a `ot-` |
| odstavce jsou předpisy, takže víc než polovina začíná stejným znakem | apatykář | **platí** a víme to dávno: první slovo odstavce začíná vysokým znakem v 85 % případů. Předpis to nedokazuje |
| řádky se značkou na okraji f76r začínají stejným slovem častěji než ostatní | lazebník, hvězdář, lékař | neměřeno; značek je devět |

Čtenáři si všimli sloupce osamělých znaků na okraji f76r a spočítali je (devět až jedenáct; přepis jich má devět). To je místo, které máme v [zápisech pokusů](../../remotefox_analyza_kola_pokusy.md).

## Co si z toho vzít

- **Jako zdroj hypotéz slabé.** Předpovědi buď opakují, co už víme, nebo padají na obecných slovech, nebo je nejde odlišit od obliby archu. Nic nového o textu z nich nevyšlo.
- **Jako zdroj popisu kreseb použitelné.** Počty postav, nádob a barvy vody po listech jsou opakovatelné a dosud jsme je neměly v tabulce. Dají se použít tam, kde se ptáme, jestli text jde s kresbou.
- **Pro další kolo:** oříznout snímky na samotnou stranu, jinak pořadí nic neměří; chtít od čtenářů jen popis a předpovědi; vybrat oddíl, kde jsme se dívaly míň (růžice, kosmologické kruhy, nádoby ve farmacii).
