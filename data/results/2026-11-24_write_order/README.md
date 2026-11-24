# 2026-11-24 write_order

```toml
jmeno = "write_order"
datum = 2026-11-24
co = "S9 (kacířka K2): řada jako pořadí psaní; znaky slova jdou vzestupně podle řady čtené od zvoleného začátku (kacířka: od `e`), kde se pořadí vrátí, přešlo se do další kopie řady"
otazka = "Stoupá slovo podle řady f57v víc než podle náhodných pořadí 17 znaků, když se začátek řady vybírá (17 rotací)? Je řada f57v mezi nejlepšími pořadími? Padají návraty na mezeru nebo na spoje kusů kola (I347, I348)?"
mira = "Slovo jako jeho znaky řady (jiné jednotky vynechané, opakovaný znak vynechaný); A = podíl sousedních dvojic, které stoupají od začátku; průchody = 1 + návraty. A nejlepšího začátku."
nula = "4 000 náhodných pořadí 17 znaků × 17 začátků na řádek; opravené: nejlepší začátek řady f57v proti nejlepšímu začátku každého pořadí (z, p); neopravené: začátek `e` proti náhodným pořadím od místa `e`"
kontrola = "registrace box.control předem (sha 7eb3211b…, 04:52:48Z), pravidlo z >= 3 u kanonu, 16=e; plant: slova ZL A / B, znaky řady každého slova náhodně rozdané do tolika průchodů, kolik má slovo pod řadou f57v, každý průchod seřazený podle TAJNÉHO pořadí s náhodným začátkem: z 3,0 až 4,0, 10 z 10, stoupání najde tajné pořadí ve 3 ze 4 (čtvrtý se shodným A); negativy: neplantovaný text 0 z 10, každé slovo s vlastním pořadím 0 z 10; prošla. Sonda síly s plantem řezaným podle návratů řady f57v neprošla (2 z 10), viz changes v registraci"
skript = "workbench/b0/2026-11-24_znak/write_order.py (common.py); položky kola ring_items_order.py"
commit = "viz git log"
verdikt = "slabé: po opravě na výběr začátku z 1,2 až 1,7 (p 0,013 až 0,12), síla na polovičním efektu 0,03 až 0,14; řada f57v mezi nejlepšími pořadími není (stoupání najde 0,74 až 0,87 proti 0,73 až 0,76); začátek `e` je u řady f57v vždy nejlepší"
vysledek = "kanon, 16=e: A od `e` jeho stránky / A / B 0,740 / 0,726 / 0,755, nula nejlepšího začátku 0,628 / 0,639 / 0,641, z 1,60 / 1,66 / 1,34, p opravené 0,041 / 0,013 / 0,065, neopravené od `e` 0,017 / 0,0017 / 0,0067; průchodů na slovo 1,49 / 1,43 / 1,46; návrat na spoji kusů kola 0,71 / 0,69 / 0,56 proti stoupání 0,25 / 0,23 / 0,27 (náhodná pořadí rozdíl 0,23 / 0,24 / 0,15, z 2,0 / 1,7 / 1,1); položky prstenců 1, 3, 4 samy: 0,680 proti 0,588 ± 0,051 (153 ze 4 000)"
fakta = ["I381"]
soubory = ["workbench/b0/2026-11-24_znak/write_order_run.txt", "workbench/b0/2026-11-24_znak/ring_items_order_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree znak_1124), 24. 11. 2026"
```

**Otázka.** Agentka kola (`odstup.md`, S9) na jeho pokyn 24. 11. 2026: „nevydej se jen jednim smerem, dohlidni at se vyzokusi vsechny“. Hypotéza kacířky po prohlédnutí: vzestupných dvojic 0,812 (14 z 3 000 náhodných pořadí), průchodů 1,61, začátek vybraný z 11 rotací, po korekci p ~0,05 až 0,08. Sonda b0 z 20. 11. (`workbench/b0/2026-11-20_row_sweeps/` ve větvi `b0`, začátek `o`): 6 až 10 % náhodných pořadí stejně dobrých.

**Výsledek.**

- **Slabé.** Neopravené číslo kacířky se zopakuje (od `e` v A 0,0017, tj. kolem 7. ze 4 000), ale začátek se vybíral: po opravě na 17 začátků z 1,3 až 1,7 a p 0,013 (A), 0,065 (B), 0,041 (jeho stránky). Ruce 1 / 2 / 3: p 0,015 / 0,080 / 0,069. Zasazený text psaný přesně podle hypotézy dá z 3,0 až 4,0, takže na polovičním efektu má test sílu jen 0,03 až 0,14: „ne“ z toho neplyne.
- **Řada f57v mezi nejlepšími pořadími není.** Stoupání najde v A 0,736, v B 0,866 proti řadě 0,726 a 0,755. Vzdálenost nalezených pořadí od řady je 0,25 až 0,48 dvojic obráceně, přičemž 0,5 je náhoda. Nejlepší pořadí v B (kanon, 16=e): `o l … t r f/p k e d s … y m`. Je to tvar slova (předpona `o`, vysoký znak, `e`, `d`, konec `y`), ne řada.
- **Začátek `e`:** u řady f57v je nejlepší začátek při 16=e vždy `e` (místo 16), při 16=c vždy `o`. Volba kacířky tedy sedí na data, ale je to výběr.
- **Kde se pořadí vrací.** Přes mezeru řada pokračuje vzhůru jen v 0,11 až 0,23 případů, méně než u náhodných pořadí (z −0,6 až −1,9): mezera je převážně návrat. Návrat uvnitř slova padá na spoj kusů kola (`windows.fewest`, I348) v 0,69 (A) a 0,71 (jeho stránky), stoupání jen v 0,23 až 0,25. U náhodných pořadí je rozdíl 0,24, z +1,7 až +2,0; v B 0,56 proti 0,27 a z +1,1.
- **Položky kola samy stoupají podle řady od `e` stejně slabě** (0,680 proti 0,588 ± 0,051, 153 ze 4 000, jen 100 dvojic). Stoupání textu tak může být zděděné ze slov kola, ze kterých kniha opisuje (S3).

**Ukázka f66r.54** (`qokeeody`): znaky řady `o k e o d y` (`q` mimo řadu); od `e` mají pořadí `o`=2, `k`=8, `e`=0, `o`=2, `d`=4, `y`=16, tedy `o k` stoupá, `k→e` je návrat, `e o d y` stoupá: dva průchody. Návrat `k|e` padá přesně na spoj kusů `qok|eeody` (I290, I348).

**Nová hypotéza z anomálie.** Návrat řady sedí na spoj kusů kola víc, než by dalo náhodné pořadí (A z +1,7, jeho stránky +2,0), a položky kola samy stoupají jako text. Hypotéza: stoupání není pořadí psaní, ale otisk vnitřního pořadí položek kola. Kus opsaný z jedné položky stoupá, protože stoupá položka; na spoji dvou kusů se pořadí láme. Zkusit: stoupání uvnitř kusů (`fewest`) proti stoupání na spojích, s nulou kola rozdaného `matched`.

**Osy, které rozhodla subagentka (ne on):** opakovaný znak vynechán (ne návrat); `f`/`p` jedno místo; místo 16 `e` / `c` (při `c` je `e` mimo řadu); čtení kanon / ee; plant rozdáním znaků do průchodů, ne řezem podle řady f57v.

**Meze:**
- Plant má méně průchodů (1,33) než rukopis pod řadou (1,43 až 1,49), takže je silnější, než by byl na rukopisném počtu návratů.
- Nula spojů je 200 pořadí s jejich nejlepším začátkem, bez zasazeného textu.
- Položek kola je málo (100 dvojic).

**Soubory:** `workbench/b0/2026-11-24_znak/write_order_run.txt` (registrace, kontrola, varianty, stoupání, návraty), `ring_items_order_run.txt` (položky kola).
