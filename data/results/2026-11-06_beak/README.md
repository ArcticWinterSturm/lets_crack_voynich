# 2026-11-06 beak

```toml
jmeno = "beak"
datum = 2026-11-06
co = "Kus do zobáčku (položka 2 plánu vlákna kola): písmeno = znaky výstupního prstence od niti po směru hodin po nejbližší zobáček `v` téhož prstence (`beak_v`), nebo `v` či číslovaný znak (`beak_sign`), zarážka se nepíše, 1–10 znaků, bez výplně; operace VM `steps.Composer.span_book`, krok 0: pokrytí f58r a f66r."
otazka = "Napíšou programy „do zobáčku“ slova f58r a f66r vůbec? Bez výplně musí pravý program napsat skoro každé slovo (plant 95–100 %, I283)."
mira = "`reading.Coverage`: podíl slov stránky, která kniha programu napíše (nejlepší nastavení odstavce, stav a pořadí stranou = horní mez každého čtení); a zásoba kusů do zobáčku jednoho prstence a všech tří, volně spojovaná, mez pro každý program, nastavení i klíč."
nula = "žádná: bez výplně je pokrytí nutná podmínka a nulu nepotřebuje (I283)"
kontrola = "Táž funkce se všemi běhy 1–10 znaků tří prstenců (volné řezy, I262) napíše 1,000 slov obou stránek; plant položky 1 napíše 0,95–1,00."
skript = "scripts/bruteforcers/short_programs/beak_coverage.py; operace steps.py (span_book, BEAKS, SpanRing.stop, gap none)"
commit = "7c35c888"
verdikt = "ne v prostoru: q1–q4 i `any`, 1–3 kroky, výstup prstenec 1/3/4, zarážka `v` nebo `v` + číslovaný znak"
vysledek = "Programy do zobáčku napíšou na f58r nanejvýš 4,8 % a na f66r 4,5 % slov (plant 95–100 %), takže žádný není pravý; ani zásoba kusů všech tří prstenců dohromady nenapíše víc než 7 až 16 %. Kus končí vždy týmiž znaky před zobáčkem, a napsat jde jen pár slov typu `dal`, `aiin`, `ol`."
fakta = ["I285"]
soubory = ["beak_coverage_run.txt"]
data_v_gitu = true
```

**Operace.** Písmeno najde své místo na řadě (pevná čtvrtina q1–q4) a 1–3 kroky ho převedou na výstupní prstenec 1, 3 nebo 4. Od niti se opisuje po směru hodin po nejbližší zarážku téhož prstence, zarážka sama se nepíše. Kus delší než 10 znaků nebo prázdný (niť na zarážce) znamená, že písmeno v tom nastavení napsat nejde. Zarážky jsou na r1 `v` 196,3°, 309,1° a 333,4°, na r3 `v` 174,8° a 293,9° (`@172;` 235,1°) a na r4 `v` 307,1° (`@170;` 2,0°, `@1171;` 79,6°). Kus na dalším písmenu nezávisí, proto má kniha `[nastavení, 17, 18]` ve všech sloupcích týž kus a přísné čtení i plant položky 1 zůstávají beze změny. Kód položky 1 (`SpanRing`, `span_book`) je převzatý, změnilo se jen ukončení.

**Krok 0, pokrytí** (`beak_coverage_run.txt`, jeho čtení f58r a f66r):

| | f58r | f66r |
|---|---|---|
| slov | 373 | 287 |
| `beak_v`, programy (12 864, 582 knih), `gap=none`: medián / max | 0,003 / 0,040 | 0,000 / 0,038 |
| `beak_v`, pravidlo `letter` (≥ 12 písmen, 8 knih): max | 0,021 | 0,014 |
| `beak_sign`, programy (12 864, 583 knih), `gap=none`: medián / max | 0,019 / 0,048 | 0,007 / 0,045 |
| `beak_sign`, pravidlo `letter` (71 knih): max | 0,035 | 0,038 |
| zásoba r1 / r3 / r4, `beak_v` | 0,048 / 0,048 / 0,003 | 0,007 / 0,045 / 0,000 |
| zásoba všech tří prstenců, `beak_v` / `beak_sign` | 0,131 / 0,158 | 0,073 / 0,136 |
| kontrola: všechny běhy 1–10 tří prstenců | 1,000 | 1,000 |
| žvatlání rukopisu: stejná / o jednotku | 0,005 / 0,049 | 0,011 / 0,036 |

Zásoba je pro každý prstenec pevná: kus do zobáčku je přípona oblouku před zarážkou téhož prstence, a ta se při otočení disku nehne. Mez proto platí pro každé nastavení, klíč i `any`. Pravý program bere kusy jen z jednoho prstence (nejvýš 0,048). Napsatelná slova jsou na f58r `dal` (8×), `aiin` (6×), `s` (5×), `al`, `ol`, `dalal`, `olol`, na f66r `ol` (5×), `dal`, `daly`, `dalal`. V nastavení jde napsat nejvýš 14 (`beak_v`) nebo 17 (`beak_sign`) ze 17 písmen.

**Co z toho plyne.** Každý kus končí znakem, který na prstenci stojí těsně před zarážkou (r3 `…dal`, `…daro`; r1 `…saiin`, `…ody`). Slovo ze 2–4 písmen by tak ten konec opakovalo 2–4×. Rukopis takhle napsaný není. Předpověď ze zadání („slova končí tím, co stojí před `v`“) platí jen pro těch pár slov, která jdou napsat. Plant, nula ani pool se proto nedělaly.

**Meze:** jen ukončení po směru hodin; zarážka `v` téhož prstence, nebo `v` a číslovaný znak téhož prstence; „zobáček téhož disku“ (zarážka z jiného prstence téhož disku) nezkoušený; vstup q1–q4, 1–3 kroky bez `bench2`; délka kusu 1–10; jen f58r a f66r; čtení podle kódu před přepnutím `sh`/`ch` na znaky kola (T139), stejně jako položka 1.

**Soubory:** `beak_coverage_run.txt`.
