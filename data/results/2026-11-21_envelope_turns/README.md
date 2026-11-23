# 2026-11-21 envelope_turns

```toml
jmeno = "envelope_turns"
datum = 2026-11-21
co = "Nula obálky větve `two` (kolo s položkami rozdanými v prstenci, prstence 3 a 4 dohromady, jeho slova s přeházenými znaky) a rozbor otočení u nejlepší obálky: kterým otočením je každé slovo jeho stránek napsané a co otočení předpovídá"
otazka = "(1) Je 0,77 obálky `two3one` víc, než dá týmž kódem rozdané kolo? (2) U kolika slov je otočení vynucené? (3) Předpovídá vynucené otočení slova konec slova před, šev, první znak, otočení slova před, místo v řádku, délku slova před? (4) Které slovo obálka nesloží a kde se láme?"
mira = "(1) Podíl slov jeho čtyř stránek, který báze složí s otočením volným u každého písmene, nejlepší přes `q` jako síto 0. (3) H(otočení slova n | vlastnost) v bitech nad vynucenými slovy proti 40 losům se slovy každého řádku v jiném pořadí; otočení = delta (místo znaku písmene minus T, mod 68)."
nula = "(1) Kolo s položkami prstenců 1, 3, 4 rozdanými mezi místa téhož prstence (`box.wheel.dealt_items`; značky stojí), položky prstenců 3 a 4 rozdané mezi místa obou, jeho slova s přeházenými znaky; po 10 losech. (3) Slova každého řádku v jiném pořadí, 40 losů."
kontrola = "Zasazené texty týmž kódem, předpověď z ≥ 3: autoklíč `two.one` (`aim:plain.q1`) analýza podle předpovědi nevidí (nejvýš z +2,2); zasazený šev (`aim:lastrow.near`): otočení podle posledního znaku slova před z −0,6 (vynucená celá slova) a +2,6 (vynucený první kus); zasazená čtvrtina za slovo (`turn:word:17`): otočení slova před z +3,9, krok z +2,6. Kontrola za prvním znakem NEPROŠLA."
skript = "scripts/analysis/kolo/envelope_turns.py"
commit = "viz git log"
verdikt = "ne pro obálku jako míru kola: nakreslené kolo 0,7696 slov jeho stránek, rozdané v průměru 0,761 až 0,768 (2 až 5 z 10 losů stejně nebo výš); obálka `two3one` měří zásobu začátků položek prstenců 3 a 4, ne kde stojí. Jediná báze, kde uspořádání něco dělá, je `pair` (0,541 proti 0,468 ± 0,031, 0 z 10; z poloviny artefakt nuly, viz `2026-11-22_pair_readable/`). Otočení předpovídá jen šev"
vysledek = "Nakreslené 0,7696, rozdané průměr 0,761 až 0,768, prstence 3+4 dohromady 0,675 až 0,718, přeházené znaky 0,627 (0 z 10). Nejlepší obálka složí 875 z 1 137 slov, jediný rozklad má 34 (`aiin` 14, `s` 11); 109 slov s vynuceným prvním kusem: otočení podle posledního znaku slova před z +6,2 (šev), podle prvního znaku slova nic. Nesloží 262 slov: `ch`/`sh` za prvním znakem 155, lavice s vysokým znakem 53."
fakta = ["I363"]
soubory = ["null_run.txt", "turns_run.txt", "turns_words.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** Krok agentky kola po přečtení větve `two` (21. 11. 2026): obálka složí 0,77, nejlepší člen s pravidlem otočení 0,32; agentka to četla jako „kusy stačí, chybí pravidlo otočení“ a chtěla otočení vypsat a hledat, co ho předpovídá. Obálka do té doby nulu neměla.

**Verdikt: obálka 0,77 o kole nic neříká; „kusy stačí“ neplatí.**

- **Nula obálky** (`null_run.txt`, pět nejlepších bází `two3one`/`one` a báze `pair`, po 10 losech):

| báze | nakreslené | rozdané v prstenci | prstence 3+4 dohromady | přeházené znaky slov |
|---|---|---|---|---|
| `two.near\|one\|q1\|dr4.7\|hr3.20…` | 0,7696 | 0,7609 ± 0,0080 (2 z 10 výš) | 0,6831 (1 z 10) | 0,6274 (0 z 10) |
| `two.near\|one\|q2\|dr3.30\|hr4.1…` | 0,7696 | 0,7619 (4 z 10) | 0,7176 (3 z 10) | 0,6274 (0 z 10) |
| `two.near\|one\|q3\|dr3.25\|hr4.14…` | 0,7696 | 0,7636 (5 z 10) | 0,6747 (1 z 10) | 0,6274 (0 z 10) |
| `two.near\|one\|q4\|dr4.33\|hr3.20…` | 0,7696 | 0,7678 (4 z 10) | 0,7178 (3 z 10) | 0,6274 (0 z 10) |
| `two.near\|one\|q1\|dr4.1\|hr3.25…` | 0,6825 | 0,6822 (6 z 10) | 0,6974 (6 z 10) | 0,5535 (0 z 10) |
| `two.near\|pair\|q1\|dr4.33\|hr3.20\|pr4.33.head.3\|ar3.20.head.4\|br3.20.tail.1` | 0,5409 | 0,4683 ± 0,0311 (0 z 10) | 0,3982 (0 z 10) | 0,2898 (0 z 10) |

  Obálka `two3one` tedy měří, jaké začátky položek prstence 3 a 4 mají, ne kde na kole stojí; mezera obálka–člen o kole nic neříká. Pořadí znaků uvnitř jeho slov ale rozhoduje (přeházené 0,63).
- **Rozklady** (`turns_run.txt`, nejlepší obálka `two.near|one|q1|dr4.7|hr3.20|pr4.7.head.3|ar3.20.head.4|b-`): z 1 137 slov složí 875, jediný rozklad má 34 (`aiin` 14, `s` 11, `saiin` 3); většina má 6 až 1 000 rozkladů (zeď volného tvaru). Každé slovo se všemi rozklady je v `turns_words.txt`.
- **Co otočení předpovídá.** Slova s vynuceným prvním kusem (109): otočení podle posledního znaku slova před z +6,2 (po `-y` míří značka na `tchor` v 19 z 36), podle třídy švu z +4,2, podle místa v řádku z +3,0; nad první znak slova nic (z +0,9). Je to šev (I90, I145), ne nové pravidlo. Kontrola za prvním znakem neprošla, takže o pravidle otočení v rukopisu rozbor nic neříká.
- **Co obálka nesloží** (262 slov, 225 tvarů): `ch`/`sh` za prvním znakem 155, lavice s vysokým znakem 53, vysoký znak nebo `g` za prvním znakem 21, konec v rodině `a` 16 (`dain`, `ain`). Nejčastější `otchedy`, `otchdy`, `qokchdy`, `shcthy`, `lchey`, `cphedy`.
- **Hypotéza subagentky (slabé, 22 slov, neměřeno dál):** na začátku řádku míří značka jen na `tchor` (14 z 22: `tosheo`, `todal`, `tal`, `tcheo`) nebo `s` (8 z 22: `sair`, `saiin`, `skaiin`), dvě polohy čtvrtinu řady od sebe.

**Meze.**
- Nula rozdaného kola z téhož dne (`dealt`) natahuje znaky krátkých položek přes cizí oblouk; u `pair` je proto odstup z poloviny artefakt (oprava nulou `matched` v `2026-11-22_pair_readable/`). Pro obálku `two3one` je závěr „rozdané kolo složí stejně“ vůči tomu konzervativní: rozdané kolo i s vadou dosáhlo nakresleného.
- Rozbor otočení jen u jedné báze a jen nad slovy s vynuceným otočením (34 a 109).
- Kontrola za prvním znakem neprošla (viz hlavička).

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py null > results/2026-11-21_envelope_turns/null_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py turns --words results/2026-11-21_envelope_turns/turns_words.txt > results/2026-11-21_envelope_turns/turns_run.txt
```
