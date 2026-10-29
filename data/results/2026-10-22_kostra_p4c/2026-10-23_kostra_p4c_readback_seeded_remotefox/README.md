# 2026-10-23 kostra_p4c_readback_seeded_remotefox

```toml
jmeno = "kostra_p4c_readback_seeded_remotefox"
datum = 2026-10-23
datum_zdroj = "git: commit 1cf09888, který přidal nejstarší soubor"
rodina = "kostra_p4c"
co = "Read other text with the configurations that compose the inscription of f66r (kostra_p4c, device k2c34copy4proj_above reach next, mode merged, turn char, empty no): RemoteFox's idea (23 Oct 2026) \"na…"
otazka = "does a configuration of kostra_p4c that composes the inscription with the manuscript's table of pairs (rings 1 and 3) read the other lines of f66r and the pages f58r, f49v, f85r1, f85r2 better than the configurations that compose it with a relabelled (null) table, and better than random keys?"
mira = "read share (letters of keyed items / all decrypted letters), Latin bits per letter (language_model Language('latin'), trigram, over runs of >= RUN_MIN read letters) against the same cut with the key's letters permuted (min over the pattern's readings on both sides), longest read runs, and the word -> word link (RemoteFox 23 Oct 2026): mutual information between consecutive decrypted words of a line (whole words, and their inside: letters of pieces not touching the first or last unit of the cipher word), minus the mean over shuffles of the next word within the page; the same on the cipher words (baseline ~0)."
nula = "(a) the configurations that compose the inscription with a null table (same device, same number, drawn at random from all such), their keys searched and decrypted with that table; (b) random keys of the same size on the true configurations; (c) the key's letters permuted (LM only; the cut stays)."
kontrola = "a Latin text of period/ (held-out part of the Latin model) enciphered by the first true configuration in the shape of the five pages (one cipher word per Latin word), the key extended to every letter by random items, units replaced by partners with p 1/2, local errors of the scribe at ERROR_RATE (wrong piece, left out, a unit copied wrong); decrypted with the full key, the inscription's 8-letter key and a key with half of the letters on wrong items; must read above the nulls on the same planted text."
skript = "scripts/archive/analysis/kostra_p4c_readback.py"
skripty = ["scripts/archive/analysis/kostra_p4c_readback.py"]
commit = "1cf09888"
verdikt = "ne"
vysledek = "I164: Rosetta f66r v kanonu s jednou chybou písaře (`kostra_p4c`), celá: nápis bez uklouznutého stavu nesloží žádné zařízení; ani 104 zásahů bez prázdných položek nemá klíč s nulou chyb (všechny potřebují uklouznuté otočení) a zpětně čtou kaši (4 005 ze 4 005 dílů, 5 900 544 konfigurací; skládá 9 252, všechny `k2c34`/`k4c34copy4proj_above*` (7 410 sloučených, 1 738 po slovech); 104 bez prázdných položek = 8 konfigurací × 13 variant švu, klíčů při 0 chybách 0; dešifrování f66r, f58r, f49v, f85r1, f85r2: přečteno 0,646 proti nulovým tabulkám 0,606 a náhodným klíčům 0,611 (čtení RemoteFoxe 0,646 / 0,607 / 0,611; zasazená latina plným klíčem z −0,37 / −0,40); kontroly 73 293 nalezeno, 1 minuto, 30 836 bez plantu)"
zdroj_vysledku = "docs/fakta/fakta.toml I164"
fakta = ["I164"]
soubory = ["kostra_p4c_readback_seeded_remotefox_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Read other text with the configurations that compose the inscription of f66r (kostra_p4c, device k2c34copy4proj_above reach next, mode merged, turn char, empty no): RemoteFox's idea (23 Oct 2026) "na…

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_p4c_readback_seeded_remotefox_run.txt](kostra_p4c_readback_seeded_remotefox_run.txt).
