# Tři disky: dva nastavené na řádek, třetí nese slova (10. 11. 2026)

```toml
jmeno = "knife_hold"
datum = 2026-11-10
co = "Kolo o třech discích (`1|2|34`, `1|23|4`, `12|3|4`). Program o dvou částech mezi různými dvojicemi disků: značka jednoho disku řeže prstenec jiného, kus celý / před značkou / za ní; tytéž dvě části pro každé slovo. Dva disky se nastaví jednou na řádek, třetí se točí slovo od slova."
otazka = "Kolik slov řádku jde napsat při jediném nastavení dvou disků, když třetí nese slova, a je to víc než na kole s položkami přeházenými na jiná místa?"
mira = "Na program a nesoucí disk: v každém řádku nejvíc slov napsaných při jednom nastavení (`knife.most_held`, přesně oblouky). held = součet přes řádky, kde jsou aspoň dvě; lines = řádky s aspoň třemi; most = nejlepší řádek"
nula = "places: týž kód, každá položka každého prstence posunutá na úhel losovaný rovnoměrně (stejné položky, tedy stejná napsaná slova, mění se jen co leží pod čím). order: slova stránek v losovaném pořadí, řádky stejně dlouhé. 20 losů každé na rozložení a pravidlo; každý program vedle své vlastní nuly"
kontrola = "Bez plantu: polohy tří disků proti skutečnému kolu, krok jedním diskem proti hrubé síle na mřížce (`tests/box/wheel/test_knife.py`), síto proti přesnému výpočtu `knife.stands` (`tests/analysis/test_knife_sieve.py`)"
skript = "scripts/analysis/kolo/knife_sieve.py hold, modul scripts/box/wheel/knife.py"
commit = "34dff025"
verdikt = "ne"
vysledek = "Nejlepší program drží na jednom nastavení řádku 236 až 241 slov z 1 135 (f66r, f58r, f49v, f85r1); tentýž program na kole s přeházenými položkami 231 až 260 (mediány 234 až 240), se slovy v náhodném pořadí 234 až 257. V žádném z devíti běhů skutečné kolo nulu nepřevyšuje. Nejlepší řádek 6 slov, na přeházeném kole 6 až 8."
fakta = []
data_v_gitu = true
vyplneno = "ručně (agentka kola, 10. 11. 2026; do FAKTA nezapsáno)"
```

## Co se zkoušelo

RemoteFox 10. 11. 2026: „ta ilustrace dole na 66 naznacuje ze disky jsou 3; jeden staticky, a dva na tom“; „určitě se nenastavují na uhel, ale na znak“; „samozřejmě že pokud si u každého slova otočíš všechny disky jak chceš, tak ti vždycky vyjde něco že“; „co když prostě nastavíš něco … na písmeno co chceš zašifrovat … pak nějaké další zobáčky a rotace dalších disků říkají co máš uříznout z kterého slova, prostě to jen opíšeš z těch prstenců“.

Odkud to vzešlo: na ř. 5 f66r pod `12|3|4` zůstane `vo` prstence 3 stát na `a` slova `qokar` (na témž paprsku je `d` čtvrté čtvrtiny řady) a pod zobáčkem `v` prstence 1 se točí jen prstenec 4: `t`, `e`, `e` v `oteeody` a `d` v `teodar` dají `qokeeody qokeody qokeody qokar`. Při tom jednom nastavení vyjde pět slov řádku z osmi (`tests/box/wheel/test_knife.py`, `tests/analysis/test_knife_sieve.py`).

Dvě věci plynou z geometrie tří disků a jsou v testech:

- Dvě volná otočení splní dvě podmínky skoro každého slova, takže počet napsaných slov nic neříká.
- Leží-li obě části programu mezi různými dvojicemi disků, posun značky po jejím disku jen otočí celý obraz. Která značka řeže, tedy nemění, co se napíše; mění jen, jak se nastavení jmenuje. Rodina programů je proto malá: disk značky, řezaný prstenec a druh kusu, dvakrát (378 programů na rozložení).

## Co vyšlo

Stránky v jeho čtení, 1 135 slov ve 134 řádcích. „held“ nejlepšího programu; u nul medián a nejvyšší hodnota téhož programu přes 20 losů.

| disky | znak pod značkou | held | přeházené položky | přeházená slova | lines | přeházené položky | přeházená slova |
|---|---|---|---|---|---|---|---|
| `1\|2\|34` | před | 241 | 237, 254 | 240, 255 | 46 | 43, 50 | 40, 45 |
| `1\|2\|34` | za | 236 | 239, 251 | 234, 248 | 44 | 43, 48 | 40, 45 |
| `1\|2\|34` | vynechat | 237 | 234, 245 | 234, 254 | 43 | 42, 48 | 38, 44 |
| `1\|23\|4` | před | 241 | 239, 260 | 240, 252 | 46 | 45, 53 | 42, 48 |
| `1\|23\|4` | za | 236 | 231, 248 | 237, 248 | 44 | 43, 46 | 38, 48 |
| `1\|23\|4` | vynechat | 237 | 236, 247 | 236, 247 | 43 | 44, 47 | 39, 49 |
| `12\|3\|4` | před | 241 | 238, 253 | 240, 257 | 46 | 43, 51 | 40, 46 |
| `12\|3\|4` | za | 236 | 236, 249 | 237, 247 | 44 | 43, 49 | 39, 47 |
| `12\|3\|4` | vynechat | 237 | 240, 249 | 237, 251 | 43 | 44, 51 | 40, 47 |

- Nejlepší program je všude týž: kus před značkou z prstence 3 + kus za značkou z prstence 1. Napíše 419 slov a na jednom nastavení řádku jich drží 236 až 241; na kole s přeházenými položkami stejně.
- Pět slov řádku při jednom nastavení (ř. 5) není nad nulou: nejlepší řádek přeházeného kola má 6 až 8 slov.
- Programy, které řežou prstenec 4 (tvar z ř. 5), drží 129 až 136 slov; přeházené kolo 126 až 145.

## Co to neříká

- Zkoušel se tuhý tvar: slovo jsou vždy dva kusy ze dvou pevných prstenců a nastavení dvou disků platí celý řádek. Nejlepší program napíše 37 % slov, takže pravidlo písaře to není ani jako nutná podmínka.
- Neříká nic o nastavení, které se mění podle napsaného slova (autoklíč) nebo podle šifrovaného písmene, ani o slovech z jednoho nebo tří kusů, ani o čtyřech discích.
- Ř. 5 zůstává ukázka jednoho místa: při tomhle tvaru ji přeházené kolo napodobí.

## Soubory

- `hold_four_pages_run.txt`: celý výpis, u každého rozložení a pravidla osm nejlepších programů s vlastními nulami a nejlepší program čtený řádek po řádku (u každého slova, co leží pod oběma řezy, a znak řady na tomtéž paprsku).
