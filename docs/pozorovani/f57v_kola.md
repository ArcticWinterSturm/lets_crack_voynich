# Kola podle f57v: stránka postavená jako pomůcka a rodina jejích čtení

> !! **Stav: pilot, 5. 10. 2026.** Kolo je postavené jako přesná kopie stránky a nad ním rodina 66 milionů způsobů, jak ho číst. Pilot zkusil 240 z nich na třech textech a totéž na dvanácti kontrolních kolech se stejným rozvržením a jiným obsahem. Dvě věci vyšly: (1) skoro žádné čtení nejde přečíst zpět, protože proti sedmnácti značkám jedné čtvrtiny stojí v prstencích jen 6 až 13 různých položek; (2) skutečné kolo nedopadlo líp než kontrolní. Zkouška na položkách „značky + slovo“ ani zkouška sloupce z f49v jako rozvrhu nastavení nenašly nic nad kontrolu. Z pilotu tedy o f57v neplyne nic; je to 240 čtení z 66 milionů a tři ze čtyř vlastností čtení středu jsou odhad jedné čtenářky.

*Zadání RemoteFox, 5. 10. 2026: „Nemůžeme prostě postavit skutečné prstence, které budou přesná kopie těch na stránce? A k tomu permutace odhadů kombinací, třeba prohoď tyhle čtvrtiny, když vyjde tohle.“ Domněnka: f57v je klíč, střed říká „udělej kolo a k tomu ještě jednu permutaci“, kříž uprostřed říká, co dělat, když vyjde která čtvrtina, a proto čtyři postavy stojí v tak zvláštních pózách a ukazují na sebe. Skripty `scripts/archive/f57v_wheel.py` (kolo) a `scripts/archive/analysis/f57v_wheels.py` (rodina, zkoušky, hledání), výpis `data/results/2026-10-05_f57v_wheels/f57v_wheels_run.txt`, tabulka `data/results/2026-10-05_f57v_wheels/f57v_wheels.tsv` (řádek za každého člena, kolo a text). Měření stránky, ze kterého se vychází, je v `docs/pozorovani/f57v_kotouc.md`; čtení položek „značky + slovo“ ze strany stavby slova v `docs/pozorovani/f57v_polozky_cteni.md`.*

## 1. Co je postavené

![Kolo postavené podle f57v: čtyři prstence s položkami na změřených úhlech, čtyři čtvrtiny řady, půlky A a B, postavy, ruce a pořadí čtvrtin](../../images/znacky/f57v_kolo.svg)

Kolo je objekt v počítači, který drží všechno, co je na stránce změřené, a nic navíc:

- **Čtyři prstence** s každou položkou na úhlu, kde stojí na skenu (`data/f57v_prstence.tsv`): první prstenec 54 položek, druhý 68 značek, třetí 31, čtvrtý 35. Nic není srovnané do pravidelné mřížky.
- **Řada.** Druhý prstenec je sedmnáct značek čtyřikrát dokola. Jeden průchod je jedna čtvrtina; čtvrtiny nejsou po 90°, ale 97,7°, 88,9°, 84,7° a 88,7°, jak je písař napsal.
- **Rozdíly mezi průchody** si kolo najde samo z tabulky: deváté místo je `f` / `f` / `p` / `p` a šestnácté `I` / `c` / `c` / `c`. Deváté místo dělí kolo na dvě půlky (A s `f`, B s `p`).
- **Střed:** osm slov (čtyři do kříže, čtyři podél kružnice), čtyři postavy s tím, z které strany je která vidět, a dvě ruce, které sahají k vnitřní kružnici (na 37° a 215°, skoro přesně proti sobě).
- **Otáčení.** Kterýkoli prstenec jde pootočit o libovolný úhel. Pootočení „o k míst“ znamená úhel, který přenese začátek řady na její k-tou značku; je to tedy úhel, který stránka opravdu má, ne násobek 5,3°.
- **Čtení.** Na úhlu stojí položka, která ho překrývá; v mezeře ta s bližším okrajem. „Co stojí proti značce“ bere k tomu toleranci půl běžné mezery čteného prstence (0,95° v prvním, 1,48° ve třetím, 1,55° ve čtvrtém): značka mířící do mezery tak vezme oba sousedy, značka mířící do slova jen to slovo.

Kontrola stavby: pravidlo, kterým kolo hledá položky „jedna až tři značky a slovo za nimi“, najde 19 z 20 položek změřených ručně (`data/f57v_polozky.tsv`); dvacátá se liší jen tím, že přepis píše `saly` a sken `sal` + `y`.

**Kolik místa na kole je.** Proti sedmnácti značkám jedné čtvrtiny nestojí sedmnáct různých věcí:

| co se čte proti značce | 1. čtvrtina | 2. | 3. | 4. | všech 68 značek |
|---|---|---|---|---|---|
| celá položka prvního prstence | 13 | 10 | 11 | 11 | 42 |
| celá položka třetího prstence | 9 | 9 | 7 | 8 | 29 |
| celá položka čtvrtého prstence | 11 | 9 | 6 | 6 | 23 |
| začátek z 1., jádro ze 3., koncovka ze 4. prstence | 16 | 13 | 12 | 11 | 50 |
| značka řady sama | 16 | 16 | 16 | 16 | 18 |

Slova jsou širší než značky, takže pod dvěma až čtyřmi značkami stojí totéž slovo. A řada sama má `r` na dvou místech (4. a 12.), takže sedmnáct míst dává jen šestnáct různých značek. Tohle číslo rozhoduje o všem dalším.

## 2. Rodina strojů

Obsah je daný stránkou. Mění se jen to, jak se čte. Každý člen rodiny má krátký kód z deseti polí, ze kterého se dá kdykoli postavit znovu, například `l-P134-m-g-b-l-0321-v-0-0`.

| pole | co určuje | možnosti |
|---|---|---|
| jednotka | co je jeden kus vstupu | `l` písmeno (17 nejčastějších písmen textu dostane 17 míst řady v abecedním pořadí), `s` slabika, `w` slovo (68 nejčastějších dostane 68 značek); co místo nemá, se nezapíše |
| výběr | co místo vybírá | `M` značku řady samu; `W` celou položku jednoho prstence; `J` totéž, položky jednoho slova textu psané dohromady; `P` začátek, jádro a koncovku ze tří prstenců u téže značky; `T` tři jednotky po sobě: první dá začátek, druhá jádro, třetí koncovku; `X` dvě jednotky jako souřadnice: první kolo pootočí, druhá se čte. S volbou prstenců 22 možností |
| ukazatel | kde se čte | `m` pod značkou; `x` zrcadlově přes osu dvou rukou, které sahají k prstencům |
| krok | čím se kolo posouvá | `n` ničím; `p` každým napsaným kusem; `w` každým slovem textu; `l` každým řádkem; `g` posledním napsaným znakem (jeho místo v řadě: šifra, která se srovnává sama); `u` právě zapsanou jednotkou |
| pohyb | co se posouvá | `q` čtvrtina (podle pořadí); `t` čtený prstenec; `b` obojí |
| klid | kdy se vrací na začátek | `l` řádek, `p` odstavec, `g` stránka, `n` nikdy |
| pořadí | pořadí čtyř čtvrtin | všech 24; `0321` je to, které dnes čteme z rukou postav |
| program | co se stane, když vyjde která čtvrtina | `n` nic; `c` čte se ve čtvrtině, na kterou postava ukazuje; `w` čtvrtiny se prohodí po dvojicích; `o` každá druhá se čte z opačné strany kola; `b` každá druhá pozpátku; `r` každá druhá z dalšího prstence; `v` podle toho, jak je postava nakreslená: zepředu jak stojí, zezadu z opačné strany kola, z profilu o čtvrtinu vedle |
| půlka | co dělá půlka s `p` na devátém místě | `0` nic; `b` řada pozpátku; `o` opačná strana; `r` další prstenec; `x` kus napsaný pozpátku |
| rozvrh | sloupec z f49v jako nastavení po řádcích | `0` vypnuto; jinak dvě písmena, viz oddíl 5 |

Dohromady 66 306 240 kódů (po vyřazení kombinací, které se nemůžou lišit). Nedají se projít všechny; berou se losem se zapsaným semínkem, polovina s pořadím čteným z rukou a polovina s jiným.

**Co rodina bere z rukopisu.** Jedinou tabulku: zvyk ve slévání, tedy jak často se kus o jednom nebo dvou znacích píše dohromady s dalším slovem podle jeho prvního znaku (z lichých stránek podoby B: před `y` 94 %, `d` 93 %, `k` 87 %, `ch` 70 %, `q` nikdy; v průměru 80 %). A seznam znaků rukopisu podle četnosti. Žádnou tabulku toho, co po čem následuje.

## 3. Dvě podmínky před měřením

**(a) Jde to přečíst zpět.** Napsaný text (už slitý podle zvyku) se čte jen s kolem v ruce; čtenář sleduje stav podle týchž pravidel. Jednotka se počítá, když ji dají všechna čtení, která zbydou. Měří se podíl přečtených jednotek, podíl písmen celého vstupu, která se vrátí, a kolik jednotek stojí jeden poškozený znak. Stroj, který přečíst nejde, není šifra. Práh je 80 % přečtených jednotek.

**(b) Píše z materiálu stránky.** Každý napsaný kus je značka řady, položka prstence nebo složenina začátku, jádra a koncovky položek; kód člena říká které. Kontroluje se to na napsaných kusech a vyšlo to u všech členů na 100 %.

## 4. Síto a kontrolní kola

**Síto** je osm čísel spočítaných vlastním lehkým kódem na prvních 2 000 napsaných slovech: šev (kolik říká poslední znak slova o prvním znaku dalšího), podíl čtyř nejčastějších jader, návaznost slov (proti slovům zamíchaným uvnitř řádku; první a poslední slovo řádku zůstává na místě, jinak vyjde záporně i rukopis), délka slova a její rozptyl, počet různých slov, podíl slov psaných jednou a podíl slov se znakem, který je v rukopisu vzácnější než 0,1 %. Vzdálenost textu od rukopisu je průměr odchylek v násobcích kolísání mezi okny rukopisu. Členové se vybírají na lichých stránkách podoby B a hodnotí na sudých.

Aby bylo jasné, co vzdálenost znamená: lichá půlka B je od sudé 0,45; podoba A od podoby B 3,46.

**Kontrolní kola** mají stejné úhly, stejné čtvrtiny a jiný obsah. Jsou tři druhy, od každého čtyři:

- *přeházené*: položky prvního, třetího a čtvrtého prstence rozdané znovu mezi jejich místa;
- *nahrazené*: každá položka nahrazená slovem rukopisu o stejném počtu znaků (jednotlivý znak znakem, který rukopis píše samostatně);
- *obyčejná řada*: sedmnáct značek nahrazeno sedmnácti nejčastějšími znaky rukopisu.

Jestli kontrolní kola dopadnou stejně jako skutečné, hledání o f57v nic neříká.

## 5. Tři zkoušky ještě před měřením

### Položky „značky + slovo“ jako vypracované příklady

V prvním a třetím prstenci stojí dvacet skupin: jedna až tři značky a za nimi slovo. Čtení jako souřadnice: poslední značka je místo v řadě, značky před ní nastavení kola; člen rodiny má na těch souřadnicích najít slovo, které za nimi stojí. Zkusilo se 2 735 členů, každý v jedné poloze pro všechny skupiny (nejlepší ze čtyř). Kontrolní kola si skupiny hledají stejným pravidlem.

| kolo | členů, kteří najdou aspoň jedno slovo | nejvíc slov | nalezené části slov, průměr na člena |
|---|---|---|---|
| stránka | 496 | 3 | 2,35 |
| přeházená (4) | 125 až 559 | 1 až 3 | 1,76 až 2,42 |
| nahrazená (4) | 180 až 494 | 1 až 2 | 1,37 až 1,96 |
| obyčejná řada (4) | 475 až 673 | 3 až 4 | 1,93 až 2,10 |

Tři z dvanácti kontrolních kol mají členů s nálezem stejně nebo víc, jedno má víc nalezených částí. Nejlepší člen stránky z 2 735 našel tři slova z dvaceti. Je to počet, jaký dává i kolo s přeházenými slovy: nálezy dělá to, že slovo stojí hned vedle svých značek a krátká čtení se k němu dostanou zeměpisem. **Souřadnice se nepotvrdily.** Shoduje se to se čtením položek z druhé strany (`docs/pozorovani/f57v_polozky_cteni.md`: stejná značka na stejném místě nedává stejný okraj slova).

Druhé čtení, podle téhož dokumentu: značky nejsou souřadnice slova za nimi, ale **záznam stavu po slově před nimi**. U šifry, která se srovnává sama, určuje stav poslední napsaný znak. Poslední znak slova před skupinou je poslední značkou skupiny ve 3 skupinách z 20 (kontrolní kola 1 až 3). Se čtením „na kterou značku kolo po tom slově ukazuje“ (1 491 čtení ukazatele) je to některá ze značek skupiny v průměru 2,02krát z 20; kontrolní kola 0,57 až 2,44, tři z dvanácti stejně nebo víc. **Ani tohle nad kontrolu nevyšlo.**

### Sloupec z f49v jako rozvrh nastavení

Námět z 5. 10.: sloupec `p o r y e ɔ` před řádky f49v, zapsaný třikrát pod sebou, je rozvrh, jak kolo nastavit na kterém řádku. Čtyři z šesti znaků jsou místa řady (`p` 9, `o` 1, `r` 4 nebo 12 podle tvaru, `y` 15); `e` a oblouček místo nemají. Cyklus běží přes hranice odstavců. První cyklus začíná `f` a má první tvar `r`, další dva `p` a druhý tvar, stejně jako půlky kola.

V rodině je to pole „rozvrh“: řádek k stránky nastaví kolo na místo k-tého znaku cyklu. Co dělají `e` a oblouček, je parametr se třemi čteními: `k` nechají poslední nastavení, `r` vrátí kolo do klidu, `q` posunou o čtvrtinu (oblouček o dvě). Druhé písmeno říká, která podoba cyklu platí: `a` podoba s `f` a `r` na čtvrtém místě (vynutí půlku A), `b` podoba s `p` a `r` na dvanáctém (půlka B), `c` první cyklus stránky `a` a další `b`, jak je to na f49v. Přerušení cyklu na f49v (`k`, `d`, `y`) jsou také místa řady a ve zkoušce se tak berou; `s` a `@164` nenastavují nic a jejich řádky se vynechávají.

Přímá zkouška na f49v: umí člen v nastavení, které dává znak řádku, napsat části slov, která na tom řádku opravdu stojí, častěji než se znaky sloupce zamíchanými mezi řádky? (Stejná kontrola jako u dřívějšího testu T5.)

| čtení `e` a obloučku / podoba | členů | s p ≤ 0,05 | čekáno náhodou | nejnižší p |
|---|---|---|---|---|
| nechají nastavení / a, b, c | 240, 208, 234 | 3, 9, 14 | 12,0; 10,4; 11,7 | 0,028; 0,012; 0,002 |
| klid / a, b, c | 210, 197, 223 | 10, 6, 10 | 10,5; 9,9; 11,2 | 0,002; 0,006; 0,002 |
| další čtvrtina / a, b, c | 191, 233, 234 | 23, 23, 15 | 9,6; 11,7; 11,7 | 0,006; 0,002; 0,002 |
| všechna | 1 970 | 113 | 98,5 | 0,002 |

Sto třináct členů z 1 970 pod pěti procenty je tolik, kolik dá náhoda (98,5), a nejnižší hodnota 0,002 je nejmenší, jakou 500 zamíchání umí dát. Čtení „další čtvrtina“ má členů pod pěti procenty dvakrát víc, než se čeká (23 a 23 proti deseti a dvanácti); členové ale nejsou nezávislí (liší se často jen jedním polem), takže to beru jako místo, kam se v plném hledání podívat, ne jako nález. Kontrola zasazeným signálem: když se polovina slov každého řádku nahradí kusy, které člen v daném nastavení píše, test to najde u 60 členů z 60. Slabší vliv (na čtvrtinu slov a méně) zkoušený nebyl. **Sloupec jako rozvrh nastavení se na f49v nepotvrdil.**

## 6. Co ukázal pilot

240 členů, tři texty (francouzský, nizozemský a okcitánský z deseti textů, na kterých se měří rodina šifer), třináct kol, 9 912 běhů.

**Čtení zpět.** Kolik členů z 240 přečte zpět aspoň daný podíl toho, co napsali:

| kolo | aspoň 30 % | aspoň 50 % | aspoň 80 % | aspoň 95 % | nejlepší |
|---|---|---|---|---|---|
| stránka | 32 | 5 | 1 | 0 | 85 % |
| přeházená (4) | 22 až 28 | 3 až 6 | 1 | 0 | 85 % |
| nahrazená (4) | 25 až 34 | 5 až 11 | 1 až 2 | 0 | 85 až 89 % |
| obyčejná řada (4) | 31 až 33 | 5 | 1 | 1 | 100 % |

Polovina členů přečte zpět nejvýš 5 % jednotek. Jediný člen, který na stránce projde prahem 80 %, čte jen řadu značek (písmeno → značka), takže na obsahu ostatních prstenců vůbec nezávisí, a 90 % jeho slov obsahuje znak, který rukopis skoro nepíše. Kolo s obyčejnou řadou ho přečte na 100 %, stránka jen na 85 %, protože řada má `r` dvakrát. Jeden poškozený znak stojí tohoto člena 2,4 jednotky.

Důvod je tabulka z oddílu 1: sedmnáct značek ukazuje na 6 až 13 různých položek. Kolo, na kterém se proti značce čte slovo ze sousedního prstence, tedy nejde číst zpět, ať se k němu přidá jakákoli permutace čtvrtin, protože permutace počet různých položek nezvětší. Čtení zpět by šlo, jen kdyby čtenář znal ještě něco, co na stránce není vidět (například kterou ze značek nad dlouhým slovem písař myslel).

**Síto: stránka proti kontrolním kolům.** Nižší vzdálenost znamená blíž k rukopisu.

| mezi členy | kolo | nejlepší člen | průměr pěti nejlepších | medián |
|---|---|---|---|---|
| všichni (bez podmínky čtení) | stránka | 2,64 | 3,27 | 4,83 |
| | přeházená | 2,53 až 4,02 | 3,51 až 3,85 | 4,69 až 4,81 |
| | nahrazená | 2,44 až 3,40 | 2,61 až 3,36 | 4,80 až 4,99 |
| | obyčejná řada | 3,04 | 3,32 až 3,54 | 4,83 |
| přečtou aspoň 30 % | stránka (32 členů) | 3,64 | 4,14 | 4,98 |
| | přeházená | 3,76 až 4,44 | 4,14 až 4,41 | 4,83 až 5,37 |
| | nahrazená | 2,29 až 4,12 | 3,85 až 4,51 | 5,43 až 5,58 |
| | obyčejná řada | 3,64 až 4,32 | 4,04 až 4,08 | 5,03 až 5,40 |

- Bez podmínky čtení jsou stejně blízko nebo blíž než stránka 2 kontrolní kola z 12 podle nejlepšího člena, 3 podle pěti nejlepších a 8 podle mediánu. Mezi členy, kteří přečtou aspoň 30 %, jsou to 4, 8 a 2 z 12.
- **Stránka leží uprostřed kontrolních kol.** Nejblíž rukopisu se ze všeho dostalo kolo s nahrazenými slovy (2,29 a 2,44), ne stránka.
- Nejlepší člen stránky (`w-T431-m-g-t-g-0321-c-b-0`, vzdálenost 2,64) má šev 0,243 (rukopis 0,252) a 649 různých slov (rukopis 658), ale přečte zpět 15 % toho, co napsal, a 14 % jeho slov má vzácný znak. Šifra to není. Pro srovnání: podoba A je od podoby B 3,46.
- Vzdálenosti jsou hrubé: nejlepší členové jsou od rukopisu šestkrát dál než jedna jeho půlka od druhé.

**Pořadí čtvrtin čtené z rukou.** Osm členů, u kterých na pořadí záleží, prošlo všech 24 pořadí. Pořadí čtené z rukou (1 → 4 → 3 → 2) mezi nimi skončilo na 1., 13., 22., 5., 23., 12., 7. a 6. místě. To je rozložení, jaké dá náhoda. Ve zkoušce položek má pořadí z rukou 2,38 nalezených částí na člena, ostatní pořadí 2,33.

## 7. Co udělá plné hledání a kolik to stojí

Jeden příkaz, jeden proces, obnovitelný (přeskočí, co už je v tabulce):

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/f57v_wheels.py full members=20000 > f57v_wheels_full_run.txt
```

Jeden běh trvá 136 ms (Raspberry Pi, vedle tří jiných úloh). Člen se měří na dvou textech a třinácti kolech, tedy 26 běhů: **tisíc členů je asi hodina, dvacet tisíc asi dvacet hodin**. Dá se rozdělit mezi procesy volbou `part=1/3`, `part=2/3`, `part=3/3` (každý píše do vlastní tabulky, výpis pak `report full`). Co projde čtením zpět a sítem, půjde plným měřením 36 měr přes `scripts/metrics.py`, až bude přestavěný.

Podle pilotu se ale nevyplatí pouštět rodinu tak, jak je. Devět členů z deseti nejde přečíst a u těch zbylých nerozhoduje obsah prstenců. Smysl má plné hledání až po tom, co se rozhodne jedna ze dvou věcí: buď se od čtení zpět ustoupí (pak se hledá jen „stroj, který píše podobně“, a to umí i kolo s jinými slovy), nebo se najde čtení, které místa na kole přidá. Kandidáti na takové čtení: slovo se neurčuje jednou značkou, ale dvojicí (značka, čtvrtina) přes všech 68 míst; položky se čtou po znacích, ne po slovech; čtvrtý prstenec je sám druhá stupnice.

## 8. Co to ukázat nemůže

- **Pilot je 240 čtení z 66 milionů.** Že mezi nimi nic není, neříká, že nic není v rodině. Říká, že skutečné kolo jako celek nevyčnívá, a to je tvrzení o průměru, ne o každém členu.
- **Rodina je moje volba.** Jiné rozumné čtení (jiné pořadí písmen na řadě, jiná jednotka, jiný způsob skládání slova) v ní být nemusí.
- **Síto je osm hrubých čísel** na 2 000 slovech. Plné měření má 36 měr a rozsahy z půlek rukopisu.
- **Zvyk ve slévání** je spočítaný hrubě (z dvojic, kde krátký kus není jedním ze začátků slova); přesnější míra je v `docs/FAKTA.md` P48 a počítá se z korpusu, který se právě přestavuje.
- **Texty bez kreseb.** Nový začátek po každém přerušení (A35) je tu jen začátek řádku; text přerušovaný kresbou se nemodeluje.
- **Zkouška položek** má dvacet položek a u přeházeného kola se skupiny hledají znovu, takže jich je 20 až 23. Nastavení, které slovo změní k nepoznání, se z dvaceti položek poznat nedá.
- **Zkouška f49v** vidí jen vliv na polovinu slov řádku, stejně jako T5.

## 9. Kde jsem hádala

Tohle jsou místa, kde je potřeba oko na skenu nebo rozhodnutí:

1. **Z které strany je která postava nakreslená** (horní zezadu, pravá zepředu, dolní z profilu tváří vlevo, levá z profilu tváří vpravo): jedna čtenářka, neověřeno (`remotefox_analyza_kola_pokusy.md`, deník 5. 10.). Na tom stojí program `v`.
2. **Pořadí čtvrtin z rukou** (1 → 4 → 3 → 2): levá postava sahá k dolní a dolní k pravé; že pravá navazuje na horní a horní na levou, je doplněk, aby se kruh zavřel. Začátek u horní postavy jsem zvolila proto, že její ruka sahá k prstenci.
3. **Co znamená „z profilu“**: tváří vpravo čtu jako o čtvrtinu po směru hodin, tváří vlevo proti směru. Mohlo by to být obráceně.
4. **Osa zrcadlení** vede přes dvě ruce na 37° a 215° (úhly z `docs/pozorovani/f57v_kotouc.md`, bledá ruka má chybu asi 3°).
5. **Písmena na řadě**: sedmnáct nejčastějších písmen textu v abecedním pořadí na sedmnáct míst. Stránka o tom neříká nic.
6. **Která čtvrtina je první** a že se čtvrtiny počítají od začátku řady (308,6°).
7. **Značka `@169;v`** na desátém místě beru jako jednu značku ze dvou znaků; jako poslední znak slova se proto nikdy „nenajde“.
8. **`f` a `p` na devátém místě a `I` na šestnáctém** jsou z přepisu; na skenu to ověřené není.
9. **Co dělají `e` a oblouček** ve sloupci f49v: tři čtení, která jsem zkusila, jsou má; „změna počtu `e`“ zkoušená nebyla.
10. **Dělení prstenců na položky** je podle skenu (`f` + `o` před `rkedam` může být slovo `fo`, `s` + `aiin` slovo `saiin`).
11. **Práh čtení zpět** 80 % a vedlejší práh 30 % jsou zvolené, ne odvozené.

## Soubory

`scripts/archive/f57v_wheel.py`, `scripts/archive/analysis/f57v_wheels.py`, `data/results/2026-10-05_f57v_wheels/f57v_wheels_run.txt`, `data/results/2026-10-05_f57v_wheels/f57v_wheels.tsv`, `images/znacky/f57v_kolo.svg`. Spouští se z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/f57v_wheels.py pilot > f57v_wheels_run.txt` (první běh asi 25 minut, další jen přepíše výpis z uložené tabulky).
