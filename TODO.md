# Co dál

Otevřené úkoly v hustém tvaru; plné znění (varianty, návody, zdůvodnění) je v [archivu](docs/archiv/TODO_2026-10-13.md). „T n“ = n-tá odrážka oddílu [Teď](docs/archiv/TODO_2026-10-13.md#ted) v archivu, „N n“ = číslovaný bod za ní; oddíly 1 až 9 mají v archivu stejné nadpisy (např. [4](docs/archiv/TODO_2026-10-13.md#4-zachytne-body-zvenku)). Úklid 17. 10. (hotové body, dlouhá těla): [archiv](docs/archiv/TODO_2026-10-17.md). Hotové pokusy na stránce [Pokusy](docs/POKUSY.md), změny `ZMENY.md`, hypotézy `HYPOTEZY.md`. Teorie o šifře a kole s tím, kdo je řekl, jestli se zkoušely pořádně a s jakým verdiktem: [rejstřík teorií](docs/teorie/README.md) (data v [`teorie.toml`](docs/teorie/teorie.toml)).

Každá otevřená položka nese datum posledního pohledu a stav: běží / čeká na X / nikdo na tom nedělá. Priority: P0 vede k přečtení, P1 zúží hledání, P2 kód a pořádek.

## Kde to stojí

Kolo na f57v je šifrovací pomůcka, text nese obsah, slova na sebe nenavazují (axiomy RemoteFox). Stroj ([šifra](remotefox/remotefox_sifra_zjisteni.md)): kolo nastavené pro stránku, uvnitř řádku pomalý stav a jemné počítadlo, šev; slovo = rám (začátek, koncovka) + jádro (vysoký znak, běh `e`). Kolo jako tabulka, ze které písař opisuje kusy, data nepodporují (I140, I182, I188, I197); jde se po RemoteFoxově postupu: geometrické hledání se čtením zpět ([rodina](docs/distributed/rodiny/geometricke_hledani.md); vlny 1, 2, 3 a popisky nepřečteny; vlny 2 a 3 „ne“ pro skoro úplnou šifru v 86 z 306 a 231 z 272 tříd, jinde slabé, I238, I244; vstup na prstenci 4: vlna 2 slabé, „ne“ v 11 z 252, I246, vlna 3 běží, T120) a interpret kola v C ([rodina](docs/distributed/rodiny/wheel_vm.md)). Tvrdá pravidla programu od 26. 10.: P-A program projde jiným prstencem, P-B žádné „najdi tentýž znak na prstenci“, P-C každé `q` jen z `qokar`. Souhrn [KARTA.md](docs/archiv/KARTA_2026-10-29.md), abeceda [remotefox_abeceda.md](remotefox/remotefox_abeceda.md).

## Teď

### Od RemoteFoxe (co zadal; pohled 29. 10.)

Co zadal RemoteFox sám, jeho slovy. Má přednost před ostatními oddíly; položky se bez něj nepřeformulovávají ani neslučují.

```{todo}
oddil = "Od RemoteFoxe"
```

### Geometrické hledání, interpret a stavba slova (P0, P1)

Hlavní linie luštění: hledání postupu s kolem geometricky (čtení zpět na f66r), interpret programů kola (`wheel_vm`) a modely toho, jak se skládá slovo. Odtud jdou úlohy do poolu.

```{todo}
oddil = "Geometrické hledání, interpret a stavba slova"
```

### Z noci 25./26. 10. (pohled 29. 10.)

Testy a nápady z nočního rozboru 25./26. 10.: atlas tahů, zpětné omezení, kotvy a přepočty měr. Menší kroky, které zúží hledání.

Směr: kolo je pomůcka, ne generátor kusů textu; RemoteFoxovo čtení z 6. 10. „kolo = abeceda nastavení, střed = transpozice ve slově, malá sada pravidel přepisu“ (`remotefox/remotefox_analyza_kola.md` ř. 249, 1713–1717, 1745, 1885–1913) je jediné čtení kola, kterému data neodporují.

```{todo}
oddil = "Z noci 25./26. 10."
```

### Starší (projde se při převodu na data; pohled 29. 10.: stojí, nikdo na tom nedělá, pokud u položky není jinak)

Položky z doby před kanonem abecedy a geometrickým hledáním (zhruba do 23. 10.). Část už neplatí; před prací na nich projít, jestli mají smysl.

```{todo}
oddil = "Starší"
```

## 1. Korpusy a systém měření

Na čem a čím se měří: vrstvy korpusu, sada měr, řez slov. Údržba měřicího základu, ne luštění samo.

Pohled 29. 10.: stojí, nikdo na tom nedělá.

```{todo}
oddil = "1. Korpusy a systém měření"
```

## 2. Řádek a jeho začátek

Co dělá začátek řádku (písmeno navíc, první slovo) a jestli nese nějaké nastavení.

Pohled 29. 10.: stojí, nikdo na tom nedělá.

```{todo}
oddil = "2. Řádek a jeho začátek"
```

## 3. Stroje a šifry

Šifrové modely mimo kolo, které ještě nejsou rozhodnuté: šev za prvním znakem, homofony, mřížka.

Pohled 29. 10.: stojí, nikdo na tom nedělá.

```{todo}
oddil = "3. Stroje a šifry"
```

## 4. Záchytné body zvenku

Co by šlo opřít o něco mimo samotný text: sloupec na f49v, herbář v plném rozlišení, literatura.

Pohled 29. 10.: stojí; paleograf a páry od lidí čekají na lidi zvenku.

```{todo}
oddil = "4. Záchytné body zvenku"
```

## 5. Popisky a názvy

Popisky u kreseb a jména (rostlin, hvězd) jako místa, kde by mohl být znám otevřený text.

Pohled 29. 10.: stojí, nikdo na tom nedělá.

```{todo}
oddil = "5. Popisky a názvy"
```

## 6. Obrázky očima

Práce s kresbami bez počítání: herbář stránku po stránce, co obrázky vyprávějí, jak se kresba váže k textu.

Pohled 29. 10.: stojí, nikdo na tom nedělá.

```{todo}
oddil = "6. Obrázky očima"
```

## 7. Čísla

Hledání čísel a číslovek psaných slovy.

Pohled 29. 10.: stojí, nikdo na tom nedělá.

```{todo}
oddil = "7. Čísla"
```

## 8. Prezentace

Jak web a výsledky vypadají pro čtenáře: vzhled, přepis nad skenem, odkazy mezi strojem a jeho výsledkem.

Pohled 29. 10.: stojí, nikdo na tom nedělá.

```{todo}
oddil = "8. Prezentace"
```

## 9. Údržba

Kód, nástroje, staré audity a věci odložené, dokud RemoteFox neřekne. Nic z toho nevede přímo k přečtení.

Pohled 29. 10.: stojí, nikdo na tom nedělá. Hrubá síla po programech, síto a kostra se od 26. 10. nepouštějí (test síly I199, I205; opis kusů kola odporuje I224); jejich položky níž čekají, až se k nim směr vrátí.

```{todo}
oddil = "9. Údržba"
```
