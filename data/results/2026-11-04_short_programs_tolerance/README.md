# 2026-11-04 short_programs_tolerance

```toml
jmeno = "short_programs_tolerance"
datum = 2026-11-04
co = "Tolerance chyb písaře jako druhý stupeň lamače krátkých programů: klíč a nastavení z přesného čtení, pak čtení s tolerancí jen u slov, která přesné čtení nepřečetlo, nejvýš jedna úprava na slovo; samostatný krok nad hotovými checkpointy kterékoli vlny (retolerant.py), praktický test na plantech s chybami písaře a čistých, druhý stupeň na vlnách 1 a 2 nad f58r."
otazka = "Přečte lamač s druhým stupněm zasazený text s chybami písaře čitelně na obrazovce, aniž by zhoršil čisté planty? Změní tolerance něco z nejlepších programů vln 1 a 2 na čitelné?"
mira = "Praktický test: práh practical.py beze změny (až na duplikáty >= 0,85, přesně >= 0,70 napsaných písmen), místo prvního čitelného programu na obrazovce podle přesného V; rezerva pravdy V(pravý klíč) - V(nalezený), přesně i tolerantně. Vlny: slova přečtená přesně a druhým stupněm, zachráněná slova a jejich úpravy, z podílu záchrany přes čtené programy vlny (medián / MAD), C (latinské bity na písmeno) před a po, latinka odstavce 1."
nula = "Praktický test žádná (je to kontrola); vlny: záchrana mezi programy téže vlny (falešný program dostane slova zachráněná taky), latinka na koukání."
kontrola = "Planty practical.py (q1+next2+thread4+item, tytéž losy a semena): příznivé a platné, s chybami písaře (zkouška, náš model: 4 % slov jedna lokální chyba, F 0,1) a čisté; testy tests/bruteforcers/test_short_programs_tolerance.py (přesná slova zůstanou, s pravým klíčem písmena přibudou, čistý plant nic neztratí)."
skript = "scripts/bruteforcers/short_programs/retolerant.py"
commit = "277b4893"
verdikt = "platí pro příznivé planty s chybami (zkouška); na vlnách 1 a 2 nic čitelného (slabé)"
vysledek = "S druhým stupněm je plant s chybami písaře na příznivém losu čitelně na obrazovce v 5 z 5 (místa 1, 1, 1, 1, 2; přesně 0 z 5), program daný 0,70 až 0,77 → 0,87 až 0,94 až na duplikáty; platný los s chybami 0 z 5 i pod pravým klíčem (přesně 0,55 až 0,67). Čisté planty beze změny (příznivé 5/5, platné 2/5, táž písmena). Na vlnách 1 a 2 (262 programů) tolerance zvedne přečtená slova z mediánu 0,46 na 0,75, ale C se zhorší u 256 z 262 a latinka zůstane nesmysl; žádný program bez `any` nevybočuje (z záchrany nejvýš 1,74)."
fakta = ["I272"]
soubory = ["practical_run.txt", "practical_rows.jsonl", "retolerant_w1w2_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, tolerance jako druhý stupeň, 4. 11. 2026)"
```

**Co se dělalo.** RemoteFox 4. 11.: „udělal bych to pozpátku, ale všechno“, třetí ze tří: tolerance chyb písaře jako druhý stupeň. Předtím (`2026-11-03_ei_wheel`, I261): tolerance při hledání klíče škodí (falešná nastavení přečtou 36 až 62 % slov, hledání selže), s pravým klíčem plant s chybami čte. Teď: klíč a nastavení dá přesné čtení, pak se stránka přečte znovu pod nimi s `reading.SCRIBE_TOLERANCE` (kus o jednotku vedle, jednotka navíc nebo chybí, 8 bitů; `e` a `i` nikdy, jejich počet je šifra). Text: jeho čtení f58r, `sh` a `ch` znaky kola.

**Proč samostatný krok, ne volba ve vlně.** Registrace vlny je sha souboru vstupního bodu a zdroje `scoring.score_program`; nová volba v kterémkoli z nich by floorům odmítla checkpointy vln 1, 2 i běžící vlny 3 řezů. Druhý stupeň potřebuje jen klíč a nastavení, které záznam drží, a stojí ~0,3 s na program proti minutám rovnáku. Proto `retolerant.py` s vlastní registrací čte checkpointy kterékoli vlny podle registrace (vlny 1, 2, 3 řezy, 3 hodiny e/i), přesné čtení zopakuje (V ověří proti záznamu) a přidá druhý stupeň; každý floor ho ukáže pod latinkou volbou `--tolerant`. Pořadí programů zůstává podle přesného V. Registrace vln po změně: `d38092bb`, `795b9410`, `47ca1975`, `a0e6853b` (beze změny).

**Jen záchrana, jen jedna úprava na slovo** (volba agentky, osa): slovo, které přesné čtení přečetlo, si čtení nechá (kanon: čistě zapsaný tvar není chyba písaře; neomezená tolerance by u nejlepšího programu vlny 1 přečetla jinak 77 slov přečtených přesně). Mříž toleruje jednu úpravu na kus, takže slovo ze tří kusů mohlo vyjít o tři úpravy vedle: na f58r falešný program 0,41 → 0,93 slov. Písař plantu dělá jednu lokální chybu na slovo, proto druhý stupeň bere slovo jen nejvýš 1 úpravu od napsaného (na nejbližším zápisu slova); volné `loose` stojí vedle. Úpravy: `x>y` program napsal x, na stránce y; `-x` vypadlo; `+y` přibylo.

**Praktický test** (`practical_run.txt`, 20 plantů, prostor pevného kvadrantu přes kaskádu, práh beze změny; zkouška: model chyb plantu je náš, ne měření rukopisu):

| plant | přesně | druhý stupeň | volně | neomezená tolerance | program daný: přesně → druhý stupeň | pravý klíč: přesně → druhý stupeň |
|---|---|---|---|---|---|---|
| příznivý s chybami | 0/5 | **5/5** (1, 1, 1, 1, 2) | 5/5 | 5/5 | 0,70 až 0,77 → 0,87 až 0,94 | 0,72 až 0,78 → 0,89 až 0,94 |
| platný s chybami | 0/5 | 0/5 | 0/5 | 0/5 | 0,20 až 0,59 → 0,30 až 0,74 | přesně 0,39 až 0,55 → 0,55 až 0,67 |
| příznivý čistý | 5/5 (1 ×5) | 5/5, táž písmena | 5/5 | 5/5 | beze změny | beze změny |
| platný čistý | 2/5 (3, 4) | 2/5, táž písmena | 2/5 | 2/5 | beze změny | beze změny |

Čísla „až na duplikáty“, u pravého klíče platného losu „přesně“. Místo 2 u semene 42: na 1. místě dvojče `q2+thread4+bench2+item` s týmž textem (0,849 až na duplikáty, těsně pod prahem). Platný los s chybami nečte ani pravý klíč (až na duplikáty 0,84 až 0,87, ale přesně pod 0,70): to je los, ne tolerance, i čistý platný los čte jen 2 z 5. Rezerva pravdy příznivých s chybami přesně +28,6 / +8,8 / −2,0 / 0 / −1,1, tolerantně +35,8 / +11,0 / −6,4 / 0 / 0. Čisté planty: druhý stupeň pod přesným 0krát, ze stavby (přesně přečtené slovo se nemění, nepřečtené přidá jen shody).

**Vlny 1 a 2 na f58r** (`retolerant_w1w2_run.txt`, řádky `retolerant_w1w2_rows.jsonl` 4,4 MB nejsou v gitu): 100 nejlepších podle přesného V z každé vlny, kandidáti (3 a 4), nejlepší z každé rodiny včetně `any`; 262 programů.

- Přečtená slova (bez `any`) medián 0,46 → 0,75; podíl zachráněných z nepřečtených medián 0,53 (0,22 až 0,89). Tolerance zachraňuje u každého programu, takže samotný počet nic neříká.
- z záchrany přes programy vlny: bez `any` nejvýš 1,74 (vlna 1, `placeset.driven+below+opposite+bench2+sign`) a 1,55 (vlna 2); z ≈ 4 až 5 mají jen rodiny `any` (nafouklá čísla, kandidáta nedávají).
- C (latinské bity na písmeno) se druhým stupněm zhorší u 129 ze 133 a 127 ze 129 programů (medián −0,10): zachráněná slova jsou méně latinská než přesně přečtená. Čitelný text by C držel.
- Úpravy: skoro všechny `+x` (jednotka na stránce, kterou program nenapsal; 9 472 a 9 211), pak záměny (3 277, 3 259), vypadlé jen 89 a 18. Nejčastější `+ch`, `+m`, `+q`, `+t`, `+sh`, `+k`: slova na `q-` tolerance „čte“ tak, že `q` vezme za vloženou jednotku.
- Latinka zůstává nesmysl: 1. vlny 1 `place.driven+below+opposite+bench2+sign` „eba ESTI … biti odati cet A ctrbea“, 1. vlny 2 „pat TISI … uisi consi des I cuidon“, kandidát `q4+thread4+sign` „dar … AMARETU … latu ametu set U slaset“ (velkými písmeny zachráněná slova).

**Cena.** Druhý stupeň ~0,3 s na program (vlny 1 a 2: 262 programů 3,6 jádro-minuty, x86, včetně latinky). Praktický test 20 plantů 2,8 jádro-hodiny (kaskáda, druhý stupeň v tom zanedbatelný).

**Past opravená:** když plantu dojde text, `plant.write` a `ei_step.write` hodí `ValueError` (dřív `StopIteration`, která z workeru tiše ukončila `pool.imap`: běh skončil s kódem 0 a chybějícími řádky; `practical.py`, `reserve.py ei`). `practical.py` ho zapíše jako „no draw“ s důvodem, `reserve.py ei` taky.

**Meze:** planty jen nad programem brány na pevném kvadrantu (cesty, řezy, hodiny bez zkoušky s chybami); model chyb je náš (4 % slov, F 0,1), ne měření rukopisu; řez na jednu úpravu je po čtení (slovo, jehož nejlepší tolerantní cesta je o dvě úpravy vedle, se nečte znovu jen s jednou), může jen ubrat; V druhého stupně je cesta neomezené tolerance (sloučené čtení vlastní cestu nemá); na vlnách jen ~130 programů na vlnu, ne celý prostor (cena by to nebránila).

**Soubory:** `practical_run.txt`, `practical_rows.jsonl`, `retolerant_w1w2_run.txt`, skript `scripts/bruteforcers/short_programs/retolerant.py`, jádro `tolerance.py`.

**Výsledek:** druhý stupeň přečte příznivý plant s chybami písaře čitelně na obrazovce v 5 z 5 (přesně 0 z 5) a čisté planty nezmění (zkouška, platí); platný los s chybami nečte ani s pravým klíčem. Na vlnách 1 a 2 tolerance nic nezmění na čitelné: slov přibude (0,46 → 0,75), latinská míra klesne a latinka je nesmysl (slabé).
