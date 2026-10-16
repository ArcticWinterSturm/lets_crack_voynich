# Studie (c): f66r, jeden recept, otočení volné na řádek

Nápad RemoteFox 16. 10. 2026 ~05:00 (TODO, bod c): hrubá síla jen na f66r; pravidla (recept, zrcadlo, klíč, homofony) stejná pro celou stránku, výchozí otočení každého řádku jiné, zkusit všechna; jeden řádek nesmysl = zahodit všechno. Jen studie, nic se nepouští. Měření na Pi 16. 10. ráno, scripty mimo repo (`/tmp/f66r_study/`), výpisy opsané sem.

## 1. Co je nové a co už běželo

| co | stav |
|---|---|
| recept pevný, otočení volné na řádek, klíč libovolný | = příčka 1 `reverzni_solver.py`: čtení řádku = otočení, pod nimiž se každé slovo rozloží na kusy receptu; otočení se hledá per řádek už tam |
| f66r | **v žádném běhu nebyl**: f66r je ruka 5 (`$H=5`), solver, `lamac_hruba` i `lamac_teorie` berou `--hand 23` |
| zrcadlo „pro všechny věty“ | je součást receptu (`facing`), pevné s ním |
| homofony, klíč | brána je bez klíče (libovolná startovní položka), takže je nemění; rozhodují až v jazykovém soudci |
| `lamac_teorie --state line` | rodina teorie (ne programy): otočení volné na řádek, klíč žíhaný společně; `pageline` = posun stránky + pořadí řádku, ne volné |
| `lamac_hruba --state` | jen `page` / `pageline`; volné otočení na řádek nemá |

## 2. Brána na f66r, změřeno (příčka 1, seznam v1, řez 2/3, 17 otočení)

f66r: 32 řádků (f66r.50 až .81), 340 slov, 166 různých, 4 až 15 slov na řádek, 41,7 glyfu na řádek. 111 859 receptů → 107 062 různých podle toho, co píšou (nula prstenců 105 936).

| text | lavice | receptů se všemi 32 řádky | ≥ 16 řádků | ≥ 8 | max řádků | nejvíc slov jedním receptem |
|---|---|---|---|---|---|---|
| f66r | glyf | **0** | 0 | 18 | 8 | 282 / 340 |
| zamíchaná slova f66r | glyf | 0 | 0 | 0 | 5 | 282 / 340 |
| zamíchané prstence | glyf | 0 | 0 | 14 | 8 | 278 / 340 |
| f66r | `ete` | **0** | 0 | 24 | 11 | 295 / 340 |
| zamíchaná slova f66r | `ete` | 0 | 0 | 18 | 8 | 295 / 340 |
| zamíchané prstence | `ete` | 0 | 0 | 18 | 11 | 294 / 340 |

- Nejlepší recept všude `k2 facing facing proj_below`; přežívají mu tytéž krátké řádky (indexy 0, 6, 12, 14, 15, 18, 20, 28) na kole i na zamíchaných prstencích.
- Slovo, které nenapíše žádný recept seznamu při žádném otočení: 1 ze 166 (`qokair`, 1 řádek). Řádky tedy nezabíjí nepsatelné slovo, zabíjí je **jeden recept pro všechna slova**.
- Rukopis = nula prstenců (max 11 / 11, ≥ 8: 24 / 18). Totéž jako příčka 1 na rukách 2+3 (12 až 17 % řádků, rovno oběma nulám).
- → „Jeden řádek nesmysl = všechno pryč“ padá už na bráně, před jakýmkoli klíčem: v1 × řez 2/3 nepřežije nic.

## 3. Jazykový soudce na řádku (`Language.bits`, `medieval`)

Řádek f66r dá 12,6 až 20,4 písmene otevřeného textu (41,7 glyfu / průměrná délka kusu 2,0 až 3,3 u pěti receptů). Okna held-out textu proti témuž zamíchanému (stejná písmena) a rovnoměrně náhodným písmenům, 200 tahů:

| jazyk | n | vlastní (5–95 %) | zamíchaný | projde pod 95 % vlastního | nejlepší ze 17 zamíchaných projde | rovnoměrný |
|---|---|---|---|---|---|---|
| ofr | 10 | 3,24 ± 0,33 (2,74 až 3,87) | 4,26 ± 0,46 | 20 % | 98 % | 5,19, 0 % |
| ofr | 15 | 3,14 ± 0,28 (2,72 až 3,62) | 4,31 ± 0,41 | 6 % | 46 % | 5,29, 0 % |
| ofr | 20 | 3,12 ± 0,25 (2,78 až 3,58) | 4,26 ± 0,30 | 0 % | 25 % | 5,32, 0 % |
| ofr | 30 | 3,09 ± 0,22 (2,76 až 3,41) | 4,33 ± 0,27 | 0 % | 0 % | 5,33, 0 % |
| latin | 15 | 3,37 ± 0,24 (2,98 až 3,78) | 4,42 ± 0,38 | 6 % | 53 % | 5,86, 0 % |
| latin | 20 | 3,32 ± 0,21 (3,01 až 3,72) | 4,39 ± 0,35 | 2 % | 22 % | 5,99, 0 % |

- Pravidlo „zabij při jednom špatném řádku“ zabíjí i správné řešení: práh 95 % na řádek → všech 32 pravých řádků projde s 0,95³² = **19 %**. Pro 95 % celkem práh 99,84 % na řádek (z ≈ 2,95): ofr n=20 3,86 bitu, zamíchaný pod ním ~9 %, n=15 ~20 %.
- 17 volných otočení na řádek = 17 pokusů; nejlepší ze 17 zamíchaných projde 25 až 98 %. A klíč se žíhá na tytéž řádky (sedí cokoli pod jednotností, studie b: ~75 až 85 písmen), takže soudce řádku musí stát proti nule spočítané stejným žíháním, ne proti prahu.

## 4. Prostor a cena (jedno jádro Pi)

| krok | velikost | cena |
|---|---|---|
| brána, seznam v1, řez 2/3, kniha + 2 nuly (bitsety, `RecipePool` + `explain`) | 107 062 receptů × 17³² kombinací, prořez po řádku | **309 až 409 s změřeno** (stavba poolu 130 až 203 s na kolo) |
| totéž po receptu (`piece_masks` + `line_readings`) | | 0,54 s / recept na 3 texty → 17 h jádra; nebrat |
| brána, v2 (631 256), řez 2/3 | 5,6 × v1 | ~30 až 40 min (odhad, lineárně) |
| brána, řezy 2/3+1/2, 2/3+3/4 | 289 otočení na řádek | větve a bitsety ×17: v1 ~1,5 až 2 h na řez, v2 ~10 h na řez (odhad, neměřeno); celkem v1 + v2 × 3 řezy ≈ 25 h jádra |
| klíč + homofony pro přeživší | klíč 23 písmen na 31 až 68 položek ≈ 92 až 108 bitů: výčet ne, jen žíhání | `lamac_hruba` 65 až 290 s / program na 248 řádcích; f66r (32 ř.) odhad 10 až 40 s / recept / žíhání; při 0 přeživších 0 |

## 5. Nula

- zamíchaná slova f66r napříč jejími řádky (drží slova a délky řádků) a zamíchané prstence (`lamac_sito.shuffled_wheel`), obě ve skriptu výše. Na f66r se rukopis od nich neliší (tabulka 2).
- Pro jazykového soudce: týž recept a žíhání na zamíchaných prstencích; kontrola = francouzština zašifrovaná receptem s otočením na řádek (`reverzni_solver.planted_lines`), musí přežít všech 32 řádků.

## 6. Verdikt a minimální PoC

- **Hotovo, záporné:** pevný recept + volné otočení na řádek nepřežije f66r ani s jedním receptem seznamu v1 (glyf i `ete`), nejvíc 11 z 32 řádků, a tolik dá i nula prstenců. Jazykový soudce se nemá na čem spustit.
- Otevřené: v2 (`first2/3`, `last2/3`, `or`; ~35 min) a dva řezy (289 otočení, ~25 h jádra); přepis RemoteFox z papíru (`remotefox_f66r_alt_prepis.md`) místo ZL neměřen (`qokair` je jediné nepsatelné slovo, rozdíly čtení výsledek 0 / 32 sotva zvednou na 32).
- PoC = ~45 řádků: f66r řádky z `corpus.tokens()` (`page == "f66r"`, `kind P`, vrstvy solveru) + `reverzni_solver.RecipePool` / `explain` / `by_recipe`, počet řádků s ≥ 1 otočením na recept, kniha a obě nuly. Do repa jako přepínač `reverzni_solver.py --ladder --rungs 1 --page f66r` (dnes chybí, `manuscript_lines` bere ruce 2+3) a `--list v2`; dva řezy potřebují `RecipePool(turns_of(cut))` místo pevného `"23"`.
