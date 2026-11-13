# 2026-11-13 dial_seam

```toml
jmeno = "dial_seam"
datum = 2026-11-13
co = "Šev z jednoho nastavení dvou otočných disků (kolo `12|3|4`, hypotéza agentky kola po I314 až I319): při jedné poloze disků jedna část kola opíše kus, kterým slovo končí, a jiná kus, kterým začíná další."
otazka = "Dává jedno nastavení dvou otočných disků konec jednoho slova i začátek dalšího?"
mira = "Pro každou dvojici z 576 částí `dial_sieve.parts_of` (část pro konec, část pro začátek; 331 776 dvojic, počítáno 149 782): ze sousedství v řádku, kde první slovo končí kusem první části a druhé začíná kusem druhé, podíl těch, kde oba kusy leží pod noži při jedné poloze disků; text minus 20 rozdání řádků jako z."
nula = "Táž dvojice s polohami části pro začátek pootočenými proti části pro konec o vylosovaný krok na každém disku (5 losů); všechny značky na vylosovaných úhlech (`--marks-draw`, 3 losy); rozdané řádky uvnitř míry."
kontrola = "tests/analysis/test_dial_seam.py; zasazený text ne"
skript = "scripts/analysis/kolo/dial_seam.py"
commit = "viz git log"
verdikt = "ne: kolo, jak je, nedrží sousedství textu líp než značky na vylosovaných úhlech; jediný přebytek nad pootočenými (oba kusy pod jedním nožem) je stejný i se značkami kdekoli"
vysledek = "Dvojic se z ≥ 5: kolo 960, pootočené 782 až 871, značky na vylosovaných úhlech 933 až 1 085. Pod jedním nožem kolo 112 proti pootočeným 18 až 35, ale se značkami kdekoli 111 až 117: podobnost sousedních slov viděná přes položky kola, ne krok písaře."
fakta = ["I320"]
soubory = ["dial_seam_dials0_run.txt", "dial_seam_dials0_marks1_run.txt", "dial_seam_dials0_marks2_run.txt", "dial_seam_dials0_marks3_run.txt", "dial_seam_dials13_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 14. 11. 2026)"
```

**Otázka.** Dává jedno nastavení dvou otočných disků konec jednoho slova i začátek dalšího? Hypotéza agentky kola z 13. 11. 2026 po várkách `dial_sweep` (I314 až I319): tam má každý kus vlastní písmeno a to je bez klíče volné, takže žádný postup nedrží text nad jeho rozdanými řádky; šev by udělal krok, kde hranice slova leží uvnitř toho, co dá jedno nastavení. RemoteFox k rozběhnuté zkoušce (13. 11. ~23:25): „no, to je .. k cemu?“; dopočítána a zapsána, dál se na ní nestaví.

**Verdikt: ne.** Kolo, jak je, nedrží sousedství textu líp než kola se značkami na vylosovaných úhlech. Nad týmiž kusy pootočenými proti sobě vyčnívá jen jedna třída dvojic (oba kusy pod jedním nožem, tedy dvě půlky téže položky) a ta vyčnívá stejně při značkách kdekoli: je to podobnost sousedních slov viděná přes položky kola, které vypadají jako slova knihy, ne krok písaře.

**Míra** (`scripts/analysis/kolo/dial_seam.py`, docstring; test `tests/analysis/test_dial_seam.py`). Kolo `12|3|4`, 576 různých částí `dial_sieve.parts_of`, každá dvojice (část pro konec slova, část pro začátek dalšího), 331 776 dvojic. Ze sousedství v řádku (obě slova bez lavice; 910 v textu f66r, f58r, f49v, f85r1), kde první slovo končí kusem první části a druhé začíná kusem druhé, podíl těch, kde oba kusy leží pod noži při jedné poloze disků; text minus 20 rozdání řádků jako z. Dvojice, jejichž každé dva kusy se někde potkají, nic neříkají a jsou vynechané (128 424); 53 570 má kusy u méně než 40 sousedství; počítáno 149 782. Nula ke kolu: polohy druhé části pootočené proti první o vylosovaný krok na každém disku (kusy i vzor zůstanou, mění se jen, co leží s čím), a `--marks-draw N` (všechny značky na vylosovaných úhlech).

**Čísla** (`dial_seam_dials0_run.txt`, 5 pootočení; `dial_seam_dials0_marks{1,2,3}_run.txt`; `dial_seam_dials13_run.txt` je první průchod s jinou dvojicí značek nastavení a jedním pootočením, starší tvar výpisu). Počet dvojic se z aspoň:

| | 3 | 4 | 5 | 6 |
|---|---|---|---|---|
| kolo, jak je | 4 658 | 1 882 | 960 | 430 |
| táž dvojice pootočená (5 losů) | 4 374 až 4 485 | 1 737 až 1 816 | 782 až 871 | 345 až 384 |
| značky na vylosovaných úhlech (3 losy) | 4 484 až 4 759 | 1 719 až 2 002 | 933 až 1 085 | 413 až 480 |

Jen dvojice pod jedním nožem (3 864):

| | 3 | 4 | 5 | 6 | −3 |
|---|---|---|---|---|---|
| kolo, jak je | 352 | 154 | 112 | 46 | 3 |
| pootočená (5 losů) | 143 až 156 | 49 až 77 | 18 až 35 | 7 až 12 | 54 až 69 |
| značky na vylosovaných úhlech (3 losy) | 341 až 350 | 148 až 154 | 111 až 117 | 35 až 44 | 7 až 12 |

Dvojice pod dvěma noži (145 918): kolo 848 se z ≥ 5, pootočené 764 až 847. Největší z přes všechny dvojice: kolo 8,38, pootočené 8,57 (zvlášť pro dva nože ho výpis netiskne). Druhá dvojice značek nastavení (13) dá totéž (963 proti 817, jedno pootočení).

**Na slovech.** Nejlepší dvojice vůbec (z +8,38): celá položka prstence 1 pod zobáčkem prstence 4 jako konec slova, kus prstence 4 před pevným znakem řady jako začátek dalšího: `ar | aiin` 3×, `char | ar` 2×, `dar | al` 2×, `s | aiin` 2×, `s | ar` 2×; při jedné poloze 52 z 344 sousedství s kusy (0,151), v rozdáních 0,048 (200 dalších rozdání: 0,027 až 0,095). Pootočené dvojice dosáhnou stejně vysoko, takže vrchol sám nic neříká. U dvojic pod jedním nožem se z ≥ 5 (výpočet v chatu agentky kola, příkaz nemá) je to vždy „konec slova = kus za značkou nebo znak pod ní, začátek dalšího = kus před touž značkou“ (66 + 34 + 12 dvojic) a píše tatáž sousedství (`ar | aiin`, `dar | al`, `s | ar`, `qokor | al`): první slovo končí koncem položky, druhé začíná začátkem téže položky. To nastane, když jsou si sousední slova podobná; že jsou, je známá vlastnost textu.

**Meze.** Jedna dvojice značek nastavení na celý průchod (značky jen pojmenovávají polohy; druhá dvojice dala totéž). Značka kdekoli na znaku řady. Dvojic je 150 tisíc a sdílejí kusy, proto se čtou ocasy proti nule, ne jednotlivé z. Tři losy značek, pět pootočení. Zasazený text ne: je to pohled přes nutnou podmínku, ne lamač. Nula „kolo ze slov knihy“ nepočítána; po shodě se značkami kdekoli ji není čím odlišit.

**Příkazy** (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_seam.py run --dials 0 --turns 5 > results/2026-11-13_dial_seam/dial_seam_dials0_run.txt`; totéž s `--turns 1 --marks-draw N --show 3` pro N = 1, 2, 3. `dial_seam_dials13_run.txt` vznikl příkazem `run --dials 13` ve stavu skriptu před volbou `--turns` a před rozdělením podle nože (jedno pootočení, jedna tabulka); dnešním skriptem mu odpovídá `run --dials 13 --turns 1`, tabulka „all the pairs“.
