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
