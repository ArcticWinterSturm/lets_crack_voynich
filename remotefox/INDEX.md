# RemoteFox výzkum

> !! **Osobní namespace RemoteFox.** Složka `remotefox/` je jeho pracovní prostor: jeho teorie, jeho čtení kola, jeho abeceda. Kdo s ním repozitář sdílí, do souborů v téhle složce **nezapisuje, nepřejmenovává je a nepřesouvá**, ani přes agenta. Číst, odkazovat a citovat se smí. Vlastní nápady a měření patří do `docs/` nebo do vlastní složky; návrh na změnu tady jde přes RemoteFox.

Agenti: do těchhle souborů píše jen relace, kterou vede RemoteFox, a jen na jeho pokyn. `remotefox_analyza_kola.md` je živý dokument, ze kterého bude článek: nezkracovat, nepřepisovat.

## Co tu je

| soubor | co to je |
|---|---|
| [`remotefox_load_instructions.md`](remotefox/remotefox_load_instructions.md) | vstup pro agenta: co číst, kolo f57v a list f66r v datech, rejstřík analýzy kola |
| [`remotefox_teorie.md`](remotefox/remotefox_teorie.md) | teorie krátce: co si myslí, co ji podporuje a co ne |
| [`remotefox_sifra_zjisteni.md`](remotefox/remotefox_sifra_zjisteni.md) | pracovní obraz stroje a slovníček |
| [`remotefox_abeceda.md`](remotefox/remotefox_abeceda.md) | **kanon abecedy**, znak po znaku |
| [`remotefox_analyza_kola.md`](remotefox/remotefox_analyza_kola.md) | popis stroje: kolo f57v a list f66r, s obrázky (živý dokument) |
| [`remotefox_analyza_kola_pokusy.md`](remotefox/remotefox_analyza_kola_pokusy.md) | zápisy pokusů o kole, sloupcích značek a teorii kola (do 25. 10.) |
| [`remotefox_analyza_kola_pokusy_v2.md`](remotefox/remotefox_analyza_kola_pokusy_v2.md) | pokusy s kolem a f66r od 26. 10. 2026 |
| [`remotefox_analyza_spojeni_dokumentu.md`](remotefox/remotefox_analyza_spojeni_dokumentu.md) | zápisy pokusů o spojení kola a listu f66r |
| [`remotefox_f66r_alt_prepis.md`](remotefox/remotefox_f66r_alt_prepis.md) | list f66r, jak ho RemoteFox přečetl z papíru |
| [`remotefox_bruteforcer.md`](remotefox/remotefox_bruteforcer.md) | lamač: co měří (síto, lamač kola, jádra), kontroly a co vyšlo |
| [`lamac_design.md`](remotefox/lamac_design.md) | lamač: jak běží (stroje, fronta a úložiště, runner, řídicí rovina, přehled, připojení stroje) |

## Axiomy

- Kolo na f57v je šifrovací pomůcka. Text nese obsah. Není to generátor.
- Slova na sebe nenavazují, protože to šifra smazala. Neměří se to znovu.
- Otázka je jen „jak se tím šifruje“ a kde obsah sedí.
