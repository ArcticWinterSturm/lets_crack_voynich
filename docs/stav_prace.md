# Stav práce k 6. 10. 2026, 19:30

*Předávka před restartem Claude. Kdo pokračuje, čte tohle první; až bude zpracované, soubor se má přepsat nebo smazat.*

## Co doběhlo

**Lamač tabulkové šifry nad pěti podobami textu** doběhl 6. 10. v 19:28 a je zpracovaný: výpisy v `data/table_solver_<podoba>_*.txt`, zápis v `EXPERIMENTY.md` („Najde lamač v rukopisu tabulku…“, odstavec „Pět podob textu“), F27, `ZMENY.md`, `docs/log.md`. Výsledek: nic v žádné podobě. Nula po celých psaných slovech nebyla potřeba, protože skutečný text nevyšel ani nad obyčejnou nulu.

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
