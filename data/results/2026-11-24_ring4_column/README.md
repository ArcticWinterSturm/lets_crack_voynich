# 2026-11-24 ring4_column

```toml
jmeno = "ring4_column"
datum = 2026-11-24
co = "Prstenec 4 kola f57v (36 položek) proti sloupci znaků f66r (34) a sloupci f49v (26): je prstenec 4 posloupnost zapsaná toutéž abecedou jako sloupce (klíč, pořadí nastavení), a je to tatáž posloupnost?"
otazka = "Sdílí prstenec 4 se sloupcem f66r nebo f49v delší společnou podposloupnost, delší společný úsek nebo víc shodných poloh, než dá prstenec 4 se zamíchanými položkami? Chová se jako klíč v pořadí (i-tá položka ↔ i-tý řádek f66r)?"
mira = "Nejdelší společná podposloupnost, nejdelší společný úsek, počet shodných poloh, vždy nejlepší přes každý začátek a oba směry kruhu; inventář a četnosti; post hoc nejvíc položek, které sdílí okno šesti položek prstence s oknem šesti znaků sloupce; klíč v pořadí: počet řádků f66r, jejichž některé slovo obsahuje i-tou položku."
nula = "Týž kód s položkami prstence 4 zamíchanými (multimnožina zachovaná), 2000× (klíč v pořadí 500×); nejlepší přes začátky a směry i v nule."
kontrola = "žádná: bez zasazeného textu; porovnání posloupností proti zamíchání"
skript = "workbench/b0/2026-11-24_sloupec/ring4_column.py (průzkumná sonda, bez box.report)"
commit = "viz git log"
verdikt = "ne: prstenec 4 není táž posloupnost jako sloupec f66r ani f49v; klíč v pořadí nic neříká (nasycený jednopísmennými značkami)"
vysledek = "f66r: podposloupnost 13 proti 12,3 (p 0,38), úsek 3 (p 0,19), shodných poloh 4 proti 5,2; f49v: podposloupnost 10 (p 0,66); post hoc nejlepší okno 5 ze 6 (`d 170 e f s y` / znaky 17–22 `y o d s f e`), zamíchaný prstenec ≥ 5 v 15 %; klíč 24 z 32 řádků proti 22,9 (p 0,15); sloupec f66r proti f49v podposloupnost 13 proti 11,2 (p 0,026, jedno z devíti čísel)"
fakta = ["I393"]
soubory = ["ring4_column_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree sloupec_1124), 24. 11. 2026"
```

**Otázka.** RemoteFox 24. 11. 2026 (chat agentky kola) na úvahu agentky „prstenec 2 je abeceda jako stupnice, prstenec 4 je tou abecedou zapsaná posloupnost (klíč, pořadí nastavení), stejně jako sloupec f66r“: „velmi zajimava uvaha. over urcite.“ Úvaha je agentky, ne jeho.

**Výsledek.**

- **Prstenec 4 proti sloupci f66r** (kruh, každý začátek, oba směry; nula 2000 zamíchání prstence):
  - nejdelší společná podposloupnost 13, nula průměr 12,33, max 16, p 0,38;
  - nejdelší společný úsek 3, nula 2,19, p 0,19;
  - shodných poloh 4, nula 5,23.
- **Proti sloupci f49v:** podposloupnost 10, nula 9,77, p 0,66; úsek 2 (p 0,94); shodných poloh 4 (p 0,79).
- **Inventář** (prstenec 4 / f66r / f49v):
  - `l` 5 / 1 / 0, `o` 2 / 5 / 4, `f` 1 / 4 / 1, `s` 4 / 2 / 1, `e` 1 / 1 / 4;
  - jen na prstenci jsou víceznakové položky `teodar`, `otodal`, `sheky`, `oteeody`, `aiin`, `ar`, `as` a dále `m`, `v`, 170, 171';
  - jen ve sloupci f66r je `sh`, `air`, 169, 172, 195; jen ve sloupci f49v 140, 164, 192;
  - jako multimnožiny sdílí prstenec 4 se sloupcem f66r 17 položek ze 34, s f49v 12.
- **Post hoc** (viděno okem až po prohlédnutí, `d 170 e f s y` proti `d s f e 172 x`):
  - nejvíc sdílí 5 ze 6 dvojice prstenec 4 `d 170 e f s y` / znaky 17–22 sloupce `y o d s f e` (`f66r.32` až `.37`), ne okem viděné `d s f e 172 x` (znaky 19–24, sdílí 4);
  - zamíchaný prstenec dosáhne ≥ 5 v 15 % losů;
  - za okem si všimnout ještě `x l r 171' ar o` proti konci sloupce `x t o 195 l r` (sdílí 4).
- **Klíč v pořadí** (i-tá položka prstence ↔ některé slovo i-tého řádku f66r, `f66r.50` a dál): 24 z 32 řádků, nula 22,9, max 25, p 0,15. Jednopísmenné značky (`o`, `l`, `d`, `y`) najdou slovo skoro v každém řádku, takže tato míra nic neříká.
- **Navíc sloupec f66r proti sloupci f49v** (f49v jako kruh): podposloupnost 13 proti 11,17, p 0,026. Je to jedno z devíti čísel této tabulky, slabé.

**Meze:**
- Položka nebo znak je jeden symbol, jak je zapsaný (`aiin`, `teodar`, `sh`, `@170;`). Rozklad na znaky ani čtení 170/172 jako jeden znak se nezkoušel.
- Sloupce se čtou shora dolů. f49v je při porovnání se sloupcem f66r brán jako kruh, i když kruh není; nula to dělá stejně.
- Klíč v pořadí jen proti řádkům f66r, ne proti slovům jiných stránek.
- Bez zasazeného textu.

**Soubory:** `ring4_column_run.txt`.

**Příkaz** (z `data/`, W = `../workbench/b0/2026-11-24_sloupec`):

```
PYTHONPATH=../scripts:$W ~/voynich_venv/bin/python3 $W/ring4_column.py > results/2026-11-24_ring4_column/ring4_column_run.txt
```
