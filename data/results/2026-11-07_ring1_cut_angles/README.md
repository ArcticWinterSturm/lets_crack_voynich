# 2026-11-07 ring1_cut_angles

```toml
jmeno = "ring1_cut_angles"
datum = 2026-11-07
co = "Krok 1 loupání posledního kroku (plán šesti kroků vlákna kola; RemoteFox 7. 11.: „matchujeme ciphertext na mista kola a hledame v tom pattern, posledni krok algoritmu“). Prstenec 1 stojí proti řadě, takže každý kus prstence 1 v obálce slova říká bez nastavení, u kterého nakresleného úhlu se položka řízla. Měřila Fable mimo repo (`cut_angles.py`), tady převedeno na `box.sources.wheel` a `box.wheel.envelope` a doplněna kontrola bez textu, kterou Fable pouštěla zvlášť. RemoteFox 7. 11. k výsledku (přes Fable): „to upřímně taky zapiš, že se krokovalo po znacích. dává mi to větší smysl.“"
otazka = "Leží řezy prstence 1, které text používá, na středech znaků řady, na jejich okrajích, na mřížce stupňů, nebo nikde? A je to vlastnost textu, nebo nákresu?"
mira = "Hranice řezu = levý okraj kusu, který nezačíná položku, a pravý okraj kusu, který ji nekončí; přes všechny rozklady všech variant slova (obálka f66r a f58r, mód kola), váha slova 1 rozdělená rovnoměrně mezi rozklady a v rozkladu mezi všechna místa kusu (všechny prstence); zvlášť jen kusy s jedním místem na kole. Podíl hmoty do 0,5° a 1° od středu a od okraje znaku řady, průměrná vzdálenost od středu, odchylka od středu po osminách kliku, úhel modulo 1° a modulo klik od nuly řady."
nula = "řada pootočená proti prstenci 1 o náhodný úhel, 200 losů (seed 7), stejné hranice, stejný kód; počet losů ≥ skutečné hodnoty."
kontrola = "táž míra bez textu, váha 1: všech 113 hranic mezi sousedními glyfy prstence 1 (`box.sources.wheel.glyphs`) a všech 106 různých úhlů, u kterých obálka prstenec 1 vůbec umí říznout (`box.wheel.envelope.index`). Text něco říká jen nad tím. Test: 106 úhlů řezů obálky je podmnožina 113 hranic glyfů."
skript = "scripts/analysis/kolo/ring1_cut_angles.py"
commit = "e122d4f4"
verdikt = "platí"
vysledek = "Řezy prstence 1, které text používá, leží do 0,5° od okraje znaku řady (f66r / f58r 0,516 / 0,488 proti pootočené řadě 0,361 / 0,362, 1 los ze 200), na středech nic, mřížka stupňů žádná. Totéž ale dá nákres bez textu: hranice glyfů prstence 1 0,469 (3 ze 200), úhly řezů obálky 0,481 (0 ze 200). Prstence 1 a 2 jsou nakreslené v registru, hranice glyfů prstence 1 leží na okrajích znaků řady; krokovalo se po znacích řady a jejich hranicích, ne po stupních."
fakta = ["I293"]
soubory = ["ring1_cut_angles_run.txt"]
data_v_gitu = true
```

**Výsledek.** Je to vlastnost nákresu, ne textu. Prstence 1 a 2 jsou nakreslené v registru: hranice glyfů prstence 1 leží na okrajích znaků řady. Řezy, které text používá, jsou tytéž hranice, a nad nákres nic nepřidají. Proto se krokovalo po znacích řady a jejich hranicích, ne po stupních (RemoteFox 7. 11.: „to upřímně taky zapiš, že se krokovalo po znacích. dává mi to větší smysl.“):
- na nákresu není stupnice ani dílky;
- čtvrtiny nejsou stejné: začínají na 308,55°, 46,25°, 135,2° a 219,85°, takže mají 97,7°, 88,95°, 84,65° a 88,7°;
- v úhlech řezů není mřížka stupňů;
- řezy prstence 1 leží na hranicích znaků řady stejně jako hranice glyfů.

Pravidla vnější vrstvy se proto hledají v krocích po znacích.

**Nákres bez textu** (váha 1 na hranici; skutečnost, průměr nuly ± sd, losů ≥ skutečnosti):

| hranice | počet | do 0,5° od okraje | do 1° od okraje | do 0,5° od středu | do 1° od středu |
|---|---|---|---|---|---|
| glyfy prstence 1 | 113 | 0,469; 0,363 ± 0,042; 3 | 0,735; 0,678; 21 | 0,195; 0,19; 97 | 0,407; 0,376; 36 |
| řezy obálky na prstenci 1 | 106 | 0,481; 0,364 ± 0,043; 0 | 0,736; 0,678; 21 | 0,179; 0,191; 138 | 0,368; 0,377; 137 |

**Text** (obálka, mód kola):

| stránka, kusy | hmota řezů | do 0,5° od okraje | do 1° od okraje | do 0,5° od středu | do 1° od středu | vzdálenost od středu |
|---|---|---|---|---|---|---|
| f66r, všechny rozklady | 612,3 | 0,516; 0,361 ± 0,058; 1 | 0,759; 0,677; 13 | 0,204; 0,191; 74 | 0,428; 0,376; 26 | 1,279°; 1,398; 173 |
| f66r, kusy s jedním místem | 79,2 | 0,734; 0,337 ± 0,206; 7 | 0,885; 0,65; 18 | 0,135; 0,2; 89 | 0,475; 0,383; 75 | 1,283°; 1,397; 108 |
| f58r, všechny rozklady | 787,9 | 0,488; 0,362 ± 0,052; 1 | 0,729; 0,677; 31 | 0,198; 0,191; 84 | 0,423; 0,375; 17 | 1,288°; 1,399; 181 |
| f58r, kusy s jedním místem | 91,9 | 0,681; 0,347 ± 0,149; 7 | 0,803; 0,66; 38 | 0,139; 0,192; 122 | 0,375; 0,37; 92 | 1,378°; 1,415; 99 |

Text je u okraje o 0,02 až 0,05 výš než hranice glyfů (0,516 / 0,488 proti 0,469), ale sedí na téže množině úhlů: řezy obálky jsou podmnožina hranic glyfů a samy dají 0,481. Na středech nic: v textu ani v nákresu nula nepřekoná. Úhel modulo 1° má v textu tvar nákresu: f66r 0,14 / 0,155 v desetinách 0,0–0,2, hranice glyfů 0,142 / 0,115, jinak 0,06–0,12. Kusy s jedním místem mají málo úhlů, proto jsou hrbolaté (f66r 0,416 v 0,1–0,2). Mřížka stupňů nad nákresem tam není.

**Proti výpisu Fable.** Bez textu čísla sedí přesně. S textem se liší ve třetím desetinném místě: f66r 0,516 proti 0,517, f58r 0,488 proti 0,489, hmota 612,3 proti 610,4 a 787,9 proti 784,3. Nula a počet losů vychází stejně. Rozklady jsou tytéž, na f66r dnes nevyjde jinak ani jedno slovo. Rozdíl dělají váhy. Fable brala místa kusů z `envelope_locations.tsv` z 1. 11., od té doby se změnilo čtení prstence 4: `dar` je `d` + `as` (2. 11.) a `171'` je vlastní znak (5. 11.). Kusy `a`, `dar`, `e`, `dy` a dalších 59 tak mají jiný počet míst, a tím jinou váhu. Úhly řezů na prstenci 1 se nezměnily. T139 (`ch`, `sh` znaky kola od 7. 11.) rozdíl nedělá, protože mód kola obálky je čte jako znaky od 1. 11.

**Meze:**
- Nula pootočí jen řadu. Prstenec 1 a text drží, jak jsou.
- Mřížka stupňů je čtená z histogramu bez nuly. Srovnává se jen s nákresem.
- Bod niti ve znaku (začátek, střed, konec) se z řezů vyčíst nedá. Na tomhle nákresu je „u okraje znaku řady“ totéž co „na hranici glyfu prstence 1“.
- Že na nákresu není stupnice ani dílky, je pozorování ze skenu, ne měření.
- Jen prstenec 1 (stojí proti řadě). Prstence 3 a 4 se bez nastavení měřit nedají.
- Mód kola obálky, jeho čtení f58r, f66r textové řádky z papíru.

**Soubory:**
- `ring1_cut_angles_run.txt`: předpověď, nákres bez textu (hranice glyfů, řezy obálky), f66r a f58r (všechny rozklady, kusy s jedním místem), histogramy odchylky od středu, úhlu modulo 1° a modulo klik.
