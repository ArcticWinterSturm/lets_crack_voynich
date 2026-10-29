# Nastav kolo podle znaku a čti

## Myšlenka

Na několika místech rukopis dává dvojici „znak a slovo vedle něj“: znak před řádkem na f49v a f76r a první slovo řádku, znak sloupce f66r a slovo vedle, poslední značka skupiny na prstencích 1 a 3 kola a slovo za ní, písmeno navíc na začátku řádku a slovo pod ním. Kdyby znak říkal, jak nastavit kolo, pak kolo nastavené znakem A ukáže položku, ze které se dá vyčíst slovo B. Zadání RemoteFox 12. 10.: pustit na nastavení kola constraint solver, který teorie vyřazuje.

## Jak

Teorie je jedna volba z každého řádku:

- kde znak A stojí: řada sedmnácti (prstenec 2), její kopie 1 až 4, nebo prstenec 4;
- proti čemu se otáčí: ukazatel `v` prstence 4, `vo` prstence 3, nakreslená počáteční čára (309°), nebo bez otočení;
- co se otáčí: prstence 3 a 4 dohromady;
- kde se čte: pevný prstenec 1 pod ukazatelem otočených prstenců, nebo otočený prstenec 3 pod pevnou značkou;
- geometrie: nejbližší položka, každá položka v okně, každá položka čtvrtiny;
- rys slova, který se porovnává: první glyf, poslední glyf, začátek, koncovka, první glyf jádra.

Celkem 825 konzistentních teorií. Teorie dává trefu, když rys slova B je týž rys přečtené položky. **Nula**: slova téhož zdroje zpřeházená mezi znaky; z = odstup tref od nuly. Teorie se řadí podle tref nad nulou na listech a kole (kde je A vypsané), kniha stojí vedle.

## Kontrola

Páry vyrobené jednou teorií (náhodný znak řady A, slovo = položka, kterou teorie přečte): zasazená teorie vyjde v 60 ze 60 případů, z +14. Prostor je zdegenerovaný: 76 teorií má na kontrole z ≥ 3. **Prošla**, s tou výhradou.

## Co vyšlo

- Listy a kolo: nejlepší teorie z +3,2 až +3,8 (trefy 3 z 19, 1 z 5, 4 z 25, 4 z 15), při 825 teoriích tedy náhoda.
- Kniha (písmeno navíc, šev): až z +12, ale proti kolu s přeházenými položkami jen +1,3 až +3,0. Trefy dělá tabulka písmene navíc (E14), ne kolo.

Verdikt: **slabé, přepočítává se**: slova přes `extra_letter.read` a `lines.GLYPHS` nad EVA ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) ř. 18).

## Co z toho plyne pro stroj

Znak vedle slova není nastavení kola, ze kterého se slovo přečte, na žádném z listů ani na kole. Znaky před řádky ani nic neříkají o celém řádku (I99, I104).

## Meze

- Zdegenerovaný prostor (76 rovnocenných teorií na kontrole); malé zdroje (5 až 25 párů).
- Jen otočení prstenců 3 a 4 dohromady, jen čtení jedné položky nebo okna.

## Soubory a kódy

- Scripty: `scripts/archive/wheel_pair_solver.py`, `scripts/archive/wheel_pair_solver_null.py`.
- Výpisy: `data/results/2026-10-12_wheel_pair_solver/wheel_pair_solver_run.txt`, `data/results/2026-10-12_wheel_pair_solver_null/wheel_pair_solver_null_run.txt`.
- FAKTA: I100 v [tabulkách měření](../../FAKTA.md).
- Zápis: [nastavení kola podle znaku](../../../remotefox/remotefox_analyza_kola_pokusy.md#vyrabi-nektere-nastaveni-kola-podle-znaku-slovo-vedle-nej).

Stav: **hotovo** (12. 10.).
