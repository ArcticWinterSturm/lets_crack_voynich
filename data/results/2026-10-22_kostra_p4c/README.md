# 2026-10-22 kostra_p4c

```toml
[rodina]
id = "kostra_p4c"
datum = 2026-10-22
title = "kostra p4c · Rosetta f66r in the canon"
description = "the inscription of f66r (otcheodaiin | chty | ykeeschem / ykeischem) from the dictated Latin readings through every configuration of the skeleton, in the units of the canon, with the substitution table of rings 1 and 3 and at most 1 error of the scribe (wrong piece, left-out piece, slipped turn) (scripts/archive/kostra_inscription_subst.py)"
zdroj = "docs/distributed/rodiny/rodiny.toml"
listy = ["2026-10-22_kostra_p4c_candidates", "2026-10-22_kostra_p4c_candidates_nulls", "2026-10-22_kostra_p4c_candidates_shape", "2026-10-23_kostra_p4c_readback", "2026-10-23_kostra_p4c_readback_remotefox", "2026-10-23_kostra_p4c_readback_seeded", "2026-10-23_kostra_p4c_readback_seeded_remotefox", "2026-10-23_kostra_p4c_skip_readback", "2026-10-23_kostra_p4c_skip_readback_control", "2026-10-23_kostra_p4c_skip_readback_control_seeded", "2026-10-23_kostra_p4c_skip_readback_control_seeded_remotefox"]
soubory = ["kostra_p4c_jobs.txt"]
verdikt = "slabé"
vysledek = "pro zařízení `copy4proj_above` na řezu 34 ne, celek běží. Hotovo 2 082 ze 4 005 dílů (782 sloučených), 3 774 773 konfigurací. Nápis složí 2 778, všechny na `k2c34copy4proj_above*` (176 + 484 + 484) a `k4c34copy4proj_above*` (718 + 718 + 198); s nulou chyb písaře žádná a s jednou lokální chybou (špatný nebo vynechaný kus) taky žádná. Každý zásah tedy potřebuje uklouznuté otočení, rozhozený stav, který písař udělat nesmí (chyby jen lokální). Zařízení je posuvné okno přes prstenec 3: 317 až 340 různých kusů proti ~10 u ostatních; 30 čerstvých nulových tabulek skládá stejně nebo víc s p 0,26 až 0,58 na kombinaci, součet p 0,77. · slabé ne / slepé. Hotovo 4 005 ze 4 005 dílů, 5 900 544 konfigurací. Nápis složí 9 252, všechny na zařízení `copy4proj_above` na řezu 34 (`k2c34` 878 + 2 174 + 2 252, `k4c34` 3 × 1 316; 7 410 sloučených, 1 738 po slovech); s lokální chybou písaře žádná, každý zásah potřebuje uklouznuté otočení, které písař udělat nesmí. Ani 104 zásahů bez prázdných položek (8 konfigurací × 13 variant švu) nemá klíč s nulou chyb. Dešifrování pěti stránek klíči těch osmi konfigurací dá kaši: přečteno 0,646 proti nulovým tabulkám 0,606 a náhodným klíčům 0,609; jazykový model z +6,9 proti nulám +3,1 je stopa napasovaného klíče. Kontrola čtení zpět neprošla: zasazená latina zašifrovaná první konfigurací se klíčem z nápisu nepřečte (z −1,33) a ani plný klíč ji nepřečte líp než náhodný (z +0,61), takže rodina `copy4proj_above` c34 je pro čtení zpět z principu slepá."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rosetta f66r v kanonu s jednou chybou písaře, průběžně (I155); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Rosetta f66r v kanonu s jednou chybou písaře, celá (I164)"
fakta = []
vyplneno = "auto"
```

Obal rodiny: běhy jedné rodiny úloh nebo série téhož skriptu, každý ve vlastní složce.

| datum | běh | verdikt | FAKTA |
|---|---|---|---|
| 2026-10-22 | [kostra_p4c_candidates](2026-10-22_kostra_p4c_candidates/README.md) | ne | I155 |
| 2026-10-22 | [kostra_p4c_candidates_nulls](2026-10-22_kostra_p4c_candidates_nulls/README.md) | — | — |
| 2026-10-22 | [kostra_p4c_candidates_shape](2026-10-22_kostra_p4c_candidates_shape/README.md) | — | — |
| 2026-10-23 | [kostra_p4c_readback](2026-10-23_kostra_p4c_readback/README.md) | slabé | — |
| 2026-10-23 | [kostra_p4c_readback_remotefox](2026-10-23_kostra_p4c_readback_remotefox/README.md) | — | — |
| 2026-10-23 | [kostra_p4c_readback_seeded](2026-10-23_kostra_p4c_readback_seeded/README.md) | ne | I164 |
| 2026-10-23 | [kostra_p4c_readback_seeded_remotefox](2026-10-23_kostra_p4c_readback_seeded_remotefox/README.md) | ne | I164 |
| 2026-10-23 | [kostra_p4c_skip_readback](2026-10-23_kostra_p4c_skip_readback/README.md) | nerozhodnuto / s výhradou | I172 |
| 2026-10-23 | [kostra_p4c_skip_readback_control](2026-10-23_kostra_p4c_skip_readback_control/README.md) | nerozhodnuto | — |
| 2026-10-23 | [kostra_p4c_skip_readback_control_seeded](2026-10-23_kostra_p4c_skip_readback_control_seeded/README.md) | nerozhodnuto | — |
| 2026-10-23 | [kostra_p4c_skip_readback_control_seeded_remotefox](2026-10-23_kostra_p4c_skip_readback_control_seeded_remotefox/README.md) | nerozhodnuto | — |

Soubory: [kostra_p4c_jobs.txt](kostra_p4c_jobs.txt).
