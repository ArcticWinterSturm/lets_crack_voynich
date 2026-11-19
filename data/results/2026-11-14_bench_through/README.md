# 2026-11-14 bench_through

```toml
jmeno = "bench_through"
datum = 2026-11-14
co = "Lavice s vysokým znakem čtená skrz: slovo s lavicí je jeden člen řady způsobů, celé psané z kola (lavice jako holý vysoký znak, jako `e` + znak, jako `e` + znak + `e`), kolo se u ní nenastavuje znovu. Solver bez programu z 10. 11. (`box.wheel.ways`, kolo `12|3|4`, zapojení 1,2,2,0, až tři kusy při jedné poloze, mezi sousedními slovy se otočí nejvýš jeden disk)."
otazka = "Trhá se řada způsobů na slovech s lavicí víc než jinde (lavice jako místo, kde se mění nastavení)? A bere kolo vysoký znak z lavice odjinud než holý vysoký znak (lavice jako přepnutí zdroje)?"
mira = "Sousední dvojice slov, která obě jdou napsat, po druzích (jedno má lavici; jinak jedno má holý vysoký znak; jinak ostatní): podíl dvojic, mezi kterými se řada trhá. U slov se způsobem, který zbyl: prstenec, který dává kus s vysokým znakem (slovo váží jedna, rozdělená mezi způsoby), a podíl, kdy je ten kus samotný znak řady."
nula = "Slova každé stránky rozdaná znovu po jejích místech (20 rozdání), týž kód; pro původ vysokého znaku jsou mírou slova s holým vysokým znakem."
kontrola = "žádná; zasazený text ne"
skript = "scripts/analysis/kolo/line_ways.py through"
commit = "viz git log"
verdikt = "slabé ne pro oba dotazy v tomhle tvaru solveru; bez zasazeného textu, 53 lavic"
vysledek = "Lavice jako holý znak: napsat jde 32 slov s lavicí z 53; řada se trhá u 9 ze 46 dvojic s lavicí (0,196), rozdané stránky 0,233 (0,132 až 0,342); dvojice s holým vysokým znakem 70 z 332 (0,211), rozdané 0,219; ostatní 10 z 220 (0,045), rozdané 0,094 (0,052 až 0,129). Kus s vysokým znakem jako samotný znak řady: lavice 0,241 (32 slov), holý znak 0,148 (333 slov)."
fakta = ["I333"]
soubory = ["through_four_pages_run.txt", "steps_four_pages_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 14. 11. 2026)"
```

## Proč

RemoteFox 14. 11. 2026 (chat agentky kola), k tomu, že `okal` je položka prstence 1 a `otal` položka prstence 3: „tohle jsem myslel jestli nedelaj teda ty lavice, ze najednou vezmes okal“. A k f66r ř. 5: „to jsem myslel ze dava smysl jen s natocenim prstencu ze, doslova z toho muzes zpetne precist natoceni prstencu“.

Čtení natočení zpátky dělá solver z 10. 11. ([způsoby a škrtání](../2026-11-10_line_ways/README.md)). Ten ale bral lavici jako pokyn: slovo u ní rozdělil, znak z lavice z kola nepsal a kolo tam nastavil volně znovu, takže se z něj nedá poznat, jestli se u lavice něco pohnulo. Tady se lavice čte skrz a řada říká sama, co se tam stalo.

## Co vyšlo

Čtyři stránky v jeho čtení (f66r, f58r, f49v, f85r1), 53 slov s lavicí, 526 s holým vysokým znakem, 556 ostatních.

| lavice čtená jako | slov s lavicí jde napsat | řada se trhá, dvojice s lavicí | rozdané stránky | dvojice s holým vysokým znakem | rozdané |
|---|---|---|---|---|---|
| holý znak (`ckh` = `k`) | 32 z 53 | 9 ze 46 (0,196) | 0,233 (0,132 až 0,342) | 70 z 332 (0,211) | 0,219 |
| `e` + znak | 27 z 53 | 12 ze 40 (0,300) | 0,244 (0,069 až 0,395) | 68 z 332 (0,205) | 0,220 |
| `e` + znak + `e` | 19 z 53 | 8 z 26 (0,308) | 0,312 (0,050 až 0,440) | 68 z 332 (0,205) | 0,226 |

- **Na lavicích se řada netrhá víc než jinde.** Dvojice se slovem s lavicí se trhají stejně často jako dvojice se slovem s holým vysokým znakem a stejně často jako po rozdání slov.
- **Trhají se slova s vysokým znakem vůbec**, s lavicí i bez: 0,21 proti 0,045 u slov bez vysokého znaku. Po rozdání slov je to stejné, je to tedy vlastnost těch slov, ne místa v textu.
- **Slova bez vysokého znaku drží v textu líp než po rozdání:** 10 z 220 (0,045) proti 0,094 (0,052 až 0,129), pod všemi dvaceti rozdáními. Odpovídá tomu, co je známé: sousedé jsou si podobní častěji než náhodná dvojice.
- **Vysoký znak z lavice nejde z řady víc než holý.** Jako samotný znak řady vyjde v 0,241 způsobů slov s lavicí (32 slov) proti 0,148 u holého znaku (333 slov); rozdíl jsou asi tři slova.
- Čtení lavice jako holého znaku napíše nejvíc slov s lavicí (32 z 53); `e` + znak 27, `e` + znak + `e` 19. Slova s holým vysokým znakem jdou napsat v 333 z 526 (0,63), tedy stejně jako slova s lavicí čtenou jako holý znak (0,60).

Co je vidět na slovech (výpis v `through_four_pages_run.txt`, `==` řada drží, `//` trhá se, `~slovo` žádný způsob): kde je slovo s lavicí přišpendlené na jeden způsob, začíná většinou `ch` nebo `sh` jako kus před značkou na `e` (`chety`, `chedaiin`, `shes`, `sher`), a vysoký znak za ním jde pokaždé odjinud (znak řady, `teodar`, `kedar`, `okey`, `oty`). Tohle už říkal výpis z 10. 11.

## Jak daleko se kolo mezi sousedy otočí (`steps`, doplněno týž večer)

RemoteFox 10. 11. 2026: „kolo nebo neco se mezitim pohlo, ale jen malinko“; 14. 11. 2026: „v textu by melo byt videt zvatlani po jinych slovech, ktery clovek nepozna jako zvatlani … ale mel by to byt stejny mechanismus“.

Pro každou sousední dvojici slov, která obě jdou napsat, nejmenší otočení jednoho disku (ostatní stojí), kterým kolo přejde z polohy, která píše první slovo, do polohy, která píše druhé. Lavice jako holý znak. Jednotka je znak řady (360 / 68 stupně). Výpis `steps_four_pages_run.txt`.

**Přes všechny dvojice míra nic nerozliší.** Slovo s mnoha způsoby jde napsat skoro při každé poloze, takže malé otočení se najde vždycky:

| dvojice | počet | bez otočení | do 1 znaku | do 4 znaků | jeden disk nestačí |
|---|---|---|---|---|---|
| s lavicí, text | 46 | 0,348 | 0,391 | 0,609 | 0,130 |
| s lavicí, rozdané | 41 | 0,344 | 0,446 | 0,588 | 0,178 |
| s holým vysokým znakem, text | 332 | 0,358 | 0,452 | 0,569 | 0,154 |
| s holým vysokým znakem, rozdané | 349 | 0,339 | 0,448 | 0,601 | 0,162 |
| ostatní, text | 220 | 0,655 | 0,755 | 0,859 | 0,041 |
| ostatní, rozdané | 190 | 0,596 | 0,695 | 0,806 | 0,058 |

Lavice se od holého vysokého znaku neliší ani tady.

**U slov s málo způsoby jeden disk většinou nestačí** (málo způsobů ale není známá poloha, viz [výpis z 15. 11.](../2026-11-15_settings/README.md): 94 ze 126 takových slov drží volný kus o jednom znaku). Dvojic, kde obě slova mají nejvýš tři způsoby, je v textu 31. U 23 z nich se z jedné polohy do druhé nedá dojít otočením jednoho disku (0,74; rozdané stránky 0,89, 15 dvojic na rozdání). Skoro bez otočení jsou tři: `qokeeody qokeody` a `qokeody qokeody` na f66r.54 (ř. 5) a `chokeey chekey` na f66r.72. Zbylých pět chce 2,6 až 22 znaků řady. Dvojice `tchedy kchedy` (f85r1.5), tedy záměna `k`↔`t` z [výpisu sousedů](../2026-11-14_neighbour_look/README.md), jedním diskem nejde.

Co to říká: představa „mezi sousedními slovy se pohne jeden disk o málo“ drží na ř. 5 a jedné další dvojici, jinde ne. Dvě čtení, mezi kterými tohle nerozhodne: (a) každé slovo si nastavuje víc disků znovu (sedí s jeho „slovo nese 2–4 písmena“ a s tím, že skoky nastavení jsou otevřený text; ř. 5 by pak bylo opakované písmeno), nebo (b) solver má špatně, jak se slovo z kola bere. Je to 31 dvojic a slova s málo způsoby jsou vybraná (dlouhá, s `q`, `ch`), takže to není počet k opírání, ale výpis míst. Výpis z 15. 11. ukazuje, že platí (b) aspoň pro konce slov: `tchedy` a `kchedy` skládá solver z jiných položek, protože kolo konec `-edy` nemá.

## Meze

- Solver je volný: mezi dvěma slovy se smí otočit jeden disk o cokoli, takže řada drží snadno. „Netrhá se“ říká jen, že lavice v tomhle tvaru nevyčnívá, ne že se u ní nic nemění.
- 53 lavic, 46 dvojic; bez zasazeného textu. Slabé ne, ne vyloučení.
- Rozvržení `12|3|4` a zapojení 1,2,2,0 jsou předpoklady solveru, ne RemoteFoxovo slovo.
- 21 slov s lavicí nejde napsat ani jako holý znak, mezi nimi `qocthedy`, `chckhedy`, `chcthedy`, `cphedy`, `qocphody`, `chcpheor`. Proč, tady spočítané není (konec `-edy` kolo nemá).

Spuštění (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py through --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0 --bench-as bare,e+sign,e+sign+e --draws 20 > results/2026-11-14_bench_through/through_four_pages_run.txt`
