# Síto strojů

## Myšlenka

Písař je člověk s kolem a pár operacemi na znak. Každý takový postup se dá zapsat jako **stroj** z malé gramatiky lidských operací: kde na kole písař písmeno najde (vstup), co s kusem udělá (0 až 2 pohyby nebo úpravy), co opíše (výstup), a kdy kolo otočí (pravidlo otočení). Síto nic neluští: vyřazuje stroje, které text s vlastnostmi rukopisu napsat nemůžou, ať je klíč jakýkoli. Co projde, zkouší hrubá síla. RemoteFox 22. 10.: nevybírat jednu hypotézu, otestovat všechny jako rodinu; každá ruka mohla mít jiné nastavení i algoritmus.

## Jak

- **Gramatika** (`scripts/sieve_grammar.py`): vstup 12 × 0 až 2 z pohybů 8 a úprav 43 × výstup 12, pravidlo otočení 7 × krok 0 až 16. V poolu (`scripts/sieve_pool.py`, `scripts/sieve_axes.py`) se jádro (program × pravidlo otočení × pravidlo buňky × automat čtvrtin) kříží s osami písaře: kam jdou cizí kusy, co dělá stav na cizím kusu, `q` (žádné, předpona, `y` → `qo`), značka nastavení (první znak řádku, první nebo poslední znak slova; stavová nebo pseudonáhodná), chyby 4 % napůl špatný kus a chyba opisu. Prostor `l2x` má 181 pravidel otočení, mezi nimi autoklíč (návrat na otočení řádku u každého slova), první jednotku předchozího šifrového slova a vynechání na každé hranici slova (±1, ±k); plné periodické vynechání jen jako pilot (RemoteFox 23. 10.).
- **Cíle** (`scripts/sieve_targets.py`): podmínky M1 až M28 změřené na rukopisu v hrubé abecedě, kterou sdílí rukopis i text stroje (lavice `e` + X + `e` jeden symbol, alternativy kanonu splynou), po rukách, svazcích a půlkách, s tolerancí. Holá lavice (ZL `ch`) se čte po slově jako `ee` i jako `e` a pásmo je obal obou ([I173](../EXPERIMENTY.md#hola-lavice-zl-ch-jako-ee-nebo-e-i173)); strana stroje zůstává kanonická. Katalog podmínek je ve skillu teorie.
- **Patro 1** bez klíče: stroj umí psát, kusy přes prázdné oblouky, délka kusů.
- **Čtení zpět**: čtenář s kolem, klíčem a nastavením musí text rozsekat zpátky na **písmena**. Měření 2 bralo čtenáře bez jazyka (jednoznačný řez, amb2 ≤ 0,1; měření 1 porovnávalo buňky, I180); **měření 3** bere čtenáře s trigramem jazyka (lmcer ≤ 0,10, hodnota v záznamu), protože víceznačnost je kola a jazyk ji rozhodne ([I186](../EXPERIMENTY.md#audit-cteni-zpet-sita-i186)). Neověřená podmínka (I158), proto v poolu buď **řez** (patra 2+3 jen pro jádra, která zpět čtou), **doplněk** (jen pro ta, která řez vyhodil), nebo jen **značka**.
- **Osy měření 3**: klíč náhodný / navržený; otevřená abeceda fold (19 písmen) / merge / drop zmenšená na počet buněk vstupu ([I185](../EXPERIMENTY.md#osa-abecedy-sita-i185)); výstup vztažený k jednotce, kterou se vstoupilo (RemoteFox 24. 10.: „napiš od `aiin` dál“; prostor `l2u` na prstenci vstupu, `l2uo` na jiném prstenci).
- **Výplně** (cizí kusy): kus, který kolo za daného otočení a čtvrtiny napíše pro náhodné písmeno, nulové slovo má tolik kusů, kolik písmen mělo slovo před ním; pravidlo švu volí jen první symbol. Měření 1 bralo skutečná slova rukou 2+3 (I180).
- **Patra 2+3**: podmínky na textu, který stroj s náhodným klíčem a jazykem vygeneruje, F (podíl cizích kusů) jako osa mřížky; patro 3 podmínky závislé na klíči. Soudí se po rukách 1, 2, 3; ruce 4 a 5 nemají cíle. **M11 u ruky 2 jen značí, neřeže** (RemoteFox 23. 10., [I175](../EXPERIMENTY.md#sito-m11-u-ruky-2-jen-znacka-i175)).
- **Rychlost** ([I177](../EXPERIMENTY.md#sito-zrychlene-verdikty-bit-po-bitu-i177)), verdikty bit po bitu stejné: jádra slepá k řidiči otočení (28,4 % jader) jednou za třídu (prostor `l2xd`), patra 2+3 jen do první padlé podmínky (losy přeskočených podmínek se spálí), dvojčata programů (42 ze 192) berou záznam dvojčete, nejdražší části v C (`scripts/native_sieve.py`, x86_64 i aarch64).

## Kontrola

Měření 2 ([I181](../EXPERIMENTY.md#kontrola-sita-mereni-2-i181), [výpis](../../data/sieve_pool_check_run.txt)): 29 zasazených strojů z gramatiky (včetně příkladů RemoteFoxe) přes všechny hodnoty os, 11 z nich na novém čitelném programu (méně buněk než 19 písmen), 9 ztrátových (automat posouvá výstup) jen pro patra 2+3; 9 jazyků v losu, lavice čtená `ee` i `e`. Podmínka zůstane, když ji každý plant projde aspoň v 95 % losů: drží **16 podmínek** (M1 M2 M4 M6 M7 M8 M9e M9a M11 M13 M15 M16 M21 M27h M27x M28; proti měření 1 navíc M1, M16, M21, bez M3a, M3y, M14b). Čtení zpět × patra 2+3 ≥ 95 % u každého čitelného plantu; rozházený stroj padá; nová osa projde jen tehdy, když její dvojče bez osy padne (autoklíč, první jednotka předchozího slova, vynechání ±1 a ±k: padá ve 100 %); plant ruky 2 projde bez M11 aspoň tak často jako s ní.

Měření 3 ([I187](../EXPERIMENTY.md#kontrola-sita-mereni-3-i187), [výpis](../../data/sieve_pool_check_m3_run.txt), [osa `l2u`](../../data/sieve_pool_check_m3u_run.txt)): 88 variant 29 plantů přes klíč a abecedu, čtení zpět čtenářem s jazykem ve 100 % losů, s chybným klíčem padá ve 100 %; drží **15 podmínek** (bez M2); fold s náhodným klíčem = text měření 2 bit po bitu. Osa `l2u`: 40 variant 16 plantů, čtení zpět 100 %, čtenář bez osy padá ve 100 %, patra 2+3 ≥ 95 %.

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
- **Měření 2, řez `l2xd` (fold): dojel**, 2 595 z 2 595 úloh (3 892 224 jader); přeživší ruka 1 263, ruka 2 891 (jen s M11 jako značkou), ruka 3 9.
- **Ověření přeživších luštěním: žádné jádro nečte svou ruku.** Verze 1 ([I183](../EXPERIMENTY.md#overeni-prezivsich-sita-lustenim-verze-1-i183)) nechala většinu neověřitelnou; verze 2 (délka popisu na jednotku, [I184](../EXPERIMENTY.md#overeni-prezivsich-sita-lustenim-verze-2-i184)) s prošlou kontrolou: nečte 154 / 512 / 5, neověřitelné 109 / 379 / 4, 0 z 597 skupin má popis pod vlastním trigramem textu.
- **Osa abecedy** ([I185](../EXPERIMENTY.md#osa-abecedy-sita-i185)): 8 z 12 vstupů má méně buněk než 19 písmen; ztrátové planty pod merge a drop čtou zpět ve 100 %. Merge měření 2 nedojel celý (pokryje ho měření 3), drop měření 2 skoro hotový (2 242 z 2 248 úloh).
- **Audit čtení zpět** ([I186](../EXPERIMENTY.md#audit-cteni-zpet-sita-i186)): čtenář s trigramem přečte 30,6 % jader, která řez vyřízl (navržený klíč 34,6 %); vstupy z řady sedmnácti 12 až 19 ze 40, ze znaků 1 až 4 ze 40.
- **Měření 4: kontrola neprošla** ([I205](../EXPERIMENTY.md#sito-mereni-4-osa-f-do-rezimu-rukopisu-i205)). Cizí kusy až do 0,89 (mřížka 0,14 / 0,32 / 0,5 / 0,7 / 0,82 / 0,89), pásma z RemoteFoxova čtení, planty ve tvaru rukopisu, nově negativní kontrola. Proti rukopisu negativní stroje (rozházený, slepý, substituce, šum) padají u všech tří rukou, ale v rámci zasazených strojů projde rozházený 9 z 23, substituce 8 z 23 a cizí planty se stejným písařem 43,5 %: 13 podmínek bylo vybraných jen podle toho, jestli je projdou zasazené stroje téhož modelu písaře, a vypadly právě ty, které rozlišují (M21, M27x, M28, M11, M22). Síto tak pozná písaře, ne mechanismus. Lék: vybírat podmínky i podle toho, co mají vyřadit. Měření 4 se nepouští.
- **Měření 3, osa `l2u`: dojíždí.** Průběžně (25. 10. ráno): 1 496 z 4 666 úloh `l2u3`, 397 358 jader, přežije pro aspoň jednu ruku 2 499 = 0,63 % (ruka 1 997, ruka 2 1 610, ruka 3 62). Stav běhu, ne verdikt; bez souhrnu a ověření nic neplyne. Dojíždí s abecedou merge; souhrn vypoví o jednotce vstupu a výplních, ne o kole (ve variantě s výstupem od vstupní jednotky je to substituce slepá k pravidlu, audit 25. 10.). Měření 3 nad `l2xd` (`l2xd3*`), zbytek `l2u` a `l2uo` a doplněk měření 2 se nepouštějí: měření 2 a 3 braly cizí kusy jen do 0,5, rukopis jich má 82 až 89 % (I140), takže o kole nevypovídají (I199).

## Co z toho plyne pro stroj

Šev (M1) a podíl `q` a hapaxů jsou nejtvrdší síto: gramatika jednoduchých operací text s nimi skoro nenapíše. Kdo projde, projde většinou jen pro jednu ruku. Ruka 2 má častá slova shluknutá víc než ostatní ruce (M11), proto ji M11 jen značí. **Výhrada:** „ne“ pro vstupy z řady sedmnácti a ze znaků (I180, I181) platí jen pro čtenáře bez jazyka; čtenář s jazykem tytéž planty čte zpět (I187), proto je měření 3 přeměří. **Druhá výhrada (26. 10.):** měření 2 a 3 braly cizí kusy jen do 0,5, rukopis jich má 82 až 89 %; „nečte“ u přeživších měření 2 (I184) je proto nerozhodnuto. Měření 4 s cizími kusy do 0,89 kontrolou neprošlo, protože podmínky byly vybrané jen podle zasazených strojů téhož písaře (I205).

## Meze

- Dolní mez: na jádro 4 ze 672 nastavení písaře.
- Čtení zpět je neověřené (ze 23 zasazených strojů lokálně prošel 1, I158), proto řez s doplňkem. Měření 2 ho měří bez jazyka a s abecedou 19 písmen: jeho „nečte zpět“ u řady sedmnácti a znaků je předpoklad agenta, ne rukopis (I186).
- Podmínky jsou nutné, ne postačující; síto nic nečte. Přeživší je kandidát pro luštění, ne nález.

## Rodiny úloh

| rodina | jméno úlohy | co dělá |
|---|---|---|
| `sieve_pool_l2u3_cut`, `sieve_pool_l2u3merge_cut` | `sieve_pool_l2u3_cut_*`, `sieve_pool_l2u3merge_cut_*` | měření 3, výstup od vstupní jednotky na prstenci vstupu, abeceda fold a merge: 4 666 a 3 660 úloh |
| `sieve_pool_l2xd3_cut`, `_l2xd3des_cut`, `_l2xd3merge_cut`, `_l2xd3mergedes_cut`, `_l2xd3drop_cut`, `_l2xd3dropdes_cut` | `sieve_pool_l2xd3*_cut_*` | měření 3 nad `l2xd`: abeceda × klíč (navržený `des`) |
| `survdl`, `survdl_null` | `survdl_h*`, `survdl_null_h*` | ověření přeživších luštěním, verze 2 (I184) |
| `survread`, `survread_null` | `survread_h*`, `survread_null_h*` | ověření přeživších luštěním, verze 1 (I183) |
| `sieve_pool_l2xd2merge_cut`, `sieve_pool_l2xd2drop_cut` | `sieve_pool_l2xd2merge_cut_*`, `sieve_pool_l2xd2drop_cut_*` | měření 2 s abecedou merge a drop (merge nedojel, pokryje ho měření 3) |
| `sieve_pool_l2xd2_cut` | `sieve_pool_l2xd2_cut_*` | měření 2, prostor `l2xd`, řez čtením zpět: 2 595 úloh, dojel |
| `sieve_pool_l2xd2_compl` | `sieve_pool_l2xd2_compl_*` | měření 2, jádra, která řez vyhodil: 107 718 úloh (~21 dní; napřed vzorek) |
| `sieve_pool_l2xd_cut`, `_compl`; `sieve_pool_l2x_cut`, `_compl`; `sieve_pool_cut`, `_compl` | `sieve_pool_l2xd_*`, `sieve_pool_l2x_*`, `sieve_pool_l2_*` | měření 1 (vadné, I180), nahrazené měřením 2 |
| `sieve_pool` | `sieve_pool_*` | kontrola, pilot, pilot skipu |

Řez + doplněk = síto bez řezu, žádné jádro dvakrát; záznamy nesou verzi měření a měření se nemíchají. Po doběhu z `data/`: `sieve_pool.py summary` sloučí obojí po jádrech; měření 3 `summary --measure 3 [--space l2u] [--alphabet merge] [--key designed]` → `sieve_pool_survivors_m3*.txt`.

## Soubory a kódy

- Scripty: `scripts/sieve_grammar.py`, `scripts/sieve_targets.py`, `scripts/sieve_readback.py`, `scripts/sieve_pool.py`, `scripts/sieve_axes.py`, `scripts/sieve_data.py` (data úloh v `scripts/*.json` přes `lamac.bundle_file`), `scripts/native_sieve.py` (jádro v C), `scripts/archive/sieve_profile.py`, `scripts/archive/sieve_two_phase.py`, `scripts/archive/analysis/sieve_fix_impact.py`, `scripts/archive/analysis/inverse_sieve.py`, `scripts/archive/analysis/hand2_survivor_read.py`, `scripts/archive/sieve_survivor_read.py`, `scripts/archive/analysis/sieve_alphabet.py`, `scripts/sieve_readback_audit.py`, `scripts/sieve_lmreader.py`.
- Výpisy: `data/sieve_pilot_run.txt`, `data/sieve_check3_run.txt`, `data/sieve_pilot3_run.txt`, `data/sieve_readback_pilot_run.txt`, `data/sieve_pilot_marker_run.txt`, `data/sieve_pool_check_run.txt`, `data/sieve_pool_pilot_l2_run.txt`, `data/sieve_pool_pilot_l2_m1_run.txt`, `data/sieve_pool_skip_pilot_run.txt`, `data/sieve_targets_bench_e_run.txt`, `data/sieve_profile_run.txt`, `data/sieve_profile_native_run.txt`, `data/sieve_two_phase_run.txt`, `data/sieve_fix_impact_run.txt`, `data/sieve_fix_impact_cost_run.txt`, `data/inverse_sieve_check_run.txt`, `data/inverse_sieve_manuscript_run.txt`, `data/hand2_survivor_read_run.txt`, `data/sieve_survivor_read_run.txt`, `data/sieve_survivor_read2_run.txt`, `data/sieve_survivor_read2_check_run.txt`, `data/sieve_alphabet_check_run.txt`, `data/sieve_readback_audit_measure_run.txt`, `data/sieve_pool_check_m3_run.txt`, `data/sieve_pool_check_m3u_run.txt`.
- FAKTA I152, I158, I165, I166, I168, I172, I173, I175 až I181, I183 až I187.

Stav (26. 10.): **zastaveno z výzkumného důvodu**, dojíždí jen `l2u3`. Měření 2 (fold) dojelo, „nečte“ jeho přeživších je nerozhodnuto (cizí kusy jen do 0,5); měření 4 v režimu rukopisu kontrolou neprošlo (I205). Další krok je výběr podmínek i podle toho, co mají vyřadit; starý lamač síta (`lamac_sito`) čte rukopis mimo kanon a do další práce nejde.
