# Scripty: Web a údržba

7 scriptů (prezentace, nástroje, úklid); 6× nástroj, 1× obrázek. Stav k 13. 10. 2026. Zpět na [přehled](scripts/INDEX.md).

| script | druh | co dělá | čte | píše | FAKTA | importuje ho |
|---|---|---|---|---|---|---|
| `scripts/build_site.py` | nástroj | Staví statickou offline HTML prezentaci projektu: index.html do kořene a stránky do site/ z dokumentů, obrázků, tabulek a scriptů. | docs, images, data | index.html, site/ | - | 1 |
| `scripts/clean_sync.py` | nástroj | Maže konfliktní kopie Syncthingu, jejichž obsah už je v živém souboru nebo v gitu; ostatní vypíše. | kořen projektu, git | stdout | - |  |
| `scripts/archive/paper_transcript_pdf.py` | nástroj | Z papírového přepisu listu f66r od RemoteFox (papir_prepis.txt v kořeni) vyrobí tabulku k vytištění jako PDF na výšku A4 na šířku. | papir_prepis.txt | papir_prepis.pdf | - |  |
| `scripts/archive/reading_files.py` | nástroj | Vyrobí soubory pro čtení očima: celý přepis v surovém EVA po stránkách s adresou každého řádku, rozříznutý na části zhruba po PART slovech. | ZL3b-n.txt | data/cteni/cast_N.txt | - |  |
| `scripts/reading_templates.py` | nástroj | Šablony pro RemoteFoxovo čtení vybraných stránek ze skenu: řádek po řádku přepis ZL převedený do abecedy kola (alternativy po jednotkách, nejistoty ZL jako poznámky); existující šablonu nepřepíše. | ZL3b-n.txt | remotefox/cteni/<stránka>.txt | - |  |
| `scripts/archive/reverse_index.py` | nástroj | Vyrobí zpětný rejstřík slov rukopisu, jak jsou psána: pro každé slovo a druh výskytu (odstavec, popisek, kruh, paprsek, začátek a konec řádku) jedno číslo na stránku. | ZL3b-n.txt, corpus/tokens.tsv | ? | - |  |
| `scripts/system_diagram.py` | obrázek | Kreslí SVG schéma měřicího systému: zdroje textu, podoby korpusu, sada měr a porovnání dvou zdrojů; každé políčko odkazuje na svou stránku. | metrics (STACKS, STUDIED) | docs/system/system.svg | - |  |
