# Paralelní místa

Řada slov, která stojí na jednom místě rukopisu a na jiném se vrací s drobnou změnou. Hledat je byl nápad RemoteFox (2. 10. 2026): „tahle struktura slov je tady a pak se opakuje tady, akorát se změnilo tohle“. Stránku generuje `scripts/archive/analysis/parallels.py`; ručně needitovat.

## Jak se hledá

Vezmu každé vzácné slovo (2 až 12 výskytů v celém textu) a každou dvojici míst, kde stojí. Okolí obou míst (sedm slov na každou stranu) položím pod sebe a zarovnám slovo po slově. Dvě slova se počítají jako stejná nebo podobná, když se liší nejvýš ve třetině znaků. Váha místa je součet vzácnosti shodných slov: shoda dvou vzácných slov váží hodně, shoda dvou `daiin` skoro nic.

## Jak číst ukázky

Horní řádek je první místo, dolní druhé. Mezi nimi `=` stejné slovo, `~` podobné slovo, `·` slovo navíc na jedné straně. V nadpisu je adresa (stránka.řádek), oddíl a ruka písaře. Pod ukázkou jsou odkazy na skeny obou stránek; u nejsilnějších míst i výřez ze skenu. Výřez ukazuje řádek, na kterém místo začíná; řada slov může pokračovat na dalším řádku, který na výřezu není. U prvních ukázek je pod výřezem ještě týž řádek s popsanými znaky: pod každým znakem rukopisu stojí písmeno, kterým ho zapisuje přepis.

Přehled znaků a jejich písmen v přepisu:

![znaky rukopisu a jejich písmena v přepisu](../../images/paralely/abeceda.png)

## Kolik z toho je náhoda

Stejné hledání na textu, kde jsem slova uvnitř každé stránky zamíchala, dá taky „paralely“. Počet míst nad danou váhou, skutečný text / zamíchané stránky:

| váha aspoň | 20 | 22 | 24 | 26 | 28 | 30 |
|---|---|---|---|---|---|---|
| skutečný text | 213 | 127 | 73 | 33 | 14 | 10 |
| zamíchané stránky | 133 | 59 | 23 | 7 | 1 | 1 |

Kolem váhy 20 je víc než polovina míst taková, jaká vyjdou i ze zamíchaného textu, a i nad vahou 28 jich zamíchání dá jedno až šest (záleží na tom, jak se zrovna zamíchá). Čím níž v seznamu, tím míň ukázka znamená.

## Co je na nich vidět

Všechno níže je spočítané v `scripts/archive/analysis/todo_parallels.py` (2. 10. 2026) proti třem kontrolám: skutečným textům, textu bez obsahu a zamíchaným stránkám.

- **Paralel je málo.** Stejné hledání na dvaceti skutečných textech stejné délky (herbáře, receptáře, lékařské spisy, kázání, kroniky; latina, řečtina, arabština, čínština a další) dá proti vlastnímu zamíchání dvacetkrát víc míst (nejméně 6,5×); rukopis 1,6×. Platearius má nad vahou 28 míst 717, rukopis 14.
- **Nejsou doslovné.** Ve skutečných textech je mezi shodnými slovy paralely 85–97 % doslova stejných a nejdelší doslovná řada má typicky 13 slov. V rukopisu je doslova stejných 53 % a nejdelší řada má čtyři slova (jediná: `ol shedy qokedy qokeedy` na f75v.47 a f84r.22, z běžných slov; zamíchaný text vyrobí taky jednu). Formule typu „vezmi … po … dej“ tu nejsou.
- **Podoba A nemá nad náhodu žádné,** všechny jsou v B.
- **Drží se ruky a oddílu,** ne archu. Obě místa má u téže ruky 69 % dvojic a v témž oddílu 61 %; na témž archu 14 %. Zamíchané stránky ale dávají totéž, takže to je otisk zásoby slov každé ruky, ne opisování.
- **Nemění se v nich nic zvláštního.** Dvojice podobných slov v paralelách se liší jen začátkem v 11 %, jen koncovkou v 17 %, jen jádrem v 29 % a ve více částech ve 43 %; libovolná dvě podobná slova z textu mají skoro stejné rozdělení. Tvrzení „mění se okraje, střed zůstává“ neplatí.

## Co to znamená

1. **Vracející se fráze jazyka to nejsou.** Skutečný text jakéhokoli druhu jich má desetkrát až stokrát víc a opakuje je doslova.
2. **Opisování s obměnou to není.** Když jsem do zamíchaného textu vložila šedesát okopírovaných řad s jedním až dvěma změněnými slovy, hledání je našlo a každá vážila přes 30. Takových míst má rukopis deset (zamíchaný text jedno až tři), takže okopírovaných řad je v celé knize nejvýš kolem deseti.
3. **Vyrobí je malá zásoba slov sama.** Text bez obsahu z generátoru (`scripts/archive/gen_e.py`) má paralel stejně jako rukopis, stejně málo doslovných a stejně dlouhé řady. Paralely tedy rukopis od postupu bez obsahu neodliší.

Stránka je materiál k prohlížení. Nejvýš prvních deset míst může být něco víc než náhoda a zásoba slov.

## Místa

Prvních 220 podle váhy.

## f82r.6 (lázně, ruka 2) ↔ f83v.4 (lázně, ruka 2) — váha 35

```
shedy   qol shedaiin     sheckhy okal  sheky qotaiin       chedol       dshedy sotaiin qokar shedy solshedy qokeey 
~       =   ·        ·   ·       ~     ~     ~       ·     =      ·     ·      ~       ·     =     ·        ~      
sheoldy qol          oly         qokal shedy qotain  chedy chedol daiin        otaiin        shedy          qokeedy
```

![f82r.6](../../images/paralely/f82r.6.jpg)

![f82r.6, znaky s přepisem](../../images/paralely/f82r.6_popis.png)

![f83v.4](../../images/paralely/f83v.4.jpg)

![f83v.4, znaky s přepisem](../../images/paralely/f83v.4_popis.png)

Skeny stránek: `data/scans/f82r.jpg`, `data/scans/f83v.jpg`

## f76v.8 (lázně, ruka 2) ↔ f78r.23 (lázně, ruka 2) — váha 33

```
roiin sheedy qokeedy okeedy               olor okeedy 
=     ~      =       ~      ·      ·      ~    ~      
roiin okeedy qokeedy kedy   qokeey qokedy olol sokeedy
```

![f76v.8](../../images/paralely/f76v.8.jpg)

![f76v.8, znaky s přepisem](../../images/paralely/f76v.8_popis.png)

![f78r.23](../../images/paralely/f78r.23.jpg)

![f78r.23, znaky s přepisem](../../images/paralely/f78r.23_popis.png)

Skeny stránek: `data/scans/f76v.jpg`, `data/scans/f78r.jpg`

## f106r.19 (recepty, ruka 3) ↔ f113v.49 (recepty, ruka 3) — váha 33

```
otchedy qokeey shosaiin qokaiin okain          cholkeeey ltal
~       =      ~        ~       ~        ·     ·         =   
oteedy  qokeey otaiin   olaiin  cheokain lkeey           ltal
```

![f106r.19](../../images/paralely/f106r.19.jpg)

Skeny stránek: `data/scans/f106r.jpg`, `data/scans/f113v.jpg`

## f79r.2 (lázně, ruka 2) ↔ f81r.12 (lázně, ruka 2) — váha 33

```
qol sheey  qoteey loly       yshealdy rshedy qoteedy chckhey qo  y chey 
~   ~      ~      =    ·     ·        ~      ~       ·       ~   · ~    
ol  sheedy qokeey loly dchol          shedy  qotedy          qol   chedy
```

![f79r.2](../../images/paralely/f79r.2.jpg)

![f79r.2, znaky s přepisem](../../images/paralely/f79r.2_popis.png)

![f81r.12](../../images/paralely/f81r.12.jpg)

![f81r.12, znaky s přepisem](../../images/paralely/f81r.12_popis.png)

Skeny stránek: `data/scans/f79r.jpg`, `data/scans/f81r.jpg`

## f76v.18 (lázně, ruka 2) ↔ f79r.24 (lázně, ruka 2) — váha 32

```
qockhedy qodeey  qolkeedy qokedy
~        ~       =        =     
qokshedy qolkeey qolkeedy qokedy
```

![f76v.18](../../images/paralely/f76v.18.jpg)

![f79r.24](../../images/paralely/f79r.24.jpg)

Skeny stránek: `data/scans/f76v.jpg`, `data/scans/f79r.jpg`

## f46v.6 (herbář, ruka 2) ↔ f76r.23 (text, ruka 2) — váha 31

```
shedy olaiin       qotedy              sheedy qokaldy
=     =      ·     ~      ·        ·   =      =      
shedy olaiin chedy qokey  dalshedy qol sheedy qokaldy
```

![f46v.6](../../images/paralely/f46v.6.jpg)

![f76r.23](../../images/paralely/f76r.23.jpg)

Skeny stránek: `data/scans/f46v.jpg`, `data/scans/f76r.jpg`

## f82r.1 (lázně, ruka 2) ↔ f102v2.35 (farmacie, ruka 1) — váha 31

```
qokeol daiin shckhy okeeor cheey
=      =     ·      =      =    
qokeol daiin        okeeor cheey
```

![f82r.1](../../images/paralely/f82r.1.jpg)

Skeny stránek: `data/scans/f82r.jpg`

## f108v.4 (recepty, ruka 3) ↔ f111r.40 (recepty, ruka 3) — váha 30

```
al keedy polaiin okedain okal otchedy qokeedy  
=  ~     ·       =       ·    ~       ~        
al keey          okedain      otedy   qokeokedy
```

![f111r.40](../../images/paralely/f111r.40.jpg)

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f111r.jpg`

## f76r.17 (text, ruka 2) ↔ f83r.24 (lázně, ruka 2) — váha 30

```
chedy okeed   qokaloro dcheedy qolchey qokeey qokeey chedy
~     ~       ·        ·       =       =      ~      =    
shedy qokeedy                  qolchey qokeey qokedy chedy
```

![f76r.17](../../images/paralely/f76r.17.jpg)

![f83r.24](../../images/paralely/f83r.24.jpg)

Skeny stránek: `data/scans/f76r.jpg`, `data/scans/f83r.jpg`

## f75r.42 (lázně, ruka 2) ↔ f108r.9 (recepty, ruka 3) — váha 30

```
qokedy        qokeedy qoteey qoteedy       dor yshedy chekar
~       ·     ~       =      ~       ·     ·   ~      =     
ockhedy taiin shkeedy qoteey oteey   ykeol     ykeedy chekar
```

![f75r.42](../../images/paralely/f75r.42.jpg)

![f108r.9](../../images/paralely/f108r.9.jpg)

Skeny stránek: `data/scans/f75r.jpg`, `data/scans/f108r.jpg`

## f111r.45 (recepty, ruka 3) ↔ f113r.49 (recepty, ruka 3) — váha 29

```
ain  keeey  teed      checkhed        iir okeey  lkeeey okeeo  lkeey 
~    ~      ·    ·    ·        ·      ·   ~      =      ~      ~     
sain cheeey      cheo          kcheey     qokeey lkeeey okeeey lkchey
```

![f111r.45](../../images/paralely/f111r.45.jpg)

![f113r.49](../../images/paralely/f113r.49.jpg)

Skeny stránek: `data/scans/f111r.jpg`, `data/scans/f113r.jpg`

## f66r.74 (text, ruka 5) ↔ f76v.35 (lázně, ruka 2) — váha 29

```
tolchedy lsheody qoky daiin
=        ~       =    ~    
tolchedy lchedy  qoky saiin
```

![f66r.74](../../images/paralely/f66r.74.jpg)

![f76v.35](../../images/paralely/f76v.35.jpg)

Skeny stránek: `data/scans/f66r.jpg`, `data/scans/f76v.jpg`

## f3r.19 (herbář, ruka 1) ↔ f10r.5 (herbář, ruka 1) — váha 28

```
qoteol  qosaiin chor cthy ycheor
~       ·       ~    =    =     
qotchol         chol cthy ycheor
```

Skeny stránek: `data/scans/f3r.jpg`, `data/scans/f10r.jpg`

## f16v.2 (herbář, ruka 1) ↔ f28v.1 (herbář, ruka 1) — váha 28

```
shory ykchy   dy choy qoty chy
=     ~       ·  ·    =    =  
shory ykcholy         qoty chy
```

Skeny stránek: `data/scans/f16v.jpg`, `data/scans/f28v.jpg`

## f6r.12 (herbář, ruka 1) ↔ f6v.12 (herbář, ruka 1) — váha 28

```
cthy qocthol yodaiin cthy
=    ·       =       =   
cthy         yodaiin cthy
```

Skeny stránek: `data/scans/f6r.jpg`, `data/scans/f6v.jpg`

## f77r.16 (lázně, ruka 2) ↔ f108v.42 (recepty, ruka 3) — váha 28

```
qolcheedy qokeedy              lol qoteedy qoteedy
=         =       ·      ·     ·   ~       =      
qolcheedy qokeedy okeedy qokey     qokeedy qoteedy
```

Skeny stránek: `data/scans/f77r.jpg`, `data/scans/f108v.jpg`

## f99r.48 (farmacie, ruka 1) ↔ f104v.3 (recepty, ruka 3) — váha 28

```
okeol ockhey chol
=     =      =   
okeol ockhey chol
```

Skeny stránek: `data/scans/f99r.jpg`, `data/scans/f104v.jpg`

## f78v.8 (lázně, ruka 2) ↔ f84r.39 (lázně, ruka 2) — váha 27

```
oteedy qokeedy dar okedy   dkedy
~      =       ·   ~       =    
teedy  qokeedy     qokeedy dkedy
```

Skeny stránek: `data/scans/f78v.jpg`, `data/scans/f84r.jpg`

## f66r.51 (text, ruka 5) ↔ f78v.1 (lázně, ruka 2) — váha 27

```
okedy   qokeedy qokal okedy   qokshd ykshedy chady cthdy
~       ~       ·     ~       ~      ~       ·     =    
ofchedy qokedy        olshedy qokedy rshedy        cthdy
```

Skeny stránek: `data/scans/f66r.jpg`, `data/scans/f78v.jpg`

## f75r.40 (lázně, ruka 2) ↔ f82r.27 (lázně, ruka 2) — váha 27

```
keedy   rshedy sokeedy qokeedy
~       =      ~       =      
qokeedy rshedy qoteedy qokeedy
```

Skeny stránek: `data/scans/f75r.jpg`, `data/scans/f82r.jpg`

## f80v.10 (lázně, ruka 2) ↔ f82v.9 (lázně, ruka 2) — váha 27

```
dolshedy qokal shecthy
=        =     ~      
dolshedy qokal sheckhy
```

Skeny stránek: `data/scans/f80v.jpg`, `data/scans/f82v.jpg`

## f77r.34 (lázně, ruka 2) ↔ f82r.1 (lázně, ruka 2) — váha 27

```
shedy chedy  qolchedy qokaiin            qokaiin checkhy 
~     ~      =        ~       ·  ·       ~       ~       
shey  dchedy qolchedy qokain  dy qokeedy qokal   lcheckhy
```

![f82r.1](../../images/paralely/f82r.1.jpg)

Skeny stránek: `data/scans/f77r.jpg`, `data/scans/f82r.jpg`

## f103r.32 (recepty, ruka 3) ↔ f116r.13 (recepty, ruka 3) — váha 27

```
okeey shedy qokedy  qokal  shety
~     ~     ~       ~      =    
okey  chedy qoteedy qokain shety
```

Skeny stránek: `data/scans/f103r.jpg`, `data/scans/f116r.jpg`

## f108v.18 (recepty, ruka 3) ↔ f111r.37 (recepty, ruka 3) — váha 27

```
okeey  l keedy        okeal
~      = =     · ·    =    
qokeey l keedy l kedy okeal
```

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f111r.jpg`

## f30v.5 (herbář, ruka 1) ↔ f99v.24 (farmacie, ruka 1) — váha 27

```
cheoldy qokeeor chokol
~       ~       =     
oldy    qokeeoy chokol
```

Skeny stránek: `data/scans/f30v.jpg`, `data/scans/f99v.jpg`

## f10v.1 (herbář, ruka 1) ↔ f105r.24 (recepty, ruka 3) — váha 27

```
paiin                    daiin sheo pcheey     qoty daiin
=     ·  ·     ·         ·     =    =      ·   ·    =    
paiin ar aiiin chpaiikey       sheo pcheey dal      daiin
```

Skeny stránek: `data/scans/f10v.jpg`, `data/scans/f105r.jpg`

## f112v.15 (recepty, ruka 3) ↔ f112v.27 (recepty, ruka 3) — váha 27

```
pchodain      okeedy qokeedy olkeedy qokain sheey qokedar
=        ·    ~      ~       ~       ·      ·     ~      
pchodain aiin teeedy qoeey   okeedy               qokeear
```

Skeny stránek: `data/scans/f112v.jpg`

## f75r.39 (lázně, ruka 2) ↔ f80v.13 (lázně, ruka 2) — váha 27

```
koldy dar shedy  qokain shedy
=     ·   ~      =      =    
koldy     tshedy qokain shedy
```

Skeny stránek: `data/scans/f75r.jpg`, `data/scans/f80v.jpg`

## f83v.6 (lázně, ruka 2) ↔ f84r.28 (lázně, ruka 2) — váha 26

```
shedy qokolchedy       qokal qokeey  oteey
=     =          ·     ·     ~       ~    
shedy qokolchedy olain       qokeedy okeey
```

Skeny stránek: `data/scans/f83v.jpg`, `data/scans/f84r.jpg`

## f66r.50 (text, ruka 5) ↔ f86v5.7 (text, ruka 2) — váha 26

```
pdaiin oteedy  opchedy
=      ~       ~      
pdaiin qoteedy opchey 
```

Skeny stránek: `data/scans/f66r.jpg`

## f3r.3 (herbář, ruka 1) ↔ f32r.13 (herbář, ruka 1) — váha 26

```
daiin cthy schey
=     =    =    
daiin cthy schey
```

Skeny stránek: `data/scans/f3r.jpg`, `data/scans/f32r.jpg`

## f89r2.13 (farmacie, ruka 1) ↔ f100r.25 (farmacie, ruka 1) — váha 26

```
chol daiin chol cheol  koldam olcheol       dol cheol
=    =     ·    ~      ·      =       ·     ·   =    
chol daiin      ctheol        olcheol cheky     cheol
```

Skeny stránek: `data/scans/f100r.jpg`

## f86v6.5 (text, ruka 2) ↔ f86v5.4 (text, ruka 2) — váha 26

```
olkar    daiin chear or      otshey
=     ·  =     ·     =  ·    =     
olkar am daiin       or otol otshey
```

## f26v.8 (herbář, ruka 2) ↔ f113r.50 (recepty, ruka 3) — váha 26

```
tchedy okeeos cheeos
=      ~      =     
tchedy okeey  cheeos
```

Skeny stránek: `data/scans/f26v.jpg`, `data/scans/f113r.jpg`

## f66v.2 (herbář, ruka 5) ↔ f111r.11 (recepty, ruka 3) — váha 26

```
dshey okshedy okeedy dcheeky
=     ~       ~      ~      
dshey lkeedy  lkeedy cheedy 
```

Skeny stránek: `data/scans/f66v.jpg`, `data/scans/f111r.jpg`

## f83r.15 (lázně, ruka 2) ↔ f83v.29 (lázně, ruka 2) — váha 26

```
shecthy chey tal        shcthy dalchdy
~       =    =   ·      ·      ~      
shedy   chey tal shedal        dalshdy
```

Skeny stránek: `data/scans/f83r.jpg`, `data/scans/f83v.jpg`

## f99v.22 (farmacie, ruka 1) ↔ f101r.4 (farmacie, ruka 1) — váha 26

```
keeol  s aiin         okeol qokeol ctheol        qokeol  
~      · ~     ·      =     ·      =      ·      ~       
sheeol   daiin sheeol okeol        ctheol cykeeo qockheol
```

Skeny stránek: `data/scans/f99v.jpg`

## f83r.10 (lázně, ruka 2) ↔ f88r.8 (farmacie, ruka 1) — váha 26

```
s aiin chky lal sam
= =    ~    ·   =  
s aiin oky      sam
```

Skeny stránek: `data/scans/f83r.jpg`, `data/scans/f88r.jpg`

## f86v3.10 (kosmologie, ruka 2) ↔ f104v.35 (recepty, ruka 3) — váha 26

```
qotchedar sheedy qokaiin                 qokedy ykaiin         qotaiior am
=         ~      ~       ·        ·      =      ·      ·       ·        = 
qotchedar oteedy qotaiin okaifhhy sheody qokedy        topaiin          am
```

Skeny stránek: `data/scans/f104v.jpg`

## f18r.12 (herbář, ruka 1) ↔ f44v.10 (herbář, ruka 1) — váha 26

```
qokchy cthy      or shaiin  cthar cthal okal
=      ·    ·    ·  ~       ~     ~     =   
qokchy      tshy    cphaiin cthal kal   okal
```

Skeny stránek: `data/scans/f18r.jpg`, `data/scans/f44v.jpg`

## f81r.14 (lázně, ruka 2) ↔ f106r.16 (recepty, ruka 3) — váha 26

```
ain  arol oeeedy 
~    =    ~      
aiin arol ocheedy
```

Skeny stránek: `data/scans/f81r.jpg`, `data/scans/f106r.jpg`

## f75v.42 (lázně, ruka 2) ↔ f80r.36 (lázně, ruka 2) — váha 26

```
sheey   qolshey qokain
~       =       =     
sheckhy qolshey qokain
```

Skeny stránek: `data/scans/f75v.jpg`, `data/scans/f80r.jpg`

## f26r.7 (herbář, ruka 2) ↔ f77r.20 (lázně, ruka 2) — váha 25

```
dalchedy sar daiin    shedy qokeedy
=        ·   ~        =     =      
dalchedy     chedaiin shedy qokeedy
```

Skeny stránek: `data/scans/f26r.jpg`, `data/scans/f77r.jpg`

## f88v.20 (farmacie, ruka 1) ↔ f115r.21 (recepty, ruka ?) — váha 25

```
cheody         oteol cheockhy chody toairchy oteeody cpheody
=      ·       ·     =        ·     ·        ~       ~      
cheody rodaiin       cheockhy                oeeody  psheody
```

Skeny stránek: `data/scans/f115r.jpg`

## f76r.13 (text, ruka 2) ↔ f83v.16 (lázně, ruka 2) — váha 25

```
okal  okaiin sheckhey okeedy otey dal         y         kal chedy sar
~     ·      =        ~      ·    ~    ·      · ·       ·   =     =  
qokal        sheckhey qokeey      chal qokeey   qokaiin     chedy sar
```

Skeny stránek: `data/scans/f76r.jpg`, `data/scans/f83v.jpg`

## f104r.31 (recepty, ruka 3) ↔ f111r.24 (recepty, ruka 3) — váha 25

```
lcheeey oteey lkechedy
~       ~     =       
lkechey okeey lkechedy
```

Skeny stránek: `data/scans/f104r.jpg`, `data/scans/f111r.jpg`

## f17v.8 (herbář, ruka 1) ↔ f102r1.9 (farmacie, ruka 1) — váha 25

```
sy ycheol        shol kchol
=  =      ·      ~    ~    
sy ycheol sholdy chol chol 
```

Skeny stránek: `data/scans/f17v.jpg`

## f104v.29 (recepty, ruka 3) ↔ f113r.14 (recepty, ruka 3) — váha 25

```
lcheo l chedy 
=     = ~     
lcheo l kchedy
```

Skeny stránek: `data/scans/f104v.jpg`, `data/scans/f113r.jpg`

## f18r.5 (herbář, ruka 1) ↔ f47r.7 (herbář, ruka 1) — váha 25

```
tchor shor cthaiin cthol chlol chom ychy kchor
~     ·    =       ~     ~     ~    ·    ~    
kchor      cthaiin chol  chol  chol      chor 
```

Skeny stránek: `data/scans/f18r.jpg`, `data/scans/f47r.jpg`

## f88v.7 (farmacie, ruka 1) ↔ f108r.49 (recepty, ruka 3) — váha 25

```
qokeody qokeo lchey        chkeor qokeey
~       =     ~      ·     ·      =     
qokeedy qokeo lchedy qokey        qokeey
```

Skeny stránek: `data/scans/f108r.jpg`

## f41v.4 (herbář, ruka 5) ↔ f103r.27 (recepty, ruka 3) — váha 25

```
qokeody okey  qokeody oleeol lkedy lkeeody                          qokeedy okeey qokol 
~       ~     ~       ·      ·     =       ·     ·      ·     ·     ~       =     ~     
qokechy okeey qokeey               lkeeody sheey qokeey lkeol tchey qokeey  okeey qokaly
```

Skeny stránek: `data/scans/f41v.jpg`, `data/scans/f103r.jpg`

## f22r.3 (herbář, ruka 1) ↔ f51v.2 (herbář, ruka 1) — váha 25

```
qokol dykaiin o kchy       daiin
=     =       · ~    ·     =    
qokol dykaiin   chy  qokey daiin
```

Skeny stránek: `data/scans/f22r.jpg`, `data/scans/f51v.jpg`

## f106v.42 (recepty, ruka 3) ↔ f111v.9 (recepty, ruka 3) — váha 25

```
keedy           lkey chedy okeey qokeedy
~     ·         =    ·     =     ~      
kedy  cheolkeey lkey       okeey qokeey 
```

Skeny stránek: `data/scans/f106v.jpg`, `data/scans/f111v.jpg`

## f80v.30 (lázně, ruka 2) ↔ f81v.21 (lázně, ruka 2) — váha 25

```
qolky         qol            ol  oiin
=     ·       =   ·    ·     ~   =   
qolky lchedal qol otar qokal qol oiin
```

Skeny stránek: `data/scans/f80v.jpg`, `data/scans/f81v.jpg`

## f99v.11 (farmacie, ruka 1) ↔ f99v.35 (farmacie, ruka 1) — váha 25

```
okoiin choty qokchol qokeol       okoldy
=      ·     ~       ~      ·     ~     
okoiin       qokol   olkeol daiin okoly 
```

Skeny stránek: `data/scans/f99v.jpg`

## f80v.42 (lázně, ruka 2) ↔ f107v.12 (recepty, ruka 3) — váha 25

```
ol   aiin  olkal shar shedy qokol 
~    ~     =     ·    =     ~     
chol kaiin olkal      shedy qokaly
```

Skeny stránek: `data/scans/f80v.jpg`, `data/scans/f107v.jpg`

## f29v.9 (herbář, ruka 1) ↔ f56r.4 (herbář, ruka 1) — váha 25

```
chokor chor  chy
=      ~     =  
chokor chkor chy
```

Skeny stránek: `data/scans/f29v.jpg`, `data/scans/f56r.jpg`

## f111v.24 (recepty, ruka 3) ↔ f116r.36 (recepty, ruka 3) — váha 25

```
lkain        chey shckhy         qokl
=     · ·    =    ~       ·      =   
lkain l dain chey sheckhy qcthhy qokl
```

Skeny stránek: `data/scans/f111v.jpg`, `data/scans/f116r.jpg`

## f5v.5 (herbář, ruka 1) ↔ f56v.14 (herbář, ruka 1) — váha 25

```
cheotol otchol daiin      dal chol       chotaiin
~       =      ·     ·    ·   =    ·     =       
chotor  otchol       chol     chol daiin chotaiin
```

Skeny stránek: `data/scans/f5v.jpg`, `data/scans/f56v.jpg`

## f46r.3 (herbář, ruka 2) ↔ f78r.37 (lázně, ruka 2) — váha 25

```
s aiin shee ykar daiin
= =    =    ·    ~    
s aiin shee      aiin 
```

Skeny stránek: `data/scans/f46r.jpg`, `data/scans/f78r.jpg`

## f77r.25 (lázně, ruka 2) ↔ f103r.45 (recepty, ruka 3) — váha 25

```
shedar dal chedy daror qoteedy qokeedy
=      ·   =     ·     =       ~      
shedar     chedy       qoteedy oteedy 
```

Skeny stránek: `data/scans/f77r.jpg`, `data/scans/f103r.jpg`

## f99r.17 (farmacie, ruka 1) ↔ f112v.2 (recepty, ruka 3) — váha 24

```
okeol     ckhor oraiin chor qokeeor
=     ·   ·     =      ·    =      
okeol oty       oraiin      qokeeor
```

Skeny stránek: `data/scans/f99r.jpg`, `data/scans/f112v.jpg`

## f13v.4 (herbář, ruka 1) ↔ f18v.2 (herbář, ruka 1) — váha 24

```
oaiin okshy qocky qoky  
=     =     ·     ~     
oaiin okshy       qokchy
```

Skeny stránek: `data/scans/f13v.jpg`, `data/scans/f18v.jpg`

## f88r.26 (farmacie, ruka 1) ↔ f99r.30 (farmacie, ruka 1) — váha 24

```
okoldy qokol  chol qokol        qokol  chol cheey
=      ~      ·    ~     ·      ~      ·    ~    
okoldy qokoly      qokal okchol qokold      chees
```

Skeny stránek: `data/scans/f88r.jpg`, `data/scans/f99r.jpg`

## f10v.5 (herbář, ruka 1) ↔ f28v.4 (herbář, ruka 1) — váha 24

```
daiin qotchy      qotor chol daiin qokchy         ky shoiin
=     ~      ·    ·     =    =     ·      ·       ·  =     
daiin qoty   otol       chol daiin        chkaiin    shoiin
```

Skeny stránek: `data/scans/f10v.jpg`, `data/scans/f28v.jpg`

## f30r.9 (herbář, ruka 1) ↔ f49v.46 (herbář, ruka 1) — váha 24

```
cheky              chokchaiin dchor chkchean     qotchy chctho   rchody qotchor  cheor chey cheor
=     ·   ·        ·          ~     ·        ·   ·      =      · ·      ~        ·     =    ~    
cheky cho rchseesy            kchor          sol        chctho s        qotcheol       chey chor 
```

Skeny stránek: `data/scans/f30r.jpg`, `data/scans/f49v.jpg`

## f2r.2 (herbář, ruka 1) ↔ f4v.5 (herbář, ruka 1) — váha 24

```
shor       cthy cto qotaiin cthey
=    ·     ·    =   ~       ~    
shor sheey      cto otoiin  shey 
```

Skeny stránek: `data/scans/f2r.jpg`, `data/scans/f4v.jpg`

## f79v.33 (lázně, ruka 2) ↔ f112v.2 (recepty, ruka 3) — váha 24

```
oral ykeeey  qokeey
=    ~       =     
oral okeeshy qokeey
```

Skeny stránek: `data/scans/f79v.jpg`, `data/scans/f112v.jpg`

## f83v.26 (lázně, ruka 2) ↔ f108v.37 (recepty, ruka 3) — váha 24

```
shey       qokar shedy qokain       ollchy dsheol
=    ·     ·     =     =      ·     ·      =     
shey lkain       shedy qokain dalam        dsheol
```

Skeny stránek: `data/scans/f83v.jpg`, `data/scans/f108v.jpg`

## f90v2.6 (herbář, ruka 1) ↔ f100v.15 (farmacie, ruka 1) — váha 24

```
qokeol        cheody s ykeeol
=      ·      ·      = =     
qokeol chotol        s ykeeol
```

## f108v.8 (recepty, ruka 3) ↔ f112r.28 (recepty, ruka 3) — váha 24

```
ysheedy okeedy    oteedy qokeedy        okeedy
=       ~         ·      =       ·      ~     
ysheedy sheokeedy        qokeedy qokain oteedy
```

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f112r.jpg`

## f77v.12 (lázně, ruka 2) ↔ f83v.11 (lázně, ruka 2) — váha 24

```
shedal        qokedy okal  chedy
=      ·      =      ~     ~    
shedal okchdy qokedy okail shedy
```

Skeny stránek: `data/scans/f77v.jpg`, `data/scans/f83v.jpg`

## f102v2.22 (farmacie, ruka 1) ↔ f115r.20 (recepty, ruka ?) — váha 24

```
sheey qockhy ol  keo r
~     ·      ~   =   =
cheey        qol keo r
```

Skeny stránek: `data/scans/f115r.jpg`

## f80r.35 (lázně, ruka 2) ↔ f107v.10 (recepty, ruka 3) — váha 24

```
shey qoty qokain qokady  qokeey  rchey tain
=    ·    ~      ~       ~       ·     =   
shey      qokair qokaiin chokedy       tain
```

Skeny stránek: `data/scans/f80r.jpg`, `data/scans/f107v.jpg`

## f79v.8 (lázně, ruka 2) ↔ f103r.4 (recepty, ruka 3) — váha 24

```
ychedy qotey  okedy tedyol sheedy qokeey
=      ~      =     ·      ·      =     
ychedy qokedy okedy               qokeey
```

Skeny stránek: `data/scans/f79v.jpg`, `data/scans/f103r.jpg`

## f40r.7 (herbář, ruka 2) ↔ f95r1.3 (herbář, ruka 3) — váha 24

```
chekaiin oky         ycheey
=        ~    ·      =     
chekaiin chky chaiin ycheey
```

Skeny stránek: `data/scans/f40r.jpg`

## f75r.26 (lázně, ruka 2) ↔ f79r.15 (lázně, ruka 2) — váha 24

```
ol sheol       dain         ol qoly
=  =     ·     ~     ·      ·  =   
ol sheol lchey shain shckhy    qoly
```

Skeny stránek: `data/scans/f75r.jpg`, `data/scans/f79r.jpg`

## f89r2.6 (farmacie, ruka 1) ↔ f106r.20 (recepty, ruka 3) — váha 24

```
cheodal                 dair cholkeedy qokedy   cheal cheo
=       ·       ·       ·    ~         ~        ·     =   
cheodal qochedy qokaiin      olkeedy   qokchedy       cheo
```

Skeny stránek: `data/scans/f106r.jpg`

## f115v.14 (recepty, ruka 3) ↔ f115v.29 (recepty, ruka 3) — váha 24

```
sheedy chockhy qockheedy qokechy
=      ·       ~         =      
sheedy         qoteedy   qokechy
```

Skeny stránek: `data/scans/f115v.jpg`

## f39r.14 (herbář, ruka 2) ↔ f46r.14 (herbář, ruka 2) — váha 24

```
otal     chdam qokam
~    ·   =     =    
okal dam chdam qokam
```

Skeny stránek: `data/scans/f39r.jpg`, `data/scans/f46r.jpg`

## f104r.32 (recepty, ruka 3) ↔ f111v.23 (recepty, ruka 3) — váha 24

```
cheol kaiin shoda     lkaiin cheodain qokar
=     ~     ·     ·   ·      =        =    
cheol daiin       lam        cheodain qokar
```

Skeny stránek: `data/scans/f104r.jpg`, `data/scans/f111v.jpg`

## f36r.7 (herbář, ruka 1) ↔ f54r.10 (herbář, ruka 1) — váha 24

```
cthol okol dy okchy ytorory sold ytchor cthol       chaiin
~     =    ·  ~     ·       ·    =      ~     ·     ~     
ckhol okol    oky                ytchor ol    koldy daiin 
```

Skeny stránek: `data/scans/f36r.jpg`, `data/scans/f54r.jpg`

## f79r.36 (lázně, ruka 2) ↔ f85r2.23 (kosmologie, ruka 2) — váha 23

```
oly lcheol ol   ol
~   =      ~    = 
ol  lcheol chol ol
```

Skeny stránek: `data/scans/f79r.jpg`

## f108v.32 (recepty, ruka 3) ↔ f111v.4 (recepty, ruka 3) — váha 23

```
qokedar olkeedy qokeedy shedy
=       ~       ~       ~    
qokedar oteedy  okedy   chedy
```

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f111v.jpg`

## f40v.9 (herbář, ruka 2) ↔ f50r.3 (herbář, ruka 2) — váha 23

```
pchody       pchdy kor ol tchkaiin      tchedy qokaiin oraiin schedy
~      ·     =     ·   ·  ~        ·    ~      ~       ·      ~     
chody  kchdy pchdy        chkaiin  odam tchdy  qokas          chedy 
```

Skeny stránek: `data/scans/f40v.jpg`, `data/scans/f50r.jpg`

## f79v.4 (lázně, ruka 2) ↔ f83v.19 (lázně, ruka 2) — váha 23

```
lchedy   qolkeedy qokedy  qotal
~        ~        ~       ~    
qolchedy qolteedy qokeedy qokal
```

Skeny stránek: `data/scans/f79v.jpg`, `data/scans/f83v.jpg`

## f108v.6 (recepty, ruka 3) ↔ f114v.21 (recepty, ruka 3) — váha 23

```
okeedy kedarxy pchedaiin   okedy   otedal
~      ·       ~           ~       =     
qokedy         otcheodaiin qokchdy otedal
```

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f114v.jpg`

## f75v.58 (lázně, ruka 2) ↔ f112v.20 (recepty, ruka 3) — váha 23

```
alchedy solkedy qokeedy
=       ~       ~      
alchedy olkeedy qokedy 
```

Skeny stránek: `data/scans/f75v.jpg`, `data/scans/f112v.jpg`

## f111r.25 (recepty, ruka 3) ↔ f112v.11 (recepty, ruka 3) — váha 23

```
okeedy oteeey qokeey
~      =      ~     
odeedy oteeey qokey 
```

Skeny stránek: `data/scans/f111r.jpg`, `data/scans/f112v.jpg`

## f48r.3 (herbář, ruka 5) ↔ f112r.7 (recepty, ruka 3) — váha 23

```
qoteo l      kedy
=     = ·    ~   
qoteo l oeey keey
```

Skeny stránek: `data/scans/f48r.jpg`, `data/scans/f112r.jpg`

## f77r.23 (lázně, ruka 2) ↔ f80r.48 (lázně, ruka 2) — váha 23

```
sheoky qokaiin chedy
=      =       ~    
sheoky qokaiin cheey
```

Skeny stránek: `data/scans/f77r.jpg`, `data/scans/f80r.jpg`

## f86v6.13 (text, ruka 2) ↔ f86v6.30 (text, ruka 2) — váha 23

```
cholfchy qopar aroiiin opchedy 
~        =     ·       ~       
chefchy  qopar         qopchedy
```

## f28v.2 (herbář, ruka 1) ↔ f93v.4 (herbář, ruka 1) — váha 23

```
qokchol chor tchy qokchody cheor o chor chol
=       ·    ·    =        ·     · ~    =   
qokchol           qokchody         chol chol
```

Skeny stránek: `data/scans/f28v.jpg`, `data/scans/f93v.jpg`

## f107v.6 (recepty, ruka 3) ↔ f107v.9 (recepty, ruka 3) — váha 23

```
qokaiy olkeedy qokeey qotaiin          oky  lkal
~      ·       ~      ~       · ·      ~    =   
qokain         qokedy qokaiin y lkaiin qoky lkal
```

Skeny stránek: `data/scans/f107v.jpg`

## f78r.21 (lázně, ruka 2) ↔ f108r.46 (recepty, ruka 3) — váha 23

```
qokain          cheeky lokedy    yched
~       ·       ~      ~      ·  =    
qokaiin cheodar cheey  qokedy al yched
```

Skeny stránek: `data/scans/f78r.jpg`, `data/scans/f108r.jpg`

## f31v.2 (herbář, ruka 2) ↔ f54v.6 (herbář, ruka 1) — váha 23

```
keeody daiin cheody
=      =     ~     
keeody daiin sheody
```

Skeny stránek: `data/scans/f31v.jpg`, `data/scans/f54v.jpg`

## f107r.20 (recepty, ruka 3) ↔ f113v.22 (recepty, ruka 3) — váha 23

```
kcheedy       taror olal okain         okaiin
~       ·     ·     =    ~      ·      =     
cheeky  raiin       olal okaiin cheody okaiin
```

Skeny stránek: `data/scans/f107r.jpg`, `data/scans/f113v.jpg`

## f75v.15 (lázně, ruka 2) ↔ f79r.2 (lázně, ruka 2) — váha 23

```
lshdy qo odchedy qolshdy
=     ·  ~       ~      
lshdy    otchedy olshey 
```

![f79r.2](../../images/paralely/f79r.2.jpg)

![f79r.2, znaky s přepisem](../../images/paralely/f79r.2_popis.png)

Skeny stránek: `data/scans/f75v.jpg`, `data/scans/f79r.jpg`

## f34v.3 (herbář, ruka 2) ↔ f84r.30 (lázně, ruka 2) — váha 22

```
olchdy char or
=      ~    = 
olchdy sar  or
```

Skeny stránek: `data/scans/f34v.jpg`, `data/scans/f84r.jpg`

## f102r2.2 (farmacie, ruka 1) ↔ f103v.28 (recepty, ruka 3) — váha 22

```
por aiin chefol y
=   =    ·      =
por aiin        y
```

Skeny stránek: `data/scans/f103v.jpg`

## f104v.43 (recepty, ruka 3) ↔ f111r.49 (recepty, ruka 3) — váha 22

```
keeey qockheey lkeey 
=     ~        ~     
keeey qockhey  qokeey
```

Skeny stránek: `data/scans/f104v.jpg`, `data/scans/f111r.jpg`

## f42v.3 (herbář, ruka 1) ↔ f56r.14 (herbář, ruka 1) — váha 22

```
chotol             oky chol  chol dl chcthy otoy qotchy
=      ·      ·    ·   ~     =    ·  ~      ·    =     
chotol qotchy tcho     tchol chol    cthy        qotchy
```

Skeny stránek: `data/scans/f42v.jpg`, `data/scans/f56r.jpg`

## f108v.51 (recepty, ruka 3) ↔ f116r.2 (recepty, ruka 3) — váha 22

```
air okeey qokeeolchey olkeey okeey     lar
~   =     ·           ·      =     ·   =  
ain okeey                    okeey shy lar
```

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f116r.jpg`

## f66r.72 (text, ruka 5) ↔ f101r.2 (farmacie, ruka 1) — váha 22

```
chokeey chekey chey 
=       ~      ~    
chokeey chkey  cthey
```

Skeny stránek: `data/scans/f66r.jpg`

## f66r.79 (text, ruka 5) ↔ f115r.45 (recepty, ruka ?) — váha 22

```
pchedy kody qotchedy
~      =    ~       
dchedy kody qokeedy 
```

Skeny stránek: `data/scans/f66r.jpg`, `data/scans/f115r.jpg`

## f107r.10 (recepty, ruka 3) ↔ f111v.4 (recepty, ruka 3) — váha 22

```
chey           sair alo
=    ·         ~    =  
chey chokedair air  alo
```

Skeny stránek: `data/scans/f107r.jpg`, `data/scans/f111v.jpg`

## f101r.4 (farmacie, ruka 1) ↔ f102v1.8 (farmacie, ruka 1) — váha 22

```
dairin         daiin ctheol cheol okor      or aiin cheol
~      ·  ·    ·     =      ·     ~      ·  ·  =    ~    
dairn  ol chey       ctheol       qokeor os    aiin cheor
```

## f14v.7 (herbář, ruka 1) ↔ f27v.2 (herbář, ruka 1) — váha 22

```
otchy         o kchy dshy           dardy
=     ·   ·   · ~    =    ·    ·    ~    
otchy shy shy   dchy dshy kchy cheo daidy
```

Skeny stránek: `data/scans/f14v.jpg`, `data/scans/f27v.jpg`

## f85r1.33 (text, ruka 2) ↔ f113v.43 (recepty, ruka 3) — váha 22

```
or aiin               otar olar olkeedy
=  =    ·      ·      ·    =    ~      
or aiin otaiin chkain      olar olchedy
```

Skeny stránek: `data/scans/f113v.jpg`

## f10v.3 (herbář, ruka 1) ↔ f20r.11 (herbář, ruka 1) — váha 22

```
chol dy  qotchytor shoiin        daiin qotchey
=    ~   ·         =      ·      ·     ~      
chol ody           shoiin cheody       otchey 
```

Skeny stránek: `data/scans/f10v.jpg`, `data/scans/f20r.jpg`

## f105r.35 (recepty, ruka 3) ↔ f111v.29 (recepty, ruka 3) — váha 22

```
ypchedy okaiir opcheedy qokair
~       ·      =        ~     
pchedy         opcheedy qokain
```

Skeny stránek: `data/scans/f105r.jpg`, `data/scans/f111v.jpg`

## f77v.36 (lázně, ruka 2) ↔ f83r.5 (lázně, ruka 2) — váha 22

```
shedy qokedy lchedy qokedy  qol raiin    chey schedy
=     ~      ~      ~       ·   ·     ·  ·    =     
shedy qokeey rchedy qoteedy           lo      schedy
```

Skeny stránek: `data/scans/f77v.jpg`, `data/scans/f83r.jpg`

## f83r.2 (lázně, ruka 2) ↔ f108v.33 (recepty, ruka 3) — váha 22

```
lchs shey qoteedy
=    ~    ~      
lchs shed qokeedy
```

Skeny stránek: `data/scans/f83r.jpg`, `data/scans/f108v.jpg`

## f78r.20 (lázně, ruka 2) ↔ f95r2.5 (herbář, ruka 3) — váha 22

```
shedy dalshdy qokychdy
~     =       ~       
chedy dalshdy qopchdy 
```

Skeny stránek: `data/scans/f78r.jpg`

## f106v.18 (recepty, ruka 3) ↔ f112r.34 (recepty, ruka 3) — váha 22

```
ar   shdar oeedy   
=  · =     ~       
ar l shdar okechedy
```

Skeny stránek: `data/scans/f106v.jpg`, `data/scans/f112r.jpg`

## f93r.27 (herbář, ruka 1) ↔ f96r.3 (herbář, ruka 1) — váha 22

```
los  ckheody       ychor odol  
~    =       ·     ·     ~     
chos ckheody keody       chodol
```

Skeny stránek: `data/scans/f93r.jpg`, `data/scans/f96r.jpg`

## f6v.8 (herbář, ruka 1) ↔ f45v.9 (herbář, ruka 1) — váha 22

```
ychor      chor okchey qokom
=     ·    ~    ·      =    
ychor cthy chol        qokom
```

Skeny stránek: `data/scans/f6v.jpg`, `data/scans/f45v.jpg`

## f81r.18 (lázně, ruka 2) ↔ f112v.10 (recepty, ruka 3) — váha 22

```
shedy okeedy  oror
~     ~       =   
sheey okchedy oror
```

Skeny stránek: `data/scans/f81r.jpg`, `data/scans/f112v.jpg`

## f26r.9 (herbář, ruka 2) ↔ f84r.30 (lázně, ruka 2) — váha 22

```
dchdy okedy     chckhy
=     ~      ·  =     
dchdy qokedy ol chckhy
```

Skeny stránek: `data/scans/f26r.jpg`, `data/scans/f84r.jpg`

## f107v.15 (recepty, ruka 3) ↔ f111v.17 (recepty, ruka 3) — váha 22

```
solain  qokal      okeey lkaiin       okain  chkal otain chcthy
~       ·     ·    ·     ~      ·     ~      =     ·     ~     
solkain       shey       okaiin sheey qokain chkal       chckhy
```

Skeny stránek: `data/scans/f107v.jpg`, `data/scans/f111v.jpg`

## f114r.6 (recepty, ruka 3) ↔ f114r.11 (recepty, ruka 3) — váha 22

```
qoeedy  okchedy         doiiin
~       ~       ·       =     
qokchdy ofchedy tolpchy doiiin
```

Skeny stránek: `data/scans/f114r.jpg`

## f104r.22 (recepty, ruka 3) ↔ f113v.38 (recepty, ruka 3) — váha 22

```
kchedy chokor cheedy
~      =      ~     
okeedy chokor sheedy
```

Skeny stránek: `data/scans/f104r.jpg`, `data/scans/f113v.jpg`

## f89v2.9 (farmacie, ruka 1) ↔ f102r2.10 (farmacie, ruka 1) — váha 22

```
qol e eeey dal chody cheor chey qoaiin
~   · =    ~   ·     ~     ·    ~     
sol   eeey dol       cheol      doaiin
```

## f24v.1 (herbář, ruka 1) ↔ f28r.1 (herbář, ruka 1) — váha 22

```
tchodar chocfhey opom shod chcphy 
~       ·        ·    =    ~      
pchodar               shod chocphy
```

Skeny stránek: `data/scans/f24v.jpg`, `data/scans/f28r.jpg`

## f80v.6 (lázně, ruka 2) ↔ f82v.38 (lázně, ruka 2) — váha 22

```
pcheol kain shedy qokaiin
=      ·    =     =      
pcheol      shedy qokaiin
```

Skeny stránek: `data/scans/f80v.jpg`, `data/scans/f82v.jpg`

## f81v.8 (lázně, ruka 2) ↔ f84v.27 (lázně, ruka 2) — váha 22

```
or shedy sheedy qolkeedy
=  =     ·      =       
or shedy        qolkeedy
```

Skeny stránek: `data/scans/f81v.jpg`, `data/scans/f84v.jpg`

## f55v.9 (herbář, ruka 2) ↔ f86v5.23 (text, ruka 2) — váha 22

```
chey  or          or  aiin okaiin ykain
~     =  ·    ·   ~   =    ·      =    
cheey or aiin ody oar aiin        ykain
```

Skeny stránek: `data/scans/f55v.jpg`

## f46r.6 (herbář, ruka 2) ↔ f84r.13 (lázně, ruka 2) — váha 22

```
tedy  dytedy shee keedy 
~     =      ·    ~     
otedy dytedy      okeedy
```

Skeny stránek: `data/scans/f46r.jpg`, `data/scans/f84r.jpg`

## f103r.2 (recepty, ruka 3) ↔ f103r.22 (recepty, ruka 3) — váha 22

```
chep ar      otchy
=    =  ·    ~    
chep ar otar opchy
```

Skeny stránek: `data/scans/f103r.jpg`

## f104r.36 (recepty, ruka 3) ↔ f113v.18 (recepty, ruka 3) — váha 22

```
opam                      okaiin cheodal qoaiin  okar
=    ·     ·        ·     =      ·       ~       =   
opam daiin qokeeody qokar okaiin         qokaiin okar
```

Skeny stránek: `data/scans/f104r.jpg`, `data/scans/f113v.jpg`

## f76v.39 (lázně, ruka 2) ↔ f103r.53 (recepty, ruka 3) — váha 22

```
sshey        lshedy qokaiin shedy okedy 
=     ·      ·      =       ~     ~     
sshey qokedy        qokaiin shdy  qokeey
```

Skeny stránek: `data/scans/f76v.jpg`, `data/scans/f103r.jpg`

## f103r.53 (recepty, ruka 3) ↔ f111r.20 (recepty, ruka 3) — váha 22

```
qokeey qokeey lchedy
=      =      =     
qokeey qokeey lchedy
```

Skeny stránek: `data/scans/f103r.jpg`, `data/scans/f111r.jpg`

## f111v.34 (recepty, ruka 3) ↔ f113v.21 (recepty, ruka 3) — váha 22

```
polar   okar teody qokain       talol tarol
~       ~    ·     ~      ·     ·     =    
polaiin otar       qotain chtol       tarol
```

Skeny stránek: `data/scans/f111v.jpg`, `data/scans/f113v.jpg`

## f103r.29 (recepty, ruka 3) ↔ f104v.23 (recepty, ruka 3) — váha 22

```
shokeey qochey qokeey
~       =      ~     
qokchey qochey qodeey
```

Skeny stránek: `data/scans/f103r.jpg`, `data/scans/f104v.jpg`

## f58r.3 (recepty, ruka 3) ↔ f94r.6 (herbář, ruka 3) — váha 22

```
choty otchy   otaly
~     ~       =    
choky qotchdy otaly
```

Skeny stránek: `data/scans/f58r.jpg`, `data/scans/f94r.jpg`

## f75r.22 (lázně, ruka 2) ↔ f78r.17 (lázně, ruka 2) — váha 22

```
kar chedy sar pchey
=   ~     ·   =    
kar kedy      pchey
```

Skeny stránek: `data/scans/f75r.jpg`, `data/scans/f78r.jpg`

## f105v.13 (recepty, ruka 3) ↔ f107r.38 (recepty, ruka 3) — váha 22

```
opchedy qokchdy           otar al  kair
=       ~       ·         ·    ~   ~   
opchedy qokchey otlchdain      aly tair
```

Skeny stránek: `data/scans/f105v.jpg`, `data/scans/f107r.jpg`

## f103r.39 (recepty, ruka 3) ↔ f108v.44 (recepty, ruka 3) — váha 22

```
qokeey lsheey qotal shedy oteey
=      =      ·     ·     =    
qokeey lsheey             oteey
```

Skeny stránek: `data/scans/f103r.jpg`, `data/scans/f108v.jpg`

## f41r.5 (herbář, ruka 5) ↔ f107v.34 (recepty, ruka 3) — váha 22

```
dchedy       dalain shedey polchedy qokeey
~      ·     ·      ~      =        ~     
lchedy raiin        sheey  polchedy olkeey
```

Skeny stránek: `data/scans/f41r.jpg`, `data/scans/f107v.jpg`

## f88r.11 (farmacie, ruka 1) ↔ f101v.20 (farmacie, ruka 1) — váha 22

```
qoor cheeb ykeor 
=    ~     ~     
qoor cheey qykeod
```

Skeny stránek: `data/scans/f88r.jpg`

## f104v.15 (recepty, ruka 3) ↔ f108r.37 (recepty, ruka 3) — váha 22

```
ram dcheedy         qockheey
=   ~        ·      ~       
ram dcheeody cheedy qokeedy 
```

Skeny stránek: `data/scans/f104v.jpg`, `data/scans/f108r.jpg`

## f76v.11 (lázně, ruka 2) ↔ f82r.17 (lázně, ruka 2) — váha 22

```
oteedy shedy         qokedy shedam solsheol sheey lteedy qokeedy
~      ~     ·       =      ·      ·        ·     =      =      
qoteey chedy qokeeey qokedy                       lteedy qokeedy
```

Skeny stránek: `data/scans/f76v.jpg`, `data/scans/f82r.jpg`

## f79r.9 (lázně, ruka 2) ↔ f116r.34 (recepty, ruka 3) — váha 22

```
qolchey        qoty        qokal qokam       qokshedy qokain
=       ·      ·    ·      ·     =     ·     ~        =     
qolchey okaiin      shckhy       qokam shedy qokeey   qokain
```

Skeny stránek: `data/scans/f79r.jpg`, `data/scans/f116r.jpg`

## f26v.5 (herbář, ruka 2) ↔ f88v.18 (farmacie, ruka 1) — váha 22

```
deeol  cheody qoteedy qokody
~      =      ·       ~     
cheeol cheody         qotody
```

Skeny stránek: `data/scans/f26v.jpg`

## f79v.40 (lázně, ruka 2) ↔ f82v.22 (lázně, ruka 2) — váha 22

```
sheky qokeedy qokar  ol            yshedy qokeey          okain
~     ·       ~      =  ·       ·  =      ~       ·       ~    
shey          qokain ol checkhy ly yshedy qolchey qolaiin otain
```

Skeny stránek: `data/scans/f79v.jpg`, `data/scans/f82v.jpg`

## f113r.37 (recepty, ruka 3) ↔ f114r.19 (recepty, ruka 3) — váha 22

```
shedar sheocphy okchdy  pcheody     opchear opchedy 
=      ·        ~       ~       ·   ·       ~       
shedar          qopchdy dchedy  dol         qopchedy
```

Skeny stránek: `data/scans/f113r.jpg`, `data/scans/f114r.jpg`

## f36v.2 (herbář, ruka 1) ↔ f90r2.5 (herbář, ruka 1) — váha 21

```
ochor chety ckhor               dom
~     ·     =     ·      ·      =  
ychor       ckhor qoeeor okaiin dom
```

Skeny stránek: `data/scans/f36v.jpg`

## f111v.34 (recepty, ruka 3) ↔ f113v.7 (recepty, ruka 3) — váha 21

```
opchedy qotar   otar
=       ~       =   
opchedy qotaiin otar
```

Skeny stránek: `data/scans/f111v.jpg`, `data/scans/f113v.jpg`

## f4r.2 (herbář, ruka 1) ↔ f49r.1 (herbář, ruka 1) — váha 21

```
shol shol cthol shtchy
~    =    ·     =     
shor shol       shtchy
```

Skeny stránek: `data/scans/f4r.jpg`, `data/scans/f49r.jpg`

## f41r.9 (herbář, ruka 5) ↔ f76v.17 (lázně, ruka 2) — váha 21

```
otedy sshok shedy qekchdy dchdaldy ykedy qokeedy qokedy
=     ·     ·     =       ·        ·     ~       =     
otedy             qekchdy                qoeeedy qokedy
```

Skeny stránek: `data/scans/f41r.jpg`, `data/scans/f76v.jpg`

## f17r.3 (herbář, ruka 1) ↔ f89v2.17 (farmacie, ruka 1) — váha 21

```
qodam            okor  chor
=     ·     ·    ~     =   
qodam yteos aiin yokor chor
```

Skeny stránek: `data/scans/f17r.jpg`

## f86v4.7 (kosmologie, ruka 2) ↔ f103v.40 (recepty, ruka 3) — váha 21

```
qoain daiin ol keedy
=     ·     =  ~    
qoain       ol keey 
```

Skeny stránek: `data/scans/f103v.jpg`

## f108r.3 (recepty, ruka 3) ↔ f112v.27 (recepty, ruka 3) — váha 21

```
lkedal okedy   otedy       okedal
~      ~       ~      ·    ~     
okedal olkeedy qotedy shey keedal
```

Skeny stránek: `data/scans/f108r.jpg`, `data/scans/f112v.jpg`

## f96v.5 (herbář, ruka 1) ↔ f104r.2 (recepty, ruka 3) — váha 21

```
ar      eeeykey yteeody           teodar 
=  ·    ·       =       ·         ~      
ar aiin         yteeody cheedaiin cheodar
```

Skeny stránek: `data/scans/f96v.jpg`, `data/scans/f104r.jpg`

## f86v3.27 (kosmologie, ruka 2) ↔ f112v.24 (recepty, ruka 3) — váha 21

```
otchey  qoteeody                cheeor cheedaiin ycheeody
~       ~        ·       ·      ·      =         ~       
otchedy qokeedy  eeedeeg ckhedy        cheedaiin cheedy  
```

Skeny stránek: `data/scans/f112v.jpg`

## f21v.6 (herbář, ruka 1) ↔ f49v.8 (herbář, ruka 1) — váha 21

```
chotshol     chol todaiin 
=        ·   ~    ~       
chotshol dam shol shodaiin
```

Skeny stránek: `data/scans/f21v.jpg`, `data/scans/f49v.jpg`

## f86v5.15 (text, ruka 2) ↔ f115v.21 (recepty, ruka 3) — váha 21

```
or  eees aiin
~   =    =   
lor eees aiin
```

Skeny stránek: `data/scans/f115v.jpg`

## f76r.5 (text, ruka 2) ↔ f79v.7 (lázně, ruka 2) — váha 21

```
qokedy      lkedy chdy qokchdy qokal  chdam solchedy
~       ·   ~     ·    ~       ~      ·     =       
qokeedy qol kedy       qokeedy qokain       solchedy
```

Skeny stránek: `data/scans/f76r.jpg`, `data/scans/f79v.jpg`

## f5r.3 (herbář, ruka 1) ↔ f21r.1 (herbář, ruka 1) — váha 21

```
qotchody  otain  sheody chan
~         ~      ·      =   
qopcheody otaiin        chan
```

Skeny stránek: `data/scans/f5r.jpg`, `data/scans/f21r.jpg`

## f83r.1 (lázně, ruka 2) ↔ f113r.13 (recepty, ruka 3) — váha 21

```
tchedy         lpchedy opchedy 
~       ·      =       ~       
lkchedy kotchy lpchedy qopchedy
```

Skeny stránek: `data/scans/f83r.jpg`, `data/scans/f113r.jpg`

## f76v.13 (lázně, ruka 2) ↔ f112v.6 (recepty, ruka 3) — váha 21

```
saiin sheedy qol       sheedy okeeedy qoteedy          chedy           qotedy oleeedy qoteedy
=     ·      ~   ·     ·      =       ·       ·        ·     ·         ·      ~       =      
saiin        ol  oaiin        okeeedy         cheaikhy       pcheokeey        oeeeky  qoteedy
```

Skeny stránek: `data/scans/f76v.jpg`, `data/scans/f112v.jpg`

## f104v.30 (recepty, ruka 3) ↔ f106r.33 (recepty, ruka 3) — váha 21

```
ycheol kaiin    cheody
=      ~        ~     
ycheol chokaiin sheody
```

Skeny stránek: `data/scans/f104v.jpg`, `data/scans/f106r.jpg`

## f34r.7 (herbář, ruka 2) ↔ f77v.11 (lázně, ruka 2) — váha 21

```
qokedy  dal chdy olchy
~       =   ·    =    
qokeedy dal      olchy
```

Skeny stránek: `data/scans/f34r.jpg`, `data/scans/f77v.jpg`

## f76r.6 (text, ruka 2) ↔ f76r.15 (text, ruka 2) — váha 21

```
qokedy sheey okees al
~      ·     =     = 
qoked        okees al
```

Skeny stránek: `data/scans/f76r.jpg`

## f107r.33 (recepty, ruka 3) ↔ f112v.21 (recepty, ruka 3) — váha 21

```
yaiin chekain cheo 
~     =       ~    
saiin chekain cheol
```

Skeny stránek: `data/scans/f107r.jpg`, `data/scans/f112v.jpg`

## f43v.16 (herbář, ruka 2) ↔ f108v.28 (recepty, ruka 3) — váha 21

```
ol  eees aiin
~   =    =   
qol eees aiin
```

Skeny stránek: `data/scans/f43v.jpg`, `data/scans/f108v.jpg`

## f7v.6 (herbář, ruka 1) ↔ f113r.10 (recepty, ruka 3) — váha 21

```
kchor       sheod  sheodaiin
~       ·   ~      =        
kcheeor ety sheody sheodaiin
```

Skeny stránek: `data/scans/f7v.jpg`, `data/scans/f113r.jpg`

## f8v.3 (herbář, ruka 1) ↔ f103r.15 (recepty, ruka 3) — váha 21

```
shol       chaiin shaiin  dolas dshol
=    ·     ·      ~       ·     =    
shol qotey        shkaiin       dshol
```

Skeny stránek: `data/scans/f8v.jpg`, `data/scans/f103r.jpg`

## f107v.41 (recepty, ruka 3) ↔ f113r.18 (recepty, ruka 3) — váha 21

```
lkeeo       l lkeedy qokeey  
=     ·     · ~      ~       
lkeeo aiiin   okeedy qokcheey
```

Skeny stránek: `data/scans/f107v.jpg`, `data/scans/f113r.jpg`

## f108r.33 (recepty, ruka 3) ↔ f112r.25 (recepty, ruka 3) — váha 21

```
okchd qokedy okedy
=     ~      ~    
okchd ykedy  kedy 
```

Skeny stránek: `data/scans/f108r.jpg`, `data/scans/f112r.jpg`

## f84v.3 (lázně, ruka 2) ↔ f113v.5 (recepty, ruka 3) — váha 21

```
otedy  qotedy  otedar
~      ~       =     
oteedy qokeedy otedar
```

Skeny stránek: `data/scans/f84v.jpg`, `data/scans/f113v.jpg`

## f107r.5 (recepty, ruka 3) ↔ f111r.3 (recepty, ruka 3) — váha 21

```
okchedy qokeed qokear              chedy chokchedy
~       ~      =      ·    ·       ·     ~        
lchedy  qokeey qokear chal qokeear       cheokedy 
```

Skeny stránek: `data/scans/f107r.jpg`, `data/scans/f111r.jpg`

## f114v.13 (recepty, ruka 3) ↔ f115r.26 (recepty, ruka ?) — váha 21

```
qoteeo s    oiiin
=      = ·  ~    
qoteeo s ar aiiin
```

Skeny stránek: `data/scans/f114v.jpg`, `data/scans/f115r.jpg`

## f86v6.35 (text, ruka 2) ↔ f86v5.34 (text, ruka 2) — váha 21

```
ol tey qokaiin
=  =   ~      
ol tey choaiin
```

## f75r.39 (lázně, ruka 2) ↔ f80v.24 (lázně, ruka 2) — váha 21

```
yshedy qokeedy qokeedy
=      ~       ~      
yshedy qokeey  qokey  
```

Skeny stránek: `data/scans/f75r.jpg`, `data/scans/f80v.jpg`

## f104v.4 (recepty, ruka 3) ↔ f115r.23 (recepty, ruka ?) — váha 21

```
qol chedy qoeeey qokeedy      dcheol
~   =     ·      ~        ·   =     
lol chedy        qokchedy ldy dcheol
```

Skeny stránek: `data/scans/f104v.jpg`, `data/scans/f115r.jpg`

## f75r.16 (lázně, ruka 2) ↔ f111r.43 (recepty, ruka 3) — váha 21

```
okshedy qokain chedy pchedar
~       ·      =     =      
okeedy         chedy pchedar
```

Skeny stránek: `data/scans/f75r.jpg`, `data/scans/f111r.jpg`

## f50v.1 (herbář, ruka 2) ↔ f115v.34 (recepty, ruka 3) — váha 21

```
ldar       shotchdy qokchdy
=    ·     ~        ~      
ldar shdar qotchdy  qoky   
```

Skeny stránek: `data/scans/f50v.jpg`, `data/scans/f115v.jpg`

## f108v.3 (recepty, ruka 3) ↔ f115v.22 (recepty, ruka 3) — váha 21

```
qokechedy         otedain oteey lol dchedy shedy qokeed  qoteedy qoteedy
~         ·       =       ·     ·   ·      ·     ~       ~       ~      
qokeedy   chodain otedain                        qokeedy qokeedy qotedy 
```

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f115v.jpg`

## f76v.14 (lázně, ruka 2) ↔ f108v.11 (recepty, ruka 3) — váha 21

```
otedy  qoteedy shcthedy qoeekeedy deedy tchedy 
~      ·       ~        ·         =     ~      
oteshy         shedy              deedy tshedky
```

Skeny stránek: `data/scans/f76v.jpg`, `data/scans/f108v.jpg`

## f77v.31 (lázně, ruka 2) ↔ f80v.36 (lázně, ruka 2) — váha 21

```
oltedy             lchy ycheey qolshedy qokalchedy
~       ·    ·     =    ·      ~        ~         
olshedy olal shedy lchy        polshdy  qokeedy   
```

Skeny stránek: `data/scans/f77v.jpg`, `data/scans/f80v.jpg`

## f81v.17 (lázně, ruka 2) ↔ f83v.14 (lázně, ruka 2) — váha 21

```
ol  shedy qolchedy
~   =     =       
qol shedy qolchedy
```

Skeny stránek: `data/scans/f81v.jpg`, `data/scans/f83v.jpg`

## f103r.35 (recepty, ruka 3) ↔ f115v.27 (recepty, ruka 3) — váha 21

```
olain chey kain 
=     ~    ~    
olain cheo lkain
```

Skeny stránek: `data/scans/f103r.jpg`, `data/scans/f115v.jpg`

## f79v.24 (lázně, ruka 2) ↔ f107r.39 (recepty, ruka 3) — váha 21

```
ycheear    o oiin              oeedy qotain chedy
~       ·  · =    ·   ·     ·  =     ·      ~    
cheear  ol   oiin cho lkain al oeedy        chey 
```

Skeny stránek: `data/scans/f79v.jpg`, `data/scans/f107r.jpg`

## f43v.2 (herbář, ruka 2) ↔ f75r.27 (lázně, ruka 2) — váha 21

```
okaldy     kchdy okar tody         teedy 
=      ·   ·     ~    ~     ·  ·   ~     
okaldy dar       otar otody dy rol tchedy
```

Skeny stránek: `data/scans/f43v.jpg`, `data/scans/f75r.jpg`

## f18r.1 (herbář, ruka 1) ↔ f50v.8 (herbář, ruka 2) — váha 21

```
ykchol dar om chckhy
=      ~   ·  =     
ykchol kar    chckhy
```

Skeny stránek: `data/scans/f18r.jpg`, `data/scans/f50v.jpg`

## f80r.45 (lázně, ruka 2) ↔ f116r.42 (recepty, ruka 3) — váha 21

```
okain  shedy      qokan
~      =     ·    =    
shkain shedy shey qokan
```

Skeny stránek: `data/scans/f80r.jpg`, `data/scans/f116r.jpg`

## f79r.38 (lázně, ruka 2) ↔ f79v.37 (lázně, ruka 2) — váha 21

```
qokeey polkeey qokol otshdy 
~      ~       ~     ~      
okeey  lkeey   qokal otchsdy
```

Skeny stránek: `data/scans/f79r.jpg`, `data/scans/f79v.jpg`

## f105v.17 (recepty, ruka 3) ↔ f116r.39 (recepty, ruka 3) — váha 21

```
olr aiin chey          l
=   ~    ~    ·      · =
olr ain  shey qokain o l
```

Skeny stránek: `data/scans/f105v.jpg`, `data/scans/f116r.jpg`

## f104r.8 (recepty, ruka 3) ↔ f104r.11 (recepty, ruka 3) — váha 21

```
lkeody qokaiin chedal qokar        odar         qokal okar
=      ·       ·      ~      ·     ~      ·     ·     =   
lkeody                qokair otoly shodar cheey       okar
```

Skeny stránek: `data/scans/f104r.jpg`

## f79r.21 (lázně, ruka 2) ↔ f111v.26 (recepty, ruka 3) — váha 21

```
okshey        dalkeeeyry lchey dal sheedy
=      ·      ·          ~     ~   ~     
okshey qokain            chey  kal keedy 
```

Skeny stránek: `data/scans/f79r.jpg`, `data/scans/f111v.jpg`

## f103v.21 (recepty, ruka 3) ↔ f108r.6 (recepty, ruka 3) — váha 21

```
qokeed oteedy  sheoky
~      ~       =     
qokeey qokeedy sheoky
```

Skeny stránek: `data/scans/f103v.jpg`, `data/scans/f108r.jpg`

## f108v.1 (recepty, ruka 3) ↔ f111r.15 (recepty, ruka 3) — váha 20

```
otedy  qokeedy lky      ltal aiin  oteo  fcheey otedar
~      ~       ·   ·    ·    ~     ~     ·      =     
oteody oteedy      chey      daiin oteol        otedar
```

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f111r.jpg`

## f77v.39 (lázně, ruka 2) ↔ f89r2.22 (farmacie, ruka 1) — váha 20

```
shedy sholdy qotal
~     =      ~    
shody sholdy qokal
```

Skeny stránek: `data/scans/f77v.jpg`

## f1r.5 (text, ruka 1) ↔ f8r.17 (herbář, ruka 1) — váha 20

```
chear cthaiin      cphar cfhaiin
~     ~       ·    ·     =      
char  chaiin  okar       cfhaiin
```

Skeny stránek: `data/scans/f1r.jpg`, `data/scans/f8r.jpg`

## f76r.16 (text, ruka 2) ↔ f107r.2 (recepty, ruka 3) — váha 20

```
qotain chekair chey chckh shey qeeey
=      ·       =    ·     ·    =    
qotain         chey            qeeey
```

Skeny stránek: `data/scans/f76r.jpg`, `data/scans/f107r.jpg`

## f39v.13 (herbář, ruka 2) ↔ f104r.6 (recepty, ruka 3) — váha 20

```
dain ockhedy otedy okedy  
=    =       ·     ~      
dain ockhedy       qokeedy
```

Skeny stránek: `data/scans/f39v.jpg`, `data/scans/f104r.jpg`

## f31v.3 (herbář, ruka 2) ↔ f41r.2 (herbář, ruka 5) — váha 20

```
ykeeo daiin        shedal okedy okey keo  dy
=     ·     ·      ·      ~     ·    ~    = 
ykeeo       alshey        ykedy      kesh dy
```

Skeny stránek: `data/scans/f31v.jpg`, `data/scans/f41r.jpg`

## f1r.12 (text, ruka 1) ↔ f99r.18 (farmacie, ruka 1) — váha 20

```
daiin shoy ckhey kodaiin
=     ·    ~     =      
daiin      ckhy  kodaiin
```

Skeny stránek: `data/scans/f1r.jpg`, `data/scans/f99r.jpg`

## f50v.5 (herbář, ruka 2) ↔ f83r.4 (lázně, ruka 2) — váha 20

```
chedy chkedy okedyd daiin
=     ~      ~      =    
chedy qokedy chkedy daiin
```

Skeny stránek: `data/scans/f50v.jpg`, `data/scans/f83r.jpg`

## f107r.36 (recepty, ruka 3) ↔ f111v.27 (recepty, ruka 3) — váha 20

```
qokl chey           lkaiin lkar
=    =    ·         ·      ~   
qokl chey qoklcheor        ldar
```

Skeny stránek: `data/scans/f107r.jpg`, `data/scans/f111v.jpg`

## f83r.11 (lázně, ruka 2) ↔ f111v.19 (recepty, ruka 3) — váha 20

```
shedy qokaiin      chkain shcthey qokedy
~     ~       ·    ·      =       ~     
shey  qokain  char        shcthey qoky  
```

Skeny stránek: `data/scans/f83r.jpg`, `data/scans/f111v.jpg`

## f103r.13 (recepty, ruka 3) ↔ f111r.9 (recepty, ruka 3) — váha 20

```
qokain chedy pchdy           tshdy dal     kasol           okain shekain chedy
~      =     ·     ·         ·     =   ·   ·     ·         ·     =       ~    
okain  chedy       chedyteey       dal lam       ykeedaiin       shekain shedy
```

Skeny stránek: `data/scans/f103r.jpg`, `data/scans/f111r.jpg`

## f33v.10 (herbář, ruka 2) ↔ f89v2.10 (farmacie, ruka 1) — váha 20

```
lcho   ar or chey lodaiin
=    · ·  =  ~    ~      
lcho l    or cheo daiin  
```

Skeny stránek: `data/scans/f33v.jpg`

## f1r.4 (text, ruka 1) ↔ f86v6.43 (text, ruka 2) — váha 20

```
daiin okaiin or okan
~     =      ·  =   
taiin okaiin    okan
```

Skeny stránek: `data/scans/f1r.jpg`

## f31r.6 (herbář, ruka 2) ↔ f112v.40 (recepty, ruka 3) — váha 20

```
cheda s aiin  dal ykeedar saiin checkhey
~     · ~     ·   ~       ·     =       
chedy   daiin     ykeedan       checkhey
```

Skeny stránek: `data/scans/f31r.jpg`, `data/scans/f112v.jpg`

## f108v.12 (recepty, ruka 3) ↔ f111r.14 (recepty, ruka 3) — váha 20

```
aiin       okeey  tedam
=    ·     ~      =    
aiin shear oteedy tedam
```

Skeny stránek: `data/scans/f108v.jpg`, `data/scans/f111r.jpg`

## f43v.13 (herbář, ruka 2) ↔ f76v.7 (lázně, ruka 2) — váha 20

```
keody  otedy        cheetam okedar
~      =     ·      ·       =     
okeedy otedy qokedy         okedar
```

Skeny stránek: `data/scans/f43v.jpg`, `data/scans/f76v.jpg`

## f77r.27 (lázně, ruka 2) ↔ f80r.16 (lázně, ruka 2) — váha 20

```
solchedy         qokain          okaiin shedy   qokeedy
=        ·       ~      ·  ·     ~      ~       =      
solchedy qokeedy qokar  ol chedy qokain shecthy qokeedy
```

Skeny stránek: `data/scans/f77r.jpg`, `data/scans/f80r.jpg`

## f4r.1 (herbář, ruka 1) ↔ f35v.21 (herbář, ruka 1) — váha 20

```
doiin chor ytoy dchor
=     =    ·    ~    
doiin chor      chor 
```

Skeny stránek: `data/scans/f4r.jpg`, `data/scans/f35v.jpg`

## f76v.19 (lázně, ruka 2) ↔ f108v.41 (recepty, ruka 3) — váha 20

```
shedy  otchedy checkhey
~      ~       =       
dshedy tedy    checkhey
```

Skeny stránek: `data/scans/f76v.jpg`, `data/scans/f108v.jpg`

## f30r.4 (herbář, ruka 1) ↔ f35r.6 (herbář, ruka 1) — váha 20

```
char soin chan qot chaiin                choko qokochy
=    ·    =    ·   ~      ·        ·     ~     ~      
char      chan     daiin  shosaiin tchor choky qokeey 
```

Skeny stránek: `data/scans/f30r.jpg`, `data/scans/f35r.jpg`

## f82v.20 (lázně, ruka 2) ↔ f84r.23 (lázně, ruka 2) — váha 20

```
qokedy qolkedy rshedy
~      ~       =     
qokeor qotedy  rshedy
```

Skeny stránek: `data/scans/f82v.jpg`, `data/scans/f84r.jpg`

## f107r.11 (recepty, ruka 3) ↔ f107r.45 (recepty, ruka 3) — váha 20

```
okaiin okar okaiin otaram
~      ·    ~      =     
kaiin       otaiin otaram
```

Skeny stránek: `data/scans/f107r.jpg`

## f107r.16 (recepty, ruka 3) ↔ f114r.8 (recepty, ruka 3) — váha 20

```
olkeedy qotaiin otalar opcheol
~       ~       ·      =      
okchedy otaiin         opcheol
```

Skeny stránek: `data/scans/f107r.jpg`, `data/scans/f114r.jpg`

## f111r.50 (recepty, ruka 3) ↔ f111v.40 (recepty, ruka 3) — váha 20

```
chckhy cheal keel qokain  chckhal
=      ·     ·    ~       =      
chckhy            chokain chckhal
```

Skeny stránek: `data/scans/f111r.jpg`, `data/scans/f111v.jpg`

## f34r.14 (herbář, ruka 2) ↔ f75r.33 (lázně, ruka 2) — váha 20

```
chody qokal  chedy chcthedy       cheky daram
~     ~      ·     =        ·     ·     ~    
chedy qokain       chcthedy ltedy       darom
```

Skeny stránek: `data/scans/f34r.jpg`, `data/scans/f75r.jpg`

## f89r1.8 (farmacie, ruka 1) ↔ f101v.25 (farmacie, ruka 1) — váha 20

```
cheody        qokechy daiin        ctheody
=      ·      ·       =     ·      =      
cheody kcheol         daiin eteeos ctheody
```

## f67r2.74 (astronomie, ruka 4) ↔ f105r.19 (recepty, ruka 3) — váha 20

```
aiin  okeeody            qokoaiin odain  ar  
~     =       ·          ·        ~      ~   
laiin okeeody okeeyteedy          odaiin aiir
```

Skeny stránek: `data/scans/f105r.jpg`

## f37v.10 (herbář, ruka 1) ↔ f56v.1 (herbář, ruka 1) — váha 20

```
chey tom qotoiin               choror
=    ·   ~       ·    ·        =     
chey     qokoiin shor qotcheol choror
```

Skeny stránek: `data/scans/f37v.jpg`, `data/scans/f56v.jpg`

