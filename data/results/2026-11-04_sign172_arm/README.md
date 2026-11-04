# 2026-11-04 sign172_arm

```toml
jmeno = "sign172_arm"
datum = 2026-11-04
co = "Kam míří dlouhé rameno znaku 172 v řadě sedmnácti (čtyři čtvrtiny), změřené z inkoustu skenu: vrchol znaku, hrot ramene, čára protažená do prstence 1."
otazka = "Je 172 šipka (RemoteFox 4. 11.: „172 není vidlička. moje teorie je že to je šipka“), a kam ukazuje?"
mira = "Inkoust znaku v polárním okně skenu kolem jeho oblouku na prstenci 2; vrchol = nejvnitřnější bod inkoustu, hrot = průměr bodů nejdál od vrcholu po směru hodin; čára vrchol → hrot protažená na střed pásu prstence 1; úhel, sklon proti středu znaku po směru hodin, položky prstence 1 tam. Rozptyl přes 3 prahy inkoustu × 3 definice hrotu."
nula = "žádná; prstenec 1 kryje 71,5 % kruhu, takže nějakou položku čára trefí vždycky: položka není nález, jen sklon"
kontrola = "žádná (pomůcka oka, ne měření s plantem)"
skript = "scripts/analysis/kolo/sign172_arm.py"
commit = "38b18ceb"
verdikt = "pozorování: rameno skloněné po směru hodin o 10 až 15° ve čtvrtinách 2 až 4; čtvrtina 1 bledá"
vysledek = "Čtvrtina 2 (131°): sklon 9,7° (7,8 až 18,1), prstenec 1 na 141° (`dkals`, rozptyl do `oty`); čtvrtina 3 (217°): 14,7° (6,7 až 18,1), 232° (`qokar`); čtvrtina 4 (299°): 14,1° (6,4 až 22,5), 313° (`saly`), inkoust jen ve 3 z 9 nastavení; čtvrtina 1 (42°): 24,1° s rozptylem 7 až 40°, nepoužitelné. Šipka by říkala „dál po řadě“ (o dvě až tři místa, k `d` další kopie), ne „tuhle položku“."
fakta = []
soubory = ["sign172_arm_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 4. 11. 2026)"
```

**Co se dělalo.** RemoteFox čte 172 jako šipku a ve čtvrtině 2 vidí opravený tah: zobáček měl mířit na `oty` (prstenec 1, 144 až 148°) a někdo ho dalším tahem stočil na `dkals` (133 až 142°). Rameno 172 je ve čtvrtinách 2 a 3 tmavé a silné, v 1 a 4 slabé (výřez v analýze kola, oddíl o 171 a 172).

**Výsledek:** Ve třech čitelných čtvrtinách je dlouhé rameno skloněné stejně, o 10 až 15° po směru hodin; to je dvě až tři místa řady dopředu, k `d` další kopie řady (172 → `o` → `l` → `d`, 10 až 20°). Kam v prstenci 1 čára dopadne (`dkals`, `qokar`, `saly`), je dané jen tím sklonem a hustotou prstence 1, nic víc z toho neplyne. Ve čtvrtině 2 vychází sklon jako jinde; opravu tah nerozliší.

**Meze:** jeden sken, znak velký pár desítek bodů; vrchol a hrot jsou hrubá definice; čtvrtina 1 bledá, čtvrtina 4 našla inkoust jen při nejvyšším prahu. Bez nuly a bez plantu, pozorování. Úvaha z rozhovoru („172 míří na čtyři výrazná místa nad `d`“) je vzatá zpět: prstenec 1 kryje 71,5 % kruhu a `d` řady leží čtvrtinu od sebe, takže se to vyrobí samo.

**Soubory:** `sign172_arm_run.txt`, skript `scripts/analysis/kolo/sign172_arm.py`.
