# Archiv měření

Stará měření projektu: statistiky, srovnání s jazyky, testy švu, stránky a kola z 1. až 29. 10. 2026. Je to zamrzlý doklad, stejně jako zbytek [archivu](../README.md): nespouští se, nic se odsud neimportuje a výsledek se reprodukuje checkoutem commitu, který cituje řádek FAKTA (sloupec FAKTA).

Většina z nich čte přepis EVA nebo vznikla před kanonem čtení z 19. 10. 2026 (slovo se skládá z kroků kola, rukopis se čte jen v abecedě kola s alternativami). Jejich čísla proto platí jen v tom čtení, ve kterém vznikla. Do poolu ani do nového měření žádný z nich nejde bez přepisu nad `box.sources` (čtení přes kanon, data jen odtamtud).

Sloupec „přepsat“ (v manifestu `prepsat = true`) značí měření, jejichž fakt drží současný obraz (✔ ve `docs/smer.md` nebo v `remotefox/remotefox_sifra_zjisteni.md`): kandidáti na přepis nad boxy, ne hotové výsledky v kanonu.

283 souborů, řazeno podle témat z [INDEX.md](../../INDEX.md).

## Kolo f57v (41)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `f57v_aligned_pair.py` | Otáčí vnitřní kola (prstence 3 a 4) tak, aby proti sobě stály dva znaky před řádky slova ze sloupce f66r, a pro každé místo řady vypíše, co stojí na paprsku ve čtyřech čtvrtinách. |  |  |
| `f57v_centre_languages.py` | Ptá se, zda je osm nápisů ve středu kola slovy evropského jazyka psanými znak za písmeno: hledá vzájemně jednoznačné přiřazení znak-písmeno (sudoku) proti nulám z odstavcových slov. | I97 | ✔ |
| `f57v_device.py` | Čte f57v jako doslovný výkres kotoučů: šest otázek (pravidlo ze značek na začátek a konec slova, řada sedmnácti jako okraj kotouče, prázdné pásy, čtvrtý prstenec, osm nápisů, tři zkušební stroje). |  |  |
| `f57v_empty_bands.py` | Prokládá kružnice osmi kruhů kola a měří šířky sedmi pásů mezi nimi, tmavost bodů v pásech, srovnání sloupce značek f66r s obvodem pásů a zda kolo nese druhou řadu proti řadě sedmnácti. |  |  |
| `f57v_hook_shapes.py` | Ptá se, zda háčky 4. prstence, které přepis čte r a s, jsou jeden tvar nebo dva: vyřezává je naslepo s kontrolními znaky a vyhodnocuje odpovědi čtyř čtenářů (běhy modelu). | I79 |  |
| `f57v_index_setting.py` | Zkouší Albertiho index: po každém slově se zobáček v 4. prstence nastaví pod poslední znak slova a další slovo se čte jako místa řady nad jeho znaky; měří shodu výstupu a podíl čitelných znaků. | I93 |  |
| `f57v_items.py` | Ptá se, co říkají položky jednotlivé glyfy plus slovo na f57v (je slovo z nich vyrobeno, indexováno, nebo patří znaky slovu před nimi): každá představa je pravidlo spočtené na všech položkách s kontrolami. | I31 |  |
| `f57v_mark_gaps.py` | Měří na skenu mezery mezi značkami v prstencích 1 a 3 (nejširší úsek bez inkoustu) podle druhu dvojice a ptá se, zda jsou jako mezery mezi slovy, nebo menší, jako mezi písmeny slova. | I60, I87 |  |
| `f57v_mark_pairs.py` | Ptá se, zda jsou dvojice značek v prstencích f57v substituce: kde stojí jejich glyfy ve slovech a zda má slovo začínající prvním glyfem dvojče s druhým na jeho místě; k tomu obrázek. | I37 |  |
| `f57v_mark_readings.py` | Zkouší třináct čtení skupiny značek na prstencích 1 a 3 proti tabulce švu textu: kterému čtení (značka patří slovu před, dvojice je sama šev, značky nic) kolo řekne, co tabulka. | I90 | ✔ |
| `f57v_marks_seam.py` | Ptá se, zda jsou položky značky-pak-slovo příklady švu: začíná slovo za skupinou značek tak, jak začínají slova textu za slovem končícím poslední značkou skupiny, proti slovům přeházeným mezi skupiny. | I38 |  |
| `f57v_quarter_words.py` | Ptá se, zda se čtyři čtvrtiny kola liší v tom, co v nich stojí, a zda nápisy středu jdou se čtvrtinami, které spojují; nerovnoměrnost tabulky proti přeházení položek v rámci prstence. | I73 |  |
| `f57v_reading_direction.py` | Ptá se, zda se text prstenců 1 a 3 čte zprava doleva: zvlášť glyfy uvnitř slova pozpátku (slovo v textu, koncovka, platný tvar, vzor, model sousedních glyfů) a pořadí slov. | I69 |  |
| `f57v_rewrite_rule.py` | Ptá se, zda je první čtvrtina prstence 3 záznamem přepisovacího pravidla se dvěma příklady (dvě značky, pak slovo začínající první a končící oběma kolem jednoho středu): na kole i v knize. | I68 |  |
| `f57v_ring1_gaps.py` | Jsou `sa`, `l`, `y` na začátku prstence 1 jedno slovo nebo tři položky? Měří na sken mezery v inkoustu rozvinutého prstence a řadí je mezi mezery uvnitř položek a mezi nimi. |  |  |
| `f57v_ring1_start.py` | Je `sa l y` na začátku prstence 1 jedno široce psané slovo, nebo tři značky? Změří mezery mezi sousedními položkami prstence a vyřízne z skenu spoj prstence. |  |  |
| `f57v_ring3_second_place.py` | Co má prstenec 3 pod čtyřmi 171 řady, jak je nakreslen a po otočení o druhé místo? Počítá, kolik otočení prstence 3 dá pod 171 řady stejně mnoho slov s hrazdou a `e`. |  |  |
| `f57v_ring_order.py` | Jsou prstence 1 a 3 jeden text čtený od prstence 3 a dál prstencem 1? Měří mezeru ve švu prstence, šířku písmene podél něj, sousedy kolem začátku a vzdálenost sdílených věcí v úhlu proti otočenému prstenci. | I67 |  |
| `f57v_seam_on_wheel.py` | Je kolo tabulkou švu? Dvojice poslední-první glyf sousedních slov textu se srovnává s dvojicemi sousedních položek kola ve čtyřech směrech a ve všech šesti podobách textu. |  |  |
| `f57v_sign_search.py` | Kde jinde v rukopisu stojí znak dvanáctého místa řady? Hledá podle tvaru inkoustu na všech skenech kousky podobné čtyřem vzorům (kosinová podobnost, natočení) a skládá nejpodobnější na list. |  |  |
| `f57v_two_wheels.py` | Kolo f57v vzaté jako dvě kola po dvou pásech: kde se dá rozdělit, co nese které kolo a co se shoduje na jednom paprsku, když se vnitřní kolo otáčí o STEP stupňů. |  |  |
| `f57v_words.py` | Slova kola f57v v ostatku rukopisu: která stojí jen na kole, kde jinde, jak často první nebo poslední na řádku, kde stojí `dairal` a na kterých stránkách se hromadí vzácná slova kola. | I64, I65, I66 |  |
| `f57v_words_among_kinds.py` | Jsou slova na kole f57v psána jako text odstavců, jako popisky, jako texty v kruzích, nebo jako nic z toho? Měří podíl slov nikde jinde, častých jinde, vzoru a začátků `o` a `q`. |  |  |
| `line_position_profile.py` | Nese místo slova v řádku to, co třetí prstenec kola ukazuje jako posloupnost: počet `e` a smyčku galgenů? Profil po místech od začátku a od konce proti náhodnému pořadí slov. | I96 |  |
| `line_setting.py` | Existuje nastavení zařízení měnící se s každým řádkem a nikde nezapsané? Shoda dvou míst téhož řádku proti stejnému místu jiného řádku téže stránky, bez znalosti kola. | I91 |  |
| `mark_pairs_in_text.py` | Dělá text jednoho písaře s dvojicemi značek z kola f57v něco, co nedělá s jinými dvojicemi glyfů (čtení dvojic jako přepisovacích pravidel)? 56 čísel pro každou dvojici, zasazené pravidlo. | I76 |  |
| `mark_pairs_inverse.py` | Čtou-li se dvojice značek z kola jako přepisovací pravidla: střídají se dvě hrany slova na týchž zbytcích, nebo jedna nahradila druhou? Překryv množin zbytků proti hypergeometrickému očekávání, z-skóre. | I94 |  |
| `quarter_automaton.py` | Ptá se, zda je střed kola automat nad čtyřmi čtvrtinami řady na stránkách f66r, f49v, f58r, f85r1, f85r2: `f`/`p` jako otisk půlky stavu, HMM se 4 stavy vázaný na obsah čtvrtin proti 19 zamíchaným kolům, nápisy středu jako podmínky přechodu (Mealy), vysoký znak `k`/`f\|p`/`t` jako otisk polohy; kontrola ve velikosti stránek. | I166 | ✔ |
| `quarter_graph_walk.py` | Ptá se, zda text po řádku chodí po čtvrtinách kola skoky přechodového grafu (třídy E, EA, A, N) a zda je slovo výstupem přechodu (Mealy) nebo stavu (Moore). | I101 | ✔ |
| `quarter_walk.py` | Ptá se, zda je čtvrtina kola stav, který se po řádku posouvá dopředu: třída slova E, EA, A, N podle `e` a rodiny `a`, podíl kroků vpřed proti zamíchaným slovům a kontrolnímu proudu. | I95 |  |
| `quarter_walk_position.py` | Ptá se, zda dopředný posun tříd E, EA, A po řádku přežije nulový model, který drží místo slova v řádku (výměna slov mezi řádky jen na stejné pozici). | I95 |  |
| `readers_f57v.py` | Tabuluje odpovědi pěti slepých čtenářů středu f57v, otočené zpět na stránku klíčem natočení: odkud je která postava vidět a kdo na koho ukazuje. | I33 |  |
| `row_shift_geometry.py` | Odkud jsou posuny 1, 3, 6, 10 míst řady, které se naučil pohybový solver (`solver_kolo_motion` M3a); dvě levná čtení bez HMM. | I157 | ✔ |
| `wheel_alphabet.py` | Je kolo na f57v abecedou nastavení? Porovnává glyfy samostatných znaků v prstencích 2 a 4 s glyfy, které v knize slouží na okraji (před řádkem, před odstavcem, na začátku popisku). | I44 |  |
| `wheel_part_gate.py` | Brána jednotky část slova ↔ položka kola: podíl typů a tokenů začátků, jader a koncovek rukopisu (A, B) rovných textu položky (přesně, po kanonu, dvě sousední položky) po prstencích, pokrytí slov proti nule (glyfy prstence zamíchané se zachováním délek) a zasazenému stroji; čtení lavic `--sh bench. |  |  |
| `wheel_periods.py` | Je v textu vidět otáčející se kolo? Hledá periodu kola P v řadách předních kusů, počtů e a zadních kusů slov po rukách přes skládání se zpožděním. |  |  |
| `wheel_ring3_parts.py` | Co nese stopa prstence 3 v bráně částí slov: příspěvek každé části a vyřazení každé položky, dvě nuly (zamíchané glyfy, položky ostatních prstenců stejné délky), pět podob × půlky stránek, kontrola zasazením, podíl informace švu. |  |  |
| `wheel_ring4_step.py` | Říká krok po prstenci 4 kola f57v šev ruky 1 a závisí na čtení prstence? Pravidlo posledního glyfu na prstenci 4 a prvního glyfu o pevný počet míst dál ve čtyřech čteních. | I81 |  |
| `wheel_skeleton.py` | Říká kolo, které glyfy jsou písmena? Slova se zredukují na znaky kola a na zbytek a měří se vazba kostry na další kostru ve vzdálenosti 1 až 3 v řádku. | I35 |  |
| `wheel_two_rings.py` | Je šev dvojice prstenců kola otočených proti sobě? Poslední glyf předchozího slova se hledá na jednom prstenci, první glyf slova stojí na druhém po otočení o phi. | I80 |  |
| `wheel_two_rings_hooks.py` | Zúžený test dvou prstenců (wheel_two_rings.py) znovu se třemi háčky prstence 4 čtenými r místo s; nic jiného se nemění. | I80 |  |

## List f66r a sloupce značek (35)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `column_f49v.py` | Ptá se, co říká okrajový glyf f49v o svém řádku: sdílí řádky pod stejným glyfem skupinu glyfů v prvním či libovolném slově a jsou si řádky na stejném místě tří cyklů podobnější. | E18 |  |
| `column_f66r.py` | Ptá se, zda sloupec jednotlivých glyfů na f66r jde v pořadí prstence f57v: počet kroků zpět, kroků vpřed a nejdelší běh vpřed; srovnává se sloupcem f49v a se zamíchanými glyfy. | E22 |  |
| `column_ring_order.py` | Zjišťuje, zda sloupec glyfů na okraji f49v a prstenec f57v dávají společné glyfy ve stejném pořadí: nejdelší běh zachovávající pořadí prstence proti všem 720 pořadím šesti glyfů. | E22 |  |
| `f66r_across_the_centre.py` | Kam dopadne přímka od znaku před řádkem f66r středem kola f57v a shodují se slova řádku se slovy čtenými od místa dopadu dál? Srovnává s ostatními znaky prstence 4. |  |  |
| `f66r_along_rings.py` | Běží text f66r podél textu prstenců f57v? Hledá první slova prstence 3 v textu knihy, nejpodobnější položku kola ke každému slovu listu a nejdelší společný běh podél prstenců 3 a 1. |  |  |
| `f66r_column_alone.py` | Co o sobě říkají dva sloupce f66r bez řádků textu? Zkoumá varianty slova se znaky skupiny, zda je sloupec slov souvislý text podle švu a zda jde sloupec znaků číst jako řetěz. | I77 |  |
| `f66r_column_line_edges.py` | Jsou slova sloupce f66r slovy okrajů řádků? Počítá, jak často je slovo poslední a první na řádku v odstavcích knihy, proti slovům stejné četnosti a délky a tvaru. | I86 |  |
| `f66r_column_words.py` | Z čeho jsou slova sloupce f66r, když každé leží na své položce prstence 4? Sleduje, zda položka je písmeno okraje slov knihy, a kde na kole stojí slova začínající `qo`. |  |  |
| `f66r_compound_signs.py` | Co stojí za hypotézami o složených znacích: položky kola s hrazdou v lavici a s `a` plus zavírací znak, slova f66r s takovou hrazdou rozložená třemi způsoby a počty jejich výskytů v knize. |  |  |
| `f66r_counting.py` | Je znak sloupce f66r počet? Odpočítává místo znaku v řadě sedmnácti podél prstence 1, 3 nebo 4, nebo podél řádku, a zkouší shodu začátku slova s položkou, proti nulovému rozdělení. | I83 |  |
| `f66r_f_and_p.py` | Kde stojí `f` a `p` v textu f66r: vypisuje po odstavcích a řádcích každé slovo listu s `f` nebo `p` a značí první slovo odstavce. |  |  |
| `f66r_gallows_and_e.py` | Řádky f66r jen s hrazdou každého slova a počtem `e` za ní (hrazda uvnitř lavice velkým písmenem); list k prohlížení, nic se nepočítá. |  |  |
| `f66r_letter_play.py` | Tahák ke hře s písmeny: ke každému slovu sloupce f66r a znaku vedle něj všechna místa kola, kde znak stojí sám, se sousedy na prstenci a položkami na stejném paprsku. |  |  |
| `f66r_line_decoding.py` | Řádky f66r protažené kolem f57v se znakem vedle řádku jako nastavením: první slova řádku rozložená na začátek, jádro a konec, položky kola v řádku a znaky řady na jejich paprsku. |  |  |
| `f66r_line_parts.py` | Co dělá znak před řádkem f66r (a slovo sloupce vlevo) se slovy řádku? Hledá, které části slov (začátek, jádro, konec, první a poslední glyf) chybí nebo přebývají, existuje-li pravidlo znak na děj. | I72 |  |
| `f66r_lines_alike.py` | Jsou řádky f66r varianty jedné věty a drží stejný počet slov z nějakého důvodu? Podobnost slov na stejném místě dvou řádků a rozptyl počtu slov v plných řádcích proti zamíchání. | I78 |  |
| `f66r_lines_from_wheel.py` | Říká znak před řádkem f66r, odkud na kole f57v se berou slova řádku? Hledá celá slova prstenců 1, 3 a 4 v řádku a měří vzdálenost jejich míst od míst znaku. |  |  |
| `f66r_match_calibration.py` | Jak často hledání z `f66r_wheel_match` najde shodu stejně dobrou jako list f66r tam, kde žádná není? Kalibrace na náhodných listech ze slov knihy a znacích vedle kol bez vztahu. | I70 |  |
| `f66r_paragraphs.py` | Kde v odstavcích f66r a f49v stojí číslované znaky sloupce, co stojí na druhých řádcích a jak jsou podobné řádky na stejném místě dvou odstavců? Počty proti přesnému nulovému rozdělení. | I82 |  |
| `f66r_reduced_alphabet.py` | Čte se list f66r dvěma koly f57v po zmenšení abecedy (lavice jako dvě `e`, rodina `a` jako jeden znak)? Zkouší znovu čtení znak po znaku řadou a prstencem 4. |  |  |
| `f66r_rewrite_rules.py` | Patnáct dvojic f66r (slovo sloupce a znaky vedle) jako vzorové příklady pomůcky: které přepisovací pravidla ukazují? Člení slova na začátek, jádro a konec a hledá prosáklé a chybějící znaky. |  |  |
| `f66r_ring_stretch_of_line.py` | Je řádek f66r úsekem prstence f57v napsaným znovu se změnami? Hledá nejlepší běh slov řádku proti položkám prstence po směru i proti němu, s tolerancí jednoho glyfu. |  |  |
| `f66r_setting_by_sign.py` | Nastavuje znak před řádkem f66r dvě kola f57v? Čte řádek jako šifrový kotouč přes nastavení vnitřního kola podle znaku a měří, zda řádky padnou do jedné abecedy, proti znakům rozdaným znovu. |  |  |
| `f66r_sign_address.py` | Je znak před řádkem f66r adresou na kole f57v? Čte řádek od paprsku místa znaku dál po směru a porovnává, kolik slov dá místo vlastního znaku proti místům všech ostatních. |  |  |
| `f66r_sign_pairs.py` | Čte sloupec značek před řádky f66r po dvou jako dvojice nastavení a ptá se, zda obě značky páru stojí spolu na kole f57v (vedle sebe, na paprsku, naproti), proti nulovému přeskládání do párů. |  |  |
| `f66r_signs_under_numbers.py` | Ptá se, zda značky před řádky f66r jsou písmena, která v Albertiho kotouči stojí pod číslovanými znaky řady f57v (169 až 172), po čtvrtinách kola. |  |  |
| `f66r_stateful_wheel.py` | Stateful Wheel: kolo se točí během psaní (po znaku, po slově, obcházení po čtvrtinách, o položku, glyf, délku kusu, písmeno), programy do pěti tahů při 68 otočeních. Rosetta (latinka `u en mue clef` → nápis nad ní, klíč jako constraint problem), Parallel Line (dva řádky bloku = tatáž posloupnost položek ze dvou startů), Page Key (jeden program a klíč na celou f66r, brána a jazykový soudce); zasazené kontroly, zamíchané kolo, náhodné cíle. | I129 |  |
| `f66r_wheel_match.py` | Posouvá pole z kola f57v (položky, slova a znaky prstenců, řada) proti polím z listu f66r (sloupec, slova, řádky) a počítá shody znaků proti nule. | I70 |  |
| `f66r_words_from_circles.py` | Ptá se, zda je sloupec slov f66r blíž kolu f57v než kterémukoli jinému kruhovému textu rukopisu, podobností slov k tvarům prstenců proti vzorku stejně častých a dlouhých slov. | I85 |  |
| `f66r_words_from_wheel.py` | Měří, zda jsou slova sloupce f66r podobnější tomu, co je napsáno na kole f57v (položky a běhy položek prstenců 1, 3, 4), než stejně vzácná a dlouhá slova knihy. | I84 |  |
| `glossary_f66r.py` | Ptá se, zda dvojice sloupců na f66r je glosář: slovo končí či začíná glyfem vedle sebe, slova u stejného páru glyfů se podobají a slovo má dvojče na stránce. | I25 |  |
| `leaf_sign_line.py` | Říká znak před řádkem na f49v, f76r a f66r něco o celém řádku, ne jen o prvním slově? Řádky se stejným znakem porovnává s řádky s různým znakem ve čtyřech profilech, nulou je zamíchání znaků. | I104 | ✔ |
| `line_start_seam.py` | Je písmeno navíc před prvním slovem řádku totéž co poslední glyf slova před ním, tj. nastavuje další slovo stejnou tabulkou jako šev? Tabulka se učí na švu a testuje na písmenech navíc a na listech f49v, f76r, f66r. | I99 |  |
| `margin_key.py` | Je sloupec glyfů na okraji f49v písmeno otevírající řádek napsané zvlášť? Podíl řádků herbářových stránek ruky 1, jejichž první slovo bez prvního glyfu je slovo téže ruky; f49v, f76r a f66r mezi stránkami. | E18 |  |
| `setting_marks.py` | Hledá sedmi způsoby místa, kde písař mohl zapsat nastavení pomůcky (řada značek ve stálém pořadí, klíč, počítadlo), podle známého sloupce na f49v a prstence na f57v. | E19, E20 |  |

## Šev a stav (44)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `boundary_direction.py` | Ptá se, která strana hranice slov se přizpůsobuje: konec prvního slova podle začátku druhého (regresivně), nebo začátek druhého podle konce prvního (progresivně), uvnitř téhož kmene. | D6 |  |
| `class_seam.py` | Hledá skrytý proud symbolů za slovy po odstranění švu: rozdělení slovních typů do tříd poměřuje s nulou, která šev přesně zachovává; kontrola latinským textem napsaným jedno písmeno na slovo. | D18 |  |
| `content_distance_profile.py` | Měří, zda pořadí v jádru slova podél řádku je řetěz od slova ke slovu, stav držící několik slov, nebo vlastnost celého řádku: vzájemná informace podle vzdálenosti a rozptyl mezi řádky. |  |  |
| `content_sequence_mi.py` | Ptá se, zda je v obsahu slov podél řádku nějaké pořadí bez předpokladu jazyka: vzájemná informace slova a předchozího slova nad třemi nulami zachovávajícími šev, případně místo v řádku. | I110 |  |
| `core_order.py` | Měří pořadí slov mimo šev: u dvojic sousedních slov s koncovkou a začátkem, kolik bitů jádro prvního přidá jádru druhého, nad zamícháním; všechny dobové texty hrubým řezem. |  |  |
| `cut_classes.py` | Ptá se na třídy slov a pořadí tříd po rozříznutí slepených slov: padnou stejná slova do týchž tříd a stojí krátké kousky jako funkční slova; je vazba tříd nad švem švem v jiném převleku. | P46, P47 |  |
| `doubled_start.py` | Ptá se, zda se začátek slova vynechává tam, kde by zdvojil poslední glyf předchozího slova (Mantel-Haenszel poměr šancí), s kontrolou zamíchaných začátků a vloženého pravidla. | I47 |  |
| `ending_given_state.py` | Ptá se, zda koncovku slova dává zbytek slova a zda k tomu něco přidá slovo před ním; vedle start_given_state.py, s vloženým pravidlem jako kontrolou. | I56 |  |
| `ending_swap.py` | Ptá se, zda si podobné koncovky vyměňují místo mezi stránkami na dvou stranách archu malým klíčem, módou kusů nebo koncem řádku; části pieces, old, company, lineend. | A34, H17 |  |
| `grammar_tests.py` | Testy ze syntézy gramatiky: proč ruka 1 píše `chol daiin` častěji než `daiin chol` (slovo, glyf, místo v řádku) a zda je tvar popisku jen tvar slova bez pokračování. | P9, P10, P11 |  |
| `grammar_tests2.py` | Tři další testy ze syntézy gramatiky; mimo jiné zda koncovka říká, kam slovo patří (podobnost levých a pravých sousedů slov se stejnou koncovkou), proti zamíchání a dobovým textům. | P12, P13, P14 |  |
| `group_keys.py` | Ptá se, zda za skupinami řádků (podle prvního glyfu, stránky, archu) stojí klíče nebo otáčené rotory: zda je text uvnitř skupin ostřejší a zda je rozdíl dvou skupin přejmenování. | H17 |  |
| `hidden_class.py` | Obecný test zprávy se zachovaným pořádkem: hledá libovolné rozdělení typů slov do K tříd, pod nímž na sobě slova ob dvě místa nejvíc závisí, a měří závislost na druhé polovině řádků. |  |  |
| `hidden_wheel.py` | Ptá se, zda je třída slova krokem na kole se skrytou polohou: hledá v toku kroků informaci druhého řádu, kterou by řetěz prvního řádu nedal, proti nulám a zasazeným latinským textům. | F22 |  |
| `lexical_share.py` | Kolik informace o následujícím tokenu nese předchozí token lexikálně a kolik jen o začátku následujícího; slova rukopisu proti slabikám srovnávacích textů. | F4 |  |
| `line_initial_units.py` | První jednotka řádku v abecedě jednotek jako indikátor otočení (20. 10.): jak často stojí v řadě prstence 2, jak se liší od první jednotky slova uvnitř řádku a závisí na ní zbytek řádku; totéž pro poslední jednotku slova (pravidlo předchozího slova); nula přeházené začátky uvnitř stránky. |  |  |
| `order_beyond_seam.py` | Měří, kolik pořadí slov zbývá za švem: nulový model zachovávající první a poslední znak slova, přidávané normalizace přepisu, opakované trojice slov a bity, které přidá předchozí slovo. | F18 |  |
| `order_null.py` | Ptá se, je-li pořadí slov víc než tematicky lokální tah plus pravidla hranice: promíchá slova v odstavci, dolosuje předpony `qo-`, `o-`, `q-` podle sousedního znaku a měří MI slov. | D11, F10 |  |
| `owed_tests.py` | Počítá testy navržené v projektu a dosud nespočtené: okrajový znak f49v, f76r, f66r a navíc písmeno prvního slova řádku jako slovo před, konec řádku proti začátku dalšího; stavy v prstencích f57v. |  |  |
| `parts_given_states.py` | Měří, který čitelný stav (znak před slovem, začátek řádku, stránky, archu) řekne víc o začátku a konci slova, proti rozdání částí mezi slova se stejným zbytkem. | I57 |  |
| `seam_as_shift.py` | Ptá se, zda jsou začátky slov po různých koncích jedno rozdělení posunuté po kruhu (šev jako otáčení kola), a ověřuje dvě podmínky, které z toho plynou bez znalosti pořadí na kruhu. | I43 |  |
| `seam_depth.py` | Měří, jak hluboko do dalšího slova šev sahá: které dvojice sousedních slov stojí nad nulou a pod nulou a jak často má další slovo vysoký znak podle posledního znaku slova před ním. | D18 |  |
| `seam_key.py` | Ptá se, zda je poslední znak slova klíč ke čtení dalšího slova; tři pohledy, každý proti nule, která drží už známé, a každý pouštěný i na vnuceném klíči. |  |  |
| `seam_physics.py` | Šev jako fyzika kola: předpoví místo, kde kolo stojí po posledním kusu slova, z kola samého první jednotku dalšího slova? | I167 | ✔ |
| `seam_ring_place.py` | Říká místo poslední jednotky slova na prstenci f57v první jednotku dalšího slova v abecedě kola? (I75 a I81 znovu v kanonu) | I154 | ✔ |
| `seam_rule.py` | Měří, jak přísné je pravidlo na švu: podíl a lift prvního znaku po každém posledním znaku, hádání začátku slova z postupně přidávaných prediktorů a srovnání na period textech. | D14, D15 |  |
| `shape_or_word.py` | Ptá se, zda vazbu sousedních slov nese tvar slova, nebo slovo samo: slova se nahradí tvarem a dvojice se počítají proti stejné nule. | F24 |  |
| `start_given_state.py` | Ptá se, zda začátek slova plně dává konec slova před ním a zbytek slova, jak by to měl stav kola při čtení stavu z posledního znaku. | I55 |  |
| `state_from_seam.py` | Ptá se, zda šev otáčí tabulkou: zda poslední znak předchozího slova určuje, jak se slovo čte; vazba sousedních typů slov proti tabulkové šifře se stavem. | I36 |  |
| `state_groups.py` | Ptá se, zda existuje kolo nastavené stránkou: jednoduchá seskupení stránek (po dvou, po čtyřech, strana, druh, sešit), uvnitř nichž stav mění, co následuje. | I50 |  |
| `state_groups_power.py` | Kontrola síly testu state_groups.py: pozná skutečné seskupení zasazeného kola od seskupení bez smyslu u téhož zasazeného textu. | I50 |  |
| `state_groups_power2.py` | Dvě mezery testu kola nastaveného stránkou: síla pro kola s více nastaveními (strana, druh stránky, sešit) a nula z náhodných seskupení stránek téže velikosti. | I50 |  |
| `state_groups_search.py` | Hledá seskupení archů, uvnitř nichž šev mění, co následuje, a ověřuje, zda seskupení nalezené v jedné půlce řádků platí i v druhé. | I52 |  |
| `state_key_content.py` | Dva testy stavu zařízení v řádku, stav = čtvrtina řádku a poslední znak předchozího slova: zda opakovaná slova drží svůj stav a zda stav nese obsah proti zamíchaným řádkům. | I103 |  |
| `state_kinds.py` | Postupně přidává vrstvy stavu kola (poslední znak, znak vymyšlený na začátku řádku, místo v řádku, kolo archu) a ptá se uvnitř archu, zda stav mění, co následuje za slovem. | I42 |  |
| `state_kinds_size.py` | Ptá se, kolik textu by potřeboval test obou kol najednou, aby rozhodl: zda rukopisu chybí malá část, nebo řád. | I53 |  |
| `state_line_cycle.py` | Ptá se, zda existuje plán nastavení po řádcích: zda číslo řádku v cyklu mění, co následuje, jak by dělal sloupec šesti značek na f49v. | I51 |  |
| `state_line_cycle_hand1.py` | Ptá se čtyřmi otázkami, zda je cyklus tří řádků u ruky 1 cyklus, místo na stránce, nebo náhoda. | I51 |  |
| `state_line_cycle_power.py` | Kontrola síly testu state_line_cycle.py: pozná skutečný cyklus zasazeného plánu od číslování bez smyslu u téhož zasazeného textu. | I51 |  |
| `state_tagged_words.py` | Ptá se, zda na sobě slova závisejí po rozluštění posledním znakem předchozího slova: slovo označené stavem je rozluštěné slovo až na přejmenování, pro každou šifru toho druhu. |  |  |
| `tie_by_distance.py` | Mění se pořadí slov v řádku oproti pořadí řeči? Měří vazbu častých typů slov podle vzdálenosti uvnitř řádku bez švu proti nulám a kontrolám (jazyk, tabulková šifra, prohození ve dvojicích). | F25, F26 |  |
| `type_neighbours.py` | Mají časté typy slov vlastní sousedy nad švem, a nese je slovo, nebo jeho tvar? Měří vazbu typu na slovo vpravo v řádku proti nulám zachovávajícím šev. | F23 |  |
| `word_joints.py` | Je skutečná mezera před jádrem dalšího slova? Vzájemná informace částí slova (předpona, jádro, přípona) uvnitř slova a přes mezeru, jazyky A a B, jak psáno a opatrně rozříznuto. | D19 |  |
| `word_link_check.py` | Kontrola `word_link.py` (vazba slovo → další slovo uvnitř řádku proti permutaci v řádku), její hodnota na rukopisu a zpětné čtení hotových běhů. | I162, I163 | ✔ |

## Řádek a stránka (37)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `acrostic.py` | Testuje hypotézu akrostichu (zpráva v prvních glyfech řádků): entropie a řád proudů prvních a posledních glyfů řádků a odstavců proti zamíchání uvnitř stránek a proti dobovým textům. | E12, E16 |  |
| `acrostic_order2.py` | Ptá se, zda sloupec prvních glyfů řádků má paměť delší než jeden řádek: kolik bitů přidá glyf o dva řádky výš. | E16 |  |
| `burst_structure.py` | Ptá se, co dělá častá slova shlukovitými: stránka, pomalý posun, nebo krátké běhy; porovnává poloviny stránek, páry slov stoupajících a klesajících společně a kontroly zamícháním. | H4 |  |
| `climate_features.py` | Testuje jednoduché rysy slova po jednom: kolik bitů o hodnotě rysu řekne stránka nad zamícháním po stránkách skupiny. | H8, H9 |  |
| `drawing_restart.py` | Ptá se, zda písař po kresbě začíná znovu jako na začátku řádku: srovnává první slovo za kresbou s prvním, vnitřním a posledním slovem řádku v pěti ukazatelích. | A35 |  |
| `extra_letter.py` | Rozebírá písmeno navíc před prvním slovem řádku odděleně od slova pod ním: jak často vzniká, která písmena, svislé pravidlo mezi řádky a co písmeno následuje. | E14 |  |
| `f_and_p_paragraphs.py` | Ptá se, zda se uvnitř odstavce drží jen jedno z f a p: sousedé stejné písmeno a odstavce s jediným z nich, proti přeházení f a p v rámci stránky a vloženému stavu. |  |  |
| `grid_order.py` | Ptá se, zda je text přeskládaný: zda slovo navazuje na slovo pod sebou v mřížce řádků (posun od -3 do 3) víc než na sousední, proti zamíchání a dobovým textům psaným po sloupcích. | E15 |  |
| `hands.py` | Měří pravidla písma ruku po ruce (bity na glyf, koncovky, šev `qo-`, začátky a konce řádků, první slovo odstavce), zda jeden systém učili pět písařů. | H11 |  |
| `hands_full.py` | Pouští hlavní analýzy zvlášť pro každého písaře: síto faktů, zisky lm_gain, asymetrii pořadí, předvídatelnost mezery a efekt archu uvnitř ruky. | H12 |  |
| `line_box_ends.py` | Vynechává rámeček řádku psaní na koncích řádku nebo v mezeře mezi kusy řádku? Hledá inkoust mimo rámečky, kontrola uměle zkrácenými rámečky. |  |  |
| `line_colour_sources.py` | Odkud se bere barva řádku (podíl dvousmyčkových galgenů, počet `e`, podíl třídy A)? Zkouší první glyf, délku, místo v odstavci, řádek nad ním, odstavec, list a oddíl; podíl rozptylu proti permutaci. | I112 | ✔ |
| `line_composition.py` | Má řádek složení, které by po přeházení textu uvnitř řádku zůstalo? Vlastní hodnoty kovariance počtů tříd slov na řádek proti zamíchaným slovům; měří vyváženost směsi tříd bez znalosti tříd. | F28 |  |
| `line_end_hand1.py` | Proč se na konci řádku u ruky 1 zmenšuje rodina slov na r, l, m? Rozklad rodiny podle glyfu před koncem, co stojí na konci místo ní, dělení řádků na skupiny, nejčastější a chybějící poslední slova. | A33 |  |
| `line_end_m.py` | Je `m` na konci řádku zapsaná podoba `r` nebo `l`? Třídy, kmeny s chí-kvadrátem, uhodnutí skrytého `r` a `l` z okolí a kontroly se zasazenou záměnou. | A30, A31 |  |
| `line_end_shift.py` | Přidává se na konci řádku `y` nebo se zaměňuje glyf? Rodiny kmene a tvarů porovnává podílem změněné podoby a vahou rodiny na 1000 slov podle místa v řádku. | A30 |  |
| `line_end_y.py` | Jaká slova na `ly` a `ry` stojí na konci řádku? Nejčastější slova, rozložení podle ruky a druhu stránky, tři místa zastavení psaní, délka řádku, slova na `m` pro srovnání. | A30, A32 |  |
| `line_fields.py` | Je řádek záznam s poli? Informace mezi místem a slovem uvnitř řádku nad stejnými řádky s promíchanými slovy; kalibrace generátorem gen_a a period. | F15 |  |
| `line_glyph_reach.py` | Sahá první glyf řádku přes celý řádek, nebo jen k sousednímu slovu? Podíl uhodnutých začátků slov se stavem proti znovu rozdaným začátkům, zvlášť pro druhé, třetí a další slovo. | I59 |  |
| `line_groups.py` | Nesou řádky začínající stejným glyfem jiná slova? Skupiny podle prvního glyfu, podíly koncovek a jader u slov po prvním; test přerozdáním prvních glyfů a umělá kontrola s klíčem. |  |  |
| `line_initials.py` | Tvoří první písmena řádků abecedu nebo číslování? Sloupce prvních glyfů po odstavcích, opakování sousedních řádků a bity předchozího řádku proti zamíchání uvnitř odstavce. | E12, E13 |  |
| `line_key.py` | Tři testy historika: mění se klíč s každým řádkem podle prvního glyfu, nese zprávu jen označená slova, opakují se dlouhé řetězce glyfů v generátoru jako v rukopisu. |  |  |
| `line_key_relations.py` | Mění první glyf řádku vztahy uvnitř řádku (začátek-jádro, jádro-koncovka, šev, sousedé) při nezměněných četnostech? Podmíněná informace I(Y; první glyf podmíněně X) minus I(Y; první glyf). |  |  |
| `line_letter.py` | Nastavuje písmeno navíc na začátku řádku první slovo, nebo je jím jen vybráno? Základ prvního slova proti slovům uvnitř řádku v koncovce, počtu `e` a délce; kontroly a zasazený signál. |  |  |
| `line_shape.py` | Je-li každý řádek vlastní jednotka, jak se vejde do šířky stránky? Rozptyl délky řádku, délka a koncovka slova podle místa; kontroly italštiny sázené do šířky a po větách. | E2 |  |
| `line_start.py` | Začíná řádek slovem se začátkem, nebo holým? Každé slovo odstavcového textu jako začátek, vysoký glyf nebo holé, podle místa v řádku a podle ruky. | A25, E3 |  |
| `line_start_under.py` | Vyhýbá se začátek řádku začátku řádku nad ním, a která část (první glyf řádku, nebo slova bez písmene navíc)? Počet shod pod sebou proti rozdaným hodnotám v rámci stránky. | I46 |  |
| `line_unit.py` | Řádek jako jednotka: co o slově říká jeho místo v řádku, co se děje s posledním slovem a zda perioda mřížkového testu je víc než místo v řádku. | A26, A27, A28, A29, E23 |  |
| `marks_order.py` | Následují glyfy navíc před řádky pevné pořadí pod sebou? Shoda sousedních označených řádků, jednostrannost dvojic, kruhové pořadí vybrané na polovině odstavců a ověřené na druhé. | A23 |  |
| `marks_page.py` | Znamená glyf navíc před řádkem něco uvnitř své stránky, listu nebo ruky? Podobnost dvou řádků se stejným glyfem proti různým ve čtyřech pohledech (koncovky, jádra, slova, začátek). | A24 |  |
| `paragraph_step.py` | Ptá se, je-li odstavec záznam s vlastním obsahem: porovná sdílená slova uvnitř odstavce se sdílenými slovy přes hranici k dalšímu odstavci; kalibrace generátorem gen_d a texty z period/. |  |  |
| `parallels.py` | Hledá paralelní pasáže: rarity slova na dvou místech zarovná okolím slovo po slovu a vypíše nejlepší shody s adresami a rozdíly; srovnává s textem promíchaným po stránkách. | F21 |  |
| `recipes.py` | Měří odstavce a začátky řádků v sekcích herbář a hvězdy/recepty: počty odstavců, slov a rozdíly mezi oddíly. | E5 |  |
| `sheet_climate.py` | Zjišťuje, kolik nezávislých os má podnebí archu (profil podílů koncovek, předpon a jader) oproti slovům náhodně rozdaným na archy. | H7 |  |
| `sheet_test.py` | Ptá se, zda podnebí stránky sleduje obsah, nebo sezení: porovnává podobnost dvou listů jednoho archu s listy sousedními z jiných archů. | H5 |  |
| `todo_rules.py` | Spočítá pravidla, která čtenáři viděli okem (značka řádku před prvním slovem na q, slova, která neotvírají odstavec či řádek, am jen na konci řádku) proti slovům rozmístěným náhodně. | P21, P22, P23, P24, P25, P26, P27, P28, P29, P30, P31, P32 |  |
| `word_distance.py` | Kde je závislost mezi slovy, když ne mezi sousedy? Bity na slovo, které slovo o 1 až 12 míst zpět přidá, rozdělené na pořadí a příslušnost ke stránce, Voynich a texty period. | F16 | ✔ |

## Slovo (42)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `a_family.py` | Počítá, co stojí za každým `a` ve slově (počet čárek `i`, uzavírající znak `n`/`r`), a ptá se, zda `a` s čárkami a koncem tvoří jednu rodinu znaků; srovnává s `o`. | P52 |  |
| `bare_c_as_e.py` | Testuje, zda holé `c` je `e`: porovnává profil sousedů a místa ve slově s ostatními glyfy a vzdálenost `e` k `c` s výběrem vlastních výskytů `e` stejné velikosti. | I111 | ✔ |
| `bench_gallows_as_e.py` | Testuje, zda vysoký znak v lavici (`ckh`, `cth`, `cph`, `cfh`) je `e` + vysoký znak + `e`: místo v řádku, šev za slovem, posun smyček a rozepsané tvary jako slova knihy. | I106 |  |
| `benches_as_e.py` | Testuje, zda lavice `ch` a `sh` jsou běhy `e` (`ch` = `ee`, `sh` = `eye`): rozepsaná dvojčata slov, místo v řádku a první glyf následujícího slova. | I107 |  |
| `bit_channel.py` | Hledá zprávu ve volných variantách (jeden bit na slovo, pevný počet bitů na písmeno): entropie skupin po G volbách na nejlepším posunu proti ostatním posunům; kalibrace dobovými texty. | B8 |  |
| `canon_recount.py` | Přepočítává čísla z `DIVNE.md`, `PISARI.md` a `SIFRA.md` (jednotka, tvar slova, pořadí) v abecedě kola místo v EVA. | I169, I170, I171 | ✔ |
| `chunks.py` | Ptá se, zda jsou písmena Voynichu skupiny glyfů: slova řeže spojováním nejčastějších dvojic (BPE) s počtem kroků podle minima délky popisu a kalibruje na italštině s ukecanou šifrou. |  |  |
| `coin_test.py` | Testuje volbu mezi `k`/`t` a `i`/`ii`/`iii` jako hod mincí: podíl po písařích, opakování po sobě jdoucích voleb na řádku a trojice vzájemně zaměnitelných jednotek. | B3, B4 |  |
| `cut_endings.py` | Ptá se, zda koncovka nebo začátek třídí slovo po rozříznutí (P12): kosinus vektorů levých a pravých sousedů u slov se stejnou koncovkou; srovnání se skutečnými jazyky po stejném poškození. | P45 |  |
| `cut_grammar_tests.py` | Pouští znovu existující gramatické testy P9 až P14 a třídní scripty na textu s rozříznutými slepenými slovy (čtyři podoby) a kontroluje, že podoba `written` dává čísla originálů. | P44 |  |
| `cut_parallels.py` | Hledá opakující se pasáže slov v textu s rozříznutými slepenými slovy a ptá se, zda se pasáží i shodných slov najde víc a jak často je slovo XY v jedné pasáži a X Y ve druhé. | P48, P49 |  |
| `ending_channel.py` | Bere proud koncovek jako vlastní kanál: kolik bitů pomáhá předchozí koncovka, jaká je kapacita koncovky po zbytku slova a stránce, a kalibruje na textech z data/period. | G9 |  |
| `ending_fidelity.py` | Ptá se, zda vzácný kmen drží svou koncovku, když se vrátí na jiném listu: podíl shodných koncovek párů výskytů proti náhodnému rozdělení koncovek. | G12 |  |
| `ending_source.py` | Ptá se, odkud slovo bere informaci o koncovce: z vlastního jádra, z koncovky předchozího slova nebo z prvního glyfu následujícího; učí se na sudých stránkách, hádá na lichých. |  |  |
| `found_spaces.py` | Ptá se, zda jsou písařovy mezery hranice slov: vyhodí mezery a vrátí je modelem slov Goldwater-Griffiths-Johnson (Gibbsovo vzorkování), nejdřív na jazycích jako kontrola, pak na rukopisu. | A47 |  |
| `frame_core_counts.py` | Tři levné počty z teorie 13. 10. (okraje slova nesou polohu, jádro zprávu) na řádcích rukou 2 a 3: nezávislost rámu (začátek × koncovka) a jádra, opakování rámu na vzdálenost 4 slov v řádku a závislost rámu na pořadí řádku na stránce; nula 20 zamíchání. | I118 |  |
| `gallows_split.py` | Ptá se, zda je gallows skutečný oddělovač a mezera něco jiného: řeže proud glyfů před gallows, bez nich a před jiným glyfem a měří počet kusů, bity a zisk predikce. | I9 |  |
| `glued_words.py` | Ptá se, zda jsou slepená slova písařův překlep, nebo způsob mezerování: jak často se krátké kusy píšou spolu se slovem a jak často dvě běžná slova vedle sebe splývají. | A17 |  |
| `glyph_gaps.py` | Měří z obrysů řádků na skenech mezery kolem jednotlivých glyfů v textu a ptá se, zda stojí odděleně jako značky na kole f57v, nebo úzce jako mezery uvnitř slov. | I45 |  |
| `glyph_pairs.py` | Řadí dvojice glyfů podle podobnosti kontextů a ukazuje, jak stabilní je poměr jejich záměny, v češtině, latině, šifrované češtině a Voynichu B. | B1 |  |
| `hidden_space.py` | Hledá glyf, který se chová jako mezera (krátká paměť přes něj, jako přes viditelnou mezeru), aby viditelné mezery mohly být kroky stroje a hranice slov prostého textu uvnitř slov. | I105 |  |
| `increments.py` | Ptá se, zda sousední slova počítají: u dvojic na řádku lišících se v jediném slotu (začátek, jádro, koncovka) měří, zda přechod míří jedním směrem, proti zamíchání. | F19 |  |
| `information_budget.py` | Informační rozpočet slova (14. 10.): kolik bitů nese slovo rukou 2 a 3, kde ve slově sedí, kolik z nich dává kontext (poslední glyf předchozího slova, místo v řádku) a co zbývá na obsah; vedle tytéž bity pro písmeno, slabiku a slovo jazyků. | I119 | ✔ |
| `layers.py` | Má slovo dvě vrstvy? Které glyfy drží stálou četnost a které se mění s listem; a jsou kostry slov z vybraných glyfů rozložené jako hod mincí; kalibrace na italštině, latině a generátoru. | H8 |  |
| `padding.py` | Zkouší, zda jde předpona a koncovka slova předvídat a zda jsou výplň: úspěšnost odhadu prvků a Voynichovo B s odebranými `qo-` a `-ey` ve stylu la/ma dekódování. |  |  |
| `part_attention.py` | Měří, která část dřívějšího slova (předpona, jádro, koncovka) říká něco o které části slova s odstupem gap; odečítá promíchání uvnitř stránek, i s hrubým řezem pro texty z period/. | F17, G10 |  |
| `part_dispersion.py` | Ptá se, která část slova nese stránku: informace stránky o předponě, jádře a koncovce v rámci sekce jednoho písaře, a výkyv častých hodnot mezi sousedními bloky. |  |  |
| `pausal_endings.py` | Ptá se, zda koncovka slova závisí na tom, jestli po něm následuje další slovo: koncovky posledních slov řádku proti středním a skóre přepisovacích pravidel; kalibrace na period/. | D16, D17 |  |
| `rare_stream.py` | Ptá se, zda jsou častá slova výplň a vzácná obsah: po odhození DROP nejčastějších typů měří vazbu slovo na slovo, opakované a blízké dvojice; kalibrace na period/. | F13 |  |
| `rare_words.py` | Zjišťuje, co jsou slova psaná jednou (přepsání, slepená slova, výjimky nebo vlastní slova): třídy, blízkost k častým slovům, místo, společnost; na přepisu i rozdělených tvarech. | A20 |  |
| `sign_b.py` | Vypisuje všechna slova s `b` v přepisu (místo, ruka, okolí, pochybnost přepisovatele) a ptá se, zda `b` není `n` zavírající řadu `e`; kreslí obrázek znaku. | P50, P51 |  |
| `slot_info.py` | Měří, kolik bitů nese jednotka slova při znalosti zbytku slova, pro latinu, češtinu přepsanou schématem la/ma a glyfy jazyka B. | A10 |  |
| `slot_rings.py` | Rozřezává slovo na deset míst (začátek, lavice, vysoký znak, `e`, `i`, `d`, zakončení, `y`) a měří možnosti každého místa, vazby mezi místy a to, které drží své nastavení. | A13, A14, A15 |  |
| `space_info.py` | Smaže mezery a zkouší je vrátit podle dvou znaků vlevo a vpravo; hlásí podíl mezer, přesnost a vysvětlený díl pro rukopis, period texty a generátor. | E11 |  |
| `spaces_test.py` | Tři pohledy na mezery: co stojí před `q` uvnitř slova, zda `qo` po `y` je pravidlo nebo kolokace, a otisk textu s mezerami slepenými. | D7 |  |
| `split_test.py` | Ptá se, zda jsou dva podobné symboly ve skutečnosti dvě písmena: model s jednou osobností symbolu proti modelu se dvěma skrytými třídami (EM), učení na sudých stránkách a skóre na lichých. |  |  |
| `stable_classes.py` | Hledá v počtech značek po blocích tiché směry, jejichž počet by u písmenové šifry odpovídal počtu písmen, protože součet všech tvarů jednoho písmene sleduje jeho stálou četnost. |  |  |
| `strict_variants.py` | Zkouší přísně slučovat typy slov na varianty téhož slova podle kontextů; validace na čisté češtině, šifře J. a na rukopisu B. |  |  |
| `tree_index.py` | Hypotéza kamaráda: slovo je cesta předpona-jádro-přípona ve stromovém slovníku. |  |  |
| `variant_code.py` | Je ve volných variantách (k/t, ch/sh, ain/aiin, e/ee) zpráva? Čte proud variant bez zarovnání jako entropii bitu po k předchozích a porovnává s řetězci prvního řádu a s zamíchanými řádky. | B9 |  |
| `word_bits.py` | Kolik bitů nese jedna jednotka textu po tvarech a kolik malého jádra dělá řez? Entropie předpony, jádra a přípony podle word_parts na všech podobách korpusu včetně slepených kbelíků. | A49 |  |
| `words_once.py` | Co jsou slova psaná jednou? Rozebírá slova psaná jednou ve volném korpusu a kolik jich zbude strojům po odečtení všeho vysvětlitelného. | A36, A37, A38, A39, A40, A41, A42, A43, A44 |  |

## Jazyky (21)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `agglutinative.py` | Srovnává shodu slov Voynichova B s maďarštinou, finštinou a baskičtinou a zkouší, zda sloučení variant slov (po šifře dva kódy na písmeno) vrátí aglutinační obraz. |  |  |
| `burst_scan.py` | Aplikuje míry z 1. 10. 2026 (shluky častých slov, klima koncovek a začátků, počet koncovek pro 90 %) na každý dobový text z alespoň 12 tisíc slov proti třem skupinám Voynicha. | G5, G7, H3 |  |
| `candidate_check.py` | Pouští na zadané jazykové skupiny z period/ všechny testy odlišující kandidáty (koncovky, shoda koncovek, protéza, entropie slov, Zipf) s Voynichem A a B jako referencí. | G4 |  |
| `core_matching.py` | Páruje graf přechodů jader Voynichových slov (bez předpony a koncové třídy) se slovy skutečných jazyků; kalibrace italštinou zapsanou slovní šablonou. |  |  |
| `cross_match.py` | Páruje nejčastější slova mezi jazyky (latina, staročeština, čeština, italština, španělština) a Voynichovo B a ptá se, zda párování najde skutečné překlady; normalizuje stropem shody. |  |  |
| `ending_government.py` | Měří, kolik informace nese slovo před slovem o poslední glyfu následujícího (vazba) a obráceně, nad stejnými páry znovu spárovanými, s kontrolami na italštině. | G2 |  |
| `ending_languages.py` | Ptá se, které jazyky a písma ztrácejí shodu koncovek sousedních slov jako rukopis; měří jako endings.py na všech korpusech a na italštině a latině psaných simulovanými písmy z forward.py. | G1 |  |
| `ending_typology.py` | Ptá se, zda statistika koncovek pozná jazyk: počet koncovek pokrývajících 90 % slov, bity v poslední glyfě, koncovek na kmen; vzorky se přiřazují nejbližšímu sousedovi a pak se vyhledá místo rukopisu. | G5, G6, G8 |  |
| `glued.py` | Zkouší hypotézu H17: evropský jazyk psaný po hebrejsku s krátkými funkčními slovy slepenými k dalšímu slovu; měří vzdálenost otisku od Voynich B a slučování koncovek. |  |  |
| `homophone_scan.py` | Hledá, který dobový text zapsaný s K pravopisy na slovo dá Voynichův pár (asi 9 bitů na slovo, žádný zisk slovo ke slovu): bity, třídní zisk a slovní zisk lm_gain. | F12 |  |
| `hop_match.py` | Hledá jednu permutaci slov, která přiloží všechny matice skoků (vzdálenost 1, 2) jednoho textu na druhý, a porovnává shodu jazyka sama se sebou, s Voynichem B a s Voynichem B qok. |  |  |
| `human_randomness.py` | Porovnává v oknech WINDOW slov bohatost slovníku (různá slova, hapaxy, nejčastější slovo, opakování za sebou) u Voynichu, dobových textů a lidmi vymyšleného nesmyslného textu z gibberish/. | C9 |  |
| `lm_scan.py` | Hledá mezi všemi texty z period/ o aspoň 12 tisících slov text, jehož další slovo je z předchozího stejně nepředvídatelné jako v rukopisu; řadí podle zisku z lm_gain. | F1, F11 | ✔ |
| `order_asymmetry.py` | Ptá se, má-li pořadí sousedních slov směr: asymetrie dvojic u a v, dvojice na jeden znak a směr jednoznakových změn; kalibrace na textech z period/ a generátoru gen_a. | F14 |  |
| `posforms.py` | Hledá polohové tvary znaků jako v arabštině a hebrejštině: páry znaků s podobným kontextem a odlišnou polohou ve slově, srovnané s pravými scripty. |  |  |
| `sanskrit_check.py` | Měří stejné veličiny (velikost slovníku, jednou psané jednotky, opakované dvojice, co jednotka říká o další) na sanskrtu, páli a tibetštině po slovech i po slabikách proti rukopisu. | C11 |  |
| `seam_languages.py` | Srovnává rukopis se šesti jazyky, které mají šev v rozsahu jazyka B (amharština, geez, maltština, sardština, tagalog, velština), pěti otázkami včetně shody 36 měr. | C16, C17, C18, D6 |  |
| `small_texts.py` | Měří krátké texty z neznámých slov (magické modlitby, seznamy jmen, vymyšlené jazyky) proti rukopisu na prvních WORDS slovech, stejně jako okna rukopisu a period texty. |  |  |
| `split_gallows.py` | Dělí slova rukopisu na kusy před vysokými znaky a páruje kusy se slabikami osmi jazyků; pak doplňuje kusy a ptá se, zda sousední doplněné kusy dají skutečné slovo. |  |  |
| `syllable_units.py` | Je slovo rukopisu slabika? Stejné míry slovníku a pořadí na proudech slabik latinských textů, slov těch textů a slov jazyka B s rozříznutými slepenými slovy. | C10 |  |
| `word_typology.py` | Chová se Voynich jako sled slov jako některý jazyk bez ohledu na pravopis? Pokrytí častých slov, podíl hapaxů, pokles vazby se vzdáleností a shluková povaha; kalibrace půlením jazyků. | C4, H2 |  |

## Lamače (19)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `class_search.py` | Hledá rozdělení slov do tříd s nejlepším třídním bigramem (výměnný algoritmus, vzájemná informace sousedních tříd) a měří zisk na odložené polovině; kalibrace simulovanou písmennou šifrou. | F3 |  |
| `hand2_survivor_read.py` | Ptá se, zda šest jader síta `l2xd`, která přežila pro ruku 2 s M11 jako řezem, ruku 2 čtou. | I179 |  |
| `hruba_family_verdict_gain.py` | Řadí rodiny hrubé síly s3b jen podle zisku bez nuly zamíchaných slov a pouští verdikt na programy, které tím přibudou nahoře. | I148 |  |
| `hruba_replace_strength.py` | Ptá se, zda hrubá síla nad programy kola najde zasazený klíč, když je většina textu cizí jako v rukopisu. | I199 |  |
| `inverse_sieve.py` | Inverzní síto: čte rukopis zpět strojem z prostoru síta bez klíče a ptá se, zda výsledek váže slovo na slovo jako jazyk. | I178 |  |
| `kostra_p4c_readback.py` | Čte konfiguracemi, které skládají nápis f66r (`kostra_p4c`), jiný text: pravá konfigurace by měla číst i text, na který nebyla napasovaná. | I164 |  |
| `kostra_p4c_skip_readback.py` | Čtení zpět `kostra_p4c` s otočením vynechaným pravidlem (každých N písmen nebo na hranici slova), ne chybou. | I172 |  |
| `null_readings.py` | Zkouší chudou šifru své doby: které slovo se počítá (podle jednoho či dvou znaků na pohled) a který symbol se z něj čte (jádro, koncovka, buňka), a zda tok symbolů nese pořadí. |  |  |
| `period_key.py` | Hledá klíč posouvaný po slovech: pravděpodobnost shody jednotek vzdálených násobek periody P proti obecné shodě; kalibrace Vigenerem s klíčem 7. | F20 |  |
| `recheck_exclusions.py` | Znovu pouští staré scripty čtyř vyloučených tříd šifer na přepisu a na obou řezech rozdělených slepených slov (opatrném a volném), včetně přeuspořádání písmen, slov a sloupců. |  |  |
| `running_key.py` | Zkouší běžící klíč, který se restartuje: MI jádra slova a pořadí od začátku odstavce či stránky proti promíchání; kontrola latinou pod klíčem 60 písmen. |  |  |
| `sieve_alphabet.py` | Otevřená abeceda zmenšená na počet buněk jako osa síta: sloučení písmen, když vstup gramatiky má méně buněk než 19. | I185 |  |
| `sieve_fix_impact.py` | Co dvě opravy z 24. 10. udělaly s výsledky síta `l2x` / `l2xd` změřenými před nimi, po rukách. | I180 |  |
| `silent_letters_detector.py` | Pevná tichá písmena: vidí jazykový detektor text jako jazyk, když písař před šifrováním vynechá pevnou sadu písmen (třeba samohlásky)? |  |  |
| `silent_vowels_calibration.py` | Kalibrace tichých samohlásek: drží detektor bez sady latinu jako jazyk, když samohlásky vypadávají jen občas? Odstup klesá z +1,24 (žádná nevypadla) na +0,29 (všechny). | I132 | ✔ |
| `sito_check.py` | Kontrola síta (test 2 auditu): zasazený program mezi 200 náhodnými na neviděném textu, zamíchaná reference, pak polovina rukopisu jako reference (liché stránky v rozsazích sudých) a tytéž programy proti ní. | I127 |  |
| `sito_lavice_check.py` | Má síto strop, protože rukopis drží tvary (lavice s vysokým znakem), které žádný program kola nenapíše? Porovnání v abecedě kanonu. | I122 |  |
| `wheel_pair_rules.py` | Primitivní přepisovací pravidla z dvojic značek prstenců 1 a 3: kolik slov, která pravidlo změní, se změní na slovo knihy. | I114 |  |
| `wheel_table_rules.py` | Kolo jako tabulka pravidel čtených podle úhlu: každá položka prstence 3 (a 1) s místy řady, která nad ní stojí, jako přepisovací pravidlo v obou směrech. | I116 |  |

## Stroje (20)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `core_gain.py` | Ptá se, zda pořadí hesel přežije zkratku hesla v jádrech slov: zisk jádra nad dalším jádrem u textů zapsaných zkratkou, u zamíchaných a u rukopisu; zároveň dává `cores` a `gain`. |  |  |
| `dispersion.py` | Měří, zda jsou častá slova rozložena rovnoměrně (jako při písmenné šifře) nebo přicházejí v dávkách po stránkách; kalibruje na zamíchaném textu, generátoru a skutečných jazycích. | H3 |  |
| `f57v_wheels.py` | Rodina zařízení postavených na kole f57v (kód o deseti polích: jednotka, výběr, ukazatel, krok...) prohledávaná hrubou silou proti kontrolním kolům: píše některé čtení kola text blíž rukopisu? | I32 |  |
| `fixed_offset.py` | Testuje řídkou šifru s řetězenými signálními slovy: pro každé slovo A a odstup d v odstavci hledá hrot v rozdělení následníků proti kontrolním odstupům 12 až 25 (návrh kralyka). |  |  |
| `grille_test.py` | Hledá v textu periodu, kterou by zanechala otáčecí mřížka psaná přes bloky N jednotek: skládá skóre sousedů modulo N a periodogram; měří chí-kvadrát proti rovnému profilu. |  |  |
| `kralyk_tests.py` | Testy K3 až K6 z docs/hypotezy_agenti/kralyk.md: hustá šifra s kopírovanými volbami a řídká šifra, kde je jedno slovo z šesti až jedenácti zprávou, proti zasazené řídké šifře z latinského herbáře. |  |  |
| `long_discs.py` | Dalo by delší kotouče nebo více nastavení ve slově slovník rukopisu? Počty různých slov z předních a zadních kusů vzoru, slova mimo vzor a jejich rozklad na dvě slova. | A16 |  |
| `machines_rerank.py` | Které stroje jsou blízko rukopisu, počítají-li se jen míry, které rukopis odliší od textů bez slov? Pořadí strojů podle počtu rozlišujících míry v rozsahu jazyka B ze 36 měr. |  |  |
| `naibbe_tests.py` | Zkouší Greshkovu šifru Naibbe (testy K1, K1b, K2) pod měrami projektu, s volbou tabulek zkopírovanou od sousedů i bez ní, a rukopis rozřezaný tabulkami Naibbe. |  |  |
| `repeats.py` | Jednotkový test každé pevné šifry: musí přežít opakované fráze; opakované běhy 3 až 6 slov a řetězce 12, 16, 20 znaků bez ohledu na mezery, i pod homofonní šifrou písmen. | F18 |  |
| `rotating_web.py` | Zkouší, zda síť 3 prstenců a 8 směrů s věncem koncovek otáčeným po každém slově zanechá stopu: vazba koncovky na koncovku a jádro dalšího slova a rovnoměrnost koncovek. |  |  |
| `seam_script_sieve.py` | Píše skutečné texty písmem, jehož tvar první značky slova závisí na konci slova před ním (a seznam slov bez pořadí řeči), a pouští je sítem faktů. |  |  |
| `sheet_period.py` | Testuje otočnou mřížku s velikostí měnící se po archu: text se skládá od začátku každé jednotky s proměnným N proti kontrole, která drží místo slova v řádku; režimy power, manuscript, look, example. | E24, E25 |  |
| `skeleton.py` | Zkouší šifru z kostry souhlásek: samohláska na konci slova dostane jednu společnou koncovou značku a část souhlásek se píše pevnými dvojicemi znaků; porovnává otisk s rukopisem. |  |  |
| `todo_mechanism.py` | Testy T1 až T7 mechanismu (paleta s oknem, zkratky, slovo jako buňka tabulky, šev jako klíč) na rukopisu, na textu vyrobeném mechanismem, na generátorech bez obsahu a na zamíchaném textu. | E18, E21, I27 |  |
| `topic_locality.py` | Skryje stroj míchající celá slova i téma textu? Měří vlastní a vázaná slova dokumentů proti slovům rozdaným znovu, na rukopisu, strojích a skutečných textech. | P43 |  |
| `transposition.py` | Je text rukopisu napsaný sloupcovou transpozicí? Porovnává vzájemnou informaci dvojic slov v latině, v transponované latině a ve Voynichovi B. | E8 |  |
| `unglued_machines.py` | Měří 74 strojů, kompaktní šifry, Naibbe a recept písaře znovu proti rukopisu s rozříznutými slepenými slovy; staré scripty se pouští beze změny. |  |  |
| `variant_script_sieve.py` | Může obyčejný text zapsaný písmem s více tvary na písmeno vypadat jako Voynich B? Zapisuje první dlouhé texty jazykových skupin do rodiny takových písem a pouští je sítem faktů. |  |  |
| `vocabulary_of_discs.py` | Mohou dva malé disky dát slovník rukopisu? Počítá na slabikách skutečných textů, kolik různých a jednou psaných slov vyjde čtyřmi způsoby nastavení slabik. |  |  |

## Popisky (9)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `balneo_labels.py` | Ptá se, zda se popisky nymf (Ln) a trubek (Lt) v balneologické sekci liší tvarem: profil obou druhů, naivní Bayes uvnitř stránek proti zamíchání druhů a slova společná oběma druhům. | I12, I13 |  |
| `label_first_glyph.py` | Ptá se, zda jsou popisky obyčejná slova s jedním či dvěma glyfy navíc na začátku, stejným pravidlem odtržení jako u prvního slova řádku, proti prvním slovům řádků. | I34 |  |
| `label_first_glyph_key.py` | Dva počty kolem prvního glyfu řádku a popisku: zda mají jednoslovné a dvouslovné řádky přídavný glyf stejně často jako dlouhé a další pomocný počet. | I48 |  |
| `label_key.py` | Ptá se, zda jsou popisky jména věcí psaná klíčem závislým na stránce: porovnává popisek na místě k mezi stránkami zodiaku a další míry proti nulám a zasazeným klíčům. | I29 |  |
| `label_links.py` | Mluví text stránky o věcech nakreslených na téže stránce? Slova popisků hledá v odstavcovém textu stejné stránky, archu, oddílu, jazyka a ruky; permutační test přiřazení popisků ke stránkám archu. | I10, I11, I13 |  |
| `numerals_hunt.py` | Hledá čísla v rukopisu čtyřmi cestami: vzácné znaky, sloupce jednotlivých znaků (okraje f49v, f66r, f76r, prstence f57v), číslovková slova 1 až 12 a tahy `i`/`e`. | E18 |  |
| `ring_start.py` | Ptá se, zda text prstence či paprsku začíná slovem, které je popiskem téže stránky: jedno z prvních tří slov proti oknům jinde v prstencích a popiskům jiných stránek. | P34 |  |
| `todo_labels.py` | Odložené otázky o popiscích u kreseb: sdílení částí slov ve skupině, vlastní stránka proti ostatním, pozice ve větě, sousedství popisků, páry slov, druh kresby. | P17, P18, P19, P20 |  |
| `zodiac_order.py` | Jsou popisky zvěrokruhu počet (stupně nebo dny 1 až 30)? Opakování popisků na stránce, sdílení mezi stránkami, podobnost sousedů na kruhu, proti zamíchaným popiskům a kontrolám římskými číslicemi. | I18 |  |

## Knihovna (1)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `extreme_corpora.py` | Drží studie okolo krajních korpusů (rukopis rozdělený na stojící slova a rozřezaný na kusy): zda si korpus zaslouží místo, stejná otázka na jazycích, samosynchronizace a slepená slova. | A45, A46, A48, C12, C13 |  |

## Jiné (14)

| soubor | co dělá | FAKTA | přepsat |
|---|---|---|---|
| `agent_tests.py` | Tři testy navržené agenty: pořadí porušené na dlouhou vzdálenost (do 300 slov), kód v délkách běhů volné varianty a zpravidelnění mezer mezi glyfy. |  |  |
| `hruba_family_verdict.py` | měření nad mrtvou rodinou lamačů; jeho FAKTA drží současný obraz | I148 |  |
| `line_start_state.py` | staré měření (statistika), čte EVA nebo vzniklo před kanonem 19. 10. | I159 |  |
| `marker_position.py` | staré měření (statistika), čte EVA nebo vzniklo před kanonem 19. 10. | I165 |  |
| `readers_1450.py` | Porovnává šest čtenářů roku 1450 nad lázeňskými stránkami f75r až f84v: shodu počtu postav a barvy vody, pořadí stránek proti vazbě a jejich předpovědi psaní. | I30 |  |
| `sieve_grammar.py` | měření nad mrtvou rodinou lamačů; jeho FAKTA drží současný obraz | I152, I205 |  |
| `sieve_lmreader.py` | měření nad mrtvou rodinou lamačů; jeho FAKTA drží současný obraz | I187 |  |
| `sieve_readback.py` | měření nad mrtvou rodinou lamačů; jeho FAKTA drží současný obraz | I158 |  |
| `sieve_readback_audit.py` | měření nad mrtvou rodinou lamačů; jeho FAKTA drží současný obraz | I186 |  |
| `sieve_targets.py` | měření nad mrtvou rodinou lamačů; jeho FAKTA drží současný obraz | I152 |  |
| `todo_anchors.py` | Odložené otázky o kotvách: výlučné tvary na stránkách bylin proti Egerton 747 a Maceru, texty s výbuchy proti lm_scan a opakované úseky slov ruky 2. | P39, P40, P41, P42 |  |
| `todo_debts.py` | Dluhy měření z TODO oddílu 9: pravidla písma ruky 4, seriace listů, rozptyl faktů sítem, podobnost A a B, podíl popisků v textu, nerovnoměrnost častých slabik. | H13, H14, H15, H16, I21, I22 |  |
| `todo_parallels.py` | Kontroly paralelních míst z parallels.py: stejné hledání na skutečných textech, na výstupu generátoru gen_e, shoda míst na jednom listu a co se v nepřesných párech mění. | F21 |  |
| `todo_scripts.py` | Pět odložených otázek o písmech, šifře hlavy a sítu faktů: míra pořadí slov, která neslepne ve scriptu s volnými tvary, a míra nad švem na rukách 1 až 3. |  |  |
