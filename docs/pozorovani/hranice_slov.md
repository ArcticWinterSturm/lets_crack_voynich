# Hláskové spojování slov ve Voynichově rukopisu a jeho italská obdoba

*Writeup, 30. 9. 2026. Přepis: ZL3b (Zandbergen), EVA, sloučené volné varianty (t→k, f→p, sh→ch, cth→ckh, i-řady). Skripty v `scripts/`, čísla v `log.md`.*

## Shrnutí

Uvnitř řádku Voynichova rukopisu se **začátek slova mění podle posledního znaku předchozího slova**. Střídají se jen slova, jejichž jádro začíná určitou třídou znaků (hlavně gallows `k`); ta mají tři podoby — `k…`, `ok…`, `qok…` — a podobu určuje konec předchozího slova. Přes konec řádku pravidlo neplatí. [Samostatně stojící slova (popisky)](../archiv/EXPERIMENTY_do_2026-10-29.md#jaky-tvar-ma-slovo-o-samote-popisky) mají stálý výchozí tvar `ok…`. Chování odpovídá vkládání pomocné samohlásky na hranici slov v souvislé řeči. Ze 14 porovnaných dobových jazyků takové vkládání **podle souseda** zapisuje jen italština (toskánská *prostesi*: *in iscuola*, ale *la scuola*).

Jev sám (preference `y|qo` na hranici slov) je znám od Curriera (1976) a detailně ho popsali Smith & Ponzi (2019), kteří navrhli analogii s velšskou mutací. Nové je tady: měření **uvnitř téhož jádra**, kalibrace směru, test popisků, třídy jader a srovnání s dobovými jazyky.

## 1. Tabulka uvnitř téhož jádra

Vezmou se jádra (slovo bez předpony `qo-/o-`), která se v textu vyskytují ve více podobách, a sleduje se, jak slovo začíná podle posledního znaku předchozího slova (jen dvojice uvnitř řádku). Jádra na `k`, [jazyk B](../../RUKOPIS.md#dve-podoby-textu-a-a-b), slova dělená jen na jistých mezerách:

| předchozí slovo končí | `k…` | `ok…` | `qok…` | n |
|---|---|---|---|---|
| `-y` | 10 % | 30 % | **60 %** | 4005 |
| `-n` | 3 % | **74 %** | 22 % | 938 |
| `-r` | 9 % | **71 %** | 21 % | 568 |
| `-s` | 8 % | **64 %** | 28 % | 50 |
| `-l` | 31 % | 40 % | 29 % | 721 |
| `-o` | 36 % | 23 % | 41 % | 66 |

Jazyk A: po `-s` `ok` 86 %, po `-r` 67 %, po `-o` holé `k` 56 %, po `-y` bez výrazné preference.

Jádra na `ch` [se nestřídají vůbec](../archiv/EXPERIMENTY_do_2026-10-29.md#tri-podoby-jader-na-k-jadra-na-ch-bez-predpony) (99–100 % holé `ch…` po jakémkoli konci). Předponu dostávají jádra na `k` (B 83 %), `e`, `l`, `p`, `r`; jádra na `ch`, `d`, `s`, `a`, `y` skoro nikdy (1–12 %).

**Co to není:** 97 % výskytů s `qo-` má jádro, které se vyskytuje i bez něj (B) — `qo-` tedy není pevná součást slova. A mění se začátek slova, ne volba slova: totéž jádro nese různé předpony podle souseda (odpověď na otázku z voynich.ninja, thread 6034).

## 2. Směr a spouštěč

- **[Směr je dopředný](../archiv/EXPERIMENTY_do_2026-10-29.md#ktery-smer-meni-se-zacatek-dalsiho-slova-nebo-konec-predchoziho):** u téhož slova se `qo-` po `-y` objeví 3,15× častěji než jinak; opačně (konec slova podle začátku dalšího) jen 1,5×. Kalibrace: řečtina (pohyblivé ν, elize) vychází správně zpětně.
- **[Spouští tvar posledního znaku, ne konkrétní slovo](../archiv/EXPERIMENTY_do_2026-10-29.md#rozhoduje-posledni-znak-nebo-to-jake-slovo-predchazi):** poslední znak předchozího slova předpoví začátek dalšího 1,3–1,5× lépe než identita celého slova. V evropských jazycích je to naopak (0,28–0,58); jen řečtina s pravopisnými pravidly na hranici slov má 1,37. Zdvojení souhlásky ve staré římské italštině (*a llui*) spouštějí konkrétní slova (poměr 0,36) — to Voynich není.

## 3. Jen uvnitř řádku

Přes konec řádku je celá tabulka plochá a vazba mezi slovy mizí (znak→znak 247 → 5 mbit u B). Italská próza zalomená do řádků si vazbu drží (44–67 mbit); italština s celým úsekem věty na řádek ji ztratí jako Voynich. Řádek se chová jako úsek řeči, na jehož hranici se spojování přeruší.

## 4. Popisky: výchozí tvar

Jednoslovné [popisky](../archiv/SIFRA_2026-10-13.md#popisky) u obrázků nemají souseda. Jádra na `k` mají v popiscích tvar `ok-` v 92 % (zodiak 99 %, farmacie 88 %, lázně 92 %). A `o-` v popiscích dostávají zase jen jádra třídy `k/l/r/p/e` (69–100 %), ne jádra na `ch/d/s/a/y` (3–20 %). Je to tedy hláskové pravidlo třídy začátků, ne obecná značka jména.

## 5. Robustnost

- **Nejisté mezery** přepisu (`,`) se chovají jako spoje uvnitř slova (vazba 489–559 mbit), jak ukázali Rozanova & Temerev (2026). [Po rozdělení slov jen na jistých mezerách](../archiv/EXPERIMENTY_do_2026-10-29.md#drzi-sev-i-na-jistych-mezerach-a-v-syrovem-prepisu) pravidlo platí stejně (`qo` po `-y` 3,88×).
- **Krátké kousky** (`s ain` / `sain`, `r ain` / `rain`) [mají mezeru nepovinnou](../archiv/EXPERIMENTY_do_2026-10-29.md#nepovinne-mezery-u-kratkych-kousku) a tvoří asi polovinu vazby přes mezeru. Mezi slovy o 5+ glyfech zůstává vazba 0,12 bitu, v jazycích 0,006–0,059.
- **Písaři:** [písaři 2 a 3 (různé ruce, lázně a recepty) mají tabulku skoro totožnou](../archiv/EXPERIMENTY_do_2026-10-29.md#je-sev-stejny-u-vsech-pisaru). A a B se liší v řádku po `-n`: v B po `-ain` přichází `o-`/`ch-` a `qo-` je potlačené, v A je `-n` neutrální (tento rozdíl zmiňují i Smith & Ponzi).
- **Generátory:** [žádný známý generátor nesmyslného textu](../archiv/EXPERIMENTY_do_2026-10-29.md#vyrobi-sev-nektery-publikovany-generator) (Naibbe, Timm–Schinner, slotové generátory) vazbu přes mezeru nevyrobí (0,006–0,009 bitu vs. 0,197; Rozanova & Temerev, Parisel).

## 6. Italská obdoba

Stará toskánština píše pomocné *i-* před slova začínající *s* + souhláskou jen po souhlásce. V dobových toskánských textech (1,28 mil. slov, 749 výskytů): po samohlásce 5 %, po *-n* 50 %, po *-r* 51 %, po *-d* 91 %. [Stejný test v dalších jazycích](../archiv/EXPERIMENTY_do_2026-10-29.md#italska-obdoba-pomocna-samohlaska-podle-souseda):

| jazyk | po souhlásce | po samohlásce |
|---|---|---|
| **italština** | 55 % | 10 % |
| okcitánština | 91 % | 78 % |
| aragonština | 73 % | 72 % |
| katalánština | 30 % | 28 % |
| portugalština | 94 % | 92 % |
| kastilština | 97 % | 97 % |
| latina | 93 % | 85 % |

V iberských jazycích je *e-* trvalou součástí slova (*escuela*); podle souseda ho vkládá jen italština. Voynichovo `o-` před jádry na `k`: po souhlásce 62–74 %, po `-o` 16–23 %.

**Rozdíly:** Voynich uplatňuje pravidlo na mnohem větší třídu slov (~40 % výskytů, italské *s*+souhláska je okrajové); v italštině ho z třetiny spouštějí čtyři předložky (*per, in, con, non*), ve Voynichu jakékoli slovo se správnou koncovkou; a Voynich má navíc `qo-` po `-y`, které italština nemá.

## 7. Koncové hlásky

[Mezi souhláskovými konci má Voynich 94–95 %](../archiv/EXPERIMENTY_do_2026-10-29.md#profil-koncu-slov-chybi-s-a-t) `n/l/r/s/m` a skoro žádné `-s` (2–5 %) ani `-t`. Jazyky s množným číslem na *-s* (iberské, okcitánština, katalánština, francouzština, latina) mají *-s* v 14–23 % slov; germánské *-t* v 12–17 %. Souhláskové konce jen *n/l/r* má italorománština. Podíl souhláskových konců (50–60 %) je ale mnohem vyšší než v toskánském pravopisu (17 %) — sedělo by to na [severoitalská nářečí, která odhazují koncové samohlásky](../archiv/EXPERIMENTY_do_2026-10-29.md#jsou-konce-n-l-r-odpadle-samohlasky-severoitalskeho-nareci) po *n/l/r* (*can, mal, mar*). (Platí, jen pokud koncové glyfy odrážejí koncové hlásky.)

## Závěr

Voynich zapisuje souvislou řeč po úsecích (řádcích) včetně hláskového spojování slov, a to obecně, jako fonetický zápis. Pravidlo vkládání samohlásky podle souseda má psanou obdobu jen v italštině; profil koncových hlásek ukazuje na italorománštinu bez *-s* v množném čísle, s mnoha konci na *n/l/r*. Nejpravděpodobnější prostor podle těchto rysů: **severoitalské nářečí zapsané foneticky vlastním písmem.** To je hypotéza, ne rozluštění — slova sama jsou zapsaná tak úsporně, že je nelze jednoznačně přečíst.

## Literatura (ověřeno agentem, viz `anchors.md`)

- Currier, P. (1976): Papers on the Voynich Manuscript — y/qo na hranici slov, jazyky A/B.
- Smith, E. M. & Ponzi, M. (2019): Glyph combinations across word breaks in the Voynich manuscript. *Cryptologia*.
- Rozanova, L. & Temerev, A. (2026): A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space. arXiv 2608.17096.
- Parisel (2026): arXiv 2604.19762.
- Bowern, C. & Lindemann, L.: The linguistics of the Voynich Manuscript. *Annual Review of Linguistics* 7 (2021), s. 285–308.
- Zandbergen, R.: voynich.nu.
