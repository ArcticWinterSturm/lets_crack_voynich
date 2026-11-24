# 2026-11-24 run_length

```toml
jmeno = "run_length"
datum = 2026-11-24
co = "S13 (zeď P10; I219, I220): délka běhu `e` a počet `i` v rodině `a` jako nosič, nebo pravopis určený okolím; kolik entropie délky zbude po sousedních jednotkách a místě ve slově, měřeno na vynechaných stránkách"
otazka = "Určí délku běhu `e` (1 / 2 / 3 / 4+) a počet `i` v rodině `a` (0 až 3) znak před, znak za a místo ve slově, nebo je to volba, kterou okolí neřekne? Co k tomu přidá stránka, zbytek slova a běh předchozího slova v řádku?"
mira = "Křížová entropie délky na vynechaných stránkách (model na každé druhé stránce, počty s ústupem na kratší okolí, obě strany); free share = H(L | před, za, místo) / H(L). Vedle: I(L; stránka | okolí), I(L; zbytek slova | okolí), I(L; délka běhu předchozího slova v řádku | okolí) jako přebytek nad nulou a z."
nula = "délky rozdané znovu mezi běhy téhož okolí (před, za, místo ve slově) přes celý text, 200 losů"
kontrola = "registrace box.control předem (sha 02e538a1…, 05:01:34Z), pravidlo free share >= 0.5 u běhů `e` v kanonu; planty na bězích ZL A / B (běhy a okolí zachované, délky nastavené): nosič (délka = 1 + index latinského písmene mod 3) free share 1,03 až 1,07, 4 ze 4; pravopis (nejčastější délka okolí) 0,05 až 0,16, 0 ze 4; nastavení stránky (pravopis + na každé stránce třetina okolí s vlastní délkou) page z 30 až 140, 4 ze 4; prošla. Sonda předtím (775c6c15) měla kontrolu stránky špatně (free share místo page z), viz changes v registraci"
skript = "workbench/b0/2026-11-24_znak/run_length.py (common.py); první slovo řádku line_start_runs.py"
commit = "viz git log"
verdikt = "platí (s mezí): sousedé a místo ve slově řeknou o délce běhu `e` málo (free share 0,84 až 0,96 kanon, 0,74 až 0,88 ee), o počtu `i` víc (0,50 až 0,57); volná je délka za vysokým znakem, za `ch`/`sh` je skoro vždy jedno `e`; v B nese délka stránku, předchozí běh v řádku a začátek řádku"
vysledek = "e kanon free share jeho stránky / A / B 1,19 / 0,96 / 0,84 (H(L) 0,87 / 1,03 / 1,04 bitu), ruce 1 / 2 / 3 0,96 / 0,89 / 0,85; page z 1,3 / 0,6 / 8,8, zbytek slova z 0,1 / 0,4 / 3,1, předchozí běh v řádku z −0,6 / 0,3 / 3,5; e ee free share 0,95 / 0,87 / 0,76, page z 2,8 / 9,9 / 14,7, předchozí běh 7,9 (A); i free share 0,70 / 0,54 / 0,50, page z 0,4 / 0,8 / 18,0; za `ch` před `d` 1 508 / 123 běhů o 1 / 2 `e` (B), za `k` před `y` 202 / 592 / 81; běh 2+ za `k`/`t` v prvním slově řádku B 0,146 nad ostatními slovy (z +5,5), A +0,10 (z +2,0), jen mezi běhy o 1+ `e`; mezi všemi slovy s `k`/`t` (běh 0 počítaný) B +0,029, A −0,029"
fakta = ["I382"]
soubory = ["run_length_run.txt", "line_start_runs_run.txt", "first_word_defs_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree znak_1124), 24. 11. 2026"
```

**Otázka.** Agentka kola (`odstup.md`, S13, zeď P10) na jeho pokyn 24. 11. 2026: „nevydej se jen jednim smerem, dohlidni at se vyzokusi vsechny“. Kanon dnes bere běh `e` jako opakovaný znak a počet `i` mimo rodinu `a` neřeší. I219 a I220 ukázaly, že počet `e` a `i` jde se stránkou. Tady se ptám, kolik o délce řekne nejbližší okolí.

**Výsledek.**

- **Délku běhu `e` sousedé skoro neurčí.** Na vynechaných stránkách ubere okolí (před, za, místo ve slově) jen 4 až 16 % entropie délky: free share A 0,96, B 0,84. Zasazený nosič má 1,03 až 1,07, pravopis 0,05 až 0,16. U počtu `i` v rodině `a` ubere okolí (hlavně konec `n` / `r`) polovinu: 0,50 až 0,57.
- **Volnost sedí za vysokým znakem, ne všude** (`run_length_run.txt`, CONTEXTS):
  - za `ch`/`sh` je běh skoro vždy jedno `e`: B `ch_d` 1 508 / 123, `ch_o` 568 / 79; A `ch_o` 393 / 27; entropie 0,2 až 0,6 bitu;
  - za `k`/`t` se délka mění: B `k_d` 651 / 718 / 35, `k_y` 202 / 592 / 81; A `k_y` 85 / 163 / 19; entropie 0,9 až 1,26 bitu.
- **Co délku nese nad okolí (B, kanon):**
  - stránka z 8,8 (ruce 2 a 3 z 6,1 a 5,2; v A z 0,6), tedy I219 i po započtení sousedů;
  - předchozí běh v řádku z 3,5 (žvatlání, I213);
  - zbytek slova z 3,1.

  Ve čtení ee (`ch` = `ee`) je všechno silnější a předchozí běh nese i v A (z 7,9).
- **Začátek řádku** (`line_start_runs_run.txt`, popis s nulou délek rozdaných v témž okolí): v prvním slově řádku je běh 2+ za `k`/`t` častější. B: o 0,146 (z +5,5), například `k_d` 0,70 proti 0,52 a `k_o` 0,64 proti 0,45. A: o 0,10 (z +2,0). Jeho stránky: 0,06 (z +0,1, jen 81 běhů).

**Ukázka f66r** (jeho čtení), běhy mezi `k` a `o`:

| lokus | slovo v řádku | slovo | běh |
|---|---|---|---|
| f66r.54 | 1 | `qokeeody` | 2 |
| f66r.54 | 2 | `qokeody` | 1 |
| f66r.54 | 3 | `qokeody` | 1 |
| f66r.54 | 6 | `qokeeody` | 2 |
| f66r.55 | 1 | `ykeeody` | 2 |
| f66r.55 | 3 | `okeody` | 1 |
| f66r.55 | 4 | `chekeody` | 1 |

Mezi `k` a `d`: `okedy` 1 (f66r.51, f66r.54), `qokeedy` a `qokeedar` 2 (f66r.51), `qokedy` 1 (f66r.76).

Okolí, stránka i řádek jsou u `qokeeody` a `qokeody` stejné, takže o jedničku nerozhodne nic z měřeného okolí. Neurčí to ani předchozí běh: po 2 přijde 1, po 1 přijde 1 i 2. Dvě `e` stojí na prvním slově obou řádků (f66r.54 a .55) a na šestém slově f66r.54.

**Nová hypotéza z anomálie.** Délka běhu `e` za vysokým znakem je volná vůči okolí, ale v B jde s prvním slovem řádku (z +5,5), se stránkou a s předchozím během. Hypotéza: počet `e` za vysokým znakem je stav nesený řádkem (S11, řádek jako jednotka). Na začátku řádku se stav nastaví („dlouhý“) a během řádku se vrací, jako by se kolo po slově posunulo o krok zpátky. Zkusit: délka běhu podle pořadí slova v řádku (1., 2., 3., …) a podle vzdálenosti od posledního dlouhého běhu, s nulou míchání slov uvnitř řádku.

**Osy, které rozhodla subagentka (ne on):**
- okolí = jednotka před, jednotka za, místo ve slově (0, 1, 2, 3+);
- délky 4+ sloučené;
- `i` jen v rodině `a` (holé `i` mimo ni vynechané), konec jednotky (`n r l m`) jako část okolí;
- vynechávání po každé druhé stránce s ústupem β = 2;
- free share ≥ 0,5 jako hranice „volné“ (nosič i nastavení stránky jsou volné vůči sousedům; rozliší je míra stránky).

**Rozpor s `line_plan` (d), vyřešený** (`first_word_defs_run.txt`, `workbench/b0/2026-11-24_znak/first_word_defs.py`). Obě sondy se mění po jednom rozdílu na stejném textu, se stejnou nulou (slova v řádku či kusu přeházená, 200 losů).

| krok | definice | B | A |
|---|---|---|---|
| D0 | moje: běhy mezi `k`/`t` a `o`/`y`/`d`, řádky, první slovo proti všem ostatním | +0,146 (z +5,9) | +0,103 (z +2,2) |
| D1 | každý běh hned za `k`/`t` | +0,128 (z +4,7) | +0,102 (z +2,1) |
| D2 | D1, proti vnitřním slovům (bez posledního) | +0,124 (z +5,4) | +0,092 (z +2,2) |
| D3 | D2, kusy řádku (`word.part`) místo řádků | +0,104 (z +4,8) | +0,100 (z +2,6) |
| D4 | `meze_e_run`: slova s `k`/`t`, běh za prvním `k`/`t`, **běh 0 se počítá**, kusy, proti vnitřním | +0,029 (z +2,8) | −0,029 (z −0,6) |
| D4' | D4 jen u slov, kde za `k`/`t` aspoň jedno `e` je | +0,108 (z +5,5) | +0,107 (z +2,4) |

- **Rozdíl dělá jediná věc: slova s `k`/`t` bez `e` za ním.** D4 je počítá jako 0, moje sonda je vynechává. Takových slov je 58 až 61 %, v prvním slově B o něco víc (0,61 proti 0,58). Příklady prvních slov řádků v B, která D4 počítá jako 0 a D0 vůbec: `psheoky` (f26r.1), `tchedy` (f26v.8), `qotar` (f31r.4), `tol` (f31r.10), `ytchedy` (f33r.2), `taiin` (f33r.4).
- Řádky proti kusům, vnitřní proti všem ostatním a podmínka na znak za během hýbou číslem jen o 0,02 až 0,04.
- Jednotky jsou v obou sondách stejné: kanon, `ch` jednotka (ne `ee`), lavice `ckh`/`cth` není `k`/`t`. Ani jedna sonda neubírá znak navíc na začátku řádku.
- **Které číslo platí pro kterou otázku:**
  - „Když za vysokým znakem běh `e` je, je v prvním slově delší?“ Ano: B +0,10 až +0,15 (z 4,7 až 5,9), A +0,09 až +0,11 (z 2,1 až 2,6, hraniční), jeho stránky nic (z 0,2, 116 běhů). Platí moje číslo, i v definici D4'.
  - „Má slovo s vysokým znakem v prvním slově řádku častěji dvě a víc `e` hned za ním?“ Skoro ne: B +0,029 (z 2,8), A −0,029. Platí číslo `line_plan` (d). První slovo totiž má o něco častěji žádné `e`.
  - Obojí dohromady: první slovo v B je spíš na krajích (žádné `e`, nebo dlouhý běh), ne prostě „víc `e`“.
- **Podle místa v řádku** (D4', podíl 2+ na 1. až 6. slově): B 0,65 / 0,57 / 0,55 / 0,54 / 0,50 / 0,53 klesá od prvního slova; A 0,53 / 0,51 / 0,37 / 0,33 / 0,42 / 0,42, tedy první a druhé slovo vysoko, pak skok dolů. „Nejvyšší má druhé slovo“ z `line_plan` je u D4 v A a na jeho stránkách (0,09 / 0,14 a 0,09 / 0,21), tedy ve verzi s nulami.
- Moje sonda chybu nemá, jen odpovídá na podmíněnou otázku; v hlavičce a výsledku výš je to teď řečeno. Dřívější z +5,5 byl s nulou délek rozdaných v témž okolí, s nulou přeházených slov je to z +5,9.

**Meze:**
- „Volné vůči okolí“ neznamená nosič otevřeného textu: náhodná volba písaře dá totéž. Nosič by se poznal jen po přečtení.
- Na jeho stránkách je běhů málo (406) a model okolí na vynechaných stránkách prodělá (free share 1,19).
- Přebytky v bitech jsou ve výpisu jen jako z.

**Soubory:** (v této složce; skripty ve `workbench/b0/2026-11-24_znak/`) `run_length_run.txt` (registrace, kontrola, řádky, okolí, ukázka f66r), `line_start_runs_run.txt` (první slovo řádku), `first_word_defs_run.txt` (rozpor s `line_plan` (d)).
