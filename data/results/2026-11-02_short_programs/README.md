# 2026-11-02 short_programs

```toml
jmeno = "short_programs"
datum = 2026-11-02
co = "Brána krátkých programů nad f58r před poolem: primitivní program zašifruje latinu, pozpátku ji vrátí a lamač ho najde v prostoru 1 388 programů"
otazka = "Vrátí složení, čtení VM2 a rovnák text a vyberou jeho program z prostoru, a selžou s vypnutým krokem a na kusech bez pořadí?"
mira = "Kulatá cesta: podíl písmen zpět pod pravými nastaveními (přesně; až na znaky, které píšou týž kus). Slepě: nastavení a písmena zpět z rovnáku. Prostor: pořadí podle gain_order (bity cesty přes stránku minus totéž na kusech rozdaných mezi přečtená slova)."
nula = "Kusy plantu rozdané mezi přečtená slova, týž program a kód; vedle atomy odstavce a celá slova."
kontrola = "Toto je kontrola. Plant: latina latin_bacon_secretum_secretorum vynechaná z modelů, tvar f58r, tři nastavení různých natočení, příznivá volba; druhé kolo 4 % chyb a F 0,1."
skript = "scripts/bruteforcers/short_programs/gate.py"
commit = "33de4cbd"
verdikt = "platí"
vysledek = "Brána prošla (5 z 5): program brány první z prostoru (gain_order 585 proti 363 s vypnutým krokem, varianta s výjimkou v mezerách 515), slepě 0,735 písmen zpět, kusy bez pořadí −80. Jen při příznivé volbě: při náhodné 0,19 až 0,34 písmen; vstup any bez zisku (−30)."
fakta = []
soubory = ["gate_run.txt", "gate_cheap_stages.json"]
data_v_gitu = true
vyplneno = "ručně (agentka blind_v2, 2. 11. 2026)"
```

**Co se dělalo.** `q1+next2+thread4+item` (znak na 2 v kvadrantu 1 → týž znak v dalším kvadrantu → opiš ze 4; v seznamu jako `q2+thread4+item`, stejná kódová kniha) zapsal latinu pod nastaveními 13, 14, 75 (tabulky 14 až 15 míst od sebe). Celý prostor prošel kaskádou: 1 388 programů plochým čtením, 66 přečetlo ≥ 0,9 slov, rychlý rovnák, 18 plné skóre s nulami. Plné skóre tedy neměl každý program.

**Výsledek.**

| co | číslo |
|---|---|
| písmena zapsaná / vynechaná v mezerách | 1 330 / 269 (0,168) |
| pod pravými nastaveními, plochý model | přesně 0,863; až na znaky jednoho kusu 1,000 |
| slepě, program daný | nastavení 13, 80, 75 (80 se od 14 liší v 1 místě), 0,735 písmen zpět |
| pořadí podle gain_order | 1. program brány 585; 2. týž s `bench2` 515; 3. `q1+thread4` (vypnutý `next2`) 363, 0,17 až 0,19 písmen |
| kusy plantu bez pořadí | −80 proti 585 |
| chyby 4 % + F 0,1 | první: 456 a 0,633 písmen (týž s `bench2` 439, vypnutý krok 250) |
| semeno 2 | první, 627 proti 282 |

Pořadí kus → znak (ot. 7): obrácené pořadí písmen mění na plantu 239 z 373 slov, na f58r u tohoto programu 35 z 373. Rovnáku to vadí: pořadí 0,574 písmen a C −4,25, jazyk 0,735 a C −3,70.

Nula `words` přibyla po běhu brány a čísla výpisu nemění (losuje se až po ostatních; `gain_order` 585,24 a V −4 674,74 znovu shodné). Program brány má `gain_words` +282. Vzorek 8 programů na f58r: −126 až +14.

**Meze:** jeden program brány, dvě semena permutace. Příznivá volba je strop stroje, ne tvrzení o šifře: pod náhodnými nastaveními (0,19 až 0,34 písmen) by lamač tenhle program nejspíš nepoznal, proto „nic“ z vlny znamená slabé, ne ne. Vstup `any` nemá sílu. Rukopis se tu neměřil, jen vzorek na zkoušku job cesty.

**Soubory:** `gate_run.txt` (výpis), `gate_cheap_stages.json` (levné stupně pro opakování). Skript: `scripts/bruteforcers/short_programs/gate.py`. Program: [README lamače](../../../scripts/bruteforcers/short_programs/README.md).
