# 2026-11-13 forward_sieve

```toml
jmeno = "forward_sieve"
datum = 2026-11-13
co = "Síto dopředu bez klíče nad krátkými programy: co musí program umět, aby vůbec mohl být šifrou téhle knihy. Dvě várky: programy bez stavu (pevná tabulka písmeno → kus, vlna 1 a 34 pevných řezů) a roh se stavem (zobáček otočného dílu zůstane na znaku právě zašifrovaného písmene, kus dalšího písmene je to, co na prstenci toho dílu leží na čáře přes jeho znak)."
otazka = "Napíše program každé písmeno, rozezná je čtenář se stejným kolem a klíčem, a napíše tabulka slova jeho čtyř stránek?"
mira = "Bez stavu (forward_sieve.py), na program a nastavení kola: písmen s kusem, který text unese (mezera, číslovaný znak a zobáček nejsou kus); písmen, která nesdílejí kus s jiným; dělení řady znaků na kusy jedním způsobem (Sardinas-Patterson); podíl slov stránek, která tabulka napíše (reading.Coverage, oddíl pod nejlepším nastavením). Se stavem (seam_autokey.py coverage --rules plain.*): podíl slov stránky napsaných za sebou, poloha se nese přes slova, volná na začátku odstavce a po nenapsaném slově; vedle týž program bez kroku (bare) a strop (libovolná poloha u každého kusu)."
nula = "Žádná: jsou to nutné podmínky (bez výplně, RemoteFox 6. 11.). U stavu je srovnáním plant téhož programu pod pravidlem psaný VM."
kontrola = "tests/bruteforcers/test_forward_sieve.py (počty na ručních tabulkách, dělení na známých kódech, pokrytí proti reading.Coverage); tests/bruteforcers/test_seam_autokey.py a test_wheel_rules.py (plant psaný VM pod pravidlem plain.* je pokrytý celý a VM ho celý přečte)."
skript = "scripts/bruteforcers/short_programs/forward_sieve.py; scripts/bruteforcers/short_programs/seam_autokey.py (pravidlo plain.* ve wheel_rules.py)"
commit = "viz git log"
verdikt = "ne pro pevnou tabulku; ne pro roh se stavem (jeden otočný díl, jeden výstupní prstenec)"
vysledek = "Bez stavu, 13 490 programů: co píše slova stránek (jeden znak nebo jednotka pod nití, až 91 % slov), čtenář nerozezná; co rozezná aspoň 14 písmen, napíše nejvýš 21 % slov; všech 17 písmen rozeznatelně má jeden program a ten napíše 13 % slov. Roh se stavem, 107 368 programů (19 221 různých tabulek): nejlepší program napíše za sebou 58 až 71 % slov stránky (bez kroku 55 až 64 %, strop až 100 %), plant téhož programu 100 %; plant při tom ztratí 18 až 30 % písmen do mezer."
fakta = ["I299", "I300"]
soubory = ["forward_sieve_run.txt", "forward_sieve_rows_all.jsonl", "plain_corner_run.txt", "plain_corner_part0_run.txt", "plain_corner_part1_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 13. 11. 2026)"
```

**Proč.** RemoteFox 13. 11.: běhy dopředu se mají zopakovat na dnešních nástrojích („se starou VM, takze ma smysl to opakovat, a od toho mame pool“), staré výsledky poolu nic nevylučují („co pool hledal je trochu irelevantni“). Síto je krok před lamačem: nehledá klíč, takže stojí sekundy na program; k němu on: „v tom pripade by stalo za to tam nacpat vsechny ne?“. Text: jeho čtení f66r, f58r, f49v, f85r1.

**Bez stavu** (`forward_sieve_run.txt`). Program = vstup (znak písmene v jedné čtvrtině řady nebo v kterékoli), jeden až tři kroky, výstup (celá položka, znak, běh, 34 pevných řezů); nastavení kola jedno na oddíl (273 nastavení).

| podmínka | programů z 13 490 |
|---|---|
| napíše všech 17 písmen pod nějakým nastavením | 2 163 |
| aspoň 14 písmen, žádná dvě nesdílejí kus | 302 |
| totéž a řada znaků se dělí na kusy jedním způsobem | 174 |
| všech 17 písmen, žádná dvě nesdílejí kus | 1 |
| napíše aspoň polovinu slov čtyř stránek (jakékoli nastavení) | 357 |
| napíše aspoň 80 % slov | 27 |

Křivka, aby závěr nevisel na hranici 14 (písmeno, které sdílí kus s jiným, je pro čtenáře ztracené, nastavení zůstává):

| čtenář rozezná aspoň | programů s takovým nastavením | nejvíc slov stránek | programů s ≥ 50 % slov |
|---|---|---|---|
| 10 písmen | 5 776 | 0,603 (`q2+below+bench2+sign`) | 5 |
| 12 písmen | 2 034 | 0,537 | 2 |
| 14 písmen | 322 | 0,245 (`any+opposite+prev2+below+wnext2`) | 0 |
| 16 písmen | 21 | 0,135 | 0 |
| 17 písmen | 1 | 0,126 (`q1+below+bench2+waround3`) | 0 |

Slova píšou programy, které opisují jeden znak nebo jednu jednotku pod nití (`any+find3+opposite+thread1+sign` 0,906; `any+above+bench2+unit` 0,874). U výstupů `sign` a `unit` nemá čitelné nastavení žádný program: víc písmen dá týž znak. Programy s čitelným nastavením napíšou nejvýš 0,208 slov (`any+find4+opposite+thread1+waround3`), jediný se 17 rozeznatelnými písmeny 0,126 (`q1+below+bench2+waround3`). Strop (všechny kusy kola naráz) je 1,000 na všech čtyřech stránkách, protože krok `bench2` píše lavici jako znak řady v lavici.

**Roh se stavem** (`plain_corner_run.txt`). Pravidlo `plain.q1` až `plain.q4` a `plain.same`: po každém napsaném písmenu se zobáček otočného dílu postaví na znak toho písmene (kopie v dané čtvrtině, nebo v té, kde zobáček stojí). Rodiny nastavení jako ve `wheel_rules.py`: `12|34` se zobáčkem `v` r4:1, `v` r3:30, `vo` r3:20 a `123|4` se zobáčkem `v` r4:1.

| pravidlo | f66r | f58r | f49v | f85r1 |
|---|---|---|---|---|
| `plain.q1` | 0,62 | 0,61 | 0,64 | 0,62 |
| `plain.q2` | 0,62 | 0,62 | 0,65 | 0,58 |
| `plain.q3` | 0,59 | 0,64 | 0,66 | 0,59 |
| `plain.q4` | 0,63 | 0,62 | 0,63 | 0,60 |
| `plain.same` | 0,66 | 0,68 | 0,71 | 0,64 |
| bez kroku | 0,62 | 0,64 | 0,62 | 0,55 |
| strop | 0,99 | 1,00 | 1,00 | 1,00 |

Čísla jsou nejlepší program na stránku. Nejlepší jsou všechny s výstupem `sign` (`q1+above+thread3+bench2+sign`, `q2+below+opposite+bench2+sign`). Plant téhož programu pod pravidlem má týmž měřítkem 1,00; při psaní ztratí 18 až 30 % písmen latiny, která padnou do mezery.

**Meze.** Roh není jeho návrh z 10. 11. celý: točí se jeden díl, opisuje se z jednoho prstence a nožem je jen čára přes znak písmene. Kus pod pevnou značkou, slovo ze dvou prstenců, jiné značky než zobáček a dva střídající se disky v něm nejsou (ř. 5 f66r, `qok` z prstence 1 + `eeody` z prstence 4, ze stavby nenapíše). Ty jsou v `scripts/analysis/kolo/dial_sieve.py` nad `box.wheel.dialing`. Hranice „aspoň 14 písmen“ je volba agentky; křivka podle počtu rozeznatelných písmen je v `forward_sieve_run.txt`. Planty v souhrnu rohu se 4 % chyb písaře (`plant_slips`) tiskne starý kód; RemoteFox 13. 11. chyby písaře z kontrol vyřadil, platí řádky `plant_clean`.
