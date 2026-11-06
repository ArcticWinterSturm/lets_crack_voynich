# 2026-11-06 todo_uklid

```toml
jmeno = "todo_uklid"
datum = 2026-11-06
co = "Úklid `docs/todo/todo.toml` na pokyn RemoteFoxe 6. 11.: smazané hotové, přežité a odporující pevnému, přidaný plán praktického použití kola."
vysledek = "Ze 139 položek 107 smazáno (19 s `remotefox = true`), 29 nechaných, 3 jeho vrácené přepsané, 11 přidaných; 43 položek v pěti oddílech."
data_v_gitu = true
```

RemoteFox 6. 11.: „různý todo.toml jestli tam jsou kokotiny, tak se fakt postarej že nebudou, spousta věcí tam bude týdny stará, irelevantní … věci co se mají udělat tam zas nebudou“.

**Pravidla.** Smazáno: hotové a zapsané (FAKTA, README); přežité v modelu bez výplně (I281): geometrické hledání, interpret VM1, síto, kostra, starý lamač, staré vlny krátkých programů; v rozporu s pevným (výplň a cizí kusy F, `ch` = `ee`, `sh` jako lavice, slučování); hotová infrastruktura; „nikdo na tom nedělá“ starší než týden mimo plán a mimo jeho otevřenou otázku. Neprázdné oddíly zůstaly s kotvami, prázdné oddíly z `TODO.md` vypadly.

## Smazané položky RemoteFoxe (19, k jeho kontrole)

Navíc T115 (Otočení po každém písmenu) je jeho teorie bez pole `remotefox`, smazaná v druhé tabulce.

| id | název | důvod |
|---|---|---|
| T140 | Hrubá síla krátkých programů na f58r (vlna 1: celé položky, kvadranty, pevné řezy) | hotové a zapsané (I268, I269, I274, I279, I280) a v modelu bez výplně vyloučené (I281) |
| T126 | Standardní toolkit víc jako library | „smazat po fázi 2“ (RemoteFox 29. 10.); fáze 2 hotová 30. 10., zbytek nese T125 |
| T001 | Vlny 2 a 3 geometrického hledání na f66r | geometrické hledání `geo_readback2/3`, přežité; vlny zapsané (I238, I244, I246, I247) |
| T002 | Vlna 3 · Pravítko jako samostatný písař | pravítko v `geo_readback2`, přežité (geometrické hledání) |
| T004 | Síto s kotvami `q` | síto s kotvami `q`, přežité (síto); `q` jako kotva zmapovaná (I160, I235, I238, I242, I244, I253, I266) |
| T009 | Počet `e` / `i` po stránkách jako stopa nastavení | (a) hotové jako výpis pro síto (přežité), (b) je T005 |
| T010 | Růžice jako kotva nastavení | blízkost slov k celé položce nebo spoji dvou sousedních odporuje kanonu (bod 1); záměnu růžic pod nastaveními nese T141, vzácné tvary jako operace T145 |
| T012 | Pořadí v lavici: `kee`, nebo `eke`? | zbývalo `sh` proti `s`+`ee`; od 1. 11. je `sh` znak kola; pořadí `kee`/`eke` zapsané zčásti (I221, I215) |
| T013 | Režim F a prostor programů po auditu 25. 10. (I188) | režim F (podíl cizích kusů) odporuje šifře bez výplně (RemoteFox 6. 11.) |
| T120 | Osa strojů: vstupní prstenec 2 / 4 | osa vstupu vln `geo_readback`, přežité (I246, I247); vstup na prstenci 2 nebo 4 je osa programů vstupu v T142 a T143 |
| T019 | Hrubá síla s interpretem | hrubá síla s interpretem `wheel_vm` (VM1), přežité; nahradila VM2 (T129) |
| T048 | Projít přepis znovu | jeho čtení f58r a f85r1 hotové (31. 10.), f85r2 drží T133; kolo přečtené znovu (`f57v_reading`, v108) |
| T049 | Složené znaky | kanon (skill `voynich`), ne úkol; čtení `sh` jako lavice od 1. 11. neplatí |
| T053 | Čtení od 4. prstence | nula na zobáčcích prstenců 1 a 4 zapsaná (`box.sources.wheel`, analýza kola); zobáček jako konec kusu je T143 |
| T056 | Kolo po hře 8./9. 10. | hra 8./9. 10.; `v` jako konec kusu je T143, otočení po čtvrtinách v modelu kola |
| T084 | Vyprávěcí hypotézy z obrázků | vyprávěcí hypotézy z obrázků (5. 10., I30), nikdo měsíc, mimo plán |
| T111 | Vazba slovo → slovo jako standard? | zkoušeno (I162, I163, I208): vazba je ke klíči slepá, všechno `degenerate`; axiom „slova nenavazují“ |
| T113 | Přeměřit závěry na vadném hodnocení nebo čtení | seznam přeměření 21. 10. je celý o hrubé síle s3, kostře, sítu a starých lamačích, přežité (I281) |
| T117 | Kostra, druhá vlna | kostra, druhá vlna, přežité (I224); job soubor jde do úklidu dat (T151) |

## Ostatní smazané (88)

| id | oddíl | název | důvod |
|---|---|---|---|
| T015 | Geometrické hledání, interpret a stavba slova | Osa strojů: krok kola o počet `i` posledního kusu | krok o počet `i` ve vlně 3 geometrického hledání, přežité (I244) |
| T016 | Geometrické hledání, interpret a stavba slova | Interpret `wheel_vm` na víc losech | interpret `wheel_vm` (VM1), přežité |
| T017 | Geometrické hledání, interpret a stavba slova | Rozlišit dvojčata patra 1 čtením jiného textu. | dvojčata patra 1 interpretu `wheel_vm` (VM1), přežité; druhé svědectví nese T011 |
| T018 | Geometrické hledání, interpret a stavba slova | Osa zobáčků v interpretu | osa zobáčků v interpretu `wheel_vm` (VM1), přežité; zobáček jako konec kusu je T143 |
| T020 | Geometrické hledání, interpret a stavba slova | Znak řady bez protějšku jako operace | znak řady bez protějšku jako pokyn je teď T145 (plán) |
| T021 | Geometrické hledání, interpret a stavba slova | Čtyři rychlé testy z modelu stavu | statistické předtesty registrů interpretu VM1; stavový prostor nezúží, nikdo od 29. 10. |
| T022 | Geometrické hledání, interpret a stavba slova | Varianta „jeden znak z kola“ potřebuje jiný test | glyph stroje vlny 1, přežité |
| T023 | Geometrické hledání, interpret a stavba slova | Druhé svědectví | čekalo na kandidáta vln geometrického hledání (přežité); druhé svědectví nese T011 |
| T024 | Geometrické hledání, interpret a stavba slova | Předtest 3 · spoj uvnitř slova = šev mezi slovy | výpis vlny 1, přežité; tabulku švu plantu proti rukopisu porovná T147 |
| T025 | Geometrické hledání, interpret a stavba slova | Spojené `ch` proti rozepsanému `ee` po stránkách: konfigurace kola, nebo přepisovač ZL? | `ch` proti `ee` pod čtením `ch` = `ee`; od 1. 11. je `ch` znak kola |
| T026 | Geometrické hledání, interpret a stavba slova | Proč má ruka 1 slabší šev | statistika švu ruky 1, mimo plán, nikdo od 29. 10. |
| T027 | Geometrické hledání, interpret a stavba slova | Lavice na začátku slova v ruce 1 | lavice na začátku slova: totéž otevřené v T003, pokyn lavice v T146 |
| T028 | Geometrické hledání, interpret a stavba slova | Loupání dál (I226) | statistika `ain`, mimo plán, nikdo od 29. 10. |
| T029 | Geometrické hledání, interpret a stavba slova | Substituce po kroku kola | větev `subst_wheel` smazaná 2. 11.; nahrazuje T141 |
| T030 | Z noci 25./26. 10. | Kódová slova s přiřazením jinak než podle délky | pevný geometrický vztah kusů bez klíče padl (I182, I188, I197, I206, I273) |
| T031 | Z noci 25./26. 10. | Atlas: tahy, které nemá | atlas tahů (`wheel_atlas`), rozklad k postupu slepý; rám pod otočením je T144 |
| T032 | Z noci 25./26. 10. | Reverse constraint nad atlasem | čekalo na tahy atlasu, šablony ✖ (I197), přežité |
| T033 | Z noci 25./26. 10. | Přepočítat vazbu slov bez okrajových slov řádku | vazba slov; axiom „slova nenavazují“, mimo plán |
| T034 | Z noci 25./26. 10. | Síto s podílem cizích kusů do režimu rukopisu | síto s cizími kusy: síto přežité a cizí kusy odporují šifře bez výplně |
| T036 | Z noci 25./26. 10. | Testovací sada bez dockeru | testy bez dockeru přesunuté do `tests/archive/` refaktorem; `test_wheel_atlas_page_turn` je atlas (přežité) |
| T038 | Z noci 25./26. 10. | Lavice: jedna definice | přepočet I215 u `sh` jako lavice; od 1. 11. je `sh` znak kola |
| T039 | Z noci 25./26. 10. | Složení dvojlistů do `box.sources` | čtení mimo `box.sources` nese T125 (fáze 3a) |
| T040 | Z noci 25./26. 10. | `geo_readback` a `label_readback` na `box.report` | `geo_readback` a `label_readback` na `box.report`, přežité |
| T041 | Z noci 25./26. 10. | Třídová vazba slov | třídová vazba slov; axiom „slova nenavazují“, mimo plán |
| T042 | Z noci 25./26. 10. | Přepočítat staré výsledky nad f66r s jeho čtením | staré skripty `f66r_*` v archivu; čtení přes `box.sources` hlídá rohatka a T125 |
| T043 | Z noci 25./26. 10. | Čtení RemoteFoxe jako výchozí zdroj | hotové v `box.sources`; zbytek (`lamac_sito`) přežité |
| T044 | Z noci 25./26. 10. | Architektura po krabičkách | rejstříky jako data hotové (`todo.toml`, `fakta.toml`, `teorie.toml`), zbytek nikdo od 29. 10. |
| T046 | Z noci 25./26. 10. | TODO jako data | hotové (`docs/todo/todo.toml`) |
| T047 | Starší | Přeměřit po změně čtení kola | přeměření po změnách čtení kola 8.–12. 10.; čtení kola je od té doby jiné (v108), skripty v archivu |
| T050 | Starší | Rodina `a` | rodina `a` jeden znak rozhodnuto; rodina `a` jako počitadlo je v T129 |
| T051 | Starší | Patka za `o` | `r` a `s` dvě písmena (kanon bod 6), statistika patky mimo plán |
| T052 | Starší | Skripty f66r | skripty `f66r_*` v archivu, přežité |
| T055 | Starší | Menší pohledy z pokusů 26, 27 | drobné pohledy pokusů 26 a 27 (do 10. 10.), mimo plán |
| T057 | Starší | Kolo psané jako ruka 4 | zapsané: kolo a f66r jeden písař, ruka 5 (I228) |
| T058 | Starší | Nálezy o kole 7./8. 10. (I61 až I70, I76, I79, I81, I84, I85, I87) bez kontroly a recenze | nálezy 7./8. 10. bez kontroly, mimo plán; rám `o…od` / `l…ol` je T144 |
| T059 | Starší | Bucket korpus | bucket korpus, přežité |
| T060 | Starší | Šev a vazba | tabulka švu hotová (I90, I145); napasování na kolo je T144 a T147 |
| T061 | Starší | Znak navíc na začátku řádku | znak na začátku řádku: sloupec f66r jako operace ne (I277), f49v nese T108 |
| T062 | Starší | Popisky, klíč nad celým slovem | klíč nad celým slovem popisku, přežité |
| T063 | Starší | Tři dluhy | dluhy strojů O, P, W a T1 až T7, přežité |
| T064 | Starší | Konec řádku `-am` | statistika konce řádku `-am`, mimo plán |
| T065 | Starší | Koncovky měnící strany obliby | statistika koncovek, mimo plán |
| T066 | Starší | Slova psaná jednou | statistika slov psaných jednou, mimo plán |
| T067 | Starší | Po přepočtu | krajní korpusy, přežité |
| T068 | Starší | Kola podle f57v | kola podle f57v (I32, I33), přežité; `f`/`p` na místě 9 v kanonu (bod 5) |
| T070 | 1. Korpusy a systém měření | Řez se učí i z f57v | učení řezu, přežité |
| T071 | 1. Korpusy a systém měření | Další vrstvy korpusu | vrstvy korpusu, přežité |
| T072 | 1. Korpusy a systém měření | Do sady měr | sada měr strojů, přežité |
| T073 | 1. Korpusy a systém měření | Míra návaznosti | míra návaznosti; axiom „slova nenavazují“ |
| T074 | 2. Řádek a jeho začátek | Písmeno na začátku řádku | statistika písmena na začátku řádku, mimo plán |
| T075 | 3. Stroje a šifry | [Šev](VLASTNOSTI.md#sev-mezi-slovy) za prvním znakem | šev za prvním znakem (D18), statistika mimo plán; šev jako otisk kola je T147 |
| T076 | 3. Stroje a šifry | Písmeno na slovo s homofony | lamač homofonů; homofony jsou v kole zabudované (kanon bod 5), přežité |
| T077 | 3. Stroje a šifry | Mřížka mimo test periody | mřížka, přežité |
| T079 | 4. Záchytné body zvenku | Herbář v plném rozlišení | herbář a páry od lidí, nikdo od 13. 10., mimo plán |
| T080 | 4. Záchytné body zvenku | „Stav archu“ v literatuře dřív | rešerše a tabulka `LINE` archivovaného skriptu, mimo plán |
| T081 | 5. Popisky a názvy | Popisky na skenech | popisky na skenech, nikdo od 13. 10., mimo plán |
| T082 | 5. Popisky a názvy | Názvy hrubou silou | hrubá síla názvů, přežité |
| T083 | 6. Obrázky očima | Herbář stránku po stránce, vztah kresby a textu, jaká kniha to je | herbář očima, nikdo od 13. 10., mimo plán |
| T085 | 7. Čísla | [Číslovky psané slovy](docs/archiv/EXPERIMENTY_do_2026-10-29.md#daji-se-najit-cislovky-psane-slovy) | číslovky slovy, síla 6 až 13 %; „lepší metoda, nebo vzdát“ → vzdát |
| T086 | 8. Prezentace | Vzhled v prohlížeči | vzhled webu z 13. 10.; `IMAGE_ORIGINS` hlídá build (`scripts/tools/site/config.py`) |
| T088 | 8. Prezentace | Odkaz stroj ↔ výsledky | odkaz stroj ↔ výsledky, přežité |
| T090 | 9. Údržba | Mimo axiom, nedělá se, dokud RemoteFox neřekne | mimo axiom, nedělá se |
| T091 | 9. Údržba | Otisky mechanismu jako soudce | síto se stavem, přežité |
| T092 | 9. Údržba | Page Key (I129): jazykový soudce s prošlou kontrolou | Page Key, přežité |
| T093 | 9. Údržba | Zbylé 4 testy z auditu | audit testů starých lamačů, přežité |
| T094 | 9. Údržba | Otočení per řádek na f66r, v2 a dva zbylé řezy | otočení na řádek: jedno natočení vnitřního disku na řádek f58r nepřečte (`line_turn`, `data/results/2026-11-06_ring1_splice/`) |
| T095 | 9. Údržba | Rosetta (I129) na řezech 23+12 / 23+34 | Rosetta, přežité |
| T096 | 9. Údržba | Pevná tichá písmena | kostra patro 3, přežité |
| T097 | 9. Údržba | Hrubá síla s3b, po prevword | hrubá síla s3b, přežité |
| T098 | 9. Údržba | Práh pro homofony | práh homofonů při F 0,8; výplň odporuje šifře bez výplně |
| T099 | 9. Údržba | Hrubá síla s3b, pokrytí 0,2 až 0,4 | hrubá síla s3b, přežité |
| T100 | 9. Údržba | Hrubá síla s3b, nula z jednoho losu je hlučná | hrubá síla s3b a s3c, přežité |
| T101 | 9. Údržba | Krok po řadě, k = 13 | krok po řadě (starý stroj), přežité |
| T102 | 9. Údržba | Síto strojů, model písaře | síto strojů, přežité |
| T103 | 9. Údržba | Prevring | prevring, přežité |
| T104 | 9. Údržba | Síto měření 3 | síto měření 3, přežité |
| T105 | 9. Údržba | Zbytek osy `l2u` a `l2uo` | síto `l2u`, přežité; job soubory jdou do úklidu dat (T151) |
| T106 | 9. Údržba | Obrácené síto bez klíče | obrácené síto, přežité |
| T107 | 9. Údržba | Doplněk síta l2x: nejdřív vzorek | síto `l2x`, přežité |
| T109 | 9. Údržba | Periodický skip jako osa síta | osa síta, přežité |
| T110 | 9. Údržba | Čtení zpět jako tvrdá podmínka síta | podmínka síta, přežité |
| T112 | 9. Údržba | Adaptér hrubé síly na programy gramatiky síta | adaptér síta na hrubou sílu, přežité |
| T114 | 9. Údržba | Programy `first1` / `last1` v hrubé síle | `first1`/`last1` v hrubé síle s3, přežité; první znak položky jako operace je v T148 |
| T115 | 9. Údržba | Otočení po každém písmenu | otočení po písmenu (jeho teorie) jako autoklíč je T147; vlna 2 přežitá |
| T116 | 9. Údržba | Kostra, patro 2, míra v3 | kostra, přežité (I224) |
| T118 | 9. Údržba | Kostra, skupina `word` | kostra, přežité |
| T131 | Od RemoteFoxe | `label_readback`: dvě odchylky od kanonu | `label_readback`, starý lamač; další běh se nechystá, nikdo od 29. 10. |
| T135 | Geometrické hledání, interpret a stavba slova | Geometrické hledání čte f66r jedním pevným čtením | geometrické hledání, přežité; oprava hotová (I248), přepočet vln se nepustí |

## Vrácené po kontrole (3)

Agentka kola úklid zkontrolovala a tři jeho položky vrátila v přepsané podobě (`remotefox = true` zůstává):

| id | nová podoba | proč vrácená |
|---|---|---|
| T119 | značka u řádku (f66r sloupec, A23) jako míření zobáčku (`o` = nula), osa nastavení po řádku nad programy plánu (T142, T143, T148) | `line_turn` testoval natočení pro slovo z kusů jedné čáry, ne značku sloupce; míření zobáčku bylo jen nad programy vln (I275, I277, I278) |
| T121 | střed kola a prstenec 4 jako disk operací: operace z toho, co v dané poloze stojí, rozšíření T145 | I243 měřil jen skoky pro `q`; jeho „třetí disk není disk abecedy ale operací“ v plánu chyběl |
| T069 | sken f57v a f66r ve vyšším rozlišení (Beinecke): zalitá miska 171, přetažený tah 172, bledá 195, nápis v rohu f66r | to, co se má na skenu ověřit, hotové není |

## Přidané (11)

| id | priorita | název |
|---|---|---|
| T142 | P0 | Plán kola 1: kus mezi dvěma nitěmi |
| T143 | P0 | Plán kola 2: kus do zobáčku |
| T144 | P0 | Plán kola 3: rám a šev pod otočením |
| T145 | P0 | Plán kola 4: číslovaný znak pod nití jako pokyn |
| T146 | P0 | Plán kola 5: lavice s vysokým znakem jako pokyn |
| T147 | P0 | Plán kola 7: šev jako otisk autoklíče |
| T148 | P0 | Plán kola 8: skladba slova po krocích |
| T149 | P0 | Šifra bez výplně jako pravidlo plantu a míry |
| T150 | P0 | Oprava floor: kandidát podle dV/dW proti `atoms` |
| T151 | P2 | Úklid dat po přežitých rodinách |
| T152 | P2 | Audit stránek `remotefox/` proti tomu, co platí |

Bod 6 plánu (první krok z prstence 1) nepřidán: oba kroky hotové (`data/results/2026-11-06_ring1_splice/`).

## Přesunuté

T108 z Údržby do Od RemoteFoxe; T054 ze Starších do 1. Korpusy; T035 ze Z noci do 4. Záchytné body; T037 ze Z noci do 9. Údržba.

**Meze:** úklid je čtení položek proti FAKTA, stolu a kódu, ne měření; každé smazání stojí na důvodu v tabulce. **Soubory:** `docs/todo/todo.toml`, `TODO.md`.
