# Přechody v textu jednoho písaře, položené vedle kola f57v (8. 10. 2026)

Podklad k dívání k hypotéze 7 ze stránky `remotefox_analyza_kola.md` (RemoteFox: „sjet výstup stejného písaře a udělat statistiku přechodů, pak to zkusit najít v těch kolech“). Není to test: jsou to tabulky, co za čím v textu následuje, jako obrázky, a tytéž tabulky s osami v pořadí kola. Jediné číslo s nulou je u úhlopříčky, na konci.

Skript `scripts/figures/scribe_transitions.py`, výpis `data/results/2026-10-08_scribe_transitions/scribe_transitions_run.txt` (všechny tabulky čísly, všechna jádra s počty), obrázky `images/spojeni/`. Čísla jsou opsaná z výpisu. Běh trvá asi dvě minuty. Bez nezávislé recenze.

## Jak obrázky číst

- **Text:** odstavce jedné ruky bez stránek f57v a f66r a bez prvního řádku každého odstavce. Ruka 1 (psala kolo) má 8 646 slov, ruka 2 má 9 277, ruka 3 má 8 613, ruka 5 (psala f66r) jen 476. Obrázky ruky 5 jsou proto skoro prázdné.
- **Barva políčka:** kolikrát častěji dvojice stojí, než dá součin četností jejího řádku a sloupce. Červená víc, modrá míň, šedobílá jak se čeká; škála končí na osminásobku. **Číslo v políčku** je počet dvojic v textu. Tečka nebo prázdné místo znamená, že dvojice byla viděna i čekána méně než pětkrát.
- **Pořadí řádků a sloupců** je spočítané tak, aby řádky, které jdou se stejnými sloupci, stály u sebe. Stavba je pak vidět jako bloky.
- `∅` je část slova, která chybí (slovo bez začátku, bez jádra, bez koncovky).
- **Dvě podoby textu:** jak je psán (soubory `…_psan.png`) a samostatná slova, tedy po sejmutí znaku před řádkem a rozříznutí slitých slov (`…_rez.png`).
- Nic se neslučuje, `k` a `t` i `ch` a `sh` jsou zvlášť. Jen v obrázcích v pořadí kola jsou `f` a `p` jeden znak (deváté místo řady má dvakrát `f` a dvakrát `p`).

## Jak silná je která vazba

![Bity, které o sobě říkají dvě části slova nebo dvě sousední slova, čtyři ruce, dvě podoby textu](../../images/spojeni/souhrn_vazeb.png)

Nejsilnější vazby jsou uvnitř slova: u rukou 1 až 3 sousední glyfy 1,42 až 1,74 bitu a jádro s koncovkou 0,84 až 0,90. Šev mezi slovy je řádově slabší a u ruky 1 nejslabší (0,15 bitu proti 0,27 a 0,25 u rukou 2 a 3); přes konec řádku není nic (do 0,02). Po rozříznutí slitých slov všechno o něco zesílí. Nic z toho není nové (`docs/FAKTA.md` D1, D19, E1, H11, A19); čísla sedí na dřívější měření, což je kontrola, že tabulky počítám správně.

## Z čeho se slova skládají

![Ruka 1: začátky, třicet nejčastějších jader a koncovky s počty](../../images/spojeni/casti_r1.png)

Ruka 1: sedm začátků (polovina slov žádný nemá), 18 koncovek, jader 1 069 různých, ale deset nejčastějších dělá polovinu slov. Modrý sloupec je text, jak je psán, oranžová tečka totéž po rozříznutí slitých slov: jader pak zbude 503 a přibude slov bez jádra. Všechna jádra s počty jsou ve výpisu.

![Ruka 5: začátky, jádra a koncovky](../../images/spojeni/casti_r5.png)

Ruka 5 z 476 slov. Nejčastější koncovky má `-dy` a `-edy`, tedy koncovky rukou 2 a 3; ruka 1 má nahoře `-y`, `-ol`, `-aiin` a `-edy` píše pětkrát.

Ostatní ruce: [ruka 2](../../images/spojeni/casti_r2.png), [ruka 3](../../images/spojeni/casti_r3.png).

## Uvnitř slova: začátek, jádro, koncovka

![Ruka 1: začátek a jádro, jádro a koncovka, začátek a koncovka](../../images/spojeni/uvnitr_r1_psan.png)

Tři tabulky pod sebou. **Začátek → jádro** jsou dva bloky: `qo`, `o` a `y` jdou s jádry na vysoký znak (`k`, `t`, `kch`, `ke`), žádný začátek jde s jádry na `ch` a `sh`, a `d` jde hlavně s prázdným jádrem (916 z 1 381; `daiin`, `dar`, `dy`). **Jádro → koncovka:** jádra s `e` berou `-ol` a `-or`, prázdné jádro bere `-aiin`, `-l`, `-r`, jádra na `o` berou `-dy` nebo nic. **Začátek → koncovka** je skoro celá bledá: začátek o koncovce neví. To je známé (D2, D3, G10); obrázek je k tomu, aby byly všechny dvojice vidět naráz.

Ostatní: ruka 1 po řezu [zde](../../images/spojeni/uvnitr_r1_rez.png); ruka 2 [psán](../../images/spojeni/uvnitr_r2_psan.png), [řez](../../images/spojeni/uvnitr_r2_rez.png); ruka 3 [psán](../../images/spojeni/uvnitr_r3_psan.png), [řez](../../images/spojeni/uvnitr_r3_rez.png); ruka 5 [psán](../../images/spojeni/uvnitr_r5_psan.png), [řez](../../images/spojeni/uvnitr_r5_rez.png).

## Uvnitř slova: glyf za glyfem a kraje slova

![Ruka 1: glyf a další glyf uvnitř slova; první a poslední glyf téhož slova](../../images/spojeni/glyfy_r1_psan.png)

Nahoře, co stojí hned za čím uvnitř slova. Tabulka je skoro jen tmavě modrá a tmavě červená: většina dvojic se nepíše vůbec a pár se jich píše pořád (`a` před `ii`, `i`, `r`, `l`, `m`; `o` před `r`, `l`, `k`, `t`, `d`; `q` před `o`). To je ta tuhost pod úrovní slova. Dole první glyf slova proti poslednímu: bledé, kraje téhož slova o sobě vědí málo.

Ostatní: ruka 1 po řezu [zde](../../images/spojeni/glyfy_r1_rez.png); ruka 2 [psán](../../images/spojeni/glyfy_r2_psan.png), [řez](../../images/spojeni/glyfy_r2_rez.png); ruka 3 [psán](../../images/spojeni/glyfy_r3_psan.png), [řez](../../images/spojeni/glyfy_r3_rez.png); ruka 5 [psán](../../images/spojeni/glyfy_r5_psan.png), [řez](../../images/spojeni/glyfy_r5_rez.png).

## Mezi slovy v řádku: koncovka a začátek, šev

![Ruka 1: koncovka a začátek dalšího slova; poslední glyf a první glyf dalšího slova](../../images/spojeni/mezi_r1_psan.png)

Ruka 1. Horní tabulka (koncovka → začátek dalšího slova) je bledá. Ve švu dole svítí tři věci: po slově na `-o` začíná další na `r`, `l`, `k`, `t` (`o` → `r` 50krát, čekalo by se 4,8), po `-s` na `a` (50krát proti 8,1), a po `-r` a `-n` další slovo skoro nikdy nezačíná na `r`, `l`, `k`, `t`.

![Ruka 2: koncovka a začátek dalšího slova; šev](../../images/spojeni/mezi_r2_psan.png)

Ruka 2 má obě tabulky výraznější: po koncovkách na `-y` přijde `qo-` (po `-edy` 508krát, čekalo by se 248), po `-aiin`, `-ar`, `-l`, `-r` ne; ve švu `r` → `a` (244krát proti 64) a `s` → `a`. Soustava je známá (D4, D15); ruka 1 ji má slabší a s jiným těžištěm (`-o`).

![Ruka 5: mezi slovy v řádku](../../images/spojeni/mezi_r5_psan.png)

Ruka 5: i z pár set slov je vidět `r` → `a` a `n` → `o`, `sh`, tedy šev rukou 2 a 3, ne ruky 1.

**Co se změní po řezu** ([ruka 1](../../images/spojeni/mezi_r1_rez.png), [ruka 2](../../images/spojeni/mezi_r2_rez.png)): přibudou řádky pro slova končící na `e` a `ch` (odříznuté kusy jako `che` před `k…`), šev zesílí (ruka 1 z 0,149 na 0,172 bitu), obraz zůstane. Nové řádky jsou kusy jednoho slova stojící vedle sebe, ne nová vazba mezi slovy.

Ostatní: ruka 3 [psán](../../images/spojeni/mezi_r3_psan.png), [řez](../../images/spojeni/mezi_r3_rez.png); ruka 5 po řezu [zde](../../images/spojeni/mezi_r5_rez.png).

## Přes konec řádku

![Ruka 1: totéž mezi posledním slovem řádku a prvním slovem dalšího řádku](../../images/spojeni/radek_r1_psan.png)

Stejné tabulky, stejné pořadí os, ale poslední slovo řádku proti prvnímu slovu řádku pod ním. Bledé: šev se na konci řádku přetrhne (E1). Dvojic je sedmkrát míň než uvnitř řádku, takže řídká políčka chybějí.

Ostatní: ruka 1 po řezu [zde](../../images/spojeni/radek_r1_rez.png); ruka 2 [psán](../../images/spojeni/radek_r2_psan.png), [řez](../../images/spojeni/radek_r2_rez.png); ruka 3 [psán](../../images/spojeni/radek_r3_psan.png), [řez](../../images/spojeni/radek_r3_rez.png); ruka 5 [psán](../../images/spojeni/radek_r5_psan.png), [řez](../../images/spojeni/radek_r5_rez.png).

## Kolo: kde ve slově stojí jeho znaky

![Ruka 1: znaky řady sedmnácti a čtvrtého prstence v pořadí kola, a kde ve slově je ruka píše](../../images/spojeni/role_r1_psan.png)

Místa řady sedmnácti a čtvrtého prstence v pořadí, jak stojí na kole; pod každým, jak často ho ruka 1 píše a kde ve slově. Znaky řady se dělí na dva druhy: `l`, `r`, `m`, `y` slovo končí (78 až 97 % výskytů), `o`, `k`, `t` stojí uvnitř (71 až 79 %) a `d` slovo začíná (58 %). Šedá místa jsou číslované znaky, slova a `v`, `x`, `c`, které ruka nepíše.

Ostatní ruce: [ruka 2](../../images/spojeni/role_r2_psan.png), [ruka 3](../../images/spojeni/role_r3_psan.png), [ruka 5](../../images/spojeni/role_r5_psan.png).

## Kolo: slova po částech

![Slova kola rozložená na začátek, jádro a koncovku, obarvená podle toho, jak často tu část píše ruka 1](../../images/spojeni/kolo_slova_po_castech.png)

Každé slovo kola rozložené na začátek, jádro a koncovku; tmavší modrá znamená část, kterou ruka 1 píše častěji, bílé políčko část, kterou nepíše ani jednou. Ze 65 slov kola píše ruka 1 celé slovo u 30 (tučně). U 22 slov je jádro, které v jejím textu není: sedm z devíti slov středu (všechna kromě `ocfhor` a `okear`) a patnáct slov prstenců 1 a 3 (například `rkedam`, `lkeeol`, `dkedar`, `soefchees`). Začátky a koncovky jsou u všech slov kola běžné; zvláštní je jen prostředek.

## Kolo: šev v pořadí řady a čtvrtého prstence

![Šev ruky 1 s osami v pořadí řady sedmnácti](../../images/spojeni/kolo_rada_sev_r1_psan.png)

Šev ruky 1, řádky i sloupce v pořadí míst řady; za mezerou znaky, které na řadě nejsou. Kdyby další slovo začínalo znakem „o stálý počet míst dál po kole“, ležela by červená políčka na jedné šikmé čáře. Neleží: orámovaná políčka jsou nejlepší taková čára (o jedno místo dál) a nese 20,5 % přebytku. Půlka přebytku švu navíc leží mimo řadu, u znaků `q`, `ch`, `sh`, `n`, `s`, `a`.

![Šev ruky 1 s osami v pořadí čtvrtého prstence](../../images/spojeni/kolo_prstenec4_sev_r1_psan.png)

Totéž v pořadí čtvrtého prstence. Znak, který na prstenci stojí víckrát (`l` pětkrát, `r` třikrát), má víc stejných řádků, proto se vzor opakuje; to není nález. Nejlepší čára nese 7,7 %.

![Šev ruky 2 s osami v pořadí čtvrtého prstence](../../images/spojeni/kolo_prstenec4_sev_r2_psan.png)

Ruka 2 ve stejném pořadí. Kolem míst 20 až 27 (`o r a t l s d y`) je kus červené přímo u úhlopříčky: `o` → `r`, `r` → `a`, `d` → `y`. Číslo k tomu je v posledním oddílu.

Ostatní obrázky v pořadí kola (jméno souboru je `kolo_<pořadí>_<tabulka>_r<ruka>_<podoba>.png`):

- šev v pořadí řady: ruka 1 [řez](../../images/spojeni/kolo_rada_sev_r1_rez.png); ruka 2 [psán](../../images/spojeni/kolo_rada_sev_r2_psan.png), [řez](../../images/spojeni/kolo_rada_sev_r2_rez.png); ruka 3 [psán](../../images/spojeni/kolo_rada_sev_r3_psan.png), [řez](../../images/spojeni/kolo_rada_sev_r3_rez.png); ruka 5 [psán](../../images/spojeni/kolo_rada_sev_r5_psan.png), [řez](../../images/spojeni/kolo_rada_sev_r5_rez.png)
- šev v pořadí čtvrtého prstence: ruka 1 [řez](../../images/spojeni/kolo_prstenec4_sev_r1_rez.png); ruka 2 [řez](../../images/spojeni/kolo_prstenec4_sev_r2_rez.png); ruka 3 [psán](../../images/spojeni/kolo_prstenec4_sev_r3_psan.png), [řez](../../images/spojeni/kolo_prstenec4_sev_r3_rez.png); ruka 5 [psán](../../images/spojeni/kolo_prstenec4_sev_r5_psan.png), [řez](../../images/spojeni/kolo_prstenec4_sev_r5_rez.png)
- šev přes konec řádku: řada [1](../../images/spojeni/kolo_rada_sev_radek_r1_psan.png), [2](../../images/spojeni/kolo_rada_sev_radek_r2_psan.png), [3](../../images/spojeni/kolo_rada_sev_radek_r3_psan.png), [5](../../images/spojeni/kolo_rada_sev_radek_r5_psan.png); čtvrtý prstenec [1](../../images/spojeni/kolo_prstenec4_sev_radek_r1_psan.png), [2](../../images/spojeni/kolo_prstenec4_sev_radek_r2_psan.png), [3](../../images/spojeni/kolo_prstenec4_sev_radek_r3_psan.png), [5](../../images/spojeni/kolo_prstenec4_sev_radek_r5_psan.png)

## Kolo: glyf za glyfem a kraje slova v pořadí kola

![Sousední glyfy uvnitř slova, ruka 1, v pořadí řady sedmnácti](../../images/spojeni/kolo_rada_uvnitr_r1_psan.png)

Co stojí hned za čím uvnitř slova, v pořadí řady. Většina dvojic znaků řady se uvnitř slova nepíše vůbec (modrá); červená jsou `o` před `l`, `d`, `r`, `k`, `t`.

![Sousední glyfy uvnitř slova, ruka 1, v pořadí čtvrtého prstence](../../images/spojeni/kolo_prstenec4_uvnitr_r1_psan.png)

Totéž v pořadí čtvrtého prstence, kde přibudou `a` a `s`.

![První a poslední glyf téhož slova, ruka 1, v pořadí řady sedmnácti](../../images/spojeni/kolo_rada_kraje_r1_psan.png)

První glyf slova proti poslednímu glyfu téhož slova v pořadí řady. Tabulka je řídká, protože znaky řady jsou buď znaky začátku, nebo konce, málokdy obojí.

Ostatní: sousední glyfy v pořadí řady [2](../../images/spojeni/kolo_rada_uvnitr_r2_psan.png), [3](../../images/spojeni/kolo_rada_uvnitr_r3_psan.png), [5](../../images/spojeni/kolo_rada_uvnitr_r5_psan.png), v pořadí čtvrtého prstence [2](../../images/spojeni/kolo_prstenec4_uvnitr_r2_psan.png), [3](../../images/spojeni/kolo_prstenec4_uvnitr_r3_psan.png), [5](../../images/spojeni/kolo_prstenec4_uvnitr_r5_psan.png); kraje slova v pořadí řady [2](../../images/spojeni/kolo_rada_kraje_r2_psan.png), [3](../../images/spojeni/kolo_rada_kraje_r3_psan.png), [5](../../images/spojeni/kolo_rada_kraje_r5_psan.png), v pořadí čtvrtého prstence [1](../../images/spojeni/kolo_prstenec4_kraje_r1_psan.png), [2](../../images/spojeni/kolo_prstenec4_kraje_r2_psan.png), [3](../../images/spojeni/kolo_prstenec4_kraje_r3_psan.png), [5](../../images/spojeni/kolo_prstenec4_kraje_r5_psan.png).

## Dvojice značek z prstenců 1 a 3

![Ruka 1: kde v textu leží dvojice značek o d, l o, s y, l g, f o, a r, v r, o k, l y, y f a trojice d o l](../../images/spojeni/dvojice_r1_psan.png)

Každá dvojice značek na čtyřech místech textu ruky 1 (šev, uvnitř slova hned za sebou, kraje téhož slova, šev přes konec řádku), jak stojí na kole a obráceně; v políčku kolikrát je viděna a kolikrát se čeká. Skoro všechny dvojice jsou silné **uvnitř slova**: `od` 712krát proti 231, `ol` (značky `l o` obráceně a `o l` z trojice) 1 586krát proti 460, `ar` 400krát proti 146, `ok` 1 080krát proti 349. Na švu vyčnívají dvě: `o` → `l` (39krát proti 4,1; druhé nejsilnější políčko švu ze 121) a `o` → `k` (70krát proti 23,8; páté). `s y` a `l y` nevyčnívají nikde; `l g`, `f o`, `v r`, `y f` mají v textu tak málo výskytů, že o nich obrázek neříká nic. Pořadí každého políčka mezi ostatními je ve výpisu; jak se dvojice chovají podrobně, měří jiný skript (`scripts/archive/analysis/mark_pairs_in_text.py`).

Ostatní ruce: [ruka 2](../../images/spojeni/dvojice_r2_psan.png), [ruka 3](../../images/spojeni/dvojice_r3_psan.png), [ruka 5](../../images/spojeni/dvojice_r5_psan.png).

## Co je vidět proti kolu a co ne

**Úhlopříčka není.** Číslo: z přebytku švu mezi znaky řady (váha dvojic, které stojí častěji, než se čeká) leží u ruky 1 na nejlepší posunuté úhlopříčce 20,5 %. Když se tytéž znaky rozdají po řadě náhodně, vyjde průměrně 21,7 % a tolik nebo víc v 54,6 % rozdání. V pořadí čtvrtého prstence 7,7 % proti 8,6 % (tolik nebo víc v 64,8 %). U žádné ruky, tabulky ani podoby textu není nejlepší úhlopříčka vzácnější než 11,8 % rozdání (64 čísel).

**Co to číslo unese.** Pravidlo „další slovo začíná znakem o čtyři místa dál“, zapsané do švu ruky 1, číslo u řady pojmenuje už od dvacetiny dvojic, ale od náhodného pořadí odliší až od pětiny (4,4 % rozdání). U čtvrtého prstence ho pojmenuje od desetiny, ale od náhodného pořadí neodliší ani při polovině dvojic (9,5 až 14 %), protože znaky tam stojí na víc místech a každé políčko leží na mnoha úhlopříčkách. Je to tedy slabé: silné pravidlo po řadě by bylo vidět, slabé nebo po čtvrtém prstenci ne. Prohledání pravidel a pootočení dělá `scripts/archive/wheel_rotation_search.py`; tohle je jen doprovod k obrázkům.

**Šev z velké části na řadě vůbec neleží.** Mezi znaky řady je u ruky 1 jen 46 % přebytku švu, u rukou 2 a 3 jen 22 a 28 %. Nejsilnější dvojice švu (`y` → `q`, `n` → `ch`, `s` → `a`, `r` → `a`) mají aspoň jeden znak, který na řadě není. To sedí s tím, že řada nemá `q`, `ch`, `sh`, `n`.

**Co za pozornost stojí:** v pořadí čtvrtého prstence leží u rukou 2, 3 a 5 těsně u úhlopříčky (nejvýš o jedno místo) asi dvakrát víc přebytku švu než při náhodném pořadí: 14,7 % proti 7,2 % u ruky 2 (tolik nebo víc ve 3,5 % rozdání), u ruky 3 a 5 podobně (5,1 % a 2,4 %). Totéž u sousedních glyfů uvnitř slova (ruka 2 a 3: 3,1 % a 2,8 %). Nesou to dvojice `r` → `a`, `d` → `y`, `a` → `r`, `o` → `l`: úsek `o r a t l s d y` čtvrtého prstence má vedle sebe znaky, které stojí vedle sebe i v textu. U ruky 1, která kolo psala, to není (45 % a 32 %). Meze: je to deset čísel pod 5 % z 64 (devět z nich tenhle pás u čtvrtého prstence), nejsou nezávislá (táž ruka ve dvou podobách), nesou to tři čtyři políčka a pro pás jsem kontrolu se zasazeným pravidlem nedělala. Čtu to jako „sousedé na čtvrtém prstenci jsou zčásti sousedé v písmu“, podobně jako I38 u značek prstenců 1 a 3, ne jako pravidlo posunu.

**Dvojice značek vypadají jako kusy běžného písma.** `od`, `ol`, `ar`, `ok` jsou dvojice, které ruka 1 píše uvnitř slov asi třikrát častěji, než dá součin četností, a `o` → `l` a `o` → `k` patří k nejsilnějším políčkům jejího švu.

**Co vidět není:** žádný pás ani posunutá čára v pořadí řady; nic přes konec řádku; nic, co by odlišilo ruku 1 jako písaře kola (její šev je naopak nejslabší a pás u čtvrtého prstence nemá).
