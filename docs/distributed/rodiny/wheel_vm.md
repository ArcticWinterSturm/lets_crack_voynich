# Interpret kola v C (`wheel_vm`)

## Myšlenka

RemoteFox 26. 10.: kolo jako bytecode pro interpret v C („nakrmíme program, koukneme, co vyleze, rychle zahodíme“). Program říká, jak písař kolem pracuje ručně, písmeno po písmenu, slovo po slově, řádek po řádku. Interpret ho pouští dopředu (latina → šifra, pro planty a síto) a zpátky (šifra čtená zpět do 17 tříd řady pod latinským bigramem, nastavení hledané po stránce nebo řádku; to je patro 1). Hrubá síla s interpretem je teprve tehdy k něčemu, když patro 1 zasazený text najde a přečte.

## Jak

- **Prostor** (`scripts/wheel_vm.py`, `scripts/wheel_vm.c`): stav ve třech úrovních (stránka: posuny disků, počátek a směr abecedy, výstupní prstenec; řádek; písmeno). Lidský prostor: fáze A bez kroku, B krok o písmeno nebo slovo, C zarovnání.
- **Mrtvé programy:** `find` na prstenci (P-B, žádný prstenec nemá všech 17 znaků řady, I236); od 27. 10. programy, které `q` nenapíšou (P-C). Prstenec 1 se pod 1|2|34 točí s ukazatelem jako ve vlně 2 (T2). Ve čtení zpět je maska kotev `q` (slovo s `q` jen z kusu s `q`, bez uklouznutí), výchozí vypnutá.
- **Shoda s vlnou 1:** všech 10 368 strojů vlny 1 na f66r dává v interpretu totéž co v Pythonu, skóre 10 368 z 10 368, čtení zpět 432 z 432, dopředu 432 z 432 ([výpis](../../../data/results/2026-10-26_wheel_vm_check/wheel_vm_check_run.txt)).
- **Pořadí patra 1:** přebytek nad stránkou náhodných slov (ReadBack), ne surové skóre.

## Kontrola

- **Známá odpověď** (`scripts/wheel_vm_known.py`): Pater noster a Jan 1 zašifrované vylosovaným programem každé fáze ve tvaru f66r, hledání zpět přes omezený prostor; nuly přeházené kolo a náhodná slova (prošly).
- **Síla přes mnoho losů** (`scripts/wheel_vm_power.py`, slučovač `scripts/wheel_vm_power_merge.py`): los = čerstvý latinský úryvek, který model neviděl, pravý program z živého prostoru fáze, vylosované nastavení, písař 4 % + F 0,1; prostor hledání = pravý program + všichni sousedé o osu + náhodný výběr fáze. Úspěch = vítěz přečte ≥ 0,3 písmen a ≥ 2× náhoda (dvojče se počítá).

## Co vyšlo

- **Dvě vady opravené, přeměření slabé** ([I230](../../archiv/EXPERIMENTY_do_2026-10-29.md#interpret-wheel-vm-se-znamou-odpovedi-i230)): přetečení hlavičky přepisovalo registry prstenců 2 a 3 (fáze A pak čte zpět 0,70 místo 0,37); díry prstence 4 tiše psaly předchozí kus, proto `find` ven (132 192 z 347 004 živých programů patra 1, 38,1 %). Na jednom losu pravý program A 3., B 7., C 4.
- **Síla, los 0** ([výpis](../../../data/results/2026-10-27_wheel_vm_power_try/wheel_vm_power_try_run.txt)): čte 1 ze 3 losů. A: vítězí dvojče o osu vedle, čte zpět 0,069 při náhodě 0,061 (pravý program 0,208, strop 0,356). B: vítězí dvojče, 0,209 při náhodě 0,067 (pravý 0,383, strop 0,535). C: vítězí pravý program, 0,520 při náhodě 0,060.
- **Síla, losy 1 až 10** ([výpis](../../../data/results/2026-10-27_wheel_vm_power/wheel_vm_power_run.txt)): vítěz čte v A 6 z 10, v B 3 z 10, v C 6 z 10; slučovač: nerozhodnuto (síla nedeklarovaná). Zatím nezapsané.
- **Přeřazení patra 1 čtením zpět na jedné stránce nenese** (sonda c089d1f4, [výpis](../../../data/results/2026-10-27_wheel_vm_power_rerank_probe/wheel_vm_power_rerank_probe_run.txt), [mez](../../../data/results/2026-10-27_wheel_vm_power_rerank_probe_bound/wheel_vm_power_rerank_probe_bound_run.txt)): Viterbi dekód pod bigramem je „latinský“ z konstrukce na každé stránce, i na náhodných slovech. Trigram, zisk trigramu nad bigramem a plochý dekód nevidí ani strop; latinský slovník strop vidí (z 3,99), ale dvojče dá nad pravý program (nejhorší −3,30). Na f66r (525 až 746 písmen) nevidí žádné skóre čtení s polovinou písmen špatně (z nejvýš 2,1). Dvojčata odliší jen jiný text téhož nastavení: ≥ 4 stránky na los.
- **Kotvy `q`** ([výpis](../../../data/results/2026-10-27_q_anchor_sieve/q_anchor_sieve_run.txt)): `q` nenapíše 134 028 z 214 812 programů lidského prostoru (62,4 %), s prstencem 1 točeným pod 1|2|34 170 748 (79,5 %). Interpret po zavedení P-C hlásí 61 812 živých programů (commit eb984d00).

## Meze

- Jeden los na fázi je šum; síla patra 1 se rozhodne až z losů 1 až 10 (a případně 11 až 20).
- Plant má F 0,1; režim rukopisu (82 až 89 % cizích kusů podle I140) interpret zatím nezkouší.
- Osa „zobáček prstence 1 jako ukazatel“ v interpretu chybí; tvar „zobáček“ bere u všech prstenců vzorec vlny 1.

## Soubory a kódy

- Scripty: `scripts/wheel_vm.py`, `scripts/wheel_vm.c`, `scripts/wheel_vm_lib.py`, `scripts/wheel_vm_known.py`, `scripts/wheel_vm_known_scribe.py`, `scripts/wheel_vm_power.py`, `scripts/wheel_vm_power_merge.py`, `scripts/wheel_vm_power_rerank_probe.py`, `scripts/analysis/q/q_anchor_sieve.py`.
- FAKTA I230, I236; rodina úloh `wheel_vm_power` v `rodiny.toml`.

Stav: **čeká na zápis** (síla patra 1 přes losy 1 až 10 doběhla; losy 11 až 20 se nepouštějí); hrubá síla s interpretem čeká na rozlišení dvojčat. Od pátku 30. 10. přepis interpretu na zpětný chod (RemoteFox 29. 10.: dopředný chod „zkoušíme měsíc a moc nikam nevede“; hypotéza = program s dírami, konečný převodník, Viterbi pozpátku, skórování mimo VM; [zadání](../vm/wheel_vm2_zadani_2026-10-29.md), TODO T129).
