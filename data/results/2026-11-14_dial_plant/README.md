# 2026-11-14 dial_plant

```toml
jmeno = "dial_plant"
datum = 2026-11-14
co = "Zasazený text pro rodinu dvou otočných disků (kolo `12|3|4`, písmeno staví značku svého disku na znak řady, značka řeže kus): text psaný jedním postupem rodiny a na něm síta z 13. a 14. 11."
otazka = "Najdou síta postup, který text napsal, a přečte ho jeho vlastní čtenář?"
mira = "Text: písmena jsou znaky řady tažené s nestejnými vahami (bez jazyka, síta nemají klíč), 2 až 4 na slovo, disky se střídají; kopie znaku volná (kterákoli, kde je kus), nebo daná čtvrtinou, ve které značka stojí, a čtvrtina značky prstence 3 se posune na každém dvacátém slově (to, čím by byla lavice); značka kdekoli na znaku, nebo na středu; 1 100 slov. Na něm: (1) `dial_sweep.scored` pravého postupu a 100 jiných postupů ze semínek; (2) počet čtení slova pro čtenáře pravého postupu, i se známou čtvrtinou; (3) `dial_quarters` na označených slovech, pravý postup a 12 jiných; (4) `bench_letter` na písmenech z míst 7, 11, 9 řady ukázaných jako v lavici."
nula = "Je to kontrola k I314 až I323; nuly jsou uvnitř jednotlivých sít."
kontrola = "tests/analysis/test_dial_plant.py"
skript = "scripts/analysis/kolo/dial_plant.py"
commit = "viz git log"
verdikt = "síta fungují: pravý postup najdou podle pokrytí, stav čtvrtiny i písmeno v lavici vidí; podmínka „čtenář čte jedním způsobem“ při volné kopii znaku splnit nejde ani pravým postupem"
vysledek = "Čtyři postupy × volná kopie / stav × značka kdekoli / na středu, 16 textů. Pravý postup napíše vždy 1 100 slov z 1 100; nejlepší ze 100 jiných 407 až 996, jen u `15.4.183.66` napíše všechno i 3 až 43 jiných (dvojčata). Jedním způsobem čte vlastní čtenář při volné kopii 0 až 32 % slov; se čtvrtinou jako stavem, známou čtenáři, a značkou na středu 27 %, 99,7 %, 82,5 % a 27 %, ale 40 až 60 % písmen pak nemá kus. `dial_quarters`: pravý postup z +13 až +18 (`next`) a +8 až +16 (`set`); u tří postupů ze čtyř ho vidí i všech 12 jiných postupů. `bench_letter`: podíl nejvýš 0,01 u 48 z 64 případů, nejvýš 0,0012 u 35."
fakta = ["I324"]
soubory = ["dial_plant_table_run.txt", "dial_plant_free_sign_1.4.110.35+60_run.txt", "dial_plant_free_sign_15.4.183.66_run.txt", "dial_plant_free_sign_5.3.19.86_run.txt", "dial_plant_free_sign_5.4.9.65_run.txt", "dial_plant_free_middle_1.4.110.35+60_run.txt", "dial_plant_free_middle_15.4.183.66_run.txt", "dial_plant_free_middle_5.3.19.86_run.txt", "dial_plant_free_middle_5.4.9.65_run.txt", "dial_plant_state_sign_1.4.110.35+60_run.txt", "dial_plant_state_sign_15.4.183.66_run.txt", "dial_plant_state_sign_5.3.19.86_run.txt", "dial_plant_state_sign_5.4.9.65_run.txt", "dial_plant_state_middle_1.4.110.35+60_run.txt", "dial_plant_state_middle_15.4.183.66_run.txt", "dial_plant_state_middle_5.3.19.86_run.txt", "dial_plant_state_middle_5.4.9.65_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 14. 11. 2026)"
```

**Otázka.** RemoteFox 13. 11. 2026: „chci mit potvrzene ze to budeme schopni najit kdyz to najdeme, tzn ze tooly fakt funguji a k necemu jsou“. Rodina dvou otočných disků šla 13. 11. do poolu (4,2 milionu postupů a růst) a 14. 11. přes `dial_quarters` a `bench_letter` bez zasazeného textu; každé její „ne“ (I314 až I323) proto bylo slabé. Tady je text napsaný jedním postupem rodiny a na něm tatáž síta. Texty jsou čisté, bez chyb písaře (RemoteFox 13. 11.: „zadny 4% chyb pisare“).

**Verdikt.** Síta fungují tam, kde měří pokrytí, stav a písmeno. Nefunguje jedna podmínka, kterou jsem 13. 11. do síta dala: „čtenář čte slovo jedním způsobem“ při písmenu na kterékoli ze čtyř kopií znaku. Tu nesplní ani postup, který text napsal.

**Čísla** (`dial_plant_table_run.txt`; 1 100 slov; „jiné“ = 100 postupů ze semínek z 13. 11.; čtení = podíl slov s jediným čtením a medián počtu čtení):

| postup | kopie | značka | písmen bez kusu | nejvíc u jiných | jiných, co napíšou vše | jedno čtení, medián | se známou čtvrtinou |
|---|---|---|---|---|---|---|---|
| `1.4.110.35+60` | volná | na znaku | 0,000 | 734 | 0 | 0,010, 120 | |
| `1.4.110.35+60` | volná | střed | 0,021 | 713 | 0 | 0,075, 17 | |
| `1.4.110.35+60` | stav | na znaku | 0,261 | 839 | 0 | 0,025, 68 | 0,099, 16 |
| `1.4.110.35+60` | stav | střed | 0,398 | 907 | 0 | 0,111, 17 | 0,270, 6 |
| `15.4.183.66` | volná | na znaku | 0,000 | 1 100 | 3 | 0,041, 18 | |
| `15.4.183.66` | volná | střed | 0,000 | 1 100 | 21 | 0,324, 2 | |
| `15.4.183.66` | stav | na znaku | 0,277 | 1 100 | 20 | 0,077, 5 | 0,300, 2 |
| `15.4.183.66` | stav | střed | 0,471 | 1 100 | 43 | 0,775, 1 | 0,997, 1 |
| `5.3.19.86` (ř. 5) | volná | na znaku | 0,059 | 984 | 0 | 0,168, 6 | |
| `5.3.19.86` | volná | střed | 0,066 | 996 | 0 | 0,293, 3 | |
| `5.3.19.86` | stav | na znaku | 0,492 | 922 | 0 | 0,436, 2 | 0,557, 1 |
| `5.3.19.86` | stav | střed | 0,605 | 943 | 0 | 0,464, 2 | 0,825, 1 |
| `5.4.9.65` (po znaku) | volná | na znaku | 0,000 | 410 | 0 | 0,000, 189 | |
| `5.4.9.65` | volná | střed | 0,004 | 446 | 0 | 0,007, 26 | |
| `5.4.9.65` | stav | na znaku | 0,005 | 407 | 0 | 0,000, 119 | 0,009, 13 |
| `5.4.9.65` | stav | střed | 0,525 | 666 | 0 | 0,046, 7 | 0,271, 2 |

Pravý postup napíše ve všech 16 textech 1 100 slov z 1 100.

**Co to říká o sítech.**

- **Pokrytí (I314, I317):** pravý postup napíše svůj text celý, jiné postupy nejvýš 37 až 91 %; jen `15.4.183.66` má mezi semínky dvojčata, která napíšou taky všechno. Na rukopisu napíšou tytéž čtyři postupy 722, 460, 327 a 951 slov z 1 135 (64 %, 41 %, 29 % a 84 %; sloupec „ceiling“ v `data/results/2026-11-14_dial_quarters/dial_quarters_keys_run.txt`, každé slovo z volné polohy). Ve várce z 13. 11. ale napíše nejvíc 0,998 slov rukopisu postup, jehož písmena čtenář rozezná pod 0,5 (`2026-11-13_dial_sieve/dial_sweep_run.txt`, I314), takže samo pokrytí rukopis od rodiny neodliší; „ne“ v I314 stojí na pokrytí spolu s rozeznatelností písmen (slov v řadách aspoň 0,7 a rozeznatelných písmen aspoň 0,5; na rukopisu to nesplnil žádný postup). Rozeznatelnost je vlastnost postupu a kola, ne textu: `1.4.110.35+60` a `15.4.183.66` mají 0,94, `5.3.19.86` 0,76, `5.4.9.65` 0,32. Na zasazených textech tu podmínku pravý postup splní ve 12 textech ze 16 (všechny texty prvních tří postupů) a v 10 z nich ji splní i 98 až 100 ze 100 jiných semínek; u dvou textů psaných `1.4.110.35+60` s volnou kopií jen pravý postup. Nesplní ji ve čtyřech textech psaných `5.4.9.65`, který rozeznatelná písmena nemá; tam síto ze své definice mlčí. „Ne“ v I314 tedy kontrolou prošlo pro postupy s rozeznatelnými písmeny: text psaný takovým postupem by síto z 13. 11. poznalo. Pozor na druhý směr: nepravý postup napíše až 91 % cizího textu téže rodiny, takže 84 % na rukopisu neříká, že by rukopis rodině byl blízko.
- **Čtení jedním způsobem (I314, I315, I318):** při volné kopii znaku čte vlastní čtenář jedním způsobem 0 až 32 % slov. Rukopis měl pod týmiž postupy 38 %, 29 % a 5 % (13. 11., `dial_sweep.py readings`), tedy stejně jako zasazené texty. Tahle podmínka nic nerozlišuje a pravý postup by ji nesplnil; věta „žádný postup nepíše slova a zároveň nejde číst“ je vlastnost rodiny, ne nález o rukopisu.
- **Čitelná je rodina jen se stavem.** Když je kopie dána čtvrtinou, čtenář čtvrtinu zná a značka se staví na střed znaku, čte `15.4.183.66` jedním způsobem 99,7 % slov a program z ř. 5 82,5 %. V dané čtvrtině ale 47 % a 60 % písmen nemá žádný kus. Je to výměna: buď postup napíše každé písmeno a čtení je mnohoznačné, nebo je čtení jednoznačné a polovina písmen nejde napsat. Podmínka, kterou pravá šifra téhle rodiny splnit musí a kterou jde ověřit na kole bez textu: v každé čtvrtině má každé písmeno svůj kus a žádná dvě písmena tentýž.
- **Čtvrtina jako stav (I322):** na označených slovech má pravý postup z +13,4 až +18,5 (`next`) a +7,7 až +15,8 (`set`). U tří postupů ze čtyř vidí stav i všech 12 nepravých postupů (mediány +10,9 až +19,8 a +6,5 až +11,1); u textu psaného po jednom znaku (`5.4.9.65`) jen 1 až 7 z 12 (mediány +1,4 až +3,4). Na rukopisu měl nejlepší z 1 159 postupů +2,09 a medián −0,38. I322 tím přestává být slabé pro čtvrtinu: stav čtvrtiny měněný na lavicích by zkouška viděla i s nepravým postupem, kromě postupů po jednom znaku, kde by ho viděl jen pravý.
- **Písmeno v lavici (I323):** ukázané písmeno má podíl nejvýš 0,0012 (nejlepší nebo skoro nejlepší ze 4 080 přiřazení) u 35 z 64 případů a nejvýš 0,01 u 48 (případ = postup, kopie, značka, disk a podoba „začátek zbytku“ nebo „celý zbytek“; všechny jsou v tabulce výpisu). Sílu nemá u prstence 3 postupu `5.4.9.65` (podíl 1,0: kus po písmenu toho disku na jeho poloze nezávisí) a slabou u prstence 4 postupu `1.4.110.35+60` v podobě „začátek“ (0,04 až 0,12). Na rukopisu byl nejmenší podíl z 2 318 dvojic 0,019. I323 tím přestává být slabé tam, kde zkouška sílu má.

**Meze.** Čtyři postupy, jeden los textu na každou kombinaci (`--draw 0`). Písmena bez jazyka; pro lamač s klíčem by text musel nést jazyk. Slova o 2 až 4 písmenech jsou volba agentky kola (RemoteFox 10. 11.: „cekal bych spis 2-4“). Zasazené texty nevypadají jako kniha (`da asd okeeol daros d kar of o kar`): to je I295 a sonda z 13. 11., ne chyba textu. Lavice jsou v textu zastoupené jen příznakem (označené slovo) a ukázaným písmenem, ne znakem navíc.

**Příkazy** (z `data/`, `D=results/2026-11-14_dial_plant`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_plant.py run --key <klíč> --copies <free|state> --on <sign|middle> > $D/dial_plant_<kopie>_<značka>_<klíč>_run.txt` pro klíče `1.4.110.35+60`, `15.4.183.66`, `5.3.19.86`, `5.4.9.65`; `… dial_plant.py table $D/dial_plant_*_*_*_run.txt > $D/dial_plant_table_run.txt`.
