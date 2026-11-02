# Krátké programy nad f58r: `short_programs`

RemoteFox 2. 11. 2026: „zkusit prostě programy délky 1-3 co nejsou úplně retardované“, „chci jednu stránku a pustit to na ní“. Zadání: [wheel_vm2_zadani_2026-10-29.md](../../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md), od „Požadavky 2. 11. 2026“. Výsledky: [data/results/2026-11-02_short_programs](../../../data/results/2026-11-02_short_programs/README.md).

**Takhle jsem to pochopila.** Program je 1 až 3 kroky písaře nad polem kola (`steps.py`); kódová kniha [nastavení, 17 znaků řady, volba] → kus je jen složení lookupů. VM2 ji čte pozpátku bez jakéhokoli jazyka (`reading.py`); výstup je proud znaků řady. Teprve nad ním rovnák (`straighten.py`) hledá jednu záměnu znak → latinka pro stránku.

| soubor | co |
|---|---|
| `steps.py` | kroky, nastavení (273), skládání, pravidla mezery `setting` (jeho) a `letter` (rozšíření, ≥ 12 písmen) |
| `reading.py` | plochý model, kódová kniha jako svět VM2, nuly `dealt_words` (atomy), `dealt_pieces` (kusy), `dealt_read_words` (celá slova), `ties` |
| `pieces.py` | cíl rovnáku nad kusy: remízy se sčítají (`pairs`, `triples`, `exact` = dopředný algoritmus), žíhání |
| `straighten.py` | rovnák: nastavení, klíč nad kusy, čtení až nakonec |
| `scoring.py` | záznam programu: levný stupeň (filtr), čtení, rovnák, baterie, tři nuly, `gain_order`, `gain_words` |
| `plant.py`, `gate.py` | plant ve tvaru f58r a brána (kulatá cesta) |
| `unit_test.py` | unittest lamače: program pozpátku, neznámá záměna i nastavení, až na duplikáty, po losech a startech |
| `short_programs.py` | `list` (seznam → `scripts/short_programs_w1.json`), `run` (úloha), `jobs` |
| `short_programs_floor.py` | výstup na koukání: nejlepší programy, přiřazení znak → písmeno, odstavec 1 v latince vedle slov v abecedě kola |

## Co měření změnilo proti návrhu

Plochý model zůstává jen ve stupni 0; o nastaveních a kolizích rozhoduje jazyk naučený z výstupu programu (`--ties order` je přepínač). Není to abeceda v hledání: žádné pořadí abecedy se na řadu nepokládá, záměna je volná a vzniká z výstupu.

- **Plochý model nastavení neurčí.** Jiné nastavení je z velké části jen jiná záměna kus → znak, kterou rovnák pohltí: plant zapsaný pod 117, 130, 217 se celý přečetl pod 55, 66, 13. Rozhoduje jen záměna společná odstavcům.
- **Volba pořadím láme cíl řešiče.** Syntetická kniha, 3 kolize na nastavení: pravý klíč −4,05, nalezený −3,82 bitu na písmeno. Na plantu brány pořadí 0,574 písmen zpět a C −4,25, jazyk 0,735 a C −3,70.
- **Nula z atomů ani z kusů nestačí.** Zisk po písmenu dává kladné číslo i špatným programům. Slova rukopisu mají pevný vnitřní řád, který rozdání kusů rozbije a volná záměna ho má ráda: `q1+below+sign` +548 bitů proti kusům, +2 proti celým slovům. Proto kandidát potřebuje zisk i nad `words`.
- **Plant musí mít různá natočení.** Tři zobáčky na totéž natočení jsou jedna záměna; brána by pak prošla i s vypnutým krokem (`q1+thread4` 0,905 jako program brány).

## Unittest

RemoteFox 2. 11.: „pokud nefunguje tahle jednoduchá záměna jako unittest, tak je to piece of shit“. Výpis `data/results/2026-11-02_short_programs/unit_test_run.txt`. Nic neříká o rukopisu.

**Míra.** Až na duplikáty (`plant.up_to_duplicates`): vrácené písmeno je jedno z písmen, která pod PRAVÝM nastavením odstavce píšou týž kus; po slovech plantu, v pořadí (nejdelší společná podposloupnost), jmenovatel = zapsaná písmena, nepřečtené slovo = špatně. Vedle stojí náhoda (táž míra pod náhodnou záměnou) a strop (pravý klíč po výstupu na témž cíli).

**Písmeno v mezeře.** Plant ho vypouští a počítá (`left_out`); text bez něj je prostě kratší a bez toho písmene. Platný los (`valid_draw`): náhodná nastavení, náhodná záměna, duplikáty kdekoli i na častých písmenech, ale žádný odstavec neztratí víc než `LEFT_OUT_MAX` = 0,2 písmen. Mez je jen na plantu a je z přesných znaků: nad ~0,2 bere falešný klíč víc než pravda i při známých znacích (rozdíl až +317 bitů, 0,09 písmen při ztrátě 0,31), to je zničený text, ne řešič. Přísné pravidlo („můžeme to celé zahodit“) mezu nepotřebuje, ztráta je 0; tenhle program ale pod ním nemá žádné nastavení, proto test obsahuje i jiný program pod přísným pravidlem (`--gap setting`).

**Proč rovnák vypadá takhle.** Po sobě, každý krok je změřený:

1. Tvrdé čtení zamyká kolize: řešič na něm přizpůsobí klíč první volbě. Proto se klíč hledá nad kusy.
2. Bez členu za mezery prohrává pravé nastavení se sousedem (2 ze 6 plantů), protože pravda platí za písmena, která napsat nejde.
3. Podmínění krok po kroku (přečíslovat přes zapisovatelné) naopak osvobodí falešný klíč od placení za častá písmena v mezeře: rezerva pravdy spadla ze stovek bitů na ~35. Proto nepodmíněný součet plus člen se stropem `GAP_SHARE`.
4. `pairs` falešné klíče přebíjejí pravý, `triples` o desítky bitů, Viterbi taky (přeučí remízy): rozhoduje `exact`, součet přes všechny cesty.

5. Jeden běh občas uvízne na špatných nastaveních (0,48 proti 0,99 na témž plantu). `exact` to pozná: běží dva nezávislé pokusy, vyhrává vyšší.

**Výsledek** (`unit_test_run.txt`, před opravou `unit_test_run_before_repair.txt`, 3 starty na plant, stabilní = nejhorší start ≥ 0,9): stabilních 15 z 22 plantů, před opravou 2 z 22. Příznivé 5 z 5, přísné 2 z 2, jiné programy 3 z 3, platné programu brány 5 z 10.

**Mez.** Kolo samo: u 48 ze 132 živých nastavení programu brány je 4 nebo 5 různých kusů. Co neprošlo: `near` < 0,9 (`ceiling`: i klíč vedle pravdy čte 0,78; s chybami písaře pravý klíč 0,76 až 0,78, protože slova s cizími kusy se nepřečtou), `limit` (nalezený klíč má vyšší `exact` než klíč vedle pravdy a čte méně: losy s 4 až 7 kusy, 0,74 až 0,89 proti 0,91 až 0,93) a `search` (nalezený klíč je pod ním: dva losy s kusy [5, 5, 8] a [5, 6, 9]: 0,27 až 0,91, start tam dál rozhoduje). Jeden los programu `q2+find4+item` nemá platnou trojici nastavení.

## Filtr

Levný stupeň před jazykem (`scoring.why_dropped`, RemoteFox: „aiaiaiaiiiiiaiaaiai ... to ani nemá smysl porovnávat“) nad plochým čtením, 0,7 s na program. `reads_too_little`: méně než 50 přečtených písmen. `degenerate`: entropie po písmenu `h1` < 1,2, po předchozím `h2` < 1,0 nebo dvě nejčastější místa `top2` > 0,9. Záznam programu zůstává s `dropped` a `shape`, `run` je sečte; nikdo nezmizí bez záznamu. Nad plochým čtením, ne nad latinkou: záměna entropii nemění.

Cut pod minimem plantů (531 plantů přes 150 + 132 programů, losy `valid`, `favourable`, s chybami písaře a bez, 0 vyhozených): h1 ≥ 1,276, h2 ≥ 1,239, top2 ≤ 0,852, písmen ≥ 168. Na f58r shodí 914 z 1 519 (860 čte málo, 54 degenerovaných; `quarter` 637 z 922, `any` 277 z 597).

## Kvadranty

Začínají, kde se opakuje řada: místa 1, 18, 35, 52 (`box.sources.wheel`; úhly 308,55°, 46,25°, 135,2°, 219,85°). Řada se opakuje přesně až na místo 9 (`f` v kvadrantech 1, 2, `p` ve 3, 4). `next2`, `prev2`, `opposite2` skáčou o +17, −17, +34 míst, cena 1. Kvadranty nejsou stejně dlouhé, místo +34 leží 186,65° nebo 173,6° daleko: `opposite2` není `opposite`. Ve VM2 je skok v Programu 0 jeden řádek; `program0.Options(jump=...)` ho přepíná (`next`, `prev`, `opposite`), výchozí je beze změny.

## Volby a čí jsou

| co | volba | čí |
|---|---|---|
| mezera | vlna `letter`, u každého programu `strict_settings` a `strict_chosen` | přísné jeho, `letter` rozšíření (controller) |
| „opiš ze 4“ | krok `thread4` přes mezeru na 3; dva `below` zůstávají a slučují se | controller |
| niť po pod / nad / naproti | drží přímku; `find`, `next`, `prev` ji přesadí na střed znaku | agentka |
| „najdi znak“ | nejbližší k niti; volba mezi výskyty je pro další vlnu, teď není v kódu | agentka |
| místa na zobáček | 68 | agentka |
| „v lavici → z 2“ | `bench2`: výjimka mezery | agentka |
| kolize kusů | klíč přes součet všech cest (`exact`), čtení nakonec `--ties language` | agentka, viz Unittest |
| písmeno v mezeře v plantu | vypadne a počítá se; platný los ≤ 0,2 z odstavce | agentka nad volbou controlleru, viz Unittest |
| cut filtru | h1 < 1,2, h2 < 1,0, top2 > 0,9 | agentka |
| žolík `_` | až druhá vlna; `--unsure` zatím jen `defined` | RemoteFox |
| řazení | `z` přes rodinu z `gain_order` (bity cesty, ne C po písmenu), jazyk ve 17 třídách vedle; tabulka podle `gain_words` | controller, upřesnila agentka |

## Ceny (jedno jádro x86, f58r, 373 slov)

| stupeň | čas |
|---|---|
| složení kódové knihy | 1,6 ms |
| stupeň 0, plochý model, volné nastavení | ~0,6 s; `any` ~1,2 s |
| filtr (ploché čtení) | ~0,7 s |
| rovnák na jedné stránce (2 pokusy) | ~68 s na plantu, nejvýš 90 s; `any` ~6 s na pokus (bez `exact`) |
| program, který projde filtrem (text + 3 nuly, odhad 2× změřený jeden pokus, 2 programy) | ~110 a ~200 s; `any` ~40 s |
| špička paměti | 127 MB (sestavení seznamu 530 MB) |

## Meze

- Brána po opravě (`gate_run_after_repair.txt`) neprošla stejně jako před ní na témž kole (`gate_run_wheel_s*.txt`), ale v jiných kontrolách: slepé čtení 0,927 prošlo, pořadí v prostoru ne. Program brány je 4. podle `gain_order` (610), nad ním dvojčata `q2+thread4+sign` (660), `q2+thread4+bench2+sign` (652) a `any+next2+thread4+item` (648). Pořadí mezi dvojčaty bylo rozptyl už před opravou (1. při 5802, 2. při 5803).
- `any` má po opravě nafouklý `gain_order` (648 proti 94, s chybami písaře 1 274 při 0,20 písmen zpět): klíč jen přes `pairs` čte text i nulu jinak. Kandidáta `any` nedává (floor), ale jeho zisk se nedá číst.
- `any` nemá na vlastním plantu zisk (−30 bitů, 0,15 písmen): kandidáta nedává, proto vlastní job soubor.
- Přísné pravidlo: z 218 programů je 135 `any`, tedy bez prokázané síly, a 83 s jedním kvadrantem; program brány pod přísným pravidlem nemá žádné nastavení.
- Program, který píše každé slovo zvlášť a přes slova nic nenese, nemá `gain_words`; kandidátem tu být nemůže. Čte se z tabulky podle `gain_order`.
