# Kolo jako přepisovací pravidla

## Myšlenka

Kolo nemusí být šifrovací stroj, který se otáčí; může to být tabulka. Dvojice, které na kole stojí u sebe, by byly pravidla „tohle piš místo tamtoho“: pár značek `o d` na prstencích 1 a 3 znamená `o` → `d`, a položka prstence 3 je tatáž věc jako místa řady sedmnácti, která stojí nad ní (RemoteFox 13. 10. nad první čtvrtinou: `ol` = `daiin`, `dr` = `otey`, `vx` = `ofchey`, `km` = `shes`). Když text pravidla zná, musí po přepisu vypadat víc jako slova knihy nebo jako jazyk než po přepisu zpřeházenou tabulkou.

## Jak

Dvě varianty.

- **Páry značek (I114).** Pár je pravidlo jednoho glyfu za jiný, uplatněné v začátku a jádru slova, oběma směry, samo i s dalšími páry do ±6 políček na témž prstenci. Míra: z přepsaných slov podíl těch, která v knize stojí. Nula: 200 náhodných párů z 15 nejčastějších glyfů. 24 testů.
- **Tabulka po úhlu (I116).** Každá položka prstence 3 (a 1, 4) proti místům řady, jejichž střed leží v jejím oblouku. Osm hypotéz: prstenec 3, 1, 4, 3 a 1 dohromady, 3, 1 a 4 dohromady, střídavě liché a sudé slovo, podle třídy slova, podle čtvrtiny řádku. Přepis oběma směry: slovo knihy rovné položce → značky řady nad ní (A), nebo běh značek řady uvnitř slova → položka (B). Míra: bity textu pod jedním volným klíčem (lamač, 250 řádků rukou 2 a 3, 150 000 tahů), nižší je blíž jazyku. Nula: tatáž tabulka s položkami zpřeházenými mezi oblouky, dvě zpřeházení.

## Kontrola

Zasazený text, který by pravidla znal, ani jedna varianta nemá; jedinou oporou je nula (náhodné páry, zpřeházená tabulka). Verdikt je proto „ne“ jen ve smyslu „nic nad nulou“.

## Co vyšlo

- **Páry značek: ne.** Nejlepší `d` → `o` 0,50 (20. z 200 náhodných párů), `s` → `y` 0,55 (12.), `m` → `l` 0,61 (6., jen 105 slov); při 24 testech jsou dva pod 5 % čekané. Ostatní páry 0,01 až 0,28, uprostřed nuly (průměr 0,19, medián 0,10). Okna ±6 políček nepřidávají (−0,41 až +0,23, bez řádu).
- **Tabulka po úhlu: ne.** Směr slovo → značky −0,05 až +0,04 bitu proti zpřeházené tabulce, směr běh značek → položka −0,07 až +0,09; obojí v rozpětí zpřeházených tabulek. Zasaženo 3 až 10 % slov (A), 150 až 330 běhů (B).

Verdikt: **slabé, přepočítává se**: lamač před opravou 15. 10., bez zasazené kontroly, čtení nad EVA ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) ř. 16, 36).

## Co z toho plyne pro stroj

Dvojice na kole nejsou doslovná přepisovací pravidla, ani jako záměna glyfu, ani jako slovo ↔ značky řady. Zůstává, že skupina značek na prstencích 1 a 3 se slovem za ní je příklad pravidla švu (12 ze 14 skupin, I90): páry fungují jako „po této značce jde tento začátek“, ne jako „tohle místo tamtoho“. Páry se proto vracejí jako substituční tabulka za kolem v patře 4 [kostry](kostra.md).

## Meze

- Páry: jen záměna jednoho glyfu v začátku a jádru; slovo knihy jako měřítko říká, co text zná, ne co je čitelné; prstenec 4 a střed nezkoušené.
- Tabulka po úhlu: pravidla jen jako doslovný přepis, bez otočení kola; zasažena nejvýš desetina slov.

## Soubory a kódy

- Scripty: `scripts/archive/analysis/wheel_pair_rules.py`, `scripts/archive/analysis/wheel_table_rules.py`.
- Výpisy: `data/results/2026-10-13_wheel_pair_rules/wheel_pair_rules_run.txt`, `data/wheel_table_rules_*_run.txt`.
- FAKTA: I114, I116 v [tabulkách měření](../../FAKTA.md).
- Zápisy: [páry značek](../../../remotefox/remotefox_analyza_kola_pokusy.md#jsou-pary-znacek-kola-primitivni-prepisovaci-pravidla), [tabulka po úhlu](../../archiv/EXPERIMENTY_do_2026-10-29.md#kolo-jako-tabulka-pravidel-po-uhlu-osm-hypotez).

Stav: **hotovo** (13. 10.).
