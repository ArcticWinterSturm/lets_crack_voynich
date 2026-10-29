# Botanické identifikace herbálních stran (podklad pro crib attack)

Data: `data/plants/identifications.tsv` — 324 řádků (folio × kandidát), 124 folií.
Rešerše 2026-10-02. Folia podle Zandbergen–Landini.

## Zdroje

Použité (skutečně přečtené):

| zkratka v TSV | zdroj | jak získáno |
|---|---|---|
| ELV, Petersen, O'Neill, Holm, Manley | voynich.nu, stránky quirů (`q01`–`q17/index.html`, oddíl „Tentative identifications“) + `extra/herb_oldid.html` (Petersenův ruční přepis, sešity Ethel Voynich) | přímo |
| Zandbergen | jeho vlastní poznámky tamtéž (f2v, f6v, f9v, f21r, f27r, f35v, f43v) | přímo |
| Sherwood | edithsherwood.com `voynich_botanical_plants/plant_list.php` str. 1–14 + „Plant Names Decoded“ | jen přes web.archive.org (doména je dnes zaparkovaná) |
| Velinska, SteveD, DanaScott, O'Donovan, Novacna, Mazars&Wiart | Ellie Velinska, „Plant ID list“ (2013) — vlastní ID + převzatá s uvedením autora | web.archive.org, snapshot 2014 (blog zrušen) |
| Tucker&Talbert | HerbalGram 100 (2013), „A Preliminary Analysis of the Botany…“ | web.archive.org |
| Bax | „A proposed partial decoding of the Voynich script“ (2014), PDF | web.archive.org (originál 403) |
| voynich.ninja, JKP | vlákno „Most certain plant ID's?“ (Koen G, 2018, tid 2608), první strana | web.archive.org (fórum živě 503) |
| — | N. Pelling, ciphermysteries.com 2014-02-21 (kritika Baxe) | přímo |

Nepoužité / nedostupné:

- voynich.ninja živě (503, MySQL „too many connections“) — další strany vlákna 2608 a ostatní plant-ID vlákna nepřečteny; tučné zvýraznění „zvlášť velké shody“ se v archivní kopii ztratilo.
- Tucker & Janick 2016 (*Horticultural Reviews*), Janick & Tucker 2018, *Flora of the Voynich Codex* 2019 — placené, nečteno. V TSV je jen 2013 (cca 30 herbálních folií z pozdějších ~60–166 fytomorfů).
- Voynich wiki tabulky, blog J. K. Petersen (voynichportal.com) — nezkoušeno; JKP jen přes citace ve vláknu.
- Sherwoodové pozdější přílohy s anagramy (per-folio tabulka italských jmen) — přečten jen úvodní text, ne příloha.

## Jak se počítá `agreement`

Počet **nezávislých navrhovatelů** téhož rodu pro dané folio. Pravidla, která výsledek zpřísňují:

- `ELV+Petersen` = jedna jednotka (Zandbergen: z křížových odkazů je jasné, že své seznamy konzultovali). O'Neill a Holm jsou samostatní botanici → samostatné jednotky.
- Kdo identifikaci jen přebírá s uvedením autora, je v `sources` jako `X(agrees)` a **nepočítá se** (Velinska „id by …“, Bax všude kromě f16r/f27r/f31r, Sherwood u f1v a f9v, JKP uvnitř ninja seznamu).
- `voynich.ninja` = jedna jednotka (konsenzuální seznam fóra; byl ale kontrolován proti Zandbergenově tabulce starých ID, takže není plně nezávislý na ELV/Petersen).
- high = 3+, medium = 2, low = 1.

Počty: **folia** podle nejlepšího kandidáta — high 13, medium 24, low 87. **Řádky** — high 13, medium 32, low 279.

## High a medium

| folio | rostlina | n | kdo |
|---|---|---|---|
| f9v | Viola tricolor | 6 | ELV+Petersen, O'Neill, Dana Scott, Zandbergen, ninja, T&T (jako V. bicolor) |
| f2r | Centaurea | 5 | O'Neill (cyanus), Holm, ELV, Sherwood, ninja |
| f2v | Nymphoides | 4 | ELV (Villarsia/Limnanthemum), Sherwood, T&T, Zandbergen |
| f17v | Dioscorea (Tamus) communis | 4 | ELV+Petersen, Sherwood, T&T (D. composita), ninja |
| f21r | Polygonum aviculare | 4 | Petersen, Zandbergen, ninja, Velinska |
| f6v | Ricinus communis | 3 | ELV+Petersen, Zandbergen, ninja |
| f16r | Cannabis sativa | 3 | Petersen, Sherwood, ninja |
| f18r | Calendula officinalis | 3 | ELV+Petersen, O'Neill, ninja |
| f24r | Silene | 3 | ELV+Petersen (lychnis/behen album), T&T, Steve D |
| f35v | Quercus + popínavka (Hedera) | 3 | ELV+Petersen (uva quercina), Zandbergen, ninja |
| f87v | Primula (levá rostlina) | 3 | Petersen, Sherwood, JKP |
| f94r | Botrychium lunaria | 3 | Petersen, Sherwood, Dana Scott |
| f96v | Chenopodium bonus-henricus | 3 | Petersen, Dana Scott, O'Donovan |
| f1v | Atropa belladonna | 2 | ELV+Petersen, ninja |
| f2v | Nymphaea | 2 | ninja, Petersen (Egyptian lotus) |
| f4v | Clematis | 2 | O'Donovan, Steve D |
| f5r | Paris quadrifolia | 2 | ELV+Petersen, ninja |
| f13r | Petasites / Tussilago | 2 | ELV+Petersen, T&T |
| f14v | Stachys (betonica) | 2 | Sherwood, Steve D |
| f15v | Paris quadrifolia | 2 | Petersen, Sherwood |
| f15v | Spigelia anthelmia | 2 | Novačna, JKP (americká rostlina) |
| f16v | Eryngium | 2 | ELV, T&T |
| f18r | Aster alpinus | 2 | Sherwood, ninja |
| f21r | Herniaria | 2 | ELV, ninja |
| f23r | Veronica | 2 | ELV+Petersen, ninja |
| f25r | Urtica | 2 | ELV+Petersen, T&T |
| f25r | Mentha | 2 | Petersen, O'Neill |
| f25v | Plantago | 2 | ELV+Petersen, ninja |
| f27r | Asarum europaeum (menší rostlina) | 2 | Petersen, Zandbergen |
| f32r | Mentha | 2 | ELV+Petersen, O'Neill |
| f32r | Prunella vulgaris | 2 | Petersen, ninja |
| f32v | Campanula | 2 | Petersen, Sherwood |
| f33r | Silene | 2 | Sherwood, Velinska |
| f36r | Geranium | 2 | ELV, Steve D |
| f42r | Arum | 2 | Petersen, Steve D |
| f42v | Aquilegia vulgaris | 2 | ELV, Sherwood |
| f43v | Dipsacus fullonum (pravá rostlina) | 2 | ninja, Velinska |
| f47v | Doronicum pardalianches | 2 | Petersen, Holm |
| f53v | Hieracium | 2 | Petersen, Sherwood |
| f54r | Cirsium / Carduus | 2 | ELV+Petersen, Sherwood |
| f65v | Matricaria (heřmánek) | 2 | ELV+Petersen, ninja — JKP výslovně odmítá, chce Tragopogon |
| f87v | Bellis perennis | 2 | Velinska, JKP |
| f90r1 | Papaver somniferum | 2 | ELV+Petersen, Holm |
| f93r | Helianthus annuus | 2 | O'Neill, T&T — obecně nepřijímáno |
| f96v | Dioscorea | 2 | Sherwood, T&T |

Podle vlákna voynich.ninja (souhrn z vyhledávače, stranu 8 jsem neotevřel) je průnik všech seznamů jen trojice **f2v leknín / f6v Ricinus / f9v Viola**.

## Výhrady

- Většina identifikací je sporná. Zandbergen sám označuje za „realistické“ jen f6v, f9v, f21r; zbytek uvádí jako „tentative“.
- Sherwood = názor jedné osoby (s dcerou), 125 identifikací, předem omezeno na Starý svět. Několik jich koliduje s jinak nejsilnějšími shodami: f6v dává Eryngium a Ricinus přesouvá na f9r.
- Sherwood, Velinska, Tucker & Talbert a Sherwood/Velinska u foldoutů uvádějí jen „90r“, „90v“, „95r“, „95v“, „94v left/middle/right“, „89v“ bez panelu. Tyto řádky jsem **vynechal** (Sherwood 90r/90v/94v/95r/95v/89v; T&T 90v Caulanthus, 95r Actaea; Velinska 90v, 95r, 95v). Actaea: voynich.nu ji má u f95v2, Velinska i T&T píší „95r“ — panel neověřen.
- T&T (Nový svět, Nahuatl) je v rozporu s radiokarbonem pergamenu 1404–1438; Nahuatl čtení odmítl M. Pharao Hansen. Jejich řádky mají prázdná jména (středověké evropské jméno neexistuje). Kde se shodují na rodu se starosvětskými návrhy (Viola, Nymphoides, Dioscorea, Silene, Urtica, Eryngium, Petasites), počítám je jako shodu na rodu.
- ELV/Petersen: přepis z rukopisných poznámek, řada jmen je zkomolená („crassulatea“, „osmodei“, „hyrciacum aratum“, „belledactrum“); do TSV šlo jen to, kde je rod zřejmý. Položky s dvojím otazníkem vynechány.
- Některá folia mají dvě rostliny (f27r, f43v, f87v) — první slovo strany pak může patřit kterékoli.

![Stránka f27r se dvěma rostlinami a dvěma bloky textu](../../data/scans/f27r.jpg)
- Sloupce `names_*`: jména jsem doplnil z vlastní znalosti lékárnické tradice (Circa instans / Alphita / Dioscorides / Ibn al-Bayṭār apod.), **ne z přečtených edic** — neověřeno proti pramenům. 241 řádků má jména, 83 je prázdných (novosvětské, exotické nebo ve středověké farmacii neznámé druhy). Jména jsou na úrovni rodu/drogy, ne druhu.

## Dřívější pokusy číst první slovo strany jako jméno rostliny

**Leonell Strong (40. léta)** — podle Pellinga první, kdo to předpokládal (anglický plaintext, polyalfabetická substituce).

**Bax 2014** — postup: identifikace rostliny (převážně Sherwood/Velinska) → hledání jména v mnoha jazycích → hodnoty znaků. Čtení:

| folio | slovo (EVA dle kritiků) | Baxovo čtení | význam |
|---|---|---|---|
| f2r | kydainy (1. odst.), kydain + další slovo (2. odst.) | KNT/ə/IRN; KNT/ə/IR CH/ə/UR | centaurea; „Kentaur Chirón“ |
| f3v | 1. slovo | KA/ə/UR | „kaur“ = čemeřice (Kašmír/Paňdžáb) |
| f29v | 1. a 2. slovo | KA/ə/UR CHAR | Nigella sativa, „černé semeno“ |
| f31r | 1. slovo | KOOTON | bavlna (sám přiznává, že kresba bavlně neodpovídá) |
| f27r | 1. slovo | K-S-A-R | „kesar“ = crocus/colchicum (spekulativní) |
| f41v | marginální slovo (keerodal) | KOORATU? | koriandr |
| f15v/f16r | (p)oror, (t)oror | ARAR | jalovec (arab./hebr. ʿarʿar) — rostlina na f16r |
| f68r | doary / doaro | TAURN | Taurus (u Plejád) |

Baxovy hodnoty (Appendix 1, EVA → zvuk): k=/k/, y=/n/, d=/t,d/, r=/r/, m=/r/ (koncové), n=/r/ (v `in`=/ir/, `iin`=/ur/), sh=/kh, x, tʃ/, s=/s/, o=/a/, a=/ə, u, wa/, e=/o/, ee=dlouhé /o/. Abjad — část samohlásek se nepíše. Jazyk neurčen („spíš Blízký východ / Kavkaz / Asie“). Glyfy jsou v PDF jako obrázky; EVA přiřazení beru z jeho řádku „EVA transcription“.

**Kritika (Pelling 2014):**

- První glyf herbálních [stran A](../../RUKOPIS.md#dve-podoby-textu-a-a-b) je skoro vždy gallows: EVA p 53×, t 24×, k 21×, f 10×. Při prosté substituci by téměř každé jméno rostliny začínalo jedním ze čtyř písmen (Tiltmanův argument, ~50 let starý). Bax to obchází tím, že všechny gallows čte jako K/C → skoro všechna jeho jména začínají na C/K.
- „kydain“ obsahuje všudypřítomné „dain“/„aiin“ — běžný sufixový vzor, ne část jména.
- „keerodal“ je nejspíš písařská chyba za „karodal“ („eer“ je extrémně vzácné).
- První slova nejsou unikátní pro stranu (komentář tamtéž: „podaiir“ je první slovo f55r a zároveň začátek 3. odstavce f49r).
- Devět slov na 200+ stran při volném jazyce a abjadu = neomezená volnost fitování.

**Sherwood („Plant Names Decoded“)** — opačný závěr: první slovo jméno **není**; italské jméno (Florio 1611) je jako **anagram** kdekoli v textu strany, vlastní abeceda „AVA“ (glyfy = latinská písmena, která připomínají; EVA 8/„9“ = b/a; gallows = p, l, tl). Příklady: f4r „ccamus“ → sumac (2. řádek), f65r apio, f9v viola. Uvádí 111–112 „dekódovaných“ jmen; metoda s anagramy a volným pravopisem je nefalzifikovatelná.

**Tucker & Talbert** — čtou štítky u farmaceutických stran jako Nahuatl, ne první slova herbálních stran.

## Důsledek pro test

Rozdělení prvního glyfu (p/t/k/f ≈ 108 stran Herbal A) je samo o sobě silný argument proti „[první slovo = jméno](../archiv/EXPERIMENTY_do_2026-10-29.md#je-prvni-slovo-stranky-herbare-jmeno-rostliny) pod prostou substitucí“; test by měl počítat s variantou „gallows je ozdobná/strukturní iniciála a jméno začíná až za ní“ a s tím, že pevných kotev je reálně 3–13, ne 124.
