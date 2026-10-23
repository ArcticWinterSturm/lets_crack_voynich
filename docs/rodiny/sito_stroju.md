# Síto strojů

## Myšlenka

Písař je člověk s kolem a pár operacemi na znak. Každý takový postup se dá zapsat jako **stroj** z malé gramatiky lidských operací: kde na kole písař písmeno najde (vstup), co s kusem udělá (0 až 2 pohyby nebo úpravy), co opíše (výstup), a kdy kolo otočí (pravidlo otočení). Síto nic neluští: vyřazuje stroje, které text s vlastnostmi rukopisu napsat nemůžou, ať je klíč jakýkoli. Co projde, zkouší hrubá síla. RemoteFox 22. 10.: nevybírat jednu hypotézu, otestovat všechny jako rodinu; každá ruka mohla mít jiné nastavení i algoritmus.

## Jak

- **Gramatika** (`scripts/sieve_grammar.py`): vstup 12 × 0 až 2 z pohybů 8 a úprav 43 × výstup 12, pravidlo otočení 7 × krok 0 až 16. V poolu (`scripts/sieve_pool.py`, `scripts/sieve_axes.py`) se jádro (program × pravidlo otočení × pravidlo buňky × automat čtvrtin) kříží s osami písaře: kam jdou cizí kusy, co dělá stav na cizím kusu, `q` (žádné, předpona, `y` → `qo`), značka nastavení (první znak řádku, první nebo poslední znak slova; stavová nebo pseudonáhodná), chyby 4 % napůl špatný kus a chyba opisu.
- **Cíle** (`scripts/sieve_targets.py`): podmínky M1 až M28 změřené na rukopisu v hrubé abecedě, kterou sdílí rukopis i text stroje (lavice `e` + X + `e` jeden symbol, alternativy kanonu splynou), po rukách, svazcích a půlkách, s tolerancí. Katalog podmínek je ve skillu teorie.
- **Patro 1** bez klíče: stroj umí psát, kusy přes prázdné oblouky, délka kusů.
- **Čtení zpět**: čtenář s kolem, klíčem a nastavením musí text rozsekat jednoznačně (víc čtení na 2 jednotky dopředu nad 0,10 ve všech 3 klíčích = stroj padá). Neověřená podmínka (I158), proto v poolu buď **řez** (patra 2+3 jen pro jádra, která zpět čtou), **doplněk** (jen pro ta, která řez vyhodil), nebo jen **značka**.
- **Patra 2+3**: podmínky na textu, který stroj s náhodným klíčem a jazykem vygeneruje, F (podíl cizích kusů) jako osa mřížky; patro 3 podmínky závislé na klíči. Soudí se po rukách 1, 2, 3; ruce 4 a 5 nemají cíle.

## Kontrola

23 zasazených strojů z gramatiky (včetně příkladů RemoteFoxe) přes všechny hodnoty nových os; podmínka zůstane, když ji každý projde aspoň v 95 % losů. V poolu (9 jazyků v losu): patro 1 projdou všechny, patra 2+3 drží **13 podmínek** (M2 M3y M4 M6 M7 M8 M9e M9a M11 M13 M15 M27h M27x), M1 sám 95 %, ze společné sady vypadl; čtení zpět 22 z 23; zkomolený text padá ([výpis](../../data/sieve_pool_check_run.txt)). Vazba slovo → slovo na vnitřku slova (M28) kontrolou prošla (23 z 23 ve 100 % tahů, [výpis](../../data/word_link_sieve_run.txt)) a jde do příští kontroly; M28c neprošla, M28w nic navíc.

## Co vyšlo

- **Patra 1 až 3 lokálně** ([I152](../EXPERIMENTY.md#sito-stroju-patra-1-az-3-i152)): patra 1 a 2 propustí 340 z 1 576 strojů (21,6 %), patro 2 řeže skoro jen přes šev (M1); patro 3 vyřadí 150 ze 150, gramatika nedosáhne podílu `q` na začátku slova ani hapaxů rukopisu. To je zjištění o mechanismu (písař dělá něco, co gramatika neumí), ne o programech.
- **Čtení zpět** ([I158](../EXPERIMENTY.md#cteni-zpet-jako-podminka-sita-i158)): vyřízne 13 z 15 přeživších pater 1 až 3.
- **Značka nastavení** ([I165](../EXPERIMENTY.md#znacka-nastaveni-pilot-i165)): bez značky projde patry 1 až 3 15 z 200 strojů, s některou značkou 31 (18 nových, nejvíc se značkou na začátku řádku); na pěti stránkách žádná poloha není pseudonáhodná značka.
- **Automat čtvrtin** ([I166](../EXPERIMENTY.md#automat-ctvrtin-i166)) sám na pěti stránkách nic neukázal, zůstává osou.
- **Pilot `l2` v poolu** ([I168](../EXPERIMENTY.md#sito-stroju-v-poolu-kontrola-a-pilot-l2-i168), [výpis](../../data/sieve_pool_pilot_l2_run.txt)), 240 jader: patro 1 −14,6 %; čtení zpět by vyřízlo 91,2 % zbytku; patra 2+3 vyřadí po rukách 95,1 / 99,5 / 97,1 % (ruka 2 hlavně M11). Bez řezu 139,7 jádro-s na jádro, `l2` ~50 dní poolu, pro nějakou ruku zbude 5,83 %; se čtením zpět jako řezem 11,0 jádro-s, ~4 dny, 1,67 %. Indikátor jako řidič otočení nepřežil v žádném jádře.

## Co z toho plyne pro stroj

Šev (M1) a podíl `q` a hapaxů jsou nejtvrdší síto: gramatika jednoduchých operací text s nimi skoro nenapíše. Kdo projde, projde většinou jen pro jednu ruku; ruka 2 padá skoro celá na M11.

## Meze

- Dolní mez: na jádro 4 ze 672 nastavení písaře.
- Čtení zpět je neověřené (ze 23 zasazených strojů lokálně prošel 1, I158), proto řez s doplňkem.
- Podmínky jsou nutné, ne postačující; síto nic nečte.

## Rodiny úloh

| rodina | jméno úlohy | co dělá |
|---|---|---|
| `sieve_pool_cut` | `sieve_pool_l2_cut_*` | `l2` s řezem čtením zpět, 17 323 úloh po 108 jádrech (~4 dny) |
| `sieve_pool_compl` | `sieve_pool_l2_compl_*` | jádra, která řez vyhodil, 143 912 úloh po 13 jádrech (~47 dní, běží až za řezem) |
| `sieve_pool` | `sieve_pool_*` | kontrola a pilot |

Řez + doplněk = síto bez řezu, žádné jádro dvakrát; po doběhu z `data/`: `sieve_pool.py summary` sloučí obojí po jádrech.

## Soubory a kódy

- Scripty: `scripts/sieve_grammar.py`, `scripts/sieve_targets.py`, `scripts/sieve_readback.py`, `scripts/sieve_pool.py`, `scripts/sieve_axes.py`, `scripts/sieve_data.py` (data úloh v `scripts/*.json` přes `lamac.bundle_file`).
- Výpisy: `data/sieve_pilot_run.txt`, `data/sieve_check3_run.txt`, `data/sieve_pilot3_run.txt`, `data/sieve_readback_pilot_run.txt`, `data/sieve_pilot_marker_run.txt`, `data/sieve_pool_check_run.txt`, `data/sieve_pool_pilot_l2_run.txt`, `data/sieve_pool_pilot_l2_m1_run.txt`.
- FAKTA I152, I158, I165, I166, I168.

Stav (23. 10.): **běží**; řez `l2` ve frontě za hrubou silou, za ním doplněk.
