# Síto strojů

## Myšlenka

Písař je člověk s kolem a pár operacemi na znak. Každý takový postup se dá zapsat jako **stroj** z malé gramatiky lidských operací: kde na kole písař písmeno najde (vstup), co s kusem udělá (0 až 2 pohyby nebo úpravy), co opíše (výstup), a kdy kolo otočí (pravidlo otočení). Síto nic neluští: vyřazuje stroje, které text s vlastnostmi rukopisu napsat nemůžou, ať je klíč jakýkoli. Co projde, zkouší hrubá síla. RemoteFox 22. 10.: nevybírat jednu hypotézu, otestovat všechny jako rodinu; každá ruka mohla mít jiné nastavení i algoritmus.

## Jak

- **Gramatika** (`scripts/sieve_grammar.py`): vstup 12 × 0 až 2 z pohybů 8 a úprav 43 × výstup 12, pravidlo otočení 7 × krok 0 až 16. V poolu (`scripts/sieve_pool.py`, `scripts/sieve_axes.py`) se jádro (program × pravidlo otočení × pravidlo buňky × automat čtvrtin) kříží s osami písaře: kam jdou cizí kusy, co dělá stav na cizím kusu, `q` (žádné, předpona, `y` → `qo`), značka nastavení (první znak řádku, první nebo poslední znak slova; stavová nebo pseudonáhodná), chyby 4 % napůl špatný kus a chyba opisu. Prostor `l2x` má 181 pravidel otočení, mezi nimi autoklíč (návrat na otočení řádku u každého slova), první jednotku předchozího šifrového slova a vynechání na každé hranici slova (±1, ±k); plné periodické vynechání jen jako pilot (RemoteFox 23. 10.).
- **Cíle** (`scripts/sieve_targets.py`): podmínky M1 až M28 změřené na rukopisu v hrubé abecedě, kterou sdílí rukopis i text stroje (lavice `e` + X + `e` jeden symbol, alternativy kanonu splynou), po rukách, svazcích a půlkách, s tolerancí. Holá lavice (ZL `ch`) se čte po slově jako `ee` i jako `e` a pásmo je obal obou ([I173](../EXPERIMENTY.md#hola-lavice-zl-ch-jako-ee-nebo-e-i173)); strana stroje zůstává kanonická. Katalog podmínek je ve skillu teorie.
- **Patro 1** bez klíče: stroj umí psát, kusy přes prázdné oblouky, délka kusů.
- **Čtení zpět**: čtenář s kolem, klíčem a nastavením musí text rozsekat jednoznačně na **písmena** (měření 2; měření 1 porovnávalo buňky, I180). Neověřená podmínka (I158), proto v poolu buď **řez** (patra 2+3 jen pro jádra, která zpět čtou), **doplněk** (jen pro ta, která řez vyhodil), nebo jen **značka**.
- **Výplně** (cizí kusy): kus, který kolo za daného otočení a čtvrtiny napíše pro náhodné písmeno, nulové slovo má tolik kusů, kolik písmen mělo slovo před ním; pravidlo švu volí jen první symbol. Měření 1 bralo skutečná slova rukou 2+3 (I180).
- **Patra 2+3**: podmínky na textu, který stroj s náhodným klíčem a jazykem vygeneruje, F (podíl cizích kusů) jako osa mřížky; patro 3 podmínky závislé na klíči. Soudí se po rukách 1, 2, 3; ruce 4 a 5 nemají cíle. **M11 u ruky 2 jen značí, neřeže** (RemoteFox 23. 10., [I175](../EXPERIMENTY.md#sito-m11-u-ruky-2-jen-znacka-i175)).
- **Rychlost** ([I177](../EXPERIMENTY.md#sito-zrychlene-verdikty-bit-po-bitu-i177)), verdikty bit po bitu stejné: jádra slepá k řidiči otočení (28,4 % jader) jednou za třídu (prostor `l2xd`), patra 2+3 jen do první padlé podmínky (losy přeskočených podmínek se spálí), dvojčata programů (42 ze 192) berou záznam dvojčete, nejdražší části v C (`scripts/native_sieve.py`, x86_64 i aarch64).

## Kontrola

Měření 2 ([I181](../EXPERIMENTY.md#kontrola-sita-mereni-2-i181), [výpis](../../data/sieve_pool_check_run.txt)): 29 zasazených strojů z gramatiky (včetně příkladů RemoteFoxe) přes všechny hodnoty os, 11 z nich na novém čitelném programu (méně buněk než 19 písmen), 9 ztrátových (automat posouvá výstup) jen pro patra 2+3; 9 jazyků v losu, lavice čtená `ee` i `e`. Podmínka zůstane, když ji každý plant projde aspoň v 95 % losů: drží **16 podmínek** (M1 M2 M4 M6 M7 M8 M9e M9a M11 M13 M15 M16 M21 M27h M27x M28; proti měření 1 navíc M1, M16, M21, bez M3a, M3y, M14b). Čtení zpět × patra 2+3 ≥ 95 % u každého čitelného plantu; rozházený stroj padá; nová osa projde jen tehdy, když její dvojče bez osy padne (autoklíč, první jednotka předchozího slova, vynechání ±1 a ±k: padá ve 100 %); plant ruky 2 projde bez M11 aspoň tak často jako s ní.

## Co vyšlo

- **Patra 1 až 3 lokálně** ([I152](../EXPERIMENTY.md#sito-stroju-patra-1-az-3-i152)): patra 1 a 2 propustí 340 z 1 576 strojů (21,6 %), patro 2 řeže skoro jen přes šev (M1); patro 3 vyřadí 150 ze 150, gramatika nedosáhne podílu `q` na začátku slova ani hapaxů rukopisu. To je zjištění o mechanismu (písař dělá něco, co gramatika neumí), ne o programech.
- **Čtení zpět** ([I158](../EXPERIMENTY.md#cteni-zpet-jako-podminka-sita-i158)): vyřízne 13 z 15 přeživších pater 1 až 3.
- **Značka nastavení** ([I165](../EXPERIMENTY.md#znacka-nastaveni-pilot-i165)): bez značky projde patry 1 až 3 15 z 200 strojů, s některou značkou 31; na pěti stránkách žádná poloha není pseudonáhodná značka.
- **Automat čtvrtin** ([I166](../EXPERIMENTY.md#automat-ctvrtin-i166)) sám na pěti stránkách nic neukázal, zůstává osou.
- **Pilot `l2` v poolu** ([I168](../EXPERIMENTY.md#sito-stroju-v-poolu-kontrola-a-pilot-l2-i168)): cena a podíl řezu; čísla přeživších platí pro měření 1.
- **Periodický skip, pilot** ([I172](../EXPERIMENTY.md#periodicky-skip-rosetta-f66r-a-pilot-sita-i172)): 240 párů stroj se skipem proti dvojčeti bez něj; patra 2+3 se liší o 11,8 % víc než šum, ale jen ze 17 párů (šum 17,6 %): slabé.
- **Dvě vady měření 1** ([I180](../EXPERIMENTY.md#dve-vady-sita-a-mereni-2-i180)): čtení zpět na buňkách a výplně ze slov rukopisu přeživší nadsazovaly; jen oprava čtení zpět nechá z přeživších rukou 1 / 2 / 3 297 z 1 081, 732 z 1 638, 108 z 215. Šest přeživších ruky 2 (s M11 jako řezem) ruku 2 nečte, jejich čtení zpět 0,0 je slepé ke klíči ([I179](../EXPERIMENTY.md#prezivsi-l2xd-ruky-2-i179)).
- **Dvoufázové síto ne** ([I176](../EXPERIMENTY.md#dvoufazove-sito-i176)): vzorek textů napřed bezpečně ušetří ~2 %.
- **Inverzní síto bez klíče** ([I178](../EXPERIMENTY.md#inverzni-sito-bez-klice-i178)): text zpátky strojem bez klíče, skóre vazba slov; kontrola neprošla (pravý stroj první v 0 z 16), samotné pokrytí ho dá první v 10 z 16.
- **Měření 2 v poolu: běží.** Řez `l2xd` (~0,4 dne): k 24. 10. 07:28 hotovo 979 z 2 595 úloh, průběžně přežije ruka 1 80, ruka 2 200, ruka 3 2 jader, ruka 2 s M11 jako řezem 0. Stav běhu, ne verdikt; po doběhnutí souhrn a ověření každého přeživšího luštěním se zasazenou kontrolou.

## Co z toho plyne pro stroj

Šev (M1) a podíl `q` a hapaxů jsou nejtvrdší síto: gramatika jednoduchých operací text s nimi skoro nenapíše. Kdo projde, projde většinou jen pro jednu ruku. Ruka 2 má častá slova shluknutá víc než ostatní ruce (M11), proto ji M11 jen značí.

## Meze

- Dolní mez: na jádro 4 ze 672 nastavení písaře.
- Čtení zpět je neověřené (ze 23 zasazených strojů lokálně prošel 1, I158), proto řez s doplňkem.
- Podmínky jsou nutné, ne postačující; síto nic nečte. Přeživší je kandidát pro luštění, ne nález.

## Rodiny úloh

| rodina | jméno úlohy | co dělá |
|---|---|---|
| `sieve_pool_l2xd2_cut` | `sieve_pool_l2xd2_cut_*` | měření 2, prostor `l2xd`, řez čtením zpět: 2 595 úloh (~0,4 dne) |
| `sieve_pool_l2xd2_compl` | `sieve_pool_l2xd2_compl_*` | měření 2, jádra, která řez vyhodil: 107 718 úloh (~21 dní, za řezem; napřed vzorek) |
| `sieve_pool_l2xd_cut`, `_compl`; `sieve_pool_l2x_cut`, `_compl`; `sieve_pool_cut`, `_compl` | `sieve_pool_l2xd_*`, `sieve_pool_l2x_*`, `sieve_pool_l2_*` | měření 1 (vadné, I180), nahrazené měřením 2 |
| `sieve_pool` | `sieve_pool_*` | kontrola, pilot, pilot skipu |

Řez + doplněk = síto bez řezu, žádné jádro dvakrát; záznamy nesou verzi měření a měření se nemíchají. Po doběhu z `data/`: `sieve_pool.py summary` sloučí obojí po jádrech.

## Soubory a kódy

- Scripty: `scripts/sieve_grammar.py`, `scripts/sieve_targets.py`, `scripts/sieve_readback.py`, `scripts/sieve_pool.py`, `scripts/sieve_axes.py`, `scripts/sieve_data.py` (data úloh v `scripts/*.json` přes `lamac.bundle_file`), `scripts/native_sieve.py` (jádro v C), `scripts/sieve_profile.py`, `scripts/sieve_two_phase.py`, `scripts/sieve_fix_impact.py`, `scripts/inverse_sieve.py`, `scripts/hand2_survivor_read.py`.
- Výpisy: `data/sieve_pilot_run.txt`, `data/sieve_check3_run.txt`, `data/sieve_pilot3_run.txt`, `data/sieve_readback_pilot_run.txt`, `data/sieve_pilot_marker_run.txt`, `data/sieve_pool_check_run.txt`, `data/sieve_pool_pilot_l2_run.txt`, `data/sieve_pool_pilot_l2_m1_run.txt`, `data/sieve_pool_skip_pilot_run.txt`, `data/sieve_targets_bench_e_run.txt`, `data/sieve_profile_run.txt`, `data/sieve_profile_native_run.txt`, `data/sieve_two_phase_run.txt`, `data/sieve_fix_impact_run.txt`, `data/sieve_fix_impact_cost_run.txt`, `data/inverse_sieve_check_run.txt`, `data/inverse_sieve_manuscript_run.txt`, `data/hand2_survivor_read_run.txt`.
- FAKTA I152, I158, I165, I166, I168, I172, I173, I175 až I181.

Stav (24. 10.): **běží**; řez měření 2 dobíhá, doplněk za ním.
