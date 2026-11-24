# 2026-11-24 wordwise_units

```toml
jmeno = "wordwise_units"
datum = 2026-11-24
co = "Rukopis jako šifra bez stavu slovo za slovo, slovo rozřezané na jednotky kanonu (tolik symbolů na slovo, kolik má latinské slovo písmen), na cestě členů bez pootočení (hledání řádků symbolů, řešič baterie, testy) proti nulám `inside` a `chain`"
otazka = "Čte se rukopis jako šifra bez stavu, slovo za slovo, kde slovo rukopisu drží tolik symbolů jako latinské slovo písmen?"
mira = "holé C_latin, d2, E_covered, E_bits, podíl písmen v latinských tvarech o 4 a o 6 a více písmenech po cestě: untwist.searched (latina, trojice, 20 startů), decrypt.solve (jeden klíč, celý text jeden úsek); z proti nule a pořadí mezi 20 losy. Přečteno = C i E z >= 5 proti oběma nulám; kandidát = přečteno, C i E nad všemi 20 losy obou nul a tvary o 6 a více písmenech nad všemi losy `chain`"
nula = "týmž kódem, 20 losů každá, losovaná na symbolech před hledáním: `inside` (symboly slova v novém pořadí) a `chain` (symbol losovaný podle symbolu před ním, zvlášť uvnitř slova a přes mezeru; délky slov drží)"
kontrola = "předpověď v `wordwise_units_plan.txt` před během; prošla celá. Latina slovo za slovo (vlastní délky slov na řádcích rukopisu): přečteno, nižší z 8,2, písmen zpátky 1,00. Latina nasekaná na slova rukopisu (přes hranice slov): přečteno, 13,8. Latina slovo za slovo s 2 až 3 homofony podle sousedního písmene (42 druhů symbolů): přečteno, 5,8, písmen zpátky 0,99. Všechny tři nad všemi 20 losy obou nul a splní pravidlo kandidáta. Šum: ne (z 1,6 a −0,1). Text z řetězu dvojic: ne proti `chain` (z 0,2 a 0,9)"
skript = "workbench/b0/2026-11-24_slovo/slovo_wordwise_null.py (`--set units`); nuly scripts/box/battery/decrypt.py"
commit = "viz git log"
verdikt = "ne: rukopis se jako šifra bez stavu slovo za slovo po jednotkách kanonu nečte na žádné ze čtyř os; kandidát není"
vysledek = "nižší z (C a E, obě nuly): kanon 1,35, řez po `l` 0,45, lavice rozepsaná 0,62, bez prvních řádků odstavců −1,27; latinské kontroly 5,8 až 13,8. Holá E rukopisu 0,45 až 0,59 proti mediánu `chain` 0,50 až 0,51 (latina 0,79 až 0,82). Písmena v tvarech o 6 a více písmenech: rukopis 0,01 až 0,04, latina 0,43 až 0,47. Jednotky kanonu stojí těsně nad všemi 20 losy `chain` (E 0,589 proti nejvyššímu 0,580), po řezu po `l`, s rozepsanou lavicí i bez prvních řádků to zmizí. Skóre hledání je na všech osách nad všemi losy `chain` (o 0,11 až 0,31 bitu na symbol)"
fakta = ["I398"]
soubory = ["wordwise_units_plan.txt", "wordwise_units_run.txt", "wordwise_units_part0.jsonl", "wordwise_units_part1.jsonl"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree slovo_1124), 24. 11. 2026 08:49 CET"
```

**Otázka.** Pokračování `2026-11-24_wordwise_null`: tam řezy členů `none` dělaly ze slova dva symboly, takže slovo rukopisu latinským slovem být nemohlo. Tady slovo drží jednotky kanonu (průměrně 4 na slovo). Otázku a osy zadala agentka kola, ne RemoteFox; jeho slova, o která se opírá: 20. 11. 2026 „jak doprdele poznate ze jste neco nasly nebo ne?“, 13. 11. „chci mit potvrzene ze to budeme schopni najit kdyz to najdeme“.

**Text a druhy symbolů** (`wordwise_units_plan.txt`, zapsáno 07:47 před během). Osm stránek, které čtou rodiny (`box.sources`, jeho čtení, kde je): 300 řádků, 2 866 slov.

| osa | symbolů | druhů | co je jinak |
|---|---|---|---|
| `canon` | 11 329 | 35 (25 aspoň dvacetkrát) | jednotky kanonu: `ch`, `sh` znaky kola, lavice s vysokým znakem jedna jednotka, rodina `a` jedna jednotka |
| `ljoint` | 11 329 | 35 | slovo rozříznuté za jednotkou končící na `l`, kde dvojici znaků nemá žádná položka kola (spoje z `l_joints.py`): 317 řezů, 3 183 slov |
| `bench` | 11 649 | 30 | lavice jako `e` + znak + `e` (`sources.BENCH_BEFORE_9NOV`, pořadí `ete`) |
| `nofirst` | 9 761 | 35 | bez prvního řádku každého z 39 odstavců (261 řádků) |

Hledání klade každý druh symbolu na jeden ze 17 řádků; druhy, které sdílejí řádek, jsou homofony jeho písmene. Je to stejné jako v `untwist`: 35 druhů na 17 řádků znamená v průměru dva druhy na písmeno.

**Výsledek** (`wordwise_units_run.txt`; text | medián `chain` | z; „nad“ = nad kolika z 20 losů `chain`):

| text | C_latin | E_covered | tvary ≥ 6 (text / `chain`) | skóre hledání nad | kandidát |
|---|---|---|---|---|---|
| latina slovo za slovo | −3,155 \| −3,877 \| +8,2 | 0,815 \| 0,511 \| +20,8 | 0,47 / 0,02 | 20 | (splní) |
| latina, homofony podle souseda | −3,153 \| −3,889 \| +6,0 | 0,789 \| 0,540 \| +5,8 | 0,43 / 0,02 | 20 | (splní) |
| latina nasekaná na slova rukopisu | −3,152 \| −3,899 \| +13,8 | 0,811 \| 0,501 \| +20,1 | 0,46 / 0,02 | 20 | (splní) |
| šum | −4,729 \| −4,819 \| +1,6 | 0,394 \| 0,392 \| +0,1 | 0,01 / 0,00 | 0 | ne |
| text z řetězu dvojic | −4,065 \| −4,097 \| +0,2 | 0,567 \| 0,510 \| +0,9 | 0,03 / 0,02 | 6 | ne |
| rukopis `canon` | −3,869 \| −4,101 \| +2,1 | 0,589 \| 0,509 \| +1,4 | 0,04 / 0,02 | 20 | ne |
| rukopis `ljoint` | −3,906 \| −4,120 \| +1,9 | 0,523 \| 0,505 \| +0,5 | 0,02 / 0,02 | 20 | ne |
| rukopis `bench` | −3,912 \| −4,087 \| +1,8 | 0,528 \| 0,497 \| +0,6 | 0,03 / 0,02 | 20 | ne |
| rukopis `nofirst` | −3,747 \| −4,078 \| +3,4 | 0,448 \| 0,510 \| −1,3 | 0,01 / 0,02 | 20 | ne |

- **Proti `inside` stojí rukopis vždy** (C z 7,4 až 14,9), ale stejně tam stojí text z řetězu dvojic (C z 7,9, E z 5,3: proti samotné `inside` by byl „přečtený“). Říká to jen, že jednotky ve slově mají pořadí.
- **Rukopis má víc než dvojice, ale latina z toho není.** Skóre hledání je na všech čtyřech osách nad všemi losy `chain` (−3,86 až −4,04 proti nejvyššímu losu −4,12 až −4,17), C taky skoro vždy (20, 20, 19, 20 z 20). Do latinských tvarů se to nepřenese: E je nad nulou o 0,08 jen u `canon`, jinde na nule nebo pod ní; latina je nad nulou o 0,25 až 0,31. Tvary o 6 a více písmenech má rukopis 0,01 až 0,04, latina 0,43 až 0,47.
- **`canon` je jediná osa nad všemi losy** (C, E i tvary ≥ 6; E 0,589 proti nejvyššímu losu 0,580). Kandidát to není: z 2,1 a 1,4 je pod prahem 5 a odstup od nejvyššího losu je 0,009. Na ostatních třech osách to nedrží.
- **Co řešič čte** (f66r):
  - `canon`: `.50` „cri esuura ectura tpc tusta trra actul tenctr esuril“, `.51` „lc tusua desuuri esi esura desuura desi esura destr“, `.54` „desuuera desuera desuera desi tusa desuuera esura seria“, `.55` „asuuera teusuua esuera tusuera desuua rasa tre sesi“
  - `ljoint`: `.50` „den tassec tdisec ild ispic eeec cdise ita die tusere“, `.51` „ep esusc itussed tur tusec itussec itur tusec ituee“, `.54` „itusstec itustec itustec itud esuc itusstec tusec utedc“, `.55` „cusstec itsussc tustec isustec itussc ecuc iet atan“
  - `bench`: `.50` „ian tessac tiesac eii esuec oaac ciesu etiiea tusalu“, `.51` „ur osusc itussam tul tusac itussac itul tusac ituoa“, `.54` „itusstac itustac itustac itum osuc itusstac tusac utamc“, `.55` „cusstac etsussc tustac esustac itussc acuc esest iten“
  - `nofirst` (`.50` je první řádek odstavce, není v textu): `.51` „al osast fiassec iar iaset fiasset fiar iaset fiaoe“, `.54` „fiassiet fiasiet fiasiet fiac osat fiassiet iaset aiect“, `.55` „tassiet uisasst iasiet usasiet fiasst etat uei diam“
  - Čtení je žvatlání rukopisu přepsané do latinky (`.54`: `qokeeody qokeody qokeody qokar sheky qokeeody` → „desuuera desuera desuera desi tusa desuuera“), ne slova.

**Kontroly a co unese cesta.**
- Délky slov rukopisu u latiny slovo za slovo držet nejdou (latinské slovo má svou délku). Moje osa: latinská slova s vlastními délkami, řádek jich bere tolik, aby držel symbolů jako řádek rukopisu (12 295 symbolů); druhy symbolů jako rukopis (35: každé písmeno dva homofony, nejčastější písmeno tři, losované rovnoměrně). Druhá kontrola je táž latina nasekaná na délky slov rukopisu; vyšla podle předpovědi jako přečtená (běží přes hranice slov, d2 na nule).
- Homofony podle sousedního písmene (osm nejčastějších písmen tři homofony, ostatní dva, 42 druhů; který se píše, říká písmeno před ním ve slově, první písmeno slova vždy první homofon): v ostrém běhu se vrátila napoprvé (0,99) a je přečtená. Ve zkoušce startů před během se ale vrátila jen ve 2 pokusech ze 6 (0,987; jinak 0,00 až 0,50), i na 20 startech. Cesta ji tedy unese, ale ne spolehlivě: na 20 startech se vrátila ve 2 pokusech ze 3 (zkouška 1 ze 2, ostrý běh 1 z 1), na 4 a 8 startech v 1 ze 4. To je mez verdiktu.

**Meze.**
- Ruka 2 ZL (41 967 symbolů, 37 druhů) vynechána: do hodiny výpočtu se nevešla (text a jeho 40 losů by stál asi čtyřikrát víc než osa na osmi stránkách). Opakování na jiném textu tedy chybí.
- Rukopis se hledal jednou (20 startů). U šifry s homofony podle souseda může jedno hledání pravdu minout (2 návraty ze 3); „ne“ pro ni je slabé, pro šifru s homofony losovanými nezávisle platí (latina se vrací na 4 startech ze 4).
- Jen latina (řešič a slovník baterie jsou latinské), jen symbol = jedno písmeno. Jednotka kanonu jako dvě písmena, slabika nebo nomenklátor tu souzené nejsou (`2026-11-24_battery_limits`: slabiky baterie nevidí).
- Řešič dostal celý text jako jeden úsek (jako ve `wordwise_null`). Jedno semínko; kandidát není, opakování s jiným semínkem nebylo třeba.
- `nofirst` má E pod nulou `chain` (0,448 proti 0,510) při C nad ní: řešič skončil u klíče, který dává vyšší věrohodnost a méně tvarů. Holá E se semínkem řešiče hýbe (`wordwise_null`, až o 0,11).
- Práh 20 startů a vynechání ruky 2 jsem zapsala do plánu v 07:50, první výsledek přistál v 08:06. Průběžné výsledky jsem viděla v 08:08 a 08:22; nic jsem po nich neměnila.
- Řez po `l` řeže každý spoj za `l` / `al` (317), ne jen první ve slově; `l_joints.py` měřil první.

**Z anomálie.** Rukopis po jednotkách není od svého řetězu dvojic k nerozeznání jako u řezů po dvou symbolech: hledání v něm najde o 0,11 až 0,31 bitu na symbol víc, a latinské tvary z toho nevzniknou. Hypotéza (moje, neměřená): to, co je nad dvojicemi, je tuhé pořadí jednotek ve slově (trojice uvnitř slova, `qo`-`k`-`e`-`e`-`d`-`y`), tedy stavba slova, ne jazyk. Zkouška: táž cesta proti nule, která drží trojice jednotek uvnitř slova; kdyby rukopis stál i nad ní a latina taky, je tam něco delšího než stavba slova.

**Soubory.** `wordwise_units_plan.txt` (osy, druhy symbolů, úlohy, předpověď, zkouška startů, rozhodnutí před výsledky), `wordwise_units_run.txt` (tabulka), `wordwise_units_part0.jsonl` (kontroly), `wordwise_units_part1.jsonl` (čtyři osy rukopisu; každý záznam text, 20 + 20 losů, z, čtení). Výpočet 2 procesy, 59 minut, asi 1,8 jádro-hodiny (x86).
