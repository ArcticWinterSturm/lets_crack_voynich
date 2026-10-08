# Slova po stránkách

> !! **[Otevřít nástroj](reverse_index/index.html)**

Obrácený rejstřík rukopisu: pro každé slovo ukáže, na kterých stránkách stojí a v jaké roli. Napsal ho Indy 8. 10. 2026.

## Co ukazuje

Vlevo je seznam slov. Dá se v něm hledat podle části slova, řadit abecedně nebo podle počtu stránek a omezit na slova, která stojí aspoň jednou jistě. Šipky doleva a doprava jdou na předchozí a další slovo.

Vpravo je osm mřížek. Každá má jeden čtvereček na stránku, v pořadí knihy (227 stránek):

| mřížka | kdy je čtvereček obarvený |
|---|---|
| celá stránka | slovo stojí kdekoli na stránce |
| odstavec | v textu odstavce |
| popisek | v popisku u kresby |
| text po kruhu | v textu psaném dokola |
| text po paprsku | v textu psaném od středu |
| začátek řádku | jako první slovo řádku |
| konec řádku | jako poslední slovo řádku |
| začátek odstavce | jako první slovo řádku, kterým začíná odstavec |

Řádek je tu jeden lokus přepisu, ať je to řádek odstavce, popisek, nebo prstenec. Mřížky se překrývají: slovo na začátku odstavce je obarvené ve čtyřech.

| barva | co znamená |
|---|---|
| bílá | slovo na stránce není |
| zelená | stojí tam jistě |
| červená | jen možná |
| oranžová | jednou jistě a jednou možná |

Klik na čtvereček otevře sken stránky.

## Co je „jen možná“

Slova jsou z přepisu, jak je psán; nic se neřeže ani neslučuje. Nejisté je:

- **každé čtení slova s variantami:** `[o:a]` dá obě čtení, dvě taková místa v jednom slově všechny čtyři kombinace;
- **každé slovo v úseku s nejistou mezerou:** `or,y` dá `or`, `y` i `ory`.

Čtení s nečitelným znakem se vynechává. Vzácné znaky drží svůj kód (`@169;`).

Příklad z kola na f57v: přepis má na začátku prvního prstence `sal,y`, takže na té stránce jsou jen možná `sal`, `y` i `saly`. [Na kole čteme `saly`](../remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis); v nástroji má `saly` pět stránek, čtyři jistě a f57v možná.

## Čísla

227 stránek a 10 403 různých slov, z toho 7 392 stojí aspoň jednou jistě. Různých slov je víc než v textu, jak je psán, protože se počítají všechna možná čtení.

| mřížka | slov, která v ní něco mají |
|---|---|
| celá stránka | 10 403 |
| odstavec | 9 094 |
| popisek | 946 |
| text po kruhu | 1 365 |
| text po paprsku | 312 |
| začátek řádku | 3 030 |
| konec řádku | 3 181 |
| začátek odstavce | 654 |

Kontrola: s prvním čtením každé závorky, s čárkou čtenou jako mezera a se vzácným znakem jako `?` vyjdou slova slovo od slova stejně jako sloupec `written` v `data/corpus/tokens.tsv`. Když ne, skript spadne.

## Meze

- **Počet stránek u slova zahrnuje i „jen možná“.** `dairal` má v nástroji devět stránek, jistě stojí na pěti; na f58v, f106r, f108v a f111r vzniká jen spojením přes nejistou mezeru (`dair,al`; na f108v navíc s nejistým čtením, `da[ir:is],al`).
- **Sedm stránek nemá přiřazený sken** a jejich čtvereček se neotevře: f69v, f85r1, f85r2 a f86v3 až f86v6. Jsou to části rozkládacích listů.
- **Nástroj nezná naše čtení ani podoby textu:** žádné rozdělení slitých slov, žádné sloučení volných tvarů. Je to přepis.

**Soubory:** `scripts/reverse_index.py`, `data/reverse_index.json`, `tools/reverse_index/index.html`, `tools/reverse_index/data.js`
