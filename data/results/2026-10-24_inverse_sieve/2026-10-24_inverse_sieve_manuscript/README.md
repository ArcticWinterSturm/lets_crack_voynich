# 2026-10-24 inverse_sieve_manuscript

```toml
jmeno = "inverse_sieve_manuscript"
datum = 2026-10-24
datum_zdroj = "git: commit d86192ae, který přidal nejstarší soubor"
rodina = "inverse_sieve"
co = "Inverzní síto bez klíče (I178)"
otazka = "The inverse sieve: read the MANUSCRIPT back through a machine of the sieve's space without the key, and ask whether the sequence it yields links word to word as a language does (RemoteFox, 24 Oct 2026: \"computers do billions of instructions a second, we cannot test one hypothesis for tens of minutes\"; \"just pour the voynich into it and see what comes out\"). The forward sieve (sieve_pool.py) enciphers period texts and compares statistics, ~4 min a machine; this is one pass over the text a machine."
mira = "word_link on the reading (a word = the tuple of its cells): the excess of the plug-in MI of neighbouring words in a line over the in-line permutation (DRAWS), variants word, inner (cells off both edges), top; the raw excess, never the z (word_link.py 372-375: the null's sd has no floor). Beside it the excess over the seam null of word_link (a word swapped for one with the same first and last cell). Coverage (the share of the text's units the reader cuts into pieces, nulls and errors are skipped) and cover_x = coverage of the text minus coverage of the same text with the units shuffled inside every word (a machine that covers anything covers both; the true one covers its own text)."
nula = "(1) machines: the same text read by many machines of the space; a decipherment stands out of their distribution. (2) for the link, the seam-kept shuffle of the text itself (order_beyond_seam: every word swapped for a word of the same page-free pool with the same first and last coarse symbol), read by the same machine: what a machine finds in a text whose words carry nothing but the seam. (3) for cover_x, the text with the units shuffled inside the words. (4) the level of a decipherment: the true machines of the check."
kontrola = "(check) planted machines of sieve_pool.plants() (readable, every axis value) encipher Latin and Old Czech in the shape of hand 2's even pages with the scribe of the model (nulls inside F = 0.3, local errors 4 %); the true machine is read among RANDOM machines of l2x and its CLOSE ones (same program, cell rule and automaton, another rule); the rank of the true machine among them by the excess. Manuscript (manuscript) every hand 1, 2, 3 (ZL through the canon, RemoteFox's readings of f49v and f66r in place of ZL: corpus.use_reading(\"remotefox\")) read by the survivors of l2x cut and a random sample of l2x."
skript = "scripts/archive/analysis/inverse_sieve.py"
skripty = ["scripts/archive/analysis/inverse_sieve.py"]
commit = "d86192ae"
verdikt = "kontrola neprošla / ne"
vysledek = "kontrola neprošla. Text se čte zpátky strojem bez klíče (buňka = znak, skryté otočení řádku nebo stránky podle nejlepšího čtení, Viterbiho řez, výplně přeskočené); skóre = vazba slov čtení a pokrytí nad nulou s jednotkami zamíchanými ve slovech. Na 16 zasazených textech (8 strojů, latina a stará čeština, tvar ruky 2) dá vazba slov pravý stroj na první místo v 0 z 16 (první nebo shodně v 10); pokrytí ho dá první mezi náhodnými v 10 z 16, `cover_x` první v 6 z 16 (u strojů s víceznakovými kusy +0,37 až +0,47). Na rukopisu (914 přeživších síta měření 1 a 300 náhodných jader, ruce 1 až 3) přeživší nad náhodnými nevystoupí: `cover_x` přeživších nejvýš +0,063 / +0,087 / +0,071, náhodných +0,058 / +0,079 / +0,074. · I178: Inverzní síto bez klíče (text zpět strojem bez klíče, skóre vazba slov čtení): kontrola neprošla (16 zasazených textů: vazba slov dá pravý stroj první v 0 z 16 (shodně v 10); pokrytí první mezi náhodnými 10 z 16, `cover_x` 6 z 16; rukopis: přeživší síta nad náhodnými jádry nevystoupí (`cover_x` max +0,063–0,087 proti +0,058–0,079))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Inverzní síto bez klíče (I178); docs/fakta/fakta.toml I178"
fakta = ["I178"]
soubory = ["inverse_sieve_manuscript_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Inverzní síto bez klíče (I178)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [inverse_sieve_manuscript_run.txt](inverse_sieve_manuscript_run.txt).
