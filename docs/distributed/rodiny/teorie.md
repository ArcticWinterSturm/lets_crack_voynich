# Stroj podle teorie

## Myšlenka

[Stránka teorie](../../../remotefox/remotefox_teorie.md#latinka-na-rade-postup-sifrovani) popisuje konkrétní stroj: latinka leží na řadě sedmnácti míst (otevřená strana), písmeno se přes kolo převede do písma knihy na prstenci 1, nebo na prstencích 1 i 3, a kolo se otočí na stránku, případně ještě na řádek. Když je to ono, musí rukopis pod správným klíčem a otočením vypadat jako jazyk.

## Jak

Lamač jde pozpátku: vezme rukopis (6 stránek), postaví stroj podle teorie a žíháním hledá otočení kola a klíč, pod kterým se text čte nejvíc jako jazyk. Míra jsou bity na kus podle trigramů jazyka: čím méně, tím víc to vypadá jako jazyk.

- Varianty: psaný prstenec 1 (`v1`) nebo 1 i 3 (`v13`), otočení na stránku (`page`) nebo stránku a řádek (`pageline`).
- Jazyky: stará francouzština a latina, pak dalších osm (střední horní němčina, stará čeština, střední francouzština, raná nová horní němčina, střední angličtina, kastilština, okcitánština, středověká italština).
- **Nula**: totéž hledání na kole se zpřeházenými položkami. Verdikt = zisk rukopisu nad nulou; „ano“ by bylo až od 0,10 bitu a nad dvojnásobkem rozpětí nul.
- Navíc srovnání s jedním pevným klíčem bez kola.

## Kontrola

Text jazyka zašifrovaný týmž strojem se známým klíčem a otočením; lamač ho musí najít naslepo. Prošla v 18 z 20 běhů: zisk +0,16 až +0,67 nad nulou, otočení 6 z 6 (na stránku) a 248 z 248 (na stránku a řádek), klíč zpět 13 až 17 ze 17 písmen. Neprošla u střední angličtiny v obou variantách.

## Co vyšlo

Rukopis vychází jen −0,02 až +0,04 bitu nad zpřeházeným kolem; zasazená šifra přitom dává +0,16 až +0,67. Kolo navíc čte všude hůř než jeden pevný klíč bez kola (3,23 až 3,54 proti 3,03 až 3,40 bitu).

- **Ne**: 17 běhů.
- **Nerozhodnuto**: střední francouzština s otočením na stránku (+0,06 při rozpětí nul 0,03, 12 seedů): nad nulami, ale pod 0,10, které dává zasazený klíč.
- **Slabé**: střední angličtina v obou variantách (kontrola neprošla).

Verdikt: **slabé, přepočítává se**: rukopis čten přes `lamac.lines_of` a `lines.GLYPHS` nad EVA (`ee` a lavice jako glyfy, rodina `a` řezaná; [audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) ř. 14).

## Co z toho plyne pro stroj

V téhle podobě (písmeno = položka, otočení jen se stránkou a řádkem) kolo obsah nenese. Lamač by tu šifru našel, kdyby jí byla.

## Meze

- Jen 6 stránek, jen otevřená strana řady sedmnácti (`o2`).
- Kolo se uvnitř řádku neotáčí; obcházení čtvrtin po znaku nebo slově je mimo tyhle běhy.
- Starší běhy z 14. a 15. 10. jely přes chybu v hledání (počítání zahazovaných znaků, chybějící prohození dvou písmen) a jsou stažené; platí jen tyto po opravě.

## Soubory a kódy

- Script: `scripts/archive/lamac_teorie.py`.
- Výpisy: `data/pool/lamac_teorie_*_run.txt`.
- FAKTA: I123 v [tabulkách měření](../../FAKTA.md).
- Zápisy: [stroj podle teorie](../../archiv/EXPERIMENTY_do_2026-10-29.md#stroj-podle-teorie-s-proslou-kontrolou-i123), tabulka po bězích na [stránce lamače](../bruteforcer.md#stroj-podle-teorie-prvni-verdikty-s-proslou-kontrolou).

Stav: **hotovo** (14. až 16. 10.; platí běhy po opravě lamače z 15. 10.).
