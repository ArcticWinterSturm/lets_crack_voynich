# 2026-11-14 dial_alphabets

```toml
jmeno = "dial_alphabets"
datum = 2026-11-14
co = "Podmínka čitelné šifry pro rodinu dvou otočných disků, na kole samém: má každé písmeno vlastní kus, když značky drží svou čtvrtinu?"
otazka = "Existuje v rodině dvou otočných disků (jeden nůž na disk) postup, u kterého každý ze 17 znaků řady opíše při každé poloze druhého disku kus, který neopíše žádný jiný znak?"
mira = "Pro část disku a dvojici značek (`dial_sieve.parts_of`, `dial_pairs`), značky na středech znaků: při každé poloze druhého disku v jedné čtvrtině podíl ze 17 písmen disku v jedné čtvrtině, která opíšou kus (`written`) a která opíšou kus, jaký tam neopíše jiné písmeno (`own`), pro každou dvojici čtvrtin. Disky se v té podmínce nepotkávají, takže celý tvar `dial_sweep.py` (20 dvojic značek × 320 částí prstence 3 × 328 částí prstence 4 = 2 099 200 postupů) jsou dvojice částí; postup dostane svou nejlepší dvojici čtvrtin, kde je menší z obou `own` největší."
nula = "Všechny zvláštní znaky jako značky na vylosovaných úhlech (`--marks-draw N`, 3 losy)."
kontrola = "tests/analysis/test_dial_alphabets.py; text žádný, počítá se kolo"
skript = "scripts/analysis/kolo/dial_alphabets.py"
commit = "viz git log"
verdikt = "ne: žádný postup tvaru nedá každému písmenu vlastní kus; nejvýš 12 ze 17, a značky na vylosovaných úhlech dají aspoň tolik (kolo je na nich nebo pod nimi)"
vysledek = "Z 2 099 200 postupů má podíl písmen s vlastním kusem (menší z obou disků, nejlepší dvojice čtvrtin) aspoň 0,8 žádný, aspoň 0,7 jich má 18 (nejvíc 0,706 = 12 ze 17), aspoň 0,5 jich má 180 877. Po discích: prstenec 3 nejvýš 0,706 (5 částí a značek z 6 400 má ≥ 0,7), prstenec 4 nejvýš 0,706 (72 z 6 560). Značky na vylosovaných úhlech: ≥ 0,8 žádný, ≥ 0,7 má 84, 87 a 21, ≥ 0,5 má 185 044, 179 170 a 179 745; nejvíc 0,765, 0,706 a 0,765."
fakta = ["I325", "I326"]
soubory = ["dial_alphabets_run.txt", "dial_alphabets_marks1_run.txt", "dial_alphabets_marks2_run.txt", "dial_alphabets_marks3_run.txt", "dial_alphabets_pairs_run.txt", "dial_alphabets_pairs_marks1_run.txt", "dial_alphabets_pairs_marks2_run.txt", "dial_alphabets_pairs_marks3_run.txt", "dial_alphabets_pairs_whole.json", "dial_alphabets_pairs_whole_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 14. 11. 2026)"
```

**Otázka.** Zasazený text (`data/results/2026-11-14_dial_plant/`) ukázal, že rodina „písmeno staví značku svého disku na znak řady, značka řeže kus“ je pro vlastního čtenáře čitelná jen tehdy, když je čtvrtina, ve které značka stojí, stav, který čtenář zná, a pak 40 až 60 % písmen nemá v dané čtvrtině žádný kus. RemoteFox 22. 10. 2026: knihu psalo a četlo pět písařů; 2. 11. 2026: „pokud je pod tím mezera, můžeme to celé zahodit“. Šifra téhle rodiny tedy potřebuje, aby ve čtvrtinách, ve kterých pracuje, každé písmeno opsalo kus a žádná dvě písmena tentýž. To je podmínka na kole samém, bez textu, a jde spočítat přes celý tvar z 13. 11. přesně, protože disky se v ní nepotkávají.

**Verdikt: ne.** Žádný z 2 099 200 postupů (jeden nůž na disk) nedá každému ze 17 písmen vlastní kus, ani ve své nejlepší dvojici čtvrtin. Nejlepší dají vlastní kus 12 písmenům ze 17 (0,706); nad 0,8 není žádný. Kolo se značkami na vylosovaných úhlech dá aspoň tolik (nejvíc 0,765 = 13 ze 17 ve dvou losech ze tří, a nad 0,7 má 84, 87 a 21 postupů proti 18 u kola): kolo, jak je nakreslené, není nad losy v žádném řádku, takže zvláštní znaky nejsou rozmístěné tak, aby tahle rodina měla úplnou abecedu. Je to „ne“ z konstrukce, nezávislé na textu: jako šifra, kterou čtenář se stejným kolem přečte jedním způsobem, tenhle tvar nefunguje.

**Čísla** (`dial_alphabets_run.txt`; značky na středech znaků). Podíl písmen s vlastním kusem, postupů aspoň s tolika:

| | ≥ 1,00 | ≥ 0,95 | ≥ 0,90 | ≥ 0,80 | ≥ 0,70 | ≥ 0,50 |
|---|---|---|---|---|---|---|
| kolo, jak je (2 099 200 postupů) | 0 | 0 | 0 | 0 | 18 | 180 877 |
| značky na vylosovaných úhlech, los 1 | 0 | 0 | 0 | 0 | 84 | 185 044 |
| los 2 | 0 | 0 | 0 | 0 | 87 | 179 170 |
| los 3 | 0 | 0 | 0 | 0 | 21 | 179 745 |

Po discích, kolo jak je: prstenec 3 (6 400 částí a dvojic značek) ≥ 0,7 má 5, ≥ 0,5 má 1 983; prstenec 4 (6 560) ≥ 0,7 má 72, ≥ 0,5 má 1 953. Nejlepší části mají pevnou značku (znak řady nebo zobáček prstence 1), která řeže prstenec disku: „znak pod `171` řady na prstenci 3“ (0,706), „kus za `169v` řady na prstenci 4“ (0,706).

**Na písmenech** (výpočet v chatu agentky kola, příkaz nemá): která písmena vlastní kus nemají, se liší část od části (`o d x k 171`; `o l r k 169v e`; `d r k m 170`; `r v m f 170`) a jsou mezi nimi běžná písmena textu. Nejsou to zvláštní znaky řady, takže z toho neplyne, že by abeceda byla menší než 17.

**Dva nože na disk, druhý jako náhrada** (`pairs`, doplněno 14. 11. 2026 večer; `dial_alphabets_pairs_run.txt`, tři losy nuly `dial_alphabets_pairs_marksN_run.txt`). RemoteFox 8. 11. 2026 10:42:51: „pokud je tady v tomhle kruhu u zobacku neco, tak beres jednotlivy znaky. pokud ne, tak opisujes pravou cast. pokud jo, tak vynechas znak“; 14. 11. 2026: „pokud chces tak to muzes testovat“. V nejprostší podobě: písmeno dá kus první části, a když ta při dané poloze nic neuřízne, kus druhé. Pro každou uspořádanou dvojici částí disku a dvojici značek (2 048 000 pro prstenec 3, 2 151 680 pro prstenec 4) podíl písmen s vlastním výstupem v nejlepší dvojici čtvrtin:

| | prstenec 3: 17 ze 17 | ≥ 0,90 | prstenec 4: 17 ze 17 | ≥ 0,90 |
|---|---|---|---|---|
| kolo, jak je | 310 | 4 645 | 264 | 3 636 |
| značky na vylosovaných úhlech, los 1 | 455 | 4 680 | 676 | 4 622 |
| los 2 | 330 | 5 005 | 684 | 4 483 |
| los 3 | 315 | 4 830 | 880 | 5 260 |

Úplné abecedy tedy s druhým nožem existují (s jedním žádná), ale kolo jich nemá víc než značky na vylosovaných úhlech; na disku prstence 4 jich má míň než každý los. A všech 574 úplných dvojic je bez nože mezi oběma otočnými disky (`dial_alphabets.py whole`, `dial_alphabets_pairs_whole_run.txt`): kus u nich závisí na poloze jediného disku, je to pevná tabulka písmeno → kus pro každý disk, tedy tvar, který vylučuje I299 a jeho pravidlo z 26. 10. proti statickému kódovníku. Části s nožem mezi disky, jediné, u kterých kus závisí na obou discích (72 z 320 a 72 z 328 částí), úplnou abecedu nedají ani s náhradou. Z úplných dvojic jde složit 4 092 postupů (dvojice pro každý disk pod týmiž značkami, úplné v téže dvojici čtvrtin, `dial_alphabets_pairs_whole.json`); na textu zkoušené nejsou. Spojení `--join both` (oba kusy za sebou) puštěné není.

**Meze.** Jeden nůž na disk (tvar 4,2 milionu postupů z 13. 11.; pořadí disků ve slově tu nehraje roli, proto 2,1 milionu). Z postupů s víc částmi na disk je počítaná jen náhrada (oddíl výš); volná volba mezi částmi (růst z 13. 11.) ne. Značka na středu znaku; podoba se značkou kdekoli na znaku (`--on sign`) puštěná není. Podmínka je nutná pro čitelnou šifru téhle rodiny, o jiných rodinách neříká nic.

**Příkazy** (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_alphabets.py run > results/2026-11-14_dial_alphabets/dial_alphabets_run.txt`; s `--marks-draw N` pro N = 1, 2, 3 do `dial_alphabets_marksN_run.txt`.
