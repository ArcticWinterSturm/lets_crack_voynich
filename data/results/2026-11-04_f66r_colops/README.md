# 2026-11-04 f66r_colops

```toml
jmeno = "f66r_colops"
datum = 2026-11-04
co = "Je sloupec znaků f66r posloupnost operací kola (hypotézy agentky H3/H4: `o` = návrat na nakreslenou polohu, jiný znak = pevný krok zobáčku)? Řádky f66r jako oddíly rovnáku krátkých programů, míra bez pravidla nad nastaveními, která čtení zvolí."
otazka = "Mají řádky se stejným znakem sloupce stejný posun nastavení od předchozího řádku a řádky s `o` stejné nastavení, víc než se znaky rozdanými mezi řádky?"
mira = "Řádky f66r (jeho čtení z papíru) jako oddíly rovnáku (`straighten`): nastavení po řádku, klíč společný stránce. rel = dvojice řádků se stejným znakem (ne `o`) a stejným posunem zobáčku od předchozího řádku (mod 68; přes prázdný řádek `o` ani mezi různými řezy a zobáčky se nepočítá); o = dvojice řádků se znakem `o` (2, 7, 29) se stejným nastavením; verdikt rel+o; vedle abs = stejný znak a stejné místo řady mod 17."
nula = "Znaky sloupce rozdané mezi 32 řádků textu (prázdné řádky `o` drží místo), 2 000 rozdání, stejná zvolená nastavení; rukopis: podíl programů s p <= 0,05 proti 5 % (binomické z)."
kontrola = "box.control, registrace před měřením: plant z latiny psaný programem po řádcích f66r s nastavením řízeným sloupcem (`o` = start, prázdný řádek `o` taky, jiný znak pevný krok; prohledávání s návratem, každý řádek ztratí nejvýš 0,2 písmen; jen rodina nastavení, kde se tabulky mezi místy liší) proti plantu s náhodným nastavením na řádek; plant p <= 0,05 v >= 90 %, negativní v <= 10 %; programy q1+below+bench2+unit a q1+below+bench2+item, dva losy."
skript = "scripts/analysis/f66r/colops.py"
commit = "5859902f"
verdikt = "slabé (kontrola prošla; f66r nic nad náhodu, programy stránku nečtou)"
vysledek = "Kontrola prošla: plant 4 ze 4 (p 0,0005 až 0,011, medián rel+o 3,5 proti nule 0,20, zpět 17 až 26 z 32 nastavení), negativní 0 ze 4 (p 0,24 až 1,0). f66r, 121 programů (díly 0 a 13 z 26 seznamu 1 563, rychlý rovnák): rel+o p <= 0,05 u 4 (čekáno ~6), p <= 0,01 u 3, a ty tři jsou jedno čtení pod třemi jmény (find4, 0,19 slov); plným rovnákem pod jinými losy stejné V a jiná nastavení (abs p 0,28, rel+o 0,21): remíza. Medián přečtených slov 0,18, nejvýš 0,59."
fakta = ["I277"]
soubory = ["colops_control_run.txt", "colops_control_failed_run.txt", "colops_page_part00_run.txt", "colops_page_part13_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 4. 11. 2026)"
```

**Co se dělalo.** Zápis `docs/pozorovani/kolo_pouziti_2026-11-04.md`, oddíl 5: dvě `o` ve sloupci f66r stojí u řádků bez textu, takže aspoň ty jsou pokyny, ne nastavení řádku; trojice znaků končí švem řady (`o`, 172). Model bez pravidla: stejný znak = stejný krok, `o` = tatáž poloha. Řádky jako oddíly mění čtení jen v tom, že se nastavení volí po řádku, ne po odstavci.

**Kontrola** (`colops_control_run.txt`, registrace `4a4d259b…`, commit `5859902f`): plant řízený sloupcem 4 ze 4, negativní 0 ze 4, prošla. Celkový verdikt výpisu „undecided“ je jen tím, že kontrolní běh nemá řádek rukopisu. První registrovaný pokus (`colops_control_failed_run.txt`, `5364e91d`) spadl: plant chtěl pro každý znak jiný krok a takovou posloupnost nenašel; teď smějí znaky krok sdílet a hledá se s návratem. Starší neregistrovaná verze dala s řezem `unit` p 0,0005 dvakrát (32 a 29 z 32 nastavení zpět), náhodný plant 0 z 6.

**f66r** (`colops_page_part00_run.txt`, `colops_page_part13_run.txt`, commit `5364e91d`, logika míry a čtení beze změny proti `5859902f`): seznam = programy do dvou kroků přes jiný prstenec, jeden kvadrant, výstup položka, znak, `unit`, `before`, `after`, `unitbefore`, `unitafter`, jejichž kniha se mezi nastaveními liší (1 563); vzorek dílů 0 a 13 z 26 (121 programů), rychlý rovnák (`QUICK`). Řádek `R` = program, V, přečtená slova, rel+o, nula, p, abs, nastavení po řádku.

**Výsledek:** Míra pozná sloupec, když ho text nese, ale na f66r ve vzorku 121 programů nic nad náhodu (4 s p <= 0,05, čekáno ~6); jediný kandidát (čtyři řádky se znakem `d` na jednom nastavení) je remíza rovnáku na řádcích, které čtou 1 až 4 slova. Slabé.

**Meze:** programy čtou f66r z 18 % slov (medián), takže nastavení řádku je často remíza; řádky pod 3 přečtenými slovy by měly být neurčené (dělá to test A, I275, `--min-words 3`). Jen programy do dvou kroků, jeden otočný disk, vzorek 121 z 1 563, rychlý rovnák. Model operací je posun (relativní); RemoteFoxovo „opisuju kam míří zobáček“ je absolutní míření, které měří vedlejší abs (p <= 0,05 u 8 ze 121). H2 (sloupec natáčí prstenec 1 proti řadě) na dvou natočeních pokrytím: nic (zápis, oddíl 6).

**Soubory:** `colops_control_run.txt`, `colops_control_failed_run.txt`, `colops_page_part00_run.txt`, `colops_page_part13_run.txt`; skript `scripts/analysis/f66r/colops.py`, test `tests/test_f66r_colops.py`.
