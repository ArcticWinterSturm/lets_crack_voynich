# Stateful Wheel na f66r

## Myšlenka

Kolo se otáčí během psaní: po každém písmenu, slově, čtvrtině nebo podle toho, co se zrovna napsalo. Bezstavové kolo nápis latinkou na f66r vylučuje už úvahou ([studie a](../../studie/f66r_a_latinsky_napis.md)): když `uen mue clef` šifruje `otcheo daiin chty` písmeno po položce, musí `e` na konci `mue` dát konec `daiin`, a ten by musel stát i v `otcheo` a `chty`; nestojí. Kolo se stavem to dovolí. Stránka f66r je pro to nejlepší zkušební kámen, protože má vedle sebe latinku a písmo knihy.

## Jak

Prostor: programy kruhu 2 i 4 s cestami do 5 kroků (370 678 různých tabulek) × 77 pravidel otáčení po písmenech nebo 145 po slovech × 68 startů kola. Tři testy:

- **Rosetta**: latinka `u en mue clef` → `otcheodaiin chty ykeeschem` / `ykeischem` (dvě čtení posledního slova). Hledá konfiguraci a klíč, pod kterými latinka dá přesně tenhle text.
- **Parallel Line**: 13 párů řádků bloku f66r, které se liší nejvýš o slovo, jako tatáž posloupnost položek ze dvou startů kola.
- **Page Key**: jeden program a klíč na celou stránku, soudí jazykový model.

**Nuly**: tři zamíchaná kola, pět náhodných cílů místo nápisu, zamíchané páry řádků.

## Kontrola

- Rosetta: kontrola našla zasazenou konfiguraci (`k2 below whole`, otáčení `char+17`, start 5) mezi 89 konfiguracemi, které nápis složí. **Prošla.**
- Parallel Line: **prošla.**
- Page Key: **neprošla.** Jazykový soudce zasazený klíč nenajde (5,95 bitu na písmeno proti 3,06 otevřeného textu, 9 písmen správně ze 120).

## Co vyšlo

- Rosetta, vzorek každého 2000. programu: **0 zásahů** na rukopisu, na zamíchaných kolech i na náhodných cílech.
- Rosetta, plný běh přes všechny programy (715 kusů ze 715: kruh 2 625, kruh 4 90): **0 skládajících konfigurací** rukopisu ze 3 881 740 016 zkoušených slitě a 7 309 770 160 po slovech (oba cíle dohromady); zamíchaná kola 0 z 11 645 220 048 / 21 929 310 480, náhodné cíle 0 z 9 704 350 040 / 18 274 425 400.
- Parallel Line, vzorek (44 dvojic program × pravidlo): 0 párů na rukopisu, 0 na nule.
- Page Key: bez prošlé kontroly, bez verdiktu.

Verdikt: **Rosetta ne** (kontrola prošla, plný běh 0 zásahů); Parallel Line jen vzorek, Page Key bez verdiktu.

## Co z toho plyne pro stroj

Kolo se stavem v téhle rodině (jedna cesta po kole do 5 tahů, jeden výpis, klíč písmeno → jedna položka, řez 2/3) `u en mue clef` do nápisu nezašifruje při žádném pravidle otáčení a startu. Spolu s kostrou kola (I130, I131) zbývají pro nápis jiné rodiny: substituční tabulka z prstenců 1 a 3, homofony, dvě cesty po kole, další řezy.

## Meze

- Rosetta jen řez 2/3 a jedno čtení latinky; kusy plného běhu kontrolu nenesou (kontrola je běh `plant`); Parallel Line jen vzorek; dvouvětvové programy (asi 1,4·10¹¹) se nevyčíslují.
- Page Key nemá soudce, který by prošel kontrolou.
- Nápis se čte dvěma způsoby (`ykeeschem` / `ykeischem`); Rosetta zkouší jen čtení `u en mue clef`. Ostatních 299 čtení latinky a čtení písmeno po písmenu zkouší [kostra kola](kostra.md) (0 z 2 950 272 a 0 z 11 801 088 konfigurací).

## Soubory a kódy

- Scripty: `scripts/archive/analysis/f66r_stateful_wheel.py`, `scripts/archive/lamac_f66r.py` (plný běh po kusech).
- Výpisy: `data/f66r_stateful_wheel_run.txt` (kontroly a vzorek), `data/results/2026-10-17_f66r_rosetta_summary/f66r_rosetta_summary_run.txt` (součet plného běhu, `scripts/archive/f66r_rosetta_summary.py`), `data/pool/lamac_f66r_k*_c23_*_run.txt` (kusy plného běhu, řádek `SUMMARY`).
- FAKTA: I129 v [tabulkách měření](../../FAKTA.md).
- Zápis: [Stateful Wheel na f66r](../../archiv/EXPERIMENTY_do_2026-10-29.md#stateful-wheel-na-f66r-i129); studie [a nápis](../../studie/f66r_a_latinsky_napis.md), [b stejný text dvakrát](../../studie/f66r_b_stejny_text_dvakrat.md), [c otočení per řádek](../../studie/f66r_c_rotace_per_radek.md).

Stav: **hotovo** (Rosetta 17. 10., plný běh 715 kusů, 0 zásahů).
