# Archiv skriptů

Tady leží skripty projektu, které se už nepouštějí: lamače a jejich rodiny (hrubá síla, kostra, síto, solver, starý lamač kola), generátory a stroje, které měly text vyrobit, nástroje a obrázky k nim a data, která tyhle rodiny četly. Stará měření jsou zvlášť v [analysis/](analysis/README.md).

Je to zamrzlý doklad práce od 1. do 29. 10. 2026, ne knihovna. Nic se tu neopravuje, nic se odsud neimportuje a nic to nehlídá: testy se nepouštějí a moduly, na kterých skripty stojí, se dál mění nebo stěhují, takže skript, který dnes náhodou doběhne, nemusí zítra. Na stroje poolu archiv nejde (balík nese jen toplevel `scripts/` a `box/`).

Kdo chce výsledek zopakovat, udělá checkout commitu, který cituje řádek FAKTA (sloupec FAKTA níž jmenuje kódy řádků `docs/FAKTA.md`, které skript uvádějí), a pustí skript tam, jak se pouštěl tehdy: z `data/` s `PYTHONPATH=../scripts`.

Testy archivovaných skriptů leží v `tests/archive/`; pytest je nesbírá. Fáze 1b refaktoringu (30. 10. 2026, `docs/distributed/refaktor/plan.md`) sem přenesla i soubory, ze kterých si živý kód bral jména: ta jména se doslova zkopírovala do `scripts/box/` a `scripts/figures/` (soubor tady zůstal, jak běžel) a `metrics_machines.py` je odříznutá část `metrics.py`. Testy živých modulů, které pouštěly archivní, jsou v `tests/archive/*_archived.py`.

179 souborů, řazeno podle témat z [INDEX.md](../INDEX.md).

## Kolo f57v (15)

| soubor | co dělá | FAKTA |
|---|---|---|
| `f57v_empty_bands_figure.py` | Kreslí obrázky k prázdným pásům kola f57v: sken s vybarvenými pásy, pásy rozbalené po čtvrtinách se zvýšeným kontrastem a výseče kruhových kreseb celé knihy. |  |
| `f57v_geometry_figure.py` | Kreslí na sken geometrii kola jako tabulku se stavem: hranice čtvrtin, paprsek devátým místem, páry znaků naproti sobě a šipky čtyř nápisů středu ven k řadě. |  |
| `f57v_join_four_times_figure.py` | Kreslí spoj, který ukazuje prstenec 1 nad znaky 170 a 171 v každé kopii řady, čtyři pásy pod sebou v jedné míře úhlu, a počítá, zda dvojice odpovídá konci slova a startu, který text po takovém konci dává. |  |
| `f57v_pair_shapes_figure.py` | Vyřezává ze skenu jedenáct skupin dvou nebo tří značek prstenců 1 a 3 se slovem za nimi, rozbalené a zvětšené v jedné míře, s čtením dne v popisku. |  |
| `f57v_row_folded_figure.py` | Řada sedmnácti znaků kola přeložená v devátém místě: každé místo vedle svého zrcadlového, vyříznuté ze skenu. |  |
| `f57v_seam_figure.py` | Kreslí na kolo sousední položky, jejichž poslední a první glyf tvoří šev textu aspoň STRONG-krát častější než náhoda; ke každému druhu švu počet a příklad ze dvou slov na řádku. |  |
| `f57v_under_171_figure.py` | Znaky kola pod čtyřmi 171 řady zakreslené do skenu s našimi čteními, vedle čtvrtin a slov sloupce f66r, která mají dva z těch znaků. |  |
| `f57v_wheel.py` | Kolo f57v jako objekt, přesná kopie stránky, kterou jde otáčet a číst; prstence z naměřené tabulky, položky podle pravidla, střed z `f57v_drawing`. | I32 |
| `f57v_words_elsewhere_figure.py` | Slova kola f57v obarvená podle toho, kolikrát je kniha píše jinde (modře časté, oranžově vzácná, červeně nikde), zakreslená do skenu s čteními, s počty slov u každého místa. |  |
| `kostra_canon_sh.py` | Kostra čtená podle kanonu (`sh` = `e`+`s`/`r`/`d`+`e`, lavice v otevřeném pořadí) proti starému čtení: pokrytí deseti nejlepších zařízení patra 2 na pravém a zamíchaném kole, rozpad po délce slova, slova se `sh`, vzorek 20 běhů dopředné brány. |  |
| `line_setting_figure.py` | Kreslí obrázek k line_setting.py: shoda slova s vlastním řádkem minus shoda s řádkem nad a pod podle vzdálenosti míst, s pásem nuly a dvěma zasazenými zařízeními. |  |
| `opening_thrice_figure.py` | Vyřízne ze skenů a sestaví pod sebe začátek prstence 3 kola na f57v a dva odstavce knihy začínající stejnými třemi slovy (f66r.50, f86v5.7), každý s čtením. |  |
| `wheel_rotation_search.py` | Je šev otočení prstenců kola f57v proti sobě? Pravidla čtení jednoho znaku z jiných znaků podle skutečného pořadí a úhlů na prstencích (krok po prstenci, otočení). | I75 |
| `wheel_text_on_pages_figure.py` | Kde text prstenců 1 a 3 kola stojí znovu na stránkách knihy: pás prstence 3 s řádkem f66r.50 a šev kola s řádky na f86v6. |  |
| `wheels_decryption/` | Kolo f57v jako stroj otáčený z kódu (pět kol, `read()` a `rotate()`), s ukázkou; nikdo ho mimo složku neimportuje. |  |

## List f66r a sloupce značek (4)

| soubor | co dělá | FAKTA |
|---|---|---|
| `f66r_rosetta_summary.py` | Součet plného běhu Rosetty (I129): checkpointy po jednom, configs_tried a skládající konfigurace per kruh × cíl × slitě/po slovech pro rukopis, zamíchaná kola a náhodné cíle; kusy hotové / nedokončené. | I129 |
| `f66r_wheel_alphabet.py` | Bere řadu sedmnácti na f57v jako abecedu po pořádku a prstenec 4 jako šifrové znaky; zkouší každé natočení a start abecedy, zda slova sloupce f66r nebo kola vyjdou jako slova jazyka. | I93 |
| `f66r_wheel_languages.py` | Hledá vzájemně jednoznačné přiřazení znak-písmeno (sudoku) při čtyřech čteních znaků, aby slova prstenců kola a sloupce f66r byla slova jazyků, s povolenou chybovostí. | I98 |
| `lamac_f66r.py` | Rosetta ze Stateful Wheel jako střípky fronty (rodina `f66r_stateful:`): programy jednoho vstupního prstence ze seznamu vyrobeného jednou (`--make-list`), oba cíle, slitě i po slovech, uvnitř střípku 3 zamíchaná kola a 5 náhodných cílů; checkpoint po jednotkách. | I129 |

## Řádek a stránka (1)

| soubor | co dělá | FAKTA |
|---|---|---|
| `line_boxes.py` | Najde na skenu polohu každého řádku bez znalosti přepisu a teprve pak ji porovná s přepisem; pro galerii, kde čtenář ukáže řádek a vidí jeho přepis. |  |

## Slovo (3)

| soubor | co dělá | FAKTA |
|---|---|---|
| `normalized_transliteration.py` | Vyrobí kopii přepisu, v níž jsou znaky přečtené RemoteFox ze skenů jako jiné znaky zapsány tím, čím jsou (`g`, `b`, `u`, `j`, `z` a holé `h`, `c`, `I`). |  |
| `part_catalog.py` | Vyrobí katalog částí slov (předpony, jádra, koncovky odstavcového textu) a toho, co se s čím kombinuje. | G11 |
| `unglued.py` | Vyrábí rukopis s rozříznutými slepenými slovy (opatrná a volná podoba), ukládá ho jako korpus čitelný jako původní přepis a měří vlastnosti textu na něm. | A18, A19 |

## Jazyky (1)

| soubor | co dělá | FAKTA |
|---|---|---|
| `sieve_scan.py` | Pouští celé síto faktů (facts.py) na každý dobový text o aspoň 12 tisících slov, rozložený jako italská reference, a hlásí skóre ze všeobecných faktů. | A2 |

## Lamače (95)

| soubor | co dělá | FAKTA |
|---|---|---|
| `acrostic_solve.py` | Čte sloupec prvních glyfů řádků jako zprávu v jednoduché substituci a řeší ji přísným solverem proti trigramovému modelu jazyků; kalibrace vlastním zašifrovaným textem a simulací návyku. | E16 |
| `bruteforcer_figures.py` | Kreslí obrázky pro stránku o lamači: stav slova na kole, jak se slovo stává znaky a klíčem stavu, architekturu funkcí lamače a jeden tah žíhání. |  |
| `build_inverse_native.py` | Překládá nativní jádro inverzního síta (`inverse_native.c`) pro x86 a aarch64 a zapisuje `inverse_native_lib.py`. |  |
| `build_native.py` | Postaví `lamac_native.c` pro aarch64 a x86_64 na Pi (gcc 12 v připnutém Debianu, x86_64 přes qemu), bez libc a bez nedefinovaných symbolů, a zapíše `lamac_native_lib.py`; `crosscheck` přehraje případy s orákulem Pythonu (dvě čtení glyfů, dva jazyky) tady a v amd64 pod glibc 2.28: součty do 1e-9, řetěz bit po bitu stejný na obou architekturách. |  |
| `build_native_sieve.py` | Překládá nativní jádro síta (`native_sieve.c`) pro x86 a aarch64 a zapisuje `native_sieve_lib.py`. |  |
| `content_stream_climb.py` | Hledá žíháním klíč symbol-písmeno na proudu nevázané části slova (poslední glyf, koncovka, počet `e`, jádro) a posuzuje podíl lexikonu proti zamíchanému oknu, s kontrolou jazykovým textem. | I108 |
| `core_cipher.py` | Řeší jádra slov jako substituci souhláskových koster: klíč jádro-symbol hledá lezením s restarty proti bigramovému modelu jazyka; kalibrace italštinou s přejmenovanými glyfy. |  |
| `crib_plants.py` | Hledá jeden klíč glyf-písmeno, pod nímž na co nejvíce bylinných stránkách některé slovo čte jako jméno vyobrazené rostliny; kontrola rozdáním rostlin stránkám náhodně. |  |
| `dev/` | Rozpracované patro 5 kostry (klíč žíhaný na sudých stránkách, hodnocený na lichých), nezařazené, kontrola neprošla. |  |
| `f66r_column_languages.py` | Mohlo by být patnáct slov levého sloupce f66r slovy evropského jazyka přepsaného znak za písmeno? Hledá injektivní zobrazení znak na písmeno do lexika skupiny z `data/period` proti nule a kontrole. | I92 |
| `f66r_column_latin.py` | Je zobrazení znak na latinské písmeno, při kterém jsou slova sloupce f66r slovy středověké latiny, vzácnější než u náhodných slov knihy a stejně časté jako u šifrovaných latinských slov? | I92 |
| `fingerprints.py` | Otisky mechanismu (16. 10.): deset čísel, která zařízení s kolem nechá v textu bez ohledu na jazyk pod ním (bity švu, vysoký znak po `-y`/`-n`, drift po řádku, barva odstavce …), měřená stejně na rukopisu i na šifře; `readings`, `read_word` a `piece_readings` čtou slovo nebo kus v abecedě jednotek. |  |
| `fingerprints_report.py` | Součet plného běhu síta se stavem v otiscích: které programy pod kterým pravidlem otáčení jsou rukopisu nejblíž a zda blíž než jejich nula. |  |
| `homophone_solver.py` | Řeší písmo, v němž má písmeno víc znaků: klíč je libovolná funkce znak-písmeno hledaná žíháním proti trigramovému modelu kandidátního jazyka; kalibruje na dobových textech s variantami znaků. |  |
| `hruba_cap2_plant_try.py` | Kontrola cap: plant s homofony (nejčastější písmena mají dvě buňky klíče) hledaný během `lamac_hruba` s `--cap 1` i `--cap 2`. |  |
| `hruba_plant_truth.py` | Proč žíhání hrubé síly porazí pravý klíč na vlastní kontrole: zasazený program sestavený přesně jako v `lamac_hruba`, kusy zasazeného textu proti kusům, které zařízení z čteného slova vyřeže, a hladový výstup (bez žíhání) se stropem přes značky položek a bez kusů mimo položky. |  |
| `hruba_s2_family_best.py` | Nejlepší programy každé rodiny s2 hrubé síly na rukopisu (vs single, min ze zisků, kolik na prahu +0,40) z checkpointů po jednom; programy bez závislosti na otočení vyřazené. | I140 |
| `hruba_s3b_cells_check.py` | Kandidát s3b: obsazení buněk programu na rukopisu proti losům nuly `regrouped_cells` a zisk proti průměru K losů (sd přes losy); pozná zisk stojící na jednom losu a nulu, která nedrží obsazení. |  |
| `hruba_s3b_family_check.py` | Rodina s3b hrubé síly na rukopisu z checkpointů po jednom: pořadí zasazeného programu v kontrolách a rozložení rank = min(zisk, diff) po jazycích (medián, MAD, p99, max, kolik na +0,15), zvlášť bez programů, kterým na otočení nezáleží; 25 nejvyšších se z. | I143 |
| `hruba_s3c_rescore.py` | Přepočet vybraných programů skórem s3c (nula z úlomků programu drží obsazení buněk přesně, K losů, překryv nad 0,25 = neměřitelné): kandidáti s3b a náhodné díly. |  |
| `hruba_score_summary.py` | Pořadí zasazeného programu v kontrolách skóre s2 a s3 (i u useknutých běhů, z řádků) a rozložení zisku / diff na rukopisu a nule. |  |
| `inverse_native.c` | Nativní jádro inverzního síta (čtení hrubého textu zpět do buněk a vazba slovo → další slovo). |  |
| `inverse_native.py` | Volá nativní jádro inverzního síta přes ctypes; Python zůstává věštcem i zálohou se stejnými čísly. |  |
| `inverse_native_lib.py` | Vygenerovaný modul s přeloženým jádrem inverzního síta pro obě architektury (base64, sha256). |  |
| `kostra.py` | Kostra kola se stavem (16. 10.): `Skeleton` (kruh, řez, rodina, výpis, dosah, čtení, kdy se točí, krok, šev, prázdné písmeno, skupina, podoba) → `Device`; `encipher` (otevřený text do rozvržení stránek rukopisu), `Unwinder` (slovo na kandidátní položky písmen), nula `shuffled_device`; čte v abecedě jednotek (`kostra.ALPHABET`). |  |
| `kostra_alphabet.py` | Patro 3 kostry: latinka stojí na řadě sedmnácti po abecedě a nehledá se klíč; bigramový Viterbi přes rozvinuté řádky, 14 008 čtení × nastavení, nuly zamíchaná kola a náhodná pořadí abecedy; `--silent` pro tichou sadu písmen. | I132 |
| `kostra_anneal.py` | Patro 5 kostry: klíč žíhaný pod detektorem jazyka jen nad tím, co nechala stát patra 1 a 2; neběží, dokud se v `lamac` neopraví skóre a nepřejde nová kontrola. |  |
| `kostra_fingerprints.py` | Patro 1 kostry: osm z deseti otisků mechanismu bez hledání klíče; které konfigurace píší text, jehož otisky leží rukopisu stejně blízko jako rukopis sobě. |  |
| `kostra_gate.py` | Dopředná brána kostry: pokrytí slov rukopisu kusy zařízení, práh z kalibrovaného plantu, tvar zašifrované francouzštiny proti rozsahům rukopisu (36 měr); verdikt IN/OUT per zařízení. |  |
| `kostra_gate_summary.py` | Spojí kusy běhu `kostra_gate.py` do souhrnu: kolik zařízení je IN a OUT, pásma pokrytí, společné opsané kusy a tvar nejlepších zařízení proti rukopisu. |  |
| `kostra_identity_check.py` | Proč patro 2 (míra v3) u `k4c23signs2signrnearest` vybočuje při k 0: totéž d na pravém kole, se slovy zamíchanými jen uvnitř stránky, s jedním společným nastavením všech stránek a se zařízením identita (každý znak sám sebou); tabulka kolo → znak. |  |
| `kostra_inscription.py` | Patro 4 kostry kola se stavem: 300 čtení latinky f66r proti nápisu nad ní, všechny konfigurace kostry, klíč jako constraint search; kontrola zasazeným nápisem. | I130 |
| `kostra_inscription_canon_check.py` | Kontrola `kostra_p4c` před poolem: najde hledání v jednotkách kanonu zasazený nápis délky skutečného a drží nulové tabulky dole? | I150 |
| `kostra_inscription_report.py` | Součet patra 0 (výpisy `seam_constraints`), patra 4 (checkpointy `kostra_p4`) a stavu Rosetty. | I130, I131 |
| `kostra_inscription_subst.py` | Patro 4 se substitučním čtením: na výstupu kola smí být každý znak zaměněn za svého partnera z značek prstenců 1 a 3 (oba směry, kdekoli ve slově); nula = stejně velká tabulka náhodných párů. | I150, I164 |
| `kostra_inscription_variants.py` | Patro 4 se čtením písmeno po písmenu, jak ho RemoteFox nadiktoval (1 920 čtení v 41 vzorech, s nulou jako zkratkou 2 880 ve 123), místo 300 čtení latinky. | I131 |
| `kostra_p2v2_coverage.py` | Pokrytí slov rukopisu v checkpointech patra 2 mírou v2 per zařízení (nejlepší, medián, odstup od nul); pásma pokrytí. | N19 |
| `kostra_p2v2_join.py` | Patro 2 v2 jednoho shardu, který běžel po kusech (`--part i/n`): jsou kusy úplné, a rozvine se rukopis přes všechny konfigurace shardu na menší bity na písmeno na pravém kole než na nulách (max-statistika, p, odstup). |  |
| `kostra_p2v2_s8_g24_summary.py` | Patro 2 kostry na malé mřížce, skupina 2 až 4: verdikty rozdělené na měřené / neměřené (pokrytí 0,5), pokrytí a kontroly z checkpointů rodiny po jednom. | I142 |
| `kostra_p4c_candidates.py` | Kandidáti Rosetty f66r z `kostra_p4c` (zařízení `copy4proj_above` řezu 34): rekonstrukce řešení (čtení, klíč, kusy), volnost zařízení proti ostatním, nuly s čerstvými tabulkami, nápisy stejného tvaru z rukopisu a zasazený program. | I155 |
| `kostra_page_setting_check.py` | Je výkyv patra 2 (míra v3) při k 0 otisk stránky? Rozmanitost 59 tabulek pravého a nulových kol, nastavení vybrané na půlce stránky (liché/sudé slovo) změřené na druhé půlce, sousední stránky na stejném nastavení. |  |
| `kostra_sieve.py` | Patro 2 kostry jako síto (míra v4): pod kterými konfiguracemi se rukopis rozvine na pravém kole do méně bitů než na zamíchaných? |  |
| `kostra_unwind.py` | Patro 2 kostry: rukopis rozvinutý na místa kola bez klíče; míra v2 (bity na písmeno bez pokuty za nerozsekané slovo, pod pokrytím 0,5 neměřeno) proti 19 zamíchaným kolům; vnitřní kontrola každé skupiny (zasazený text) rozhoduje, zda se díl hodnotí. | I144 |
| `lamac.py` | Základní lamač (13. 10.): klíč znak → 0 až 3 písmena pro každý stav zařízení, jedno jazykové skóre, náhodné stavy jako nula, kontrola a checkpoint; základ ostatních lamačů (`Job`, `Scorer`, `allowed`, `starting_key`). | I115, I117 |
| `lamac_hruba.py` | Hrubá síla, stupeň 1: každá z 111 859 různých tabulek programů kola jako zařízení lamače, krátké žíhání (20 000 tahů) klíče a otočení (kolo se otáčí jednou na stránku, nebo podle indikátoru řádku či posledního znaku předchozího slova: `--turns indicator\|prevword --step K --direction ±1`), skóre s2 (limit písmen na znak, cizí kus se zahodí, buňka klíče je znak), řazení programů; rukopis čten v abecedě jednotek; kontrola `--plant`, homofony volba `--cap 1\|2`. | I120, I153, I199 |
| `lamac_hruba_rank.py` | Přehled hrubé síly: střípky po jazycích s pruhem, kolik programů porazilo čtení bez kola, histogram menšího ze dvou zisků, nejlepší programy a verdikt slovy. | I120 |
| `lamac_hruba_read.py` | Hrubá síla, stupeň 2: jeden program přečtený naplno (klíč, otočení, jazykový model) a vypsané přečtené stránky pod řádky rukopisu; stejné čtení a pravidla otáčení jako stupeň 1; volba `--cap 1\|2`. |  |
| `lamac_hruba_resplit.py` | Přeřeže hrubé střípky jazyka na jemnější (programy podle `i % N`) a hrubé checkpointy odloží jako `resplit_hruba_*`. |  |
| `lamac_jadro.py` | Jádro slova jako písmeno nebo slabika (`--unit letter. | I121 |
| `lamac_jednotky.py` | Jednotky volí lamač: je text jazyk, když se čtou správné skupiny glyfů jako písmena? Sada kandidátních skupin, které lamač spojuje nebo dělí. |  |
| `lamac_kolo.py` | Dvoustupňový lamač přes kolo f57v: `load_rings` (čtyři prstence s oblouky), `CLICK`, `TURNS`, `WheelJob` (žíhání otočení po stavech a jednoho klíče, prohození dvou písmen každý třetí tah). |  |
| `lamac_native.py` | Žíhání lamačů kola v C (`lamac_native.c` přes ctypes), volitelné: tytéž tahy, ceny a přijímání jako `lamac_kolo.WheelJob.anneal_wheel` (pevný krok) a `lamac.Job.anneal` s jedním stavem, vlastní generátor; abeceda, trigramová tabulka, symboly klíče a výstup každé pozice při každém otočení jdou z Pythonu jako data. Chybí-li knihovna, nesedí-li sha256 nebo architektura, nebo `VOYNICH_NATIVE=0`, běží Python; výpis řádkem `anneal backend: …` řekne který. |  |
| `lamac_native_lib.py` | Generovaný (`build_native.py`): sdílené objekty žíhání pro aarch64 a x86_64 v base64 se sha256 a sha256 zdrojáku, ze kterého jsou; jezdí s kódem při deployi. |  |
| `lamac_prstenec3.py` | Lamač postupu (b) z 13. 10.: písmeno → znak řady → týž znak na prstenci 4 → co leží nad ním na prstenci 3; kolo se otočí o místo na každém novém řádku; dekódování pozpátku. |  |
| `lamac_ramstav.py` | Rám je stav, jádro je obsah: slovo v abecedě kola → přední rám + jádro + zadní rám, žíhání klíče jádro → písmeno (cap1, cap2, unit, frame); nula míchá jádra jen uvnitř ruky × předního rámu × místa v řádku. | I149, I191 |
| `lamac_sito.py` | Síto programů kola (14. 10.): program × řez × jazyk, stará francouzština zašifrovaná dopředu a 36 měr proti rozsahům rukopisu, nula zamíchané kolo; čte rukopis převodem `to_wheel` (před kanonem), zastaveno. | I122, I124 |
| `lamac_slovo.py` | Slovo jako písmeno: je každé slovo textu jedno písmeno jazyka, tisíce slov za totéž písmeno? Bez kola. | I117 |
| `lamac_slozeny.py` | Složený lamač přes kolo (13. 10.): šifrování začíná na prstenci 2, otočení posune písmeno na jiné místo řady a pod ním se čte, co stojí na prstenci části slova (začátek, jádro, koncovka). |  |
| `lamac_solver.py` | Žíhané příčky žebříku reverzního solveru jako střípky (řez, pořadí uvnitř `cth`, seznam, příčka): 144 střípků se svými nulami a kontrolou. | I126 |
| `lamac_teorie.py` | Lamač teorie ze stránky „Latinka na řadě“ (13. 10.) s jejími otevřenými otázkami jako variantami (otevřená strana, psaný prstenec, otočení na stránku nebo řádek). | I123 |
| `letter_hmm.py` | Útok na hypotézu, že každé slovo píše jedno písmeno s volnou výplní: HMM, jehož skryté stavy jsou písmena jazyka, emise slov se učí EM; porovnává jazyky podle bitů na slovo na držených odstavcích. |  |
| `null_hmm.py` | Útok na šifru písmen s prázdnými slovy: HMM, kde písmenový řetěz běží i přes výplňová slova a emise se učí EM na sudých odstavcích; skóre proti modelu s nezávislými písmeny. |  |
| `parts_hmm.py` | Útok na výpravnou homofonní šifru, kde každá část slova (předpona, jádro, koncovka) píše jedno písmeno: HMM pro každý jazyk s emisemi podle slotu, skóre v bitech na symbol. |  |
| `read_samples_nospace.py` | Vyrobí vzorky pro slepé čtení bez mezer: trigramový model písmen, řešič s více znaky na písmeno, kontrola obnovy vlastního textu jazyka a vzorky Voynichova B; klíč do nospace_read_key.txt. |  |
| `read_samples_partial.py` | Vyrobí kontrolu slepého čtení: pravý text s částí písmen systematicky vyměněných (asi 40 a 60 procent) vedle dekódovaného Voynichova B; klíč do partial_read_key.txt. |  |
| `read_samples_strict.py` | Vyrobí vzorky pro slepé čtení po přísném řešiči: Voynich B vyřešený pod modelem jazyka, zašifrovaný cizí text a pravý text s osmi procenty chybných písmen; klíč do substitution_read_key.txt. |  |
| `read_samples_variants.py` | Vyrobí vzorky pro slepé čtení po řešiči s více znaky na písmeno (homophone_solver.py): Voynich B, bezobsahový recept gen_e a pravý text s osmi procenty chyb; klíč do homophone_read_key.txt. |  |
| `reverzni_solver.py` | Reverzní solver kola: slovo rukopisu rozsekat na kusy, které program umí napsat, a najít otočení; všechna slova řádku musí sdílet jedno otočení; brána a žebřík volnosti. | I126 |
| `seam_constraints.py` | Odřezávání rodin bez klíče (RemoteFox 16. 10.: „inverzně, constrainty“): rodina „písmeno → kus, nastavení společné páru slov“ (text, stránka, řádek, stránka × místo = krok po slově s návratem na stránku, každý krok a úhel, oba vstupní kruhy, každý program, emise a klíč) musí šev rukopisu (potlačené a zesílené dvojice konec → začátek) vyrobit z tabulky jazyka; mez Lmin/Lmax přes všechny množiny písmen, buňky vybrané na sudých stránkách, test na lichých, kontroly člen rodiny / šev se stavem / krajní člen. |  |
| `sieve_profile.py` | Kam jde čas síta (`sieve_pool.py`, `l2x` / `l2xd`) na skutečných jádrech. |  |
| `sieve_survivor_read.py` | Ptá se, zda některý z přeživších síta `l2xd2` (míra 2, sloučená abeceda) čte svou ruku; každého láme jako `hand2_survivor_read.py`, s vlastní kontrolou. | I183, I184 |
| `sieve_two_phase.py` | Umí malý vzorek textů vyřadit jádro před plným průchodem pater 2+3 síta, aniž vyřadí jádro, které plný průchod pustí? | I176 |
| `sieve_word_length_gate.py` | Délka slova v textech síta proti rukopisu: je M22 (průměrná délka slova v hrubých symbolech) pevná brána, nebo se buňky s dlouhými slovy zahodí? |  |
| `sito_stateful.py` | Síto se stavem (16. 10.): kolo, které se otáčí během psaní, 145 pravidel otáčení × jednotka × pět přepisů koncovek, 36 měr nebo otisky mechanismu. | I128 |
| `solver_kolo.py` | Měkký constraint solver nad kolem: skrytá poloha na kole u každého slova řádku, krok k po slově, reset na řádku, emise rámů vázané na kolo; pravé kolo proti zamíchaným a nulám; krok k po slově ne (I147). | I147 |
| `solver_kolo_motion.py` | Solver nad kolem s naučeným pohybem: M1 jedna tabulka posunů mezi slovy, M2 tabulka podle poslední jednotky předchozího slova, M3a jeden krok po znaku, M3b tabulka po znaku; verdikt proti 19 zamíchaným kolům a nulám švu, místa a řádku, kontrola se zasazeným stáním, krokem a tabulkou. | I156 |
| `solver_tokens.py` | Řeší substituci pro B proti prvnímu textu každé jazykové skupiny při čtyřech způsobech řezání textu na značky (každý znak EVA zvlášť, ch a sh jako jedna značka a další). |  |
| `state_sudoku.py` | Hledá volný klíč znak na písmeno pro každý stav zařízení (třída slova, půlka řádku, poslední znak předchozího slova) s jedním jazykovým skóre přes všechny stavy; žíhání. |  |
| `state_sudoku_fast.py` | Sudoku po stavech s postupným bodováním: tah mění písmeno jednoho znaku v jednom stavu a přepočítají se jen dotčené pozice dešifrovaného textu; stejná data a stavy jako state_sudoku.py. | I113 |
| `substitution_climb.py` | Ptá se, zda některý odlišný text v rukopisu (prstenec, radiální text, popisky, f66r, kolo) není evropský jazyk psaný znak za písmeno; mapu znak-písmeno hledá žíháním. | I102 |
| `substitution_solver.py` | Řeší prostou substituci prohledáváním proti každému period textu: trigramový model písmen z první poloviny textu a horolezecký solver mapy znak-písmeno pro rukopis a kontroly. |  |
| `syllable_fill.py` | Hypotéza, že slovo rukopisu je slabika: přiřazuje slovům slabiky cílového jazyka, doplňuje je a zkouší, zda dvě sousední doplněné slabiky tvoří skutečné slovo. |  |
| `syllable_hmm.py` | Hypotéza, že každé slovo píše jednu slabiku prostého textu: skryté stavy jsou nejčastější slabiky jazyka, přechody jsou jeho bigramy; skutečný text proti promíchanému. |  |
| `table_solver.py` | Hledá tabulku, v níž je každý typ slova stále stejné písmeno nebo nula, žíhaným Gibbsovým vzorkováním se skórem jazykového modelu; jednotka typu je slovo, ocas nebo slovo se stavem. | F27, F29, F30, I36 |
| `wheel_assembly.py` | Slotový stroj s obsahem: slovo = předpona + jádro + koncovka ze sad, francouzština volí jádro; 16 parametrů, žíhání proti 36 měrám. |  |
| `wheel_assembly_summary.py` | Souhrn běhů slotového stroje po seedech: míry, pokrytí, kontrola, sdílené parametry, nejčastěji chybějící míry. |  |
| `wheel_brute.py` | Brutální průchod kolem jako strojem: abeceda řady sedmnácti, způsob natočení před slovem (statické, podle posledního glyfu, podle místa v řádku) a skóre detektorů jazyka. | I109 |
| `wheel_device_solver.py` | Lze rozbít zařízení s kolem z jeho výstupu? Řešič dostane psané řádky latiny ze zařízení s krokem 2 a hledá umístění slov na kole, klíč. | I41 |
| `wheel_device_solver2.py` | Druhý řešič zařízení s kolem: hledá kolo, pod nímž po sobě následují přečtené jednotky, z řad slov a natočení, pod nímž byla napsána. | I54 |
| `wheel_device_solver3.py` | Druhý řešič s posunem stránky jako další neznámou (stránky třídí do skupin čtvrtin podle toho, co píšou) a s mírou váženou proti náhodě. | I58 |
| `wheel_device_solver_scale.py` | Kolik textu potřebuje řešič kola k nalezení klíče? Pouští první řešič na italských textech rostoucí délky. | I49 |
| `wheel_pair_solver.py` | Constraint search nad teoriemi nastavení kola znakem A na každém páru (znak, slovo) z f49v, f76r, f66r, kola a přidaných písmen u řádků; vyřazuje teorie. | I100 |
| `wheel_pair_solver_null.py` | Druhá nula k wheel_pair_solver.py: položky čteného prstence se zamíchají mezi místy a teorie se skóruje znovu, aby se oddělila tabulka přidaného písmene od nastavení kola. |  |
| `wheel_programs.py` | Brutální průchod postupy na kole f57v: `Program` (start na kruhu 1 až 4, nejvýš dva tahy, výpis, druhá cesta), `Wheel.run(prog, položka, otočení)` → kus textu, `distinct()` slučuje programy se stejnou tabulkou (111 859 v prvním seznamu, 631 256 ve druhém). | I120 |
| `word_solver.py` | Přímý pokus o dešifrování podle H-sever: slovo jako jádro a třída přípony, klíč jádra na souhlásky hledaný lezením na sudých stranách, skóre na lichých. |  |

## Stroje (27)

| soubor | co dělá | FAKTA |
|---|---|---|
| `bruteforce.py` | Hrubou silou zkouší mechanismy (jazyk, jednotka, počet homofonů, volba homofonu, nuly, transpozice) šifrující skutečný dobový text a skóruje výsledek sítem faktů. |  |
| `cipher_family.py` | Zkouší rodinu úsporných šifer na třech částech slova (dvojice, slabiky, trojice, souhlásky, otáčení kruhů, běžící klíč), které z dobového textu píší slova začátek + jádro + konec, a porovnává s rukopisem. |  |
| `cipher_marks.py` | Zkouší šifry postavené na řadě sedmnácti značek z f57v (tabulka, čtvrtiny, značky řádků, počítání, hesla) a ptá se, zda z dobových textů vyrobí vlastnosti rukopisu. |  |
| `composite.py` | Skládá všechna měření do jednoho psacího postupu (věty po řádcích, slova bez samohlásek, pravidlo předpony `qo`, značky začátku řádku, dvě varianty souhlásky) a píše jím italštinu; posuzuje na nepoužitých rysech. |  |
| `disc_cipher.py` | Píše texty z data/period šifrovým kotoučem jader a koncovek otáčeným každých 300 slov a měří, zda zůstane stopa pořadí písmen (jako core_gain). |  |
| `gen_a.py` | Generuje text bez obsahu jednoduchým postupem (trigramový model tvarů slov, Zipfův slovník, slovníky odstavců) a propouští ho sítem faktů. | C7 |
| `gen_c.py` | Rozšiřuje gen_a o paměť archu: slovo se s pravděpodobností COPY opíše z dřívějšího místa archu a případně se změní, aby vznikly shluky a hapaxy. |  |
| `gen_d.py` | Generátor bez obsahu s nastavením po arších (chuť pro koncovky a začátky jader) a s nově tvořenými dlouhými slovy; skóruje ho sítem faktů. |  |
| `gen_e.py` | Zapisuje bezobsahový postup jako pravidla a tabulky, které by písař mohl sledovat (jádro, koncovka, navázání na předchozí slovo), a skóruje ho sítem faktů. |  |
| `grille_figures.py` | Kreslí do svg obrázky otáčecí mřížky (okénka, čtverec ve čtyřech polohách, opsání po řádcích) a dva grafy z grille_test: složené profily a periodogramy. |  |
| `h20.py` | Generátor slov podle šablony (předpona, jádro ze souhlásek, koncovka podle poslední hlásky) postavený z naměřených faktů Voynichu a aplikovaný na italštinu; skóruje ho sítem faktů. |  |
| `head_ciphers.py` | Staví šifry proveditelné z hlavy na slotové struktuře slova (jádro a koncovka z malých tabulek podle frekvence): páry písmen, slabiky a další; vyrábí z textu šifrový text. |  |
| `j_cipher.py` | Vyrábí šifry dělané z hlavy (dvojice dvouglyfových kódů, vycpávka, návyk lepit se na naposledy psaný glyf) z dobových textů a propouští je sítem faktů bez glyfů Voynichu. |  |
| `keyword_cipher.py` | Zkouší opravit nejlepší šifru z hlavy třemi úpravami (vypuštění nejčastějších slov, lepení sousedních slov, další); šifrový text skóruje sítem faktů. |  |
| `machine_prism.py` | Tyč s deseti prstenci jako šifra: lze na ní napsat text (slabika jako číslo, slovo jako číslo, slabika ve třech kusech) a podobá se výsledek rukopisu? Kreslí i obrázek stroje. |  |
| `machines_appended.py` | Stroje S4 až S8 nad dvěma vrstvami slovníku stavěné na S1 z machines_synthesis: velký list, přívěsek místo předpony, dlouhé kotouče, řetěz, glosář; zavírají díry S1 ve slovech psaných jednou a ve slovníku. |  |
| `machines_edges.py` | Stroje odvozené z okrajů řádku a řetězu slov: sazby částí slova po arších, stránkách, odstavcích a řádcích, paměť mezi slovy, šev, první a poslední slovo řádku; příklady AQUA a obrázky. |  |
| `machines_grille.py` | Otáčivá mřížka (čtverec s okénky, čtyřikrát otočený) přeskládá slova, která vyrobila slabičná tabulka nebo dva kotouče; varianty G1 až G3 se porovnávají s rukopisem. |  |
| `machines_labels.py` | Stroje odvozené z popisků, archu a gramatiky slova: co dělá text s prvním glyfem popisku, jak se přízeň kusů dělí mezi řádek, list, arch a kvaternion, které buňky tabulky chybí. |  |
| `machines_selfsync.py` | Šifra, která volí řádek tabulky podle posledního glyfu právě napsaného slova: spadnou pravidelnosti rukopisu (šev, slova psaná jednou, přízeň koncovek) z postupu samy? Stroje N0, D1, P1 a další, měřené na 36 mírách. |  |
| `machines_synthesis.py` | Syntéza tří strojů mechanismus.md se společným listem (jádra slov x počet `e` se zadním kusem) a opisem: začátek slova ze švu, začátek řádku z tabulky, zalomení řádku. Sdílejí ho další stroje. |  |
| `machines_words.py` | Stroje, kde jedno napsané slovo je jedno slovo textu: nejdřív test, zda to rukopisu sedí (délka slova v kusech, slova jednou, křivka četností, popisky), pak osm strojů; kontroly a zasazený signál. |  |
| `mark_figures.py` | Kreslí SVG zařízení M8 až M11 nad řadou sedmnácti značek z f57v (kolo, posuvný pásek, otáčený kotouč, list s tabulkou): v klidu, krok za krokem pro AQUA a výsledek. |  |
| `mechanism_figures.py` | Kreslí do SVG sedm zařízení M1 až M7 z dokumentu mechanismus.md (kotouč, zkratka, tabulka, šev, síť, slabičná šifra, dva disky) s kroky zápisu slova a ukázkou vstupu a výstupu. |  |
| `synthesis_figures.py` | Kreslí stroje S1 až S3 z machines_synthesis.py jako předměty v ruce (tabulka, proužky předpon a švu, mřížka, buňky nebo kolo) se slovem AQUA psaným po krocích. |  |
| `wheel_device_step2.py` | Zařízení s kolem, krok 2: začátek psaného slova určuje tabulka posledního glyfu předchozího slova a prvního glyfu zbytku, zkopírovaná z textu jazyka B. | I40 |
| `wheel_device_trial.py` | Rychlá zkouška zařízení s vnějším kolem podle stránky a vnitřním kolem podle posledního glyfu na krátkém latinském a italském textu. | I39 |

## Popisky (2)

| soubor | co dělá | FAKTA |
|---|---|---|
| `label_crib.py` | Hledá hrubou silou, zda popisky zodiaku a astronomie hláskují známá jména (znamení, měsíce, planety, hvězdy): sbírá z párů popisek-jméno shodné díly klíče glyf-písmeno. | I20 |
| `numerals.py` | Vyrobí text z čísel psaných římskými číslicemi (tři druhy proudů čísel) a zkouší, kolik faktů o rukopisu takový text splní. |  |

## Knihovna (3)

| soubor | co dělá | FAKTA |
|---|---|---|
| `cut_texts.py` | Dává scriptům o gramatice po rozříznutí společné texty: rukopis ve čtyřech podobách, jazyky slepené a znovu rozříznuté, kontroly a nuly se stejným mícháním. |  |
| `facts.py` | Měřená fakta o Voynichovi B jako kontroly s tolerancemi (rozsah z B, čistá italština musí propadnout); score(lines) řekne, která fakta splňuje kandidátní text. | C1, F6 |
| `table_cipher_bench.py` | Lavice pro řešiče tabulkové šifry (jedno slovo = jedno písmeno z tabulky): řádky rukopisu, zasazený čistý text s klíčem, nulové texty se zachovaným švem a čistý text z period/. |  |

## Web a údržba (3)

| soubor | co dělá | FAKTA |
|---|---|---|
| `paper_transcript_pdf.py` | Z papírového přepisu listu f66r od RemoteFox (papir_prepis.txt v kořeni) vyrobí tabulku k vytištění jako PDF na výšku A4 na šířku. |  |
| `reading_files.py` | Vyrobí soubory pro čtení očima: celý přepis v surovém EVA po stránkách s adresou každého řádku, rozříznutý na části zhruba po PART slovech. |  |
| `reverse_index.py` | Vyrobí zpětný rejstřík slov rukopisu, jak jsou psána: pro každé slovo a druh výskytu (odstavec, popisek, kruh, paprsek, začátek a konec řádku) jedno číslo na stránku. |  |

## Jiné (25)

| soubor | co dělá | FAKTA |
|---|---|---|
| `agent_samples.py` | Vyrábí slepé vzorky (Voynich B, B s promíchanými slovy, výstup gen_d, latinský herbář) v náhodných abecedách, aby je jazykový model četl a hledal gramatiku. |  |
| `lamac_native.c` | nativní jádro lamac_native mrtvé rodiny; vzor X.c + X_lib.py + build pro box/native |  |
| `lamac_verdict.py` | vstup mrtvé rodiny poolu (verdict), fronta smazaná | I148 |
| `metrics_machines.py` | část metrics.py, kterou fáze 1b odřízla (řez rez výš): módy tables, machines, verify, languages, compare, summary, markdown a míry ze síta faktů a generátorů strojů; doslova | C12, C14, C15 |
| `native_sieve.c` | nativní jádro native_sieve mrtvé rodiny; vzor X.c + X_lib.py + build pro box/native |  |
| `native_sieve.py` | mrtvá rodina lamačů (hrubá síla, síto, kostra, solver, starý lamač) | I177 |
| `native_sieve_lib.py` | mrtvá rodina lamačů (hrubá síla, síto, kostra, solver, starý lamač) |  |
| `sieve_axes.py` | mrtvá rodina lamačů (hrubá síla, síto, kostra, solver, starý lamač) |  |
| `sieve_check.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_check3.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_check3_axes.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_check3_marker.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_check3_seam.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_data.py` | mrtvá rodina lamačů (hrubá síla, síto, kostra, solver, starý lamač) |  |
| `sieve_f_regime_check.py` | mrtvá rodina lamačů (hrubá síla, síto, kostra, solver, starý lamač) |  |
| `sieve_marker_survivors.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_pilot_survivors.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_pool.py` | vstup mrtvé rodiny poolu (sieve_pool), fronta smazaná | I168, I175, I177, I181, I187, I205 |
| `sieve_pool_check.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_pool_check_m3.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_pool_check_m3u.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_pool_check_m4.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_seam_survivors.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `sieve_targets.json` | data síta (cíle, podmínky, přeživší) pro rodinu, která se nepouští |  |
| `verify_collect.py` | zadání ho řadí do pool, ale ověřuje jen checkpointy síta (sieve_axes.MEASURE, sieve_pool.space_of); síto se nepouští |  |
