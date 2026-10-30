# Návod pro písaře: tabulky a ukázka

> !! **Tohle je model naučený na rukopisu, ne nezávislý postup.** Všechny tabulky níž jsou odečtené z textu rukopisu, takže návod je v podstatě řetěz „co po čem“ naučený na jazyce B. Že pak sedí na statistiky rukopisu líp než kterákoli šifra (25 až 30 měr z 36; nejlepší šifry nad skutečným textem 16 až 20, typický stroj 10 až 11; [výsledky strojů](../distributed/korpusy/vysledky_stroju.md)), je přirozené a není to doklad, že rukopis vznikl bez obsahu. V té škále je to tolik co jiná část rukopisu (druhá půlka jazyka B proti rozsahu z první, tedy jiná ruka a oddíl: 21 až 28) a o 6 až 11 měr míň než vzorek téhož textu (každá druhá stránka: 36 z 36). Zajímavé je to, co mu chybí, i když je z toho textu postavený: slova psaná jednou, vzácná slova na začátku řádku a to, že se rukopis nedrží svých slov tak jako návod (návod se k vlastním slovům vrací mnohem víc). Tyhle vlastnosti se z četností tvarů slov opsat nedají; musí pocházet z něčeho jiného. A text návodu čtenáři od rukopisu poznají, osm z devíti.

Generuje `scripts/archive/gen_e.py recipe` z odstavců jazyka B (volné varianty sloučené: `t` jako `k`, `f` jako `p`, `sh` jako `ch`, `aiin` jako `ain`). Pravidla jsou v ranním updatu; tady jsou tabulky, podle kterých se losuje, a ukázka.

## Zásoba jader

60 nejčastějších jader; číslo je podíl mezi nimi v procentech.

`k` 27.4 `∅` 19.0 `ch` 13.6 `kch` 3.4 `lk` 3.0 `lch` 2.6 `chckh` 1.9 `che` 1.9 `l` 1.9 `pch` 1.7 `r` 1.3 `ched` 1.3 `ke` 1.2 `chek` 1.1 `cheo` 1.0 `ai` 0.9 `checkh` 0.8 `d` 0.8 `ckh` 0.7 `chd` 0.7 `s` 0.6 `chk` 0.6 `o` 0.6 `cho` 0.6 `ked` 0.6 `keo` 0.6 `p` 0.5 `kai` 0.5 `al` 0.5 `keeo` 0.5 `ar` 0.5 `chok` 0.5 `keed` 0.4 `kal` 0.4 `cheek` 0.4 `kech` 0.4 `lkch` 0.3 `kee` 0.3 `chod` 0.3 `cheod` 0.3 `cheeo` 0.3 `kar` 0.3 `ko` 0.3 `cheok` 0.3 `rch` 0.2 `i` 0.2 `chee` 0.2 `alch` 0.2 `lke` 0.2 `alk` 0.2 `ches` 0.2 `kchd` 0.2 `cheos` 0.2 `ek` 0.2 `lche` 0.2 `chees` 0.2 `e` 0.2 `lpch` 0.2 `cph` 0.2 `lo` 0.2

## Koncovka podle jádra (procenta v řádku)

| jádro | `ain` | `edy` | `y` | `ar` | `∅` | `dy` | `al` | `ey` | `eey` | `eedy` | `ol` | `l` | `r` | `or` | `am` | `n` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `k` | 26 | 14 | 6 | 10 | 1 | 0 | 9 | 4 | 11 | 13 | 3 | 0 | 0 | 1 | 2 | 0 |
| `∅` | 30 | 0 | 8 | 14 | 0 | 1 | 9 | 0 | 1 | 1 | 2 | 20 | 10 | 1 | 3 | 0 |
| `ch` | 1 | 39 | 3 | 2 | 0 | 7 | 2 | 19 | 10 | 6 | 6 | 1 | 0 | 2 | 0 | 0 |
| `kch` | 0 | 33 | 13 | 1 | 0 | 26 | 0 | 19 | 2 | 1 | 1 | 0 | 0 | 2 | 0 | 0 |
| `lk` | 27 | 12 | 8 | 9 | 0 | 0 | 4 | 4 | 14 | 17 | 1 | 1 | 0 | 1 | 3 | 0 |
| `lch` | 0 | 46 | 5 | 1 | 0 | 8 | 1 | 23 | 7 | 5 | 0 | 1 | 0 | 1 | 0 | 0 |
| `chckh` | 1 | 7 | 70 | 1 | 0 | 6 | 1 | 12 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| `che` | 2 | 0 | 0 | 12 | 3 | 0 | 9 | 0 | 3 | 0 | 52 | 0 | 0 | 18 | 1 | 0 |
| `l` | 22 | 0 | 18 | 7 | 0 | 12 | 4 | 0 | 1 | 1 | 12 | 1 | 4 | 17 | 3 | 0 |
| `pch` | 0 | 47 | 6 | 1 | 0 | 19 | 1 | 13 | 4 | 2 | 3 | 0 | 0 | 3 | 1 | 0 |
| `r` | 49 | 0 | 8 | 8 | 0 | 0 | 10 | 0 | 0 | 0 | 10 | 1 | 0 | 7 | 7 | 0 |
| `ched` | 34 | 0 | 0 | 22 | 15 | 0 | 17 | 1 | 1 | 0 | 3 | 1 | 0 | 3 | 3 | 0 |
| `ke` | 3 | 0 | 0 | 6 | 0 | 0 | 7 | 0 | 27 | 13 | 32 | 0 | 0 | 10 | 1 | 0 |
| `chek` | 13 | 5 | 46 | 6 | 8 | 0 | 6 | 6 | 3 | 2 | 1 | 0 | 0 | 0 | 2 | 0 |
| ostatní | 16 | 12 | 10 | 8 | 8 | 6 | 6 | 6 | 6 | 5 | 5 | 4 | 3 | 3 | 2 | 1 |
| poslední slovo řádku | 12 | 8 | 23 | 5 | 0 | 9 | 7 | 3 | 2 | 2 | 3 | 3 | 2 | 3 | 17 | 1 |

## Začátek slova podle posledního znaku předchozího slova a prvního znaku jádra (procenta)

`^` = začátek řádku. Jen kombinace s aspoň 40 případy.

| po | před | nic | `o` | `qo` | `d` | `y` | `s` | `q` |
|---|---|---|---|---|---|---|---|---|
| `^` | `a` | 10 | 4 | 1 | 49 | 1 | 35 | 0 |
| `^` | `ch` | 51 | 3 | 0 | 21 | 21 | 4 | 0 |
| `^` | `e` | 36 | 30 | 16 | 10 | 0 | 0 | 8 |
| `^` | `k` | 22 | 18 | 38 | 0 | 21 | 0 | 0 |
| `^` | `l` | 24 | 64 | 10 | 1 | 0 | 0 | 0 |
| `^` | `o` | 7 | 1 | 0 | 13 | 2 | 74 | 2 |
| `^` | `p` | 84 | 2 | 6 | 0 | 8 | 0 | 0 |
| `^` | `r` | 22 | 69 | 10 | 0 | 0 | 0 | 0 |
| `^` | `y` | 85 | 2 | 0 | 8 | 0 | 5 | 0 |
| `d` | `ch` | 92 | 2 | 2 | 3 | 2 | 0 | 0 |
| `d` | `k` | 4 | 31 | 51 | 0 | 13 | 1 | 0 |
| `d` | `l` | 62 | 25 | 8 | 4 | 0 | 0 | 0 |
| `l` | `a` | 40 | 1 | 1 | 51 | 0 | 7 | 0 |
| `l` | `ch` | 99 | 0 | 0 | 0 | 0 | 0 | 0 |
| `l` | `k` | 41 | 32 | 23 | 0 | 4 | 0 | 0 |
| `l` | `l` | 47 | 47 | 4 | 1 | 0 | 0 | 0 |
| `l` | `p` | 40 | 41 | 12 | 0 | 7 | 0 | 0 |
| `l` | `r` | 49 | 51 | 0 | 0 | 0 | 0 | 0 |
| `l` | `y` | 37 | 0 | 0 | 54 | 2 | 7 | 0 |
| `m` | `ch` | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| `n` | `a` | 62 | 1 | 1 | 32 | 0 | 3 | 0 |
| `n` | `ch` | 99 | 0 | 0 | 0 | 1 | 0 | 0 |
| `n` | `d` | 4 | 69 | 17 | 0 | 10 | 0 | 0 |
| `n` | `k` | 3 | 67 | 20 | 0 | 10 | 0 | 0 |
| `n` | `l` | 11 | 85 | 2 | 1 | 1 | 0 | 0 |
| `n` | `o` | 57 | 5 | 2 | 20 | 2 | 11 | 2 |
| `n` | `p` | 10 | 74 | 8 | 0 | 8 | 0 | 0 |
| `n` | `r` | 9 | 91 | 0 | 0 | 0 | 0 | 0 |
| `n` | `y` | 70 | 2 | 0 | 21 | 0 | 5 | 2 |
| `o` | `a` | 47 | 0 | 1 | 47 | 0 | 4 | 0 |
| `o` | `ch` | 95 | 0 | 0 | 2 | 0 | 2 | 0 |
| `o` | `k` | 50 | 16 | 30 | 1 | 2 | 1 | 0 |
| `o` | `l` | 93 | 6 | 1 | 1 | 0 | 0 | 0 |
| `o` | `r` | 91 | 9 | 0 | 0 | 0 | 0 | 0 |
| `r` | `a` | 93 | 0 | 0 | 5 | 0 | 1 | 0 |
| `r` | `ch` | 99 | 1 | 0 | 0 | 0 | 0 | 0 |
| `r` | `k` | 8 | 63 | 18 | 0 | 10 | 0 | 0 |
| `r` | `l` | 15 | 82 | 2 | 0 | 1 | 0 | 0 |
| `r` | `p` | 16 | 61 | 18 | 0 | 6 | 0 | 0 |
| `r` | `r` | 12 | 87 | 1 | 0 | 0 | 0 | 0 |
| `s` | `a` | 96 | 2 | 0 | 1 | 0 | 1 | 0 |
| `s` | `ch` | 99 | 1 | 0 | 0 | 0 | 0 | 0 |
| `s` | `k` | 9 | 53 | 23 | 0 | 15 | 0 | 0 |
| `s` | `l` | 25 | 73 | 2 | 0 | 0 | 0 | 0 |
| `y` | `a` | 14 | 1 | 2 | 68 | 0 | 14 | 1 |
| `y` | `ch` | 96 | 1 | 1 | 2 | 0 | 1 | 0 |
| `y` | `ckh` | 46 | 8 | 35 | 0 | 0 | 1 | 10 |
| `y` | `d` | 5 | 32 | 62 | 0 | 0 | 1 | 0 |
| `y` | `e` | 11 | 9 | 42 | 8 | 0 | 0 | 30 |
| `y` | `k` | 12 | 28 | 56 | 0 | 4 | 0 | 0 |
| `y` | `l` | 60 | 26 | 13 | 1 | 0 | 0 | 0 |
| `y` | `o` | 6 | 1 | 6 | 43 | 1 | 30 | 13 |
| `y` | `p` | 28 | 32 | 32 | 0 | 6 | 1 | 0 |
| `y` | `r` | 66 | 29 | 4 | 0 | 0 | 0 | 0 |
| `y` | `s` | 70 | 16 | 8 | 0 | 2 | 0 | 4 |
| `y` | `y` | 6 | 3 | 4 | 85 | 0 | 1 | 2 |

## Jak dobře sedí první znak slova po posledním znaku předchozího (násobek náhody)

| po \ první znak | `k` | `ch` | `o` | `a` | `d` | `e` | `l` | `r` | `s` | `y` | `p` | `ckh` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `a` | 0.4 | 0.3 | 0.0 | 1.5 | 0.0 | 0.0 | 1.7 | 7.7 | 6.5 | 0.0 | 1.1 | 0.0 |
| `ch` | 1.0 | 0.2 | 7.0 | 1.8 | 0.0 | 0.0 | 0.3 | 1.2 | 15.7 | 3.2 | 2.8 | 0.0 |
| `d` | 1.1 | 0.7 | 1.3 | 1.0 | 1.6 | 0.6 | 1.2 | 0.6 | 0.6 | 2.1 | 1.4 | 0.8 |
| `e` | 1.2 | 0.3 | 1.8 | 1.5 | 4.7 | 0.0 | 1.1 | 0.0 | 8.2 | 1.7 | 0.7 | 0.0 |
| `k` | 0.6 | 1.7 | 1.0 | 1.1 | 0.0 | 2.3 | 0.4 | 1.4 | 0.0 | 2.9 | 0.4 | 0.0 |
| `l` | 0.9 | 1.3 | 0.7 | 0.8 | 0.7 | 1.0 | 1.0 | 1.0 | 1.5 | 1.1 | 0.6 | 0.8 |
| `m` | 0.9 | 1.5 | 1.5 | 0.5 | 1.9 | 0.0 | 0.7 | 1.0 | 1.7 | 1.4 | 0.6 | 1.2 |
| `n` | 0.8 | 1.6 | 1.0 | 0.8 | 1.4 | 0.6 | 0.8 | 0.5 | 0.6 | 1.2 | 0.7 | 1.2 |
| `o` | 0.6 | 0.3 | 0.8 | 1.1 | 1.0 | 0.7 | 2.6 | 3.0 | 3.3 | 1.5 | 1.0 | 3.0 |
| `p` | 0.2 | 2.1 | 0.0 | 1.8 | 0.0 | 3.4 | 0.3 | 0.0 | 0.0 | 2.7 | 1.2 | 0.0 |
| `r` | 0.6 | 1.2 | 0.5 | 2.2 | 0.9 | 0.9 | 0.8 | 1.0 | 0.4 | 0.9 | 0.9 | 0.7 |
| `s` | 0.4 | 0.7 | 0.7 | 3.7 | 1.9 | 0.6 | 0.9 | 1.0 | 1.9 | 0.5 | 0.4 | 0.5 |
| `y` | 1.3 | 0.7 | 1.2 | 0.6 | 0.9 | 1.3 | 1.1 | 1.1 | 1.0 | 0.8 | 1.3 | 1.0 |

## První řádek odstavce

Gallows před prvním slovem: `p` 66 %, `k` 34 %. Uvnitř prvního řádku se `k` v jádru píše jako `p` s šancí 26 %.

## Ukázka: vlevo rukopis (první odstavce B), vpravo návod

```
pcheoky odair qoy opchod chypchey ypchedy ain chopo chephdy            | peey chdar ain qokeey qopchdy qopchdy kody qokalr aiy
dchey adeeody ykeckhey chedy ykedy dy checkhedy ls                     | kedy qolcheedy okeey qckhain dain olchedy cheey lkedy
oain chckhy ckhedy oloy ykeedy olchedy dal y cheey s ain s             | chckhey lchedy kain ykeeey qokain olchedy dair ain olkedy qokeeey rain okchedy
qokedy cheos ykedy qokedy ykedy chekedy dain odam s aldy               | qokeeey qokal keeey kar chedain qokleey qoko ain qokchedy ykody
sain chedy eedy eedy s chy dain ckhedy qokeedy qokedy ckhey            | olkol lain qokody qokeeey oko lkainokody oky qokchedy eey qoko
rchedy qokedy                                                          | qokar ain

pcho qokedy dar cheo ypchseds s ain cha p chedypchy dalchedy sar       | pain dain odain okedain qokair olain oky qokleoey keey qo lain char
dain chedy qokeedy qokeedar s ok ol ykedy qokeedy qokedy               | ekain okar cheedy oky chedy okeey qokain okeedy ykeeey qolkedy
kcheochy dchdy okedy chckhy s dy dy ykeechy okeedy cheky               | pchol okain okain okeey cheol keey olchey qokar okey dain
chese ain cheos cheody okal                                            | lkedy qokeody okeedy kain okchain

pchedar qodary dain pcheeky s air chedy ypchedy ypchdy qopy chdy       | pain ypchedy lkain okedy qokeeo lcheol orchedy qokeey qokeey qokain cphedy
sarair chekedy qokedy okedy sar y ekedy qokedy or aihe alys chedy      | salkain olain chody okeedy qokeey qokar yol qokeey rcheey dal rcheey qokedy
pchdar opar dar cheeol opchdy okedy odar chedy ykedy okchdy g          | olkedy qokeey rcheey okeeody qolkedy qokcheey okeey qokchedy lchedy qokar chedyg
yckheody qokedy deey saldy okedor or cheos orain okeo chekain          | okain okeeey qokeedal okeey okain alkain kchedy qokar okain alkain
deeol cheody qokeedy qokody qokedy qokedy opchedy opchy chs ar         | qokedy qokain qokain odain okeey ykeey qoky qodain okchdy chy
koeedy keody chedy dar chedy sches or cheeky dar chey cheky ykeedy     | ykain okar okchdy chey qokary okchedy okar okeeol cheodyokchedy rain olchey
pchedy dar cheoek chy sair chees odain chkeeey ykey cheey              | kedy qokain ain okain chechdain qokchedy lchedy olchey qokalqokeey
kchedy okeeos cheeos ysain okcheey keody s ain cheeos qokes ory        | odain ain dain okain chedy chechdain ykal chechdain okain chekedy qokeey
ycheey okechy chody pechy kodydy                                       | sal chey qokear okody qokain

keedey qopchedy chee s ain chepakeo                                    | kain checphy kain ykody qokaldy qokody
dcheey dain okeedy qokees s ain chekeey qep                            | chdy qokody qokody qokchedy chedy rain checkhy rain
qokeey chey dain qokeey sair chekey s ain                              | qokeey qokeedy dain odar orain qokeedy chedy orain
qokar chy dar lo r ar cheey keeol chedy qokey                          | orain okain orain alkal qokcheey okchdy qokain chedy dalkal kcheey
dain cheeody qokeor                                                    | qokedycheol chedy

```

