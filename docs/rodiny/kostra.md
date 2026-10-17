# Kostra kola se stavem

## Myšlenka

Jeden postup (program kola + klíč) pro celou knihu; mění se jen nastavení otočných dílů kola. Stroj se skládá z „kostry“ odečtené z kola f57v: co je vstupní kruh, kde se kolo otáčí, co se z položky opisuje, kdy a o kolik se kolo otočí, jak působí šev z prstenců 1 a 3. Každá z těch voleb je parametr, žádná se nevybírá od stolu; vylučuje jen měření s prošlou kontrolou. Hypotézy (pořadí běhů) jsou RemoteFoxovy.

## Jak

Prostor: vstupní kruh 2 (řada sedmnácti) nebo 4; řez 2/3 nebo 3/4; opis z kruhu 3 nebo 4 (celá položka, první nebo poslední 1 až 3 znaky, půlka, značka, kus sousedního prstence) nebo jen značky z kruhu 2 nebo 4; co písař vezme, když pod místem nic není (nic, nejbližší, další položku); čtení přes řez (pod úhlem, nebo kruh 3 nad položkou kruhu 4); otočení po řádku, po slově knihy nebo po písmenu, o každý krok vstupního kruhu; 13 podob švu (žádný, dopředu nebo dozadu, přepsat nebo předsadit, vždy / 80 % / 60 %); písmeno smí nebo nesmí psát nic; `p`/`f` a `r`/`s` sloučené nebo ne. Celkem 384 zařízení.

Patra jdou od nejlevnějšího:

| patro | co se ptá | stav |
|---|---|---|
| 0 | tabulka švu proti celým rodinám, bez klíče | hotovo |
| 1 | otisky mechanismu (šev, drift po řádku) jako rukopis, bez klíče | počítá se: 1 683 ze 3 841 kusů |
| 2 | rukopis rozvinutý na místa kola, lépe než na zamíchaném kole | počítá se: 324 z 1 041 kusů bez prázdného písmene; varianta s jedním prázdným písmenem se zakládá (patro 1 nechává stát hlavně ji) |
| 3 | latinka na řadě sedmnácti po abecedě, bez hledání klíče | čeká na patro 2 |
| 4 | nápis latinkou na f66r | 300 čtení a čtení písmeno po písmenu hotovo; substituční tabulka z prstenců 1 a 3 čeká na řadu |
| 5 | klíč žíhaný pod detektorem jazyka | nepouštěno: kontrola neprošla (zasazený klíč nenajde), hledání klíče nad položkami kola chybí |

## Kontrola

- Patro 0: kontrola s jednotkou slovo prošla ve 115 ze 120 rodin; s jednotkou písmeno je slepá (119 ze 120 neprošlo).
- Patro 4, 300 čtení: zasazený nápis nalezen ve 14 011 ze 14 011 případů, 0 minuto (v 1 004 větvích zasadit nešlo).
- Patro 4, čtení písmeno po písmenu: nalezen 55 916×, 0 minuto (3 988 větví bez zasazení); kontrolní úloha 39 z 39.

## Co vyšlo

- **Patro 0, tabulka švu: celé slovo otevřeného textu jako jednotka na slovo knihy je odříznuté.** 30 výpisů (podoba A a B, 10 jazyků), 4 způsoby, jak se nastavení mění (text, stránka, řádek, místo na řádku): všech 120 rodin odříznuto aspoň v jednom z pěti rozdělení korpusu, 81 ve všech pěti. Písmeno nebo skupina 2 až 3 písmen na slovo: odříznuté 0 ze 120, ale kontrola je slepá, tedy bez verdiktu.
- **Patro 4, nápis na f66r: 0 z 2 950 272 konfigurací** nesloží nápis z žádného ze 300 čtení latinky, pro `ykeeschem` ani `ykeischem`; žádné hledání nezůstalo nedokončené. Čtení písmeno po písmenu (RemoteFox: `[uacdj][ea][nu] m[uv][os] [gca][lI][ea][fp]`, 1 920 čtení v 41 vzorech rovnosti; nula jako zkratka za 1 až 3 neznámá písmena, 2 880 čtení v 123 vzorech), po slovech i slitě: **0 z 11 801 088 konfigurací**, 0 nedokončených. Rozepsané na [stránce šifry](../../remotefox/remotefox_sifra_zjisteni.md#napis-latinkou-na-f66r-se-stavovym-kolem-16-a-17-10).

## Co z toho plyne pro stroj

Slovo knihy nenese celé slovo otevřeného textu (šev to nepustí). Latinka pod šipkou na f66r není přepis nápisu nad ní pod žádnou variantou kostry s klíčem písmeno → jedna položka, pro 300 čtení ani pro čtení písmeno po písmenu (i s nulou jako zkratkou). Varianta se substituční tabulkou párů z prstenců 1 a 3 se počítá.

## Meze

- Patro 0 nerozhodne jednotku písmeno, dokud kontrola nevidí.
- Patro 4: klíč písmeno → jedna položka; homofony, dvě cesty po kole a jiné jednotky nejsou v testu; nápis může být něco jiného než přepis. Kombinaci `uen mue clef`, kruh 2, řez 2/3, bez švu rozhodne Rosetta ([Stateful Wheel](stateful_wheel.md)).

## Soubory a kódy

- Scripty: `scripts/kostra.py` (kostra), `scripts/seam_constraints.py` (patro 0), `scripts/kostra_fingerprints.py`, `scripts/kostra_unwind.py`, `scripts/kostra_alphabet.py`, `scripts/kostra_inscription.py`, `scripts/kostra_inscription_variants.py`, `scripts/kostra_anneal.py` (patra 1 až 5), `scripts/kostra_inscription_report.py` (součet).
- Výpisy: `data/lamac_seamc_*_run.txt` (patro 0), `data/kostra_inscription_run.txt` (kontrola patra 4), `data/kostra_inscription_report_run.txt` (součet), `data/kostra_inscription_variants_run.txt` (kontrola čtení písmeno po písmenu), `data/kostra_inscription_variants_report_run.txt` (jejich součet).
- FAKTA: I130, I131 v [tabulkách měření](../FAKTA.md).
