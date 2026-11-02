# Zadání: nová VM kola (přepis `scripts/wheel_vm.c`)

Předávka z jiné session Claude (RemoteFox, 29. 10. 2026), doslova. Práce začne po resetu tokenů v pátek 30. 10. (TODO T129).

Vzniklo z hovoru 28.–29. 10. 2026. Je to směr, ne specifikace. Detaily se domluví při práci.

## Proč

Dopředný chod (latina → „vypadá to jako Voynich?“) zkoušíme měsíc a moc nikam nevede. Teď chci loupat **pozpátku**: sleduju v rukopisu duplikáty a vzory, z nich generuju hypotézy, každá hypotéza se zkompiluje do programu se stupni volnosti, ten se pustí pozpátku přes text (Voynich → co z toho leze) a díváme se, co vypadne.

Cíl je samostatná, malá a rychlá binárka, kterou si kdokoli pustí na vlastních programech. Inspirace: Busy Beaver / bbchallenge (Polylog, „BB(5) = 47,176,870“). Deciders, trace jako historie pásky, stroj jako data.

## Co je dnes (`scripts/wheel_vm.c`, 1 505 řádků)

- Úhly v C nejsou. `wheel_vm.py:346–379` předpočítá z geometrie kola „views“, tabulky buňka (natočení ρ, vzdálenost d) → kus kola. C jede po 68 celočíselných pozicích (`NPOS`). **Tenhle princip ponechat.**
- Vlastní interpreter `run_block` (`:315–379`) je malý: 5 pevných bloků (PAGE/LINE/WORD0/LETTER/WORD) × 16 instrukcí po 4 intech a dispatch řetězem `if`.
- Většina souboru je skórování: `vm_score` a `vm_decode` (forward algoritmus a Viterbi přes stavy × 17 tříd, matice `W` a `logW`). Tady je výkon a tady se to nevejde do cache.
- Bit po bitu shodné s numpy (emulace FMA, párové sčítání, vlastní `log2`, `:23–26`). Pro samostatnou binárku **zahodit**.
- Freestanding, bez libc a bez alokací. **Ponechat.**
- Instrukční sada je doménová (`FIND` s rekurzí přes `X_SHIFT`, `MARK` s pravidly pro e a `a+c×i+n`). Omezená je proto, že zpětný chod přes Viterbi potřebuje malý vyčíslitelný stav (P×R×G×C ≤ 1 088, `pack`/`unpack` `:240–256`). Omezil ji Viterbi, ne lenost.

## Návrh

### 1. Stav proti dírám
- **Stav** se mění v průběhu textu (pozice, prstenec, uzel grafu, počitadlo). Jde přes něj Viterbi, takže musí být malý.
- **Díry** (`?` v hypotéze) jsou stupně volnosti, které se v průběhu nemění: řez mezi prstenci 2/3 a 3/4, posun o ? při e, směr abecedy ±. Nenásobí stav, násobí počet běhů, a to je práce pro pool.
- Hypotéza = program s dírami. Kompilátor vyrobí převodník pro každé obsazení děr.

### 2. Program jako konečný převodník (FST)
- Obecnější instrukce: otoč prstenec o úhel/krok, přečti nad/pod na jiném prstenci, skoč po grafu středu, počítej, porovnej, vydej, krájej slovo. Dnešní `FIND`/`MARK` se z nich poskládají jako makra.
- Každý registr má konečný a malý rozsah. Program se zkompiluje do tabulky (stav, vstup) → (stav, výstup). Pozpátku po ní jede Viterbi, dopředu se jen spustí. Oba směry ze stejného programu.
- **Rozpočet stavu:** součin rozsahů registrů. Dnes kolem 4 352 (68×4×4×4). Kompilátor program odmítne, když součin přeleze limit (nastavitelný).

### 3. Zpětný chod jako priorita
- Výstup běhu: čtení (písmena / třídy), skóre, nejlepší cesta stavů a trace.
- Skórování odříznout od VM: VM vydá čtení a stavovou cestu, skórovat se to dá zvlášť (langdetect baterie, bigramy…). Proudem: vygenerovat → oskórovat → nechat top-k, nic neukládat ve velkém.

### 4. Trace jako data
- Každý krok jeden záznam (JSONL, volitelně binárně): instrukce, natočení prstenců, co se přečetlo, stav.
- Kreslení je samostatný nástroj nad trace: malá kola pod sebou, červeně skoky a rotace (jako historie pásky v BB videu). Kdokoli si nad tím napíše vlastní pohled.
- Dvě varianty hlavní smyčky ze stejného zdroje (makro): rychlá bez trace pro pool a pomalá s trace pro ladění. Žádné `if (trace)` v rychlé smyčce.

### 5. Rychlost a cache
- Stav kola je pár stovek bajtů, bytecode malý, celé se to vejde do L1.
- Rotace je offset, ne přesun dat. Úhel jako celé číslo v pevném rozlišení s tabulkou úhel → index (nebo zůstat u dnešních 68 pozic a předpočítaných views, pokud stačí). Modulo nahradit maskou nebo tabulkou tam, kde to jde.
- Dispatch přes computed goto.

### 6. Konfigurace
- Hypotézy o prstencích (řezy, rozdělení prstence na dva s vlastní fází, varianty čtení jako `kolo_dve_nastaveni`, `kolo_cteni_sev`) jako konfigurace a tabulky, ne jako kód.
- Jiná kola v rukopisu nejsou (zbytek je nejspíš astrologie), takže kolo jako obecný vstupní formát není priorita. Stačí, aby geometrie a řezy byly data.

## Co nedělat
- Neudržovat bitovou shodu s numpy.
- Nenechat skórování uvnitř VM.
- Nedělat z registrů neomezená čísla. Zpětný chod by přestal fungovat.

## Na první sezení
1. Přečíst `scripts/wheel_vm.c` a `scripts/wheel_vm.py` a sepsat, co přesně dnešní opcody dělají a jaké mají implicitní díry (`SRC_SEARCH`, `n_set`, nastavení po stránce/řádku).
2. Navrhnout minimální obecnou instrukční sadu, ze které jdou dnešní opcody složit jako makra, a ověřit, že stará hypotéza přes ni dá stejné čtení.
3. Až pak kompilátor do převodníku, rozpočet stavu a trace.

## Doplněk 29. 10. (RemoteFox, po předávce)

- „vm musi umet teda prepinat + vsechny sources podle toho jak interpretujeme abecedu, specificky ee / ch, a jestli je na kole ‚e‘ nebo je to ‚c‘ z ch co znaci ze znak jde do lavice“.
- Co písař s lavicí na kole dělá, „je zatim otevrena otazka … jen tam ma byt option na to ze az to zjistime, neco tam zapadne. pripadne option na to testovat ruzny hypotezy“ (TODO T128).
- Z toho pro VM (controller): abeceda je profil se jménem a sha (`box.sources.alphabet.Alphabet` dnes umí text i položky kola: `ee`/`ch`, pořadí lavice, `sh`, `r`/`s`, holé `c` před vysokým znakem jako `e` nebo načatá lavice). C písmena nevidí, tabulky staví kompilátor z profilu. Dnes do instrukcí prosakuje na třech místech (`MARK` a běh `e`, `markrun`, view `.bench`); ve VM2 brát z profilu. Trace nese jméno profilu.

## Požadavky 1. 11. 2026 (rozhovor s RemoteFoxem)

Platí přednostně před oddíly výš. Ke každému bodu, čí je: „RemoteFox“ = jeho slova, „doplněk“ = návrh Claude, hypotéza k potvrzení při práci. Otázky z [rozboru VM1](vm1_rozbor.md#7-otazky-pro-remotefoxe) jsou tím zodpovězené.

### Úsek, stav, rozpočet

- **Úsek** (RemoteFox: „mělo by to být nějak specifikovatelné. pro celou stránku, nebo něco co ti dává rozdělení. třeba po odstavcích“; na f66r po řádku, na textových stránkách ne): na hranici úseku se stav vynuluje / přenastaví. Rozdělení je data: stránka, odstavec, řádek, nebo seznam míst. Výchozí: f66r po řádku, f49v, f58r, f85r1 po stránce nebo odstavci. Ověřit, že jeho čtení (`remotefox/cteni/`) nesou hranice odstavců.
- **Stav** je jen to, co se uvnitř úseku mění: kam míří zobáček (index položky na druhém kotouči; dva kotouče ~31–35 hodnot, tři ~1 100), uzel grafu středu, počitadlo. Pevné na úsek jsou díry.
- **Rozpočet stavu** (RemoteFox k otázce 5: „vm2 aby byla malá a vešla se do cache procesoru … pokud se tam vejde i se vstupními daty“): nastavitelný, výchozí takový, aby se přechodová tabulka i se vstupem vešla do L2; kompilátor vypíše velikost programu. Váhy jazyka (bigram 17 × 17) dostane VM zvenku jako tabulku (doplněk).
- **Profil abecedy:** jeden pro text i kolo; místo 16 řady (`c`) jako volitelná osa `e` / začátek lavice / vlastní znak (RemoteFox: „jo. volitelné“). Mřížka přes všechna čtení slova, pevné čtení jen jako profil legacy (RemoteFox: „souhlasím s doporučením“). `sh` a `ch` jsou znaky kola (T139).
- **Chyby písaře:** odloženo (RemoteFox: „na tohle bych se teď vysral“), zůstává dnešní tolerance ve skórování.
- **Vzácný čistě zapsaný tvar není chyba** (RemoteFox: „nepočítej chyby v logice. je to zapsané velmi čistě, počítejme že to není chyba. chyba je naše teorie.“): tvar jako `dait` (f21v.5, sken potvrzený) musí program vyrobit; tolerance chyb ve skórování ho nesmí pohltit. Chyba písaře jen tam, kde je zápis na skenu nejistý nebo opravovaný.

### Model písaře (RemoteFox 1. 11.)

> „Písař na to čumí geometricky. Možná otočí kolo. Skočí nějak mezi prstenci. Vybere slovo pod tím, nebo naproti přes střed, nebo skočí pod to a o dva doprava … vem písmeno na 2, najdi stejné písmeno na 4, opiš slovo nad tím odříznuté doprava, nebo: vem písmeno na 2, pravítkem najdi, co je naproti na 4 přes střed … když z 2, tak s lavicí … Co bych vynechal, jsou kroky na stejném vstupním prstenci. Žádné rot1 … Co naopak musíme umět počítat, jsou rotace kola v různých řezech. Max. 3 kola rotující, by default jen řez na dvě. Mělo by to počítat i s nulovým řezem, prostě jen tak, jak je to kolo nakresleno.“

- **Vstup:** písmeno → znak na prstenci 2 (čtyři homofony, skok na další kvadrant povolený), nebo na prstenci 4 („musíme taky počítat s tím, že se vstupuje na kole 4“); vstupní prstenec je díra.
- **Jeden geometrický tah na výstupní prstenec** 1 / 3 / 4, výjimečně 2: pod tím, nad tím, naproti přes střed, pod tím a o k doprava, najdi týž znak na prstenci 4. Žádný krok po vstupním prstenci (dnešní `shift` vypadá; skok na týž znak v jiné čtvrtině zůstává, je to homofon).
- **Opis:** celá položka, řez, nebo jen znak (RemoteFox: „možná opíšeš to celé pod tím. možná uřízneš půlku slova … existují slova jako ‚il‘, tak se to někde musí vzít“; „možná spíš bereš pořád jen kus slova, takže ze soefchees dostaneš jen e“). Volba písaře s cenou pro člověka; celá položka nejlevnější.
- **Rotace** (RemoteFox: „skoro určitě se otáčí zobáčky, 100 % ne nějakým přesným krokem, není to hodinový stroj, je to nakreslené rukou … vezmeš zobáček na 2 a nasměruješ ho na další písmeno na 3. Není to tabulka, nikdy to nebyla tabulka. Je to kolo.“): natočení = zobáček na jednom kotouči míří na položku druhého; úhly z kresby, žádná mřížka 68 kroků. Řez 0 (kolo jak je nakreslené), výchozí dva kotouče, nejvýš tři. Co pravítko vidí při kterém namíření, se jednou spočítá z nakreslených úhlů (jen mezipaměť kola).
- **Ukazatel jako program counter** (RemoteFox: „možná by dávalo smysl podporovat dva druhy pointerů (jen jeden pro každý program); pravítko a nit. a krokování pravítka a nitě jako program counter“; „krokovalo by se po řadě 2“): druh ukazatele je díra (`nit` = paprsek od středu na jednu stranu, `pravítko` = přímka přes střed, vidí i naproti); pozice na řadě prstence 2 je stav (68); krok je osa (+1 po písmenu / po slově / o hodnotu z operace, např. počítadlo rodiny `a`: posuň o k, doplněk). Není to vyloučený `rot1` (posun místa, odkud se čte písmeno), jsou to hodiny programu.
- **Řez určuje nit** (RemoteFox: „řada 2 je to jediné co ti dává čistý krok, protože má jen znaky. ostatní řady ti dávají kroky po slovech a to bude fucky, nevíš jestli jít do půlky slova nebo tak. naopak krokování po pozicích znaku nití by ti dávalo dobrý plán co nad/pod řadou za slovo rozseknout jak“): řez = průsečík ukazatele s položkou prstence 1/3/4; levá / pravá část od niti je díra programu. Při natočení 0 a písmenech rovnoměrně po šířce položky: nit na `d` r2:2 → `sal|y` (r1), `o|tey` (r3); na `f` r2:8 → `oke|es` (r1), `she|s` (r3). Ověřit na katalogu obálky: odpovídají jeho řezy místům, kde nit při nějakém natočení protíná položku?
- **Nit jde středem znaku** (RemoteFox: „defaultně bych šel na střed znaku. jakože ne začátek ani konec“): výchozí bod na místě řady i na cíli zobáčku je střed; začátek a konec jako volba.
- **Sousední samostatné znaky jednotlivě i jako slovo** (RemoteFox: „tohle platí pro všechny páry znaků na kole. je tam třeba ‚d o l‘. chce to umět obě možnosti ‚dol‘ i tři samostatné znaky“): běh sousedních značek (r1 `d o l` 248–255°, `v r`, `a r`, `l m`, dlouhé běhy na prstenci 4) se čte samostatně, spojený, nebo obojí jako alternativy (výchozí obojí).
- **Graf středu** zůstává jako registr.
- **Zobáčky** (RemoteFox: „zobáčky jsou něco fucky … na kole 1 nechápu, k čemu jsou. Ale jsou u nich další znaky, třeba vr, vs“): co je kotva namíření, je seznam položek v konfiguraci. Na kole: holé `v` u nuly (r1 308°, r4 305°, r3 292°), holé `v` r1 195° nad 170 řady (za ním samostatné `r`, RemoteFox: „v + r není vr, ale samostatný znak v a samostatný znak r“), `v` se společníkem (`vs` r1 332° nad `v` řady, `vo` r3 173° pod `p` řady; v datech jedna položka).

### Znaky jako operace (RemoteFox 1. 11., „teď si cucám z prstu grafické významy“)

- Tabulka *znak → operace*, výchozí „žádná“; platí pro vstup (písmeno padne na znak) i pro zásah na výstupu (pravítko narazí na znak). Znak řady nese písmeno a k tomu volitelně operaci; proto se v textu neobjeví (RemoteFox: „pokud třeba 169v znamená vem slovo pod nebo nad, tak to vysvětlí, proč tam tenhle znak nikdy nebude“).
- Data: 169v, 170, 171, 172 jsou v textu odstavců 0× (jen kolo a sloupec f66r: 169 u ř. 24, 172 u ř. 38); `v` jednou (f3r `vor`, nejspíš překlep).
- Jeho varianty: `v` na prstenci 2 = vem nad tím; 169v („spodek krabičky, ve které je kolečko a zobáček přilepený napravo“) = doprava nahoru (v čtvrtině 1 `soefchees`); nebo (RemoteFox: „teorie, nepotvrzená, jen fakt random“) „usekni půlku slova a dej tam to, co je nad tím“, odtud samostatné značky prstence 1 (nad 169v při rotaci 0: čtvrtina 1 `o d`, 4 `o l`, 3 `dal`, 2 mezera); 171 = vem zprava, shora, zespodu, pak skoč naproti; 170 = slouč nebo rozděl; zobáček = ?
- Doplněk: operace jsou z týchž geometrických tahů jako tahy písaře, takže instrukční sada dostane geometrickou vrstvu (pod, nad, naproti, další položka vpravo/vlevo, namiř zobáček, najdi znak na prstenci) nad osmi instrukcemi rozboru; kompiluje se do tabulek z nakreslených úhlů.

### Lavice s vysokým znakem a první znak odstavce

- **Osa `mark`** pro lavici (RemoteFox): (1) znak z jiného kruhu („normálně bere z 4, když ho vezme z 2, tak dá znak do lavice“), (2) nešifrovaný znak z otevřeného textu, (3) přenastavení kola, (4) další kvadrant prstence 2, (5) „lavice ti říká, kam posunout zobáček … posunul jsem zobáček na t“. Doplněk: (6) vysoký znak v lavici je kód operace, ne písmeno.
- **Lavice jako signál výjimky** (RemoteFox: „vždycky opisuj z 1, pak z 2, pak z 3, pak 4, nebo naopak. Jen když to nejde, třeba by ti vyšlo moc dlouhé slovo, nebo se to alignuje na mezeru … opíšeš znak z dalšího kruhu a zapíšeš ho do lavice, aby bylo tomu, kdo to bude dešifrovat, jasné, že jsi najednou přeskočil jinak“): výchozí pravidlo je díra, náhradní krok osa, podmínka selhání (mezera pod paprskem / délka slova / nic nesedí) osa. Lavice pak není volba, ale je vynucená kolem: program musí selhat právě u lavic (2 017 v knize). Jeho námitka: „lavice se používá jen pro pár písmen. Proč?“ (odpovídá variantám 5 a 6).
- **První znak odstavce = nastavení kola** (RemoteFox: „mám podezření, že první znak odstavce je ve skutečnosti nastavení kola“; E5, I44; na f66r to dnešní VM dělá sloupcem znaků). Hledá se převod znak → natočení (malá tabulka), ne natočení na každý řádek. Doplněk: začátek odstavce a lavice jsou táž operace „posuň zobáček na X“, uprostřed textu označená lavicí.
- Co je změřené: I250 (lavice nepokračuje do sousedů ligatury), I251 (u lavice kolo neskočí, jen pro písaře s velkými kusy), I252 (lavice přerušuje vazbu jednotek). Holé `k` : `t` v textu 9 221 : 5 163 = 1,8, na prstencích 1, 3, 4 je 18 : 11 = 1,6; v lavici 864 : 888 = 1,0, v řadě 4 : 4. `p`/`f` do toho nesedí (`p` uvnitř položek jen `pchchy`, `opaiin`), nejspíš kvůli začátkům odstavců. Počty ze ZL, odstavce.

### Vstup a kolo

- **Obálka jako mód vstupu** (T138 b, RemoteFox: „tohle by měl být další mód vstupu“): svaz poloh kusů z katalogu; doplněk: je to obrácená tabulka `READ`, zapadá do zpětného chodu.
- **Rodina `a`:** počítadlo i řez (označený), obojí.
- **Prstenec 2** je vstup, výjimečně i výstup (RemoteFox: „nikde to neříká, že nemůže být použito i jako výstup“): přepínač.
- **Cena pro člověka** je váha, ne filtr (RemoteFox: „musíme brát v úvahu, že to používali lidi“).
- **Řez je drahý, znak levný** (RemoteFox: „pro nás lidi je relativně drahé matchovat random části slov … doslova mám kolo vytištěné a během půl minuty čumění nevidím vůbec kde je dsh. kde je sh vidím hned“): váhy řez ≫ kus navíc; rozpoznatelný znak (`sh`, samostatný glyf) nejlevnější, celá položka levná, řez uprostřed položky drahý. Příklad: `dsheol` = `d` + `sh` + `eol` (3 kusy, 1 řez) před `dsh` + `eol` (2 kusy, 2 řezy). Řazení katalogu obálky (dnes „nejméně kusů napřed“) upravit stejně.

### Způsob práce (slib z 30. 10.)

Před každou vrstvou VM jedna věta „takhle jsem tě pochopila“ a jeden příklad na skutečném kole (slovo, program, pár kroků); u každého pravidla vidět, čí je; jeho tvrzení o datech napřed rychle změřit, pokud nejsou známá.

### Program 0: první, co se na VM2 pustí (RemoteFox 1. 11.)

> „Vem písmeno na řádku 2. Najdi to samé písmeno na řádku 2 v dalším kvadrantu (pozor, může ovlivňovat nějak přechodový graf). Najeď nad něj nití / pravítkem. Opíš co je pod / nad ním. Pokud je to písmeno piktogram ala 169v, děje se nějaké speciální věci. Pokud je to zobáček, děje se nad tím. Pokud je to 170, jsem si jistý, že se něco slučuje nebo rozděluje. Pokud je to 172, tak kurva fakt nevím :D“

- Stav: kvadrant (4), případně uzel grafu středu; krok +17 po písmenu (nebo podle grafu).
- Díry: výstupní prstenec (1 / 3 / 4), pod / nad, nit / pravítko, řez / celá položka podle niti, význam `v` (místo 5), 169v (10), 170 (13), 171 (14), 172 (17) z tabulky operací.
- Příklad při natočení 0: `d` v kvadrantu 1 (r2:2) → `d` v kvadrantu 2 (r2:19, 56°) → nit: r1 `sh`, r3 `dkedar`, r4 `x`; pravítko navíc naproti r1 `okal`, r3 172, r4 `sheky`.
- **Varianta „slovo = krok“** (RemoteFox: „něco nám uniká … jsem si jistý, že když se to dešifrovalo, člověk si byl jistý tím, co má udělat“; „víme, že slova jsou buckety po třech. předpona, prostředek, konec“): mezera je řez, slovo je jeden krok čtenáře. Doplněk Claude (hypotéza): předpona = kde (kvadrant / prstenec / operace, A49 2,06 bitu ≈ 4 volby), jádro = písmeno (4,26 bitu ≈ 19 voleb; řada 17 = 4,09 bitu), koncovka = o kolik dál (posun ukazatele, počítadlo `a` + k × `i`; 2,25 bitu). Ruce se liší (jádro 22 / 14 / 25 voleb). Jednotka VM: slovo (bucket korpus `box.sources`, A4, A14, A49).

## Požadavky 2. 11. 2026: lamač a hodnotiče (rozhovor s RemoteFoxem)

Core požadavky na lamač nad VM2. Pořadí: všechno níž postavit → testy → až testy fungují, pool.

### Dva hodnotiče

> „hodnotiče chceme dva; jeden když šifrujeme, ten hodnotí voynichštinu. používá se na dopředný chod, kdy krmíme vm / bruteforcer latinkou nebo francouzštinou nebo whatever a čumíme jestli algoritmus generuje něco jako voynichštinu. pokud jo, je to kandidátní algoritmus. pak dešifrovací hodnotič; zkusíme dešifrovat reálný text voynicha, testujeme jestli to co z toho vypadne je nějaký evropský jazyk. … pokud něco vyleze z šifrovače a má to dobré score, chceme to zkusit dešifrovačem.“

- **Šifrovací hodnotič:** otevřený text (latina, francouzština, …) → program dopředu → jak moc výstup vypadá jako voynichština (proti rukopisu ve stejném tvaru, s latinou a zamíchaným rukopisem jako referencemi). Dobré skóre = kandidátní algoritmus → zkusit dešifrovačem.
- **Dešifrovací hodnotič:** skutečný text Voynicha → program pozpátku → je výstup středověký evropský jazyk? Jazyky: „ne jeden, ideálně všechny, ale reálně stačí prostě itálie a okolí, francie, němčina a tak dál. středověká“ (latina, italské varianty, okcitánština, katalánština, francouzština, středo- a raně novohornoněmčina, kastilština … z `data/period`).
- **Rychlost:** „pokud ta baterie testů scoruje výsledek moc dlouho, tak na bruteforce je to nepoužitelné“. Hodnotič = kaskáda: levný stupeň na všech kandidátech (skóre jazyka ve 17 třídách přímo ve čtení VM), dražší jen na top-k; u každého stupně změřený čas na kandidáta. Smysl: „něco co ten text nějak ohodnotí, ideálně rychle, ať víme jestli se na to dívat podrobněji“.
- Komponenty ve `scripts/box/battery/` (README s tabulkou test / vstup / míra / nula / cena). Není to `scripts/analysis/` (to jsou analýzy rukopisu).

### Dešifrovací hodnotič: co v něm je

1. Skóre jazyka ve 17 třídách řady (z po jazycích proti rodině, ne holý lift; I258), bigram i trigram.
2. **Latinka ke znakům:** „rozhodně nenapsali abecedu prostě jen tak abcdef, na to je to moc fucky … nějaká ta blbovina co dělá nějaký ten hill climbing … a umí přeházet abecedu zpět“. Každému ze 17 znaků kola 2 hledat písmeno volně (řešič záměny, žíhání / hill climbing, restarty); abeceda položená od startu je jen reference. Nula stejným řešičem. Nový kód, archiv jen pro inspiraci („pokud je to v archive tak prostě ne“).
3. **Slova jsou přeházená latinská:** „latinské slovo nebude nic. bude to nějak přeházené latinské slovo“. Slovník bez doslovné shody: tvar opakování písmen (izomorf, `ille` = ABBC; odolný proti záměně), abecedně seřazená písmena (alfagram; proti přeskládání ve slově), počty opakování (proti obojímu).
4. **Mezery:** „asi to nebude mít mezery že? takže jak v tom chceš poznat slova“. Mezery výstupu jsou mezery Voynicha, ne nutně otevřeného textu: n-gramy bez mezer, dělení souvislého textu na slova přes slovník (word-break), predikce slova slovem („jestli slovo a predikuje slovo b“) jen jako poslední kontrola nad finalisty (na jedné stránce řídká).

### Program = 1 až 3 kroky písaře nad kolem

> „zkusit prostě programy délky 1-3 co nejsou úplně retardované. nastav kolo do nějaké pozice, ala srovnej kolo při řezu 2/3 tak že 3 míří zobáčkem třeba na y na 2. vraž písmeno nebo jednotku někam na kolo. udělej operaci ala najdi znak/část na 1/3/4/2 opiš znak ze 4 pod tím, opiš ho. pokud je pod tím mezera, můžeme to celé zahodit. … najdi na 4 znak. pokud je v lavici, tak ho vem z 2. najdi stejný znak na 2/4 v předchozím kvadrantu. opiš znak.“

- Ne kombinace surových instrukcí VM, ale kroky písaře (makra nad geometrií vrstvy 1), popsané směrem šifrování; VM je zkompiluje a čte pozpátku.
- **Nastavení** (na odstavec): řez 0 / 2 / 3 kotouče, natočení zobáčkem (zobáček prstence X míří na znak S na prstenci 2).
- **Vstup:** znak písmena na prstenci 2 (jednotka na kole 4 jako vstup: chce, teď ne; T129).
- **Kroky:** pod / nad (niť středem znaku), naproti, týž znak na 2 / 4 v dalším / předchozím kvadrantu, najdi znak na 1 / 3 / 4, podmínka „když v lavici, vezmi z 2“.
- **Výstup:** opiš zásah; zásah do mezery = program neplatný. **Kolo 2 i jako výstup:** „dost možná to funguje taky tak že vstup na 2. třeba najdi další stejný znak na 2, ale v jiném kvadrantu. opiš něco. nevím, musíme umět“.
- Programy se stejnou přechodovou tabulkou se slučují.

### Text: jedna stránka

„nechci teď sjíždět víc stránek. chci jednu stránku a pustit to na ní“: f58r, tři odstavce, jeho čtení, klíč (nastavení) po odstavcích, program společný. „prvně bych to zkoušel na definovaných“: první vlna jen na čteních bez `_`. Jeho `_` v závorkách = „nevím, co tam je“ (zesraný znak, typo, dva slité znaky; editor nebere `?`) = žolík na žádnou až dvě jednotky kola, až ve druhé vlně.

### Brána před poolem: kulatá cesta

> „až budou fungovat testy a budeme vědět že umíme najít nějaký jednoduchý algoritmus ala najdi na 2, první kvadrant, skoč na stejný znak v dalším kvadrantu, opiš ze 4, což je fakt primitivní algoritmus co ignoruje všechny ostatní kola a ověříme že když ten program dáme reverzně, leze z toho původní text, tak do poolu.“

Test: primitivní program (znak na 2 v kvadrantu 1 → týž znak v dalším kvadrantu → opiš ze 4) zašifruje známý text; tentýž program pozpátku musí vrátit původní text; a lamač ho v prostoru programů musí najít (dešifrovací hodnotič ho dá nahoru). Teprve pak pool.

### Pool

„rozsekané na hodiny, ty odstavce reálné stránky a nějak musíme každé úloze hodit úlohy co má dělat, vlastně seznam programů. a pak je dělá“: úloha ≈ hodina, nese seznam programů (ne jeden program) nad odstavci f58r; výsledek úlohy = top-k kandidátů s čtením a skóre hodnotiče.

### Rychlost

> „tohle všechno musí běžet rychle a efektivně. ne že dáme do poolu tasky na příštích 500 let. proto chceme vm v cache ideálně, aby fakt jela stylem miliony programů za vteřinu. je to jen pár stringů a pitomých operací. co nevím jak je drahé je měření výstupu“

- Měřit propustnost: programů × nastavení za sekundu na jádro nad stránkou, zvlášť VM a každý stupeň hodnotiče; podíl stavby tabulky proti čtení.
- Stav 2. 11. (hlášení vrstev 3 a 4): Program 0 ~240 000 slov/s na jádro, vlna 1 ~2 400; f58r (373 slov) ≈ 1,6 ms na čtení; vnější hledání natočení (17 × 68 na odstavec) ≈ 2 s na program.
- **Cíl** (RemoteFox 2. 11.: „nemusí to být miliony programů za vteřinu. 5-6 h poolu je naprosto ok“): vlna do ~6 h poolu (~600 jádro-hodin).
- Zrychlení, jen když vlna přes cíl nevejde: tabulka programu jednou pro všechna nastavení a odstavce; natočení jako volný počáteční stav Viterbi místo vnější smyčky; krátké programy v L1/L2. Hodnotič: stupeň 0 zadarmo ve čtení, dražší jen na top-k.

### Reprezentace kola a programu (RemoteFox 2. 11.)

> „klidně alokuj prostě na každý prouh pole o 360 buňkách a skákej po ní po uhlech … skoky do ní jsou nějaké 2*pi*r … sinus kosinus … modulo 360 podle registru posunů“; „360 je málo, to byl jen příklad“; „tohle uděláš jednou a nemusíš to nikdy znova počítat ne? … že všechny programy to reusujou“.

- **Kolo = pole podle úhlu:** každý prstenec (1–4) a pás řady jako pole úhel → položka / znak / mezera, ~3600 buněk (0,1°; víc nemá smysl za přesností skenu). Goniometrie jednou ze skenu, pak jen indexy. Postaví se jednou, uloží s otiskem geometrie (při změně kola spadne nahlas), sdílí ho všechny programy.
- **Registr posunů:** jeden posun na kotouč (řez 0 / 2 / 3); lookup `ring[k][(a + off[disc(k)]) mod N]`. Natočení není konstanta programu.
- **Mapy kroků** (pod / nad, naproti, týž znak v jiném kvadrantu, najdi na 1 / 3 / 4, „v lavici → z 2“, mezera = neplatné) se počítají jednou nad polem a sdílí je všechny programy.
- **Program** = 1–3 kroky; jeho malá tabulka (vstup = znak řady × kvadrant) je jen složení map, ~50 lookupů, žádná kompilace. Programy se stejnou tabulkou se čtou jednou. Obecný kompilátor `asm.py` jen jako kontrola, že složení dá totéž.
- **Výstup VM = proud glyfů řady** (17 znaků kola 2, jak je nakreslené). Žádná abeceda uvnitř hledání. Teprve nad výstupem **rovnák** (řešič záměny glyf → latinka) a hodnotič.

### Co nedělat (poučení ze staré VM)

RemoteFox: „ta dělala očividně spoustu úplně neefektivních kokotin“.
- Jazyk zapečený do hledání: abeceda položená na řadu od jednoho ze 17 startů → každý start celé čtení znovu (17×) a jen jedno pevné pořadí abecedy („rozhodně nenapsali abecedu prostě jen tak abcdef“). Abeceda od startu zůstává jen jako reference rovnáku.
- Stavba plánu a tabulky při každém volání (~10⁴× na program) a natočení jako vnější smyčka místo posunu indexu.

### Pořadí stavby a nasazení

„až budeme mít všechno tohle, testy. až budou fungovat testy … tak do poolu“:
1. Pole kola, mapy kroků, skládání programů, proud glyfů, rovnák a dešifrovací hodnotič (kaskáda s cenou).
2. Testy, z nich hlavní kulatá cesta: primitivní program zašifruje známý text, pozpátku ho vrátí a lamač ho v prostoru najde.
3. Job soubor: úlohy po ~hodině, každá se seznamem programů nad odstavci f58r; vlna do ~6 h poolu.
4. Deploy, `try`, zařazení.
