# 2026-11-06 ring1_splice

```toml
jmeno = "ring1_splice"
datum = 2026-11-06
co = "První kus slova jako levá část položky prstence 1 uříznutá čarou (RemoteFox 6. 11., vodítko `qokar`), zbytek z prstenců 2–4 na téže čáře; pokrytí slov f58r tvary F1 / F2 / F3, discs 1|2|34, natočení volné pro každé slovo."
otazka = "Složí tenhle postup (skoro) každé slovo f58r, jak žádá „žádná výplň“, a víc než kolo s přeházenými položkami?"
mira = "podíl slov f58r, která jedna čára (pravítko nebo nit) složí tvarem F1 (prstenec 1 před čarou + 1 kus prstence 3/4), F2 (+ 1–2 kusy prstenců 2–4), F3 (1–3 libovolné kusy jedné čáry)"
nula = "kolo s položkami každého prstence rozdanými mezi jeho místa (oblouky míst zůstávají)"
kontrola = "plant 200 slov psaných tvarem F1 z kusů pravého kola"
skript = "scripts/analysis/kolo/ring1_splice.py"
verdikt = "ne pro F1 a F2 jako celé skládání slova (bez výplně); geometrie krokem 1 nerozlišena"
vysledek = "F1 složí 24 % slov f58r, F2 39 %, F3 88 %; přeházené kolo dá totéž (0,244 / 0,381 / 0,879) a plant F1 se složí celý na pravém i přeházeném kole: s natočením volným pro každé slovo je pokrytí vlastnost zásoby kusů, ne geometrie. Bez výplně F1 a F2 nemůžou být celé skládání slova (61 až 76 % slov nevysvětlí); slova na `ch-` (68 z 226 nesložených) prstenec 1 levou částí nezačne, žádná jeho položka na `ch` nezačíná."
data_v_gitu = true
```

**Meze.** Jeden los přeházeného kola (z konstrukce stejné pokrytí, 20 losů nepouštěno); F1/F2 vyžadují aspoň dva kusy, takže jednokusová slova (`ar`, `aiin`, `s`, `al`) nesložením padají z definice; geometrii rozliší až natočení společné řádku (krok 2, nestavěno). Výpis nesložených slov je v hlášení agentce kola. **Soubory:** `ring1_splice_cover_run.txt`.
