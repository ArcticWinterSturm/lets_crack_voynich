# 2026-11-05 h2_tworot

```toml
jmeno = "h2_tworot"
datum = 2026-11-05
co = "H2 agentky (zápis kolo_pouziti_2026-11-04, oddíl 2): sloupec f66r natáčí prstenec 1 proti řadě; bloky se slovem, které stojí v prstenci 1 (`saly`: ř. 12, 13; `saiin`: ř. 25, 26), popisují nakreslenou polohu. Čtení f66r zpět po řádcích pod dvěma natočeními `1|2|34q` (pár 1 = prstenec 1 proti řadě jen jak nakresleno nebo ± čtvrtina)."
otazka = "Volí čtení f66r na řádcích bloků `saly` a `saiin` pár 1 jak nakresleno častěji než na jiných řádcích?"
mira = "Řádky f66r (jeho čtení z papíru) jako oddíly rovnáku (rychlý), nastavení po řádku, klíč pro stránku; řádky pod 3 přečtenými slovy neurčené. h2 = kolik ze čtyř řádků H2 zvolí pár 1 jak nakresleno; vedle colops.statistic nad hodnotou páru 1 (abs, rel+o)."
nula = "h2: čtyři určené řádky losované náhodně (5 000); abs, rel+o: sloupec rozdaný mezi řádky (2 000). Volnost: týž program na slovech rozdaných mezi řádky a na jednotkách rozdaných mezi slova (h2_null53)."
kontrola = "Plant z latiny psaný nejlepším programem po řádcích s párem 1 jak nakresleno na řádcích H2 a čtvrtinou jinde, proti páru 1 losovanému na řádek, 2 losy. Bez registrace (sonda zápisu)."
skript = "scripts/analysis/f66r/h2_tworot.py"
commit = "0fc39d33"
verdikt = "nic (kontrola prošla); slabé, čtení f66r stojí na volnosti"
vysledek = "Kontrola: plant H2 4 ze 4, p 0,0002 u obou losů, pár 1 zpět 32 z 32; losovaný pár 1 h2 3/4 a 1/4 (p 0,25 a 0,70). f66r, 24 programů s nejvyšším pokrytím ze všech, jejichž kniha závisí na páru 1: nejlepší `q1+find4+thread1+unit^1.2.34q` h2 2/4 (p 0,046), čtyři programy `q1+opposite…sign` 2/2 (p 0,107, jedno čtení), zbytek nic; jedno p ≈ 0,05 ze 24 je náhodou čekané. Čtení f66r 0,29 až 0,55 slov. Nula se stejnou volností u `q3+find4+thread1+sign`: f66r 0,526, slova rozdaná mezi řádky 0,467 až 0,474, jednotky rozdané mezi slova 0,523 až 0,551; jedno natočení 0,429 / 0,411 až 0,463 / 0,488 až 0,505."
fakta = []
soubory = ["h2_tworot_run.txt", "h2_null53_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 5. 11. 2026)"
```

**Co se dělalo.** H2 z rozhovoru s RemoteFoxem 4. 11. (jeho tři díly, spodek f66r): „slovo nad znak“ ve sloupci f66r je pokyn, jak položit prstenec 1 proti řadě; `saiin` leží v prstenci 1 nad 172, `saly` nad `l d`, a obě dvojice popisují nakreslenou polohu. Dvě natočení (`two_turns.py`, I276) to umí jako `1|2|34q`.

**Výsledek:** Kontrola prošla (pravý pár 1 rovnák vrátí celý), na f66r H2 nic: jedno p ≈ 0,05 ze 24 programů. Proč je to slabé, ukazuje nula se stejnou volností: dvě natočení čtou f66r z 53 %, ale stejně tak i text s jednotkami rozházenými uvnitř slov; čtení na stavbě slov nestojí, je to víc tabulek. Slova na svých řádcích dají proti rozdaným o 0,05 víc, to je místní slovník řádku (žvatlání).

**Meze:** jen `1|2|34q`, 24 programů do dvou kroků, rychlý rovnák, bez chyb písaře v plantu; H2 testuje jen čtyři řádky, protože jen dvě slova sloupce stojí v prstenci 1 doslova.

**Soubory:** `h2_tworot_run.txt` (try, řádky `C` kontroly, `R` programy s párem 1 po řádcích), `h2_null53_run.txt`; skripty `scripts/analysis/f66r/h2_tworot.py`, `scripts/analysis/f66r/h2_null53.py`.
