# 2026-11-24 count_cuts

```toml
jmeno = "count_cuts"
datum = 2026-11-24
co = "Řez počtem: písmeno staví zobáček (značku disku) na znak řady, zobáček vybere položku prstence 1, 3 nebo 4 a opíše se POČET jejích znaků, ne co odřízne nit; zkouška jednoho místa (f66r ř. 5, I290) a řádků kolem, jeho čtyř stránek a kola rozdaného `matched`"
otazka = "Napíše postup s řezem počtem `qokeeody` i `qokeody` vedle sebe jedním natočením (I290), beze změny řádek pod tím a řádky s `-edy` nad tím, a napíše na nakresleném kole víc jeho stránek než na kole s položkami rozdanými mezi místa stejně dlouhých položek? Dá počet něco, co nedá nit?"
mira = "Počet slov řádku napsaných při nejlepším natočení drženého disku (jedno na řádek); u nejlepších 20 členů podle ř. 5 + 6 podíl slov jeho čtyř stránek, slova na `-eody` a na `-edy` zvlášť, a slova, která napíše jen počet / jen nit (nitový protějšek: tytéž nože s `head` / `tail`)."
nula = "Kolo rozdané `matched` (`box.wheel.dealt_items`: položka bez značky přistane na místě jiné položky se stejným počtem znaků), týmž kódem včetně výběru členů podle kotvy: s písmenem na 68 místech pět losů (disk 3) a dva (disk 4), s pevnou čtvrtinou 4 tři a tři."
kontrola = "žádná: bez zasazeného textu a bez baterie; je to zkouška jednoho místa a řádků kolem, ne hrubá síla"
skript = "scripts/bruteforcers/short_programs/count_cuts.py (anchor, show, --matched); druhy řezu v scripts/box/wheel/dialing.py (BY_COUNT, row_count_table); průzkum ve stroji `two` skripty workbench/b0/2026-11-24_pocet/demo_*.py (jen orientační, viz Meze)"
commit = "viz git log"
verdikt = "slabé ne: v tvaru stroje `two` (jedna čtvrtina, role one / next) se láme už ř. 6; s rolemi podle místa ve slově a písmenem na 68 místech ř. 5 projde (8/8, ř. 6 5/8), ale kolo rozdané `matched` píše kotvu stejně a jeho stránek stejně nebo víc; konstantní počet píše méně než nit"
vysledek = "68 míst: kotvu píše 18 750 / 19 450 členů (disk 3 / 4), rozdané 15 540 až 18 760; jeho stránky, nejlepší z 20 členů: nakreslené 0,458 / 0,504 (disk 3 / 4), rozdané 0,502 až 0,545; pevná čtvrtina 4: 0,302 / 0,317 proti 0,264 až 0,283 (jeden los ze tří bez člena); -eody 23 až 24 z 34, -edy 28 až 38 z 99; konstantní počet 0,35 proti niti 0,43, počet na řadě 0,46"
fakta = ["I370", "I371"]
soubory = ["anchor_*_run.txt", "show_*_run.txt", "demo_*_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree pocet_1124), 24. 11. 2026"
```

**Otázka.** RemoteFox 24. 11. 2026 (chat agentky kola): „to krajeni trochu posira to ze kdyz to obkreslis, coz musis, ptze nebudes krajet knizku … tak to neobkreslis presne. takze se nejspis nekraji niti, ale pocitanim pismen.“; „myslim si ze vstup je nejak natoceni zobacku, pravdepodobne na kole 2. do toho jsou zamichany disky. nevim co udelas uprostred“; „hypotezy se mi libi, zkus to pak rovnou“.

Hypotéza agentky kola (ne jeho slova): nepřesná kopie kola zachová, která položka leží nad kterým znakem řady a kolik má znaků, ale ne, kde ji nit řeže. Písmeno postaví zobáček na znak řady, zobáček vybere položku (v mezeře bližší, `near`) a opíše se z ní počet znaků (prvních n, posledních n, celá, bez prvních n, bez posledních n). Slovo jsou 2 až 4 takové kusy, první písmeno hlava, poslední ocas, prostřední obojí.

**Co je to za zkoušku.** Zkouška jednoho místa (f66r ř. 5, I290) a řádků kolem **bez zasazeného textu a bez baterie**. Do FAKTA patří ⚠, ne ✖.

**Čísla řádků** jsou v jeho číslování na papíře: ř. 1 až 4 = `f66r.50` až `.53`, ř. 5 = `.54` (I290), ř. 6 = `.55`. Konce slov (jeho čtení z papíru):

| | `-eody` | `-edy` |
|---|---|---|
| ř. 1 až 4 (`f66r.50` až `.53`) | 0 | 9 |
| ř. 5 až 6 (`f66r.54`, `.55`) | 7 | 1 |
| celá f66r | 21 | 42 |
| jeho čtyři stránky (`f49v`, `f58r`, `f66r`, `f85r1`) | 34 | 99 |

**Výsledek.**

- **Ve stroji `two` se hypotéza láme už ř. 6** (`demo_*_run.txt`, orientační). S jednou čtvrtinou a rolemi `one` / `next` (druhé písmeno má jeden druh řezu bez ohledu na délku slova):
  - z 125 440 členů s konstantním n nenapíše `qokeeody` i `qokeody` nikdo, ani s natočením volným na slovo (`demo_search_*`, `demo_perword_run.txt`);
  - s počtem na řadě to jde (108 členů jedním natočením na řádek);
  - ř. 6 nejvýš 2/8 (3/8 s natočením volným na slovo), u `next` i s čtvrtinou vlastní pro ř. 6 nejvýš 3/8.

  Příčina na ř. 6: `qokeeody` jsou 2 písmena (druhé = ocas), `ykeeody` 3 (`y` + `k` + `eeody`, druhé = hlava). A `qokeey` (písmeno na `l d r` čtvrté čtvrtiny pod `qokar`) a `ykeeody` (`y` je na prstenci 1 jen v `yty` nad druhou čtvrtinou) stojí na jednom řádku, takže čtvrtina nejde s řádkem.

- **Ukázka I290, čistý člen** `r4.14|r3.18|Pr4.14.firstrow.1|Mr3.18.lastrow.4|Zr3.18.lastrow.4|q4` (`show_row_ring4_q4_run.txt`). Písmeno točí prstenec 4, dokud `x` (r4:14) neleží na znaku písmene ve čtvrté čtvrtině; `x` prstence 3 drží ř. 5 na `r` druhé čtvrtiny.
  - `qokeeody` = `qok` + `eeody`. `qok`: zobáček na `r` čtvrté čtvrtiny, nad ním na prstenci 1 `qokar`, pod `qokar` od začátku k zobáčku znaky řady `l d r`, tedy 3. `eeody`: zobáček na `d`, pod čarou `oteeody`, od čáry do konce 5 znaků řady.
  - `qokeody` totéž, druhé písmeno na `l` (4 znaky).
  - **O jedničku rozhodlo druhé písmeno**, sousední znaky řady `d` a `l`. Nit by na týchž místech dala `qokar` a `oteeody` / `teeody`, tedy ne.
  - Ř. 5 7/8 (láme se `kodary`), ř. 6 2/8, ř. 1 až 4 1, 1, 1 a 3 slova.
  - `qokar` nesedí znak na místo: 5 znaků pod 3 místy (`l d r`).

- **Role podle místa ve slově a písmeno na 68 místech** (`anchor_*_q1234_*`; P první písmeno hlava, M prostřední obojí, Z poslední ocas):
  - nakreslené kolo: kotvu jedním natočením píše 18 750 / 19 450 členů, 205 z nich ř. 5 8/8 a ř. 6 5/8 (na ř. 6 zbývají `choekeey`, `chekeody`, `chctho`);
  - rozdané kolo: kotvu píše 15 540 až 18 760 členů, 8/8 + 5/8 jich má 6 až 59;
  - **jeho stránky** (dvacet členů vybraných podle ř. 5 + 6): nakreslené 0,348 až 0,458 (disk 3) a 0,348 až 0,504 (disk 4), rozdané v sedmi losech nejlepší člen 0,502 až 0,545 (dvacítka 0,300 až 0,545). Rozdané kolo píše kotvu stejně a jeho stránek stejně nebo víc, postup od něj kolo neodliší.
  - S pevnou čtvrtinou 4 (`anchor_*_q4_*`): nakreslené 0,317 / 0,302, rozdané 0,264 až 0,283; jeden los ze tří nemá člena, protože `qokar` vypadl z místa nad čtvrtou čtvrtinou; ř. 6 nejvýš 2/8.

- **Řádky s `-edy`** (68 míst, nejlepší členové):
  - na jeho stránkách napíšou `-eody` 23 až 24 z 34, `-edy` 28 až 38 z 99;
  - ř. 1 až 4 se lámou hlavně na prvním písmenu: prstenec 1 nad čtvrtou čtvrtinou dá jen `d dy k l o q qo qok s sh she shk`, takže každé slovo na `ch`, `y`, `p` padá (`chedy`, `chady`, `chdy`, `ykshedy`, `pdaiin`); `ch` je jen na prstenci 3 (`chedaiin`, `chety`);
  - `qokee-` + jiné než `oteeody` (`qokeedy`, `qokeedar`, `qokees`) se zastaví za `qok`;
  - kde se `-edy` napíše, je to `ke` (hlava `kedar`) + `dy` (konec `oteeody`), například `okedy`. Nic se nevyplňuje.

- **Počet proti niti** (68 míst, disk 3):
  - konstantní počet píše méně než nitový protějšek: 0,348 až 0,368 proti 0,434, slov jen počtem 29 až 34, jen nití 91 až 128;
  - počet na řadě zhruba tolik: až 0,458 proti 0,434, jen počtem 43, jen nití 16;
  - s pevnou čtvrtinou 4 píše počet víc než nit (0,22 až 0,30 proti 0,21).

**Osy, které rozhodla agentka (ne on):**
- n jako počet znaků řady pod položkou (`firstrow`, `lastrow`) vedle konstantního n;
- kolo 12|3|4 a geometrie větve `two` (jen značky nastaveného a drženého disku, `near`);
- jedno natočení drženého disku na řádek;
- písmeno na svém znaku čtvrté čtvrtiny, nebo na kterémkoli ze čtyř;
- role P/M/Z a 2 až 4 písmena na slovo;
- nitový protějšek (`head` pro první, `tail` pro poslední, prostřední podle druhu);
- slova porovnávaná jako EVA, `ch` a `sh` jeden znak, lavice s vysokým znakem mimo kolo;
- výběr nejlepších 20 členů podle ř. 5 + 6 před měřením stránek.

**Meze:**
- Bez zasazeného textu a bez baterie.
- Losů rozdaného kola je málo (2 až 5).
- Stránky měří jen 20 členů vybraných podle ř. 5 + 6.
- Natočení je volné na řádek, a s 68 místy a 68 natočeními je postup velmi volný.
- Nepokryté: osa `q` (značka, skok), pravidla, která točí uvnitř řádku, n z položky (tabulka), z parity nebo z předchozího písmene, prázdný kus, počítání v jednotkách kanonu (rodina `a` jeden znak), role „poslední písmeno“ a písmeno na 68 místech ve `wheel_rules` (bez nich nejde rodina do poolu).
- Výpisy `demo_*_run.txt` jsou z průzkumných skriptů ve `workbench/b0/2026-11-24_pocet/` (nejsou komponenty, bez `box.report`), čísla z nich jsou jen orientační.
- Další tvar z anomálie (nepostavený): první písmeno z prstence 1 na řádcích `qokar` / `-eody` a z prstence 3 na řádcích s `-edy`, prstenec podle natočení řádku.

**Soubory:**
- `anchor_d<disk>_q<čtvrtiny>_<drawn|matched N>_run.txt`: kotva, ř. 5 a 6, jeho stránky, `-eody` / `-edy`, nit;
- `show_*_run.txt`: ř. 1 až 6 slovo po slově, u každého kusu místo zobáčku, položka, druh řezu a co by dala nit;
- `demo_*_run.txt`: průzkum ve stroji `two` a role P/M/Z.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py anchor --disc 3 --quarters 1234
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py --matched 1 anchor --disc 3 --quarters 1234
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/count_cuts.py show "r4.14|r3.18|Pr4.14.firstrow.1|Mr3.18.lastrow.4|Zr3.18.lastrow.4|q4"
PYTHONPATH=../scripts:../workbench/b0/2026-11-24_pocet ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_pocet/demo_z68.py 3
```
