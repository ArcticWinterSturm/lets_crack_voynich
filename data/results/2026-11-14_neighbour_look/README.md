# 2026-11-14 neighbour_look

```toml
jmeno = "neighbour_look"
datum = 2026-11-14
co = "Pohled, ne měření: každá blízká sousední dvojice slov šesti stránek (tabulka `small_steps.py pairs` z 10. 11.) s rozdílem položeným na kolo f57v."
otazka = "Když se dvě sousední slova liší málo, leží kus, kterým se liší, na kole hned vedle?"
mira = "Na dvojici: u záměny znaku, jestli oba znaky stojí na některém prstenci vedle sebe (přes hranici položky, nebo uvnitř jedné) a jejich místa v řadě sedmnácti; u přidaného nebo ubraného kusu, jestli kus se sousedním znakem stojí na některém prstenci za sebou. Dole počty dvojic podle toho."
nula = "Týž výpis nad tabulkou týchž stránek rozdaných znovu (20 rozdání, `small_steps.py pairs --deals`), počty na rozdání."
kontrola = "žádná; zasazený text ne"
skript = "scripts/analysis/kolo/neighbour_look.py"
commit = "viz git log"
verdikt = "pohled bez verdiktu; počtem nad nulou nic, test na 64 dvojicích nemá sílu"
vysledek = "64 dvojic (23 záměn, 41 přidaných nebo ubraných kusů). Záměna, kde oba znaky sousedí na prstenci přes hranici položky: text 10 z 23, rozdané stránky 2 až 11 z 12 až 32. Přidaný nebo ubraný kus jako běh přes hranici položky: text 5 ze 41, rozdané 3 až 11 z 26 až 50."
fakta = ["I334"]
soubory = ["neighbour_look_run.txt", "near_pairs_six_pages.tsv", "near_pairs_six_pages_dealt20.tsv"]
data_v_gitu = true
vyplneno = "ručně (zápis, 14. 11. 2026)"
```

## Co to je

Výpis k diskusi z 14. 11. 2026 večer ([Loupání obálky 2](../../../remotefox/remotefox_loupani_obalky_2.md)): žvatlání jako obecný mechanismus by mělo být vidět i na jiných slovech než `qokeeody qokeody`. Výpis proto bere sousední dvojice slov, která se liší málo, a u každé říká, kde kus, kterým se liší, leží na kole. Je to pohled na slova; počet dole je jen pro pořádek.

**Výsledek:** počtem nad nulou nic (záměny přes hranici položky 10 z 23 proti 2 až 11 z 12 až 32 v rozdaných stránkách; kusy 5 ze 41 proti 3 až 11 z 26 až 50). Nerozhodnuto, pohled bez verdiktu.

**Meze:** 64 dvojic, test nemá sílu; slovník stránky dá totéž, protože rozdané stránky mají tatáž slova. Bez kontroly se zasazeným textem. f80r a f85r2 jdou ze ZL, ostatní stránky z čtení RemoteFoxe (značka `(ZL)` na řádku výpisu). Výpis hledá jen sousedství po prstenci a místa v řadě sedmnácti; `r4:2` je položka 2 prstence 4 počítaná od nuly, místa řady jsou od 1.

**Soubory:**

- `neighbour_look_run.txt`: výpis, 64 dvojic textu a 20 řádků počtů z rozdaných stránek.
- `near_pairs_six_pages.tsv`, `near_pairs_six_pages_dealt20.tsv`: vstupní tabulky. Nejsou odsud: jsou to kopie výstupu měření malých kroků z 10. 11. (`scripts/analysis/kolo/small_steps.py pairs` a `pairs --deals`) z větve `kroky`, commity `a963e3de` a `d0cd1ff8`, která v době zápisu není v `main`. Zdroj každé stránky je v hlavičce tabulky.

Spuštění (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/neighbour_look.py results/2026-11-14_neighbour_look/near_pairs_six_pages.tsv results/2026-11-14_neighbour_look/near_pairs_six_pages_dealt20.tsv`
