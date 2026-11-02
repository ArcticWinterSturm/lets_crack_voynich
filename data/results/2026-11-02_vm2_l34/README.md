# 2026-11-02 vm2_l34

```toml
jmeno = "vm2_l34"
datum = 2026-11-02
rodina = ""
co = "VM2, vrstvy 3 a 4: úseky, obálka jako vstup, profil wheel, nejlepší cesta přes úsek a součet přes cesty; Program 0 s přepínači; planty každé funkce; Program 0 nad f66r a f58r; vzorek brány vrstvy 2"
otazka = "Vrací VM2 plant zašifrovaný každou novou funkcí, a bez ní ne? Dává vrstva 2 s vypnutými přepínači dál 0 rozdílů proti staré VM? Čte Program 0 při kresbě rukopis?"
mira = "Podíl písmen plantu vrácených čtením (latin17.letters_back); skóre = součet nejlepších cest úseků na slovo (log2); součet přes cesty proti nule. Brána: tabulky, zápis, čtení zpět shodně se starou VM."
nula = "Slova zamíchaná uvnitř úseků, stejný kód (plant i rukopis)."
kontrola = "Planty: latina plantu (mimo model jazyka), 160 slov, 4 % lokálních chyb písaře (ukazatel o místo vedle, chyba opisu); každá funkce zapnutá / vypnutá / zamíchaný text; vrstva 3 proti výčtu všech cest (tests/vm2/test_sections.py)."
skript = "scripts/vm2/run0.py"
skripty = ["scripts/vm2/vm2.c", "scripts/vm2/core.py", "scripts/vm2/segments.py", "scripts/vm2/lattices.py", "scripts/vm2/program0.py", "scripts/vm2/check.py", "scripts/vm2/run0.py", "scripts/vm2/gate.py"]
commit = "b7c678f8"
verdikt = "platí"
vysledek = "platí pro stroj: každá funkce vrstev 3 a 4 vrací svůj plant (0,61 až 0,82 písmen) a bez ní výrazně hůř (0,00 až 0,50), zamíchaný text má nižší skóre; vzorek brány vrstvy 2 0 rozdílů. Program 0 při kresbě rukopis nečte (zisk proti nule -0,02 bitu na slovo; hledání 170 nastavení dává nahoře jen vlastnost pohledu r4 strana 1, ne klíč)."
fakta = []
soubory = ["program0_run.txt", "program0_trace.jsonl", "program0_search_run.txt", "gate_sample_run.txt", "gate_sample_decode_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka vm2_l34, 2. 11. 2026)"
```

**Co.** Vrstvy 3 a 4 VM2 (`scripts/vm2/README.md`, oddíly Vrstva 3, Vrstva 4, Kontrola, Program 0 na rukopisu). Zdroj textu: jeho čtení přes `box.sources` (f66r z papíru `papir_prepis.txt`, f58r `remotefox/cteni/f58r.txt`); odstavce `box.sources` = jeho prázdné řádky (ověřeno na f49v, f58r, f85r1, f85r2, f66r pro text odstavců).

**Planty** (tests/vm2/test_layer34.py, čísla: plant s funkcí / bez ní / zamíchaný): `gap=next` 0,784 / 0,028 / 0,561; operace znaků 0,822 / 0,126 / 0,539; zásah zobáčku 0,787 / 0,308 / 0,536; lavice jako výjimka 0,748 / 0,020 / 0,171; posun zobáčku 0,606 / 0,001 / 0,213; úseky po řádku / po stránce 0,802 / 0,449; obálka, profil wheel / bench 0,802 / 0,266; kus jako volba s cenou / jen celá položka 0,813 / 0,496; první znak úseku jako nastavení / při kresbě 0,786 / 0,017; slovo = krok / Program 0 / zamíchaný 0,617 / 0,000 / 0,058; chyby písaře (30 % slov): sklouznutý ukazatel přes `CHOOSE` / bez 0,614 / 0,456, chyba opisu přes toleranci / bez 0,740 / 0,065.

**Program 0 na rukopisu** (`program0_run.txt`, `--gap bench+next --view r4.whole`, ORIGIN 0, kresba): 660 slov, 35 úseků (f66r po řádku, f58r po odstavcích), skoro každé slovo skluz, zisk proti nule −0,02 bitu na slovo. Hledání (`program0_search_run.txt`): 170 nastavení (ORIGIN × 5 pohledů × strana) při kresbě, nahoře zisk 0,14 bitu na slovo (z 3,4), všech osm nejvyšších r4 / celá položka / strana 1 při různém ORIGIN: vlastnost pohledu proti nule, ne klíč. Trace `program0_trace.jsonl` (1 649 řádků; příklad: `dar` f66r.53 → `g`, místo řady 7, Q 1 → 2, nit na r4:27 `dar`).

**Brána** (vzorek lokálně, 2 procesy): tabulky 11 140 programů, 1 093 326 304 položek, zápis 10 492 programů, 3 322 244 slov, čtení zpět 5 763 programů, 1 653 981 slov, 0 rozdílů (`gate_sample_run.txt`, první běh čtení zpět utnul strop času; `gate_sample_decode_run.txt` řidší vzorek celý).

**Meze:** planty psané týmž strojem, kterým se čtou, se známými dírami (hledá se nanejvýš ORIGIN ze 17); nastavení plantů vybraná tak, aby funkce měnila většinu slov; `CHOOSE` chyb písaře nad tolerancí W přidá jen 0,02; nejlepší cesta úseku vrací písmen o 3 body méně než čtení slovo po slovu (je zato souvislá). Plná brána čeká na deploy.

**Soubory:** `program0_run.txt`, `program0_trace.jsonl`, `program0_search_run.txt`, `gate_sample_run.txt`, `gate_sample_decode_run.txt` (výpisy), `*_err.txt` (průběh).
