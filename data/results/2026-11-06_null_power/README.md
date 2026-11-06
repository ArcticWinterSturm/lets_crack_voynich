# 2026-11-06 null_power

```toml
jmeno = "null_power"
datum = 2026-11-06
co = "Kalibrace měřidla vln 1–4 krátkých programů: pravý program na plantu ve tvaru f58r projde týmž `scoring.score_program` jako vlny (text, nuly `atoms`, `dealt`, `words`); vedle rukopis týmž programem a z checkpointů vln 1–4 rozdíl text − atomy u každého záznamu."
otazka = "Viděla by vlna pravý program? Které číslo ho od rukopisu odliší a do jakého podílu cizích kusů F?"
mira = "dV = V(text) − V(atoms), dW = přečtená slova textu − atomů (atomy odstavce rozdané mezi jeho slova, týž rovnák a volnost); vedle gain_words a gain_order, podle kterých floory vybírají kandidáty."
nula = "atoms uvnitř téhož záznamu (týž kód, týž program, stejná volnost)."
kontrola = "Tohle je kontrola měřidla, ne rukopisu: pravé programy `q1+next2+thread4+item`, `q1+opposite+find4+thread1+item`, `q1+opposite+find4+thread1+unit`, `q1+below+bench2+sign`, losy příznivé a platné (`practical.py`), čistě a se 4 % chyb písaře při F 0,1 / 0,3 / 0,5. Bez registrace (sonda)."
skript = "scripts/bruteforcers/short_programs/null_power.py, atoms_fit_scan.py"
commit = "3519cf8b"
verdikt = "platí: v modelu bez výplně (F = 0) jsou programy vln 1–4 vyloučené, kandidáti floor byli šum; pravidlo floor je slepé vždy"
vysledek = "V modelu RemoteFoxe bez výplně jsou programy vln 1–4 vyloučené: pravý program (pevný kus na písmeno, s chybami i bez) má proti `atoms` dW +0,25 až +0,60, rukopis v žádném z 57 978 záznamů víc než +0,158. Pravý program má proti nulám `words` a `dealt` jen +6 až +525 bitů (z rodiny ~1,5), floor by ho nevybral; proti `atoms` při F ≤ 0,1 dW +0,25 až +0,60 a dV +3 092 až +8 685, rukopis (57 978 záznamů vln 1–4 bez `any`) nejvýš +0,158 a +2 217, v pásmu pravdy 0. Při F 0,3 je pravda na hraně ocasu rukopisu, při F 0,5 v něm; vlny 1–4 jsou tedy „ne“ jen pro šifru s málo výplní (F ≤ ~0,2)."
fakta = ["I281"]
soubory = ["plant_shape_run.txt", "null_power_run.txt", "null_power_f03_run.txt", "null_power_f05_run.txt", "atoms_fit_scan_run.txt"]
data_v_gitu = true
```

**Hlavní výsledek (v modelu RemoteFoxe bez výplně, 6. 11.: „šifra neobsahuje výplň … písmeno expanduje náhodně na 1-10 písmen“).** Programy vln 1–4 jsou vyloučené: pravý program se pevným kusem na písmeno (F = 0, s chybami písaře i bez) má proti nule `atoms` dW +0,25 až +0,60 a dV +3 092 až +8 685, rukopis nemá ani jeden z 57 978 záznamů nad +0,158 / +2 217. Kandidáti floor byli šum. Chyba je v seznamu programů, tedy v tom, jak se kolo používá. Mez: plant píše písmeno pevným kusem buňky (1–7 jednotek, `plant_shape_run.txt`); kus, který se při každém výskytu téhož písmene liší délkou (čtení přes řezy `thread`/`free`), vlny neměly a tady změřený není (test zastaven).

**Rozhodovací pravidlo floor pravdu nevidí.** Pravý program má proti nulám `words` a `dealt` +6 až +525 bitů (16 plantů při F ≤ 0,1, čisté i s chybami). Rodina `quarter` vlny 1 má `gain_order` medián +145, MAD 159, takže z ≥ 3 nedá ani čistý příznivý plant. Pořadí podle V a čtení očima (praktický test) pravdu najde, ale jen v příznivém losu bez chyb.

**Rozdíl text − atomy pravdu vidí, dokud je cizích kusů málo** (`null_power_run.txt`, `null_power_f03_run.txt`, `null_power_f05_run.txt`):

| pravý program | F 0 / 0,1 (příznivý, platný, s chybami i bez) | F 0,3 + 4 % chyb | F 0,5 + 4 % chyb |
|---|---|---|---|
| `q1+next2+thread4+item` | dW +0,25 až +0,60, dV +3 092 až +8 685 | dW +0,10 až +0,15, dV +1 589 až +2 395 | dW +0,04 až +0,12, dV +1 089 až +1 324 |
| `q1+opposite+find4+thread1+item` | atomy nepřečtou ani 50 písmen | | pravdu shodí filtr (čte < 50 písmen) |
| `q1+opposite+find4+thread1+unit` | | dW +0,15 až +0,26, dV +2 200 až +3 288 | dW +0,13 až +0,16, dV +1 473 až +1 926 |
| `q1+below+bench2+sign` | | | dW −0,01 až +0,05, dV −17 až +549 |

**Rukopis f58r** (`atoms_fit_scan_run.txt`, 59 952 záznamů vln 1–4 s oběma V; 57 978 bez `any`, které čte text a nulu jinak): dW medián −0,032, p99 +0,056, max +0,158; dV medián +170, p99 +1 207, max +2 217. Záznamů v pásmu pravdy při F ≤ 0,1 (dW ≥ 0,25 nebo dV ≥ 3 000) je 0. Po rodinách řezů vlny 3 (`first`/`turns` × pravidla) jsou mediány dW −0,10 až +0,03, žádná rodina nevyčnívá; dvanáct nejlepších záznamů (`first:…:unit`) je ocas. Program plantu sám na rukopisu: dW −0,045, dV +335.

**Co z toho plyne.** Vlny 1–4 jsou „ne“ pro tyhle programy jen tehdy, když rukopis nese málo cizích kusů (F ≤ ~0,2). Při F 0,3 leží pravda na hraně horního ocasu rukopisu, při F 0,5 v něm. Přesné čtení celých slov ztratí slovo s cizím kusem, takže pravda i nula čtou málo slov a rozdíl zmizí. Program, který píše jeden znak (`sign`), je pro míru neviditelný už sám o sobě. Praktický test vln měl F 0,1, standard `voynich-dev` je F 0,3 až 0,8.

**Odloženo: síla podle počtu stránek** (`2026-11-06_page_power/page_power_run.txt`, 48 z 52 případů, zastaveno, když RemoteFox vyloučil výplň). Jediné, co z toho platí i bez výplně: nejlepší programy vlny 1 podle dV drží dV na stránku i na skutečné f58r + f58v (`q3+find4+opposite+thread1+unitafter` +1 807 → +1 736 na stránku, `q1+find4+thread1+wnext2` +1 207 → +1 431), jejich náskok nad atomy je tedy vlastnost programu (řezy kola vypadají jako kusy voynichštiny), ne štěstí jedné stránky.

**Návrh opravy floor (nepostaveno, podle výsledku křivky stránek).** Kandidát = program, jehož dV a dW proti `atoms` leží nad horním ocasem téže vlny: z přes medián / MAD celé vlny (ne rodiny, rodina je na ocas malá), obojí ≥ 3, `any` zvlášť (čte text a nulu jinak). `gain_words` a `gain_order` zůstanou jako sloupce vedle, ne jako brána. Práh dW ≥ 0,25 / dV ≥ 3 000 z plantů je jen pro jednu stránku a F ≤ 0,1; pro víc stránek a vyšší F ho dá křivka (`2026-11-06_page_power/`).

**Meze.** Čtyři pravé programy, 2 losy na podmínku, jedna stránka, model cizích kusů je náš (`insert`, rovnoměrně mezi písmena) a model chyb taky. Checkpointy vln mají čtení před `171'` a se `sh` jako lavicí, planty čtení dnešní; srovnává se rozdíl uvnitř záznamu, ne V napříč. Odhad, kolik stránek se společným klíčem by pravdu při F 0,5 vytáhlo (~6), je extrapolace z rozptylu, ne měření.
