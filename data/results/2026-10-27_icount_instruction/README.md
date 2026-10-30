# 2026-10-27 icount_instruction

```toml
jmeno = "icount_instruction"
datum = 2026-10-27
datum_zdroj = "git: commit adce4112, který přidal nejstarší soubor"
rodina = ""
co = "Počet `i` a koncovka `n` / `r` jako instrukce kola (I239, I240)"
otazka = "Does the inside of the a family (the number of i, the ending n / r) carry an instruction for the wheel?"
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/analysis/slovo/icount_instruction.py"
skripty = ["scripts/analysis/slovo/icount_instruction.py"]
commit = "adce4112"
verdikt = "zčásti / s výhradou / platí"
vysledek = "zčásti. Koncovka po stránkách z 1,8 / 4,2 / 10,9 (`rs_hook` 1,7 / 5,3 / 9,6), kontrola na plantu 0,2 neprošla (0,4 ano): slabé, jako I220. Spolu, nebo zvlášť: ruce 2+3 spíš jedním nastavením (r 0,72 proti nule 0,27, z 4,3; plant jednoho knoflíku 0,4 r 0,58, dvou 0,23; kontrola prošla), ruce zvlášť z 2,8 / 3,0 slabé, ruka 1 −1,4: nerozhodnuto (I239). Na kole počet `i` prstenec dalšího slova v rukou 1 a 2 neurčuje (z −1,05 / −0,50, síla 0,90 / 0,93, kontrola prošla); ruka 3 z 3,68, přebytek 0,013 bitu proti 0,058 u plantu (čtvrtina), slabé. Posun mod 17: plant kroku neprošel (z 0,27), rukopis −1,8 / −1,1 / 1,6, slabé (I240). Přepočteno 28. 10. pod kanonem `sh` = s/r/d/y (344b63a8): I239 beze změny, I240 nová čísla, verdikty stejné. Předpověď agentky („dva knoflíky“, K pod 3) nesedí, vyšel spíš jeden. · I239: Koncovka `n` / `r` rodiny `a` se mění se stránkou (konfigurace kola) při drženém kmeni a počtu `i`, formálně slabé jako I220. Počet `i` a koncovka se po stránkách posouvají v rukou 2+3 spíš spolu (jedno nastavení) než zvlášť; ruce zvlášť slabé, ruka 1 nic: nerozhodnuto. (E z 1,8 / 4,2 / 10,9 (`rs_hook` 1,7 / 5,3 / 9,6), plant 0,2 z 1,7 (neprošel), 0,4 z 6,0; K ruce 2+3 vážené r 0,72 proti nule 0,27 (z 4,3, síla 0,29), ruka 1 / 2 / 3 z −1,4 / 2,8 / 3,0; plant jednoho knoflíku 0,4 r 0,58 (z 3,3), dvou 0,23) · I240: Počet `i` neurčuje prstenec dalšího slova na kole v rukou 1 a 2 (ne); ruka 3 slabé (efekt čtvrtina plantu). Krok kola o počet `i` (posun mod 17) test nevidí: krok…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Počet `i` a koncovka `n` / `r` jako instrukce kola (I239, I240); docs/fakta/fakta.toml I239; docs/fakta/fakta.toml I240"
fakta = ["I239", "I240"]
soubory = ["icount_instruction_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Počet `i` a koncovka `n` / `r` jako instrukce kola (I239, I240)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [icount_instruction_run.txt](icount_instruction_run.txt).
