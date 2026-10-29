# 2026-10-24 sieve_two_phase

```toml
jmeno = "sieve_two_phase"
datum = 2026-10-24
datum_zdroj = "git: commit 3f42348c, který přidal nejstarší soubor"
rodina = ""
co = "Dvoufázové síto (I176)"
otazka = "Can a small sample of texts cut a core before the full scan of floors 2+3 (sieve_pool.floors23_m1: 4 scribes x 9 languages x 5 F = 180 texts a hand), without cutting a core the full scan passes?"
mira = "for a core and hand, every kept condition (but the hand's MARK_ONLY) on the texts of a sample: its distance outside the hand's band (sieve_axes.bands) in units of the condition's spread (interquartile range over every sample text of the hand); a cut when some condition is beyond a margin in EVERY sample text (and, as a second rule, when the sum of distances is beyond a margin in every text)."
nula = "none needed: the question is the safety and the yield of the cut on known verdicts."
kontrola = "nezapsáno"
skript = "scripts/archive/sieve_two_phase.py"
skripty = ["scripts/archive/sieve_two_phase.py"]
commit = "3f42348c"
verdikt = "ne"
vysledek = "ne. Malý vzorek textů (1 až 24 ze 180 na ruku) by smel jádro vyříznout jen s okrajem nad nejhorší procházející rukou; na 94 jádrech (280 dvojic jádro × ruka, 105 projde plné patro 2+3) tak vyřízne nejvýš 15 ze 175 padajících (~2 % ušetřených textů, bez rezervy). Jeden písař × 3 jazyky × 1 F s okrajem 1 vyřízne 37 ze 105 procházejících. Padající ruce padají společně: jen 22 / 43 / 317 z ~2 100 až 2 300 (ruce 1 / 2 / 3) mají podmínku mimo ve všech 180 textech. · I176: Dvoufázové síto (vzorek textů vyřízne jádro před plným měřením): nebezpečné (94 jader (280 jádro × ruka, 105 projde): vzorek 12 textů s okrajem nejhorší procházející ruky vyřízne nejvýš 15 ze 175 padajících (~2 % textů); 1 písař × 3 jazyky × 1 F s okrajem 1 vyřízne 37 ze 105 procházejících; podmínku mimo ve všech 180 textech má jen 22 / 43 / 317 z ~2 100–2 300 padajících)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Dvoufázové síto (I176); docs/fakta/fakta.toml I176"
fakta = ["I176"]
soubory = ["sieve_two_phase_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Dvoufázové síto (I176)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [sieve_two_phase_run.txt](sieve_two_phase_run.txt).
