# Scripty: co který dělá

Stav k 21. 10. 2026. 472 scriptů ve `scripts/` (bez podsložek `glyphs/`, `plants/`, `wheels_decryption/` a `dev/`, 56 souborů), jeden řádek na script, roztříděné podle tématu. Popisy psali agenti z docstringu a začátku scriptu; nikdo je proti kódu řádek po řádku nekontroloval. Sloupec „importuje ho“ je počet jiných scriptů, které modul importují (spočítáno strojově).

Scripty se pouští z `data/`: `cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/<script>.py > <script>_run.txt`.

## Témata

| téma | scriptů | co tam je |
|---|---|---|
| [Kolo f57v](scripts/kolo-f57v.md) | 68 | čtení kola, prstence, značky, natočení |
| [List f66r a sloupce značek](scripts/list-f66r.md) | 49 | f66r, f49v, f76r a spojení s kolem |
| [Šev a stav](scripts/sev-a-stav.md) | 43 | šev mezi slovy, stav, klíč po slovech |
| [Řádek a stránka](scripts/radek-a-stranka.md) | 39 | řádek, odstavec, stránka, arch, písaři |
| [Slovo](scripts/slovo.md) | 52 | stavba slova, koncovky, glyfy, varianty, mezery |
| [Jazyky](scripts/jazyky.md) | 27 | srovnání s jazyky a srovnávacími texty |
| [Lamače](scripts/lamace.md) | 102 | hledání klíče nebo otevřeného textu, hrubá síla, kostra, síto |
| [Stroje](scripts/stroje.md) | 50 | generátory a šifry, které mají text vyrobit |
| [Popisky](scripts/popisky.md) | 14 | popisky, zodiak, rostliny, číslice |
| [Knihovna](scripts/knihovna.md) | 15 | sdílené moduly |
| [Web a údržba](scripts/web-a-udrzba.md) | 7 | prezentace, nástroje, úklid |
| [Jiné](scripts/jine.md) | 7 | co jinam nepadlo |

Podle druhu: 279× měření, 53× obrázek, 52× lamač, 27× nástroj, 25× generátor, 23× knihovna, 10× výpis, 1× souhrn.

## Moduly, na kterých stojí ostatní

Importuje je aspoň deset jiných scriptů.

| modul | importuje ho | téma | co dělá |
|---|---|---|---|
| `scripts/lines.py` | 152 | [Řádek a stránka](scripts/radek-a-stranka.md) | Je řádek samostatná jednotka, nebo zalomená próza? Dvojice slov uvnitř řádku proti dvojicím přes zalomení, pravidlo `-y` až `qo-`, rýmový zisk. Funkce `voynich_paragraphs` a `GLYPHS` importují stovky scriptů. |
| `scripts/word_parts.py` | 117 | [Knihovna](scripts/knihovna.md) | Řeže slovo (n-tici glyfů) na předponu, jádro a příponu; tabulky PREFIXES a ENDINGS a funkce split a parts. |
| `scripts/lm_gain.py` | 95 | [Jazyky](scripts/jazyky.md) | Held-out bity na slovo pod třemi interpolovanými modely (unigram, třídový bigram, slovní bigram); zisk slovního bigramu nad třídovým pro rukopis a srovnávací texty. |
| `scripts/corpus.py` | 86 | [Knihovna](scripts/knihovna.md) | Staví normalizovaný korpus: tabulku slov rukopisu s místem a vrstvami normalizace (šum, písmena, opatrné dělení slepených slov), ze které scripty berou text; příkaz `build`. |
| `scripts/f57v_reading.py` | 75 | [Knihovna](scripts/knihovna.md) | Drží čtení kola f57v tak, jak ho čte RemoteFox, kde se liší od přepisu: JOINED (sloučená a rozdělená slova), PIECES (kusy mezi mezerami), čtené znaky a střed; vrstva přes tabulku úhlů. |
| `scripts/f57v_turntable.py` | 68 | [Knihovna](scripts/knihovna.md) | Kolo f57v rozřezané na střed a čtyři prstence k ručnímu otáčení v prohlížeči; zapisuje stránku, SVG vrstvy a obrázky prstenců, nabízí `ring_items()` ostatním scriptům. |
| `scripts/label_pages.py` | 66 | [Popisky](scripts/popisky.md) | Vyrábí stránku pro každý list s popisky: sken s očíslovanými popisky, u každého slova řádky textu se stejným slovem, přehled a slovník popisků, čtení po stránkách s vyznačenými popisky. Funkce `read` čtou i jiné scripty. |
| `scripts/q_marker.py` | 59 | [Knihovna](scripts/knihovna.md) | Čte přepis ZL3b-n.txt: regulární výrazy hlavičky stránky, lokusu a proměnných stránky, řádky s lokusem, tokenizace; základ ostatních scriptů. |
| `scripts/metrics.py` | 57 | [Stroje](scripts/stroje.md) | Měří jednou sadou měr všechny podoby korpusu a stroje, ukládá tabulky rozsahů pro jazyky A a B, proti nimž se stroje testují; podpříkazy tables, machines, languages, markdown. |
| `scripts/theory_page_figures.py` | 54 | [Kolo f57v](scripts/kolo-f57v.md) | Kreslí obrázky a tabulky kola f57v pro stránky teorie a analýzy kola: kolo na skenu, přepis na bílé, přepis přes sken, pásy prstenců, stejná slova v prstencích, sken f66r. |
| `scripts/pages.py` | 35 | [Knihovna](scripts/knihovna.md) | Vrací text rukopisu po stránkách s proměnnými stránky přepisu (sekce, jazyk A/B, písař), slova normalizovaná jako v lines.voynich_paragraphs. |
| `scripts/f66r_figure.py` | 34 | [Knihovna](scripts/knihovna.md) | List f66r s přepisem napsaným přes sken: čtení slov, sloupce slov a znaků; poskytuje `read_rows()`, `paired_off` a polohy slov podél řádků pro scripty o f66r. |
| `scripts/facts.py` | 31 | [Knihovna](scripts/knihovna.md) | Měřená fakta o Voynichovi B jako kontroly s tolerancemi (rozsah z B, čistá italština musí propadnout); score(lines) řekne, která fakta splňuje kandidátní text. |
| `scripts/language_model.py` | 31 | [Knihovna](scripts/knihovna.md) | Detektor jazyka pro lamače: `Language` ze skupiny textů v period/, bity na znak z trigramového modelu, segmentace do slov lexikonu, tichá sada písmen. |
| `scripts/word_link.py` | 4 | [Knihovna](scripts/knihovna.md) | Vazba slovo → další slovo v řádku (vzájemná informace sousedních slov: celá, vnitřek, jádro, délka, nejčastější slova; předvídatelnost dalšího slova) nad permutací slov v řádku, rozmanitost slov a pásmo dobových jazyků stejného tvaru; třída degenerate / garbage / language / none. |
| `scripts/word_link_check.py` | 0 | [Lamače](scripts/lamace.md) | Kontrola `word_link` (pojistka na jazycích a periodické kaši, stroje síta zašifrují a čtou se na ose klíče a stavu), hodnota na pěti stránkách a v knize, kontrola podmínek M28 v sítu, zpětné čtení výpisů `lamac_hruba_read`. |
| `scripts/markov_match.py` | 30 | [Lamače](scripts/lamace.md) | Páruje slova jednoho bloku textu se slovy druhého podle markovské struktury (kvadratické přiřazení nad bigramovými maticemi); kontrola: dvě poloviny téhož jazyka a promíchaný blok. |
| `scripts/f57v_virtual_wheel.py` | 29 | [Knihovna](scripts/knihovna.md) | Virtuální kolo f57v k ručnímu otáčení v kódu: čtyři prstence a nápisy středu, kroky `show`, `find`, `ray`, `turn`, `step`, `align`, `same`, `word`, `clicks`, `settings` z příkazové řádky. |
| `scripts/f66r_wheel_match.py` | 28 | [List f66r a sloupce značek](scripts/list-f66r.md) | Posouvá pole z kola f57v (položky, slova a znaky prstenců, řada) proti polím z listu f66r (sloupec, slova, řádky) a počítá shody znaků proti nule. |
| `scripts/lamac.py` | 27 | [Lamače](scripts/lamace.md) | Základní lamač: klíč znak → 0 až 3 písmena pro každý stav zařízení, `Job`, `Scorer`, kontrola a checkpoint. |
| `scripts/variants.py` | 25 | [Slovo](scripts/slovo.md) | Zkouška mince u volných variant (k/t, ch/sh) a spolu s ní entropie dalšího glyfu a shoda sudých a lichých stran; funkce merge sloučí volné varianty. |
| `scripts/lamac_kolo.py` | 20 | [Lamače](scripts/lamace.md) | Lamač přes kolo f57v: `load_rings` (čtyři prstence s oblouky), `WheelJob` (žíhání otočení a klíče). |
| `scripts/period_battery.py` | 19 | [Jazyky](scripts/jazyky.md) | Pouští hlavní měření na dobové korpusy: dvanáctirysý otisk a vzdálenost k Voynichovu A a B, shoda koncovek sousedů, grafová podobnost a simulované písmo H13 až H16. |
| `scripts/syllable_id.py` | 19 | [Lamače](scripts/lamace.md) | Ptá se, který z osmi jazyků dávají slabiky nejlépe, když se slova B berou jako slabiky: kalibrace na šifrovaných vzorcích a pak obě půlky rukopisu. |
| `scripts/slot_rings.py` | 18 | [Slovo](scripts/slovo.md) | Rozřezává slovo na deset míst (začátek, lavice, vysoký znak, `e`, `i`, `d`, zakončení, `y`) a měří možnosti každého místa, vazby mezi místy a to, které drží své nastavení. |
| `scripts/gen_a.py` | 16 | [Stroje](scripts/stroje.md) | Generuje text bez obsahu jednoduchým postupem (trigramový model tvarů slov, Zipfův slovník, slovníky odstavců) a propouští ho sítem faktů. |
| `scripts/core_gain.py` | 15 | [Stroje](scripts/stroje.md) | Ptá se, zda pořadí hesel přežije zkratku hesla v jádrech slov: zisk jádra nad dalším jádrem u textů zapsaných zkratkou, u zamíchaných a u rukopisu; zároveň dává `cores` a `gain`. |
| `scripts/cipher_family.py` | 15 | [Stroje](scripts/stroje.md) | Zkouší rodinu úsporných šifer na třech částech slova (dvojice, slabiky, trojice, souhlásky, otáčení kruhů, běžící klíč), které z dobového textu píší slova začátek + jádro + konec, a porovnává s rukopisem. |
| `scripts/table_cipher_bench.py` | 15 | [Knihovna](scripts/knihovna.md) | Lavice pro řešiče tabulkové šifry (jedno slovo = jedno písmeno z tabulky): řádky rukopisu, zasazený čistý text s klíčem, nulové texty se zachovaným švem a čistý text z period/. |
| `scripts/extra_letter.py` | 13 | [Řádek a stránka](scripts/radek-a-stranka.md) | Rozebírá písmeno navíc před prvním slovem řádku odděleně od slova pod ním: jak často vzniká, která písmena, svislé pravidlo mezi řádky a co písmeno následuje. |
| `scripts/forward.py` | 13 | [Stroje](scripts/stroje.md) | Vyrábí text z italštiny, latiny a dalších jazyků simulovanými písmy (verbose, slabikové bloky, abjad, naibbe) a porovnává otisk jejich vlastností s rukopisem B. |
| `scripts/machines_grille.py` | 13 | [Stroje](scripts/stroje.md) | Otáčivá mřížka (čtverec s okénky, čtyřikrát otočený) přeskládá slova, která vyrobila slabičná tabulka nebo dva kotouče; varianty G1 až G3 se porovnávají s rukopisem. |
| `scripts/lamac_sito.py` | 13 | [Lamače](scripts/lamace.md) | Síto programů kola: stará francouzština zašifrovaná dopředu proti 36 měrám rukopisu; `shuffled_wheel` je nula. |
| `scripts/figure_parts.py` | 12 | [Knihovna](scripts/knihovna.md) | Kreslí SVG součástky pro obrázky strojů: kolo z prstenců s ukazatelem, tyč s hranoly, pevný pás s posuvným a tabulka s vybranou buňkou; ukázka do images/stroje. |
| `scripts/wheel_programs.py` | 12 | [Lamače](scripts/lamace.md) | Postupy na kole f57v: `Program`, `Wheel.run(prog, položka, otočení)` → kus textu, `distinct()` slučuje programy se stejnou tabulkou (111 859 v prvním seznamu). |
| `scripts/merge_test.py` | 11 | [Jazyky](scripts/jazyky.md) | Slije rodinu `qok-` ve Voynichově B do jednoho symbolu a porovná shodu sudých a lichých stránek s jazyky a s náhodným slitím stejně početných typů. |
| `scripts/q_origin.py` | 0 | [Šev a stav](scripts/sev-a-stav.md) | Odkud je `q` na začátku slova na stránkách f66r, f49v, f58r, f85r1, f85r2: volná předpona, značka nastavení, z položky `qokar`, přepisové pravidlo, šev přes `q`; MI vlajky `q` s kontexty proti permutaci uvnitř stránky, kontrola zasazenými texty velikosti stránek. |
| `scripts/order_null.py` | 11 | [Šev a stav](scripts/sev-a-stav.md) | Ptá se, je-li pořadí slov víc než tematicky lokální tah plus pravidla hranice: promíchá slova v odstavci, dolosuje předpony `qo-`, `o-`, `q-` podle sousedního znaku a měří MI slov. |
| `scripts/unglued.py` | 11 | [Slovo](scripts/slovo.md) | Vyrábí rukopis s rozříznutými slepenými slovy (opatrná a volná podoba), ukládá ho jako korpus čitelný jako původní přepis a měří vlastnosti textu na něm. |
| `scripts/f57v_drawing.py` | 11 | [Kolo f57v](scripts/kolo-f57v.md) | Kreslí čistý výkres f57v s přepisem v EVA u každého slova v úhlu a prstenci, kde stojí na skenu, jak jej čte RemoteFox. |
| `scripts/kostra.py` | 11 | [Lamače](scripts/lamace.md) | Kostra kola se stavem: `Skeleton` → `Device`, `encipher`, `Unwinder`, nula `shuffled_device`; základ pater 1 až 5. |
| `scripts/f66r_along_rings.py` | 10 | [List f66r a sloupce značek](scripts/list-f66r.md) | Běží text f66r podél textu prstenců f57v? Hledá první slova prstence 3 v textu knihy, nejpodobnější položku kola ke každému slovu listu a nejdelší společný běh podél prstenců 3 a 1. |
| `scripts/machines_synthesis.py` | 10 | [Stroje](scripts/stroje.md) | Syntéza tří strojů mechanismus.md se společným listem (jádra slov x počet `e` se zadním kusem) a opisem: začátek slova ze švu, začátek řádku z tabulky, zalomení řádku. Sdílejí ho další stroje. |
| `scripts/state_kinds.py` | 10 | [Šev a stav](scripts/sev-a-stav.md) | Postupně přidává vrstvy stavu kola (poslední znak, znak vymyšlený na začátku řádku, místo v řádku, kolo archu) a ptá se uvnitř archu, zda stav mění, co následuje za slovem. |
| `scripts/canon_alphabet.py` | 10 | [Lamače](scripts/lamace.md) | Abeceda kola podle kanonu: `unit_readings` dává všechna čtení slova v abecedě jednotek jako alternativy (rodina `a` jedna jednotka, lavice se znakem, `k`/`t` a `p`/`f` zvlášť); rukopis i kusy kola jdou týmž převodem. |
| `scripts/fingerprints.py` | 10 | [Lamače](scripts/lamace.md) | Otisky mechanismu: deset čísel, která zařízení s kolem nechá v textu bez ohledu na jazyk; `readings` a `piece_readings` čtou slovo nebo kus v abecedě jednotek. |
| `scripts/sieve_targets.py` | 10 | [Lamače](scripts/lamace.md) | Cílové hodnoty podmínek síta (katalog M1–M27) v abecedě kola podle kanonu, v hrubé abecedě (lavice se znakem jeden symbol), po rukou, podobách a půlkách stránek, s háčkem `r`/`s` i bez; strojově v `data/sieve_targets.json`. |
| `scripts/sieve_grammar.py` | 10 | [Lamače](scripts/lamace.md) | Síto nad gramatikou strojů (vstup, pohyb, úprava, výstup, otočení): generuje programy, píše jimi text s náhodným klíčem a jazykem a vyřazuje ty, které nesplní podmínky; kontrola na zasazených strojích, pilot patra 1 a 2. |
| `scripts/sieve_readback.py` | 10 | [Lamače](scripts/lamace.md) | Podmínka síta „čtení zpět“: čtenář s kolem, klíčem a nastavením rozseká text stroje na kusy kola; podíl písmen s víc než jedním čtením při výhledu 2 jednotek, homofony z libovolné nebo jedné položky buňky; kontrola a pilot nad stroji gramatiky. |
| `scripts/sieve_axes.py` | 1 | [Lamače](scripts/lamace.md) | Osy síta strojů navíc: výběr položky buňky (libovolná, první, nejbližší zobáčku, čtvrtina 1), automat čtvrtin (graf nápisů, rukou, pohledů, volný × po znaku, slovu, řádku × vstup, výstup, obojí), výstup přesně nad úsekem písmene (`arc`), značka nastavení, jen lokální chyby písaře; čtení zpět a cíle po rukou 1, 2, 3. |
| `scripts/sieve_pool.py` | 0 | [Lamače](scripts/lamace.md) | Síto strojů se všemi osami jako rodina poolu: kontrola na zasazených strojích, `jobs`, `run --shard i/n` (patro 1, čtení zpět, patra 2+3 po rukou, checkpoint, průběh), `measure` (vzorek a cena), `summary` (přeživší hodnoty os po rukou). |
| `scripts/line_start_state.py` | 10 | [Lamače](scripts/lamace.md) | Podmínka síta „stav ze začátku řádku“: nese první jednotka řádku (znak navíc) informaci o zbytku řádku nad nulou, která drží šev, místo v řádku a stránku; po rukou a podobách, s háčky `r`/`s` a `n`/`b`; kontrola se zasazeným indikátorem a chybami přepisu. |
| `scripts/marker_position.py` | 10 | [Lamače](scripts/lamace.md) | Značka nastavení (RemoteFox 22. 10.): je první jednotka řádku, první nebo poslední jednotka slova značka, kterou písař opíše ze stavu kola nebo zvolí pseudonáhodně? (a) informace o předchozím kontextu, (b) o následujícím, nad nulou stránka × místo; jen stránky f66r, f49v, f58r, f85r1, f85r2 zvlášť a dohromady; kontrola zasazenými značkami ve tvaru těch stránek, co nemá sílu = nerozlišitelné |
| `scripts/seam_physics.py` | 10 | [Lamače](scripts/lamace.md) | Šev jako fyzická vlastnost kola: předpoví kolo samo (bez klíče) tabulku švu? Pravidla „po kusu z položky s poslední jednotkou X začne další slovo první jednotkou položky na paprsku jiného prstence / ve čtvrtině / vedle“ proti rozdaným prstencům a 19 zamíchaným kolům; nová pravidla vedle `seam_ring_place.py`; kniha a pět stránek; kontrola zasazeným pravidlem |
| `scripts/row_shift_geometry.py` | 10 | [Lamače](scripts/lamace.md) | Odkud se v solveru pohybu M3a berou posuny 1, 3, 6, 10: histogram (místo(další) − místo(tento)) mod 17 sousedních znaků slova na řadě sedmnácti proti 19 zamíchaným řadám (A) a rostoucí krok od začátku slova a řádku (B); kontrola se zasazeným rostoucím krokem a pevnými dvojicemi. |
| `scripts/kostra_p4c_readback.py` | 10 | [Lamače](scripts/lamace.md) | Čte konfigurace kostra_p4c, které skládají nápis f66r (k2c34copy4proj_above, char, merged), i jiný text? Znovu dohledá klíč (při 0 a ≤ 1 chybě), dešifruje odstavce f66r, f58r, f49v, f85r1, f85r2 (start řádku volný), podíl přečtených písmen, latinský LM proti přeházeným písmenům, vazba slovo → slovo; proti konfiguracím s nulovou tabulkou a náhodným klíčům; kontrola zasazenou latinou. |
| `scripts/kostra_p4c_skip_readback.py` | 0 | [Lamače](scripts/lamace.md) | Zpětné čtení kostra_p4c s vynecháním otočení podle pravidla (perioda N = 2–12 písmen, hranice slova, posun ±1 / ±krok, fáze volná po řádku): skládá to nápis f66r s nulou chyb, čtou pravé klíče pět stránek líp než nulové tabulky, náhodné klíče a bez vynechání (podíl přečteného, LM z, `word_link` s nulou seam); kontrola zasazenou latinou s vynecháním. |
| `scripts/canon_recount.py` | 0 | [Slovo](scripts/slovo.md) | Čísla DIVNE, PISARI a SIFRA (Jednotka, Tvar slova, Pořadí) změřená 5. a 6. 10. v EVA se sloučenými volnými tvary znovu v abecedě kola: funkce původních skriptů (`forward`, `facts`, `hands`/`seam_rule`, `seam_languages`, `order_beyond_seam`, `repeats`, `drawing_restart`) nad EVA (reprodukce) a nad kanonem ve čtyřech pevných čteních lavic a `sh`; po rukách 1 až 5. |
| `scripts/bench_reading_axis.py` | 0 | [Slovo](scripts/slovo.md) | Čtení lavice (`ch`) jako osa: `ee` (A, kanon), `e` (B), vlastní jednotka (C), počáteční tvar (D = hodnoty A), volba tvaru jako stav (E); totéž pro `sh` a lavici s vysokým znakem. Na pěti stránkách: pokrytí kusy položek kola proti kolům s přeházenými jednotkami v položkách, splývání slov, šev, stavba slova, řada 3. prstence; kontrola latinou psanou kolem v A/B/C. Poloha lavice v běhu `e` a test, zda volbu tvaru předpoví stav (metoda B2, nula podmíněná předchozím znakem, rukou a hodnotou běhu), s kontrolou zasazeným stavem. |
