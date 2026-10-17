# Kostra p2, míra v2 (17. 10. 2026)

Verdikt: kontroly prošly (plant nad všemi 19 nulami ve všech 32 větvích, pokrytí 1,00), krok kola v části větví neurčen; rukopis slabé (max-statistika nic, kontrola v režimu rukopisu chybí): max-statistika přes změřené kroky dá nejlépe c3first1 1 nulu z 19 ≤ rukopis (p ≈ 0,10 na zařízení, ze 4 zařízení), ostatní 6 až 19. Mez: kontrola prošla jen při pokrytí 1,0, rukopis se parsuje z 20 až 37 %; 3 až 4 kroky na zařízení místo všech 68/59, 19 nul (nejmenší p 0,05).

Pozor: „4,12 proti nulám 4,73 až 4,82“ z mezihlášení je kontrola (plant c3whole, vword seamnone), ne rukopis.

Zařízení: c3whole = k2c23 copy3 whole e0, c3first1 = copy3 first1 e1, c4above = copy4 proj_above e1, signs = k4c34 signs2 e0 (vše g2-4, form B, reach nearest). Skript: `m2_try_96cb5c7c.py`.

## Kontroly

Bity na písmeno plantu, (rozpětí 19 nul), power = podíl ze 4 špatných kroků, které správný krok porazí.

| větev | c3whole | c3first1 | c4above | signs |
|---|---|---|---|---|
| 0 vword none | 4,12 (4,73 až 4,82) 4/4 | 2,85 (3,27 až 3,52) 4/4 | 4,14 (5,82 až 6,04) 4/4 | 3,14 (4,05 až 4,12) 4/4 |
| 1 vword fwdov100 | 3,91 (4,70 až 4,76) 100 % | 3,00 (3,27 až 3,42) 50 % | 4,04 (5,74 až 6,00) 100 % | 2,98 (3,71 až 3,77) 100 % |
| 2 vword revpr80 | 4,36 (4,72 až 4,83) 100 % | 3,17 (3,35 až 3,56) 100 % | 4,07 (5,84 až 6,05) 75 % | 3,08 (4,05 až 4,15) 100 % |
| 3 char none | 4,47 (4,81 až 4,88) 100 % | 3,33 (3,50 až 3,61) 25 % | 4,62 (5,86 až 6,06) 100 % | 3,22 (4,10 až 4,15) 100 % |
| 4 line none | 3,92 (4,77 až 4,84) 100 % | 3,07 (3,38 až 3,51) 100 % | 4,15 (5,86 až 6,04) 100 % | 3,28 (4,09 až 4,15) 100 % |
| 5 line fwdpr60 | 3,64 (4,77 až 4,85) 100 % | 3,17 (3,43 až 3,58) 100 % | 3,48 (5,85 až 6,04) 100 % | 3,20 (4,09 až 4,15) 100 % |
| 6 char revov60 | 3,95 (4,74 až 4,87) 100 % | 3,25 (3,42 až 3,56) 50 % | 4,56 (5,86 až 6,04) 75 % | 3,17 (4,07 až 4,11) 100 % |
| 7 line revov100 | 3,90 (4,68 až 4,81) 100 % | 2,69 (3,09 až 3,37) 100 % | 4,04 (5,79 až 6,03) 100 % | 3,08 (3,97 až 4,08) 100 % |

## Rukopis proti nulám (vword seamnone, pf/rs asis, q strip, 40 stran)

| zařízení, krok | bity | nuly (19) | nul ≤ rukopis | pokrytí (nuly) | vystoupí |
|---|---|---|---|---|---|
| c3whole k0 | 5,551 | 5,551 až 5,551 | 19 | 0,196 (0,196) | ne |
| c3whole k17 | 5,772 | 5,668 až 5,763 | 19 | 0,196 (0,196) | ne |
| c3whole k34 | 5,671 | 5,593 až 5,700 | 14 | 0,196 (0,196) | ne |
| c3whole k51 | 5,772 | 5,668 až 5,764 | 19 | 0,196 (0,196) | ne |
| c3first1 k17 | 5,167 | 5,145 až 5,273 | 1 | 0,367 (0,367) | ne |
| c3first1 k21 | 5,259 | 5,311 až 5,434 | 0 | 0,367 (0,367) | ano |
| c3first1 k43 | 5,300 | 5,343 až 5,447 | 0 | 0,367 (0,367) | ano |
| c3first1 k45 | 5,288 | 5,274 až 5,408 | 3 | 0,367 (0,367) | ne |
| c4above k13 | 5,813 | 5,443 až 6,026 | 10 | 0,336 (0,09 až 0,58) | ne |
| c4above k16 | 5,798 | 5,451 až 6,027 | 8 | 0,336 (0,09 až 0,58) | ne |
| c4above k17 | 5,612 | 5,194 až 5,985 | 6 | 0,336 (0,09 až 0,58) | ne |
| c4above k54 | 5,790 | 5,434 až 6,031 | 8 | 0,336 (0,09 až 0,58) | ne |
| signs k0 | 4,684 | 4,575 až 4,610 | 19 | 0,235 (0,235) | ne |
| signs k15 | 4,853 | 4,765 až 4,877 | 10 | 0,225 (0,225 až 0,235) | ne |
| signs k30 | 4,903 | 4,768 až 4,889 | 19 | 0,225 (0,227 až 0,235) | ne |
| signs k45 | 4,867 | 4,806 až 4,897 | 14 | 0,225 (0,220 až 0,235) | ne |

k0 je degenerovaný (bez kola): u c3whole jsou nuly bit po bitu rovné rukopisu, u signs leží všechny nuly pod ním.

## Rukopis, max-statistika přes kroky

Rukopis = nejlepší (nejnižší bity) ze změřených kroků; nula j = nejlepší ze stejných kroků (index nuly sedí přes kroky: pokrytí po indexech u c4above shodné mezi kroky, u copy3 konstantní, takže ověřeno jen tam). p = (nul ≤ rukopis + 1) / 20.

| zařízení | kroky | nejlepší krok, bity | nuly (min přes kroky) | nul ≤ rukopis | p |
|---|---|---|---|---|---|
| c3whole | 0, 17, 34, 51 | k0 5,551 | 5,551 až 5,551 | 19 | 1,00 |
| c3whole bez k0 | 17, 34, 51 | k34 5,671 | 5,593 až 5,700 | 14 | 0,75 |
| c3first1 | 17, 21, 43, 45 | k17 5,167 | 5,145 až 5,273 | 1 | 0,10 |
| c4above | 13, 16, 17, 54 | k17 5,612 | 5,194 až 5,985 | 6 | 0,35 |
| signs | 0, 15, 30, 45 | k0 4,684 | 4,575 až 4,610 | 19 | 1,00 |
| signs bez k0 | 15, 30, 45 | k15 4,853 | 4,765 až 4,877 | 14 | 0,75 |

Zásahy c3first1 k21 a k43 (0/19) jednotlivě mizí: nejlepší krok rukopisu je k17 (5,167) a jedna nula má v k17 5,145. Přes 4 zařízení je p 0,10 u nejlepšího čekané (~0,34 šance aspoň jednoho takového).

## Meze

- Kontrola běží při pokrytí 1,0, rukopis se parsuje jen z 20 až 37 %: bity rukopisu jsou hlavně pokuta za neparsovaná slova; u copy3 parsují nuly stejně jako pravé kolo. Kontrola v režimu rukopisu (pokrytí 0,2 až 0,37) chybí.
- Floor 1 u vword seamnone asis/strip nenechal close nic; kroky c3first1/c4above převzaty z close jiných konfigurací, c3whole 0/17/34/51 a signs 0/15/30/45 rozprostřeny.
- Doplněno 17. 10. (12 běhů): kontroly signs 5, 6; rukopis c3whole k0/17/51, c3first1 k17/43/45, c4above k16/17, signs k0/30. Dál chybí: p3; rukopis jen 3 až 4 kroky na zařízení (ne všech 68/59), max-statistika tím platí jen pro tenhle výběr kroků.
