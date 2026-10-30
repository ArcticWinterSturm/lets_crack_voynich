# 2026-10-26 low_entropy_substitution

```toml
jmeno = "low_entropy_substitution"
datum = 2026-10-26
datum_zdroj = "git: commit 4cafdb4e, který přidal nejstarší soubor"
rodina = ""
co = "Which substitution with a fixed pattern lowers the entropy inside the word by about 1.1 bits (the hands 2.06 to 2.22 bits a transition, every letter substitution of Latin 3.2 to 3.4: word_order_opera…"
otazka = "Which substitution with a fixed pattern lowers the entropy inside the word by about 1.1 bits (the hands 2.06 to 2.22 bits a transition, every letter substitution of Latin 3.2 to 3.4: word_order_operations, f72eef44) and keeps the length of the word in units (hands 4.3 to 4.5) and the vocabulary (types M1 1 650 to 2 300 on 10 000 tokens, core_vocabulary)?"
mira = "nezapsáno"
nula = "the negative check N0 (a fixed letter substitution must lie above the hands in H inside); the hands' rows are not compared with a null, only with the candidates."
kontrola = "nezapsáno"
skript = "scripts/analysis/slovo/low_entropy_substitution.py"
skripty = ["scripts/analysis/slovo/low_entropy_substitution.py"]
commit = "4cafdb4e"
verdikt = "ne / platí"
vysledek = "I203: Záměna latiny po písmenech s pevným vzorem nedá entropii uvnitř slova, délku a slovník rukopisu naráz: pět tvarů (+ `e`, lepidlo, samohláska → běh `e`, slabika → jednotka, koncovka → znak, koncovka + kostra) (žádný netrefí zároveň H uvnitř 2,06 až 2,22, délku 4,3 až 4,5 a typy 1 678 až 2 304 (latina, mediány: písmeno → jednotka + `e` H 2,15, délka 11,5; koncovka + kostra délka 3,86, H 3,21, typy 3 113; samohláska → běh `e` H 2,53, délka 7,31); rozpočet: slova rukopisu nesou ~10 bitů jako typy (I119) jako slova latiny, ale hláskují se za 11 až 12 bitů proti 20 až 28 u latiny pod záměnou; rozdíl je tvar slovníku (bigramová gramatika), ne množství informace) · I204: Slova rukopisu nesou 9,1 až 10,0 bitu jako typy a hláskují se skoro beze zbytku poziční gramatikou: jednotka slova rukopisu nese 0,4 bitu nad to, co slovo jako typ potřebuje; záměny latiny po písmenech 1,2 až 1,8, zkrácené kódy 0,85 až 1,0 (H typu (Witten–Bell jako I119) ruce 9,55 / 9,05 / 9,96, latina 10,1 až 12,5 (žádná ztráta půlky bitů); hláskovací cena 11,3 až 12,2 bitu; poměr cena / H typu ruce 1,235 / 1,249 / 1,223 = strop slov z bigramu jednotek (1,216); záměny po písmenech 1,8 až 2,5 (písmeno → jednotka 2,08, + `e` 2,48, lepidlo 2,21, samohláska → běh `e` 1,90, koncovka → znak 1,83); slabika → jednotka 1,29 a koncovka + kostra 1,42 jen zkrácením (H uvnitř 3,2 až 3,9, délka 2,8 až 3,9); bity nad H typu na přechod, (cena − H typu) / (délka + 1): ruce 0,42 / 0,41 / 0,40, písmeno → jednotka 1,77, + `e` 1,…"
zdroj_vysledku = "docs/fakta/fakta.toml I203; docs/fakta/fakta.toml I204"
fakta = ["I203", "I204"]
soubory = ["low_entropy_substitution_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Which substitution with a fixed pattern lowers the entropy inside the word by about 1.1 bits (the hands 2.06 to 2.22 bits a transition, every letter substitution of Latin 3.2 to 3.4: word_order_opera…

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [low_entropy_substitution_run.txt](low_entropy_substitution_run.txt).
