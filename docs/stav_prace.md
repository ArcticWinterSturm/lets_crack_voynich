# Stav práce k 6. 10. 2026, 15:01

*Předávka před restartem Claude. Kdo pokračuje, čte tohle první; až bude zpracované, soubor se má přepsat nebo smazat.*

## Co běží

**Lamač tabulkové šifry nad zbylými podobami textu**, odpojeně od jakékoli relace:

- fronta `/tmp/claude-1000/voynich-solver-forms/queue.py`, průběh v `queue.log` tamtéž, výstupy vedle ní jako `<podoba>_bench.txt`, `<podoba>_run.txt` a `<podoba>_run_23.txt`;
- pořadí: `standing` (jen rukopis; stolice je už v `data/table_solver_standing_bench.txt`), `loose`, `careful`, `cleaned`;
- tři procesy, skončí řádkem `ALL DONE` asi v 19:30. Do té doby nepouštět nic dalšího těžkého (stroj má čtyři jádra);
- kontrola: `cat /tmp/claude-1000/voynich-solver-forms/queue.log`;
- kdyby ji restart zabil: z `STEPS` v `queue.py` umazat hotové kroky a pustit `cd /tmp/claude-1000/voynich-solver-forms && (setsid nohup python3 queue.py > /dev/null 2>&1 &)`.

Proč běží: lamač (F27, F29, F30) běžel jen nad textem, jak je psán. Mezery rukopisu nejsou spolehlivé hranice slov a zadání říká měřit přes všech pět podob. Námitka RemoteFox ze 6. 10. odpoledne.

## Co udělat, až doběhne

1. Zkopírovat výstupy do `data/` jako `table_solver_<podoba>_bench.txt`, `table_solver_<podoba>_run.txt`, `table_solver_<podoba>_run_23.txt`.
2. Dopsat pět podob do zápisu lamače (`EXPERIMENTY.md`, „Najde lamač v rukopisu tabulku…“), do F27 v `docs/FAKTA.md`, do odrážky ve `ZMENY.md` a do `docs/log.md`. Z „Právě se dělá“ smazat větu, že výsledek platí jen pro text, jak je psán.
3. Zatím známé: stolice v podobě `standing` najde zasazenou tabulku z 97 až 99 % i se 60 % nulových slov u všech rukou.
4. Pozor u podob po řezu (`standing`, `loose`, `careful`): řez sám vyrábí pořadí, protože kusy jednoho slova stojí vedle sebe. Zisk nad obyčejně zamíchaným textem tam ještě neznamená šifru. Když skutečný text nad obyčejnou nulu nevyjde, je to čistý záporný výsledek. Když vyjde, je potřeba nula, která prohazuje celá psaná slova i s jejich kusy: `table_cipher_bench.text` musí držet, které kusy patří k jednomu psanému slovu, a `seam_shuffled` dostat volbu míchat po psaných slovech. To zatím napsané není.

## RemoteFoxova teorie kola

- Formalizace je od 6. 10. odpoledne v `ZNACKY.md`, oddíl „RemoteFoxova teorie kola“ (za popisem listů a měřeními, před „Co dál“; tak to chtěl) (přestěhována z `HYPOTEZY.md` na jeho pokyn; tam zůstal krátký odstavec). Zápisy jejích testů patří taky do `ZNACKY.md`.
- Potvrzeno 6. 10. odpoledne (už v nové relaci): „transpozice“ je úprava slova, tedy nahrazený kus slova nebo přidaná koncovka „nebo něco takového“, ne přehazování slov v řádku. Zapsáno v kroku 2 formalizace a ve `ZNACKY.md`.
- Potvrzeno tamtéž: „aby nebylo stejné jako předchozí písmeno“ znamená první znak řádku nad ním („to je to, co jsme naměřily“, E20).
- Obě místa, která si hlavní relace vyložila sama, tím sedí. Výslovné „měř“ k testům 1 až 5 zatím nepadlo.
- Sloupec `p o r y e ɔ` na f49v prověřen řádek po řádku (vlastní oddíl ve spisu); k tomu bod 9 v „Co by rozhodlo“. Rešerše literatury k f57v: `docs/reserse/f57v_literatura.md` (agent, 6. 10. odpoledne).
- Doplněno 6. 10. odpoledne na jeho pokyn (blok „Co k tomu RemoteFox dodal“ v oddílu): znak na začátku a zdvojení, popisky jako hlavní opora, měřit hlavně na normalizovaném korpusu. K tomu body 7 a 8 v „Co by rozhodlo“. E20 stojí jen na textu, jak je psán, a má se přeměřit první.
- 6. 10. k večeru: svolení měřit („postav to a změř“). Pořadí: stroj se sléváním a stavem (bod 10), E20 na normalizovaném korpusu, testy 2 a 3 uvnitř archu, šev jako pootočení (bod 11). Přeskládání slov má nízkou prioritu. Šifry písmeno na slovo jsou mimo jeho hypotézu („šifra není neefektivní“).
- 6. 10. večer: postaven bucket korpus (šestá podoba; `docs/pozorovani/bucket_korpus.md`, A49). Stroje proti němu změřené nejsou. Druhá relace mezitím měří značky na kole a pomůcku podle teorie (I37 až I39); nezdvojovat.
- Stav: jako celek neměřená. Dosavadní testy měřily jednu vrstvu a průměrovaly přes stránky, nebo měřily jen četnosti a tvary.
- Další krok, až RemoteFox formalizaci potvrdí: testy 1 až 5 z odstavce „Co by rozhodlo“ (uvnitř archu, se zasazenou kontrolou). Nepouštět bez jeho slova; chtěl nejdřív vidět, že si rozumíme.
- Před měřením projít všechny dosavadní pokusy po částech teorie (co vidí význam, co jen četnosti, co průměruje přes stránky), aby se nic neměřilo počtvrté. Zamýšleno jako workflow čtenářů, kteří jen čtou; nepuštěno.

## Co je z 6. 10. hotové a zapsané

- noční měření a šestá recenze; ranní zkoušky ke kolu (I36 tabulka otáčená švem, F28 skladba řádku); přestavěný lamač (F27 celá slova, F29 slova bez začátku, F30 vrácená prohození); sedmá recenze (`docs/pozorovani/recenze_2026-10-06_d.md`);
- commity `37b68cf`, `74d0828`, `33b3621`, `5f48107`, `5d2f790` a commit s tímhle souborem; nic se nepushuje;
- lamač má nově volbu `--form` (podoba textu), `--unit`, `--order`, `--hands`.
