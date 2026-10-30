# 2026-10-26 bench_neighbours

```toml
jmeno = "bench_neighbours"
datum = 2026-10-26
datum_zdroj = "git: commit 7b99b823, který přidal nejstarší soubor"
rodina = ""
co = "Lavice a její sousedé (I215)"
otazka = "For every high sign (k t p f) of the paragraph text: benched (ckh cth cph cfh in EVA) or plain, and what follows it in the word, read as the canon reads (ch = ee, sh and a benched sign = e + sign + e): only signs of the row (o l d r v x k m f p t s y e) or a piece (the a-family, q, n, i); and which row place the first sign after it has. The same for the plume: sh against plain s r d. The written EVA form is needed (the canon reads the bench as e + sign + e), so the data are the written words of box.sources, hand by hand, the first 10 000 tokens."
mira = "value = share of benched high signs followed only by row signs minus the same share of plain ones first = share with the first following sign at the row's ends (y e o, places 15 16 1), benched minus plain step4 = share of place differences equal to +4 (mod 17) in the run of row signs after it, benched minus plain plume = share of sh followed only by row signs minus the same for plain s r d Every value against its own null: the bench flags dealt anew among the occurrences of the same sign within the hand (20 draws), so what is tested is whether the bench depends on what follows at all. A null that deals words among the pages leaves all four values exactly as they are (they live inside the wo…"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/analysis/lavice/bench_neighbours.py"
skripty = ["scripts/analysis/lavice/bench_neighbours.py"]
commit = "7b99b823"
verdikt = "platí"
vysledek = "platí ve všech třech rukách, kontrola prošla (čtení podle kanonu, `ch` = `ee`). Za lavicí chybí rodina `a`, `q`, `n`, `i` o 0,099 / 0,345 / 0,375 častěji než za holým vysokým znakem (z 5,8 / 15,1 / 10,8; popisně 87 % proti 63 %); první znak za lavicí z krajů řady o 0,38 / 0,37 / 0,43 častěji (z 20,7 / 16,0 / 15,7). `sh` proti holým `s r d` 0,59 / 0,38 / 0,38. Krok +4 jen slabě (0,057 / 0,016 / 0,039). První běh v EVA čtení (`ch` jako kus) dal 0,41 / 0,48 / 0,53; je v `changes` registrace, ruka 1 je podle kanonu o dost slabší. · I215: Vysoký znak v lavici se chová jako vysoký znak s `e` za sebou (čtení podle kanonu, `ch` = `ee`): za lavicí chybí rodina `a`, `q`, `n`, `i` v 87 % proti 63 % za holým vysokým znakem; `ckh` 91 % ≈ `k` + `e`/`ee` 92 %, holé `k` bez `e` 32 % (`cth` 86 / 89 / 40 %); první znak za lavicí z krajů řady (`y e o`). Lavice je tvar běhu `e` u vysokého znaku, ne značka přechodu. `sh` má za sebou totéž častěji než holé `s r d`. Krok +4 místa jen slabě. (lavice minus holý (bez rodiny `a`, `q`, `n`, `i` za znakem): 0,099 / 0,345 / 0,375 (z 5,8 / 15,1 / 10,8); první znak z krajů řady 0,38 / 0,37 / 0,43 (z 20,7 / 16,0 / 15,7); `sh` proti holým `s r d` 0,59 / 0,38 / 0,38 (z 27,4 / 32,5 / 17,9); krok +4 0,057 / 0,016 / 0,039 (z 4,0 / 0,7 / 3,7))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Lavice a její sousedé (I215); docs/fakta/fakta.toml I215"
fakta = ["I215"]
soubory = ["bench_neighbours_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Lavice a její sousedé (I215)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [bench_neighbours_run.txt](bench_neighbours_run.txt).
