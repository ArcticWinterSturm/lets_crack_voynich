# 2026-11-19 state_sweep

```toml
jmeno = "state_sweep"
datum = 2026-11-19
rodina = "state_sweep"
co = "Každý jednoduchý stav kola hrubou silou: tabulka čtenáře pootočená podle toho, co říkají slova před, a podle písmene před"
otazka = "Čte se rukopis, když se tabulka pro každé slovo pootočí o násobek některé viditelné vlastnosti slov před ním (pevný krok, počet `e`, `i`, znaků, lavice, vysoký znak a jeho místo v řadě, místo posledního a prvního znaku v řadě, konec na `y` nebo `d`, `q`, `a`, opakované slovo), ze slova před nebo sečtené přes řádek či stránku, a zároveň o skrytý násobek písmene před (0 až 16)?"
mira = "Čtenář z move_reader: skrytý řetěz latinských písmen v 17 třídách, tabulka [místo][symbol] učená EM; pro symbol se pootočí o skryté × (písmeno před) + násobek × (co říkají slova před). Schémata `core` a `front`, osm stránek (čtyři jeho čtení, čtyři ZL). 28 322 kusů; log2 věrohodnost na symbol. Čte se špička: pravidlo, které točí kolem, má jeden násobek, který čte, a ostatní ne; pravidlo, které slova jen třídí, získá pod každým násobkem stejně."
nula = "Ostatní násobky téhož pravidla (souhrn); u potvrzení slova řádku v jiném pořadí a řádky tabulky rozdané pro každé pootočení náhodně místo pootočení kola."
kontrola = "Každý kus nese vlastní latinu mimo model zapsanou týmž pravidlem v řádcích textu; kus, jehož latina se nevrátí aspoň z 0,9 písmen, se nesoudí. Vrátila se v 27 657 kusech z 28 322. tests/analysis/test_state_sweep.py"
skript = "scripts/analysis/slovo/state_sweep.py"
commit = "viz git log"
verdikt = "ne: žádné pravidlo nemá ostrou špičku jednoho násobku; největší je +0,029 bitu na symbol, zasazené pravidlo dává +0,3 až +0,5. Co získá nad žádné pravidlo (nejvýš +0,048), získá pod každým násobkem stejně, tedy třídí slova. Platí pro abecedu položenou na řadu popořadě."
vysledek = "Špička jednoho násobku proti ostatním nejvýš +0,029 (`front 15 signs.last.page.13`, 3,9 rozptylu), +0,022 (`core 15 same.sum.page.4`, 9,6 rozptylu). Nad žádné pravidlo nejvíc `front 0 one.last.line.*` +0,036 až +0,048 pod každým z násobků 1 až 16 (u násobku 9, +0,047, se latina nevrátila z 0,9 a kus se nesoudí) a `core 0 same.sum.page.*` +0,024 až +0,043 pod každým ze 16; stejně `front 0 ends_y.last.line.*` +0,025 až +0,039 a `front 0 last_place.last.line.*` +0,024 až +0,040 (spočítáno ze všech kusů v checkpointech, výpis ukazuje jen prvních 40 řádků). Potvrzení (6 losů): první kandidát je s pootočením o 0,020 horší než bez něj; druhý +0,024 nad žádné pootočení, z toho +0,014 nad řádky tabulky rozdané náhodně."
fakta = ["I358"]
soubory = ["state_sweep_run.txt", "state_sweep_confirm_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 20. 11. 2026)"
```

**Otázka.** RemoteFox 19. 11. 2026 (chat agentky kola): „ugh, hele tohle je cool a tak, ale nevim proc proste neudelame bruteforce pres vsechny stavy. jakoze jeden krok, dva kroky, n kroku. pak bruteforce po autoklicich na X ruznych variant, posledni pismeno, jen nektery znaky skacou a tak“. Rodina je první várka: jeden krok a jedna vlastnost naráz, s autoklíčem na písmeno před. Druhá várka (`state_more`: dva disky, dvě vlastnosti, úseky po odstavcích, autoklíč jen některých písmen, jiné řezy slova) běží zvlášť.

**Zdroj textu.** Osm stránek čtenáře (f66r, f58r, f49v, f85r1 jeho čtení; f111r, f76r, f80r, f85r2 předvyplněné ze ZL), lavice čtená jako vysoký znak.

**Jak číst výpis.** `state_sweep_run.txt` má dvě tabulky. První: pro každé pravidlo (schéma, skrytý násobek, vlastnost, způsob, úsek) nejlepší násobek proti ostatním patnácti; „in spreads“ je odstup v rozptylech ostatních. Druhá: kusy podle zisku nad „žádné pravidlo“ téhož schématu a skrytého násobku. `state_sweep_confirm_run.txt`: dva nejvyšší kandidáti první tabulky znovu, proti textu bez pootočení, se slovy řádku v jiném pořadí a s řádky tabulky rozdanými náhodně.

**Výsledek.** Ostrá špička není nikde. Pravidla s nejvyšším ziskem nad žádné pravidlo získají pod každým z 16 násobků podobně (rozpětí v hlavičce, žádný násobek nevyčnívá): `one.last.line` rozlišuje jen první slovo řádku od ostatních, `same.sum.page` počítá opakovaná slova. To je třídění slov do skupin s jinou tabulkou, ne kolo otočené o krok. U druhého potvrzovaného kandidáta zbyde po rozdání řádků tabulky +0,014 bitu, dvacetina toho, co dá zasazené pravidlo.

**Meze.**
- Abeceda leží na řadě popořadě (`abcdefghilmnorstu`); změny pořadí, které jsou posunem nebo násobkem, tabulka pohltí, jiné ne. Pro jiné pořadí abecedy výsledek nic neříká.
- Jen schémata `core` a `front`, jeden symbol na jednotku slova; jedna vlastnost naráz.
- Polovina textu je ZL, ne jeho čtení.
- Cena běhu: řádově 400 jádro-hodin.
