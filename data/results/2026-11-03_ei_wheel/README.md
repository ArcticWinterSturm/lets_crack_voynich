# 2026-11-03 ei_wheel

```toml
jmeno = "ei_wheel"
datum = 2026-11-03
co = "Žvatlání z kola: sousední slova lišící se jen počtem e nebo i, kde na kole stojí jejich kusy (táž položka, naproti, soused, paprsek) proti rozdanému kolu; první písmeno kvadrantu jako předpona; šev -y → q; krok e/i podle stavu ve VM2 a tolerance chyb písaře na plantu"
otazka = "Vysvětlí kolo sousední slova typu qokeedy / qokedy (stojí jejich kusy naproti nebo vedle sebe víc než na rozdaném kole)? Chová se první písmeno kvadrantu prstence 1 jako předpona slova? Přečte lamač text psaný s krokem e/i a text s chybami písaře?"
mira = "Dvojice: sousední slova téhož odstavce, stejná po vyjmutí všech e a i, různá; vztah = některý rozklad obou slov na kusy kola, jejichž rozdílný kus stojí na stejné položce / naproti / vedle / na paprsku. Předpona: slova = P + celá položka (P = s, sh, o, q). Plant: čitelně až na duplikáty a přesně, rezerva pravdy proti nalezenému klíči v bitech (reserve.py)."
nula = "Kolo s položkami rozdanými znovu uvnitř prstenců (2 000 losů, totéž měřidlo); u předpony posunuté hranice kvadrantů a náhodné položky; u švu rozdané položky a otočený prstenec; u q slova zamíchaná v řádku."
kontrola = "Planty ei_practical.py: program brány a q1+find4+thread1+item s krokem e+1 po písmeni a naproti po slově, tvar f58r, latina mimo modely; čtenář přesný, s tolerancí a s volnou variantou kroku; kulatá cesta kroku e/i pro všechny hodiny v testech (tests/bruteforcers/test_short_programs_ei.py)."
skript = "scripts/bruteforcers/short_programs/ei_wheel.py"
commit = "195bcfd3"
verdikt = "zčásti"
vysledek = "Celé položky naproti vysvětlí jen okey/okeey (r1:12 a r1:37; jediná taková dvojice kola, p 0,04 proti rozdanému kolu) a 12 sousedních dvojic slov v knize; kratší kusy dosáhnou naproti i souseda stejně často na rozdaném kole (z +0,82 a +0,08), takže naproti jako obecné vysvětlení ne. Jako předpona se chová jen q: po slově na -y začíná slovo na q 1,81× častěji (0,275 proti 0,152). Šev -y → qokar přes okeey je jedno místo (8,5 % rozdaných kol ho má taky)."
fakta = ["I265", "I266"]
soubory = ["ei_wheel_run.txt", "ei_wheel_pairs.jsonl", "book/ei_wheel_run.txt", "book/ei_wheel_pairs.jsonl", "quarter_prefix_run.txt", "y_seam_run.txt", "ei_count_run.txt", "ei_practical_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, vlna 1, 3. 11. 2026)"
```

**Co se dělalo.** RemoteFox 3. 11.: „musíme najít něco co vygeneruje qokeedy i qokedy vedle sebe, protože v textu to definitivně je i za sebou“, „to není chyba … naopak nám to ukazuje něco o tom jak se kolo používá“. Od slov ke kolu: kde na kole stojí kusy dvojic sousedních slov, která se liší jen počtem `e` nebo `i`; jestli první písmeno kvadrantu prstence 1 (`s`, `sh`, `o`, `q`) slouží jako předpona; jestli šev `-y` → `q` jde přes `okeey` → `qokar`. Od kola ke slovům: krok e/i podle stavu (`ei_step.py`: `e+1`, `e-1`, `i+1`, `i-1`, `opposite` po odstavci, písmeni, slově, řádku nebo kvadrantu cesty; 165 kroků na pevný kvadrant, 235 na cestu; VM2 drží stav v registru `E` vedle nastavení a cesty) a tolerance chyb písaře ve čtení (`reading.SCRIBE_TOLERANCE`, výchozí vypnutá). Text: jeho čtení f49v, f58r, f66r, f85r1, jinde ZL; `sh` a `ch` znaky kola.

**Výsledek.**

| co | číslo |
|---|---|
| sousední dvojice jen o `e`/`i` | kniha 234 z 30 918 (0,008); f58r 2 z 332, f76r 4 z 514, f66r 4 z 255 |
| celé položky kola lišící se jen `e`/`i` | 3; naproti jen `okey` / `okeey` (r1:12, r1:37): 1 proti nule 0,04, z +4,93, p 0,040 |
| kniha, dvojice vysvětlené celými položkami naproti | 12 proti 0,1 (z +12,6) |
| kniha, kratší kusy naproti / vedle | 219 / 220 z 234 proti 192,4 / 219,2 (z +0,82 / +0,08) |
| P + celá položka (P = `s`, `sh`, `o`, `q`) | f58r 18 slov proti 25,8 a 24,8 (z +0,81, +0,91); f76r 59 (z +2,99, +3,44); f66r 15 (z +0,81, +0,79) |
| `q` na začátku slova po slově na `-y` | 3 483 z 12 652 (0,275) proti 0,152 v knize: 1,81×; `o` 0,91×, `sh` 0,67×, `s` 0,87× |
| sousedé w / `q`+w | 94 proti 64,1 při slovech zamíchaných v řádku (z +4,3); `sh` 5 proti 13,7 (z −3,0) |
| šev `-y` → `qokar` | `y` řady pod `okeey`, `qokar` o dvě položky dál: rozdané kolo totéž v 8,5 % losů; přes posuny k = −3 až +3 nic nad oběma nulami (nejvýš +2: z +1,93 / +2,07); `y` kola do 2 kroků od `qokar` 11 z 26, náhodné místo 12,0 (z −0,64) |
| co napíše program vlny s krokem e/i (`ei_count_run.txt`) | kniha 197 z 234 dvojic (přes celé kusy 147, přes řezy niti 197, naproti 12), 37 ne |

**Krok e/i a tolerance na plantu** (`ei_practical_run.txt`, dvě semena):

| plant | čtenář | pravý klíč, až na duplikáty | nalezený klíč | rezerva pravdy |
|---|---|---|---|---|
| program brány | přesný | 1,000 | 1,000 | 0 |
| program brány | s tolerancí | 0,995 až 0,998 | 0,185 až 0,285 | +1 468 až +2 174 bitů |
| program brány s chybami písaře | přesný | 0,751 až 0,757 | 0,711 až 0,747 | +5 až +20 |
| program brány s chybami písaře | s tolerancí | 0,950 až 0,951 | 0,199 až 0,224 | +1 861 až +1 987 |
| `find4` + krok (naproti po slově, `e+1` po písmeni) | přesný | 0,538 až 0,782 | 0,045 až 0,771 | −31 až +12 |
| `find4` + krok | s volnou variantou kroku | 0,961 až 1,000 | 0,948 až 1,000 | −10 až 0 |
| program brány bez kroku | s volnou variantou (naproti po odstavci) | 0,950 až 0,954 | 0,888 až 0,941 | −11 až −25 |

Plant s krokem přečte jen čtenář, který variantu zná; ten pak pustí i falešný klíč o 9 až 25 bitů nad pravdu, ale čte stejně. Tolerance čte slova s chybami, když je klíč pravý; při hledání klíče hledání rozbije. Rozumné použití je dvoustupňové: klíč přesně, čtení s tolerancí (výpis to jako běh nemá).

**Meze.** Celé položky lišící se jen `e`/`i` jsou na kole tři, test kola tedy silný být nemůže (předpověď ve výpisu). Planty jsou jen dva programy a dvě semena. f76r, f80r, f85r2, f111r jsou ZL (jeho čtení ještě není). Krok e/i přes celý prostor je každý program vlny × 165 (pevný kvadrant) nebo × 235 (cesta) kroků; bez zúžení do poolu nejde (vlna 2).

**Soubory.** `ei_wheel_run.txt` a `ei_wheel_pairs.jsonl` (stránky), `book/` (celá kniha), `quarter_prefix_run.txt`, `y_seam_run.txt`, `ei_count_run.txt`, `ei_practical_run.txt`. Skripty `scripts/bruteforcers/short_programs/ei_wheel.py`, `quarter_prefix.py`, `y_seam.py`, `ei_step.py`, `ei_practical.py`, `ei_count.py`. Commity `5a24035d`, `195bcfd3`, `7ecb27b8`.
