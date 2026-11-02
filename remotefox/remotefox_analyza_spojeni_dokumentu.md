# Spojení dokumentů: kolo (f57v) a list naproti (f66r)

Zápisy jsou zkrácené na data (výsledek, čísla, meze, soubory). Plné znění každého zápisu je pod stejným nadpisem v [archivu](docs/archiv/remotefox_analyza_spojeni_dokumentu_2026-10-13.md).

Kolo na f57v a list f66r jsou jeden kus pergamenu a list používá znaky, které jinde než na kole nejsou. Stránka zkouší teorie o tom, jak k sobě patří. Čísla a meze jsou ve spisu [remotefox_analyza_kola_pokusy.md](remotefox_analyza_kola_pokusy.md) a v `docs/pozorovani/`.

Od 2. 11. 2026 se kolo čte jinak na dvou místech ([tabulka čtení](remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis), řádky 12 a 14): dvanácté místo řady a znak čtvrtého prstence za `ar` `o` zkusmo `s?` místo `r?`, `dar` čtvrtého prstence jako `d` `as` (36 položek místo 35). Pokusy a teorie tady jsou z října a stojí na tehdejším čtení; nejvíc se to týká „`s` v řadě není“ (pokus 27) a `dary` jako `y` `dar` (teorie 22: `y` `d` `as` slovo `dary` nedá, celá slova sloupce na kole jsou od té doby dvě, `saiin` a `saly`).

## Kolo je dešifrovací pomůcka: jak ji použít

Axiom stránky podle RemoteFox: kolo je šifrovací stroj, hledá se, jak se obsluhuje.

> !! (RemoteFox, 9. 10. 2026) „Jakože `v` není znak `v` skoro určitě. Je to ^, zobáček, co někam ukazuje, nebo separátor švu nebo tak něco.“

Pracovní hypotéza (hypotéza, viděno okem v přepisu, na skenu neověřeno), stroj o dvou vrstvách: čtvrt otočky písmena nezmění, takže čtvrtina vybírá pravidlo, ne písmeno; páry písmen jsou Albertiho nastavení (v poloze o čtyři místa stojí `o` pod `d`, `l` pod `o`, `y` pod `f`/`p`, `v` pod `v`); slova ve středu jsou sešitá ze sousedů (pod `otardaly` stojí `otal` `daro`).

### Albertiho šifra: jak pomůcka funguje a co o ní Alberti píše

Alberti (*De componendis cifris*): dva kotouče na jedné jehle, pevný s 20 velkými písmeny a čísly 1 až 4, pohyblivý s 24 rozházenými malými; po obvodu 24 políček.

![Albertiho kotouč: pevný prstenec s velkými písmeny a čísly 1 až 4, pohyblivý s malými písmeny, index g nastavený pod A](images/teorie/alberti_formula.png)

#### Jak pomůcka vypadá a jak se obsluhuje

Píše se malé písmeno pod písmenem zprávy; nastavení se mění vloženým velkým písmenem.

#### Čísla

Písmena pod čísly 1 až 4 jsou prázdná, mění nastavení, nebo ve skupinách po 2 až 4 tvoří číslo řádku v tabulce 336 vět.

#### Co píše o ostatních způsobech šifrování

Víc znaků pro časté písmeno, vložená „slova“ bez významu, přeházení pořadí písmen v řádku.

#### Starší otočná kola

Llull (1289), *Trivia senatoria*, Fontana (kolem 1430); u Llulla jdou písmena po pořádku, u Albertiho jsou rozházená.

### Co z Albertiho může být naše

Nic z toho není změřené.

- **Dva kotouče:** řada má 17 míst ve stálém pořadí, čtvrtý prstenec skoro tytéž znaky jinak; písmeno za písmeno dá jen přepis (pokusy 2 až 4).
- **Čtyři číslované znaky řady (169 až 172):** dva znaky slova pod stejným číslem v různých čtvrtinách jsou šest slov z patnácti, všechna pod 171; po rozdání znaků 28krát z 2000 ([pokus 7](#pokus-7-pismena-pod-cisly-a-znaky-pred-radky-listu)).
- **Znak řádku jako nastavení** nevyšel ([pokus 4](#pokus-4-albertiho-druha-metoda-krok-za-krokem-na-listu)); znak jako počet slov dál ([teorie 20](#teorie-20-znak-jako-pocet)) sedí u tří slov sloupce, u sedmi ne; čtení po paprsku přes víc kotoučů nevyšlo ([Co ukázalo točení](#co-ukazalo-toceni)).
- **Nezkoušeno:** víc znaků pro jedno písmeno, slova bez významu na začátcích, přeházení v řádku, pády místo časů.

**Meze:** řada má abecedu čtyřikrát; `ch`, `sh`, `a`, `q` na prstencích znaků nejsou vůbec a `e` jen na šestnáctém místě řady, takže vnitřek slova z kotouče být nemůže.

### Pokusy

Přehled pokusů 1 až 28 odpovídá nadpisům níže.

#### Pokus 1: První řádek listu proti začátku třetího prstence

**Výsledek:** První řádek listu (znak `y`) a třetí prstenec začínají týmiž třemi slovy `daiin`, `otey`, `ofchey` (list má navíc `p` vpředu, `f` je `p`, před koncové `y` přibylo `d`); pak se rozejdou. Jinde v knize ta tři slova za sebou nestojí.
**Soubory:** `data/kolo_pomucka_2026-10-09/hlavni/ring_parallel.py`, `data/kolo_pomucka_2026-10-09/hlavni/ring_parallel_run.txt`, `data/kolo_pomucka_2026-10-09/hlavni/ring_pairs.py`, `data/kolo_pomucka_2026-10-09/hlavni/ring_pairs_run.txt`

#### Pokus 2: Kolo srovnané na `o` a `y`

**Výsledek:** Čtvrtý prstenec o čtyři místa po směru hodin dal u slov prvních řádků jen přepis do jiných znaků. Posun o čtyři místa je vzdálenost `k` a `t` v řadě.

#### Pokus 3: Jen konce slov přes čtvrtý prstenec

**Výsledek:** Z devíti slov řádku zbude devět značek pěti druhů, což text neunese.
**Soubory (pokusy 2 a 3):** `data/kolo_pomucka_2026-10-09/hlavni/wheel_play.py`, `data/kolo_pomucka_2026-10-09/hlavni/wheel_play_oy.txt`, `data/kolo_pomucka_2026-10-09/hlavni/wheel_play2.py`, `data/kolo_pomucka_2026-10-09/hlavni/wheel_play2_run.txt`

#### Pokus 4: Albertiho druhá metoda krok za krokem na listu

**Výsledek:** Neukáže nic: `y` je na čtvrtém prstenci třikrát a `l` pětkrát, takže není jasné, které místo otočit.
**Soubory:** `data/kolo_pomucka_2026-10-09/hlavni/alberti_walk.py`, `data/kolo_pomucka_2026-10-09/hlavni/alberti_walk_run.txt`

#### Pokus 5: Zvláštní znaky jako značky, podle kterých se prstenec nastavuje

**Výsledek:** Prstence otočené tak, aby jejich zvláštní znaky (`v`, 169 až 172) padly na tytéž znaky řady: čtvrtý a první o čtyři místa po směru hodin, třetí asi o jedenáct míst (naráz `vo` pod `v`, `172` pod `172`, `v` pod `169v`). Kolik by takhle padlo náhodou, nezkoušeno.
**Soubory:** `data/kolo_pomucka_2026-10-09/hlavni/registration.py`, `data/kolo_pomucka_2026-10-09/hlavni/registration_run.txt`

#### Pokus 6: Pozorování RemoteFox na otočném kole

**Výsledek:** RemoteFox: točí-li kruhem 3 tak, že zobáček `v` ukazuje na `y` v kruhu 2, je zobáček kruhu 1 na kruhu 3 `o`. **Sedí** jen pro `y` třetí čtvrtiny, u ostatních tří `y` ne.
**Soubory:** `data/kolo_pomucka_2026-10-09/hlavni/beaks.py`, `data/kolo_pomucka_2026-10-09/hlavni/beaks_run.txt`

#### Pokus 7: Písmena pod čísly a znaky před řádky listu

**Výsledek:** Pozorování RemoteFox (čára od `s` přes střed sahá na `sh`) **sedí**, obě stojí pod `171`. Nález o `171` drží, hypotéza „`171` je index a znak před řádkem říká čtvrtinu“ po oponentuře oporu nemá.

![Čtyři paprsky přes znaky 171 řady a znaky, které pod nimi stojí](images/teorie/f57v_pod_171.jpg)

- **Dva znaky slova pod stejným číslem v různých čtvrtinách:** šest z patnácti slov (`rary`, `sals`, `qor`, `saly`, `fary`, `saiin`), všechna pod `171`; po rozdání šest a víc 28krát z 2000, v rámci odstavce 10krát z 2000; jiné místo řady to nedá.
- **Všechny znaky slova pod čísly jedné čtvrtiny:** čtyři z patnácti, po rozdání 343krát z 2000, tedy nic.
- **Oponenti:** zvláštní je hlouček (pod čtyřmi `171` devět znaků sedmi druhů), ne list; f49v se schází na témže místě; znak čtvrtinu neříká (sedí u 12 z 34).

**Meze:** míru jsem volila až po pohledu na list. Dvě chyby ve skriptu opraveny.
**Soubory:** `scripts/archive/analysis/f66r_signs_under_numbers.py`, `data/results/2026-10-09_f66r_signs_under_numbers/f66r_signs_under_numbers_run.txt`, `scripts/archive/f57v_under_171_figure.py`, `data/results/2026-10-09_f57v_under_171_figure/f57v_under_171_figure_run.txt`

#### Pokus 8: Zobáčky na skenu

**Výsledek:** Všech čtrnáct `v` kola je nakreslených stejně, špičkou ven; liší se místem: první a čtvrtý prstenec jím začínají na paprsku prvního znaku řady (`o`), třetí jím končí dvě místa před čárou začátku.

![Všechna v kola f57v vyříznutá ze skenu a narovnaná](images/teorie/f57v_zobacky.jpg)

**Soubory:** `scripts/figures/f57v_beaks_figure.py`, `data/results/2026-10-09_f57v_beaks_figure/f57v_beaks_figure_run.txt`

#### Pokus 9: `f` a `p` na listu

**Výsledek:** Na listu drží `f` a `p` po odstavcích, v knize ne: sousední `f` a `p` uvnitř odstavce jsou stejná v 64,3 % případů, po rozdání 64,9 %; odstavců se čtyřmi a více takovými znaky je 48 ze 148, po rozdání průměrně 46.
**Soubory:** `scripts/archive/analysis/f66r_f_and_p.py`, `data/results/2026-10-09_f66r_f_and_p/f66r_f_and_p_run.txt`, `scripts/archive/analysis/f_and_p_paragraphs.py`, `data/results/2026-10-09_f_and_p_paragraphs/f_and_p_paragraphs_run.txt`

#### Pokus 10: Znak před řádkem jako adresa, od které se čte dál

**Výsledek:** U žádného z 32 řádků nedá vlastní znak víc podobných slov než místa ostatních znaků řady; sedí jen první řádek (`y`).
**Soubory:** `scripts/archive/analysis/f66r_sign_address.py`, `data/results/2026-10-09_f66r_sign_address/f66r_sign_address_run.txt`

#### Pokus 11: Čtvrtiny říkají totéž čtyřikrát, pokaždé jinak

**Výsledek:** **hypotéza.** Čtyři čtvrtiny jsou čtyři podoby téhož (`k` nebo `t`, jedno `e` nebo dvě, slovo celé nebo kostra); na paprscích přes `171` stojí v prvním prstenci `okey`, `otey`, `okeey`, `o k`. Žádná čtvrtina ale nemá svou vlastní podobu (čtvrtinu slovo neřekne: 18 až 22 slov z 55). Třetí prstenec má proti řadě dvě polohy, nakreslenou a +63°; značek pod nepsaným znakem visí ve druhé devět ze čtrnácti, v nakreslené šest.

![První a třetí prstenec jako čtyři řádky jedné tabulky](images/teorie/f57v_ctyri_radky_jedne_tabulky.jpg)

**Soubory:** `scripts/archive/analysis/f66r_gallows_and_e.py`, `data/results/2026-10-09_f66r_gallows_and_e/f66r_gallows_and_e_run.txt`, `scripts/figures/f57v_virtual_wheel.py`, `data/kolo_pomucka_2026-10-09/kolo-graficky/ctvrtiny/poznamky.txt`, `data/kolo_pomucka_2026-10-09/kolo-graficky/stred/poznamky.txt`, `data/kolo_pomucka_2026-10-09/kolo-alberti/ctvrtina/poznamky.txt`

#### Pokus 12: Znak před řádkem jako místo na kole, ostře

**Výsledek:** **Nedrží.** Slov kola do patnácti stupňů od vlastního znaku není víc než od cizích; vlastní znak je aspoň stejně dobrý jako každý jiný u 11 řádků z 25.
**Soubory:** `scripts/archive/analysis/f66r_lines_from_wheel.py`, `data/results/2026-10-09_f66r_lines_from_wheel/f66r_lines_from_wheel_run.txt`

#### Pokus 13: Znak, čára přes střed a čtení dál

**Výsledek:** Čára od `y` pod `171` přes střed končí na zobáčku, kterým končí třetí prstenec, a za ním začíná `daiin otey ofchey`, tedy první řádek. Jako postup pro list **neplatí**: u 13 z 25 řádků je vlastní znak stejně dobrý jako nejlepší cizí.

![Čára od y pod 171 přes střed končí na zobáčku, kterým končí třetí prstenec](images/teorie/f57v_y_pres_stred.jpg)

**Soubory:** `scripts/archive/analysis/f66r_across_the_centre.py`, `data/results/2026-10-09_f66r_across_the_centre/f66r_across_the_centre_run.txt`, `data/kolo_pomucka_2026-10-09/kolo-171/hledac-ctvrtina/poznamky.txt`, `data/kolo_pomucka_2026-10-09/kolo-171/hledac-ctvrtina/across_figure.py`

#### Pokus 14: Co po oponentech zbylo z nočních kol

**Výsledek:** Jako postup nepřežil žádný kandidát; zbyla pozorování:

- **Znak před řádkem a první znak řádku jako konec a začátek slova:** f66r 11 řádků ze 16, po rozdání obvykle 6.
- **Nad `171` v prvním prstenci ve všech čtvrtinách `o` a vysoký znak:** přeházené prstence jednou ze 300.
- **Odstavce listu a položky třetího prstence:** předěly padnou na mezery u čtyř až pěti z pěti, pootočený prstenec u dvou až tří.
- **Kolo nepíše `-edy` ani jednou, list u každého sedmého slova.**

Padly: značka čtvrtiny uvnitř slova, šev jako krok po prstenci nebo přes střed, postupy, které kolem jako tabulkou ženou latinu; žádné z 22 rozbalení slova na „písmena z kotouče“ se nečte v žádném z devíti jazyků.
**Soubory:** `data/kolo_pomucka_2026-10-09/kolo-graficky/ctvrtiny/oponent/oponentura.txt`, `data/kolo_pomucka_2026-10-09/kolo-graficky/geometrie/oponent/oponentura.txt`, `data/kolo_pomucka_2026-10-09/kolo-alberti/sev/oponent/oponentura.txt`, `data/kolo_pomucka_2026-10-09/kolo-alberti/latina/oponent/oponentura.txt`

#### Pokus 15: Druhá poloha třetího prstence

**Výsledek:** Třetí prstenec o 63,5° po směru hodin nese pod `171` slova rodiny `okey` (`otey`, `dkedar`, `chety`); tři slova té rodiny pod `171` dá 37 pootočení ze 720, nakreslená poloha žádné.
**Soubory:** `scripts/archive/analysis/f57v_ring3_second_place.py`, `data/results/2026-10-09_f57v_ring3_second_place/f57v_ring3_second_place_run.txt`

#### Pokus 16: Znaky sloupce po dvojicích

**Výsledek:** RemoteFox: znaky sloupce jsou páry nastavení stroje. Dva znaky dvojice stojí na kole u sebe u 12 dvojic z 15, ale po rozdání je to obvykle 11 a dvanáct a víc vyjde 618krát z 2000: pravidlo z toho není.
**Soubory:** `scripts/archive/analysis/f66r_sign_pairs.py`, `data/results/2026-10-09_f66r_sign_pairs/f66r_sign_pairs_run.txt`, `scripts/archive/paper_transcript_pdf.py`

#### Pokus 17: Co z písma textu kolo samostatně nemá

**Výsledek:** Samostatné znaky kola dělají 72 % znaků textu; chybí `ch`, `n`, `i`, `q` a složené znaky. S `aiin` a `ar` jako jedním znakem je začátek čtvrtého prstence jedna řada bez výjimky (27 položek) a sloupec znaků listu taky (34 z 34).
**Soubory:** `scripts/archive/analysis/f66r_compound_signs.py`, `data/results/2026-10-09_f66r_compound_signs/f66r_compound_signs_run.txt`, `scripts/figures/f66r_compound_signs_figure.py`, `data/results/2026-10-09_f66r_compound_signs_figure/f66r_compound_signs_figure_run.txt`

#### Pokus 18: Prázdné pásy mezi prstenci

**Výsledek:** **hypotéza.** RemoteFox: chybí jedno kolo a mezery mezi prstenci jsou místo, kam patřilo. Vyloučit se to nedá. Sken: sedm pásů skoro stejné šířky, psaný je každý druhý (prázdné 78, 90, 97 bodů, psané 86 až 112); v prázdných pásech inkoust pod 1 % plochy, v psaných 9 až 12 %; jinde v knize takové pásy nejsou. Sloupec znaků f66r stočený do pásu nesedí (2 275 bodů proti 4 018).

![Tři prázdné pásy kola f57v narovnané dokola po čtvrtinách, se zvednutým kontrastem](images/teorie/f57v_prazdne_pasy_dokola.jpg)

**Soubory:** `scripts/archive/analysis/f57v_empty_bands.py`, `data/results/2026-10-10_f57v_empty_bands/f57v_empty_bands_run.txt`, `scripts/archive/f57v_empty_bands_figure.py`, `data/results/2026-10-10_f57v_empty_bands_figure/f57v_empty_bands_figure_run.txt`

#### Pokus 19: Dvě doložené pomůcky, které druhé kolo nepotřebují

**Výsledek:** Dvě doložené stavby (Meister 1906) čtou řadu jinak než jako abecedu. Klíč psaný pozpátku pod sebe z 17 písmen se čte proti sobě samému a řada kola má taky 17 míst, deváté se mezi čtvrtinami mění (`f`, `f`, `p`, `p`); jinak protějšky spolu nestojí častěji než náhodou (263krát a 656krát z 2000).

![Řada sedmnácti kola f57v přeložená v devátém místě: každé místo vedle místa naproti, ve všech čtyřech čtvrtinách](images/teorie/f57v_rada_prelozena.jpg)

**Meze:** obě jsou mladší než pergamen a je to obdoba stavby, ne pramen.
**Soubory:** `scripts/archive/f57v_row_folded_figure.py`, `data/results/2026-10-10_f57v_row_folded_figure/f57v_row_folded_figure_run.txt`

#### Pokus 20: Dvě kola po dvou pásech

**Výsledek:** **hypotéza.** RemoteFox přečetl kresbu dole na f66r (ležící člověk a dvě kola) jako pokyn rozložit kolo na dvě po dvou pásech. Plyne z toho, že se točí jedním kusem a polohy z pokusů 5, 6 a 15 platí jinak; rozhraní kol je řada a třetí prstenec. Vnitřní kolo otáčené po půl stupni: jak je nakreslené, stojí pět položek na paprsku proti stejné vnější (obvyklá poloha tři, jedna z dvaceti šest a víc, nejlepší osm, a to o 253,5° a 309° až 310,5°); nakreslená poloha není zvláštní.

**Meze:** pohled bez zasazené kontroly; co se při točení má srovnat, není jasné.
**Soubory:** `scripts/archive/analysis/f57v_two_wheels.py`, `data/results/2026-10-10_f57v_two_wheels/f57v_two_wheels_run.txt`, `scripts/figures/f66r_corner_drawing_figure.py`, `data/results/2026-10-10_f66r_corner_drawing_figure/f66r_corner_drawing_figure_run.txt`

#### Pokus 21: Srovnat písmena, rozložit slova, skákat po segmentech

**Výsledek:** Postup RemoteFox: vnitřní kolo otočit o 89°, až první `o` čtvrtého prstence stojí pod `y` řady, najít celé slovo na třetím prstenci a číst znak řady nad ním (`daiin` dá `x`); znak, který na kole není, složit ze značek. Něco vyleze při každém natočení (14 míst řady ze 17, jinde 12 až 17). V této poloze stojí pod vlastním počátečním znakem čtyři položky, obvyklé natočení tři, nejlepší sedm.

![Kolo f57v s vnitřním kolem otočeným tak, že první o čtvrtého prstence stojí pod y řady; červený paprsek přes y a o, zelený přes daiin třetího prstence k x řady](images/teorie/f57v_o_pod_y.jpg)

**Meze:** jedno natočení pro všechny dvojice znaků před řádky dá nejlepší 6 ze 14 (obvyklá 2).
**Soubory:** `scripts/archive/analysis/f57v_aligned_pair.py`, `data/results/2026-10-10_f57v_aligned_pair/f57v_aligned_pair_run.txt`

#### Pokus 22: Hraní v tabulkách: znak jako nastavení a řádek jako úsek prstence

**Výsledek:**

- **Znak před řádkem jako nastavení dvou kol:** 144 způsobů, výsledek **nic**; v žádném nedají pravé znaky sourodější výstup než znaky přeházené mezi řádky (u nejlepšího je to stejně dobré v 20 % případů). Zasazený list pozná zkouška ve 121 způsobech ze 144.
- **Řádek jako úsek prstence:** úsek třetího prstence nesou dva řádky z 32 (řádek 1 a 14, oba znak `y`, oba u čáry začátku); rozdaný prstenec ho nedá ani jednou z dvou set. Ostatních třicet řádků úsek nenese.

**Meze:** `aiin` jako jeden znak nic nemění; o čtení „slovo za znak“ zkouška neříká nic.
**Soubory:** `scripts/archive/analysis/f66r_setting_by_sign.py`, `data/results/2026-10-10_f66r_setting_by_sign/f66r_setting_by_sign_run.txt`, `scripts/archive/analysis/f66r_ring_stretch_of_line.py`, `data/results/2026-10-10_f66r_ring_stretch_of_line/f66r_ring_stretch_of_line_run.txt`

#### Pokus 23: Dešifrování posledním znakem předchozího slova, bez znalosti kola

**Výsledek:** Po označení slova stavem (poslední znak předchozího slova) na sobě slova nezávisejí o nic víc: rukopis 0,000 až 0,002 bitu na slovo, slova rozdaná znovu 0,000 až 0,001. Kontrola prošla: jazyk zašifrovaný tímto způsobem dá 0,010 až 0,101 bitu, u každého z dvanácti textů aspoň čtyřikrát víc než rozdaný.

![Dva pruhy bodů: co říká sousední slovo v textu, jak je zapsán, a co přidá po dešifrování stavem; rukopis červeně, jazyky modře, rozdaná slova šedě](images/teorie/slova_po_desifrovani_stavem.png)

**Meze:** test nevidí stav nezapsaný v textu, víc napsaných slov za jednu věc, slova přeházená v řádku ani klíč z otevřeného slova; jazyk s vazbou několikrát slabší než latina by neviděl.
**Soubory:** `scripts/archive/analysis/state_tagged_words.py`, `data/state_tagged_words_run.txt`, `scripts/figures/state_tagged_words_figure.py`, `data/results/2026-10-10_state_tagged_words_figure/state_tagged_words_figure_run.txt`

#### Pokus 24: Dva řádky bloku jako tentýž text přes dvě nastavení dvou kol

**Výsledek:** **Žádný postup nevyšel.** Z 22 154 obměn sedmi lamačů nevyšel postup, kterým z jednoho řádku bloku přes kolo vyjde druhý; zasazený list našel každý lamač, takže úplnou šifru těchto druhů by testy viděly. Dva řádky bloku nemají ve 158 sloupcích dvaceti dvojic ani jednou stejné slovo.

- **záměna přes řadu a čtvrtý prstenec:** 11 400 obměn, 18 shod z 92 proti 12,8; 79 % přeházených listů dopadne stejně.
- **první a třetí prstenec jako předloha:** 316 obměn; prstenec nesou jen řádky 50 a 63.
- **kusy slov na kotoučích:** 73 obměn, 14 shod proti 9,6; přeházené stejně dobré ve 12 %.
- **skupiny značek jako nastavení nebo pravidla:** 317 obměn, 5 shod z 50 proti 1,7; kontrolor nepotvrdil.
- **znak zabalený do slova:** 9 482 obměn, 6 shod ze 135 proti 6,7; kontrolor nepotvrdil.
- **kolo jako tabulka:** 394 obměn, 1 shoda z 39.
- **volná ruka:** 172 obměn, 28 shod ze 78; přeházené stejně dobré v 55 %.

![Kolo f57v na skenu s naším čtením: každý prstenec rozříznutý tam, kde končí čtvrtina jeho položek; čtyři zelené přímky ze středu dělí první i třetí prstenec na čtvrtiny naráz](images/teorie/f57v_ctvrtiny_podle_poctu.jpg)

- **Čtvrtky kola:** stejné je dělí jen počet položek (první, třetí a čtvrtý prstenec 51, 31 a 35); řezy prvního a třetího prstence leží na stejných paprscích, náhodou 10krát z 5000. Řádek 50 opisuje první čtvrtku třetího prstence (`daiin otey ofchey shes o d okeeod l`) pěti slovy.
- **Sloupec znaků:** znaky bloku možná říkají jednu polohu kola (107,8°, šest bloků ze šesti, náhodou 0,4 až 17 %); kontrolor: vybráno po měření.
- **Oprava bloků:** `salf` patří k `y` a `f`, věta o dvojím `f` s jiným textem neplatí; poloha podle opravených bloků drží u 7 z 8.

**Meze:** testy nevidí šifru, kterou se řídí míň než třetina slov, stav závislý na napsaných slovech ani jednotku jinou než slovo, kus slova nebo znak; nikdo nečetl, co z kola vyleze jako text.

**Soubory:** `data/results/2026-10-10_kolo_dve_nastaveni/`, `scripts/figures/f66r_blocks_figure.py`, `data/results/2026-10-10_f66r_blocks_figure/f66r_blocks_figure_run.txt`

#### Pokus 25: Značky jako přepisovací pravidla: co z kola vyleze jako text

**Výsledek:** Čitelného nevyšlo nic: žádná věta a žádný jazyk. Ze 17 návrhů tří čtenářů nepřežil jako čtení žádný. Řada není abeceda jazyka, takže přes ni se text přečíst nedá; dvanáct řádků šesti bloků nevyjde v jedné abecedě (podíl stejných dvojic 0,083 proti 0,092 při náhodném natočení).

- **Značky jako písmena textu:** 101 znaků jedné tabulky nesedí na latinu, italštinu, němčinu ani češtinu líp než přeházené; pravý text stejné délky zkouška pozná 24krát z 24.
- **Páry jako záměna písmen:** po stejné skupině stojí na dvou prstencích různá slova a žádný výklad neudělá ze slova kola jiné; opis na listu pravidla neukazuje (z 11 rozdílů jdou jako pár zapsat 2).
- **Pravidlo švu (začátek slova je lepidlo):** na listu 193 z 254 slov má nejčastější začátek svého místa, přeházené 159 a ani jednou z 2000 tolik.
- **Začátek třetího prstence třikrát:** `daiin otey ofchey` na kole, `pdaiin oteedy opchedy` na f66r.50 a `pdaiin qoteedy opchey` na f86v5.7; náhoda 0,4 až 1,7 %, dál než tři slova se řádky neshodují. Řádek 63 opis není.

![Tři výřezy ze skenů pod sebou: začátek třetího prstence kola daiin otey ofchey shes, začátek řádku f66r.50 pdaiin oteedy opchedy chap a začátek řádku f86v5.7 pdaiin qoteedy opchey qopor](images/teorie/zacatek_trikrat.jpg)

**Meze:** čtenáři nezkoušeli víc znaků za písmeno, slabiky, prázdné znaky ani tabulku se stavem; bloky listu měli podle projektu, ne podle opravy z pokusu 24.

**Soubory:** `data/results/2026-10-10_kolo_cteni/`, `scripts/archive/opening_thrice_figure.py`, `data/results/2026-10-10_opening_thrice_figure/opening_thrice_figure_run.txt`, `I90`

#### Pokus 26: Pravidlo švu jako dané: jak ho kolo říká a co po něm zbude

> !! **RemoteFox k pokusům 26 a 27 (11. 10. 2026):** „Ty substituční pravidla máme blbě, ten druhý thread hledal zas generátor. On hledal, co je v textu, my hledáme inverzi. Co bylo substituováno, proto v textu už není. A jsou to páry, ne jeden znak nikdy.“

**Výsledek:** Čitelný text nevyšel; vyšlo šest hypotéz o tom, jak kolo pravidlo švu říká. Čtení „značka a slovo jsou příklad pravidla švu“ je podle RemoteFox špatně.

![Čtyři výřezy kola pod sebou, jeden na každou kopii řady: první prstenec a pod ním značky řady 170 a 171. Nad nimi stojí sos a okey, daiir a otey, značky v r a slovo okeey, dydas a značky o k](images/teorie/f57v_spoj_ctyrikrat.jpg)

- **Hypotéza 1, skupina značek zastupuje kraj slova:** čtyři spoje ze čtyř mají začátek, jaký text píše po takovém konci nejčastěji; náhodou 45 z 5000. Netýká se `qo` a konce `s`, kterých tabulka kola nemá; čtvrtý prstenec a sloupec listu nefungují.
- **Hypotéza 2, f66r.50 jde po třetím prstenci za první skupinu:** po `ypches` stojí `cholpchd` a `okedals` jako `o d` a `okeeod`; náhodou 0,08 až 0,47 %. Tři slova mezi tím prstenec nemá.
- **Hypotéza 3, prstence 1 a 3 jsou smyčka a `dairal` ji zavírá:** f86v6.36 začíná `dairal daiin qokar`; oba začátky řádků naráz náhodou 0 z 5000. Jen náklon: podobná místa jsou i jinde a nulou vyjdou v 1,25 až 7,5 %.
- **Hypotéza 4, začátek slova není písmeno slova:** tabulka trefí začátek u 198 slov z 260 listu proti 163 přeházeným; zbývá 1,0 až 1,2 bitu na slovo.
- **Hypotéza 5, slovo bez začátku je hlava s řadou `e` a ocas:** 75 % zbytků knihy je jeden takový kus (dobové texty nejvýš 42 %); hlava a ocas jsou ale závislé a 27 % zbytků mimo seznamy.
- **Hypotéza 6, kolo píše slova krátce a text je natahuje:** `otey` se v obou zápisech píše `oteedy` a `qoteedy` proti zvyku rukou; v knize jako celku se počet `e` vrací jen náhodou (58,8 % proti 59,4).

**Meze:** kontroloři měli zadání před tím, než RemoteFox chtěl hypotézy místo soudů; tabulka švu je spočítaná na týchž rukou, na kterých se zkouší.

**Soubory:** `data/results/2026-10-10_kolo_cteni_sev/`, `scripts/archive/f57v_join_four_times_figure.py`, `data/results/2026-10-10_f57v_join_four_times_figure/f57v_join_four_times_figure_run.txt`, `scripts/archive/wheel_text_on_pages_figure.py`, `data/results/2026-10-10_wheel_text_on_pages_figure/wheel_text_on_pages_figure_run.txt`, `docs/FAKTA.md` `A14` a `A16`

#### Pokus 27: Sedm pravidelností textu hledaných na kole a čtyři postupy, jak pomůcku použít

> !! **RemoteFox (11. 10. 2026):** „Ty substituční pravidla máme blbě, ten druhý thread hledal zas generátor. On hledal, co je v textu, my hledáme inverzi. Co bylo substituováno, proto v textu už není. A jsou to páry, ne jeden znak nikdy.“

**Výsledek:** Sedm agentů hledalo na kole f57v po jedné pravidelnosti textu, osmý složil čtyři postupy, devět dalších čísla přepočítalo (z 519 se 57 liší). Čitelný text nevyšel: nálezy se týkají jen krajů slov a řádků, ne toho, kudy vstupuje otevřený text.

![Kolo f57v na skenu s přepisem. Zeleně slova, před kterými nestojí psaná značka a která začínají na d, y, s, t nebo p; šedě slova bez značky, která začínají jinak; oranžově slova, která stojí hned za psanou značkou](images/teorie/f57v_slova_bez_znacky.jpg)

**Postupy použití:**

- **Postup 1 (prstence 1 a 3 jsou tabulka začátků):** sedí: kroky 3 a 4 u 16 394 z 22 974 slov knihy (71 %); nesedí: po `-y` a `-l` kolo nedává pokaždé totéž, zbytek slova neurčují; po přepočtu krok 4 dá 9 začátků z 10, ne 10 (`okedals`).
- **Postup 2 (řada sedmnácti je seznam začátků a konců, ukazatel jde po řádcích):** sedí: `pdaiin`, `qokshd`; nesedí: `s` ani `sh`, `air`, 164 v řadě nejsou (7 až 14 řádků z 58), délku kroku nic neurčuje.
- **Postup 3 (prst jde po třetím prstenci, počet `e` a smyčka se čtou z místa):** sedí: `pdaiin`, začátky na kole jdou nahoru 3 ze 3; nesedí: jde proti zadání; po přepočtu počet trefí 1 až 3 slova z 9, pravidlo drží 79 kroků z 234 (nová pořadí 78,8), drží jen krátká řada o 3 až 4 slovech.
- **Postup 4 (znak na okraji je místo a natočení vnitřního kola):** sedí: `daiin`/`daiir`, `otey` na paprscích; nesedí: číslo přes list 7 řádků z 21 proti 6,9 potřetí; po přepočtu f66r.50 při 156,8° 3 slova z 9, ne 6, f86v5.7 3 z 9.

**Hypotézy o částech kola:**

- **Hypotéza 1 (slovo bez značky je psané jako první slovo řádku):** sedí: 22 slov z 37 proti 4 z 18, po čáře 6 ze 6, rozdání 95 z 20 000; nesedí: 15 slov začíná jinak, 4 slova za značkou začínají znakem řádku, `dkals` a `dkedar` kniha na začátku řádku nepíše.
- **Hypotéza 2 (kolo píše šev jako kruhy knihy, `q` přidávají řádky):** sedí: 9 skupin z 9, 14 slov ze 14 s `o`, po přepočtu značka v 58 případech ze 73; nesedí: `daram qokar`, 10 slov bez `o`.
- **Hypotéza 3 (řada střídá znaky začátku a konce kolem devátého místa):** sedí: 8 z 10 znaků, pořadí 1 ze 180; nesedí: `y` na lichém místě zavírá 82 až 91 % slov, `s` v řadě není, 7 míst nese znaky, kterými kniha nepíše.
- **Hypotéza 4 (na hranicích kopií řady stojí slova z konce řádku):** sedí: `rkedam` 73 %, `daram` 71 %, `saly` 41 %, `dkals` 36 % poslední v řádku (kniha 11,7 %), kruhy knihy končí tak 19 ze 79; nesedí: `saiin` je začátek řádku, třetí prstenec nic takového nemá.
- **Hypotéza 5 (`okeeod lkeeol dkedar rkedam` jdou pod `o l d r`):** sedí: 4 ze 4 v pořadí řady, 261 z 20 000, `okeey lkeey` v knize sedmkrát; nesedí: `d` ani `r` text před vysoký znak nedává, druhý a třetí krok 0 míst.
- **Hypotéza 6 (třetí prstenec říká dvakrát počet `e` 3 3 2 2 1 0):** sedí: 12 slov z 12, korelace archů −0,74, −0,46, −0,72, řada v knize 2 řádky ze 4 130; nesedí: 6 slov z 18 mimo řady, bez lavice za dvě řada nevychází.
- **Hypotéza 7 (slova s `e` za čárou, s `a` před ní):** sedí: `e` po čtvrtinách 10/13, 4/11, 4/12, 2/12, rozdání 12 z 5000 a 3 z 20 000; nesedí: `saly`, `daiin`, čtvrtý prstenec obráceně, střed; spád je to, čím slova začínají a končí.
- **Hypotéza 8 (`f` nebo `p` podle devátého místa řady):** sedí: 9 položek z 9, před lavicí `p`/`f` 3 ze 4; nesedí: v knize se půlka nedrží (64,3 proti 64,9 %), f49v 1 z 5; po přepočtu 8 z 9 při zřetelném inkoustu.
- **Hypotéza 9 (smyčka vysokého znaku je stav po úseku):** sedí: 39 volných znaků ze 40, první prstenec 15 z 15 (0,5 %), jiné kruhy 0 ze 43, f66r.73 až 76 `t` 8 z 8; nesedí: stojí na čtení `tedar`, `pchchy` jako `f` dá 13 % rozdání.
- **Hypotéza 10 (vysoký znak vybírá znak před ním):** sedí: po `l` `k` 689 z 742, ruka 5 20 z 21; nesedí: po `y` `t` ne, list po `y` píše `k` 9 z 10.
- **Hypotéza 11 (znak před řádkem na f66r je ukazatel a určuje konec řádku):** sedí: 11 řádků z 20 proti 0 z 38, z uzavíratelných 11 ze 14 proti 0 z 11; nesedí: visí na přiřazení řádků 73 a 74, mimo f66r a f49v 4 z 14.
- **Hypotéza 12 (vnitřní kolo má polohy 64° a 157°):** sedí: čísla na paprscích znaku 171, 12 poloh ze 720; nesedí: poloha dosáhne stejného součtu při 33 rozdáních z 300, navržené polohy se vylučují.
- **Hypotéza 13 (počet čárek ve znacích `a` je nastavení po úseku):** sedí: korelace +0,76 a +0,79, f66r.58 až 62 pět řádků s `aiir` (6 z 200); nesedí: ruka 1 −0,26, tvary s `n` se na listu nehýbou.

**Další hypotézy z hlášení:**

- **Čtvrtina prstence podle počtu položek je řádek:** 6 slov ze 6 za řezem začíná na `d`, `s`, `q` (náhodou 2,3 %); z osmi položek před řezem je koncem řádku jen `daram`.
- **Dole stojí slova s holým vysokým znakem:** 5 z 5, rozdání 9 z 5000; proti: stojí tam i 4 slova s `o`.
- **Před vysokým znakem jsou dvě třídy začátků:** na kole 17 slov z 24; po `-o` 3 ze 3, po `-y` a `-l` napůl.
- **`d` po `-y` v prvním prstenci je znak jako `q` v řádcích:** 5 slov ze 7 (náhodou 2 %); ve třetím prstenci 0 ze 3.
- **Slovo vrací stav, ve kterém vzniklo:** 79 % proti 59 %; po přepočtu slova s lavicí to nedělají, bez nich 70 proti 46 %.
- **`l`, `r`, `m` stojí jako seznam:** místa 2, 4, 8; proti: za `m` čtvrtého prstence stojí `aiin`, který řádek nezačíná.
- **Řádek je jedna otočka:** sedí pro `q` (83 proti 65,7) a `p`; pro `s` jde opačně (30 proti 43,5).
- **Čtvrtý prstenec je zadní půlka slova:** 20 z 30 položek, žádná není `q`, `ch`, `sh`, `e`; chybí `al`, `ain`, `am`, `ody`, `os`.
- **Vysoký znak v lavici je `e` řady:** 3 čtvrtiny ze 4 do 2°, ale některý ze 17 znaků to má v 63 polohách ze 720; prstence složený znak nepíšou na žádném z 5 míst.
- **`t` ve sloupci otvírá úsek s `t`:** f66r.73 až 76 `t` 12krát, `k` 6krát, i kde text nutí `k`; f49v to neopakuje.
- **`k` nebo `t` jde s položkou z kola, `f` nebo `p` s úsekem listu:** vysoký znak kola zůstal u 5 slov z 5, `f`/`p` jde za úsekem u 3 ze 3.
- **V řádku jde `k` před `t`:** 1 379 dvojic proti 1 159; s prvním slovem 1 521 proti 1 482.
- **Osm znaků, kterými kniha nepíše, je pro střed slova:** `x` stojí u všech tří slov sloupce s `ol`; jinak nic.

**Meze:** Skoro vše viděno až po prohlédnutí kola o 55 slovech; hypotézy 4 až 7 čtou tatáž slova a postupy jsou čtyři složení týchž nálezů.

**Soubory:** `data/results/2026-10-10_kolo_jako_navod/`, `scripts/figures/wheel_as_manual_figures.py`, `data/results/2026-10-11_wheel_as_manual_figures/wheel_as_manual_figures_run.txt`

#### Pokus 28: List přes dvě kola se sníženou abecedou

**Výsledek:** Pokus 22 s abecedou (`ch` `sh` jako `e e`, `cth` jako `e t e`, rodina `a` jeden znak): čtvrtý prstenec nese 94,0 % znaků listu (předtím 62,2 %), natočení má 12 bloků z 15. Jedna abeceda ne (index 0,0848; rozdané dají tolik nebo víc v 14,5 %), inverze ne (44,4 % proti 53,5 % rozdaných), slovo sloupce ne (1 blok z 12, rozdané 35,5 %). Kladné zbylo jen pokrytí.

**Meze:** Zasazený list dá 0,0875 a rozdané 5 %, takže „jedna abeceda: ne“ je slabé; jeden list, 1 040 znaků výstupu.

**Soubory:** `scripts/archive/analysis/f66r_reduced_alphabet.py`, `data/results/2026-10-11_f66r_reduced_alphabet/f66r_reduced_alphabet_run.txt`

## Zadání pro další model

### Co se hledá

Jak se kolo na f57v používá rukou jako pomůcka k šifrování a dešifrování (f66r je nejspíš návod nebo ukázka): postup na tři až pět kroků prstem, který dá pokaždé totéž; ne luštění ani generátor.

### Jak u toho myslet (slova RemoteFox)

„Nehledám generátor, hledám šifrovací/dešifrovací pomůcku“; čekají se rewrite rules (začátek, jádro, koncovka) a jednoduché substituce dané geometrií; 11. 10.: pravidla jsou páry a čtou se jako inverze, točí se třetí a čtvrtý prstenec.

### Co nedělat (dělala jsem to já)

Nezačínat statistikou, nehledat celé slovo na kole, nezahazovat stopu vybranou po prohlédnutí (zapsat ji jako kandidáta), nepočítat za shodu dva společné glyfy, vždy říct, z kolika případů, nevěřit přepisu víc než skenu.

### Metoda, kterou chce

Vzít změřenou pravidelnost textu (kódy z `docs/FAKTA.md`: šev C16 a D6, znak na začátku řádku A21 a A23, konec řádku A28, vysoký znak D18), napsat ji jako tabulku „co za čím“ a hledat ji na kole všemi způsoby čtení.

### Podezření, která jsou na stole

Kolo jako tabulka švu; osa čtvrtiny s protějšky (`k`/`t` kolem devátého místa, `f`/`p` na ose); střed jako přechody; čtvrtý prstenec čtený ob jedno místo jako šev ruky 1; kolo jako tabulka 17 × 4.

Dál: list f66r (znak jako písmeno slova, `x` s `ol`), rodiny slov ve výsecích, přepis neplatí u znaků čtených `r`, `s`, `a`, otáčí se třetí a čtvrtý prstenec, pravidla jsou páry.

### Čím pracovat

`scripts/figures/f57v_virtual_wheel.py` (kroky `align`, `ray`, `same`, `word`, `clicks`, `settings`, `show`), narovnané čtvrtiny `images/teorie/f57v_ctvrtina_1.jpg` až `4`, `scripts/archive/analysis/f66r_rewrite_rules.py`, `scripts/archive/analysis/f66r_line_decoding.py`, `scripts/archive/analysis/f57v_seam_on_wheel.py`.

### Jak odevzdávat

Každý nález na tuhle stránku do kapitoly Hra s písmenky: jedna věta, obrázek na kole s přepisem, jeden příklad krok za krokem a hned pod tím, kde to nesedí; úspěch je postup, který sedí na dvou nezávislých věcech naráz.

## Kde to stojí (8. 10. ráno)

Stav k 8. 10. ráno, později se změnil: pravidlo, které by f66r dělalo z kola, se nenašlo (23 teorií, osm měření od agentů, pět recenzí).

Drží: list a kolo sdílejí 169, 172 a `sh`; sedm slov sloupce má jednu šablonu; `saly` a `saiin` stojí na kole u sebe; dvojice značek prstenců jsou běžné dvojice uvnitř slov, odsazené 27 bodů (I87); háčky čtvrtého prstence čtené `r` a `s` jsou jeden tvar.

Padlo: sloupec slov na čtvrtém prstenci (4 náhodné listy ze sta), znak před řádkem jako nastavení (147 měr), šev jako krok po prstenci i řada proti čtvrtému prstenci, „sloupec je slovník kola“; na hraně I81, I82, I83, I85.

## Hra s písmenky

Jiný způsob práce než měření: sbírají se místa, kde na kole něco sedí, a hypotézy o použití rukou, nic se nerozhoduje. Zadání RemoteFox z 8. 10. 2026: „Jen hledat, jestli někde něco sedí, protože strašně moc toho sedět nebude a korelaci mít nebude.“

### Přepisovací pravidla

> !! **RemoteFox, 8. 10. večer, oprava směru:** „Nečekej, že z toho vypadne celé to slovo. Nehledám generátor, hledám šifrovací a dešifrovací pomůcku. Minimálně čekám, že tam budou ty rewrite rules, ne jen že někde na kole najdeš to slovo.“

**Výsledek:** Patnáct dvojic listu f66r (slovo a znaky vedle něj) jako příklady použití; v osmi slovech z patnácti je aspoň jeden znak přímo písmenem slova (`y` v `rary` `saly` `fary`, `s` a `sh` v `sals` a `saly`, `f` v `salf`, `o` v `qor` a `qolsa`). Příklad `doly` = `d` + `ol` + `y` ze znaků `x` a `t`.

- **P1:** znak projde beze změny; osm slov.
- **P2:** `x` dá `ol`; `ykeol`, `doly`, `qolsa`, jinde `ol` není, na kole proti sobě nestojí.
- **P3:** `t` dá `d` v první a `y` ve druhé čtvrtině; jen `doly`, `qokal` nesedí.
- **P4:** `169` dá `d` v první a `ar` ve druhé čtvrtině; jen `dary`.
- **P5:** `e` dá `k` a `l` (druhá čtvrtina); jen `ykaly`.
- **P6:** dvě souhlásky dají souhláska + `al` + souhláska; `sals`, `saly`; `salf` napůl.

**Meze:** Patnáct dvojic je málo a P3 až P5 stojí každé na jednom slově; shodu jednoho písmene dá náhoda, proto se počítají jen `doly`, `dary` a `ykaly`. Pravidla nedají hlavně `a` s `r` nebo `l` a `q`.

**Soubory:** `data/results/2026-10-08_f66r_rewrite_rules/f66r_rewrite_rules_run.txt`, `scripts/archive/analysis/f66r_rewrite_rules.py`

### Řádky listu přes kolo

> ?? **RemoteFox, 8. 10. večer:** „Předpokládejme, že `dary` a to písmeno vedle jsou nějaké nastavení, nebo možná ty dvě písmena jsou nastavení zároveň (srovnej dvě písmena na kruzích 2 a 4, tak něco). Zkus dekódovat ty slova ve větě za tím…“

**Výsledek:** Z tří postupů nevyšel jako postup žádný. Řádek písmeno po písmenu přes srovnané znaky: nic čitelného u žádného ze sedmi slov. Kolo zevnitř ven: `doly` (zbude `ol`) a `rary` (zbude `ar`), `fary` nesedí, u dvanácti slov nic. Slova řádku jako položky pod znakem řádku: 7 ze 72 proti asi 6 bez vlivu znaku; dva ukázané případy byly vybrané.

**Meze:** Řada není abeceda textu a čtvrtý prstenec nemá `i`, `n`, `ch`, `sh` ani `q`.

**Soubory:** `data/results/2026-10-08_f66r_line_decoding/f66r_line_decoding_run.txt`, `scripts/archive/analysis/f66r_line_decoding.py`, I72

### Je kolo tabulka švu?

Přestěhováno na stránku analýzy kola, do částí „Značky a slovo jako příklad pravidla“ a „Sousední položky kola jako šev“; dešifrování posledním znakem předchozího slova je pokus 23.

### Geometrie kola

> !! **RemoteFox, 8. 10. večer:** „Hlavně to bude všechno dané tou geometrií a grafikou. Ten prostředek definuje stav přechodu: kde tam používáme přechody ke stavu? Kde můžeš chtít přejít z jednoho stavu do druhého a bude to něco ovlivňovat?“

![Kolo f57v: hranice čtvrtin řady, osa na devátém místě, protějšky přes osu a paprsky středu](images/teorie/f57v_geometrie_ctvrtin.jpg)

**Výsledek:** Abeceda řady je jedna, výstupy čtyři a čtvrtina říká, který platí. Nápisy středu psané obloukem leží na hranicích čtvrtin, psané paprskem míří na místo řady (`aralarar` a `ocfhor okear` na `d`). Kolem devátého místa stojí znaky souměrně (`k` a `t`, `d` a `y`, `o` a `172`), na ose `f` a `p`; `aralarar` pozpátku začíná `raral`. Dvanácté místo řady není `r`, ale „otočená dvojka“ (RemoteFox na skenu), přepis ji jinde píše `192` (f49v dvakrát, f1r, f72r3); řada má sedmnáct různých znaků. Strojové hledání tvaru přes 215 skenů nevyšlo; kudy vstupuje text, není známo.

**Soubory:** `scripts/archive/f57v_geometry_figure.py`, `data/results/2026-10-08_f57v_geometry_figure/f57v_geometry_figure_run.txt`, `scripts/archive/analysis/f57v_sign_search.py`

### Tahák

**Výsledek:** Výpis, kde na kole stojí každý znak vedle slova sloupce f66r a co stojí na stejném paprsku.

**Soubory:** `data/results/2026-10-08_f66r_letter_play/f66r_letter_play_run.txt`, `scripts/archive/analysis/f66r_letter_play.py`, `scripts/figures/f57v_virtual_wheel.py`, `data/results/2026-10-08_f57v_virtual_wheel/f57v_virtual_wheel_run.txt`

### Kde něco sedí

**Výsledek:** Deset míst, kde na kole něco sedí; kus toho je náhoda, protože `ar`, `d`, `o` a `y` jsou na kole hojné.

- **1:** `saiin` (znaky `o 195 l`) stojí nad švem řady, za čárou začátku `saly`.
- **2:** `dary`, `rary`, `fary` bydlí ve výseku 80° až 106° kolem jediného `ar` čtvrtého prstence.
- **3:** `dary` o čtvrt kola vedle: pod `f 169` stojí `d` a před ním `ar`.
- **4:** `ykaly` (`e 172`): pod `y e 172` má čtvrtý prstenec `y l k`.
- **5:** `doly` (`x t`): jediné `d o l` kola je v prvním prstenci.
- **6:** dva nápisy středu (57° a 226°) míří na `d` řady a u nich stojí všechna čtyři slova se znakem `d`.
- **7:** `ykeol`: `x`, `d` a `air` na paprsku 146°, vedle `okeely`.
- **8:** `qotesy`: pod `d` první čtvrtiny `otey`, čtvrté `qokar`.
- **9:** `okeely` míří na šev řady a má s `ykaly` společné `k`, `l`, `y`.
- **10:** výsek 30° až 57° nese obě slova na `yk-`.

### Co ukázalo točení

**Výsledek:** Kolo nemá polohu, do které by zapadlo (nejvýš pět shod řady se čtvrtým prstencem); znaky jako nastavení složí celé slovo jen u `dary` (2 nastavení ze 16) a `rary` (4 ze 160), u ostatních slov nikdy. Čtvrtý prstenec o 9° po směru hodin postaví `r` + `ar` + `y` na 98°, ale to `r` řady je dvanácté místo.

### Kde nesedí nic

**Výsledek:** Nesedí `salf`, `qolsa`, `sals`, `saly` ani slova na `-ary` (žádný nápis středu u výseku); u `doly` není změřeno, zda konec oblouku `otardaly` leží nad `t` a `x`.

### Hypotézy

- **H1:** znaky vedle slova jsou adresa, slovo se čte z toho, co pod nimi a nad nimi stojí; sedí `saiin`, `dary`, `rary`, `fary`; nesedí slova na `qo-`, `sal-`, `ykeol`, `raral`.
- **H2:** čtvrt otočky mění, co pod znaky stojí; `dary`, `qotesy`.
- **H3:** prstem po směru hodin od kusu slova ke znakům; `doly`, jinde nezkoušeno.
- **H4:** znak vedle slova je místo řady, kam míří nápis středu; `raral`, `ykeol`, `qor`, `qotesy`; nesedí `-ary`, `doly`, `salf`, `qolsa`.
- **H5:** znaky jsou nastavení kola; `dary` (2 ze 16), `rary` (4 ze 160), ostatní ne.

**Meze:** `raral` v `aralarar` stojí na čtení čtvrtého znaku jako `l`.

## Co je dané

- **List:** vlevo 15 slov, vedle 34 znaků, vpravo 32 řádků textu.
- **Sloupec slov na čtvrtém prstenci** dal 8 slov z 15 (I70), po kontrole to není nález (teorie 3, I79).
- **Tři zvláštní znaky kola ve sloupci znaků:** `sh`, 169, 172; odkud je sloupec bere, nejde rozhodnout (28 z 34 znaků je v řadě, 27 mezi značkami třetího prstence; I71).
- **Sedm slov má jednu šablonu** (souhláska, `a` nebo `o`, `r` nebo `l`, souhláska); u žádné ze 116 patnáctic popisků, u 0,07 % náhodných.
- **Dané není:** že `rary` = `r` `ar` `y`, `fary` = `f` `ar` `y`, `salf` = `s` `al` `f`; stojí to na neobstálém zarovnání.

## Teorie

Teorie bez vlastního oddílu:

- **6:** řádek je rozvinutí toho, co stojí na paprsku jeho slova; **ne** (podoba 7,92 proti 8,32, stejné jádro 1 proti 2,75).
- **7:** znaky vedle slova stojí nad jeho položkou po jednom pootočení; **ne** (řada nejvýš 6 znaků z 34 při rozdání 7,0).
- **8:** řádky nesou části slova sloupce; **ne** (prostředek 25 proti 25,5, stejný začátek 24 proti 19,9; I72).
- **13:** čtvrtiny kola a nápisy středu se liší tak, že to dává pravidla; **ne** (sedm rysů, nejvzácnější 3,7 %; I73).
- **19:** řádky vedle slova jsou varianty jedné věty; **ne** (f66r je v podobě řádků 27. až 70. z 90 stránek; I78).
- **21:** znak je úhel; **ne** (23 až 92 %), zůstává pozorování, že `saiin` stojí nad švem řady a ve sloupci u `o` 195 `l` (I83).
- **23:** slova sloupce jsou slova z okrajů řádků; **ne jako nález** (slova tvaru `dary`, `saly`, `doly` jsou poslední v řádku v 51 %, ale to dělá každé slovo na `-ry`/`-ly`, 47 % mimo šablonu, A28; I86).

## Teorie 1: co znak dělá s řádky

**Výsledek:** **ne jako pravidlo.** Tabulka „znak → co se stane s řádkem“ nevychází (ze 147 měr pod 5 % dvanáct, náhodou asi sedm). Řádky téhož znaku si jsou méně podobné než náhodné (50 dvojic slov se stejným jádrem proti 79,4); úbytek slov končících položkou čtvrtého prstence zůstal menší a slabší (16 proti 27,7; 7 %) a stojí na neobstálém zarovnání. U devíti znaků s jediným řádkem test nevidí nic.

**Soubory:** I72, `docs/pozorovani/spojeni_radky.md`

## Teorie 2: šev jako pootočení prstenců

**Výsledek:** **u rukou 2, 3 a 5 ne jako krok po prstenci; u ruky 1 slabá stopa.** Z 22 594 pravidel nedopadá kolo líp než kolo se znaky rozdanými znovu (61 vzácných políček z 1 050, zamíchaná 51). Krok po prstenci to u rukou 2, 3 a 5 není; řada a čtvrtý prstenec pootočené proti sobě také ne (pod 5 % dvě z 90 políček, náhodou 4,5; I80). Jediná stopa: čtvrtý prstenec čtený ob jedno místo říká šev ruky 1 (908 zásahů proti 583), ale stojí na slově `teodar` a podle čtení vychází 0,75 % až 22 % (I81).

**Meze:** Test nevidí pootočení řídící méně než desetinu až pětinu slov.

**Soubory:** I75, I80, I81, `docs/pozorovani/spojeni_otaceni.md`, `docs/pozorovani/spojeni_dva_prstence.md`

## Teorie 3: je shoda se čtvrtým prstencem náhoda?

![Arch, který čtenáři dostali: 24 znaků kola v náhodném pořadí](images/teorie/f57v_hacky_naslepo.jpg)

**Výsledek:** **ne.** Stejně vzácnou shodu najde hledání na 4,3 % náhodných listů (interval 2,5 až 7,3 %); dvě z osmi shod stojí na dvojím čtení jednoho háčku, při jednotném čtení sedí 7 slov z 15 a to je běžné. Všech šest háčků čtvrtého prstence má ocásek, jsou jeden tvar (čtyři čtenáři naslepo), ale zda `r`, nebo `s`, arch nerozhodl (I79).

**Soubory:** `scripts/archive/analysis/f66r_match_calibration.py`, `data/results/2026-10-08_f66r_match_calibration/f66r_match_calibration_run.txt`, I79, `docs/pozorovani/spojeni_kalibrace.md`

## Teorie 4: z čeho jsou slova sloupce

> !! Sloupce „položka“ a „jak slovo sedí“ v tabulkách tohohle a dalšího oddílu stojí na zarovnání sloupce slov se čtvrtým prstencem, které neobstálo (teorie 3).

**Výsledek:** **zčásti.** Platí jen šablona sedmi slov (`rary` `sals` `dary` `saly` `salf` `fary` `doly`): v odstavcích knihy ji má 0,6 % slov, mezi čtyřglyfovými popisky 7,5 %. Poslední místo šablony plní znak vedle slova (pětkrát ze sedmi), první místo je jen jiný pohled na zarovnání (4 slova z 15 začínají svou položkou; 11,6 %). `dary` nesedí vůbec.

**Soubory:** `scripts/archive/analysis/f66r_column_words.py`, `data/results/2026-10-08_f66r_column_words/f66r_column_words_run.txt`

## Teorie 5: kde na kole sloupec leží

**Výsledek:** **zčásti, a jen pokud platí zarovnání z teorie 3** (neobstálo). Sloupec je první čtvrtina čtvrtého prstence bez prvních dvou znaků (`o`, `v`) a čtyři položky pod nápisem středu `otodaram` (43° až 71°, poslední položka končí na 71,8°).

## Teorie 11: dvojice značek v textu

**Výsledek:** **slabé.** Z 56 měr vyšlo, že dvojice z kola (`ol`, `ok`, `od`, `ar`, `ly`, `sy`) jsou kusy slov v obou pořadích; jestli je to věc písaře kola, test nerozliší, šev to není a záměnu test nevidí. Značky skupin jsou na skenu odsazené: medián 27 bodů, uvnitř slov 7, mezi položkami kolem 40 (I87).

**Soubory:** I76, I87, `docs/pozorovani/spojeni_dvojice.md`

## Teorie 12: přechody písaře vedle kola

![Ruka 1, šev a koncovka proti začátku dalšího slova](images/spojeni/mezi_r1_psan.png)

**Výsledek:** Podklad hotový, úhlopříčka v pořadí řady není: u ruky 1 leží na nejlepší úhlopříčce 20,5 % přebytku proti 21,7 % při náhodném pořadí, test viděl zasazený posun až od pětiny dvojic. Polovina švu se na řadu nevejde; ze 65 slov kola má 22 jádro, které ruka 1 nepíše ani jednou.

**Soubory:** I74, `docs/pozorovani/spojeni_prechody.md`

## Teorie 14 až 18: sloupce samy

**Výsledek:** Sloupec slov a sloupec znaků proti sobě, bez řádků textu (I77); z pěti zkoušek zbyla šablona sedmi slov.

- **14:** znaky vedle slova jsou jeho varianty; ne (19 tvarů proti 17 při rozdání).
- **15:** sloupec je běžící text; ne, slabě (skóre švu 25 až 72 %).
- **16:** počet znaků jde se slovem; šablona ano, na sedmi slovech: všech sedm slov šablony má právě dva znaky (0,56 %, viděno předem).
- **17:** znaky skupiny jsou glyfy slova; poslední ano u slov se šablonou: poslední souhláska mezi znaky u 5 ze 7 slov šablony (0,4 %, viděno předem; přes všech 15 slov 5,2 %), první ne.
- **18:** slova sloupce jsou vyhláskovaná položkami kola; stopa na hraně: `saiin`, `sa` `l` `y`, `dar` `y` jsou 3 slova tam, kde stejně vzácná slova knihy dají 0,7 (1,8 %).

**Soubory:** I77, I25

## Teorie 22: slova sloupce a kolo

![Spoj prvního prstence: saiin, čára začátku, značka v, saly a soeos](images/teorie/f57v_zacatek_prvniho_prstence.jpg)

**Výsledek:** **tři slova celá a jejich sourozenci, jinak nic.** Celá jsou (`saiin`, `saly` jako `sa` `l` `y`, `dary` jako `y` `dar`) a čtyři další sourozenci o písmeno vedle (`rary` `fary`, `sals` `salf`); průměrná podoba sloupce s kolem 0,757 proti 0,634 u stejně vzácných slov knihy. Osm slov mimo ně kolu blíž není (0,669 proti 0,640; 25 %). Přesnou shodu mají tři jednotky z jedenácti: tolik má 0,6 % náhodně tažených sloupců, bez `y` `dar` 6 %. Přeházení položek: přesně `saly` 6 z tisíce (asi 3 %).

**Meze:** Mezery mezi `sa`, `l`, `y` jsou na hraně (asi 18 a 25 bodů, uvnitř slov 7, mezi položkami 38); `sal` jako jeden kus srazila recenze.

**Soubory:** I84, I85

## Teorie 20: znak jako počet

**Výsledek:** **stopa na hraně.** Místo znaku v řadě se odpočítá od konce prvního prstence: `saiin` u `o`, `qokal` u `r` (položka `qokar`) a `ykeol` u `x` (položka `shkeal`) sedí, `rary` a `qor` u `y` a `dary` u `f` jen písmenem, sedm slov nesedí vůbec. Po rozdání vyjdou tři takové shody v 1 až 2 %, přes všechno zkoušené 3,6 %, na f49v ne (I83).

**Meze:** Stojí na čtení konce prstence jako `saiin` a `dydas`; podle přepisu zmizí.

**Soubory:** I83

## Teorie 9 a 10: odstavce listu

- **Teorie 9:** číslovaný znak je druhý znak odstavce; **slabé, po přepočtu slabší.** 169 a 172 stojí u druhých řádků odstavců na `t`, 195 ne; se všemi třemi 0,60 % (bez 195 0,20 %), bez podmínky na `t` 5,65 %, na f49v jen 164.
- **Teorie 10:** odstavce jsou tatáž věta ve variantách; **ne** (0,223 proti 0,214; 19 %). Drží jedno: tři řádky na `sair` nebo `saiir` jsou druhé řádky odstavců (0,20 %).

**Meze:** Podmínky jsou vybrané po prohlédnutí.

**Soubory:** I82

## Deník

Deník je v archivu: `docs/archiv/remotefox_analyza_spojeni_dokumentu_2026-10-13.md`, oddíl „Deník“.
- **04:51:** Stránka založena; tři agenti dostali teorie 1 až 3, teorie 4 až 6 dělá sama.
- **04:58:** Teorie 4 a 5 mají první výsledek; teorie 7 nevyšla.
- **05:00:** Teorie 6 nevyšla; čeká se na agenty.
- **05:25:** Kalibrace opravena: shoda sloupce se čtvrtým prstencem je na úrovni náhody.
- **05:28:** Teorie 8 nevyšla; čeká se na agenty u teorií 1 a 2.
- **05:35:** Teorie 1 zpět: tabulka znak → co se stane nevychází, zapsáno jako I72.
- **05:38:** Odstavce listu: tatáž věta po odstavcích nevyšla; teorie 9 a 10.
- **05:40:** Druhé kolo agentů; čtvrtiny a nápisy středu dělá sama.
- **05:43:** Čtvrtiny kola a nápisy středu: nic nad počet zkoušených rysů, I73.
- **06:12:** Přechody písaře vedle kola: podklad hotový, nic, zapsáno jako I74.
- **06:31:** Teorie 2 zpět: šev jako krok po prstenci ne; stopa se nepotvrdila, I75.
- **06:36:** Teorie 11 zpět: dvojice značek nic, záměnu test nevidí, I76.
- **06:42:** Třetí kolo: nezávislá recenze I67 až I76 a zúžený test dvou prstenců.
- **06:47:** Teorie 14 až 18 na sloupcích listu nevychází; šablona sedmi slov drží, I77.
- **07:02:** Teorie 19 nevychází; počty znaků u slova zapsány, I78.
- **07:10:** Nezávislá recenze zpět: devět míst, kde věty říkaly víc, opraveno.
- **07:18:** Tvar háčků čtvrtého prstence změřen naslepo; všechny `r`, zapsáno jako I79.
- **07:22:** Zúžený test dvou prstenců zpět: šev nedělají, zapsáno jako I80.
- **07:32:** Stopa „krok o dvě místa“ drží jen s pravidlem prvního glyfu, zapsáno jako I81.
- **07:44:** Teorie 9, 10, 20 a 21 přepočítány skriptem, I82 a I83; stopy na hraně.
- **07:47:** K teorii 20 přidán oddíl s tabulkou; `-r aiin` silné u všech tří rukou.
- **07:58:** Druhá nezávislá recenze I77 až I81: jedna špatná nula, souhrn přepsán.
- **08:05:** Teorie 22: podoba místo přesné shody; sloupec kolu blíž než slova knihy, I84.
- **08:33:** Třetí recenze I82 až I84: teorie 22 přečtena silněji, než čísla nesou.
- **08:35:** Poslední výpočet I85: sloupec proti 26 kruhovým textům; f57v první, drží jedno místo.
- **08:37:** Obrázek spoje prvního prstence: mezery naznačují slovo `saly`.
- **08:42:** Teorie 23: slova sloupce jsou slova z okrajů řádků, zapsáno jako I86.
- **08:55:** Čtvrtá recenze: teorie 23 je známé A28; souhrn počítal jedno pozorování pětkrát.
- **09:00:** Mezery na začátku prvního prstence změřeny v inkoustu; dělení bylo naše.
- **09:03:** Mezery mezi značkami ve skupinách změřeny v inkoustu, zapsáno jako I87.
- **09:16:** Pátá recenze měření mezer: `sal` není jeden kus; opraveno.
- **17:13:** Nová kapitola Hra s písmenky: místa, kde znaky a kusy slova stojí u sebe.
- **19:29:** Hra s písmenky, druhé kolo: virtuální kolo, střed kola, body 6 až 10, H4 a H5.
- **19:40:** Oprava směru od RemoteFox: hledá se šifrovací pomůcka a její přepisovací pravidla.
- **19:56:** Řádky listu přes kolo: tři pokusy, žádný nedal postup.
- **20:07:** Je kolo tabulka švu? Čtyři nejsilnější švy stojí na kole jako sousedé.
- **20:11:** Obrázek sousedních položek kola, které jsou silným švem textu.
- **22:24:** Zadání pro další model nahoře; nový oddíl Geometrie kola s obrázkem.
- **22:33:** Otázka na dvojku `r` na řadě; výřez je v oddílu Geometrie kola.
- **22:35:** RemoteFox: dvanácté místo řady není `r`; odstavec přepsán.
- **22:46:** Dvanácté místo řady není `r` ani `s`; přidáno deváté podezření.
- **22:59:** Oprava čtení kola: znak čtvrtého prstence je `y`; obrázky přegenerovány.
- **9. 10., 01:32:** Nová kapitola Kolo je dešifrovací pomůcka; pracovní hypotéza a šest pokusů.
- **9. 10., 02:12:** Axiom stránky a popis Albertiho šifry s obrázkem; seznam, co z ní může být naše.
- **9. 10., 16:56:** Pozorování promítnuta do námětů na články, TODO a deníku spisu.
- **9. 10., 17:01:** Orotovaná 2 z dvanáctého místa řady je jinde: 192 na f49v, f1r, f72r3.
- **10. 10., 00:24:** Pokusy 18 a 19: prázdné pásy mezi prstenci; pomůcky bez druhého kola.
- **10. 10., 01:01:** Pokus 20: dvě kola po dvou pásech; řez sedí s kresbou na f66r.
- **10. 10., 02:01:** Pokus 21: hra na dvou kolech podle snímku RemoteFox.
- **10. 10., 02:19:** Pokus 22: znak jako nastavení nic; řádek jako úsek prstence jen dva.
- **10. 10., 09:30:** Pokus 24: sedm lamačů nenašlo postup přes dvě kola z bloku.
- **10. 10., 09:56:** Pokus 25: značky jako přepisovací pravidla nedají čitelný text.
- **10. 10., 22:48:** Pokus 26: pravidlo švu jako dané; šest hypotéz, čitelný text nevyšel.
- **11. 10., 00:25:** Pokus 27: sedm pravidelností hledaných na kole; čitelný text nevyšel.
- **11. 10., 02:59:** Přepočet pokusu 27: 57 čísel z 519 se liší; tři věty opraveny.
- **11. 10., 18:30:** Čtvrtý prstenec se otáčí; substituční pravidla jsou páry, hledá se inverze.
- **11. 10., 18:37:** RemoteFox upřesnil: otáčí se třetí a čtvrtý prstenec; teorie opraveny.
- **11. 10., 19:30:** Pokus 28: list přes kolo se sníženou abecedou; jedna abeceda nevyšla.
- **12. 10., 03:00:** Znak `e` na kole: pokus 28 přepočítán, pokrytí 94 %, čtení nevychází.
