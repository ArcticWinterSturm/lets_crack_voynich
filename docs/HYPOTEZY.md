# Co to není a co to může být

Plné znění (postupy, všechna čísla, recenze) je v [archivu](docs/archiv/HYPOTEZY_2026-10-13.md). Tady: jedna hypotéza = jeden řádek, kód je řádek v `docs/FAKTA.md`. Obraz šifry: `remotefox_sifra_zjisteni.md`. Axiomy: kolo na f57v je šifrovací pomůcka, text nese obsah, není to generátor; že na sebe slova nenavazují, je výchozí bod. Stavy: ⊘ mimo axiom, nepracuje se s tím · ○ otevřené · ▽ oslabeno (test má malou sílu) · ✖ vyloučeno v uvedeném rozsahu.

## Jak se rozhoduje

- Vyškrtáváme. Test: (1) vyrobit text, který hypotéze odpovídá, a ověřit, že ho test pozná; (2) pustit ho na zamíchaný text, kde nesmí nic ukázat; (3) až pak Voynich.
- Váhy: padlo spolehlivě · padlo slabě (test by věc neviděl vždycky) · otevřené (test na vyloučení nestačí). Stažená tvrzení: `docs/FAKTA.md`, oddíl N.

## Co musí umět každé vysvětlení

1. Slova v řádku jsou až na [šev](VLASTNOSTI.md#sev-mezi-slovy) zaměnitelná (mezi plnými slovy 0,006, A19).
2. Začátek slova se řídí posledním znakem slova před, jen uvnitř řádku; stejně vysoký znak.
3. Řádek je celek; značka na začátku je znak navíc před běžným slovem (A21), `-am` jen na konci (A30), `-ol`/`-or` se mu vyhýbají (A33).
4. Slovo = začátek + jádro + koncovka.
5. Slovník bohatý a otevřený; slovo losované znak po znaku má podíl jednou skoro stejný (69,2 % proti 65,3 %), sám jazyk nedokládá (C14, A46).
6. Obliba tvarů drží přes arch; nejsilnější je [přechod A→B](VLASTNOSTI.md#stranka-arch-podoby-a-a-b).
7. [Popisky](VLASTNOSTI.md#popisky-a-obrazky) jsou vzácná slova v základní podobě `ok-`.
8. Žádné formule, vzácné slovo se nevrací; nic se mezi archy a řádky nepřepíná, mění se četnost tvarů, ne význam.
9. [Pět písařů](PISARI.md) píše plynule skoro bez chyb.

Čísla jsou pro text, jak je psán; po [rozdělení slitých slov](docs/pozorovani/odlity_korpus.md) stoupne návaznost v B na 0,033, z části dílem řezu (C13).

## Co to není

Vyškrtnuto proti textu, jak je psán; po rozdělení slitých slov drží, kde není psáno jinak.

- **Záměna písmen 1:1** ✖ (A1, A2): znaky nesou 1,9 bitu; [lamač](archiv/EXPERIMENTY_do_2026-10-29.md#lamac-prisne-zameny-proti-463-textum) rozlomil všech 463 textů, Voynich žádný.
- **Jazyk vlastním písmem slovo za slovo** ✖ (F1, G1, G5, C13, C14): v 503 textech nejméně 0,020 bitu návaznosti, Voynich 0,005; po řezu mezi plnými slovy 0,006, dvojice 1,13 až 1,15krát proti nejméně 1,35krát (A19, C10).
- **Kódová kniha, záměna celých slov** ✖ pro ruce 1 a 3 (F1, F18): čtveřice slov se nevrací (0 až 1 z tisíce, texty typicky 87).
- **Kolo otočené jednou na stránku** ✖ (I143; písmeno = položka, bez homofonů, programy s pokrytím ≥ 0,4, skóre s3b): 27 016 programů v 9 jazycích, nejvýš +0,145 pod prahem +0,15. Starší „kolo bez stavu“ ze síta nad francouzštinou (I122, I124, I127) četlo rukopis před kanonem, je jen ▽.
- **Otočení z posledního znaku předchozího slova na řadě (prevword)** ✖ (I148): žádný program nečte, ani podle ranku, ani podle zisku. **Krok +1 po řadě sedmnácti mezi začátky slov** ✖ (I146). **Krok k po slově pod měkkým solverem** ✖ (I147).
- **Rám je stav, jádro je jedno písmeno pevným klíčem** (`cap1`) ✖ v 9 jazycích (I149).
- **Nápis latinkou na f66r z kola (Rosetta)** ✖ v kanonu s jednou lokální chybou písaře: 0 z 5 900 544 konfigurací bez uklouznutého stavu (I164).
- **Šev jen z geometrie kola** (paprsek, sousední položka) ✖ (I167): žádné ze 102 pravidel; pravidla čtvrtiny jen ▽ (kontrola čtvrtinu nenašla).
- **Slabika = slovo** ✖ (C2, I1, C10): po řezu drží jen pořadí (dvojice 1,13 až 1,15krát, slabiky nejméně 1,57krát), velikost slovníku už ne.
- **Přeskládání, svisle, šikmo, trasa přes mřížku 4 × 17** ✖ (A2, E8, E15, F26); přeházení slov v řádku je otevřené (F25).
- **`q` nebo vysoký znak jako skrytá mezera** ✖ (I9, D10, D19).
- **Výplň la/ma, rozvláčná záměna po znacích** ✖ (A10): skoro prázdných znaků 8 %, musela by 40 %.
- **Písmeno → slovo z jedné tabulky** ✖ (C3, H3, F25, F27): častá slova se shlukují 1,33 až 1,35krát (tabulka 0,9 až 1,0); v pořadí řeči bez nul padá; lamač tabulky nezíská nic nad zamíchaný text.
- **Klíč po slovech, běžící, po řádcích** ✖ (F20): žádná perioda 2 až 40.
- **Klíč nebo kotouč po řádcích, stránkách, arších pro koncovky a jádra** ✖ (H17): mění se jen počet čárek `ain`/`aiin`. Nevidí klíč nad celými slovy a kolo po arších. **Kolo po slově / po řádku** ✖ jen při řízení aspoň poloviny slov / prvního slova řádku (`docs/pozorovani/periody_kol.md`).
- **Kolo se skrytou polohou** ✖ (F22); **znaky řady jako písmena s výplní** ✖ (I35); **zprávu nese jeden kus slova** ✖ u rukou 2 a 3 (F24).
- **Šifra v pořadí řeči (M6)** ✖: návaznost 0,07 až 0,94, rukopis 0,005 (C13). **Stav po každém slově** ✖: stopa 0,2 proti 0,03 až 0,08, nebo jádra 9 až 34 % proti 45 až 53 %. **Kotouče po sedmnácti (M7)** ✖: umí 867 slov, rukopis 3 290.
- **Naibbe s Greshkovými tabulkami** ✖ pro ně: šev 0,005 proti 0,245, slov jednou 41 % místo 65 % (`docs/hypotezy_agenti/kralyk.md`).
- **Řídká zpráva ve výplni** ✖ (B9, G9, F19, F13): kód v bitech, proud koncovek (0,03 bitu), slovo jako číslo, vzácná slova.
- **Verš, seznam, tabulka** ✖ (E6, F11, F15); **opisování s obměnou, mřížky** ✖ (F6, F8, D13, F21); **vymyšlená slova** ✖ (C9); **bez samohlásek** (F1, N10); **jazyk s příponami** (F1, N3); **víc zápisů slova** (F12).
- **Popisky jako čísla, názvy, jména věcí** ✖ (I18, I20, P15, P16, I3, I16, E9): názvy v 11 jazycích přečtou 4 až 7 z 380; stejná slova stojí u různých věcí (I28); převodní pravidlo mezi stránkami nenalezeno (I29).
- **Slovo jako index, číslo položky** ✖ (F19, G10, `docs/pozorovani/strom_slovnik.md`); **téma stránky nebo odstavce** ✖ (P39, P14, P43).
- **Nuly poznatelné podle jednoho nebo dvou rysů** ✖ v 1 256 čteních (`null_readings.py`); **písmo s jedním volným druhým tvarem** ✖ (35 z 35 jazyků nejméně 0,05, rukopis 0,001 až 0,002); **šev jako klíč** ✖ (T3).
- **Podvrh pro Rudolfa II.** ✖: pergamen z let 1404 až 1438.

## Co padlo jen slabě

- **Exotický jazyk** ▽ (C14, C16 až C18): nejlepší ze 503 textů projde 9 z 18; šev šesti textů je jiného druhu.
- **Srovnání kazí jen slévání slov (RemoteFox)** ▽ (C12, C13, P46): z 83 slepených textů v rozsahu návaznosti žádný.
- **Slabičné písmo jako zdroj švu** ▽ (C17): šev přestřelí, slovo zkrátí na 1,8 znaku.
- **Hesla ve zkratce** ✖ slabě (oddíl L): skóre dá i šum (18 z 21), v jádrech zůstává pořadí (medián 0,047, rukopis 0,000 až 0,003).
- **První znak popisku je klíč (RemoteFox)** ▽ (I34): běžné slovo zbyde u 7,9 % popisků proti 33,1 % prvních slov řádku.
- **Akrostich** (E16); **bit na slovo ve volných tvarech** (B8, B9); **číslovky slovy**; **slovo jako jméno rostliny** (I17, I19); **text popisuje obrázek** (H5, H6) ▽.
- **Slova jednou jako překlepy** ✖ jen pro rovnoměrné, jinak ▽ (A20). **Otočná mřížka pevné velikosti** ▽ (G1 až G4, E23). **Řada značek jako klíč** ▽ (I31, I32, I36, E18, E22).

## Co zůstává ve hře

- **Postup bez čitelného obsahu** ⊘ a **zápis se stavem** ○: viz níže.
- **Indikátor řádku + krok** ○ (I140, I141, I159): skórem s2 slabé, se skórem s3c běží; první znak řádku nese stav pro zbytek řádku v rukou 1 a 2 slabě. **Otočení podle poslední jednotky předchozího slova na prstencích 1, 3, 4 (prevring)** ○ (I153): kontrola prošla, skóre s3c ho na rukopisu nezměří. **Řídká šifra** (program píše pod 0,4 kusů) a **homofony** ○ (I143): neprohledáno, plant s homofony těsně pod prahem.
- **Stroj z gramatiky lidských operací** ○ (I152, I158, I168): síto strojů v poolu se všemi osami (buňka, automat čtvrtin, písař, značka nastavení) po rukách běží; patro 3 vyřadilo stroje bez `q` na začátku slova a s jiným podílem hapaxů, proto přibyly osy `q` a cizích kusů. Přeživší měření 2 svou ruku nečtou (I184); měření 3 (čtenář s jazykem, abeceda na počet buněk, výstup od vstupní jednotky) běží (I185 až I187).
- **Automat čtvrtin středu** ▽ (I166) a **značka nastavení** ▽ (I165): na pěti stránkách ne nebo nerozlišitelné; zůstávají osami síta.
- **[RemoteFoxova teorie kola](remotefox_teorie.md)** ○: jako celek neměřeno; první test, který postup 26. 10. vidí, je vlna 1 (čtení zpět na f66r, tři nuly, plant). Dosavadní „ne“ (vrstvy zvlášť I36, F27, F29, A24 a další) zkoušela jiný tvar, nebo byla k nastavení po stránkách slepá (stavová fakta přes knihu). Předtesty: znak před řádkem: nerozlišitelné za švem, s náznakem u první jednotky 2. slova (+3,2 sd); popisky od čáry začátku nepodporuje, slabé (I210).
- **Přeházení slov v řádku, střed kola jako návod k přeskládání** ○ (F25, F28): u ruky 3 se pořadí od přeházeného neliší víc, než test rozliší.
- **Písmeno nebo malá jednotka na slovo, zbytek volí písař** ○ (F24, F25, F27, F28): sedí na oblibu archu; proti kapacita a to, že části slova pořadí nenesou. Zbývá tabulka s víc než polovinou nul, měněná po arších.
- **Řídká šifra s pevným odstupem (kralyk)** ○ zúženo: zbývá přeskok podle celého slova, stálý přeskok.
- **Písmo se třemi a více tvary na písmeno** ○; **mřížka měněná po arších, kolo jen po arších** ○ (E24, E25): test nemá sílu; **pevný předpis u ruky 2** ○ slabé (F18, P41); **slabá zpráva v malé části slov** ○.
- **Latinka na řadě sedmnácti** ○ (RemoteFox, 13. a 26. 10. 2026; jako celek neměřeno, první test je vlna 1; krok +1 po řadě I146 a nápis na f66r I164 zkoušely jiný tvar): písmeno na řadě (vstup, nikdy výstup) → protiznak na druhé abecedě → celá položka, půlka (nit, pravítko) nebo znak prstence 1 nebo 3 podle pravidla (graf postav); nastavení ze znaků před řádky, jiné na každé stránce; během řádku nejvýš čtvrt otočky. Šev po `-o` jde na tři místa řady hned za `o` (3,91 / 3,39 / 5,60krát, 460 dvojic); `-y` → `qo` a `-s`, `-r` → `a` řada nevysvětlí. [Stránka teorie](remotefox_teorie.md#latinka-na-rade-postup-sifrovani).

### Postup bez čitelného obsahu

⊘ Mimo axiom (text nese obsah, kolo není generátor), nepracuje se s tím. Hypotéza: text vzniká postupem (zásoba jader, koncovek, pravidla polohy, obliba po arších), ne zápisem řeči. Změřeno:

- [Návod pro písaře](docs/gramatika/navod_pisare.md) splní 19 až 21 z 21 faktů, ale skóre je z větší části kruh (N16); osm z devíti čtenářů ho rozezná.
- Lokalita slov (P43): vlastní opakované slovo 0,31 až 0,37 proti 0,01 až 0,07, vázaná 1,5krát proti 1,08 až 1,15.
- Škála strojů: návod 25 až 30 měr z 36, jiná část rukopisu 21 až 28, nejlepší šifry 16 až 20. Z měr odlišujících od nesmyslu návod 69 %, žádný jiný stroj víc než třetinu ([zápis](archiv/EXPERIMENTY_do_2026-10-29.md#ktere-stroje-jsou-rukopisu-blizko-kdyz-se-pocitaji-jen-miry-ktere-ho-odlisi-od-nesmyslu)).

### Zápis se stavem

○ Stejná věc vychází podle místa jinak (55 z 85 popiskových slov u více druhů věcí, I28); sedí tabulky po arších nebo otočné kruhy. Popisky samy stav nedokazují: rukopis je nejblíž stroji bez stavu, stav po stránce a volba po výskytu vyvráceny, stav nulovaný na řádku vyvrátit nemůžou (I161).
![f57v: soustředné kruhy se znaky a čtyřmi postavami uprostřed](images/cisla/f57v_kruhy.jpg)

Stroje (`docs/hypotezy_agenti/mechanismus.md`; 74, žádný nevyrobí rukopis celý):

- **Úsporné šifry** (`scripts/archive/cipher_family.py`): v pořadí řeči návaznost 0,07 až 0,64 bitu; stav po slově nechá stopu nebo srovná jádra. Rukopis má nerovná jádra a žádné pořadí zároveň.
- **Dva kotouče po sedmnácti (M7)**: návaznost 0,003, jádra 51 %, ale slov jednou 2 % proti 65 %. Slovník by dalo slovo textu jako jednotka (3 425 slov, 57 %); W1 až W8 padají na délce slova nebo jádrech (23 %).
- **Podíl slov jednou** (A45): nevylučuje stroj skládající slova z dílů, proti celým slovům platí.
- **Samosrovnávací šifra**: šev vznikne sám (0,34 až 0,36 bitu), pořadí řeči zůstává (1,19 bitu). **S1 až S8** ○: S1 šev nesplní (0,105 proti 0,24 až 0,26).

## Úvahy mimo měření

- **Cena:** pergamen, měsíce práce více lidí; tlačí k tomu, že kniha něco nese.
- **Obsah podle kreseb:** lékařská příručka, neměřeno; text jde za archem (I30).
- **Kapacita:** slovo ≈ slovo 35 tisíc slov; část slova s výplní pár desítek stran.
- **Z hlavy:** mechanismus brkem z hlavy, naučitelný pěti lidem.
- **Kdo to psal:** [pět písařů](PISARI.md), chyb skoro není (`q` jinde než na začátku 0,6 %, [jistý zásah](docs/pozorovani/opravy.md) 3 z 38 tisíc slov).

## Co by rozhodlo

Záchytný bod zvenku: [rostlina nakreslená dvakrát](docs/reserse/pharma_herbal_matches.md) a slovo u obou, nebo [písařské opravy](docs/pozorovani/opravy.md). Kroky v `TODO.md`.

## Příloha: přehled hypotéz se stavem

Přehled je v oddílech výše: ✖ v Co to není, ▽ v Co padlo jen slabě, ○ a ▲ v Co zůstává ve hře. Počty „N měr z 36“ se čtou s výhradou A46: text z řetězu znaků rukopisu má sám 17 až 23, škála měří z velké části tvar slova ([které míry platí](docs/distributed/korpusy/miry.md#ktere-miry-plati-ve-ktere-podobe)). Plná tabulka: [archiv](docs/archiv/HYPOTEZY_2026-10-13.md#priloha-prehled-hypotez-se-stavem).

## Pravidla práce s hypotézami

- Nová míra hned přes všechny texty v `data/period`.
- Před „vyloučeno“ zasadit signál do dat a ověřit, že ho test najde, v realistické síle a s chybami.
- Generátor laděný proti faktům se hodnotí na rysech, podle kterých laděn nebyl.
- Souhrn po delší práci jde před čtením do nezávislé recenze; opravy taky.
