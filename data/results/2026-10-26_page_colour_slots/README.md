# 2026-10-26 page_colour_slots

```toml
jmeno = "page_colour_slots"
datum = 2026-10-26
datum_zdroj = "git: commit 9616e679, který přidal nejstarší soubor"
rodina = ""
co = "Kde bydlí barva stránky: rám, nebo jádro (I201)"
otazka = "Where in the word does the colour of the page live: in the frame (start + end) or in the core?"
mira = "word_order_operations.page_colour, imported unchanged, on the text with every word replaced by one of its parts (whole / start / end / frame / core); the measure picks the three commonest units of that part. Null of the place the same number of units per word picked at random places of the word (RANDOM_SPLITS draws): \"rnd frame\" has as many units as the frame, \"rnd core\" as the core. A colour spread evenly over the word gives frame = rnd frame and core = rnd core; a colour in the frame gives frame > rnd frame and core < rnd core, a colour in the core the opposite. The excess frame - rnd frame and core - rnd core is the verdict. Null of the page the manuscript's words dealt across the hand (…"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/analysis/stranka/page_colour_slots.py"
skripty = ["scripts/analysis/stranka/page_colour_slots.py"]
commit = "9616e679"
verdikt = "platí"
vysledek = "platí, stránka mění jádro mimo cestu přes rám. Barva leží v rámu i v jádru ve všech rukou; po přeházení jader mezi slovy se stejným předním rámem zůstane z barvy jádra jen 0,20 až 0,26, přesně tolik, kolik přenese kanál přední rám ↔ jádro (0,18 bitu). Stránka volí hlavně, jestli je šibenice holá, nebo s `e`, a kolik `e`. Ruce se liší: ruka 1 přední rám a jádro, ruka 2 jádro, ruka 3 zadní rám. · I201: Barva stránky leží v rámu i v jádru slova; stránka mění jádro mimo cestu přes rám; zda jako nastavení, nebo jako slovník stránky, test nerozliší (dělení `lamac_ramstav` (přední rám / vysoký znak s běhy `e` / zadní rám), nula stránky 20 losů s branou 3× rozptyl: celá barva z +27 až +43; přebytek rámu +0,042 / +0,022 / +0,034, jádra +0,047 / +0,048 / +0,019; jádra přeházená mezi slovy se stejným předním rámem napříč rukou: barva jádra 0,131 → 0,034, 0,117 → 0,026, 0,112 → 0,023 (zůstane 0,20 až 0,26, tolik, kolik přenese kanál přední rám ↔ jádro 0,18 bitu); kontroly: nastavení v rámu s jádrem závislým na rámu podrží 0,85 / 0,82, nastavení jádra 0,08 / 0,07; ruce se liší: ruka 1 přední rám + jádro (0,135 / 0,132), ruka 2 jádro (0,118), ruka 3 zadní rám (0,162 proti přednímu 0,082; I57); stránka volí hlavně holou šibenici proti šibenici s `e` a počet `e`: jádra `k` (ruka 2 0,153; f40r 0,36 / f31r 0,01), `ke`, `kee`, `eee`, `ee`)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kde bydlí barva stránky: rám, nebo jádro (I201); docs/fakta/fakta.toml I201"
fakta = ["I201"]
soubory = ["page_colour_slots_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Kde bydlí barva stránky: rám, nebo jádro (I201)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [page_colour_slots_run.txt](page_colour_slots_run.txt).
