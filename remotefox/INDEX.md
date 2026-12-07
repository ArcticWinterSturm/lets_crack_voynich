# RemoteFox výzkum

> !! **Osobní namespace RemoteFox.** Složka `remotefox/` je jeho pracovní prostor: jeho teorie, jeho čtení kola, jeho abeceda. Kdo s ním repozitář sdílí, do souborů v téhle složce **nezapisuje, nepřejmenovává je a nepřesouvá**, ani přes agenta. Číst, odkazovat a citovat se smí. Vlastní nápady a měření patří do `docs/` nebo do vlastní složky; návrh na změnu tady jde přes RemoteFox.

Agenti: do těchhle souborů píše jen relace, kterou vede RemoteFox, a jen na jeho pokyn. `remotefox_analyza_kola.md` je živý dokument, ze kterého bude článek: nezkracovat, nepřepisovat.

## Co tu je

| soubor | co to je |
|---|---|
| [`remotefox_teorie.md`](remotefox/remotefox_teorie.md) | teorie krátce: co si myslí, co ji podporuje a co ne |
| [`remotefox_sifra_zjisteni.md`](remotefox/remotefox_sifra_zjisteni.md) | pracovní obraz stroje a slovníček |
| [`remotefox_abeceda.md`](remotefox/remotefox_abeceda.md) | **kanon abecedy**, znak po znaku |
| [`remotefox_analyza_kola.md`](remotefox/remotefox_analyza_kola.md) | popis stroje: kolo f57v a list f66r, s obrázky (živý dokument) |
| [`remotefox_analyza_kola_pokusy.md`](remotefox/remotefox_analyza_kola_pokusy.md) | zápisy pokusů o kole, sloupcích značek a teorii kola (do 25. 10.) |
| [`remotefox_analyza_kola_pokusy_v2.md`](remotefox/remotefox_analyza_kola_pokusy_v2.md) | pokusy s kolem a f66r od 26. 10. 2026 |
| [`remotefox_analyza_obalka.md`](remotefox/remotefox_analyza_obalka.md) | obálka: token jako vnější vrstva z kusů kola, dešifrování obráceně (od 1. 11. 2026) |
| [`loupani_obalky.md`](remotefox/loupani_obalky.md) | loupání obálky: teorie posledního layeru, kde stojíme, co dál, s obrázky kola na konkrétních slovech (8. 11. 2026; vygenerovaná z `loupani_obalky_teorie.toml` a `loupani_obalky_todo.toml`) |
| [`remotefox_loupani_obalky_skrtani.md`](remotefox/remotefox_loupani_obalky_skrtani.md) | loupání obálky, způsoby a škrtání: kolo o třech discích bez programu, každé slovo všechny způsoby a co zbyde mezi sousedy; ř. 5 f66r jako pevný bod, lavice jako pokyn, okraj f66r (10. 11. 2026) |
| [`remotefox_loupani_obalky_2.md`](remotefox/remotefox_loupani_obalky_2.md) | loupání obálky 2, zápis diskuse: žvatlání jako obecný mechanismus (malé kroky mezi sousedními slovy položené na kolo), znaky v lavici a jejich místa v řadě, kvadranty, lavice jako kvadrant nebo otočení (14. 11. 2026) |
| [`remotefox_loupani_obalky_spoje.md`](remotefox/remotefox_loupani_obalky_spoje.md) | loupání obálky: spoje, kusy, značky; co text píše uvnitř slova a kolo nemá (spoje a zákazy), slovo rozsekané na kusy kola, hypotézy po kusech na úhlech, v položkách a jako počet znaků, značky `q`, `ch`, `dy` a čtyři začátky `ok`, `ot`, `ch`, `sh` (19. a 20. 11. 2026) |
| [`remotefox_odstup.md`](remotefox/remotefox_odstup.md) | odstup: chybějící krok a šestnáct směrů; zadání jeho slovy, naivní čtení bez kánonu, inventura nosných předpokladů, návrhy, které jmenují bouranou zeď, a u každého směru úvaha, pokus, výsledek na slovech kola a verdikt; co drží, co je otevřené a co ještě běží (24. 11. 2026) |
| [`remotefox_otoceni_a_uprava.md`](remotefox/remotefox_otoceni_a_uprava.md) | otočení disku, úprava kmene a místní přepnutí režimu `-eody` / `-edy`: lidský souhrn prosincových čtecích strojů (`I419`, `I420` a pracovní sondy), dva oddělené knoflíky mezi A a B a kde přesně v knize leží místní režim s vloženým `o` (`f57r.1–5`, `f88v.15–20`, `f105r.14–16`, `f66r`, ruka 5 proti lázním; `I416–I418`), proč žvatlání vylučuje Enigmu na celých slovech a jak funguje 1 písmeno rozložené do úpravy 2 až 3 sousedních slov, ke kterému byla neseskupená baterie v `I413` slepá (7. 12. 2026) |
| [`remotefox_analyza_spojeni_dokumentu.md`](remotefox/remotefox_analyza_spojeni_dokumentu.md) | zápisy pokusů o spojení kola a listu f66r |
| [`remotefox_f66r_alt_prepis.md`](remotefox/remotefox_f66r_alt_prepis.md) | list f66r, jak ho RemoteFox přečetl z papíru |
| [`docs/distributed/bruteforcer.md`](docs/distributed/bruteforcer.md) | lamač: co měří (síto, lamač kola, jádra), kontroly a co vyšlo |
| [`docs/distributed/system.md`](docs/distributed/system.md) | lamač: jak běží (stroje, fronta a úložiště, runner, řídicí rovina, přehled, připojení stroje) |

## Axiomy

- Kolo na f57v je šifrovací pomůcka. Text nese obsah. Není to generátor.
- Slova na sebe nenavazují, protože to šifra smazala. Neměří se to znovu.
- Otázka je jen „jak se tím šifruje“ a kde obsah sedí.
