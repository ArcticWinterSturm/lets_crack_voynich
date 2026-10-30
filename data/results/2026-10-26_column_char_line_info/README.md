# 2026-10-26 column_char_line_info

```toml
jmeno = "column_char_line_info"
datum = 2026-10-26
datum_zdroj = "git: commit b6144143, který přidal nejstarší soubor"
rodina = ""
co = "Znak před řádkem jako nastavení a popisky od čáry začátku (I210)"
otazka = "FAKTA A23: the extra glyph in front of a line (508 in 174 paragraphs, hands 1 2 3) goes with the first glyph of the word behind it, 0.447 bit against 0.039 shuffled. An ordinary seam explains that. If the glyph is the setting of the wheel for the line, it must tell something about the words of the whole line; if it is a word of the text (or the seam), the information ends with the first word (words do not follow each other, F1)."
mira = "I(glyph; X) in bits with the Miller-Madow correction, X a feature of a word of the line from the second word on, pairs (glyph of the line, feature of word k) pooled over the words. \"Given the first word\" is carried by null (3), which keeps what the glyph says about the first word: the measure I(glyph; X | C) itself, with C the class of the first word, sits 9 sd BELOW null (1) on the manuscript and loses a planted setting of strength 0.20 (test run: a permutation cuts glyph <-> C and that changes the bias of the sparse cells, 43 classes x 5 glyphs), so it is printed once and not used. Features, fixed before the run: first the first unit of word 2 (only k = 2) front the front frame of words 2…"
nula = "The glyphs permuted among the lines and the features left where they are, NULL_DRAWS times each: (1) among the lines of the same page (the main null: keeps page and hand, cuts glyph <-> line), (2) among the lines of the same hand across pages, (3) among the lines of the same hand with the same class C (keeps what the glyph says about the first word: the excess over it is what the glyph says beyond the first word), (4) among the lines of the same page with the same last unit of the first word (holds the seam and the colour of the page at once; added after the review of 26 Oct 2026, own random generator). Verdict per set: p = (1 + nulls >= real) / (1 + draws)."
kontrola = "A planted setting in the real text: every glyph value has a target front frame (or a target core), drawn from the eight commonest; in a marked line every word from the second on is, with probability STRENGTH, replaced by a word of the same set whose front frame (core) is the target; the glyph that drives it is a random one in PLANT_NOISE of the lines. Measured with the same code against nulls (1) and (3)."
skript = "scripts/analysis/f66r/column_char_line_info.py"
skripty = ["scripts/analysis/f66r/column_char_line_info.py"]
commit = "b6144143"
verdikt = "s výhradou"
vysledek = "znak před řádkem nerozlišitelný za švem, s náznakem u první jednotky 2. slova (+3,2 sd); popisky od čáry začátku nepodporuje, slabé. Rámy 2. slova a od 3. slova dál nic. Pod nulou (4) stránka × poslední jednotka prvního slova (drží šev i stránku): S +0,055 bitu, +3,5 sd, p 0,002; S3 +1,4 sd, p 0,089; nadbytek nese jen první jednotka 2. slova (+0,042 bitu, +3,2 sd), přední rám 2. slova klesl z +3,5 sd (nula stránky) na +1,2, zbytek profilu ≤ +1,6. Kontrola proti nule (4) prošla (síla 0,10 přední rám S +4,5, S3 +3,0; jádro S +3,4, S3 +3,5; síla 0,05 S3 +2,8 / +1,9). Pod slabšími nulami: S +5,1 sd (stránka), +3,9 sd (ruka × třída prvního slova). Otevřené: náznak nejlevněji vysvětlí cesta znak → začátek 1. slova (A23, 0,45 bitu) → začátek 2. slova (žvatlání, 17 až 21 % blízkých sousedních dvojic), kterou nula stránka × poslední jednotka nedrží; nula stránka × první × poslední jednotka by ji zavřela, ale s 508 řádky by skoro nic nepohnula; plochý zbytek (+1 až +1,6) nečíst. Stroj vlny 1 s nastavením ze znaku nesmí dát víc: když obarví celý řádek, znak není jeho nastavení, nebo krok řídí text. f66r (32 řádků, plant 0,20 nenalezen) a f49v (26 řádků) samy pod rozlišením. Popisky: nepodporuje, slabé; podíl `l d r k t` za `o` popisky 0,765, slova v `o` uprostřed řádku 0,767, nula 0,838 ± 0,014 (leží nad obojím). · I210: Znak navíc před řádkem (A23): nerozlišitelné za švem, s náznakem u první jednotky 2. slova (+3,2 sd); f66r a f49v samy pod rozlišením. Otevřené: náznak nejlevněji vysv…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Znak před řádkem jako nastavení a popisky od čáry začátku (I210); docs/fakta/fakta.toml I210"
fakta = ["I210"]
soubory = ["column_char_line_info_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Znak před řádkem jako nastavení a popisky od čáry začátku (I210)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [column_char_line_info_run.txt](column_char_line_info_run.txt).
