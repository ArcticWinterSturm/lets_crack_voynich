# 2026-10-26 word_start_beaks

```toml
jmeno = "word_start_beaks"
datum = 2026-10-26
datum_zdroj = "git: commit fcaf80f7, který přidal nejstarší soubor"
rodina = ""
co = "Začátky slov z prstence 1 a zobáčky jako teleporty (I233)"
otazka = "RemoteFox (26 Oct 2026): \"the beaks may be teleports: you enter a beak and come out at the beak by qo, or take ok from okeey, or da from daram\". The items after the three beaks of ring 1 (308.2: `saly soeos`; 332.4 `vs`: `ar okees o d`; 195.5: `r okeey daram qokar`) begin with sa so ar ok da qo, the book's common starts (not ot, 9 %; but `ot` lies on the rays after the beaks on other rings: ring 3 `otey` at 316.6, ring 4 `otodal` at 202.7 right under `okeey`)."
mira = "as word_start_likelihood: a pointer landing uniformly on an item of the source, P(start | source) with smoothing ALPHA per start type of the hand, bits = mean log2 P per word. Sources: (i) ring 1 whole; (ii) the stretch U3 of ring 1; (iii-a) the first K items of 2 or more units after each beak on ring 1; (iii-b) the items of rings 1, 3, 4 of 2 or more units lying inside the arc of WIDTH degrees after each beak. q as a sign (dropped) and as a piece (kept). value = bits(source) - bits(ring 1)."
nula = "(iii-a) three windows of K consecutive items at random places of ring 1; (iii-b) three arcs of WIDTH at random starts over rings 1, 3, 4 (DRAWS draws each): z of the source's bits against them."
kontrola = "none of its own (the plant of word_start_likelihood stands for the measure); the rows can give \"holds\" or \"weak\", never \"no\". Prediction (written before the run) (iii-a) above ring 1 by 0.2 to 0.5 bits per word (the windows hold ok, da, qo, sa, so and drop ring 1's rare starts), but inside the random windows of ring 1 that hold `ok` (|z| < 2); (iii-b) near (iii-a), `ot` added; U3 under ring 1."
skript = "scripts/analysis/kolo/word_start_beaks.py"
skripty = ["scripts/analysis/kolo/word_start_beaks.py"]
commit = "fcaf80f7"
verdikt = "slabé"
vysledek = "slabé, spíš proti. (1) prstenec 1 proti 3+4 −0,06 / −0,05 / −0,10 (z −1,8 / −1,3 / −2,0, `q` jako značka). (2) prstenec 3 je stejně dobrý jako 1: ruka 1 −7,67 proti −7,74 bitu na slovo, ruka 2 −7,41 / −7,28, ruka 3 −7,46 / −7,43. (3) okna za zobáčky z −0,24 až +1,51 proti náhodným oknům. Kontrola neprošla: plant (30 % slov se začátkem položky prstence 1) z 1,21 a 1,37, práh 3."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Začátky slov z prstence 1 a zobáčky jako teleporty (I233)"
fakta = []
soubory = ["word_start_beaks_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Začátky slov z prstence 1 a zobáčky jako teleporty (I233)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [word_start_beaks_run.txt](word_start_beaks_run.txt).
