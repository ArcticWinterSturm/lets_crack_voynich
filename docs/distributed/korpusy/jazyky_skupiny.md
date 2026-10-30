# JAZYKY — srovnávací texty

Generováno skriptem `scripts/tools/corpus_table.py` ze složky `data/period/` (z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/tools/corpus_table.py`). Ručně needitovat.

Celkem 88 jazykových skupin, 677 textů, 40.4 milionu slov. Skupina = všechno před prvním podtržítkem v názvu souboru.

- **Skeny po jednotlivých textech** (`lm_scan.py`, `burst_scan.py`) berou každý text s aspoň 12000 slovy; sloupec „do skenů“.
- **Vzorky po skupinách** (`period_battery.load_period_samples`: `ending_typology.py`, `parts_hmm.py`, `bruteforce.py`) berou 30 000 slov na skupinu, stejný díl z každého díla, v kusech po 2 000 slovech.
- Zdroje, edice a čistota jednotlivých textů jsou v manifestech `data/period/MANIFEST_<název>.md` (sloupec „manifest“).
- Starší jednotlivé texty mimo tuhle sadu (první večer): `data/italian_boccaccio.txt`, `latin_caesar.txt`, `spanish_lucanor.txt`, `czech_dalimil.txt`, `czech_babicka.txt`, `german_ackermann.html.txt`, `hungarian.txt`, `finnish.txt`, `basque_gero.txt`, `occitan.txt`, `catalan.txt`, `hebrew.txt`, `arabic.txt`; lidský gibberish `data/gibberish/`.

| skupina | jazyk | textů | slov | do skenů | písmo | manifest | poznámka |
|---|---|---|---|---|---|---|---|
| `castilian` | kastilština | 63 | 6 369 806 | 62 | latinka | iberia | z velké části lékařství a herbáře |
| `arabic` | arabština | 20 | 3 366 095 | 20 | arabské | orient | lékařství, herbáře, cestopisy; OpenITI |
| `me` | střední angličtina | 33 | 3 257 600 | 32 | latinka | north |  |
| `aragonese` | aragonština | 15 | 2 973 144 | 15 | latinka | iberia |  |
| `hebrew` | hebrejština | 17 | 2 268 747 | 17 | hebrejské | orient |  |
| `enhg` | raně nová horní němčina | 98 | 1 668 540 | 73 | latinka | north |  |
| `portuguese` | portugalština | 14 | 1 260 033 | 13 | latinka | iberia | část modernizovaná |
| `mdu` | střední nizozemština | 13 | 1 214 654 | 9 | latinka | north |  |
| `italian` | italština (toskánština) | 18 | 1 188 839 | 14 | latinka | candidates, italianmed, italic |  |
| `oldczech` | stará čeština | 90 | 1 070 061 | 40 | latinka | north | Vokabulář webový ÚJČ — JEN OSOBNÍ UŽITÍ, NEŠÍŘIT |
| `tibetan` | klasická tibetština | 3 | 842 513 | 3 | latinka | exotic | Wylie po slabikách; překlady ze sanskrtu, lékařské svazky |
| `occitan` | okcitánština | 22 | 837 662 | 9 | latinka | candidates, italic | včetně herbářů a receptářů |
| `persian` | perština | 8 | 740 032 | 8 | arabské | orient |  |
| `judeocastilian` | židovská kastilština | 4 | 662 367 | 4 | latinka | iberia |  |
| `catalan` | katalánština | 6 | 656 866 | 5 | latinka | italic |  |
| `latin` | latina | 25 | 649 188 | 20 | latinka | italic | z velké části lékařství a astrologie |
| `mhg` | střední horní němčina | 47 | 618 400 | 30 | latinka | north |  |
| `maltese` | maltština | 2 | 585 008 | 2 | latinka | mediterranean | MODERNÍ NÁHRADA: abecedně seřazené věty, ne souvislý text |
| `chinese` | klasická čínština | 4 | 518 865 | 4 | latinka | exotic | pinyin, 1 slabika = 1 slovo, tón jako řecké písmeno na konci; včetně herbáře a lékařství |
| `venetian` | benátština | 11 | 460 857 | 6 | latinka | candidates |  |
| `frm` | střední francouzština | 5 | 436 409 | 5 | latinka | north |  |
| `berber` | berberština (kabylština, tašelhit, tuaregština) | 3 | 422 080 | 3 | latinka | mediterranean | MODERNÍ NÁHRADA: překlady Bible 20.–21. st. |
| `lombard` | lombardština | 7 | 374 877 | 6 | latinka | apocope, candidates |  |
| `hawaiian` | havajština | 1 | 249 993 | 1 | latinka | exotic | bible 19. st.; délky samohlásek neznačeny |
| `vietnamese` | vietnamština | 3 | 248 225 | 3 | latinka | exotic | Telex, tón jako poslední písmeno slabiky; verš c. 1815–1850 + moderní próza |
| `greek` | řečtina (byzantská, Dioskoridés) | 2 | 240 391 | 2 | řecké | mediterranean, orient |  |
| `maori` | maorština | 1 | 233 171 | 1 | latinka | exotic | bible 19. st.; délky samohlásek neznačeny |
| `albanian` | albánština | 3 | 231 961 | 3 | latinka | mediterranean | Buzuku 1555, Bogdani 1685 — nejstarší dostupné, mimo období; licence TITUS: jen soukromá analýza |
| `basque` | baskičtina | 3 | 216 624 | 2 | latinka | mediterranean | Etxepare 1545, Leizarraga 1571, Axular 1643 — mimo období |
| `northitalian` | severoitalské texty (janovština, piemontština, padovština) | 8 | 216 489 | 5 | latinka | apocope, candidates |  |
| `judeoarabic` | židovská arabština (hebrejským písmem) | 2 | 215 405 | 2 | hebrejské | orient |  |
| `greekvern` | lidová středověká řečtina | 8 | 211 815 | 2 | řecké | mediterranean | 12.–15. st. |
| `pali` | páli | 2 | 210 706 | 2 | latinka | exotic | premoderní próza |
| `yoruba` | jorubština | 1 | 209 526 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible); tóny jako písmena |
| `hungarian` | stará maďarština | 7 | 208 374 | 6 | latinka | mediterranean | c. 1440–1508, původní pravopis |
| `armenian` | arménština | 4 | 205 136 | 4 | arménské | mediterranean | Heratsi 1184 (lékařství) + starší klasika |
| `tagalog` | tagalog | 1 | 198 084 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `italianmed` | italské lékařské a herbářové texty | 18 | 197 167 | 6 | latinka | italianmed |  |
| `welsh` | střední velština | 4 | 189 473 | 3 | latinka | exotic | včetně lékařského Meddygon Myddfai; mutace značené jen zčásti, spolehlivější je modernizovaná edice; licence: jen soukromě |
| `ocs` | staroslověnština | 3 | 187 523 | 3 | cyrilice | mediterranean | 11. st. |
| `hausa` | hauština | 1 | 185 294 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `nahuatl` | nahuatl | 2 | 184 035 | 1 | latinka | exotic | Cantares 16.–17. st. + MODERNÍ NÁHRADA (bible) |
| `romani` | romština | 1 | 183 282 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `aljamiado` | aljamiado (španělština psaná arabským písmem, zde přepis latinkou) | 1 | 171 330 | 1 | latinka | iberia |  |
| `irish` | irština (střední a raně nová) | 4 | 166 642 | 4 | latinka | exotic | herbář 1415, Rosa Anglica, Táin ve dvou verzích (ne nezávislé); spojka ocus psaná & chybí |
| `navarro` | navarrština | 2 | 161 617 | 2 | latinka | iberia |  |
| `sanskrit` | sanskrt (se sandhi) | 3 | 146 851 | 3 | latinka | exotic | lékařství (Vágbhata, Čaraka) a Paňčatantra; přepis jen písmeny |
| `polish` | polština | 2 | 145 540 | 1 | latinka | north | OCR |
| `swahili` | svahilština | 1 | 139 226 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `finnish` | finština | 1 | 134 021 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `ofr` | stará francouzština | 3 | 126 106 | 3 | latinka | north |  |
| `leonese` | leonština | 1 | 125 103 | 1 | latinka | iberia |  |
| `estonian` | estonština | 1 | 124 502 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `coptic` | koptština (bohairská) | 1 | 122 956 | 1 | koptské | mediterranean | Nový zákon; starý překlad užívaný v období |
| `lithuanian` | litevština | 1 | 119 051 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `kannada` | kannadština | 1 | 117 651 | 1 | latinka | exotic | MODERNÍ NÁHRADA; náhodné mezery uvnitř slov |
| `quechua` | kečuánština | 1 | 116 861 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `xhosa` | xhoština | 1 | 110 618 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `korean` | korejština | 1 | 110 089 | 1 | latinka | exotic | MODERNÍ NÁHRADA, mechanická romanizace |
| `syriac` | syrština | 1 | 109 720 | 1 | syrské | mediterranean | Pešitta, bez interpunkce |
| `romansh` | rétorománština | 2 | 103 644 | 2 | latinka | apocope | 16. st., OCR |
| `telugu` | telugština | 1 | 102 902 | 1 | latinka | exotic | MODERNÍ NÁHRADA; náhodné mezery uvnitř slov |
| `manx` | manština | 1 | 100 102 | 1 | latinka | exotic | bible 18. st. |
| `amharic` | amharština | 1 | 99 903 | 1 | etiopské | exotic | MODERNÍ NÁHRADA (bible) |
| `oldnorse` | stará severština (Njálova sága) | 1 | 99 874 | 1 | latinka | exotic | c. 1280 v moderním islandském pravopise |
| `zulu` | zulština | 1 | 97 638 | 1 | latinka | exotic | MODERNÍ NÁHRADA (bible) |
| `breton` | bretonština | 1 | 89 317 | 1 | latinka | exotic | MODERNÍ NÁHRADA (1906) |
| `francoitalian` | franko-italština | 3 | 83 242 | 2 | latinka | candidates | verš, OCR |
| `croatian` | chorvatština (čakavština, Dalmácie) | 6 | 74 626 | 3 | latinka | mediterranean | 1288–1556 |
| `tamil` | tamilština | 3 | 67 248 | 2 | latinka | exotic | premoderní verš; dělení slov metrické, nejslabší skupina |
| `ligurianapoc` | ligurština (janovské texty s odpadlými koncovými samohláskami) | 2 | 59 399 | 1 | latinka | apocope |  |
| `gothic` | gótština (Wulfila) | 1 | 56 344 | 1 | latinka | exotic | 4. st. |
| `turkish` | stará anatolská turečtina | 3 | 55 154 | 2 | latinka | mediterranean | přepis latinkou; Dede Korkut ve dvou rukopisech = ne nezávislé vzorky |
| `geez` | ge'ez (etiopština) | 3 | 53 534 | 3 | etiopské | mediterranean | Genesis, Exodus, Žalmy |
| `sicilian` | sicilština | 3 | 48 888 | 1 | latinka | mediterranean | 13.–15. st., OCR |
| `malay` | klasická malajština | 2 | 47 196 | 2 | latinka | exotic | OCR, klitiky s pomlčkou oddělené |
| `mnd` | střední dolní němčina | 1 | 44 728 | 1 | latinka | north | jedno dílo |
| `mongolian` | střední mongolština (Tajná kronika) | 1 | 36 685 | 1 | latinka | exotic | 13. st.; přípony za pomlčkou se čtou jako samostatná slova |
| `sardinian` | sardinština | 1 | 32 976 | 1 | latinka | apocope |  |
| `oldenglish` | stará angličtina | 2 | 26 799 | 2 | latinka | exotic | 9.–11. st. |
| `georgian` | gruzínština | 1 | 24 331 | 1 | gruzínské | mediterranean | Rustaveli c. 1200, verš |
| `friulian` | furlanština | 1 | 20 664 | 1 | latinka | apocope |  |
| `gaelic` | skotská gaelština | 1 | 15 823 | 1 | latinka | exotic | MODERNÍ NÁHRADA, krátké |
| `manchu` | mandžuština | 1 | 14 988 | 1 | latinka | exotic | tři krátké romanizace slepené, překlady |
| `cornish` | kornština | 1 | 10 167 | 0 | latinka | exotic | c. 1400; jen 10 tisíc slov — pod hranicí skenů |
| `lombardapoc` | starolombardština s odpadlými koncovými samohláskami | 2 | 9 695 | 0 | latinka | apocope |  |
| `piedmontese` | piemontština | 1 | 5 290 | 0 | latinka | apocope |  |
| `cuman` | kumánština (Codex Cumanicus) | 1 | 4 365 | 0 | latinka | mediterranean | jen 4 tisíce slov — pod hranicí skenů |

## Na co si dát pozor

- Moderní náhrady (maltština, berberština) a texty mimo období (albánština, baskičtina) slouží jen k rozšíření typologie, ne jako dobový kandidát.
- Biblické překlady (berberština, koptština, syrština, ge'ez, část maďarštiny, staroslověnštiny a baskičtiny) mají společný obsah → nejsou obsahově nezávislé.
- Vzorek skupiny slepený z více děl kolísá víc než jednotlivý text (jiný pravopis, jiné téma každých 2 000 slov) — u měr rovnoměrnosti používat jednotlivé texty.
- Chybí: neapolština, andaluská hovorová arabština, sahidská koptština, stará gruzínská próza, japonština (nenalezen segmentovaný text), čagatajština, grónština.
- Exotické skupiny (`MANIFEST_exotic.md`) jsou tu kvůli typologii, ne kvůli historické pravděpodobnosti; přepisy jen písmeny (tóny, délky a tečky pod písmenem jako přidaná písmena) jsou popsané v manifestu.
