# Rodiny pokusů s kolem

**Rodina** je jedna představa o tom, jak se kolem z f57v (nebo klíčem, který kolo nastavuje) šifruje, a k ní nástroj, který ji zkouší naplno: všechny programy kola, všechna otočení, všechny klíče. **Kontrola** je náš vlastní text zašifrovaný známým klíčem, který nástroj musí najít naslepo; dokud ho nenajde, jeho „rukopis nečte“ nic neznamená a verdikt je jen „slabé“.

Každé číslo se čte jako odstup od **nuly**: tentýž výpočet na kole, jehož položky jsou zpřeházené (nebo na zpřeházeném textu). Pojmy kola (program, řez, položka) vysvětluje [Šifra: co o ní odhadujeme](../../remotefox/remotefox_sifra_zjisteni.md#hruba-sila-pres-kolo-14-az-18-10).

<!-- Pořadí tabulky: vždy od nejnovější rodiny po nejstarší, podle data, kdy rodina začala. Nová rodina se přidává jako první řádek; řádky se nepřeřazují podle verdiktu ani tématu. -->

| datum | rodina | otázka jednou větou | verdikt | stránka |
|---|---|---|---|---|
| 19. 10. | Slotový stroj s obsahem (kolo-assembly dopředu) | Napíše nějaký malý stroj, který nese starou francouzštinu (slovo = předpona + jádro + koncovka ze sad, šev, místo v řádku, stránka), text tvaru rukopisu? | **ne**: nejvýš 20 z 36 měr (medián 15,5 ve 24 seedech), proti textu se zamíchanými glyfy 14, strop rukopisu 34; kontrola zasazeným strojem 5 z 8; blokuje strmá hlava slovníku se shluky a vazba sloty uvnitř slova | [stroj_slotovy](stroj_slotovy.md) |
| 16. až 19. 10. | Kostra kola se stavem | Poskládá jeden postup z dílů kola, kde se mění jen nastavení, rukopis nebo nápis latinkou na f66r? | **ne pro tyto tvary kostry**: dopředná brána 0 z 384 zařízení (I135, staré čtení lavic; pokrytí slov je vlastnost tvaru kostry, u nejlepších zařízení stejné na zamíchaném kole, o obsahu kola nic neříká), patra 1 až 3 nemají co měřit; slovo jako jednotka a nápis na f66r ne (0 z 2 950 272 a 0 z 11 801 088 konfigurací); zbývá jen patro 4 (nápis f66r se substituční tabulkou) | [kostra](kostra.md) |
| 16. až 17. 10. | Stateful Wheel na f66r | Složí kolo, které se otáčí během psaní, z latinky `u en mue clef` nápis nad ní? | **ne**: 715 ze 715 kusů, 0 z 3 881 740 016 konfigurací slitě a 0 z 7 309 770 160 po slovech | [stateful_wheel](stateful_wheel.md) |
| 16. 10. | Síto se stavem a otisky | Dostane francouzština kolem, které se otáčí během psaní, tvar a otisky rukopisu? | **slabé**: nic nad nulou, kontrola jen s pevným startem řádku | [sito_stavove](sito_stavove.md) |
| 16. 10. | Reverzní solver | Dají se slova řádku složit z kousků kola při jednom společném otočení líp než zpřeházená slova? | **ne** | [solver](solver.md) |
| 16. 10. | Homofonní síto | Pomůže, když písmeno smí mít 2 nebo 3 položky kola a písař je střídá? | **ne** | [homofonni_sito](homofonni_sito.md) |
| 15. 10. | Síto programů kola | Vypadá francouzština zašifrovaná některým programem kola jako rukopis? | **ne** pro rodinu písmeno = položka | [sito](sito.md) |
| 14. až 15. 10. | Jádro slova | Je jádro slova (bez začátku a koncovky) jedno písmeno nebo slabika? | **ne** | [jadro](jadro.md) |
| 14. až 16. 10. | Stroj podle teorie | Čte se rukopis jako jazyk pod strojem ze stránky teorie (latinka na řadě, kolo otočené na stránku nebo řádek)? | **ne** (1× nerozhodnuto, 2× slabé) | [teorie](teorie.md) |
| 14. 10. | Hrubá síla po programech | Čte některý program kola s hledaným klíčem rukopis líp než žádné kolo? | **staženo**, nepřepočítáno | [hruba_sila](hruba_sila.md) |
| 13. 10. | Kolo jako přepisovací pravidla | Jsou dvojice na kole (páry značek, položka a řada nad ní) pravidla „tohle místo tamtoho“? | **ne** | [kolo_pravidla](kolo_pravidla.md) |
| 13. 10. | Klíč podle stavu | Má každý stav slova (třída, část řádku, znak před, stránka) vlastní záměnu glyf → písmeno? | **ne** | [klic_podle_stavu](klic_podle_stavu.md) |
| 12. 10. | Řada jako abeceda s otáčením | Je řada sedmnácti abeceda po pořádku, kterou kolo před slovem posouvá? | **ne** | [rada_abeceda](rada_abeceda.md) |
| 12. 10. | Nastav kolo podle znaku a čti | Ukáže kolo nastavené znakem (před řádkem, ve sloupci, na kole) slovo vedle znaku? | **ne** | [nastaveni_znakem](nastaveni_znakem.md) |

Společný výsledek hotových řádků: kolo, kde jedno písmeno = jedna položka (i se 2 až 3 položkami) a kolo se otočí jen se stránkou nebo řádkem, rukopis nevyrobí ani nepřečte; nepřečte ho ani záměna podle stavu slova, ani kolo jako tabulka přepisů. Kolo, které se otáčí během psaní, nesloží nápis na f66r (Stateful Wheel, kostra); kostra (klíč písmeno → kus položky, 2 až 4 kusy na slovo) v testovaných tvarech neprojde bránou (I135); její pokrytí slov je ale vlastnost tvaru kostry, stejné na zamíchaném kole, takže uzavřené jsou tyto tvary, ne kolo; síto se stavem je slabé.
