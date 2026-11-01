# 2026-11-01 bench_ligature_opener

```toml
jmeno = "bench_ligature_opener"
datum = 2026-11-01
rodina = ""
co = "Lavice s vysokým znakem (ckh, cth, cph, cfh): řídí se ligaturou (X vedle ch / ee uvnitř položky kola), nebo otvírákem (c místa 16 řady + X)? Čtyři stránky katalogu obálky a kniha, prstenec 2 výstupem i jen vstupem."
otazka = "Pokračuje lavice do písmen, která na kole stojí kolem ligatury X ee / X ch (okees okeey okeeod lkeeol oteeody tchor pchchy soefchees ofchey), víc než náhoda (ligatura), nebo pokračuje X do písmene za lavicí jako běh položky (otvírák)?"
mira = "J2 = podíl lavic, u nichž ligatura s písmenem před nebo za lavicí je jeden běh položky kola; J1x = podíl lavic, u nichž X s písmenem za lavicí je běh položky a ligatura to nevysvětlí; E2, E1x = totéž minus přesné očekávání při šibenicích rozdaných mezi lavice. Abeceda kola (sh, ch znaky kola), běhy 2–4 písmen se šibenicí."
nula = "X: šibenice rozdané mezi lavice (kontext drží), hodnota J, 1 000 losů. Kolo: jednotky každého prstence rozdané po místech jeho položek, ligatury pevně (délky položek a zásoba drží), hodnota E, 1 000 losů. Viděno = p ≤ 0,01 proti oběma (p z pořadí). Nula zadání (pořadí položek v prstenci) J nehne: 50 losů, 0 změn."
kontrola = "Zasazení písaři na skutečném kole, jedno slovo na lavici (délka, místo lavice, šibenice z rukopisu), ~4 % lokálních chyb: ligatura, otvírák, kanon (+ holá ligatura, osamělé X); čtyři stránky 20 textů, kniha 6. Ligatura: čtyři stránky prošla (zasazená ligatura viděna v 38 a 39 ze 40 řádků, otvírák a kanon nanejvýš 1 ze 40), kniha neprošla (zasazená ligatura proti kolu p ≈ 0,03, 0 ze 6). Otvírák: neprošla nikde (zasazený otvírák proti kolu 0 ze 20 / 0 ze 6)."
skript = "scripts/analysis/kolo/bench_ligature_opener.py"
skripty = ["scripts/analysis/kolo/bench_ligature_opener.py", "scripts/box/wheel/envelope.py"]
commit = "e8e4d196"
verdikt = "ne"
vysledek = "Ligatura na čtyřech stránkách ne (53 lavic; J2 0,377 proti nule 0,382, p 0,64 proti šibenicím a 0,46 proti kolu; kontrola prošla, síla 0,91 až 0,97, test by viděl 0,38 až 0,47 zasazeného efektu). V knize (2 017 lavic) malý přebytek proti šibenicím (E2 +0,023, z 3,8, p 0,001, desetina zasazeného), proti kolu ne (p 0,28), kontrola proti kolu ale neprošla. Otvírák se proti rozdanému kolu nedá poznat ani zasazený (kontrola neprošla): nerozhodnuto; v knize jde X za lavicí proti němu (E1x −0,022, p 0,999 proti šibenicím)."
fakta = ["I250"]
soubory = ["bench_ligature_opener_run.txt", "bench_ligature_opener_summary.json"]
data_v_gitu = true
vyplneno = "ručně (agentka bench, 1. 11. 2026)"
```

**Otázka.** RemoteFox 1. 11.: „musíme nějak vysvětlit že na kole nejsou znaky v lavici kromě sh a ch“; „na kole divné c/e … vypadá to fakt jako začátek lavice“; ke dvěma vysvětlením „jsou to dobré vysvětlení a chtělo by to testovat obě“; k prstenci 2: „myslím že kolo 2 je vstup, ale samozřejmě si tím jistý nejsem“. (1) otvírák: `c` lavice = znak místa 16 řady (pás q1 při 34°: otevřené `c` s tahem; bez prstence 2 místo 8 prstence 4 při 8°, stejný tvar), X odkudkoli, zavírací půlka lavice není kus kola. (2) ligatura: X stojí na kole hned vedle `ch` / `ee` v jedné položce a lavice je ten běh psaný přes sebe. Na kole je ligatura vždy X první (`kee`, `tee`, `tch`, `pch`, `fch`), žádná šibenice nestojí za `ch` / `ee`.

**Zdroj textu.** Běh 1: čtyři stránky katalogu obálky (f49v, f58r, f85r1 jeho čtení, f66r textové řádky z papíru), 1 135 slov, 53 lavic (`ckh` 15, `cth` 23, `cph` 12, `cfh` 3), holé `c` žádné. Málo na otvírák, proto běh 2: kniha, text odstavců přes `box.sources` (jeho čtení, kde stránku přečetl, jinde ZL), 35 048 slov, 2 017 lavic (864 / 889 / 198 / 66); holé `c` (147, z toho 79 před šibenicí) test nebere.

**Míra a nuly.** Viz hlavička a docstring skriptu. Lavice = jednotka slova se šibenicí, kontext = písmeno jednotky před a za lavicí. Proti kolu se měří přebytek E (co stojí na tom, kterou šibenici lavice má), protože úroveň J se s každým rozdaným kolem hýbe. Rozdané kolo drží ligatury na místě, takže měří jen to, co stojí kolem nich.

**Předpověď (zapsaná v registraci před měřením rukopisu).** Ligatura: zasazená vidět proti oběma nulám, otvírák a kanon ne; na rukopisu ligatura platí, když J2 projde proti oběma. Otvírák: sonda ukázala, že zasazený otvírák se proti rozdanému kolu nedá poznat ani v desetinásobku čtyř stránek, takže jeho kontrola má neprojít a (1) je pak nerozhodnuto, ne vyloučeno. Prstenec 2: hodnoty rukopisu se mezi nastaveními nesmí změnit (běhy 2–4 písmen na řadě nestojí). Očekávání agentky: J2 proti šibenicím v knize ano, proti kolu otevřené.

**Výsledek.**

| text | vysvětlení | kontrola | rukopis proti šibenicím | rukopis proti kolu | verdikt |
|---|---|---|---|---|---|
| čtyři stránky | ligatura (J2) | prošla | J2 0,377, nula 0,382, p 0,64 | E2 −0,005, p 0,46 | ne (síla 0,91 / 0,97) |
| čtyři stránky | otvírák (J1x) | neprošla (zasazený 0 / 20 proti kolu, 5 / 20 proti šibenicím) | J1x 0,434, nula 0,432, p 0,57 | E1x +0,003, p 0,24 | nerozhodnuto |
| kniha | ligatura (J2) | neprošla (zasazená proti kolu p ≈ 0,03, 0 / 6) | J2 0,483, nula 0,460, z 3,8, p 0,001 | E2 +0,023, p 0,28 | slabé (malý přebytek, kolo ho nevysvětlí) |
| kniha | otvírák (J1x) | neprošla (zasazený 0 / 6 proti kolu) | J1x 0,477, nula 0,499, z −3,5, p 0,999 | E1x −0,022, p 0,71 | nerozhodnuto, rukopis jde proti |

Prstenec 2 jen jako vstup: hodnoty rukopisu i nula šibenic beze změny (čísla výše platí pro obě nastavení), verdikty stejné. Liší se jen kontroly: bez řady stojí `p` jen v `pchchy` a `opaiin`, takže zasazený otvírák u `cph` píše `pch…` a v knize ho míra ligatury vidí ve 3 ze 6 textů.

**Meze.** Proti rozdanému kolu má test strop daný kolem, ne textem: ligatur je 9 a kolem nich 18 míst, takže ani dokonalý zasazený písař nepřekročí v knize p ≈ 0,03 (víc lavic nepomůže, směs šibenic knihy má málo `p`). Otvírák s pokračováním z X se od náhody na kole nedá odlišit vůbec (šibenice na kole pokračují do nejčastějších písmen) a otvírák bez pokračování (osamělé X) ani holá ligatura (jen řez `kee` / `tee` / `pch` / `fch`) se písmeny nedají poznat nikdy: „ne“ u ligatury říká, že lavice čtyř stránek nepokračuje do sousedů ligatury, ne že písař ligaturu nepoužil jako holý řez. Plant píše jen slova s lavicí (jedno na lavici), délky a místa lavic z rukopisu. Otvírák v plantu bere zbytek položky od X, to je doplněk agentky, RemoteFox řekl jen „X odkudkoli“.

**Soubory.** `bench_ligature_opener_run.txt` (hlavičky registrací, tabulky kontrol, lavice čtyř stránek s J, nejlevnější rozklad každého slova s lavicí jako otvírák a jako ligatura), `bench_ligature_opener_summary.json`.
