# 2026-10-26 e_state_mark

```toml
jmeno = "e_state_mark"
datum = 2026-10-26
datum_zdroj = "git: commit 4f17fa87, který přidal nejstarší soubor"
rodina = ""
co = "Is the number of e in a word a property of the page EVERYWHERE in the word, or only at the high sign?"
otazka = "Is the number of e in a word a property of the page EVERYWHERE in the word, or only at the high sign?"
mira = "plug-in I(number of e; page | key) in bits (page_e_given_skeleton.conditional_mi), only keys with >= 2 values and >= 2 pages in the hand; the number of e capped at 4 (I202's cap). (a) every word: number of e | skeleton. The verdict A. (b) the same tokens: cross-word correlation of the page (page_e_given_skeleton.cross_word_correlation, I202 / I218): two tokens of one page with different skeletons, product of their shifts from their skeleton's mean, over the mean square shift. The verdict B (separate registration, same tokens). (c) parts, each its own registration: C1 at the high sign (words with a high sign; e at the sign | skeleton, e of the frame); C2 frame of a word with a high sign (e o…"
nula = "(a)-(c) the hand's words dealt: pages permuted among the tokens of every key, NULL_DRAWS draws; excess = real - null mean, z (I202, T1(b)). (d) the numbers of e permuted inside every cell skeleton x page x first line of a paragraph (the page and the skeleton held, the line broken), NULL_DRAWS draws."
kontrola = "box.control, free flow, the T1(b) machine of bench_shape_page on the manuscript itself: in each hand the numbers of e dealt among the tokens of every key (nothing of the page left), then planted and 4 % scribal slips (a token takes another value of its key). \"page 0.2\" / \"page 0.4\": every page draws a preferred number of e uniformly from the hand's values; in that share of the tokens whose key has it and where it is not the key's dominant value, the token takes it (bench_shape_page.page_plant, minority). \"skeleton 0.4\": every key draws a preferred non-dominant value and takes it in 0.4 of its tokens (bound to the word, no page): a negative, as is \"0 dealt\". (d): \"line 0.4\" / \"line 0.8\" the…"
skript = "scripts/analysis/stranka/e_state_mark.py"
skripty = ["scripts/analysis/stranka/e_state_mark.py"]
commit = "4f17fa87"
verdikt = "platí"
vysledek = "I219: Počet `e` ve slově se mění se stránkou všude, nejen u vysokého znaku, nezávisle na kostře slova a bez vazby na sousedy nad stránku. Sedí to na kolo nastavené pro každou stránku jinak; odkud `e` je (z řady / prstence 4 přes algoritmus a slovo otevřeného textu, nebo psané mimo kusy), data nerozliší. (I(počet `e`; stránka | kostra) z 9,9 / 11,0 / 10,3; korelace stránky z 23,8 / 31,6 / 32,1; bez vysokého znaku 8,0 / 12,3 / 6,3; začátek slova 9,7 / 9,2 / 7,3; u vysokého znaku 3,5 / 5,8 / 6,2; sousedé −1,3 / −0,4 / −0,3 (síla 0,85–0,98))"
zdroj_vysledku = "docs/fakta/fakta.toml I219"
fakta = ["I219"]
soubory = ["e_state_mark_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Is the number of e in a word a property of the page EVERYWHERE in the word, or only at the high sign?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [e_state_mark_run.txt](e_state_mark_run.txt).
