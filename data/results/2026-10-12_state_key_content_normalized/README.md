# 2026-10-12 state_key_content_normalized

```toml
jmeno = "state_key_content_normalized"
datum = 2026-10-12
datum_zdroj = "git: commit 19029872, který přidal nejstarší soubor"
rodina = ""
co = "Drží se opakovaná slova stavu, a které rysy slova jsou klíč a které obsah?"
otazka = "Two tests of the state of the device within the line, state = (quarter of the line, last glyph of the word before) (RemoteFox, 12 Oct 2026: the place in the line is only the coarse part of the state, the sharp part is the seam)."
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/state_key_content.py"
skripty = ["scripts/archive/analysis/state_key_content.py"]
commit = "19029872"
verdikt = ""
vysledek = "Opakovaná slova se stavu drží skoro jen švem: celý stav 0,193 proti nule 0,172 (z +11,6), jen konec slova před 0,464 proti 0,420 (z +16,4), jen čtvrtina 0,385 proti 0,371. Klíč je začátek a vysoký znak (první glyf 0,194 bitu se koncem slova před), obsah spíš konec; nejméně vázané jsou poslední glyf (0,009), počet `e` (0,006) a koncovka (0,023)."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Drží se opakovaná slova stavu, a které rysy slova jsou klíč a které obsah?"
fakta = []
soubory = ["state_key_content_normalized_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Drží se opakovaná slova stavu, a které rysy slova jsou klíč a které obsah?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [state_key_content_normalized_run.txt](state_key_content_normalized_run.txt).
