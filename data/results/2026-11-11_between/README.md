# Kus z prostředka položky mezi dvěma značkami (11. 11. 2026)

```toml
jmeno = "between"
datum = 2026-11-11
co = "Solver způsobů (slovo z jednoho až tří kusů při jedné poloze kola `12|3|4`) dostal čtvrtý druh kusu: co na prstenci leží mezi značkami obou jiných disků, tedy kus z prostředka položky. Znak pod značkou se vynechá. Vedle toho zůstává celek, začátek po značku a konec od značky podle zapojení."
otazka = "Chybí slovům, která kolo při jedné poloze nenapíše (hlavně s `ch` uvnitř), kus z prostředka položky?"
mira = "Členové řad bez způsobu a přetržení uvnitř řádků pro každé ze 16 zapojení, s kusem mezi značkami a bez něj; slova s `ch`, `sh`, `k`, `t`, `e` uvnitř napsaná při jedné poloze."
nula = "Žádná losovaná. Srovnává se týž solver s kusem a bez něj."
kontrola = "Zasazený text ne. `tests/box/wheel/test_ways.py`: při poloze způsobu leží kus mezi oběma čarami skutečného kola a poloha je určená celá."
skript = "scripts/analysis/kolo/line_ways.py wirings|taken --between, moduly scripts/box/wheel/knife.py (spans, middles, Between), scripts/box/wheel/ways.py (Wired between)"
commit = "06804647"
verdikt = "ne pro tenhle tvar (bez nuly a plantu): kus z prostředka při jedné poloze skoro nic nepřidá"
vysledek = "f66r, f58r, f49v, f85r1 v jeho čtení, 1 175 členů řad. Zapojení 1,2,2,0: bez způsobu 257 → 252, přetržení 454 → 447. Slova s `ch` uvnitř napsaná při jedné poloze: 65 → 67 ze 164. Holé `ch` jde vzít z 11 míst místo jednoho, ale kus mezi dvěma značkami drží kolo celé a zbytek slova se k té poloze nevejde."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

Skript `scripts/analysis/kolo/line_ways.py` s přepínačem `--between`. Jen stránky v jeho čtení: f66r, f58r, f49v, f85r1.

## Otázka

`../2026-11-11_taken/` ukázalo mez solveru: z položky umí celek, začátek po značku a konec od značky. Samotné `ch` z prostředka `tchor`, `pchchy`, `ofchey`, `soefchees` neumí. Kolo o třech discích má přes každý prstenec značky dvou jiných disků; co leží mezi nimi, je kus z prostředka. Napíšou se s ním `qokchdy`, `okchdy`, `chotchy`?

## Výsledek: ne

- `qokchdy`, `okchdy`, `chotchy`, `chokchy`, `dchol`, `otalchal` se při jedné poloze nenapíšou ani s kusem z prostředka.
- Slova se znakem uvnitř napsaná při jedné poloze, bez kusu → s kusem: `ch` 65 → 67 ze 164, `sh` 23 → 23 z 58, `k` 156 → 156 z 237, `t` 108 → 109 ze 162, `e` 233 → 236 z 355.
- Ř. 5 f66r se nemění: `qokeeody` a `qokeody` mají dál jediný způsob.

Členové řad bez způsobu a přetržení uvnitř řádků, bez kusu → s kusem (1 175 členů, pravidlo „vynechat“):

| zapojení | bez způsobu | přetržení |
|---|---|---|
| 1,1,0,0 | 377 → 345 | 592 → 560 |
| 1,1,0,1 | 377 → 352 | 572 → 550 |
| 1,1,2,0 | 256 → 254 | 455 → 453 |
| 1,1,2,1 | 294 → 290 | 487 → 484 |
| 1,2,0,0 | 360 → 352 | 581 → 566 |
| 1,2,0,1 | 336 → 319 | 535 → 511 |
| 1,2,2,0 | 257 → 252 | 454 → 447 |
| 1,2,2,1 | 285 → 278 | 482 → 477 |
| 2,1,0,0 | 309 → 299 | 548 → 534 |
| 2,1,0,1 | 266 → 256 | 485 → 477 |
| 2,1,2,0 | 283 → 275 | 489 → 477 |
| 2,1,2,1 | 283 → 274 | 485 → 477 |
| 2,2,0,0 | 306 → 304 | 544 → 539 |
| 2,2,0,1 | 256 → 253 | 473 → 469 |
| 2,2,2,0 | 306 → 306 | 501 → 497 |
| 2,2,2,1 | 294 → 290 | 485 → 481 |

## Co to říká

- **Kus z prostředka není to, co chybí.** Dva řezy na jedné položce určí obě vzájemné polohy prstence, tedy kolo celé. Ostatní kusy slova pak musí ležet pod svými značkami právě v té jedné poloze, a to skoro nikdy nevyjde.
- **Tvar „všechny kusy slova při jedné poloze kola“ má dno kolem pětiny slov** a nepohne s ním rozvržení, pravidlo, zapojení (`../2026-11-11_layouts/`) ani další druh kusu. Slova s `ch` uvnitř pod ním leží nejčastěji.

## Hypotéza dál (agentka kola)

Slovo se nepíše při jedné poloze: kolo se uvnitř slova pohne (RemoteFox 10. 11.: „cekal bych spis 2-4“ nastavení na slovo). Volné pootočení napíše všechno (`../2026-11-11_taken/`), takže pohyb musí být něčím svázaný. Nejbližší lidský tvar: po opsání kusu se značka přesune na znak, který písař právě napsal (nebo který má napsat), a z té polohy se opíše další kus. To je autoklíč uvnitř slova; mezi slovy nevyšel (`../2026-11-11_autokey/`), uvnitř slova zkoušený není.

## Co to neříká

- Losovaná nula ani zasazená kontrola není.
- Jedno rozvržení a pravidlo „vynechat“; značka je jedna na disk (kde na disku stojí, je pro jeden kus jedno, pro kus mezi dvěma značkami ne).
- Kus mezi značkami na dvou různých položkách (přes mezeru) tu není.

## Výpisy

- `wirings_skip_four_pages_run.txt`, `wirings_between_skip_four_pages_run.txt`
- `taken_between_four_pages_run.txt`
