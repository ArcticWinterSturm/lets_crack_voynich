# 2026-10-23 word_link_retro

```toml
jmeno = "word_link_retro"
datum = 2026-10-23
datum_zdroj = "git: commit b93c1d0a, který přidal nejstarší soubor"
rodina = "word_link_check"
co = "Vazba slovo → slovo na rukopisu a zpětně (I163)"
otazka = "(check) does the link fall with the decipherment going wrong, and is it ~0 at 0 %? Does the guard call periodic goulash degenerate and real languages language? (manuscript) is the link of the manuscript's words ~0, on the five pages and the whole book? (retro) do the readings of the finished brute force runs have a link, and of what class?"
mira = "word_link.judge: excess of the observed MI over the in-line permutation (DRAWS draws) for whole words, their inner part (edges off: they carry the seam), length, the TOP words + other; diversity; the band of the period languages of the same shape; the class degenerate / garbage / language / none."
nula = "nezapsáno"
kontrola = "(a) the guard: fresh windows of every language in the shape of the five pages, natural words and their letters recut into the manuscript's word lengths (goulash of half-words), against their own band: expected language; periodic texts (`aiai aiaia`, runs of i, `_ n e n n` from four symbols and an empty word) expected degenerate; a cycle of 400 distinct words read in order (diverse, every word fixes the next) expected garbage. (b) the machines planted in the sieve (sieve_grammar.plants(): 23 programs x rules x unit C, RemoteFox's examples first) encipher a language of data/period in the shape of the five pages, F = 0.3 nulls inside the words, 4 % local errors of the scribe (half a wrong piec…"
skript = "scripts/archive/analysis/word_link_check.py"
skripty = ["scripts/archive/analysis/word_link_check.py"]
commit = "b93c1d0a"
verdikt = "slabé / s výhradou"
vysledek = "slabé. Pět stránek (f66r, f49v, f58r, f85r1, f85r2) proti švové nule ~0 (slovo −0,034, vnitřek +0,014, jádro +0,035 bitu). Celá kniha (32 819 slov) je nad švovou nulou (slovo +0,039, z 6,4; vnitřek +0,069, z 10,1; délka +0,011, z 15,0), ale jen zlomek dobových jazyků (celá slova +0,09 až +0,65) a nese to délka slov a mělký šev: jádro bez dvou krajních jednotek spadne na +0,011, šev tedy sahá dvě jednotky do slova. Třída `language` u celé knihy stojí na nule přeházení v řádku, kterou šev rozbíjí; na stejné špatné nule stálo i Rosettino +0,087 (šifrový text proti přeházení na stránce). Zpětně: 17 čtení rukopisu lamači (15 starých, 2 nejlepší programy s3b nově přežíhané) `degenerate`, 6 dalších čtení `lamac_hruba_read` 6 z 6 `degenerate`; 18 140 záznamů hruby s3c pod v54 (1 325 checkpointů) všechny `degenerate`. Zisk dvou přežíhaných programů s3b se nezopakoval. · I163: Rukopis pod `word_link` (ZL přes kanon): 5 stránek ~0, celá kniha nad švovou nulou jen slabě, nese ji délka slov a mělký šev; všechna dosavadní čtení rukopisu lamači jsou `degenerate` (5 stránek proti švové nule: slovo −0,034 (z −1,9), vnitřek +0,014, jádro +0,035; celá kniha (32 819 slov): slovo +0,039 (z 6,4), vnitřek +0,069 (z 10,1), jádro +0,011, délka +0,011 (z 15,0) proti jazykům celá slova +0,09 až +0,65; zpětně 17 čtení rukopisu (15 starých, 2 nově přežíhané nejlepší programy s3b) `degenerate`, 6 dalších čtení 6 z 6 `degenerate`; 18 140 záznamů hruby s3c pod v54 (1 325 checkpointů) všechny `degenerate`)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Vazba slovo → slovo na rukopisu a zpětně (I163); docs/fakta/fakta.toml I163"
fakta = ["I163"]
soubory = ["word_link_retro_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Vazba slovo → slovo na rukopisu a zpětně (I163)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [word_link_retro_run.txt](word_link_retro_run.txt).
