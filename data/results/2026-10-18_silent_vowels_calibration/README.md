# 2026-10-18 silent_vowels_calibration

```toml
jmeno = "silent_vowels_calibration"
datum = 2026-10-18
datum_zdroj = "git: commit f0e2509a, který přidal nejstarší soubor"
rodina = ""
co = "Tichá písmena pro patro 3 kostry: latinka bez samohlásek (I132)"
otazka = "Scribes left out vowels only now and then, not all of them. Do the plain models without a silent set still see such a text as a language?"
mira = "nezapsáno"
nula = "per model and text the 5 % quantile of the bits over DRAWS shuffles of the same letters (language_model.threshold); the text is above the threshold (looks like a language) when its bits are below it. Margin = threshold - bits."
kontrola = "p = 0 under (a) and (b) must be well below its threshold (the detectors work on the full text). Prediction (before the run): p = 0.1 still clearly a language for both, p = 0.3 still below the threshold with a smaller margin, p = 0.6 near or at the threshold for (b), still below for (a); p = 1 without the set barely or not, with the set clearly."
skript = "scripts/archive/analysis/silent_vowels_calibration.py"
skripty = ["scripts/archive/analysis/silent_vowels_calibration.py"]
commit = "f0e2509a"
verdikt = "platí"
vysledek = "platí. S tichou sadou samohlásek kontrola prošla ve 12 ze 13 podob švu (písmen správně 31 až 57 %, bity na lichých stránkách 2,76 až 3,26 proti nejnižší nule 2,90 až 3,43; neprošlo `seamrevov80`, 45 % písmen, odstup od nuly ruky pod 0,05). Bez sady tentýž zasazený text neprošel v žádném ze 4 změřených švů (písmen správně 2 až 13 %). Kalibrace na 4 000 písmenech latiny drženě stranou: oba detektory bez sady drží text jako jazyk i při vypadávání každé samohlásky s pravděpodobností 0,1 / 0,3 / 0,6 (odstup od 5% kvantilu nul trigram +1,16 / +0,96 / +0,69, bigramy patra 3 +0,95 / +0,85 / +0,72 proti +1,24 / +0,99 bez vypadávání) a i bez všech samohlásek (+0,29 / +0,59); se sadou při úplném vypuštění +0,38 / +0,30. Řídké vypadávání tedy sadu nepotřebuje, plné vypuštění rozbije čtení písmen bez sady, ne samotný detektor jazyka. · I132: Patro 3 kostry pozná latinku bez samohlásek jen s tichou sadou: kontrola s `--silent vowels` 12 ze 13 švů (písmen správně 31 až 57 %), bez sady 0 ze 4 (2 až 13 %); detektor bez sady drží latinu jako jazyk i při vypadávání samohlásek 0,1 / 0,3 / 0,6 / 1 (odstup trigram +1,16 / +0,96 / +0,69 / +0,29, bigramy +0,95 / +0,85 / +0,72 / +0,59) (jedno zařízení `k2c23copy4wholernearest` g2-4 B, latina, nearest; běh bez sady zkrácený na 4 ze 13)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Tichá písmena pro patro 3 kostry: latinka bez samohlásek (I132); docs/fakta/fakta.toml I132"
fakta = ["I132"]
soubory = ["silent_vowels_calibration_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Tichá písmena pro patro 3 kostry: latinka bez samohlásek (I132)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [silent_vowels_calibration_run.txt](silent_vowels_calibration_run.txt).
