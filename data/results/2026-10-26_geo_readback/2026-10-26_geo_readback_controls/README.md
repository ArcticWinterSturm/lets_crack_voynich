# 2026-10-26 geo_readback_controls

```toml
jmeno = "geo_readback_controls"
datum = 2026-10-26
datum_zdroj = "git: commit 39979678, který přidal nejstarší soubor"
rodina = "geo_readback"
co = "Geometrické hledání se čtením zpět, vlna 1 na f66r (I223)"
otazka = "Geometric search with reading back, wave 1 on f66r (RemoteFox's theory, remotefox/remotefox_teorie.md, \"Jak se to má vyzkoušet\", 26 Oct 2026; where the controller's or Fable's messages differ, the page holds): does a machine of the wheel f57v, worked by hand, read f66r back into Latin, its key read off the signs his reading of f66r writes before its lines?"
mira = "log2 P(page | machine) / P(page | book units): the forward algorithm over (beak, class before) under a bigram model of Latin over the 17 classes of the row (box.sources.corpora, the plants' text held out). 10368 machines (unit 2 x shape 3 x piece 4 x step 9 x setting 2 x rule 3 x lone o 2 x discs 2 x direction 2), each one setting: the page's. read = share of words its pieces explain better than a slip. Languages beside, not the verdict (RemoteFox: \"langdetect and look\"; a general langdetect does not work on classes): the LANG_TOP machines with the best Latin score of every search, again under every period language of box.sources.corpora with Latin letters (75; same fold into the 17 classes…"
nula = "NULL_PLAN, each draw the whole search (maximum over machines): signs = the signs dealt among blocks of the same size; wheel = the items of rings 1, 3, 4 dealt among the slots of their ring (geometry, row and beaks stay); lines = the lines dealt among the line slots. f66r: all three x 20; the plants and Timm: the wheel x 10 (Fable). Per family the excess of every machine over the mean of its draws (bits; not z, see statistic()), G = max excess, the null G of every draw against the others (leave one out, needs 3 draws); a plant passes when the best machine has its key (true rank beside: a twin with a freer unit may stand before it). The page holds when G is above the largest null G in all thr…"
kontrola = "box.control, rule and prediction registered first. Plants in the manuscript's shape (Fable; voynich-dev, the control): Latin held out of the model runs across the words, every cipher word is cut where it reaches the length in units of f66r's word in its place; f66r's lines under the plant's own column of signs (drawn from f66r's); 4 % local slips (box.control.scribe). plant = letter unit, half after, no step, rule place, F 0.1 (his main reading); plantF5 = the same at F 0.5 (where resolution ends, no check); plant2 = verbose, half after, autokey, rule ring4, 1|2|34 ccw, F 0.1. Negative: Timm's self-citation (self_citation.py) on f66r's lines."
skript = "scripts/bruteforcers/geo_readback/geo_readback.py"
skripty = ["scripts/bruteforcers/geo_readback/geo_readback.py"]
commit = "39979678"
verdikt = "slabé"
vysledek = "slabé, stránka nepřečtena. Vlna 1 (`geo_readback`, 10 368 strojů: jednotka písmeno / písmeno → slovo, nit / pravítko / bez čáry, kus celá / půlka před / půlka za (kus znak vyřazen z verdiktu: nečitelný), krok 9 hodnot, nastavení na řádek / blok, pravidlo znak → nastavení 3, disky 12|34 a 1|2|34, směr 2) na f66r v jeho čtení s klíčem ze sloupce: pravé kolo nečte stránku líp než přeházená kola (G 830 proti maximu nul 925), přeházené znaky (170 / 215) ani přeházené řádky (138 / 201); excess −94, pod podlahou Timma (−147). Plant téhož tvaru +1 855 a +1 395, pravý stroj první, čte zpět 0,43 / 0,36; Timm +2,9. Síla nedeklarovaná, proto „slabé“, ne „ne“. Jeho sázka (12|34, vstup řada, celá položka nebo půlka, krok o místo) byla uvnitř prostoru a stránku nepřečetla."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Geometrické hledání se čtením zpět, vlna 1 na f66r (I223)"
fakta = []
soubory = ["geo_readback_controls_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Geometrické hledání se čtením zpět, vlna 1 na f66r (I223)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [geo_readback_controls_run.txt](geo_readback_controls_run.txt).
