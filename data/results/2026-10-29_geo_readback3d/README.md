# 2026-10-29 geo_readback3d

```toml
jmeno = "geo_readback3d"
datum = 2026-10-29
rodina = ""
co = "Geometrické hledání se čtením zpět, vlna 3 na f66r se vstupem na prstenci 4 (I247)"
otazka = "Wave 3 (the wheel turns after the word by the count of i or e) with the letter entered on ring 4 (space 3aq4): does any machine read f66r better than the dealt wheels, above its own Timm floor + 50 bits? RemoteFox (TODO T120): 26 Oct the row of ring 2 „4× se opakuje a možná, jak přepisuješ slovo, jdeš do dalších kvadrantů“, ring 4 „taky má abecedu“; 28 Oct „nemusí to být latinka na 2, možná je na 4, ale spíš na 2“."
mira = "geo_readback3's measure (geo_readback3.measure): per null family (signs, wheel, lines) the excess of every machine over its draws' mean, G; in the wheel family the excess less the machine's own Timm floor; above floor = excess - 50 bits; (a) also needs read >= 0.15."
nula = "the dealt wheels, the shuffled signs of the column and the shuffled lines, each 20 draws, same code"
kontrola = "box.control geo_readback3_floor 3aq4 (rule bd3ea022): plantC1-C4 above their dealt wheels, best machine their batch but for the unit, read back >= 0.15, above their floor + 50; every Timm seed held out below the other four's floor + 50. Beside: each full plant against its twin with the letter on the row (input 2), per power class the share told apart from input 2 and from no count step."
skript = "scripts/bruteforcers/geo_readback/geo_readback3_floor.py"
skripty = ["scripts/bruteforcers/geo_readback/geo_readback3.py", "scripts/bruteforcers/geo_readback/geo_readback3_floor.py"]
commit = "4b0d4f5d"
verdikt = "slabé"
vysledek = "slabé, stránka nepřečtena; „ne“ pro skoro úplnou šifru v 67 z 224 tříd (qonly `q` i `piece`), 157 pod rozlišením. Kontrola 5 z 5: planty C1–C4 nad podlahou + 50 +1 444,6 / +1 413,7 / +1 628,6 / +1 645,5, čtou zpět nejhůř 0,729, Timm vynechaný nejvýš −408,9. f66r 3aq4: G wheel 307,3 proti max nul 805,9, signs 200,8 / 288,2, lines 214,5 / 336,5; excess −498,6, nad podlahou −548,6, poslední z 21, kandidát 0; předpověď „f66r inside the nulls in most classes“ sedí. Síla 2 240 plantů, T + 50 = 1 280,1; od vstupu 2 rozlišeno 224 z 224; pravítko slabá síla (x1 po / před / celé 0,12 / 0,07 / 0,69); read back medián 0,74; verdikt krabičky weak."
fakta = ["I247"]
soubory = ["geo_readback3d_run.txt"]
data_v_gitu = true
vyplneno = "ručně"
```

Geometrické hledání se čtením zpět, vlna 3 na f66r se vstupem na prstenci 4 (I247). Zápis pokusu: [docs/EXPERIMENTY.md](../../../docs/archiv/EXPERIMENTY_do_2026-10-29.md#geometricke-hledani-se-ctenim-zpet-vlna-3-na-f66r-se-vstupem-na-prstenci-4-i247).

Soubory: [geo_readback3d_run.txt](geo_readback3d_run.txt) (finální floor se silou a f66r). Kontrolní běh před f66r (lokální průchod, jen planty a Timm): [data/geo_readback3d_controls_run.txt](../../geo_readback3d_controls_run.txt).
