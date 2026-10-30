# Slovo jako dva kotouče a počítadlo

> !! **Kandidát.** Slovo rukopisu jde rozřezat na deset drobných míst, ale ta místa nejsou volná. Chová se jako tři větší části: přední kus, počet `e` a zadní kus. Přední kus má kolem sedmnácti běžných nastavení, zadní kolem patnácti, počet `e` tři. Ani tyhle tři části ale nejsou nezávislé: přední kus sdílí se zadním 0,56 až 0,74 bitu. Dva kotouče po sedmnácti polohách a malé počítadlo jsou proto popis tvaru slova, ne doklad pomůcky.

*Pozorování, 2. 10. 2026. Zadání RemoteFox: [je slovo řada malých kroužků, z nichž každý má pár poloh](../archiv/EXPERIMENTY_do_2026-10-29.md#je-slovo-rada-malych-krouzku-z-nichz-kazdy-ma-par-poloh)? Měřeno na textu odstavců [rukou 1, 2 a 3](../../PISARI.md) v přepisu `data/ZL3b-n.txt`. Skript `scripts/archive/analysis/slot_rings.py`, výpisy `data/results/2026-10-02_slot_rings/slot_rings_run.txt` (deset míst, sousední slova, okraje řádku, f49v) a `data/results/2026-10-02_slot_pieces/slot_pieces_run.txt` (přední a zadní kus). Šifra postavená na výsledku je v `docs/hypotezy_agenti/mechanismus.md`, oddíl M7.*

Spuštění z adresáře `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/archive/analysis/slot_rings.py` (všechno) nebo s argumentem `pieces` (jen přední a zadní kus).

## Shrnutí

1. **Deset míst, na každém je nejčastější „nic“** (až na místo a/o u ruky 1). Vzorec pokryje 78 %, 75 % a 69 % slov rukou 1, 2 a 3.
2. **Místa nejsou volná.** Slovo nese 7,8 až 8,5 bitu; deset volných míst by dalo 12,5 až 13,1. Zadní místa jsou mezi sebou svázaná 0,3 až 0,66 bitu, přední 0,27 až 0,40.
3. **Tři části místo deseti.** Přední kus (začátek, lavice, vysoký znak, druhá lavice), počet `e`, zadní kus (a/o, počet `i`, `d`, koncový znak, `y`). Přes všechny tři ruce má přední kus 17 nastavení nad 1 % slov a zadní 15; na 90 % slov stačí 27 předních a 14 zadních.
4. **Číslo 17 závisí na prahu a na ruce.** Nad 0,5 % je předních kusů 29, nad 2 % jich je 11. U ruky 1 je nad 1 % předních kusů 24, u ruky 2 jich je 17, u ruky 3 jich je 15.
5. **Ani tři části nejsou nezávislé.** Přední kus sdílí se zadním 0,56 až 0,74 bitu nad zamícháním uvnitř stránky, počet `e` s každým z nich 0,12 až 0,49. Tři volné části by daly 9,5 až 9,9 bitu, slovo nese 7,8 až 8,5.
6. **Mezi slovy** je vazba slabá a jde jedním směrem: zadní místa slova říkají něco o začátku dalšího slova (0,12 až 0,14 bitu u rukou 2 a 3, u ruky 1 jen 0,02).
7. **Co neplatí:** počty `e` a `i` mezi sousedními slovy nekrokují; značka na okraji f49v neříká, které místo slova je v jejím řádku rušné; malé hranaté kroužky o 2, 3 a 6 stranách vazby mezi místy nepotvrdily.

## Deset míst

Slovo se čte zleva doprava tímhle vzorcem; každé místo může zůstat prázdné:

```
začátek   lavice   vysoký znak             lavice 2   počet e    a/o   počet i     d   koncový znak   y
qo o q    ch sh    k t p f                 ch sh      e ee eee   o a   i ii iii    d   n r l m s      y
d y s              ckh cth cph cfh
```

Slov, která do vzorce padnou: ruka 1 77,8 % z 10 481, ruka 2 74,8 % z 10 806, ruka 3 69,2 % z 11 703. Zbytek jsou slova s jiným pořadím znaků (například `l` nebo `r` uprostřed) a měření je vynechává.

Podíly možností na každém místě (ze slov, která do vzorce padnou); „bity“ říkají, kolik místo nese:

| místo | ruka 1 | bity | ruka 2 | bity | ruka 3 | bity |
|---|---|---|---|---|---|---|
| začátek | nic 45 %, `d` 17 %, `o` 16 %, `qo` 11 %, `y` 6 %, `s` 5 % | 2,21 | nic 36 %, `qo` 23 %, `o` 21 %, `d` 9 %, `y` 6 %, `s` 4 % | 2,25 | nic 42 %, `o` 25 %, `qo` 21 %, `d` 6 %, `y` 5 %, `s` 2 % | 2,07 |
| lavice | nic 70 %, `ch` 20 %, `sh` 10 % | 1,16 | nic 75 %, `ch` 14 %, `sh` 11 % | 1,05 | nic 75 %, `ch` 16 %, `sh` 9 % | 1,05 |
| vysoký znak | nic 58 %, `k` 18 %, `t` 12 %, `cth` 5 %, `ckh` 3 %, `p` 2 % | 1,86 | nic 50 %, `k` 28 %, `t` 14 %, `p` 3 %, `ckh` 2 %, `cth` 1 % | 1,84 | nic 47 %, `k` 28 %, `t` 18 %, `p` 4 %, `ckh` 2 %, `cth` 1 % | 1,89 |
| lavice 2 | nic 88 %, `ch` 10 %, `sh` 2 % | 0,60 | nic 93 %, `ch` 5 %, `sh` 1 % | 0,40 | nic 92 %, `ch` 7 %, `sh` 1 % | 0,45 |
| počet e | nic 78 %, `e` 16 %, `ee` 6 %, `eee` 1 % | 1,00 | nic 61 %, `e` 27 %, `ee` 11 %, `eee` 1 % | 1,34 | nic 59 %, `e` 24 %, `ee` 16 %, `eee` 1 % | 1,46 |
| a/o | `o` 41 %, nic 35 %, `a` 24 % | 1,55 | nic 58 %, `a` 32 %, `o` 10 % | 1,31 | nic 47 %, `a` 39 %, `o` 15 % | 1,45 |
| počet i | nic 84 %, `ii` 13 %, `i` 3 % | 0,79 | nic 84 %, `ii` 9 %, `i` 7 %, `iii` 1 % | 0,83 | nic 79 %, `ii` 12 %, `i` 9 %, `iii` 1 % | 0,99 |
| d | nic 94 %, `d` 6 % | 0,32 | nic 71 %, `d` 29 % | 0,86 | nic 78 %, `d` 22 % | 0,76 |
| koncový znak | nic 40 %, `l` 21 %, `r` 18 %, `n` 16 %, `s` 3 %, `m` 3 % | 2,14 | nic 50 %, `l` 18 %, `n` 15 %, `r` 14 %, `s` 2 %, `m` 1 % | 1,94 | nic 46 %, `n` 18 %, `l` 17 %, `r` 15 %, `m` 2 %, `s` 2 % | 2,04 |
| y | nic 71 %, `y` 29 % | 0,87 | nic 53 %, `y` 47 % | 1,00 | nic 59 %, `y` 41 % | 0,97 |

Počet možností nad 2 % slov je po místech 6, 3, 5 (u ruky 3 jen 4), 2, 3, 3, 3, 2, 6 (u ruky 2 jen 4), 2. Kdyby šla místa nastavit nezávisle, vyšlo by 77 760 až 116 640 nastavení. Ruce jich používají 1 317, 935 a 1 169.

| | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| bitů na slovo, jak je v textu | 8,46 | 7,82 | 8,34 |
| bitů, kdyby bylo deset míst volných | 12,50 | 12,83 | 13,13 |
| různých nastavení v textu | 1 317 | 935 | 1 169 |

## Která místa jsou svázaná

Kolik bitů sdílejí dvě místa téhož slova, nad tímtéž textem se zamíchanými hodnotami uvnitř stránky. Osm nejsilnějších vazeb každé ruky:

| vazba | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| a/o a koncový znak | 0,588 | 0,645 | 0,663 |
| počet i a koncový znak | 0,524 | 0,563 | 0,606 |
| koncový znak a y | 0,402 | 0,662 | 0,590 |
| a/o a y | 0,283 | 0,414 | 0,419 |
| začátek a vysoký znak | 0,359 | 0,401 | 0,401 |
| a/o a počet i | 0,312 | mimo osm nejsilnějších | 0,311 |
| začátek a lavice | 0,266 | 0,347 | mimo osm nejsilnějších |
| počet e a koncový znak | mimo osm nejsilnějších | 0,368 | 0,370 |
| d a koncový znak | mimo osm nejsilnějších | 0,368 | mimo osm nejsilnějších |
| vysoký znak a lavice 2 | 0,227 | mimo osm nejsilnějších | mimo osm nejsilnějších |
| počet e a a/o | mimo osm nejsilnějších | mimo osm nejsilnějších | 0,300 |

Vazby se dělí na dvě skupiny. Zadní místa (a/o, počet i, d, koncový znak, y) drží pohromadě 0,3 až 0,66 bitu: `aiin`, `ol`, `dy` jsou hotové kusy, ne tři nezávislé volby. Přední místa (začátek, lavice, vysoký znak) drží 0,27 až 0,40 bitu: `qo` stojí skoro jen před vysokým znakem. Počet `e` stojí mezi nimi a u rukou 2 a 3 se váže na koncový znak (0,37).

## Přední kus a zadní kus

Přední kus je to, co stojí před `e`: začátek, lavice, vysoký znak, druhá lavice dohromady (`qok`, `ch`, `otch`). Zadní kus je všechno za `e`: a/o, počet i, `d`, koncový znak, `y` dohromady (`aiin`, `dy`, `ol`). Podíly jsou ze slov, která padnou do vzorce: 8 152, 8 086 a 8 096 slov u rukou 1, 2, 3, dohromady 24 334.

### Dvacet nejčastějších předních kusů

| pořadí | ruka 1 | ruka 2 | ruka 3 | všechny tři |
|---|---|---|---|---|
| 1 | `ch` 15,5 % | `qok` 15,0 % | `ch` 12,6 % | `ch` 12,7 % |
| 2 | `d` 15,2 % | `ch` 9,9 % | `qok` 12,1 % | `qok` 10,2 % |
| 3 | `sh` 8,6 % | `sh` 9,1 % | nic 11,0 % | `d` 9,4 % |
| 4 | `o` 4,7 % | `d` 8,4 % | `ot` 8,4 % | `sh` 8,3 % |
| 5 | `s` 4,6 % | `o` 7,3 % | `ok` 8,3 % | nic 6,9 % |
| 6 | `ok` 4,5 % | nic 6,5 % | `sh` 7,1 % | `ok` 6,3 % |
| 7 | `cth` 4,5 % | `ok` 6,2 % | `d` 4,7 % | `o` 5,5 % |
| 8 | `qok` 3,8 % | `ot` 4,9 % | `o` 4,5 % | `ot` 5,3 % |
| 9 | nic 3,3 % | `qot` 3,8 % | `qot` 3,8 % | `s` 3,4 % |
| 10 | `ot` 2,6 % | `s` 3,6 % | `k` 3,1 % | `qot` 3,1 % |
| 11 | `k` 2,5 % | `k` 2,4 % | `s` 2,1 % | `k` 2,7 % |
| 12 | `qot` 1,7 % | `qo` 2,3 % | `t` 1,7 % | `cth` 1,7 % |
| 13 | `ckh` 1,6 % | `t` 1,7 % | `qo` 1,5 % | `qo` 1,6 % |
| 14 | `kch` 1,5 % | `yk` 1,6 % | `y` 1,1 % | `t` 1,6 % |
| 15 | `yk` 1,4 % | `yt` 1,5 % | `yk` 1,1 % | `yk` 1,4 % |
| 16 | `dch` 1,4 % | `chckh` 1,3 % | `opch` 1,0 % | `yt` 1,2 % |
| 17 | `qotch` 1,4 % | `y` 1,1 % | `qokch` 1,0 % | `y` 1,1 % |
| 18 | `otch` 1,3 % | `qokch` 0,7 % | `chckh` 0,9 % | `qokch` 1,0 % |
| 19 | `t` 1,3 % | `tch` 0,6 % | `yt` 0,9 % | `chckh` 0,9 % |
| 20 | `y` 1,2 % | `shckh` 0,6 % | `otch` 0,7 % | `otch` 0,9 % |

### Dvacet nejčastějších zadních kusů

| pořadí | ruka 1 | ruka 2 | ruka 3 | všechny tři |
|---|---|---|---|---|
| 1 | `y` 22,2 % | `dy` 26,0 % | `y` 18,3 % | `y` 19,4 % |
| 2 | `ol` 15,8 % | `y` 17,7 % | `dy` 17,5 % | `dy` 14,7 % |
| 3 | `aiin` 11,2 % | `aiin` 8,5 % | `aiin` 11,1 % | `aiin` 10,3 % |
| 4 | `or` 10,6 % | `ar` 7,9 % | `ar` 8,1 % | `ol` 8,5 % |
| 5 | nic 6,0 % | `al` 5,7 % | `al` 6,7 % | `ar` 6,6 % |
| 6 | `o` 5,3 % | `ain` 5,7 % | `ain` 6,0 % | `al` 5,0 % |
| 7 | `ar` 3,9 % | `l` 5,6 % | `ol` 4,9 % | `or` 5,0 % |
| 8 | `ody` 3,8 % | `ol` 4,9 % | `l` 3,5 % | `ain` 4,6 % |
| 9 | `al` 2,5 % | nic 3,0 % | `ody` 2,8 % | nic 3,9 % |
| 10 | `ain` 2,0 % | `r` 2,7 % | nic 2,8 % | `l` 3,7 % |
| 11 | `r` 2,0 % | `or` 2,1 % | `o` 2,7 % | `o` 2,8 % |
| 12 | `l` 1,8 % | `ody` 1,5 % | `or` 2,2 % | `ody` 2,7 % |
| 13 | `os` 1,3 % | `am` 1,3 % | `air` 2,1 % | `r` 2,1 % |
| 14 | `am` 1,3 % | `s` 0,9 % | `am` 1,7 % | `am` 1,5 % |
| 15 | `s` 1,0 % | `d` 0,9 % | `r` 1,7 % | `air` 1,2 % |
| 16 | `oiin` 0,9 % | `air` 0,8 % | `d` 1,1 % | `s` 1,0 % |
| 17 | `od` 0,9 % | `ly` 0,6 % | `s` 0,9 % | `os` 0,8 % |
| 18 | `om` 0,9 % | `aly` 0,6 % | `os` 0,8 % | `d` 0,7 % |
| 19 | `air` 0,8 % | `o` 0,4 % | `aly` 0,7 % | `od` 0,5 % |
| 20 | `dy` 0,6 % | `aiiin` 0,4 % | `aiir` 0,4 % | `aly` 0,5 % |

### Kolik nastavení kus má a jak to závisí na prahu

| | ruka 1 | ruka 2 | ruka 3 | všechny tři |
|---|---|---|---|---|
| přední kus: různých celkem | 119 | 111 | 109 | 147 |
| přední kus: nad 0,5 % slov | 31 | 25 | 27 | 29 |
| přední kus: nad 1 % slov | 24 | 17 | 15 | 17 |
| přední kus: nad 2 % slov | 11 | 12 | 11 | 11 |
| přední kus: kolik stačí na 90 % slov | 28 | 23 | 24 | 27 |
| přední kus: kolik slov pokryje 17 nejčastějších | 78,8 % | 86,6 % | 85,0 % | 82,5 % |
| přední kus: bitů | 4,73 | 4,55 | 4,53 | 4,72 |
| zadní kus: různých celkem | 71 | 59 | 71 | 87 |
| zadní kus: nad 0,5 % slov | 23 | 18 | 19 | 18 |
| zadní kus: nad 1 % slov | 14 | 13 | 16 | 15 |
| zadní kus: nad 2 % slov | 11 | 13 | 13 | 13 |
| zadní kus: kolik stačí na 90 % slov | 15 | 12 | 14 | 14 |
| zadní kus: kolik slov pokryje 17 nejčastějších | 92,5 % | 95,9 % | 94,2 % | 93,7 % |
| zadní kus: bitů | 3,88 | 3,64 | 3,94 | 4,00 |
| počet e: nic, `e`, `ee`, `eee` | 77,6 %, 15,7 %, 6,0 %, 0,7 % | 61,2 %, 27,0 %, 11,3 %, 0,5 % | 58,7 %, 23,6 %, 16,2 %, 1,4 % | 65,8 %, 22,1 %, 11,2 %, 0,9 % |

Co je z tabulky vidět:

- **Zadní kus má ostrý okraj, přední ne.** U zadního kusu se počet nad prahem mění málo (18, 15, 13 pro prahy 0,5 %, 1 %, 2 %) a 17 nejčastějších pokryje 94 % slov. U předního se počet s prahem mění skoro trojnásobně (29, 17, 11) a 17 nejčastějších pokryje jen 82 % slov; za nimi je dlouhý ocas složených kusů (`qokch`, `chckh`, `otch`, `opch`).
- **Číslo 17 u předního kusu je výsledek dvou voleb:** prahu 1 % a sloučení tří rukou. Ruka 1 má nad 1 % předních kusů 24, ruka 3 jich má 15.
- **Ruce se liší hlavně pořadím.** Ruka 1 má vpředu `ch` a `d` a vzadu `y`, `ol`, `aiin`, `or`; ruce 2 a 3 mají vpředu `qok` a vzadu `dy`, které je u ruky 1 až dvacáté (0,6 %).

### Jsou to tři nezávislé části?

Nejsou. Kolik bitů sdílejí dvě části téhož slova; „zamíchané“ je totéž po zamíchání druhé části mezi slovy téže stránky (20 zamíchání), „nad tím“ je rozdíl:

| dvojice | ruka 1 | ruka 2 | ruka 3 | všechny tři |
|---|---|---|---|---|
| přední kus a zadní kus: změřeno | 0,783 | 0,931 | 0,792 | 0,754 |
| přední kus a zadní kus: zamíchané | 0,224 | 0,187 | 0,208 | 0,130 |
| **přední kus a zadní kus: nad tím** | **0,559** | **0,744** | **0,584** | **0,624** |
| přední kus a počet e: změřeno | 0,161 | 0,374 | 0,356 | 0,260 |
| přední kus a počet e: zamíchané | 0,032 | 0,027 | 0,027 | 0,018 |
| **přední kus a počet e: nad tím** | **0,129** | **0,347** | **0,329** | **0,241** |
| počet e a zadní kus: změřeno | 0,142 | 0,503 | 0,501 | 0,369 |
| počet e a zadní kus: zamíchané | 0,018 | 0,015 | 0,019 | 0,014 |
| **počet e a zadní kus: nad tím** | **0,124** | **0,488** | **0,482** | **0,355** |
| bitů na slovo | 8,46 | 7,82 | 8,34 | 8,66 |
| bitů, kdyby byly tři části volné | 9,60 | 9,53 | 9,93 | 10,02 |

Tři části jsou mnohem lepší popis než deset míst: schodek proti volným částem je 1,1 až 1,7 bitu místo 4 až 5. Ale nulový není. Přední kus ví o zadním přes půl bitu, tedy zhruba tolik, kolik o sobě vědí dvě místa uvnitř zadního kusu. Počet `e` je u ruky 1 skoro volný (0,12 a 0,13), u rukou 2 a 3 je svázaný s oběma kusy (0,33 až 0,49).

Číslo „zamíchané“ není nula, protože u tabulky se stovkou řádků a desítkami sloupců vyjde při osmi tisících slov kladná hodnota i z náhody a protože stránky mají každá svou oblibu. Proto se počítá rozdíl.

## Mezi slovy

Kolik bitů říká místo slova o místě dalšího slova téhož řádku, nad zamícháním uvnitř stránky:

| směr | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| koncový znak → začátek dalšího | 0,024 | 0,142 | 0,116 |
| y → začátek dalšího | 0,019 | 0,140 | 0,122 |
| počet e → začátek dalšího | nejvýš 0,011 | 0,107 | 0,077 |
| d → začátek dalšího | nejvýš 0,011 | 0,080 | 0,071 |
| koncový znak → vysoký znak dalšího | 0,029 | 0,077 | 0,060 |
| y → vysoký znak dalšího | 0,021 | 0,072 | 0,064 |

Vazba jde ze zadních míst slova na začátek dalšího slova. U rukou 2 a 3 dělá 0,12 až 0,14 bitu, u ruky 1 jen 0,02. Je to [šev](../../VLASTNOSTI.md#sev-mezi-slovy) známý odjinud (`docs/pozorovani/hranice_slov.md`), tady rozepsaný po místech.

Totéž místo v sousedních slovech se skoro nedrží:

| místo | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| začátek | 0,005 | 0,025 | 0,018 |
| lavice | 0,004 | 0,021 | 0,009 |
| vysoký znak | 0,020 | 0,025 | 0,040 |
| lavice 2 | 0,008 | 0,009 | 0,017 |
| počet e | 0,011 | 0,003 | 0,016 |
| a/o | 0,007 | −0,002 | 0,007 |
| počet i | −0,002 | 0,000 | 0,002 |
| d | 0,001 | 0,009 | 0,014 |
| koncový znak | 0,007 | 0,005 | 0,018 |
| y | 0,007 | 0,001 | 0,011 |

Jediné místo, které se od slova ke slovu drží u všech tří rukou, je vysoký znak (0,02 až 0,04 bitu). Kotouč, který by zůstával stát od slova ke slovu, by dal řádově víc.

## Okraje řádku

První a poslední slovo řádku proti slovům uvnitř (řádky o třech a více slovech). Uvedena jsou místa s největším rozdílem:

| | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| první slovo: začátek obsazený | 77 % proti 50 % | 79 % proti 61 % | 77 % proti 55 % |
| první slovo: další rozdíl | a/o `o` 55 % proti 42 %; vysoký `t` 21 % proti 11 % | a/o `o` 20 % proti 9 %; `y` na konci 40 % proti 48 % | bez vysokého znaku 63 % proti 45 %; `y` na konci 28 % proti 42 % |
| poslední slovo: největší rozdíl | a/o `a` 45 % proti 21 %; začátek `d` 33 % proti 15 % | bez `e` 79 % proti 60 %; bez `d` 84 % proti 70 % | koncové `m` 22 % proti 1 %; bez `e` 78 % proti 57 % |
| prvních slov ve vzorci, mimo vzorec | 1 042, 393 | 857, 347 | 746, 436 |
| posledních slov ve vzorci, mimo vzorec | 962, 473 | 707, 497 | 597, 585 |

První slovo řádku má začátek obsazený u všech rukou v 77 až 79 % (uvnitř řádku 50 až 61 %). Poslední slovo řádku má u ruky 3 koncové `m` ve 22 % (uvnitř 1 %) a u všech rukou méně `e`. Pozor na poslední dva řádky tabulky: slova na okraji padnou do vzorce hůř než slova uvnitř (u posledních slov ruky 3 jen polovina), takže okraj řádku dělá se slovem ještě něco, co těchhle deset míst nepopíše.

## Co neplatí

**Počty nekrokují.** Kdyby počet `e` nebo `i` bylo počítadlo, které se od slova ke slovu posouvá o jednu, sousední slova by se lišila o jednu častěji, než dá náhoda. Neliší:

| | ruka 1 | ruka 2 | ruka 3 |
|---|---|---|---|
| počet e: stejný v sousedních slovech (zamíchané) | 68,1 % (62,2 %) | 48,4 % (45,3 %) | 47,5 % (42,4 %) |
| počet e: o jednu jinde (zamíchané) | 23,4 % (26,8 %) | 38,7 % (39,6 %) | 35,7 % (36,4 %) |
| počet i: stejný (zamíchané) | 72,0 % (72,3 %) | 71,3 % (71,4 %) | 62,5 % (64,0 %) |
| počet i: o jednu jinde (zamíchané) | 5,6 % (5,8 %) | 12,9 % (12,9 %) | 16,0 % (16,0 %) |

Počet `e` se v sousedních slovech o něco častěji opakuje (o 3 až 6 procentních bodů), krok o jednu je spíš vzácnější než náhodný. Počet `i` se chová přesně jako zamíchaný.

**Značka na okraji f49v neříká, které místo je rušné.** Na f49v stojí před každým z 26 řádků jeden znak (`docs/pozorovani/rada_znacek.md`). Kdyby značka říkala, kterým kotoučem se v řádku točí, měla by slova řádku ten znak nést častěji než slova jiných řádků. Podíl slov řádku se znakem značky, vlastní řádek minus ostatní řádky: −0,038. Při značkách zamíchaných mezi řádky vyjde stejně nebo víc 4 029krát z 5 000. Po značkách: pod `o` má znak 67 % slov, v ostatních řádcích taky 67 %; pod `y` 25 % proti 30 %; pod `e` 13 % proti 24 %; pod `r` 0 % proti 14 %; pod `p` 0 % proti 1 %.

![26 znaků ve sloupci před řádky f49v, vyříznuté jednotlivě a očíslované](../../images/cisla/f49v_sloupec_26.jpg)

**Malé hranaté kroužky.**

![deset hranatých kroužků na jedné tyčce nastavených na slovo qokeedy; pod nimi vyznačený přední kus, počet e a zadní kus](../../images/mechanismus/m7_krouzky.svg)

Původní nápad: slovo je řada malých kroužků o 2, 3 a 6 stranách (podle počtu možností na místě: 6, 3, 5, 2, 3, 3, 3, 2, 6, 2), každý se nastaví zvlášť. Počty možností na místech tomu odpovídají, ale vazby ne. Kroužky nastavované zvlášť by daly 12,5 až 13,1 bitu na slovo a desítky tisíc různých nastavení; text má 7,8 až 8,5 bitu a kolem tisíce nastavení. Místa uvnitř předního a uvnitř zadního kusu jsou svázaná 0,3 až 0,66 bitu, tedy tolik, kolik samo nese celé jedno malé místo (lavice 2 nese 0,4 až 0,6 bitu, `d` 0,3 až 0,9). Co vypadá jako pět zadních kroužků, je jeden kus s patnácti polohami.

## Co to říká o pomůcce

Nejúspornější popis, který měření snese: **dva kotouče po zhruba sedmnácti polohách a mezi nimi malé počítadlo se třemi polohami.** Větší kotouč nese přední kusy, menší zadní kusy, počítadlo říká, kolik `e` se napíše mezi ně. Jako věc do ruky jsou to dva pergamenové kotouče a kroužek na jednom čepu:

![dva kotouče po sedmnácti kusech a počítadlo e mezi nimi; zápis slova AQUA po slabikách na dvou arších](../../images/mechanismus/m7_dva_kotouce.svg)

Polohy na obou kotoučích jsou skutečné kusy z rukopisu; rozložení slabik kolem nich je vymyšlené. 17 × 3 × 17 je 867 nastavení; ruce používají 935 až 1 317 různých nastavení deseti míst, tedy stejný řád.

Co tenhle popis drží a co ne:

- **Drží:** velikost. 17 nejčastějších předních kusů, tři počty `e` a 17 nejčastějších zadních kusů pokryjí dohromady většinu slov, která do vzorce padnou (přední 82 %, zadní 94 %, počet `e` do dvou 99 %).
- **Nedrží:** nezávislost. Dva kotouče, které se nastavují každý zvlášť, by neměly sdílet nic. Přední a zadní kus sdílejí 0,56 až 0,74 bitu. Buď se kotouče nenastavují zvlášť, nebo to, co je nastavuje, má samo vnitřní vazbu (jako začátek a konec slabiky), nebo to kotouče nejsou.
- **Nedrží úplně:** okraj. Přední kus nemá ostrý konec u sedmnácti. Čtvrtina slov rukou 1 až 3 do vzorce nepadne vůbec.
- **Čtení zpět:** ze 867 nastavení dá 16 slovo, které jde složit dvojím způsobem (`ol` je nic + `ol` i `o` + `l`; stejně `or`, `os`, `ody`, `dy`, `y`, `o`, `s`), a jedno nastavení (nic, žádné `e`, nic) nenapíše nic. Zbylých 850 se čte jednoznačně.

**Řada sedmnácti značek na f57v.** Druhý prstenec na f57v nese řadu sedmnácti značek čtyřikrát dokola (`docs/pozorovani/rada_znacek.md`, `docs/pozorovani/f57v_kotouc.md`). Sedmnáct poloh kotouče a sedmnáct značek stupnice se nabízí spojit. Opatrně:

![řada sedmnácti značek druhého prstence f57v, všechny čtyři opakování pod sebou](../../images/cisla/f57v_rada_ctyrikrat.jpg)

- Sedmnáct předních kusů vyjde při prahu 1 % na třech rukou dohromady. Při prahu 0,5 % jich je 29, při 2 % jich je 11, u ruky 1 při 1 % jich je 24. Zadních kusů je při prahu 1 % patnáct, ne sedmnáct. Přesná shoda čísla je tedy z poloviny volba prahu.
- Značky na f57v jsou jednotlivé znaky, včetně vzácných, které se v běžných slovech skoro nevyskytují. Přední kusy jsou složené (`qok`, `cth`, `yk`). Řada na f57v tedy přední kusy nevypisuje; nejvýš by mohla číslovat polohy.
- Měření úhlů na f57v ukázalo, že prstence nejsou vůči sobě zarovnané a že čtvrtiny nemají proti stejné značce stejná slova (`docs/pozorovani/f57v_kotouc.md`). To mluví proti tomu, že kresba je nákres téhle pomůcky v jedné poloze.

Co z toho zbývá jako poctivé tvrzení: řád velikosti sedí (kotouč s 15 až 25 polohami je to, co by se na stránku velikosti f57v vešlo a co tvar slova žádá), přesné číslo 17 nic nedokazuje.

**Zkouška šifrou.** Šifra postavená přesně na tomhle (slabika na slovo, začátek slabiky volí přední kus, zbytek slabiky volí počet `e` a zadní kus) je změřená v `docs/hypotezy_agenti/mechanismus.md`, oddíl „[M7. Dva kotouče po sedmnácti a počítadlo e](../hypotezy_agenti/mechanismus.md#m7-dva-kotouce-po-sedmnacti-a-pocitadlo-e)“. Výsledek na 50 textech (`data/results/2026-10-02_cipher_family/cipher_family_run3.txt`, mediány):

| | kotouč otočený jednou za arch | oba kotouče se točí po každém slově | rukopis |
|---|---|---|---|
| návaznost slov (bitů) | 0,277 | 0,003 | 0,005 |
| návaznost jader (bitů) | 0,032 | 0,002 | 0,000 až 0,003 |
| koncovka → další jádro (bitů) | 0,026 | 0,072 | 0,030 až 0,082 |
| čtyři nejčastější jádra | 51 % | 51 % | 45 až 53 % |
| znaků na písmeno vstupu | 1,38 | 1,39 | |
| různých slov na prvních 10 000 slov | 723 | 823 | 2 378 (A), 1 807 (B) |
| různých slov na 20 000 slov | 797 | 855 | 3 290 (B) |
| z různých slov stojí jen jednou (na 20 000 slov) | 8 % | 2 % | 65 až 68 % |
| splněných faktů z 21 | 10 | 9 | |

Podoba s oběma kotouči v pohybu trefí čtyři míry, na kterých dřívější šifry padaly. Padá ale na tom, co je vidět už z počtu 867: slovník je čtyřikrát menší než v rukopisu a skoro žádné slovo nestojí jen jednou. Dva kotouče po sedmnácti a počítadlo tedy popisují tvar běžného slova, ale celý slovník rukopisu nevyrobí. Chybí dlouhý ocas vzácných předních kusů (147 různých, z toho 118 pod 0,5 % slov) a čtvrtina slov, která do vzorce nepadne.

