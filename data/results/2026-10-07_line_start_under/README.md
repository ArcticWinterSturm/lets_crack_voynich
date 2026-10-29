# 2026-10-07 line_start_under

```toml
jmeno = "line_start_under"
datum = 2026-10-07
datum_zdroj = "git: commit 3a34ce24, který přidal nejstarší soubor"
rodina = ""
co = "Vyhýbá se začátek řádku začátku řádku nad sebou, a která jeho část?"
otazka = "Does the start of a line avoid the start of the line above, and which part of it does?"
mira = "Pairs of lines one under the other inside a paragraph (the opening line of a paragraph left out). The number of pairs with the same value, against the values dealt anew among the lines of the page (SHUFFLES times): awaited number, its spread, z. The same two lines apart."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/line_start_under.py"
skripty = ["scripts/archive/analysis/line_start_under.py"]
commit = "3a34ce24"
verdikt = "platí"
vysledek = "platí. Řádek nezačíná stejným znakem jako řádek nad ním, u všech tří rukou a silně: 230 stejných dvojic ze 3 150 (7,3 %) proti čekaným 434, tedy −11,4 odchylky; po rukou −8,2 / −6,8 / −4,5 (ruce 1 / 2 / 3). Vyhýbání patří prvnímu znaku řádku jako takovému, ne znaku navíc: ten sám se vyhýbá jen slabě (38 proti 50) a to, zda řádek znak navíc má, se pod sebou nestřídá (+0,2). O dva řádky níž se znak vrací častěji (393 proti 345, +3,1). Kontroly prošly (prosté rozdání +0,7, zasazené vyhýbání −23,0). · I46: První znak řádku se vyhýbá prvnímu znaku řádku nad sebou u všech tří rukou; patří to prvnímu znaku řádku jako takovému, ne znaku přidanému navíc (dvojice řádků pod sebou, vyřazeny jen ty, kde odstavec otvírá spodní řádek (711 z 3 150 dvojic má jako horní řádek první řádek odstavce; bez nich podle recenze 215 z 2 495, čekáno 412, −12,1 odchylky), všechny ruce: celý první znak stejný 230 z 3 150 (čekáno 434 ± 18; −11,4 odchylky); po sejmutí znaku navíc 309 (445; −7,7); jen řádky bez znaku navíc 125 z 1 717 (264; −10,5); znak navíc u dvojic, které ho mají oba, 38 z 204 (50; −2,1); má řádek znak navíc: 1 921 (1 917; +0,2). Ruce 1 / 2 / 3, celý první znak: −8,2 / −6,8 / −4,5; ruka 1 stejný v 5,0 % dvojic. O dva řádky níž 393 proti 345 (+3,1))"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Vyhýbá se začátek řádku začátku řádku nad sebou, a která jeho část?; docs/fakta/fakta.toml I46"
fakta = ["I46"]
soubory = ["line_start_under_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Vyhýbá se začátek řádku začátku řádku nad sebou, a která jeho část?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [line_start_under_run.txt](line_start_under_run.txt).
