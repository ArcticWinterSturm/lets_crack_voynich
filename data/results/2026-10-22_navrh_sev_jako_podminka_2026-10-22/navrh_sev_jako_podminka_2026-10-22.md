# Šev jako tvrdá podmínka na programy kola: rozbor a návrh (22. 10. 2026)

Zadání: místo hádat celý mechanismus brát tabulku švu (I145) jako tvrdou podmínku. Pro každý program kola se stavem spočítat bez klíče a bez jazykového modelu, jakou tabulku „poslední jednotka slova → první jednotka dalšího“ umí vyrobit, a programy, které to neumí, vyřadit. Měřítko (RemoteFox přes controllera): kolik programů po podmínce zbyde a kolik dní poolu by stála hrubá síla nad zbytkem.

**Verdikt hned na začátku: jako filtr programů hrubé síly to nejde.** Šev otisk mechanismu je, ale u programu se stavem ho nese klíč, ne tabulka programu. Bez klíče zbudou tři invarianty a žádný z nich prostor nezúží: (1) nuly v tabulce jsou prázdné, (2) závislost první jednotky na otočení se kryje s dnešním `turn_matters`, (3) směs s jedním klíčem v měřítku rukopisu zasazený program nevidí. Čísla, cena a co místo toho, je v oddílech 3 až 5. Prototypy jsem pouštěla jen lokálně (ruce 2+3, podoba bucket, jen čtení). Do repa ani do fronty jsem nic nedávala.

## 1. Co už existuje

| co | co měřilo | čtení | verdikt | odpovídá na otázku? |
|---|---|---|---|---|
| **I90** (`f57v_mark_readings.py`) | skupina značek prstenců 1 a 3 + slovo za ní jako příklad pravidla švu: poslední značka = konec předchozího slova, slovo = nejčastější začátek po něm | EVA, bez nuly a bez kontroly | 12 ze 14 skupin, slabé (pohled) | ne: tabulka švu se tu čte jako text napsaný na kole, ne jako výstup programu |
| **I145** (`seam_table_canon.py`) | tabulka švu v abecedě kola, nula = slova přeházená v řádku | kanon (rodina `a` jedna jednotka, `ee`, lavice `e`+X+`e` ve třech pořadích, `k` ≠ `t`, alternativy po výskytu) | platí: první jednotka 0,190 bitu nad nulou; I90 12 ze 14 | je to vstup úlohy, ne test programů |
| **I43** (`seam_as_shift.py`) | je šev jedno rozdělení začátků posunuté po kruhu? | EVA | ne: každý konec má vlastní tabulku | zčásti: vylučuje jen čistý posun, ne program |
| **I75, I80, I81** (`wheel_rotation_search.py`, `wheel_two_rings.py`, `wheel_ring4_step.py`) | šev jako pravidlo čtené z geometrie kola: krok po prstenci, prstence pootočené proti sobě, „poslední glyf slova postav proti …, první glyf dalšího je, co stojí naproti“; nula = kola se znaky rozdanými znovu | EVA, před kanonem | ne pro ruce 2, 3 a 5 (61 políček pod 5 % proti 51,4 čekaným); u ruky 1 stopa na jednom slově (`teodar`) | **nejbližší předchůdce, ale jen deterministická verze:** první glyf je dán kolem jednoznačně, není tam písmeno otevřeného textu ani klíč. Program hrubé síly vydá kus podle písmene, takže dovoluje celou množinu prvních jednotek. Stálo by za přepočet v kanonu, ale to je jiná otázka |
| **I36** (`state_from_seam.py`) | otáčí tabulku slova poslední znak předchozího slova? (obecná tabulka se stavem, libovolný klíč) | EVA | u rukou 2 a 3 padá pro tabulku s nejvýš čtvrtinou nulových slov; s polovinou nul slabé | **obecná verze téže otázky** (pravidlo prevword s jakoukoli tabulkou), slepá pod ~50 % pokrytí. Totéž narazilo v mém prototypu (oddíl 3) |
| **Kostra, patro 0** (`seam_constraints.py`) | **přesně tato myšlenka** (RemoteFox 16. 10.: „už jen z tabulky švů jde odvodit, co to být nemůže“): meze liftu každé buňky švu přes všechna mapování písmeno → glyf, celé rodiny bez klíče | `canon_alphabet.to_wheel` (`t` → `k`, `f` → `p`, `sh` jako glyf, `q` pryč); tedy před kanonem | slovo jako jednotka odříznuté (ve 115 ze 120 rodin prošla kontrola); **písmeno nebo skupina 2 až 3 písmen: 0 ze 120, kontrola slepá (119 ze 120 neprošlo)** | ano, a pro jednotky menší než slovo už dřív narazila na totéž: lift dvojice písmen jazyka přes volné mapování dá skoro jakýkoli šev. Neměla otočení z předchozího slova |
| **Kostra, patro 1** (`kostra_fingerprints.py`) | otisky mechanismu (šev, drift po řádku) jako rukopis, bez klíče | abeceda jednotek (I139) | kontrola prošla, ale síla 11 až 22 %; vynechává se | ano pro kostru, ale příliš slabé na síto |
| **I128** síto se stavem (`sito_stateful.py --measure fingerprints`) | otisky šifry zasazené do francouzštiny proti rukopisu | před kanonem | slabé; kontrola prošla jen s pevným startem řádku | zjištění: šev kolo bez přepisu koncovek skoro nedělá (0,007 bitu proti 0,347) |
| **I136** slotový stroj (`wheel_assembly.py`) | žíhání 16 parametrů (předpona ze švu kola, …) proti 36 měrám | `corpus` `merged`, jedno čtení na knihu, pevné sady | staženo (N23): „ne“ je vlastnost testu | ne: šev tu byl jen parametr předpony, ne podmínka |
| **I146** (`seam_row_step.py`) | krok +1 po řadě mezi prvními jednotkami sousedních slov | kanon, s háčkem `r`/`s` i bez | ne; skrytá poloha k = 13 nerozhodnuto | ne: krok mezi začátky, žádný program |
| **solver_kolo, varianta Bs/Bo** | HMM: skrytá poloha na kole, hlava L = poslední jednotka slova ukazuje stav po slově (šev jako otisk kola), pravé kolo proti 19 zamíchaným | kanon | Bs st. 2 (13:50): h2 jen na 8. až 13. místě z 20, zatím nic | blízko, ale model je „poloha jde o k, rámy ukazují, co na kole stojí“, ne program hrubé síly s klíčem |
| **`lamac_hruba.py` docstring** | u `--min-turn-cover`: „the seam table I90 itself is no filter, the program's seam depends on the key“ | | | autor kódu na to narazil a filtr zamítl bez měření. Tady je to změřené |

## 2. Co je „program kola se stavem“ a co z něj jde vyčíst bez klíče

- **Program** (`wheel_programs.Program`): start kruh (k1 až k4), cesta 0 až 2 tahů (`below`, `above`, `opposite`, `quarter`, `facing`, `next`, `prev`, `twin`), výstup (`whole`, `half1/2`, `sign`, `first2/3`, `last2/3`, `proj_above/below`), volitelně druhá větev (`cat` = kusy za sebou, `or` = první, který existuje). Program je **tabulka T(start položka, otočení 0 až 16) → kus**. Programy se stejnou tabulkou jsou jeden: v1 111 859 tabulek, v2 631 256.
- **Klíč** = písmeno → buňka, kde buňka je ZNAK (čtyři kopie místa řady jsou jedna buňka). Kterou položku buňky písař vezme, si vybere sám.
- **Pravidlo prevword** (`lamac_hruba.relative_turns`): otočení slova j = OFFSET + směr · místo(poslední jednotka slova j−1 na řadě sedmnácti) + K. **Když poslední jednotka na řadě není** (`s`, celá rodina `a`, `n`, `i`), **kolo se neotočí** a slovo dostane otočení slova před ním.
- **Šev, který program s klíčem vyrobí:** P(první jednotka s | poslední u) = (1 − F) · Σ_buňka w(buňka) · [první jednotka kusu T(položka buňky, t(u)) = s] + F · q(s). Tady w = rozdělení prvních písmen kusů otevřeného textu přenesené klíčem do buněk, F = podíl cizích kusů a nul (v rukopisu ~0,7 až 0,8) a q = rozdělení cizích začátků. **Tvar řádků švu závisí na klíči** přes w. Deterministický a nezávislý na klíči je jen **nosič** S_P(t) = {první jednotky všech kusů, které program při otočení t napíše} a matice B_t(buňka → první jednotka).
- Invarianty nezávislé na klíči, které zbývají:
  - (a) **nuly**: buňka (u, s) s s ∉ S_P(t(u)) může mít jen cizí hmotu;
  - (b) **závislost na otočení**: když se S_P / B_t s t nemění, nemůže program otočením vyrobit žádný šev;
  - (c) **jeden klíč pro všechna otočení**: všechny řádky musí být směsí TÉŽE váhy w přes různé B_t(u). Tohle je jediný netriviální invariant a dá se odhadnout EM s latentní buňkou (w, F a q jako rušivé parametry; jazyk ani žíhání nejsou potřeba).

## 3. Co z toho vyšlo v prototypu (lokálně, jen čtení)

Data: ruce 2+3, podoba bucket, čtení kanonem přes `seam_table_canon.Reader` (alternativy váhou), 19 799 dvojic, 25 prvních jednotek. Programy: 1 921 jednoduchých tabulek (všechny start kruhy) a vzorek dvouvětvových. Skripty jsou ve scratchpadu, ne v repu: `/tmp/claude-1000/-home-bystrousak-Syncthing-public-tmp-voynich/9710ad4a-d501-450e-82b5-aa17d1ea2aac/scratchpad/seam_support_proto.py`, `/tmp/claude-1000/-home-bystrousak-Syncthing-public-tmp-voynich/9710ad4a-d501-450e-82b5-aa17d1ea2aac/scratchpad/seam_mix_proto.py`, `/tmp/claude-1000/-home-bystrousak-Syncthing-public-tmp-voynich/9710ad4a-d501-450e-82b5-aa17d1ea2aac/scratchpad/mix_g.py`, `/tmp/claude-1000/-home-bystrousak-Syncthing-public-tmp-voynich/9710ad4a-d501-450e-82b5-aa17d1ea2aac/scratchpad/tm.py`; výpisy `proto_run2.txt`, `mix_run1.txt`, `mix_g_run.txt` tamtéž.

1. **Nuly (a) jsou prázdné.** Volný klíč smí dát písmeno kterékoli buňce, takže S_P(t) je skoro celý inventář kola a s otočením se skoro nemění. Příklad: `k2 quarter proj_below` má při t = 0, 1, 2 nosič 12, 13 a 12 z 25 sloupců (`s e r d o y a t l ar k i` ± `f`, `ar`). U programů závislých na otočení je medián |S| 8,4 z 25 (p10 5, p90 12,2). Rukopis má navíc ~70 až 80 % cizích kusů, takže nulu ve švu nemá žádná buňka. Tvrdá podmínka „rukopis nepíše, co program nepovolí“ tedy nevyřadí nic. Jako měkká míra (přebytek švu uvnitř nosiče proti π-nule) nevidí ani zasazený program, protože nosič na otočení skoro nezávisí.
2. **Závislost na otočení (b) je tautologie s dnešním filtrem.** „První jednotka závisí na otočení“ = `turn_matters` celé tabulky ve 100 % jednoduchých a 99,7 % dvouvětvových programů (15 131 ve vzorku). Navíc nic neodřízne.
3. **Jeden klíč přes otočení (c) je v měřítku rukopisu slepý.** Míra: zisk věrohodnosti na dvojici modelu „(1−F) · w·B_t(u) + F · q“ nad modelem bez švu, maximum přes c = OFFSET+K (17) × směr (2); nuly (i) π = místa znaků řady permutovaná, (ii) zamíchané položky prstenců 3 a 4 (pořadí řady drží). Polo-zasazená kontrola: podíl G dvojic s koncem na znaku řady dostane první jednotku z kusu, který program při t(u) napíše z buňky losované Zipfovou váhou. G 0,3 odpovídá rukopisnému pokrytí 0,2 až 0,3.

   | 6 programů k2, 10 + 10 nul | obě nuly přebije |
   |---|---|
   | G 0,3 (realistické) | **1 z 6** (`k2 quarter prev proj_below` +0,0235 proti max π +0,0167 a max kola +0,0194) |
   | G 0,6 | 5 z 6 |
   | G 1,0 | 6 z 6 |

   Při G 0,3 vyšel zasazený program u 2 z 6 dokonce pod průměrem π-nuly (`k2 below whole` +0,0162 proti +0,0164, `k2 opposite below whole` +0,0164 proti +0,0171). Každý práh, který pravý program při realistickém pokrytí udrží, tedy pustí skoro všechno.
4. **Rukopis:** z 175 programů k2 závislých na otočení přebije všech 5 π-permutací 35 % (náhodou 16,7 %). To není nález o programu, ale obecná věc: šev rukopisu jde s pořadím řady (`-o` → `l`/`r`, I145) a každý program, který čte prstenec pod řadou, na tom něco vydělá. Dva nejlepší (`k2 facing next proj_below` +0,0199 proti max π +0,0159 a max kola +0,0164; `k2 quarter prev proj_below`) jsou vybraní z vrchu 175, takže při 10 nulách (p ≥ 1/11) to je čekaný počet náhod. Nic.
5. **Strukturní zjištění o pravidle, ne o programech (bez klíče, platí hned):** 38 % dvojic švu má poslední jednotku, která na řadě sedmnácti nestojí (`aiin` 2 082, `ar` 1 864, `ain` 1 223, `al` 1 215, `s` 382, `air` 346 …), a pravidlo prevword po nich kolo neotočí. Tři ze šesti nejsilnějších buněk I145 jsou právě v těchto řádcích: `-s` → `aiin` 7,53×, `-air` → `al` 5,88×, `-ar` → `am` 5,28×. **Pravidlo prevword, jak je dnes v kódu, nejsilnější šev otočením vyrobit nemůže.** Tyto buňky může vyrobit jen sdílené otočení dvou sousedních slov nebo dvojice písmen otevřeného textu přes klíč. Pozor, `s` a rodina `a` na kole jsou: `s` jako značka na prstencích 1, 3 a 4, `aiin` a `ar` na prstencích 3 a 4.

## 4. Návrh: přesná podmínka, kontrola, nula, cena, co řekne

Podmínku tak, jak byla zadaná, **nedoporučuju stavět**. Pro úplnost a pro případ, že ji chcete i tak:

- **Podmínka:** program P s pravidlem R (prevword, K, směr) projde, když zisk směsi s jedním klíčem (oddíl 3, bod 3) přes c × směr přebije 19 π-nul i 19 nul se zamíchanými prstenci 3 a 4. Čte se v kanonu (alternativy po výskytu, s háčkem `r`/`s` i bez) přes všech šest podob, ruce 2+3 a ruka 1 zvlášť.
- **Kontrola:** plant ve tvaru rukopisu z `lamac_hruba.planted_lines_by_rule` (msh, insert F 0,7 a 0,8, `--plant-errors` 0,04) místo mého polo-plantu. Projít musí ve všech jazycích.
- **Cena:** ~1 s na program a 5 nul v Pythonu. Po vektorizaci a s 2 × 19 nulami ~3 až 5 s. Pro v1 (27 016 programů závislých na otočení) × 34 variant pravidla je to ~25 až 40 jádro-h, tedy pod den poolu. Levné.
- **Co řekne:** při realistickém pokrytí (G 0,3 → síla ~1/6) „neprošlo“ neznamená nic. Abychom pravý program neztratili, smí filtr řezat jen při G ≥ 0,6, a takové pokrytí rukopis podle všeho nemá (nejlepší turn cover 0,14 až 0,19). Projde-li naopak program na rukopisu, je to kandidát, ne důkaz (oddíl 3, bod 4: pořadí řady dá zisk zadarmo).

**Měřítko, které chtěl RemoteFox:**

| | programů zbyde | dní poolu (~60 míst) |
|---|---|---|
| dnešní celek, v1 (111 859 tabulek; prevword + indikátor × K 0 až 16 × 2 směry = 68 variant; 9 jazyků; cap1) | 100 % | hlavní běh cover ≥ 0,4 ~2,3 h na variantu → ~6,5 dne; doplněk cover 0,2 až 0,4 ~0,7 dne na variantu → ~49 dní; **celkem ~55 dní (40 až 70)** |
| totéž v2 (631 256 tabulek), cap2 ×1,5 až 2 | 100 % | **~300 dní až ~1,7 roku**: to jsou ty „roky“ |
| po podmínce (a) nuly | 100 % | beze změny |
| po podmínce (b) závislost na otočení | 100 % programů, které se dnes hodnotí (= `turn_matters`) | beze změny ve verdiktu; viz 5a |
| po podmínce (c) s prahem, který pravý program při G 0,3 udrží | ~95 až 100 % | beze změny (± cena filtru < 1 den) |
| po (c) s prahem „nad průměrem π“ | ~65 až 70 % | ~37 dní v1 / ~200 dní v2, **ale pravý program by vypadl ~1× ze 3 (2 z 6 plantů pod průměrem π)**; nepřijatelné |

Ceny jsou odhady z výpisů prevword s3b (1 119 tabulek na shard, žíhá se ~33, tedy ~3 %, ~8 s na program; 5 454 úloh za ~13 až 15 h) a ze skillu (doplněk prevword ~4,3 dne na 6 variant). Meze ±30 %.

**Z let na dny šev u programů hrubé síly nezúží**, protože klíč ho pohltí. Na tutéž zeď narazily patro 0 (jednotka písmeno slepá) a I36 (tabulka se stavem slepá pod ~50 % pokrytí).

## 5. Co místo toho (doporučení s cenou)

a) **Provozní úspora, se švem nesouvisí, levná:** v režimu pravidla se `turn_matters` před žíháním nekontroluje (`lamac_hruba.py` ř. 277 až 308 přeskakuje jen podle cover, turn cover a few written). Ve výpisech prevword k0 s3b (15 413 žíhaných) vypadá 10 % programů slepě k otočení (offset 0, turn cover = cover) a berou **24 % času**. Do verdiktu se nepočítají (I143 „bez tabulek“), a přitom se žíhají znovu v každé ze 68 variant. Návrh: tabulku slepou k otočení přeskočit před žíháním, nebo ji žíhat jednou (je to výsledek „bez otočení“). Úspora ~25 % → v1 ~55 → ~42 dní. Kód ~1 h, test bit po bitu na hotovém shardu.

b) **Výzkumný krok, který ze švu opravdu plyne:** pravidlo otočení podle poslední jednotky, která na řadě nestojí. 38 % dvojic a tři ze šesti nejsilnějších buněk (`-s` → `aiin`, `-air` → `al`, `-ar` → `am`) jsou dnes pro prevword mrtvé. Varianta: místo poslední jednotky se hledá na prstenci 4 (kde stojí `aiin`, `ar`, `s` i znaky řady), případně na prstenci 1 (`s`, `ar`), a otočení = poloha té položky. Napřed levná kontrola tvaru: má rukopis v těchto řádcích šev, který jde s polohou na prstenci 4 víc než u π-nuly? To je přepočet I75/I81 v kanonu jen nad těmito řádky, minuty lokálně. Teprve potom jedna rodina hrubé síly s3c s plantem (cena jako jedna varianta prevword: ~2,3 h poolu hlavní běh a ~0,7 dne doplněk na 9 jazyků). Prostor to nezužuje, ale je to jediná rodina pravidel, kterou šev přímo ukazuje.

c) **Šev do skóre klíče, ne do filtru programu** (hypotéza, neověřeno): u programu, který už žíhá, přidat k jazykovému skóre věrohodnost švu přes týž klíč (w z klíče a četností prvních písmen kusů, B_t z tabulky). Šev pak pomáhá klíč najít, místo aby vyřazoval programy. Cena: změna skóre s3c, nová kontrola, ~den práce. Rozhodnutí je na RemoteFoxovi.

## Meze

Prototyp je jen v rukou 2+3, podobě bucket a bez háčku `r`/`s`. Programy jen kruhu 2 (směs) a vzorek dvouvětvových (nosič). Polo-plant přepisuje jen první jednotku, ne celé slovo, a cizí podíl má z rukopisu samého. Nuly jsou po 5 až 10, ne 19. Čísla ceny jsou odhady. Závěr „slepé při G 0,3“ stojí na 6 programech a jedné Zipfově váze. Před jakýmkoli zápisem do FAKTA by to chtělo plant z `planted_lines_by_rule` a 19 nul.
