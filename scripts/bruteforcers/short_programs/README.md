# Krátké programy nad f58r: `short_programs`

RemoteFox 2. 11. 2026: „zkusit prostě programy délky 1-3 co nejsou úplně retardované“, „chci jednu stránku a pustit to na ní“. Zadání: [wheel_vm2_zadani_2026-10-29.md](../../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md), od „Požadavky 2. 11. 2026“. Výsledky: [data/results/2026-11-02_short_programs](../../../data/results/2026-11-02_short_programs/README.md).

**Takhle jsem to pochopila.** Program je 1 až 3 kroky písaře nad polem kola (`steps.py`); kódová kniha [nastavení, 17 znaků řady, volba] → kus je jen složení lookupů. VM2 ji čte pozpátku bez jakéhokoli jazyka (`reading.py`); výstup je proud znaků řady. Teprve nad ním rovnák (`straighten.py`) hledá jednu záměnu znak → latinka pro stránku.

| soubor | co |
|---|---|
| `steps.py` | kroky, nastavení (273), skládání, pravidla mezery `setting` (jeho) a `letter` (rozšíření, ≥ 12 písmen) |
| `reading.py` | plochý model, kódová kniha jako svět VM2, nuly `dealt_words` (atomy), `dealt_pieces` (kusy), `dealt_read_words` (celá slova), `ties` |
| `straighten.py` | rovnák, nastavení a čtení střídavě |
| `scoring.py` | záznam programu: čtení, rovnák, baterie, tři nuly, `gain_order`, `gain_words` |
| `plant.py`, `gate.py` | plant ve tvaru f58r a brána (kulatá cesta) |
| `short_programs.py` | `list` (seznam → `scripts/short_programs_w1.json`), `run` (úloha), `jobs` |
| `short_programs_floor.py` | výstup na koukání: nejlepší programy, přiřazení znak → písmeno, odstavec 1 v latince vedle slov v abecedě kola |

## Co měření změnilo proti návrhu

Plochý model zůstává jen ve stupni 0; o nastaveních a kolizích rozhoduje jazyk naučený z výstupu programu (`--ties order` je přepínač). Není to abeceda v hledání: žádné pořadí abecedy se na řadu nepokládá, záměna je volná a vzniká z výstupu.

- **Plochý model nastavení neurčí.** Jiné nastavení je z velké části jen jiná záměna kus → znak, kterou rovnák pohltí: plant zapsaný pod 117, 130, 217 se celý přečetl pod 55, 66, 13. Rozhoduje jen záměna společná odstavcům.
- **Volba pořadím láme cíl řešiče.** Syntetická kniha, 3 kolize na nastavení: pravý klíč −4,05, nalezený −3,82 bitu na písmeno. Na plantu brány pořadí 0,574 písmen zpět a C −4,25, jazyk 0,735 a C −3,70.
- **Nula z atomů ani z kusů nestačí.** Zisk po písmenu dává kladné číslo i špatným programům. Slova rukopisu mají pevný vnitřní řád, který rozdání kusů rozbije a volná záměna ho má ráda: `q1+below+sign` +548 bitů proti kusům, +2 proti celým slovům. Proto kandidát potřebuje zisk i nad `words`.
- **Plant musí mít různá natočení.** Tři zobáčky na totéž natočení jsou jedna záměna; brána by pak prošla i s vypnutým krokem (`q1+thread4` 0,905 jako program brány).

## Volby a čí jsou

| co | volba | čí |
|---|---|---|
| mezera | vlna `letter`, u každého programu `strict_settings` a `strict_chosen` | přísné jeho, `letter` rozšíření (controller) |
| „opiš ze 4“ | krok `thread4` přes mezeru na 3; dva `below` zůstávají a slučují se | controller |
| niť po pod / nad / naproti | drží přímku; `find`, `next`, `prev` ji přesadí na střed znaku | agentka |
| „najdi znak“ | nejbližší k niti; volba mezi výskyty je pro další vlnu, teď není v kódu | agentka |
| místa na zobáček | 68 | agentka |
| „v lavici → z 2“ | `bench2`: výjimka mezery | agentka |
| kolize kusů | `--ties language`, měřené proti `order` | agentka proti výchozí volbě controlleru, viz výš |
| žolík `_` | až druhá vlna; `--unsure` zatím jen `defined` | RemoteFox |
| řazení | `z` přes rodinu z `gain_order` (bity cesty, ne C po písmenu), jazyk ve 17 třídách vedle; tabulka podle `gain_words` | controller, upřesnila agentka |

## Ceny (jedno jádro x86, f58r, 373 slov)

| stupeň | čas |
|---|---|
| složení kódové knihy | 1,6 ms |
| stupeň 0, plochý model, volné nastavení | ~0,6 s; `any` ~1,2 s |
| rovnák na jedné stránce (6 restartů) | ~25 s; `any` ~50 s |
| program celý (text + 3 nuly) | 77 až 134 s; `any` ~200 s |
| špička paměti | 127 MB (sestavení seznamu 530 MB) |

## Meze

- Brána našla program jen při příznivé volbě nastavení a písmen. Při náhodné vrací rovnák 0,19 až 0,34 písmen a čtení je z velké části nejednoznačné.
- `any` nemá na vlastním plantu zisk (−30 bitů, 0,15 písmen): kandidáta nedává, proto vlastní job soubor.
- Přísné pravidlo: z 218 programů je 135 `any`, tedy bez prokázané síly, a 83 s jedním kvadrantem; program brány pod přísným pravidlem nemá žádné nastavení.
- Program, který píše každé slovo zvlášť a přes slova nic nenese, nemá `gain_words`; kandidátem tu být nemůže. Čte se z tabulky podle `gain_order`.
- Řada má na místech 4 a 12 obě `r` (`data/f57v_prstence.tsv`); `find` s nimi zachází stejně.
