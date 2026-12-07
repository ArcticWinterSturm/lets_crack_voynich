# 2026-12-07 grouped_edit_reader

```toml
jmeno = "grouped_edit_reader"
datum = 2026-12-07
co = "Čtečka seskupených úprav: kmen slova je jen nosič, úprava slova (předpona, počet `e`, konec) dá malou číslici a k číslic sousedních slov (k = 2, 3, 4) dá jedno ze 17 písmen klíčem mnoho-na-1; klíč hledaný na lichých stránkách úseku, čtení sudých přes baterii"
otazka = "Dá se 12 stran ruky 2 a 12 stran ruky 3 přečíst jako jazyk, když je jedno písmeno otevřeného textu rozložené přes úpravy 2, 3 nebo 4 sousedních slov?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložených stránkách; vedle vlastní hodnota čtečky `order` (trigram minus unigram na odložené písmeno), která nerozhoduje"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním klíče přes všech k fází a vlastním během řešiče: `stem` (úpravy rozdané mezi slova téhož kmene N4 na stránce), `line` (slova uvnitř řádku v novém pořadí, okrajová na místě)"
kontrola = "sonda síly a brána se zasazenou latinou před rukopisem, plant ve dvou podobách (kmeny na místě / celá slova rozdaná znovu, která drží profil rukopisu): sonda plant našla ve 351 z 360 buněk (3, 6 i 12 stran), brána přečetla čistý plant ve 117 ze 117 buněk, s 5 % chyb v 58 z 60; `k4ending` nerozhodnuto (v ruce 2 je číslice dána kmenem a nula `stem` je totožná s textem)"
skript = "workbench/b0/2026-12-07_skupiny/grouped_run.py (ukázka grouped_show.py, popis grouped_repeats.py); komponenta scripts/box/battery/edit_digits.py; dále box.battery.many_to_one, box.control.dealt_values, box.control.line_nulls, box.plaintext.folded17"
commit = "viz git log"
verdikt = "ne (27 pohledů v latině, každé slovo nese číslici; a 25 pohledů dodatku: italština, okcitánština, středohornoněmčina a osa s přeskakovanými slovy): žádný pohled nečte, obě ruce leží v nulách; `k4ending` a 29 pohledů dodatku nerozhodnuto (brána tam plant nepoznala, neměřeno)"
vysledek = "rukopis: C i E nad všemi 20 losy obou nul v 0 z 54 buněk základu a v 0 z 50 buněk dodatku; C −4,28 až −4,90 (nuly kolem −4,6, planty −3,2 až −3,5), E 0,36 až 0,54 (nuly 0,42, planty 0,67 až 0,85); z proti nulám u C −2,5 až +2,3, u E −2,0 až +3,1 (nejslabší přečtený plant: C 4,0, E 2,5)"
fakta = ["I421"]
soubory = ["registration.json", "registration_void_1.json", "registration_addition.json", "probe.jsonl", "gate.jsonl", "manuscript.jsonl", "verdict_run.txt", "verdict_addition_run.txt", "show_run.txt", "repeats_run.txt", "profile_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev skupiny_1207), 7. 12. 2026"
```

**Odkud zadání.** Hypotéza vnější čtenářky, zapsaná v `remotefox/remotefox_otoceni_a_uprava.md`, oddíl 7; není to teze RemoteFoxe, ten 7. 12. 2026 dal slovo ji zkusit („mno, muzeme teda zkusit tohle? a to co psala ona“). Vychází z jeho věty „kolo dává nosný kmen, zpráva sedí v jeho úpravě“ a rozvádí ji: úprava unese asi 1,8 bitu na slovo (I412), takže písmeno je rozložené přes 2 až 4 sousední slova; čtečka po jednom slově je k tomu slepá (I413). Vnější čtenářka to zkusila sondou mimo repo; její čísla tu nejsou použita, tohle je nezávislá stavba. Navazuje na I419 (stejných 12 + 12 stran, stejné hledání klíče a pravidlo brány).

## Jak se čte

- **Text** jen z `box.sources`, první čtení slova. Ruka 2: f75r až f80v (4 481 slov). Ruka 3: f103r až f108v (5 589 slov). Stránky střídavě: 1., 3., … učení, 2., 4., … odložená část.
- **Kmen a úprava** (`box.battery.edit_digits`): kmen N4 podle sondy `2026-12-04_kmen`; úprava má tři složky, předponu (nic, `o`, `qo`, `y`), počet `e` za předponou (3 a víc je 3) a konec bez `e` (nic, `y`, `dy`, `ain`, `aiin`). `qokeedy` = kmen `k y`, úprava `qo` / 2 / `dy`.
- **Pravidlo stavů, zapsané předem:** hodnoty složky se dají do b košů tak, aby entropie košů byla největší (u počtu `e` jen řezy držící pořadí 0 < 1 < 2 < 3; shody rozhoduje pevné pořadí). Pohledy se staví zvlášť pro každou ruku z četností úprav jejích učicích stránek a pak jsou pevnou funkcí slova (stejnou pro rukopis, planty i nuly). Plná znění košů obou rukou jsou v `registration.json`, pole `views`.
- **Pohledy** (10): `k2s4`, `k2s6`, `k2s8` (dvě slova; stavy jsou součin košů složek, ze všech rozkladů ten s nejvyrovnanější číslicí; 16, 36, 64 dvojic), `k3prefix`, `k3e`, `k3ending` (tři slova, tři koše jedné složky; 27 trojic), `k3sum` (součet tří složek mod 3), `k4ending`, `k4e`, `k4prefix` (čtyři slova, dva koše; 16 čtveřic). Ruka 2 například: `k2s4` = konec `-` | `y` | `dy` | `ain aiin`; `k3e` = 0 | 1 | 2 a víc; `k4prefix` = bez předpony | `qo o y`.
- **Reset a fáze:** fáze seskupení se nuluje na řádku / odstavci / stránce (tři podoby, celkem 30 pohledů). První k-tice úseku začíná na slově 0 až k−1: jedna fáze pro celý text, hledá se všech k a bere se ta s nejlepším skóre na písmeno v učení; stejně pro planty a každý los nul.
- **Každé slovo se čte.** Slova neúplné k-tice na okraji úseku nic nenesou: u plantů 0 až 16 % slov, u rukopisu 0 až 50 % (nejvíc `k4` po řádcích s fází 3).
- **Hledání** (`box.battery.many_to_one`): k-tice je symbol, klíč symbol → jedno ze 17 písmen (`box.plaintext.folded17`), trigram latiny + kanál homofonů; 20 startů, 100 teplot, 40 tahů na symbol, 10 kopanců. Symbol, který učení nemělo, se v odložené části nečte.
- **Konec je baterie:** odložená písmena jako `decrypt.Reading` (úsek = stránka, písmeno = slovo o jednom místě), `decrypt.solve(shifts=False)` a `decrypt.segment`.
- **Nuly** (20 losů, každý s vlastním hledáním a řešičem): `stem` = úpravy rozdané mezi slova téhož kmene N4 na stránce (`box.control.dealt_values`, nula a; drží kmeny a četnosti úprav, ruší pořadí; pohnout se může 75 % slov ruky 2 a 66 % ruky 3); `line` = slova uvnitř řádku v novém pořadí, okrajová na místě (`box.control.line_nulls`).
- **Přečteno** = C i E nad všemi 20 losy obou nul (pravidlo I419). z je vedle a nerozhoduje; je v σ nul (novější `z_against`), s čísly I419 se bez přepočtu nesrovnává.

## Plant a jeho profil

Latina psaná týmž pravidlem na tvar rukopisu (řádky, odstavce, stránky), fáze 0. Kód dá každému symbolu písmeno (symboly podle očekávané četnosti z číslic rukopisu, největší napřed tomu písmenu, kterému nejvíc chybí). Dvě podoby, protože první profil rukopisu nedrží:

- **`edits`** (zadání: kmeny na místě, úpravy přepsané; symbol písmene se losuje podle podílu číslic uvnitř kmenů k-tice, úprava z úprav téhož kmene, a když kmen takovou nemá, ze všech). Entropie úpravy po kmeni vyjde 1,8 až 2,8 bitu proti 1,39 (ruka 2) a 1,38 (ruka 3) v rukopisu; 19 až 59 % slov dostane úpravu, kterou jejich kmen v textu nemá. Zpráva si číslici vynutí, kmen ji v rukopisu z velké části předurčuje.
- **`words`** (drží profil: celá slova stránky se rozdají znovu tak, aby číslice nesly zprávu; ruší se pořadí kmenů, ne vazba úpravy na kmen). Entropie úpravy po kmeni 1,34 až 1,52; cizích slov 1 až 11 %; četnosti číslic do 0,03 od rukopisu, kromě předponových pohledů (nejčastější stav `k3prefix` 0,59 proti 0,69, `k4prefix` 0,64 proti 0,69: latina chce symboly vyrovnaněji, než je předpona rozdaná).
- Podíl stejných sousedních úprav v řádku: rukopis 0,108 a 0,124, planty 0,054 až 0,102. Podíl stejných sousedních číslic je v `profile_run.txt`: rukopis je většinou výš než plant (až o 0,13 u `k3prefix`), u pohledů z počtu `e` zhruba stejně.
- Vedlejší podoba: 5 % lokálních chyb (půl náhodná úprava, půl prohozená sousední slova řádku).

## Sonda síly a brána

Sonda (`probe.jsonl`, jen planty, hledání a nula `stem`; „nalezen“ = `order` nad všemi 20 losy):

| délka | slov (ruka 2 / 3) | nalezeno | písmen zpět | odložených písmen |
|---|---|---|---|---|
| 3 strany | 1 303 / 1 434 | 117 ze 120 | 0,64 až 1,00, medián 0,95 | 67 až 227 |
| 6 stran | 2 345 / 2 689 | 117 ze 120 | 0,84 až 1,00, medián 0,97 | 210 až 664 |
| 12 stran | 4 481 / 5 589 | 117 ze 120 | 0,91 až 1,00, medián 1,00 | 427 až 1 407 |

Devět nenalezených buněk je `k4ending` v ruce 2 u podoby `words`: koše jsou `- ain aiin` proti `y dy`, a to je vlastnost kmene N4 (kmen končí na `y`, nebo ne). Nula `stem` takovou číslicí nepohne, losy jsou totožné s textem (klíč se přitom vrací z 0,85 až 1,00). `k4ending` je proto **nerozhodnuto** a na rukopisu se nepouštěl; ten pohled ostatně neříká „úprava“, ale „kmen“.

Brána přes baterii (`gate.jsonl`, 12 stran, obě nuly):

- čistý plant `edits`: přečten 60 ze 60 (C −3,19 až −3,48, E 0,67 až 0,85, písmen zpět 0,94 až 1,00);
- čistý plant `words`: 57 z 57 (C −3,19 až −3,40, E 0,70 až 0,85, písmen zpět 0,91 až 1,00);
- `edits` s 5 % chyb: 58 z 60 (písmen zpět 0,76 až 0,93; nepřečteno `k4ending` po řádcích v ruce 2, C nad 19 losy `stem`, a `k4e` po řádcích v ruce 2, E nad 13 a 18 losy);
- nuly plantů: C kolem −4,5, E kolem 0,42. Nejslabší přečtený plant: z u C 4,0, u E 2,5 (s chybami; čisté planty C 4,0, E 3,6).

## Registrace

`registration.json` (sha256 `5539f0f4…`, 27 pohledů, zapsaná po bráně a před prvním během čtečky na rukopisu, s otisky skriptu, šesti modulů boxu a čtecí vrstvy; běh rukopisu dostal otisk prostředí a s jiným by odmítl). Vlastní soubor s otisky jako u I419, ne `box.control.run`: buňky běžely po dílech mimo jeden proces. `registration_void_1.json` je neplatná: do otisku počítala C zdroják hledání, který stroje s výpočtem nemají; pravidla, pohledy i buňky má stejné a rukopis pod ní neběžel. Brána běžela se skriptem, který se od registrovaného liší jen funkcí otisku. `registration_addition.json` (sha256 `3d163a98…`): dodatek níž, zapsaný po své bráně a před svým během.

## Rukopis

`manuscript.jsonl`, `verdict_run.txt`. Hodnota | nad kolika z 20 losů `stem` / `line`:

| pohled | reset | ruka 2 C | ruka 2 E | ruka 3 C | ruka 3 E |
|---|---|---|---|---|---|
| `k2s4` | řádek | −4,55 \| 12 / 11 | 0,39 \| 4 / 3 | −4,64 \| 10 / 10 | 0,44 \| 19 / 19 |
| `k2s4` | odstavec | −4,46 \| 19 / 17 | 0,41 \| 4 / 7 | −4,74 \| 1 / 1 | 0,42 \| 12 / 15 |
| `k2s4` | stránka | −4,60 \| 6 / 6 | 0,37 \| 1 / 1 | −4,46 \| 20 / 18 | 0,40 \| 7 / 9 |
| `k2s6` | řádek | −4,54 \| 19 / 18 | 0,44 \| 17 / 16 | −4,75 \| 0 / 5 | 0,43 \| 12 / 16 |
| `k2s6` | odstavec | −4,59 \| 18 / 16 | 0,45 \| 18 / 14 | −4,75 \| 4 / 6 | 0,37 \| 2 / 1 |
| `k2s6` | stránka | −4,56 \| 14 / 20 | 0,46 \| 16 / 20 | −4,78 \| 2 / 5 | 0,42 \| 16 / 14 |
| `k2s8` | řádek | −4,77 \| 2 / 0 | 0,39 \| 2 / 3 | −4,90 \| 0 / 0 | 0,37 \| 3 / 0 |
| `k2s8` | odstavec | −4,78 \| 4 / 0 | 0,44 \| 13 / 15 | −4,77 \| 7 / 9 | 0,39 \| 8 / 5 |
| `k2s8` | stránka | −4,71 \| 17 / 11 | 0,42 \| 14 / 11 | −4,82 \| 5 / 8 | 0,42 \| 15 / 12 |
| `k3prefix` | řádek | −4,33 \| 19 / 12 | 0,42 \| 4 / 2 | −4,47 \| 3 / 9 | 0,39 \| 1 / 3 |
| `k3prefix` | odstavec | −4,28 \| 17 / 20 | 0,41 \| 3 / 3 | −4,40 \| 11 / 16 | 0,47 \| 13 / 16 |
| `k3prefix` | stránka | −4,39 \| 11 / 8 | 0,47 \| 17 / 15 | −4,44 \| 8 / 10 | 0,45 \| 11 / 8 |
| `k3e` | řádek | −4,45 \| 13 / 17 | 0,40 \| 5 / 4 | −4,53 \| 16 / 19 | 0,45 \| 13 / 14 |
| `k3e` | odstavec | −4,56 \| 16 / 18 | 0,44 \| 14 / 14 | −4,65 \| 6 / 6 | 0,41 \| 6 / 2 |
| `k3e` | stránka | −4,60 \| 6 / 11 | 0,44 \| 16 / 16 | −4,60 \| 14 / 14 | 0,49 \| 20 / 20 |
| `k3ending` | řádek | −4,56 \| 11 / 3 | 0,46 \| 14 / 18 | −4,57 \| 8 / 14 | 0,38 \| 1 / 4 |
| `k3ending` | odstavec | −4,62 \| 5 / 2 | 0,49 \| 20 / 20 | −4,56 \| 17 / 19 | 0,42 \| 15 / 12 |
| `k3ending` | stránka | −4,75 \| 0 / 0 | 0,41 \| 10 / 11 | −4,64 \| 4 / 8 | 0,36 \| 2 / 0 |
| `k3sum` | řádek | −4,57 \| 6 / 5 | 0,40 \| 8 / 7 | −4,61 \| 6 / 7 | 0,39 \| 4 / 5 |
| `k3sum` | odstavec | −4,47 \| 18 / 18 | 0,40 \| 7 / 4 | −4,69 \| 3 / 2 | 0,38 \| 2 / 3 |
| `k3sum` | stránka | −4,58 \| 10 / 12 | 0,38 \| 1 / 0 | −4,55 \| 14 / 16 | 0,38 \| 3 / 2 |
| `k4e` | řádek | −4,41 \| 7 / 3 | 0,37 \| 6 / 6 | −4,62 \| 2 / 5 | 0,44 \| 15 / 12 |
| `k4e` | odstavec | −4,49 \| 16 / 18 | 0,41 \| 8 / 8 | −4,58 \| 10 / 13 | 0,40 \| 7 / 8 |
| `k4e` | stránka | −4,64 \| 3 / 6 | 0,40 \| 6 / 12 | −4,47 \| 18 / 20 | 0,45 \| 13 / 16 |
| `k4prefix` | řádek | −4,30 \| 10 / 8 | 0,42 \| 6 / 5 | −4,49 \| 4 / 1 | 0,39 \| 2 / 1 |
| `k4prefix` | odstavec | −4,34 \| 11 / 16 | 0,46 \| 17 / 13 | −4,40 \| 15 / 14 | 0,44 \| 13 / 11 |
| `k4prefix` | stránka | −4,48 \| 1 / 1 | 0,54 \| 20 / 20 | −4,56 \| 1 / 1 | 0,36 \| 0 / 1 |

**Verdikt podle registrace: ne.** Čte 0 z 27 pohledů. Žádná z 54 buněk nemá C nad všemi 20 losy obou nul (planty všechny); E nad všemi losy obou nul mají tři buňky a v každé z nich leží C v nulách nebo pod nimi (`k3ending` po odstavci a `k4prefix` po stránce v ruce 2, `k3e` po stránce v ruce 3). Medián počtu losů pod textem je u C 11 (ruka 2) a 8 (ruka 3), u E 9 a 8: rukopis je jeden z losů. Fáze, kterou hledání na rukopisu vezme, je rozházená (ruka 2: fáze 0 devětkrát, 1 devětkrát, 2 sedmkrát, 3 dvakrát); u plantů je vždy 0. Falešný průchod pravidla odhadnutý z uložených losů rukopisu (každý los jako text proti ostatním): 0 z 2 160.

Platí pro 12 stran každé ruky, latinu, jeden klíč na úsek a úpravu vymezenou N4. `k4ending` nerozhodnuto.

## Dodatek: jiné jazyky a osa s přeskakovanými slovy

Přidáno po základní registraci a před během na rukopisu, na návrh vnější čtenářky (jazyky, osa nesoucích kmenů), s vlastní bránou (`gate.jsonl`, 108 buněk, čistý plant `words`) a vlastní registrací před během (`registration_addition.json`, `verdict_addition_run.txt`). Pole `addition` v `registration_addition.json` mluví o „controller's word“ a míní se tím tento návrh.

- **Jazyky.** Hledání klíče stojí na trigramu cílového jazyka a řešič baterie je latinský, základ je tedy „jen latinský model“. Dodatek hledá klíč pod italštinou, okcitánštinou a středohornoněmčinou (plant je text toho jazyka, baterie zůstává latinská jako u I419) na užším výběru `k2s4`, `k3sum`, `k4e` × tři resety. Klíč se u plantu vrací celý (písmen zpět 0,98 až 1,00), ale latinská baterie plant cizího jazyka pozná v obou rukou jen u 11 z 27 pohledů (italština 4, okcitánština 6, středohornoněmčina 1); zbylých 16 je nerozhodnuto.
- **Osa `carriers`, s přeskakovanými slovy.** Číslici dává jen slovo, jehož kmen má v učení aspoň dvě různé úpravy (nesoucí kmen jako v I413); ostatní slova se přeskočí a fázi neposouvají. Nesoucích slov je 64 % (ruka 2) a 58 % (ruka 3). Je to osa, která část slov nečte; RemoteFox výplň nepředpokládá, proto stojí vedle základu, ne místo něj. Brána ji pozná v obou rukou u 14 z 27 pohledů, hlavně při resetu po řádku a odstavci; po stránce jen u `k2s6`. Důvod je vidět na plantu: čtenář určuje nesoucí kmeny z textu, a kde se o jedno slovo neshodne s pisatelem, rozhodí se zbytek úseku (písmen zpět na stránku 0,00 až 1,00).
- **Rukopis:** 0 z 25 pohledů čte. Nejblíž je `k2s4` po řádku na ose `carriers`: E nad všemi losy v ruce 2 (0,52) a nad 20 / 19 v ruce 3 (0,50), C ale v nulách (nad 12 / 7 a 12 / 17 losy).

## Popis vedle registrace: stejná k-tice dvakrát za sebou

`repeats_run.txt` (bez hledání, neregistrováno; k-tice od slova 0 každého řádku). Jak často je k-tice stejná jako k-tice před ní:

| pohled | ruka 2 rukopis | nula `stem` | nula `line` | plant `words` | ruka 3 rukopis | plant `words` |
|---|---|---|---|---|---|---|
| `k2s4` | 0,100 | 0,094 | 0,098 | 0,025 | 0,110 | 0,029 |
| `k2s8` | 0,043 | 0,037 | 0,040 | 0,010 | 0,047 | 0,010 |
| `k3prefix` | 0,157 | 0,144 | 0,164 | 0,019 | 0,142 | 0,023 |
| `k3e` | 0,092 | 0,083 | 0,082 | 0,012 | 0,103 | 0,013 |
| `k3sum` | 0,064 | 0,055 | 0,053 | 0,013 | 0,054 | 0,014 |
| `k4prefix` | 0,137 | 0,125 | 0,122 | 0,027 | 0,110 | 0,023 |

Jazyk psaný kódem dává zdvojený symbol v 1 až 3 % sousedů; rukopis ve 4 až 16 %, tedy tolik, kolik dají samy četnosti číslic bez jakéhokoli pořadí (nuly), a o kousek víc (nad 16 až 20 losy `stem` u 15 z 20 buněk). Proud číslic rukopisu se v tomhle chová jako losování z četností, ne jako kód textu.

## Ukázka na slovech

`show_run.txt` (všechny pohledy; klíč ruky 2, f66r a f57r nejsou stránky ruky, čtou se cizím klíčem; písmena jsou třídy písmen, řešič je přeznačuje). Písmeno stojí pod prvním slovem své k-tice.

`k2s4` po řádku (konec `-` 0 | `y` 1 | `dy` 2 | `ain aiin` 3), fáze 0:

```
f66r.54  qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
číslice  2 2 2 0 1 2 2 1
klíč     u.s.i.r.     řešič: i.s.e.m.
f57r.3   qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody
číslice  2 1 2 1 2 2 2 2
klíč     r.r.u.u.     řešič: m.m.i.i.
f57r.4   dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s
číslice  0 1 2 2 2 2 2 2 0
klíč     t.u.u.u..    řešič: t.i.i.i..
f76r.5   qokedy qokeey or or or chkorol otey qokedy lkedy chdy qokchdy qokal chdam
číslice  2 1 0 0 0 0 1 2 2 2 2 0 0
klíč     r.i.i.i.u.s..   řešič: m.e.e.e.i.s..
f75v.1   pchedar opchedy qokedy opchedy qopdy dain chetas chcphhy qotam   (odložená stránka)
číslice  0 2 2 2 2 3 0 1 0
klíč     e.u.m.t..    řešič: u.i.l.t..
```

`k3e` po řádku (počet `e`: 0 | 1 | 2 a víc), fáze 2, a `k4e` po řádku (0 | 1 a víc), fáze 3:

```
f66r.54  qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
k3e      2 1 1 0 1 2 1 0      klíč ..n..d..    řešič ..t..m..
k4e      1 1 1 0 1 1 1 0      klíč ...e....    řešič ...t....
f76r.3   yshey qokeey qokey qokeed okedy shky qotedy otedy shol qoty ol chedy aiiny
k3e      1 2 1 2 1 0 1 1 0 0 0 1 0   klíč ..d..a..s....   řešič ..m..u..i....
k4e      1 1 1 1 1 0 1 1 0 0 0 1 0   klíč ...a...i.....   řešič ...a...e.....
```

Co řešič píše z odložených stránek ruky 2 (`k2s4` po řádku): „uilttnuuttunuiseesiuesiummttecstorciitiameeutuusilessepaueetutiiuueaeleemeiuueac…“; `k3e`: „suiaiecmcusucuectinusseuciiecietureaioneeaemulaatracmaaidenniueiinsciett…“; `k4e`: „rctesesauueesraenimusinrrireiacuossomie…“. Plant téhož pohledu: „…cuasaristotilesintellesitaentueritatempilosopieundetranslatoresaristotilis…“.

## Kde se to láme a jedna hypotéza z místa textu

- Lom je vidět na `f57r.4` a `f76r.5`: `cheody qoteeody octhody okeeody chteody cheody` má šestkrát konec `dy`, takže tři dvojice za sebou jsou tatáž dvojice a čtou se „u u u“; `or or or chkorol` dá „i i i“. Konec slova se v rukopisu drží po úsecích (popis výš: zdvojený symbol 4 až 16 % proti 1 až 3 % u jazyka). Číslice vzatá z **hodnoty** úpravy proto nese hlavně to, co se drží, ne to, co se mění.
- > ?? Hypotéza (moje, neměřená): pokud úprava něco nese, nese to **změnou proti slovu před**, ne hodnotou: `qokeeody qokeody qokeody qokar` nejsou číslice 2, 1, 1, 0, ale kroky „o jedno `e` míň, stejně, o jedno míň a jiný konec“. Držený konec je pak nastavení úseku (jako vložené `o` u I419) a čte se jen krok. Zkouška na místě: zapsat `f66r.54` a jeho dvojče z lázní `f75r.38` (`qokeedy qokeedy qokedy qokedy qokeedy ldy`) jako sledy kroků a najít jeden klíč krok → číslice, který čte oba; pak tentýž klíč beze změny o řádek níž (`f66r.55`, `f75r.39`). Když klíč pro druhý řádek nesedí, hypotéza padá. Jako osa téže čtečky je to pohled „číslice = rozdíl stavu proti předchozímu slovu řádku“; tady neběžel, je to nový pohled a patří rozhodnutí RemoteFoxe.
- Druhé místo lomu je plant sám: zpráva psaná do úprav při kmenech na místě zvedne entropii úpravy po kmeni z 1,4 na 1,8 až 2,8 bitu. Rukopis tu volnost nemá; kmen a úprava v něm nejsou nezávislý nosič a zpráva (I414 totéž z jiné strany).

## Co jsem neudělala nebo zúžila

- **Jazyky** kromě latiny jen na 3 pohledech × 3 resety a jen tam, kde latinská baterie plant poznala; baterie (řešič, slovník) je latinská.
- **Brána dodatku** jen na podobě plantu `words`, bez podoby s chybami.
- **Jedno semínko** hledání a jeden plant na buňku. Pravidlo „nad všemi 20 losy“ má rozlišení 1 / 21.
- **Jedna fáze na celý text** a jeden klíč na 12 stran. Klíč nebo fázi, které se mění po stránce nebo odstavci, čtečka nevidí.
- **Stavy** jsou „co nejvyrovnanější koše“; jiné dělení týchž složek (třeba konec `y dy` proti `ain aiin`, nebo počet `e` 0 1 | 2 3) tu neběželo. U `k3sum` je číslování košů (které je 0, 1, 2) volba pravidla.
- **Délka** jen 12 stran; sonda říká, že čtečka plant najde už na 3 stranách, bránu přes baterii jsem na kratších délkách nepouštěla.
- **f57r + f66r** jako samostatný text neměřeno; ukázka je čte klíčem ruky 2.
- Sonda na 12 stranách u podoby `edits` běžela s verzí skriptu před přidáním výběru buněk jménem (měřicí kód stejný).

## Jak to pustit

Z `data/`, jeden proces; každý příkaz zpracuje buňky, které v `.jsonl` ještě nejsou, a po `--minutes` skončí (pustit znovu):

```
X="PYTHONPATH=../scripts"; R=../workbench/b0/2026-12-07_skupiny/grouped_run.py
env $X ~/voynich_venv/bin/python3 $R probe
env $X ~/voynich_venv/bin/python3 $R gate
env $X ~/voynich_venv/bin/python3 $R register --note '...'
env $X ~/voynich_venv/bin/python3 $R manuscript
env $X ~/voynich_venv/bin/python3 $R verdict > results/2026-12-07_grouped_edit_reader/verdict_run.txt
env $X ~/voynich_venv/bin/python3 $R gate --addition          # pak register, manuscript, verdict s --addition
env $X ~/voynich_venv/bin/python3 $R profile > results/2026-12-07_grouped_edit_reader/profile_run.txt
env $X:../workbench/b0/2026-12-07_skupiny ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_skupiny/grouped_show.py > results/2026-12-07_grouped_edit_reader/show_run.txt
env $X:../workbench/b0/2026-12-07_skupiny ~/voynich_venv/bin/python3 ../workbench/b0/2026-12-07_skupiny/grouped_repeats.py > results/2026-12-07_grouped_edit_reader/repeats_run.txt
```

Po dílech jinde: `--rows --names "buňka;buňka"` tiskne řádky na výstup, `collect <výpis>` je přidá do `.jsonl`; běh rukopisu chce `--expect <otisk z registrace>`.

Testy: `timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/box/battery/test_edit_digits.py -q` z kořene s `PYTHONPATH=scripts` (5), a z `data/` s `PYTHONPATH=../scripts:../workbench/b0/2026-12-07_skupiny` `../workbench/b0/2026-12-07_skupiny/test_grouped_run.py` (9).

Výpočet: sonda 4,6, brána 14,9, rukopis 4,5, brána dodatku 8,0, rukopis dodatku 3,1; celkem asi 35 jádro-hodin (x86).
