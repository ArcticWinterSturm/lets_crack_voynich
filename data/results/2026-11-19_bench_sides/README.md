# 2026-11-19 bench_sides

```toml
jmeno = "bench_sides"
datum = 2026-11-19
co = "Slova kolem slova s lavicí (`ckh`, `cth`, `cph`, `cfh`) proti slovům kolem slova s týmž vysokým znakem holým: je v textu vidět, že lavice mění čtvrtinu nebo nastavení kola?"
otazka = "RemoteFox 19. 11. 2026 (chat agentky kola): „jsme schopni videt v textu ze cth znaky v lavici meni nejak kvadranty? … zkouseli jsme to na vic strankach a vidime nejaky patterny?“"
mira = "Slovo s jedním vysokým znakem je čep; čep s lavicí proti holému čepu téže stránky, téhož vysokého znaku a téhož posledního znaku (`same_start` navíc téhož prvního znaku). Vzdálenost (polovina součtu rozdílů podílů) začátku slova za čepem a ob jedno, konce slova před čepem a ob jedno; začátky všech slov řádku před čepem proti všem za ním; `p` proti `f` po obou stranách lavice `ckh` / `cth`; po stránkách."
nula = "Štítek lavice rozdaný znovu uvnitř skupin (500 rozdání), z a počet rozdání stejně daleko."
kontrola = "Bez zasazeného textu: každé „ne“ je slabé."
skript = "scripts/analysis/kolo/bench_sides.py sides | split | same_start"
commit = "viz git log"
verdikt = "slabé ne: vliv lavice sahá jen o jedno slovo, řádek před a za lavicí se neliší, `p`/`f` se přes lavici nepřepíná; co se mění na sousedním slově, je známý šev (I330) nebo pravopis slova; jediná nová stopa (po slově s lavicí uvnitř nezačíná `ch`) je jen v jazyce A a na čtyřech stránkách a je vybraná po prohlédnutí"
vysledek = "Slovo ob jedno před i za čepem nic (A z −0,5 a +1,2, B z −0,2 a −0,4), řádek před proti řádku za nic (A z 0,0, B z +1,7). `p`/`f` přes lavici `ckh`/`cth` stejné písmeno A 13 z 16, B 19 z 25 (bez lavice mezi 0,64 a 0,67). Po `-n` lavice jen na začátku slova (A z +12,5, B z +5,3); u lavice uvnitř slova po srovnání prvního znaku slova B z +1,1. Po slově s lavicí uvnitř začíná další slovo na `ch` v A 0,09 proti 0,32 (5 z 500), na čtyřech stránkách 1 z 27 proti 17 z 69, v B ne (0,15 proti 0,13)."
fakta = ["I343"]
soubory = ["sides_run.txt", "split_run.txt", "same_start_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 20. 11. 2026)"
```

## Proč

Lavice s vysokým znakem je podle něj příznak (L33): nastavení, jiný disk než normálně, další kvadrant. Kdyby lavice měnila čtvrtinu nebo nastavení kola, slova po ní (nebo celý zbytek řádku) by měla vypadat jinak než po slově s týmž vysokým znakem bez lavice. Měřeno na jeho čtyřech stránkách (f66r, f58r, f49v, f85r1 v jeho čtení) a na zbytku rukopisu v přepisu ZL po jazycích A (114 stránek) a B (83 stránek).

## Co vyšlo

**Výsledek:** slabé ne. Vliv lavice sahá jen na sousední slovo a i tam je to známý šev nebo pravopis slova.

`sides_run.txt`, vzdálenost čepů s lavicí a holých, v závorce rozdané (z; rozdání stejně daleko z 500):

| co | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| začátek slova za čepem | 0,246 (z +0,8; 109) | 0,126 (z +3,5; 0) | 0,094 (z +3,7; 0) |
| začátek slova ob jedno za | 0,189 (z −0,7) | 0,102 (z +1,2; 54) | 0,050 (z −0,4) |
| konec slova před čepem | 0,080 (z −1,1) | 0,157 (z +5,8; 0) | 0,243 (z +19,4; 0) |
| konec slova ob jedno před | 0,143 (z −0,3) | 0,049 (z −0,5) | 0,035 (z −0,2) |
| řádek před proti řádku za (rozdíl lavice − holý) | −0,002 (z −1,5) | +0,011 (z 0,0) | +0,015 (z +1,7; 21) |

Čepů s lavicí: čtyři stránky 51 (`t` 23, `k` 15, `p` 10, `f` 3), A 989, B 928.

- **Jen o jedno slovo.** Ob jedno slovo před ani za se nic neliší a řádek před lavicí se od řádku za ní neliší víc než u holého vysokého znaku.
- **`p` a `f` se přes lavici nepřepínají.** Dvě nejbližší slova s `p` nebo `f` v řádku, mezi kterými stojí lavice `ckh` nebo `cth`, mají stejné písmeno v A 13 z 16 a v B 19 z 25; bez lavice mezi nimi A 156 z 243 (0,64), B 447 z 668 (0,67).
- **Konec slova před je šev z I330.** Rozdělené podle místa vysokého znaku ve slově (`split_run.txt`): lavice na začátku slova A z +12,5, B z +5,3 (po `-n` skoro vždy, I330); za `o` / `qo` / `y` A z +0,2, B z +1,8; uvnitř slova A z −0,1, B z +8,7. U lavice uvnitř slova v B to nese první znak slova: když se skupiny dělí i podle něj (`same_start_run.txt`), zbude z +1,1 (slova na `ch` po `-n`: s lavicí 129 z 332, holá 85 z 278).
- **Jediná nová stopa, vybraná po prohlédnutí.** Po slově s lavicí uvnitř začíná další slovo na `ch` zřídka: A 0,09 proti 0,32 (`same_start`, z +2,3, 5 z 500), čtyři stránky 1 z 27 proti 17 z 69 (`split`), po stránkách (všechny čepy, aspoň 8 s lavicí i bez) v A po slově s lavicí míň `ch` na 39 stránkách a víc na 14. V B ne: 0,15 proti 0,13.

**Meze:** bez zasazeného textu, takže „ne“ je slabé; vzdálenost rozdělení je hrubá míra, která sečte všechny začátky slov; stopa s `ch` byla vybraná z výpisu po prohlédnutí a v B se nezopakovala; čep je slovo s právě jedním vysokým znakem, slova se dvěma se nepočítají; lavice se nečte jako holý vysoký znak, je to měřená věc.

**Soubory:** `sides_run.txt` (sousední slova, řádek před a za, `p`/`f`, po stránkách), `split_run.txt` (podle místa vysokého znaku ve slově a po stránkách), `same_start_run.txt` (A a B, lavice uvnitř slova, skupiny i podle prvního znaku).

Sonda proběhla 19. 11. mimo repo; skript v repu dává tatáž čísla (rozdíl je jen v pořadí položek se stejným podílem ve výpisu podílů).

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py sides
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py split
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_sides.py same_start --words A,B
```
