# Kostra kola se stavem

## Myšlenka

Jeden postup (program kola + klíč) pro celou knihu; mění se jen nastavení otočných dílů kola. Stroj se skládá z „kostry“ odečtené z kola f57v: co je vstupní kruh, kde se kolo otáčí, co se z položky opisuje, kdy a o kolik se kolo otočí, jak působí šev z prstenců 1 a 3. Každá z těch voleb je parametr, žádná se nevybírá od stolu; vylučuje jen měření s prošlou kontrolou. Hypotézy (pořadí běhů) jsou RemoteFoxovy.

## Jak

Prostor: vstupní kruh 2 (řada sedmnácti) nebo 4; řez 2/3 nebo 3/4; opis z kruhu 3 nebo 4 (celá položka, první nebo poslední 1 až 3 znaky, půlka, značka, kus sousedního prstence) nebo jen značky z kruhu 2 nebo 4; co písař vezme, když pod místem nic není (nic, nejbližší, další položku); čtení přes řez (pod úhlem, nebo kruh 3 nad položkou kruhu 4); otočení po řádku, po slově knihy nebo po písmenu, o každý krok vstupního kruhu; 13 podob švu (žádný, dopředu nebo dozadu, přepsat nebo předsadit, vždy / 80 % / 60 %); písmeno smí nebo nesmí psát nic (prázdné písmeno); `p`/`f` a `r`/`s` sloučené nebo ne. Celkem 384 zařízení.

Patra jdou od nejlevnějšího; každé má vlastní kontrolu, zasazený text zašifrovaný týmž zařízením:

| patro | co se ptá | kontrola | stav |
|---|---|---|---|
| 0 | tabulka švu proti celým rodinám, bez klíče | slovo 115 ze 120 rodin, písmeno slepá | hotovo |
| 1 | otisky mechanismu (šev, drift po řádku) jako rukopis, bez klíče | prošla, rozlišovací síla malá | běží (2 579 z 3 841 úloh) |
| 2 | rukopis rozvinutý na místa kola lépe než na zamíchaném kole | míra v1 slepá, míra v2 prošla, i v režimu rukopisu (11 z 12) | neměřitelné: pokrytí rukopisu nejvýš 0,479 (24 spojených zařízení 0,008 až 0,477); zastaveno do dopředné brány |
| 3 | latinka na řadě sedmnácti po abecedě, bez hledání klíče | prošla zčásti (7 a 8 ze 13 větví); latinka bez samohlásek s tichou sadou 12 ze 13 | mírou v2 zastaveno do dopředné brány |
| 4 | nápis latinkou na f66r | prošla | 300 čtení a čtení písmeno po písmenu hotovo (ne); substituční tabulka čeká |
| 5 | klíč žíhaný pod detektorem jazyka | neprošla (0 a 6 ze 13 větví) | nepouštěno |

## Kontrola

- **Patro 0**: s jednotkou slovo prošla ve 115 ze 120 rodin; s jednotkou písmeno je slepá (119 ze 120 neprošlo).
- **Patro 1** (zařízení opis celé položky z kruhu 4, s prázdným písmenem): prošla ve všech 39 větvích otočení a švu, ale správný krok kola odliší jen od jednoho z devíti jiných (síla 11 %, v jedné větvi 22 %).
- **Patro 2, míra v1**: s prázdným písmenem prošla v 1 ze 13 podob švu, s „nejbližší položkou“ ve 13 ze 13. Míra v1 je ale u části zařízení slepá: zarovnání stránek ztratí pravé nastavení (u zařízení jen se značkami sedí na společném posunu jen 15 z 20 stránek, pokrytí klesne z 1,00 na 0,81) a rovné dělení písmene mezi 2,3 až 2,9 kandidátních položek přidá 1 až 1,5 bitu, takže každé kolo skončí u stropu log₂(položky).
- **Patro 2, míra v2** (17. 10.): stránky se zarovnají na nastavení, které rozvine nejvíc jejich slov, a rozdělení položek se odhadne věrohodností (EM). Zasazený text vyjde pod všemi 19 nulami ve všech 32 změřených větvích čtyř zařízení, pokrytí 1,00; například bez švu, otočení po slově: opis celé položky z kruhu 3 4,12 bitu na písmeno proti nulám 4,73 až 4,82, první znak z kruhu 3 2,85 proti 3,27 až 3,52, průmět nad z kruhu 4 4,14 proti 5,82 až 6,04, jen značky (kruh 4, řez 3/4) 3,14 proti 4,05 až 4,12. Krok kola určí v části větví jen zčásti (síla 25 až 100 %).
- **Patro 2, míra v2 v režimu rukopisu**: zasazený text, ve kterém je část slov nahrazená slovy rukopisu, která pravé kolo nerozvine, tak aby se rozvinul ve stejném podílu jako rukopis (20 až 37 %): prošla v 11 z 12 větví (otočení po slově a po řádku na všech čtyřech zařízeních; po písmenu neprošla u průmětu nad z kruhu 4, a krok kola tam neurčí). Odstup od nejbližší nuly po slově a po řádku 0,10 až 0,21 bitu. Zařízení bez stavu (kolo je otočením nemění) míra v2 neměří: jejich nuly jsou jen přeznačené pravé kolo.
- **Patro 2, spojené kusy**: kontroly 13 ze 13 švů, nejmenší odstup 1,537 bitu, síla 1,00 (u `k4c23copy3proj_abovernearest`, skupina 2 až 4, podoba B); přes všech 24 spojených zařízení 123 ze 123, síla 1,00. Všechny s pokrytím 1,000, protože zasazený text šifruje samo zařízení; o rukopisu s pokrytím nejvýš 0,477 to nic neříká.
- **Patro 3**: s prázdným písmenem neprošla (0 ze 13, písmen správně 7 až 8 %). Bez prázdného písmene: s „nejbližší položkou“ 8 ze 13 (písmen správně 30 až 52 %), s „další položkou“ 7 ze 13 (34 až 61 %).
- **Patro 3, tichá písmena** (písař samohlásky vůbec nepíše; detektor s tichou sadou `--silent vowels`, učený na stejně upravených textech): zasazená latinka bez samohlásek prošla ve 12 ze 13 švů (písmen správně 31 až 57 %); bez sady tentýž text 0 ze 4 (2 až 13 %). Kalibrace: detektor bez sady drží latinu jako jazyk, i když samohlásky vypadávají jen občas (odstup od nul +1,16 při 0,1, +0,69 při 0,6, +0,29 bez všech); tiché písmeno tedy potřebuje vlastní sadu jen tam, kde chybí úplně ([I132](../EXPERIMENTY.md#ticha-pismena-pro-patro-3-kostry-latinka-bez-samohlasek-i132)).
- **Patro 4, 300 čtení**: zasazený nápis nalezen ve 14 011 ze 14 011 případů, 0 minuto (v 1 004 větvích zasadit nešlo).
- **Patro 4, čtení písmeno po písmenu**: nalezen 55 916×, 0 minuto (3 988 větví bez zasazení); kontrola 39 z 39.
- **Patro 4, substituční tabulka** (12 párů z prstenců 1 a 3: `a-r d-l d-o f-o f-y k-o l-m l-o o-v r-v s-v s-y`): zasazený nápis nalezen 39×, 0 minuto.
- **Patro 5**: s prázdným písmenem neprošla v žádné ze 13 větví; s „nejbližší položkou“ v 6 ze 13. Žíhání končí na 3,60 až 3,92 bitu, otevřený text má 3,10 až 3,34.

## Co vyšlo

- **Patro 0, tabulka švu: celé slovo otevřeného textu jako jednotka na slovo knihy je odříznuté.** 30 výpisů (podoba A a B, 10 jazyků), 4 způsoby, jak se nastavení mění (text, stránka, řádek, místo na řádku): všech 120 rodin odříznuto aspoň v jednom z pěti rozdělení korpusu, 81 ve všech pěti. Písmeno nebo skupina 2 až 3 písmen na slovo: odříznuté 0 ze 120, ale kontrola je slepá, tedy bez verdiktu.
- **Patro 2, míra v2, vzorek: nic.** Rukopis (40 stran, otočení po slově, bez švu), 3 až 4 kroky kola na každém ze čtyř zařízení. Jednotlivě vystoupí první znak z kruhu 3 s kroky 21 a 43 (0 z 19 nul níž), ale max-statistika přes změřené kroky to smaže: nejlepší krok rukopisu je 17 (5,167 bitu) a jedna nula má 5,145, p ≈ 0,10 na zařízení; přes čtyři zařízení je takové p u nejlepšího čekané. Ostatní zařízení p 0,35 až 1,00. Rukopis se ale rozvine jen z 20 až 37 % slov a u opisu z kruhu 3 rozvinou nuly stejný podíl jako pravé kolo, takže bity jsou hlavně pokuta za nerozvinutá slova. Výsledek: [souhrn](../../data/kostra_p2v2/summary.md).
- **Patro 2, míra v2, plný přepočet s dosahem nearest (otočení po slově, bez prázdných písmen, jen zařízení se stavem): neměřitelné.** Míra dává nerozsekanému slovu pevnou pokutu a zařízení rozsekají málo slov rukopisu: ze 797 zařízení 626 bez měřitelné větve, 62 s nejlepším pokrytím pod 0,05, 63 v 0,05 až 0,15, 31 v 0,15 až 0,30, 15 v 0,30 až 0,50, žádné výš (`data/kostra_p2v2_coverage_run.txt`); bity jsou tedy z většiny konstanta stejná na pravém i zamíchaném kole. Čísla níže proto nejsou verdikt. Z 358 hotových ze 370 shardů nenechá stát žádnou konfiguraci ([I134](../EXPERIMENTY.md#patro-2-kostry-s-dosahem-nearest-nenecha-stat-nic-i134)). Po patře 1 s dosahem „další položka“ a čtením přes kruh 4 stojí v 575 z 1 090 shardů 124 991 konfigurací (8 487 „blízko“); patro 3 nad nimi by stálo kolem 35 800 jádro-hodin na sadu, proto napřed patro 2; „blízko“ (547 shardů, 9 626 konfigurací, kolem 800 jádro-hodin na všech shardech) i „daleko“ (6 757 kusů, 123 112 konfigurací, kolem 10 000 jádro-hodin) jsou zastavené. První zařízení spojené ze všech kusů, `k4c23copy3proj_abovernearest`, skupina 2 až 4, podoba B: 336 kusů, 6 032 konfigurací, 58 kroků, nic nechybí ani není dvakrát. Max-statistika bez kroku 0: nejlepší konfigurace rukopisu 4,985 bitu na písmeno, nejlepší nuly 4,904 až 5,021, 11 z 19 nul ≤ rukopis, p 0,60, odstup −0,081; s krokem 0 p 0,55; pokrytí nejvýš 0,173. Jednotlivě pod všemi svými nulami 30 z 6 032 konfigurací, náhodou se čeká kolem 302 ([I133](../EXPERIMENTY.md#patro-2-kostry-zarizeni-spojene-z-kusu-i133)). K 19. 10. je spojených 24 dělených zařízení (2 465 kusů, 44 192 konfigurací), všechna **neměřitelná** (pokrytí 0,008 až 0,477). Patro 2 a patro 3 mírou v2 jsou zastavené do dopředné brány (`scripts/kostra_gate.py`: pokrytí proti prahu z kontroly s 5 % šumu, tvar v 36 měrách), ta běží.
- **Patro 4, nápis na f66r: 0 z 2 950 272 konfigurací** nesloží nápis z žádného ze 300 čtení latinky, pro `ykeeschem` ani `ykeischem`; žádné hledání nezůstalo nedokončené. Čtení písmeno po písmenu (RemoteFox: `[uacdj][ea][nu] m[uv][os] [gca][lI][ea][fp]`, 1 920 čtení v 41 vzorech rovnosti; nula jako zkratka za 1 až 3 neznámá písmena, 2 880 čtení v 123 vzorech), po slovech i slitě, na všech 384 zařízeních: **0 z 11 801 088 konfigurací**, 0 nedokončených. Rozepsané na [stránce šifry](../../remotefox/remotefox_sifra_zjisteni.md#napis-latinkou-na-f66r-se-stavovym-kolem-16-az-18-10).

Verdikt: **ne** pro slovo jako jednotku (patro 0) a pro nápis latinkou na f66r s klíčem písmeno → jedna položka (patro 4); patro 2 mírou v2 **neměřitelné** (pokrytí ≤ 0,479, 24 spojených zařízení ≤ 0,477), patro 2 i patro 3 mírou v2 **zastavené do dopředné brány**; patro 1 zatím bez souhrnu; patro 5 bez prošlé kontroly.

## Co z toho plyne pro stroj

Slovo knihy nenese celé slovo otevřeného textu (šev to nepustí). Latinka pod šipkou na f66r není přepis nápisu nad ní pod žádnou variantou kostry s klíčem písmeno → jedna položka, pro 300 čtení ani pro čtení písmeno po písmenu (i s nulou jako zkratkou). Varianta se substituční tabulkou párů z prstenců 1 a 3 se počítá. Rozvinutí rukopisu na místa kola (patro 2) mírou v2 o rukopisu nerozhoduje: zařízení rozsekají nejvýš 0,479 jeho slov a zbytek bitů je pevná pokuta.

## Meze

- Patro 0 nerozhodne jednotku písmeno, dokud kontrola nevidí.
- Patro 1: rozlišovací síla kontroly 11 až 22 %.
- Patro 2: míra v2 dává nerozsekanému slovu pevnou pokutu, pokrytí rukopisu je nejvýš 0,479 (u 626 ze 797 zařízení žádná měřitelná větev) a kontrola zasazeným textem má pokrytí 1,000, takže to nevidí; 12 shardů s dosahem nearest nedoběhlo; zařízení bez stavu patro 2 neměří; plný přepočet jen otočení po slově a bez prázdných písmen (e1 a otočení po řádku a písmenu nepočítány); v režimu rukopisu kontrola po písmenu u průmětu z kruhu 4 neprošla. 19 nul, nejmenší možné p 0,05.
- Patro 3 a 5: kontrola prošla jen zčásti nebo vůbec; zařízení s prázdným písmenem je pro ně slepé. Kontrola tichých písmen jen na jednom zařízení a v latině, jiné tiché sady než samohlásky neměřeny.
- Patro 4: klíč písmeno → jedna položka; homofony, dvě cesty po kole a jiné jednotky nejsou v testu; nápis může být něco jiného než přepis.

## Soubory a kódy

- Scripty: `scripts/kostra.py` (kostra), `scripts/seam_constraints.py` (patro 0), `scripts/kostra_fingerprints.py` (1), `scripts/kostra_unwind.py` (2, `--measure v2`), `scripts/kostra_p2v2_join.py` (2, spojení kusů), `scripts/kostra_alphabet.py` (3, `--silent`), `scripts/silent_vowels_calibration.py` (3, kalibrace), `scripts/kostra_inscription.py`, `scripts/kostra_inscription_variants.py` (4), `scripts/kostra_anneal.py` (5), `scripts/kostra_inscription_report.py` (součet patra 4).
- Výpisy: `data/kostra_run.txt` (kostra), `data/lamac_seamc_*_run.txt` (patro 0), `data/kostra_fingerprints_run.txt` (kontrola 1), `data/kostra_unwind_run.txt`, `data/kostra_unwind_run_nearest.txt` (kontrola 2, míra v1), `data/kostra_p2v2/summary.md` (2, míra v2, vzorek a kontroly), `data/kostra_p2v2_join_run.txt`, `data/kostra_p2v2_join_*_run.txt` (2, spojené kusy, `scripts/kostra_p2v2_join.py`), `data/kostra_alphabet_run*.txt` (kontrola 3), `data/kostra_alphabet_silent_*_run.txt`, `data/silent_vowels_calibration_run.txt` (3, tichá písmena), `data/kostra_p3v2/estimate_cost_run.txt` (co patro 2 nechá stát), `data/kostra_inscription_run.txt`, `data/kostra_inscription_report_run.txt`, `data/kostra_inscription_variants_run.txt`, `data/kostra_inscription_variants_report_run.txt`, `data/kostra_inscription_subst_run.txt` (4), `data/kostra_anneal_run*.txt` (kontrola 5).
- FAKTA: I130 až I134 v [tabulkách měření](../FAKTA.md).
- Zápisy: [nápis, 300 čtení](../EXPERIMENTY.md#napis-latinkou-na-f66r-kostrou-kola-se-stavem-i130), [nápis, čtení písmeno po písmenu](../EXPERIMENTY.md#napis-latinkou-na-f66r-kostrou-kola-cteni-pismeno-po-pismenu-i131), [tichá písmena](../EXPERIMENTY.md#ticha-pismena-pro-patro-3-kostry-latinka-bez-samohlasek-i132), [spojené zařízení](../EXPERIMENTY.md#patro-2-kostry-zarizeni-spojene-z-kusu-i133), [patro 2 nearest](../EXPERIMENTY.md#patro-2-kostry-s-dosahem-nearest-nenecha-stat-nic-i134).

Stav: **běží** (od 16. 10.; k 19. 10.: patro 1 se počítá, patro 2 a patro 3 mírou v2 zastavené do dopředné brány, ta běží; substituční tabulka patra 4 čeká).
