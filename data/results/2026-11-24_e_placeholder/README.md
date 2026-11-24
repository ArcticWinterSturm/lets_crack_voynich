# 2026-11-24 e_placeholder

```toml
jmeno = "e_placeholder"
datum = 2026-11-24
co = "S8 (kacířka K3): běh `e` jako zástup za znaky řady, které text nepíše (`v x 169v 170 171 172`, u čtení `c` i místo 16); `kee` = `k`, `x`, `v`. Mez běhu před a za každým psaným znakem řady = počet nepsaných sousedů v řadě, proti všem přeskládáním řady se stejným počtem psaných a nepsaných míst"
otazka = "Je běh `e` u psaného znaku řady nejvýš tak dlouhý, kolik má ten znak v řadě f57v nepsaných sousedů, a stojí řada f57v v tom líp než přeskládané řady?"
mira = "V = podíl běhů `e` (výskytů) delších než mez; mez běhu mezi X a Y = mez za X + mez před Y (osa: větší z nich); běh bez psaného znaku řady vedle se nepočítá. Orientace (osa): left (obě strany berou levé sousedy, čtení kacířky), right, mirror, cross. Místo 16 (osa): e (psané), c (nepsané), e+self (e psané a jedno `e` běhu je znak sám, mez + 1). Čtení (osa): kanon, ee (`ch` = `ee`, lavice `cXh` = `X ee`)."
nula = "5 000 přeskládání 17 míst řady na kruhu na řádek (stejný počet psaných a nepsaných míst); p = pořadí řady f57v; p opravené = nejlepší ze čtyř orientací proti nejlepší ze čtyř v každém losu"
kontrola = "registrace box.control předem (sha c0867ff3…, 04:38:51Z), pravidlo p <= 0.01 u kanonu, 16=e, left, sum; plant: slova ZL A / B, každý běh oříznutý na mez TAJNÉ náhodné řady (oříznutí na 0 běh smaže): p <= 0,01 v 9 z 10; negativy: neplantovaný text 0 z 10, běhy přesunuté na náhodné mezery téhož slova 0 z 10; prošla. První registrace (377178ba) neprošla na negativu `garbled` (2 z 10), který míchal jen délky a nechal, kde běhy stojí; výpis v souboru v1"
skript = "workbench/b0/2026-11-24_znak/e_placeholder.py (common.py), popis zlomů e_breaks.py"
commit = "viz git log"
verdikt = "zčásti: v jazyce A platí proti nule (p 0,0016, opraveno 0,004), v B a na jeho stránkách slabé (p 0,10 a 0,044); přímá předpověď V = 0 neplatí nikde (A 0,10, B 0,35); v B se láme na `ch`/`sh` + `e` + `d`"
vysledek = "kanon, 16=e, left, sum: V jeho stránky / A / B 0,288 / 0,104 / 0,346, nula 0,604 / 0,623 / 0,626, p 0,044 / 0,0016 / 0,099 (řada f57v 8. z 5 000 v A), opravené p 0,107 / 0,004 / 0,248; ruce 1 / 2 / 3: p 0,002 / 0,19 / 0,047; 16=c: V 0,270 / 0,072 / 0,327, p 0,068 / 0,0004 / 0,140; čtení ee: V 0,531 / 0,431 / 0,498 (16=e), 0,367 / 0,197 / 0,443 (16=c)"
fakta = ["I380"]
soubory = ["e_placeholder_run.txt", "e_placeholder_v1_run.txt", "e_breaks_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree znak_1124), 24. 11. 2026"
```

**Otázka.** Agentka kola (`odstup.md`, S8) na jeho pokyn 24. 11. 2026 (chat agentky kola): „nevydej se jen jednim smerem, dohlidni at se vyzokusi vsechny“; jeho věta k tomu téhož dne: „znaky co tam jsou a kniha je nepise jsou velmi zajimavy; vstupni abeceda, co je vymazana z textu knihy a nikdy se nebere“ a „e/c na kole je mozna neco uplne jinyho“. Hypotéza je kacířky (čtecí agentky), vyslovená až po prohlédnutí textu, bez nuly.

**Předpověď (zapsaná v registraci).** Řada `o l d r v x k m f/p 169v t s 170 171 y e 172`, nepsané `v x 169v 170 171 172`. Meze levé / pravé strany (16=e): `o` 1 / 0, `l` 0 / 0, `d` 0 / 0, `r` 0 / 2, `k` 2 / 0, `m` 0 / 0, `f/p` 0 / 1, `t` 1 / 0, `s` 0 / 2, `y` 2 / 0; při 16=c má `o` vlevo 2 (`172`, `c`) a `y` vpravo 2 (`c`, `172`).

**Výsledek.**

- **Řada f57v stojí v A mezi nejlepšími přeskládáními** (8. z 5 000), i po opravě na výběr orientace (0,004). V B (0,099) a na jeho čtyřech stránkách (0,044) ne. Ruka 1 (= A) 0,002, ruce 2 a 3 0,19 a 0,047.
- **Přímá předpověď neplatí:** hypotéza bez výplně a bez chyb písaře chce V = 0. Zasazený text ho má, rukopis ne: A 10 %, B 35 %, jeho stránky 29 % běhů je delších, než řada dovolí. Varianta e+self (jedno `e` je znak místa 16) srazí V na 3 až 6 %, ale nula s ní taky (12 až 16 %).
- **Kde se láme** (`e_breaks_run.txt`, kanon, 16=e): v B nesou zlom `ch_d` + `e` (1 508), `sh_d` + `e` (748), `t_d` + `ee` (258), tedy koncovka `-edy` po `ch`/`sh`/`t`; `d` má oba sousedy psané (`l`, `r`), mez 0. V A je zlomů 284 z 2 727, nejčastěji `ch_o` / `sh_o` + `ee` (27, 18) a `ch_s` (16). `tee` nesedí (A: za `t` 134 / 64 / 11 běhů o 1 / 2 / 3 `e`, mez 1).
- **Za `p`/`f` není `e` jen v kanonu:** v kanonu A 7 běhů (kacířčino „0 ze 406“ je s jejím tokenizérem), ale se `ch` = `ee` stojí za `p`/`f` běh skoro vždy (A 253 / 83 / 12 běhů o 2 / 3 / 4 `e`). Opora hypotézy je tedy jen tím, že po `p`/`f` se běh `e` píše `ch` nebo lavicí (I173: lavicí 96 až 100 %). Se `ch` a lavicí jako během (čtení ee) je V horší všude (A 0,431) a `tee` taky.
- **Ukázka f66r.54 až .56** (jeho čtení, kanon): všechny běhy sedí. `qok|ee|ody`: za `k` 2 (`x`, `v`) + před `o` 1 (`172`) = 3, běh 2; `qokeey`: za `k` 2 + před `y` 2 (`171`, `170`) = 4, běh 2; `sheky`, `dsheol`: jen jedna strana na řadě, mez 2 a 1, běh 1. Ve čtení ee se láme `choekeey` (`ee` na začátku před `o`, mez 1), `chekeody` (`eee` před `k`, mez 2) a `chctho` (`ee` před `t`, mez 1).

**Místo 16.** Když je `e` samo znak řady (16=e), `e` je na řadě i v textu a hypotéza se mění: běh je pak znak 16 a za ním nepsaní sousedé, tedy jedno `e` je vždycky dovolené (varianta e+self). Taková hypotéza je skoro nevyvratitelná (V 3 až 6 %, nula 11 až 19 %) a řadu f57v od přeskládaných skoro neodliší (p 0,014 A, 0,046 B). Čtení `c` (místo 16 nepsané) dá nejlepší shodu v A (V 0,072, p 0,0004).

**Nová hypotéza z anomálie.** Zlom v B leží skoro celý na `ch`/`sh` + jedno `e` + `d` (2 256 z 3 523 zlomů) a v A skoro chybí (`ch_d` 10). Pokud je `ch` zápis znaku místa 16 (`c`, jeho čtení 26. 10.) a za ním smí stát jeho nepsaný pravý soused `172`, dovolí to právě jedno `e` za `ch`: `ch_d` má 1 508 běhů o jednom `e` proti 123 o dvou, `sh_d` 748 proti 128. Zkusit: mez za `ch` = 1 (pravý soused místa 16) a stejně najít, který nepsaný soused patří `sh`.

**Osy, které rozhodla subagentka (ne on):** orientace čtyřikrát, spojení stran součtem nebo větším, místo 16 třikrát, čtení kanon / ee; `x` a `v` v textu jako nepsané (nepočítají se); běh u znaku mimo řadu (`ch`, `sh`, `q`, rodina `a`, lavice v kanonu) se nepočítá; nula přeskládává všech 17 míst; plant oříznutím běhů skutečného textu, ne generátorem.

**Meze:**
- Kacířka hypotézu zformovala na jazyce A; B je tím pádem nezávislejší zkouška a tam neprošla.
- Síla na polovičním efektu (plant s polovinou běhů oříznutých) je malá: p 0,21 v mediánu (post hoc řádek), takže „slabé“ v B není „ne“.
- Výpočet na ZL kromě jeho čtyř stránek (f49v, f58r, f66r, f85r1), které jdou v jeho čtení. Hypotéza vznikla na celém A včetně f58r a f49v, takže text, který by neviděla, v A není; neviděný je jen B.

**Soubory:** (v této složce; skripty ve `workbench/b0/2026-11-24_znak/`) `e_placeholder_run.txt` (registrace, kontrola, všechny varianty, sousedé, ukázka), `e_placeholder_v1_run.txt` (první registrace, neprošlý negativ), `e_breaks_run.txt` (zlomy).
