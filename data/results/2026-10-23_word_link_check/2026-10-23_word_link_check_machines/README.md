# 2026-10-23 word_link_check_machines

```toml
jmeno = "word_link_check_machines"
datum = 2026-10-23
datum_zdroj = "git: commit b93c1d0a, který přidal nejstarší soubor"
rodina = "word_link_check"
co = "Vazba slovo → slovo (`word_link`) jako míra čteného textu (I162)"
otazka = "(check) does the link fall with the decipherment going wrong, and is it ~0 at 0 %? Does the guard call periodic goulash degenerate and real languages language? (manuscript) is the link of the manuscript's words ~0, on the five pages and the whole book? (retro) do the readings of the finished brute force runs have a link, and of what class?"
mira = "word_link.judge: excess of the observed MI over the in-line permutation (DRAWS draws) for whole words, their inner part (edges off: they carry the seam), length, the TOP words + other; diversity; the band of the period languages of the same shape; the class degenerate / garbage / language / none."
nula = "nezapsáno"
kontrola = "(a) the guard: fresh windows of every language in the shape of the five pages, natural words and their letters recut into the manuscript's word lengths (goulash of half-words), against their own band: expected language; periodic texts (`aiai aiaia`, runs of i, `_ n e n n` from four symbols and an empty word) expected degenerate; a cycle of 400 distinct words read in order (diverse, every word fixes the next) expected garbage. (b) the machines planted in the sieve (sieve_grammar.plants(): 23 programs x rules x unit C, RemoteFox's examples first) encipher a language of data/period in the shape of the five pages, F = 0.3 nulls inside the words, 4 % local errors of the scribe (half a wrong piec…"
skript = "scripts/archive/analysis/word_link_check.py"
skripty = ["scripts/archive/analysis/word_link_check.py"]
commit = "b93c1d0a"
verdikt = "platí"
vysledek = "platí jako míra stavu, ne klíče. Vzájemná informace sousedních slov v řádku (celá slova, vnitřek bez krajních jednotek, jádro bez dvou, délka, top 20 slov, předvídatelnost dalšího slova) nad nulou na témž textu: přeházení slov v řádku, nebo švová nula (každé slovo vyměněné za slovo se stejnými okraji). Pojistka třídí čtení proti pásmu 9 dobových jazyků téhož tvaru: `degenerate` (pod pásmem rozmanitosti, kaše z pár slov), `garbage` (nad pásmem, cyklus), `language`, `none`. Na 23 zasazených strojích síta klesá podíl `language` se správností čtení: plný klíč 21, polovina 9, čtvrtina 8, nic 5; klíč 0 % při pravém stavu dá zase 21 (přejmenování písmen vazbu nemění), stav 0 % při pravém klíči 5. Míra tedy pozná, že stav a otočení sedí, ale klíč ne. Přirozená slova jazyků vyjdou `language` ve 23 z 27, guláš z půlek slov (písmena přeřezaná na délky slov rukopisu) jen v 5 z 27: jazyk rozsekaný jinak než po slovech míra neprozradí. Do síta: M28 (vnitřek proti švové nule) zasazené stroje 23 z 23 ve 100 % tahů, řeže 13 ze 102 náhodných strojů (hlavně jednotka slovo) → do příští kontroly síta ano; M28c (jádro) kontrolou neprošla (30 až 100 %); M28w (celá slova) řeže 2 ze 102 jako M13, nic navíc. · I162: Vazba slovo → další slovo v řádku (`word_link`: celá slova, vnitřek bez krajních jednotek, jádro, délka, top 20, předvídatelnost; nula přeházení v řádku nebo švová; pojistka `degenerate` / `garbage` / `language` / `none` proti pásmu dobových jazyků) jako míra čteného textu funguje, ale je…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Vazba slovo → slovo (`word_link`) jako míra čteného textu (I162); docs/fakta/fakta.toml I162"
fakta = ["I162"]
soubory = ["word_link_check_machines_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Vazba slovo → slovo (`word_link`) jako míra čteného textu (I162)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [word_link_check_machines_run.txt](word_link_check_machines_run.txt).
