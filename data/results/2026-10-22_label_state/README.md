# 2026-10-22 label_state

```toml
jmeno = "label_state"
datum = 2026-10-22
datum_zdroj = "git: commit 516f411d, který přidal nejstarší soubor"
rodina = ""
co = "Popisky a šifra se stavem (I161)"
otazka = "Do the labels need a cipher with state? (RemoteFox, 22 Oct 2026: in the labels the same word stands at different things and different words at the same thing, so the same cipher word must mean different things on different pages, and then equality of words, even of a wheel word against the text, means nothing.)"
mira = "on a set of labels (the same code on the manuscript and on every simulated set): types distinct label words within_share share of pairs of equal words that stand on one page (W / (W + X)) cross_section share of cross-page pairs of equal words whose pages are of different sections kind_same share of cross-page pairs of equal words (both at a concrete kind) at the same kind multi_kind words that stand at two concrete kinds or more sign_excess words shared by the two pages of one sign minus the mean shared by two pages of different signs (zodiac only)"
nula = "for the manuscript alone: the words shuffled among all label places, SHUFFLES times (keeps the words and the places, breaks page and kind; its spread is the scale of the fit). Control: for every text, one planted set from every machine at its fitted setting is classified against the sets of all other texts (sum of squared z over the measures); the planted machine must come out first. Nothing is merged but what the canon reads as one."
kontrola = "nezapsáno"
skript = "scripts/analysis/popisky/label_state.py"
skripty = ["scripts/analysis/popisky/label_state.py"]
commit = "516f411d"
verdikt = "popisky stav nepotřebují / platí"
vysledek = "popisky stav nepotřebují. Rukopis je nejblíž stroji bez stavu (vzdálenost 6,1 proti 12,3 stav po oddílu, 19,8 po stránce, 34,5 volba po výskytu; 433 dobových textů, kontrola 72 až 95 % správně). Stejné slovo u různých druhů věcí stav nedokazuje: stroj bez stavu ho dá víc (72,8 ± 12,9 slov proti 53). Stav po stránce a volba po výskytu vyvráceny (stejná slova na různých stránkách u stejného druhu 0,441 proti 0,336 a 0,335). Stav nulovaný na začátku řádku popisky vyvrátit nemohou: popisek stojí sám na řádku, takže takový stroj je pro popisky bez stavu. · I161: Popisky šifru se stavem nepotřebují: stejné slovo u různých věcí stav nedokazuje, stav po stránce a volba po výskytu vyvráceny; stav nulovaný na začátku řádku popisky vyvrátit nemohou (vzdálenost rukopisu: bez stavu 6,1, oddíl 12,3, stránka 19,8, výskyt 34,5; slov u více druhů 53 proti 72,8 ± 12,9 bez stavu; stejný druh 0,441 proti 0,336 (stránka) a 0,335 (výskyt))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Popisky a šifra se stavem (I161); docs/fakta/fakta.toml I161"
fakta = ["I161"]
soubory = ["label_state_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Popisky a šifra se stavem (I161)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [label_state_run.txt](label_state_run.txt).
