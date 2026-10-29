# 2026-10-23 kostra_p4c_skip_readback

```toml
jmeno = "kostra_p4c_skip_readback"
datum = 2026-10-23
datum_zdroj = "git: commit 6007a688, který přidal nejstarší soubor"
rodina = "kostra_p4c"
co = "Periodický skip: Rosetta f66r a pilot síta (I172)"
otazka = "(1) does a periodic skip (or a skip at a word boundary) compose the inscription with 0 errors of the scribe, i.e. does the rule explain the slip? (2) with that rule, do the true configurations (manuscript's table, their inscription keys) read f66r, f58r, f49v, f85r1, f85r2 better than configurations composing with a null table, than random keys, and than the same keys without the skip? Schedules period N (2..12 letters): before every letter j >= 1 with (c0 + j) % N == 0 the setting moves by the shift (+-1 place, or +-step = a turn made twice / left out; kostra_inscription_subst.slips); the phase c0 is free per line in the decryption (state of the dynamic program; a counter running through t…"
mira = "read share, Latin LM bits over runs >= 3 against the key's letters permuted (z), and word_link (the decrypted words: read letters of a cipher word, empty -> a break of the line) with null=\"seam\": the raw excess of word / inner / core and the predictability; class against the band of period languages of the shape of the first true arm (computed once). The z of word_link divides by the null's sd with no floor (word_link.Link.z): the class uses it, so read the raw excess and compare the arms."
nula = "nezapsáno"
kontrola = "Latin of the held-out part enciphered by the first true configuration with a periodic skip (known N, shift, phase per line) and a word skip, scribe's errors as kostra_p4c_readback.plant; decrypted with the full key and the right schedule, the full key without skip, a wrong N, the inscription's key and random keys. Must read above random keys (LM z, word_link excess) or the device is blind for this too. Also the ambiguity of the true cut: how many keyed items write the planted piece at its setting."
skript = "scripts/archive/analysis/kostra_p4c_skip_readback.py"
skripty = ["scripts/archive/analysis/kostra_p4c_skip_readback.py"]
commit = "6007a688"
verdikt = "nerozhodnuto / s výhradou"
vysledek = "nerozhodnuto (nevyvrácené, jen neodlišitelné). Otočení vynechané podle pravidla (perioda N 2 až 12 písmen nebo každá k-tá hranice slova, posun ±1 nebo ±krok, fáze volná na řádek) je osa algoritmu, ne chyba písaře. Nápis f66r s 0 chybami písaře složí 64 rozvrhů skipu (perioda 56, latinka 8), všechny právě s klíči uklouznutého řešení z I164; nulové tabulky složí 269 (perioda 202, latinka 41, šifra 26), žádný s takovým klíčem. Kontrola (zasazená latina s periodickým a se slovním skipem) neprošla: plný klíč se správným rozvrhem LM z +0,68 / −0,41 proti náhodným klíčům až +2,66 (pod pevnou náhodou na stránku +1,22 / +0,35 v ZL, +1,13 / +0,43 se čteními RemoteFoxe, náhodné až +2,37). Dešifrování pěti stránek se skipem pravé klíče nad běh bez skipu nezvedne (bez skipu průměr LM z +7,35, se skipem +5,82, max +12,66; nuly a náhodné klíče se skipem průměr +1,22, max +5,57). Pilot síta (240 párů `l2`: stroj se skipem proti dvojčeti bez něj): čtení zpět se liší v 0,5 % párů, stejně jako dvojče s jiným seedem; množina přeživších rukou v patrech 2+3 o 11,8 % víc než šum, ale jen ze 17 párů a šum sám 17,6 %; čtenář bez skipu text se skipem nepřečte v 92,2 % párů. · I172: Periodický skip (otočení vynechané podle pravidla, osa algoritmu): nevyvrácený, jen neodlišitelný; nápis f66r skládá s klíči uklouznutého řešení, ale nulové tabulky skládají taky (Rosetta s 0 chybami: 64 rozvrhů (všechny s klíčem uklouznutí) proti nulovým tabulkám 269 (žádný); kontrola: plný klíč LM z +0,68 / −0,41 proti n…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Periodický skip: Rosetta f66r a pilot síta (I172); docs/fakta/fakta.toml I172"
fakta = ["I172"]
soubory = ["kostra_p4c_skip_readback_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Periodický skip: Rosetta f66r a pilot síta (I172)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_p4c_skip_readback_run.txt](kostra_p4c_skip_readback_run.txt).
