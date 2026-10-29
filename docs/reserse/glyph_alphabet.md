# Abeceda Voynichu z obrázků (nápad Bherzeta, 29. 9. 2026)

## Nápad

1. Naskenované rukopisy se známým písmem a jazykem jako kalibrace.
2. Model „lidské ruky“: jedno písmeno v hlavě, jeden písař → pokaždé trochu jiný tvar; změřit, v čem se liší.
3. Rozdělit všechny znaky Voynichu do skupin tak, aby jedna skupina = tvary, které jde vyrobit z jedné představy v hlavě tímtéž modelem ruky.

Proč to má cenu: všechno, co jsme měřili, stojí na EVA přepisu (ZL3b). Dělení na znaky (`ch` jeden znak nebo dva, `i/ii/iii` [počet nebo zvyk](../archiv/EXPERIMENTY_do_2026-10-29.md#je-pocet-carek-i-ain-aiin-zvyk-pisare), `a` vs. `o`, mezery `.` vs. `,`) rozhodl přepisovač od oka. Srovnávací korpusy jsou naopak čistý text se známou abecedou → nesymetrie, kterou jsme nekontrolovali.

![Výřezy znaku ch podle písařů 3 a 1: jeden znak, nebo dva?](../../images/glyphs/split_ch.png)

## Co už existuje (rešerše 29. 9. 2026)

| práce | co udělali | abecedu z tvarů? |
|---|---|---|
| Davis 2020, *How Many Glyphs and How Many Scribes?*, Manuscript Studies 5/1 | ruční paleografie v nástroji Archetype (VoynichPal); [pět písařů](../../PISARI.md) podle tvaru gallows `h` (smyčka, příčka, nožky, 1–2 tahy) a koncového tahu `m`/`n`; přiřazení písařů ke složkám | ne — počet písmen nechává otevřený (~30 běžných + 15–20 vzácných), EVA vs. v101 jen diskutuje |
| Painter & Bowern 2022, *Examining the history of Voynich glyphs using phylogenetic methods*, CEUR Vol-3313 | ručně kódované rysy tvarů, 52 latinských rukopisů 700–1500 z Yale + 5 rukou Voynichu, fylogenetické shlukování | ne — závěr: Voynich nespadá do žádné písařské tradice (shoda s unciálou je artefakt metody) |
| Rozanova & Temerev 2026, *A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space*, arXiv 2608.17096 | přepis + měření z obrázků (souřadnice mezer); nejisté mezery jsou fyzicky užší (AUC 0,905), chovají se jako vnitřní spoje; glyfy tvoří víceznakové jednotky; token předpoví další < 1 % entropie, ale vazba glyfů přes mezeru 0,2 bitu (sedí s naším bnd_mi 0,24) | ne — výslovně „jednotky je třeba si vydobýt, ne předpokládat“ |
| Luo et al. 2026, HieroSA, arXiv 2601.05508, kód github.com/THUNLP-MT/HieroSA | bez učitele převede obrázek znaku na úsečky (tahy) bez znalosti jazyka; na Voynich nepoužito | nástroj, který by se dal použít na krok „tahy“ |
| neuronové HTR pro Voynich (blog Viridis Green) | učené s učitelem na EVA štítcích | ne — přebírá abecedu EVA, tedy přesně to, co chceme obejít |
| D'Imperio 1978 | shlukování písařů/jazyků ze statistiky přepisu | ne, bez obrázků |

**Závěr rešerše:** automatické odvození abecedy z tvarů (model ruky + shlukování), spojené s kontextovou statistikou, jsem nenašla. Výhrada: prohledán web a arXiv, ne podrobně fórum voynich.ninja, kde mohou být amatérské pokusy.

## Plán (až na něj dojde)

1. **Data:** Yale IIIF (manifest 2002046) v plném rozlišení; ZL3b má pro každý řádek lokus → vazba obrázek ↔ přepis pro kontrolu. Známé písařské přiřazení stránek z Davis 2020 (tabulka 1).
2. **Kalibrace (bod 1):** rukopis se známým písmem, které „neumíme“ (arménské, gruzínské, etiopské, syrské, hlaholice) — naslepo shlukovat znaky; metoda musí vrátit známou abecedu. Druhá kalibrace: [gotický latinský rukopis](glyph_results.md#5-kalibrace-na-skutecnem-rukopisu-gothic-py-gothic-run-py) kvůli čárkám `i/n/m/u` (stejný problém jako `i/ii/iii`).
3. **Segmentace:** znaky, nebo rovnou tahy (HieroSA / skeletonizace); u tahů se z dat musí zjistit i to, které tahy tvoří jedno písmeno (spřežky `ch`, `cth`, gallows).
4. **[Model ruky](glyph_results.md#3-model-ruky-po-pisarich-hand-py-obrazky-images-glyphs-hands-tier-pismeno-png) (bod 2):** pro každého z pěti písařů zvlášť — rozptyl tvaru uvnitř třídy vs. mezi třídami.
5. **Shlukování (bod 3) + kontext:** podobné tvarem **a** stejné okolí = varianta; podobné tvarem, jiné okolí = dvě písmena (gotické čárky jsou tvarově stejné, a přesto různá písmena). Kontextovou část už máme (`glyph_pairs.py`, `posforms.py`).
6. **Výstup:** vlastní přepis s odvozenou abecedou → zopakovat klíčové testy ([informace na znak](../archiv/EXPERIMENTY_do_2026-10-29.md#kolik-informace-nese-jeden-znak), [pevné pozice](../archiv/EXPERIMENTY_do_2026-10-29.md#maji-znaky-pevne-misto-ve-slove), [shoda zakončení](../archiv/EXPERIMENTY_do_2026-10-29.md#shoduji-se-koncovky-sousednich-slov), řádky) a porovnat s EVA. Co se změní, byl artefakt přepisu.

Rozsah: několik večerů; nejdražší je segmentace.

## Zdroje

- https://repository.upenn.edu/mss_sims/vol5/iss1/6
- https://ceur-ws.org/Vol-3313/paper11.pdf
- https://arxiv.org/abs/2608.17096
- https://arxiv.org/abs/2601.05508
- https://medium.com/viridisgreen/neural-network-handwritten-text-recognition-for-the-voynich-manuscript-29412af46d9c
- https://stephenbax.net/?p=256 (čárky/minimy ve Voynichu)
