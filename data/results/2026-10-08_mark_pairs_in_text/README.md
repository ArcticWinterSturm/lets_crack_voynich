# 2026-10-08 mark_pairs_in_text

```toml
jmeno = "mark_pairs_in_text"
datum = 2026-10-08
datum_zdroj = "git: commit c6788551, který přidal nejstarší soubor"
rodina = ""
co = "Děje se s dvojicemi značek z kola něco v textu téhož písaře?"
otazka = "Does the text of one scribe do something with the pairs of marks of the wheel of f57v that it does not do with other pairs of glyphs? (RemoteFox, hypothesis 9 of remotefox_analyza_kola.md, 8 Oct 2026)"
mira = "For every ordered pair of glyphs (a, b) that stand FLOOR times and more in the text, 56 numbers: - a next to b inside a word, as the last two glyphs of a word, as the first two glyphs of a word, on the seam (a ends a word, b starts the next one in the line), on the two edges of one word (a first, b last), the first glyphs of two words in a row, the last glyphs of two words in a row, the first glyphs of two lines one under the other, the first and the last glyph of a line; each as log2 of seen against the product of the two margins, in both orders. A pair has a number when EXPECTED are expected or RARE are seen; - inside a word, the seam and the edges again as a difference between a place an…"
nula = "A pair is ranked among the pairs of glyphs that are about as common (within FREQ times) and stand at like places of the word (the shares start / inside / end / alone differ by PLACE at most); the rank is a share between 0 and 1. The pairs of the wheel as a group: the mean share (level) and the mean distance of the share from the middle (spread), against the same set of pairs moved onto other glyphs (every glyph of the set replaced by another glyph of the text, the same one in all the pairs), DEALS times. That keeps how the pairs of the set share glyphs. The margins hold what is known: the frequencies of glyphs at the edges of words, the seam, the first word of a line and the first line of a…"
kontrola = "The rules of a set of pairs are planted in the text of hand 1: in a share of the lines (or pages, or first lines of paragraphs) a rule is followed KEPT of the times. Two sets: the pairs of the wheel themselves (would the test see the wheel if its pairs were rules of that strength?) and the wheel moved onto like glyphs (a false wheel). Every measure has its own plant. The plant starts at a fifth of the units; when the measure sees it (the median p of the level or of the spread under SAW), a twentieth is tried, otherwise the whole (half of the pages). Shown: the set on the text as it is, on the planted text, and on the planted text with its words dealt anew among the places (where the measure…"
skript = "scripts/archive/analysis/mark_pairs_in_text.py"
skripty = ["scripts/archive/analysis/mark_pairs_in_text.py"]
commit = "c6788551"
verdikt = "slabé / s výhradou"
vysledek = "slabé. Text nedělá s dvojicemi z kola nic, co by nedělal s jinými dvojicemi podobných znaků, až na to, že oba znaky stojí ve slovech vedle sebe (`ol`, `ok`, `od`, `ar`): hladina 0,74 až 0,79 u ruky 1 (p 0,004 až 0,036), 0,74 až 0,77 u ruky 2, celý text 0,68 až 0,76. Psané pořadí se od obráceného neliší (p 0,17 až 0,85); rozdíl ruky 1 proti rukám 2 a 3 test nerozliší. · I76: Dvojice značek z kola f57v jsou v textu sousedé uvnitř slov, v obou pořadích; jestli víc u ruky 1, test nerozliší; jako záměna, šev ani oblek nevybočují (slabé) (56 měr × 2 sady (kolo, f66r) × 5 textů × 6 podob, 5 951 políček, 1 288 rodin; proti dvojicím podobně častých znaků. Vedle sebe ve slově v psaném pořadí: hladina 0,74 až 0,79 u ruky 1 (p 0,004 až 0,036), 0,74 až 0,77 u ruky 2, 0,70 až 0,75 u ruky 3, 0,68 až 0,76 v celém textu; jediná míra, která drží v šesti podobách; byla jmenovaná v předpovědi, takže se nenásobí (mezi všemi 1 288 rodinami by nepřežila); proti falešným kolům jen z podobných znaků 0,0 až 0,7 % u rukou 1 a 2; psané minus obrácené pořadí p 0,17 až 0,85 (obojí recenze, vlastní počet). Ruka 1: `ol` 1 970 proti 572,1, `ok` 1 169 proti 384,5, `od` 886 proti 300,8, `ar` 504 proti 177,4. Ruka 1 minus ruka 2: −0,02 až +0,05 (p 0,598 až 0,814; bez síly: pravidlo zasazené do pětiny řádků ruky 1 dá +0,10, p 0,231). Šev 0,66 až 0,73 (p 0,077 až 0,183). Stopa: skupiny z f66r se ve slovech zastupují (záměna kdekoli 0,68 až 0,77 v celém textu, ruka 3 medián p 0,025; nepředpovězeno))"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Děje se s dvojicemi značek z kola něco v textu téhož písaře?; docs/fakta/fakta.toml I76"
fakta = ["I76"]
soubory = ["mark_pairs_in_text_run.txt", "mark_pairs_in_text_run_first.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Děje se s dvojicemi značek z kola něco v textu téhož písaře?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [mark_pairs_in_text_run.txt](mark_pairs_in_text_run.txt), [mark_pairs_in_text_run_first.txt](mark_pairs_in_text_run_first.txt).
