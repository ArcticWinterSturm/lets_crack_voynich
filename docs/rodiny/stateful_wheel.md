# Stateful Wheel na f66r

## Myšlenka

Kolo se otáčí během psaní: po každém písmenu, slově, čtvrtině nebo podle toho, co se zrovna napsalo. Bezstavové kolo nápis latinkou na f66r vylučuje už úvahou ([studie a](../studie/f66r_a_latinsky_napis.md)): když `uen mue clef` šifruje `otcheo daiin chty` písmeno po položce, musí `e` na konci `mue` dát konec `daiin`, a ten by musel stát i v `otcheo` a `chty`; nestojí. Kolo se stavem to dovolí. Stránka f66r je pro to nejlepší zkušební kámen, protože má vedle sebe latinku a písmo knihy.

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
- Rosetta, plný běh přes všechny programy: počítá se, zatím 364 ze 715 kusů (kruh 2: 364 z 625, kruh 4: 0 z 90), **0 zásahů** na rukopisu (1,26·10⁹ zkoušených konfigurací slitě, 2,37·10⁹ po slovech) i na nulách.
- Parallel Line, vzorek (44 dvojic program × pravidlo): 0 párů na rukopisu, 0 na nule.
- Page Key: bez prošlé kontroly, bez verdiktu.

Verdikt: **zatím nic**, rozhodne doběhnutý plný běh Rosetty.

## Co z toho plyne pro stroj

Zatím nic nového: vzorek nenašel konfiguraci, která by nápis složila, ale nenašel ji ani na nulách, takže je to jen „zatím nic“. Kdyby plný běh zásah na rukopisu našel a na nulách ne, byl by to první přímý důkaz kola se stavem.

## Meze

- Plný běh Rosetty zatím jen z části (kruh 4 nezačal); Parallel Line jen vzorek; dvouvětvové programy (asi 1,4·10¹¹) se nevyčíslují.
- Page Key nemá soudce, který by prošel kontrolou.
- Nápis se čte dvěma způsoby (`ykeeschem` / `ykeischem`); Rosetta zkouší jen čtení `u en mue clef`. Ostatních 299 čtení latinky zkouší [kostra kola](kostra.md) (0 z 2 950 272 konfigurací).

## Soubory a kódy

- Scripty: `scripts/f66r_stateful_wheel.py`, `scripts/lamac_f66r.py` (plný běh po kusech).
- Výpis: `data/f66r_stateful_wheel_run.txt`.
- FAKTA: I129 v [tabulkách měření](../FAKTA.md).
- Zápis: [Stateful Wheel na f66r](../EXPERIMENTY.md#stateful-wheel-na-f66r-i129); studie [a nápis](../studie/f66r_a_latinsky_napis.md), [b stejný text dvakrát](../studie/f66r_b_stejny_text_dvakrat.md), [c otočení per řádek](../studie/f66r_c_rotace_per_radek.md).
