# 2026-11-02 short_programs

```toml
jmeno = "short_programs"
datum = 2026-11-02
co = "Brána krátkých programů nad f58r před poolem: primitivní program zašifruje latinu, pozpátku ji vrátí a lamač ho najde v prostoru 1 519 programů jako prvního; unittest lamače na 22 plantech"
otazka = "Vrátí složení, čtení VM2 a rovnák text a vyberou jeho program z prostoru, a selžou s vypnutým krokem a na kusech bez pořadí?"
mira = "Kulatá cesta: podíl písmen zpět pod pravými nastaveními (přesně; až na znaky, které píšou týž kus). Slepě: nastavení a písmena zpět z rovnáku. Prostor: pořadí podle gain_order (bity cesty přes stránku minus totéž na kusech rozdaných mezi přečtená slova)."
nula = "Kusy plantu rozdané mezi přečtená slova, týž program a kód; vedle atomy odstavce a celá slova."
kontrola = "Toto je kontrola. Plant: latina latin_bacon_secretum_secretorum vynechaná z modelů, tvar f58r, tři nastavení různých natočení, příznivá volba; druhé kolo 4 % chyb a F 0,1."
skript = "scripts/bruteforcers/short_programs/gate.py"
commit = "a3679cce"
verdikt = "ne (brána FAILED; nahrazena praktickým testem)"
vysledek = "Brána neprošla: slepě se vrátí 0,927 písmen a nastavení sedí, ale program brány je v prostoru 4. ze 14 plně spočtených (gain_order 610 proti 660 u dvojčete q2+thread4+sign). Pořadí programů podle gain_order tedy pravý program nevybere; nahradil ho praktický test (2026-11-03_short_programs_walks). Unittest lamače: stabilních 15 z 22 plantů."
fakta = ["I260"]
soubory = ["gate_run_after_repair.txt", "unit_test_run.txt", "unit_test_run_before_repair.txt", "gate_run.txt", "gate_cheap_stages.json"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, 2. a 3. 11. 2026)"
```

**Co se dělalo.** `q1+next2+thread4+item` (znak na 2 v kvadrantu 1 → týž znak v dalším kvadrantu → opiš ze 4; v seznamu jako `q2+thread4+item`, stejná kódová kniha) zapsal latinu pod třemi nastaveními odstavců. Celý prostor (1 519 programů, pravidlo mezery `letter`) prošel kaskádou: ploché čtení, rychlý rovnák, plné skóre s nulami jen pro nejlepší. Plné skóre tedy neměl každý program. Výpis `gate_run_after_repair.txt` je nad rovnákem po opravě (klíč nad kusy, remízy sečtené, `exact`, dva nezávislé pokusy; README lamače, „Unittest“).

**Výsledek** (`gate_run_after_repair.txt`):

| co | číslo |
|---|---|
| slepě, program daný | nastavení [0, 190, 199] = pravá, 0,927 písmen zpět, C −3,639 |
| pořadí podle gain_order | program brány 4. ze 14 plně spočtených, 610 proti 660; nad ním `q2+thread4+sign` (660), `q2+thread4+bench2+sign` (652), `any+next2+thread4+item` (648) |
| kusy plantu bez pořadí | 69 proti 610 |
| verdikt výpisu | gate FAILED |

**Unittest** (`unit_test_run.txt`, před opravou `unit_test_run_before_repair.txt`; 3 starty na plant, stabilní = nejhorší start ≥ 0,9): stabilních 15 z 22 (před opravou 2 z 22); příznivé 5 z 5, přísné 2 z 2, jiné programy 3 z 3, platné programu brány 5 z 10; ostatní `search` 2, `limit` 2, `ceiling` 3. Je to test lamače, o rukopisu neříká nic.

**Meze.** Pořadí mezi dvojčaty (programy, které na plantu píšou skoro stejné kusy) je rozptyl: na témž kole bylo jednou 1., jednou 2. podle semene (`gate_run_wheel_s*.txt`, neverzované). `any` má po opravě nafouklý gain_order (klíč jen přes `pairs`), kandidáta nedává. Rukopis se tu neměřil. Proto se před poolem neptá „je pravý program první“, ale „je zasazený text čitelně v tom, co lamač ukáže“ (`practical.py`).

**Soubory.** `gate_run_after_repair.txt` (brána po opravě), `unit_test_run.txt`, `unit_test_run_before_repair.txt`, `gate_run.txt` (brána před opravou rovnáku, starý prostor 1 388 programů), `gate_cheap_stages.json`. Skript `scripts/bruteforcers/short_programs/gate.py`, `unit_test.py`. Program: [README lamače](../../../scripts/bruteforcers/short_programs/README.md).
