# Rejstřík teorií

[`teorie.toml`](teorie.toml) drží teorie o šifře, kole a čtení rukopisu jako data: co kdo tvrdí, jestli se to zkoušelo pořádně, s jakým verdiktem a kde je to změřené. Je to výzkumný rejstřík, ne plán práce; plán je v [TODO](../../TODO.md), rodiny úloh v [rejstříku rodin](../distributed/rodiny/README.md).

Řádek `[[teorie]]` = jedna teorie. Pole:

| pole | co v něm je |
|---|---|
| `id` | krátký unikátní klíč |
| `text` | co teorie tvrdí, jednou větou, v abecedě kola |
| `kdo` | `RemoteFox` (jeho nápad), `agent` (nápad agenta), `oba` (myšlenka jeho, tvar nebo pevné volby doplnil agent nebo kód; co doplnil agent, je osa hledání, ne pevná volba) |
| `stav` | `nezkouseno`; `zkouseno_blbe` (běželo, ale vadou: čtení před kanonem 19. 10., skóre s2 slepé na částečnou šifru, lamač před opravou 15. 10., kontrola neprošla nebo skóre na rukopisu neměří; takový verdikt nic nevylučuje); `zkouseno` (verdikt stojí na prošlé kontrole a čtení podle kanonu); `bezi` |
| `verdikt` | slovem a s čísly, prázdné, dokud není |
| `fakta` | kódy řádků [FAKTA](../FAKTA.md), oddělené čárkou |
| `osa` | osy gramatiky strojů, kterých se teorie týká: A vstup stavu, B výstup, C jednotka otevřeného textu, D kdy se kolo točí, E počet nezávislých nastavení, F přepis po výstupu, G rám a jádro, H klíč, I čtení kola, J písař (cizí kusy, chyby), K jazyk, L směr obcházení a start |
| `remotefox` | volitelné: co k teorii řekl RemoteFox, s datem |
| `agent` | volitelné: co doplnil agent, vynutil kód nebo předepsal controller; osa hledání, ne pevná volba |
| `poznamka` | odkud teorie je (s datem), co ji drží zpátky, jestli rovnou čte nebo zúží prostor hrubé síly |

Pořadí v souboru: nahoře otevřené (co rovnou čte nebo zúží prostor první), pak zkoušené, nakonec parametry čtení. Po každém zápisu výsledku se řádek aktualizuje.
