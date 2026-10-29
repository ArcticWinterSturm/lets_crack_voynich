# Na které podobě textu která čísla stojí (audit tabulek, 6. 10. 2026)

Zadání RemoteFox z noci na 6. 10.: co je změřené a v tabulkách, tomu se dá věřit, ale ověřit, že to stojí na posledních verzích korpusu. Od 4. 10. se měří proti vrstvenému korpusu (`scripts/corpus.py`, pět podob textu). Starší skripty čtou přepis vlastními čtenáři (`lines`, `pages`, `label_pages`, `q_marker`): text, jak je psán, bez sejmutí šumu a znaku navíc a bez řezu slitých slov.

Jak audit vznikl: tři čtenáři (agenti) prošli `docs/FAKTA.md` řádek po řádku a u každého kódu dohledali skript a čtenáře, kterým čte text. Hlavní relace namátkou ověřila deset skriptů (seznam dole). Počty řádků jsou od čtenářů a přepočítané nejsou.

## Co vyšlo

- **Z 268 řádků s kódem jich 92 stojí na vrstveném korpusu nebo je po 4. 10. přeměřených, 145 jen na textu, jak je psán, a 15 je kvalitativních nebo bez dohledatelného skriptu.** Zbytek do součtu jsou stažené závěry oddílu N.
- **Většina řádků „jen jak je psán“ měří věci, které řez slitých slov nemění:** stavbu slova, místa znaků, volné tvary, okraje řádku, tvary na skenech.
- **Rizikových řádků je šestnáct.** Stojí na nich vyloučení nebo „co víme jistě“ v `docs/archiv/KARTA_2026-10-29.md` nebo `SIFRA.md` a očištění nebo řez by číslo mohly pohnout. U žádného audit nenašel důvod čekat, že by se závěr obrátil; chybějí čísla po podobách textu.

| kód | co říká | čím je změřen | co by očištění nebo řez mohly změnit |
|---|---|---|---|
| A13, A14, A15 | slovo na deseti místech; tři svázané části; sedmnáct nastavení předního kusu | `slot_rings.py` přes `label_pages` | čísla jsou zastaralá (slova mimo vzorec 28 → 8 %, předních kusů nad 1 % 22 / 15 / 14 místo 24 / 17 / 15); směr závěru drží |
| D14, D15 | šev je sklon, ne zákon; tabulka „po kterém konci co přijde“ | `pages` | po řezu je šev silnější (0,24 → 0,35 bitu), podíly by se posunuly, směr drží |
| D18 | šev sahá za první znak | `order_beyond_seam.py` přes `lines` | A19 říká „drží a je ostřejší“, čísla po podobách chybějí |
| F4 | vazba sousedů je skoro celá na hranici slov | text, jak je psán | po řezu roste šev i návaznost, poměr se může změnit |
| G5, G6, G8, G12 | konce a koncovky mimo všechny jazykové skupiny; konec i začátek patří slovu míň než v jazycích | text, jak je psán | po řezu jsou slova kratší a vazba kusů dvojnásobná (0,33 → 0,72 bitu); čísla by se mohla posunout k jazykům |
| I10 | text stránky se k popiskům hlásí jen v lázních a slabě | text, jak je psán | podíly slov v textu se řezem mění |
| P39, P41, P43 | stránka nemá vlastní opakované slovo; opakované řady ruky 2; lokalita slov | `lines`, `lm_gain` (2. a 3. 10.) | řez mění, co je „vlastní“ slovo dokumentu; po řezu jsou čísla jen pro část (vlastní slova 0,02 až 0,04; A19) |
| P40 | žádný text nemá shluky, oblibu archu a nulovou návaznost naráz | text, jak je psán | návaznost po řezu 0,031, z části dílo řezu (C13) |

## Co s tím

- Šestnáct řádků přeměřit přes `corpus.lines(...)` ve všech pěti podobách textu; je to dluh v `TODO.md`.
- Měření z noci na 6. 10. (F22 až F26, I35) čtou vrstvený korpus v pěti podobách. B9 čte syrový přepis, protože měří volné tvary, které vrstva `merged` slučuje.

## Namátková kontrola

Skripty a čím čtou text: `topic_locality.py` (`lines`), `order_beyond_seam.py` (`lines`, `q_marker`), `word_distance.py` (`pages`), `part_attention.py` (`pages`), `facts.py` (`lines`), `slot_rings.py` (`label_pages`), `todo_rules.py` (`lines`, `label_pages`), `transposition.py` (`q_marker`), `null_readings.py` (`label_pages`), `class_seam.py` (`order_beyond_seam`). Žádný z nich nečte `corpus`.

Meze: „rizikový“ je úsudek čtenářů, ne měření. Tabulky řádek po řádku, jak je čtenáři sepsali (bez diakritiky a bez redakce), jsou v `data/results/2026-10-06_audit_korpusu/`.
