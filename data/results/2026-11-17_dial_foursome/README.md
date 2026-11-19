# 2026-11-17 dial_foursome

```toml
jmeno = "dial_foursome"
datum = 2026-11-17
co = "Čtyři písmena najednou, každé ve své kopii řady: je kopie znaku, na kterou se písmeno staví, daná pořadím písmene ve čtveřici?"
otazka = "Napíše rodina dvou otočných disků víc slov, když čtvrtiny řady jdou po písmenech dokola (1234, 1432), než když jdou v jiném pořadí?"
mira = "Postup `dial_sweep.py` (písmeno otočí disk značkou na svůj znak řady a opíše se jeden kus); k-té písmeno čtveřice smí stát jen v k-té čtvrtině pořadí. Slova napsaná v řadě od polohy a místa ve čtveřici, kde skončilo slovo před; počet písmen běží přes slova (`on`), nebo začíná s každým slovem (`word`). Lavice čtená jako svůj vysoký znak."
nula = "Ostatní pořadí čtyř různých čtvrtin (stejný počet, stejná volnost): s `on` 6 pořadí, z toho 2 dokola; s `word` 24, z toho 8 dokola. Vedle toho písmeno na kterékoli kopii (strop) a pořadí, která drží jednu čtvrtinu."
kontrola = "Zasazený text psaný jedním postupem pod pořadím 1234, bez chyb: `dial_foursome_plant_*_run.txt`; tests/analysis/test_dial_foursome.py"
skript = "scripts/analysis/kolo/dial_foursome.py"
commit = "viz git log"
verdikt = "ne (jen pro rodinu jednoho nože na disk): pořadí dokola nepíše víc než pořadí křížem, v žádném ze tří rozvržení a při žádném z obou počítání"
vysledek = "Pořadí čtvrtin dokola minus křížem, medián na postup, počet přes slova: `12|3|4` −5,2 slova (výš u 426 z 1 159), `1|2|34` −6,9 (156 z 436), `1|23|4` −9,4 (92 z 268); počet od začátku slova +1,1 / −0,1 / −1,9. Písmeno na kterékoli kopii 559 / 569 / 567,5 slov z 1 135. Zasazený text: pravé pořadí 400 ze 400, nejlepší jiné 223 / 209 / 329."
fakta = ["I336"]
soubory = ["dial_foursome_summary_run.txt", "dial_foursome_plant_12_3_4_run.txt", "dial_foursome_plant_1_2_34_run.txt", "dial_foursome_plant_1_23_4_run.txt", "dial_foursome_on_run.txt", "dial_foursome_word_run.txt", "dial_foursome_1_2_34_on_run.txt", "dial_foursome_1_2_34_word_run.txt", "dial_foursome_1_23_4_on_run.txt", "dial_foursome_1_23_4_word_run.txt", "dial_foursome_sample_1_2_34_run.txt", "dial_foursome_sample_1_23_4_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 17. 11. 2026)"
```

**Otázka.** RemoteFox 17. 11. 2026: „co kdyz se to sifruje tak ze se z kazdy abecedy na kole 2 vezme jedno pismeno, takze budeme delat 4 pismena najednou kazdy ve svym kvadrantu“. Rodina dvou otočných disků z 13. 11. nechávala písmeno stát na kterékoli ze čtyř kopií znaku a slovo pak četla desítkami způsobů. Tady kopii určuje pořadí písmene ve čtveřici, takže písař nemá volbu a čtenář, který počítá, kopii zná. K jeho „nebo s rotacema“ (slova na `q` stojí vedle sebe, `qokar` leží jen nad čtvrtou čtvrtinou) jsou vedle nakresleného rozvržení `12|3|4` dvě, kde se prstenec 1 točí proti řadě: `1|2|34` a `1|23|4`.

**Verdikt: ne, a jen pro tuhle rodinu.** Pořadí dokola píše stejně nebo o pár slov míň než pořadí, která řadu kříží. Rodina má strop známý z I325 (ve čtvrtině nemá každé písmeno vlastní kus; zasazené texty ztratily 14 až 32 % písmen), takže o nápadu mimo ni výsledek neříká nic.

**Čísla** (`dial_foursome_summary_run.txt`; čtyři stránky jeho čtení, 1 135 slov, mediány slov napsaných v řadě přes postupy):

| rozvržení | postupů | kterákoli kopie | dokola, `on` | křížem, `on` | dokola − křížem, `on` | dokola − křížem, `word` |
|---|---|---|---|---|---|---|
| `12|3|4` | 1 159 semínek z 13. 11. | 559 | 281 a 282 | 284 až 285 | −5,2 slova, lepší u 426 | +1,1 slova, lepší u 630 |
| `1|2|34` | 436 vylosovaných | 569 | 304 a 308 | 315 až 321 | −6,9 slova, lepší u 156 | −0,1 slova, lepší u 217 |
| `1|23|4` | 268 vylosovaných | 568 | 301 a 303 | 310 až 311 | −9,4 slova, lepší u 92 | −1,9 slova, lepší u 105 |

- Pevná kopie stojí zhruba polovinu slov při počítání přes slova a tři čtvrtiny při počítání od začátku slova (130 až 153 z 1 135 v `12|3|4`).
- S počtem `word` píšou v `12|3|4` nejvíc pořadí začínající čtvrtou čtvrtinou, dokola i křížem stejně (4123 nejlepší u 98 postupů, 4132 u 103,5): je to `qokar` nad čtvrtou čtvrtinou, ne čtveřice.
- Pořadí dokola je při počtu `on` ve všech třech rozvrženích o 5 až 9 slov pod ostatními. Při dvou střídajících se discích dá pořadí dokola každému disku dvě protilehlé čtvrtiny a pořadí křížem dvě sousední; rozdíl čtu jako tuhle vlastnost stavby, ne jako nález.

**Kontrola.** Text psaný postupem pod pořadím 1234 napíše týž postup pod pravým pořadím celý (400 ze 400) a pod jiným míň: `12|3|4` nejvýš 223 (cizí postupy nejvýš 190), `1|2|34` 209 (cizí 263), `1|23|4` 329 (cizí 331; tady je odstup nejmenší). Písmen bez kusu ve své čtvrtině: 19 %, 32 %, 14 %.

**Meze.**
- Jeden nůž na disk, disky se po písmenu střídají, jeden kus po písmenu: stavba rodiny z 13. 11., ne jeho slovo.
- Pro `1|2|34` a `1|23|4` nejsou semínka z poolu; postupy jsou vylosované (2 000 losů, ponechané ty, které s písmenem na kterékoli kopii napíšou aspoň 0,4 slov v řadě). Práh je volba agentky.
- Poslední řádek výpisů `dial_foursome_on_run.txt` a `dial_foursome_word_run.txt` (nejlepší pořadí dokola proti mediánu všech) je zaujatá míra z první verze skriptu; platí `dial_foursome_summary_run.txt`.
- On téhož dne upřesnil, že písmena kolem netočí („napad byl spis ze proste priradis pismeno, ne ze na nej jedes zobackem“): to zkouší `data/results/2026-11-17_foursome_rays/`.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py run --seeds ../scripts/dial_sweep_seeds.json --count on --out results/2026-11-17_dial_foursome/dial_foursome_on.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py sample --layout '1|2|34' --draws 2000 --least 0.4 --out results/2026-11-17_dial_foursome/dial_foursome_sample_1_2_34.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py run --layout '1|2|34' --seeds results/2026-11-17_dial_foursome/dial_foursome_sample_1_2_34.json --count on --out results/2026-11-17_dial_foursome/dial_foursome_1_2_34_on.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py summary results/2026-11-17_dial_foursome/dial_foursome_on.json
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_foursome.py plant --key 1.4.110.35+60 --turn 1234 --words 400 --others 12
```
