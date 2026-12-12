# Dešifrovací baterie: `box.battery`

RemoteFox 2. 11. 2026: „hodnotiče chceme dva … pak dešifrovací hodnotič; zkusíme dešifrovat reálný text voynicha, testujeme jestli to co z toho vypadne je nějaký evropský jazyk“; „pokud ta baterie testů scoruje výsledek moc dlouho, tak na bruteforce je to nepoužitelné“. Zadání: [wheel_vm2_zadani_2026-10-29.md](../../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md), oddíl „Požadavky 2. 11. 2026“. Šifrovací hodnotič (výstup VM dopředu proti rukopisu) sem nepatří, staví ho jiná agentka.

**Takhle jsem to pochopila:** čtení VM pozpátku dá na každé slovo rukopisu posloupnost míst řady (17 znaků kola 2); baterie se ptá, jestli je za tím středověký evropský jazyk, nejdřív levně (jazyky ve 17 třídách s abecedou položenou od startu), pak dráž (volná záměna znak → latinka, slovník, rozdělení na slova). Každý stupeň má nulu tím samým kódem a čas na kandidáta; další stupeň běží jen na top-k předchozího.

```python
from box.battery import decrypt
reading = decrypt.Reading(sections)        # odstavec -> slovo -> místa řady 0..16, None = skluz (slovo nepřečtené)
values, ways = decrypt.languages(reading)  # A: [odstavce, jazyky] log-poměr proti společnému modelu, nejlepší z 34 abeced
solution = decrypt.solve(reading)          # B: záměna místo -> písmeno latinky + start řady na odstavec
battery = decrypt.measure(reading)         # všechno proti nulám; decrypt.run(reading) = box.result.Result
```

## Testy

Vstup všech: místa řady (0 = `o`, místo 1 řady, …, 16) po slovech a odstavcích. Nula všech: **místa odstavce rozdaná mezi jeho přečtená slova** (`Reading.dealt`: délky slov, skluzy a odstavce drží), týž kód. z = (hodnota − medián nul) / (1,4826 × MAD rozdílů párů nul), jako `lang_power`.

| test | vstup | míra | nula | invariantní proti | čas na kandidáta (f58r ~500 písmen, jedno jádro x86) | k pro první vlnu |
|---|---|---|---|---|---|---|
| 0 (ve VM) | slova rukopisu | Viterbi VM2 s váhami 17 tříd (společný bigram vybraných jazyků) | rozdané jednotky stejným kódem | | viz lamač | všechna nastavení |
| A bigram | místa | log₂ P_L / P_společný ve 17 třídách, abeceda od startu ve 34 polohách (start × směr), nejlepší na odstavec, součet | rozdaná místa | startu a směru abecedy na odstavec | 1,3 ms | všichni kandidáti stupně 0 |
| A trigram | místa | totéž s trigramem (start unigram, první dvojice bigram, dál trigram) | rozdaná místa (`LANGUAGE_NULLS` = 40) | dtto | 2,2 ms | všichni kandidáti stupně 0 |
| B řešič | místa | volná záměna místo → písmeno latinky (23 písmen, písmena se smí opakovat) + start řady na odstavec; skóre log₂ P(latinka) + log₂ P(místo \| písmeno) (kanál homofonů 1/n), trigram plné abecedy bez mezer; souřadnicový výstup přes všech 23 písmen naráz, 20 poruch po 3 místech, 4 restarty | týž řešič na rozdaných místech | záměně (to je jeho smysl) | 2,2 s | 50 |
| C latinka | výstup B | bity na písmeno latinského textu | C nuly B | | 0 (součást B) | 50 |
| d1 izomorfy | místa | podíl slov (≥ 3 místa), jejichž tvar opakování (`ille` = 0 1 1 2) má latinský tvar slovníku (složený do 17 tříd); průměrný log₁₀ počtu tvarů | rozdaná místa | záměně | 1,4 ms (s d3) | všichni kandidáti A, jako síto před B |
| d2 alfagramy | výstup B | podíl slov, jejichž seřazená písmena (17 tříd) jsou alfagram latinského tvaru | B na nulách | přeskládání písmen ve slově | 0,3 ms | 50 |
| d3 počty opakování | místa | podíl slov, jejichž seřazené počty opakování (`ille` = 2 1 1) má latinský tvar | rozdaná místa | záměně i přeskládání | (s d1) | jen ve výpisu: na f58r i na šumu 1,00, nerozlišuje |
| E slova | výstup B slitý na odstavec | rozdělení souvislé latinky na tvary slovníku dynamickým programováním (log₂ podílu tvaru, písmeno mimo tvar −10 bitů): podíl písmen v tvarech ≥ 3 písmena, bity na písmeno | B na nulách | mezerám rukopisu | 3 až 8 ms | 50 |
| F dvojice slov | rozdělení E | podíl sousedních tvarů (oba ≥ 3 písmena), které korpus má jako dvojici | E na nulách | | 0,3 ms (+ 1,7 s jednou načtení korpusu; jen lokálně) | finalisté; na ~100 slovech f58r řídké |

Čísla času z `python -m box.battery time` (2. 11. 2026, x86): plant A bigram 1,29 ms, A trigram 2,16 ms, B 2 183 ms, d1 + d3 1,41 ms, d2 0,30 ms, E 8,32 ms, F 0,29 ms; šum stejně. Levnější řešič vrací méně (zasazená latina 500 písmen, 4 semena): 4 × 20 poruch 2,2 s 1,00 / 1,00 / 1,00 / 1,00; 2 × 8 0,53 s 0,09 až 0,85; 1 × 4 0,15 s 0,07 až 0,40. Proto B jen na top-k a d1 jako levné síto před ním.

Druhá nula `measure(null="words")` (`Reading.dealt_words`, od 17. 11.): přečtená slova úseku celá, v novém pořadí. Co má slovo uvnitř, zůstane, zmizí jen to, co běží přes hranice slov. Čtení rukopisu stojí nad rozdanými místy u každého programu, který čte slova (tuhý vnitřek slov), nad celými slovy jen jazyk. `measure(shifts=False)`: jeden klíč pro všechny úseky, řešič nezkouší start řady na úsek (pro stroj, který posun nemá, a pro mnoho úseků).

Nula `words` je slepá k šifře bez stavu, která drží slovo otevřeného textu jako slovo šifry: nechá řešiči všechny latinské tvary, takže i dokonale přečtená latina slovo za slovo má z kolem nuly (`data/results/2026-11-24_battery_limits/`). Dvě nuly, které takovou šifru vidí (od 24. 11., `data/results/2026-11-24_wordwise_null/`): `measure(null="inside")` (`Reading.shuffled_inside`: místa uvnitř každého slova v novém pořadí; slovo jako množina míst a jeho poloha zůstanou) a `measure(null="chain")` (`Reading.drawn_by_pairs`: každé místo losované podle místa před ním, zvlášť uvnitř slova a přes mezeru, z celého čtení; dvojice míst zůstanou, delší tvary zmizí; délky slov, skluzy a úseky drží). Nad samotnou `inside` stojí i text z řetězu dvojic (C z 9,9, E z 4,2), soudí se proti oběma (nižší z). Šum (rovnoměrný i symboly rukopisu v náhodném pořadí) nestojí nad žádnou z nich, ani když ho napřed proladí hledání řádků symbolů.

## Kontrola (testy `tests/box/battery/test_decrypt.py`)

- Zasazená latina (text plantu mimo modely, 500 písmen, 17 tříd, náhodná permutace na místa, tři odstavce v poměru slov f58r se startem řady 0 / 5 / 11): řešič vrací 1,00 písmen; C z > 5, d2 a E nad nulou; šum stejného tvaru ne.
- Latina položená na řadu od místa 4: test A najde start 4 a jazyk podle z proti nulám je latina (holý poměr vyhraje malý ostrý model, piedmontština; I258).
- Bez kanálu homofonů řešič slil všech 17 míst do `e t s r a` a skóre bylo vyšší než u pravého klíče (−3,14 proti −3,41 bitu na písmeno): samotné P(latinka) slévání odmění, P(místo | písmeno) ho trestá.

## Modely (`models.py`, balík `data/`)

- `languages17.json`: 75 jazyků z `data/period` ve 17 třídách řady, unigram, bigram, trigram (smyčka `f58r_blind.languages.train` + trigram jako `lang_power`, počty + 0,5), uložené jako log₂; při načtení se vybere podmnožina a spočte se proti jejímu společnému modelu. Výchozí `MEDIEVAL` (27): latin, italian, italianmed, northitalian, venetian, lombard, lombardapoc, ligurianapoc, piedmontese, sicilian, sardinian, friulian, romansh, francoitalian, occitan, catalan, castilian, aragonese, leonese, navarro, portuguese, ofr, frm, mhg, enhg, mnd, mdu.
- `latin.json`: latina plné abecedy `abcdefghiklmnopqrstuxyz` (j → i, v w → u), písmena přes hranice slov (bez mezer), unigram, bigram, trigram ze 3 000 000 písmen; slovník tvarů s výskytem ≥ 2 (29 847).
- Vynechané texty: `latin_bacon_secretum_secretorum` (plant) a `enhg_bergrecht_johann_von_gelnhausen_ubersetzer`, jako modely `f58r_blind`.
- Stavba: `cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.battery build` (~2 min).

## Klíč mnoho-na-1 (`many_to_one.py`, od 5. 12. 2026)

Hledání klíče symbol → písmeno, kde víc symbolů (tříd slov, homofonů) smí nést totéž písmeno ze sedmnácti (`box.plaintext.folded17`). Skóre = log₂ P(písmena) trigramem jazyka + kanál homofonů (symbol podle své četnosti mezi symboly písmene); bez kanálu vyhraje klíč, který všechno slije do pár písmen. Hledání má pevný rozpočet (`Budget`: starty, žíhání po jednom tahu, stoupání, kopance) a jádro v C (`many_to_one_native.c` přes `box.native`, po změně zdroje `many_to_one.build()`); `Stream.score` a `Stream.candidates` jsou referenční numpy, proti kterému testy C drží. `apply(key, chains)` přečte jiný úsek nalezeným klíčem, `order_gain` je trigram minus unigram na písmeno (klíč mnoho-na-1 srovná četnosti písmen s jazykem zadarmo, číst se smí jen to, co stojí na dvojicích a výš). Konec je pořád baterie: přečtená písmena jako `Reading` (slovo = jedno místo) do `solve` a `segment`. Zasazená latina s 34 homofony se na 2 000 písmenech vrátí z > 0,9 (`tests/box/battery/test_many_to_one.py`).

## Sčítací klíč (`additive_key.py`, od 7. 12. 2026)

Zvláštní případ klíče mnoho-na-1: slovo je krátký řádek parametrů (kmen a úprava; nebo kmen, předpona, běhy `e`, konec), místo slova na řadě sedmnácti je součet hodnot jeho parametrů mod 17 a písmeno je to, které má abeceda na tom místě. Parametrů je tolik, kolik je kmenů a úprav, ne kolik je tříd slov, takže klíč přečte i dvojici (kmen, úprava), kterou v učení neviděl; slovo s neviděným parametrem vrací `apply` jako −1. Parametr má dosah (`spans`: hodnota −dosah až +dosah, 8 = libovolná).

- Skóre je stejné jako u `many_to_one` (trigram jazyka nad písmeny + kanál homofonů přes třídy = různé řádky parametrů).
- **Pořadí abecedy na řadě se hledá s hodnotami** (tah = prohození dvou míst). Skóre je jazykový model nad písmeny, takže nějaké pořadí hledání držet musí; s omezeným dosahem je pořadí navíc součást hypotézy (která písmena leží v dosahu kmene) a přeznačení hotového čtení ho nevrátí. Řešič baterie pak sedmnáct písmen hotového čtení přeznačí volně jako po `many_to_one`.
- **Hledání má tři stupně** (`Stages`): volný klíč `many_to_one` nad všemi třídami, proložení sčítacího klíče na jeho písmena (C, z tisíců startů přesné jednotlivé tahy), stoupání na plném skóre s kopanci. Žíhání sčítacího klíče z náhodného startu zasazený klíč nenajde (tah jedné hodnoty hne stovkami slov, hledání zamrzne ve směsi); test `test_a_planted_key_comes_back_and_reads_pairs_it_never_saw`.
- Jádro `additive_key_native.c` přes `box.native` (po změně zdroje `additive_key.build()`), `Stream.score` a `agreement` jsou numpy reference pro testy (`tests/box/battery/test_additive_key.py`).


## Nastavení úseku při zmrazeném klíči (`section_key.py`, od 7. 12. 2026)

Vedle `additive_key`: čtenář, který má klíč, ale nezná nastavení odstavce (posun řady, jedna z několika tabulek), zkusí každé a nechá to, pod kterým se úsek čte nejlíp.

- `settled(chains, groups, count, model)`: každá skupina slov (úsek, nebo úseky téhož znaku) vezme jedno z K nastavení; vstup jsou písmena slov pod každým nastavením (K řádků, −1 nepřečtené slovo), hodnota je trigram jazyka přes běhy přečtených slov, nepřečtené slovo stojí `UNREAD` (dvě písmena losovaná ze sedmnácti; při ceně jednoho vyhrávalo na plantech nastavení, které nečte nic). Start po skupinách zvlášť, pak obchůzky do ustálení.
- `language_bits(letters, model)`: ta hodnota pro jeden řetěz.
- `aligned(counts)`: první odhad posunů skupin otáčením četností míst proti součtu ostatních. Na četnostech kotev z kola zasazené posuny nenajde (kotvy stojí na devíti místech řady a otočení se chytá na ten vzor); drží na četnostech skutečných míst.
- `polished(stream, key, model, budget, rng)`: třetí stupeň `additive_key.search` sám, z klíče v ruce (stoupání a kopance).

Testy `tests/box/battery/test_section_key.py`. Používá sonda `workbench/b0/2026-12-07_usek/`.

## Meze

- Slovník a řešič jsou jen latina; ostatní jazyky vidí jen test A.
- d3 nerozlišuje nic (všechny tvary počtů opakování krátkých slov latina má).
- Nulové rozdání drží složení míst odstavce, takže co nese jen složení (frekvence znaků), nula odečte.

## Klíč mnoho-na-1 po skupinách symbolů (`many_to_one_groups.py`, od 8. 12. 2026)

Totéž hledání pro proud, jehož symboly se píšou odděleně po skupinách: slovo, které nese dvě písmena (první třídou kmene, druhé třídou úpravy), jsou dva symboly dvou skupin a písmeno má své homofony mezi kmeny a zvlášť mezi úpravami.

- **Kanál homofonů je na skupinu.** Se společným kanálem `many_to_one` stojí písmeno psané napůl kmeny a napůl úpravami o bit na výskyt víc než písmeno psané jen jednou skupinou, takže hledání táhne ke klíči, kde každé písmeno patří jedné půlce slova (test drží rozdíl přes 0,9 bitu na symbol).
- **`many_to_one.py` a jeho C se nemění** (hotové běhy nesou jejich otisky); nové jádro je `many_to_one_groups_native.c`. S jednou skupinou dává skóre, zisky i nalezený klíč `many_to_one` na číslici (test, i s otiskem starého zdroje).
- **`staged_search`** pro proud s dlouhým ocasem vzácných symbolů (stovky kmenů): napřed `many_to_one.search` jen nad `top` nejčastějšími symboly (ostatní lámou řetěz), pak celý proud od toho klíče s dožíháním z `warm` bitů, výstup a kopance. Žíhání všech symbolů naráz zasazený klíč na dvanácti stranách nenajde, ačkoli má vyšší skóre než to, co najde.
- **Start žíhání v řádu četnosti symbolu.** Tah symbolu viděného třistakrát stojí stovky bitů; `Budget.hot` o pár bitech nechá časté symboly zmrzlé tam, kam je položil náhodný start. Sonda z 8. 12. bere `hot=300`.

## Číslice z úpravy slova (`edit_digits.py`, od 7. 12. 2026)

Slovo → kmen N4 a úprava (předpona, počet `e`, konec bez `e`), úprava → malá číslice, k číslic sousedních slov → jeden symbol pro `many_to_one` (čtení „kmen je nosič, písmeno je rozložené přes úpravy k slov“). `stem`, `edit` jsou pravidlo N4 ze sondy `2026-12-04_kmen` napsané znovu, aby ho směla importovat úloha v poolu. `balanced_bins` dá hodnoty složky do b košů co nejvyrovnaněji podle četností textu (u počtu `e` jen řezy, které drží pořadí). `views(edits)` postaví deset pohledů (`VIEWS`: k = 2 se 4, 6, 8 stavy jako součin košů složek; k = 3 se třemi koši předpony, počtu `e`, konce a součtem mod 3; k = 4 dvojkově) z úprav jednoho textu; pohled je pak pevná funkce slova. `grouped(segments, k, states, phase)` seskupí číslice úseku (řádek, odstavec, stránka) od fáze po k a vrátí i počet slov, která nic nenesou. Testy `tests/box/battery/test_edit_digits.py`.

## Kotva kmene na řadě a běhy sousedů (`stem_runs.py`, od 7. 12. 2026)

Kmen slova jako místo na řadě sedmnácti prstence 2 (čtení „písař nechá prst ležet na nosném kmeni a na slovech za sebou jen nakliká úpravy“). `row_places()` dá místo každého znaku řady z `box.sources.wheel.row` (`p` na místě `f`), `anchor(stem, rule)` místo kotvy kmene podle pravidla zapsaného předem (`tall` první vysoký znak kmene, jinak první znak, který na řadě je; `first`; `last`), `BARE` pro kmen bez znaku řady (`ch`, `sh`, rodina `a`, lavice). Jsou to pravidla čtečky kotva a posun ze 7. 12. (I422), přenesená ze sondy, aby je směla importovat úloha v poolu. `runs(anchors, longest)` rozřeže slova jednoho úseku na běhy sousedů se stejnou kotvou (slovo bez kotvy je vždy samo, delší běh se řeže po `longest`), `same_share(segments)` je podíl sousedů se stejnou kotvou a `length_shares(segments, longest)` podíl slov v bězích délky 1, 2, …. Testy `tests/box/battery/test_stem_runs.py`.

## A key that reads a syllable per symbol (`syllable_key.py`, since 9 Dec 2026)

A symbol (a word of the manuscript, a code of two signs) carries one syllable of the plain text. The hypothesis is an outside reader's of 9 Dec 2026; the component is only a tool.

- **Cut into syllables** `cut(text)` over the seventeen letters of `box.plaintext.folded17`: every vowel is a nucleus, of the consonants between two nuclei the longest legal onset goes to the next syllable (one consonant, or a mute with a liquid), the rest closes the syllable before; the syllables put together are the text, letter for letter. `across` = over the spaces of the language (text without spaces, as the battery reads) / word by word. `parts(syllable)` = onset and rhyme.
- **Model** `trained(language, across, share)`: the syllables that cover `share` of the training text, one symbol for every other, the unigram and bigram of syllables (absolute discounting, backed off to the unigram). `lettered(model, letter model)` gives the same syllables with a bigram read from the letter trigram across the border of two syllables and normalised over the inventory (no learned transitions of syllables). Without the normalising a short syllable is cheaper than a long one and the key falls to syllables of one letter.
- **Key** `catalogue(model)` (one map symbol -> syllable, homophones) or `structured(model)` (two maps: stem -> onset, the empty one among them, edit -> rhyme; a syllable the language does not have is "other").
- **Score** = log2 P(syllables) by the bigram along the chains + the channel of homophones per map (as `many_to_one`).
- **Search** `search`: annealed Gibbs sampling (a symbol at a time, the exact gain of every value at once), then climbing; two stages (the `top` commonest symbols first). A structured key goes through a catalogue of its commonest pairs (`through_catalogue`): the syllables of the catalogue vote for the onset of a stem and the rhyme of an edit. Neither map can be found alone: the order of the rhymes alone carries 0.08 bit a syllable, of the onsets alone 0.10, the two together 0.81.
- `apply(key, chain, model, layout)` reads another stretch (-1 a symbol without a value), `letters_of` spells the syllables for `decrypt.Reading`, `order_gain` is bigram minus unigram per syllable: what stands on the order of the syllables across their borders. **C and E of the battery on the spelled stream do not see it by themselves**: two thirds of the letter trigrams of a text of syllables lie inside a syllable and stay when the words are shuffled.

Tests `tests/box/battery/test_syllable_key.py`. Used by the probe `workbench/b0/2026-12-09_slabiky/`.
