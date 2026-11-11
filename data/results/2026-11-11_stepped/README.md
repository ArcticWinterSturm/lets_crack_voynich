# Pevný krok disku na `ch` uvnitř slova (11. 11. 2026)

```toml
jmeno = "stepped"
datum = 2026-11-11
co = "Slovo s `ch` nebo `sh` uvnitř jako dva úseky (před znakem a za ním, znak sám se z kola nepíše), každý při své poloze, a mezi nimi se jeden disk otočí o krok stejný pro všechna slova. Pro každý disk počet slov napsaných při každém otočení (mřížka po půl stupni)."
otazka = "Pohne se na `ch` uvnitř slova jeden disk o pevný krok?"
mira = "Nejvíc slov napsaných jedním otočením, pro každý ze tří disků."
nula = "Stejným kódem: druhé úseky rozdané znovu mezi slova, 20 losů, každý los se svým nejlepším otočením."
kontrola = "Zasazený text ne. `tests/analysis/test_line_ways.py`, `tests/box/wheel/test_ways.py` (`steps` na ř. 5 f66r)."
skript = "scripts/analysis/kolo/line_ways.py stepped"
commit = "4e17b3f2"
verdikt = "nerozhodnuto: tenhle tvar pevný krok nevidí (křivka je plochá, skoro každé otočení napíše skoro totéž)"
vysledek = "221 slov na čtyřech stránkách. Nejvýš dva kusy na úsek: nejlepší otočení napíše 175 slov, nejlepší otočení losů 167,2 (161 až 173); šest nejlepších otočení 172 až 175 a leží kdekoli po kruhu. Jeden kus na úsek: 87 až 88 slov při každém otočení, losy 96."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 11. 11. 2026; do FAKTA nezapsáno)"
```

Jen stránky v jeho čtení: f66r, f58r, f49v, f85r1.

## Co se ukázalo

- Křivka přes otočení je plochá: žádné otočení nevyčnívá, nejlepší jsou rozházená po celém kruhu (+140°, +97°, −106°, −37°).
- S jedním kusem na úsek vážou dva kusy nejvýš dvě vzájemné polohy a třetí disk každý krok pohltí; se dvěma a třemi kusy na úsek je způsobů tolik, že se napíše skoro všechno při čemkoli.
- Text je nad losy rovnoměrně u všech otočení (asi o 12 slov), ne u jednoho. Čtu to jako vlastnost dvojic úseků (v pravém slově jsou oba úseky krátké zároveň), ne jako krok.

## Co to neříká

- Že krok není. Tvar „dva úseky, každý z kusů při jedné poloze, kolo o třech volných discích“ ho nemá jak ukázat. Krok by byl vidět, kdyby oba úseky vázaly tutéž dvojici disků, nebo kdyby polohu určovalo něco dalšího (značka na znaku).
- `ways.steps` krok čte z každé vzájemné polohy zvlášť, takže propustí o něco víc, než je přesné.

## Výpisy

- `stepped_ch_sh_two_pieces_four_pages_run.txt`, `stepped_ch_sh_one_piece_four_pages_run.txt`
