# 2026-10-23 word_link_retro_reads

```toml
jmeno = "word_link_retro_reads"
datum = 2026-10-23
datum_zdroj = "git: commit 40ffcb16, který přidal nejstarší soubor"
rodina = ""
co = "Vazba slovo → slovo na rukopisu a zpětně (I163)"
otazka = "Does one word tell something about the next, as in a language? (RemoteFox, 23 Oct 2026: put it everywhere, even where it should not be, just to verify; a goulash of half-words still gives a language away when one word says something about the next. In the manuscript whole words are not predicted, the seam is only one unit wide, so a true decipherment would show as a jump.)"
mira = "word_link(lines): the mutual information (bits, plug-in) of two neighbouring words inside a line (a first-order Markov chain over the line; = the drop of the conditional entropy of the next word), in VARIANTS: word (whole words), inner (the word without its first and last unit: the edges carry the seam; a word of at most two units is the empty inner), core (two units off each side: on the manuscript the seam reaches the second unit, 2nd-last -> 2nd z 38 in hands 2+3, and inner carries it, +0.058 z 6; core +0.006 z 1.3), length (the word's length in units), top (the TOP commonest words of the text, every other word one class). And predict: the share of neighbouring pairs whose next word is t…"
nula = "on the SAME text: the words of every line permuted (each line keeps its length and its words), DRAWS draws; excess = observed - mean null, z = excess / sd of the null. Plug-in MI on sparse words is far above zero by itself; only the excess means anything. null=\"seam\" (for the manuscript; the measuring rules: a null keeps what is known, and the seam is) replaces every word by a random word of the text with the same first and last unit (order_beyond_seam.seam_shuffle without pages): the seam stays bit by bit, the excess is what the words carry beyond it."
kontrola = "nezapsáno"
skript = "scripts/word_link.py"
skripty = ["scripts/word_link.py"]
commit = "40ffcb16"
verdikt = "slabé"
vysledek = "slabé. Pět stránek (f66r, f49v, f58r, f85r1, f85r2) proti švové nule ~0 (slovo −0,034, vnitřek +0,014, jádro +0,035 bitu). Celá kniha (32 819 slov) je nad švovou nulou (slovo +0,039, z 6,4; vnitřek +0,069, z 10,1; délka +0,011, z 15,0), ale jen zlomek dobových jazyků (celá slova +0,09 až +0,65) a nese to délka slov a mělký šev: jádro bez dvou krajních jednotek spadne na +0,011, šev tedy sahá dvě jednotky do slova. Třída `language` u celé knihy stojí na nule přeházení v řádku, kterou šev rozbíjí; na stejné špatné nule stálo i Rosettino +0,087 (šifrový text proti přeházení na stránce). Zpětně: 17 čtení rukopisu lamači (15 starých, 2 nejlepší programy s3b nově přežíhané) `degenerate`, 6 dalších čtení `lamac_hruba_read` 6 z 6 `degenerate`; 18 140 záznamů hruby s3c pod v54 (1 325 checkpointů) všechny `degenerate`. Zisk dvou přežíhaných programů s3b se nezopakoval."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Vazba slovo → slovo na rukopisu a zpětně (I163)"
fakta = []
soubory = ["word_link_retro_reads.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Vazba slovo → slovo na rukopisu a zpětně (I163)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [word_link_retro_reads.txt](word_link_retro_reads.txt).
