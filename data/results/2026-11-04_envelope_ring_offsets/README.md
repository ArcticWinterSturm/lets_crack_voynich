# 2026-11-04 envelope_ring_offsets

```toml
jmeno = "envelope_ring_offsets"
datum = 2026-11-04
co = "Které prstence kola se v textu chovají jako pevně spojené a které jako otočné proti sobě, změřené z obálky: úhlové rozdíly mezi kusy jednoho slova po párech prstenců (jeden posun pro celou knihu = pevné, vlastní posun na stránku nebo odstavec = otočný disk) a posun profilu použitých míst po stránkách; co z toho plyne pro rozdělení disků 1|2|34, 1|23|4, 12|3|4, 12|34, 123|4."
otazka = "Dá se rozdělení kola na disky (RemoteFox 4. 11.: prstenec 1 pevně na špalku, dva otočné pod ním) odvodit nebo změřit z obálek, a zúžit tím prostor dvou natočení dřív, než se pustí?"
mira = "M1: pro každou dvojici kusů jednoho rozkladu a každou dvojici jejich míst rozdíl úhlů v nakresleném postavení po párech prstenců (koše 5°); book = největší podíl váhy v okně 35° kdekoli (jeden posun pro knihu), gain = totéž s oknem zvlášť pro každou stránku / odstavec minus book, drawn = podíl v okně kolem 0. M2: profil použitých míst prstence po stránkách, zisk ze zarovnání stránek posunem a shoda posunů dvou prstenců. Vážení: všechny rozklady (váha e^(nejméně kusů − kusy)), nejlevnější podle ceny obálky, jen slova s jediným rozkladem."
nula = "N1 druhý kus každé dvojice rozdaný mezi dvojice téže stránky (slovo rozbité, kusy stránky zůstanou); N2 kolo otočené (každý prstenec o náhodný úhel, jen pro drawn, spočítané přesně); N3 položky každého prstence rozdané mezi jeho místa (geometrie rozbitá, slovník zůstane); 20 losů, hraniční pár 100."
kontrola = "Pravidlo předem: pár otočný, když gain z ≥ 3 nad N1 i N3; jinak pevný, když book z ≥ 3 nad N1 i N3. Planty ve tvaru téhož textu, týmž kódem: (1) po niti: každé slovo jedno písmeno latiny, 1 až 3 kusy z různých prstenců na niti přes jeho znak řady (libovolný kvadrant), celá položka nebo 1 až 3 písmena kolem niti, disky mimo disk prstence 1 otočené po stránce / odstavci; řezy 1234, 12|34, 123|4, 1|2|34, 1|23|4, 12|3|4; podíl slov na niti 1,0 / 0,3 / 0,15 / 0,1, zbytek tytéž kusy na nezávislých nitích; 4 % písmen přepsaná. (2) plant lamače (short_programs/plant.py, nastavení řezu 12|34 nebo 123|4 po stránce, chyby písaře a cizí jednotky jako practical.py; q1+next2+thread4+item, q1+thread3+item). Dvě natočení lamač zatím nemá."
skript = "scripts/analysis/kolo/envelope_ring_offsets.py"
commit = "9d1c3339"
verdikt = "ne pro kusy slova po jedné niti napříč prstenci (od ~30 % slov); pro programy lamače (kus na písmeno) bez síly; rozdělení disků nezúženo"
vysledek = "V rukopisu se žádný pár prstenců nechová ani jako pevný, ani jako otočný: kniha, nejlevnější rozklad, všechny páry různých prstenců |z N3| ≤ 2,4 (book) a ≤ 2,0 (gain), čtené stránky ≤ 1,4, jediný hraniční pár (1–3 ve všech rozkladech, gain z N3 3,1 z 20 losů) klesne na 2,5 ze 100. Plant po niti se 30 % slov dá týmž kódem otočnému páru z 12,5 až 14,0 a pevnému z 4,8 až 11,8 a s celým podílem vrátí pravé rozdělení jako jediné nejlepší u 5 ze 6 řezů; pod 15 % slov nevidí nic. Plant lamače (kus na písmeno, každé písmeno vlastní nití) M1 nevidí v žádném z 12 běhů a M2 kontrolou neprošla, takže pro prostor dvou natočení měření nic nevylučuje ani nepodporuje."
fakta = ["I273"]
soubory = ["envelope_ring_offsets_run.txt", "envelope_ring_offsets_book_draws100_run.txt", "envelope_ring_offsets_low_share_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka, rozdělení disků z obálky, 4. 11. 2026)"
```

**Co se dělalo.** RemoteFox 4. 11.: „na tom pařezu je kolo 1. a pak se na to připíchnou dvě kola … jeden je staticky na špalku, dva pod ním rotují. zatím jsme zkoušeli jen rotaci dvou“; „nevím jestli by to nešlo nějak odvodit, nebo změřit z obálek“. Obálka (`box.wheel.envelope`, mód kola, čtení kola od 2. 11.) dává každému slovu všechny rozklady na kusy kola a každému kusu všechna místa (prstenec, úhel). Když písař bere kusy jednoho slova podél jedné niti přes několik prstenců, je rozdíl úhlů dvou kusů v nakresleném postavení posun mezi jejich disky: u prstenců na jednom disku pořád stejný (pevné), u prstenců na různých discích stejný jen v rámci jednoho nastavení (stránka / odstavec) a jinde jiný (otočné). Text: kniha po stránkách (207 stránek, 35 048 slov, jeho čtení na f49v, f58r, f66r, f85r1, jinde ZL) a jeho čtené stránky po odstavcích (20 odstavců, 1 135 slov).

**Co je nové proti dřívějšku.** I197 hledal sdílené pravidlo skládání nad atlasem kola (i „stejný paprsek“) bez řezů, s rodinou `a` jako jedním znakem, jen v nakresleném postavení a jen nejlevnější rozklady: ne. I198 měřil jeden posun řady na stránku nad atlasem: ne. Tady jsou poprvé posuny po párech prstenců zvlášť (tři díly), s řezy a všemi rozklady obálky, a s plantem, který řekne, od jakého podílu slov má měření sílu. I211 (HMM nad prstenci) měřil skladbu slova z jednoho prstence, ne posuny.

**Síla na plantu** (výpis `envelope_ring_offsets_run.txt`, oddíl POWER; `envelope_ring_offsets_low_share_run.txt`). Páry správně / špatně / neurčeno ze 6, nejlevnější rozklad, kniha:

| plant po niti, podíl slov | 1234 | 12\|34 | 123\|4 | 1\|2\|34 | 1\|23\|4 | 12\|3\|4 |
|---|---|---|---|---|---|---|
| 1,0 | 3/0/3, jen 1234 | 4/0/2, jen 12\|34 | 4/0/2, jen 123\|4 | 3/0/3, 12\|34 = 1\|2\|34 | 4/0/2, jen 1\|23\|4 | 4/0/2, jen 12\|3\|4 |
| 0,3 | 3/0/3, jen 1234 | 2/0/4, 4 řezy | 3/0/3, jen 123\|4 | 2/0/4, 4 řezy | 3/0/3, 1\|23\|4 = 12\|3\|4 | 3/0/3, 1\|23\|4 = 12\|3\|4 |
| 0,15 | 1/0/5 | 0/0/6 | | | 1/0/5 | |
| 0,1 | 0/0/6 | 0/0/6 | | | 0/0/6 | |

Za čárkou řezy bez rozporu s nejvíc oporami. Špatně určený pár za celý běh jednou (čtené stránky, `1|23|4`, celý podíl). Páry s prstencem 2 se neurčí skoro nikdy: řada stojí na kole čtyřikrát a kus z ní má čtyři místa ~90° od sebe, proto `1|2|34` od `12|34` toto měření neodliší. Vážení přes všechny rozklady má sílu menší (při 30 % 1 až 2 páry), jediný rozklad žádnou (kniha má jen 1 769 takových slov). Velikost efektu při 30 %: otočný pár 1–3 gain z N3 14,0 (`12|34`) a 12,5 (`1|2|34`), pevné páry `1234` book z N3 11,8 / 4,8 / 4,8 (1–3, 1–4, 3–4).

**Plant lamače: M1 je slepé** (0 párů ve 12 bězích, 2 programy × 2 řezy × 3 vážení). Program lamače píše každé písmeno vlastní nití přes jeho znak řady, a jeden program píše z jednoho prstence; kusy jednoho slova tedy leží na jednom prstenci a jejich rozdíl je rozdíl míst písmen na řadě, posun disku se v něm odečte. Pro programy lamače tedy rozdíly uvnitř slova o otočení nic neřeknou z principu, ne pro malou sílu.

**M2 kontrolou neprošla** (přidané, protože M1 je pro lamač slepé): na plantech po niti nenašla otočný prstenec v žádném běhu na knize (0 z 1 až 3), na plantu lamače nejvýš 2 z 2 a v 7 z 12 běhů falešný poplach (1 až 2 prstence). Její čísla na rukopisu se neberou.

**Rukopis** (kniha, nejlevnější rozklad, z nad N1 / N3; v závorce 100 losů, `envelope_ring_offsets_book_draws100_run.txt`):

| pár | book z N1 | book z N3 | gain z N1 | gain z N3 |
|---|---|---|---|---|
| 1–2 | −5,0 | −2,0 (−1,6) | 9,2 | 0,2 (0,1) |
| 1–3 | 4,4 | −0,4 (−0,3) | −4,3 | −0,4 (−0,5) |
| 1–4 | −4,1 | 0,3 (0,3) | 6,7 | 0,1 (−0,1) |
| 2–3 | 7,1 | −2,4 (−2,3) | 5,6 | 0,8 (0,8) |
| 2–4 | −0,5 | −1,1 (−1,4) | −2,9 | −1,3 (−1,3) |
| 3–4 | −1,8 | −1,6 (−1,5) | −2,2 | 2,0 (1,7) |

Nad N3 nic. Vysoká z nad N1 (i u téhož prstence, 1–1 gain 11,3) dělají slova, která se na stránce opakují: opakované slovo dá na stránce opakovaný rozdíl, N1 slovo rozbije, N3 ho nechá; proto pravidlo chce obě nuly. Vážení přes všechny rozklady: 1–3 gain z 6,4 nad N1, 3,1 nad N3 z 20 losů, ze 100 losů 2,5, pod pravidlem; nejlevnější rozklad, který měl na plantu asi třikrát větší sílu, ten pár nevidí (−0,4). Jediný rozklad nic. Nit v nakresleném postavení (drawn proti N2) mezi prstenci z ≤ 1,7. Čtené stránky po odstavcích: žádný pár nad pravidlem v žádném vážení (mezi různými prstenci z N3 nejvýš 1,4).

> !! Rozdělení disků z obálky nezúžené. Žádné z `1|2|34`, `1|23|4`, `12|3|4`, `12|34`, `123|4` data nepodporují ani nevylučují: u modelu „kusy slova po jedné niti napříč prstenci“ chybí signál pro všechna rozdělení stejně, a pro programy lamače (kus na písmeno) měření sílu nemá.

**Výsledek:** ne pro skládání slova z kusů po jedné niti přes víc prstenců u ~30 % slov a víc, v kterémkoli rozdělení (kontrola prošla: plant se 30 % má otočný pár z 12,5 až 14,0 nad N3, rukopis všude ≤ 2,4). Pro rozdělení disků v prostoru lamače nerozhodnuto, měření je pro kus na písmeno slepé.

**Meze:** pod ~15 % slov na niti slepé; páry s prstencem 2 neurčí (řada čtyřikrát), takže `1|2|34` a `12|34` neodliší ani u plantu; nastavení se mění po stránce (kniha) a po odstavci (čtené stránky), jiná hodina otočení (řádek, slovo) neměřená; plant po niti je náš model (jedno písmeno na slovo, 1 až 3 kusy, nit přes znak řady), RemoteFox ho neřekl; M2 bez kontroly; čtení kola od 2. 11. (zkouška).

**Soubory:** `scripts/analysis/kolo/envelope_ring_offsets.py`, test `tests/analysis/test_envelope_ring_offsets.py`, výpisy `envelope_ring_offsets_run.txt` (planty, rukopis, síla), `envelope_ring_offsets_book_draws100_run.txt` (rukopis knihy, 100 losů), `envelope_ring_offsets_low_share_run.txt` (planty 15 % a 10 %), FAKTA I273.
