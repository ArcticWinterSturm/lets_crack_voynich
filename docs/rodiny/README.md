# Rodiny pokusů s kolem

**Rodina** je jedna představa o tom, jak se kolem z f57v šifruje, a k ní nástroj, který ji zkouší naplno: všechny programy kola, všechna otočení, všechny klíče. **Kontrola** je náš vlastní text zašifrovaný známým klíčem, který nástroj musí najít naslepo; dokud ho nenajde, jeho „rukopis nečte“ nic neznamená a verdikt je jen „slabé“.

Každé číslo se čte jako odstup od **nuly**: tentýž výpočet na kole, jehož položky jsou zpřeházené (nebo na zpřeházeném textu). Pojmy kola (program, řez, položka) vysvětluje [Šifra: co o ní odhadujeme](../../remotefox/remotefox_sifra_zjisteni.md#hruba-sila-pres-kolo-14-az-16-10).

| rodina | co testuje, jednou větou | kontrola | verdikt | stránka |
|---|---|---|---|---|
| Síto programů kola | zašifruje francouzštinu každým programem kola a ptá se, jestli výsledek vypadá jako rukopis | prošla na neviděném textu (I127) | **ne** pro rodinu písmeno = položka | [sito](sito.md) |
| Stroj podle teorie | latinka na řadě sedmnácti, kolo otočené na stránku nebo řádek, deset jazyků | prošla v 18 z 20 běhů | **ne** (1× nerozhodnuto, 2× slabé) | [teorie](teorie.md) |
| Jádro slova | slovo bez začátku a koncovky je jedno písmeno nebo jedna slabika | prošla v 15 z 20 běhů | **ne** | [jadro](jadro.md) |
| Reverzní solver | rozseká slova rukopisu na kousky kola a hledá otočení řádku, při kterém vznikla | prošla | **ne** | [solver](solver.md) |
| Hrubá síla po programech | každý program kola jako stroj pro luštění, hledá klíč a otočení | chyběla, čísla stažena | **staženo**, nepřepočítáno | [hruba_sila](hruba_sila.md) |
| Stateful Wheel na f66r | kolo se otáčí během psaní; zkouší nápis, dvojice řádků a klíč stránky f66r | prošla u dvou testů ze tří | **zatím nic**: plný běh se dopočítává, 364 ze 715 kusů, 0 zásahů | [stateful_wheel](stateful_wheel.md) |
| Kostra kola se stavem | jeden postup na celou knihu poskládaný z kola, mění se jen nastavení; patra od tabulky švu po žíhání klíče | patro 0 prošla pro slovo, patro 4 ve všech 14 011 a 55 916 | **ne** pro slovo jako jednotku a pro nápis latinkou na f66r (0 z 2 950 272 pro 300 čtení, 0 z 11 801 088 pro čtení písmeno po písmenu), patra 1 a 2 se počítají, patro 3 čeká na patro 2, substituční tabulka nápisu čeká na řadu, patro 5 nemá prošlou kontrolu | [kostra](kostra.md) |
| Síto se stavem a otisky | kolo se otáčí během psaní, celá kniha; nová míra z otisků mechanismu | s 36 měrami neprošla, s otisky prošla jen s pevným startem řádku | **slabé**, míra v přípravě | [sito_stavove](sito_stavove.md) |

Společný výsledek prvních pěti řádků: kolo, kde jedno písmeno = jedna položka a kolo se otočí jen se stránkou nebo řádkem, rukopis nevyrobí ani nepřečte. Otevřené zůstává kolo, které se otáčí během psaní (poslední tři řádky).
