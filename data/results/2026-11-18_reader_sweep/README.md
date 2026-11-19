# 2026-11-18 reader_sweep

```toml
jmeno = "reader_sweep"
datum = 2026-11-19
co = "Která místa slova nesou písmeno a jak se drží stav: každé rozdělení slova na dva symboly pod každým čtenářem (rodina pro pool)"
otazka = "Čtenáři pro šifru se stavem čtou text symbolů, ale řez slova na symboly byl dosud volba agentek (čtyři schémata). Dá některé jiné rozdělení deseti míst jednotky slova na symboly pod některým čtenářem čtení?"
mira = "Jednotka slova má deset míst (předpona, lavice, vysoký znak, druhá lavice, počet `e`, `a`/`o`, tahy `i`, `d`, koncový znak, `y`; A13). Schéma bere místa v pořadí, nejvýš dvě vynechá a zbytek rozřízne na dva symboly; jen schémata se 17 až 60 symboly na druh (106 ze 460). Čtenáři: `letters`, `one disc`, `two discs`, `first:letters`, `page:letters` (move_reader, disc_reader, setting_reader). Log2 věrohodnost na symbol, text nad svou nulou, minus totéž u textu z vlastního řetězu symbolů."
nula = "Slova řádku v jiném pořadí; u čtenářů s pootočením značky rozdané mezi řádky znovu. Text vylosovaný z řetězu symbolů rukopisu samého a jeho nula. Jednotka se soudí proti všem jednotkám svého čtenáře (medián a rozptyl)."
kontrola = "Každá jednotka má vlastní latinu zapsanou tak, jak její čtenář čte; soudí se jen jednotky, kde se vrátilo aspoň 0,9 písmen. Před zařazením ověřeno na každém stroji poolu."
skript = "scripts/analysis/slovo/reader_sweep.py"
commit = "viz git log"
verdikt = "ne: žádné rozdělení slova na dva symboly pod žádným z pěti čtenářů nedá víc než pár setin bitu na symbol nad textem z vlastního řetězu; zasazená latina dává 0,3 až 0,5"
vysledek = "530 jednotek (106 schémat × 5 čtenářů); text nad svou nulou minus totéž u textu z řetězu, nejvíc: `letters` +0,0074, `one disc` +0,0247 (25 schémat s prošlou kontrolou), `two discs` +0,0150, `first:letters` +0,0564, `page:letters` +0,0378; mediány −0,027 až +0,001."
fakta = ["I341"]
soubory = ["reader_sweep_run.txt", "probe_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 19. 11. 2026)"
```

**Otázka.** RemoteFox 18. 11. 2026 (chat agentky kola): „mame nejakou hypotezu co jde hledat bruteforcem?“; na odpověď agentky (rozdělení slova na symboly × čtenář): „no ok“, pak „no, ok, dej to pak do poolu“.

**Verdikt: ne.** Osm stránek (čtyři jeho čtení, čtyři ZL), 7 638 symbolů na schéma, latina. 530 jednotek, 263 dílů, 198 jádro-hodin. Sloupec „nejvíc“ je text nad svou nulou minus totéž u textu z řetězu, v bitech na symbol:

| čtenář | jednotek s prošlou kontrolou | medián | rozptyl | nejvíc | schéma |
|---|---|---|---|---|---|
| `letters` | 102 ze 106 | −0,027 | 0,015 | +0,007 | |
| `one disc` | 25 ze 106 | −0,003 | 0,015 | +0,025 | `btB\|eaidc` |
| `two discs` | 93 ze 106 | +0,001 | 0,008 | +0,015 | |
| `first:letters` | 77 ze 106 | −0,005 | 0,017 | +0,056 | `Pt\|Baidcy` |
| `page:letters` | 68 ze 106 | −0,020 | 0,017 | +0,038 | `PtB\|eaicy` |

- Zasazená latina má pod svým čtenářem +0,3 až +0,5. Nejlepší jednotka rukopisu je devítina toho a je u čtenáře s pootočením, kde učení skáče mezi starty o ~0,04 (zkušební díl: pravé značky pod rozdanými) a kde zisk pravých značek je třídění řádků podle slovníku, ne pootočení (`2026-11-18_setting_reader`, rozdaná pořadí řádků tabulky dají totéž).
- U čtenářů bez pootočení není nad textem z řetězu nic.

**Meze.**
- Všech 106 schémat má dva symboly na jednotku a drží aspoň osm míst z deseti: schéma s jedním symbolem a nejvýš dvěma vynechanými místy má vždy přes 60 druhů symbolů. Jednosymbolová schémata s víc vynechanými místy (`core`, `front`) jsou v `2026-11-18_move_reader` a `2026-11-18_disc_reader`.
- `one disc` se soudí jen na čtvrtině schémat: jinde se zasazená latina se šesti starty nenašla.
- Symbol tvoří sousední místa; abeceda na řadě popořadě (posunutá, zrcadlená a krokovaná pořadí jsou pro tyhle čtenáře totéž, zamíchané se nehledá); latina; čtyři z osmi stránek ZL.
- Řez slova na jednotky o deseti místech je předpoklad všech schémat.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/reader_sweep.py schemes
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/slovo/reader_sweep.py summary checkpoints/reader_sweep_*.json
```
