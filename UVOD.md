# Voynichův rukopis: úvod

Voynichův rukopis je kniha z let kolem 1404–1438 (radiokarbonové datování pergamenu), zhruba 240 stran v písmu, které nikdo nepřečetl. Má kresby rostlin, hvězd, koupajících se žen a kruhových schémat a asi 35 tisíc slov textu, který vypadá jako jazyk, šifra i nesmysl zároveň a nesedí přesně na nic z toho. Podrobněji v [Rukopisu](RUKOPIS.md).

## Co tu děláme

Tohle je pracovní stůl projektu RemoteFoxe, na kterém s ním pracují AI agenti (Claude). Začal v říjnu 2026 a cíl je jednoduchý: zjistit, jak text vznikl, a pokud to jde, přečíst ho.

Pracovní hypotéza je, že text je šifra psaná ručně, člověkem bez počítače, a že k ní patří pomůcka nakreslená přímo v knize: kolo na listu f57v se čtyřmi prstenci a řadou sedmnácti značek opakovanou čtyřikrát. Kolo podle ní slova nevyrábí, je to nástroj, se kterým písař otevřený text převáděl. Otázka tedy nezní „je to šifra?“, ale „jak se tím šifrovalo?“. Je to hypotéza, ne jistota, a celý web je postavený tak, aby šla vyvrátit.

## Jak

- **Čteme rukopis pečlivě.** Standardní přepis EVA má spoustu chyb a znaků, které jsou ve skutečnosti jedním znakem nebo podobou jiného. Pracujeme s normalizovanou EVA, které říkáme [abeceda kola](remotefox/remotefox_abeceda.md); kde je čtení nejisté, nesou se všechny možnosti. Části knihy RemoteFox přečetl sám ze skenů.
- **Měříme, co text dělá.** Statistiky znaků, slov, švů mezi slovy, řádků a stránek, porovnané se stovkami dobových textů v různých jazycích a s vyrobenými šiframi. Co z toho platí, je ve [Vlastnostech](VLASTNOSTI.md) a ve [Faktech](docs/FAKTA.md).
- **Zkoušíme postupy.** Každá hypotéza o tom, jak se s kolem psalo, se přepíše do programu a ten se pustí na text, často hrubou silou přes statisíce variant na několika počítačích najednou ([jak to funguje](docs/distributed/system.md)).
- **Kontrolujeme sami sebe.** Každé měření má předem zapsanou předpověď a kontrolu: stejný postup musí najít známý text, který do dat sami schováme, a musí neuspět na zamíchaném textu. Výsledek bez prošlé kontroly se nepočítá. Záporné výsledky zapisujeme stejně pečlivě jako kladné.

## Kde jsme

Text zatím přečtený není. Za měsíc práce se ale vyloučila řada cest (jednoduchá záměna písmen, kódová kniha, perioda klíče, mnoho strojů) a zúžilo se, jak se šifra musí chovat: slova na sebe nenavazují, mezi slovy je silný „šev“, stavba slova je pevná. Co právě běží a kam míříme: [Kam míříme](docs/smer.md) a [Co je nového](ZMENY.md).

## Jak číst tenhle web

Doporučené pořadí:

1. [Rukopis](RUKOPIS.md): co to je, odkud se vzal, písmo a přepis.
2. [Co je na rukopisu divné](DIVNE.md): proč nesedí na jazyk ani na známé šifry.
3. [Vlastnosti](VLASTNOSTI.md): co text dělá a nedělá, lidsky na jedné stránce.
4. [Fakta](docs/FAKTA.md): změřené výsledky s čísly a kontrolami.
5. [Hypotézy](docs/HYPOTEZY.md) a [RemoteFoxova teorie](remotefox/remotefox_teorie.md): co to být může a co už ne.
6. [Analýza kola](remotefox/remotefox_analyza_kola.md): kolo na f57v znak po znaku.
7. [Co je nového](ZMENY.md): výsledky podle data.

V menu vlevo je ve skupině „Distributed analysis“ to, jak měříme a jak běží výpočty, včetně rodin pokusů. Ve skupině „RemoteFox analýza“ je jeho vlastní práce: teorie, analýza kola, abeceda a čtení stránek. Kód a data jsou v [repozitáři na GitHubu](https://github.com/Bystroushaak/lets_crack_voynich).
