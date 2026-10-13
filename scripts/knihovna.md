# Scripty: Knihovna

15 scriptů (sdílené moduly); 14× knihovna, 1× měření. Stav k 13. 10. 2026. Zpět na [přehled](scripts/INDEX.md).

| script | druh | co dělá | čte | píše | FAKTA | importuje ho |
|---|---|---|---|---|---|---|
| `scripts/burst.py` | knihovna | Sdílené míry nerovnoměrného rozložení slov a částí slov v textu (počty po blocích, shlukování). | - | - | - | 8 |
| `scripts/corpus.py` | knihovna | Staví normalizovaný korpus: tabulku slov rukopisu s místem a vrstvami normalizace (šum, písmena, opatrné dělení slepených slov), ze které scripty berou text; příkaz `build`. | ZL3b-n.txt, unglued | corpus/tokens.tsv, corpus/build_run.txt | A18, A21, A22 | 78 |
| `scripts/cut_texts.py` | knihovna | Dává scriptům o gramatice po rozříznutí společné texty: rukopis ve čtyřech podobách, jazyky slepené a znovu rozříznuté, kontroly a nuly se stejným mícháním. | přepis, data/period, corpus | data/cut_cache, data/cut_texts_run.txt | - | 4 |
| `scripts/extreme_corpora.py` | měření | Drží studie okolo krajních korpusů (rukopis rozdělený na stojící slova a rozřezaný na kusy): zda si korpus zaslouží místo, stejná otázka na jazycích, samosynchronizace a slepená slova. | přepis, metrics, corpus | data/extreme/corpora_run.txt, data/extreme/machines_run.txt, data/extreme/*.jsonl | A45,A46,A48 | 1 |
| `scripts/facts.py` | knihovna | Měřená fakta o Voynichovi B jako kontroly s tolerancemi (rozsah z B, čistá italština musí propadnout); score(lines) řekne, která fakta splňuje kandidátní text. | přepis, italian_boccaccio.txt | stdout | C1,F6 | 31 |
| `scripts/figure_parts.py` | knihovna | Kreslí SVG součástky pro obrázky strojů: kolo z prstenců s ukazatelem, tyč s hranoly, pevný pás s posuvným a tabulka s vybranou buňkou; ukázka do images/stroje. | mechanism_figures | images/stroje/dily_ukazka.svg | - | 12 |
| `scripts/f57v_reading.py` | knihovna | Drží čtení kola f57v tak, jak ho čte RemoteFox, kde se liší od přepisu: JOINED (sloučená a rozdělená slova), PIECES (kusy mezi mezerami), čtené znaky a střed; vrstva přes tabulku úhlů. | f57v_prstence.tsv | stdout | I69,I71 | 73 |
| `scripts/f57v_turntable.py` | knihovna | Kolo f57v rozřezané na střed a čtyři prstence k ručnímu otáčení v prohlížeči; zapisuje stránku, SVG vrstvy a obrázky prstenců, nabízí `ring_items()` ostatním scriptům. | scans/f57v.jpg, f57v_prstence.tsv, f57v_reading | tools/f57v_kolo/index.html, tools/f57v_kolo/prstenec*.svg | - | 68 |
| `scripts/f57v_virtual_wheel.py` | knihovna | Virtuální kolo f57v k ručnímu otáčení v kódu: čtyři prstence a nápisy středu, kroky `show`, `find`, `ray`, `turn`, `step`, `align`, `same`, `word`, `clicks`, `settings` z příkazové řádky. | f57v_reading, f57v_drawing, data/f57v_quarters_run.txt | stdout | - | 29 |
| `scripts/f66r_figure.py` | knihovna | List f66r s přepisem napsaným přes sken: čtení slov, sloupce slov a znaků; poskytuje `read_rows()`, `paired_off` a polohy slov podél řádků pro scripty o f66r. | scans/f66r.jpg, f66r_sloupce.tsv, ZL3b-n.txt | images/teorie/f66r_sken_s_prepisem.jpg, data/f66r_figure_run.txt | - | 33 |
| `scripts/language_model.py` | knihovna | Detektor jazyka pro lamače: třída `Language` ze skupiny textů v period/, index koincidence, bity na znak z trigramového modelu, segmentace do slov lexikonu, kalibrace zamícháním. | period/ | stdout | - | 6 |
| `scripts/pages.py` | knihovna | Vrací text rukopisu po stránkách s proměnnými stránky přepisu (sekce, jazyk A/B, písař), slova normalizovaná jako v lines.voynich_paragraphs. | ZL3b-n.txt | stdout | - | 35 |
| `scripts/q_marker.py` | knihovna | Čte přepis ZL3b-n.txt: regulární výrazy hlavičky stránky, lokusu a proměnných stránky, řádky s lokusem, tokenizace; základ ostatních scriptů. | ZL3b-n.txt | stdout | A1 | 58 |
| `scripts/table_cipher_bench.py` | knihovna | Lavice pro řešiče tabulkové šifry (jedno slovo = jedno písmeno z tabulky): řádky rukopisu, zasazený čistý text s klíčem, nulové texty se zachovaným švem a čistý text z period/. | přepis, period/*.txt | stdout | - | 15 |
| `scripts/word_parts.py` | knihovna | Řeže slovo (n-tici glyfů) na předponu, jádro a příponu; tabulky PREFIXES a ENDINGS a funkce split a parts. | - | - | A4, A11, I55 | 102 |
