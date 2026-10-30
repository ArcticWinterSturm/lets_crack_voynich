# 2026-10-26 wheel_atlas_page_turn

```toml
jmeno = "wheel_atlas_page_turn"
datum = 2026-10-26
datum_zdroj = "git: commit 8f3a8622, který přidal nejstarší soubor"
rodina = ""
co = "Jeden posun řady na stránku nad atlasem (I198)"
otazka = "The atlas (wheel_atlas.py) and the shared rules over it (wheel_atlas_rules.py) found no relation between the pieces of a word that holds across the words of f66r or of the book more than on a shuffled wheel. A turn set per page is weaker: every page may have its own offset k between the disks. For every word the row deltas k (places of the row of seventeen between the places of consecutive pieces, k in -8..8 but 0) some decomposition can satisfy for all its pairs; for every page the share of its tokens whose word admits one common k, the best k of the page."
mira = "Per page: best share = max over k of (tokens whose word admits k) / (tokens whose word admits any k). Token-weighted mean over the pages of a hand and of the book, the distribution of the pages' best k, the mean number of deltas a word admits (the permissiveness of the test). Words: the 200 commonest written words of the book (wheel_atlas.top_words, RemoteFox's reading where he has read the page), their tokens in the paragraph text (corpus.tokens, kind P, not unreadable); pages with MIN_TOKENS such tokens or more. Two passes: single letters allowed (every sign stands on the wheel 5 times and more, so a word admits most deltas and a common k is cheap) and pieces of two units and more only (t…"
nula = "Two. A: the tokens dealt to the pages anew within each hand (page sizes and the hand's word counts kept, the wheel untouched): breaks which words a page has. B: the words' sets of deltas permuted among the words (every page keeps its own words and their counts, the wheel's geometry is cut loose from the word): breaks only the tie between a word and its deltas, and so keeps what a page's own vocabulary alone gives to a common k (a page that repeats a few words has a high best share under any assignment of deltas). The verdict needs the real pages above both, DRAWS draws each; z against each."
kontrola = "A plant: for a share PLANT_SHARE of every page's tokens the word is redrawn among the words that admit a k drawn for that page (one k per page), the rest kept; its mean best share must lie above the null by z >= 3 in both passes. A plant with the share 0: equal to the real text. Prediction (written before the run) nothing above the null in either pass: the atlas's relations carry nothing across words (wheel_atlas_rules), and a common k per page adds a constraint, so the real pages share one k as often as pages of words dealt at random. With letters the best share is near 1 for real and null alike."
skript = "scripts/analysis/kolo/wheel_atlas_page_turn.py"
skripty = ["scripts/analysis/kolo/wheel_atlas_page_turn.py"]
commit = "8f3a8622"
verdikt = "ne"
vysledek = "ne. Podíl tokenů stránky, které sdílejí jeden posun, je 0,81 s písmeny / 0,63 bez, proti 0,80 ± 0,03 / 0,58 ± 0,02, když se posuny permutují mezi slovy a slovník stránky zůstane (z 0,6 / 2,3). Nula, která rozdává tokeny po stránkách, dá z 9,6 / 8,7, ale měří slovník stránky, ne kolo; zasazený posun u poloviny slov projde obě nuly (z 3,8 / 12,7). · I198: Jeden posun řady na stránku nad atlasem kola (vnější kolo nastavené po stránkách jako posun řady): ne (podíl tokenů stránky sdílejících jeden posun 0,81 s písmeny / 0,63 bez proti 0,80 ± 0,03 / 0,58 ± 0,02 s posuny permutovanými mezi slovy (z 0,6 / 2,3); nula rozdávající tokeny po stránkách z 9,6 / 8,7 měří slovník stránky, ne kolo; plant 0,5 projde obě nuly (z 3,8 / 12,7))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Jeden posun řady na stránku nad atlasem (I198); docs/fakta/fakta.toml I198"
fakta = ["I198"]
soubory = ["wheel_atlas_page_turn_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Jeden posun řady na stránku nad atlasem (I198)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_atlas_page_turn_run.txt](wheel_atlas_page_turn_run.txt).
