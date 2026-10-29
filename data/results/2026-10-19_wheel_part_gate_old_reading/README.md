# 2026-10-19 wheel_part_gate_old_reading

```toml
jmeno = "wheel_part_gate_old_reading"
datum = 2026-10-19
datum_zdroj = "git: commit e3111cad, který přidal nejstarší soubor"
rodina = ""
co = "Části slov z položek kola: kolo nenapíše víc než zamíchané kolo (I137)"
otazka = "every word of the manuscript is cut by word_parts.split into start (prefix), core and ending. For every bin (starts, cores, endings), for every ring and the whole wheel: what share of the types and of the tokens of the bin is the text of some item, at three levels: exact the part equals the text of an item, the free variants merged on both sides (corpus `merged`: t = k, f = p, sh = ch, cth = ckh, cfh = cph, i runs = i, so ain = aiin) canon the same after the canon of the alphabet (canon_alphabet.to_wheel: ch = e e, bench gallows = k e e, g = m, bare c, h, I = e, j = d, b = i n, u = a n), as kostra / fingerprints use it pair canon, or the concatenation of two neighbouring items of one ring (…"
mira = "word coverage: the share of the tokens of the manuscript whose every non-empty part is in the inventory of the level (per ring all three parts from that ring; wheel = any ring per part). That is the upper bound of what a machine with this unit can write of the book. Also printed: the share of tokens with all three parts non-empty, and the cores the wheel does not hold, by tokens."
nula = "the same wheel with the glyph units of every ring pooled, shuffled and dealt back into its items with their lengths (units: a-family groups ain / air / ar / al / am whole, bench gallows, ch, sh, i runs, numbered signs, else one glyph), NULLS draws. Chosen over shuffling the glyphs inside each item: the wheel's items are mostly one to three glyphs, and a shuffle inside such an item leaves it as it was or only reverses it, so the null would equal the wheel on exactly the short parts that dominate the tokens. Pooling per ring keeps the ring's glyph frequencies and its distribution of item lengths and asks only whether the particular strings of the items matter."
kontrola = "a plant: the manuscript's own parts re-enciphered by a machine that uses exactly this unit (every type of start, core and ending of the book -> one random item of the wheel, starts only to items that word_parts reads as a prefix, endings to items it reads as an ending, cores to items that split back as the core whatever start and ending stand around them; the pair plant takes its cores from pairs of neighbouring items). The plant goes through the same split and the same inventories and must give coverage 1; with NOISE of its glyphs replaced by random glyphs of the wheel it shows how fast a true plant drops."
skript = "scripts/archive/analysis/wheel_part_gate.py"
skripty = ["scripts/archive/analysis/wheel_part_gate.py"]
commit = "e3111cad"
verdikt = "ne"
vysledek = "ne. Celé kolo pokryje slov A 0,334 / 0,336 / 0,485 (přesně / kanon / dvojice) při nule 0,359 / 0,365 / 0,523 (±0,05 až 0,08), B 0,363 / 0,363 / 0,433 při nule 0,402 / 0,406 / 0,477, tedy pod nulou; kontrola 1,000, s 5 % zašuměných glyfů 0,857 až 0,910. Po přihrádkách (kolo, kanon): začátky 4 ze 6 typů (chybí `q`, `qo`), tokenů 0,812 A / 0,673 B; jádra typů 0,032 / 0,026, tokenů 0,431 / 0,601 jen díky jednoznakovým `k`, `ch`=`sh` (nula 0,448 / 0,615); koncovky typů 0,333, tokenů 0,512 / 0,527 (dvojicí 0,880 / 0,689); kolo nenese `kee` (`ckh`, `kch`; 1 206 A, 951 B), `eeo`, `eee`, `pee`, `ke`, `eekee`, koncovky `edy`, `eey`, `ey`. Jediný prstenec nad nulou je 3 (A 0,277 proti 0,151, z 2,2; dvojicí 0,345, z 2,8; B z 1,6), slabé."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Části slov z položek kola: kolo nenapíše víc než zamíchané kolo (I137)"
fakta = []
soubory = ["wheel_part_gate_old_reading_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Části slov z položek kola: kolo nenapíše víc než zamíchané kolo (I137)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_part_gate_old_reading_run.txt](wheel_part_gate_old_reading_run.txt).
