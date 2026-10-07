<!--
Tohle jsem si psal ručně. Potřeboval jsem prostě někde vyblít svoje myšlenky... – Tomáš
-->
# Velmi obecná (vágní, high-level) dešifrovací hypotéza

V `tools/f57v_kolo/` je jednoduchá aplikace, která umožňuje otáčet pěti "koly" (4 prstence a jeden prostřední disk). Po obvodu každého kola jsou symboly. Naší domněnkou je, že (de)šifrování funguje přibližně nějak takto:

1. Čtenář inicializuje kola do správného počátečního stavu.
2. Na základě toho, co z kol vyčte (např. proloží někde přímku, která protne všechny symboly v určitém směru, a pak jednoduše přečte jeden z protnutých symbolů na některém z kol), tak dešifruje první znak, slabiku, nebo slovo – nevíme, po jakých jednotkách se ve skutečnosti šifruje.
3. Upraví stav, tj. pootočí některými koly v nějakém směru, možná v závislosti na výstupu, možná vždy stejně, možná nijak, …
4. Takto opakuje dešifrování po nějakou dobu (GOTO 2).
5. V určitou chvíli se stav kol asi resetuje, tzn. udělá se GOTO 1 s tím, že „správným počátečním stavem“ se tam myslí něco, co lze odvodit třeba z čísla stránky, prvního znaku na stránce, prvního slova ve větě, posledního znaku posledního slova… RemoteFox si právě myslí, že se nějaké to kolo nastavuje vždy na poslední znak posledního slova (ciphertext, ne plaintext). Já bych k tomu dodal, že aby kniha vůbec byla nějak snadno čitelná, resetování se asi musí provádět relativně často, aby bylo možné otevřít si prostě nějakou náhodnou stránku uprostřed knihy a začít si číst – kdyby to vyžadovalo znát nějaký stav, který je možné „spočítat“ jen dešifrováním všech předchozích stránek, nešlo by to… Při postupném čtení celé knihy od začátku do konce to není takový problém, protože když čtenář čtení přeruší, stav kol (pravděpodobně vystřizených z papíru/pergamenu) si může ponechat, jenže pokud by se chtěl vrátit byť jen o pár stránek zpátky, najednou už by ten stav zase neznal...

# Úvaha: Jak generovat smysluplné hypotézy?
Chtěl bych se dostat do stavu, kdy budeme schopni generovat hypotézy prostě enumerováním všech možných kombinací nějakých flagů, kroků, nebo podobně.

Teď na chvíli zapomeňme na Voynichův manifest a představme si, že bychom měli jen třeba jeden kroužek, který má po obvodu nápisy v latince. Ciphertext i plaintext jsou pro tyto účely oba v latince. Kroužkem lze otáčet, přičemž aktuální stav je to písmeno, na které ukazuje nějaká šipka.

Hypotézy tedy můžou být něco jako:

1. „Vezmu znak ze vstupu (ciphertext). Natočím kolečko tak, aby ukazovalo na tento znak. Pak jej otočím jednou doleva. Znak zapíšu na výstup (plaintext). Opakuji pro každý znak ze vstupu.“

2. „Vezmu první znak aktuálního slova ze vstupu (ciphertext). Natočím kolečko tak, aby ukazovalo na tento znak. Pak jej otočím jednou doleva. Znak zapíšu na výstup (plaintext). Potom pro každý n-tý (n > 1, při indexování od jedničky) znak daného slova ciphertextu udělám to, že natočím kolečko na tento znak, a otočím jej n-krát doleva. Znak zapíšu na výstup (plaintext) a opakuji, dokud nedešifruji celé slovo.“

3. stejně jako ve 2. případě, **ale** pro lichá *n* otáčím doleva, pro sudá *n* doprava.

Atd.

Rozumíš, co myslím tím generováním hypotéz? **Toto je těžké zobecnit**, protože prostor všech možných algoritmů je nekonečně (a asi nespočetně) velký. Bylo by krásné, kdyby hypotézy šlo zapisovat jako nějaké vektory, které by měly třeba 10 číselných komponent a každá jednoznačně zodpovídala nějakou otázku (kdy resetovat, o kolik symbolů kolečko otáčet, jakým směrem, …). Ale obávám, se že to není možné…

A to byl jen triviální příklad. Voynichův manifest je složitější!

# Jak zúžit prohledávaný prostor / množství generovaných hypotéz
Potřebujeme pochopit, jaké znaky se vůbec vyskytují na kolech, jaké v textu, a jestli ty znaky na kolech mají něco společného. RemoteFox k tomu něco říkal, ale nepamatuju si to a bude to chtít ověřit.

Zásadně to taky chce vycházet z toho hi-res scanu: voynich/data/scans/f57v.jpg (poněvadž tam vlevo nahoře je něco napsáno mimo ty kruhy a to by mohlo ukazovat třeba směr, kudy prokládat přímku, nebo tak něco).

# Závěr
Začínám mít představu, jak se to snažit cracknout. Velmi obecný postup bude vypadat nějak takto:

1. Ještě znovu si pořádně ujasníme, co za znaky je na kole, a jestli mají něco společného.
2. Napíšeme obecný dešifrovací tool, resp. modul/knihovnu. Potom upřesním.
3. Vytváření hypotéz necháme na Claudovi.
4. Každou hypotézu otestujeme – pokusíme se dešifrovat část textu. Důležité bude logovat, jaké hypotézy byly otestovány a s jakým výsledkem. Chtělo by to vymyslet, jak to dělat stručně, aby Claude nepálil zbytečně tokeny, když to pak bude číst a hledat nové hypotézy...

# Zadání pro Clauda
Milý Claude, přečti si celý tento text. Jsem hrozně unavený a můžou v něm být kraviny.

1. Pokud vidíš kraviny (naprosto nesmyslné, nelogické, nesrozumitelné věci), upozorni mě na ně.

2. Pokud replikuji něco, co už se zkoušelo a je v adresáři zadokumentováno, upozorni mě na to.

3. Na nic nesahej. Nic neprogramuj, needituj žádné soubory – ani tento.

4. Buď stručný. Pokud je všechno jasné, jen napiš, že je všechno jasné. Pokud vidíš problém (viz 1 nebo 2), tak na něj upozorni, ale prosím, stručně – já se pak doptám.

Díky.

