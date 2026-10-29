# 2026-10-18 kostra_alphabet_silent_vowels

```toml
jmeno = "kostra_alphabet_silent_vowels"
datum = 2026-10-18
datum_zdroj = "git: commit f0e2509a, který přidal nejstarší soubor"
rodina = "kostra_alphabet"
co = "Tichá písmena pro patro 3 kostry: latinka bez samohlásek (I132)"
otazka = "Floor 3 of the stateful breaker with the skeleton of the wheel (kostra.py): the alphabet on the row. The key is not searched: the Latin letters stand on the row of seventeen of ring 2 in alphabetical order (remotefox_teorie.md, \"Latin on the row\": `a b c d e f g i l m n o p r s t v`, place k = the k-th letter), so a configuration that floors 1 and 2 left standing either decodes the manuscript into a language or it does not. Exhaustive: every alphabet variant, both orientations, every offset of the page settings."
mira = "nezapsáno"
nula = "every null gets the same 14008 attempts (prescore, TOP by Viterbi), chosen on its own even pages, scored on its own odd pages: the unwinding on NULL_WHEELS shuffled wheels (lamac_sito.shuffled_wheel) with the same readings, and the real unwinding with as many random orders of the alphabets' letters on the row. Stands out = even, odd and every hand's odd below every null's by MARGIN. Not standing out rules nothing out unless the branch's control passed."
kontrola = "per branch (turn x empty x seam; pf, rs asis, q strip): the language's held-out text in BASE, enciphered with the row key (letter at place k, copy drawn per letter) into CONTROL_PAGES pages of the form, judged the same way: it must stand out and the Viterbi path of the chosen reading must read RIGHT of the written letters of the odd pages as their true letter (from the truth of the encipherment)."
skript = "scripts/archive/kostra_alphabet.py"
skripty = ["scripts/archive/kostra_alphabet.py"]
commit = "f0e2509a"
verdikt = "platí"
vysledek = "platí. S tichou sadou samohlásek kontrola prošla ve 12 ze 13 podob švu (písmen správně 31 až 57 %, bity na lichých stránkách 2,76 až 3,26 proti nejnižší nule 2,90 až 3,43; neprošlo `seamrevov80`, 45 % písmen, odstup od nuly ruky pod 0,05). Bez sady tentýž zasazený text neprošel v žádném ze 4 změřených švů (písmen správně 2 až 13 %). Kalibrace na 4 000 písmenech latiny drženě stranou: oba detektory bez sady drží text jako jazyk i při vypadávání každé samohlásky s pravděpodobností 0,1 / 0,3 / 0,6 (odstup od 5% kvantilu nul trigram +1,16 / +0,96 / +0,69, bigramy patra 3 +0,95 / +0,85 / +0,72 proti +1,24 / +0,99 bez vypadávání) a i bez všech samohlásek (+0,29 / +0,59); se sadou při úplném vypuštění +0,38 / +0,30. Řídké vypadávání tedy sadu nepotřebuje, plné vypuštění rozbije čtení písmen bez sady, ne samotný detektor jazyka."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Tichá písmena pro patro 3 kostry: latinka bez samohlásek (I132)"
fakta = []
soubory = ["kostra_alphabet_silent_vowels_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Tichá písmena pro patro 3 kostry: latinka bez samohlásek (I132)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_alphabet_silent_vowels_run.txt](kostra_alphabet_silent_vowels_run.txt).
