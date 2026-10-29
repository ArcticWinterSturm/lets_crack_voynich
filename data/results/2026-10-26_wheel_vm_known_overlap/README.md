# 2026-10-26 wheel_vm_known_overlap

```toml
jmeno = "wheel_vm_known_overlap"
datum = 2026-10-26
datum_zdroj = "git: commit 1658c7d1, který přidal nejstarší soubor"
rodina = ""
co = "Interpret `wheel_vm` se známou odpovědí (I230)"
otazka = "Why does the true program of phase C in wheel_vm_known not read back? The same program, the same plain text and the same drawn settings (wheel_vm_known's seed and draws), written by four scribes: (a) none, (b) 4 % local slips only, (c) F 0.1 foreign units only, (d) both (wheel_vm_known's); and as the control of the hypothesis the same program without its marker (count none) under (d)."
mira = "per scribe and draw, at the drawn settings: letters back (geo_readback.letters_back) over all words, over the words of a line before its first word whose final run of e differs from the clean word's, and after it; the share of words whose run differs. The search (wheel_vm_known's: 17 starts x B 68 per line, raw score of the true program alone): start found, letters back at the found settings, raw score at the drawn settings minus at the found ones (bits; < 0: the score prefers wrong settings)."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/wheel_vm_known_scribe.py"
skripty = ["scripts/wheel_vm_known_scribe.py"]
commit = "1658c7d1"
verdikt = "dvě vady opravené, přeměření slabé / s výhradou"
vysledek = "dvě vady opravené, přeměření slabé. (1) Přetečení hlavičky: blok stránky přepisoval registry prstenců 2 a 3; po opravě čte fáze A při vylosovaném nastavení zpět 0,70 písmen místo 0,37. (2) Díry prstence 4: prstenec 4 nemá znak pro místa 10 a 17 řady (`169v`, `172`); šifrování tam tiše psalo kus předchozího písmene, čtení to zakazovalo, takže plant fáze C byl z 20 % vadný a jeho „selhání“ byla vada plantu. Interpret takové písmeno teď odmítne a `find` na prstenci je ven (žádný prstenec nemá všech 17 znaků řady, I236): 132 192 z 347 004 živých programů patra 1 (38,1 %). Přeměření s platnými planty na jednom losu: pravý program podle přebytku A 3., B 7., C 4.; čte zpět 0,44 / 0,30 / 0,11 (náhoda 0,07 / 0,05 / 0,10); počátek abecedy A a B správně, C ne. Nuly prošly (přeházené kolo: pravý program 5. až 7., náhodná slova 9. až 35.). · I230: Interpret `wheel_vm` na známé odpovědi: dvě vady opravené, přeměření slabé. Přetečení hlavičky přepisovalo registry prstenců 2 a 3; díry prstence 4 (místa 10 a 17 řady, `169v`, `172`): šifrování tam tiše psalo předchozí kus, čtení to zakazovalo (plant C z 20 % vadný). `find` na prstenci je proto ven. S platnými planty na jednom losu: pravý program podle přebytku A 3., B 7., C 4., C nenajde počátek abecedy. (oprava hlavičky: A čte zpět 0,70 místo 0,37; `find` ven: 132 192 z 347 004 živých programů patra 1 (38,1 %); A rank 3 ze 120, zpět 0,44 (náhoda 0,07); B 7. z 80, 0,30 (0,05); C 4. z 80, 0,11 (0,10); nuly: přeházené kolo pravý program 5. až 7…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Interpret `wheel_vm` se známou odpovědí (I230); docs/fakta/fakta.toml I230"
fakta = ["I230"]
soubory = ["wheel_vm_known_overlap_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Interpret `wheel_vm` se známou odpovědí (I230)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_vm_known_overlap_run.txt](wheel_vm_known_overlap_run.txt).
