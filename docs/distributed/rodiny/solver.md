# Reverzní solver a žebřík volnosti

## Myšlenka

Místo šifrovat dopředu vzít slovo rukopisu a zeptat se kola: z jakých kousků, které program kola umí napsat, se dá to slovo složit, a při jakém otočení kola? Když slova jednoho řádku vznikla při jednom nastavení kola, musí najít společné otočení. Je to tvrdá vazba: řádek, který při žádném otočení nejde složit, program zabije.

## Jak

- Slova rukou 2 a 3 (2 328 řádků) se rozsekají na texty, které program kola píše; ke každému kousku se hledají otočení, při kterých vznikl, a slova řádku musí mít aspoň jedno společné.
- Míra: podíl řádků, které mají aspoň jedno čtení, a medián počtu otočení na řádek.
- **Dvě nuly**: slova zpřeházená přes celý text (drží slovník, ne pořadí) a kolo se zpřeházenými prstenci.
- **Žebřík volnosti** (I126): když jeden program nestačí, postupně povolovat víc a hledat stupeň, kde se rukopis od nul odlepí. Stupeň 1 jeden program na celý text, 2 program na řádek, 3a tabulka nejvýš deseti programů, ze kterých si slovo jeden vybere (žíhá se), 4 volno pro každý kousek.
- **Kánon `cXh`**: kolo nemá `ckh`, `cth`, `cph` jako jeden znak, má jejich díly. Kánon abecedy je čte jako `e` + vysoký znak + `e`, v pořadí `ete`, `eet` nebo `tee`; solver zkouší všechna tři. Bez toho se 708 z 2 328 řádků (30 %) nedalo složit vůbec a vypadalo to jako signál; s kánonem jde složit každé slovo a všechna tři pořadí dávají totéž.

## Kontrola

Francouzština zašifrovaná programem s pevným otočením řádku. Zasazený text drží své otočení na 67 z 67 řádků (stupeň 1), zasazený pár program a otočení 66 z 66 (stupeň 2), zasazená šifra se drží ve všech 144 bězích žebříku. **Prošla.**

## Co vyšlo

- **Jeden program na celý text** (I125, 25 programů): jeden program vysvětlí nejvýš 78,1 % slov a jediné nevysvětlené slovo zabije řádek. S čtením zůstane nejvýš 1,7 % řádků rukopisu, u nul 0 až 4,1 %; medián 0 všude. Mezi „řídký program zabije rukopis“ a „hustý program neořeže nic“ není pásmo, kde by vazba měřila.
- **Žebřík, tabulka deseti programů** (I126, 144 běhů: tři řezy × tři pořadí uvnitř `cXh` × dva seznamy programů × osm seedů): na řezu 2/3 se seznamem v1 má čtení 90,9 až 94,6 % řádků rukopisu a 88,8 až 94,3 % řádků zpřeházených slov. Seznam v2 vysvětlí 100 % řádků u každého textu, i u zamíchaného kola. Oddělený je 1 běh ze 144, a to zaseknuté hledání na nule.

Verdikt: **slabé, přepočítává se**: rukopis přes `corpus` `merged` (`t`→`k`, lavice se `s`/`r`/`d` → `ee`), jedno nevysvětlené slovo zabije řádek ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) ř. 15). Nahrazuje ho měkký solver nad kolem (`scripts/archive/solver_kolo.py`): krok k po slově ne ([I147](../../archiv/EXPERIMENTY_do_2026-10-29.md#mekky-solver-nad-kolem-krok-k-po-slove-i147)); solver s naučeným pohybem (`scripts/archive/solver_kolo_motion.py`) slabé, konec předchozího slova pohyb neřídí ([I156](../../archiv/EXPERIMENTY_do_2026-10-29.md#solver-s-naucenym-pohybem-kola-i156)).

## Co z toho plyne pro stroj

Na každém řezu se rukopis chová jako zpřeházená slova: solver vidí jen slovník rukopisu, ne pořadí. To, že kolo slova rukopisu umí napsat, nic neříká, umí to i pro zpřeházený text. Rozhodnout musí míra dopředu (jak vypadá zašifrovaný text), ne otázka „dá se to složit“.

## Meze

- Jedno otočení na řádek; stav uvnitř slova a homofony mimo.
- Ze žebříku se žíhal jen stupeň 3a; stupeň 3b (přepisová tabulka koncovek a záměn) se nepouštěl.

## Soubory a kódy

- Scripty: `scripts/archive/reverzni_solver.py` (`--ladder`, `--bench`), `scripts/archive/lamac_solver.py`.
- Výpisy: `data/results/2026-10-16_reverzni_solver/reverzni_solver_run.txt`, `data/results/2026-10-16_reverzni_solver_ladder/reverzni_solver_ladder_run.txt`.
- FAKTA: I125, I126 v [tabulkách měření](../../FAKTA.md).
- Zápisy: [reverzní solver](../../archiv/EXPERIMENTY_do_2026-10-29.md#reverzni-solver-slova-rozsekana-na-polozky-kola-otoceni-sdilene-na-radku-i125-brana), [žebřík volnosti](../../archiv/EXPERIMENTY_do_2026-10-29.md#reverzni-solver-zebrik-volnosti-i126); kánon abecedy `../../remotefox/remotefox_abeceda.md`.

Stav: **hotovo** (16. 10.).
