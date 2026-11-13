# 2026-11-13 practical_today

```toml
jmeno = "practical_today"
datum = 2026-11-13
co = "Praktický test lamače krátkých programů (practical.py, beze změny skriptu) na čtyřech plantech z 3. 11., puštěný nad dnešním kódem: čtení po 7. a 9. 11. (`sh` a `ch` znaky kola, lavice s vysokým znakem jeden znak) a jádro řezu z 10. 11."
otazka = "Drží slepá kontrola z 3. 11. i na dnešním kódu? Najde lamač bez znalosti programu, klíče a nastavení zasazený text čitelně?"
mira = "Práh practical.py beze změny: čitelně = až na duplikáty >= 0,85 a přesně >= 0,70 zapsaných písmen; místo prvního čitelného programu na obrazovce podle V."
nula = "Žádná, je to kontrola nástroje."
kontrola = "Toto je kontrola: planty `fixed fav:1`, `fixed fav+slips:41`, `cut thread fav:1`, `walk val:11`, tytéž losy a semena jako 3. 11. (data/results/2026-11-03_short_programs_walks), latina vynechaná z modelů, tvar f58r. Planty s chybami nesou i 10 % cizích kusů (F 0,1), což je proti modelu bez výplně (RemoteFox 6. 11.); druhý stupeň s tolerancí (retolerant.py, I272) tu puštěný není."
skript = "scripts/bruteforcers/short_programs/practical.py"
commit = "589a0490"
verdikt = "beze změny proti 3. 11."
vysledek = "Pevný kvadrant čistě: čitelně, místo 1. Cesta po kvadrantech, platný los: čitelně, místo 1. Řez přes niť: nečitelně, program daný vrátí 0,224 písmen, pravý klíč 0,791. Pevný s chybami písaře přesným čtením: nečitelně, pravý klíč 0,753 / 0,701, přečteno 0,76 slov. Čísla se od 3. 11. liší nejvýš ve třetím desetinném místě; pravý program je teď na obrazovce pevného prostoru vidět (místo 1, u řezu 23, u chyb 2), v hlavním běhu 3. 11. tam nebyl."
fakta = []
soubory = ["practical_run.txt", "practical_rows.jsonl"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 13. 11. 2026)"
```

**Proč.** RemoteFox 13. 11.: běhy dopředu se mají zopakovat na nové VM přes pool, ale napřed chce „mit potvrzene ze to budeme schopni najit kdyz to najdeme, tzn ze tooly fakt funguji a k necemu jsou“. Tohle je první krok: kde slepá kontrola stojí dnes.

**Co to říká.** Změna čtení a jádra řezu praktický test nerozbila ani nezlepšila. Co platilo 3. a 4. 11., platí dál:

| druh plantu | stav |
|---|---|
| pevný kus na písmeno, příznivý los, čistě | najde (3. 11.: 5 z 5) |
| pevný kus, příznivý los, chyby písaře | přesným čtením ne; s druhým stupněm 5 z 5 (4. 11., I272) |
| pevný kus, platný los | čistě 2 z 5, s chybami 0 z 5 ani s pravým klíčem (text ztratí písmena do mezer kola) |
| kus proměnné délky (řez přes niť) | ne, 0 z 3; falešný klíč má víc bitů než pravý |
| cesta po kvadrantech | 6 z 15 čistě |

**Meze.** Čtyři planty, jeden los na druh. Prostor je prostor krátkých programů z 3. 11. (`steps.py`); programy nad jádrem řezu z 10. 11. (tři disky, značka na znak, znak pod značkou jako volba) v něm nejsou a slepou kontrolu nemají žádnou.
