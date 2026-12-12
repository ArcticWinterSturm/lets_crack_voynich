# Lamač: co měří a co vyšlo (archiv)

> Doslovné znění stránky `remotefox/remotefox_bruteforcer.md` ze stavu k 15. 10. 2026, 16:40, archivované 18. 10. 2026. Současný stav je na [nové stránce](../distributed/bruteforcer.md).

Stav k 15. 10. 2026, 16:40. Lamač je sada programů, které zkoušejí, jak by se kolem z f57v dalo šifrovat: buď text zašifrují a porovnají s rukopisem, nebo z rukopisu hledají klíč. Každé číslo se čte jen jako odstup od **nuly** (stejný kód, ale kolo s přeházenými texty) a platí jen tam, kde prošla **kontrola** (náš vlastní text zašifrovaný se známým klíčem, který lamač musí najít naslepo). Jak to běží na strojích, je na stránce [Lamač: jak běží](../distributed/system.md); pojmy ve slovníčku na stránce [Šifra: co o ní odhadujeme](../../remotefox/remotefox_sifra_zjisteni.md). Starší znění téhle stránky je v [archivu](remotefox_bruteforcer_2026-10-15.md).

## Tři rodiny

![Tři rodiny lamače: síto šifruje francouzštinu programem kola a měří 36 měr proti rukopisu; lamač kola hledá žíháním otočení a klíč položka → písmeno; jádra hledají klíč jádro slova → písmeno nebo slabika. Každá má nulu a kontrolu.](../../images/lamac/tri_rodiny.svg)

Síto jde dopředu: vezme francouzštinu, zašifruje ji programem kola a ptá se, jestli z toho vyjde něco, co se chová jako voynichština. Lamač kola jde pozpátku: vezme rukopis a hledá otočení kola a klíč, pod kterým se čte jako jazyk. Jádra kolo nepotřebují: berou slovo bez rámu (začátku a koncovky) a ptají se, jestli je to písmeno nebo slabika. **Program kola** je jeden konkrétní postup: kde na kole leží písmeno (kruh 1 až 4), až dva tahy (pod, nad, naproti, o čtvrtinu, zrcadlově, vedle, dvojník) a co se opíše (celá položka, půlka, znak, kus sousedního prstence nad ní).

## Síto: šifruj a změř (I122)

![Síto: kolik z 36 měr padne do rozpětí rukopisu. Rukopis sám 36, zasazená šifra 27 proti své nule 16, nejlepší program kola 11 proti 2 (řezy 2/3 + 1/2 i 2/3 + 3/4) a 7 proti 0 (řez 2/3), prostá záměna písmen 5.](../../images/lamac/sito_miry.png)

Každý program zašifruje 3 000 slov staré francouzštiny ve třech podobách kola (řez mezi prstenci 2 a 3 je jistý, druhý řez buď mezi 1 a 2, nebo mezi 3 a 4). Nejdřív levná brána: kolik druhů koncovek a rámů text má proti rukopisu (víc než dvakrát = ven, skoro žádné = zdegenerovaný program). Co projde, dostane 36 měr rukopisu (délky slov, opakování, šev, informace na znak …) a podíl slov, která jsou slovy knihy. Totéž projde nula: tentýž program na kole se zamíchanými texty prstenců. Verdikt programu je odstup od jeho nuly.

Síto šifru najde: když místo rukopisu dostane náš text zašifrovaný programem `k2 below proj_below`, dá ten program na 1. místo ze 44 (27/36 proti nule 16). **Na rukopisu: ne.** Nejlepší program prvního seznamu dá 11/36 proti nule 2; programy, které opisují celé položky, dávají slova knihy (až o 32 bodů víc než nula), ale ne její statistiku (4 až 9 měr z 36).

- První seznam: 111 859 různých tabulek, všechny tři řezy celé (každý program jednou). U zhruba čtvrtiny programů neprojde branou počtů jejich vlastní nula, ty zůstávají bez verdiktu. Nejlepší zisk +8 / +9 / +9 měr (10 až 11 z 36 proti nule 2); slova knihy nejvýš +26,1 / +32,3 / +28,4 bodu nad nulou, vždy u opisu celé položky nebo průmětu.
- Druhý seznam: 631 256 programů (opisy 1 až 3 znaků, slepení „z kruhu 3, nebo z 1“), 3 × 600 střípků, běží.

Čísla: [zápis I122](EXPERIMENTY_do_2026-10-29.md#sito-programu-kola-sifruj-a-zmer-i122-bezi), `data/lamac_sito_summary_run.txt`, kalibrace `data/lamac_sito_plant_run.txt`.

## Lamač kola: oprava z 15. 10.

![Kontrola lamače kola před opravou a po ní. Vlevo bity na konci žíhání: před opravou 3,72 až 4,26 při každém nastavení, nad zasazeným klíčem 3,13; po opravě 3,01. Vpravo vrácená písmena klíče: před opravou 0 až 2 ze 17, po opravě 12 až 17 ze 17 podle běhu.](../../images/lamac/kontrola_oprava.png)

Lamač kola rozřeže text na kusy kola, žíháním hledá otočení kola (na stránku, nebo na stránku a řádek) a klíč položka → písmeno a skóruje bity na kus podle trigramů jazyka. Kontrola: francouzština zašifrovaná zasazeným klíčem; lamač musí vrátit aspoň 60 % otočení a dát zisk 0,1 nad nulou.

15. 10. se ukázalo, že kontrola klíč nevrací, a byly za tím dvě chyby:

- **Kvóta zahazování.** Lamač smí čtvrtinu znaků prohlásit za „nic“, ale čtvrtina se počítala ze všech 106 položek klíče, i těch, které v textu nejsou. Kontrola tak směla zahodit všech 23 výstupních znaků a od tisícího tahu neměřila nic; rukopis zahazoval 11 až 14 z 18. Teď se kvóta počítá jen ze znaků, které v textu jsou.
- **Hledání bez prohození.** Tah měnil jedno políčko klíče; prohodit dvě písmena neuměl. Ani s opravenou kvótou žíhání nedošlo pod 3,72 bitu, zasazený klíč má 3,13. Teď je každý třetí tah prohození dvou písmen a start je klíč podle četností.

Po opravě končí kontrola na 3,01 až 3,03 bitu, u čistého textu (3,03), a vrací 12 až 17 ze 17 písmen a všechna otočení. **Hrubá síla (I120) a verdikty teorií z 14. a 15. 10. jely přes tutéž chybu a jsou stažené do přepočtu**; jádra (I121) a síto (I122) žíhají jinak nebo nežíhají vůbec a platí.

## Kusy: jak se skládá verdikt

![Jeden běh teorie po kusech: osm fází (kontrola bez kola, s kolem, s přeházeným kolem; rukopis bez kola, s kolem, se třemi nulami) × čtyři seedy. Z každé fáze platí nejlepší seed. Kontrola: stavy 3,03, nula 3,48, zisk +0,46, otočení 6 z 6, prošla. Rukopis: stavy 3,25, nula 3,30, zisk +0,05, ne.](../../images/lamac/kusy_teorie.png)

Běh teorie by na jednom jádru trval dny. Proto je rozřezaný: každá fáze × seed je vlastní úloha řádově na hodinu, jede kdekoli a naráz. Z každé fáze platí nejlepší seed; jeden seed se může zaseknout (na obrázku seed 2 kontroly, 3,45 bitu), proto čtyři. Verdikt skládá přehled stejně jako u celého běhu: kontrola prošla, když zisk nad nulou je aspoň 0,10, kolo je do 0,25 bitu od čistého textu a klíč se vrátil; rukopis je „ano“ jen se ziskem aspoň 0,10 a nad dvojnásobkem rozpětí nul.

## Stroj podle teorie: první verdikty s prošlou kontrolou

Čtyři běhy [stroje podle stránky teorie](../../remotefox/remotefox_teorie.md#latin-script-on-the-row-the-encryption-procedure) (`lamac_teorie.py`, 6 stránek): otevřená strana = číslo místa řady (`o2`), psaný prstenec 1 (`v1`) nebo oba 1 a 3 (`v13`), otočení na stránku (`page`) nebo posun stránky + pořadí řádku (`pageline`). Bity na kus, nejlepší seed fáze; „bez kola“ = jeden klíč na kusech bez kola.

| běh | kontrola: kolo / nula / zisk | klíč zpět | rukopis: bez kola / kolo / nula / zisk | verdikt |
|---|---|---|---|---|
| `o2_v1_page_s6_ofr` | 3,01 / 3,40 / +0,39 | 13 ze 17 písmen | 3,19 / 3,35 / 3,35 / −0,01 (rozpětí nul 0,10) | **ne** |
| `o2_v13_page_s6_ofr` | 3,03 / 3,48 / +0,46 | 6 z 6 otočení | 3,23 / 3,25 / 3,28 / +0,02 (0,05) | **ne** |
| `o2_v13_pageline_s6_ofr` | 3,03 / 3,53 / +0,50 | 248 z 248 otočení | 3,28 / 3,30 / 3,33 / +0,04 (0,02; 12 seedů) | **ne** |
| `o2_v13_page_s6_latin` | 3,27 / 3,69 / +0,42 | 6 z 6 otočení | 3,36 / 3,42 / 3,43 / +0,01 (0,10) | **ne** |

Všechny čtyři kontroly prošly (zisk +0,39 až +0,50, klíč zpět), takže kdyby šifra byla tahle, lamač by ji našel. Na rukopisu kolo nečte líp než přeházené kolo (zisk −0,01 až +0,04) a hůř než jeden klíč bez kola: všechny čtyři běhy **ne**. Běh s otočením na stránku i řádek měl se 4 seedy +0,05 při rozpětí nul 0,01; s 12 seedy (21:15) je to +0,04 při rozpětí 0,02, tedy stejné ne jako ostatní. → FAKTA I123, výpisy `data/lamac_teorie_*_run.txt`.

**Dalších osm jazyků (16. 10. 2026, 03:23):** `o2_v13_page` a `o2_v13_pageline`, 8 fází × 4 seedy (frm `page` 12 seedů).

| běh | kontrola: kolo / nula / zisk | klíč zpět | rukopis: bez kola / kolo / nula / zisk | verdikt |
|---|---|---|---|---|
| `o2_v13_page_s6_castilian` | 3,10 / 3,69 / +0,59 | 6 z 6 | 3,33 / 3,40 / 3,39 / −0,01 (0,06) | **ne** |
| `o2_v13_page_s6_enhg` | 3,15 / 3,60 / +0,45 | 6 z 6 | 3,20 / 3,30 / 3,35 / +0,04 (0,08) | **ne** |
| `o2_v13_page_s6_frm` | 3,01 / 3,64 / +0,62 | 6 z 6 | 3,19 / 3,23 / 3,29 / +0,06 (0,03; 12 seedů) | **nerozhodnuto** |
| `o2_v13_page_s6_italianmed` | 3,14 / 3,76 / +0,62 | 6 z 6 | 3,38 / 3,46 / 3,47 / +0,00 (0,01; 12 seedů) | **ne** |
| `o2_v13_page_s6_me` | 3,36 / 3,79 / +0,42, neprošla (stavy nad dnem 3,08 + 0,25) | 6 z 6 | 3,34 / 3,44 / 3,50 / +0,06 (0,09) | **slabé** |
| `o2_v13_page_s6_mhg` | 3,21 / 3,52 / +0,32 | 6 z 6 | 3,19 / 3,30 / 3,31 / +0,01 (0,08) | **ne** |
| `o2_v13_page_s6_occitan` | 3,28 / 3,70 / +0,42 | 6 z 6 | 3,34 / 3,42 / 3,41 / −0,00 (0,03) | **ne** |
| `o2_v13_page_s6_oldczech` | 3,23 / 3,39 / +0,16 | 6 z 6 | 3,10 / 3,25 / 3,25 / +0,00 (0,03) | **ne** |
| `o2_v13_pageline_s6_castilian` | 3,11 / 3,73 / +0,62 | 248 z 248 | 3,32 / 3,42 / 3,43 / +0,01 (0,05) | **ne** |
| `o2_v13_pageline_s6_enhg` | 3,15 / 3,56 / +0,41 | 248 z 248 | 3,18 / 3,37 / 3,39 / +0,02 (0,05) | **ne** |
| `o2_v13_pageline_s6_frm` | 3,01 / 3,55 / +0,54 | 248 z 248 | 3,26 / 3,31 / 3,36 / +0,05 (0,02) | **ne** |
| `o2_v13_pageline_s6_italianmed` | 3,14 / 3,81 / +0,67 | 248 z 248 | 3,40 / 3,53 / 3,53 / −0,00 (0,06) | **ne** |
| `o2_v13_pageline_s6_me` | 3,36 / 3,77 / +0,41, neprošla (stavy nad dnem 3,08 + 0,25) | 248 z 248 | 3,37 / 3,54 / 3,54 / +0,00 (0,08) | **slabé** |
| `o2_v13_pageline_s6_mhg` | 3,12 / 3,54 / +0,41 | 248 z 248 | 3,20 / 3,36 / 3,37 / +0,01 (0,05) | **ne** |
| `o2_v13_pageline_s6_occitan` | 3,28 / 3,69 / +0,41 | 248 z 248 | 3,27 / 3,47 / 3,44 / −0,02 (0,03) | **ne** |
| `o2_v13_pageline_s6_oldczech` | 3,22 / 3,42 / +0,20 | 248 z 248 | 3,03 / 3,30 / 3,30 / −0,00 (0,07) | **ne** |

Kontrola prošla u 14 z 16 (zisk +0,16 až +0,67, otočení 6 z 6 a 248 z 248); střední angličtina neprošla v obou variantách (stavy 3,36 nad dnem zasazeného klíče), proto **slabé**. Rukopis: 13× **ne** (zisk −0,02 až +0,04; `page` italianmed s 12 seedy +0,00 při rozpětí 0,01), `page` frm +0,06 při rozpětí 0,03 (12 seedů) **nerozhodnuto**: nad nulami, ale pod 0,10, které vrací zasazený klíč. Kolo čte všude hůř než jeden klíč bez kola (kolo 3,23 až 3,54 proti bez kola 3,03 až 3,40). → FAKTA I123.

## Hrubá síla přes postupy na kole (I120)

Každý program kola dá tabulku a ta je zařízením pro lamač kola: krátké žíhání (20 000 tahů, 6 stránek), nula = tentýž program na přeházeném kole, verdikt = zisk nad nulou a nad čtením bez kola. Dosavadní čísla (0 z 3 909 programů lepší než bez kola) **jsou stažená**: jela přes chybu kvóty a hledání bez prohození. Přepočet je připravený od nuly po hodinových střípcích (480 na jazyk; ofr, latina, italianmed) a čeká, až doběhne síto.

## Jádra: písmeno, nebo slabika (I121)

Klíč jádro slova → jedno písmeno, nebo 1 až 3 písmena, celé ruce 2 a 3, nula = jádra zpřeházená přes celý text. **Ne:** v 20 bězích (10 jazyků × písmeno, slabika) dává rukopis −0,01 až +0,05 bitu nad nulou, v rozpětí nul; kontrola prošla v 15 z nich (+0,20 až +0,69). V pěti se klíč v kontrole nevrátil, ty jsou slabé. Tabulka v [zápisu I121](EXPERIMENTY_do_2026-10-29.md#jadro-slova-jako-pismeno-nebo-slabika-i121).

## Co vyšlo (I115)

Starší rodina: klíč znak → 0 až 3 písmena zvlášť pro každý stav slova (třída slova na kole × půlka nebo čtvrtina řádku × znak před), 250 řádků, milion tahů, nula třikrát (`lamac.py`; kolo nežíhá, oprava z 15. 10. se jí netýká):

| varianta | nad volnou nulou | nad nulou držící třídu | kontrola: písmen správně |
|---|---|---|---|
| 64 stavů (ofr / latin / mhg) | +0,14 / +0,16 / +0,19 | −0,03 / +0,03 / +0,07 | 49 / 34 / 20 % |
| 144 stavů | +0,20 / +0,14 / +0,19 | +0,06 / +0,06 / +0,05 | 28 / 24 / 18 % |
| stav = stránka, 12 stránek | +0,05 / +0,02 / +0,02 | | 59 / 43 / 35 % |
| homofony | +0,12 / +0,10 / +0,13 | | 20 / 23 / 9 % (neprošla) |
| místo ve slově (ofr / latin / oldczech) | | −0,02 / +0,03 / +0,02 (nula třída × část slova) | 16 / 18 / 17 % |
| klíč jiný v každém stavu (ofr / mhg) | +0,16 / +0,19 | +0,01 / +0,01 | 40 / 20 % |
| slovo = písmeno (latin / ofr), nula zpřeházená slova | +0,05 / +0,03 | | 1 / 79 % |

Zisk nad volnou nulou zmizí, jakmile nula míchá stavy jen uvnitř třídy slova: stavy jsou dané obsahem slova a tabulka per stav vyhrává jen tím, že si přizpůsobí písmena znakům častým ve svém stavu (I115, I117). Kolo jako tabulka pravidel po úhlu (I116) a primitivní pravidla z párů značek (I114) taky ne.

## Co padá počítáním, bez běhu

- Čtení kola po paprsku na prstence 1, 3 nebo 4 dá při jednom natočení jen 9 až 15 různých položek a žádnou ve všech natočeních; jazyk má 17 až 19 písmen.
- Slovo z prstence 1 nebo 3 jako výstup: kolo má 60 slov, kniha 7 000 typů; z těch šedesáti píše 37, většinou do pěti výskytů.
- Pod otočeným místem řady leží samostatná položka jen u 2 až 9 míst ze 17 na čtvrtinu; zbylá místa kryjí slova, která by chtěla přesně svoje dvě tři písmena za sebou.

**Soubory:** `scripts/lamac_sito.py`, `scripts/lamac_teorie.py`, `scripts/lamac_hruba.py`, `scripts/lamac_hruba_resplit.py`, `scripts/lamac_jadro.py`, `scripts/wheel_programs.py`, `scripts/lamac.py`, `scripts/lamac_kolo.py`, `scripts/lamac_dashboard.py`; obrázky `scripts/lamac_system_figures.py` → `images/lamac/`, výpis `data/lamac_system_figures_run.txt`; výpisy `data/lamac_*_run.txt`.
