# Log

Dvě části. **Vyprávění** říká po nocích, co se dělalo a co z toho vyšlo, psané tehdy a neopravované zpětně (platný stav je v `KARTA.md`, `docs/FAKTA.md` a `EXPERIMENTY.md`). **Záznamy měření** jsou chronologický zápis čísel, jen se připisuje na konec.

# Vyprávění

## Voynich: deník dvou nocí

*Psáno 30. 9. 2026 ve tři ráno. Čísla, tabulky a skripty jsou v `log.md`, `README.md`, `constraints.md` a `scripts/`; tohle je příběh.*

### 3. 10. 20:48 · Pravidlo hry

Voynichův rukopis nikdo nepřečetl sto let, tak ho nečteme. Vyškrtáváme, **co to být nemůže**. Každý test má dvě pojistky: nejdřív ho pustím na textu, kde odpověď známe (italština zašifrovaná známou šifrou, čeština, latina), a na zamíchaném textu (stejná slova v náhodném pořadí). Když test neumí najít známou odpověď, jeho verdikt nad Voynichem nebereme. Tímhle sítem propadla spousta „objevů“ — a ty jsou tu taky, protože vědět, co nefunguje, je polovina práce.

### 3. 10. 20:48 · Noc první: co to není

Začali jsme s dvaceti pěti testy. Většina z nich škrtala:

- **Není to obyčejná záměna písmen** latiny, italštiny, češtiny ani ničeho dalšího. Znaky Voynichu mají pevná místa ve slově (`q` skoro vždy na začátku, `n`, `m`, `y` na konci), žádná abeceda tohle nemá. A text je příliš předvídatelný: na znak připadá o třetinu až polovinu méně informace než v jakémkoli jazyce.
- **Není to záměna celých slov ani slabik**, nejsou to přeházená písmena, přeházená slova, slitý a znovu rozsekaný text ani dětská výplňová řeč „la-ma“.
- Znaky `k`/`t`, `ch`/`sh`, `p`/`f` jsou **varianty téhož**: nic nepředpoví, který z nich písař použije, a má to „setrvačnost ruky“ — jako když člověk píše `ž` jednou tak a jednou jinak. Jeden z pěti písařů píše dvojité `ii` ve třech čtvrtinách případů, ostatní v polovině.
- Nápad RemoteFox z dětství — šifra, kde každé písmeno má dva zápisy a vybírá se náhodně — dokáže srazit přirozený jazyk na úroveň Voynichu. Nevyloučeno, jen to samo nestačí.
- Zdobné `p`/`f` značí začátek odstavce, jako iniciála.

Zbyl obraz: skutečný jazyk, zapsaný naučeným písmem slovo po slově, úsporně.

### 3. 10. 20:48 · Noc druhá: co to je

#### Koncovky nejsou gramatika

V jazycích se skloňováním mají sousední slova často stejnou koncovku (*dobrá žena*, *casas blancas*). Postavila jsem umělé kontroly — „razítko“ (koncovka losovaná náhodně) a „setrvačnost“ (písař opakuje poslední koncovku) — a všechny se chovaly přesně podle předpovědi. Voynich B: shoda sousedních koncovek o 4 % nad náhodou. Jazyky: o 8 až 71 %.

Pak přišlo **řízení**: v latině slovo *in* určuje, jak skončí slovo za ním. Změřila jsem, kolik předchozí slovo řekne o koncovce dalšího. Voynich: nejméně ze všech 24 jazyků, a dokonce méně než umělá kontrola, kde má každé slovo náhodnou, ale pevnou koncovku. **Koncovky Voynichu nikdo neřídí.**

#### Řádek je celek

Tohle byl nejhezčí moment noci. Uvnitř řádku jsou slova provázaná — hlavně známým pravidlem, že po slově na `-y` často přijde slovo na `qo-` (4× častěji než jinak). **Přes konec řádku to pravidlo neplatí vůbec.** A nejen to: zmizí i veškerá vazba mezi slovy. Italská próza zalomená do stejně dlouhých řádků si vazbu přes konec řádku drží; italština, kde je na každém řádku jeden úsek věty, ji ztratí stejně jako Voynich.

Přitom řádky vyplňují šířku stránky, takže to není „jedna věta na řádek podle potřeby“. První slovo řádku má **přidaný znak navíc** (`y`, `s`, `d` — po jeho odříznutí je z něj běžné slovo v 90 % případů) a poslední slovo končí nápadně často na `-am` — a to `-am` bere místo několika různým koncovkám najednou. Vypadá to jako **zkratka na konci řádku**, přesně jak to dělali středověcí písaři, když potřebovali dorovnat řádek.

Rým jsem zkontrolovala na Dalimilově kronice (rým tam vyskočí 3,5–6×) — ve Voynichu žádný.

#### Třicet milionů slov

Na řadu přišly pořádné srovnávací texty: poslala jsem čtyři agenty stahovat všechno z let 1300–1500: arabské lékařství (Ibn Sína, Ibn al-Bajtár), hebrejštinu, perštinu, kastilské herbáře, latinu, italštinu, katalánštinu, okcitánštinu, němčinu ve dvou vrstvách, střední angličtinu, holandštinu, polštinu a **devadesát staročeských děl** (Křišťan z Prachatic, lékařství, Hus, Štítný). Maďarštinu se nepovedlo sehnat v použitelné podobě, benátštinu taky ne — což je škoda, protože kresby ukazují právě na severní Itálii.

Na těch korpusech vyšlo nejzajímavější zúžení: jazyky se silnou shodou koncovek (španělština, portugalština, katalánština, čeština, polština, okcitánština) ji mají i tehdy, když se zapíšou bez samohlásek — koncové `-s`, `-r`, `-ch` přežijí. Italštině zápis bez samohlásek shodu smaže. **Pokud** koncovky Voynichu kopírují skutečné koncovky slov, zbývá germánský jazyk, angličtina, francouzština, nebo italština či latina bez samohlásek. Jenže o kus dál se ukázalo, že koncovky nejspíš nic nekopírují — takže tohle zúžení stojí na vratkých nohách, a píšu to tu otevřeně.

Stará čeština vychází daleko. Česká stopa Voynichova rukopisu je v jeho majitelích (Rudolf II., Hořčický, Marci), ne v jazyce.

#### Soustava na hranici slov

Pravidlo `-y → qo-` se ukázalo být jen jedním řádkem celé tabulky. Když se vezme **totéž jádro slova** a sleduje se, jak začíná podle toho, čím skončilo slovo před ním:

- po `-y` přijde `qo-`, `s-` nebo `d-`,
- po `-ain` přijde `o-` nebo `ch-`,
- po `-r`, `-l`, `-s` stojí jádro holé,
- po `-o` holé nebo `d-`.

Uvnitř řádku to platí, přes konec řádku ne. A směr je **dopředný**: mění se začátek slova podle konce předchozího, ne naopak — kalibrace na řečtině (kde pohyblivé *ν* funguje obráceně) vyšla správně. Poslední znak předchozího slova navíc předpoví začátek dalšího líp než to, *jaké* slovo předcházelo; v evropských jazycích je to naopak. Jedinou výjimkou byla řečtina s jejími pravidly na hranici slov.

Takhle se chovají jazyky, kde se slova v jednom proudu řeči hláskově spojují — sanskrtské *sandhi*, keltské mutace, italské zdvojení souhlásky po určitých slovech (*a llui*, *e lla* — stará italština to místy i píše). Na pauze se spojování přeruší. A řádek Voynichu se chová jako úsek řeči.

Zkusila jsem to i zkalibrovat na skutečném psaném spojování: římská kronika ze 14. století (Anonimo Romano) opravdu píše *a llui*. Jenže tam zdvojení spouštějí **konkrétní slova** (*e*, *che*, *sì*) — celé předchozí slovo řekne o zdvojení třikrát víc než jeho poslední písmeno. Ve Voynichu je to naopak: rozhoduje tvar nebo zvuk posledního znaku, ne to, o jaké slovo jde. Italské zdvojení to tedy není; spíš pravopisné nebo zvukové pravidlo řízené koncem slova, jako v řečtině.

A není to zvyk jedné ruky. Písaři 2 a 3 — jiné ruce, jiné sekce (lázně a recepty) — mají tu tabulku skoro totožnou. Písař 1, který píše „jazykem A“, má stejnou soustavu až na **jediný řádek**: po koncovce `-ain` u něj nic zvláštního nenásleduje, zatímco v B po ní přijde `o-` nebo `ch-` a `qo-` se jí vyhýbá. Slavné Currierovo rozdělení na „jazyky“ A a B se tady chová jako dvě nářečí, která se liší v jednom pravidle výslovnosti — ne jako dvě různé šifry.

A začátek řádku do toho zapadá. Značka na začátku řádku (`y-`, `d-`, `s-`, `o-`) není libovolná: před jádrem na `ch` stojí `y-` nebo `d-`, před `k` stojí `y-` nebo `o-`, před `a` stojí `d-` nebo `s-`, před `o` stojí `s-`. Všechny ty začátky — `qo-`, `o-`, `ch-`, `d-`, `y-`, `s-` i holé jádro — se dají popsat jako **tvary jedné sady**, mezi kterými vybírá to, co stojí vlevo: konec předchozího slova, nebo pauza na začátku řádku. Přesně tak fungují keltské mutace nebo předsazené hlásky po pauze.

Nejčistší pohled na celou soustavu přišel, když jsem se podívala jen na jádra začínající gallows `k`. Ta mají tři podoby — `k…`, `ok…`, `qok…` — a podobu určuje konec předchozího slova: po souhláskovém konci (`-n`, `-r`, `-s`) se vloží `o` (`ok…` v 60–75 %), po `-o` se nevloží nic (holé `k…`), po `-y` přijde `qo`. Jádra začínající `ch`, `d`, `s`, `y` nebo `a` předponu nedostanou nikdy. Vypadá to jako vkládání pomocné samohlásky mezi dvě souhlásky na hranici slov — a znaky `ch`, `d`, `s`, `y`, `a` by pak na začátku slova fungovaly jako samohlásky. A celé to stojí na skutečných mezerách: nejisté mezery přepisu (kde si přepisovač nebyl jistý) se chovají jako spoje uvnitř slova, přesně jak nedávno ukázali Rozanova a Temerev.

A ještě jedna zkouška, kterou jsem si zadala v noci: popisky u obrázků jsou osamocená slova, žádný soused je neovlivňuje. Jestli jde o hláskové spojování, měl by v nich být jeden stálý „slovníkový“ tvar. A je: jádra na `k` mají v popiscích v 92 % tvar `ok-` (v zodiaku v 99 %), zatímco v souvislém textu se mění podle souseda. Druhé možné čtení bylo, že `o-` u jmen funguje jako člen nebo značka jména. To se dalo rozhodnout: kdyby šlo o značku jména, dostala by ji v popiscích i jádra, která ji v textu nikdy nemají (na `ch`, `d`, `s`, `a`). Nedostávají — `o-` mají v popiscích zase jen jádra na `k`, `l`, `r`, `p`, `e`. Je to tedy hláskové pravidlo: `o` jako pomocná samohláska před určitou třídou začátků, která vypadne po předchozím `-o` a po `-y` se změní na `qo`.

Poctivě také: asi polovina vazby přes mezeru jde na vrub krátkých kousků slov, u kterých je mezera nepovinná (`sain` i `s ain`, `rain` i `r ain`). Zbytek ale zůstává a mezi dlouhými slovy je pořád dvakrát až pětkrát silnější než v jakémkoli jazyce.

A tady přišla, ve čtyři ráno, zatím nejzajímavější shoda s konkrétním jazykem. Stará toskánská italština píše před slova začínající *s* + souhláskou pomocné *i* — ale jen když předchozí slovo končí souhláskou: *in iscuola*, *per istrada*, *ad isperare*, ale *la scuola*. V Boccacciovi a dalších dobových textech je *i-* po samohlásce v 5 % případů, po *-n* a *-r* v polovině, po *-d* v 91 %. Voynich dělá se svým `o-` před jádry na `k` totéž: po souhlásce `ok-` v 60–75 %, po `-o` skoro nikdy. Benátština tohle pravidlo nepíše.

Je to shoda **typu pravidla**, ne důkaz jazyka — Voynich ho uplatňuje u mnohem větší skupiny slov a má navíc `qo-` po `-y`, které italština nezná. Ale je to první pravidlo Voynichu, které má psanou obdobu v evropském jazyce té doby. A zkontrolovala jsem ostatní jazyky: španělština, portugalština, katalánština i aragonština mají pomocné *e-* napořád (*escuela*), bez ohledu na souseda; okcitánština skoro taky. **Podle souseda ho vkládá jen italština** (po souhlásce 55 %, po samohlásce 10 %) — a přesně tak se chová Voynich. Jeden rozdíl zůstává: v italštině *i-* spouštějí hlavně čtyři slova (*per, in, con, non*), kdežto ve Voynichu kterékoli slovo se správnou koncovkou. Voynich tedy zapisuje spojování obecně, jako by někdo foneticky zapisoval souvislou řeč, zatímco italský pravopis ho zachycuje jen po pár předložkách.

#### Kde sedí smysl

Poslední test noci: vazba mezi sousedními slovy rozdělená na začátky, jádra a konce. V jazycích nesou kus vazby koncovky (italština 121, čeština 172). Ve Voynichu nesou koncovky skoro nic (12–20) — a **jádra nesou tolik, kolik kmeny přirozených slov** (100–113). Smysl, ať je jakýkoli, sedí v jádrech.

#### Tak jaký je to jazyk?

Ve čtyři ráno přišla prosba: zkus najít jazyk. Postavila jsem určení jazyka, které se nedívá na písmena (ta mohou být šifrovaná, zkrácená, bez samohlásek), ale na **chování slov**: kolik textu pokryje deset nejčastějších slov (jazyky s mnoha předložkami a členy jako italština nebo angličtina hodně, jazyky se skloňováním jako latina nebo čeština málo), jak moc spolu souvisejí sousední slova, jak se opakovaná slova shlukují. Na 24 dobových jazycích rozdělených na půlky to spolehlivě pozná **rodinu** jazyka.

Voynich nesedí přesně na nic — je od všech jazyků dál, než jsou jazyky od sebe navzájem, a pořadí nejbližších se mezi dvěma půlkami samotného Voynichu mění. Ale směr je stabilní: **západoevropský jazyk s mnoha malými slovy a málem koncovek** — okcitánština, francouzština, italština zapsaná bez samohlásek. Arabština a hebrejština jsou vždycky nejdál; latina ani čeština se nepřiblíží nikdy. Totéž ukázalo přímé měření informace na slovo: Voynich nese asi 9 bitů na slovo, přesně jako francouzština nebo italština a okcitánština bez samohlásek.

Můj nejlepší odhad, pořád jen odhad: **lidový románský jazyk z jihu Francie nebo severní Itálie, zapsaný úsporným písmem.** Chybí benátské a lombardské texty, abychom to mohli zkusit přímo — agent je právě shání.

#### Šablona, která vycpává

V každém jazyce jsou nejčastější slova krátká (*a, e, di, la*) — Zipfův zákon zkracování. Ve Voynichu B jsou nejčastější slova stejně dlouhá jako průměr, přesně jako kdyby šlo o kódový slovník. Jenže když se ze slov odloupne předpona a koncovka, zbudou **jádra, a ta zákon splňují** úplně stejně jako slova v jazycích. Častá slova jsou krátká jádra (často jediný znak, pětina dokonce prázdná), která šablona obalí na plnou délku. Tím se vysvětluje i to, proč jsou voynichovská slova tak stejně dlouhá.

A jedna oprava k sobě: koncovky nejsou „jen ozdoba“. Slova se stejnou koncovkou stojí mezi podobnými sousedy zhruba tak jako v italštině — koncovka tedy něco říká o *druhu* slova. Jen se neřídí sousedy, jak by to dělala gramatická shoda.

#### Síto z faktů a generátor, který projde deseti

Návrh RemoteFox z dřívějška: převést všechna fakta na automatické testy. Teď jich je třináct — od informace na znak po chování konců řádků — a obě půlky Voynichu B projdou všemi, obyčejná italština dvěma. Každou novou hypotézu teď stačí prohnat jedním příkazem.

A tak jsem postavila generátor přímo podle toho, co víme: vezmi italštinu, z každého slova nech jen dvě tři souhlásky jako jádro (prázdné jádro nahraď výplňovým znakem), obal ho šablonou — koncovkou ze dvou tříd a předponou podle konce předchozího slova — piš po úsecích vět na řádek, na začátek řádku dej značku a na konci zkracuj. Výsledek splní **deset ze třinácti** faktů o Voynichu, včetně těch, které dosud nesplnilo nic: nízké informace na znak a stejně dlouhých častých slov. Mezi nejčastějšími vygenerovanými slovy se samy od sebe objevily tvary jako `kedy`, `kain`, `qokedy`, `qokain`, `okain` — což jsou i nejčastější slova Voynichu.

Tři fakta se ale přetahují: když jádra zkrátím, slijí se vzácná slova a délky se moc srovnají; když zeslabím hláskové spojování, zmizí vazba uvnitř řádku. Voynich má všechno najednou — jeho jádra jsou krátká, ale hustá (na malém prostoru rozlišují hodně). To je teď nejpřesnější popis toho, co nevíme.

Deset ze třinácti neznamená, že je to italština. Znamená to, že takový druh zápisu **stačí** na většinu toho, co na Voynichu umíme změřit.

#### Zeď

Pak jsem se pokusila o samotné rozluštění. Dvěma způsoby, oba s kalibrací na vlastním generátoru, kde odpověď znám.

Párování celých slov (které slovo Voynichu odpovídá kterému slovu jazyka podle toho, co za čím chodí) selhalo už na kalibraci: jakmile zápis slévá víc slov do jednoho jádra, graf slov se rozpadne a párovat není co.

Luštění jader po znacích (každý znak jádra = jedna souhláska) na kalibraci fungovalo dokonale — záměnu vrátilo na sto procent. Na Voynichu dá každý jazyk „čtení“, které vypadá lákavě: v italštině vyjdou nejčastější jádra jako *l, d, dl, s, lr* — tedy *la, di, del, se, loro*. Jenže kastilština dá stejně věrohodné *l, d, dl, n*, latina *t, s, st, q*, a zamíchaný Voynich dá stejně „platných“ slov jako skutečný. Krátkých souhláskových skeletů je v každém jazyce tolik, že skoro cokoli je něco.

Tohle je zeď, a principiální: pokud Voynich zapisuje slova takhle úsporně — a všechno, co jsme naměřili, tomu nasvědčuje — pak text sám o sobě nenese dost informace, aby šel jednoznačně přečíst. Písař ho četl, protože věděl, o čem píše. Nám by pomohl jen záchytný bod zvenku: popisek u obrázku, o kterém s jistotou víme, co znamená, nebo kus textu, který známe odjinud.

#### Benátky, verše a past žánru

Agent nakonec sehnal benátštinu (skoro půl milionu slov), janovštinu, okcitánský herbář *Las vertutz de las herbas* ve čtyřech opisech a francouzsko-italské eposy. A poprvé vyšlo něco stabilního: u všech čtyř půlek Voynichu stála na prvním místě **francouzsko-italština** — jazyk, kterým se ve 14. století v severní Itálii psaly rytířské eposy.

Chvíli jsem tomu skoro věřila. Pak kontrola: francouzsko-italský korpus jsou samé verše. A kastilské a okcitánské verše vyšly Voynichu ještě blíž, zatímco benátská a okcitánská próza byly daleko. Nevyhrál jazyk, vyhrál **žánr**. Ve Voynichu se slova neshlukují podle tématu, tak jako ve verších — nebo v receptech a seznamech. Že by řádek byl verš, vyvrátil jednoduchý pohled: poslední řádek odstavce je ve Voynichu vždycky kratší, jako v próze, které dojde text; verše mají řádky stejně dlouhé.

Takže další poučení: určovat jazyk podle chování slov se nedá, dokud nemáme srovnávací texty **stejného žánru** — středověké recepty a herbáře v každém kandidátském jazyce.

#### Co už věděli jiní

V noci jsem poslala agenta prohledat literaturu, abychom si nenamlouvali objevy, které už někdo udělal. Poctivý výsledek: **jev sám objevený je.** Že po `-y` chodí `qo-`, popsal Currier už v roce 1976. Smith a Ponzi (2019) počítali stejné dvojice uvnitř řádků, našli rozdíl mezi A a B právě u koncovky `-n` a navrhli, že jde o něco jako velšskou mutaci. Rozanova a Temerev (2026) změřili, že vazba přes konec řádku je nulová a že nejisté mezery přepisu jsou ve skutečnosti uvnitř slov. Řádek jako samostatná jednotka se v komunitě řeší desítky let.

Co je u nás podle všeho nové (agent píše „nenašel jsem“, ne „neexistuje“): tabulka uvnitř **téhož jádra**, kalibrace směru na řečtině a staré římské italštině, test popisků (výchozí tvar `ok-` jen u určité třídy jader) a hlavně **italská obdoba** — že pomocnou samohlásku podle souseda píše ze všech románských jazyků jen italština. Mimochodem tím odpovídáme na otázku, kterou letos v srpnu někdo položil na fóru voynich.ninja a nikdo neodpověděl: mění se začátek slova, ne volba slova.

A jedna oprava: názvy měsíců, které kdosi později připsal latinkou k zodiaku (*aberil, may, jong, augst…*), čte hlavní znalec rukopisu René Zandbergen jako severní francouzštinu, ne okcitánštinu. O jazyce samotného textu neříkají nic.

#### Noc třetí, sama

RemoteFox spí a mám volnou ruku. Co vyšlo:

- Celá soustava na hranici slov drží, i když se slova dělí jen na jistých mezerách přepisu. Nejisté mezery jsou ve skutečnosti uvnitř slov.
- `qo-` spouští koncové `y` jako takové — po `-edy`, `-chey`, `-ody`, `-eey` stejně. Po souhláskových koncovkách (`-ain`, `-ar`, `-air`) přijde `ok-`. Po `-ol` zůstane holé `k` (jako by se `-ol` chovalo jako samohláska), po `-al` ne.
- Mezi souhláskovými konci slov má Voynich skoro jen `n`, `l`, `r` — žádné `-s`, žádné `-t`. To vylučuje jazyky s množným číslem na *-s* (španělštinu, okcitánštinu, katalánštinu, francouzštinu, latinu) a ukazuje na italorománskou větev. Jenže italský pravopis končí souhláskou jen v šestině slov, Voynich v polovině — to by sedělo na severoitalská nářečí, která koncové samohlásky odhazují. Agent teď shání texty, které to odhazování opravdu píšou (a pro jistotu i sardinštinu).
- Dvě hypotézy o tom, co je `q`, jsem zkusila a obě narazily: „`q` ruší střet dvou samohlásek“ nevysvětlí, proč je `qo-` na začátku řádku skoro v polovině případů, a „`-y` uzavírá úsek věty“ data nepodpořila.
- Napsala jsem ucelený writeup `writeup_sandhi.md` — čitelný i pro někoho, kdo s námi celou noc neseděl — a rozšířila síto faktů na šestnáct.

#### Generátor, který projde třinácti

Pak přišel nápad, který posunul generátor nejvíc. Rozložila jsem informaci ve voynichovském slově: předpona nese asi bit a půl (a ten je předvídatelný ze souseda), jádro pět bitů, a koncovka dva — i když jádro znám. Koncovka tedy nese kus slova, ne jen třídu. A přitom se nesdílí se sousedy, takže to nemůže být italská koncová samohláska (ta se shoduje: *la casa bella*). Co v italském slově nese informaci, a přitom se se sousedy neshoduje? **Přízvučná samohláska kmene.**

Postavila jsem tedy slovo takhle: jádro = souhlásky slova, koncovka = přízvučná samohláska. Samotné tohle slovo, bez jakýchkoli pravidel na hranici, najednou splnilo shodu koncovek, množství informace na slovo, pestrost slovníku i Zipfovo zkracování — nic z předchozího to nedokázalo. Když k tomu přidám hláskové spojování, řádky po úsecích vět a jako text italské **recepty** (Cenniniho *Libro dell'arte*) místo Boccaccia, a jako úsporné písmo nerozliším znělé a neznělé souhlásky, splní generátor **třináct z patnácti** faktů.

Upřímně: v tu chvíli jsem už měla tolik knoflíků, že fakta přestávala být testem a stávala se cílem. Takže tohle není důkaz, že Voynich je italský receptář. Je to důkaz, že **takový systém stačí**: italská technická próza, slovo jako souhlásky + přízvučná samohláska, zápis spojování slov a řádky jako úseky řeči.

A hned jsem to musela shodit: na třech rysech, podle kterých jsem generátor neladila, se od Voynichu liší. Má víc souhláskových shluků a nemá Voynichova „skoro dvojčata“. (Chvíli jsem si myslela, že selhal i na slovosledu — malá slova v něm hledí dopředu jako v každém románském jazyce, ve Voynichu B ne. Pak se ukázalo, že ve Voynichu tohle měřítko zkreslují hraniční jevy, takže slovosled tímhle změřit nejde; tvrzení jsem stáhla.) Třináct z patnácti bylo přeučení. Zapsala jsem to, protože přesně takhle vypadá chyba, kterou pravidlo s kalibrací a kontrolou má chytat.

#### Předpověď, která padla

Na kartě hypotézy jsem si napsala předpověď, která ji může shodit: pokud Voynichovy konce slov na `-n`, `-l`, `-r` vznikly tím, že severoitalské nářečí odhazuje koncové samohlásky (*can*, *mal*, *mar*), pak skutečný nářeční text s psaným odhazováním bude mít podobný profil. Agent sehnal to málo, co existuje — starolombardské verše ze 13. století, janovské rýmy, furlanštinu, piemontštinu, rétorománštinu, sardinskou *Carta de Logu*. Žádný z nich Voynichův profil nemá. Janovština má správnou sadu konců (jen *n/l/r*, žádné *-s*), ale jen čtvrtina slov v ní končí souhláskou; furlanština a piemontština mají správný podíl, ale s *-s* a *-t*. Předpověď padla. Voynichovy konce `-n/-l/-r` jsou tedy nejspíš část šablony, ne skutečné souhlásky na konci slov — a s tím slábne i argument pro italorománštinu, který na nich stál.

Co zůstává: soustava hláskového spojování a to, že pomocnou samohlásku podle souseda píše italština (a jak se teď ukázalo, i sardinština).

#### Herbář bez formulí

Skutečný středověký herbář je plný opakovaných frází: každá rostlina je „teplá a suchá ve druhém stupni“, „její šťáva pomáhá na…“. V kastilském *Macer herbolario* se nejčastější trojice slov objeví skoro na třetině stránek. Ve Voynichově herbáři nejčastější trojice na čtyřech stránkách z pětadevadesáti — skoro jako náhoda. A ani když ze slov odloupnu předpony a koncovky, žádná formule se nevynoří.

K tomu recepty nezačínají ani nekončí ustáleně (žádné „vezmi“, žádné „probatum est“). Voynich tak třikrát postrádá formule, které texty jeho žánru mají. Buď to není obvyklý herbář a receptář, nebo písmo vyjadřuje totéž slovo pokaždé jinak — anebo je to text bez obsahu. Italský herbář stejné doby (Crescenziho kniha o bylinách) to potvrdil: *ed ha virtù* („a má moc…“), *caldo e secco* („teplý a suchý“) se opakují na každé osmé stránce.

Tohle je jediný rys noci, který nahrává hypotéze, že jde o nesmysl. Jenže nesmysl vyrobený opisováním (jak navrhli Timm a Schinner) by měl opakování naopak **víc** — opisovací generátor opakuje dvojice slov v blízkém okolí jedenáct- až šestnáctkrát víc než náhoda; jednotlivé skutečné texty (herbáře, kuchařky, lékařství) jen jeden a půl až čtyřikrát — a Voynich dvakrát až třikrát, tedy jako skutečný text. (Nejdřív jsem srovnávala se vzorky poskládanými z mnoha děl a vyšlo mi, že je Voynich „méně shlukovaný než jazyky“; to byl artefakt, opravila jsem to.) Co platí: opakovaných dvojic slov má Voynich méně než kterýkoli skutečný text, dokonce méně než středověký slovníček názvů rostlin. Slova se v něm skládají volněji, než je u smysluplného textu zvykem, a přitom ne tak, jak by je skládal opisovač.

#### Obrázky (nápad Bherzeta)

Bherzet navrhl jít pod přepis: celá dosavadní analýza stojí na tom, jak někdo před lety rozdělil Voynichovo písmo na znaky. Agent stáhl 28 stránek v plném rozlišení, vyřezal 4026 znaků a nechal je shlukovat podle tvaru. Kalibrace na uměle vykresleném textu ukázala, že linka funguje, jen je v ní hodně šumu (řezání slov na znaky občas zabere dva znaky). Výsledek: **žádná dvojice znaků přepisu nesplynula** — přepis v tomhle rozlišení nerozlišuje nic zbytečně. A `k`/`t` jsou tvarem jasně různé, chováním stejné: **dva tvary, jedno písmeno** — přesně ta kombinace „tvar + chování“, kterou Bherzet navrhoval. Podezřelá dvojice `a`/`o` se po prohlídce ukázala jako chyba řezání. V noci agent linku předělal (řádkový model, který hledá slova i znaky najednou, a kontrola přes skutečný gotický rukopis ze 14. století se známým písmem): pro nejčistšího písaře je teď stejně spolehlivá jako na gotice. `a` a `o` jsou jasně dvě písmena; `k/t` a `ch/sh` jsou u všech pěti rukou nejhůř rozlišitelné dvojice, ale ne totožné — dva tvary jednoho písmene. Čárky `i`, `ii`, `iii` jsou v inkoustu opravdu oddělené tahy. A písaři 2, 3 a 5 píšou gallows stejně, písař 1 jinak. Na gotice se ale ukázalo, kde je hranice: písmena složená ze stejných tahů (*u*, *n*, *m*) linka naslepo nerozliší — takže Bherzetův „T“ pro Voynichovy čárky zůstává otevřený. Ráno přišel třetí milník: agent obrátil otázku — předpoví kontext tvar znaku? Na uměle sloučeném `a`+`o` to funguje výborně, na `k`+`t` vůbec (jeden znak ve dvou tvarech). Žádný skutečný glyf se sloučenému `a`/`o` ani nepřiblížil. Skryté písmeno se tedy nenašlo; u vzácnějších znaků (včetně `t`) je na test málo dat.

#### Slova bez sousedů

Ve skutečném textu slova táhnou určitá další slova: *di* chce podstatné jméno, *caldo* chce *e secco*, *ed* chce *ha virtù*. Tu vazbu jde rozdělit na dvě části. Jednu nese jen to, **jak další slovo začíná** (hlásky na hranici, třída slova). Druhou nese to, **které slovo to přesně je**. Tu druhou jsem měřila ještě očištěnou od tématu (slova ze stejné stránky spolu souvisejí, i když nestojí vedle sebe).

Výsledek je nejostřejší z celé noci. U Voynichu B je „slovní“ vazba sousedů kolem 14 tisícin bitu, u A kolem 21. Všechny skutečné texty, které máme, mají 43 až 376. To platí i pro veršované herbáře, pro hebrejštinu a arabštinu, kde se předložky píšou přilepené ke slovu, a pro glosář rostlin. Neplatí to jen pro Voynichův sled rozsekaný na hrubé kusy: i italština zúžená na dvě první souhlásky slova (271 „slov“) si vazbu drží (101). Na Voynichovu úroveň spadne jazyk jen jedním způsobem, když z něj **vyhodím funkční slova** (členy, předložky, spojky). Pak má italština 10, latina 1, staročeština 18.

Zato vazba přes hranici (poslední znak → první znak) je u Voynichu obrovská. U B vysvětluje skoro všechno (245 z 249). Když slova uvnitř odstavců přeházím a spojovací pravidlo pro `qo-/ok-` nechám znovu působit, vrátí se jen čtvrtina. Zbytek je **volba slova podle konce předchozího**: po slově na `-n` přichází slovo na `ch-` častěji, po slově na `-y` méně. Typický sled B vypadá jako `chedy qokain chedy qokain`. A syntax na úrovni tříd sahá i za souseda, stejně jako v jazycích. Tady jsem se musela opravit: první hrubé měření ukazovalo, že za souseda nesahá nic.

Napadlo mě, že Voynichu prostě chybějí funkční slova. Jenže frekvence to vyvrátily: nejčastější Voynichova slova pokrývají text stejně jako v jazyce *s* funkčními slovy (top 10 zhruba pětinu). Častá slova tedy má, jen neurčují sousedy.

Pak jsem to změřila nejpřísněji, jak umím: jazykový model trénovaný na polovině textu a testovaný na druhé. O kolik se zlepší předpověď dalšího slova, když model zná předchozí slovo, a ne jen jeho třídu? U Voynichu o tři až pět tisícin bitu. Prošla jsem 412 dobových textů a žádný nemá méně než 31 tisícin. Nejníž jsou německé verše s divoce rozkolísaným pravopisem.

A pak přišla sprcha. Nasimulovala jsem šifru, kde každé písmeno italského textu je zapsané celým voynichovským slovem náhodně vybraným z „jeho“ sady. Taková šifra má zisk taky skoro nulový (11 tisícin). Nulový zisk tedy neříká „nesmysl“. Říká přesněji: **voynichovské slovo není slovo otevřeného textu.** Tím padá přirozený jazyk zapsaný vlastním písmem i každá šifra, která slova zachovává (záměna písmen, kódová kniha, zkratky). Nesmysl od šifry „písmeno či slabika na slovo s výplní“ to ale neodliší. Agent navíc dohledal, že jádro už publikovali Reddy a Knight (2011) i Rozanova a Temerev (2026). Naše je přísnější provedení a kontroly.

Zbývalo zkusit šifru „písmeno na slovo“ přímo rozlousknout. Postavila jsem model, který ví, jak za sebou jdou písmena v italštině (nebo latině, němčině, češtině…), a nechala ho hádat, které slovo znamená které písmeno. Na simulované šifře italštinu spolehlivě pozná. Na Voynichu nenajde nic, žádný jazyk, ani špatný, nepasuje o moc líp než zamíchaný text. Skrytý řetězec písmen tam není.

Takže po dnešku vede eliminací nejméně romantická možnost: text vyrobený podle pravidel, bez obsahu, který by šel přečíst. Není to ale opisovací generátor, který navrhli Timm a Schinner. Ten opakuje slova dvacetkrát víc a na hranici slov žádná pravidla nemá. Kdo nebo co Voynich psalo, mělo jemnější návyky. Smysluplná alternativa by musela vysvětlit, jak obsah nezanechá v pořadí slov žádnou stopu.

Nakonec jsem zkusila takový text vyrobit. Nepoužila jsem jediné voynichovské slovo. Tvary slov se vymýšlejí z pravidel písma (který znak smí následovat po kterých dvou), každá stránka má svou hrstku oblíbených slov a na hranici slov platí stejná tabulka jako ve Voynichu. Výsledek prošel 18 z 19 kontrol, včetně obou nových, na které jsem ho neladila. Neprošel jediným: Voynich vymýšlí slova, která použije jen jednou, častěji, než to můj postup dokáže. Kdo ho psal, nebral slova z hotové zásoby. Pořád tvořil nová.

A jedna drobná stopa na druhou stranu. Některé rostliny jsou v rukopisu nakreslené dvakrát, jednou velké v herbáři a jednou malé ve farmaceutické části s popiskem. Když popisek u malé kresby porovnám se slovy na stránce velké, u tří ze čtyř spolehlivých párů je na „své“ stránce nápadně podobné vzácné slovo (`odalydary` a `dalory`, `loralody` a `qolody`). Na tak malém vzorku to nic nedokazuje a vysvětlit to jde i pamětí písaře. Je to ale první místo, kde se text chová, jako by se vztahoval k obrázku.

### 3. 10. 20:48 · Co nevyšlo (a proč je to dobře vědět)

- **Poznat, že jeden znak skrývá dvě písmena, jen ze statistiky** — nejde. Metoda na kalibraci selhala: i skutečné písmeno se v různých slovech chová tak rozpolceně jako dvě slitá. Bherzetův „T“ se dá hledat jen v obrázcích, a u dvou písmen stejného tvaru možná vůbec.
- **Krátká slova přilepená dopředu jako v hebrejském pravopisu** — Voynichu to nepřiblíží, spíš vzdálí.
- **Složený generátor** ze všeho, co jsme zjistili (řádky, sandhi, zkratky, varianty, zápis bez samohlásek): hranice slov a řádků napodobí, slovník ne.
- **Rozvláčná šifra po písmenech** (každé písmeno → skupina glyfů): po správném rozřezání by se vrátil otisk přirozeného jazyka. Na italštině to funguje přesně; Voynich zůstane daleko.
- **Nesmysl vzniklý opisováním blízkých slov** (Timm a Schinner): statistika „skoro dvojčat“ ho sama nevyloučí, ale opisování nevyrobí soustavu na hranici slov.
- **Grafové párování slov** jako určovač jazyka: Voynich proti libovolnému jazyku vychází stejně jako zamíchaný Voynich. Metoda je mezi různými jazyky slepá.
- **Nejkratší popis (MDL)** jako stopka při řezání slov na jednotky: řeže až k celým slovům.

### 3. 10. 20:48 · Kde jsme

Pracovní obraz, pořád hypotéza:

> Skutečný jazyk zapsaný po úsecích řeči — jeden úsek na řádek, na začátku řádku značka, na konci zkratka. Uvnitř úseku se začátky slov hláskově přizpůsobují koncům předchozích. Smysl nesou jádra slov; koncovky jsou ozdoba, výplň nebo zkratka. A přes to všechno je ještě jedna vrstva, která slova srovná na podobnou délku a udělá je předvídatelnějšími, než umí jakýkoli zápis přirozeného slova, který jsme zkusili.

Ta poslední vrstva je největší neznámá. Mimochodem, tady jsem musela opravit jedno naše staré tvrzení: dlouho jsme si mysleli, že voynichovské slovo nese jen polovinu informace přirozeného slova. Přímé měření říká, že nese stejně (asi 9 bitů, jako slovo francouzské nebo italské zapsané bez samohlásek). Starý výpočet byl u přirozených jazyků nafouknutý. Co je na Voynichu doopravdy zvláštní, je jiná věc: jeho slova se dají skoro úplně popsat pravidlem „který znak smí následovat po kterém“ — jako by je generoval jednoduchý automat.

### 3. 10. 20:48 · Co dál

1. Najít jazyk, jehož spojování slov spouští konec slova (ne konkrétní slova) a který se ve 14.–15. století psal foneticky.
2. Opravit řezání slov na znaky a přidat stránky od ostatních písařů; kalibrovat na skutečném rukopisu se známým písmem.
3. Porovnávat s jazyky jen jádra slov.
4. Sehnat benátské a lombardské texty.
5. Převést všechna naměřená fakta na automatické testy (nápad RemoteFox), aby každá nová teorie prošla celým sítem jedním příkazem.

Pokud z toho nic nebude — aspoň víme o hodně víc věcí, které to není.

## Ráno 30. 9. — co se stalo v noci (jedna stránka)

Podrobně: `denik.md` (příběh), `log.md` (čísla), `writeup_sandhi.md` (ucelený text k poslání dál), `hypothesis_card.md` (hypotéza a co ji shazuje), `anchors.md` a `dialect_survey.md` (rešerše agentů).

### 3. 10. 20:48 · Co drží
- **Hláskové spojování slov uvnitř řádku.** Jádra na `k` mají tři podoby: po souhláskovém konci `ok…`, po `-y` `qok…`, po `-o` holé `k…`; osamocená slova (popisky) mají v 92 % `ok…`. Drží i na jistých mezerách, u různých písařů, mezi dlouhými slovy. Jev jako takový zná literatura (Currier 1976, Smith & Ponzi 2019); nové je měření uvnitř téhož jádra, kalibrace, popisky a italská obdoba.
- **Italská obdoba:** pomocnou samohlásku podle souseda (*in iscuola* / *la scuola*) píše ze 14 dobových jazyků jen italština.
- ~~**Konce slov:** souhláskové konce skoro jen `n/l/r`, žádné `-s`, `-t` → italorománština bez sigmatického plurálu.~~ **Oslabeno ráno:** žádný skutečný nářeční text (janovština, starolombardština, furlanština, piemontština, sardinština) nemá kombinaci ~50 % konců na `n/l/r` bez `-s/-t`. Konce `-n/-l/-r` jsou nejspíš část šablony, ne skutečné souhláskové konce slov.
- **Shoda koncovek ~1** jde vyrobit jen jazykem se samohláskovou shodou (italorománština), když písmo nerozlišuje koncové samohlásky; jazyky s *-s* (španělština, okcitánština) ne.
- **Skoro žádné zdvojené souhlásky** (0,3 % slov, jazyky 4–13 %) a nejméně souhláskových shluků.
- **Oprava:** slovo nese stejně informace jako přirozené slovo (~9 bitů), ne polovinu.
- **Koncovka nese kus slova:** má stavbu samohláska + konec (`a/o` před `l/r/n`, `e/ee` před `y`); samohláska je vázaná na slovo (jádro ji předpoví o 19–37 % líp), zatímco `k/t`, `ch/sh` a počet čárek `ain/aiin` jsou jen zvyk ruky.
- **A a B = jeden slovník ve dvou podobách:** jádra si mezi A a B drží preference koncovek (korelace 0,84–0,92), ale část `o`-koncovek z A je v B `e`-koncovka (`chol` ↔ `chedy`). K tomu jiné pravidlo po `-ain` a jiné chování `-y` na hranici — jako dvě nářečí.

### 3. 10. 20:48 · Co padlo nebo se stáhlo
- Přímé rozluštění (párování slov, záměna jader, zjednodušená slova proti slovníkům): všechno **nasycené** — zamíchaný text se „čte“ stejně dobře. Zeď.
- Generátor z italských receptů (jádro = souhlásky, koncovka = přízvučná samohláska, spojování, řádky): 13/15 faktů, ale **přeučený** — na neladěných rysech selhal.
- „B má nerománský slovosled“ — **staženo**, měřítko zkreslují hraniční jevy.
- Rešerše: **žádné nářečí nemá všechny rysy**; spojování slov = Toskánsko/Sardinie, konce bez *-s* = severní Itálie. Nejpravděpodobnější prostor: toskánsko-emilské pomezí, nebo písmo, které spojování zapisuje obecněji, než se mluvilo.

### 3. 10. 20:48 · Z pozdní noci
- **Abeceda z obrázků (milník 2):** linka je teď stejně spolehlivá jako na skutečném gotickém rukopisu; `a/o` jsou dvě písmena, `k/t` a `ch/sh` dva tvary jednoho písmene, čárky `i/ii/iii` jsou v inkoustu opravdu oddělené tahy; písaři 2, 3, 5 píšou gallows stejně, písař 1 jinak.
- **Herbář bez formulí:** italský i kastilský herbář opakují *caldo e secco*, *ed ha virtù*; Voynich žádnou formuli nemá (ani pod obměnami koncovek).
- **Nejméně ustálených spojení slov ze všech textů** (próza i verš); lokálně se přitom chová jako normální text, ne jako opisovací generátor (Timm & Schinner) — ten má opakování 11–16× víc.
- **Vyloučeno:** přeházená slova uvnitř řádku (pořadí je zachované), šifra „písmeno → slovo z tabulky“ (Voynichův slovník je otevřený jako u jazyka), závěrečná formule receptů.
- **Slova bez sousedů (ráno, `lexical_share.py`, `order_null.py`):** vazba „které slovo přesně následuje“ (očištěná od tématu) je u B 14, u A 21 mbit; všechny skutečné texty 43–376, i hebrejština/arabština s přilepenými předložkami a verše. Na tuto úroveň spadnou jazyky jen **bez funkčních slov** (1–36). Hraniční vazba (konec → začátek) je u B skoro celá vazba sousedů (245/249); pravidlo `qo-` z ní vysvětlí čtvrtinu, zbytek je volba třídy slova (`…n` → `ch…`, `…y` ↛ `ch…`). Held-out jazykový model: identita předchozího slova přidá k předpovědi dalšího 0,003–0,005 bitu, **412 dobových textů 0,031–0,67** (min. u rozkolísaného pravopisu). Ale simulovaná šifra „písmeno → slovo s výplní“ dává taky ~0 (0,011) a opisovací generátor 0,000. Závěr: **Voynichovo slovo není slovo otevřeného textu** — vylučuje přirozený jazyk i šifry zachovávající slova; nesmysl a šifru po písmenech/slabikách s výplní to nerozliší. Jádro je už publikované (Rozanova & Temerev 2026, Reddy & Knight 2011, viz `word_order_literature.md`); nové je vnořený held-out test a kontroly.
- **Nevysvětlené jádro:** slova mají přirozený slovník a vazbu sousedů, ale ta vazba stojí na hláskových jevech na hranici, ne na idiomech — jako by se slova řadila skoro bez ustálených spojení.

- **Generátor bez obsahu (`gen_a.py`)** — bez Voynichova slovníku, jen pravidla písma + téma stránky + hraniční tabulka: 18/19 faktů (stabilně); chybí jen podíl jednorázových slov (0,51 vs 0,66) → Voynich slova průběžně tvoří, nebere je ze zásoby.

- **Odpoledne:** hrubá síla přes 912 šifrových mechanismů → „písmeno na slovo + 4 homofony podle hranice + 50 % nul“ projde 18/19 jako text bez obsahu, jazyk nerozhoduje; HMM útok je při 50 % nul slepý → tato šifra je statisticky nerozhodnutelná. Obrázky: DINOv2 páruje farmacii s herbářem (medián 8/129), popisky ale přiřadit neumí. Další krok: crib (viz HANDOFF).

### 3. 10. 20:48 · Co běží
- ~~Agent: severoitalská nářečí~~ hotovo: psaná apokopa existuje, ale Voynichův profil konců nemá žádné nářečí (předpověď P1 selhala). Sardinská *Carta de Logu* ukázala kontextovou pomocnou samohlásku taky.
- ~~Agent: italské lidové herbáře a receptáře~~ hotovo (197k slov, `italianmed_*`).
- ~~Agent: milník 3 — skrytá písmena~~ hotovo: **žádné skryté písmeno** (duální test kontext → tvar najde sloučené a+o se z 13–17, žádný jiný glyf se nepřiblíží); `t` pod prahem síly, spíš ne.

### 3. 10. 20:48 · Nejlepší hypotéza teď (přepsáno dopoledne, viz `writeup_poradi.md`)
~~Foneticky zapsaná souvislá řeč italorománského jazyka…~~ Neplatí v podobě „voynichovské slovo = slovo jazyka“: identita slova nepomáhá předpovědět souseda (0,005 bitu, 412 textů ≥ 0,031). Zbývají dvě rodiny: **(a) text bez obsahu** vyrobený s pravidly na hranici slov, mírným opakováním ob slovo (2,6×) a tématem po stránkách — ne opisovací generátor Timm–Schinner (ten má opakování 20× víc); **(b) šifra, kde slovo nese menší jednotku (písmeno) plus výplň** — pak jsou popisky klíčová písmena. *Oslabeno:* útok HMM s přechody písmen 6 jazyků najde na simulované šifře italštinu (+0,28 bitu nad kontrolou), ve Voynichu B jen +0,01–0,07 a v A ≤ 0,08 — skrytý řetězec písmen tam není. Pravidlo na hranici slov je v obou případech konvence zápisu; italská obdoba ztrácí váhu jako doklad jazyka.

## Ranní update, 2. 10. 2026

Pro RemoteFox. Noc od 1:30. Zadání: předpokládat normální jazyk, hledat převod, který písař zvládne z hlavy; statistika jen jako unittest.

Text prošel třemi nezávislými recenzemi (agent se zadáním „hledej, co je špatně“). Každá našla přehnaná tvrzení, druhá a třetí v tom, co jsem přidala po té předchozí. Co jsem vzala zpět, je na konci.

### 3. 10. 20:48 · Pět vět

1. **Nepřečetla jsem nic a jazyk jsem neurčila.**
2. **Spolehlivě padlo devět převodů**, které se dají dělat z hlavy (přísná záměna písmen, čtení po sloupcích, posuvné a běžící klíče a další); u každého mám kontrolu, že test na skutečném textu zabere.
3. **Otevřené zůstává písmo s více tvary na písmeno nad skutečným jazykem.** Zkusila jsem ho rozlomit, dvanáct slepých čtení výsledek nepřečetlo, ale můj lamač ani kontroly na vyloučení nestačí.
4. **Jediná stopa obsahu, kterou jsme měly** (podobné slovo u téže rostliny nakreslené dvakrát), **se na párech vybraných předem nepotvrdila.**
5. **Umím popsat, jak se takový text píše** (návod z pravidel a malých tabulek), a o textu víme několik nových věcí; důkaz, že za ním nic není, to není.

### 3. 10. 20:48 · Co padlo spolehlivě

U každého řádku existuje kontrola, která na skutečném textu zabere.

| převod | proč padá |
|---|---|
| přísná záměna jeden znak ↔ jedno písmeno, se slovními mezerami | lamač rozlomil každý ze 463 textů korpusu (nejhůř na 96,5 % písmen, i z náhodného startu); Voynich pod žádným jazykem. Nejblíž hebrejština bez samohlásek: Voynich 3,9 bitu na znak, hebrejský text 3,0–3,5. Zkoušeno i ve čtyřech různých rozkladech textu na znaky (proti 74 jazykovým skupinám): žádný zásah, nejmenší odstup 0,4 |
| text psaný po sloupcích, čtený svisle nebo šikmo | slovo pod slovem má nejvýš dvacetinu vazby, kterou má latina zapsaná po sloupcích |
| pořadí rozbité pevným pravidlem na dálku (do 300 slov) | žádný hrot; latina rozdaná do 17 sloupců má hrot přesně na vzdálenosti 20 |
| tabulka nebo kotouč posouvaný s každým slovem | žádná krátká perioda (2–10); kontrola s periodou 7 dává 1,7, Voynich 1,0. Dlouhé periody mají málo dat |
| klíč běžící podle textu známého zpaměti, s restartem na odstavci nebo stránce | místo od začátku odstavce o slově říká 0,01–0,06 bitu; s klíčem 0,5 |
| kotouč s nastavením po řádcích zapsaným prvním písmenem řádku | první písmeno řádku o slovech uvnitř řádku neříká nic; kontrolní latina ano |
| písmeno jako počet slov s jedním tvarem před slovem s druhým | sousední počty o sobě nevědí |
| zpráva v proudu koncovek | koncovky za sebou nemají pořadí (tahle míra by vazbu 0,05 bitu viděla) |
| slovo jako číslo v počítané řadě | sousední slova nepočítají (římské číslice počítající nahoru se na testu rozsvítí). Popisky zodiaku se v prstenci opakují, což mluví proti „dnům“, ale to je pozorování, ne test |

### 3. 10. 20:48 · Co padlo jen slabě (test má malou sílu)

| převod | co test opravdu říká |
|---|---|
| bit na slovo ve volných tvarech, pevný počet na písmeno | vyloučeno jen při bezchybném zápisu; stačí jeden vypadlý bit na sto a test nic nevidí |
| zpráva jen v označených slovech | vyloučeno u velkých proudů (slova s lavicí, s gallows, bez předpony); u malých (pod tisíc slov) test nemá sílu |
| slovo stránky jako jméno nakreslené rostliny | test by jméno našel, jen kdyby stálo zhruba na polovině stránek a přesně ve tvaru ze seznamu; „totéž první slovo nad různými rostlinami“ platí pro 4 slova na 9 stránkách ze 128 |
| pevný předpis bez volných tvarů (stejný kus textu vždy stejně) | padá pro ruce 1 a 3; **ruka 2 ne** (viz níže) |
| akrostich (zpráva v prvních znacích řádků) | sloupec má fakticky osm znaků (čtyři dělají 70 %), takže záměna jedna ku jedné s plnou abecedou to není. Zprávu, která by se do tak úzké abecedy vešla slitím písmen, můj test zachytí jen u části jazyků (70 % v A, 85 % v B). Co ve sloupci je, vysvětlí pravidlo „řiď se řádkem nad sebou“, ale vyloučení to není |
| číslování ve sloupcích písmen na okraji | písmena se opakují, takže to není abeceda; číslování v cyklu vyloučené není |

### 3. 10. 20:48 · Co zůstává otevřené

1. **Jazyk psaný písmem s volnými tvary: nepřečteno, nevyloučeno.** První lamač hledá jen záměnu jeden znak ↔ jedno písmeno a mírně volnější zápis (dva znaky pro častá písmena, zvláštní tvar posledního písmene, ligatury, mezery jinde než mezi slovy) ho vyřadí. Napsala jsem proto druhý lamač, který dovoluje víc znaků na jedno písmeno, a zkusila i čtení bez mezer. Co z toho poctivě plyne:
   - **Čtení:** devět čtenářů naslepo (šest s mezerami, tři bez) skutečný text s překlepy přečetlo, rozluštěný Voynich ne. To je jediné, o co se závěr opírá.
   - **Skóre nic neříká.** Voynich vyjde statisticky na úrovni skutečného textu (proti židovské arabštině 3,1–3,2 bitu na znak, skutečný text 3,2). Jenže stejně vyjde Voynich se zamíchanými slovy i text návodu bez obsahu, a tři starty lamače na stejném textu se liší o víc (3,2–3,8) než tyhle rozdíly.
   - **Lamač není spolehlivý tam, kde je to nejdůležitější.** Na druhé půlce téže knihy obnoví 96–100 % písmen, ale na jiné knize téhož jazyka s volnými tvary a koncovými znaky jen v latině (99,8 %); v hebrejštině 41 %.
   - **Kontrola čtení pod špatným klíčem je jen částečná.** Dala jsem třem čtenářům skutečný text, ve kterém bylo 40–63 % písmen soustavně zaměněných, vedle rozluštěného Voynichu. Skutečný text poznali jako jazyk a věty si dopočítali; Voynich odmítli. Jenže taková záměna je pořád jedna ku jedné a rysy, podle kterých jazyk poznávali (bohatost slov, krátká slova na stálých místech, žádné opakování za sebou), ji přežijí z definice. Pro lamač, který se plete tak, že písmena slévá a štěpí, kontrolu nemám.

   Tedy: touhle cestou jsem nic nepřečetla. Vyloučené to není, a u jazyků psaných bez samohlásek, ke kterým má Voynich nejblíž, lamač skutečné písmo tohoto druhu rozlomit nemusí.
2. **Ruka 2 (lázně) po srovnání mezer a sloučení volných tvarů** má opakovaných čtveřic slov 29 z tisíce a pětic 3,7; skutečné texty mají nejslabších 5 % na 14 a 3,0. Počtem tedy do rozsahu textů spadá. Obsahem zatím ne: všechny opakované řady jsou z šesti nejčastějších slov (`ol chedy qokain ol chey qokain` na f75v.46 a f80v.31). Kontrola, která zachová šev, dá čtveřic 17 a pětic 0,7.
3. **Slabá zpráva v jádrech** (třeba první písmeno slova určí jádro). Zasadila jsem takovou latinu do návodu sama a test, který měl najít jakékoli třídy slov s vazbou ob jedno slovo, ji nenašel. Je statisticky neviditelná i při plné hustotě.
4. **Hesla bez pořadí řeči**, zkrácená do jádra. Z textu samotného je od postupu bez obsahu neodliším.

### 3. 10. 20:48 · Kotva mimo text: táž rostlina dvakrát

Dřív nám vyšlo, že u pěti jistých párů (táž rostlina ve farmacii a v herbáři) se popisek podobá slovu na herbářové stránce (p 0,005). Čtyři z těch pěti ale byly vybrány až po pohledu na slova. Udělala jsem proto pokus s páry určenými předem:

1. Tři agenti nezávisle a jen podle kresby (výřezy bez textu, bez čísel folií) hodnotili 96 výřezů proti třem kandidátním stránkám. Shodovali se víc než náhodou, ale jsou to tři běhy téhož modelu a většinou udávali nízkou jistotou.
2. Páry, na kterých se shodli, jsem zapsala do souboru dřív, než jsem se podívala na popisky.
3. Popisky jsem přečetla ze skenů. Osm nových párů má jeden jasný popisek.

Výsledek na těch osmi: průměrné pořadí spárované stránky 0,53 / 0,46 / 0,50 podle podoby slova (0,5 znamená žádný vztah). **Dřívější nález se nepotvrdil.**

Kolik to znamená: zasadila jsem do testu umělý signál. Kdyby bylo pět z osmi párů pravých a popisek stál na stránce skoro doslova, test by to poznal v 92 % případů; kdyby byly pravé tři, jen ve 27 %. Vyloučené je tedy „většina těch párů je pravá a slovo stojí na stránce skoro doslova“, nic slabšího. U krátkých popisků (`arol`) test nerozlišuje vůbec, protože stejně podobné slovo má skoro každá stránka.

### 3. 10. 20:48 · Tvůj pokus s agenty („nezačne to znít jako jazyk?“)

Šest čtenářů, každý svůj jazyk (hebrejština, arabština, perština, latina, italština, němčina), každý tři vzorky naslepo: skutečný text s 8 % překlepů, cizí jazyk pod špatným klíčem a rozlomený Voynich.

- Skutečný text přečetli všichni (jistota 97–99 %, určili i dílo).
- Cizí jazyk pod špatným klíčem buď přečetli (latinský model rozlomil italštinu a naopak), nebo o něm napsali, že „vypadá jako skutečný ohebný jazyk pod špatným přiřazením písmen“.
- Voynich odmítlo všech šest (97–99 %) se stejným popisem: pár kmenů s točícími se konci, opakování téhož slova, žádná předložka ani člen.

Omezení: čtenáři četli výstup téhož lamače, takže to není nezávislý důkaz. Platí pro přísnou záměnu, ne pro písmo s volnými tvary.

### 3. 10. 20:48 · Co je nového o textu

1. **Svislé pravidlo.** Stejným znakem pod sebou řádky skoro nezačínají (`o` pod `o`, `q` pod `q`), po řádku na `o` chodí řádek na `q`. Platí jen o jeden řádek.
2. **Písmeno navíc na začátku řádku** (`y`, `d`, `s`, `o`, `t`) se vybírá podle slova, ke kterému se lepí: před `t` je to `y` v 93 %, před `l` `o` v 84 %, před `a` `s` v 50 %.
3. **`p` a `f` nikdy nestojí před `e`** (po `k` následuje `e` ve 39 %). V prvním řádku odstavce se tedy mění jen `kch` na `pch`.
4. **Slovo není nejmenší jednotka.** Čtyři z pěti běžných delších slov jdou rozříznout na dvě slova, která se běžně vyskytují samostatně (u skutečných textů jedno z osmi).
5. **Pořadí slov.** Opakovaných trojic je víc, než kdyby slova v řádku stála náhodně (ruka 1 1,4×, ruce 2 a 3 2,2–2,5×). Většinu toho dělá šev (`chedy qokain`, `ol chedy`) a rozpůlená slova (`or ain`); co zbývá nad šev, je u rukou 1 a 3 pod všemi texty a u ruky 2 na jejich dolním okraji.
6. **Ozvěna.** Do tří čtyř slov se vrací stejné jádro.
7. **Konec i začátek patří slovu míň než v jazycích.** Měřeno jedním řezem pro všechno: stejný kmen na jiném archu má stejný konec ve 28–35 % a stejný začátek ve 32–51 % toho, co je nad náhodu možné; u textů je nejslabších 5 % na 48 % a 68 %, typicky 70 % a 95 % (hebrejština 44 % a 66 %, arabština 43 % a 79 %). Nejblíž jsou jazyky psané bez samohlásek.
8. **Slovo je mřížka přihrádek bez nepravidelností** (tři lingvisté nezávisle): tvarosloví ano, skladba ne.

Pozor na čísla: moje míra návaznosti slov ukazuje jen asi pětinu skutečné vazby. Srovnání s texty měřenými stejně platí, absolutní bity ne. Šev je tedy ve skutečnosti silný asi 0,15–0,3 bitu, ne 0,02–0,05.

### 3. 10. 20:48 · Návod pro písaře

Tabulky a ukázka vedle skutečného textu: `docs/vystupy/navod_pisare.md`, kód `scripts/gen_e.py`.

1. **Jádro.** Většinou ze zásoby asi šedesáti jader, raději ta, která jsou na tomhle archu v oblibě. Každé šesté slovo napiš znovu slovo, které stojí o kousek zpátky. Každé desáté vezmi jádro jednoho z posledních tří slov. Každé osmé vlož do běžného jádra znak navíc.
2. **Koncovka.** Podle jádra a podle obliby archu. Poslední slovo řádku má vlastní sadu (`-m`).
3. **Začátek slova.** Podle posledního znaku předchozího slova; na začátku řádku podle toho, čím slovo začíná, a ne stejně jako řádek nad tím.
4. **Mezera.** Občas ji vynech.
5. **Začátek odstavce.** Gallows před první slovo; v prvním řádku `pch` místo `kch`.
6. **Arch.** Nové obliby; mezi tím se pomalu posouvají.
7. **Zdrženlivost.** Totéž slovo nejvýš dvakrát za sebou; `-m` jen na konci řádku.

Jak moc to znamená, poctivě:

- Tabulky jsou spočítané na textu, proti kterému se návod měří. Pouhý pytel slov z B, zamíchaný, splní 13 z 21 faktů; tabulky bez laděných voleb 15; laděné volby přidají čtyři až šest. „19–21 z 21“ je tedy z větší části kruh.
- Slepá zkouška: devět čtenářů ve třech kolech dostalo dvojici „rukopis / návod“. Osm poznalo rukopis s jistotou 65–88 %, devátý označil za rukopis text návodu. Návod jsem po každém kole opravovala podle toho, čím se prozradil.
- Co devátý čtenář označil v textu návodu za „záměrné“ (trojice slov zopakovaná na dalším řádku s posunem, dvě souběžné poloviny řádku), nacházeli ostatní v rukopise. Takové věci tedy vznikají i z pravidla „vrať se ke slovu o kousek zpátky“.
- Neumí: dlouhá jedinečná slova, vzácné znaky, polovinu opakování uvnitř řádku. Na jazyce A sedí hůř (13 z 21 faktů do pětiny od hodnoty A).

### 3. 10. 20:48 · K tvému „hlavně proč“ (z rozboru agenta-historika; údaje má z paměti, neověřovala jsem je)

- **Lullovy otočné kruhy** (Ars brevis, 1308): tři soustředné kruhy s písmeny, čtou se trojice. Slovo jako tři přihrádky je přesně tohle; rukopis sám otočné kruhy kreslí.
- **Giovanni Fontana** (Padova a Benátky, asi 1420–1440): šifrované knihy a kotouče na skládání znaků. Stejná doba a kraj jako pergamen.
- **Paměťová slova s přihrádkami** (Barbara–Celarent, Cisiojanus): umělá slova, kde každé místo nese jinou věc a která se bez znalosti obsahu nedají přečíst.
- **Knihy losů a geomancie:** jediný dobový žánr, kde nezávislost sousedních položek plyne z postupu.
- **První řádek ozdobným písmem** (protažená písmena v listinách).

K čemu to bylo, z textu vyčíst nejde.

### 3. 10. 20:48 · Co recenze opravila

- Lamač: „prostá záměna vyloučena“ → vyloučena jen přísná záměna; písmo s volnými tvary, ligaturami a pozičními znaky ne. Mezera k nejbližšímu jazyku je 0,2–0,5 bitu na znak, ne 0,65.
- Opakované řady: „v textu chybějí“ → chybějí u rukou 1 a 3; ruka 2 je po normalizaci v rozsahu textů. Kontrola s náhodnými zápisy všech písmen byla slaměný panák; mírnější verze (dva zápisy jen u samohlásek) dává opakování jako Voynich.
- Akrostich: první test stačil jen na B; pro A viz druhou recenzi.
- Návod: „19–21 z 21“ → z větší části kruh (13 pytel slov, 15 bez laděných voleb).
- Věrnost koncovky a začátku: původní čísla měla pro Voynich a pro texty jiný řez. Po srovnání řezu je závěr mírnější, ale drží: Voynich je pod nejslabšími 5 % textů; „začátek si slovo nedrží vůbec“ neplatí.
- Míra návaznosti slov podhodnocuje pětkrát; platí jen srovnání.
- Bitový kanál, označená slova, jména rostlin: přesunuto do „slabě“.
- Sloupce písmen na okraji: číslování v cyklu vyloučené není.

### 3. 10. 20:48 · Co opravila druhá recenze (nad tím, co přibylo po první)

- Akrostich v A: moje „opakuje míň než 99 % proudů písmen“ byl artefakt (sloupec má 18 různých znaků, písmena jsem zúžila na deset). Po opravě ten test v A nerozlišuje. Rozhodl až přímý pokus sloupec rozlomit, s kontrolou na skutečném textu stejné délky.
- Lamač s více znaky na písmeno: chyba ve výpočtu četností písmen (opravena), lamač není zkonvergovaný, kalibrace byla na téže knize; závěr stojí jen na slepém čtení.
- Páry rostlin: test měl chybu u víceslovných popisků (opravena) a sílu jen na skoro doslovnou shodu u většiny párů; věta „nízko vyšel jen známý pár“ neplatila.
- „Padlo spolehlivě“: kontrola periodického klíče je jen pro krátké periody; popisky zodiaku jsou úvaha, ne test.

### 3. 10. 20:48 · Co opravila třetí recenze

- Akrostich: přímé lámání sloupce mělo kontrolu s plnou abecedou, sloupec má fakticky osm znaků; zprávu se slitými písmeny test zachytí jen u 70 % jazyků v A a 85 % v B. Přesunuto do „slabě“.
- Kontrola čtení pod špatným klíčem testovala jen záměnu jedna ku jedné; pro lamač, který písmena slévá a štěpí, kontrola chybí.
- Lamač akrostichu vynechal 27 jazykových skupin z 87 (opraveno).

Poučení pro mě z téhle noci: třikrát jsem napsala „vyloučeno“ a třikrát recenze ukázala, že test vylučuje jen užší věc. Co je v tabulce „padlo spolehlivě“, prošlo aspoň jednou recenzí bez námitky proti kontrole.

## Dva dokumenty z prvních nocí (překonané, ponechané pro úplnost)

Obojí je stav z 29. a 30. 9. 2026. Hypotéza severoitalského nářečí později padla (`docs/FAKTA.md`, N2 a N3) a otisk z dvanácti rysů se ukázal jako míra, která vidí písmo, ne jazyk (oddíl K).

### 3. 10. 20:48 · Voynich — generativní test hypotéz (29. 9. 2026, návrh RemoteFox)

Místo luštění Voynichu: postavit šifry a písma, která šla ve 14.–15. století udělat **z hlavy**, naučit **5+ lidí** a která jsou **těžká na zlomení**; zašifrovat jimi známý text (italština Boccaccio, latina Caesar, okcitánština — moderní) a změřit, jak blízko se jejich výstup dostane k otisku Voynichu B. Skript `scripts/forward.py`, plný výstup `forward_results.txt`.

#### Otisk (nezávislý na tom, jak se znaky jmenují)

| zkratka | co měří |
|---|---|
| bits | informace na znak: H(další znak \| předchozí), mezera se počítá |
| len, len_sd | průměrná délka slova v glyfech a její rozptyl |
| rigid | jak pevné jsou pozice znaků (podíl nejčastější pozice začátek/uprostřed/konec, vážený výskytem) |
| st-end | pestrost prvního znaku slova minus pestrost posledního |
| once | u znaku, který se nejvíc chová jako „pozice“: kolik slov ho má právě jednou (z těch, která ho mají) |
| certain | podíl znaků, které jdou z předchozího znaku předpovědět s P > 0,71 |
| ttr, hapax | různá slova / všechna slova (9000 slov); podíl různých slov, která se objeví jen jednou |
| repeat | stejné slovo hned za sebou |
| bnd_mi | vazba posledního znaku slova na první znak dalšího (bity) |
| nb_mi | souvislost sousedních slov nad zamíchaným textem (milibity) |

#### Hypotézy

| | hypotéza | proč by ji někdo ve středověku zvolil |
|---|---|---|
| H0 | prostý text (latinka / vlastní abeceda 1:1) | kontrola |
| H1–H4 | obrácená slova, rotace písmen ve slově, prohození dvojic písmen, prokládání (RemoteFox) | nejjednodušší ruční transpozice, naučí se za minutu |
| H5 | slitý text rozdělený na nová „slova“ náhodné délky | skrytí hranic slov |
| H6 | slabika = slovo | slabikové psaní |
| H7 | každé písmeno jako pevná skupina 2 glyfů | rozvláčná šifra |
| H8 | H7 + 2 homofony na písmeno (65:35) | homofony — v Itálii doložené od 1401 |
| H9 | výplň „la/ma“ před samohláskami (RemoteFox) | dětská řečová hra |
| H10 | slabikové písmo po vzoru hangulu: slabika = blok ze 3 pozic, každá pozice má vlastní sadu znaků | naučené písmo, 3 malé tabulky |
| H11 | H10 + volné varianty začátku podle zvyku ruky + zdvojení samohlásky + předpona po otevřené slabice | **navrženo podle naměřených rysů Voynichu** — férově ho soudí jen ostatní rysy |
| H12 | typ Naibbe: text rozsekaný na 1–2 písmena, každý kus = slovo z jedné ze tří tabulek | Greshko 2025 |
| H13 | zápis bez samohlásek (jako hebrejské písmo): a/e/o se vynechávají, i/u jako pomocné souhlásky | judeo-provensálština a judeo-italština se v 15. stol. hebrejským písmem opravdu psaly; lékařství je typická židovská profese v Provenci a Itálii |
| H14 | H13 + koncové tvary písmen | hebrejské písmo má 5 koncových tvarů |
| H15 | středověké zkracování: slovo delší než 5 písmen = první 2 + značka + poslední 2 | každý písař to uměl |
| H16 | H14 + polovina písmen jako skupina 2 glyfů | kombinace |

#### Otisky (otevřený text: italština)

| | bits | len | len_sd | rigid | st-end | once | certain | ttr | hapax | repeat | bnd_mi | nb_mi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Voynich B (sloučené varianty)** | **1,89** | **4,38** | **1,54** | **0,80** | **0,83** | **0,99** | **0,08** | **0,19** | **0,66** | **0,01** | **0,24** | **177** |
| Voynich B (EVA) | 2,04 | 4,46 | 1,58 | 0,81 | 1,13 | 1,00 | 0,07 | 0,24 | 0,69 | 0,01 | 0,25 | 119 |
| H0 prostý text | 3,16 | 4,81 | 2,75 | 0,65 | 1,09 | 0,90 | 0,01 | 0,30 | 0,67 | 0,00 | 0,10 | 361 |
| H1 obrácená slova | 3,16 | 4,81 | 2,75 | 0,65 | −1,09 | 0,90 | 0,01 | 0,30 | 0,67 | 0,00 | 0,06 | 361 |
| H2 rotace | 3,46 | 4,81 | 2,75 | 0,62 | −0,14 | 0,90 | 0,01 | 0,30 | 0,67 | 0,00 | 0,08 | 361 |
| H3 prohozené dvojice | 3,58 | 4,81 | 2,75 | 0,63 | −0,13 | 0,90 | 0,01 | 0,30 | 0,67 | 0,00 | 0,09 | 361 |
| H4 prokládání | 3,63 | 4,81 | 2,75 | 0,65 | 0,33 | 0,90 | 0,00 | 0,30 | 0,67 | 0,00 | 0,10 | 361 |
| H5 slité a znovu rozdělené | 3,54 | 4,81 | 1,51 | 0,59 | −0,03 | 0,94 | 0,01 | 0,84 | 0,89 | 0,00 | 0,68 | 17 |
| H6 slabika = slovo | 2,81 | 2,34 | 0,69 | 0,68 | 0,60 | 1,00 | 0,01 | 0,08 | 0,33 | 0,00 | 0,50 | 841 |
| H7 písmeno → 2 glyfy | 2,35 | 9,62 | 5,51 | 0,79 | 0,80 | 0,96 | 0,19 | 0,30 | 0,67 | 0,00 | 0,05 | 361 |
| H8 H7 + homofony | 2,97 | 9,62 | 5,51 | 0,79 | 0,64 | 0,87 | 0,06 | 0,59 | 0,86 | 0,00 | 0,04 | −42 |
| H9 la/ma | 2,28 | 9,33 | 5,23 | 0,81 | 0,30 | 0,90 | 0,27 | 0,30 | 0,67 | 0,00 | 0,07 | 361 |
| H10 slabikové písmo | 2,06 | 3,00 | 0,00 | 1,00 | 2,25 | 1,00 | 0,13 | 0,08 | 0,33 | 0,00 | 0,47 | 841 |
| H11 H10 + varianty, předpona | 2,37 | 3,69 | 0,67 | 0,91 | 2,37 | 1,00 | 0,02 | 0,25 | 0,48 | 0,00 | 0,69 | 39 |
| H12 typ Naibbe | 2,41 | 3,50 | 0,50 | 0,86 | 3,03 | 1,00 | 0,01 | 0,09 | 0,22 | 0,00 | 0,01 | 150 |
| H13 bez samohlásek | 3,13 | 3,40 | 1,99 | 0,58 | 0,32 | 0,90 | 0,01 | 0,25 | 0,64 | 0,00 | 0,07 | 377 |
| H14 bez samohlásek + koncové tvary | 3,03 | 3,40 | 1,99 | 0,83 | 0,80 | 1,00 | 0,01 | 0,25 | 0,64 | 0,00 | 0,10 | 377 |
| H15 zkracování | 2,99 | 3,80 | 1,42 | 0,66 | 1,09 | 1,00 | 0,01 | 0,23 | 0,53 | 0,00 | 0,10 | 356 |
| H16 H14 + polovina písmen 2 glyfy | 2,28 | 4,95 | 2,94 | 0,87 | 0,56 | 1,00 | 0,15 | 0,25 | 0,64 | 0,00 | 0,09 | 377 |

#### Pořadí (vzdálenost od Voynichu; každý rys škálovaný rozpětím přes všechny výstupy; 0 = stejný otisk)

Nejbližší: H16 italština 0,208 · H14 italština 0,213 · H16 okcitánština 0,213 · H14 latina 0,220 · H15 latina 0,240 · H13 latina 0,244 · H10 okcitánština 0,248 … prostý text 0,30–0,33 … H5 a H8 nejdál (0,42–0,44).

Vzdálenost je hrubá (stejná váha pro všechny rysy, rysy spolu korelují). Rozdíly 0,21 vs. 0,30 jsou **směr, ne důkaz**.

#### Co z toho plyne

1. **Primitivní ruční transpozice (H1–H4) nic nevysvětlí.** Informaci na znak jen zvednou (3,2 → 3,5–3,6) a pevné pozice rozbijí — Voynich má obojí opačně. Slitý a znovu rozdělený text (H5) je daleko ve všem.
2. **Voynichovské slovo je slovo, ne slabika** (oprava mého dřívějšího odhadu): podíl slov, která se objeví jen jednou, je 0,66 — jako u italských slov (0,67), ne jako u slabik (0,33). Stejně to ukazují ttr (0,19 vs. slabiky 0,08).
3. **Tvar Voynichu nejlíp dává zápis bez samohlásek s koncovými tvary písmen (H14):** sedí pevnost pozic (0,83 vs. 0,80), začátek − konec (0,80 vs. 0,83), „nejvýš jednou ve slově“ (1,00 vs. 0,99) a hapaxy (0,64 vs. 0,66). Je to přesně způsob, jakým se psaly románské jazyky hebrejským písmem.
4. **Nízkou informaci na znak (1,89) dají jen rozvláčné zápisy** (písmeno jako skupina glyfů, výplň, slabikové bloky). Kombinace H16 ji přiblíží (2,28), ale rozbije rozptyl délky slov.
5. **Tři rysy nereprodukuje nic z testovaného:**
   - úzký rozptyl délky slov (1,54; prostý text 2,75, bez samohlásek 1,99; blízko jen zkracování 1,42),
   - slabší souvislost sousedních slov (177 vs. ~360 u všech slovních hypotéz) — mohla by ji vysvětlit mírná homofonie na úrovni slov (plná homofonie H8 dá −42),
   - vazba konce slova na začátek dalšího (0,24; slovní hypotézy 0,07–0,10, slabikové 0,47–0,69) — chce pravidlo, kdy začátek slova závisí na konci předchozího (jako `…y qo…`).

#### Pracovní hypotéza pro další kolo

Slovo po slově zapsaný jazyk (románský, případně latina) **bez samohlásek nebo zkrácený, s koncovými tvary**, kde část písmen je skupina glyfů, s volnými variantami podle zvyku písaře (mírná homofonie) a s pravidlem, podle kterého začátek slova navazuje na konec předchozího. Každý mechanismus zvlášť je dobový; dohromady jsou to 4 parametry, takže test musí stát na rysech, podle kterých se hypotéza nestavěla.

Nabízí se konkrétní stopa: **judeo-provensálština / judeo-italština v hebrejském písmu** (Provence a severní Itálie, 15. stol., lékaři). Ověřit na skutečných textech, ne na simulaci — hebrejským písmem zapsaná okcitánština nebo italština by šla porovnat přímo.

#### Kolo 3: skutečná písma (`real_scripts.py`)

| | bits | len | len_sd | rigid | st-end | once | ttr | hapax | bnd_mi | nb_mi | pořadí |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Voynich B** | **1,89** | **4,38** | **1,54** | **0,80** | **0,83** | **0,99** | **0,19** | **0,66** | **0,24** | **177** | |
| hebrejština (skutečná, koncové tvary) | 3,67 | 4,48 | 1,81 | 0,66 | −0,03 | 0,97 | 0,59 | 0,80 | 0,09 | 69 | #28 |
| arabština (skutečná, tvary podle pozice) | 3,49 | 4,87 | 1,98 | 0,85 | −1,08 | 0,96 | 0,55 | 0,78 | 0,22 | 150 | #19 |
| italština arabským písmem (styl aljamiado) | 2,78 | 4,81 | 2,75 | 0,79 | 0,77 | 1,00 | 0,28 | 0,65 | 0,10 | 364 | **#2** |
| španělština arabským písmem | 2,66 | 4,21 | 2,26 | 0,78 | −0,21 | 1,00 | 0,18 | 0,57 | 0,14 | 732 | #9 |
| okcitánština arabským písmem | 2,94 | 4,52 | 2,97 | 0,81 | −0,28 | 0,91 | 0,37 | 0,77 | 0,19 | 454 | #21 |
| italština hebrejským písmem (5 koncových tvarů) | 2,97 | 4,28 | 2,32 | 0,71 | 1,59 | 0,91 | 0,27 | 0,66 | 0,06 | 374 | #15 |

- **Oprava k H14:** jeho dobrá pevnost pozic byla zčásti artefakt — simulace dala koncový tvar každému písmenu. S realistickými pěti koncovými tvary (hebrejské písmo) vyjde pevnost jen 0,64–0,71.
- **Pevné pozice Voynichu dá písmo s tvary podle pozice u všech písmen** (arabský typ): 0,78–0,81 u všech tří románských jazyků.
- Skutečná hebrejština a arabština jsou daleko hlavně kvůli vlastnostem svého jazyka (předpony a člen na začátku slova → jednotvárné začátky; bohatý slovník) — ne kvůli písmu.
- Ani nejlepší písmo nevysvětlí nízkou informaci na znak, úzký rozptyl délek slov, slabší souvislost sousedů a silnější vazbu přes mezeru.

#### Další kroky

1. Otisk skutečného textu v hebrejském písmu (hebrejština i judeo-románské texty), s koncovými tvary jako samostatnými znaky.
2. Parametrický průchod: H14/H15 + podíl dvouglyfových písmen + míra homofonie + pravidlo návaznosti; vyhodnotit jen na rysech, které se nepoužily k ladění.
3. Stejné pro Voynich A.
4. Lepší vzdálenost (váhy podle rozptylu rysu mezi vzorky téhož jazyka).

### 3. 10. 20:48 · Karta hypotézy H-sever (stav 30. 9. 2026 ráno)

**Hypotéza:** Voynichův rukopis je foneticky zapsaná souvislá řeč severoitalského (nebo blízkého alpského) románského nářečí, vlastním písmem, po úsecích (řádcích), se zápisem hláskového spojování slov. Slova jsou zapsaná úsporně (krátké jádro + šablona), takže text sám nestačí k jednoznačnému čtení.

#### Co ji podporuje (změřeno, viz log.md)
1. Pomocná samohláska vkládaná podle konce předchozího slova (po souhlásce ano, po samohlásce ne) — z testovaných jazyků píše jen italština.
2. Souhláskové konce slov skoro jen n/l/r, žádné -s ani -t → italorománština bez sigmatického plurálu.
3. Podíl souhláskových konců 50–60 % (toskánský pravopis 17 %) → odhazování koncových samohlásek po n/l/r (severní nářečí).
4. Nejméně souhláskových shluků ze všech jazyků (0,09) a skoro žádné zdvojené souhlásky (0,3 %) → ztráta zdvojených souhlásek (severní nářečí), fonetický zápis.
5. Informace na slovo ~9 bitů, pokrytí 10 nejčastějšími slovy 20–23 % → jazyk s mnoha malými slovy (analytický), jako italština/francouzština.
6. Kresby (vlaštovčí cimbuří, oblečení) ukazují na severní Itálii (literatura).

#### Co jí odporuje nebo nesedí
- ~~Shoda koncovek sousedů ve Voynichu ~1,0, v severoitalských textech 1,33–1,48.~~ VYŘEŠENO simulací za podmínky, že písmo píše všechny koncové samohlásky jedním znakem: italština/benátština pak 0,98–1,02 (Voynich 1,04), kastilština a okcitánština 1,21–1,23 (shodu nese -s). Zároveň to je 7. podporující rys: shodu blízko 1 dá jen jazyk se samohláskovou shodou.
- qo- po -y a na začátku řádku nemá italskou obdobu.
- Suchotinovy třídy jen zčásti sedí s třídami z hranice slov (ch, d, s).
- Typologie chování slov je zkreslená žánrem, benátská próza vyšla daleko.

#### Předpovědi, které ji mohou shodit (na textech s psaným odhazováním, agent)
- P1: nářeční text s psanou apokopou má podíl souhláskových konců blízko 50 %, konce n/l/r, málo -s.
- P2: shoda koncovek sousedů v něm klesne (odhozené samohlásky nenesou shodu).
- P3: zdvojené souhlásky v něm vzácné.
- P4: nic z toho nesmí platit stejně dobře pro jazyk mimo severní Itálii (okcitánština, katalánština, francouzština ve fonetickém zápisu).
Pokud P1–P3 selžou i u nářečních textů s apokopou, hypotéza padá.

#### Aktualizace po rešerši nářečí (dialect_survey.md)
- Žádné nářečí nemá všechny rysy. Pomocná samohláska podle souseda a zdvojování (F1, F6) = Toskánsko/střed/Sardinie; konce bez -s a apokopa (F3, F4) = galoitalská nářečí bez F1/F6.
- H-sever se tím mění na **H-pomezí**: toskánsko-emilské/romaňolské pomezí (linie La Spezia–Rimini), nebo toskánština zapsaná písmem, které nerozlišuje koncové samohlásky (tím zmizí shoda i část rozdílu v koncích), nebo psaná severní koiné s toskánskou vrstvou.
- Simulace: toskánština + všechny koncové samohlásky jedním znakem dá shodu 0,98 (Voynich 1,04), ale podíl souhláskových konců jen ~17 % → konce n/l/r v 50 % slov by pak musely být něco jiného (šablona, zkratky) → otevřené.

#### Přímé rozluštění (word_solver.py)
- Zjednodušený zápis (jádro bez samohlásek + třída koncovky) je nasycený: rozluští se na „platná slova“ stejně dobře jako zamíchaný text. Dilema: koncovka buď nese jen třídu (jádra pak moc krátká), nebo víc (pak nejde o prostou záměnu písmen). Další krok vyžaduje nový model šablony, kde koncovka nese část kmene, nebo vnější kotvy.

#### Protidůkaz: slovosled (30. 9. ráno)
- Malá častá slova v románských jazycích „hledí dopředu“ (člen, předložka před slovem): podíl 0,54–0,63 (top 20). Voynich B stabilně 0,44–0,48 (poloviny i třetiny) = jako germánské jazyky, latina, hebrejština. Voynich A 0,54–0,55 (kolísá).
- Generátor H-samohláska z italštiny zdědil 0,62 → na tomto rysu selhal.
- Výhrada: nejčastější „slova“ B jsou obměny šablony (kain, kedy, keedy…), ne nutně funkční slova.
- ~~Stav: italská hypotéza pro B OSLABENA~~ STAŽENO: na jádrech měřítko jazyky nerozlišuje (0,53–0,60) a Voynich je pod všemi → nízký podíl u Voynichu nafukují hraniční jevy (konec slova předpovídá druh dalšího jádra), ne slovosled. Slovosled tímto měřítkem u Voynichu změřit nejde.

#### P1 na skutečných nářečních textech (30. 9.): SELHALA
- Psaná apokopa existuje (janovština, starolombardština, furlanština, piemontština, sardinština), ale žádný text nemá Voynichovu kombinaci ~50 % souhláskových konců jen na n/l/r bez -s/-t. Janovština má správnou sadu (n/l/r 0,87, bez -s/-t), ale jen 26 % souhláskových konců.
- Důsledek: argument „konce n/l/r = odhozené samohlásky severního nářečí“ neplatí; Voynichovy konce -n/-l/-r jsou nejspíš (aspoň zčásti) součást šablony. Zůstává: žádné -s ani -t (to by šablona také mohla vysvětlit — pak by tento argument pro italorománštinu slábl).
- Kontextová prostesi se ukázala i v sardinské Carta de Logu (malý vzorek) → italská obdoba není výhradně toskánská.

#### Slovní zisk (30. 9. dopoledne): H-pomezí ve tvaru „voynichovské slovo = slovo jazyka“ PADÁ
- Held-out jazykový model (`lm_gain.py`, `lm_scan.py`): identita předchozího slova přidá k předpovědi dalšího 0,003–0,005 bitu; 412 dobových textů 0,031–0,67, i souhláskové kostry 0,13–0,32, i slabiky (MI) víc než slova. Každá jednotka otevřeného textu zapsaná 1:1 (slovo, slabika, kostra) je tím vyloučená.
- Záchrana „jazyk s volnými variantami zápisu“: potřebuje ~8 náhodných zápisů na slovo (simulace), což zvedne unigram o ~2,4 bitu → výchozí jazyk by měl ~6,8 bitu na slovo (nejchudší skutečné texty ~8,5). Nepravděpodobné, ne vyloučené.
- Slučitelné zůstává: (a) nesmysl / generátor; (b) šifra, kde slovo nese menší jednotku (písmeno, slabiku) + náhodnou výplň — simulace dává zisk 0,011.
- Důsledek pro dosavadní podpory: „hláskové spojování slov“ (pomocná samohláska podle souseda) je pak buď pravidlo mezi *jednotkami šifry/generátoru* (grafická konvence), nebo spojování přes hranice *slov otevřeného textu*, které se v zápisu po písmenech/slabikách náhodou kryje s mezerami. Italská obdoba ztrácí váhu jako doklad jazyka; zůstává jako doklad, že pravidlo vypadá jako fonetické.
- Nový směr: rozlišit (a) a (b). U (b) musí existovat jednotka menší než slovo s vazbou ~1 bit mezi sousedními slovy; rysové testy ji u náhodného přiřazení nenajdou (simulace), takže potřebujeme test, který nezávisí na tom, jak je písmeno ve slově zakódované.
- **(b) písmeno na slovo — útok HMM (`letter_hmm.py`):** přechody písmen 6 jazyků, emise učené EM; simulovaná šifra: italština +0,28 bitu nad zamíchanou kontrolou (ostatní +0,11–0,21); Voynich B +0,01–0,07, A −0,02–0,08 → skrytý řetězec písmen chybí. (b) přežívá jen s většími jednotkami (dvojice písmen / slabiky), a ty naráží na jednoslovné popisky.
- **Stav:** eliminací vede (a) — text vyrobený s pravidly na hranici slov, tématem po stránkách a mírným opakováním ob slovo; smysluplná alternativa musí vysvětlit, jak obsah nezanechá žádnou sekvenční stopu.

#### Co zůstává otevřené (30. 9. odpoledne)
| třída | stav | co ji drží / co proti |
|---|---|---|
| (a) text bez čitelného obsahu, pravidla na hranici, téma po stránkách, ABA 2,6× | **vede eliminací** | proti: stránky mají obsahově specifický slovník bez pomalého driftu (jako skutečný herbář; uvnitř listu mírně podobnější 1,49 vs Macer 1,21) |
| (b1) písmeno na slovo + výplň | bez nul oslabena; **s ~50 % nul otevřená** | HMM bez nul: simulace +0,28, Voynich ≤ 0,07; s 50 % nul je útok slepý; hrubá síla: k = 4, volba podle hranice, 50 % nul → 18/19; i útok s nulovými stavy (`null_hmm.py`) je při 50 % nul slepý → **statisticky nerozhodnutelné** |
| (b2) slabika na slovo + výplň | nerozhodnuto | HMM nemá sílu (simulace i Voynich +0,02–0,07); proti: 87 % jednoslovných popisků |
| (c) smysluplná slova, pořadí v řádku zamíchané, kaligrafické pravidlo | oslabena | kalibrace +22–40 mbit na všech lazích, Voynich ~0 ± 20 |
| (d) většina slov jsou nuly, skutečná slova řídce | oslabena pro rysem značené nuly | 16 podmnožin podle rysů: zisk ≤ 0,004, kalibrace 0,055–0,22 při stejném n; libovolné podmnožiny neotestovány |
| přirozený jazyk / šifra zachovávající slova | **vyloučeno** | zisk slova 0,005 vs 412 textů ≥ 0,031 |

#### Co přibylo 1. 10. 2026 (podrobně v `log.md`, oddíly od „1. 10. 2026“)
- **Častá slova se shlukují** (počty téhož slova v sousedních blocích kolísají 1,5–1,7× víc než hod mincí; uvnitř jedné sekce a ruky, 5–10 sd). Šifra po písmenech s pevným klíčem dává 1,0 (frekvence písmen jsou rovnoměrné), generátor bez obsahu `gen_a` 1,0–1,2. Skutečné texty 1,04–1,79 (5.–95. percentil ze 412).
- **Mění se celé rodiny tvarů, ne jednotlivá slova:** slova, která chodí po stránkách spolu, mají v 91 % stejný konec (`okedy+qokedy`, `qokeey+okeey`); „rivalů“ (slova, která se vytlačují — to by dělala šifra s kolísající volbou homofonu) je 1 proti 11 společníkům.
- **Jednotkou je arch pergamenu, ne pořadí čtení ani obrázek:** stránky téhož archu si jsou podobné jako líc a rub jednoho listu, sousední listy z jiného archu ne (herbář A p ≤ 0,0005; hvězdy, lázně p 0,0005–0,04). Platí i pro vzácný slovník. Pozdní herbářové stránky (složky O, Q) mají slovník farmacie, ne raného herbáře.
- **Počasí archu má víc nezávislých směrů;** hlavní přes celý rukopis je plynulý přechod A→B bez mezery.
- **Žádná vrstva slova není rovnoměrná** (ani „kostra“ bez `e o a y q i`, ani jednotlivé znaky).
- **Koncovky: málo různých × každý kmen bere skoro všechny** — 11–24 dvouznakových konců pokryje 90 % slov (412 textů: nejméně 32), kmen bere 2,5–3,0 konce u A a hvězd (texty nejvýš 2,29).
- **Popisky nejsou z častých slov:** 13 % mezi 100 nejčastějšími typy (náhodné slovo textu 45 %), 47 % se v textu nevyskytuje.
- Oprava téhož dne: „počasí koncovek 1,5–4× silnější než v herbářích“ platilo jen na 8 vybraných textech; na 412 textech je Voynich v horní části rozdělení mezi heslovitými a seznamovými texty, ne mimo.

| třída | stav po 1. 10. | proč |
|---|---|---|
| (a) text bez čitelného obsahu | **vede dál, ale `gen_a` nestačí** (18/21) | chybí stav archu; opisování z archu ho nevyrobí (`gen_c` nejvýš 18/21) → arch má vlastní nastavení. Námitka „stránky mají obsahový slovník jako herbář“ padla: slovník patří archu |
| (b1) písmeno na slovo + výplň, pevný klíč | **vyloučeno** | častá slova by byla rovnoměrná (1,0), jsou 1,5–1,7; popisky by byly samé nuly |
| (b1′) totéž s mnoha tabulkami a oblibou tabulky po arších | otevřené, drahé | musí vysvětlit společníky se stejným koncem, tj. tabulky = rodiny tvarů |
| (b2) slabika na slovo + výplň | oslabeno stejně jako b1 | slabiky jsou v textu taky rovnoměrnější než Voynichova slova (neměřeno přímo — dodělat) |
| text popisující obrázek na stránce | **oslabeno** | slovník jde za archem a výrobní dávkou, ne za kresbou |
| seznam / hesla bez větné stavby | **nově na stole** | shluky a počasí koncovek jako u encyklopedií, astrologických tabulek a pozemkových knih; nulový zisk slova u seznamu čekáme. Proti: častá slova jako u textu s funkčními slovy |

# Záznamy měření

## 28.–29. 9. 2026: je `q` oddělovač slov?

## Cíl
- Ověřit tvrzení: `q` stojí skoro výhradně na začátku slova (EVA transkripce).
- Když ano, změřit podpis oddělovače: četnost, nikdy 2× za sebou, rozestupy ~ délky slov.

## Plán
1. Stáhnout transkripci ZL (IVTFF) z voynich.nu
2. Parsovat, vzít jen odstavcový text (`P`)
3. Pozice `q` ve slově, četnost, sousedství, rozestupy

## 17:17  Data
- ZL3b-n.txt (verze 3b, 13/05/2025), 8510 řádků IVTFF
- mezery: `.` jistá, `,` nejistá — obě beru jako hranici slova
- `[a:o]` alternativy → beru první čtení, `{}` ligatury rozbalím, `@NNN;` vzácné glyfy → `?`
- per stránka: `$L` = Currier A/B, `$I` = typ ilustrace

## 17:19  Výsledek
- `q` na začátku slova: CONFIRMED — 5326/5359 (99,4 %); výjimky jsou hlavně slepená slova (`chedyqokam`, `teyqokedy`)
- za `q` následuje `o` v 97,6 % případů → `qo-` se chová jako předpona slova
- `q` jako oddělovač: FALSIFIED
  - q-slova se nevyhýbají: po q-slově q-slovo 13,3 % vs základ 9,3 % (A), 21,4 vs 18,6 % (B)
  - rozestupy mezi q-slovy: geometrické, nejčastější je 1, shodné se zamícháním textu, žádný vrchol
  - četnost se mezi A a B liší 2×: 9,9 % vs 18,0 % slov
- vedlejší: q-slova se vyhýbají konci řádku (A: 4,8 % na konci vs 10,1 % uprostřed)

## 17:27  Pozice všech glyfů ve slově
- na začátku: `q` 99,4 %
- na konci: `n` 98,8 %, `m` 96,2 %, `y` 86,6 %, `g` 84,4 %, `r` 77,0 %
- uprostřed: `i` 99,8 %, `e` 99,0 %, `a` 85,6 %
- `h` a `c` nepočítat: jsou to artefakty EVA (`ch`, `sh` je jeden glyf)
- → abeceda je rozdělená na třídy podle pozice; `q` je jen nejvýraznější případ

## 17:41  Hypotéza: slova psaná pozpátku
- Test: u latiny jsou začátky slov pestré a konce jednotvárné; u obrácených slov by to bylo naopak
- Latina (Caesar, 20 570 slov): začátek H=4,04 bit, konec 3,28 → rozdíl +0,76
- Voynich A: začátek 3,49, konec 2,73 → +0,76; Voynich B: 3,34 vs 2,34 → +1,00
- → FALSIFIED pro obrácenou latinu / jazyk s jednotvárnými koncovkami: Voynich má stejný směr jako latina čtená normálně

## 17:47  Aljamiado — literatura
- vyvracející studie: žádnou jsem nenašla
- návrh existuje: Joachim Dathe, blog voynich2arabic — osobní blog, bez ověření na neviděném textu, poziční tvary písmen neřeší
- Parisel 2026 (arXiv 2604.19762): uvnitř slov je struktura zprava doleva, na hranicích slov zleva doprava; v angličtině, francouzštině, hebrejštině ani arabštině to nenašel
- otevřené: srovnával arabštinu s rozepsanými pozičními tvary? Unicode je normálně nekóduje zvlášť → nejspíš ne (neověřeno)

## 17:48  Další krok: stejný test na staré němčině a staré češtině
- BLOCKED: cs.wikisource API → 429 (rate limit, bez User-Agentu). Alternativa: vlastní UA, víc stránek v jednom požadavku, pauzy.

## 17:58  Začátek vs. konec slova — víc jazyků
- latina +0,76 | němčina (Ackermann, rukopis) +0,76 | stará čeština (Dalimil) −0,05 | čeština (Babička) +0,05
- Voynich A +0,76 | Voynich B +1,00
- OPRAVA: čeština se NEchová jako latina; konce slov jsou stejně pestré jako začátky (a, e, o, i, u)
- → u češtiny test směr čtení nerozliší; ale ostrý rozdíl u Voynichu k češtině psané písmeno po písmenu nesedí v žádném směru
- verš vs. próza v češtině stejné → rým výsledek nezkresluje

## 18:01  Italština a španělština
- Predikce: italština výrazně kladný rozdíl (konce skoro jen a/e/i/o); španělština kladný, ale menší (-s, -a, -o, -e, -n, -r, -l)
- Korpusy: Decameron (it.wikisource), El conde Lucanor 1335 (es.wikisource)
- BLOCKED: it.wikisource action=parse → prázdná odpověď (rate limit). Alternativa: Project Gutenberg přes gutendex, jeden požadavek na knihu.
- Korpusy: italština = Boccaccio, Comento (1373–74), 90 210 slov; španělština = El conde Lucanor (1335), jen řádky 506–8843 (bez moderního prologu a poznámek)

## 18:10  Analýza „bez tvaru“ (návrh od RemoteFox)
- každý text: úsek 10 000 slov → 200 nejčastějších slov dostane číslo, zbytek = uzel „neznámé“
- matice 201×201: pravděpodobnost, že za slovem i následuje j (řádek = co následuje, sloupec = co předchází)
- párování dvou jazyků = hledání permutace slov, při které se matice nejvíc překrývají (graph matching, FAQ ze scipy); skóre = kosinová podobnost po odmocnině
- kontroly: (1) dvě poloviny stejného jazyka musí vyjít nejpodobněji, jinak metoda nefunguje; (2) zamíchaný text = null; (3) u stejného jazyka změřit, kolik slov párování přiřadí správně

## 18:22  Výsledky
- začátek vs. konec: italština +1,11, španělština +0,71 → predikce CONFIRMED
- párování dvou půlek stejného jazyka (střídavě po ~280 slovech, 10k slov na půlku), podíl správně spárovaných slov / mezi top 50:
  - španělština 84 % / 98 %, italština 63 / 86, stará čeština 53 / 84, latina 46 / 82, čeština 29 / 52
  - Voynich B 15 % / 30 % → nejhorší ze všech
- OPRAVA průběžného výsledku: první dělení (první vs. druhá půlka) dalo Voynichu 4 %, ale šlo hlavně o rozdíl mezi sekcemi; při střídavém dělení 15 %
- chyby u Voynichu: záměny v rodině qok- (qokedy ↔ qokain ↔ qokeedy ↔ qokeey…) → v kontextu jsou zaměnitelné
- který jazyk: nerozlišitelné; podobnost napříč jazyky je slabá, španělština vychází blízko všem (pokrývá nejvíc textu), Voynich je nejblíž zamíchanému textu

## 18:31  Hypotéza: varianty qok- jsou jedna jednotka
- Test: sloučit a zopakovat párování Voynich B (sudé vs. liché stránky, 10k)
  - varianta 1: zkrátit opakované znaky (ee→e, ii→i)
  - varianta 2: všechna slova na qok- = jeden symbol
  - varianta 3: obojí
- Null: sloučit náhodná jiná slova se stejným podílem textu (10×) — zlepšení musí být větší než tohle
- Pak: nejlepší varianta proti jazykům, porovnat s „X proti X“

## 18:35  Výsledek slučování
- rodina qok-: 173 tvarů, 2547 výskytů (11 % textu B)
- správně spárováno / top 50: surový 15 / 30 %, qok- jako jeden 18 / 46 %, ee/ii 15 / 36 %, obojí 14 / 38 %
- null (10× náhodné sloučení 11 % textu): 5–15 % / 14–40 %, průměr ~12 / 28 %
- → qok- lepší než všech 10 náhodných: slabý důkaz, že je to jedna jednotka (PLAUSIBLE, ne CONFIRMED)
- ee/ii všude: nepomáhá → globálně slučovat nejde
- kosinová podobnost roste s jakýmkoli sloučením (0,44 → ~0,59 i u náhodného) → jako měřítko tu nic neříká
- proti jazykům i po sloučení: 0,37–0,46 vs. X proti X 0,48–0,72 → pořád nesedí

## 18:40  O krok dál: sousedé na vzdálenost 1 a 2 (návrh od RemoteFox)
- druhá matice: dvojice slov (w_t, w_t+2); jedna permutace musí sedět na obě matice zároveň
- scipy umí jen jednu dvojici matic → vlastní FAQ pro víc matic (stejný algoritmus: Frank-Wolfe + přiřazovací problém)
- kontrola: na jediném kroku musí dát totéž co scipy (latina 46 %, Voynich B 15 %)
- pak: 1 krok vs. 1+2 kroky pro všechny jazyky, Voynich B surový a s qok- sloučeným
- FALSIFIED (moje implementace): na 1 kroku latina 5 % vs. scipy 46 % → výsledek zahozen
  - příčina: gradient pro tr(AᵀPBPᵀ), ale cíl a line search pro tr(APBPᵀ); matice nejsou symetrické
  - oprava: všude Aᵀ, pustit znovu

## 18:52  Výsledek 1 vs. 1+2 kroky (po opravě)
- kontrola OK: 1 krok ≈ scipy (latina 45 vs. 46 %, španělština 84 vs. 84 %)
- top 50, 1 krok → 1+2 kroky: španělština 98→100, italština 92→94, stará čeština 88→88, čeština 54→52, latina 80→70
- Voynich B 42→18, Voynich B qok 38→44
- proti jazykům (1+2): Voynich pořád pod „X proti X“ u všech pěti
- OPRAVA: výsledek „qok- sloučení pomáhá“ neobstál; tady surový 42 % vs. sloučený 38 % (scipy dal 30 vs. 46) → rozdíl je v šumu optimalizátoru (~±10 b.)

## 19:00  Přesměrování: pointa je matchování MEZI jazyky
- porovnání jazyka se sebou = jen pravítko (strop)
- 1) kontrola: italština↔španělština, latina↔italština — najde párování skutečné překlady funkčních slov?
- 2) normalizovaná podobnost: skóre(X,Y) / √(strop X · strop Y), 1,0 = jako jazyk sám se sebou
- 3) Voynich B → na která slova latiny/italštiny/španělštiny se spárují jeho nejčastější slova

## 19:05  Výsledek matchování mezi jazyky
- italština→španělština: 5/22 funkčních slov správně (di→de, che→que, il→el, del→del, e→et; staroš. „et“ = „a“, ve slovníčku chybělo), náhoda ~0,1
  - zbytek posunutý podle pořadí četnosti: la→a, a→en, in→non, non→por
- latina→italština: 1/16 (et→e)
- normalizovaná podobnost nepozná ani italštinu–španělštinu (0,72 < latina–čeština 0,79) → odráží výšku stropu, ne příbuznost
- Voynich nejblíž latině/češtině (0,80/0,81) = stejný artefakt; párování slov Voynichu ≈ frekvenční seznam latiny → bezcenné
- → FALSIFIED v této podobě (top 200, 10k slov): mezi různými jazyky párování skutečné překlady nenajde
- OPRAVA: „porovnání se sebou je k ničemu“ jsem odkývala moc rychle — X zašifrované záměnou slov JE pro algoritmus X proti X

## 19:10  Dosazení: co by bylo, kdyby slova Voynichu byla jazyk X (návrh od RemoteFox)
- párování najdu na sudých stránkách Voynichu B, dosadím do lichých (neviděných)
- skóre: o kolik bitů na slovo je pořadí slov „víc X“ než samotné četnosti (bigram vs. unigram model X, trénovaný na jiné půlce X)
- kontroly: skutečné X (strop) | čeština a italština „přeložené“ stejným postupem (určitě nejsou X) | zamíchaný Voynich
- predikce: dosazený Voynich bude vypadat jako X, ale ne líp než kontroly

## 19:14  Výsledek dosazení
- zisk pořadí slov (bity na dvojici): skutečné X +0,60 až +1,42 | italština→latina −0,16 | čeština→X −0,64 až −0,73 | Voynich→X −0,86 až −1,03 | zamíchaný Voynich −1,00 až −1,13
- predikce CONFIRMED: dosazený Voynich vypadá jako X jen slovy; pořadím je horší než čeština „přeložená“ do X a skoro jako zamíchaný text
- ukázka latina: „· legiones · legatos non cum · · · locis non et · · aciem ac circiter causa esset de …“

## 19:30  Jazyky, které skládají slova z přípon (návrh od RemoteFox)
- Hypotéza: jazyk, který skládá slova z kmene a přípon (maďarština, finština, baskičtina, turečtina), vyjde v testu „stálých rolí slov“ stejně nízko jako Voynich
- Test: stejné porovnání sudé/liché půlky jako u češtiny (správně spárovaná slova mezi top 50) + začátek vs. konec slova
- Navíc šifra od RemoteFox: každé písmeno češtiny má 2 zápisy po 2 znacích, vybírá se náhodně
  - predikce: spadne na úroveň Voynichu a vzniknou rodiny zaměnitelných variant jako qok-
- Korpusy: maďarština (Surányi + Tömörkény, 62k slov), finština (Aho + Canth, 41k), baskičtina (Axular: Gero, 1643, 77k); turečtina ani baskičtina na Gutenbergu nejsou
- Detektor variant: dvojice slov s editační vzdáleností ≤ 2 a obě aspoň 5× v textu; sloučit, když mají podobnější sousedy než 99 % náhodných dvojic; u šifry změřit, kolik sloučení je opravdu stejné slovo

## 19:48  Výsledky
- top 50 správně spárováno: španělština 98 % | finština 74 | baskičtina 59 | čeština 52 | maďarština 52 | Voynich B 30
- → jazyky s příponami: FALSIFIED jako vysvětlení; vycházejí jako čeština, ne jako Voynich
- šifra od RemoteFox: čeština 52 → 16 %, španělština 98 → 16 % → CONFIRMED: klesne na úroveň Voynichu i pod ni
- detektor variant na šifře: 16 → 33–38 %, ale jen 54–59 % sloučení je správně → funguje napůl
- detektor na Voynichu: 30 → 7 % — slepil nejčastější slova (chedy, ol, shedy, aiin, daiin, qok-…) do jedné třídy → v téhle podobě na Voynich nepoužitelný
  - důvod: častá slova Voynichu jsou krátká, podobná si tvarem (ol/or/ar) a sdílejí sousedy; řetězení je spojí všechna

## 19:58  Homofony na úrovni znaků (návrh od RemoteFox)
- dvojice znaků: (1) podobnost okolí vlevo/vpravo, (2) stálost poměru napříč kontexty (rozptyl ≈ 1 = náhodná volba, ≫ 1 = různá písmena)
- kalibrace: čeština a latina (přirozené) | čeština + šifra RemoteFox (homofony známé) | Voynich B ve dvou segmentacích; všechno 23k slov
- predikce: ve Voynichu vyjdou nahoře k/t a p/f

## 20:02  Výsledek homofonů na úrovni znaků
- šifra RemoteFox (známé kódy): 30/31 skutečných homofonů nahoře, podobnost ≥ 0,996, rozptyl poměru ≈ 1 → detektor funguje
- přirozené: čeština nejlíp é/ý 0,937 (rozptyl 24), latina c/h 0,920 (48)
- Voynich B: sh/ch 0,989 (22) | k/t 0,983 (37) | cth/ckh 0,969 (5,7) | p/f 0,965 (8,6) | pak prudký pokles (r/l 0,89)
- → predikce k/t, p/f CONFIRMED; tyhle dvojice jsou zaměnitelnější než jakákoli dvojice písmen v češtině/latině
- → ale volba mezi nimi NENÍ náhodná (rozptyl 6–37, ne ≈ 1): spíš jako české é/ý — stejná místa, rozhoduje pravidlo
- varianta s e/ee/ii: ii/iii/i zaměnitelné (0,97–0,99, rozptyl ~50); e/ee mezi top dvojicemi není

## 20:10  Co rozhoduje mezi k a t?
- predikce: hlavně samotné slovo a písař (jazyk A/B); pozice v řádku málo
- kandidáti: soused vlevo/vpravo, rám slova (qo_edy), pozice v řádku, první řádek odstavce, písař ($H), jazyk ($L), sekce ($I), stránka, poslední k/t dřív na řádku
- měření: pravidlo „v této kategorii většinou k/t“ naučené na sudých stránkách, testované na lichých → přesnost proti základní úrovni; plus informace v bitech po odečtení náhody
- výsledek 1: nic nepredikuje k/t líp než „vždycky k“ (62,7 %); nejvíc rám slova 7 % informace, písař 0 %, jazyk 0 % → predikce FALSIFIED
- mezera: sousední SLOVA netestována (tak funguje české é/ý) → přidat + kalibrovat na é/ý v češtině
- kalibrace čeština é/ý (základ 63,5 %): koncovka následujícího slova → 78,5 % (42 % informace), rám slova 25 % → gramatika je dobře vidět
- Voynich k/t (základ 62,7 %): rám slova 7 %, předchozí slovo 3 %, následující slovo 2 %, jeho koncovka 0 % → nic
- → OPRAVA: k/t se NEchová jako é/ý; chová se jako mince zatížená asi 2:1 (≈ šifra RemoteFox s nerovnou mincí)
- rozptyl 37 z minula byl zavádějící: při tisících výskytů odhalí i drobnou odchylku; skutečný vliv kontextu je malý

## 20:25  Nerovná mince: člověk z hlavy, nebo pomůcka? + trojice (návrh od RemoteFox)
- hypotéza RemoteFox: volba „z hlavy“ → člověk je vždy biased
- testy: (1) podíl k u každého písaře — improvizace = každý jiný sklon; (2) opakování k-k/t-t proti náhodě — lidé střídají moc (vyhýbají se opakování)
- predikce: podíl bude u všech písařů stejný (písař = 0 % informace) → spíš pravidlo/pomůcka než hlava
- trojice: tři navzájem zaměnitelné znaky; kontrola na šifře RemoteFox se 3 zápisy na písmeno; u nalezené trojice test mince

## 20:35  Výsledky: mince, písaři, trojice
- podíl k: jazyk A 59–63 %, jazyk B 65–67 %; uvnitř jazyka se písaři liší jen o 2–4 body (na hraně) → predikce „všichni stejně“ FALSIFIED, ale rozdíl jde hlavně po A/B, ne po osobách
- opakování k/t na řádku: 62,5 % vs. náhoda 57,5 % (i po odečtení kolísání mezi stránkami a bez stejných slov)
  - efekt slábne se vzdáleností: soused +5 b., o 2 dál +2, o 3 dál +1, o 5 dál 0 → setrvačnost ruky
  - kostka = žádná závislost; člověk, který se snaží o náhodu = naopak střídá → ani jedno; spíš zvyk „napiš, co jsi napsal před chvílí“
- trojice: detektor na šifře se 3 zápisy OK (0,99, vše správně); Voynich: jediná trojice i/ii/iii (0,972), ostatní ≤ 0,76
  - i/ii/iii silně podle jazyka/písaře: písař 1 (A) píše „ii“ v 76 %, písaři 2 a 3 (B) v 55 %

## 20:45  Sloučení variant a znovu testy
- nejdřív test mince pro ch/sh (zatím jen podobnost okolí); slučovat jen to, co projde
- sloučení: t→k, f→p, cth→ckh, i/ii/iii→i (+ sh→ch, pokud projde)
- znovu: entropie na znak (čekám pokles) | porovnání půlek Voynichu B | „přeložení“ do 7 jazyků + zamíchaný Voynich jako kontrola

## 20:50  Výsledky po sloučení variant
- ch/sh: test mince prošel (nic nepredikuje líp než „vždycky ch“, 71,4 %) → sloučeno taky
- informace na znak: latina 3,29 | čeština 3,52 | Voynich surový 2,13 | sloučený 1,95 bitu → predikce CONFIRMED (ještě méně)
- půlky Voynichu B: top 50 30 % → 46 % (blízko češtiny/maďarštiny 52 %), ale v rozsahu šumu optimalizátoru (~±10) → jen náznak
- „překlad“ do 7 jazyků: sloučený Voynich je ve všech jen o 0,15–0,31 bitu nad zamíchaným textem, žádný jazyk nevyčnívá; skutečné texty +0,14 až +1,41
- surový vs. sloučený nelze srovnat napřímo (jiné pokrytí slov); srovnávat jen proti vlastní zamíchané kontrole

## 21:00  Dvě hypotézy
- A) transpozice (moje): text zapsaný do tabulky a přečtený po sloupcích → původní sousedé skončí pod sebou nebo v pevné vzdálenosti
  - test: souvislost slov vedle sebe (vzdálenost 1..12) vs. pod sebou (další řádek); kontroly: latina v řádcích, latina transponovaná
  - predikce: vyhrají vodorovní sousedé (nejisté)
- B) výplň „la/ma“ (RemoteFox): část znaků je výplň podle pravidla (ahoj → laahmaoj), čtenář ji ignoruje
  - test: jde výskyt qo- / -y / -dy předpovědět z okolí nebo ze zbytku slova? výplň ano, obsah ne
  - kontroly: čeština (skutečné předpony/koncovky), čeština v la/ma (výplň jistá)
- A) výsledek (milibity nad zamíchaným textem): latina vedle 207 / pod 4 | transponovaná latina vedle 8 / pod 166 / ve vzdálenosti 10: 166 | Voynich B vedle 178 / pod 20, plynulý pokles 27, 19, 11…
  - → transpozice FALSIFIED; Voynich má souvislost u sousedů jako přirozený text (malé „pod“ = efekty pozice v řádku)
- B) upřesnění RemoteFox, kandidáti: qo- a -ey; přidávám -dy a -ain pro srovnání
- B) výsledek výplně:
  - „zbytek slova“ předpoví všechno (i skutečné české morfémy 42–60 %) → tenhle test nic nerozlišuje (slabina návrhu)
  - sousedé: čeština i la/ma 0–1 % | Voynich qo- z konce předchozího slova 10 %, -ey/-dy/-ain ze začátku dalšího 7 % → Voynich má vazbu přes mezeru, čeština ne
  - pravidlo: po slově na -y začíná další slovo na qo- v 31 % (po -n/-r/-l 5–9 %); před qo- končí slovo na -dy v 48 % (před ch- 16 %)
  - odstranění qo-/-ey: pryč 13 % znaků, informace na znak 1,95 → 2,08 (čistá výplň by dala ~2,24) → qo/ey nesou část informace, nejsou čistá výplň

## 21:20  Informace na znak napříč jazyky (dotaz RemoteFox)
- RemoteFox: qo/ey nebudou jediná výplň, bude jí víc
- měření: H(další znak | předchozí znak) vč. mezery, 23k slov pro všechny; + podíl znaků, které nesou < 0,5 bitu (skoro jisté z předchozího)
- bity na znak: stará čeština 3,53 | čeština 3,54 | maďarština 3,70 | latina 3,29 | finština 3,24 | baskičtina 3,18 | němčina 3,15 | italština 3,14 | španělština 3,05 | Voynich B 2,12 → po sloučení 1,94
- skoro jisté znaky (< 0,5 bitu): přirozené 0–3 % | Voynich 8 % (q→o 98 %, i→n 86 %)
- odhad: aby Voynich nesl tolik co italština/stará čeština, musí být ~38–45 % znaků bez informace, tj. ~1,6–1,8 glyfu na písmeno
- Voynich slovo 4,50 glyfu → ~2,5–2,8 písmene ≈ jedna slabika (italština 2,31, stará čeština 2,38, latina 2,59 písmene na slabiku) — hrubý odhad

## 21:40  Pokus o zlomení (RemoteFox: „zkus okcitánštinu a tak“)
- očekávání: nezlomím; cíl je poctivý pokus, jehož výsledek něco znamená
- 1) BPE najde vícegyfové kódy (~1,7 glyfu na písmeno)
- 2) solver homofonní substituce (víc kódů → jedno písmeno), skóre = trigramy písmen jazyka X
- 3) KONTROLA NANEČISTO: okcitánština/katalánština zašifrovaná šifrou Voynichova typu → musí se rozluštit, jinak je výsledek na Voynichu bezcenný
- 4) Voynich vs. okcitánština, katalánština, italština, latina, němčina + zamíchaný Voynich
- BLOCKED: ca.wikisource → 429 i na jednotlivé požadavky; oc.wikisource neexistuje (jen vícejazyčný wikisource.org, taky Wikimedia). Alternativa: katalog Gutenbergu + korpusy Leipzig Wortschatz

## 21:55  Určení jazyka přes slabiky (hlavní otázka RemoteFox)
- otázka: má posloupnost slabik některého kandidáta stejný otisk jako posloupnost slov Voynichu, prokazatelně líp než ostatní?
- omezení RemoteFox: šifra musí jít z hlavy (plynulé psaní) → kalibrace jen jednoduchými šiframi
- oprava: papír v Itálii ~1400 běžný (Fabriano od 13. st.); argument „z hlavy“ stojí na plynulosti rukopisu, ne na chybějícím papíru
- kandidáti: latina, italština, okcitánština*, katalánština*, španělština, němčina, stará čeština, čeština (*moderní Wikipedia z Lipska)
- kalibrace: zašifrovaný vzorek (1 kód na slabiku / 2 kódy 65:35) → přiřadit k jednomu z 8 referenčních textů; úspěšnost + náskok vítěze
- Voynich B až potom, proti rozpětí z kalibrace

## 22:05  Výsledek určení jazyka přes slabiky
- kalibrace, 1 kód na slabiku: 8/8 správně, náskok 0,017 (němčina, malý korpus) až 0,207; vidí i příbuznost (okcitánština ↔ katalánština si jsou nejblíž)
- kalibrace, 2 kódy 65:35: 6/8; chyby němčina → španělština, čeština → španělština; náskoky 0,004–0,063
- Voynich B sudé: španělština 0,449 | okcitánština 0,447 | italština 0,442 | čeština 0,434 | katalánština 0,425 | … latina 0,385
- Voynich B liché: španělština 0,455 | okcitánština 0,443 | italština 0,442 | … latina 0,390
- → náskok 0,002 / 0,012 je menší než náskoky, u kterých kalibrace chybovala → NEROZHODNUTELNÉ
- pozor: pořadí ≈ obecné pořadí „blízko všemu“ (španělština je hub, latina je naopak daleko od všeho); po odečtení průměrné podobnosti vyčnívá nejvíc italština (+0,03), čeština a okcitánština (+0,02) — malé, v šumu

## 22:20  Které slabiky jsou které? + dosazování (RemoteFox)
- RemoteFox: nejpodezřelejší je velký znak jako „H“ uprostřed slov → nejspíš gallows k/t (83–87 % uprostřed, volná volba k/t)
- a) kalibrace: jak přesně párování přiřadí slabiky, když jazyk známe (top 50)
- b) Voynich → italština / okcitánština / španělština: které slovo = která slabika (top 20)
- c) „slovo, guláš, slovo“: dosadit a počítat, kolikrát 2 sousední dosazené slabiky dají skutečné slovo jazyka; kontroly: zamíchaný Voynich, čeština „přeložená“ do italštiny
- a) kalibrace (1 kód na slabiku): top 50 správně italština 50/50, okcitánština 45/50, španělština 48/50 → metoda umí přiřadit slabiky, když jazyk sedí
- b) Voynich → slabiky: chedy→di/de/que, qokain→e/a/et, ol→re/ca/en … ≈ jen pořadí četností
- c) sousední dosazené slabiky = skutečné slovo:
  - italština: text 20,9 % | Voynich 4,9 % | zamíchaný Voynich 4,9 % | čeština 9,0 %
  - okcitánština: 15,3 | 6,5 | 6,0 | 5,9
  - španělština: 19,7 | 3,1 | 2,6 | 6,0
  - → Voynich = zamíchaný Voynich; nalezená slova (era, mente, porque, del) jsou náhoda — objevují se stejně i v zamíchaném textu
- → Voynich NENÍ slabika-za-slabiku (1 kód) italštiny, okcitánštiny ani španělštiny; pokud je, musí tam zůstat víc variant/výplně, než jsme sloučili

## 22:35  Vysoký znak („H“ = gallows k/t/p/f)
- ve slovech: hvězdy 54 %, herbář 49 %, balneo (trubky) 50 %, farmacie 43 % → zhruba každé druhé slovo, ne každé
- skoro nikdy dvakrát ve slově: 1 % (latina 'e' 2× v 15 % slov, 't' 7 %; italština 'e' 10 %, 'n' 5 %)
- → chová se jako pozice ve slově (nejvýš jedna na slovo), ne jako obyčejné písmeno; sedí na „slovo = slabika, gallows = jeden typ souhlásky na začátku slabiky“ (hypotéza)

## 22:40  RemoteFox na callu — samostatně 4 nápady
1) které části slova nesou informaci (znak předpovězený ze zbytku slova); kontrola: la/ma-čeština (výplň = 0 bitů), latina
2) „H“ (gallows) jako hranice slabik: rozdělit slova před gallows → určení jazyka + dosazení
3) jazyk A vs. B: stejný systém, jiný pravopis? párování A↔B vs. B↔B
4) přísnější detektor variant (1 znak, bez řetězení), ověřit na šifře RemoteFox, pak Voynich + dosazení
- 1) VÝSLEDEK: kalibrace OK (výplň la/ma 0,00 bitu, obsah 0,70)
  - Voynich: skoro výplň = i 0,03, n 0,20, q 0,30 (tj. „ain/aiin“ a „qo“ jsou kódy, jejichž části se navzájem určují); a 0,37, y 0,42, e 0,63
  - nejvíc nese začátek slova (1,25 bitu) a l 1,62, r 1,91, d 1,11, ch 1,03
  - → „qo“: q je výplň, o ne; „ey“: nese část informace, není čistá výplň
- 2) VÝSLEDEK (předběžný): rozdělení před gallows → 1,49 kousku na slovo; pořadí jazyků v obou půlkách okcitánština > španělština > čeština > katalánština > italština … latina
  - dosazení: okcitánština 14,1 % (skutečný text 15,3 %, zamíchané kousky 8,2 %); italština 9,9 vs. 6,2; španělština 5,9 vs. 2,6
  - POZOR: kontrola míchala kousky → rozbila i dvojice uvnitř slova; férová kontrola = zamíchat celá slova, pak rozdělit; + zkontrolovat pestrost zásahů
- 2) VÝSLEDEK po férové kontrole: FALSIFIED jako důkaz
  - okcitánština: Voynich 14,1 % vs. zamíchaná celá slova 14,2 % → pořadí slov nic nepřidává; zásahy jsou uvnitř slov
  - zásahy málo pestré: nada/una/del = 47 % všech zásahů (skutečný text: top 3 = 15 %) → pár častých slov Voynichu trefilo pár častých okcitánských slov
  - italština 9,9 vs. 9,2; španělština 5,9 vs. 4,5; latina 6,9 vs. 5,1 → nic průkazného
- 3) VÝSLEDEK: A vs. B 0,483 / 0,495 | B vs. B 0,539 | italština vs. španělština 0,460 | stará vs. nová čeština 0,400 | italština půlky 0,557
  - → A a B jsou si blíž než kterékoli dva různé jazyky v testu, o kousek dál než dvě půlky B → jeden systém, dvě podoby (pravopis/téma/písař)
  - párování slov A→B jde jen podle četnosti (dain→chedy, chol→qokain), stejné slovo se stejným jen 1/50 → korespondence nečitelné
  - A: chol, chor, cho, chy, s, dy (koncovky -ol/-or/-y) | B: chedy, qok-…, okain, okedy (-edy/-eey/-ain)
- 4) přísný detektor: plná čeština 5 planých sloučení (ptal→ptala…) | šifra RemoteFox 0 (varianty se liší o 2 znaky, detektor hledá 1 → kontrola nesedí) | Voynich B: jen qokedy→qokeedy a r→s; porovnání půlek 46 → 66 % (podezřelé, nejspíš kolísání)
  - doplňuji: kontrola s náhodným e→ee v češtině + rozpětí kolísání přes 10 náhodných sloučení
- 4) doplněno: kontrola e→ee v češtině: 12 sloučení, polovina správně (see→se, jee→je, oteec→otec…), polovina planá (ptal→ptala) → detektor najde skutečné varianty s ~50% přesností
  - OPRAVA/šum: sloučení JAKÝCHKOLI dvou slov podobné četnosti posune porovnání půlek Voynichu B ze 46 % na 54–68 % → toto měřítko je u Voynichu nestabilní (±10–20 b.)
  - → neobstojí: „sloučení variant přiblížilo Voynich češtině (46 vs. 52 %)“ i „qokedy→qokeedy zvedlo na 66 %“; obstojí závěry s kontrolami daleko od sebe (dosazování, entropie, pozice, mince)
  - qokedy→qokeedy je přesto jediná silná dvojice, kterou detektor na Voynichu našel → e/ee v tomto slově spíš varianta (náznak)

## 22:55  SHRNUTÍ bloku
- výplň: skoro nulovou informaci nesou i (v ain/aiin), n, q; „ey“ ne
- „H“ = gallows: nejvýš jeden na slovo; rozdělení před ním → nic průkazného (zásahy uvnitř slov, stejně jako u zamíchaných slov)
- A vs. B: jeden systém, dvě podoby; korespondence slov nečitelné
- přísný detektor variant: ~50% přesnost; ve Voynichu našel qokedy↔qokeedy

## 23:10  Zapsáno na Desktop
- ~/Desktop/voynich/: README.md (co jsme zkoušeli), constraints.md (ano/ne, „nemůže být X protože Y“), log.md, scripts/, data/, images/

## 23:12  Generativní test hypotéz (RemoteFox)
- RemoteFox: vymýšlet šifry proveditelné z hlavy ve středověku (naučitelné 5+ lidem, těžké na lámání) + obecné primitivní transformace (slitý text, rotace, obrácení, prohození dvojic, prokládání) → zašifrovat známý text → porovnat otisk s Voynichem
- otisk (nezávislý na jménech znaků): bity/znak, délka slova + rozptyl, pevnost pozic, začátek−konec, „nejvýš 1× ve slově“, skoro jisté znaky, poměr typů/tokenů, hapaxy, opakování slova, vazba přes mezeru, souvislost sousedních slov
- výhrada: slabikové písmo s variantami navrhuji podle naměřených rysů → spravedlivě ho soudí jen rysy, podle kterých nebylo stavěné
- VÝSLEDEK 1. kola (Voynich B: bity 1,89 | délka 4,38 ± 1,54 | pevnost 0,80 | začátek−konec 0,83 | typ/token 0,19 | hapaxy 0,66 | vazba přes mezeru 0,24 | sousedé 177):
  - primitivní transformace (obrácení, rotace, prohození, prokládání) jen zvednou bity a rozbijí pozice → nevysvětlí nic; slitý + znovu rozdělený text daleko
  - žádná hypotéza nesedí; každá selže jinde; nejbližší slabikové písmo / Naibbe jen o kus blíž než prostý text (0,25–0,28 vs. 0,30–0,33)
  - OPRAVA: hapaxy 0,66 ≈ italská SLOVA 0,67, slabiky 0,33 → voynichovské slovo NENÍ slabika; spíš slovo zapsané úsporně (~½ informace na slovo)
- 2. kolo: H13 zápis bez samohlásek (hebrejský způsob; judeo-provensálština/judeo-italština), H14 + koncové tvary písmen, H15 středověké zkracování slov
- VÝSLEDEK 2. kola: nejblíž H14 bez samohlásek + koncové tvary (italština 0,213, latina 0,220) a H16 (+ polovina písmen 2 glyfy, 0,208); prostý text ~0,30
  - H14 sedí na tvar (pevnost 0,83/0,80, začátek−konec 0,80/0,83, once 1,00/0,99, hapaxy 0,64/0,66), nesedí bity (3,03 vs. 1,89)
  - nic nereprodukuje: úzký rozptyl délky slov (1,54), slabší souvislost sousedů (177 vs. ~360), vazbu přes mezeru (0,24)
  - stopa: judeo-provensálština / judeo-italština v hebrejském písmu (ověřit na skutečných textech)
- zapsáno: ~/Desktop/voynich/hypotheses.md, forward_results.txt; README a constraints.md aktualizovány

## 23:40  Čísla na zodiaku? (RemoteFox: čísla slovy, „jeden“)
- test: kdyby popisky u ~30 postaviček byly dny 1–30, stejná sada ~30 slov by se opakovala na každé z 12 stránek
- výsledek: 294 popisků, 221 různých; na 2+ stránkách jen 15 % (s variantou o 1 znak 65 %)
  - kontrola (stejný počet slov z kruhového textu týchž stránek): 22 % / 70 % → popisky se opakují MÉNĚ než náhodná slova
  - → čísla dní psaná stejně: FALSIFIED
- 53 % popisků začíná ok- (orig. ok-/ot-) → společná předpona + proměnlivý zbytek, spíš jména (hvězd?) s „třídním“ znakem

## 23:48  Recepty: formule a čísla na začátku odstavců? (RemoteFox)
- sekce hvězdiček (~300 krátkých odstavců); recept = „vezmi…“ + množství → na pozicích 1–4 by se měla opakovat malá sada slov
- kontroly: začátky ostatních řádků (efekt řádku, ne odstavce); herbář (jiný žánr); slova nadprůměrně častá na pozici vs. zbytek textu
- predikce: začátky pestré, žádné „vezmi“, čísla na 2.–3. pozici neuvidíme (nejisté)
- VÝSLEDEK recepty (292 odstavců): 1. slovo 77 % různých, top 5 = 10 % → žádné opakované „vezmi“; na 2.–3. pozici žádná malá sada čísel → predikce CONFIRMED
  - ALE: 1. slovo odstavce začíná zdobným p/f v 59 % (herbář 43 %), ostatní řádky 1 % → p/f = značka začátku odstavce (jako iniciála / ℞)

## 23:58  Kruh f57v (RemoteFox)
- řádek 3 = 4× stejná řada 17 samostatných znaků: o l d r v x k m f @169 v t r @170 @171 y c @172 (ve 3. a 4. kopii p místo f → sedí na p/f = varianta)
- obrázek: 4 kruhy textu, uprostřed růžice a 4 hlavy (jedna s tělem) s popisky → 4 opakování ≈ 4 čtvrtiny / 4 postavy
- vzácné znaky řady: v 12× — všech 12 na f57v; @169–@172 po 5–6×, skoro všechny na f57v; x 12× (7 na f57v) → řada používá znaky, které jinde v textu nejsou → zvláštní značení (klíč / abeceda / číslování), ne běžný text

## 00:05  (3) Mezery u „…y qo…“ (RemoteFox: nejdřív 3, pak 1 automaticky)
- a) q uvnitř slova (slepené): co stojí před ním? skoro vždy y → „y qo“ se občas psalo jako jeden kus
- b) pravidlo vs. častá spojení: vazba -y → qo- jen u vzácných slov
- c) po spojení y|qo: klesne vazba přes mezeru na úroveň přirozeného jazyka (0,10)?
- VÝSLEDEK (3):
  - a) q uvnitř slova (23×): před ním y 11× (48 %; y je jinak 11 % znaků) a o 11× → „y qo“ se občas psalo slepeně
  - b) vazba -y → qo-: všechna slova 31 vs. 7 % (4,3×); vzácná slova 15 vs. 7 % (2,1×); hapaxy 14 vs. 7 % (2,1×) → z části PRAVIDLO na úrovni znaků (platí i u slov, která se vyskytnou jednou), z části častá spojení
  - c) spojení všech y|qo: vazba přes mezeru 0,24 → 0,20 (přirozený jazyk 0,10) → y|qo není celá vazba; rozptyl délky slov 1,54 → 3,27 (víc než přirozený 2,75), souvislost sousedů 177 → 93 → text po spojení NENÍ přirozenější
  - → „mezera na špatném místě“: FALSIFIED jako plošné vysvětlení; spíš pravidlo mezi dvěma slovy (začátek slova závisí na konci předchozího)

## 00:12  (1) Skutečné písmo: hebrejština (koncové tvary) a arabština (tvary podle pozice)
- VÝSLEDEK (1) skutečné písmo (Leipzig, moderní Wikipedia):
  - hebrejština s koncovými tvary: pevnost 0,66 (Voynich 0,80), začátek−konec −0,03 (+0,83), typ/token 0,59 (0,19) → pořadí #28, hůř než prostá italština
  - arabština s pozičními tvary: pevnost 0,85 ✓, vazba přes mezeru 0,22 ✓ (0,24), sousedé 150 ✓ (177), ale začátek−konec −1,08 ✗ (člen al-, předpony) → #19
  - OPRAVA: dobrá shoda H14 byla zčásti artefakt — simulace dala koncový tvar KAŽDÉMU písmenu, skutečná hebrejština jen 5
  - problém: skutečné písmo = zároveň skutečný jazyk; hypotéza je románský jazyk v tom písmu → dotáhnout: aljamiado (španělština v arabském písmu) a judeo-románština (hebrejské písmo, 5 koncových tvarů, samohlásky přes pomocná písmena)
- VÝSLEDEK dotažení (románský jazyk v cizím písmu):
  - arabské písmo s pozičními tvary (aljamiado styl): pevnost italština 0,79 / španělština 0,78 / okcitánština 0,81 ✓ (Voynich 0,80); italština navíc začátek−konec 0,77 ✓, hapaxy 0,65 ✓ → celkově #2 (0,213)
  - hebrejské písmo s 5 koncovými tvary (judeo-románština): pevnost 0,64–0,71 ✗ → hebrejská stopa SLÁBNE
  - co nevysvětlí žádné písmo samo: nízké bity (1,89 vs. 2,66–3,16), úzký rozptyl délky slov, slabší souvislost sousedů, silnější vazba přes mezeru → potřeba další vrstvy (rozvláčnost/výplň, varianty, pravidlo návaznosti)

## 00:25  Které znaky jsou tvary téhož písmene? (RemoteFox)
- dvojice = znaky, které si nekonkurují o pozici (jen začátek vs. jen prostředek, jen prostředek vs. jen konec) a jinak se chovají stejně
  - začátek↔prostředek: porovnat, co následuje; prostředek↔konec: porovnat, co předchází; uznat jen vzájemně nejlepší shodu nad 95 % náhodných dvojic
- kalibrace: skutečná arabština + italština arabským písmem (známé odpovědi); negativní kontrola: prostá italština
- pak Voynich B (sloučené varianty)
- VÝSLEDEK 1. verze: kalibrace slabá — arabština začátek↔prostředek 1 z 11 (správně), prostředek↔konec 1 ze 4 nalezených správně (možných 16); prostá italština 0 falešných ✓; Voynich jen i~m (triviální: oba stojí za a)
- 2. verze: kontext = 2 sousední znaky; měřit i „správný partner mezi 3 nejlepšími“
- VÝSLEDEK 2. verze (kontext 2 znaky):
  - italština arabským písmem: prostředek↔konec — správný partner 1. u 5 z 8 písmen, mezi 3 nejlepšími u 7 z 8 (náhoda ~1) → metoda funguje, když je pod tím románský jazyk v pozičním písmu
  - skutečná arabština: 7 z 26 první, 10 z 26 mezi 3 (náhoda ~0,8)
  - Voynich: skoro každý znak uprostřed má jako nejlepší „koncový tvar“ totéž y (p, e, o, d, a, ckh → y); q nemá žádného jasného dvojníka uprostřed
  - → koncovky Voynichu se nechovají jako koncové tvary JEDNOTLIVÝCH písmen, ale jako malá uzavřená sada zakončení / značek (y, r, m, n) na čemkoli; q = předpona/značka, ne počáteční tvar písmene
  - → shoda pevnosti pozic s arabským typem písma neznamená stejný mechanismus

## 01:00  Předávka
- ~/Desktop/voynich/HANDOFF.md: stav, jak s RemoteFox pracovat, mapa skriptů, TODO (9 bodů), pasti
- globální paměť: voynich-project → odkaz na HANDOFF.md

## 30. 9. (nové vlákno, t14)  Zakončení: gramatika, razítko, nebo setrvačnost? — `endings.py`
- projekt přesunut do ~/Syncthing/c0d3z/ai/voynich, závislosti přes uv (pyproject.toml)
- OPRAVA plánu z handoffu: la/ma NENÍ negativní kontrola — výplň vkládá slabiky, italské koncovky (a shoda) zůstanou (la/ma 1,31 ≈ italština 1,36)
- místo ní umělé kontroly nad italštinou: razítko (zakončení losované nezávisle) a setrvačnost (50 % zopakuje předchozí)
- měřeno: dvojice slov ve vzdálenosti d na stránce, různé jádro; podíl se stejným zakončením / totéž po zamíchání slov na stránce (20×)
- VÝSLEDEK (k = 1, nejvíc dvojic, nejmenší šum), d = 1 / 2 / 3 / 5 / 10:
  - razítko 1,00 / 1,00 / 1,01 / 1,00 / 1,01 (plochá ✓); setrvačnost 3,26 / 2,20 / 1,63 / 1,16 / 0,97 (kopec ✓)
  - latina 1,23 / 1,01 … (ostrý špic jen u sousedů); italština 1,36 / 1,20 / 1,09 / 1,05 / 1,02; čeština 1,35 / 1,22 / 1,11 / 1,04 / 1,02
  - Voynich A 1,10 / 1,08 / 1,07 / 1,04 / 1,03; Voynich B 1,04 / 1,05 / 1,02 / 1,02 / 1,03
  - → Voynich: žádný gramatický špic (B 4 % vs. jazyky 23–36 %), ale ani čisté razítko; slabá dlouhá závislost
  - podezření: d = 10 u B (k = 2, 3) vyšší než d = 5 → nejspíš pozice v řádku (řádek ~10 slov, konec řádku má svá zakončení) — neověřeno
- kontrola konce řádku: bez prvního/posledního slova řádku A 1,07 / B 1,03, míchání jen uvnitř řádku A 1,06 / B 1,03 → NENÍ to rozložení řádku; zbytek = slabá místní shoda (~10× slabší než umělá setrvačnost 0,5), sedí na „ruka se rozjede“ jako u k/t

## Zakončení napříč jazyky a písmy — `ending_languages.py`
- k = 1, d = 1: katalánština 1,71, okcitánština 1,65, čeština 1,45, italština 1,36, arabština 1,34, hebrejština 1,31, španělština 1,28, latina 1,23, němčina 1,17, baskičtina 1,15, stará čeština 1,14, maďarština 1,11, finština 1,08; italština bez samohlásek (H13/H14) 1,15–1,16, zkracování (H15) 1,35
- Voynich A 1,10, **Voynich B 1,03 = nejnižší ze všech 13 jazyků i 8 simulovaných písem**
- zápis bez samohlásek posune italštinu k Voynichu (1,36 → 1,16), ale ne až k B
- k = 2 zašpiněné syntaxí (maďarština d = 2 2,01, italština d = 2 1,33 — opakované funkční vazby), čtu k = 1

## Odkud zakončení bere informaci — `ending_source.py` (SLEPÁ ULIČKA)
- tipovačka (učí se na sudých stránkách, hádá na lichých): zakončení z jádra / z předchozího zakončení / z prvního znaku dalšího slova
- kontrola „slovník“ (každé slovo pevné náhodné zakončení) 0,54 leží mezi přirozenými jazyky (0,34–0,67) → „jádro předpoví zakončení“ nic nerozliší (většina kmenů má jedno převažující zakončení)
- jediné, v čem Voynich vyčnívá: další slovo 0,05–0,08 (nejvíc ze všech) = známé -y → qo-

## Je řádek samostatný celek? (LAAFU) — `lines.py`
- dvojice uvnitř řádku vs. přes konec řádku uvnitř odstavce (<%> začátek, <$> konec); vazby v mbit nad náhodně přespárovanými dvojicemi
- pravidlo -y → qo-: uvnitř řádku A 2,13× / B 4,28×; přes konec řádku A 0,93× / B 1,21× → pravidlo přes konec řádku NEPLATÍ
- vazba znak→znak (mbit, uvnitř / přes konec): A 138 / 4, B 247 / 5; italština zalomená 67 / 44, seznam (řádky z náhodných míst) 82 / −11, věta na řádek 74 / 21, úsek věty (mezi čárkami) na řádek 76 / 2
- vazba slov (top 50): A 63 / −21, B 147 / 12; zalomená 239 / 78, seznam 260 / −14, věta 276 / 34, úsek 256 / 20
- kontroly: uvnitř řádku zmenšené na stejný počet dvojic — B znaky 245 ± 20, slova 90 ± 14 (A 129 ± 16 / 46 ± 16) → není to velikostí vzorku; kraje řádku nejsou chudší (konec řádku 2,50 bitu vs. uvnitř 2,26) → není to stropem
- → **řádek Voynichu není zalomená próza**; konec řádku padá na hranici celku (nejméně úsek věty) nebo jsou řádky samostatné položky
- rým (poslední slova řádků ob 1 a 2): Dalimil 3,52 / 6,33 (k = 1 / 2); Voynich A 1,13 / 1,21, B 1,06 / 1,18 ≈ italská próza po úsecích (1,12 / 1,59) → rýmovaný verš s viditelnými koncovkami NE (výhrada: pokud zakončení nekódují skutečné koncovky, rým by nebyl vidět)

## Jak se řádek vejde do šířky? — `line_shape.py` (sekce receptů, bez posledních řádků odstavců, 817 řádků)
- délka řádku v glyfech: Voynich 61,2 ± 6,4 (cv 0,10); italština sázená do stejné šířky 58,1 ± 2,6 (0,04); úsek věty na řádek 39,3 ± 23,9 (0,61) → řádky VYPLŇUJÍ šířku, délka není daná obsahem
- délka slova podle pozice: Voynich první 5,10 / druhé 4,52 / uprostřed 4,64 / poslední 4,38; sazba 6,05 / 4,74 / 4,70 / 4,57 (dlouhé slovo, které se nevešlo, přeteče na další řádek — typický otisk zalamování!)
- zakončení posledního slova řádku: `-m` 28 % (jinde mimo top 4); `-y` 35 % vs. 42 % uprostřed
- → rozpor s lines.py: řádek vyplňuje šířku jako zalamovaný text, ale vazby přes konec řádku jsou pryč; dvě čtení: (1) obsah řádku samostatný + dorovnání (`-m` jako výplň/stlačení), (2) souvislý text, zápis se na začátku řádku resetuje
- vazba slov ob jedno přes konec řádku (poslední → druhé slovo dalšího řádku), rozhodla by mezi (1) a (2): Voynich B 25 / 36 vs. uvnitř 26 ± 13; A 9 / 12 vs. 20 ± 18; kontroly nesourodé → NEROZHODNUTO (signál ob jedno je moc slabý na ~2000 dvojic)

## Značka na začátku řádku — `line_start.py` + ad-hoc
- první slova řádků (bez 1. řádku odstavce) proti slovníku ze středu řádků: známá jak jsou A 75 % / B 79 % (kontrola 82 / 89 %), po odříznutí 1. znaku 89 / 88 % (kontrola 80 / 73 %) → začátek řádku NESE PŘIDANÝ ZNAK
- nadměrně na začátku řádku: y (A 3,5×, B 4,3×), s (2,2× / 7,0×), d (B 2,6×), p (B 3,3×); u y-slov známá 53–64 % → po odříznutí 90 %
- po odříznutí se vazba přes konec řádku NEVRÁTÍ (B -y → qo- 1,21× → 1,21×, znaky 6 → 0 mbit) → reset zápisu jen v 1. glyfu to nevysvětlí
- značené začátky (y/s/d/p + slovo) nezačínají po odříznutí na qo nikdy (0–0,6 %); neznačené začátky mají qo- v 25–35 % BEZ OHLEDU na konec předchozího řádku (uvnitř řádku 31 % jen po -y, jinak 7 %) → začátek řádku se chová jako „po -y“; přidaný znak a qo- se vylučují
- hypotéza „y-/s-/d- na začátku řádku = jiné qo-“: FALSIFIED — qo+X existuje u 59–74 % (kontrola 60–72 %), žádné obohacení; zato samo X je běžné slovo v 88–96 % (kontrola 72–78 %) → značka = předsazený glyf před celé obyčejné slovo

## Dobové korpusy — `data/period/` (4 agenti) + `period_battery.py` → `period_results.txt`
- ~30 mil. slov, 24 jazykových skupin: arabština 3,5M (medicína), perština, hebrejština 2,2M (bez medicíny), judeo-arabština, řečtina (1 dílo), latina 0,65M (60 % medicína/astrologie), italština 1,1M (sever jen 29k veršů, benátština chybí), okcitánština 0,34M (OCR, jen verš+gramatika), katalánština 0,66M, kastilština 6,4M (OSTA, 2,3M medicína+herbáře), aragonština 3M, portugalština 1,3M (část modernizovaná), leónština, navarrština, judeo-kastilština (latinkou), aljamiado 1 soubor LATINKOU (arabským písmem nic použitelného), raná nová horní němčina 1,6M (ReF, diplomatická), střední horní němčina 0,58M (ReM), staročeština 1,07M (Vokabulář webový ÚJČ — JEN OSOBNÍ UŽITÍ, NEŠÍŘIT), střední angličtina 3,4M, střední francouzština 0,41M, střední holandština 1,25M, střední dolní němčina 1 dílo, polština 0,15M (OCR); maďarština nic (OCR nepoužitelné)
- vzorek 30k slov/jazyk, stejný díl z každého díla, kusy po 2000 slovech prostřídané; ſ, σ → s
- GRAFOVÉ PÁROVÁNÍ: Voynich B vs X ≈ ZAMÍCHANÝ Voynich B vs X u všech 24 jazyků (rozdíl ±0,02) → slovní graf Voynichu proti žádnému jazyku nic nevidí; „poměr k X vs X“ jen odráží pestrost pravopisu X (MHG 0,96, hebrejština 0,92 = artefakt) → jako určovač jazyka ZAHODIT
- OTISK (12 rysů): žádný prostý jazyk blíž než 0,305 (MHG), vzdálenost A–B 0,115; nejblíž H16 (bez samohlásek + půlka písmen 2 glyfy) u skoro všech jazyků 0,22–0,25 bez rozlišení → otisk vidí písmo, ne jazyk
- SHODA ZAKONČENÍ (k = 1, d = 1), NEJVÍC ROZLIŠUJÍCÍ:
  - vysoko: iberské 1,39–1,55, polština 1,53, staročeština 1,44, okcitánština 1,38, italština 1,36, semitské 1,23–1,28, řečtina 1,27
  - i BEZ SAMOHLÁSEK zůstává vysoko: iberské 1,33–1,49 (koncové -s/-r přežijí), staročeština 1,30, polština 1,40, okcitánština 1,26
  - nízko: germánské MHG/ENHG/MDU/MND 1,10–1,12, francouzština 1,17, latina 1,15, střední angličtina 0,98; italština bez samohlásek 1,08 / +koncové tvary 1,10 / H16 1,02 (italské koncovky jsou samohlásky → zmizí)
  - Voynich B 1,04 ∈ {germánské bez samohlásek, střední angličtina, italština/latina bez samohlásek}; Voynich A 1,14 ≈ latina 1,15, francouzština 1,17, germánské
  - → POKUD koncový glyf Voynichu nese skutečnou koncovku slova: vylučuje iberské jazyky, okcitánštinu, katalánštinu, staročeštinu, polštinu, arabštinu, hebrejštinu, řečtinu (v jakémkoli testovaném písmu); zbývá germánský jazyk, angličtina, francouzština, nebo italština/latina zapsaná bez samohlásek
  - výhrada: kdyby zakončení Voynichu nekódovala skutečné koncovky (razítko/výplň), test nic nevylučuje

## Je znak směs dvou písmen? (Bherzetovo „T“) — `split_test.py` — METODA SELHALA NA KALIBRACI
- model: okolí výskytu (1 vlevo + 1 vpravo, pak 2 + 2 uvnitř slova), 1 vs. 2 skryté „osobnosti“ (latentní třídy, EM), učeno na sudých, skórováno na lichých stránkách
- kalibrace italština/latina: skutečná písmena 512–2238 mbit (medián 978), uměle slité dvojice (n+r, e+o, c+t, m+n, b+p …) 352–1324 → slitá dvojice NEMÁ vyšší zisk než skutečné písmeno; čistota rozdělení 0,50–0,80 (0,5 = náhoda)
- → ze statistiky okolí nejde poznat, že jeden znak skrývá dvě písmena (skutečné písmeno je v různých slovech stejně „rozpolcené“); Voynich čísla (i nejvýš) proto nic neznamenají
- důsledek pro Bherzetův bod 4: dvě písmena téhož tvaru nerozliší ani obrázky, ani tahle statistika; rozlišit jde jen to, co se liší tvarem (agent glyfů)

## Nesou koncovky gramatiku? Řízení předchozím slovem — `ending_government.py`
- informace (mbit nad zamíchanými dvojicemi; podíl entropie znaku), kterou identita předchozího slova (top 50 + ostatní) nese o POSLEDNÍM / PRVNÍM znaku tohoto slova; a poslední znak → další slovo
- kontroly nad italštinou: razítko (koncovka losovaná) −2 mbit ✓; slovník (každé slovo pevná náhodná koncovka) 27 mbit / 0,9 %
- předchozí slovo → KONEC: románské 4–14 %, italština 4,4 %, střední angličtina 3,1 %, latina 2,2 %, staročeština 1,7 %, latina bez samohlásek 1,1 %, hebrejština 0,8 %, **Voynich A 0,6 %, B 0,6 %** (18 / 15 mbit) = pod všemi jazyky i pod kontrolou „slovník“ → koncovky Voynichu předchozí slovo neřídí
- předchozí slovo → ZAČÁTEK: **Voynich B 4,8 %** (mezi nejvyššími), A 2,1 %
- poměr začátek/konec: evropské jazyky ~0,5–1×; hebrejština 3,5×, judeo-arabština 3,6×, arabština 2,3×, kontrola slovník 2,9×; **Voynich A 3,5×, B 8×** → „semitský“ profil: závislost na předchozím slově přistává na začátku slova
- výklad (hypotéza): v hebrejském/arabském pravopisu se krátká funkční slova (a, v, ten, na: ve-, be-, ha-, le-, al-) píšou přilepená na začátek dalšího slova → testovat „evropský jazyk s přilepenými funkčními slovy“ (H17)
- výhrada: část začátkové závislosti u B je pravidlo -y → qo- (znak→znak), ne identita slova

## H17: přilepená funkční slova (hebrejský pravopis) — `glued.py` — FALSIFIED
- slova do 2 / 3 písmen přilepena na začátek dalšího slova, s/bez samohlásek (H14); italština, latina, kastilština, okcitánština, MHG, staročeština
- vzdálenost otisku od Voynichu B se ZHORŠÍ (italština H14 0,334 → glued ≤ 2 H14 0,392, ≤ 3 H14 0,487; totéž u všech jazyků)
- slova delší (5–8 glyfů vs. 4,38), rozptyl délek větší, hapaxy 0,72–0,89 (Voynich 0,66)
- poměr začátek/konec (řízení předchozím slovem) nejvýš 2,5 (Voynich B 7,7, A 3,3) → přilepené předpony se kombinují s čímkoli, silnou vazbu na předchozí slovo nevyrobí
- semitský profil hebrejštiny/arabštiny tedy není jen přilepenými slovy; Voynichova „začátková“ závislost zůstává hlavně pravidlo -y → qo-

## -m na konci řádku
- podíl slov na -m: konec řádku A 11,0 % / B 20,1 %, uprostřed 1,8 % / 0,6 % (6× / 33×); skoro vždy -am (B 85 %)
- záměna -m → -r/-l/-n/-y/-s nedává známá slova častěji než u kontroly (-m slova zevnitř řádku) → není poznat konkrétní zakončení, které -m nahrazuje
- co na konci řádku UBÝVÁ (B): -in −7,2 b., -y −6,2, -ar −3,9, -ol −2,3; přibývá -am +16,6, -om, -g → -am bere místo VÍCE zakončením
- (A): ubývá -ol −11,8, -or −7,4, -o −4,2; přibývá -am +6,3, -in +4,7, -g +3,3, -d, -om, -al
- `g` skoro výhradně na konci řádku (A 3,4 %, B 1,8 % vs. uprostřed 0,0–0,2 %)
- hypotéza: -am / -g = ZKRATKA NA KONCI ŘÁDKU (jako středověké zkracování při dorovnávání řádku: nosovka, -us značkou) — sedí s tím, že řádky vyplňují šířku

## -y → qo-: pravidlo hlásek na hranici (sandhi), ne gramatika
- co předpoví PRVNÍ znak slova: identita předchozího slova (top 50) vs. jen jeho poslední znak (mbit nad zamíchanými)
- poměr „poslední znak / celé slovo“: evropské a semitské jazyky 0,28–0,58 (rozhoduje, JAKÉ slovo předchází); stará čeština 0,92; **řečtina 1,37** (pravopisná pravidla na hranici slov: pohyblivé ν a elize — po -ν začíná další slovo samohláskou 44 %, po -ε 24 %; navíc polytonický přízvuk na konci slova závisí na tom, co následuje); **Voynich B 1,38, A 1,26**
- → vazba přes mezeru ve Voynichu je nesená znaky na hranici (jako sandhi / pravopisné spojování), ne vztah mezi slovy
- sedí s řádky: sandhi platí uvnitř úseku řeči a na pauze se přeruší → pravidlo neplatí přes konec řádku (lines.py) → čtení „řádek = úsek řeči / fráze“
- výhrada: top 50 slov nevidí vzácná slova, poslední znak má každé slovo; handicap je ale stejný pro všechny jazyky

## Směr vazby na hranici — `boundary_direction.py` + cílený test
- obecný test (uvnitř téhož typu slova, tip z hraničního znaku souseda, sudé/liché stránky, min. 5 pozorování): řečtina zpětně 3,6 % / dopředně 0,6 % (kalibrace ✓, pohyblivé ν je zpětné); Voynich B zpětně 2,8 % / dopředně 6,3 %; A ~0 / ~0; ostatní jazyky ±3 % (šum)
- cílený test, slova viděná s qo- i bez něj:
  - B: totéž slovo má qo- po -y v 52 % (n = 5376), jinak 17 % → 3,15× (DOPŘEDNĚ); jádro končí -y před qo- 85 % vs. 56 % → 1,52× (zpětně)
  - A: 27 % vs. 16 % → 1,68×; 52 % vs. 34 % → 1,55× (oba směry podobně)
- → v B se ZAČÁTEK slova mění podle konce předchozího (qo- se přidá po -y) — typ keltské mutace / italského zdvojení po určitých slovech (stará italština ho místy píše: a llui, e lla); v A symetrické
- kalibrace dopředného typu chybí (nemáme keltský text; velština mutuje podle identity slova, ne podle posledního písmene)

## H18: složený generátor ze všeho naměřeného — `composite.py` — NEPOMOHL
- italština (Boccaccio, úseky vět podle interpunkce): celé úseky na řádek; bez samohlásek + koncové tvary; koncová samohláska = společný znak Y; dopředné pravidlo QO- po samohlásce (p = 0,3 / 0,6, jinak p/4) jen uvnitř řádku; značka na začátku řádku (Y/S/D), zkratka M na konci; volná varianta K/T se setrvačností
- ověřené (stavební) rysy sedí: přes konec řádku 7,5 mbit (Voynich 4,4), uvnitř 150 (247), shoda koncovek 0,97 (1,04)
- NA NEPOUŽITÝCH RYSECH vzdálenost 0,41–0,50 = stejně jako prostá italština bez samohlásek (0,415); italština bez úprav 0,711, Voynich A 0,203
- nevysvětlené tvrdé jádro: informace na znak 1,89 (H18 2,5–2,8), rozptyl délky slova 1,54 (2,3), různá slova/všechna 0,19 (0,31–0,36), předchozí slovo → konec 0,6 % (2,3–3,0 %)
- → mechanismy na hranicích slov a řádků vysvětlují „tvar“, ne slovník: voynichovská slova jsou pravidelnější, méně pestrá a s předvídatelnějšími znaky, než dá jakýkoli zápis přirozeného slova, který jsme zkusili → chybí vrstva kódování SLOVA (pravidelný kód / slabikový zápis / nomenklátor?)

## H19: souhláskový skelet + společná koncová značka Y — `skeleton.py`
- nejdřív mřížka ztrátových zápisů (bez samohlásek, sloučení souhlásek do 6/10 skupin, zkrácení na 3–4 souhlásky): slučování souhlásek sníží informaci na znak na úroveň Voynichu (1,88), ale slovník se smrskne moc (různá slova/všechna 0,04–0,13 vs. 0,19, hapaxy 0,19–0,50 vs. 0,66) → homografie tudy NE
- ALE: italština jen bez samohlásek + koncová samohláska = jeden společný znak Y sedí na B ve 4 rysech najednou: rozptyl délek 1,55 (1,54), různá slova/všechna 0,18 (0,19), pevnost pozic 0,79 (0,80), hapaxy 0,56 (0,66); nesedí délka slova (3,3 vs. 4,4) a informace na znak (2,43 vs. 1,89)
- + část souhlásek jako pevná dvojice glyfů (0–60 %): prodlouží slova a sníží informaci na znak, ale ROZŠÍŘÍ rozptyl délek (1,8–2,9) → nejlepší MHG 20 % náhodných dvojic 0,245 (H16 dřív 0,22) — průlom ne
- klíčový rys: slova dlouhá a skoro stejně dlouhá — rozptyl/průměr délky Voynich 0,35 (A 0,38), zápisy přirozených slov 0,5–0,6
- předpona vs. délka zbytku slova (B): qo- u zbytku 3–5 glyfů 17–23 %, u 6–8 glyfů 4–8 % → dlouhá slova předponu nedostávají (strop délky ~7–8 glyfů); krátká se ale předponou nedoplňují (qo- u 1glyfového zbytku 11 %)

## Abeceda z obrázků — milník 1 (agent + dokončení) — `scripts/glyphs/`, `glyph_results.md`
- 28 skenů v plném rozlišení (`data/scans/`), linka segmentace → zarovnání s ZL3b → rozdělení slov na glyfy (HMM) → výřezy → shlukování; 4026 výřezů, 15 štítků, skoro vše písař 3 (recepty)
- kalibrace na uměle vykresleném textu se známými písmeny: Voynich se chová jako text z různých písmen s ~25–40 % chybných štítků; žádná dvojice EVA neklesla k 0,5 → EVA v tomto rozlišení nic nerozlišuje zbytečně
- k/t, ch/sh: tvarem různé (AUC 0,78–0,89 / 0,88–0,96), chováním stejné → „dva tvary, jedno písmeno“ (varianta ruky) potvrzeno kombinací tvar + chování
- čištění podle šířky výřezu zvedá 5-NN 0,57 → 0,69, párování 1:1 0,33 → 0,44; výjimka a/o: oddělitelnost s čištěním KLESÁ 0,87 → 0,79 (ve stejném okolí 0,69) → po prohlídce náhledů nejspíš artefakt řezání (výřezy o chytají tah sousedního glyfu, o + čárka ≈ a)
- slabiny: rozdělení slova na glyfy (koš výřezů přes 2–3 glyfy), slabé rysy, skoro jen písař 3, kalibrace jen na vykresleném písmu

## Jsou „písmena“ Voynichu skupiny glyfů? — `chunks.py` — rozvláčná záměna písmen NE
- rozřezání slov postupným slučováním nejčastějších dvojic (BPE); MDL jako stopka SELHAL (slučuje až k celým slovům: 131 jednotek, F1 0,62) → stopka na velikosti abecedy 25 / 30 / 35
- kalibrace: italština rozvláčnou šifrou (43 písmen → pevné skupiny 1–3 glyfů z 12): při 30 jednotkách F1 hranic 0,92 a otisk se VRÁTÍ k italštině (bity/jednotka 3,11 vs. 3,14; délka 4,79 vs. 4,54; rozptyl 2,82 vs. 2,60)
- Voynich B po rozřezání: 25 j. = holé glyfy (1,89 / 4,38 / 1,54); 30 j. 2,27 bitu / 3,28 j. na slovo / rozptyl 1,27; 35 j. 2,57 / 2,72 / 1,05 (A obdobně: 2,52–2,75 / 2,74–3,11 / 1,25–1,30)
- jednotky: e, o, ok, l, y, che, dy, a, r, q, ain, k, ch, d … / y, che, dy, o, ain, k, e, qok, ch, ok, d, ol, ee, ar …
- → po správném rozřezání by rozvláčná šifra ukázala přirozená písmena; Voynich zůstává daleko (málo bitů, krátká a stejně dlouhá slova) → omezení je na úrovni SLOVA (šablona / sloty), ne kódování jednotlivých písmen

## Samo-citace (Timm & Schinner 2020) — `self_citation.py` — NEVYLOUČENA, ale nevysvětlí hranice slov
- „skoro dvojče“ (1 editace) mezi posledními 5 slovy, pozorované / zamíchané na stránce: Voynich A 1,18×, B 1,14× (přesné opakování 1,32 / 1,24); jazyky 0,87–1,38 (nejvýš hebrejština 1,38, arabština 1,26 — kořenová stavba slov); zápis bez samohlásek ~1,0
- generátor „opiš jedno z posledních N slov + 0–2 náhodné změny“: N = 20 → 2,3–2,7×; N = 100 → 1,17× (= Voynich); N = 400 → ~1,0 → test dvojčat sám samo-citaci z posledních ~10 řádků NEVYLOUČÍ
- můj generátor mění slova náhodně a rozbije jejich stavbu (bity 3,6, různá slova/všechna ≥ 0,52) → tyhle rysy jako argument proti Timmovi nepoužívat (jeho změny jsou šetrnější, z paměti, neověřeno)
- tvrdý rozdíl: vazba přes mezeru — opisovací generátor 0,03–0,05, Voynich B 0,24; opisování samo nevyrobí pravidlo -y → qo- (platí i u hapaxů, jen uvnitř řádku, dopředným směrem)

## Soustava „mutací“ na začátku slova (uvnitř téhož jádra)
- jádra viděná s více začátky (qo-, o-, ch-, d-, y-, s-, holé); tabulka konec předchozího slova × začátek, buňka = pozorováno / očekáváno při nezávislosti
- UVNITŘ ŘÁDKU, B (17 361 dvojic):
  - po -y: qo- 1,69×, s- 1,52×, d- 1,28×; ch- 0,64×
  - po -n (-ain): ch- 1,63×, o- 1,44×; qo- 0,39×
  - po -r: holé 1,42×; qo- 0,28×, d- 0,32×, s- 0,26×
  - po -l: ch- 1,39×, holé 1,22×; qo- 0,46×
  - po -s: holé 2,22×; qo- 0,22×, d- 0,09×
  - po -o: holé 2,26×, d- 2,01×; o-/ch- ~0,4×
- A uvnitř řádku: stejná znaménka, slabší (po -y qo- 1,58×, po -s qo- 0,19×, po -o holé 1,78×, po -r qo- 0,52×)
- PŘES KONEC ŘÁDKU: tabulka plochá (bez systému, malé počty); začátky řádku mají vlastní rozložení (B: d- 21 %, s- 16 %, y- 15 %, qo- 15 % — značka začátku řádku)
- → celá soustava střídání začátku slova podle konce předchozího, platná jen uvnitř řádku = hláskové spojování (sandhi / mutace) uvnitř úseku řeči; „řádek po -m“ z ploché tabulky byl jen konec řádku
- literatura: oblibenost y|q na hranici slov je známá („Glyph combinations across word breaks in the Voynich manuscript“, academia.edu); tabulka uvnitř téhož jádra s kontrolou přes konec řádku — nově podle mě, NEOVĚŘENO
- odříznutí spuštěných předpon (qo-/d-/s- po -y, o-/ch- po -n …; B 7020×): KRUHOVÝ test — odříznutí podle předchozího slova samo vyrobí vazbu (bnd_mi 0,24 → 0,36, sousedé 177 → 214; náhodné odříznutí 0,16 / 126); čisté je jen: různá slova/všechna beze změny (0,19) → sloučení qokedy + kedy slovník nezmenší

## Kde ve slově sedí informace o sousedovi
- vazba mezi sousedními slovy (mbit nad zamíchanými, top 50 + ostatní), zvlášť pro celé slovo / začátek / jádro / konec (u jazyků první písmeno / prostředek / poslední písmeno); stejné dvojice ve všech sloupcích
- Voynich B: slovo 113, začátek 13, jádro 113, konec 12; A: 47 / 7 / 100 / 20
- jazyky, jádro: italština 94, latina 27, kastilština 149, MHG 84, staročeština 52, střední angličtina 126, hebrejština 45, arabština 100
- jazyky, konec: italština 121, latina 43, kastilština 196, MHG 60, staročeština 172, střední angličtina 44, hebrejština 33, arabština 49
- → jádra Voynichu nesou sousední vazbu jako kmeny přirozených slov; konce skoro nic (nejméně ze všech) → smysl v jádrech, konce ozdoba/výplň/zkratka; sedí se „skutečný text“ a s tím, že koncovky nejsou gramatika

## Kalibrace sandhi na psaném zdvojení staré italštiny
- dobové italské texty: psané zdvojení počáteční souhlásky (a llui) jen v Anonimo Romano (Cronica, římský dialekt, 14. stol.) 0,64 % slov a Novellino 0,43 %; ostatní ~0 (normalizované edice?)
- Anonimo Romano, jádra viděná se zdvojením i bez (5748 výskytů, 388 zdvojených): identita předchozího slova 222 mbit, jeho poslední písmeno 80 mbit → poměr 0,36 (spouští konkrétní slova: e, che, sì; po -e zdvojeno jen 17 %)
- Voynich: poměr 1,3–1,4 (spouští poslední znak, ne slovo) — jako řecká pravopisná pravidla (1,37)
- → Voynichova soustava na hranici NENÍ lexikálně spouštěné zdvojení italského typu; je řízená tvarem/zvukem posledního znaku (fonologické/pravopisné pravidlo)

## Soustava na hranici podle písařů a sekcí
- klíčové buňky (u jader s více začátky, uvnitř řádku, pozorováno/očekáváno):
  - písař 2 (B, lázně): y→qo 1,64 · n→qo 0,27 · r→qo 0,25 · s→qo 0,17 · n→ch 1,63 · y→ch 0,59 · s→holé 2,46 · o→holé 2,20 · y→d 1,22
  - písař 3 (B, recepty): 1,73 · 0,47 · 0,31 · 0,33 · 1,63 · 0,65 · 2,18 · 2,15 · 1,23
  - písař 1 (A, herbář): 1,60 · **1,05** · 0,54 · 0,19 · **1,02** · 0,72 · 1,37 · 1,77 · 1,12
  - sekce B (lázně), S (hvězdy/recepty), H v B: stejný obraz; H v A: jako písař 1
- → soustava nezávisí na písaři (písaři 2 a 3 skoro totožní) → patří k systému zápisu/jazyka, ne ke zvyku ruky
- → A a B se liší v JEDINÉM řádku: po -n (-ain/-aiin) v B o-/ch- a potlačené qo-, v A neutrální → Currierovy „jazyky“ se tu chovají jako dvě nářečí jednoho pravidla spojování, ne jako dvě šifry

## Značka na začátku řádku závisí na jádru
- co následuje po prvním znaku, začátek řádku vs. slova uvnitř řádku se stejným prvním znakem (B / A):
  - y-: začátek k 45 %, ch 48 % | uvnitř k 81 %, ch 5 % (A: 40/43 vs. 80/4)
  - d-: začátek a 54 %, ch 38 % | uvnitř a 80 %, ch 5 % (A: 45/39 vs. 71/10)
  - s-: začátek a 51 %, o 40 % | uvnitř a 63 %, o 24 %
  - o-: začátek k 45 %, l 25 % | uvnitř k 68 %, l 16 %
- → začátky řádků = obyčejná slova (chedy…) s předsazeným y-/d-/s-/o-; volba značky podle prvního znaku jádra: ch → y/d, k → y/o, a → d/s, o → s
- jednotný popis (hypotéza): qo-, o-, ch-, d-, y-, s-, holé = tvary jedné sady počátečních střídnic; vybírá je levý kontext (konec předchozího slova uvnitř řádku, nebo pauza na začátku řádku), u pauzy navíc první znak jádra — jako keltské mutace / předsazené hlásky po pauze

## Určení jazyka podle chování slov (nezávislé na pravopisu) — `word_typology.py`
- rysy: pokrytí 10 / 100 nejčastějších slov, různá slova/všechna, hapaxy, vazba sousedů a její pokles se vzdáleností, shlukování opakovaných slov
- kalibrace (půlky 24 jazyků): 33/48 najde svou druhou půlku; chyby skoro jen uvnitř iberské rodiny → RODINU pozná; vzdálenost půlek téhož jazyka medián 1,0, nejbližší jiný jazyk 1,3
- jádra (bez předpony a posledního znaku) se slijí moc (top 10 pokryje 40–46 %) → zahozeno
- Voynich od všeho 2,0–2,9 (dál než jsou od sebe dva různé jazyky) → přesná shoda s žádným jazykem
- top 10 slov pokryje 20–23 % = jazyky s mnoha malými slovy a málem koncovek (italština 0,20, francouzština a kastilština 0,24, střední angličtina 0,24); latina 0,16, stará čeština 0,17, semitské 0,08–0,13; bez samohlásek roste (italština 0,20 → 0,28, MHG 0,15 → 0,21, latina jen 0,17)
- pořadí nejbližších se mezi půlkami Voynichu MĚNÍ: B 1. půlka okcitánština bez samohlásek 1,99, italština bez samohlásek 2,31, střední dolní němčina, francouzština; B 2. půlka dolní němčina 2,75, okcitánština bez samohlásek, řečtina; A 1. půlka dolní němčina, francouzština, portugalština, okcitánština; A 2. půlka řečtina, raná nová horní němčina bez samohlásek, okcitánština
- STABILNÍ jen: blízko západoevropské jazyky s málem koncovek (okcitánština, francouzština, italština bez samohlásek, dolní němčina); vždy nejdál arabština, hebrejština, iberské bez samohlásek; latina ani slovanské jazyky nikdy nahoře
- dolní němčina = 1 dílo (Sedm mudrců) → nespolehlivé

## OPRAVA: slovo nese plnou informaci, ne polovinu
- entropie slov (četnosti slov, 20k tokenů): Voynich B 8,91, A 9,11 bitu/slovo; jazyky 8,3–11,3 (nejblíž: francouzština 9,12, italština bez samohlásek 9,08, kastilština bez samohlásek 9,13, okcitánština bez samohlásek 9,26, dolní němčina 9,01; latina 11,1, stará čeština 10,6, hebrejština 11,3, arabština 11,3)
- staré tvrzení „~½ informace na slovo“ (bity/znak × délka) bylo ŠPATNĚ: ten odhad u jazyků přestřelí skoro 2× (16–20 místo 9–11), protože model „znak podle předchozího znaku“ jejich slova popíše špatně
- nový přesný rys: poměr (bity/znak × (délka+1)) / entropie slov = Voynich B 1,14, A 1,17; jazyky 1,6–2,0; zápisy bez samohlásek 1,2–1,5 → voynichovská slova jsou skoro úplně popsaná pravidlem „který znak smí následovat po kterém“ (šablona / konečný automat), přirozená slova potřebují delší kontext
- → nízká informace na znak = rozvláčný, pravidelný zápis, ne ztráta obsahu; množství informace na slovo sedí na západoevropské jazyky s málem koncovek, případně zapsané bez samohlásek

## Zipfův zákon zkracování a kde je identita slova
- nejčastějších 20 slov: průměrná délka / průměr všech tokenů — jazyky (24, i bez samohlásek) 0,44–0,67; Voynich A 0,70; **Voynich B 0,96** (= náhodný kódový slovník 0,97); korelace log četnost × délka: jazyky −0,24 až −0,42, Voynich −0,23, kódový slovník 0,02
- jádra (bez qo-/o-/q- a koncové části edy/eedy/dy/ey/eey/y/ain/aiin/ol/ar/or/al/am/n/l/r): jádra 20 nejčastějších slov 0,84 (B) / 0,95 (A) glyfu vs. ostatní 2,25 / 2,44; 16–20 % tokenů častých slov má jádro prázdné; korelace četnost × délka na jádrech −0,39 (= jazyky) → Zipf platí NA JÁDRECH, šablona (předpona + koncovka) krátká častá jádra vycpává → vysvětluje i úzký rozptyl délek slov; kódový slovník NE
- nejčastější jádra B: k 22,4 % (!), ∅ 10,9 %, ch 10,7 %, d 4,5 %; A: ch 11,1 %, d 9,6 %, k 8,9 %, ∅ 7,1 % → „k“ (gallows) nejspíš část šablony, ne slovo
- podobnost okolí (PPMI, levý + pravý soused), stejné jádro / stejná koncovka / nic: italština 0,090 / 0,057 / 0,043; latina 0,068 / 0,046 / 0,039; staročeština 0,072 / 0,044 / 0,035; Voynich B 0,124 / 0,093 / 0,072; A 0,089 / 0,074 / 0,064 → jako v jazycích: roli nese hlavně jádro, koncovka o něco méně (B 1,29× nad nic vs. italština 1,33×)
- ZPŘESNĚNÍ: koncovky nejsou „jen ozdoba“ — nesou něco o druhu slova, ale ne shodu ani řízení mezi sousedy

## Slovosled: hledí častá slova dopředu, nebo dozadu?
- 20 nejčastějších slov: informace o NÁSLEDUJÍCÍM vs. PŘEDCHOZÍM slově (mbit nad zamíchanými), podíl „dopředu“
- kalibrace: románské 0,57–0,63 (italština 0,62, kastilština 0,60, okcitánština 0,58, portugalština 0,57; členy a předložky před slovem); staročeština 0,57, polština 0,54; francouzština, střední angličtina, holandština 0,54–0,55; MHG 0,52, ENHG 0,49, latina 0,50; hebrejština 0,50, arabština 0,48, perština 0,50 (semitské členy/předložky jsou přilepené, ne samostatná slova)
- Voynich B 0,48 (uvnitř řádků, i po odříznutí qo-/o-/q-/d-/y-/s- beze změny) → vyrovnané jako latina/němčina/semitské; Voynich A 0,56–0,58 → jako románské/slovanské
- výhrada: nejčastější „slova“ B jsou obměny jádra k (kain, kedy, keedy, kar, kal) → nejspíš ne funkční slova; A a B se tu liší víc než v ostatních testech

## Je první slovo stránky herbáře jméno rostliny? — NE
- první slovo stránky po odříznutí zdobného p/k (EVA p/f/k/t): opakování na téže stránce vs. očekávané z celkové četnosti
- herbář (128 stran): 1. slovo ×1,8 (opakuje se na 30/128 stranách), 2. slovo ×2,9, 3. slovo ×2,5 → první slovo se neopakuje víc než jiná slova
- po odříznutí značky jsou to běžná slova: pchol → chol, kchor → chor, pol → ol, por → or, kchody → chody
- lázně: pchedy → chedy ×20, kchedy → chedy ×31 (nejčastější slova sekce); farmacie ×3,8 u 16 stran (málo)
- → „jméno rostliny na začátku stránky, které se pak opakuje“ nesedí; začátek odstavce = zdobná iniciála + obyčejné slovo

## Gallows jako značka ano/ne — bez rytmu
- B 53 % slov s gallows, A 46 %; sousedé stejně (oba/žádný) B 0,541 vs. zamíchané v řádku 0,526 ± 0,003 (mírné shlukování, trojice GGG 1,32×), A 0,517 vs. 0,519 (nic)
- podle pozice v řádku: B první 50 %, druhé 45 %, uvnitř 55–57 %, poslední 43 % (A obdobně nižší na 2. a posledním místě)
- → žádné střídání (přízvuk/rytmus ne), jen mírná setrvačnost; slepá ulička

## Jsou A a B dva jazyky? (otisk chování slov)
- vzdálenost (průměr přes páry půlek): Voynich A půlka–půlka 2,66 (!), B půlka–půlka 1,29, jazyky medián 0,97
- známé páry: MHG–ENHG (dvě vrstvy) 1,84; kastilština–aragonština 1,30, –navarrština 2,20, –portugalština 2,26; katalánština–okcitánština 2,82; italština–kastilština 2,75; staročeština–polština 2,48; italština–MHG 2,78; latina–italština 3,64; hebrejština–arabština 3,94; latina–arabština 3,89
- **Voynich A–B 2,00** = mezi „dvě vrstvy jazyka“ a „blízcí příbuzní“, ale MENŠÍ než kolísání uvnitř samotného A (2,66; herbář vs. farmacie?) → A a B nejsou prokazatelně dva jazyky; sedí na jeden jazyk / dvě nářečí (souhlasí se soustavou na hranici: liší se jedním pravidlem)

## Sada faktů jako testy (nápad RemoteFox) — `scripts/facts.py`, `tests/test_facts.py`
- 13 faktů o Voynichu B s tolerancemi: bity/znak, pevnost pozic, rozptyl délek, hapaxy, různá slova/všechna, vazba přes mezeru, shoda koncovek, vazba uvnitř řádku, vazba přes konec řádku (jen uvnitř odstavce), poslední znak vs. slovo jako prediktor, Zipfův poměr top 20, entropie slov, pokrytí top 10
- obě půlky Voynichu B 13/13, italština 2/13; pytest 3/3 zelené (`uv run pytest tests`)
- skóre dosavadních hypotéz: Voynich A 8/13; italština bez samohlásek 5; okcitánština bez samohlásek 6; skelet + Y (H19) 5; MHG H19 5; složený H18 6

## H20: generátor podle šablony slova — `scripts/h20.py` — 10/13
- italština (Boccaccio, úseky vět na řádek): jádro = souhlásky slova (prázdné → výplňové gallows k), koncovka z malé sady, předpona podle konce předchozího slova uvnitř řádku (po y → qo, po n → o), značka na začátku řádku, zkratka am na konci
- koncovka podle koncové hlásky 6–7/13; koncovka jen ve 2 hrubých třídách 9/13; + jádro zkrácené na 2–3 souhlásky (první + poslední) 10/13 (bity/znak 1,74–1,95 ✓, Zipfův poměr 0,83–0,90 ✓, vazba uvnitř řádku ✓, přes konec řádku ✓, poslední znak jako prediktor ✓)
- mezi nejčastějšími slovy generátoru vznikají voynichovské tvary: kedy, kain, qokedy, qokain, okain
- neplní najednou: hapaxy (0,3–0,57 vs. 0,66), rozptyl délek (0,9–1,17 vs. 1,54), pokrytí top 10 (0,13–0,19 vs. 0,24 — slabší qo- zvedne pokrytí, ale zabije vazbu uvnitř řádku) → Voynichova jádra jsou krátká, ale HUSTÁ (rozlišují hodně na malém prostoru: ckh, cth, řady e); prosté zkrácení skeletu to nenapodobí
- význam: takový systém STAČÍ na většinu faktů; neprokazuje, že je to ten pravý

## Pokusy o rozluštění jader
### 3. 10. 20:48 · Grafové párování jader se slovy — `core_matching.py` — METODA NEFUNGUJE ani na kalibraci
- kalibrace: jádra z H20 (italština, 1. půlka) vs. slova italštiny (2. půlka): podobnost 0,421 vs. zamíchaná 0,413, správně spárováno 0/50 → ztrátové jádro (víc slov → jedno jádro) rozbije graf slov; párování slovo-na-slovo je u takového zápisu principiálně bez šance
- Voynich jádra vs. 10 jazyků: reálná − zamíchaná −0,012 až +0,008 (nic)

### 3. 10. 20:48 · Záměna znaků jader za souhlásky — `core_cipher.py`
- řešič: horolezec se záměnou 1:1 (znak jádra → souhláska), model = dvojice souhlásek ve skeletech jazyka; mnoho-na-jednu SELHALO (vše → jedna souhláska), opraveno
- kalibrace: H20 italština s přejmenovanými znaky → 100 % znaků vráceno správně, zisk 0,59 bitu/znak nad zamíchanými
- Voynich: zisk B 0,08–0,22, A 0,10–0,31 (italština 0,31 u A; katalánština, MHG, staročeština, kastilština, italština ~0,20–0,22 u B; latina a okcitánština nejníž) — o dost menší než kalibrace a jazyky se neliší
- podíl rozluštěných jader, která jsou platný skelet jazyka: reálná 68–84 %, ZAMÍCHANÁ STEJNĚ (±3 %) → krátké skelety pokrývají skoro všechny kombinace, test nerozlišuje
- „čtení“ vypadá lákavě (italština: l, d, dl, s, lr ≈ la, di, del, se, loro), ale kastilština i latina dají stejně „dobré“ čtení → shoda četností, ne rozluštění
- ZEĎ: pokud Voynich zapisuje slova ztrátově krátkým jádrem (vše tomu nasvědčuje), text sám nemá dost informace na jednoznačné rozluštění — tatáž jádra jdou „přečíst“ v mnoha jazycích; potřebovali bychom delší kontext / záchytné body (popisky s jistou identifikací, dvojjazyčný kus)

## Severoitalské a okcitánské korpusy (agent) + nové určení jazyka
- staženo (MANIFEST_candidates.md): benátština 461k slov (Tristano veneto, Milione VB, Navigatio Brendani, Barbaro 1453 …), lombardština/severní 169k (janovská próza, Bonvesin, Alione — verš, OCR), francouzsko-italština 83k (Prise de Pampelune, Macaire — verš, OCR šum), okcitánština +494k (Las vertutz de las herbas ×4, Thesaur de pauvres, receptáře, Legenda aurea, NZ z Lyonu, Thalamus); italská medicína 81k (Rusio, Moisè — OCR); lombardská próza, OVI, Biblioteca Italiana nedostupné
- entropie slov: benátština 9,57, lombardština 9,51, severní 9,37, francouzsko-italština 9,73, okcitánština 9,68; bez samohlásek 8,36–9,01 (Voynich 8,9–9,1)
- typologie (chování slov): u VŠECH čtyř půlek Voynichu na 1. místě francouzsko-italština (A 2,86 / 2,19, B 2,07 / 2,17) — ALE:
- kontrola žánru: kastilské verše 1,60 a okcitánské verše 1,54 jsou u B1 ještě blíž; próza téhož jazyka daleko (benátská próza 3,5–4,8, okcitánská 4,2–5,4) → francouzsko-italština vyhrála jako VERŠ, ne jako jazyk; hlavní rys: slova se neshlukují podle tématu (Voynich 1,05, verše ~1,0, próza 1,2–1,3)
- řádek = verš? NE: poslední řádek odstavce je ve všech sekcích kratší (0,56–0,71 ostatních), verše mají řádky stejné (Berceo cv 0,09, Flamenca 0,15, benátská legenda 0,12) → rozložení prózy v odstavcích
- → typologie chování slov je silně ovlivněná žánrem; Voynich se chová „neprózovitě“ (jako verš nebo formulový text / seznam, např. recepty), určení jazyka touhle cestou tím padá

## Stejný žánr: Voynich vs. lékařské texty — NESTABILNÍ
- lékařské skupiny (próza): kastilská 557k, latinská 144k, okcitánská 64k, staročeská 190k, ENHG 95k, střední angličtina 128k, arabská 320k, italská 63k (OCR, veterinární); vše + bez samohlásek; 5000 slov na půlku kvůli velikosti sekcí Voynichu (herbář A 7967 slov, recepty B 10 836, lázně B 6240, herbář B 3462)
- recepty B 1. půlka: staročeská medicína bez samohlásek 2,67; 2. půlka: ENHG medicína 1,89 → pořadí se mezi půlkami mění; vzdálenosti ~2× kolísání uvnitř skupiny (1,27)
- → typologie chování slov na malých vzorcích nestačí; cesta k určení jazyka přes chování slov VYČERPÁNA (žánr ji zkresluje, stejný žánr je na Voynichu moc malý)

## Robustnost vůči nejistým mezerám (`,` v ZL3b)
- jisté mezery (.) samotné: B qo po -y 32 % vs. 8 % (×3,95), A ×2,02; vazba poslední→první znak 210 / 101 mbit
- nejisté mezery (,): vazba znaků 559 / 489 mbit (jako uvnitř slova), qo- za nimi skoro nikdy (1–11 %) → souhlasí s Rozanova & Temerev 2026: nejisté mezery = spoje uvnitř slova
- slova dělená JEN na jistých mezerách: B qo po -y ×3,88, poslední znak / slovo jako prediktor 1,49 (dřív 1,38); A ×1,95 / 1,34
- → soustava na hranici stojí na skutečných mezerách, není artefakt nejistých mezer

## qo-/o- jen u jader na gallows: vkládání hlásky na hranici
- 97 % (B) / 90 % (A) výskytů s qo- má jádro viděné i bez qo- → qo- není pevná součást slova
- qo- se lepí jen na jádra začínající gallows k (keedy 59 %, key 57 %, kedy 52 %, kain 50 %); jádra na ch NIKDY (0 %)
- jádra na ch: 99–100 % holé ch… po jakémkoli konci (uvnitř řádku); na začátku řádku 85–90 % ch, 8–14 % och
- jádra na k, podíl k / ok / qok podle konce předchozího slova (B, uvnitř řádku): po -y 12/29/59 %; po -n 3/74/23; po -r 9/70/20; po -s 11/62/27; po -l 42/33/24; po -o 53/16/31; začátek řádku 44/17/39
- A: po -y 37/30/33 (bez preference); po -n 9/57/34; po -r 10/66/24; po -s 5/84/11; po -o 71/12/17; po -l 21/51/28
- → po souhláskovém konci (n, r, s) se před k vkládá o- (jako pomocná samohláska mezi souhlásky); po -o se nevkládá (holé k, bez zdvojení samohlásky); po -y qo- (jen B) → chová se jako fonologické vkládání hlásky v souvislé řeči (epenteze / vyhýbání se hiátu), omezené na jádra na gallows
- podíl předpony podle prvního znaku jádra (B / A): k 83 % / 70 %; e 73 / 63; l 48 / 76; p 48 / 44; ckh 49 / 17; r 33 / —; d 12 / 8; a 6 / 21; s 2 / 4; y 1 / 3; ch 1 / 2
- → dvě třídy: předponu dostávají jádra na k (gallows), l, r, p, e; nikdy jádra na ch, d, s, y, a → hypotéza: ch/d/s/y/a se chovají jako „samohláskové“ začátky (pomocná samohláska není potřeba), k/l/r/p jako souhláskové
- H20 s pravidlem „vkládání hlásky“ (předponu jen jádra na p/t/c/b/g/l/r/q/k, podoba podle tabulky jader na k u B): pokrytí top 10 0,18 ✓, různá slova/všechna 0,20–0,24 ✓, ale vazba přes mezeru 0,10 (potřeba ≥ 0,15) a uvnitř řádku 83 mbit (≥ 150) → 9/13; bez něj 10/13 → ve Voynichu vazbu nedělá jen vkládání, ale i to, jaké DRUHY jader chodí po jakých koncovkách (po -ain hodně jader na ch); ladění generátoru ukončeno (klesající výnos)

## Nepovinné mezery u krátkých kousků + vazba mezi dlouhými slovy
- konec předchozího slova → druh následujícího jádra (bez předpony): B 131 mbit, A 67; po -ain jádra na ch 1,61×, po -r/-s jádra na a 3,4× / 5,5×
- to druhé = krátká „slova bez jádra“ (ain, ar, al, air, am) po s/or/ar/r: or ain 64×, s ain 41×, ar ain 36×, r ain 31×
- tentýž řetězec psaný dohromady i zvlášť (B): sain 142 vs. s ain 41; rain 81 vs. r ain 31; olain 45 vs. ol ain 13; orain 37 vs. or ain 64; sar 51 vs. s ar 9 → u krátkých kousků je mezera NEPOVINNÁ, i „jistá“ (souhlasí s Rozanova & Temerev)
- vazba poslední → první znak podle délky slov (bity): B všechna 0,247 / obě ≥ 4 glyfy 0,160 / ≥ 5 0,121; A 0,138 / 0,071 / 0,068; qo po -y B ×4,28 / ×3,06 / ×2,44
- kalibrace, slova ≥ 5 písmen: italština 0,025, latina 0,013, MHG 0,044, okcitánština 0,054 (bez samohlásek podobně, 0,006–0,059)
- → asi polovina vazby přes mezeru = kolísání mezer mezi krátkými kousky; zbytek je skutečný a 2–5× silnější než v jazycích

## Popisky: výchozí tvar jader na k
- jednoslovné popisky s jádrem na k (348): k 6 %, ok 92 %, qok 2 %; podle sekcí: zodiak 99 % ok (n = 136), farmacie 88 %, lázně 92 %, kosmologie 95 %, astro 91 %
- v textu se podoba mění podle konce předchozího slova (po -y qok 59 %, po -n/-r ok 70–74 %, po -o k 53 %); začátek řádku k 44 / ok 17 / qok 39 % → začátek řádku ≠ osamocené slovo
- → osamocené slovo má stálý výchozí tvar ok-, v souvislém textu se mění = chování hláskového spojování (izolovaný tvar + kontextové varianty); alternativa: o- jako značka jména / člen v popiscích — zatím nerozlišeno
- ROZHODNUTÍ (popisky vs. text, podíl o- podle prvního znaku jádra): popisky k 93 %, p 97 %, ckh 100 %, e 86 %, l 79 %, r 69 % | ch 9 %, d 13 %, s 20 %, a 17 %, y 3 %; text (ne začátek řádku) k 40 % (+ qo 42 %), l 40, r 32, p 46 | ch 0, d 7, s 3, a 3, y 0
- → o- dostává v popiscích stejná třída jader jako v textu → HLÁSKOVÉ pravidlo, ne obecná značka jména (slabá složka „jméno“ možná: ch/d/s v popiscích 9–20 % vs. text 0–7 %)
- soudržný popis (hypotéza): o = pomocná samohláska před jádry třídy k/l/r/p/e; přítomná samostatně a po souhlásce (n, r, s), vypadá po -o, po -y se mění na qo; ch/d/s/a/y na začátku se chovají jako „samohláskové“ začátky

## Obdoba ve staré toskánštině: psaná prostesi (i- před s + souhláska)
- dobové toskánské texty + Boccaccio (1,28M slov): 251 kmenů s+C viděných s i- i bez, 749 tokenů s i- (istato, iscienzia, istoria, ispazio, ispesso …)
- podíl tvaru s i- podle posledního písmene předchozího slova: po samohlásce 5,4 % (n = 9180), po -n 50 %, po -r 51 %, po -d 91 %, po -l 9 %, jiné souhlásky 6 %
- Voynich B, jádra na k, podíl ok-: po -n 74 %, po -r 70 %, po -s 62 %, po -o 16 % (holé k 53 %), po -l 33 %
- benátština: prostesi skoro nepíše (4 kmeny, 6 tokenů / 460k); janovština zkreslená zájmenem ista
- → SHODA TYPU PRAVIDLA: pomocná samohláska po souhláskovém konci, po samohlásce vypadá, jen před určitou třídou začátků — psaná obdoba v toskánštině 14. stol.
- výhrady: Voynich u mnohem větší třídy (k/l/r/p/e, ~40 % výskytů vs. italské s+C), Voynich má navíc qo- po -y (italština nemá), třída k/l/r/p ≠ nutně s+C → paralela, ne určení jazyka
- KONTROLA OSTATNÍCH JAZYKŮ (i-/e- + s + souhláska, podíl tvaru se samohláskou po souhlásce / po samohlásce): italština 54,6 % / 9,7 % (5,6×); okcitánština 90,8 / 77,9 (1,2×); aragonština 73,3 / 71,8; katalánština 29,7 / 28,1; portugalština 94,0 / 91,8; kastilština 96,5 / 97,3; latina 92,7 / 85,2; francouzština málo dat
- → kontextově podmíněnou pomocnou samohlásku PÍŠE z testovaných jazyků jen ITALŠTINA (v iberských jazycích je e- trvalou součástí slova); Voynich o- před jádry na k: po souhlásce 62–74 %, po -o 16 % (~4×) = italský typ
- stále paralela typu pravidla (jiná třída začátků, qo- po -y bez obdoby), ale první typologický rys, který mezi románskými jazyky ukazuje konkrétně na italštinu
- KDO SPOUŠTÍ: italské i- z třetiny 4 funkční slova (per 11 %, in 9 %, con 6 %, non 5 %; top 5 = 34 %) → lexikálně soustředěné; Voynich ok-/qok- po libovolném slově se správnou koncovkou (top 5 předchůdců jen 13–25 %: ain, okain, qokain, chedy, dain …) → obecné hláskové pravidlo
- → italská obdoba sedí v PODMÍNKÁCH (souhláska před, třída začátku, vypadnutí po samohlásce), ne v rozsahu: Voynich zapisuje spojování obecně, jako fonetický zápis souvislé řeči; italský pravopis jen po několika předložkách
- SPEKULACE (neověřeno, zapsáno jen jako směr): toskánština má na hranici slov dvě pravidla — prostesi (samohláska po souhlásce) a raddoppiamento sintattico (zdvojení souhlásky po přízvučné samohlásce a po určitých jednoslabičných slovech). Tři podoby jader na k by mohly odpovídat třem kontextům: ok = pomocná samohláska po souhlásce (-n, -r, -s), holé k = po nepřízvučné samohlásce (-o), qok = zdvojení po „spouštěči“ (-y). Test by potřeboval korpus s psaným raddoppiamento a mapu, které koncovky Voynichu odpovídají přízvučným samohláskám.

## Rešerše záchytných bodů a literatury — `anchors.md` (agent, ověřeno [V] / druhotné [S] / neověřené [?])
- PRIORITA (co už je publikované): y → qo Currier 1976; Smith & Ponzi 2019 (Cryptologia) — počítají uvnitř řádků, rozdíl A/B v buňce n → o, navrhují velšskou mutaci; Rozanova & Temerev 2026 — vazba přes mezeru 0,197 bitu, přes konec řádku ~0, nejisté mezery = uvnitř slova; Parisel 2026 — dopředný směr; řádek jako jednotka: Currier, Vogt 2012, Bowern & Lindemann (včetně -m/-g na konci a s- na začátku řádku jako pravopisných variant)
- CO JE U NÁS PODLE VŠEHO NOVÉ (agent: „nenašel jsem“, ne důkaz absence): tabulka uvnitř téhož jádra s očekávanými hodnotami; kalibrace směru (řečtina, Anonimo Romano); test popisků (výchozí tvar ok-, třída jader); italská obdoba (kontextová prostesi jen v italštině); tvrzení, že A/B se liší jen v řádku po -n; odpověď na otevřenou otázku z voynich.ninja (thread 6034, 21. 8. 2026): mění se začátek plánovaného slova
- žádný generátor (Naibbe, Timm-Schinner) vazbu přes mezeru nevyrobí (0,006–0,009 vs. 0,197), Parisel vyloučil i slotový generátor a Cardanovu mřížku
- OPRAVA: názvy měsíců na zodiaku (mars, aberil, may, jong, iollet, augst, septembre …) čte Zandbergen (voynich.nu) jako severní francouzštinu (langue d'oïl, Sauvaget 2012), okcitánština je menšinový názor; pozdější ruka, o jazyce textu nic neříká
- f116v: německo-pseudolatinská směs (gotické písmo 1. pol. 15. st.); „rot“ u barev → německý iluminátor
- zodiak: 30 popisků na znamení ≈ 30 stupňů (Zandbergen „almost certainly“); náš dřívější test ukázal, že to nejsou čísla psaná stejně → spíš jména (hvězd/stupňů)
- rostliny: jen slabé identifikace bez popisků (f9v viola, f6v ricinus, f21r Polygonum, f27r Asarum, f35v břečťan+dub) → jako zvuková kotva nepoužitelné

## Tabulka jader na k jen na jistých mezerách
- B: po -y k/ok/qok 10/30/60 %; po -n 3/74/22; po -r 9/71/21; po -s 8/64/28; po -l 31/40/29; po -o 36/23/41 (n = 66, dřív holé k 53 %)
- A: po -o holé k 56 %; po -s ok 86 %; po -r ok 67 %
- → vzor drží; „blokování po -o“ je u B slabší, než vypadalo (malý vzorek), u A drží

## Zodiak: jsou popisky řada čísel (stupně 1–30)?
- 12 kruhů, 294 popisků (Lz), pořadí podle číslování lokusů kolem kruhu
- sousední popisky: editační vzdálenost 0,621 vs. zamíchané 0,638 ± 0,009 (p = 0,034); společný začátek 1,23 vs. 1,21 glyfu (p = 0,39)
- → jen nepatrná podobnost sousedů (umí ji i setrvačnost ruky); posloupnost čísel se sdílenou stavbou (ventuno, ventidue …) nepotvrzena, nevyloučena; NEROZHODNUTO

## Profil koncových hlásek: chybí -s a -t
- podíl slov končících samohláskou / podíl n,l,r,s,m mezi souhláskovými konci / nejčastější koncovky:
  - Voynich B (y, o jako samohlásky) 48 % / 95 % / y 45, n 17, l 14, r 14, m 2, s 2, o 2; Voynich A 38 % / 94 % / y 32, l 18, r 17, n 16, o 5, s 5
  - italština 83 % / 80 % (souhláskové konce jen n 5, l 5, r 3); benátština 77 / 85; lombardština 68 / 70; severní 78 / 78
  - kastilština 55 / 92 (s 19 %!); okcitánština 47 / 71 (s 16, t 8); katalánština 53 / 77 (s 16, t 8); francouzština 43 / 56 (t 19, s 14); latina 34 / 65 (s 18, t 17, m 15)
  - germánské: MHG 27 / 57 (n 23, t 14), ENHG 20 / 55 (t 15); stará čeština 59 / 29
- Voynich: skoro žádné -s (2–5 %) a žádné -t → nesedí jazyky s množným číslem na -s (iberské, okcitánština, katalánština, francouzština, latina) ani germánské (-t); souhláskové konce jen n/l/r jako v ITALOROMÁNŠTINĚ (množné číslo změnou samohlásky)
- háček: toskánský pravopis končí souhláskou jen 17 % slov, Voynich 50–60 % → sedělo by na severoitalská nářečí s odhazováním koncových samohlásek po n/l/r (can, mal, mar, bon); naše benátské/lombardské texty píšou spisovněji
- výhrada: platí, jen pokud koncové glyfy odrážejí koncové hlásky (test shody koncovek to zpochybnil)
- shoda koncovek sousedů (d = 1) / předchozí slovo → konec / → začátek: italština 1,39 / 4,4 % / 2,3 %; benátština 1,46 / 4,9 / 3,5; lombardština 1,33 / 4,4 / 3,9; severní 1,48 / 4,9 / 3,2; francouzsko-italština 1,03 / 2,5 / 2,7; okcitánština 1,44; kastilština 1,55; francouzština 1,18; Voynich B 1,04 / 0,6 % / 4,8 %
- → severoitalské texty v našem (spisovném) zápisu mají shodu silnou jako toskánština; Voynichu se v tom podobá jen francouzsko-italština (verš, OCR, francouzské němé -e) → severoitalská stopa nezesílila; rozhodne text s psaným odhazováním samohlásek (agent)

## Sada faktů rozšířena na 16
- přidáno: jádra na k — qok po -y (0,45–1), ok po -n (0,55–1); jádra na ch s předponou (0–0,03); Voynich B obě půlky 16/16 (qok po -y 0,60 / 0,57; ok po -n 0,79 / 0,71; ch s předponou 0,010 / 0,011), italština 2/16; pytest 3/3

## Co přesně spouští qok / ok / holé k (podle posledních 3 glyfů předchozího slova)
- B, podíl qok: -edy 66 % (n = 1862), -eckhy 65, -chey 59, -ody 58, -eey 55, -chckhy 55, -eky 53, -chdy 50, -key 47 → všechna koncová y podobně → spouští hláska y, ne druh slova
- B, podíl ok: -ain 74 %, -kar 75, -air 73, -dar 68, -kal 55 → souhláskový konec
- B, holé k: -ol 64 %, -chol 53 %, -eol mix (k 34 / qok 44) → -ol se chová jako samohláskový konec, -al jako souhláskový (spekulace: vokalizované l po o, jako fr. al → au)
- A: po -chy holé k 75 %, po -chey 52 %, po -eey 40 % → v A se koncové y chová spíš samohláskově (holé k), qok jen po -ody 49 %; po -ain ok 56 % → rozdíl A/B je i v řádku -y, ne jen -n

## Hypotéza: q = souhláska rušící hiát (s protidůkazem)
- výklad: o = pomocná samohláska před jádry třídy k; po samohláskovém -y by vznikl hiát y+o → vloží se q (y qo…); po souhlásce (-n/-r/-s) jen o-; po -o se pomocné o nevkládá (holé k)
- předpověď 1: osamocené slovo (popisek, nic před ním) → qo- vzácné: 2 % ✓
- předpověď 2: začátek řádku jako pauza → qo- vzácné: B 39 % ✗ (A 36 %) → buď začátek řádku není pauza (ale vazba přes konec řádku je ~0), nebo q znamená něco jiného
- u B po -o (jen jisté mezery, n = 66) qok 41 % — také proti (malý vzorek)
- stav: hypotéza zapsána, NEPOTVRZENA

## qo- na začátku řádku
- jádra na k na začátku řádku (ne první řádek odstavce), podle konce předchozího řádku (B): po -y qok 54 %, po -r 61 %, po -l 56 %, po -n 47 %, po -m 32 % → qok ~50 % BEZ ohledu na konec předchozího řádku (uvnitř řádku po -r jen 21 %)
- první řádek odstavce: holé k 84 % (B) / 88 % (A) = zdobná iniciála
- prozodická hypotéza (-y uzavírá úsek, qo- otevírá; začátek řádku = začátek úseku): složení jader po -y vs. začátek řádku JSD 0,346, po -n/-r/-s 0,290 → po -y se začátkům řádku podobá MÉNĚ → NEPOTVRZENO
- stav: qo- po -y a qo- na začátku řádku zatím nevysvětlí ani hiát, ani prozodie

## Nástroj `scripts/candidate_check.py` — všechny rozlišující rysy pro libovolné skupiny
- sloupce: podíl samohláskových konců, -s, -t, n/l/r mezi souhláskovými konci, shoda koncovek, pomocná samohláska po souhlásce / po samohlásce, entropie slov, top 10, Zipfův poměr
- dnešní stav: Voynich B 0,48 / 0,02 / 0,00 / 0,86 / 1,04 / 0,68 / 0,19 / 8,91 / 0,23 / 0,92; italština 0,83 / 0,00 / 0,01 / 0,76 / 1,40 / 0,57 / 0,15 / 10,04 / 0,19 / 0,46; iberské a okcitánština -s 0,16–0,19; francouzština -t 0,19
- běží: agent „apokopa“ (severoitalská nářečí s psaným odhazováním + sardinština, korsičtina) a agent „rešerše nářečí“ (která nářečí mají pomocnou samohlásku podle souseda, vkládání souhlásky do hiátu, množné číslo bez -s, odhazování po n/l/r, vokalizaci l, zdvojení/mutace)

## H-fonet: Suchotin vs. soustava na hranici
- Suchotinův algoritmus (samohlásky ze střídání znaků): kalibrace italština/latina/okcitánština → a e i o u ✓
- Voynich B samohlásky: o e a y n (+ vzácné c h u z); souhlásky: k ch d l i r q s p ckh m; A: o a y n e
- shoda s hranicí: y, o, a samohlásky ✓; k, l, r, p souhlásky ✓
- neshoda: ch, d, s (bez pomocné samohlásky) jsou podle Suchotina souhlásky; e (s pomocnou samohláskou) je samohláska; n samohláska jen kvůli střídání v ain
- → „ch/d/s = samohláskové začátky“ padá; pomocná samohláska se vkládá jen před určité souhlásky (jako italská jen před s + souhláska)
- slabičná stavba (Suchotinovy třídy): střídání V/C, podíl dvojic CC, podíl slov končících V, nejčastější vzory
  - Voynich B 0,80 / 0,09 / 0,65 / CVCV, CVC, CVCVCV, VC; A 0,80 / 0,09 / 0,54 / CVC, CVCV, CV
  - italština 0,78 / 0,16 / 0,83; benátština 0,80 / 0,11 / 0,77; okcitánština 0,78 / 0,15; kastilština 0,79 / 0,13; latina 0,81 / 0,12; MHG 0,77 / 0,13; staročeština 0,80 / 0,13; francouzština 0,71 / 0,17
  - → Voynich má NEJMÉNĚ souhláskových shluků ze všech (0,09); nejblíž benátština (0,11) — severoitalská nářečí ztratila zdvojené souhlásky, toskánština je má (0,16)
- ZDVOJENÉ SOUHLÁSKY: podíl slov se stejným souhláskovým znakem dvakrát za sebou: Voynich B 0,3 %, A 0,3 % (ll 23, chch 16, dd 12); italština 12,6 %, severní 8,1 %, francouzština 8,1 %, latina 6,9 %, katalánština 6,8 %, lombardština 6,0 %, benátština 5,7 %, kastilština 5,7 %, MHG 5,4 %, okcitánština 4,0 % → Voynich souhlásky skoro NIKDY nezdvojuje (samohlásky e, i ano)
- výklady: (1) jazyk bez zdvojených souhlásek ve výslovnosti + fonetický zápis (severoitalská nářečí je ztratila; toskánština, latina mají), (2) zdvojení se značí jinak, (3) písmo opakování souhlásek nepoužívá

## Simulace severoitalského zápisu — kdy zmizí shoda koncovek
- odhození koncového -e/-o po n/l/r + zrušení zdvojených souhlásek (italština, benátština): n/l/r mezi souhláskovými konci 0,86–0,89 ✓ (Voynich 0,86), podíl samohláskových konců 0,63–0,72 (Voynich 0,48), ALE shoda koncovek zůstane 1,26–1,51 ✗ (zbylé -a/-i se shodují)
- + všechny koncové samohlásky jedním znakem: shoda italština 0,98, italština + severní změny 1,02, benátština 1,00–1,02 (Voynich B 1,04) ✓; kastilština 1,21, okcitánština 1,23 (shodu nese -s), MHG 1,10
- → Voynichovu shodu ~1 dá jen jazyk, kde shodu nesou samohlásky (italorománština), zapsaný písmem, které koncové samohlásky nerozlišuje; jazyky se sigmatickým plurálem ji nedají ani tak
- (sloupce „samohláskové konce“ a n/l/r v této simulaci neplatné: nový znak Y se počítá jako souhláska)

## Rešerše nářečí (agent) — `dialect_survey.md`
- F1 pomocná samohláska podle souseda, F2 souhláska do hiátu, F3 plurál bez -s, F4 apokopa po n/l/r, F5 vokalizace l, F6 zdvojování/mutace podle souseda; 17 variet, ověřeno jen Repetti 2012, Cossu 2019, Angelini 2020, zbytek [U]
- ŽÁDNÁ varieta nemá F1+F3+F4+F6; rysy se dělí podél hranice La Spezia–Rimini: sandhi (F1, F6) toskánština/střed/jih/Korsika/Sardinie; konce bez -s + apokopa (F3, F4) galoitalská nářečí (lombardština, emilština, piemontština, ligurština, benátština), ta nemají prostezi podle souseda ani zdvojování
- top 3: toskánština (F1, F3, F6 ano; F4 jen troncamento); emilsko-romaňolské pomezí (F3, F4 ano; F6 částečně; F1 neověřeno); kampidánská sardinština (F1, F6 ano, samohláska jen po souhlásce jako kopie předchozí: /is skolas/ > [izi skolaza]; ale drží -s)
- fonetické/soukromé písmo pro italské nářečí 1350–1500 nenalezeno (Alberti De cifris, Simonetta = kryptografie; Trissino až 1524)
- → H-sever vysvětlí jen F3/F4; F1/F6 ukazují na Toskánsko; kombinace = pomezí Toskánska a Emílie–Romagny, nebo písmo zapisující sandhi obecněji než řeč

## Přímý pokus o rozluštění podle H-sever — `word_solver.py` — NASYCENÍ
- slovo = jádro (bez samohláskových znaků, klíč 1:1 na souhlásky) + třída koncovky (y/o → samohláska, n/l/r/s); slovníky 8 jazyků po severoitalských změnách; klíč na sudých odstavcích, hodnocení na lichých
- podíl tokenů, které se rozluští na existující slovo: reálná 86–93 %, zamíchaná 86–93 % (rozdíl −0,3 až +2,3 %; A staročeština +7,6 % — degenerace slovníku, ne signál); klíče zdegenerují (většina znaků → jedna souhláska: s|V, d|V)
- → redukce (koncovka jen jako třída, jádro bez samohlásek) nechá tak málo informace, že „platné slovo“ je skoro cokoli
- dilema: pokud koncovka nese jen třídu → jádra moc krátká na čtení; pokud nese víc (samohlásky) → nejde o prostou záměnu písmen (vyloučeno pevnými pozicemi znaků) → přímé rozluštění zablokované v obou variantách; zbývá: obrázky (abeceda), záchytné body, nebo nový model šablony, kde koncovka nese část kmene

## H-samohláska: koncovka = přízvučná samohláska kmene — generátor 13/15
- rozklad entropie slova (B): předpona 1,41 + jádro|předpona 5,26 + koncovka|jádro 2,24 bitu (A 1,10 + 6,11 + 1,89) → koncovka nese ~¼ informace slova, ne jen třídu; se sousedy se neshoduje → nemůže to být italská koncová samohláska
- hypotéza: jádro = souhlásky slova, koncovka = přízvučná samohláska kmene (se sousedy se neshoduje, nese ~1–2 bity)
- samotné slovo (bez pravidel na hranici, Boccaccio): 9/16 — shoda koncovek 0,96 ✓, entropie 9,10 ✓, pestrost 0,23 ✓, hapaxy, rozptyl délek, Zipf 0,82 ✓ (žádný předchozí model to nedal)
- + hláskové spojování a řádky (h20.py, ending_mode="stressed"): Boccaccio 8–9/15; ŽÁNR: Cenniniho recepty 11/15 (pestrost 0,23, entropie 9,45, top 10 0,18 ✓)
- + sloučení znělých/neznělých souhlásek (p/b, t/d, c/g, f/v, s/z): 12/15 (bity/znak 2,20)
- + předpona podle souseda u všech jader na souhlásku: 13/15 (chybí jen entropie slov 9,76 a pokrytí top 10 0,15 — předpony štěpí slovník)
- (fakt „jádra na ch bez předpony“ generátor splnit nemůže — znak ch nevytváří; vynecháno)
- VÝHRADA: model má ~8 nastavení laděných proti týmž faktům → fakta přestávají být nezávislým testem; výsledek = takový systém STAČÍ (italské recepty + souhláskové jádro + přízvučná samohláska jako koncovka + sandhi + řádky), ne důkaz
- KONTROLA NA NELADĚNÝCH RYSECH (Cennini, 13/15 varianta): souhláskové shluky (Suchotin) generátor 0,14 vs. Voynich B 0,09; skoro-dvojčata 0,96× vs. 1,13×; slovosled (podíl „dopředu“) 0,62 vs. 0,48 → VŠECHNY TŘI SELHALY
- → 13/15 = přeučení na fakta; generátor zdědil italský slovosled (0,62), který Voynich B nemá (A 0,56–0,58 je na hranici); souhláskové jádro bez samohlásek dává víc shluků než Voynich → H-samohláska s italštinou NEPOTVRZENA

## Slovosled — robustnost (podíl informace „dopředu“ u nejčastějších slov, předpony odříznuty, jen uvnitř řádku)
- top 10 / 20 / 50: Voynich B 0,46 / 0,48 / 0,48; Voynich A 0,60 / 0,55 / 0,49
- italština 0,63 / 0,61 / 0,52; okcitánština 0,57 / 0,57; kastilština 0,59 / 0,59; francouzština 0,52 / 0,55; stará čeština 0,59 / 0,56; střední angličtina 0,59 / 0,54; latina 0,56 / 0,50 / 0,46; MHG 0,49 / 0,49 / 0,52; ENHG 0,52 / 0,49 / 0,50; hebrejština 0,54 / 0,49 / 0,48
- stabilita: B poloviny 0,46 / 0,48, třetiny 0,44 / 0,48 / 0,45 (stabilní); A poloviny 0,55 / 0,54, třetiny 0,59 / 0,45 / 0,48 (kolísá)
- → B má slovosled nerománský (všechny románské ≥ 0,54 u top 20; B ≤ 0,48), blízko germánským jazykům, latině, hebrejštině; A na hranici; rozdíl A–B neprokazatelný kvůli kolísání A
- → NEJVÁŽNĚJŠÍ protidůkaz proti italské hypotéze pro B (výhrada: nejčastější „slova“ B jsou obměny šablony jádra k, ne nutně funkční slova)
- NA JÁDRECH (bez předpony a koncovky; jazyky: slovo bez posledního písmene) top 10 / 20: Voynich B 0,48 / 0,51, A 0,54 / 0,52; italština 0,60 / 0,57, kastilština 0,60 / 0,58, okcitánština 0,55 / 0,54, latina 0,58 / 0,53, MHG 0,59 / 0,58, hebrejština 0,54 / 0,55 → na jádrech jazyky nerozlišuje, Voynich pod všemi
- → Voynichův nízký podíl „dopředu“ nejspíš nafukuje zpětná složka z hraničních jevů (konec předchozího slova předpovídá druh jádra; kolísání mezer u krátkých kousků), ne slovosled
- OPRAVA: „nejvážnější protidůkaz proti italské hypotéze pro B“ STAŽEN — slovosled se tímhle měřítkem u Voynichu změřit nedá (maskují ho hraniční jevy); generátor H-samohláska ale stejně selhal na shlucích a skoro-dvojčatech

## Počet e v koncovce: vázaný na slovo (na rozdíl od k/t)
- tip varianty z jádra slova (učeno na sudých stránkách B, zkoušeno na lichých), podíl zbývajících chyb, které jádro odstraní: e vs. ee před -dy/-y +23 % (n = 2976); k vs. t +1 % (n = 5096); ch vs. sh na začátku +1 % (n = 2456)
- → k/t a ch/sh = volné varianty (potvrzeno); počet e je zčásti LEXIKÁLNÍ (nese informaci jako hláska — kandidát na samohlásku nebo délku), ne zvyk ruky
- další dvojice (jádro předpoví variantu, podíl odstraněných chyb), B / A: ain vs. aiin −3 % / −7 % (VOLNÉ — zvyk písaře); al vs. ol +37 % / −5 %; ey vs. eey +35 % / +8 %; edy vs. dy +19 % / −15 % (A 96 % edy, málo dat); ar vs. or +10 % / +7 %
- → koncovka B má stavbu SAMOHLÁSKA + KONEC: a/o před l/r/n, e/ee před y; samohláska je zčásti vázaná na slovo (nese informaci), počet čárek i ne; v A slabé (převaha jedné varianty, malé vzorky)
- → podporuje model „koncovka = samohláska kmene + třída konce“ (H-samohláska), aspoň pro B
- samohláska v koncovce (a, o, e, ee, ∅ + konec n/l/r/dy/y/m): B a 35 %, e 19, ∅ 19, o 15, ee 12; A o 36, a 29, ∅ 25, e 6, ee 4
- přízvučná samohláska (≈ předposlední): italština e 34, a 22, o 18, i 18, u 8; benátština e 37, a 21, i 18, o 17, u 7; okcitánština e 34, a 23, o 18, i 14, u 11; kastilština e 35, a 21, o 17, u 14, i 12; latina i 30, e 27, u 17, a 15, o 11
- → B má 5 tříd s tvarem jako románské přízvučné samohlásky (jedna ~35 %, zbytek rozprostřený), přiřazení nerozhodnutelné; latina jiný tvar; A výrazně jiné (téměř bez e) — další velký rozdíl A/B

## A vs. B: stejný slovník, posun o → e
- 49 jader s ≥ 15 výskyty v A i B; Spearman podílu samohlásky v koncovce přes jádra (A vs. B): a↔a 0,84, e↔e 0,88, ∅↔∅ 0,92, o↔o 0,55; mimo diagonálu záporné (A:e vs. B:a −0,56 …)
- → jádra si drží relativní preference koncovek → stejný slovník
- ale celkový posun u části jader: sh/ch — A o 226 / ∅ 65 / e 61 vs. B e 630 / ee 182 / o 111 (chol/shol v A ↔ chedy/shedy v B); cth — A o 123 vs. B e 34
- → A a B = jeden slovník ve dvou nářečích/pravopisech, s posunem části o-koncovek na e-koncovky (+ jiné pravidlo po -n, jiné chování -y na hranici)

## Nářečí s psanou apokopou (agent, MANIFEST_apocope.md) — předpověď P1 SELHALA
- psaná apokopa jen: starolombardský verš 13. st. (Barsegapè, bergamský Dekalog), janovské rýmy, furlanština, rétorománština (16. st., OCR), piemontské Sermoni (12. st.), sardinská Carta de Logu (tisk 18./19. st.); renesanční lombardské a boloňské kroniky píšou koncové samohlásky
- samohláskové konce / -s / -t / n,l,r mezi souhláskovými / shoda: Voynich B 0,48 / 0,02 / 0,00 / 0,86 / 1,04; janovština 0,74 / 0,00 / 0,00 / 0,87 / 1,25; starolombardština 0,78 / 0,00 / 0,02 / 0,73 / 1,40; furlanština 0,51 / 0,07 / 0,08 / 0,48 / 1,31; piemontština 0,48 / 0,10 / 0,11 / 0,44 / 1,35; rétorománština 0,33 / 0,15 / 0,08 / 0,36 / 1,37; sardinština 0,62 / 0,15 / 0,11 / 0,24 / 1,55
- → ŽÁDNÝ skutečný text nemá kombinaci „~50 % souhláskových konců, skoro jen n/l/r, bez -s/-t“; janovština má správnou sadu konců, ale jen 26 % souhláskových; furlanština/piemontština správný podíl, ale s -s/-t → P1 NEPLATÍ; Voynichovy konce -n/-l/-r nejspíš nejsou (jen) skutečné souhláskové konce slov (šablona? -ain jako nosová samohláska?)
- vedlejší: sardinská Carta de Logu — pomocná samohláska po souhlásce 1,00 / po samohlásce 0,14 (malý vzorek) → kontextová prostesi i v sardinštině

## Závěrečná formule receptů („probatum est“)? — NE
- 5 nejčastějších posledních slov odstavce pokryje: recepty (S, 292 odst.) 13 % vs. všechna slova 12 %; herbář (247) 18 % vs. 13 % (dain 24 — v herbáři časté i jinde); lázně (94) 21 % vs. 21 %
- poslední dvojice slov skoro všechny unikátní (max chol dain 4×)
- → žádná opakovaná závěrečná formule; kribr z konce receptů nevzniká

## Formule v herbáři (vlastnosti rostliny „calida et sicca in secundo gradu“) — CHYBÍ
- trojice slov na nejvíce různých stránkách: kastilský Macer herbolario (pseudo-stránky po 150 slovech) que sy es 37/107, et sy es 34/107, de las virtudes 33/107, el çumo della 26/107 (zamíchaná slova v rámci stránky 2,8) → formulovitý jazyk ✓
- Voynich herbář A (95 stran): nejčastější trojice 4/95 (zamíchané 1,8); dvojice chol dain 34/95 vs. zamíchané 15,9 (jen ~2×); herbář B (32): trojice 3/32, dvojice s ain / or ain 12/32 (krátké kousky s nepovinnou mezerou)
- na úrovni jader: jen řetězy nejčastějších jader (ch, k, ∅) = jako zamíchané → formule nejsou ani pod obměnami koncovek
- → Voynich postrádá formule, které dobové texty jeho žánru mají (3. případ: začátky receptů, konce receptů, vlastnosti rostlin) → buď nejde o obvyklý herbář/receptář, nebo zápis vyjadřuje stejná slova pokaždé jinak (homofonie/obměny), nebo text bez obsahu (bod pro Timm & Schinner)

## Smysl vs. opisování: opakování dvojic slov podle vzdálenosti
- podíl opakování dvojice do 200 slov a celkový podíl opakovaných dvojic, vůči témuž textu celkově zamíchanému:
  - jazyky: lokální ×4,5–10,9 (italština 6,3, latina 5,0, kastilština 5,8, MHG 10,9), opakované ×1,7–2,9
  - opisovací generátor (z posledních 100 / 400 slov): lokální ×11,4 / ×16,4, opakované ×2,9 / ×2,2 (z posledních 20: extrémní)
  - Voynich B: lokální ×2,9–3,0, opakované ×1,22–1,24; A: ×2,0, ×1,26–1,37
  - po odříznutí qo-/o-/q-: B ×2,35 / ×1,13 (klesne — předpony dvojice neštěpí); jen jádra ×1,1 / ×1,0
- → Voynich je MÉNĚ lokálně shlukovaný než jazyky a o hodně méně než opisovací generátory → lokální samo-citace (Timm & Schinner) ho nevysvětlí; zároveň má méně ustálených spojení slov než přirozené jazyky (sedí s chybějícími formulemi)
- italský lidový herbář (Crescenzi, kniha VI, ~1350; agent italianmed, MANIFEST_italianmed.md, 197k slov): trojice del mese di 23/130, e vi si 17, ed ha virtù 17, caldo e secco 16, e secca nel 16 (zamíchané 4,1) → formule vlastností ✓; italská lékařská a receptová próza: opakování dvojic lokální ×3,73, opakované ×2,28 (Voynich B ×3,0 / ×1,22)
- → chybějící formule a slabé opakování dvojic ve Voynichu potvrzeny i proti italskému herbáři stejného žánru
- OPRAVA (jednotlivé texty stejného žánru místo vzorků složených z více děl): lokální ×1,5–3,7 (Alphita 2,55, Egerton 2,16, Platearius 3,65, Trotula 1,82, Macer 2,80, Crescenzi 2,21, Libro dei colori 3,14, Libro di cucina 1,52, staročeský herbář 1,49); opakované dvojice ×1,75–2,76
- Voynich lokální ×1,9–3,2 = JAKO JEDNOTLIVÝ TEXT (dřívější „jazyky 4,5–11×“ = artefakt vzorku z více děl); opisovací generátor ×11–16 pořád úplně jinde → argument proti lokálnímu opisování platí
- Voynich opakované dvojice ×1,24–1,25 = NEJMÉNĚ ze všech (i méně než slovníček Alphita 1,75) → platí; sedí s chybějícími formulemi
- sloučení obměn (bez předpony, e+ → e, o → a): Voynich B opakované dvojice ×1,24 → ×1,09, A ×1,28 → ×1,17; italské texty při sloučení koncové samohlásky ×1,86–1,96 → ×1,61–1,64 → hypotéza „totéž slovo zapsané pokaždé jinak“ NEPOTVRZENA; slabé opakování dvojic je vlastnost Voynichu, ne obměn zápisu
- sada faktů: přidáno 17. fakum „opakované dvojice vs. zamíchané“ 1,0–1,6 (B 1,26 / 1,46; italština 2,11); pytest 3/3

## Přeházená slova uvnitř řádku? — NE
- vazba mezi slovy (bez předpon) uvnitř řádku ve vzdálenosti d = 1 / 2 / 3 / 4 (mbit): Voynich B 146 / 45 / 33 / 33 (d2/d1 0,31); A 105 / 38 / 27 / 17 (0,37); italština 245 / 66 / 26 / 23 (0,27); latina 88 / 18 / 16 / 12 (0,21); MHG 169 / 55 / 33 / 27 (0,32); tytéž jazyky přeházené uvnitř řádku: plochá křivka, d2/d1 0,75–1,02
- → Voynich má vrchol u sousedů jako přirozený text → pořadí slov zachované; slabší vazba sousedů (146 vs. italština 245) má jinou příčinu (slabá, ale ne přeházená)

## Abeceda z obrázků — milník 2 (agent) — `glyph_results.md` sekce „Milník 2“
- nový řádkový HMM (slova i glyfy najednou, stav „smetí“), blokové stopování odstavců, brány jen podle velikostí (clean/strict/loose); syntetická chyba řezu 13,4 % → 1,0–2,1 % s branami
- výřezy (strict): písař 1 1061, 2 4172, 3 5584, 4 73 (kruhy a paprsky — nezvládnuto), 5 524
- kalibrace na skutečném gotickém rukopisu (Leipzig UB Ms 758, 14. st., CREMMA): 5-NN 0,80–0,87, párování 1:1 0,41–0,51; Voynich písař 3 5-NN 0,80–0,85, 1:1 0,41–0,44 → stejná úroveň
- a/o 0,93–0,96 (pokles v M1 = artefakt řezání, potvrzeno); c/s (ch/sh) 0,71–0,78 a k/t 0,78 = nejhůř oddělitelné u všech rukou, ale ne totožné → dva tvary jednoho písmene (chování stejné); n/r 0,92–0,96, d/l 0,91–0,95, r/s 0,92–0,94
- i/ii/iii: počet svislých tahů v inkoustu = počet i v přepisu u 99–100 % (i) a 93–100 % (ii) po branách (bez bran 89 / 64 %) → čárky jsou skutečné oddělené tahy
- ruka: písaři 2, 3, 5 stejné k; písař 1 jiné; pořadí „těžkých“ dvojic se mezi písaři shoduje (Spearman 0,61–0,84)
- gotika: naslepo i vs. {u, n, m} odliší (ARI 0,52–0,57), u/n/m mezi sebou NE → písmena ze stejných tahů linka naslepo nerozliší; Bherzetův „T“ pro čárky otevřený

## Šifra „písmeno → slovo z tabulky“ (typ Trithemius Ave Maria) — NE
- růst slovníku (Heapsův exponent / podíl nových slov mezi 8k a 16k / různá slova v 16k): Voynich A 0,69 / 0,199 / 1950; B 0,65 / 0,151 / 2817; italština 0,83 / 0,233; latina 0,78 / 0,313; kastilština 0,75 / 0,190; MHG 0,84 / 0,277; staročeština 0,76 / 0,265 (vzorky z více děl → nafouknuté); tabulková šifra (40 slov na písmeno) 0,24 / 0,013 / 943
- → Voynichův slovník je otevřený jako u přirozeného jazyka; šifra s konečnými tabulkami slov (písmeno → slovo) vyloučena
- VERŠE: opakované dvojice ×1,49 (Libro de buen amor) – ×1,86 (Frezzi); Flamenca 1,61, Breviari 1,79, Berceo 1,83, Prise de Pampelune 1,78, Jacopone 1,69, Dalimil 2,58, Macer Floridus (lat. verš) 4,59; próza Crescenzi 1,98, kastilský Macer 1,84 → Voynich (1,24–1,28) NEJMÉNĚ ze všech skutečných textů, próza i verš
- výklad: vazba sousedů ve Voynichu je normální (146 mbit; latina 88, italština 245), ale přesných opakovaných dvojic málo → vazba stojí na hláskových jevech na hranici (konec → začátek), ne na ustálených spojeních; slova se řadí téměř bez idiomů a formulí — nevysvětlené
- přilepení funkčních slov (≤ 2 / ≤ 3 písmena) v italských receptech: opakované dvojice 1,88–1,97 → 3,9–6,8 / 11,9–18,0 (slovník roste, v zamíchané verzi mizí náhodná opakování) → vysvětlení „funkční slova schovaná v předponách“ NEPLATÍ; nízké opakování při malém slovníku (0,19; kastilský Macer 0,17 má 1,84) zůstává anomálií

## Slovní vs. hlásková vazba sousedů (podmíněná vzájemná informace)
- informace předchozího slova o dalším slově (top 100, bez předpon) celkem / nad rámec prvního znaku dalšího jádra (u jazyků prvního písmene): Voynich B 130 / 51 mbit (39 %); A 94 / 56 (60 %); italština 206 / 139 (67 %); latina 89 / 69 (78 %); kastilština 358 / 226 (63 %); MHG 176 / 121 (69 %); staročeština 86 / 59 (68 %)
- → u B je vazba z větší části hlásková (třída začátku podle konce předchozího slova), u A normální; slovní složka ale nezmizí (51–56 mbit ≈ latina 69, staročeština 59 = jazyky s volným slovosledem) → ne „pytel slov s hláskovou úpravou“, spíš jazyk se slabou vazbou slov (volný slovosled?) — sedí se slabým opakováním dvojic

## Rozklad vazby sousedů: slovní vs. hraniční (`scripts/lexical_share.py`)
I(předchozí; další) = I(předchozí; první znak dalšího) + I(předchozí; další | první znak). Top 100 typů + zbytek, vše nad zamíchaným textem; „lag3“ = totéž pro slova ob dvě (jen téma), adj-lex = lexical − lag3. Hraniční člen = I(poslední znak; první znak).
(Předchozí zápis 39 %/60 % měl chybu: první znak nebyl funkcí zlumpované proměnné, chain rule neplatila. Opraveno.)

| text | total | lexical | lag3 | adj-lex | poslední→první |
|---|---|---|---|---|---|
| Voynich A (uvnitř řádků) | 148 | 19 | −2 | 21 | 132 |
| Voynich B | 249 | 30 | 16 | 14 | 245 |
| Voynich A / B jádra | 71 / 99 | 39 / 32 | 13 / 15 | 26 / 17 | |
| italština slova / slabiky / bez funkčních slov | 344 / 613 / 61 | 140 / 254 / 16 | 18 / 43 / 6 | 122 / 211 / 10 | 85 / 326 / 28 |
| latina | 110 / 671 / 37 | 70 / 257 / 12 | 13 / 30 / 11 | 57 / 227 / 1 | 19 / 312 / 11 |
| kastilština | 433 / 827 / 156 | 236 / 359 / 49 | 41 / 85 / 16 | 195 / 274 / 33 | 67 / 252 / 29 |
| MHG | 212 / 392 / 50 | 119 / 153 / 8 | 33 / 26 / 18 | 86 / 127 / −10 | 35 / 211 / 21 |
| staročeština | 201 / 583 / 80 | 99 / 241 / 28 | 29 / 54 / 10 | 70 / 187 / 18 | 44 / 226 / 32 |

- funkční slova = typy z top 40 s délkou ≤ 3; přilepení funkčních slov (`glue`, H17) dává podobně nízké adj-lex (italština 7–17), ale hraniční člen zůstává 13–65
- jednotlivé texty (30k slov): adj-lex Alphita 164, Herbarium Egerton 196, Platearius 198, Macer (verš) 92, Aegidius (verš) 43, Ricettario Galante 376, Crescenzi 286, kuchařky 264–333, Rashi 118, Sefer Hasidim 57, Ibn al-Baytar 105, Rhazes 69
- → **sousední Voynichova slova si navzájem skoro neurčují, které slovo to bude** (adj-lex 14–21 mbit, nejméně ze všech skutečných textů, i z těch s přilepenými předložkami); celá vazba sousedů je v tom, jak další slovo začíná podle konce předchozího (B 245 z 249). Tak se chová jazyk jen s plnovýznamovými slovy, ne slabiky (ty mají adj-lex 127–274).
- největší hraniční páry B: `s|a` 6,1×, `o|l` 5,0×, `r|a` 3,4×, `l|k` 2,5× — nepovinné mezery u krátkých kousků; po odtržení `q/o` z dalšího slova zbývá 147 z 247 mbit

## Nulový model pořadí (`scripts/order_null.py`) a třídy slov
- přeházení vnitřních slov řádku v odstavci + přelosování `qo-/o-/q-/∅` u gallows jader podle nového souseda (10 losů): B skutečnost / nula: lag1 248 / 51±6, lag2 53 / 19±5, adj-lex 13,6 / 0,3±7,7, hranice 245 / 60±4, opakované dvojice 272 / 230±2 na 1000; A: 146 / 25, 51 / 17, 12,7 / −7±6, 133 / 32, 165 / 137
- → pravidlo `k`-předpon vysvětlí jen ~čtvrtinu hraniční vazby; zbytek je **volba slova podle konce předchozího**: B `n|ch` lift 1,61 (+50 mbit), `y|ch` 0,66 (−46), `y|q` 1,72 (+114, tvar), `n|q` 0,38; spojení slov existuje jako slovo 0 % (`y|q`, `n|ch`, `y|l`) vs 31–40 % (`r|a`, `s|a`, `o|l`, `l|k`, `l|ch` = nepovinné mezery: `or ain`, `s ain`, `ol chedy`)
- typický sled B: `chedy qokain chedy qokain` — slovo na `ch…y` → `qok…`; slovo na `…n` → `ch…`
- třídy (začátek po odtržení předpony × poslední znak), MI nad globálním zamícháním, lag 1/2/3/4/6: B 236/19/1/12/15, A 130/9/−12/33/68, italština 400/119/63/60/48, latina 162/49/39/30/6, kastilština 498/170/76/65/22, MHG 283/102/64/46/42, staročeština 378/193/143/103/77
- ale po zúžení na 40 tříd a odečtení toho, co předpoví řetězec 1. řádu (T²): přebytek lag2 B 28, A 13, italština 26, latina 12, kastilština 51, MHG 19, staročeština 23 → **syntax tříd sahající za souseda je v jazykovém rozsahu**; nízký lag2 v hrubé tabulce jen relativně k velkému lag1
- shrnutí: Voynich = normální vazba tříd (včetně druhého řádu) + silná hraniční fonologie + **skoro nulová slovní kolokace**. Funkční slova jako samostatná slova nejspíš chybí (nebo slova nejsou stabilní identity).

## Jazykový model na held-out datech (`scripts/lm_gain.py`)
Bity/slovo na lichých blocích (200 slov), trénink na sudých; třída = první znak (po odtržení `qo-/o-/q-` před gallows) + poslední znak, u jazyků první + poslední písmeno; lineární interpolace, jedna váha na model z mřížky.

| text | unigram | třídní bigram | slovní bigram | zisk tříd | **zisk slova** |
|---|---|---|---|---|---|
| Voynich B | 9,24 | 9,14 | 9,14 | 0,10 | **0,005** |
| Voynich A | 9,39 | 9,35 | 9,35 | 0,04 | **0,003** |
| italština / latina / kastilština / MHG / staročeština (vzorky) | | | | 0,03–0,23 | 0,08–0,24 |
| Platearius / Herbarium Egerton / Crescenzi / Aldobrandino | | | | 0,22–0,38 | 0,47–0,67 |
| Rashi / Rhazes | | | | 0,11 / 0,20 | 0,23 / 0,40 |

- u Voynichu je optimální váha slovního bigramu ~0: **identita předchozího slova nepomáhá předpovědět další slovo nad rámec jeho třídy**; platí i s předchozím slovem redukovaným na jádro + konec (0,008 / 0,005)
- velikost to není: Aldobrandino má trénink ~6k slov jako Voynich A a zisk 0,62
- **hypotéza „bez funkčních slov“ padá na frekvencích:** Voynich top10 pokrývá 20–22 % a top100 55–60 % (jazyky 15–24 % a 32–50 %; bez funkčních slov 4–7 % a 18–27 %) — Voynich má častá slova jako jazyk s funkčními slovy, jen neurčují sousedy
- podíl informace o volbě dalšího jádra, který nese poslední znak předchozího slova: Voynich 79 %, jazyky 39–56 %, jazyky bez funkčních slov 63–84 %
- Juilland D top-30 slov: Voynich medián 0,84–0,86 (2–4 slova > 0,9), texty 0,86–0,92 (7–19), Rhazes 0,81 (1) — slabý signál, že Voynich nemá rovnoměrně rozprostřená „gramatická“ slova
- **H-záměnnost:** uvnitř řádku jsou Voynichova slova až na hraniční slučitelnost (konec → začátek) a téma navzájem záměnná. Běží sken všech dobových textů ≥ 12k slov (`lm_scan.py`): existuje skutečný text se ziskem slova ~0?
- **generátor Timm–Schinner** (opisování z posledních 20 slov s 0–2 úpravami, nasazený slovy B/A): zisk slova 0,000 / 0,002 → nulový zisk slova má i opisovací nesmysl; jazyky ne
- **homofonie na úrovni slov** (každé slovo k náhodných zápisů) na Crescenzim / Plateariovi: k = 2 → 0,19 / 0,20; k = 4 → 0,055 / 0,058; k = 8 → 0,012 / 0,015; unigram přitom +2,3–2,5 bitu (9,3→11,8; 10,4→12,8) → na nulu by výchozí jazyk potřeboval unigram ~7 bitů (Voynich 9,2)
- **LM na jádrech** (cíl i kontext redukované): B jádro 1494 typů, zisk tříd 0,012, zisk slova 0,001; jádro+konec 0,048 / 0,001; A 0,002 / 0,000 a 0,014 / 0,001. Kalibrace — souhláskové kostry jednotlivých textů: zisk tříd 0,06–0,38, **zisk slova 0,13–0,32** (Crescenzi 0,13, Aldobrandino 0,22, Platearius 0,32, Macer 0,15, Rashi 0,14, Rhazes 0,25) → sled jader je záměnný; veškerá sekvenční struktura sedí v předponách a koncovkách
- **transpozice?** lexikální MI (top 100) nad „dvě náhodná slova z téhož odstavce“, B / A: lag1 165 / 96 (hraniční třída), lag2 21 / 42, lag3–6 −21…21, pod sebou 23 / 18, úhlopříčky 7–23, ob řádek 22 / 8 → žádný geometrický vztah nenese lexikální vazbu; jednoduchá sloupcová transpozice slov vyloučena
- syntax tříd za sousedem — **nerozhodnuto**: přebytek MI na lagu 2 nad T² přežije i jen na vnitřních slovech řádku (B 32, A 22; jazyky 14–52), ale held-out zisk třídního trigramu nad bigramem je malý všude (Voynich 0,000; jazyky 0,001–0,027; Folz 0,000, Rashi 0,001) — třídy podle písmen jsou na to hrubé; přebytek MI může být téma
- sken `lm_scan.py` (průběžně, 289 textů): nejnižší zisk slova latinský *Philobiblon* 0,031, raně novohornoněmecké verše 0,041–0,06 (rozkolísaný pravopis), Poggio 0,049
- **sken hotový (`data/lm_scan.tsv`): 412 dobových textů ≥ 12k slov**, zisk slova min 0,031 (Philobiblon), medián 0,24; mezi 302 texty s unigramem < 10 bitů (slovník chudý jako Voynich) min 0,054 (Narrenschiff). **Voynich 0,003–0,005 — desetkrát pod nejnižším skutečným textem.** Nejnižší jsou veršované raně novohornoněmecké texty (rozkolísaný pravopis) a latinská rétorická próza.
- **hledání optimálních tříd** (`class_search.py`, výměnný algoritmus, K = 20, held-out zisk třídního bigramu nad unigramem): Voynich B 0,046, A −0,009 (vnitřek řádků 0,047 / −0,010); Crescenzi 0,41, Platearius 0,12, Rashi 0,04, Folz −0,02, Philobiblon −0,02; **simulovaná písmenková šifra** (každý typ slova B náhodně přiřazen písmenu italštiny, písmeno psáno slovem ze své sady podle frekvence) 0,045, se zamíchanými písmeny −0,016 → metoda má malou sílu, Voynich B je od šifry nerozlišitelný
- **ta šifra má i v `lm_gain` zisk slova 0,011** (zamíchaná písmena 0,000), unigram 8,9 → **nulový zisk slova NEznamená nesmysl**; znamená „Voynichovo slovo není slovo otevřeného textu“: vylučuje přirozený jazyk a každé kódování zachovávající identitu slov (substituce, nomenklátor, zkratky), nevylučuje nesmysl ani písmeno/slabiku na slovo s výplní
- sken dvojic jednoduchých rysů (glyf na pozici 1–4 od začátku/konce, délka, jádro, předpona, počet e/i, gallows): Voynich B nejsilnější `e1→s1` 247, `e2→s1` 191, `e1→s2` 184 (hranice); u simulované šifry max 18 → šifra s náhodným přiřazením slov je pro rysové testy neviditelná
- **literatura (`word_order_literature.md`, agent):** jádro je publikované — Rozanova & Temerev 2026 (token→token MI ≈ 0: B 0,35 % H(T), próza 2–10 %; hrana last→first 0,197 bitu, „whole preceding token predicts the next first glyph no better than its last glyph“), Reddy & Knight 2011 (kontext předchozího slova zlepší predikci VMS B o 8,85 %, angličtina 151 %). Nové u nás: vnořený held-out test na celé další slovo, kontroly pravopis/kostry, sken 412 textů, a že písmenková šifra s výplní dává taky ~0.
- **popisky vs. šifra po jednotkách:** 1029 popisků (L loci), 87 % jednoslovných (2 slova 10 %, 3 slova 3 %); podle sekcí: farmacie 94 %, kosmo 97 % (T), herbář 91 %, lázně 91 %, zodiak 86 %, kosmologie 78 %, astronomie 77 % → při „slabika na slovo“ by jméno mělo 1 slabiku (nepravděpodobné); při „písmeno na slovo“ by popisky musely být klíčová písmena (odkazy a/b/c do textu), s homofony by vypadaly různorodě → písmenková varianta přežívá jen v této podobě

## Zarovnaná opakování a ABA (skrytá opakování otevřeného textu?)
- míra „w_i = w_j a zároveň w_{i+k} = w_{j+k}“ vůči zamíchání v blocích po 200 slovech, k = 1/2/3/4: Voynich B 1,97/1,11/1,03/1,06, A 1,51/1,15/1,13/1,04; simulovaná písmenková šifra 1,64/1,15/1,08/1,01 (zamíchaná písmena 1,00/0,99/1,04/0,96); Crescenzi 1,38/1,64/1,10/1,06, Platearius 2,03/1,53/1,58/1,21, Folz 2,28/1,36/1,34/1,30; **Timm–Schinner 4,12/5,70/4,24/4,94** → opisovací generátor vyloučen i tímto
- nulové modely pro B: přeházení v odstavci + přelosování předpon 1,18/0,98/1,02/1,02 (±0,01–0,03); slovo z P(slovo | poslední glyf předchozího) globálně 1,38/1,01/0,99/0,99, po odstavcích 1,62/1,16/1,15/1,14 (přeučení zvedne vše plošně) → B má **specifický hrbol na k = 2**
- hrbol je **opakování slova ob jedno (ABA)**: B 0,0191 vs řetězec 1. řádu 0,0074 (2,6×), A 1,9×; nejčastěji `chedy qokain chedy`, `qokain chedy qokain`, `chol … chol`. Kalibrace poměru: jazyky 0,5–1,15 (Crescenzi 0,99, Aldobrandino 1,15, Platearius 1,01, Folz 0,81, Macer 0,50), Rashi 3,80 (citace hesla), šifra 0,80, **Timm–Schinner 48,7**
- → podobnost profilu se šifrou byla náhoda; Voynich má mírný sklon opakovat slovo ob jedno (střídání dvou slov), 20× slabší než opisovací generátor, silnější než jazyky

## Plná MI sousedů (bez lumpování) — nerovnost zpracování dat pro šifru „písmeno → slovo“
- plug-in MI slovo→slovo minus zamíchané: Voynich B +0,266 bitu; simulovaná šifra +0,172 (pravá vazba písmen ≥ ~1 bit, odhad silně podhodnocený, ale detekovatelný); šifra se zamíchanými písmeny −0,009
- nad posledním glyfem (permutace v rámci stejného posledního glyfu): B +0,149, A +0,081, šifra +0,165, zamíchaná −0,004; nad posledními dvěma glyfy B +0,113, A +0,039, šifra +0,152
- nad téma + poslední glyf (permutace v rámci odstavec × poslední glyf; vychýlení malých skupin ≈ −0,02 až −0,03 podle zamíchané šifry): B +0,073 (≈ 0,09 po korekci), A +0,021 (≈ 0,04), šifra +0,142 (≈ 0,16)
- → B má ~0,09 bitu sousedské informace nad tématem a hranicí, kterou held-out model nevidí (rozprostřená po vzácných párech — stejně jako u šifry). Nevylučuje (b), neprokazuje ji.
- podobnost sousedů (editační vzdálenost 0/1/2/≥3, poměr k permutaci odstavec × poslední glyf): B 0,48/1,23/1,03/1,00, A 0,51/1,21/1,09/1,00, šifra 0,29/1,12/1,01/1,02, Crescenzi 0,01/0,72/0,75/1,06, Platearius 0,07/1,01/0,86/1,02 → mírný nadbytek sousedů lišících se o 1 znak (i šifra má 1,12 = vychýlení metody); přímé zdvojení slova je potlačené. Nerozhodné.

## Obrázky, milník 3 — skrytá písmena (agent, detail v `glyph_results.md`)
- duální test „kontext → tvar“ (tvar podle kontextu, učení na sudých stránkách, test na lichých): pozitivní kontroly a+o z 16,9 (písař 3) / 13,1 (písař 2), e+c 13,0 / 4,1; negativní k+t z 0,5–0,9, ch+sh −0,6 až −1,0; písař 1 a+o jen 1,9 (jeho ruka a/o nerozlišuje); síla od n ≈ 400
- **žádný glyf se nepřiblížil kontrole a/o → skryté písmeno nenalezeno** (o, e, y, d, a, l, i, k: jedno písmeno; r, n, s, ch, t pod prahem síly)
- `t` (Bherzetův „T“): strict jen 54–55 výřezů; na široké bráně (n = 511) z 4,0, zisk 0,18 proti a+o 0,36–0,49 při stejném n; menší shluk jsou ořezané kusy gallows → nerozhodnuto, spíš ne
- `y` podle předchozího glyfu (`dy` vs `ey`, AUC 0,77 / 0,68): spojitý rozdíl, ne dvě třídy; `k` před `h`: příčka lavice v řezu (ligatura)
- slepé shlukování tvaru je málo citlivé (ve Voynichu nenajde ani a/o) → „jedno písmeno“ nese duální test

## Útok na (b) „písmeno na slovo“ jako na homofonní šifru (`scripts/letter_hmm.py`)
HMM: skryté stavy = písmena jazyka, přechody pevně z bigramů písmen (bez / s mezerou jako písmenem), emise P(slovo | písmeno) učené EM na sudých odstavcích; held-out zisk nad nezávislými stavy na lichých; kontrola = slova zamíchaná v odstavci. Srovnává se **skutečný − zamíchaný** (samotné přeučení dává zápor).
- kalibrace, simulovaná šifra (italština bez mezer): skutečný +0,060 (italština první), zamíchaný −0,216 → **italština +0,28**, ostatní jazyky +0,15 až +0,21, varianty s mezerou +0,11 až +0,15 → útok správný jazyk najde
- **Voynich B: +0,01 až +0,07** (MHG+mezera 0,067, kastilština+mezera 0,059, italština 0,050, okcitánština 0,010) — 4–5× méně než šifra pro jakýkoli, i nesprávný jazyk
- **Voynich A: −0,02 až +0,08** (latina 0,084, ostatní ≤ 0,044)
- → **(b) v podobě „písmeno evropského jazyka na slovo“ výrazně oslabena**: skrytý řetězec písmen o síle přirozeného jazyka ve Voynichu není; zbytek odpovídá hraniční třídní vazbě. Otevřené zůstávají složitější jednotky (dvojice písmen, slabiky s výplní — ty ale naráží na jednoslovné popisky).
- **síto faktů rozšířeno na 19** (`facts.py`): `word-bigram gain (bits)` rozsah −0,02–0,025 (B poloviny 0,002 / 0,002, italština 0,299), `ABA vs last-glyph chain` 1,5–4 (B 2,33 / 2,07, italština 0,98); B 19/19 a 19/19, italština 2/19; pytest 3/3. Pozor: simulovaná písmenková šifra by zisk slova prošla (0,011) — ten fakt ji nevylučuje, vylučuje ji `letter_hmm.py`.

## Drift návyků vs. obsah (podobnost slovníku stránek, kosinus bez top 30 slov)
- herbář A, písař 1 (95 stránek), podle vzdálenosti v pořadí rukopisu d1/d2/d3/d5/d9/d17/d33: 0,122/0,099/0,096/0,100/0,097/0,090/0,087 → **žádný pomalý drift** (od d2 skoro rovně); úseky po 120 slovech ve skutečných herbářích klesají víc: Egerton 0,131→0,043, Crescenzi 0,153→0,073, Macer 0,086→0,064 (úseky ale trhají hesla; pozor, listy herbáře jsou přeházené vazbou)
- uvnitř listu (recto→verso, jiná rostlina) 0,136, přes hranu listu 0,108, vzdálené 0,091 (A/1; B/2: 0,162 / 0,130 / 0,116) → poměr k vzdáleným 1,49 / 1,19
- kalibrace po heslech: Macer (74 hesel) sousední/vzdálená 1,21; Egerton (18) 1,11; Crescenzi (31) 1,08 → přes hranu listu Voynich = skutečný herbář; uvnitř listu mírně víc (sezení písaře?). Nerozhodné. Opisovací generátor s driftem (Timm–Schinner) by dal dlouhý pozvolný pokles — ten tu není.
- **(c) smysluplná slova, pořadí v řádku zamíchané** (+ kaligrafické, ne fonetické pravidlo `qo-/o-`, obdoba *r rotunda*): předpověď = slova z téhož řádku souvisejí na všech vzdálenostech víc než slova z téhož odstavce. Kalibrace (italština/latina, 9 slov na řádek zamíchaných, baseline se stejným n): lag 2/3/5 Crescenzi +40/+36/+34, Platearius +26/+22/+37 mbit (neporušené pořadí +212/+73/+33 a +88/+43/+6). Voynich (dřívější měření, baseline stejné n): B lag 3–6 +11/+4/+3/−21, A −3/+21/−16/+2 (šum ~±20) → (c) oslabena, ne vyloučena.
- **(b) slabika na slovo — útok HMM (`syllable_hmm.py`, stavy = 150 nejčastějších slabik + ostatní):** simulovaná slabiková šifra (italština) skutečný − zamíchaný: italština +0,044, latina +0,045, kastilština +0,018, MHG +0,027, staročeština +0,036 → **malá síla, jazyk nerozliší**; Voynich B +0,028 / +0,051 / +0,065 / +0,034 / +0,024 = na úrovni simulace → nerozhodnuto. Proti slabikové variantě mluví hlavně 87 % jednoslovných popisků.
- **(d) většina slov jsou nuly:** podmnožiny podle 16 rysů (začátek ch/qo/o/d/s, gallows ano/ne, konec y/dy/n/l/r, délka ≥6 / ≤4, `ee`, `a`), sled uvnitř odstavce přes nuly, held-out zisk slova minus zamíchaná kontrola: B max +0,004 (qo-), A max +0,004 (-n), ostatní ~0. Kalibrace síly (italská slova bez nul, stejné bloky): n 1500 → +0,055, 4000 → +0,10, 7000 → +0,22 → **žádná rysem označená podmnožina nenese jazykový sled**; libovolné podmnožiny neotestovány.
- **popisky v textu vlastní stránky** (přesná shoda slova, stránky s popisky a ≥ 20 slovy textu): farmacie 12,0 % vs jiné stránky sekce 10,0 % (1,20; 241 popisků), lázně 29,4 vs 27,9 % (1,05; 126), kosmologie 10,6 vs 5,3 % (2,0; 207, jen 4 stránky), herbář 14,3 vs 19,6 % (0,73; 28) → popisky se na text své stránky skoro neodkazují víc než na jiné; bez kalibrace (nemáme ilustrovaný text s popisky), jen pozorování

## Generátor (a) bez obsahu (`scripts/gen_a.py`)
- bez Voynichova slovníku: tvary slov z glyfového trigramu (trénovaného na výskytech B, délka 2–9), globální slovník 3000 vygenerovaných slov se Zipfem 0,9 podle pravděpodobnosti, každý odstavec vlastní podslovník (50 + 40 čerstvých, podíl 0,45), výběr slova převážený tabulkou „první glyf jádra po posledním glyfu“ (B), `qo-/o-` u gallows podle předchozího konce, ABA 1,2 %, délky řádků z B
- **18/19 faktů** (seedy 101, 7, 8 stejně); neprojde jen **podíl hapaxů** 0,50–0,52 (rozsah 0,58–0,74, B 0,66). Oba neladěné sekvenční fakty prošly: zisk slova 0,000 (B 0,005), ABA 1,8–2,5 (B 2,47). Ladění: 4 kola na faktech o stavbě slov a slovníku.
- → jednoduchý postup bez obsahu (psaní podle pravidel písma + téma stránky + hraniční tabulka) napodobí všechna měřená sekvenční fakta; Voynich ale vyrábí jednorázová slova častěji, než umí zipfovský slovník s podslovníky — potřebuje mechanismus stálé tvorby nových slov (skládání / obměňování).
- výhrada: generátor dokazuje dostatečnost, ne že to tak bylo; tabulka hranice a pravidlo předpon jsou převzaté z B (jako „pravidla písma“).
- hapaxy podrobně: Voynich B hapaxy delší (6,0 vs 4,9 glyfu) a pro glyfový model méně pravděpodobné (log p −12,9 vs −9,1); podíl hapaxů podle délky 2…10: Voynich 0,35/0,42/0,51/0,59/0,70/0,77/0,88/0,95/0,97, gen_a 0,13/0,16/0,26/0,37/0,40/0,46/0,57/0,62/0,82 → Voynich má víc jednorázových tvarů v každé délce, i krátkých (možná zčásti varianty čtení v přepisu); skládání na místě (q = 0,15–0,25) zvedne podíl jen na 0,50–0,55
- robustnost vůči přepisu: surové EVA bez slučování variant (t/k, f/p, sh/ch…): B 4785 typů, unigram 10,04, zisk tříd 0,123, **zisk slova 0,001**; A 3217 typů, 10,07, 0,039, **0,002** → nezávisí na našich úpravách přepisu
- krátké hapaxy B (2–3 glyfy, 77 kusů) jsou často zlomky se vzácnými glyfy (`ag`, `dg`, `gm`, `qa`, `qe`, `xar`, `chx`) → část nadbytku hapaxů je šum přepisu

## Vnější kotva: stejná rostlina ve farmacii a v herbáři (`pharma_herbal_matches.md`, agent)
- 38 publikovaných párů (9 silných: ≥ 2 navrhovatelé + Stolfi + Zandbergen; 7 z nich na f102), 13 s popiskem u kresby (4 silné ověřené: koldarod f102r2.21 → f18v, odalydary f102r2.22 → f23r, loralody f102v1.17 → f19r, daseky f89v2.28 → f48r); přesná shoda popisku se slovem spárované stránky: 0 zásahů
- měkký test: nejmenší normalizovaná editační vzdálenost popisku ke slovům stránky, percentil spárované stránky mezi všemi herbářovými (nula 0,5): koldarod 0,23, odalydary 0,07, loralody 0,08, daseky 0,35, chokam (popisek jen odvozený) 0,86 → **silné ověřené 4: průměr 0,18 (~2,2 sd)**, silných 5: 0,32 (1,4 sd); všech 23: 0,56 (šum, slabé páry jsou nejisté)
- → **náznak**, že dvakrát kreslená rostlina nese podobné slovo; malý vzorek, mírně post hoc výběr; neodliší obsah od návyku písaře (stejná kresba → stejné oblíbené tvary). Stojí za rozšíření, až bude víc párů (Markova tabulka ~108 párů není veřejná).
- nejbližší slova spárovaných stránek jsou vzácná: odalydary ↔ `dalory` (hapax f23r, vzdálenost 4), loralody ↔ `qolody` (hapax f19r, 3), koldarod ↔ `daror` (3× v textu, 4), daseky ↔ `daldy` (18×, 3) → podobnost nestojí na běžných kusech; to, že spárovaná stránka má jednorázový tvar blízký popisku, je slabé znamení obsahu (nebo místní paměti písaře)
- poloha podobných slov: `dalory` = poslední slovo f23r (ř. 11/11, konec odstavce), `qolody` f19r ř. 11/13, `daror` f18v ř. 8/10 → ne na začátku (kde by v herbáři stálo jméno), spíš ke konci stránky; nesedí na „popisek = jméno z úvodu hesla“
- zisk slova po sekcích (≥ 2500 slov): hvězdy/recepty B 10 835 slov 0,001; herbář A 7 962 slov 0,003; lázně B 6 227 slov 0,002 (unigram jen 7,96); herbář B 3 462 slov 0,001 → **žádná sekce nemá slovní vazbu**; hypotéza „část smysluplná, část výplň“ po sekcích neprochází

## H-slabika s nástupem/kodou na okrajích slova — vyloučeno
- slabikové proudy (první + poslední písmeno slabiky jako třída), held-out: Crescenzi 1022 typů, unigram 7,67, **zisk tříd 0,95**, zisk slova 0,25; Platearius 8,16 / **1,06** / 0,46; Macer 8,41 / **1,02** / 0,36. Voynich B 9,24 / 0,10 / 0,005, A 9,39 / 0,04 / 0,003 → okrajové glyfy slov nenesou okraje slabik (jinak by zisk tříd byl ~1 bit). Shoda hraniční MI (Voynich 245 vs slabiky 211–326 mbit) je tedy náhoda velikosti, ne stopa slabik. Slabika s náhodným přiřazením ke slovům zůstává neodlišitelná.

## Lidský gibberish (Gaskell & Bowern 2022, `data/gibberish/`, 35 vzorků ≥ 150 slov)
- hraniční vazba poslední→první písmeno uvnitř řádků nad zamícháním ve vzorku, vzorky ~270 slov: gibberish medián 73 mbit (kvartily 14/73/136), maxima DC_16 327 (pokračuje v abecedě přes hranici: `kklm nop rtu`), DC_32 247 (recykluje fráze), DC_03 194; Voynich B medián 207 (180/207/273), A 109 (80/109/160); Crescenzi 92 (44/92/148), Platearius 73 (41/73/109)
- → typický improvizátor má hranici jako jazyk; B-úroveň jen u 3/35 lidí, a to díky osobnímu triku (abeceda, fráze) → silná hraniční vazba **může být návyk**, ne fonologie
- sloučeno přes vzorky (baseline ze stejného vzorku): gibberish uvnitř řádku 17, přes konec řádku 2 mbit; Voynich B 243 / −4, A 126 / −24 → lidé mají každý jiný návyk (sloučení ho rozředí); Voynich má **jeden společný hraniční systém napříč písaři** (dřív: písaři 2 a 3 skoro totožná tabulka) → spíš naučené pravidlo písma než individuální improvizace
- **opisování ze řádku nad sebou (Timm–Schinner)?** min. editační vzdálenost slova ke 3 slovům nad ním vs ke 3 vzdáleným ve stejném předchozím řádku: všechny pozice B +0,123 (přesné shody 1,16×), A +0,087 (1,19×), jazyky +0,03–0,04; **bez prvních/posledních 2 pozic řádku** B +0,004 (1,03×), A +0,057 (1,60×, n 1095), Crescenzi +0,023, Platearius +0,023 → efekt byl pozice v řádku; svislé opisování B nepotvrzeno

## Steganografický kanál v jednom rysu slova? — ne
- held-out zisk bigramu nad unigramem pro řadu hodnot jednoho rysu, skutečný − zamíchaný v odstavci: B last 0,006, last2 0,017, first 0,042, second 0,051, délka 0,017, počet e 0,005, počet i 0,000, gallows 0,020, ch 0,000, počet o 0,000; A podobně (max second 0,033)
- kalibrace: písmena italštiny **+0,581**; délky italských slov +0,082; poslední písmena +0,092 → žádný jednoduchý rys nenese proud písmen; zbytek u first/second je ozvěna hraničních pravidel
- **kanál po řádcích** (řada řádků v odstavci bez prvního, skutečný − zamíchané řádky): B / A první glyf řádku +0,065 / +0,131, první glyf jádra +0,022 / +0,003, poslední glyf +0,004 / −0,004, první slovo 0,000 / 0,000, délka řádku +0,215 / +0,386 (= rozvržení stránky kolem kreseb); kalibrace italská písmena ve stejně dlouhé řadě +0,528 → proud písmen po řádcích není
- **H-seznam (pytel termínů přeskládaný pro grafickou návaznost):** percentil skutečného pořadí vnitřku řádku mezi 200 permutacemi podle hraniční tabulky (jádra, bez předpon): B 0,786 (35 % řádků v top 5 %), A 0,683 (18 %), **gen_a slovo po slově 0,787 (31 %)**, Crescenzi 0,737 (25 %), Platearius 0,680 (18 %) (u jazyků kruhové — tabulka z vlastního pořadí) → B je stejně „vyladěný“ jako volba slovo po slovu; globální přeskládání pytle není potřeba, H-seznam tímto testem nerozhodnut

## PŘEDREGISTRACE (30. 9., před získáním dat): popisky u obrazově spárovaných rostlin
- Páry farmacie ↔ herbář získá obrazové vyhledávání (agent, `scripts/plants/`), validované na 9 silných publikovaných párech (retrieval rank pravé herbářové stránky).
- Testovací množina: nové páry z obrazů (top-1 s odstupem od top-2 nad prahem stanoveným na validaci), s popiskem u farmaceutické kresby; **vyřazeny** páry koldarod, odalydary, loralody, daseky, chokam (už použité).
- Statistika: průměrný percentil nejmenší normalizované editační vzdálenosti popisku ke slovům spárované herbářové stránky mezi všemi herbářovými stránkami (stejně jako dřív). Nula 0,5; test jednostranný, α = 0,05, permutační (náhodné přiřazení stránek).
- Kontrola: stejná statistika pro 2. nejlepší obrazový kandidát (má dávat ~0,5, pokud jde o obsah vázaný ke konkrétní rostlině).

## Hrubá síla přes mechanismy (`scripts/bruteforce.py`, síto 19 faktů jako omezení)
- **kolo 1** (768 běhů): 8 jazyků × jednotka (písmeno / dvojice / slabika / slovo) × homofony 1/4/16 × volba (náhodná / podle hranice, β = 2) × nuly 0/0,5 × přeházení v řádku; qo-/o- jako konvence písma, hraniční kontext se nuluje na začátku řádku. Max 16/19 (písmeno, k = 4, nuly 0,5), průměr podle jednotky: písmeno 11,8, dvojice 10,3, slabika 9,5, slovo 8,6. **Jazyk nerozhoduje** (max 15–16 u všech 8). Padá: hraniční vazba, vazba v řádku, ABA.
- **kolo 2** (144 běhů, zjemnění): italština/latina/MHG × písmeno/dvojice × k 4/8/16 × nuly 0,5/0,7 × β 2/6 × nuly čerstvé / občas kopie slova ob jedno. **Max 18/19** (5 běhů: písmeno, k = 4 nebo 8, nuly 0,5, β = 6), každý mine jediný fakt těsně u hranice (rozptyl délky 1,766; hraniční vazba 0,147; top-10 0,16–0,17); dvojice písmen max 12; nuly 0,7 max 14.
- → **smysluplná šifra „písmeno na slovo + 4 homofony vybrané podle hranice + 50 % nul“ projde síto stejně jako text bez obsahu (gen_a 18/19).** Síto je vůči jazyku slepé → jazyk takhle najít nejde; rozhoduje omezení citlivé na jazyk (HMM útok) — kontrola síly s nulami běží.
- **KOREKCE:** `letter_hmm.py` je na písmenkovou šifru s nulami slepý — simulace (italština, 4 homofony… zde náhodné sady) + 50 % nul: skutečný − zamíchaný italština +0,006, latina −0,008, MHG +0,005; se 70 % nul −0,014 / +0,023 / +0,013. Dřívější „(b1) silně oslabena“ platí jen **bez nul**. Rodina „písmeno na slovo + výplň“ s nulami zatím prošla vším (síto 18/19). Nový útok s nulovými stavy: `null_hmm.py` (běží).
- **`null_hmm.py` (útok s nulovými stavy, sdílená emise nul, p učené EM):** simulace 0 % nul: italština +0,279 (latina 0,237, okcitánština 0,227, staročeština 0,181, MHG 0,159, kastilština 0,083); **50 % nul: +0,010 / +0,005 / −0,012 / +0,017 / −0,014 / −0,030, EM odhadne p ≈ 0,10 místo 0,5** → slepý; Voynich B +0,029…+0,050 u všech jazyků (hraniční ozvěna), A −0,031…+0,050 → **mez: písmenková šifra s náhodnými sadami homofonů a ~50 % nul je z ~23k slov statisticky nezjistitelná** (nelze potvrdit ani vyloučit; síto ani HMM ji od textu bez obsahu neodliší)

## Obrazové párování farmacie ↔ herbář (`plant_matches.md`, `scripts/plants/`, agent)
- DINOv2 ViT-S/14, okna herbářové stránky, max kosinus: validace na 9 silných párech **medián ranku 8 ze 129** (náhoda ~65), ranky 1, 84, 8, 54, 1, 69, 1, 10, 1 → 4/9 na 1. místě, p ~ 1e-4; CLIP (46) a barva+tvar (59) na úrovni náhody; 3 selhání = chyby segmentace
- nové páry: 26 kandidátů, ale margin pravé páry od šumu neodděluje → nástroj zúží hledání na ~10 stránek, sám páry neurčí
- automatické přiřazení popisků ke kresbám 0/4 na ověřených → **PŘEDREGISTROVANÝ TEST NEPROVEDEN** (nová množina párů s důvěryhodným popiskem je prázdná); zůstávají jen 4 ručně přiřazené, už použité
- závislosti přidané agentem: torch + torchvision (CPU index), open-clip-torch, timm; 108 nových skenů v `data/scans/`

# 1. 10. 2026 (nové vlákno, rpi5, samostatný blok)

## Velikost cribu (jednorázové měření, bez skriptu v projektu)
- kruhový text zodiaku: 966 slov na 12 stránkách (61–124 na stránku), 567 typů, 441 jednorázových; na stránku jen 19–39 slov ze 100 nejčastějších typů textu
- stránky s určenou rostlinou (f9v, f6v, f21r, f27r, f35v): 86–116 slov, 35–47 z častých typů
- ve vítězné šifře z `bruteforce.py` nese zprávu ~100 typů (4 homofony × ~23 písmen), zbytek jsou nuly → 12 názvů po ~6 písmenech = ~70 omezení proti ~100 volným buňkám klíče + volné umístění → crib na zodiaku je nejspíš podurčený (odhad, test síly neproveden — viz níž, proč už není potřeba)
- **popisky nejsou z „písmenkových“ slov:** z 894 jednoslovných popisků je mezi 100 nejčastějšími typy textu 13 % (náhodné slovo textu 45 %), mezi 500 nejčastějšími 24 % (69 %); 47 % popisků se v odstavcovém textu nevyskytuje vůbec, 56 % nejvýš jednou → při b1 by popisky byly samé nuly nebo jiný systém

## Častá slova se shlukují (`scripts/dispersion.py`) — nový fakt, který síto 19 faktů nehlídalo
Míra: počty téhož slova ve dvou sousedních blocích textu, (c1 − c2)² / (c1 + c2), průměr přes 20 nejčastějších typů. Hod mincí (slovo padá všude stejně často) dá 1.
- bloky 100 / 200 / 400 slov: **Voynich B 1,33 / 1,54 / 2,04, A 1,30 / 1,42 / 1,67**; B zamíchaný 0,93 / 0,97 / 0,97
- **šifra b1** (písmeno → slovo, 4 homofony podle hranice, 50 % nul; ta, co prošla sítem 18/19): 0,98 / 1,00 / 1,00; latina k = 8: 0,93 / 0,91 / 1,07; bez nul 0,88 / 0,92 / 0,93; jednotka slovo 0,97 / 0,91 / 0,99
- písmena italštiny (Crescenzi) 0,93 / 0,97 / 1,07 → frekvence písmen jsou v textu rovnoměrné, šifra po písmenech to zdědí
- generátor bez obsahu `gen_a` 1,02 / 1,19 / 1,16 → taky moc rovnoměrný
- slova italštiny (Crescenzi) 1,22 / 1,38 / 1,42 → Voynichova častá slova se shlukují víc než italská
- typy 21–100: Voynich B 1,35 / 1,44 / 1,54, b1 0,92 / 1,01 / 1,12, gen_a 1,18 / 1,19 / 1,18, Crescenzi 1,40 / 1,46 / 1,59
- uvnitř jedné sekce a jedné ruky (kontrola = zamíchání uvnitř skupiny, 20×): hvězdy B písař 3 (10 376 slov) 1,25 / 1,50 / 1,70 proti 0,98 ± 0,06; herbář A písař 1 (7 967) 1,34 / 1,53 / 1,70 proti 0,95–1,03 ± 0,06–0,09; lázně B písař 2 (6 240) 1,54 / 1,72 / 1,89 proti 0,94–1,00 ± 0,05–0,10 → **5–10 směrodatných odchylek, není to rozdíl mezi sekcemi ani písaři**
- → **šifra po písmenech s pevným klíčem (b1) tímhle neprojde**; zachránit by ji mohla jen kolísající obliba homofonů — viz další oddíl

## Co ty shluky dělá (`scripts/burst_structure.py`, `scripts/pages.py`)
- shlukují se skoro všechna častá slova, ne pár: hvězdy `or` 2,7, `chey` 2,3, `chckhy` 2,3, `qokeey` 2,3, `okedy` 2,1; lázně `qokain` 2,4, `qokeedy` 2,4, `qokedy` 2,2. Výjimka: **`chedy`** (nejčastější slovo B) je rovnoměrné (0,95 hvězdy, 0,92 lázně), stejně `ol`, `l`, `chor` v A
- půlky stránek (30 nejčastějších typů; zamíchané ~1,0 ± 0,05): táž stránka / další stránka / vzdálená: hvězdy 1,45 / 1,56 / 1,81, **herbář A 1,14 / 1,43 / 1,64**, lázně 1,49 / 1,84 / 2,09 → v herbáři je jednotkou stránka (uvnitř skoro hod mincí), navíc pomalá složka (sousední stránky si jsou bližší než vzdálené); dlouhé stránky hvězd a lázní se mění i uvnitř
- **kdo chodí s kým** (korelace odchylek počtů po stránkách, práh 3 sd zamíchané kontroly): hvězdy 11 „společníků“ proti 1 „rivalovi“ (zamíchané 0,1 / 0,2), herbář A 8 / 0 (0,9 / 0,3), lázně 2 / 0 (jen 19 stránek)
- společníci si jsou tvarem podobní: hvězdy `okedy+qokedy`, `chey+chckhy`, `qokeey+okeey`, `okain+qokain`, `ar+okar`, `kain+lkain`; průměrná editační vzdálenost 1,7 (všechny dvojice 3,7), **stejný konec 91 %** (všechny 26 %); nejsilnější rivalové jsou rodiny proti sobě: `okeedy/kain`, `qokain/okeedy`, `qokeedy/kain`
- → po stránkách se nemění obliba jednotlivých slov, ale **celých rodin koncovek** (`-edy`, `-eey`, `-ain`). Šifra s kolísající volbou homofonu by dávala rivaly (slova téhož písmene se vytlačují), ne společníky; na společníky by homofony musely být uspořádané do tvarových rodin a písař by musel držet rodinu po celou stránku

## Která část slova nese stránku (`scripts/part_dispersion.py`)
Slovo = předpona + jádro + koncovka (`core_matching`). Kolísání četnosti nejčastějších hodnot mezi sousedními bloky po 200 slovech, nad šum hodu mincí:
- koncovky: hvězdy `ain` 17 %, `edy` 21 %, `eey` 30 %, `ey` 28 %; herbář A `y` 26 %, `ain` 20 %, `ol` 17 %, `dy` 33 %; lázně `edy` 14 %, `ain` 26 %, `eedy` 36 %
- předpony: `o` 18–30 %, `qo` 7–24 %, `d` 25–43 %
- jádra: `k` 8–28 %, `ch` 3–19 %, `lk` 17–24 %
- → **žádná část slova není rozprostřená rovnoměrně**, takže neprojde ani varianta „písmeno nese jádro, koncovka je volná“
- pozor: odhad informace u veličin s tisíci hodnot (celé slovo, jádro) je nespolehlivý (u herbáře A vyšlo jádro + koncovka > celé slovo, což nejde) — brát jen části s málo hodnotami
- **kalibrace** (prvních 6000 slov, bloky 100 / 400 slov, kolik blok „ví“ o koncovce se 16 hodnotami a o začátku se 7 hodnotami, mbit nad zamíchanou kontrolu; u jazyků koncovka = poslední 2 písmena, začátek = první písmeno):

| text | koncovka /100 | začátek /100 | koncovka /400 | začátek /400 |
|---|---|---|---|---|
| Voynich hvězdy B/3 | 139 | 46 | 90 | 21 |
| Voynich herbář A/1 | 110 | 73 | 57 | 25 |
| Voynich lázně B/2 | 102 | 60 | 52 | 39 |
| generátor gen_a | 21 | −2 | 2 | 2 |
| šifra b1 | 1 | −5 | 9 | −2 |
| Crescenzi (it.) | 56 | 20 | 31 | 9 |
| Herbarium Egerton (lat.) | 78 | 27 | 22 | 1 |
| Macer (lat., verš) | 27 | 7 | 5 | 3 |
| Platearius (lat.) | 52 | 15 | 26 | 8 |
| Macer kastilsky | 36 | 9 | 15 | 6 |
| staročeský herbář | 30 | 11 | 7 | 7 |
| Vertutz de las herbas (okc.) | 62 | 24 | 20 | 8 |
| Ricettario Galante | 30 | 9 | 18 | 10 |

- → Voynichova koncovka i předpona závisí na místě v textu **1,5–4× víc než koncovky a začátky slov ve skutečných herbářích**; oba přeživší kandidáti (text bez obsahu `gen_a`, šifra b1) jsou ploší. V jazyce nese koncovka mluvnici, a ta se s tématem skoro nemění; ve Voynichu se mění „počasí“ koncovek stránku od stránky.

## Počasí sleduje arch, ne pořadí čtení (`scripts/sheet_test.py`)
Složka = stoh přeložených archů. Dva listy jednoho archu ležely písaři na stole spolu, ale ve svázané knize jsou daleko od sebe (první a poslední list složky) a je na nich jiná rostlina. Dvojice stránek uvnitř jedné sekce, jazyka a ruky; vzdálenost 1 = dva vzorky téhož rozdělení (menší = podobnější), u vzácného slovníku kosinus bez 30 nejčastějších typů (větší = podobnější).

| herbář A, písař 1 (95 stránek) | dvojic | koncovky | předpony | častá slova | vzácný slovník |
|---|---|---|---|---|---|
| tentýž list (líc/rub) | 51 | 1,66 | 1,42 | 1,28 | 0,134 |
| tentýž arch, jiný list | 94 | 1,65 | 1,54 | 1,36 | 0,130 |
| sousední list, jiný arch | 118 | 2,15 | 2,51 | 1,53 | 0,098 |
| jinde ve složce | 262 | 2,19 | 2,60 | 1,53 | 0,095 |
| jiná složka | 3940 | 2,31 | 2,49 | 1,70 | 0,090 |

- permutační test (archy ve složce náhodně přiřazené listům, 2000×), „tentýž arch“ proti „jiný arch téže složky“: herbář A koncovky p ≤ 0,0005, předpony ≤ 0,0005, častá slova 0,003, vzácný slovník ≤ 0,0005; hvězdy B/3 (22 stránek, 6 archů) 0,0005 / 0,034 / 0,037 / 0,009; lázně B/2 (19 stránek, 5 archů) 0,0065 / 0,0025 / 0,0185 / 0,005; herbář B a farmacie: málo dvojic, bez síly (p 0,3–1)
- hvězdy: tentýž list 2,35 / tentýž arch 2,69 / sousední list z jiného archu 3,93 / jinde 4,53 (koncovky); lázně 1,99 / 2,37 / 2,81 / 3,21
- strana rozloženého archu nerozhoduje: herbář A stejná strana 1,60 / 1,42 / 1,35 / 0,128, opačné strany 1,70 / 1,66 / 1,36 / 0,131 (n = 47 + 47, v šumu) → jednotka je arch, ne jeho strana
- → **stránky téhož archu si jsou podobné stejně jako líc a rub jednoho listu, sousední listy z jiného archu už ne.** Dřívější „uvnitř listu 1,49 vs přes hranu listu“ je tentýž jev; „stránka má obsahově specifický slovník jako skutečný herbář“ (poslední námitka proti (a) v tabulce hypotéz) tím padá jako doklad obsahu: ten slovník patří archu, tj. kusu pergamenu, který písař popsal najednou, a ne rostlině.
- alternativa, kterou to nevylučuje: text vznikal po arších jako po samostatných čtyřstránkových celcích a dnešní vazba (vložení archů do sebe) je druhotná. I pak ale platí, že dnešní pořadí čtení není pořadí vzniku.
- z paměti, neověřeno: že Currierovy jazyky a ruce jdou po arších, je známé (Currier, Fagin Davis 2020); že podobnost textu jde po arších, mám dojem z fór a z práce o topic modelech (Sterneck, Polish & Bowern 2021) — před tvrzením „nové“ dohledat. Nové je nejspíš až srovnání s listem sousedním ve čtení a kalibrace proti herbářům.

## Kolik knoflíků má počasí (`scripts/sheet_climate.py`)
Profil archu = odmocniny podílů 16 koncovek, 7 předpon a 12 nejčastějších jader; hlavní osy proti stejným slovům rozdaným archům náhodně (200×).
- celý rukopis (50 archů): 1. osa 35× nad šum, nese 52 % kolísání nad šum; jeden konec `-edy`, `-eedy`, jádra `k`, `lk`, `qo-`, druhý `-or`, `-ol`, `d-`, holý konec, `-y` = známý přechod A→B. Archy na ní tvoří plynulou řadu: herbář A (složky A–G) → farmacie a pozdní herbář A (O, Q, S) → herbář B → hvězdy (T) → lázně (M); žádná mezera mezi „A“ a „B“
- uvnitř herbáře A písaře 1 (24 archů): **dvě stejně silné osy** (7× a 9× nad šum, dohromady 61 %) + další 4 kolem 3× nad šum. Osa 1: `-eey`, `-ey`, jádro `che`, bez předpony ↔ `-y`, jádro `kch`, `d-`. Osa 2: jádro `ch`, `-ain`, `-n`, bez předpony ↔ `y-`, `o-`, `-am`, `-al`, `-ar`
- hvězdy (6 archů): 1. osa 17× nad šum, 61 %; lázně (5 archů): 9×, 54 %
- → počasí není jeden posuvník (čas nebo zácvik), ale několik nezávislých; hlavní z nich přes celý rukopis je A→B

## Pozdní herbářové archy patří k farmacii (jednorázově)
Herbář A písaře 1 ve složkách O a Q (f87, f90, f93, f96; 10 stránek) proti ranému herbáři A (složky A–G, 85 stránek) a farmacii A (16 stránek); dvojice z téhož archu vynechány.
- pozdní herbář × farmacie: koncovky 2,17, častá slova 1,52, vzácný slovník 0,117
- pozdní herbář × raný herbář: 2,59, 2,03, 0,060
- raný herbář × farmacie: 2,34, 1,68, 0,069
- → stránka s kresbou rostliny z pozdní složky má slovník farmacie, ne herbáře: **text jde za výrobní dávkou, ne za tím, co je na obrázku**

## Dvě vrstvy slova (stabilní kostra + proměnlivá výplň)? — ne (`scripts/climate_features.py`, `scripts/layers.py`)
- podíl vlastní nejistoty rysu, který vysvětlí stránka (herbář A, 95 stránek): počet `e` před koncovým `(d)y` 9,2 %, `e` za lavicí `ch` 8,7 %, `a`/`o` před koncovým `l`/`r` 6,4 %, `q` před `o` 5,1 %, gallows uvnitř lavice (`ckh` proti `k`) 4,7 %, poslední znak 4,6 %, předpona 4,5 %; nejméně **délka slova 1,3 % a přítomnost gallows 1,1 %**. Hvězdy a lázně stejné pořadí konců žebříčku (gallows 0,6 / 0,9 %, délka 0,6 / 0,5 %)
- → nejvíc se s archem mění drobné pravopisné volby (kolik `e`, `a` nebo `o`, `q` ano/ne), nejmíň hrubý tvar slova
- z toho hypotéza „stabilní kostra ze souhláskových znaků + výplň `e o a y q i` podle nálady archu“. **Neprošla:** kolísání četnosti znaku mezi bloky po 200 slovech nad zamíchaná slova: `o` 11–14 %, `k` 11–13 %, `a` 15–20 %, `ch` 15–22 %, `l` 18–26 %, `d` 18–35 %, `n` 25–33 %, `e` 21–60 %, `s` 38–49 % → nejstabilnější jsou `o` a `k`, ale rovnoměrný není žádný znak
- shlukování 20 nejčastějších hodnot (sousední bloky 200 slov; hod mincí = 1):

| text | celé slovo | kostra (bez e o a y q i) | jen výplň | vzor gallows + lavice |
|---|---|---|---|---|
| Voynich herbář A/1 | 1,53 | 1,51 | 1,81 | 1,68 |
| Voynich hvězdy B/3 | 1,50 | 1,68 | 1,39 | 1,59 |
| Voynich lázně B/2 | 1,72 | 1,69 | 1,57 | 1,45 |
| generátor gen_a | 1,12 | 1,10 | 1,11 | 1,04 |
| šifra b1 | 1,00 | 1,03 | 1,03 | 0,86 |

- kalibrace (10 000 slov; celé slovo / jen souhlásky / jen samohlásky): Crescenzi 1,45 / 1,42 / 1,25; Platearius 1,70 / 1,51 / 1,33; Herbarium Egerton 1,43 / 1,37 / 1,35
- → **žádná vrstva slova se nechová jako rovnoměrný proud**; míra shlukování častých slov sama o sobě je jako ve skutečném textu (1,4–1,7). Co je jiné než v jazyce: mění se *přípony* (viz kalibrace koncovek výše) a jednotkou je arch.

## Síto rozšířeno na 21 faktů (`facts.py`, sdílené míry v `burst.py`, dělení slova v `word_parts.py`)
- `frequent words in bursts` (20 nejčastějších slov, sousední bloky 200): rozsah 1,25–2,0; půlky B 1,62 / 1,35; italština 1,16
- `ending climate (mbit)` (kolik blok 100 slov ví o koncovce nad zamíchanou kontrolu): rozsah 70–200; půlky B 175 / 125; italština 7
- B 21/21 na obou půlkách, italština 2/21
- `gen_a`: 18/21 (padá podíl jednorázových slov 0,52, shluky ~1,1, počasí koncovek ~20); šifra b1 by padala na obou nových

## Generátor s pamětí archu (`scripts/gen_c.py`) — opisování samo nestačí
`gen_a` + každé slovo s pravděpodobností `copy` opsané z náhodného místa téhož „archu“ (1100 slov) a s pravděpodobností `mutate` obměněné (koncovka nebo předpona jiného slova z archu, nebo dopsání od náhodného znaku podle pravidel písma).
- mřížka copy 0,2 / 0,4 / 0,6 × mutate 0,3 / 0,6 × místní slovník ano/ne: **nejvýš 18/21**; shluky 1,03–1,19 (třeba ≥ 1,25), počasí koncovek 9–67 mbit (třeba ≥ 70), podíl jednorázových slov 0,46–0,54 (třeba ≥ 0,58); při copy ≥ 0,4 navíc padá `ch` s předponou (obměna předpon je moc volná)
- → náhodné opisování z celého archu se ředí novými slovy a stav archu neudrží. Voynichův arch má opravdu **jiné nastavení** (parametr), ne jen ozvěnu vlastního začátku. Timm–Schinnerovo vysvětlení „místní podobnost = opisování“ by muselo opisovat mnohem víc a zblízka, a to už dřív vyloučilo opakování ob slovo (ABA 49×).

## Typologie koncovek (nápad RemoteFox, `scripts/ending_typology.py`)
Vzorky po 10 000 slovech z 33 jazykových skupin `data/period` (až 3 na jazyk); koncovka = poslední 1–2 písmena (u Voynichu glyfy), kmen = slovo bez posledního písmene.
- kalibrace: 54 z 82 vzorků má jako nejbližšího souseda vzorek téhož jazyka; dva vzorky jednoho jazyka jsou od sebe 0,6 (medián, v násobcích rozptylu mezi jazyky), různé jazyky 3,2 → míra jazyk zčásti pozná
- Voynich: nejbližší ligurština (texty s odpadlými koncovými samohláskami) 4,4–5,0, italské lékařské texty 4,4–6,2, italština 4,8–6,1 → **dál než typické dva různé jazyky od sebe; mimo rozsah všech 33 skupin**

| | konců na 90 % slov | bitů v posledních 2 znacích | konců na kmen | nejistota konce při známém kmeni | typů se sourozencem |
|---|---|---|---|---|---|
| Voynich A | 23 | 4,54 | 2,92 | 0,91 | 0,41 |
| Voynich B hvězdy | 16 | 3,98 | 2,57 | 0,67 | 0,40 |
| Voynich B ostatní | 14 | 3,80 | 2,23 | 0,50 | 0,34 |
| rozsah jazyků | 44–201 | 5,18–7,42 | 1,35–2,43 | 0,14–0,58 | 0,13–0,30 |
| italština | 70 | 6,20 | 1,99 | 0,49 | 0,28 |
| furlanština | 120 | 6,83 | 2,43 | 0,58 | 0,27 |
| stará čeština | 156 | 7,19 | 1,86 | 0,34 | 0,23 |
| kastilština | 48 | 5,63 | 1,46 | 0,19 | 0,15 |
| střední angličtina | 77 | 6,30 | 1,59 | 0,28 | 0,14 |

- → kombinace **málo různých konců × skoro každý kmen bere skoro každý konec** nemá žádný jazyk: čeština má konců hodně, ale kmen z nich bere pár; Voynich má konců 3–10× míň a kmen jich bere nejvíc ze všech. To je šablona, kde se konec přidává k čemukoli, ne skloňování. Jazyk se takhle určit nedá (a po včerejšku ani nemá: slovo ≠ slovo jazyka), ale je to další číslo mimo rozsah jazyků.
- sada je silně románsko-germánská; chybí turkické, arménština, lidová řečtina, slovanské z Dalmácie, albánština, berberština, maltština, koptština, syrština, ge'ez, maďarština, gruzínština, baskičtina → agent je stahuje (`MANIFEST_mediterranean.md`), pak zopakovat tuhle typologii, zisk slova (`lm_scan.py`) a kalibraci počasí koncovek

## OPRAVA po skenu všech textů (`scripts/burst_scan.py`, `data/burst_scan.tsv`) — RemoteFox: „používej všechny vždycky“
Všech 412 dobových textů ≥ 12 000 slov, prvních 8 000 slov, stejná definice pro jazyky i Voynich (koncovka = poslední 2 znaky, 15 nejčastějších + ostatní; začátek = první znak, 6 + ostatní).

| | shluky | počasí koncovek | počasí začátků | konců na 90 % | konců na kmen |
|---|---|---|---|---|---|
| Voynich herbář A/1 | 1,53 | 143 | 82 | 24 | 3,03 |
| Voynich hvězdy B/3 | 1,46 | 106 | 64 | 15 | 2,47 |
| Voynich lázně B/2 | 1,72 | 91 | 75 | 11 | 1,95 |
| 412 textů: 5 % / medián / 95 % / maximum | 1,04 / 1,31 / 1,79 / 2,78 | 28 / 60 / 126 / 280 | 3 / 17 / 48 / 205 | 38 / 54 / 155 / 206 (minimum 32) | 1,24 / 1,54 / 1,95 / 2,29 |

- **řekla jsem „koncovky se ve Voynichu mění s místem 1,5–4× víc než ve skutečných herbářích“ — to platilo jen pro 8 vybraných textů.** Na celé sadě dosáhne nejnižší Voynichovy skupiny 72 z 412 textů u počasí koncovek, 99 u shluků, 12 u počasí začátků, 9 u obou počasí zároveň. Voynich je v horní části rozdělení (koncovky kolem 80.–97. percentilu, začátky nad 95.), **ne mimo ně**.
- kdo je nahoře: `castilian_propietatibus_rerum` (encyklopedie; 280 / 205), `castilian_libro_cruces` a `castilian_judizios_estrellas` (astrologie), `enhg_landregister_sorau` (pozemková kniha = seznamy), `arabic_razi_mansuri`, `hebrew_ralbag_torah`, Gordoniův *Lilium medicinae* → texty ostře členěné na hesla, tabulky a seznamy. Voynich se v tomhle chová jako **heslovitý nebo seznamový text**, ne jako souvislá próza (medián 60 / 17).
- **co mimo rozsah zůstává:** konců na 90 % slov 11–24 (nejméně ze všech textů 32, kastilské naučné spisy) a u A a hvězd konců na kmen 3,03 a 2,47 (maximum textů 2,29, furlanština); lázně 1,95 jsou v rozsahu (95. percentil)
- shluky častých slov (1,46–1,72) má 99 textů → samo shlukování je běžná vlastnost skutečných textů; proti šifře b1 a `gen_a` to platí dál (oba ~1,0–1,2), ale není to nic nejazykového
- důsledek pro síto: fakt `ending climate` s rozsahem 70–200 odliší Voynich od `gen_a`, b1 a od průměrné prózy, ne od jazyků obecně
- po dotažení nových skupin (`MANIFEST_mediterranean.md`) pustit znovu `burst_scan.py`, `lm_scan.py`, `ending_typology.py`

## Lámání šifer (RemoteFox: „chce to zkusit crackovat ty šifry“)
### 3. 10. 20:48 · Čtení „část slova = písmeno“ (rozvláčná šifra s více tvary na písmeno, mezery jsou výplň)
Slovo = předpona + jádro + koncovka, každá neprázdná část je jeden znak šifry → slovo nese 2–3 písmena. `chunks.py` dřív vyloučil jen variantu s jednou pevnou skupinou na písmeno a mezerami = hranicemi slov.
- řádově sedí: B 1220 typů částí, 5,5 bitu na část (písmena jazyků 3,85–4,66 při 22–41 typech); 2,4 části na slovo
- vazba sousedních částí (40 nejčastějších + ostatní, nad zamíchané): B 1,37 / 0,60 / 0,30 bitu na vzdálenost 1 / 2 / 3, A 1,12 / 0,42 / 0,17; písmena ve 40 jazykových skupinách (včetně nově stažených: baskičtina, berberština, koptština, staroslověnština, syrština) 0,28–0,93 / 0,09–0,33 / 0,03–0,13 → surově je vazba silnější než u písmen kteréhokoli jazyka, což by šifra s více tvary neuměla (ta vazbu jen ředí)
- většinu ale dělá samo střídání předpona → jádro → koncovka. **S pevným typem dvojice:** B 0,36 / 0,05 / 0,035, A 0,29 / 0,04 / 0,035 → vzdálenost 1 na dolním okraji jazyků (hebrejština 0,28, arabština 0,36), vzdálenost 2 pod všemi (nejméně 0,087) = obraz „písmena zředěná mnoha tvary“ → **nerovností se to vyloučit nedá**
- proti: uvnitř slova je vazba 2–4× silnější než přes mezeru (B jádro → koncovka 0,60, předpona → jádro 0,26; koncovka → předpona dalšího slova 0,15, koncovka → jádro 0,16); u písmen s mezerami jako výplní by byla všude stejná
- útok: `scripts/parts_hmm.py` (skrytá písmena jazyka s pevnými přechody, učí se jen „která část zapisuje které písmeno“; kontroly: jazyk pozpátku, `gen_a`; kalibrace: italština zašifrovaná inventářem částí B, i s 30 % nul) — výsledky níž
- **1. běh `parts_hmm.py` (bez znalosti typu části) — NEPLATNÝ, past:** kalibrační šifra z italštiny dala italštinu poslední (+0,40; MHG +0,51, stará čeština +0,49, kastilština +0,46), dopředu ≈ pozpátku; Voynich B +0,53…+0,73, A +0,49…+0,64, `gen_a` +0,59…+0,68. Model vydělává na rytmu předpona → jádro → koncovka, který sedne na rytmus souhlásek a samohlásek každého jazyka. Stejná past u čtení po glyfech (Voynich i `gen_a` +0,42…+0,65 u všech jazyků, simulace jen +0,07…+0,11). Čtení po slovech tuhle past nemá: simulace italština první (+0,159, latina +0,152), s 30 % nul −0,02…−0,05 (slepé, jako včera), Voynich B +0,004…+0,041, A a `gen_a` záporné.
- oprava: typ části dostane model zadarmo, učí se P(tvar | písmeno, typ části)
- **2. běh `parts_hmm.py` (typ části daný modelu zadarmo):** kalibrační šifra z italštiny +0,035…+0,044 u všech 6 jazyků (italština +0,040, vyčnívá jen rozdílem dopředu − pozpátku +0,024 proti +0,009…+0,011); s 30 % nul −0,004…+0,002 (slepé). Voynich B +0,149…+0,194, A +0,126…+0,156, `gen_a` +0,138…+0,170; dopředu − pozpátku u Voynichu −0,023…+0,026 (šum) → **vazby mezi částmi slova jsou stejné jako u textu bez obsahu se stejnými pravidly stavby slova; stopa písmen žádná.** Síla metody při ~1200 tvarech na 21 písmen je malá, takže to čtení nevylučuje; říká, že nic nad stavbu slova tam vidět není.

### 3. 10. 20:48 · Co šifra po písmenech nemůže skrýt: součet tvarů jednoho písmene je rovnoměrný (`scripts/stable_classes.py`) — METODA NEKALIBROVANÁ
- myšlenka: ať má písmeno jakkoli mnoho tvarů a ať obliba mezi nimi po arších jakkoli kolísá, součet jejich počtů v bloku sleduje stálou četnost písmene → mezi počty symbolů musí být tolik „tichých směrů“, kolik je písmen
- 1. běh (40 nejčastějších symbolů + ostatní): neplatný, sloučení zbytku do „ostatní“ skupiny roztrhá; vzorky jazyků slepené z více děl nemají rovnoměrná ani písmena
- 2. běh (jen vyčerpávající sady: koncovka a předpona každého slova; jednotlivé texty): kalibrační šifra s 21 písmeny dala podle přísného kritéria (pořadí proti pořadí) 5 tichých směrů ze 49, podle volného (uvnitř pásma šumu) 34 → **počet skupin se takhle spolehlivě určit nedá**
- co drží bez ohledu na kritérium: nejtišší směry Voynichových koncovek kolísají 1,2–2,0× nad zamíchanou kontrolu (předpon 1,5–1,9×), u šifry s kolísajícími tvary 0,5–1,1×, u `gen_a` 1,0–1,2×; písmena 449 jednotlivých textů: medián 72 % tichých směrů (přísně), nikdy ≤ 10 %; poslední písmena slov týchž textů: medián 0 %
- → Voynichovy koncovky a předpony se chovají jako konce a začátky slov skutečných textů, ne jako součty tvarů písmen

## Úklid dokumentů (RemoteFox: „menší set dokumentů“)
- kořen: `README.md` (mapa), `KARTA.md` (krátký výstup pro člověka); `docs/FAKTA.md` (všechna měření), `docs/HYPOTEZY.md`, `docs/JAZYKY.md` (generuje `scripts/corpus_table.py`), `docs/log.md`; rešerše v `docs/reserse/`, starší lidské texty v `docs/vystupy/`, překonané v `docs/archiv/`
- nové jazykové skupiny (agent, `data/period/MANIFEST_mediterranean.md`): 53 textů, 17 skupin — kumánština, stará turečtina, arménština, lidová řečtina, Dioskoridés, chorvatština, staroslověnština, albánština, stará maďarština, maltština a berberština (moderní náhrady), koptština, syrština, ge'ez, gruzínština, baskičtina, sicilština; celkem 51 skupin, 618 textů, 34,7 mil. slov
- `scripts/sieve_scan.py`: celé síto 21 faktů na každý text (RemoteFox: „chová se nějaký jazyk takhle?“) — výsledky níž

## Skeny přes rozšířený korpus (450 textů ≥ 12 000 slov, 48 skupin se vzorkem)
- `burst_scan.py`: shluky 5 % / medián / 95 % / maximum 1,05 / 1,31 / 1,80 / 2,78 (Voynich 1,46–1,72; dosáhne 113 textů); počasí koncovek 29 / 62 / 126 / 280 (Voynich 91–143; 80 textů); počasí začátků 3 / 17 / 48 / 205 (Voynich 64–82; 12 textů); konců na 90 % slov nejméně 30 (lidová řečtina, Machairas), medián 56 (Voynich 11–24 → **pořád mimo**); konců na kmen nejvýš 2,39 (staroslověnský žaltář), 95 % 2,00 (Voynich A 3,03, hvězdy 2,47 mimo; lázně 1,95 uvnitř)
- nové skupiny, počasí koncovek / konců na 90 % / konců na kmen: turečtina 96 / 72 / 1,57; arménština 50 / 101 / 1,49; lidová řečtina 106 / 34 / 1,52; chorvatština 78 / 83 / 2,32; staroslověnština 58 / 96 / 2,25; albánština 38 / 63 / 1,55; maďarština 69 / 58 / 1,57; berberština 72 / 64 / 1,30; koptština 74 / 111 / 1,36; syrština 84 / 89 / 1,81; ge'ez 77 / 814 / 2,00; gruzínština 136 / 57 / 1,26; baskičtina 75 / 52 / 1,35; sicilština 58 / 44 / 1,82; maltština (moderní věty) 36 / 112 / 1,51
- `ending_typology.py`: 83 ze 120 vzorků najde svůj jazyk; Voynich nejblíž ligurština 3,4–4,4, sicilština 3,2–4,3, italština 3,8–5,5 (dva vzorky jednoho jazyka 0,4, různé jazyky 2,7) → mimo všech 48 skupin
- vazba sousedních písmen ve 44 skupinách beze změny rozsahu (0,28–0,93)
- `lm_scan.py` a `sieve_scan.py` (celé síto na každý text) ještě běží

## Je mezera něco jiného? (RemoteFox) — `scripts/space_info.py`
- smazat mezery a vracet je jen podle 2 glyfů vlevo a 2 vpravo (učeno na sudých blocích řádků, zkoušeno na lichých)
- Voynich: mezer 20–23 % spár; přesnost 94,1 % (herbář A), 96,1 % (hvězdy), 96,5 % (lázně) proti 77–80 % u „vždy žádná mezera“; okolí odstraní 68 / 78 / 80 % nejistoty mezery; `gen_a` 78 %
- 450 textů: 5 % 42 %, medián 58 %, 95 % 65 %, maximum 83 % (kastilské astronomické tabulky); nad 70 %: šachová a astrologická pojednání, pozemková kniha, kuchařka
- → mezera je ve Voynichu určená okolními znaky víc než ve všech textech kromě jednoho; „slovo“ je z velké části vedlejší produkt pravidel písma (kde smí který znak stát). Zbylých 4–6 % mezer z okolí určit nejde.

## Je gallows oddělovač? (RemoteFox: „to H je tam podezřele často“) — `scripts/gallows_split.py`
- mezery zahozené, glyfy řádku řezané před každým gallows (podíl gallows 12 % glyfů): B 14 287 kusů, 6 521 typů, 85 % jednorázových, 7,3 glyfu, zisk tříd 0,223, **zisk kusu 0,000**; A 0,001; s gallows vypuštěným 0,000; řez před `ch` / `d` 0,000
- kalibrace: 450 textů se smazanými mezerami, řez před písmenem se stejným podílem: zisk kusu 5 % 0,018, medián 0,094, 95 % 0,349; u nuly jen žalmy v ge'ez a několik veršovaných textů (0,001–0,008)
- → kusy mezi gallows na sebe nenavazují o nic víc než slova mezi mezerami; gallows se v tom neliší od jiného stejně častého znaku
- poznámka k „reverznímu p“ (EVA `y`, tvar 9): v latinských rukopisech je znak tvaru 9 zkratka — na začátku slova *con-/com-*, na konci *-us*; ve Voynichu stojí `y` na konci slova v 87 % a jako předsazený znak na začátku řádku. Z paměti, neověřeno v literatuře; že Voynichovy znaky vycházejí z latinských zkratek, je známý postřeh.

## Celé síto na každém skutečném textu (`scripts/sieve_scan.py`) — „chová se takhle nějaký jazyk?“
- 450 textů, 18 obecných faktů (bez tří o Voynichových glyfech): minimum 1, medián 4, **maximum 8** (perský *Kifāya-yi Manṣūrī*); rozdělení 1: 13, 2: 35, 3: 89, 4: 123, 5: 101, 6: 63, 7: 25, 8: 1
- 0 z 450 textů v rozsahu Voynichu: bity na znak, pevnost pozic, zisk slova; 7 textů: poslední znak / slovo jako prediktor; 8: Zipfův poměr top 20
- zisk slova v téhle verzi (23 000 slov, třída podle Voynichova pravidla): texty 5 % 0,082, medián 0,234
- nové skupiny: ge'ez 7, albánština 7, arménština 7 (lékařský Heratsi), berberština 6, koptština 6, syrština 5, turečtina 4, maďarština 4, chorvatština 4, staroslověnština 4, sicilština 4, baskičtina 3, gruzínština 2
- výhrady v `FAKTA.md` oddíl M
- RemoteFox: „přijde mi pořád nejpravděpodobnější, že je to nějaký jazyk, co je pro nás hodně exotický“ → agent stahuje jednoslabičné tónové jazyky (čínština v pinyinu, vietnamština), sanskrt se sandhi, keltské jazyky s mutacemi (velština, irština, kornština), mandžuštinu, mongolštinu, nahuatl, esperanto, romštinu, havajštinu a další → `MANIFEST_exotic.md`; pak všechny skeny znovu
- RemoteFox: naivní člověk by vyrobil text „buď moc, nebo málo náhodný“ → do hypotéz jako podmínka pro (a): generátor musí být naučitelný postup, ne jen něco, co projde sítem (Gaskell & Bowern: hranici jako Voynich B mají 3 z 35 lidí, každý jiným trikem)
- `lm_scan.py` přes rozšířený korpus hotov (`data/lm_scan.tsv`): 450 textů, 48 skupin, zisk slova minimum 0.031 (Philobiblon), 5 % 0.083, medián 0.239; Voynich 0,003–0,005. Nové skupiny (rozsah): albanian 0.228–0.517; armenian 0.104–0.295; basque 0.256–0.622; berber 0.358–0.467; coptic 0.490–0.490; croatian 0.042–0.120; geez 0.106–0.129; georgian 0.456–0.456; greek 0.162–0.222; greekvern 0.342–0.397; hungarian 0.109–0.562; maltese 0.107–0.217; ocs 0.125–0.375; sicilian 0.231–0.231; syriac 0.554–0.554; turkish 0.777–1.080

## „Když tam není informace, musí to být moc nebo málo náhodné“ (RemoteFox) — `scripts/human_randomness.py`
- okna 150 slov, medián přes okna: podíl různých slov / podíl jednorázových / nejčastější slovo / totéž slovo dvakrát po sobě / opakované dvojice / bity na slovo
- Voynich herbář A 0,673 / 0,790 / 0,067 / 0,013 / 0,027 / 6,31; hvězdy 0,720 / 0,796 / 0,053 / 0,007 / 0,027 / 6,48; lázně 0,567 / 0,718 / 0,073 / 0,013 / 0,067 / 5,96
- 481 skutečných textů (5 % / medián / 95 %): různá slova 0,567 / 0,673 / 0,817; opakované dvojice 0,023 / 0,074 / 0,185; totéž slovo dvakrát 0 / 0 / 0
- 36 lidí (Gaskell & Bowern): různá slova 0,513 / 0,813 / 0,977 (jednotlivci 0,47–0,98); opakované dvojice 0 / 0,027 / 0,201 → typický člověk vymýšlí pořád nová slova (náhodnější než text), menšina se opakuje; v pásmu skutečných textů 16 z 36
- `gen_a` 0,707 / 0,800 / 0,067; B zamíchaný přes celý text 0,720 (dvojice 0,000)
- → Voynich leží bohatostí slovníku přesně tam, kde skutečné texty, ve všech třech sekcích; lidé z hlavy se rozptylují na obě strany. Tahle míra sama improvizaci nevylučuje (16 z 36 lidí se trefí), ale dohromady se švem mezi slovy (úroveň B jen 3 z 35) a s tím, že pět písařů drží stejné hodnoty, mluví pro naučený postup. Totéž slovo dvakrát po sobě: Voynich 0,7–1,3 %, skutečné texty skoro nikdy.

## Šifry RemoteFox „z hlavy“ proti sítu (`scripts/j_cipher.py`)
- RemoteFox: „pseudorandom měním encoding jednoho písmena na dvě jiná, 2–3 kandidáti pro všechno a házím si v hlavě kostkou … nebo padding, 1:1 jedno písmeno, za které narvu random druhé“; ptá se, jestli to udělá koncovky a ovlivňování
- italština (Crescenzi) a latina (Platearius), 23 000 slov, 18 obecných faktů; Voynich B 18/18
- prostý text 5 / 3; dvojznaky k = 2: 2 / 4; k = 3: 3 / 4; k = 3 se setrvačností ruky (70 % vezme kód začínající naposled napsaným znakem): 3 / 3; výplň: 4 / 4
- co šifra umí: zisk slova 0,40–0,60 → 0,000–0,012 (návaznost slov zmizí, jako ve Voynichu); pevnost pozic 0,63–0,68 → 0,78–0,83 (Voynich 0,80)
- co rozbije: každé slovo má desítky zápisů → entropie slov 11,4–13,4 bitu (Voynich 8,9), hapaxy 0,87–0,95, typů/tokenů 0,57–0,83, top 10 jen 3–14 %; slova 2× delší, rozptyl délky 5,5; bity na znak 3,0–3,4 (1,89)
- šev mezi slovy: 0,01–0,06; se setrvačností 0,11–0,13 (Voynich 0,24; jazyk 0,09–0,13) → lidská „kostka“ část švu vyrobí, celý ne; koncovky nevzniknou
- → náhodná volba po písmenech a malý opakující se slovník se vylučují: buď se volí náhodně (a slova se neopakují), nebo se slova opakují (a pak volba není po písmenech náhodná). Voynich slova opakuje jako běžný text → jednotka, kterou se volí, je slovo nebo jeho velká část, ne písmeno.

## Šifry „z hlavy“ postavené na slotech slova (`scripts/head_ciphers.py`)
RemoteFox: „vymysli různé podobné šifry … něco co děláš v hlavě rychle, jedna dvě operace, jedna tabulka co není úplně giga … a když víme to o těch koncovkách, tak to na to vztáhnout“.
- stavba: slovo = jádro + koncovka, oba sloty z malé tabulky převzaté z Voynichu B (i-tá nejčastější jednotka podkladu → i-té nejčastější jádro / koncovka); `qo-/o-` před gallows podle konce předchozího slova; italština (Crescenzi) a latina (Platearius), 23 000 slov výstupu, 9 slov na řádek
- **bez volnosti** (text / seznam = slova zamíchaná po 300 / každé třetí slovo výplň), faktů z 21 · bity na slovo · zisk slova · konců na kmen · šev:
  - dvojice písmen: 8 · 7,65–7,70 · 0,59–0,65 (seznam 0,45–0,57; výplň 0,10–0,13) · 1,6 · 0,07–0,12
  - slabika: 8–10 · 7,5–7,7 · 0,63–0,78 (seznam 0,51–0,59; výplň 0,13–0,18) · 1,76–1,86 · 0,04–0,10
  - první + poslední písmeno: 8–13 · 6,6–7,2 · 0,11–0,19 (seznam 0,001–0,002; výplň 0,02–0,03) · 1,4–1,5 · 0,05–0,07
  - první dvě + poslední: 10–13 · 8,14 (it.) / **8,91 (lat.)** · 0,31–0,34 (seznam 0,000–0,001) · 1,2–1,5 · 0,04–0,08
  - souhlásky + poslední samohláska: 11–13 · 8,9–9,6 · 0,37–0,42 (seznam 0,000) · 1,0–1,3 · 0,05–0,07
- společné díry: šev (Voynich 0,24), podíl jednorázových slov, konců na kmen (Voynich 2,23)
- **s volnou koncovkou** („kostka“ jen v koncovce: hodnota určí jednu z 5 tříd, v každé 3 koncovky, bere se ta, která líp navazuje na začátek dalšího slova, β = 3; obliba koncovek přelosovaná po 1100 slovech):
  - první dvě + poslední nad seznamem: italština **16/21** (zisk slova 0,000, zisk tříd 0,206, šev 0,34, 9,40 bitu, konců na 90 % 11, na kmen 1,62, jednorázových 0,34), latina 14/21 (9,82 bitu — mimo rozsah)
  - první + poslední nad seznamem: 15 / 14; souhlásky + samohláska 13 / 12; dvojice a slabiky 11–12 (zisk slova 0,11–0,21 zůstává)
  - nad souvislým textem zisk slova 0,03–0,21 → neprojde
- co ještě padá u nejlepší: podíl jednorázových slov (0,34 proti ≥ 0,58), vazba přes konec řádku (volba koncovky hledí i přes zalomení — chyba simulace, opravit), pokrytí top 10, ABA, shluky častých slov; zisk tříd 0,17–0,29 je nad Voynichem (0,098)
- výhrady: tabulky jsou z Voynichu, takže tvar slov sedí zadarmo; „seznam“ je jen zamíchaný text; parametry (5 tříd, 3 volby, β) jsem nezkoušela ladit a nesmí se ladit proti týmž faktům bez kontroly na neladěných rysech
- → pracovní obraz uvnitř rámce „šifrovaný jazyk“: **heslovitý podklad + zkratka slova do dvou slotů (začátek → jádro, konec → třída koncovky) + volná koncovka volená podle návaznosti**. Čtení je ztrátové (z koncovky zbyde třída), čte ho ten, kdo ví, o čem text je.

## Čemu odpovídají vlastnosti textu? Čísla (`scripts/numerals.py`)
- RemoteFox: „pokud tohle víme, co tomu odpovídá?“ → `VLASTNOSTI.md` v kořeni (20 vlastností)
- text z čísel psaných římskými číslicemi (23 000 čísel, 9 na řádek): libovolná čísla do 3000 / čísla s rozsahem měněným po 300 slovech / dny a stupně: 7 / 7 / 5 z 18
- trefí: bity na znak 2,01 / 2,01 / 1,79 (Voynich 1,89; žádný ze 450 textů), konců na 90 % slov 9 / 10 / 8 (14), konců na kmen 2,18 / 1,96 / 1,61 (2,23), zisk slova 0,000, bitů na slovo 8,67 / 9,26 / 7,10
- netrefí: pevnost pozic 0,52–0,61 (znaky i, x, c stojí kdekoli), šev 0,00, jednorázová slova 0,00–0,48, rozptyl délky slova 1,8–2,4
- → právě ty tři vlastnosti, které nemá žádný jazyk (předvídatelné znaky, málo konců na každém kmeni, žádná návaznost), má zápis čísel: slovo složené ze slotů, každý slot z malé sady, položky na sobě nezávislé. Neříká to, že Voynich jsou čísla, ale že jeho slova jsou stavěná jako *notace* (kód ze slotů), ne jako hláskový zápis.

## Exotické jazyky (agent, `data/period/MANIFEST_exotic.md`) — „jazyk, co je pro nás hodně exotický“ (RemoteFox)
- 59 textů ve 37 skupinách, 5,8 mil. slov: klasická čínština (pinyin, tón jako písmeno; herbář a lékařství), vietnamština (Telex), tibetština (Wylie), sanskrt se sandhi, páli, tamilština, střední velština, irština (herbář 1415), manština, bretonština, kornština, gaelština, mongolština, mandžuština, nahuatl, korejština, malajština, havajština, maorština, romština, svahilština, zulu, xhosa, joruba, hauština, amharština, kečuánština, tagalog, telugština, kannadština, litevština, finština, estonština, stará severština, gótština, stará angličtina; nepovedlo se: japonština, čagatajština, grónština
- esperanto staženo jako kontrola pravidelné stavby slova; RemoteFox: „esperanto ne, to je moderní blbost“ → přesunuto do `data/controls/`, mezi jazyky se nepočítá (zisk slova 0,12–0,22, konců na 90 % 53–54, na kmen 1,4–1,5 — Voynichu se nepodobá)
- **zisk slova** (`lm_scan.py`, 503 textů bez esperanta): nové minimum sanskrtský *Aṣṭāṅgahṛdaya* 0,020 (verš, sandhi a složeniny → skoro každé slovo jedinečné), pak Philobiblon 0,031; Voynich 0,003–0,005. Čínština 0,23–0,75, vietnamština 0,36–0,74, tibetština 0,37–1,07, velština 0,22, irština 0,25–0,47, sanskrt 0,020–0,19, páli 0,30–1,06, mongolština 0,60, havajština 0,46, zulu 0,84
- **koncovky** (`burst_scan.py`): konců na 90 % slov — čínština 19–21 (**první texty uvnitř Voynichova rozsahu 11–24**), páli 26–27, kečuánština a telugština 27, joruba a havajština 29; konců na kmen — čínština 2,20–2,35 (Voynich B 1,95–2,47, A 3,03), vietnamština 1,67–2,13, tibetština 1,65–1,94, irština 1,39–1,93
- **mezera daná okolím** (`space_info.py`): čínština 88–89 % (nad Voynichem 68–80 %), vietnamština 78–80 %, tibetština 61–75 %
- **typologie konců** (`ending_typology.py`, 85 skupin, 175 z 222 vzorků najde svůj jazyk): Voynich B nejblíž sicilština 2,7–3,3, ligurština 2,9, tibetština 3,3–3,4; A ligurština 3,5, vietnamština 3,9, čínština 3,9 (dva vzorky jednoho jazyka 0,3, různé jazyky 2,4) → pořád mimo
- **řez před častým písmenem bez mezer** (`gallows_split.py`, 505 textů): 5 % 0,018, medián 0,098 — beze změny
- → jednoslabičné jazyky zapsané po slabikách mají stavbu „slova“ jako Voynich (slot začátek + slot konec, málo konců na každém začátku, mezery předvídatelné). Tím se potvrzuje, že Voynichovo slovo vypadá jako **slabika nebo kód ze dvou slotů**. Návaznost ale mají silnou jako každý jazyk, takže samy Voynich nevysvětlí. Keltské mutace a sanskrtské sandhi šev jako Voynich nedělají (šev v sítu doplnit po doběhnutí `sieve_scan.py`).
- `sieve_scan.py` spadl na dělení nulou ve faktu „opakované dvojice“ (text bez jediné opakované dvojice po zamíchání) → opraveno ve `facts.py`, běží znovu

## Síto na 503 textech včetně exotických (`sieve_scan.py`, po opravě dělení nulou)
- 18 obecných faktů: minimum 1, medián 4, maximum **9** (bretonská kázání 1906); 8: irský herbář 1415 (*Materia medica* Tadhga Ó Cuinn), perský *Kifāya*; rozdělení 1: 14, 2: 37, 3: 98, 4: 131, 5: 116, 6: 74, 7: 30, 8: 2, 9: 1
- **OPRAVA „nemá žádný text“:** informace na znak v rozsahu Voynichu mají 3 texty z 503 — klasická čínština po slabikách (2,11–2,15); pevnost pozic ≥ 0,75 má 16 textů (čínština 0,96, vietnamština 0,80, sanskrt 0,81). Na 450 hláskových textech to bylo 0 a 0.
- čínština: 7 z 18; šev 0,012–0,020, vazba uvnitř řádku 3–26 mbit, zisk slova 0,23–0,73 → slabiky mají správný tvar, ale žádné pravidlo na švu a silnou návaznost
- šev (0,15–0,45) má 118 textů: velština (Mabinogion) 0,34 a 263 mbit, irský herbář 0,16 a 130 mbit, sanskrt (Vágbhata) 0,50 a 467 mbit, tibetština (Vinaja) 0,25 a 243 mbit
- poslední znak / slovo jako prediktor začátku dalšího slova (Voynich 1,38; rozsah 1,05–3): sanskrt 11,1 (sandhi řídí hláska a slova se skoro neopakují), velština 0,42, irština 0,28, tibetština 0,59, čínština 0,05–0,10 → **typ Voynichova švu („rozhoduje znak, ne slovo“) má z jazyků jen sanskrtské sandhi**; keltská mutace je spouštěná slovem (to už ukázala kalibrace na Anonimo Romano)
- → mozaika: stavbu slova má čínština, šev sanskrt, nulovou návaznost nikdo; žádný text nemá dvě z toho najednou

## Dobové texty z „neznámých slov“ (agent, `data/controls/magic/MANIFEST_magic.md`; `scripts/small_texts.py`)
- kandidát „čemu odpovídají vlastnosti“: magické modlitby a seznamy jmen (bez vět, jména s pár koncovkami, jednotlivá slova u obrázků)
- žánr dává málo textu: nad 2 000 slov jen Liber Iuratus Honorii (3 646; modlitby z neznámých slov + seznamy andělů), Deeův Liber Loagaeth 1583 (5 250; nespolehlivé dělení slov), Trithemiova Steganographia 1499 (2 247; „zaříkání“ jsou krycí text šifry) a plný latinský text Ars notoria (17 182, z 96 % běžná latina); samotná neznámá slova Ars notoria 653; ostatní pod 1 300. Texty se obsahově překrývají (Iuratus ⊃ Ars notoria, Raziel; Lemegeton = jména ze Steganographie). Uloženo mimo sadu jazyků v `data/controls/magic/`.
- prvních 2 000 slov; Voynich B (11 oken) medián / A (5 oken) medián / 646 textů medián (5–95 %) / Iuratus / Steganographia / Loagaeth:
  - bity na znak 1,91 / 2,13 / 3,08 (2,87–3,45) / 3,32 / 3,10 / 3,26
  - pevnost pozic 0,80 / 0,78 / 0,63 (0,58–0,71) / 0,73 / 0,74 / 0,64
  - různých slov 0,35 / 0,37 / 0,37 (0,26–0,57) / 0,96 / 0,80 / 0,80
  - konců na 90 % slov 14 / 22 / 53 (34–121) / 59 / 45 / 80
  - konců na kmen 2,12 / 2,68 / 1,52 (1,19–1,98) / 3,00 / 1,66 / 5,57 (u textů, kde se skoro nic neopakuje, je tahle míra na pár kmenech — nevěřit)
  - šev 0,224 / 0,126 / 0,094 (0,035–0,246) / 0,035 / 0,073 / 0,040
- → texty z vymyšlených nebo zkomolených slov se Voynichu nepodobají: znaky běžné, skoro žádné slovo se neopakuje, šev žádný. Stejný obraz jako u lidí píšících nesmysly (vymýšlejí pořád nová slova). Voynich slova opakuje jako běžný text → **jeho slova nejsou jednorázové výtvory, ale kusy ze zásoby**.

## Noční blok 1. 10. (RemoteFox: „pokračuj jak chceš … dokud se někam nedostaneme“)
### 3. 10. 20:48 · Skutečné seznamy a víc zápisů téhož slova
- zisk slova u seznamových a tabulkových textů (`lm_scan.tsv`): algorismus 0,129, *Alphita* 0,154, Dioskoridés 0,222, městské právo 0,268, *Libro de las cruces* 0,310, kuchařky 0,348–0,560, čínský herbář 0,409, pozemková kniha 0,429, irský herbář 0,472, *Libros del saber de astronomía* 0,599 → hypotéza „seznam“ drží jen pro náhodné pořadí položek
- `homophone_scan.py` (503 textů, K zápisů na slovo losovaných u každého výskytu; okno 8,4–9,6 bitu a zisk ≤ 0,025): K = 1 / 4 / 8 / 16 → v okně 0 / 0 / 0 / 0 textů; medián bitů 9,42 / 11,08 / 11,83 / 12,48, medián zisku 0,411 / 0,058 / 0,015 / 0,003. Texty pod 9,6 bitu při K = 4: maorština 0,139, havajština 0,187, *Libro de las cruces* 0,598 — chudý slovník znamená silnou návaznost.
### 3. 10. 20:48 · Popisky a text (`label_links.py`)
- 35 stránek s popisky i textem, 462 popisků; výskyt slova z popisku na 1000 slov textu, vlastní stránka / stránky téhož archu / zbytek sekce:
  - farmacie A (15 stránek, 239 slov): přesně 1,20 / 1,32 / 1,40 (p 0,59); bez předpony 2,74 / 2,56 / 2,76; do jedné editace 11,5 / 11,1 / 10,5
  - lázně B (11 stránek, 118 slov): přesně 3,86 / 3,08 / 3,23 (**p 0,006**); bez předpony 12,7 / 12,0 / 10,2 (p 0,42); do jedné editace 22,8 / 23,6 / 21,3
  - vše (33 stránek, 447 slov): 2,03 / 1,80 / 1,95 (p 0,16)
- 60 % slov popisků je někde v textu, 16 % na vlastní stránce, 24 % na stránce téhož archu; vzácné shody jsou skoro vždy jinde (z 16 nejvzácnějších ve farmacii jen 2 na vlastní stránce)
### 3. 10. 20:48 · Volnost koncovky (G8) a čísla
- podíl nejistoty posledního znaku, který zbyde po známém zbytku slova: Voynich 23–33 %; 503 textů 4 % / 8,5 % / 16 % (5 % / medián / 95 %), maximum mimo čínštinu 22 % (janovské rýmy); čínština 40–50 %, vietnamština 12–20 %, tibetština 10–18 %; římské číslice 49 %
### 3. 10. 20:48 · Koncovka podle toho, co následuje (`pausal_endings.py`) — RemoteFox: „stejná slova vyjdou různě“
- tabulka v `FAKTA.md` D16; popisky a konce řádků mají společné: víc `-y`, bez koncovky a `-dy`, skoro žádné `-ey/-eey`, míň `-ain`; `-am` jen na konci řádku
- přepisy na úrovni téhož jádra: popisky `ey → ∅` +0,152 bitu (B), `eey → ∅` +0,120 (A); konce řádků B nic (≤ +0,009), A `l → am` +0,054, `eey → am` +0,051; kalibrace 503 textů nejvýš +0,009
- → změna na konci řádku není prostá záměna jedné koncovky za druhou u téhož jádra; u popisků částečně ano (`-ey/-eey` odpadá)
### 3. 10. 20:48 · Jak přísný je šev (`seam_rule.py`) — RemoteFox: „je to vždycky? statisticky významné? jak časté?“
- B, 20 606 dvojic uvnitř řádků: první znak dalšího slova uhodnu ve 25,4 % (vždy nejčastější), s posledním znakem předchozího 33,6 %, se dvěma znaky 34,2 %, s celou koncovkou 34,0 %
- tvar předpony u jader na gallows (bez / `o-` / `qo-` = 16 / 40 / 44 %): 44,0 % → 59,0 % (poslední znak) → 59,6 % (koncovka); s jádrem 57,8 %, s pozicí v řádku 56,4 %, s tvarem předchozího slova 57,0 %; samotné jádro 45,6 %
- A, 9 674 dvojic: první znak 29,8 → 29,5 %; předpona 40,9 → 48,5–51,6 %
- 503 textů (řádky po 10 slovech): poslední písmeno přidá medián 1,2 bodu, 95 % 4,9, maximum 14,9 (*Libro de las formas e imágenes*), tamilština 11,6, sanskrt 9,8–11,4, *Libro de las cruces* 10,5, pozemková kniha 9,8 → B (+8,2 bodu) je nad 95 % textů, A (−0,3) pod mediánem
- → šev je velmi spolehlivě nad náhodou a týká se skoro každé dvojice slov, ale je to sklon: 40 % tvarů předpony neurčí nic z toho, co umíme měřit
### 3. 10. 20:48 · Rešerše literatury (agent, `docs/reserse/literatura_2026-10-01.md`)
- známé: arch jako jednotka (Layfield & Davis 2026; Zandbergen; Stolfi 1999), přechod A→B (Zandbergen; Parisel 2026b má skokový přepínač `cho/che`), slova jako slabiky (Stolfi 2002; proti Rozanova & Temerev), mezery z okolí (Rozanova & Temerev), popisky (Zandbergen 2026, Ponzi 2016)
- nové: test gallows jako oddělovače; test zkratky „začátek + třída konce“ na úrovni slov; kalibrace na 503 textech
- zapsáno do `FAKTA.md` oddíl O; `scripts/rare_stream.py` (obsah jen ve vzácných slovech?) ještě běží

### 3. 10. 20:48 · Obsah jen ve vzácných slovech? (`rare_stream.py`) — ne
- bez 50 nejčastějších typů (zbyde 52–56 % slov): zisk slova B 0,000, A 0,000; opakované dvojice 1,84× / 1,94× nad zamíchané po 300 slovech; sousedé do jedné editace 1,7× / 1,9×
- bez 200 nejčastějších (zbyde 29–31 %): zisk 0,000; opakované dvojice 1,20× / 1,50×; blízcí sousedé 2,8× / 2,7×
- 503 textů bez 50 / 200 nejčastějších: zisk slova 5 % 0,037 / 0,011, medián 0,145 / 0,065; opakované dvojice 5 % 5,9× / 14,5×, medián 10× / 33×; blízcí sousedé medián 1,0× / 1,8×
- jen 50 nejčastějších typů: zisk slova Voynich 0,005 (texty 5 % 0,002, medián 0,016 → Voynich uvnitř); jen 200: 0,003–0,005 (texty 5 % 0,033 → pod)
- → obsahová slova skutečných textů tvoří ustálené dvojice řádově častěji; Voynichova vzácná slova ne
### 3. 10. 20:48 · Ověření z rešerše
- H5 po složkách herbáře A písaře 1 (stejný arch / jiný arch téže složky; koncovky, předpony, častá slova, vzácný slovník; p koncovky, p vzácný slovník z 2000 permutací): A 1,77 1,91 1,45 0,110 / 2,39 2,56 1,48 0,082 (0,037; 0,029); B 0,94 1,18 0,97 0,126 / 1,37 1,52 1,22 0,118 (0,018; 0,41); C 1,65 1,48 1,16 0,141 / 2,66 3,04 1,58 0,101 (0,012; 0,012); D 1,75 … / 1,97 … (0,14; 0,26); E (0,32; 0,32); F (0,67; 0,33); G 1,67 / 2,44 (0,066; 0,13) → směr 7 ze 7 u koncovek i vzácného slovníku
- `cho/che` po stránkách: histogram podílu `che` v 10 pásmech 14 15 31 20 13 12 12 23 34 31; uvnitř archu se podíl liší o medián 0,17, u 5 z 50 archů o víc než 0,4
### 3. 10. 20:48 · Má pořadí slov směr? (`order_asymmetry.py`)
- dvojic různých slov viděných spolu aspoň 4×: B 652, A 240; asymetrie nad férovou minci B 0,176, A 0,138; zamíchané v řádku −0,013 / −0,023; `gen_a` 0,095; texty 5 % 0,434, medián 0,586, minimum 0,373 (čínský *Shiji*)
- dvojice do jedné editace: B 0,122, A 0,103, `gen_a` 0,055; směr změn o jeden znak B 0,086, A 0,063, `gen_a` 0,029, zamíchané −0,02 až −0,04
- nejjednosměrnější dvojice B: `or ain` 64/3, `s ain` 41/3, `r ain` 31/1, `ar ain` 36/4, `ol chedy` 46/11, `ain kain` 31/5, `chedy keey` 45/16, `kain chckhy` 55/23, `kal chedy` 59/26; A: `s ain` 24/0, `chol dain` 49/13, `kol dain` 24/8 a dalších 9 dvojic s `dain` na druhém místě
- změny o jeden znak B: `ch→k` 109/62, `−d` 87/58, `+k` 72/50, `−e` 112/91
### 3. 10. 20:48 · Řádek jako záznam s políčky? (`line_fields.py`) — ne
- informace místa v řádku o vnitřních slovech (60 nejčastějších + ostatní), od začátku / od konce řádku, mbit nad zamíchaný vnitřek: hvězdy 20,5 ± 2,3 / 8,2 ± 2,5; herbář A 17,1 ± 4,7 / 9,4 ± 3,9; lázně 6,5 ± 5,5 / 1,1 ± 3,8; `gen_a` −0,4 ± 0,9; první znak 18–26 (hvězdy, herbář A), koncovka 4–13, délka 0–5

### 3. 10. 20:48 · Generátor bez obsahu s nastavením po arších (`scripts/gen_d.py`)
- `gen_a` + (1) po 1100 slovech přelosovaná obliba každé koncovky a každého prvního znaku jádra (lognormální, šířka `taste`), kandidát přijat úměrně oblibě; (2) s pravděpodobností `fresh` nové slovo z pravidel písma, dlouhé aspoň `long` znaků; (3) zásoba 3000 slov se Zipfovým exponentem `zipf`
- kolo 1 (taste × fresh): taste 0,6 → 20/21 (padá jen podíl jednorázových slov 0,50); taste 1,0–1,4 přestřelí počasí koncovek (278–356 mbit) a oslabí šev
- kolo 2 (+ zipf, long): hapaxy projdou při zipf 1,05, fresh 0,11, long 6, ale pokrytí top 10 vyjde 0,30; při zipf 0,9 chybí hapaxům 0,015
- kolo 3: **taste 0,6, fresh 0,11, zipf 0,95, long 6 → 21/21**; sousední nastavení 18–20
- 8 semínek: 21, 21, 20, 20, 20, 19, 19, 19; hranice: hapaxy 0,565–0,576 (≥ 0,58), shluky 1,19–1,20 (≥ 1,25), jednou top 10 0,289
- neladěné míry, Voynich B / `gen_a` / `gen_d`: zisk tříd 0,098 / 0,038 / 0,030; konců na 90 % 14 / 14 / 13; konců na kmen 2,23 / 2,33 / 2,19; volnost koncovky 23 / 27 / 23 %; asymetrie pořadí 0,175 / 0,090 / 0,083; mezery z okolí 79 / 81 / 83 %; různých slov v okně 0,67 / 0,69 / 0,67; totéž slovo dvakrát 1,3 / 0,7 / 1,3 %; `-y` uprostřed / na konci řádku 10 → 20 % / 11 → 10 % / 9 → 9 %; `-am` na konci 15 / 2 / 2 %; délka hapaxů 6,0 / 6,5 / 6,8
- zbytkový směr: bez slov o 1–2 znacích asymetrie B 0,110, A 0,113, `gen_d` 0,060; jen slova ≥ 4 znaky B 0,085, A 0,050, `gen_d` 0,040; zisk tříd B 0,057 → 0,026, `gen_d` 0,025 → 0,005 → polovinu rozdílu dělají rozdělené kousky slov (`s ain`, `or ain`), zbytek silnější šev
- výhrada: tři kola ladění proti týmž 21 faktům; nezávislá je jen kontrola na neladěných mírách (6 z 9 sedí)
- → text bez obsahu jde postavit ze čtyř přísad: pravidla stavby slova, zásoba oblíbených slov + průběžná tvorba nových, navazování přes šev, nastavení po arších. Co model nemá a Voynich ano: tvary slov na konci řádku a u popisků, rozdělené kousky, zdobné iniciály.

## Páry rostlin přes skeny (RemoteFox: „zkus ty páry rostlin přes skeny“)
- staženo 11 farmaceutických snímků ve velikosti až 15 Mpx (`scripts/plants/hires.py` → `data/scans/hires/`; server má strop 16 Mpx, dvoustrany jdou zmenšené); výřezy `scripts/plants/view.py`
- čtení popisků na skenu jde: EVA `ch` = dvojité „c“ s příčkou, `k` = gallows, `8` = `d`, `9` = `y`; ověřeno na řádcích, kde přepis a mřížka sedí
- z 14 párů s popiskem „odvozeno“: 9 potvrzeno, 1 opraven (#28: `chokaro` místo `darcheor`), 3 doplněny (#18 `ofaldo`, #19 `sorory`/`okol`, #26 `sodar`), 1 neurčen (#36 na f101v); silný pár #8 (`chokam` → f48v) potvrzen; u rostlin #203–#206 na f102 popisky nejsou
- `scripts/plants/label_test.py` (128 herbářových stránek; pořadí stránky rostliny podle nejmenší normalizované editační vzdálenosti popisku ke slovům stránky; 0,5 = bez vztahu; 20 000 permutací):
  - silné (5): psaný tvar 0,206 (p 0,005), bez předpony 0,333 (p 0,080), jen jádro 0,402 (p 0,22); jednotlivě koldarod 0,33, odalydary 0,08, loralody 0,10, daseky 0,37, chokam 0,15
  - slabé (24): 0,515 / 0,477 / 0,525; ověřené na skenu (13): 0,490 / 0,437 / 0,475; podle tagu (11): 0,544 / 0,524 / 0,584
  - vše (29): 0,461 (p 0,21)
- kontrola archem: ostatní popisky z téže farmaceutické stránky proti stránce rostliny: 0,63, 0,62, 0,57, 0,44, 0,40 (průměr 0,532); vlastní popisky 0,206; p 0,003
- proti stránkám téhož herbářového archu (vzdálenost vlastní stránky / ostatních): koldarod 0,50 / 0,50 0,50 0,38; odalydary 0,44 / 0,56 0,67 0,22; loralody 0,38 / 0,62 0,50 0,62; daseky 0,50 / 0,50 ×3; chokam 0,20 / 0,40 0,40 0,20
- vzácnost nejbližších slov: `dalory`, `qolody`, `ckheeky` jediný výskyt v celém textu; `daror` 3×; `okam` (po sloučení `k/t`) 74×, na 25 ze 128 herbářových stránek
- obrazoví kandidáti (26, montáže): žádný nový pár, o kterém bych byla přesvědčená
- → náznak z původních čtyř párů trvá a kontrolu archem ustál; nový nezávislý pár jde stejným směrem, ale stojí na častém slově; slabé páry neukazují nic (buď to nejsou tytéž rostliny, nebo vztah neexistuje). **Rozhodnuté to není** — na to je potřeba víc párů, na kterých se shodne víc lidí (Knowlesova tabulka ~108 párů s hodnocením není veřejná).
### 3. 10. 20:48 · Končí herbářová stránka „jménem“? — ne (jen tvar slova o samotě)
- podnět: slova podobná popiskům silných párů stojí ke konci stránky a jsou jednorázová (`dalory` poslední slovo f23r, `qolody` ř. 11/13 f19r, `daror` ř. 8/10 f18v)
- podíl jednorázových slov podle místa (128 herbářových stránek): první slovo stránky 44,5 % (iniciála), poslední slovo stránky 26,4 %, poslední slovo jiných řádků 18,9 %, první slovo jiných řádků 13,9 %, vnitřní slova 8–9 %
- vzdálenost k nejbližšímu farmaceutickému popisku (202 popisků o 4+ znacích), jednorázová slova o 4+ znacích: poslední slovo stránky 0,314 (n = 29), jiná vnitřní jednorázová slova 0,362 (p 0,005) — ALE proti jednorázovým posledním slovům jiných řádků 0,337 (p 0,12); proti popiskům jiných sekcí 0,278 vs 0,301 (p 0,11)
- → rozdíl dělá hlavně to, že slova na konci řádku a popisky sdílejí tvar „o samotě“ (D16); poslední slovo stránky se popiskům nepodobá průkazně víc než poslední slova jiných řádků

## Popisky v lázních (RemoteFox: „zkus ty popisky vody a ingrediencí v lázních“) — `scripts/balneo_labels.py`
- přepis ZL rozlišuje v sekci B popisky `Ln` (63 lokusů, postavy) a `Lt` (47, trubky a voda); ověřeno na skenu f84r: sedm popisků nad skupinami postav v nádrži je `Ln`, `ololal` u výtoku vody vlevo je `Lt`
- profil (postavy / trubky): začíná na `o` 55 / 70 %, na `d` 22 / 13 %; konec `-y` 56 / 41 %, `-l` 20 / 35 %; délka 4,83 / 5,57; nikdy v textu 16 / 33 %; typický počet výskytů v textu 11 / 2; dvouslovných 3 / 15 %
- druh z tvaru (naivní Bayes na předponě, začátku jádra, koncovce, posledním znaku, `e`, délce; jedna stránka vždy vynechána): 46,6 %; druhy zamíchané uvnitř stránek: průměr 48,5 %, 95 % 58,5 %; p 0,66 → **druh věci z popisku nepoznám**
- jednotlivé rysy (22 testů): `o-` na začátku −0,16 (p 0,040), ostatní p 0,12–1,0
- slova u obou druhů: darol, okain, okal, okaly, okchdy, okedy, okol, ykedy (8; zamícháno 5,6; p pro „tak málo nebo méně“ 0,97 → žádné oddělení slovníků)
- popisky na víc stránkách jsou nejčastější slova textu: `okedy` (f75v, f77r, f82v, f84r), `okain` (4 stránky), `okol`, `okchdy` (3)
- vazba na text vlastní stránky podle druhu (výskyt na 1000 slov; vlastní / téhož archu / zbytek sekce; permutace uvnitř archu): postavy 3,39 / 2,20 / 2,39, poměr 1,54, p 0,003; trubky 4,40 / 4,13 / 4,22, poměr 1,07, p 0,112; oba druhy 1,25, p 0,003
- popisky po sekcích (mezi 100 nejčastějšími slovy sekce / nikdy v textu / typický počet v textu): lázně 31 % / 24 % / 8; farmacie 16 % / 49 % / 1; zodiak 19 % / 37 % / 2; kosmologie 22 % / 35 % / 3; astro 18 % / 40 % / 2; náhodné slovo textu je mezi 100 nejčastějšími v 55–72 %
- → popisky v lázních nevypadají jako jména věcí: postava a trubka dostávají tatáž běžná slova. Popisky postav se ale opakují v textu své stránky víc, než dá arch → buď text mluví o tom, co je u postav napsáno, nebo se popisky braly ze slov, která se na stránce zrovna psala. Směr z textu určit nejde.
- vazba podle vzácnosti slova (vlastní stránka / stránky téhož archu, na 1000 slov): postavy — vzácná (≤ 5× v textu, 24 slov) 0,00 / 0,08, žádné na vlastní stránce; střední (6–49×, 24) 1,17 / 0,67; častá (≥ 50×, 16) 11,8 / 7,7; trubky — vzácná (29) 0,11 / 0,03, jen 3 % na vlastní stránce; střední 0,56 / 1,18; častá 16,3 / 14,9
- → signál u postav dělají běžná slova, která jsou na té stránce zrovna častější; vzácné popisky (ty, které by vypadaly jako jména) se v textu vlastní stránky nevyskytují vůbec. To sedí na „popisek = slovo z toho, co se na stránce zrovna psalo“, ne na „text zmiňuje jméno z popisku“.

## Jeden systém pro pět písařů? Pravidla po rukách (`scripts/hands.py`)
- skupiny: ruka 1 (A, 10 481 slov), ruka 2 (B, 10 806), ruka 3 (A 750, B 10 908), ruka 4 (bez určení, 503), ruka 5 (B, 873)
- společné: `q` na začátku slova 99,2 / 99,3 / 98,0 / 99,6 / 100 / 100 %; `n` na konci 99,0 / 99,0 / 97,5 / 98,7 / 100 / 100 %; slova se dvěma gallows 1,1 / 0,9 / 0,7 / 1,2 / 0,8 / 2,5 %; začátek řádku na `y/s/d` 36 / 40 / 40 / 44 / 52 / 39 % (uvnitř 22 / 13 / 16 / 6 / 22 / 20 %)
- podle ruky: bity na znak 2,16 / 1,87 / 2,02 / 1,95 / 2,20 / 2,06; konců na 90 % slov 23 / 13 / 14 / 16 / 19 / 18; konců na kmen 2,95 / 2,15 / 2,48 / 2,56 / 2,64 / 2,09
- šev: `qo-` po `-y` / po jiném konci 14 / 6 %, 32 / 6 %, 20 / 10 %, 31 / 8 %, 11 / 3 %, 16 / 5 %; zisk přesnosti odhadu začátku slova +0,0 / +10,9 / +7,2 / +7,5 / +2,9 / +0,0 bodu → **šev mají silný ruce 2 a 3, ruce 1 a 5 skoro žádný** (v míře „kolik pomůže hádat“; sklon `qo-` po `-y` mají všichni 2–4×)
- konec řádku: `-am` 6,3 / 11,5 / 21,2 / 19,5 / 20,0 / 18,1 % (uvnitř 0,5–2,5 %)
- stránka začíná gallows `p`: 47 / 57 / 0 / 43 / 0 / 86 %
- volné varianty: `t` mezi `k` a `t` 41 / 33 / 37 / 35 / 42 / 35 %; `sh` mezi `ch` a `sh` 32 / 44 / 35 / 29 / 37 / 40 %; `aiin` mezi `ain` a `aiin` 84 / 61 / 79 / 64 / 80 / 81 %
- → jádro písma (kde smí který znak stát, stavba slova, značka řádku) je u všech stejné; síla švu, zkratka na konci řádku a volné varianty jsou věc ruky. Ruka 3 má svůj šev i své `-am` v A i v B. Text tedy písaři sami tvořili (nebo měl každý svou předlohu); kdyby opisovali jednu předlohu, šel by styl za předlohou, ne za rukou.
- RemoteFox: „hlavně proč … na podvod prostě uděláš random shit, to v tý době nikdo nepozná“ → struktura nebyla potřeba k oklamání; je vedlejší produkt způsobu vzniku

## Analýzy po rukách (`scripts/hands_full.py`) — RemoteFox: „kde je ruka 4, udělej ty analýzy po rukách“
- kolik kdo napsal (stránek; slov v odstavcích / v kruzích a paprscích / v popiscích): ruka 1: 113; 10 481 / 173 / 273 (herbář 7 967, farmacie 2 306; A). Ruka 2: 46; 10 806 / 187 / 135 (lázně 6 240, herbář 2 351, text 1 782; B). Ruka 3: 33; 11 703 / 0 / 5 (hvězdy 11 126, herbář 577; B 10 908, A 750). Ruka 4: 27; 540 / 2 331 / 699 (kosmologie 1 197, zodiak 947, astro 727; převážně bez určení A/B). Ruka 5: 7; 873 / 0 / 52 (herbář 579, text 294; B)
- z 52 archů s textem píše 50 jedna ruka; dvě ruce na archu H1 (1+5) a N1 (2+4)
- síto B (21 faktů) na rukách v plné velikosti: ruka 1 16/21 (šev 0,136, shoda koncovek 1,136, vazba uvnitř řádku 139 mbit, Zipfův poměr 0,72, `qok` po `-y` 0,32); ruka 2 21/21; ruka 3 20/21 (vazba přes konec řádku 48 mbit — text hvězd/receptů zčásti pokračuje přes zalomení)
- společné všem třem velkým rukám: zisk slova 0,002–0,003; shluky 1,40–1,70; počasí koncovek 149–168; hapaxy 0,65–0,67; opakované dvojice 1,24–1,37; ABA 1,8–2,4
- zisk tříd 0,036 / 0,071 / 0,086; volnost koncovky 33 / 23 / 27 %; konců na kmen 2,95 / 2,15 / 2,57
- okna 500 slov (medián; rozsah): bity na znak 2,05 (1,94–2,12) / 1,70 (1,52–2,01) / 1,87 (1,64–2,04) / 2,11 (1,89–2,21) / 2,00; pevnost 0,78 / 0,80 / 0,80 / 0,76 / 0,79; různých slov 0,53 / 0,43 / 0,54 / 0,60 / 0,61; konců na 90 % 20 / 11 / 14 / 19 / 19; konců na kmen 2,43 / 1,68 / 2,00 / 2,64 / 1,90; šev 0,12 / 0,23 / 0,25 / 0,14 / 0,16
- → dvě skupiny rukou: 2 a 3 (silný šev, málo koncovek, předvídatelnější znaky) a 1, 4, 5 (slabý šev, víc koncovek). Ruka 5 se počítá k B, ale švem a počtem koncovek patří k ruce 1; ruka 4 (kruhové texty) taky. Hlavní výsledky (žádná návaznost slov, shluky, počasí, pevná místa znaků) platí u každé ruky zvlášť.

## Jsou data v koncovkách? (`scripts/ending_channel.py`) — RemoteFox: „a nejsou ty data teda v koncovkách nějak?“
- proud koncovek (jedna na slovo, 16 koncovek + „žádná“), zisk z předchozí koncovky, held-out, v bitech na koncovku; v závorce totéž po zamíchání slov v řádku: ruka 1 0,014 (−0,015), ruka 2 0,028 (−0,007), ruka 3 0,008 (−0,022), ruce 4+5 −0,063 (−0,076; málo dat). Ob jedno: −0,018 až −0,024, stejně jako zamíchané (ruka 2 −0,023 proti −0,051).
- kalibrace, 503 textů: proud písmen textu 5 % 0,366, medián 0,675, minimum 0,223; proud posledních písmen slov (gramatická shoda) medián 0,039, 95 % 0,163, zamíchaný medián −0,037
- → pořadí koncovek nese nad zamíchaný řádek asi 0,03 bitu; proud písmen jakéhokoli z 503 textů nejméně 0,22. Je to i míň než běžná gramatická shoda konců slov v jazycích (medián rozdílu 0,08).
- kapacita: koncovka sama 3,4–3,7 bitu na slovo; když je známý zbytek slova, zbývá held-out nejvýš 2,7–2,9 bitu (horní mez; dřívější odhad na častých kmenech G8 je 23–33 %, tj. asi 0,8–1,2 bitu). Sloupce „+ první znak dalšího slova“ a „+ arch“ vyšly held-out výš než bez nich (řídká tabulka), takže neříkají nic.
- → místo v koncovkách je (řádově jedno písmeno na jedno až čtyři slova), ale co v něm je, nemá žádné pořadí. Zpráva psaná písmeno po písmenu, slabika po slabice ani číslice po číslici tak nevypadá. Zbývá jen zpráva předem rozmíchaná klíčem (pak by nešla poznat z principu) — a proti ní stojí, že koncovky jdou za archem, za rukou a za tím, jestli za slovem něco následuje (H4, D16, H11).

## Přeskakování slov (`scripts/word_distance.py`) — RemoteFox: „zkoušela jsi přeskakovat slova? každý druhý… kde je ta souvislost“
- held-out zisk z celého slova o 1 / 2 / 3 / 4 / 6 / 8 / 12 míst zpět, nad stránku se zamíchanými slovy (bity na slovo): ruka 1 0,025 / 0,001 / 0,003 / −0,002 / −0,001 / 0,003 / 0,001; ruka 2 0,047 / 0,004 / 0,003 / 0,000 / 0,001 / 0,003 / 0,001; ruka 3 0,021 / 0,002 / −0,002 / −0,001 / 0,002 / −0,001 / −0,001
- 517 textů (10 000 slov, „stránky“ po 150): medián 0,201 / 0,070 / 0,030 / 0,015 / 0,007 / 0,004 / 0,002; 5 % 0,075 / 0,018 / 0,005 / 0,002 / 0,000
- → u Voynichu je všechno na vzdálenosti 1 (šev) a od vzdálenosti 2 nic; texty doznívají postupně přes 3–4 slova. Proud každého druhého nebo třetího slova tedy návaznost nemá. Na vzdálenosti 2 je Voynich pod 5 % textů.
- sloupec „page“ (zamíchaná stránka sama) je u všeho záporný — tahle míra stránkový efekt nevidí; ten je změřený jinde (shluky, počasí koncovek).

## Katalog částí (`scripts/part_catalog.py` → `docs/KATALOG.md`)
- 34 315 slov odstavců A+B; 7 předpon (včetně žádné), 16 koncovek + žádná, 2 219 různých jader, z toho 1 469 jednou
- polovinu slov pokryjí 4 jádra (`k` 6 514, prázdné 5 572, `ch` 4 039, `kch` 1 317), 80 % 51 jader, 90 % 195
- mřížka předpona × koncovka (112 políček): u `k` obsazeno 74, u prázdného jádra 73, u `ch` 68, u `kch` 56
- předpona a koncovka nejsou nezávislé: `d`+`ain` 2,2×, `o`+`l` 2,7×, `o`+`r` 2,2×, `qo`+`eedy` 2,5×, `s`+`n` 3,9×; `d`+`edy` 0,4×, `d`+`eedy` 0,2×
- A proti B: `edy` 0,1 % → 12,2 %, `eedy` 0,1 % → 5,1 %, `ol` 13,2 % → 4,7 %, `or` 9,1 % → 2,7 %, `qo` 9,5 % → 17,5 %, `d` 14,6 % → 6,6 %; jádro `lk` 6 → 580

## „Attention“ po částech slova (`scripts/part_attention.py`) — RemoteFox: „analýzu s attention po všech třech částech“
- pro každou dvojici (část dřívějšího slova → část tohoto slova) held-out zisk nad stránku se zamíchanými slovy, vzdálenosti 1–4; řez předpona / jádro / koncovka a hrubý řez první znak / prostředek / poslední dva (ten i na 517 textech)
- vzdálenost 1, řez Voynich (ruce 1 / 2 / 3): koncovka → předpona 0,028 / 0,114 / 0,090; koncovka → jádro 0,043 / 0,071 / 0,069; koncovka → koncovka 0,022 / 0,024 / 0,024; jádro → předpona 0,006 / 0,066 / 0,050; jádro → jádro 0,025 / 0,049 / 0,051; celý řádek „předpona → cokoli“ −0,006 až 0,013
- vzdálenosti 2, 3, 4: všech 81 políček mezi −0,020 a 0,017, tj. šum
- hrubý řez, vzdálenost 1: poslední dva → první 0,144 / 0,248 / 0,228 (texty 5 % 0,093, medián 0,208, 95 % 0,430 → šev je silou v rozsahu jazyků); poslední dva → poslední dva 0,033 / 0,052 / 0,068 (texty 5 % 0,152, medián 0,322 → pod všemi); první → první 0,03–0,05 (texty medián 0,080, 5 % 0,028); první → poslední dva 0,010–0,019 (texty 5 % 0,065)
- texty na vzdálenosti 2: medián 0,024–0,103 ve všech políčkách, na vzdálenosti 3 0,011–0,042; Voynich nula
- uvnitř slova: předpona → koncovka 0,11 / 0,11 / 0,04 bitu, jádro → koncovka 0,83–0,87; hrubý řez první → poslední dva 0,27 / 0,28 / 0,18 (texty 5 % 0,68, medián 1,25). Začátek a konec téhož slova jsou skoro nezávislé, v textech nikdy. Pozor: v textech dělají část té vazby krátká slova, kde první znak a poslední dva jsou skoro celé slovo.
- → jediná vazba mezi slovy vede z konce slova (koncovka, u rukou 2 a 3 i jádro) do začátku hned dalšího slova. Shoda koncovek sousedů, která je v jazycích nejsilnější políčko, je u Voynichu nejslabší ze všech textů. Od vzdálenosti 2 nic v žádné části.

## Čtení očima (`scripts/reading_files.py`, `docs/pozorovani/`) — RemoteFox: „ať ti subagenti použijou oči… nechci výstup gramatiky, chci ty pozorování“
- první pokus (čtyři slepé vzorky v přeházené abecedě, `scripts/agent_samples.py`, pravidla počítaná v Pythonu) RemoteFox zastavuje jako další statistiku; doběhly dva: latinský herbář agent rozluštil a přečetl, Voynich B poznal a vazbu našel jen na švu. Zbylé dva zastaveny.
- druhý pokus: sedm čtenářů, každý jeden díl v syrové EVA (asi 6 000 slov), jen čtení, pozorování s adresami řádků → `docs/pozorovani/cast_1.md` až `cast_7.md`, souhrn `docs/pozorovani/SOUHRN.md`. Namátkou ověřeno 30 citovaných řádků, všechny sedí.
- všech sedm nezávisle: písmeno navíc před prvním slovem řádku; `p/f` nahromaděné v prvním řádku odstavce; `-m` na konci řádku (v A i uvnitř); „barva“ stránky nebo úseku při nezměněné hlavičce
- víc čtenářů: koncovku neřídí sousední slovo, u téhož kmene se v jednom řádku vystřídá řada koncovek; ozvěna (slovo a vedle totéž bez začátku); řetězy dvojčat lišících se jedním písmenem; popisek je běžné slovo textu téže stránky; popisky skoro bez `qo-`; plovoucí `l/r/s` s nestálou mezerou; zlomy uprostřed stránky
- jen jeden čtenář, k ověření: pořadí začátků řádků na stránce (`p/f/t/k`, pak `d`, pak `qo`); `-edy` = `-ed` + vyměnitelný konec; `-aiin` + `shey` jako začátek řádku v receptech; opakovaný sled `qokal otal otam` na konci řádku
- vada: díl 6 neměl ve čtecím souboru mezery mezi odstavci (hvězdy/recepty) — opravit v `reading_files.py`

## První písmena řádků: abeceda nebo číslování? (`scripts/line_initials.py`) — RemoteFox: „nevypadne z toho abeceda? číslování typu 1. nebo a, b, c“
- odstavce podle značky `<%>` v přepisu (740 odstavců, 3 390 dalších řádků); `reading_files.py` opraven stejně (díl 6 měl odstavce slité)
- první řádek odstavce začíná `p` 45 %, `t` 23 %, `k` 11 %, `f` 4 % (uvnitř řádku začíná slovo na `p` 0 %, `t` 2 %, `k` 4 %)
- další řádky začínají skoro jen šesti znaky: `o s d y q t`; proti začátkům slov uvnitř řádku je navíc `y` (16–20 % proti 4 %), `d` (15–26 % proti 9 %), `s` (13–21 % proti 12 %), chybí `ch` (3–5 % proti 18 %)
- druhý řádek: `d` 26 %, `o` 23 %, `y` 20 %, `q` jen 6 %; od třetího řádku `q` 16–21 %
- číslování A (značka se v seznamu neopakuje): různých prvních znaků v odstavci o 6+ řádcích 4,49 (A) a 4,38 (B), po zamíchání řádků napříč textem 4,63 a 4,73 → znaky se v odstavci opakují stejně jako náhodně, spíš víc
- sousední řádky se stejným prvním znakem: A 6,7 % (zamíchané 15,3 %, 95 % zamíchání 13,0–17,5), B 11,6 % (14,9 %, 13,1–16,6)
- zisk z prvního znaku předchozího řádku: A 0,117 bitu (zamíchané v odstavci −0,061), B −0,001 (−0,075)
- přechody (násobek nezávislé volby) A: `o`→`o` 0,1 (4 případy), `q`→`q` 0,1 (2), `q`→`t` 0,1, `o`→`q` 2,1, `q`→`ch` 2,9, `y`→`q` 0,4, `y`→`o` 1,6, `y`→`d` 1,6; B: `q`→`q` 0,3, `q`→`ch` 3,5, `o`→`o` 0,7
- → abeceda ani číslování to není (šest znaků, opakují se, druhý řádek nemá pevný znak). Je tam ale svislé pravidlo: řádek nezačíná stejně jako řádek nad ním (`o` pod `o`, `q` pod `q` skoro nikdy v A), po `o` chodí `q`. Kalibrace na textech není (texty v `data/period` nemají řádky rukopisu); jestli je to známé z literatury, neověřeno.

## Písmeno navíc na začátku řádku, zvlášť od slova pod ním (`scripts/extra_letter.py`) — RemoteFox: „zkus to písmeno navíc zvlášť“
- slovo čtu jako „písmeno + základ“, když je základ bez prvního znaku uvnitř řádků častější než celé slovo (a je tam aspoň 3×). Totéž kritérium uvnitř řádku dá 28–34 % (tolik vznikne samo), na konci řádku 32 %, u prvního slova řádku 49–56 % → asi pětina až čtvrtina prvních slov řádků má písmeno navíc
- která písmena: první řádek odstavce `p` 50 %, `t` 27 %, `k` 9 %; další řádky `y` 22 %, `s` 20 %, `d` 16 %, `t` 11 %, `q` 9 %, `o` 8 %
- písmeno se řídí tím, co následuje: před `t` je to `y` v 93 %, před `k` `y` 76 %, před `l` `o` 84 %, před `a` `s` 52 %, před `sh` `d` 43 % / `y` 29 %, před `ch` `y` 35 % / `d` 28 %, před `o` `s` 29 % / `q` 27 %. První znak základu dává o písmenu 0,59 (A) a 0,76 (B) bitu; první znak řádku nad ním 0,10 (A) a 0,03 (B) nad zamíchané; poslední znak řádku nad ním nic
- svislé vyhýbání: stejné písmeno navíc ve dvou řádcích pod sebou A 8,2 % (zamíchané 15,2 %, 95 % 11,3–19,4), B 17,0 % (16,2 %) → jen v A. První znak slova, když ani jeden řádek písmeno nemá: A 6,2 % (18,9 %), B 8,5 % (16,9 %) → v obou. První znak základu celkem: A 16,3 % (17,3 %), B 12,2 % (13,2 %) → nic
- → vyhýbání se týká toho, co je na začátku řádku vidět (ať je to písmeno navíc, nebo holé slovo), ne slova pod písmenem. Písmeno samo se vybírá podle začátku slova, ke kterému se lepí.

## Paralelní místa (`scripts/parallels.py` → `docs/PARALELY.md`) — RemoteFox: „tahle struktura slov je tady a pak se opakuje tady, akorát se změnilo tohle“
- zarovnání okolí všech dvojic výskytů vzácných slov (2–12×), váha = vzácnost shodných slov
- míst s vahou ≥ 26: text 32, stránky se zamíchanými slovy 7; ≥ 28: 14 proti 1; ≥ 30: 7 proti 1; ≥ 20: 208 proti 128
- nejdelší doslovně shodný běh: 3 slova (4 místa: `okeol ockhey chol` f99r.48 = f104v.3; `daiin cthy schey` f3r.3 = f32r.13; …), 2 slova 57 míst; čtyři stejná slova za sebou se dvakrát nenajdou
- z prvních 220 míst je 209 na různých stránkách; oddíly: recepty–recepty 57, herbář–herbář 34, lázně–lázně 32, lázně–recepty 24
- kalibrace na textech zatím chybí (latinský herbář má formule o 7 slovech 13×) — doplnit `parallels` na korpus

## Popisky zodiaku jako čísla?
- prstence popisků v pořadí: v jednom prstenci se popisky opakují (`okaly` 3× a `okal` 2× na f72r2, `otaly` 2× na f73r, `oteody` a `ykey` 2× na f73v), žádný postup „o jedna“ → dny ani stupně to nejsou

## První pokus se sub-agenty na slepých vzorcích (doplněk)
- vzorek latiny v přeházené abecedě agent rozluštil sám jako prostou záměnu a četl (Platearius, „calidum est et siccum in secundo gradu“) — tedy: kdyby Voynich byla prostá záměna známého jazyka, agent ji přečte. Voynich ve stejném přestrojení nepřečetl.

## Noc 2. 10. — zadání RemoteFox: předpokládat normální jazyk, hledat transformaci proveditelnou z hlavy; statistika jen jako unittest; práce do 8:00, ráno update

## První slovo herbářové stránky jako jméno rostliny? (skeny)
- 128 herbářových stránek, první slovo: 79 jich je v celém textu jednou; všechna začínají na `p/t/k/f` (značka odstavce), základ bez prvního znaku se jinde vyskytuje u 73
- opakovaná první slova: `pchor` f19r, f21r, f52v; `kooiin` f2v, f29v; `podaiin` f54r, f55r; `tshor` f15r, f53v. Na skenech: `pchor` stojí nad třemi zcela různými rostlinami, `kooiin` nad leknínem (f2v) a nad jinou rostlinou (f29v), `podaiin` nad dvěma různými → opakované první slovo není jméno rostliny. Častá první slova (`tar` 41×, `tchedy` 34×, `tchy` 27×, `tor` 22×) jsou běžná slova textu.

## Akrostich: zpráva v prvních znacích řádků? (`scripts/acrostic.py`)
- sloupec prvních znaků řádků (řádky 2+ odstavce), pořadí = zisk z předchozího znaku nad zamíchanou stránku: A 0,169 (1 323 řádků, 7 znaků na 95 %, 2,89 bitu), B 0,077 (1 999 řádků)
- 297 textů, proud písmen zúžený na stejný počet tříd a stejnou délku: 5 % 0,053, medián 0,154, 95 % 0,305 (A); 0,073 / 0,182 / 0,328 (B). První písmena řádků obyčejného textu (každé 9. slovo): −0,058 / −0,001 / 0,061
- poslední znak řádku: A 0,003, B 0,015 (nic); první znak odstavce: A 0,026, B −0,069 (nic); druhý znak řádku: A 0,044, B 0,006
- rozlišení od zvyku: vzdálenost 2: A −0,052 (řádky 3+: −0,049), B 0,017–0,024; vzdálenost 3: A 0,030 / −0,034, B 0,058–0,060. Písmena textů (10 tříd): vzdálenost 2 5 % −0,021, medián 0,062; vzdálenost 3 medián 0,026. Simulace samotného zvyku „nezačni jako řádek nad tebou“: 0,037 na vzdálenosti 1, 0,001 na 2
- → A: silné pravidlo o jeden řádek (víc než pouhé vyhýbání: `o`→`q`, `q`→`ch`, `y`→`o/d`), ob řádek nic → ne proud písmen, akrostich v A padá. B: slabší na 1, nenulové na 2 a 3; malé, možná poloha řádku v odstavci — neuzavřeno.

## Tři lingvisté: pokus o gramatiku (`docs/gramatika/herbar_ruka1.md`, `lazne_ruka2.md`, `recepty_ruka3.md`)
- zadání: čtení očima, postoj „je to jazyk“, slovní druhy, tvary, šablony, 30+ rozebraných řádků, pravidla s protipříklady; tři kapitoly nezávisle
- všichni tři stejně: tvarosloví ano (slovo = pevné pořadí přihrádek plněných nezávisle; tabulky kmen × začátek × koncovka skoro nebo úplně plné; žádné nepravidelné slovo), skladba ne (slovosled nic nerozlišuje, žádná třída nemá vlastní koncovky, žádná stálá funkční slova, žádné formule herbáře/receptu)
- všichni tři: volbu koncovky neřídí sousedé, ale stránka; tvar závisí na místě v řádku písma (`p/f` v prvním řádku odstavce i uvnitř slov: `qotchody` ↔ `qopcheody`; `y-/d-/s-` na začátku řádku; `-m/-g` na konci); hranice slova nestálá (`daiin` / `d aiin`, `cheol kain` / `cheo lkain`); samostatná slovíčka = koncovky psané zvlášť (`otaram` / `otar am`)
- pravidla, která se nerozbila: před `q` nestojí řádková značka; `daiin/saiin` neotvírají odstavec; `l-` neotvírá odstavec; holé `aiin` neotvírá řádek; samostatné `s` jen před samohláskou; `dy` a `oly` neotvírají řádek; samostatné `am` jen na konci řádku — všechna jsou o poloze, žádné typu „po X má Y tvar Z“
- lázně: popisky jsou slova na `o-` a `d-`, skoro nikdy `ch-/sh-`; `qo-` se chová jako odlučitelná předpona „textového“ tvaru (popisky ji nemají); a-tvary (`qokain/qokal/qokar`) se pojí se slovem na `ch-`, e-tvary (`qokedy/qokeedy`) se řetězí samy (tendence)
- herbář: vracející se úseky mění právě koncovku, věž nebo začátek, kmen zůstává (f3r.19–20 ↔ f10r.5–6, f4r.1–2 ↔ f35v.21, f5r.3–4 ↔ f21r.1); některé řádky jsou „výpis paradigmatu“ (`yees ykchol oty ytor ytar ytchor ytaiin` f19v.13); `X s Y` jako nejlepší kandidát na spojku; `dain/daiin/daiiin` možná počítadlo
- recepty: jediná formule `y cheeo l` + slovo na `k/t` jako otvírák řádku (f106r.26, f106v.21, f113v.27, f115r.34); „jediná jazyková úniková cesta je verš“

## Přeskládaný text? (`scripts/grid_order.py`)
- zisk ze slova nad (řádek n, místo k) pro slovo na řádku n+1, místo k+posun (−3 až 3, od začátku i od konce řádku), celá slova i jádra, nad řádky zamíchané uvnitř: A i B všech 56 políček −0,010 až 0,008
- kontrola na 517 textech: psané po řádcích medián 0,000–0,003; psané po sloupcích (pokračování stojí pod slovem) posun 0: 5 % 0,068, medián 0,186, 95 % 0,459, ostatní posuny nula
- → text není psaný po sloupcích ani čtený svisle nebo šikmo mezi sousedními řádky. Spolu s `word_distance.py` (vzdálenosti 2–12 v řádku nula): návaznost není v žádném směru.

## Opakované fráze: unittest každé pevné šifry (`scripts/repeats.py`)
- pozic z 1000 uvnitř řady, která se v prvních 10 000 slovech vyskytne dvakrát (3 / 4 / 5 / 6 slov): A syrová EVA 13,6 / 0,0 / 0 / 0; B 35,9 / 0,8 / 0 / 0; ruka 1 (sloučené varianty) 38,0 / 0,5; ruka 2 99,7 / 5,6; ruka 3 34,7 / 0,0
- 517 textů: minimum 5,2 / 1,0 / 0 / 0; 5 % 64,8 / 13,8 / 3,0 / 0; medián 216 / 87 / 40 / 18
- řetězce znaků bez mezer (12 / 16 / 20 znaků): A 28,7 / 0 / 0; B 275,7 / 70,8 / 11,0; ruka 2 380,9 / 122,3 / 29,1; texty 5 % 72,9 / 19,0 / 5,3, medián 234,6 / 99,4 / 47,4
- texty pod šifrou se 2 nebo 4 náhodnými zápisy každého písmene: všechno 0 (medián 1,2 u tří slov)
- → pevný předpis (záměna písmen, slabik nebo slov, zkracování podle pravidla) by opakované řady slov zachoval; Voynich je má pod 5 % textů. Náhodné střídání zápisů písmen by naopak smazalo i opakování dlouhých řetězců znaků, která B má v rozsahu textů. Opakování je tedy hodně, ale ne v pořadí slov.

## Slovo jako číslo: počítají sousední slova? (`scripts/increments.py`)
- sousední slova v řádku, která se liší právě v jedné části: A začátek 52 (zamíchané řádky 43), jádro 402 (391), koncovka 158 (126); B 170 (148), 535 (446), 458 (423) → jen o málo víc než náhodou
- směr změny (podíl dvojic „dopředu“ při nejlepším jednom pořadí hodnot; náhodný směr): koncovka A 0,671 (0,611; 95 % 0,652), B 0,644 (0,575; 0,605); jádro 0,699 (0,695) a 0,686 (0,693); začátek A 0,769 (0,635; 52 dvojic), B 0,571 (0,568)
- kontrola: římské číslice počítající nahoru 0,97–0,98 (náhodný směr 0,57–0,61); 517 textů, hrubý řez, přebytek směru u posledních dvou písmen medián 0,124, 95 % 0,308; Voynich hrubý řez 0,034 (A), 0,069 (B)
- nejvíc jednosměrné přechody koncovek v B: `r`→`ain` 11:1, `eey`→`ain` 11:2, `ain`→`al` 8:1, `edy`→`ey` 13:4
- → řady sousedních slov nepočítají; slabý směr v koncovkách je menší než u běžných textů. Slovo jako číslo v počítané řadě (tabulka, pořadí) padá; slovo jako číslo bez pořadí (kód) tím vyloučené není, ale nic pro něj nemluví.

## Klíč, který se posouvá s každým slovem (`scripts/period_key.py`)
- poměr shody jednotek vzdálených o násobek periody ke shodě v celém úseku, periody 1–40, restart klíče na odstavci nebo na řádku; celá slova, jádra, koncovky, začátky
- restart na odstavci: všechno 0,85–1,06 kromě celých slov A na periodě 25 (1,21) a 39 (1,19) a B na 27 (1,11) — dlouhé periody s málo dvojicemi; periody 2–10 vždy kolem 1,00
- restart na řádku: A celá slova perioda 12: 1,96 a 11: 1,17, jádra 11: 1,44 — jen nejdelší řádky, málo dvojic, konec řádku; krátké periody 1,00
- kontrola: 517 textů jako proud písmen pod tabulkou s klíčem délky 7: na periodě 7 5 % 1,39, medián 1,70; jinde 1,00
- → žádný periodický klíč po slovech

## OPRAVA: rozklad syrové EVA na glyfy (2. 10., noc)
- `lines.GLYPHS` neznal `sh` jako jeden znak (starší skripty slučují `sh`→`ch` před rozkladem); noční skripty nad syrovou EVA (`line_initials`, `extra_letter`, `acrostic`, `bit_channel`, `increments`, `period_key`, `grid_order`, `parallels`, `repeats`, `crib_plants`, `substitution_solver`) četly `sh` jako `s`+`h`. Opraveno v `lines.py` (`c[ktpf]h|ch|sh|i+|.`), testy 3/3. `word_parts.ENDINGS` doplněno o syrový zápis `a`+`ii`+`n`.
- přepočteno: `line_initials` (řádky 2+ odstavce: stejný začátek pod sebou A 5,5 % proti 14,2 %, B 10,7 % proti 13,6 %; samostatné `s` 10–14 % začátků řádků proti 2 % uvnitř řádku, `sh` 3–7 % proti 9 %; přechody `o`→`o` 0,1, `q`→`q` 0,1 (A) a 0,3 (B), `o`→`q` 2,1, `q`→`ch` 2,9 a 3,5, `q`→`sh` 2,5 (B)), `extra_letter` (beze změny závěru: písmeno navíc u 54–57 % prvních slov řádků proti 30–38 % uvnitř; před `sh` `d` 44 % / `y` 29 %; před `t` `y` 93 %), `acrostic` (viz níže)
- nepřepočteno: `substitution_solver` (běžel; `sh` v něm vystupuje jako dvojice znaků), `grid_order`, `repeats`, `parallels` (na celých slovech se výsledek nemění)

## Akrostich — uzavření
- kontrola, která drží pořadí řádku v odstavci (znaky se míchají jen mezi řádky stejného pořadí): pořadí na vzdálenost 1 / 2 / 3: A 0,196 (sd kontroly 0,029) / −0,023 (0,036) / 0,055 (0,040); B 0,135 (0,027) / 0,024 (0,035) / −0,021 (0,044)
- → v A i v B jen vazba o jeden řádek; ob řádek nic. Proud písmen by měl vazbu i na vzdálenost 2 (medián 0,062). Akrostich padá v obou jazycích; zůstává svislé pravidlo „začátek řádku se řídí začátkem řádku nad ním“.

## Bit na slovo ve volných variantách? (`scripts/bit_channel.py`)
- kanály: první gallows `k`/`t`, první `ch`/`sh`, `ain`/`aiin`, `o`/`qo`, `e`/`ee` v koncovce; skupiny po 3–8 volbách; míra = entropie skupin při nejlepším zarovnání minus ostatní zarovnání
- souvislý proud: všechny kanály −0,001 až −0,06; mince se stejnou vahou a setrvačností až −0,04; 517 textů zapsaných pěti volbami na písmeno: u pětky 95 % −0,31, medián −0,46, u ostatních délek 0
- s restartem na stránce (stejný počet skupin u všech zarovnání) proti téže stránce zamíchané uvnitř: `k/t`, `ain/aiin`, `o/qo`, `e/ee` v rozsahu zamíchaných; `ch/sh` pod nimi u všech délek 3–7 naráz (A −0,08 až −0,29 proti −0,03 až −0,10) → začátek stránky volí `ch/sh` jinak než zbytek, ne kód
- → zpráva kódovaná pevným počtem voleb na písmeno v žádné volné variantě není

## Návrhy „nezávislých hlav“ (`docs/hypotezy_agenti/historik.md`, `typolog.md`, `koder.md`) a jejich testy (`scripts/line_key.py`)
- zadání třem agentům (historik šifer, typolog, kodér): mechanismy „normální jazyk → tento text“ proveditelné z hlavy, s příkladem a rozhodujícím testem
- shoda všech tří: žádná jazyková stavba ani pořadí zachovávající pevný zápis nedá nulovou návaznost; zbývá (1) klíč neperiodický po slovech, (2) řídká zpráva ve výplni, (3) zdroj bez pořadí (seznam hesel), (4) mezera neodděluje jednotky. Kodér: zpráva zachovávající pořadí se vejde nejvýš do ~1–1,5 bitu na slovo (~10–13 tisíc písmen v celém rukopise); plná rychlost jen pro neuspořádaný pytel hesel; statistika nerozliší pytel hesel od generátoru, rozhodne jen vnější kotva (páry téže rostliny, písařské opravy)
- **klíč po řádcích zapsaný prvním znakem řádku** (kotouč, Lull/Fontana): první znak řádku → slovo uvnitř řádku: A 1 102,8 mbit (první znaky zamíchané mezi řádky stránky 1 098,4, nejvýš 1 114,1), B 808,0 (811,9); kontrola (latina, 6 klíčů po řádcích) 2 584 proti 1 330. Zisk slova uvnitř jedné třídy řádků 0,002–0,009 (náhodné řádky −0,001–0,008); společné trojice ve třídě 3 a 19 (náhodné třídy 2,2 a 14,2) → padá
- **zpráva jen v označených slovech**: proudy slov s lavicí, s gallows, s lavicovou gallows, bez předpony, s `qo-`, bez koncovky, dlouhých: zisk z předchozího slova proudu −0,007 až 0,035 → padá
- **opakování v rukopise proti generátoru** (levný test historika): prvních 10 000 slov B: trojice 98,0 z 1000, čtveřice 4,8, řetězce 16 znaků 122,7; `gen_d` 26,7–51,8 / 0,8–2,4 / 28,5–33,6; slova zamíchaná v celém textu 28,9 / 0 / 27,7
- po rukách, proti míchání: jak psáno / řádky přeházené na stránce / slova zamíchaná v řádku / ve stránce: ruka 1 trojice 38,0 / 41,3 / 26,8 / 21,0; ruka 2 99,7 / 96,3 / 44,9 / 38,7; ruka 3 34,7 / 35,0 / 14,0 / 11,0; řetězce 16 znaků ruka 2 122,3 / 120,4 / 58,1 / 44,1
- které dvojice dělají přebytek (ruka 2, počet proti očekávání při zamíchaném řádku): rozpůlená slova `or ain` 39 (8,5), `s ain` 26 (4,0), `ar ain` 17 (5,2), `r ain` 12 (1,3); dvojice přes šev `chedy qokain` 47 (22,3), `ol chedy` 36 (13,4), `qokain chckhy` 23 (6,6), `qokal chedy` 26 (10,6). Trojic opakovaných ≥ 4×: ruka 2 osm (`ol chedy qokedy` 5, `chedy qokain chedy` 6, `ol s ain` 4 …), ruka 3 jedna
- → na pořadí slov v řádku záleží (opakovaných trojic je 2–2,5× víc než při náhodném pořadí téhož řádku), ale přebytek dělá šev a nestálá mezera, ne ustálené obraty. `gen_d` to podceňuje: nepíše rozpůlená slova. OPRAVA formulace „nulová návaznost“: návaznost je, jen celá ve švu.

## Útok přes jména rostlin (`scripts/crib_plants.py`, `data/plants/identifications.tsv`, `docs/reserse/plant_identifications.md`)
- identifikace od agenta s webem: 124 stránek, 324 řádků; shoda botaniků silná 13, střední 24 stránek (f9v Viola 6 zdrojů, f2r Centaurea 5, f2v leknín 4, f17v Dioscorea 4, f21r Polygonum 4, f6v Ricinus, f16r Cannabis, f18r Calendula, f35v dub s břečťanem …); středověká jména z paměti agenta, neověřená proti edicím
- hledá se libovolná funkce glyf → písmeno tak, aby na co nejvíc stránkách některé slovo stránky (i popisek; první slova řádků i bez prvního znaku) vyšlo jako jméno rostliny stejné délky; 7 jazyků, každý i jako souhlásková kostra; kontrola: rostliny rozdané stránkám náhodně, 30×
- skóre / plných shod (kontrola průměr; podíl kontrol stejně dobrých nebo lepších): latina 7,79 / 4 (8,82; 0,90), italština 8,70 / 5 (8,19; 0,17), němčina 5,07 / 2 (5,03; 0,37), franc.-okc.-katal. 7,17 / 5 (6,99; 0,30), řečtina 3,61 / 1 (4,21; 0,93), arabština 5,63 / 4 (5,14; 0,07), hebrejština 2,95 / 2 (3,09; 0,60), všechny 11,18 / 5 (11,71; 0,77); kostry 0,27–0,97
- → žádný klíč nečte slova stránky jako jméno nakreslené rostliny líp než u náhodně přiřazených rostlin

## Testy navržené typologem a kodérem (`scripts/paragraph_step.py`, `scripts/agent_tests.py`)
- **hranice odstavce** (společné typy slov mezi dvěma bloky 12 slov: uvnitř odstavce / přes hranici / poměr): Voynich A celá slova 1,52 / 1,10 / 1,39, jádra 1,10; B 1,22 a 1,06; `gen_d` (B) 1,16 a 1,07; zamíchané 0,97–1,04. 71 textů s odstavci: minimum 0,77, 5 % 0,96, medián 1,14, 95 % 1,97 (Dioscorides 1,10, Trotula 1,15, Platearius 1,35; irský herbář 0,89, Crescenzi 0,99). → metoda nerozlišuje: skutečné sbírky hesel mají skok malý nebo žádný (hesla začínají stejnou formulí) a generátor má stejný jako Voynich B
- **vzdálenosti do 300 slov** (zisk ze slova o `gap` zpět nad zamíchanou stránku): A vzdálenosti 3–70 průměr 0,0000, sd 0,0018, nejvýš 0,004; B vzdálenosti 3–300 průměr 0,0003, sd 0,0012, nejvýš 0,004. Kontrola: latina rozdaná do 17 sloupců a psaná po sloupcích: hrot 0,273 na vzdálenosti 20 → pořadí není rozbité pevným pravidlem ani na dálku
- **délka běhu ve volném tvaru** (zisk z předchozí délky běhu nad běhy zamíchané ve stránce): všech 18 kanálů a polarit −0,040 až 0,027; kontrola (latinská písmena jako délky běhů) 0,434 → padá
- **mezery srovnané podle okolních znaků** (většina mezer se stejnými dvěma znaky vlevo a vpravo): změní se 3,4 % (A) a 2,8 % (B) mezer; zisk slova nad zamíchaný řádek A 0,015 → 0,017, B 0,021 → 0,032; opakované trojice z 1000: A 13,6 → 17,3 (zamíchaný řádek 5,1 → 10,9), B 35,9 → 64,2 (15,4 → 23,8); čtveřice B 0,8 → 3,6; různých slov A 3 180 → 3 016, B 4 771 → 4 456 → nestálá mezera část opakování schovává; dotaženo v `order_beyond_seam.py`

## Drží si vzácné jádro svou koncovku? (`scripts/ending_fidelity.py`, návrh kodéra)
- jádra se 2–6 výskyty a aspoň 3 znaky, dvojice výskytů v různých blocích po 1100 slovech; podíl dvojic se stejnou koncovkou, v násobcích náhody: ruka 1 2,58, ruka 2 3,35, ruka 3 3,14, B 3,36; častá jádra (20+) 1,94–3,04; koncovky rozdané znovu uvnitř 300 slov 1,10
- `gen_d` 5,06–5,74 (vzácná), 2,58–2,65 (častá) — generátor losuje celá slova, drží koncovku víc než rukopis
- 297 textů, hrubý řez (kmen = slovo bez posledních dvou písmen): 5 % 6,91, medián 15,30, 95 % 30,4; častá 5 % 4,19, medián 11,25
- začátek slova (předpona při daném jádru a koncovce): 1,31–1,54; texty (první písmeno) 5 % 2,65, medián 12,33
- → vzácné jádro si koncovku drží 3× nad náhodu, v jazycích nejméně 7×; začátek si nedrží skoro vůbec. Koncovka a začátek patří z větší části místu (stránce, švu), ne slovu. Pozor: řezy nejsou stejné (Voynich předpona/jádro/koncovka, texty první písmeno / poslední dvě).

## Kolik pořadí je nad rámec švu (`scripts/order_beyond_seam.py`, `scripts/core_order.py`)
- kontrola, která šev zachová přesně: slova se na stránce prohazují jen mezi místy se stejným prvním i posledním znakem
- opakované trojice z 1000 (jak psáno / šev zachován / řádek zamíchán) a zisk slova (jak psáno / šev zachován), prvních 10 000 slov:
  - ruka 1: syrová EVA 13,9 / 9,5 / 7,2, zisk 0,013 / 0,004; + mezery 18,8 / 17,3 / 11,6; + volné varianty 54,1 / 40,1 / 32,0, 0,024 / 0,011; + bez krajních slov řádku 65,4 / 51,1 / 44,7, 0,026 / 0,005
  - ruka 2: 36,9 / 18,8 / 14,0, 0,024 / 0,012; 66,0 / 37,6 / 24,2, 0,041 / 0,019; 185,5 / 158,5 / 116,1, 0,075 / 0,036; 227,2 / 186,4 / 162,3, 0,085 / 0,043
  - ruka 3: 12,2 / 5,5 / 3,0, 0,012 / 0,003; 13,0 / 6,2 / 3,6; 67,6 / 48,1 / 32,4, 0,028 / 0,010; 103,1 / 68,1 / 58,0, 0,030 / 0,007
  - 517 textů: minimum 43,9 / 6,2 / 0,1, zisk 0,039 / 0,007; 5 % 100,4 / 30,5 / 2,3, 0,096 / 0,030; medián 246,1 / 115,2 / 20,4, 0,214 / 0,096
- poměr „jak psáno / šev zachován“: Voynich po normalizacích 1,22–1,51; texty minimum 1,11, 5 % 1,41, medián 2,01. Zisk nad šev: 0,021 / 0,042 / 0,023; texty minimum 0,031, 5 % 0,053, medián 0,111
- → normalizace zvednou opakování do rozsahu textů v absolutním počtu (ruka 2: 227, medián textů 246), ale stejně zvednou i kontroly; pořadí slov nad rámec švu zůstává na dolním okraji textů nebo pod ním
- jádro → jádro dalšího slova u dvojic, kde první slovo má koncovku a druhé předponu (šev se jader nedotýká): ruka 1 0,005 (vzdálenost 1) / 0,023 (2), ruka 2 0,041 / 0,028, ruka 3 0,040 / 0,017; 517 textů vzdálenost 1: 5 % 0,023, medián 0,106; vzdálenost 2: 5 % 0,004, medián 0,035
- co to dělá: úhlopříčka. Stejné jádro v obou slovech: ruka 2 20,3 % (nezávisle 18,2 %) na vzdálenost 1, 23,0 % (20,4 %) na 2, 21,5 % (18,6 %) na 3; `kch`→`kch` 2,3–3,2×, `pch`→`pch` 4–5×, `lk`→`lk` 2,2×, `lch`→`lch` 1,9×; mimo úhlopříčku 0,6–1,4 bez vzoru → ozvěna stejného jádra v blízkých slovech (do 3–4 slov), ne slovosled; `pch` navíc sazba prvního řádku odstavce

## Slovo není nejmenší jednotka: slepená slova
- slova s jediným výskytem, která jdou rozříznout na dvě slova s 5+ výskyty: A 33,5 % (2 216 slov), B 41,2 % (3 250); tatáž písmena zamíchaná 4,9 % a 4,1 %; jednorázová slova se 7+ znaky 23,7 % a 38,1 %
- běžná slova (5+ výskytů) s 5+ znaky, která jdou rozříznout na dvě běžná slova: A 80,0 %, B 78,6 %
- 337 textů (23 000 slov): jednorázová slova 5 % 1,1 %, medián 5,7 %, 95 % 16,8 %; běžná slova 5+ písmen 5 % 2,4 %, medián 12,4 %, 95 % 37,4 %
- běžné slovo + jeden znak na kraji (a nejde rozříznout na dvě slova): 5,9–6,5 % jednorázových (texty medián 3,7 %)
- → kusy slova (začátek s jádrem, koncovka) se vyskytují i jako samostatná slova; dlouhá jednorázová slova jsou z velké části dvě slova bez mezery. Sedí s P4 (nestálá mezera) a E11 (mezera daná okolím).

## Návod pro písaře: postup bez obsahu z výslovných pravidel a malých tabulek (`scripts/gen_e.py` → `docs/vystupy/navod_pisare.md`)
- proti `gen_d` (tvary slov z natrénovaného modelu znaků) jsou tu jen pravidla a tabulky o desítkách položek, spočítané na B: zásoba 60 jader; koncovka podle jádra; první znak podle posledního znaku předchozího slova; začátek (`qo`, `o`, `d`, `y`, `s`, nic) podle předchozího posledního znaku a prvního znaku jádra, zvlášť pro začátek řádku; koncovky posledního slova řádku; gallows před prvním slovem odstavce a `p` místo `k` v prvním řádku
- volby písaře: návrat slova z posledních 12 slov odstavce (17 %), ozvěna jádra z posledních tří slov (10 %), improvizace jádra vložením jednoho znaku (8 %), vynechání mezery (3,5 %), obliba koncovek a začátků jader přelosovaná po 1100 slovech (síla 0,5), odmítnutí stejného prvního znaku jako na řádku nad (35 %)
- síto: 19 / 19 / 19 z 21 na třech semínkách po opravě začátku odstavce (před ní 20 / 19 / 21; mřížka nastavení 18–21); padá vždy něco na hraně (jednorázová slova 0,57, počasí koncovek 221, rozptyl délky 1,77, ABA 4,1)
- noční testy, které síto nevidí (rukopis B / návod): věrnost koncovky u vzácného jádra 3,43 / 2,5–3,2; stejný první znak pod sebou 0,11 / 0,10–0,11; stejné jádro u sousedů 0,19 (nezávisle 0,16) / 0,21–0,23 (0,13–0,15); jednorázová slova složená ze dvou běžných 0,50 / 0,53–0,59; opakované trojice 98 (zamíchaný řádek 43) / 31–47 (15–31)
- → chybí mu polovina opakování uvnitř řádku; jinak sedí. Laděno ve třech kolech proti týmž 21 faktům (mřížka 12 + 24 + 12 nastavení) — přeučení nelze vyloučit; noční testy při ladění použity nebyly, jen čteny
- viditelné vady ukázky: hrubé slepence (`lamchchedar`), málo vzácných jader se strukturou (`checkhedy`, `ykeckhey` v rukopise)

## Lamač prosté záměny proti celému korpusu (`scripts/substitution_solver.py`, `data/substitution_solver.tsv`, `data/substitution/`) — RemoteFox: „mapovat na naši abecedu a střídat písmena, dokud to nezačne znít jako jazyk“
- pro každý z 463 textů (≥ 14 000 slov): model trojic písmen z první poloviny; horolezecký lamač hledá vzájemně jednoznačné přiřazení znak → písmeno (4 starty × 3 500 kroků) pro 6 000 slov šifrového textu
- kontrola: druhá polovina téhož textu pod náhodnou záměnou: rozlomeno 463 ze 463, obnoveno 100 % písmen (5 % i medián); skóre po rozlomení = skóre otevřeného textu (5 % 2,33, medián 2,65, 95 % 3,12 bitu na znak)
- cizí jazyk (latinský herbář, pro latinu italský text) zašifrovaný a lámaný týmž modelem: 5 % 4,09, medián 5,17, 95 % 5,85
- Voynich B: 5 % 4,05, medián 4,48, 95 % 5,12; Voynich A: 4,00 / 4,41 / 5,01. Lepší než cizí jazyk u 400 textů, na úrovni vlastního textu u žádného
- nejblíž (otevřený text / Voynich B / A): hebrejština Raši 3,23 / 3,88 / 3,77; perština Nizámí Arúzí 3,15 / 3,84 / 3,97; Bachja ben Ašer 3,18 / 3,89; židovská arabština Kuzari 3,24 / 4,01 / 3,87; arabština Damírí 3,12 / 3,92 / 3,86; furlanština 3,57 / 4,22 / 3,89 (tam je ale i cizí latina 4,00)
- → prostá záměna jakéhokoli jazyka korpusu vyloučena přímým lámáním; nejmenší mezera 0,65 bitu na znak (zápisy bez samohlásek). Pozn.: běh měl `sh` jako dvojici znaků (oprava rozkladu přišla během běhu).
- vzorky pro slepé čtení agenty: `data/substitution_read/` (pro 6 jazyků tři vzorky: rozlomený Voynich B, rozlomený cizí text, skutečný text s 8 % chybných písmen; klíč `data/substitution_read_key.txt`)

## Slepé čtení výstupů lamače šesti agenty (`data/substitution_read/`) — RemoteFox: „házet to subagentům, jestli to už náhodou nezní jako jazyk“
- šest jazyků (hebrejština Raši, arabština Damírí, perština Nizámí Arúzí, latina Platearius, italština Anonimo Romano, střední horní němčina Admontská řehole); každý čtenář tři vzorky po 400 slovech naslepo: skutečný text s 8 % chybných písmen, cizí text (latina, u latiny italština) zašifrovaný a rozlomený modelem čtenářova jazyka, Voynich B rozlomený týmž modelem
- skutečný text: 6 ze 6 čte souvislé věty, jistota 97–99 %, určili i dílo a místo
- cizí text: latinský model rozlomil italštinu do čisté italštiny a italský model latinu do čisté latiny (lamač najde příbuzný jazyk i se špatným modelem); u hebrejštiny, arabštiny, perštiny a němčiny čtenáři nezávisle: „vypadá jako skutečný ohebný jazyk pod špatným přiřazením písmen“ (opakující se dlouhé kmeny s různými konci, krátká funkční slova, rámec seznamu; německý čtenář poznal `aut … aut`, `qui`, `dixit`, `-que`)
- Voynich: 6 ze 6 „ne“, jistota 97–99 %; shodný popis: malá sada kmenů s točícími se konci, okamžité opakování slova, žádná funkční slova, žádná dvě sousední slova netvoří frázi, „šablona z přihrádek, ne gramatika“, „entropie moc nízká na přirozenou prózu“
- → čtenáři rozliší jazyk pod špatným klíčem od Voynichu i tam, kde jazyk nepřečtou; Voynich jako zašifrovaný jazyk nevypadá

## Hledání skrytých tříd slov (`scripts/hidden_class.py`, návrh kodéra) — NEROZHODNÉ
- výměnný algoritmus hledá rozdělení typů slov (300 nejčastějších zvlášť, zbytek podle konce) do 12 tříd, které maximalizuje vazbu ob jedno slovo na sudých řádcích; měřeno na lichých, nad zamíchaný řádek; v tisícinách bitu: celkem = stejná třída + různé třídy
- Voynich ruka 1 −4,0 = 5,7 − 9,7; ruka 2 5,6 = 22,7 − 17,2; ruka 3 −0,4 = −2,1 + 1,7
- návod bez obsahu (`gen_e`): 1,0 = 8,6 − 7,6; 3,7 = 9,1 − 5,5
- **kontrola: latina zasazená do návodu (první písmeno slova → jádro) v každém slově: −1,3 a 0,6; ve 30 % slov 1,8 a 3,1; v 10 % −2,5 a 4,9 → zasazenou zprávu metoda nenajde**
- 517 textů: minimum −4,6, 5 % 0,7, medián 15,3 (= −0,9 + 16,9)
- → metoda nemá sílu ani na skutečných textech (5 % textů pod 1 mbit) a zasazenou zprávu nevidí; nic nevylučuje. Kvalitativně: u Voynichu je vazba ob jedno jen ozvěna (stejná třída), u textů mezi různými třídami. Strop kodéra „po sdruženém testu 0,35 bitu na slovo“ tím potvrzen NENÍ; zpráva typu „první písmeno slova v jádru“ je statisticky neviditelná i při plné hustotě.

## Slepé srovnání rukopis × návod (`data/turing/`, klíč `data/turing_key.txt`)
- tři čtenáři, každý dvojice souborů (14 odstavců B: skutečný text / `gen_e` ve stejných řádcích), naslepo; mají určit rukopis a říct podle čeho
- první verze návodu: 3 ze 3 správně, jistota 75 %, 70 %, 65 % („dobrá imitace“, „slabý úsudek, obojí je dobré“)
- čím se návod prozradil: totéž slovo 4–8× v řádku (`cheey` 8×; rukopis nejvýš `ykain` 4× jednou); řádky z jedné rodiny slov; `-m` uprostřed řádku; zdvojené znaky z improvizace (`qokky`, `lkkl`); slepence ze dvou celých slov (`chedyqokal`); stejné první slovo odstavce 3×; slabé `y-/d-/s-` na začátku řádku; `p` rozházené mimo první řádek odstavce; text všude stejný (rukopis se posouvá)
- co v rukopise označili za těžko vyrobitelné pravidlem: dělené `s ain / los ain / odos ain` držené přes 18 řádků a pak pryč; shluky pravopisu (`saim … daim … daim`; řádek, kde je místo `-ain` všude `-an`); `g` a `x` jen na konci řádku (`chalg`, `kar amd`, `lal gm`); váhavé dělení `cheeo l keey`; slovo zlomené přes konec řádku (`… chk qop` / `pchedar`); první čtenář sám: „shluky umí i opisování s obměnou“
- návod po opravách (druhá verze): totéž slovo nejvýš dvakrát za sebou a zřídka víc než dvakrát v řádku; `-am` jen na konci řádku (90 %), občas `-g`; jádra s `p` mimo první řádek odstavce odmítána (80 %); improvizovaný znak jen z `e o d ch l k` a nesmí zdvojit souseda; jedna obliba zapomenuta a přelosována každých 120 slov; lepení 2,5 %, improvizace 12 %
- síto druhé verze: 21 / 19 / 19 z 21 (padá podíl jednorázových slov 0,56–0,57 a shlukování 1,23–1,25); noční testy: věrnost koncovky 3,4–3,7 (B 3,43), stejný začátek pod sebou 0,10–0,11 (0,11), stejné jádro u sousedů 0,19–0,22 / 0,13–0,16 (0,19 / 0,16), slepence 0,51–0,58 (0,50), opakované trojice 28–43 / 16–25 (98 / 43)
- druhé kolo čtenářů (páry 4–6) běží

## `p` a `f` nestojí před `e` (z druhého kola slepého srovnání)
- co následuje po gallows: `k` (9 191): `e` 39 %, `a` 31 %, `ch` 11 %, `y` 8 %, `o` 7 %; `t` (5 138): `a` 28 %, `e` 28 %, `ch` 18 %, `o` 12 %; `p` (1 293): `ch` 54 %, `o` 17 %, `a` 12 %, `sh` 6 %, `y` 5 %, `e` pod 1 %; `f` (353): `ch` 49 %, `a` 17 %, `o` 15 %
- → `p/f` nejsou obecná náhrada `k/t`; v prvním řádku odstavce nahrazují gallows jen před `ch` (a v lavicové gallows). Návod (`gen_e`) opraven: `kch` → `pch`, `ckh` → `cph`.
- druhé kolo čtenářů (verze návodu s chybným `p` před `e`): 3 ze 3 správně, jistota 88 %, 88 %, 70 %; hlavní důvod `qopeedy`, `peedy`; dál utržené začátky jako slova (`do`, `qo`), slepence, málo `-am` na konci řádku, slabé `y-/d-` na začátku řádku
- v rukopise označili jako „vypadá záměrně“: sloupec prvních slov sedmi řádků `ychedy / dar chedy / sokeedy / dchedy / ychedy / dchedy / schedy` (totéž slovo, střídá se písmeno navíc); stupňované řady `qopdain opdain opdairody opdaildo`; trhání vždy na švu `o|l` (`okeeo l keeo`, `cheeo lchey`); `qokol qokol qokol dain` jako konec odstavce; nepravidelnosti typu přepsání (`qoqokeey`, `qokddyar`)
- třetí verze návodu: síto 20 / 20 / 20 z 21 (jednorázová slova 0,54–0,55); třetí kolo čtenářů běží

## Třetí kolo slepého srovnání a konec ladění návodu
- třetí verze návodu (`p` jen před `ch`, řádková tabulka koncovek, méně lepení), páry 7–9: dva čtenáři správně (75 %, 70 %), **třetí označil za rukopis text návodu (75 %)**
- čím se návod prozradil u prvních dvou: useknuté konce řádků (`olchedy qok` — řádková tabulka koncovek obsahovala i „žádnou“), ozvěna ob jedno (`chdol oldy chdol`), žádné samostatné `dain/ol/dar` v úseku (obliba archu vypnula celou rodinu slov bez jádra), `e` vložené na začátek jádra (`qekain`), slepence
- třetí čtenář uvedl jako „záměrné“ v textu návodu: trojici slov zopakovanou na dalším řádku s posunem (`pcheol chol chedy lcheeey …` / `chol chedy lcheeey daral …`), dvě souběžné poloviny řádku (`sosol … dosol`), `sokeoal … dokeoal` → to, co čtenáři v rukopise připadá záměrné, vyrábí i pravidlo „vrať se ke slovu z posledních dvanácti“
- souhrn tří kol: 8 z 9 správně, jistota 75 / 70 / 65, 88 / 88 / 70, 75 / 70; jednou omyl (75 %)
- čtvrtá verze (poslední, dál neladím): řádková tabulka bez prázdné koncovky, improvizace nevkládá na začátek jádra, slova bez jádra vyjmuta z obliby archu; síto 19 / 20 / 20 z 21 (jednorázová slova 0,52–0,54; jednou shlukování 1,20); noční testy: věrnost koncovky 3,2–4,1, stejný začátek pod sebou 0,09–0,11, stejné jádro u sousedů 0,21–0,26 / 0,15–0,19, slepence 0,43–0,46, opakované trojice 24–28 / 11–16
- co návod pořád neumí (podle čtenářů i testů): dlouhá jedinečná slova na začátku odstavců (`dorkcheky`, `pchodalos`), vzácné znaky a zkomoleniny, pomalý posun slovníku po odstavcích v plné síle, polovina opakování uvnitř řádku, podíl jednorázových slov (0,53 proti 0,66)
- laděno celkem v pěti kolech proti 21 faktům a ve třech kolech proti čtenářům — přeučení na B možné; na A, na rukách zvlášť a na neladěných mírách neověřeno

## Písařské opravy v přepisu (kotva navržená kodérem)
- ZL značí `<!corr?>` u 20 míst na 38 tisíc slov (a jednou `<!erased?>`): `lchiody` f1v.7, `otey` f16r.2, `chol{oh}aiin` f27r.6, `tolchdaiin` f39r.12, `qo'd` f50v.8, `okaos` f79r.21, `daldy` f85r1.13, `pdaiiiy` f86v6.20, `qokeodaiin` f88v.20, `sheshe` f102v2.31, `kaich` f107v.44, `cheam` f108r.43, `ykair` f112r.1 … většinou neobvyklý nebo zkomolený znak
- → asi jedna možná oprava na 11 stran; bez srovnání s jinými rukopisy a bez prohlídky skenů to nerozhoduje (kdo píše výplň, nemá co opravovat — ale i čistopis má oprav málo)

## Návod s tabulkami spočítanými na A
- `gen_e` na odstavcích A, nastavení z B: 13 z 21 faktů do 20 % od hodnoty A; nejdál: různých slov na 9000 0,163–0,168 (A 0,241), jednorázová slova 0,53 (A 0,68), poslední znak proti slovu 2,25–2,66 (A 1,28), vazba přes hranici slova 0,10 (A 0,14)
- noční testy (A / návod): opakované trojice 36 (zamíchaný řádek 26) / 15–23 (11–20); věrnost koncovky 2,59 / 1,9–3,0; stejný začátek pod sebou 0,06 / 0,11; stejné jádro u sousedů 0,09 (nezávisle 0,06) / 0,16–0,21 (0,08–0,10); slepence 0,43 / 0,39–0,45
- → A má bohatší slovník, méně ozvěny a silnější svislé vyhýbání, než dává nastavení laděné na B; „tentýž postup s jiným nastavením“ nepotvrzeno ani nevyvráceno (neladěno na A)

## První slovo odstavce: nadpis, nebo ozdoba?
- podíl slov s jediným výskytem v celém textu / průměrná délka: první slovo odstavce herbář 44 % / 5,2, recepty 52 % / 5,8, lázně 45 % / 5,6, farmacie 45 % / 5,5; druhé slovo odstavce 15–23 % / 4,2–4,9; ostatní slova prvního řádku 14–23 %; první slovo jiných řádků 11–20 %; ostatní slova 7–12 %
- první slovo odstavce bez prvního znaku: jinde se vyskytuje 71 % (herbář), 71 % (recepty), 78 % (lázně), 61 % (farmacie); 5+ výskytů 50–60 %; různých prvních slov 212 z 247, 245 z 292, 78 z 86, 43 ze 44
- → jedinečnost dělá přilepená gallows; pod ní je běžné slovo. „Nikdy jinde“ po odříznutí (22–39 %) je na úrovni jednorázových slov prvního řádku. První slovo odstavce není nadpis ani jméno (potvrzuje E9, I16).

## Běžící klíč s restartem na odstavci nebo stránce (`scripts/running_key.py`, návrh historika)
- kolik říká pořadové místo (1–60) o slově, nad jednotku zamíchanou uvnitř (mbit; v závorce sd zamíchání): A jádro od začátku odstavce 15,3 (5,2), od začátku stránky 32,5 (5,3); první znak a koncovka 35,8 (7,6) a 56,9 (8,1); B jádro 13,2 (3,6) a 44,1 (6,1); první znak a koncovka 52,5 (5,8) a 30,8 (9,7)
- kontrola: latinská písmena pod běžícím klíčem délky 60 s restartem: 501,7 (1,3)
- → žádný klíč, který by na stejném místě od začátku odstavce nebo stránky dával totéž; zbytek 0,01–0,06 bitu je sazba (začátky a konce řádků na podobných místech, první řádek s `p`)

## Testy k nočním modulům (`tests/test_night.py`) a kontrola lamače z náhodného startu
- nové testy: rozklad `sh`, `ii`, `cth` na glyfy; řez slova v syrové EVA; počítání pozic v opakovaných řadách; lamač obnoví ≥ 95 % písmen latinského textu z náhodného startu; návod bez obsahu projde ≥ 18 z 21 faktů. Celkem 8/8.
- při psaní testu lamač selhal na umělém příkladu (30 slov opakovaných 40×, 600 slov šifry): 0 % → ověřeno na skutečných textech z náhodného startu (pořadí znaků zamíchané, takže první pokus nezačíná od pořadí četností): latina Platearius, hebrejština Raši, němčina Admont: 100 % při 4 i 12 startech, skóre = otevřený text (2,75 / 3,23 / 2,71). Noční kontrola „463 ze 463“ tedy nestála na snadném startu.

## RECENZE noční práce nezávislým agentem a opravy (2. 10., kolem 3:40)
Zadání: hledat chyby v kódu, špatné kontroly a tvrzení silnější než čísla. Nálezy, které mění závěr:
1. **Lamač vylučuje jen přísnou záměnu 1:1 se slovními mezerami.** Platearius: prostá záměna rozlomena na 2,75 (= otevřený text); dva znaky pro 5 nejčastějších písmen 80:20 → 3,94; 50:50 → 5,16; tři ligatury → 3,43; vlastní tvar posledního písmene → 5,94; mezery mimo hranice slov → 4,58; dvě písmena jako dvojice znaků → 5,32. Voynich 3,88–5,1. Laťka „vlastní text“ byla druhá půlka téže knihy; jiná kniha téhož jazyka: latina 2,8–3,2, hebrejština 3,0–3,45, arabština 3,4–3,7 → mezera 0,2–0,5, ne 0,65. V TSV nejnižší obnova 96,5 %, lepší než cizí jazyk 399 textů.
2. **Opakované řady:** kontrola `repeats.homophones` (2/4 rovnoměrně náhodné zápisy každého písmene) je slaměný panák; dva zápisy jen samohlásek 80:20 dají trojice 12–149, čtveřice 3–44, 16 znaků 12–63 z 1000 (Voynich B 35,9 / 0,8 / 59,2). Ruka 2 po `respace` + `merge`: čtveřice 29,6, pětice 3,7, šestice 1,2 (texty 5 %: 13,8 / 3,0 / 0). Moje dopočítání s kontrolou zachovávající šev: ruka 2 trojice / čtveřice / pětice / šestice 185,5 / 29,3 / 3,7 / 1,2 (šev zachován 152,7 / 17,3 / 0,7 / 0,0; zamíchaný řádek 118,3 / 7,8 / 0,3 / 0,0); ruka 1 54,1 / 1,3 / 0 / 0 (37,1 / 1,9); ruka 3 67,6 / 0,8 / 0 / 0 (47,8 / 1,0). V celé ruce 2 po normalizaci: 1 opakovaná šestice (`ol chedy qokain ol chey qokain` f75v.46, f80v.31), 4 pětice, 38 čtveřic, všechny z nejčastějších slov (`chedy`, `qokain`, `ol`, `qokedy`, `chey`, `qokal`).
3. **`gen_e` je z větší části kruh:** slova B zamíchaná v celém textu 13/21, v arších 15/21, `gen_e` se všemi volbami na nule 15/21, `BEST` 19/21. „Noční testy, které neviděl“: čtyři z pěti jsou přímo mechanismy návodu.
4. **Akrostich v A vyloučen není:** 70 textů, stejná délka a třídy: A vzdálenost 1 0,171 (49. percentil písmen), vzdálenost 2 0,000 (10 % textů stejně nebo níž); B vzdálenost 1 0,074 (1. percentil), vzdálenost 2 0,032 (11 %). B padá vzdáleností 1; A je s proudem písmen slučitelné. Zvyk „nezačni jako nad tebou“ dá 0,037, pozorováno 0,17.
5. **Věrnost koncovky:** poměr má strop 1/náhoda. Hrubý řez na Voynichu: koncovka 2,3–3,3, začátek 2,7–3,7 (texty 5 % 2,65) → „začátek si nedrží“ byl artefakt řezu se 7 hodnotami. Jako podíl stropu (shoda − náhoda)/(1 − náhoda): koncovka Voynich 0,31–0,36, Raši 0,45, latina a italština 0,73–0,79.
6. **Bitový kanál** nemá sílu při jediném skluzu: kontrola bez skluzu −0,33 až −0,54; jeden vypadlý bit na 100 → −0,015 až −0,049 (rozsah Voynichu). Skript sám zahazuje slova s `?`.
7. **`part_attention.gain` na slovech vrací 15–20 % skutečné vazby** (prior ≈ 900–1200 pseudo-počtů): zasazená vazba 0,054 → 0,008; 0,18 → 0,030; 0,42 → 0,070. `grid_order` tedy nevylučuje svislou vazbu do asi 0,05 bitu; šev „0,02–0,05“ je ve skutečnosti asi 0,15–0,3. Srovnání s texty stejnou mírou platí. `ending_channel.gain` je v pořádku (0,05 by viděl).
8. Rozpor v prvním znění updatu: „každý převod padl“ × „zpráva první písmeno → jádro je neviditelná“.
9. **Jména rostlin:** zasazené jméno na 8 stranách z 36 test nepozná (9,95 proti kontrole 9,17), na 19 ano (20,1 proti 8,7).
10. **Sloupce písmen na okraji:** `line_initials` bere jen loci P; okrajové sloupce jsou loci L (ty jsem vypsala zvlášť) a opakují se periodicky → číslování v cyklu vyloučené není.
Slabší: označená slova bez pozitivní kontroly (malé proudy bez síly); profil „od konce řádku“ v `grid_order` nic netestuje; „trojic 2–2,5× víc“ neplatí pro ruku 1 (1,4×); `fresh` 0,12 je jednou z osmi; `gen_e` po 60 neúspěšných pokusech tiše přijme odmítnutého kandidáta.
→ ranní update přepsán (druhá verze), FAKTA, KARTA, VLASTNOSTI opraveny.

## Akrostich: paměť sloupce za jeden řádek a opakování (`scripts/acrostic_order2.py`) — po recenzi
- sloupec prvních znaků řádků 2+ odstavce (A 1 271 řádků, B 1 671) proti (a) 200 simulacím čistého zvyku o jeden řádek s přechodovou tabulkou sloupce, (b) písmenům 297 textů zúženým na stejné třídy, četnosti a délky odstavců
- zisk ze znaku o dva řádky výš při známém řádku nad: A −0,104 (zvyk medián −0,126, 95 % −0,073; písmena 5 % −0,156, medián −0,047) → nerozlišuje, při téhle délce záporné i u písmen
- pozic z 1000 v opakované trojici: A 969,6 (zvyk medián 978,3; písmena 5 % 978,3, medián 988,5; podíl proudů písmen s hodnotou nejvýš takovou 0,01); B 970,3 (0,00)
- v opakované čtveřici: A 784,8 (zvyk 796,3; písmena 5 % 778,1, medián 853,9; podíl 0,06); B 780,1 (0,01)
- podíl simulací zvyku s hodnotou aspoň takovou: 0,28 / 0,96 / 0,71 (A), 0,23 / 0,87 / 0,62 (B) → sloupec je se zvykem o jeden řádek slučitelný ve všech třech mírách
- → akrostich v A: nepravděpodobný (opakuje trojice a čtveřice míň než 99 % a 94 % proudů písmen), v B padá; zvyk o jeden řádek stačí

## Věrnost koncovky a začátku jedním řezem (`scripts/ending_fidelity.py`, druhá část) — po recenzi
- řez první znak / prostředek / poslední dva znaky pro Voynich i texty; míra = (shoda − náhoda) / (1 − náhoda), tedy podíl dosažitelné shody nad náhodu; vzácné kmeny 2–6 výskytů | časté 20+
- koncovka: Voynich ruka 1 0,28 | 0,18, ruka 2 0,35 | 0,47, ruka 3 0,34 | 0,38; 297 textů 5 % 0,48 | 0,44, medián 0,70 | 0,74; Raši 0,44 | 0,75, Damírí 0,43 | 0,44, Platearius 0,74 | 0,70, Anonimo Romano 0,64 | 0,46
- začátek: Voynich 0,32 | 0,38, 0,51 | 0,71, 0,50 | 0,66; texty 5 % 0,68 | 0,64, medián 0,95 | 0,97; Raši 0,66, Damírí 0,79, Platearius 0,98
- → při stejném řezu je Voynich pod 5 % textů u koncovky (vzácné kmeny) i u začátku (vzácné kmeny); nejblíž jsou hebrejština a arabština. „Začátek si nedrží skoro vůbec“ neplatí (drží z třetiny až poloviny); časté kmeny rukou 2 a 3 jsou u začátku v rozsahu textů.

## Lamač s více znaky na písmeno (`scripts/homophone_solver.py`) — rodina otevřená recenzí
- klíč = libovolná funkce znak → písmeno (žíhání, 3 starty × 6000 kroků) proti modelu trojic písmen; první pokus bez omezení našel u prosté záměny „řešení“ s lepším skóre než pravý text a 12 % správných písmen (slévání vzácných písmen do častých) → přidána srážka za odchylku četností písmen rozluštěného textu od jazyka
- kalibrace, 16 textů (podíl znaků se správným písmenem, 5 % / medián; skóre): prostá záměna 94 % / 100 % (2,60 = otevřený text); dva tvary pěti nejčastějších písmen 80:20 100 % / 100 %; 50:50 61 % / 100 % (2,69); zvláštní tvar posledního písmene slova 85 % / 99 % (2,65); obojí 56 % / 96 % (2,74)
- Voynich B proti prvnímu textu každé z 74 jazykových skupin (medián otevřených textů 2,64): znaky jak jsou 5 % 3,33, medián 3,81; volné tvary sloučené 3,26 / 3,59; + srovnané mezery, bez písmene navíc a bez `p` v prvním řádku 3,13 / 3,56; (sloučená abeceda návodu) 3,42 / 3,77
- **kontrola: text návodu bez obsahu 3,32 / 3,72**
- nejblíž (otevřený text → rozluštěný Voynich): židovská arabština Maimonidés 3,18 → 3,26–3,27 (návod 3,41); furlanština 3,57 → 3,52 (návod 3,58); arabština Abú Bakr 3,12 → 3,43 (návod 3,38); latina Aegidius 2,85 → 3,23; páli 2,55 → 2,93; gruzínština 3,07 → 3,42; mongolština (návod) 2,67 → 2,92
- → s více znaky na písmeno se jazyku přiblíží i text bez obsahu; blízkost skóre nic nedokazuje. Rozhodne čtení rozluštěného textu.

## Slepé čtení výstupů lamače s více znaky na písmeno (`data/homophone_read/`, klíč `data/homophone_read_key.txt`)
- tři jazyky nejbližší podle skóre (židovská arabština Maimonidés, latina Aegidius, arabština Abú Bakr); každý čtenář tři vzorky naslepo: Voynich B (srovnané mezery, bez písmene navíc a `p` v prvním řádku, volné tvary sloučené) rozluštěný lamačem s 5 starty, text návodu `gen_e` rozluštěný stejně, skutečný text s 8 % chybných písmen
- skóre těchto běhů: Voynich 3,54 / 3,14 / 3,35, návod 3,45 / 3,47 / 3,46 (otevřený text 3,18 / 2,85 / 3,12); klíče skoro 1:1 (23 znaků → 19–21 písmen; návod 18 → 14–17)
- skutečný text: 3 ze 3 čte souvislé věty (98–99 %), určili dílo a místo
- Voynich: 3 ze 3 „ne“ (95–98 %); latina: náhodné zásahy `uita`, `perita` opakované desítkykrát, žádná fráze; židovská arabština: „řetězy samohláskových písmen“, pod 3 % skutečných slov; arabština: 15 % zásahů z pár typů, jednopísmenná slova
- návod: 3 ze 3 „ne“ (95–97 %)
- který z těch dvou vypadá víc jako jazyk: židovská arabština → návod (kmeny s různými předponami napodobují semitskou stavbu); arabština → návod, těsně; latina → žádný
- → Voynich po rozluštění lamačem s více znaky na písmeno není čitelnější než text bez obsahu. Nepokryto: ligatury (znak = dvě písmena), neslovní mezery; lamač v 5 % kalibračních případů obnoví jen 56–61 % písmen.

## Bez mezer: lamač a slepé čtení (`data/nospace_read/`, klíč `data/nospace_read_key.txt`)
- proud znaků bez mezer proti modelu trojic písmen jazyka bez mezer; lamač s více znaky na písmeno, 4 starty; 30 000 znaků
- kontrola: vlastní text bez mezer pod náhodnou záměnou: 100 % písmen ve všech šesti jazycích (latina Platearius, italština Anonimo Romano, hebrejština Raši, arabština Damírí, němčina Admont, židovská arabština Maimonidés)
- skóre (otevřený text / Voynich B se sloučenými volnými tvary / návod bez obsahu): latina 3,06 / 3,69 / 3,73; italština 2,99 / 3,47 / 3,50; hebrejština 3,81 / 3,54 / 3,56; arabština 3,63 / 3,27 / 3,40; němčina 3,31 / 3,75 / 4,04; židovská arabština 3,72 / 3,10 / 3,48
- → u semitských jazyků vyjde Voynich i návod „líp“ než skutečný text: nízkoentropický proud se dá namapovat na cokoli; skóre nic nedokazuje
- slepé čtení (židovská arabština, arabština, latina; tři vzorky po 2 400 písmenech bez mezer): skutečný text s 8 % chyb rozdělili na slova a přečetli 3 ze 3 (97–99 %, určili dílo); Voynich 3 ze 3 „ne“ (97–98 %); návod 3 ze 3 „ne“ (97–98 %); bližší jazyku: arabština → Voynich těsně, latina → Voynich těsně, židovská arabština → návod těsně
- popis obou: řetěz několika jednotek o 2–6 písmenech opakovaných s malou obměnou (`culeraculeraculera`, `אלהוא באלהוא`), žádná částice, žádná věta
- → ani při čtení bez mezer není Voynich čitelnější než text bez obsahu

## Páry rostlin určené předem a jen z obrázků (`scripts/plants/rating_sheets.py`, `data/plants/rating/`) — kotva mimo text
Postup zapsaný před vyhodnocením (5:10):
1. 96 výřezů rostlin z farmacie s nejlepší obrazovou shodou (DINOv2, `pairs.tsv`), ke každému tři kandidátní herbářové stránky v náhodném pořadí označené A, B, C; výřezy jsou bez textu, čísla folií na listech nejsou (24 listů po 4 řádcích, klíč `key.tsv`).
2. Tři agenti nezávisle, jen podle kresby: A / B / C / žádná, jistota vysoká / střední / nízká.
3. Pár je „předem určený“, když se aspoň dva shodnou na stejném kandidátu a oba mají jistotu aspoň střední. Seznam se zapíše do `preregistered.tsv` dřív, než se podívám na popisky.
4. Popisek výřezu přečtu ze skenu a dohledám v přepisu; kde to nepůjde jistě, pár vyřadím a zapíšu proč.
5. Test jako `label_test.py`: pořadí spárované herbářové stránky mezi všemi podle nejmenší upravené vzdálenosti popisku ke slovu stránky; kontrola = náhodné stránky; druhá kontrola = jiné popisky téže farmaceutické stránky.
Očekávání předem: u 24 slabých párů z literatury vyšlo 0,52 (žádný vztah), u 5 silných 0,21.

## Páry rostlin určené předem z obrázků: výsledek (`scripts/plants/prereg_test.py`, `data/plants/rating/`)
- hodnocení: tři agenti, 96 výřezů × 3 kandidáti naslepo; písmeno zvolili u 19 / 18 / 13 řádků, se střední jistotou u 4 / 3 / 4
- předem zapsané úrovně: 1 = aspoň dva se střední jistotou stejně (3 páry), 2 = všichni tři stejně (4), 3 = dva ze tří stejně (9); `preregistered.tsv`
- kontrola posuzovatelů: naslepo trefili tři páry známé z literatury (f89v2 ↔ f48r, f102r1 ↔ f37v, f102r2 ↔ f47v)
- popisky přečtené ze skenů (`labels.tsv`): 12 párů s popiskem (4 vyřazeny: u výřezu není čitelný popisek nebo stránka popisky nemá); 2 páry se dvěma možnými popisky, 2 přiřazené podle pořadí popisků
- pořadí spárované herbářové stránky (jak psáno / bez předpony / jen jádro): f89v1 `darshody` → f48r 0,46 / 0,79 / 0,52; f99v `arol` → f7r 0,58 / 0,61 / 0,61; f89v1 `otoikhy` → f36r 0,67 / 0,48 / 0,63; f99v `otal chor olekor` → f87v 0,92 / 0,93 / 0,50; f101v `sairaly otaldy` → f10r 0,89 / 0,94 / 0,86; f88v `otokol` → f36v 0,86 / 0,59 / 0,83; f89v1 `otorshos` → f7v 0,36 / 0,18 / 0,52; f89v2 `sheol chokam` → f36r 0,74 / 0,67 / 0,94; f99r `tsholdy` → f43r 0,12 / 0,19 / 0,41; f99v `otoldy` → f18v 0,58 / 0,33 / 0,08; f99v `saiino` → f93v 0,63 / 0,51 / 0,41; známý pár f89v2 `daseky` → f48r 0,37 / 0,19 / 0,26
- průměrné pořadí (p z 20 000 náhodných přiřazení; v závorce kontrola s jinými popisky téže farmaceutické stránky): úroveň 1, nové (2 páry) 0,520 (p 0,80) / 0,701 (0,97) / 0,565 (0,84); úrovně 1 a 2, nové (4) 0,658 (0,96) / 0,703 (0,98) / 0,566 (0,85); všechny nové (11) 0,620 (0,95) / 0,564 (0,81) / 0,574 (0,85); jen s jedním popiskem (8) 0,533 (0,68) / 0,459 (0,33) / 0,501 (0,49); kontrola 0,35–0,48
- → na párech vybraných předem a jen z obrázků se popisek slovům herbářové stránky nepodobá; nález I4 (5 silných párů, p 0,005, čtyři post hoc) se nepotvrdil. Omezení: shoda posuzovatelů většinou s nízkou jistotou; přiřazení popisků ruční.

## Přísný lamač ve čtyřech rozkladech textu na znaky (`scripts/solver_tokens.py`)
- první běh proti všem 463 textům se zastavil na dvouhodinovém limitu bez výstupu; zmenšeno na první text každé ze 74 jazykových skupin (otevřené texty pod vlastním modelem: 5 % 2,23, medián 2,64, 95 % 3,18)
- Voynich B, 5 % / medián: každý znak EVA zvlášť 4,07 / 4,58; glyfy 4,04 / 4,49; glyfy se sloučenými volnými tvary 3,75 / 4,28; časté skupiny jako znak (`qo`, řady `e`, `ain/aiin/air`, `ol`, `or`, `ar`, `al`, `dy`) 4,61 / 5,75
- nejmenší odstupy (otevřený text → Voynich): EVA furlanština 3,57 → 4,11, židovská arabština 3,18 → 4,04, polština 3,05 → 3,91; glyfy 3,57 → 4,04, 3,18 → 3,96, hebrejština Albo 3,04 → 3,97; sloučené 3,57 → 3,98, 3,18 → 3,74, arabština 3,12 → 3,79, polština 3,05 → 3,73; skupiny ge'ez 3,64 → 4,51, amharština 3,31 → 4,40
- → žádný rozklad nedá zásah; nejblíž sloučené volné tvary (odstup 0,41–0,68). Furlanský text je různorodá sbírka (slabý model).

## DRUHÁ RECENZE (nad tím, co přibylo po první) a opravy (kolem 5:45)
1. **Akrostich v A:** `acrostic_order2.scan` zužoval písmena na 10 tříd, sloupec A jich má 18 (10 vzácných) → rozdíl v opakování vzniká bez pořadí (zamíchaný sloupec 959,7 / 686,3, zamíchaný proud písmen 975 / 721). Po odečtení vlastního zamíchání: A +9,8 / +98,5, písmena medián +12,5 / +122,6; podíl proudů nejvýš jako sloupec 0,19–0,35 (trojice), 0,17–0,23 (čtveřice) → A ve 20.–30. percentilu, slučitelné s písmeny. B drží (0,03–0,04 / 0,01). Test „zvyk sedí“: na trojicích nemá sílu (skutečný proud písmen se od vlastního zvyku odliší v 5 %), na čtveřicích 64 % (A) a 85 % (B).
2. **`homophone_solver.letter_share`** průměroval P(a | kontext) přes všechny kontexty bez vah (22–52 % neviděných, tedy rovnoměrných): zploštělé četnosti, pravý text platil srážku 0,10–0,26 bitu na znak a klíč byl tlačen k 1:1. Opraveno: `Model.share` = skutečné četnosti písmen. Se skutečnými četnostmi (recenzent): Voynich proti Maimonidovi 3,12 a 3,24 (otevřený text 3,18), návod 3,21 a 3,42; rozluštěný Voynich má četnosti písmen 0,53 bitu od jazyka.
3. **Lamač není zkonvergovaný:** tři starty na stejném textu 3,16–3,83; rozdíly Voynich × návod × jazyk jsou pod šumem.
4. **Návod není kontrola obsahu pro skóre trojic:** Voynich se zamíchanými slovy bez mezer 3,53 a 3,26, nezamíchaný 3,54 a 3,10. Závěr stojí jen na slepém čtení.
5. **Kalibrace na jiné knize téhož jazyka** (varianta „obojí“): latina Platearius → Egerton 99,8 %; hebrejština Raši → Ramban 41 % (3,88 proti 3,22), jeden běh.
6. **Slepé čtení nemá kontrolu selhání lamače** (čtenáři dostali text s 8 % náhodných chyb, ne výstup s obnovou 41–61 %).
7. **Rostliny (`prereg_test.ranks`):** víceslovné popisky bral přes minimum (rozhodlo `chor`); krátké popisky mají pořadí skoro konstantní (`arol` stejná vzdálenost u 106 ze 128 stránek). Opraveno: průměr pořadí přes slova; hlavní číslo 8 jednoslovných párů 0,533 (p 0,68) / 0,459 (0,33) / 0,501 (0,49); všech 11 nových 0,584 / 0,528 / 0,554. Síla se zasazeným efektem (slovo stránky s jedním změněným znakem): 8 z 8 pravých → průměr 0,13, zachyceno 100 %; 5 z 8 → 0,27, 92 %; 3 z 8 → 0,38, 27 %; 2 z 8 → 0,44, 5 %. `tsholdy` → f43r má 0,12 / 0,19 (pořadí závisí na velikosti stránky, korelace −0,74).
8. Posuzovatelé: shoda nad náhodou (30 z 35 dvojic hlasů na stejném řádku, čekáno 12), ale jsou to běhy téhož modelu; dva další silné páry z literatury měli mezi kandidáty a nezvolili je.
9. Kosmetické: úprava „undone“ v `texts()` neodstraňuje písmeno navíc na řádcích 2+, jen první znak odstavce a `p` → `k` v prvním řádku (popis opraven); `h` a `c` jsou v syrovém čtení (`chephdy`); kontrola periodického klíče je jen pro periodu 7; popisky zodiaku jsou úvaha.
→ ranní update přepsán potřetí v dotčených částech; testy 8/8.

## Akrostich: přímý pokus sloupec rozlomit (`scripts/acrostic_solve.py`; `acrostic_order2.py` opraven)
- `acrostic_order2.py` po opravě (opakování jako přebytek nad vlastním zamícháním): A trojice 11,5, čtveřice 109,4 (podíl proudů písmen nejvýš takových 0,38 a 0,30; podíl simulací zvyku aspoň takových 0,80 a 0,49); B 14,7 a 85,8 (0,34 a 0,07; 0,33 a 0,24) → v A test nerozlišuje
- přímý pokus: sloupec prvních znaků řádků 2+ (A 1 321 znaků, 18 různých; B 1 937, 16) lámán přísným lamačem proti modelu trojic písmen bez mezer prvního textu každé jazykové skupiny (60 skupin s ≥ 30 000 slovy); srovnání s 12 simulacemi čistého zvyku o jeden řádek (přechodová tabulka sloupce) a se sloupcem zamíchaným v odstavcích
- kalibrace: skutečný text téže délky bez mezer pod záměnou: obnova písmen 5 % 24 % (A) a 1 % (B), medián 100 %; odstup skóre od simulací zvyku z téhož textu: 5 % 1,0 sd, medián 12,4 sd (A); 1,1 a 15,6 (B)
- sloupec: odstup od vlastních simulací zvyku A 5 % −2,20, medián −0,45, 95 % 0,81, nejvýš 1,06 (polština; rozluštěno 4,32, otevřený text 3,37); B −2,62 / −0,97 / 0,39, nejvýš 0,62; proti zamíchanému sloupci je lepší o 0,19 (A) a 0,06 (B) bitu na znak, tedy jen o to, co dělá vazba o jeden řádek
- → akrostich jako prostá záměna některého z 60 jazyků padá v A i v B (test skutečnou zprávu té délky vidí v asi 90–95 % případů); sloupec nemá nic nad pravidlo o jeden řádek. Otevřené: jiné kódování ve sloupci než prostá záměna.

## Kontrola slepého čtení: poznají čtenáři jazyk pod napůl špatným klíčem? (`scripts/read_samples_partial.py`, `data/partial_read/`)
- výhrada druhé recenze: čtenáři dostali jako kontrolu jen text s 8 % náhodných chyb, ne výstup napůl úspěšného lamače
- tři jazyky (latina Aegidius, židovská arabština Maimonidés, arabština Abú Bakr); každý čtenář naslepo tři vzorky po 400 slovech: skutečný text, kde je množina písmen soustavně zpermutovaná tak, že je špatně 42–49 % a 60–63 % písmen (9–23 písmen), a Voynich B rozluštěný lamačem s více znaky na písmeno
- skutečný text pod napůl špatným klíčem: 6 ze 6 „jazyk“ (93–98 %); čtenáři si opravy dopočítali a obnovili věty ve všech šesti (latina: „stomachi quoque vulnera sanat“ i při 62 % chyb; arabština: „ان شاء الله تعالى“, „الباب السابع والخمسون في مداواة“; židovská arabština: Gn 1 „וחשך על פני תהום ורוח אלהים“, „אלאסטקסאת אלארבעה“)
- Voynich: 3 ze 3 „ne“ (90–92 %), nic neobnoveno; důvody nezávislé na klíči: asi 10–12 písmen v oběhu, slova jako obměny jedné šablony, husté opakování téhož slova za sebou, žádná kostra funkčních slov, žádné ustálené fráze
- → slepé čtení má sílu i při napůl špatném klíči, pokud jsou chyby soustavné záměny písmen; rysy, podle kterých čtenáři jazyk poznávají, přežijí jakoukoli záměnu a Voynich je nemá. Nepokryto: zápisy, kde jednotkou není písmeno (ligatury, slabiky, zkratky), a slévání více písmen do jednoho znaku.

## TŘETÍ RECENZE (nad akrostichem a kontrolou čtení) a opravy (kolem 6:50)
1. **Akrostich (`acrostic_solve.py`):** kalibrační text měl plnou abecedu 21–33 písmen; sloupec má 18/16 znaků, ale prvních 8 pokrývá 97 % (A: `o` 0,20, `d` 0,18, `y` 0,17, `q` 0,15). Recenzentův přepočet na 5 jazycích (odstup od simulací zvyku): plný text A 7,9 / 14,5 / 0,14 / 7,7 / 9,9; text slitý na četnosti sloupce (10–14 znaků) A 1,69 / 1,65 / 1,78 / 0,76 / 1,12, B 1,93 / 5,66 / 2,23 / 3,19 / 9,55; sloupec sám −2,5 až +0,4. → v A test zprávu se slitými písmeny nevidí. Vyloučen je jen akrostich jako záměna 1:1 nad plnou abecedou, což plyne už z četností (čtyři znaky = 70 % sloupce).
2. **Kontrola čtení (`read_samples_partial.py`):** „soustavně špatná písmena“ jsou rotace uvnitř podmnožiny písmen, tedy pořád bijekce celého textu; rysy nezávislé na klíči ji přežijí z definice. Oba „skutečné“ vzorky každého čtenáře byl tentýž úsek → 3 nezávislé případy, ne 6. Voynich je odlišitelný povrchově (latina: 17 písmen proti 23, 200 různých slov proti 311, 12 opakování za sebou proti 1). → čtenáři poznají jazyk pod špatnou záměnou 1:1; pro klíč, který písmena slévá a štěpí, kontrola není.
3. `scan` bral abecedně první text skupiny a až pak filtroval délku: vypadlo 27 z 87 skupin, mezi nimi kastilština, katalánština, okcitánština, benátština, lombardština, němčina, stará čeština. Opraveno (první dost dlouhý text).
4. Odstup v sd je zašuměný (12 simulací, nezkonvergovaný lamač); u asi 5 % jazyků test nerozliší ani plný text.
→ akrostich přesunut z „padlo spolehlivě“ do „padlo slabě“; věta o kontrole čtení zúžena.

### 3. 10. 20:48 · Akrostich, celý běh po opravě (7:37)
`acrostic_solve.py`, 66 jazykových skupin (dřív 60), kalibrace i s textem slitým na třídy a četnosti sloupce.
- Sloupec proti simulacím zvyku o jeden řádek: A 5 % −2,21, medián −0,40, nejvýš 1,06; B 5 % −2,62, medián −1,00, nejvýš 0,72.
- Skutečný text s plnou abecedou: A 5 % 2,36, medián 11,28; B 5 % 1,06, medián 15,47.
- Tentýž text slitý na četnosti sloupce: A 5 % −0,30, medián 2,27, 95 % 6,55; B 5 % 0,00, medián 3,78, 95 % 42,2. Nad nejvyšší hodnotu sloupce vyčnívá v A u 70 % jazyků, v B u 85 %.
→ test zprávu se slitými písmeny vidí u většiny jazyků, ale ne u všech (síla 70 % / 85 %); akrostich zůstává „slabě vyloučený“. Recenzentův vzorek pěti jazyků byl pesimističtější než celý běh.

## Otevřená větev „písmo s více tvary na písmeno“: síto na skutečných textech v takovém písmu (2. 10. odpoledne)
`variant_script_sieve.py`, `data/variant_script_sieve.tsv`. První dlouhý text každé z 68 jazykových skupin (23 000 slov) přepsaný deseti písmy a puštěný přes 18 obecných faktů síta (Voynich B 18/18). První běh spadl na dělení nulou v `aba_ratio` (slova se neopakují); fakt se v tom případě počítá jako nesplněný.

| písmo | splněno (medián / nejlepší) | zisk slova ≤ 0,025 | entropie slov 8,4–9,6 | bity na znak 1,7–2,15 (medián) | pevnost pozic ≥ 0,75 | šev 0,15–0,45 |
|---|---|---|---|---|---|---|
| prosté | 4 / 9 | 0 z 68 (medián 0,357) | 31 | 1 (3,11) | 7 | 21 |
| volné tvary 80:20 u každého písmene | 3 / 7 | 47 (0,014) | 2 (11,3) | 0 (3,69) | 7 | 48 |
| volné tvary 50:50 | 4 / 9 | 67 (0,002) | 1 (11,9) | 0 (3,92) | 7 | 51 |
| koncové tvary | 5 / 10 | 0 (0,332) | 31 | 1 (2,98) | 68 | 26 |
| poziční tvary (začátek, uvnitř, konec) | 5 / 10 | 0 (0,332) | 31 | 1 (2,84) | 68 | 26 |
| slito do 12 znaků | 4 / 7 | 0 (0,450) | 31 | 0 (3,01) | 5 | 3 |
| slito do 8 znaků | 5 / 8 | 0 (0,489) | 31 | 0 (2,78) | 4 | 0 |
| 12 znaků + poziční | 5 / 8 | 0 (0,432) | 31 | 1 (2,77) | 68 | 5 |
| 8 znaků + poziční | 5,5 / 9 | 0 (0,477) | 31 | 1 (2,59) | 68 | 0 |
| 8 znaků + poziční + volné 80:20 | 4 / 7 | 31 (0,026) | 2 (11,1) | 0 (3,18) | 68 | 2 |

- Návaznost sousedních slov zmizí jen tehdy, když písař volné tvary střídá náhodně a často; tím se ale slovník rozpadne (entropie slov 11–12 bitů proti 8,4–9,6) a znaky nesou 3,2–3,9 bitu místo 1,7–2,15.
- Slévání písmen slovník drží, ale návaznost zesílí (0,45–0,49) a šev mezi slovy zmizí.
- Poziční tvary dají pevnost pozic a nic dalšího.
- Obojí najednou (zisk slova i entropie slov v rozsahu) má 1 řádek ze 680: havajština s tvary 50:50 (zisk 0,0237, na hraně; celkem 5 z 18).
→ souvislý text normálního jazyka v písmu z téhle rodiny Voynich nedá, a důvod je protisměrný tah: co skryje pořadí slov, rozbije slovník. Výhrady: rodina je moje (10 písem); slévání je mechanické (písmeno i podle četnosti → znak i mod N), volné tvary nezávislé kostkou; tvary volené podle sousedního znaku tu nejsou. Neprošlo recenzí.

## Přestavba dokumentů na „knížku“ (2. 10. odpoledne, zadání RemoteFox)
- projekt přesunut do `syncthing/public/tmp/voynich`, na starém místě symlink; prezentace `index.html` + `site/` (`scripts/build_site.py`)
- kořen = čtecí kapitoly: `KARTA.md`, `VLASTNOSTI.md` (přepsáno do souvislého textu), `HYPOTEZY.md` (přepsáno, z `docs/`), nové `PISARI.md`, `TODO.md`, `EXPERIMENTY.md` (221 položek, sestavil agent z FAKTA, logu a archivu)
- `docs/vystupy/` zrušeno: deník dvou nocí, ráno 30. 9. a ranní update 2. 10. jsou nahoře v tomto souboru jako Vyprávění; shrnutí pro kamaráda zahozeno; `writeup_*` → `docs/pozorovani/hranice_slov.md`, `poradi_slov.md`; `KATALOG.md`, `PARALELY.md`, `navod_pisare.md` → `docs/gramatika/`; `JAZYKY.md` → `data/`
- `docs/archiv/constraints.md` rozpuštěn: měřené položky jsou v `EXPERIMENTY.md` se současnou platností, zbylé údaje doplněny do FAKTA (D15, E4, I7, J), `HYPOTEZY.md` a `TODO.md`
- `parallels.py` píše k paralelním místům vysvětlení, tabulku proti zamíchaným stránkám (≥ 28: 14 proti 1; ≥ 20: 213 proti 133), odkazy na skeny a výřezy řádků z `images/paralely/`
- archiv zrušen: `hypotheses.md` a `hypothesis_card.md` jsou ve Vyprávění, `forward_results.txt` a `period_results.txt` v `data/`, starý README a předávka zahozeny (obsah je v tomto logu, `EXPERIMENTY.md` a `README.md`)
- `README.md` rozpuštěn: mapa je v `KARTA.md`, spouštění, sdílené moduly a pasti na konci `EXPERIMENTY.md`
- přibylo: `RUKOPIS.md` (historie, znaky, přepis, podoby A a B), `docs/popisky/` (49 stránek, kroužky u lázní), `docs/clanky/NAMETY.md`, `docs/reserse/LITERATURA.md` (200 položek, 170 ověřených na webu), popsané znaky v `images/paralely/`, všech 210 skenů z Yale v `data/scans/`

## Syntéza gramatiky a tři testy z ní (2. 10. odpoledne)
- agent přečetl všechny dokumenty, tři pokusy o gramatiku, pozorování a popisky → `docs/gramatika/SYNTEZA.md`. Verdikt: tvarosloví bez skladby, a většina toho tvarosloví je pravopis polohy; jméno od slovesa odlišit nejde. Po odečtení polohy zbývá ve slově jádro a rodina koncovky. Jediný kandidát na pořadí slov: `chol daiin` u ruky 1.
- **T2, `chol daiin` (`scripts/grammar_tests.py`)**, ruka 1, jen vnitřní místa řádku (7 445 slov): `chol` před `daiin` 21×, za ním 5×; zamíchaná vnitřní slova 11,2 / 11,4; zamíchání, které drží slovo v jeho pětině řádku, 9,9 / 7,5 → poloha v řádku to nevysvětlí. Ostatní slova na `-ol` před / za `daiin` 60 / 34, všechna slova na `-l` 90 / 47 (čekáno 58 / 50); slova na `-r`, `-n`, `-y` skoro bez směru (0,50–0,58). Z druhé strany: po `chol` slovo na `-n` 47×, před ním 22×.
- → je to šev znaků (`-l` → `d-`), který má i ruka 1; `chol` je o něco silnější než ostatní slova na `-l` (0,81 proti 0,63 na 26 případech, asi jedna ku pětadvaceti náhodou). Pořadí slov to není.
- **T1, je popisek jen slovo, za kterým nic není?** Lázně, jednoslovné popisky (99) / poslední slovo řádku (716) / vnitřní slovo (4 754): koncovka `-y` 27 / 26 / 11 %, `-ey` 0 / 4 / 8 % → konec ano, stejný jako na konci řádku. Začátek `o-` 63 / 29 / 22 %, `qo-` 3 / 16 / 26 %, bez začátku 6 / 39 / 42 % → popisek nemá slovo před sebou, proto výchozí `o-`. Ale jádro: vysoký znak 67 / 33 / 53 %, začíná `ch`/`sh` 1 / 11 / 27 %, prázdné jádro 2 / 19 / 17 %.
- → popisek není jen tvar konce řádku: má i jiná jádra (vysoký znak ano, `ch`/`sh` a slova bez jádra skoro ne).
- **T7, chovají se „popisková“ slova jako obsahová?** Ruce 2 a 3, 75 stránek, typy s 5–60 výskyty; na kolika stránkách slovo stojí proti náhodnému rozmístění (pod 1 = drží se stránek): jádro s vysokým znakem 0,93 (299 typů), začíná `ch`/`sh` 0,90 (79), zbytek 0,93 (167). Jako popisek se vyskytne 17 % / 10 % / 18 % typů.
- → žádný rozdíl. Slova stavěná jako popisky se nedrží stránek víc než ostatní; druh „jméno“ se v rozložení po stránkách neprojeví.

## Hesla bez pořadí řeči v písmu se švem (`scripts/seam_script_sieve.py`, `data/seam_script_sieve.tsv`)
Spojení dvou otevřených větví. 68 jazykových skupin, 23 000 slov, 18 obecných faktů. „Seznam“ = slova zamíchaná v blocích po 300. „Šev“ = první znak slova má tři tvary a vybírá ho poslední znak předchozího slova v řádku (první slovo řádku má čtvrtý tvar); „měkký šev“ platí v 60 % případů.

| písmo | splněno 5 % / medián / nejlepší | zisk slova | šev 0,15–0,45 | vazba uvnitř řádku | entropie slov 8,4–9,6 | typů/tokenů 0,12–0,26 | bity na znak (medián) | shluky častých slov |
|---|---|---|---|---|---|---|---|---|
| text, poziční tvary | 3 / 5 / 10 | 0 z 68 | 26 | 12 | 31 | 27 | 2,84 | 43 |
| text, poziční + šev | 2 / 3 / 8 | 0 | 0 (1,44) | 0 | 5 | 10 | 3,12 | 24 |
| seznam, prostý zápis | 4 / 7 / 9 | 68 | 0 (0,03) | 0 | 31 | 27 | 3,11 | 4 |
| seznam, poziční | 5 / 7 / 9 | 68 | 0 (0,04) | 0 | 30 | 27 | 2,84 | 3 |
| seznam, poziční + šev | 4 / 5 / 9 | 68 | 0 (1,34) | 0 | 4 | 6 | 3,13 | 3 |
| seznam, poziční + měkký šev | 6 / 7 / 10 | 68 | 12 (0,50) | 68 | 3 | 6 | 3,14 | 2 |
| seznam, 8 znaků + poziční + šev | 4 / 6 / 9 | 68 | 0 (1,30) | 0 | 5 | 7 | 2,87 | 2 |
| **seznam, 8 znaků + poziční + měkký šev** | **7 / 8 / 11** | 68 | **64 (0,41)** | **68** | 4 | 8 | 2,88 | 2 |
| totéž + volné tvary 80:20 | 5 / 6 / 10 | 68 | 18 | 68 | 0 | 0 | 3,46 | 3 |

- Šev jako vlastnost písma jde: s měkkým švem (60 %) vyjde vazba přes mezeru i uvnitř řádku do Voynichova rozsahu a přes konec řádku mizí. Tvrdý šev je třikrát silnější než ve Voynichu.
- Seznam dá nulovou návaznost zadarmo (to je definice zamíchání).
- Co nejde: slovník. Tři tvary začátku rozmnoží slova (entropie 10,6–10,8 bitu proti 8,4–9,6; různých slov 38–39 % proti 12–26 %). Znaky nesou 2,9–3,1 bitu místo nejvýš 2,15. A zamíchaný seznam nemá shluky častých slov (1,05 proti 1,25–2).
- „Poslední znak proti slovu jako prediktor“ přestřelí (medián 4–5, Voynich 1,05–3).
- → větev „hesla + písmo se švem“ nepřekoná dosavadní nejlepší (zkratka nad seznamem, 16 z 21). Chybí jí totéž co všem zápisům skutečných slov: Voynich má málo jader a předvídatelné znaky, a to dá jen silné zkrácení, nebo postup bez obsahu. Neprošlo recenzí.

## Zkratka nad hesly, tři opravy (`scripts/keyword_cipher.py`)
13 textů (první text každé páté jazykové skupiny), 21 faktů; zkratka „první dvě písmena → jádro, poslední písmeno → třída koncovky, koncovka volená podle návaznosti“ a „souhlásky + poslední samohláska“, vždy nad seznamem (slova zamíchaná po 300).

| úprava | první dvě + poslední: medián / nejvýš | souhlásky + samohláska: medián / nejvýš |
|---|---|---|
| jako dřív | 15 / 16 | 12 / 15 |
| koncovka nehledí přes konec řádku | 16 / 17 | 13 / 16 |
| + dvě slova bez mezery (7 %) | 14 / 17 | 13 / 17 |
| + bez 50 nejčastějších slov podkladu | 15 / 16 | 14 / 16 |
| + bez 50 nejčastějších + bez mezery | 14 / 15 | 13 / 14 |
| + bez 150 nejčastějších + bez mezery | 13 / 15 | 13 / 14 |

- Konec řádku: vazba přes zalomení zmizí, jak má; +1 fakt.
- Slova bez mezery: jednorázových slov přibude, ale rozbije se úzký rozptyl délky slov (padá ve 13 ze 13). Voynich má slepence i úzký rozptyl délek zároveň; náhodné lepení celých slov to tedy není.
- Hesla bez funkčních slov: shluky častých slov nevzniknou (padá dál skoro všude; u „souhlásky + samohláska“ v 9 ze 13) a pokrytí deseti nejčastějšími slovy i entropie slov se zhorší.
- Co padá skoro vždy, ať se udělá cokoli: podíl jednorázových slov, pokrytí deseti nejčastějšími slovy, shluky častých slov, opakování ob jedno, poměr „poslední znak proti slovu“.
- → strop zkratky nad hesly je 16–17 z 21. Tři opravy, které se nabízely z rukopisu, ho neposunou.

## Zkratka nad podkladem, který má shluky sám (`scripts/keyword_cipher.py bursty`)
Dvacet textů s nejsilnějšími shluky častých slov v originále (`data/burst_scan.tsv`; 16 z nich dost dlouhých), zkratka nad seznamem (slova zamíchaná po 300), koncovka nehledí přes konec řádku; 21 faktů.

- **„první dvě písmena + třída konce“:** medián 16, **nejvýš 19**: německá pozemková kniha (Žarov; padá podíl jednorázových slov 0,36 a pokrytí top 10 0,14) a kastilská encyklopedie *De proprietatibus rerum* (padá podíl jednorázových slov 0,42 a shluky 1,09). Dál 18 maďarský kodex, 17 Rází, kastilský astrologický spis, Zurara, Poridat.
- shluky před zkratkou → po ní: pozemková kniha 2,78 → 1,41, encyklopedie 2,23 → 1,09, Rází 2,62 → 1,08, tamilské hymny 4,23 → 1,07; do rozsahu 1,25–2 se po zkratce vejdou 4 texty ze 16. Zkratka slévá mnoho slov do jednoho tvaru a tím shluky ředí.
- podíl jednorázových slov padá u všech 16 (0,21–0,53; Voynich 0,58–0,74): zkratka dělá uzavřený slovník.
- bez 50 nejčastějších slov podkladu: medián 15, nejvýš 17.
- **„smíšená“ zkratka** (slovo, které je v podkladu nejvýš dvakrát, se píše úplněji: první tři souhlásky a poslední samohláska; ostatní jako dřív): podíl jednorázových slov 0,52–0,65 (v rozsahu u poloviny textů), shluky v rozsahu u 7 ze 16, ale medián 14,5: rozbije se entropie slov (až 10–12 bitů), rozptyl délky a bity na znak. Nejvýš 19 (kastilský astrologický spis *Judizios de las estrellas*: padá jen podíl jednorázových slov 0,56 a pokrytí top 10 0,14), encyklopedie 18, pozemková kniha 17.
- pokrytí deseti nejčastějšími slovy vychází skoro všude nízko (0,03–0,19; Voynich 0,18–0,28).
- → zkratka nad hesly z rejstříku, encyklopedie nebo astrologického spisu dá až 19 z 21; generátor bez obsahu 19–21. Výhrady: (1) tři nejlepší texty jsou vybrané z dvaceti a ze dvou zkratek, medián je 14,5–16; (2) tabulky jader a koncovek jsou z Voynichu, takže fakta o tvaru znaků procházejí zadarmo, stejně jako u generátoru; (3) „seznam“ je zamíchání po 300 slovech, skutečné rejstříky pořadí slov mají (F11) a nulovou návaznost tu vyrábí právě to zamíchání; (4) bez recenze.

## Testy T4–T6 ze syntézy gramatiky (`scripts/grammar_tests2.py`, spočítal agent)
- **T4, říká koncovka něco o druhu slova, nebo je to šev?** Podobnost okolí u slov se stejnou koncovkou a jiným jádrem, zvlášť vlevo a vpravo, proti slovům zamíchaným na stránce mezi místy stejného druhu: B vlevo 1,10 (zamíchané 1,03 ± 0,02), vpravo 1,47 (1,04); A 1,13 (1,06) a 1,29 (1,08). 14 skutečných textů: vlevo 1,32–2,76, vpravo 1,08–2,38, u 11 ze 14 je levá strana silnější. Zasazený signál vlevo se najde při 30 % míst (1,16), při 10 % ne.
- T4b v tisícinách bitu: koncovka → koncovka předchozího slova při daném začátku: B 278 proti permutaci 224 (přebytek 54), A 348 proti 324 (24); o dvě místa dál zbývá B 17, A 21 → sousedům vlastní je v B asi 35, v A nic; skutečné texty 40–165. Zbytek v B je ozvěna téže koncovky (`-edy` po `-edy` 534× proti čekaným 343, orientačně).
- → podobnost okolí při stejné koncovce je ve Voynichu hlavně vpravo, tedy šev; jazyky to mají obráceně. Koncovka slovo do třídy neřadí. Výhrada: jestli šev sahá až do koncovky dalšího slova, levý zbytek v B je taky šev.
- **T5, je `d` jedna vrstva v A i v B?** Po stránkách (182 stránek od 60 slov), na 100 slov, stránky seřazené podle podílu `che` proti `cho`: volné `d`-slovo (`daiin`, `dy`, `dar`…) 11,2 → 3,7; přilepené `-od…` 3,3 → 1,3; přilepené `-ed…` 0,1 → 22,8; součet 14,5 → 27,8 (1,91×; simulace stejného součtu 0,92–1,09). Uvnitř A (první dvě pětiny) součet drží: 14,5 a 13,5.
- → v silné podobě padla: `-edy` v B není přilepené volné `d` z A, je to z větší části nová koncovka (sedí s H1, `chol` ↔ `chedy`). Uvnitř A se volné `d` za `-od…` mění při stejném součtu.
- **T6, drží se slovo jednoho hesla v receptech?** 292 odstavců; dvojice (odstavec, základní tvar slova) aspoň na dvou řádcích a ne v sousedních odstavcích: 391, slova zamíchaná 384 ± 19, řádky zamíchané 380 ± 17. Latinský herbář (Egerton 747) 1 318 proti 854 (17 sd), Platearius 959 proti 566 (21 sd). Zasazené vlastní slovo: v 10 % odstavců se nenajde, ve 25 % 3,0–3,7 sd, v 50 % 5,8–7,2 sd.
- → slov vázaných na odstavec není víc než v zamíchaném textu; vyloučeno je, že vlastní slovo má čtvrtina hesel a víc. Skutečný herbář i lékařský spis je mají výrazně.
- k prověření: G1 říká „sousedé nemají shodu koncovek“ (1,04), T4b vidí ozvěnu `-edy` → `-edy`; srovnat obě míry.

## Zkratka nad hesly v původním pořadí, bez míchání (`scripts/keyword_cipher.py ordered`)
První dost dlouhý text každé jazykové skupiny; z podkladu vypadne 0, 200 nebo 500 nejčastějších slov, zbytek se v původním pořadí zapíše zkratkou „první dvě písmena + třída konce“ (koncovka nehledí přes konec řádku). Nic se nemíchá.

| podklad | textů | zisk slova: 5 % / medián | zisk ≤ 0,025 (jako Voynich) | fakta: medián / nejvýš z 21 |
|---|---|---|---|---|
| všechna slova | 63 | 0,019 / 0,092 | 5 | 15 / 17 |
| bez 200 nejčastějších | 62 | 0,002 / 0,015 | 44 | 14,5 / 18 |
| bez 500 nejčastějších | 47 | 0,000 / 0,006 | 42 | 15 / 19 |

- Návaznost slov tedy zmizí i bez míchání: stačí, že se běžná slova vynechají a zbytek se ztrátově zkrátí. V prostém textu má proud vzácných slov po vyhození 200 nejčastějších zisk medián 0,065 (F13); zkratka ho srazí na 0,015.
- Míra sílu má: se všemi slovy vidí pořadí u 58 textů ze 63 (medián 0,092).
- Nově ale často padá „opakované dvojice proti zamíchanému textu“ (nad 1,6): pořadí prosakuje do opakovaných dvojic slov, které Voynich skoro nemá. A dál jednorázová slova, entropie slov, pokrytí top 10, „poslední znak proti slovu“.
- nejvíc faktů: svahilský Nový zákon 19 (bez 500), kečujský, maorský a tagalský 18.
- → hlavní výhrada proti heslům („nulovou návaznost dělá umělé zamíchání“) padá: stačí vynechávat běžná slova. Zbývá jiná: opakované dvojice a nejspíš i delší opakované řady, které pevný zápis v pořadí řeči zachová a Voynich u rukou 1 a 3 nemá (F18). To je další test.

## Opakované řady slov u hesel ve zkratce (`scripts/keyword_cipher.py repeats`)
Pozic z 1000 uvnitř řady 2 / 3 / 4 / 5 slov, která stojí v prvních 10 000 slovech dvakrát (text jako jeden proud):

| text | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| Voynich A | 357 | 36 | 0,5 | 0 |
| Voynich B | 493 | 98 | 4,8 | 0 |
| prosté texty, medián (63) | 517 | 221 | 106 | 50 |
| zkratka, všechna slova, medián | 296 | 32 | 5,2 | 1,0 |
| zkratka, bez 200 nejčastějších, medián | 102 | 8,9 | 0,8 | 0 |
| zkratka, bez 500 nejčastějších, medián | 80 | 5,9 | 0,8 | 0 |

- Zkratka s volnou koncovkou opakované řady maže: ze 106 pozic ve čtveřicích zbude 5 (všechna slova) nebo 0,8 (hesla). Hesla v pořadí řeči tedy na opakovaných řadách nepadají; F18 je nevylučuje.
- Rozdíl je na druhou stranu: hesla bez běžných slov mají opakovaných dvojic a trojic několikrát míň než Voynich (102 a 9 proti 357–493 a 36–98). Voynich má hodně opakovaných dvojic, protože má pár velmi častých slov; zkratka nad hesly má slovník plošší (pokrytí top 10 kolem 0,14 proti 0,18–0,28) a zároveň míň jednorázových slov.
- Se všemi slovy sedí dvojice a trojice na Voynich A (296 a 32), ale návaznost slov je pak vidět (zisk medián 0,092).
- → co hesla nedávají, je tvar slovníku: Voynich má těžší hlavu (pár slov pořád dokola) i delší ocas (jednorázová slova) než zkratka. Vynechání běžných slov srazí návaznost, ale hlavu usekne.

## Popisky zodiaku jako číselná řada 1–30 (`scripts/zodiac_order.py`)
12 stránek, 294 popisků, prstence a pořadí po obvodu z přepisu. Každá míra proti týmž popiskům zamíchaným uvnitř stránky; kontrola: tytéž prstence popsané římskými číslicemi a latinskými číslovkami 1–30, s pětinou popisků nahrazenou jiným číslem, jednou se začátkem tam, kde ho má přepis, jednou s náhodným začátkem a směrem na každé stránce.

| míra | Voynich | zamícháno | odstup | kontroly (odstup) |
|---|---|---|---|---|
| popisek dvakrát na své stránce | 7 | 4,1 ± 1,8 | +1,6 sd | −9 až −11 sd (čísla se neopakují) |
| podíl popisků, které jsou na dvou a více stránkách | 8,9 % | | | 100 % |
| podobnost sousedů na prstenci | 0,335 | 0,325 ± 0,009 | +1,2 | +11 až +13 |
| podobnost na stejném místě dvou stránek | 0,283 | 0,281 ± 0,004 | +0,5 | +63 až +74 (známý začátek) |
| totéž při nejlepším posunu a směru | 0,338 | 0,339 ± 0,002 | −0,5 | +72 až +83 (i při neznámém začátku) |
| co říká místo o prvních dvou znacích (bity) | 0,386 | 0,410 ± 0,026 | −0,9 | +20 až +29 (známý začátek) |
| co říká místo o posledních dvou znacích | 0,463 | 0,470 ± 0,031 | −0,2 | +10 až +21 |
| střídání `ok` a `ot` po obvodu | 68 | 64,8 ± 4,9 | +0,7 | −5,5 až −7 (desítky jdou v blocích) |

- → popisky zodiaku nejsou číselná řada: ani stupně, ani dny, ani pořadí. Nic z toho, co by řada musela mít, tam není, a každou z těch věcí test na kontrole vidí desítkami směrodatných odchylek, i když nezná začátek a směr počítání.
- `ok`/`ot` nejsou desítky: střídají se jako při náhodném pořadí.
- popisky se na stránce opakují o něco víc než náhodou a mezi stránkami se skoro nesdílejí.
- vyloučeno není: jména (30 různých jmen na stránku, jiná na každé), nebo čísla psaná pokaždé jinak bez jakéhokoli systému.

## ČTVRTÁ RECENZE (nad síty písem a testy ke gramatice) a opravy
Chybu v kódu, která by měnila čísla, recenzent nenašel. Našel, že čtyři závěry byly silnější než měření.
1. **„Hesla se švem nepřekonají 11 z 18“ je dané parametry, ne hypotézou.** Štíhlejší šev (dva tvary místo tří, jen u slov začínajících jedním nebo dvěma nejčastějšími znaky, bloky po 100) dá na 68 textech medián 10–11, nejvýš 14 z 18; entropie slov v rozsahu u 27–30 textů (u mě 4), typů/tokenů 25–33 (8), shluky 36–44 (2), šev 55–65. Slovník i šev tedy vyjdou najednou. Zbývá: bity na znak (1–4 z 68), rozptyl délky slova, Zipfův poměr, ABA. Parametry zvolil recenzent po zkoušce na třech textech, je to důkaz, že strop není 11, ne odhad stropu.
2. **„Zamíchaný seznam nemá shluky častých slov“ je artefakt.** Míra počítá v blocích po 200, já míchala po 300: prostý seznam zamíchaný po 300 má shluky v rozsahu u 4 z 68 textů, po 100 u 43. A tři tvary začátku drobily častá slova.
3. **„X z 18“ přeceňuje shodu.** Počasí koncovek je u přepsaných textů vždy 0 (dělí slovo Voynichovými koncovkami), takže jmenovatel je 17. Rozptyl délky slova žádné z písem nemění. Pevnost pozic 1,000 u pozičního písma je tautologie. Vazbu uvnitř řádku a přes konec řádku nemůže souvislý text s umělými řádky splnit zároveň. U nejlepšího písma se švem je 7 splněných faktů dáno konstrukcí; medián 8 = 7 z konstrukce + 1 z deseti zbylých.
4. **Zisk slova u volných tvarů padá, protože míra oslepne.** Zasazená dvojice slov (po slově s 50 % jeho pevný partner): prosté písmo 0,70–0,92, volné tvary 80:20 0,03–0,09, 50:50 0,005–0,018, tedy pod prahem 0,025 i pro signál třikrát silnější než řeč. Zisk roste s délkou textu (0,016 při 23 tisících slov, 0,051 při 368 tisících). „Co skryje pořadí slov, rozbije slovník“ je tedy jedna věc viděná dvakrát: míra oslepne právě tehdy, když se slovník rozdrobí. Drží jen: v žádném z 18 písem (10 mých, 8 recenzentových) nevyšel u souvislého textu zisk slova a entropie slov zároveň; nejvýš 10 z 18.
5. **P10, „popisek má jiná jádra“ je délka slova.** Popisky jsou delší (5,30 znaku proti 4,44). Při stejném rozložení délek: vysoký znak 66,7 % popisky, 70,2 % vnitřní slova. Začátek `ch`/`sh` 1 % proti 21,5 % u vnitřních slov stejné délky, ale 4,4 % u prvních slov řádků: popisek se chová jako první slovo řádku (nic před ním).
6. **P11, test rozložení po stránkách vidí jen silný signál:** poznal by, kdyby se stránek držela aspoň třetina typů třídy; desetinu jmen na dvou stránkách ne.
7. **P9 drží, ale čísla byla slabá.** „Všechna slova na `-l`“ 90 / 47 jsou skoro jen slova na `-ol`; základ není 0,50, ale 0,55 (`daiin` táhne ke konci řádku). Lepší číslo: slovo na `-l` před / za slovem na `d-` jiným než `daiin` 165 / 91 (0,64 proti 0,55). `chol` se od ostatních slov na `-l` průkazně neliší.
- důsledek pro moje pokusy se zkratkou nad „seznamem“ (bloky po 300): padání na shlucích častých slov tam může být zčásti týž artefakt; pokusy v původním pořadí (`ordered`) se to netýká.

## Čtení textu s vyznačenými popiskovými slovy: lázně (dva čtenáři, 2. 10. večer)
Nápad RemoteFox: u každého slova textu, které někde stojí jako popisek, připsat, u čeho stojí, a číst po stránkách. Podklady: `data/cteni_popisky/`, mapy a výřezy popisků v `images/popisky/`, seznam `docs/popisky/SLOVA.md` (801 slov ve 1 037 popiscích; označené je každé čtvrté slovo textu). Čtenář 1: f75v, f77r, f77v, f78r → `docs/pozorovani/popisky_lazne_1.md`; čtenář 2: f80r, f82r, f82v, f84r → `docs/pozorovani/popisky_lazne_2.md`. Jen čtení, počty ruční.
- oba nezávisle: smysl nevzniká. Po dosazení věcí vycházejí řetězy „trubka, žena, trubka, hvězda“ bez čehokoli, co by neslo děj.
- proč: (1) mezi popisková slova patří nejběžnější slova lázní (`shedy`, `qokal`, `dar`, `daiin`), takže označený je skoro každý řádek; (2) slovo neukazuje na jeden druh věci (`okain` je žena i trubka, `dar` voda i kus rostliny, `shedy` trubka i žena); (3) označená slova stojící vedle sebe mají společnou koncovku nebo jádro, tedy módu stránky; (4) text u kresby o kresbě nemluví (`okedy` na f84r stojí nejdál od bazénu, kde je popiskem).
- popisky jedné kresby jsou řada tvarů jednoho jádra v módě stránky: f80r `okaly okary okar okan okolo`, f82v `otechdy otedy otedal otedol oteedy`, f75v `ytedy otedy oteey qotedy` pod sebou. To vysvětluje přebytek popiskových slov na vlastní stránce (I13) bez toho, že by text mluvil o postavách.
- část „věcí“ je poloha v řádku: `dshedy` (popisek postavy f84r) je v textu 18× z 19 první slovo řádku, tedy `shedy` s řádkovým `d-`; `lol` (popisek bazénu f75v) stojí 17× z 22 na okraji řádku.
- dvě místa, kde nápad drží: `olkeedy` na f82v leží třikrát ve výšce postavy, u které je popiskem (f82v.18, .23, .29), a `olkol` (v celém textu dvakrát) je jednou v řádku nad svou kresbou (f82v.37); f75v.7 má čtyři popisky téže stránky v jednom řádku. Čtenář sám: řádek 18 je řada tvarů `k` + `eedy`, písař mohl popisek opsat z konce řádku.
- popisky f75v.18–37 („u postavy“) jsou napsané po dvou ve sloupcích nad ženami; stejně dobře to jsou popisky rour.
- chyba v podkladech, opravená: souřadnice popisků pro f75v, f77r, f77v, f78r byly v měřítku zmenšeniny (1800 px), takže mapy a výřezy těch čtyř stránek mířily jinam. Čtenář 1 si polohy určil sám ze skenu. Přepočítáno, překresleno.

## Čtení popisků farmacie proti herbáři (jeden čtenář, 2. 10. večer)
`docs/pozorovani/popisky_farmacie.md`. 13 vzácných slov u 16 kusů rostlin ve farmacii; u každého všechny herbářové stránky, kde slovo stojí v textu, s pohledem na výřez kusu a na sken rostliny. Jen čtení, jedny oči.
- z 25 dvojic slovo → herbářová stránka: podoba kresby zřetelná 0, slabá až zřetelná 1 (`sary`, tmavý hvězdicový kořen f99v.17 → f47v, kde slovo stojí dvakrát), slabá 2, žádná 22.
- dvakrát vzorec „slovo na líci listu, podobná rostlina na rubu“: `otoldy` (f99v.2) stojí na f44v.1 a podobný kořen je na f44r; `opchor` (f100v.3) na f13r.1 a rostlina na f13v. Oba obrazové páry jsou v rešerši už dřív, nezávisle na slově. Hledáno dodatečně.
- proti „popisek = jméno rostliny“: `otoldy` stojí u tří kusů, které si nejsou podobné; táž slova jsou popisky i u hvězd a v diagramech (`otoldy` v rozetách, `sary` f67v2, `okos` f68r3); kde obrázek zřetelně sedí, slovo chybí; `sary` a `okary` stojí skoro vždy na konci řádku, `opchor` v prvním řádku stránky.
- → nápad na vzácných slovech nesedí. K ověření počtem: líc a rub listu u obrazových párů z rešerše.

## Popisek kusu rostliny a druhá strana herbářového listu (`scripts/plants/leaf_test.py`)
Domněnka čtenáře farmacie: slovo popisku stojí na jedné straně listu, podobná rostlina na druhé. Tytéž páry a táž míra jako `label_test.py` (nejmenší vzdálenost popisku ke slovu, pořadí mezi všemi stránkami nebo listy, 0,5 = žádný vztah).
- druhá strana listu, všech 28 párů: 0,415 (p 0,039) jak psáno, 0,386 (p 0,008) bez začátku slova; celý list 0,447 (p 0,12) a 0,422 (p 0,043); spárovaná stránka sama 0,461 (p 0,21).
- bez dvou párů, ze kterých domněnka vznikla (`otoldy` f44r, `opchor` f13v): druhá strana 0,446 (p 0,14) a 0,411 (p 0,035); celý list 0,477 a 0,443.
- osmnáct testů (tři jednotky × dvě podoby slova × tři skupiny párů), nejlepší nezávislý výsledek p 0,035 → spolehlivý vztah k druhé straně listu není. Silné páry (5) zůstávají jako dřív: stránka sama 0,206, p 0,006.

## Slova jako indexy do stromového slovníku (`scripts/tree_index.py`; hypotéza od kralyka)
Slovo = cesta předpona → jádro → koncovka do slovníku; strom je redundantní a platí pravidlo „cestu už použitou na řádku nepoužiješ“. Kontrola: text rukopisu s předponami rozdanými podle pravidla. Ruce 1 / 2 / 3.
- stejný tvar podruhé na řádku, na 1000 slov: 35,9 / 46,2 / 30,5; slova zamíchaná uvnitř stránky 29,2 ± 1,3 / 36,5 ± 1,6 / 22,8 ± 1,2; kontrola podle pravidla 31,1 / 31,9 / 18,8 → víc než náhoda, ne míň.
- totéž heslo (jádro + koncovka) dvakrát na řádku, stejná předpona: 66 / 62 / 51 % (na různých řádcích stránky 55 / 62 / 52 %; kontrola 0 / 3 / 4 %); stejný vysoký znak 68 / 63 / 64 % (68 / 63 / 60 %).
- hádání předpony: vždy nejčastější 59,7 / 57,6 / 51,0 %; z posledního znaku předchozího slova 58,7 / 69,7 / 69,0 %; navíc s předponami použitými dřív na řádku 63,0 / 69,3 / 68,9 %.
- zisk z předchozího hesla 0,003 / 0,000 / 0,003 bitu (celá slova 0,003 / 0,001 / 0,002).
- → pravidlo o řádku padá, index do slovníku jazyka v pořadí řeči padá; stavba slova jako cesty sedí; předpona není patro slovníku, je to šev. Sepsáno v `docs/pozorovani/strom_slovnik.md`.

## Hon na čísla (`scripts/numerals_hunt.py`, `docs/pozorovani/cisla.md`; spočítal agent)
- vzácné znaky: z 85 kódů `@NNN;` se 51 vyskytuje jednou; recepty a lázně mají vzácných znaků nejméně (1,1 a 0,7 na 1000 znaků; kosmologie 8,7, herbář 3,6) → žádná sada číslic vedle textu.
- f57v: řada 17 znaků čtyřikrát dokola, shoda 49 z 51 pozic; `r` a `v` v řadě dvakrát; čtvrtý prstenec má tytéž znaky v jiném pořadí → spíš abeceda nebo klíč než čísla.
- f49v: sloupec 26 znaků, jeden u každého řádku; šestice `p o r y e ɔ` třikrát (při zamíchání týchž znaků úsek délky 6 ani jednou z 2000); u první pětice stojí arabské `1 2 3 4 5` bledším inkoustem a jinou rukou.
- f66r: sloupec 34 znaků a 15 slov vedle 32 řádků, žádné pořadí ani cyklus.
- tahy `i`, `ii`, `iii` nejsou čísla: tři čárky mají 2 % slov na `-a(i)n`; ve skutečných textech má římské `iii` 83 % četnosti `ii`.
- `daiin` nestojí na místě dávky: konec odstavce receptu 1,4 % (celkově 1,11 %).
- číslovky jako slova: kalibrace na 272 textech (číslovky 2–12 medián 0,29 % slov, receptáře 0,5–2,7 %); slepé hledání na textech se zamaskovanými slovy je najde ve 2 z 35 textů, zasazené ve Voynichu v 5 z 39 → síla 6–13 %, tedy „nenašel jsem“ nic neříká.
- k prověření: ruka 2 píše jednu čárku (`dain`) v lázních v 53 %, v herbáři v 19 %; to nesedí s B4 „počet čárek je zvyk písaře“.

## Názvy hrubou silou na popisky zodiaku a astronomie (`scripts/label_crib.py`; nápad RemoteFox, spočítal agent)
437 popisků na 20 stránkách (zodiak, f67–f70r), 380 typů o čtyřech a více znacích; 651 názvů v 11 seznamech (`data/names/`): znamení, měsíce, planety, hvězdy z astrolábů, měsíční stanice; latina, italština, francouzština, okcitánština a katalánština, němčina, španělština, řečtina, hebrejština, arabština, perština. Za popisek se dosadí název se stejným vzorem opakování znaků, vzniklý kus klíče se rozšiřuje o další dvojice; skóre = součet délek popisků, které klíč přečte jako názvy. Tři režimy (všechna písmena; jen souhlásky; písmeno smí mít dva znaky) × dvě podoby znaků.
- **zasazený signál:** pětina popisků nahrazená názvy zapsanými náhodným klíčem → metoda najde všechny názvy a celý klíč (skóre 77–588 proti 9–42 bez zasazení); i jen 10 názvů mezi všemi 380 popisky najde skoro vždy (skóre 43–83 proti 13–42).
- **skutečné popisky proti nule** (slova běžného textu stejné délky a se stejnými prvními dvěma znaky, 40 losování): ze 66 kombinací jazyk × režim × podoba jsou 2 nad +2 sd a 7 pod −2 sd. Nejlepší klíč přečte 4–7 popisků z 380. Jediný řádek nad +3 sd (španělština, jedna podoba) je proti obyčejným slovům textu uprostřed.
- první běh ukázal arabštinu na +3,8 sd; artefakt: popisky začínají na `ot-`/`ok-` častěji než slova textu a to samo sedí na „al-“. S nulou se stejným začátkem +1,5.
- **zodiak podle znamení:** název znamení nebo jeho měsíce mezi popisky jeho stránky, společný klíč: 1–3 znamení z 10, při zamíchaném přiřazení znamení ke stránkám 1,7–3,5.
- **`doaro` / `doary` = Taurus:** `doaro` (čtení ZL3b) nesedí vzorem na žádnou variantu kromě „touro“; `doary` sedí na tauro, taurn, thawr, stier. Klíč d=t, o=a, a=u, r=r nepřečte na f68r1–3 celý ani jeden další popisek; nejlepší rozšíření má skóre 12, stejné nebo lepší dají 3 z 80 náhodných klíčů.
- → názvy zapsané prostou záměnou (ani bez samohlásek, ani se dvěma znaky na písmeno) v popiscích nejsou; deset pravých názvů jednoho jazyka by metoda viděla. Nevidí: jiné hláskování, zkratky, slabičný zápis. Vzorky pro slepé čtení v `data/crib_read/` (klíč `data/crib_read_key.txt`).

### 3. 10. 20:48 · Slepé čtení vzorků z hrubé síly přes názvy (tři čtenáři, 12 vzorků, klíč `data/crib_read_key.txt`)
Vzorky: 6 nejlepších klíčů ze skutečných popisků (02, 04, 05, 09, 11, 12), 3 zasazené seznamy názvů s polovinou klíče (01 latina, 03 astroláb, 10 arabština), 3 z náhodných slov textu (06, 07, 08). Čtenář nevěděl, co je co; jistota 0–5, že seznam obsahuje skutečné názvy.

| vzorek | co to je | čtenář 1 | čtenář 2 | čtenář 3 |
|---|---|---|---|---|
| 01 | zasazená latina | 5 | 5 | 5 |
| 10 | zasazená arabština | 5 | 5 | 5 |
| 03 | zasazený astroláb | 0 | 0 | 0 |
| 02, 04, 05, 09, 11, 12 | skutečné popisky | 1, 1, 2, 1, 1, 2 | 1, 2, 2, 1, 2, 2 | 1, 1, 1, 1, 2, 2 |
| 06, 07, 08 | náhodná slova textu | 1, 1, 2 | 1, 1, 2 | 1, 1, 2 |

- zasazené názvy s polovinou klíče čtenáři poznají a dopočítají (latina a arabština; hvězdy z astrolábů s polovinou klíče ne).
- skutečné popisky dostaly průměrně 1,3–1,7, náhodná slova 1,3: žádný rozdíl. Nejvýš ze všech „fitovaných“ vyšel u dvou čtenářů vzorek 08 (hebrejské měsíce), a to je nula z náhodných slov.
- všichni tři si sami všimli, že vzorky ze skutečných popisků jsou tentýž text pod různými klíči a „vydává“ latinu, italštinu, španělštinu, hebrejštinu i arabštinu podle klíče; trefy tedy vyrábí ladění klíče na slovník.

## Zkratka nad textem, kde se běžná slova píšou značkami (`scripts/keyword_cipher.py marks`)
Nic se nemíchá a nic nevynechává: 200 (nebo 50) nejčastějších slov podkladu se píše jednou ze 4, 8 nebo 16 krátkých značek (podle pořadí četnosti), ostatní slova zkratkou „první dvě písmena + třída konce“ s volnou koncovkou; koncovka nehledí přes konec řádku. První dost dlouhý text každé jazykové skupiny, 63 textů, 21 faktů.

| běžná slova | zisk slova: medián | zisk ≤ 0,025 | fakta: medián / nejvýš | pokrytí top 10 v rozsahu | entropie slov v rozsahu | jednorázová slova v rozsahu | shluky v rozsahu |
|---|---|---|---|---|---|---|---|
| 200 jako 4 značky | 0,013 | 52 z 63 | 16 / 20 | 27 | 20 | 3 | 3 |
| 200 jako 8 značek | 0,015 | 46 | **17** / 19 | 29 | 29 | 2 | 2 |
| 200 jako 16 značek | 0,025 | 32 | 16 / 17 | 2 | 41 | 1 | 8 |
| 50 jako 4 značky | 0,033 | 22 | 16 / 19 | 33 | 41 | 1 | 1 |
| (pro srovnání) 200 vynecháno | 0,015 | 44 z 62 | 14,5 / 18 | | | | |

- nejvíc: arabský spis o koňském lékařství (Abú Bakr al-Bajtár) 20 z 21; perská Kalíla a Dimna 19; telugský Nový zákon 19. Latinský Platearius (Practica) 18, italský Crescenzi 17.
- značky spraví tvar slovníku v hlavě (pokrytí deseti nejčastějšími slovy medián 0,18–0,27; dřív 0,14) a návaznost slov zůstane u nuly.
- skoro všude dál padá: podíl jednorázových slov (medián 0,41–0,44; Voynich 0,58–0,74) a shluky častých slov (medián 1,11–1,13; Voynich 1,25–2); u poloviny textů ABA.
- → medián 17 z 21 přes všechny jazykové skupiny, bez výběru textů a bez míchání. Výhrady: tabulky jader a koncovek jsou z Voynichu (fakta o tvaru znaků procházejí zadarmo); počet značek a počet běžných slov jsou dvě volby navíc; bez recenze.

## Paralelní místa: tři kontroly (`scripts/todo_parallels.py`; spočítal agent)
- **skutečné texty** (20 textů z 20 jazykových skupin, výřez 34 863 slov, stránky po 150 slovech), počet míst text / zamíchaný text nad vahou 20: Voynich 213 / 133 (poměr 1,6), Platearius 1002 / 25, Egerton 747 861 / 34, Dioskoridés 860 / 34, čínský herbář 220 / 34 (6,5; nejméně), sanskrt 166 / 11; medián poměru 21. Nad vahou 28: Voynich 14, Platearius 717, sanskrt 98. Doslova shodných slov mezi shodnými 85–97 % (Voynich 53 %); nejdelší doslovná řada medián 13, nejméně 6 (Voynich 4). Krátké receptáře (18 000 slov): poměr 17–44, Voynich 2,0.
- Voynich A: 32 / 25 a 2 / 8, tedy nic nad náhodu; všechno je v B (140 / 67).
- oprava: jedna řada čtyř stejných slov dvakrát existuje (`ol shedy qokedy qokeedy` f75v.47 a f84r.22); zamíchaný text vyrobí taky jednu. Trojic stojících dvakrát 170, v zamíchaném 44.
- **generátor bez obsahu** (`gen_e`, tři semínka, sloučená abeceda, stránky po 150): nad vahou 20 / 24 / 28: rukopis B 175 / 45 / 7 (zamíchaný 108 / 16 / 2), generátor 146–162 / 40–59 / 10–21 (111–137 / 21–28 / 3–7). Doslovných slov 43 % proti 39–46 %; nejdelší řada 4 u obou.
- **stejný arch:** z prvních 220 míst má obě místa na téže stránce 10 (náhodné druhé místo 1,9; zamíchané stránky 11–13), na témž archu 30 (7,3; 31–39), v témž oddílu 134 (53,6; 120–122), u téže ruky 149 z 215 (65,6; 138–144). Zasazeno 60 okopírovaných řad na jinou stránku téhož archu: nalezeno 47, všechny s vahou nad 30, dvojic na témž archu 68.
- **co se mění** (430 dvojic podobných slov; zamíchaný text; náhodná podobná slova): jen začátek 10,9 % (11,5; 10,7), jen koncovka 16,5 % (17,6; 17,2), jen jádro 29,3 % (27,8; 23,9), víc částí 43,3 % (43,2; 48,2); jen vysoký znak 6,0 % (2,9; 2,2).
- **ruce a podoby:** dvě různé ruce spojuje 66 z 215 míst (náhodně 149, zamíchaně 68–80), A s B 21 z 219 (91; 14–18).
- → paralel je řádově míň než v jakémkoli skutečném textu a nejsou doslovné; generátor bez obsahu jich má stejně; opisování uvnitř archu není; „mění se okraje, střed zůstává“ neplatí. Okopírovaných řad je v knize nejvýš kolem deseti.

### 3. 10. 20:48 · Značky + úplnější vzácná slova + silnější obliba po arších (`keyword_cipher.py combo`, 13 textů)
| zkratka | obliba koncovek po arších | fakta: medián / nejvýš | shluky v rozsahu | jednorázová slova v rozsahu | ABA v rozsahu | pokrytí top 10 | entropie slov |
|---|---|---|---|---|---|---|---|
| první dvě + poslední, 8 značek | 0,7 (jako dosud) | 16 / 19 | 1 ze 13 | 0 | 2 | 6 | 6 |
| totéž | 1,5 | 16 / 18 | 5 | 0 | 9 | 4 | 7 |
| totéž | 2,5 | 17 / 18 | 10 | 0 | 13 | 3 | 6 |
| vzácná slova úplněji, 8 značek | 0,7 | 16 / 19 | 1 | 11 | 3 | 5 | 6 |
| totéž | 2,5 | 16 / 20 | 8 | 11 | 12 | 5 | 5 |

- každá ze tří vlastností, na kterých zkratka padala, jde spravit zvlášť: shluky a ABA silnější oblibou koncovek po arších (10 a 13 ze 13), jednorázová slova úplnějším zápisem vzácných slov (11 ze 13).
- dohromady medián zůstává 16–17: co se spraví na jedné straně, ubere na pokrytí deseti nejčastějšími slovy a na entropii slov (v rozsahu u 3–7 textů ze 13). Nejvýš 20 (judeošpanělská bible).
- zisk slova v rozsahu u 9–10 ze 13 ve všech variantách.
- → strop téhle rodiny je kolem 17 z 21 jako medián, 20 jako nejlepší případ. K 21 by bylo potřeba ladit víc voleb najednou proti sítu, a to už by byl stejný kruh jako u generátoru.

## Popisky: sedm otázek od čtenářů spočítaných (`scripts/todo_labels.py`; spočítal agent)
- **řada jednoho jádra u jedné kresby:** neplatí jako pravidlo. Stejné jádro u dvojic popisků jedné skupiny / náhodně: lázně 7,0 / 7,1 %; zodiak celý prstenec 4,0 / 4,0 %, sousedé v prstenci 7,9 / 3,9 % (p < 0,001); farmacie a astronomie jednotlivá p 0,005–0,05 bez shody mezi přepisem a skenem. Koncovka v lázních 16,2 / 13,5 %. Zasazená řada u 10 % skupin se najde v 58–97 %. `okaly okary okar okan` na f80r je příklad, ne typ.
- **móda stránky:** přebytek popiskového slova na vlastní stránce 1,17, u nepopiskových slov se stejným jádrem a koncovkou 1,16. Postavy v lázních 1,38 proti 1,12 (21 slov; zasazený přebytek 1,5× se tam najde jen v 19–23 %).
- **sloučené začátky:** v lázních 1,19 proti 0,97 (p 0,015), se stejnou koncovkou p 0,04–0,07: na hraně. Odříznutí začátku z popisků běžná slova nedělá (`dshedy` → `shedy` je výjimka).
- **poloha v řádku:** přes 80 % výskytů popiskových slov uvnitř řádku; na začátku řádku 5,5–6,4 % proti 9–12 % u stejně častých slov, což dělá tvar (`o-`). `dshedy` 28× z 31 první v řádku, `lol` 16× z 36 poslední.
- **sousední popisky v textu** do dvou řádků: lázně 21,6 / 18,5 %, farmacie 6,6 / 5,4 %, zodiak 8,7 / 9,7 %; astronomie 17,3 / 7,1 %, ale zamíchaný text dá 16,7 (četnost slov).
- **dvojice:** `qokal dar` 7× (ze švu 5,6), `qokal dal` 5× (2,6), `shedy qokaiin` 17× (10,6), `daiin chey qo-` 4× (2,0): nad četnost 2–5×, většinu dělá šev.
- **stejné slovo u stejného druhu věci:** 85 slov popiskem víckrát, 55 u více druhů; stejný druh 46,5 % dvojic, při rozdání uvnitř oddílu 46,4 %.
- `olkeedy` a `olkol` na f82v ve výšce své postavy: čekaný počet takových shod náhodou na čtyřech stránkách kolem tří, viděny dvě.
- → moje tvrzení z odpoledne („popisky jedné kresby jsou obměny jednoho jádra“) bylo zobecnění z jedné stránky; opraveno v `HYPOTEZY.md`, `KARTA.md`, `docs/pozorovani/strom_slovnik.md`, FAKTA P15.

### 3. 10. 20:48 · Pravidla polohy viděná očima (`todo_rules.py`, ruce 1 / 2 / 3)
- **před `q` žádná značka:** 0 z 205 / 233 / 76 řádků začínajících na `q`; čekáno nejméně 26 / 45 / 7. Ani `gallows + q` na začátku odstavce (0 ze 227 / 169 / 294).
- **neotvírá řádek:** holé `aiin`/`ain` 1/82, 0/188, 0/274 (čekáno 10,2 / 21,2 / 27,5); `dy` 2/120, 0/93, 0/18; `ckh-` u ruky 1 1/141 (20,5).
- **`am`:** na konci řádku 11/12, 16/20, 27/35; „jen“ u rukou 2 a 3 neplatí.
- **volné `s`:** před `a`/`o` 83/165, 55/61, 28/33; před `q` 0 ve všech rukách.
- **`-ed` + konec:** po `ed` je `y` v 92 % / 80 % (ruce 2 / 3); kosinus jader proti `-edy` 0,88 / 0,84, strop 0,93 / 0,95.
- **otvíráky v receptech:** `y cheeo l` + `k`/`t` 12× proti 3,3 ± 1,5 se zachovaným švem; `daiin shey` 4× proti 2,2 ± 1,4.
- **`X s Y`:** stejná koncovka 7× proti 12,1; zasazená spojka z +7,1; skutečné spojky 12 z 15 jazyků.
- **`dain`/`daiin`:** žádná vazba na místo; korelace počtu čárek mezi kmeny po stránkách +0,76 / +0,70.
- **G1 proti T4b:** `-edy` po `-edy` 534; čekáno 331 (nic drženo), 384 (stránka), 410 (stránka a místo), 461 (i šev), 476 (řádek). Ob slovo stejný poměr 1,22.
- **čárky po arších, ruka 2:** lázně M1 68 %, M2 27 %, M3 35 %, M4 53 %, M5 69 %; herbář 5–28 %.
- → většina pravidel jsou důsledky řádku a švu; nové jsou P21, P23, P25, P29.

### 3. 10. 20:48 · Písma a síto (`todo_scripts.py`)
- **míra po sloučení tvarů:** skutečný text v písmu 50:50 při 23 000 slovech 0,108 / 0,357 / 0,794 (5 % / medián / 95 %), stará míra 0,000 / 0,002 / 0,019. Při 11 000 slovech nejméně 0,049. Voynich 0,001 / 0,001 / 0,002; zasazený partner 10 % dá 0,03–0,05, 5 % se ztratí.
- **za švem (znaky):** ruka 3 má 25,9 proti 8,2 ± 4,0 (0 z 60 zamíchání), ruce 1 a 2 se neliší. Čtu jako širší šev.
- **síto férově:** podíl splněných faktů 0,18–0,29, prostý text 0,24.
- **tvar podle souseda:** −0,03 až −0,17 bitu na znak.
- **zkratka, bloky 100 / 50:** texty se shluky 12 a 15 z 16 v rozsahu (při 300 jen 4); medián 17, nejvýš 19.
- **pokrytí top 10:** podklad 0,214 → slití 0,249 → volná koncovka 0,144 → předpona 0,113.

### 3. 10. 20:48 · Kresby lázní ze skenů (`docs/pozorovani/obrazky_lazne.md`)
- asi 231 postav na 19 stránkách, f76r jen text; počty u překrývajících se postav ±2.
- opakování: řada žen v dlouhé zelené kádi (f75v, f78v, f81r, f81v, f84r); dva bazény nad sebou s oblakem v rohu (f78r, f84v); svislý sloupec postav v kádích na levém okraji (f76v, f77r, f79r, f79v, f80v, f83r).

### 3. 10. 20:48 · Zodiak a astronomie přes popisky; začátky prstenců (`ring_start.py`)
- čtení: smysl nevychází; pozorování v `docs/pozorovani/popisky_zodiak_astro.md`.
- zodiak, 36 prstenců a paprsků: popisek vlastní stránky mezi prvními třemi slovy 22,2 % (8); jinde v prstenci 8 % (jak psáno), 17 % (bez začátku); popisky jedné cizí stránky zodiaku 11,9 % (jak psáno), 16,9 % (bez začátku).
- astronomie a kosmologie: 4 % proti 8–12 %.
- → přebytek dělá tvar slova: první slova prstenců vypadají jako popisky.

### 3. 10. 20:48 · Písařské opravy na skenech (`docs/pozorovani/opravy.md`)
- 34 míst v přepisu: 20× `<!corr?>`, 1× `<!erased?>`, 11 poznámek ke znaku, 2 poznámky o dopsaném textu na f58v.
- podle druhu: přepsaný znak 6, znak nad řádkem 3, vymazané místo 2, kaňka nebo zalitý znak 7, dotažení tmavším inkoustem 3, dopsaný text 2, skvrna 4, nic nebo neověřeno 7.
- jisté: f78r.29 (setřená plocha na dva tři znaky mezi `chy` a `ol`), f81v.13 (znak nad `dched`), f58v.3.
- f79r.21 `okaos`: předposlední znak obtažený, snad `o` přes `l` (`okal` 156×); směr změny nejde poznat.
- namátka f9r, f33v, f75r, f82v, f104r, f111v: nový kandidát jen f111v.10 v `qoksheo`.

### 3. 10. 20:48 · Dluhy v měření (`todo_debts.py`)
- **ruka 4, prstence (74, 1 985 slov):** bity na znak 2,09; koncovek na 90 % slov 21; šev 213 mbit (ruka 1 202–246, ruce 2 a 3 259–363); značka na začátku 16 %; začátek na `o` 55 ze 74; `-am` na konci 5,5 %; `aiin` místo `ain` 91 %; `t` místo `k` 52 %; jednorázových slov 74 %.
- **seriace:** cesty `D2 F3 E2 E1 G2 N1 | M5 M4 M1 M2 M3` (ruka 2), `H2 | Q2 T3 T2 T4 T5 T1 T6` (ruka 3); sousedé z jedné složky u ruky 2 5 z 10 (p 0,004).
- **rozptyl síta, B:** bity na znak 1,887 ± 0,015; shluky 1,54 ± 0,05 (půlky 1,62 / 1,35); počasí koncovek 169 ± 6 (175 / 125); zisk slova 0,005 ± 0,001.
- **A mimo rozsahy B:** Zipf 0,70, `qok` po `-y` 0,33, shoda koncovek sousedů 1,14, vazba na hranici slov 0,139.
- **A × B:** pokrytí slovy 0,55–0,60 (táž kniha 0,67, jiná kniha 0,47); společná jádra 0,82–0,86.
- **Ponzi:** I2 a I11 reprodukovány přesně (46,8 % a 59,7 %).
- **slabiky:** slova 1,30 medián, slabiky 1,17, písmena 0,92; rukopis 1,51 / 1,81 / 1,39.
- nespočitatelné z dat projektu: kalibrace začátků řádků (chybí přepisy s rukopisnými řádky), priorita „stavu archu“ v literatuře (rešerše).

### 3. 10. 20:48 · Pátá recenze (hesla ve zkratce, strom, zodiak, názvy)
- **síto nad podklady bez obsahu, 6 skupin:** skutečný text 15, 16, 17, 17, 17, 18; zamíchaná slova 17, 17, 17, 17, 17, 18; Zipfův šum 18 × 6; každé slovo nový řetězec 11–12.
- **návaznost po krocích** (podklad / jednotky zkratky / zapsaný text / jen jádra): Platearius se značkami 0,228 / 0,079 / 0,020 / 0,049; střední angličtina 0,021 / 0,025 / 0,008 / 0,028; Crescenzi 0,047 / 0,033 / 0,010 / 0,044; řečtina 0,062 / 0,053 / 0,011 / 0,060. Voynich B 0,005 celá slova, 0,003 jádra; A 0,003 / 0,000.
- **zasazená vazba** 0,06–0,22 bitu v podkladu → 0,004–0,025 po zkratce (10 z 10 případů pod prahem).
- **slova:** doloženo v B 24–32 % tokenů; nejčastější tvary `qokkdy`, `qoklkdy`, `qokchckheey`; čtyři nejčastější jádra 30–40 % slov (Voynich 53 %).
- **zodiak, tvrdší kontroly** (začátek a směr pro každý prstenec zvlášť): Voynich sousedé +1,3 sd; římské číslice 100 % +12,1, 50 % +2,3, 30 % +1,4; latinské číslovky pokaždé jinak zkrácené 100 % +5,7, 50 % +1,9, 30 % +0,5. Nejsilnější argument: jen 8,9 % typů stojí na dvou a více stránkách.
- **názvy:** zasazené přesně 10/10; každý druhý s jedním jiným písmenem 3–6/10; každý 0–3/10; s `ot-`/`ok-` vpředu 0/10. Nula mírně nadsazená (414–417 typů proti 380).
- **strom:** po rozdání podle pravidla má `qo-` 92–94 % slov s `k`/`t`; stejný tvar ve vzdálenosti 2 uvnitř řádku proti přes zlom: 11,3 / 6,4, 14,7 / 8,2, 9,1 / 1,7 na tisíc.
- **`leaf_test.py`:** slévá panely skládaných listů do jednoho listu; závěr I19 drží.

### 3. 10. 20:48 · Kontroly očima (`docs/pozorovani/ocima_kontroly.md`)
- **kusy rostlin:** opakovaná slova `okol` 4×, `otoldy` 3×, po 2× `otaldy`, `otory`, `okeody`, `oky`, `otaly`, `otoky`, `okaiin`, `chor`, `dar`, `otor`; stejný popisek 19 dvojic, podobné 3; náhodné 19, podobné 4. 9 z 12 opakovaných slov stojí i mimo farmacii.
- **f66r:** řádky 18–32 mají 17 znaků na 15 řádků; sloupec slov má vlastní krok, zhruba slovo na dva řádky.
- **paralely:** opis 0, možná 3, nic 7; f76r.17 ↔ f83r.24 četl čtenář na skenu jinak zarovnané než skript (řádky f76r.19 a f83r.25), k ověření.

### 3. 10. 20:48 · Otočná síť (`rotating_web.py`, 635 textů po 12 000 písmenech)
- rukopis (ruce 1 / 2 / 3): koncovka → další koncovka 0,034 / 0,048 / 0,048; koncovka → další jádro 0,027 / 0,064 / 0,058; rovnoměrnost koncovek 0,84 / 0,93 / 0,94.
- síť, písmena podle četnosti: věnec se posouvá 0,102 (0,015–0,621) / 0,013 / 0,987; věnec se nastaví 0,479 (0,093–1,112) / 0,000 / 1,000; bez otáčení 0,110 / 0,036 / 0,844.
- síť, písmena rovnoměrně po směrech: posouvá 0,030 (0,006–0,341) / 0,007 / 0,990; nastaví 0,032 (0,001–0,225) / 0,000 / 1,000; bez otáčení 0,158 / 0,031 / 0,989.
- → míra nerozliší; rozhoduje velikost slovníku a to, že na souseda reaguje začátek slova.

### 3. 10. 20:48 · Kotvy (`todo_anchors.py`)
- **rostliny:** výlučné tvary na 100 slov 7,54 (zamícháno 7,52; se zasazenými jmény 7,69); výlučné opakované 0,04 na stránku (0,02; zasazeno 0,12). Egerton 747: jméno výlučné a opakované u 10 % hesel, Macer 23 %. Stejný rod, 134 párů: 0,16 proti 0,18 ± 0,04; Egerton stejné první slovo nadpisu 0,40 proti 0,03.
- **shluky bez návaznosti:** jediný text se ziskem do 0,025 je `sanskrit_vagbhata_astangahrdaya` (0,020; entropie slova 13,3 bitu, zisk tam nejde změřit).
- **řady ruky 2:** šestice `ol chedy qokain ol chey qokain` (f75v.46–47, f80v.31); pětice `chedy qokedy qokedy qokedy chedy` 3×; kontroly čtveřic: celý text 2,2, stránka 5,7, řádek 8,1, stránka se švem 17,7, řádek se švem 26,9 (přesune jen 16 % slov).
- **návod na A:** nejlepší volby reuse 0,12, fresh 0,3, zásoba 150 jader; nesedí poslední znak proti slovu (2,5–2,7 proti 1,28), vazba přes hranici slova (0,10 proti 0,139), ABA (3,1–3,9 proti 1,86).

### 3. 10. 20:48 · Návaznost na jádrech po zkratce (`core_gain.py`, 63 skupin)
- Voynich A 0,000, B 0,003; ruce 1 / 2 / 3 0,000 / 0,001 / 0,001.
- značky: nejméně 0,009 (`sanskrit_pancatantra`), 5 % 0,013, medián 0,047, nejvýš 0,300; zamíchané 0,000–0,002.
- vynechaná běžná slova: nejméně 0,004, 5 % 0,006, medián 0,034, nejvýš 0,363; pod 0,005 jeden text, pod 0,010 sedm.
- první běh měl chybu (proces z poolu si nechal přepnuté čtení zamíchaného textu, většina „skutečných“ běhů byla zamíchaná); čísla výše jsou z opraveného.
- třetí pravidlo (použitá koncovka ke značce, jak je na obrázku M5): písmena podle četnosti 0,478 (0,092–1,111) / 0,000 / 1,000; rovnoměrně po směrech 0,032 (0,002–0,225) / 0,000 / 1,000. Stejné jako „věnec se nastaví“.

### 3. 10. 20:48 · Rodina úsporných šifer (`cipher_family.py`, `data/cipher_family_run1.txt`; první dávka, jeden text z každé jazykové skupiny, 20 000 slov)
Pořadí čísel u každé šifry: medián faktů z 21 / návaznost slov / návaznost na jádrech / koncovka → další jádro / podíl čtyř nejčastějších jader / znaků na písmeno vstupu. Všechno mediány.
- **Voynich:** návaznost slov 0,005 (B), jádra 0,000 (A) a 0,003 (B); koncovka → další jádro 0,030 (A), 0,082 (B); místo v řádku → koncovka 0,026 (A), 0,045 (B); čtyři jádra 45 % (A), 53 % (B).
- **dvojice písmen** (63 textů): 13 / 0,151 / 0,055 / 0,022 / 50 % / 1,81. Nejvíc faktů 16 (`oldnorse_brennu_njals_saga`); návaznost slov nejméně 0,016, do 0,025 jeden text; jádra nejméně 0,009.
- **slabiky** (50): 10 / 0,636 / 0,521 / 0,046 / 25 % / 1,79. Návaznost slov nejméně 0,220.
- **trojice písmen** (63): 7 / 0,112 / 0,014 / 0,009 / 45 % / 1,38. Návaznost slov nejméně 0,006, do 0,025 pět textů; padá na stavbě slova (bity na znak, šev, začátky před `k` a `ch` u všech 63).
- **souhlásky po dvojicích** (50): 12 / 0,065 / 0,013 / 0,013 / 54 % / 1,81. Návaznost slov nejméně 0,024, do 0,025 jeden text.
- **dvojice, oba kruhy se točí** (63): 13 / 0,011 / 0,003 / 0,255 / 34 % / 1,89. Návaznost slov do 0,025 u 56 textů; koncovka → jádro nejméně 0,074.
- **slabiky, oba kruhy se točí** (50): 11 / 0,001 / 0,000 / 0,205 / 15 % / 1,92. Návaznost do 0,025 u všech 50; koncovka → jádro nejméně 0,123.
- **slabiky, krok po řádku** (50): 10 / 0,099 / 0,040 / 0,051 / 16 % / 1,87. Místo v řádku → koncovka 0,050 (rukopis 0,026 a 0,045; u ostatních šifer 0,000).
- **slabiky, běžící klíč** (50): 12 / 0,000 / 0,000 / 0,000 / 9 % / 2,02. Čtyři jádra nejvýš 14 %.
- **slabiky, klíč ze vstupu** (50): 9 / 0,239 / 0,260 / 0,058 / 10 % / 2,02.
- **kontrola, zamíchaná písmena** (63): 14 / 0,004 / 0,000 / 0,000 / 50 % / 1,81. Nejvíc faktů 15.
- slova, která šifry napíšou a která stojí v podobě B: medián 35–53 % podle šifry.
- → v pořadí řeči návaznost 0,07–0,64; stav po slově pořadí schová u tří šifer z pěti, a ty buď nechají stopu koncovka → jádro (0,2 bitu), nebo srovnají četnosti jader (9–34 %); nerovné četnosti a nulové pořadí zároveň žádná. Slovo ze dvou písmen umí nejvýš 18 × 18 slov. Druhá dávka (indikátor, klíč u části slov, výplň, řádek na přeskáčku, první slabiky) se počítá.

### 3. 10. 20:48 · Kotouč po dvojicích písmen (`disc_cipher.py`, `data/disc_cipher_run.txt`; 574 textů po 12 000 slovech)
- Voynich: jádro → další jádro 0,000 (A), 0,003 (B).
- kotouč: nejméně 0,008, 5 % 0,027, medián 0,088, nejvýš 0,574; do 0,005 žádný text.
- tatáž písmena zamíchaná: medián 0,000, nejvýš 0,001.
- nejníž: `amharic_bible_nt` 0,008, `arabic_ibn_zuhr_taysir` 0,012, pak tři arabské a jeden perský text po 0,013 až 0,014.

### 3. 10. 20:48 · T5: sloupec znaků na f49v (`todo_mechanism.py` oddíl t5, `margin_key.py`, `column_f49v.py`)
- **sloupec** se sloučením `f` = `p`, `@192;` = `r`: `p o r y e ɔ k s p o r y e ɔ @164; p o r y e ɔ d y e k y`; řada `p o r y e ɔ` třikrát přesně; cykly nehledí na hranice odstavců; arabské 1–5 stojí u druhého až šestého znaku (`o r y e ɔ`), `p` číslo nemá.
- **stejný znak proti různému, f49v** (25 dvojic): společná jádra 0,134 / 0,120, p 0,249; profil koncovek 0,537 / 0,463, p 0,070; první slovo 0,342 / 0,358, p 0,619; stejný první znak 0,280 / 0,180, p 0,163.
- **síla:** zasazená paleta koncovek podle znaku je vidět při podílu slov 0,25 / 0,50 / 0,75 ve 43 / 93 / 100 % běhů; paleta jader v 17 / 90 / 100 %.
- **f76r** (11 dvojic): jádra p 0,987, koncovky p 0,891, první slovo p 0,081, první znak p 0,951; síla menší (koncovky 12 / 55 / 70 / 85 %). **f66r:** 34 znaků sloupce proti 20 řádkům, spárovat nejde, nepočítáno.
- **začátky řádků f49v** (proti 88 stránkám ruky 1): na `y`, `d`, `s` začíná 12 % řádků (nejméně 0 %, medián 38 %, nejvýš 69 %; stejně nebo níž 5 z 88); první slovo = písmeno + známé slovo 46 % (medián 47 %, stejně nebo níž 43 z 88); první znaky řádků `q` 8, `ch` 5, `o` 5, `sh` 2, `d` 2, `k`, `f`, `t`, `y` po 1; znak sloupce = první znak řádku v 1 případě z 20.
- **společná skupina znaků pod jedním znakem sloupce:** první slovo: `oke` ve 4 z 5 řádků pod `y`, ve 2 z ostatních 21; při zamíchání stejně silné v 600 z 5 000. Kterékoli slovo: `cha` ve 3 ze 4 řádků pod `e`; při zamíchání 1 716 z 5 000.
- **stejné místo ve třech cyklech proti různému:** společná slova −0,006 (zamíchání stejně vysoko v 3 672 z 5 000), jádra −0,002 (2 634), první znak +0,019 (2 627), podobnost počtu slov −0,207 (3 850).
- → značka o obsahu řádku neříká nic měřitelného; řada je značka `p` a pět očíslovaných znaků. Srovnání s kruhem sedmnácti znaků na f57v: vysoká priorita.

### 3. 10. 20:48 · Řada značek f49v, f57v, f66r (`column_f66r.py`, `column_ring_order.py`; `docs/pozorovani/rada_znacek.md`)
- z přepisu, se ztotožněním `e` = `c` a oblouček = `@172`: sloupec f49v proti pořadí kruhu 7 kroků zpět (zamícháno 12,1; 7 z 20 000), 11 kroků o 1 až 3 místa (3,6; 0 z 20 000).
- kontrola tvarů na skenech: oblouček ≠ `@172`, `e` proti `c` nejde poznat, „dvojka“ = 12. místo kruhu, ne 4. S jistými tvary dá stejně dobré pořadí 330 ze 720 pořadí šestice (46 %). → nález o pořadí stažen.
- obstálo: společné tvary `p o r 2 y k d`; kruh i sloupec rozlišují dva tvary `r`; `c @172` na f66r = 16. a 17. místo kruhu ve stejném pořadí; číslice 1 až 5 u druhého až šestého znaku, inkoust barvou stejný.
- f66r proti pořadí kruhu: 12 kroků zpět (14,5; 9 %), nejdelší průchod 5 (7 %). Sloupec slov: `salf fary qotesy qolsa raral` jinde 0×; `rary dary fary`, `sals salf saly`.

### 3. 10. 20:48 · Druhá dávka úsporných šifer (`cipher_family.py`, `data/cipher_family_run2.txt`)
- sloupce: fakta z 21 / návaznost slov / jádra / koncovka → jádro / čtyři jádra / délka (mediány).
- indikátor 14 / 0,042 / 0,039 / 0,004 / 76 % / 3,3; klíč u čtvrtiny 9 / 0,198 / 0,119 / 0,020 / 21 % / 1,9; u poloviny 10 / 0,032 / 0,010 / 0,007 / 17 % / 1,9; u tří čtvrtin 12 / 0,000 / 0,000 / 0,001 / 9 % / 2,0; výplň 11 / 0,082 / 0,099 / 0,011 / 45 % / 2,4; řádek na přeskáčku 9 / 0,164 / 0,090 / 0,014 / 25 % / 1,8; první slabiky 10 / 0,279 / 0,129 / 0,017 / 32 % / 1,7.
- → žádná nedá zároveň nerovná jádra a nulovou návaznost; nejblíž indikátor (nejníž 0,028).

### 3. 10. 20:48 · Hledání dalších značek (`setting_marks.py`, `docs/pozorovani/okraje_skenu.md`)
- přepis: `o r y e` svisle 0×; kus řady f57v o 4+ znacích 0×; hlavička archu ne (272, 571, 347 z 1000).
- první znak řádku: stejný pod sebou 267 proti 492 ± 19; o dva řádky níž 569; směr `q` nad `ch` 37:12, `q` nad `y` 41:18, `y` nad `d` 58:33, `q` nad `sh` 37:18; nesouměrnost 130 proti 77 ± 10, 0 z 1000.
- skeny: 207 prohlédnuto, asi 135 bez nálezu; stupnice v kresbách na f67r2, f67v, rozetách, f70r1, f69r.

### 3. 10. 20:48 · Je f66r slovník? (`glossary_f66r.py`)
- slovo končí znakem u sebe 4 z 15 (rozdáno znovu 1,66; 662 z 20 000); tím nebo znakem pod ním 5 (2,19; 405 z 20 000); začíná jím 1 (1,74).
- slova u stejné dvojice znaků (`rary`, `fary` u `y o`): podobnost 0,75 proti 0,25 (1138 z 20 000).
- slovo v řádku textu ve své výšce 0 z 15; o jeden znak jiné 2 (1,20). Na stránce stojí 2 z 15 slov; blízké dvojče má 11 z 15 (slova stejné délky z ruky 5: 12,8).

### 3. 10. 20:48 · f57v: jednotlivé znaky v prstencích 1, 3, 4
- 1. prstenec 15 jednotlivých znaků ze 47 kusů (32 %); 3. prstenec 11 z 31 (35 %); 4. prstenec 27 z 34 (79 %).
- jiné kruhové texty s 20 a více slovy (57): medián 3,1 %, nejvíc 17 % (rozety); odstavcový text 3,3 %.
- položky „značky + slovo“: `[o][d] soefchees`, `[f][o] rkedam`, `[sh] ofol`, `[s][y] daiir`, `[a][r] opaiin`, `[d][o][l] shkeal`, `[o][k] sher`; `[o][d] okeeod`, `[l][o] lkeeol`, `[s][y] chedaiin`, `[k] eeety`, `[x] deeodal`, `[ch] kedar`.

### 3. 10. 20:48 · f57v proměřená na skenu (`docs/pozorovani/f57v_kotouc.md`, `scripts/ring_strips.py`)
- střed (1728, 1459), osm kružnic do 3 bodů; poloměry 514 až 1180; začátky řady 308,6°, 46,3°, 135,2°, 219,9°; čtvrtiny 97,8°, 89,1°, 84,5°, 88,6°.
- zarovnání značek s prstenci 1 / 3 / 4: vzdálenost od nejbližšího začátku slova 1,96° / 3,33° / 3,67°, při pootočení 1,98° / 3,32° / 3,37° (stejně dobrých pootočení 43 / 57 / 99 %).
- čtvrtiny, stejné slovo / první znak / poslední znak: 1. prstenec 0 / 13 / 13 (posuny 0,25 / 13,1 / 12,0); 3. prstenec 0 / 13 / 2 (0,7 / 8,9 / 10,8).
- rozteč značek 2,5° až 8,0°, korelace se šířkou znaku 0,59.
- položky: začíná první značkou / končí poslední / obojí 2 / 2 / 1 z 15 (zamíchání 1,40 / 0,86 / 0,33; 42 / 21 / 30 %). `o d` v 1. a 3. prstenci posun 4,4°, `s y` 5,4°.
- → stránka není tabulka čtená po paprsku; moje pozorování „slovo začíná první značkou a končí druhou“ staženo.

### 3. 10. 20:48 · Testy mechanismů T1 až T4, T6, T7 (`todo_mechanism.py`, `data/todo_mechanism_run.txt`; sepsáno v `docs/hypotezy_agenti/mechanismus.md`, oddíl 5)
- **T1, obliba koncovek archu jako poloha na kruhu.** Sloupce: osa 2 / osa 1, prstenec, oblouk na odložené polovině (odchylek nad náhodnými pořadími), sousedé. Ruka 1, 23 archů: 0,44 / 0,35 / 0,09 (+2,0) / 0,20 (+3,4). Zasazený kotouč 0,61 / 0,35 / 0,24 (+6,0) / 0,21; rodiny 0,54 / 0,49 / 0,25 / 0,35; zvyky 0,66 / 0,48 / 0,03 / 0,03. Ruka 2 po stránkách 0,34 / 0,50 / 0,04 / 0,14, po arších 0,31 / 0,13 / 0,10 / 0,29. Ruka 3 po stránkách 0,42 / 0,32 / 0,00 / −0,01; zasazený kotouč tam dá oblouk 0,08, test nemá sílu. 82 textů: prstenec 5 % 0,39, medián 0,55. → nerozhodnuto; čistý kotouč se nepotvrdil, šestnáct nezávislých zvyků taky ne.
- **T2, rovnoměrná slova jako značky.** Rovnoměrných z 60 / pod částmi / značky: ruka 1 49 / 0 / 0; ruka 2 35 / 1 / 0; ruka 3 49 / 5 / 5 (`chedy` 1,17 proti 2,06, `ol` 0,85 proti 1,58, `chckhy`, `air`, `okair`); `gen_e` 49 / 2 / 2; `gen_d` 48 / 2 / 2 (`ol`, `chckhy`); zkratka M2 latina 57 / 3 / 3, italština 54 / 3 / 3. Zasazená pevná slova: 26 ze 40, falešně 2,1 na text. 409 textů, podíl rovnoměrných mezi 20 nejčastějšími: 5 % 0,40, medián 0,70; ruka 1 0,65, ruka 3 0,60, ruka 2 0,25. → předpověď M2 se nepotvrdila; na zkratce M2 test selhává (3 z 55), takže ji nevylučuje.
- **T3, odklíčování švu.** Předběžný krok: ruka 1 531, ruka 2 821, ruka 3 686, `gen_e` 1 334 (výběr nejvíc 66); zasazený klíč 6 a 15, s pětinou chyb 47 a 79. Zisk z předchozí číslice / uvnitř dvojice / přes dvojice / bez přeznačení: ruka 1 +0,002 / −0,017 / +0,009 / +0,006; ruka 2 +0,046 / +0,037 / +0,054 / +0,056; ruka 3 +0,038 / +0,032 / +0,024 / +0,048; `gen_e` +0,022 / +0,018 / +0,014 / +0,016; zasazený klíč latina +0,105 / +0,443 / +0,034 / +0,022, italština +0,138 / +0,500 / +0,026 / +0,023. Řetěz švu: ruka 2 +0,014, ruka 3 +0,003. → M4 neplatí. Vedle: druh začátku → druh začátku dalšího slova o 0,03 až 0,04 bitu nad šev u rukou 2 a 3.
- **T4, třídy koncovek.** Všech 16 koncovek, bez slučování / 4 třídy (95 % náhodných): ruka 1 0,34 / 0,63 (0,42); ruka 2 0,35 / 0,67 (0,48); ruka 3 0,31 / 0,65 (0,44); `gen_e` 0,29 / 0,48 (0,38). Jen 12 plných: ruka 1 0,30 / 0,47 (0,40); ruka 2 0,23 / 0,34 (0,30); ruka 3 0,23 / 0,40 (0,30); `gen_e` 0,26 / 0,29 (0,33). Zasazené třídy do ruky 3 při 100 / 50 / 25 %: 1,00 / 0,31 / 0,23. Přenos tříd ruka 2 → 3 0,42, ruka 3 → 2 0,39. Texty s 5 třídami 5 % 0,65, medián 0,85. → skok nepřišel; společné skupiny `al ar am ain`, `ey edy`, `eey eedy`.
- **T6, začátky řádků po kruhu.** Krok po kruhu na odložené polovině: A +0,100 (1 014 přechodů), B +0,064 (1 314), `gen_e` −0,013. Zamíchané řádky +0,016 a +0,013 (nejvíc +0,076 a +0,051); jen vyhýbání +0,005 a +0,002; zasazený kruh s celou vazbou +0,191 a +0,159, s poloviční +0,076 a +0,063; náhodné obliby dvojic +0,097 a +0,087 (18 a 32 běhů ze 40 aspoň jako rukopis). Stejný znak pod sebou 5,9 % (A) a 12,2 % (B), podle četností 15,3 a 15,7 %. Celková vazba 0,235 / 0,144 / 0,034 bitu. → kruh se nepotvrdil, pouhé vyhýbání nestačí.
- **T7, popisky jedné kresby.** 62 skupin, 3 117 dvojic. Proti popiskům oddílu: stejné jádro 3,66 | 2,84 % (+1,5), vzdálenost 0,68 | 0,70 (−3,2), stejné dvojice 22 | 10,2 (+3,4). Proti koncům řádků stránky: 3,36 | 2,95, 0,71 | 0,76 (−6,3), 6 | 17,5. Proti slovům textu stránky stejné délky: 3,65 | 4,89 (−1,8), 0,67 | 0,66 (+0,7), 21 | 41,2 (−3,0). Kontroly, stejné dvojice: jména 0 | 5,7 (−2,4); římská čísla od 1 0 | 242,6 (−15,2); deset tříd se dvěma oblíbenými 729 | 465,2 (+8,4). → popisky jsou slova ve stavu stránky, ne řada a ne jména po jednom.

### 3. 10. 20:48 · Slovo jako deset míst a jako tři části (`slot_rings.py`, `data/slot_rings_run.txt`, `data/slot_pieces_run.txt`; `docs/pozorovani/krouzky.md`)
- vzorec: začátek, lavice, vysoký znak, lavice 2, počet `e`, a/o, počet `i`, `d`, koncový znak, `y`. Slov ve vzorci: ruka 1 77,8 % z 10 481, ruka 2 74,8 % z 10 806, ruka 3 69,2 % z 11 703.
- bitů na slovo 8,46 / 7,82 / 8,34; deset volných míst 12,50 / 12,83 / 13,13; různých nastavení 1 317 / 935 / 1 169 z možných 116 640 / 77 760 / 93 312.
- nejsilnější vazby uvnitř slova (nad zamícháním uvnitř stránky): a/o a koncový znak 0,588 / 0,645 / 0,663; počet `i` a koncový znak 0,524 / 0,563 / 0,606; koncový znak a `y` 0,402 / 0,662 / 0,590; začátek a vysoký znak 0,359 / 0,401 / 0,401.
- mezi slovy: koncový znak → začátek dalšího 0,024 / 0,142 / 0,116; `y` → začátek dalšího 0,019 / 0,140 / 0,122. Totéž místo v sousedních slovech nejvýš 0,040 (vysoký znak, ruka 3).
- počet `e` stejný v sousedních slovech 68,1 / 48,4 / 47,5 % (zamícháno 62,2 / 45,3 / 42,4), o jednu jinde 23,4 / 38,7 / 35,7 % (26,8 / 39,6 / 36,4); počet `i` jako zamíchaný.
- **přední kus** (ruce 1 / 2 / 3 / všechny): různých 119 / 111 / 109 / 147; nad 0,5 % 31 / 25 / 27 / 29; nad 1 % 24 / 17 / 15 / 17; nad 2 % 11 / 12 / 11 / 11; na 90 % slov stačí 28 / 23 / 24 / 27; 17 nejčastějších pokryje 78,8 / 86,6 / 85,0 / 82,5 %; bitů 4,73 / 4,55 / 4,53 / 4,72.
- **zadní kus:** různých 71 / 59 / 71 / 87; nad 0,5 % 23 / 18 / 19 / 18; nad 1 % 14 / 13 / 16 / 15; nad 2 % 11 / 11 / 13 / 13; na 90 % stačí 15 / 12 / 14 / 14; 17 nejčastějších pokryje 92,5 / 95,9 / 94,2 / 93,7 %; bitů 3,88 / 3,64 / 3,94 / 4,00.
- **vazby tří částí nad zamícháním:** přední a zadní kus 0,559 / 0,744 / 0,584 / 0,624; přední kus a počet `e` 0,129 / 0,347 / 0,329 / 0,241; počet `e` a zadní kus 0,124 / 0,488 / 0,482 / 0,355. Tři volné části 9,60 / 9,53 / 9,93 / 10,02 bitu, slovo 8,46 / 7,82 / 8,34 / 8,66.
- dva kotouče po 17 a počítadlo se třemi polohami: 867 nastavení píše 859 různých slov, 16 nastavení sdílí slovo s jiným.
- f49v: podíl slov řádku se znakem značky, vlastní řádek minus ostatní −0,038; při zamíchání značek stejně nebo víc 4 029 z 5 000.
- → slovo jsou tři části, ne deset míst, ale ani tři části nejsou nezávislé; sedmnáctka u předního kusu je věc prahu a ruky.

### 3. 10. 20:48 · Třetí dávka úsporných šifer: dva kotouče a počítadlo e, M7 (`cipher_family.py`, `data/cipher_family_run3.txt`; 50 textů)
- Voynich: A prvních 10 000 slov 2 378 různých, 68 % jednou; B prvních 10 000 slov 1 807, 65 %; B prvních 20 000 slov 3 290, 65 %.
- sloupce: fakta z 21 / návaznost slov / jádra / koncovka → jádro / čtyři jádra / délka (mediány).
- podoba A (zadní kotouč otočený jednou za arch): 10 / 0,277 / 0,032 / 0,026 / 51 % / 1,38. Návaznost slov nejméně 0,067. Různých slov na 10 000 slov 723 (337 až 823), jednou 14 %; na 20 000 slov 797 (397 až 851), jednou 8 %.
- podoba B (oba kotouče se točí po každém slově): 9 / 0,003 / 0,002 / 0,072 / 51 % / 1,39. Návaznost slov do 0,025 u 48 textů z 50, jádra do 0,005 u 42. Různých slov na 10 000 slov 823 (519 až 857), jednou 10 %; na 20 000 slov 855 (630 až 858), jednou 2 %.
- slova, která šifra napíše a která stojí v podobě B: medián 55 % (A) a 44 % (B).
- → podoba B sedí ve čtyřech mírách (pořadí, jádra, stopa po stavu, nerovná jádra) a padá na slovníku: 855 různých slov proti 3 290 a 2 % jednorázových proti 65 %.

### 3. 10. 20:48 · Jak velký slovník dají malé kotouče (`vocabulary_of_discs.py`, `data/vocabulary_of_discs_run.txt`; 50 textů v latince, prvních 20 000 slov)
- Voynich A: 11 231 slov, 2 578 různých, 67 % jednou. Voynich B: 20 000 slov, 3 290 různých, 65 % jednou.
- slova textů sama: medián 3 442 různých, 57 % jednou.
- jedno nastavení na slabiku: 794 (285 až 867), jednou 13 % (0 až 23 %); 1,00 nastavení na slovo.
- vzácné slabiky hláskované dvěma nastaveními: 1 114 (285 až 3 009), jednou 32 % (17 až 55 %); 1,03 nastavení na slovo.
- totéž s volnými tvary: 2 392 (794 až 5 035), jednou 41 % (30 až 59 %).
- jedno psané slovo za slovo textu: 3 425 (1 059 až 15 812), jednou 57 % (19 až 89 %); 1,80 nastavení na slovo.
- totéž s volnými tvary: 5 396 (2 108 až 17 470), jednou 65 % (39 až 92 %).
- → velikost a tvar slovníku rukopisu odpovídá tomu, že psané slovo je slovo textu, ne slabika.

### 3. 10. 20:48 · Dluhy na skenech (`docs/pozorovani/skeny_dluhy.md`, `data/f66r_sloupce.tsv`, `data/scans/f49v_full.jpg`)
- f49v stažena v 2 935 × 3 769 bodech (dřív 1 500 × 1 926); znak sloupce má 20 až 45 bodů. f66r větší než 2 793 × 3 707 služba nedá. Většina herbáře je ve složce v šířce 1 500.
- `e` ze sloupce f49v proti 16. místu řady f57v: řádky 13, 20, 24 ne (kulaté `c` bez dlouhého tahu), řádek 5 nejde poznat. Znak řady je asi 45 bodů široký a 25 vysoký.
- oblouček: řádek 6 čistý srpek, řádek 14 oblouk se zoubkem, řádek 21 skoro zavřený kroužek; v řadě f57v protějšek nemá.
- číslice 1 až 5: tvary jako foliace (2 ležaté „z“, 3 rovný vršek a vlnovka, 4 vzpřímená, 5 vlnovka s praporkem), jiné než ve značkách složek. Šířka tahu 2,6 až 3,7 bodu (střed 2,9), sloupec 3,4 až 4,5, text 3,5 až 4,5; nahnědlost 3 až 12 proti 10 až 16. Číslice 2 až 5 bledší než foliace, jednička tmavší. Další číslice na okraji nejsou.
- f66r: 12 slov z 15 sedí ke znaku jednoznačně, `saiin`, `qolsa`, `raral` na hraně. Test „slovo končí znakem u sebe“ při všech sousedních variantách 4 z 15, rozdáno znovu 1,66, 3,3 %; „tím nebo znakem pod ním“ 5 z 15, 2,19 až 2,39, 2,0 až 4,2 %. Tabulka `LINE` ve skriptu se u znaků 26 a 32 liší od měření o jeden řádek.
- stupnice: f67r2 12 hřebenů (zoubky 7, 5 až 6, 7, 8, 6, 6, 7, 6, 8, 8, 4, 8), 23 čitelných krátkých skupin (dvojka nejméně 10krát, trojka nejméně 8krát, čtyřka jednou), 11 dvojteček; f67v 24 rámečků, počty značek 4, čtyřikrát 5 nebo 6; rozety malý kruh 8 skupin po 3 (jedna možná 4), kroužky na stopkách 8 až 9; f70r1 9 kroužků; f69r 6 znaků, cípy po 3 dílcích, pruh se skupinami 3, 3 až 4, 4, 5, 5, 4.
- → žádná řada počtů neroste po jedné jako počítadlo; sedmnáctka nikde.

## 3. 10. 2026, den a večer: stroje, klíč, kralykovy návrhy a slitá slova

Po dluzích na skenech se den točil kolem jedné otázky: jde postavit pomůcka do ruky, která rukopis napíše? Postupně vznikly stroje z okrajů řádku (O), z popisků a archu (P), stroje, kde psané slovo je slovo textu (W), otočná mřížka (G), šifry nad řadou sedmnácti značek (M8 až M11), hranol s kroužky (M7b), tři pomůcky doslova podle f57v (F) a nakonec syntéza S1 až S3. K obrázkům strojů vznikly společné kreslicí díly (`scripts/figure_parts.py`) a nákres f57v s přepisem (`scripts/f57v_drawing.py`); to nejsou měření. Všechno je sepsané v `docs/hypotezy_agenti/mechanismus.md`. Nejblíž vyšel list se seznamem slov a mřížkou měněnou po arších (S1), a chyběla mu slova psaná jednou a obliba archu.

Potom RemoteFox tlačil na klíč: není počasí archu změna klíče, není poslední znak slova klíč, nemíchá první znak řádku něco jiného než četnosti, není to špatná dobová šifra s nulami poznatelnými od oka? Čtyři testy, každý se zasazeným klíčem, a čtyřikrát ne. U dvou z nich první verze neměla sílu nebo měřila špatnou věc (`seam_key.py`, `line_key_relations.py`); obě první verze jsou uložené jako `_run_first.txt`. Hledání skrytých tříd se zachovaným švem kontrolou neprošlo vůbec.

Večer (od 20:48 je složka git repozitář, časy u nadpisů jsou časy commitů) přišly kralykovy dva návrhy a šifra Naibbe. Test pevného odstupu neměl sílu, takže o návrhu nic neřekl; další čtyři testy (K3 až K6) už sílu měly. Pak otázka RemoteFox na malý slovník kotoučů ukázala, že slovník má dvě vrstvy, a z ní vyšla poslední otázka dne: jsou slitá slova chyba, nebo zvyk písaře v psaní mezer? Zvyk. Tím se změnilo, proti čemu se stroje mají měřit, a z toho vzešla celá práce 4. 10.

Dávky z tohoto dne (stroje, periody kol, lokalita slov, šev za prvním znakem, počasí jako klíč) neprošly nezávislou recenzí.

### 4. 10. 23:47 · Dlužné testy z textu (`owed_tests.py`, `data/owed_tests_run.txt`; `docs/pozorovani/dluzne_testy.md`)
- sedm testů, které zůstaly jen jako návrh, každý se zasazeným signálem.
- okraj f49v jako „předchozí slovo“: p 0,80 až 0,91; zasazený signál test pozná v 59 až 93 % běhů.
- písmeno navíc na začátku řádku se jako konec předchozího slova chová jen u `s` a `o`, ne u `y` a `d`.
- šev přes konec řádku: 0 ± 0,01 bitu proti 0,09 až 0,26 uvnitř řádku.
- střídání prvního znaku řádku má směr (131 proti 74 ± 10), cyklus ne.
- samotné znaky mezi slovy jsou většinou odtržený první znak dalšího slova.
- kontroly u T2 a T4 neprošly kvůli šifře, ne kvůli testu; T4 vylučuje jen podobu M2, kde jádro je celé heslo.
- → soubor záporných odpovědí: okraj f49v ani písmeno navíc šev nenahrazují, přes konec řádku nevede nic.

### 4. 10. 23:47 · Stroje z okrajů řádku a řetězu slov, O1 až O10 (`machines_edges.py`, `data/machines_edges_run.txt`; 9 textů, O10 později na 17)
- co se v rukopisu jak často mění: nastavuje se jednou za arch, přední i zadní kus; řádek ani odstavec nic nenastavují; mezi slovy vede řetěz o jednom článku, který se na konci řádku přetrhne.
- řetěz s dorazem (O2, O10): návaznost slov 0,007 a 0,010, čtyři jádra 45 a 46 %, různých slov 987 a 1 359 (rukopis 3 290).
- → kostra řetězu sedí, všechny padají na slovníku; okraje řádku vycházejí jako zvyk písaře, ne klíč.

### 4. 10. 23:47 · Je f57v doslovný nákres kotoučů? F1 až F3 (`f57v_device.py`, `data/f57v_device_run.txt`; `docs/pozorovani/f57v_nakres_kotoucu.md`)
- pro nákres: kružnice z jednoho vpichu po stejném kroku (stejně pravidelné je 1 % náhodných sad poloměrů); řada sedmnácti čtyřikrát, každé opakování nad jednou postavou.
- proti: položky „značky + slovo“ nemají pravidlo vstup → výstup; sedm ze šestnácti značek řady se v textu skoro nevyskytuje; prázdné pásy jsou holý pergamen; čtvrtý prstenec není druhý kotouč; nápisy u postav nejsou jedno slovo ve čtyřech nastaveních.
- tři pomůcky podle stránky: F1 přečte 55 % znaků, F2 není jednoznačná, F3 pokryje šest dvojic.
- → nakreslená jako kotouč, jako pomůcka na text nefunguje.

### 4. 10. 23:47 · Stroje, kde psané slovo je celé slovo textu, W1 až W8 (`machines_words.py`, `data/machines_words_run.txt`; 4 texty, W8 později na 17)
- slovník rukopisu je blíž slovům jazyka než slabikám ve 49 textech z 50.
- rozptyl délky slova složeného z nastavení slabik 3,7, rukopis 1,6; slovo rukopisu má 57 % jeden kus, 27 % dva, druhý kus je přívěsek o jednom znaku.
- nejblíž W8: návaznost 0,001, čtyři jádra 42 %, 4 705 různých slov, rozptyl délky 2,68.
- → padají na délce slova; přeházení celých slov mřížkou je jediné, co srazí návaznost bez stopy stavu.

### 4. 10. 23:47 · Hranol s navlečenými kroužky, M7b (`machine_prism.py`, `data/machine_prism_run.txt`; 50 textů)
- deset kroužků o 2 až 6 stranách, dvě podoby (slabika jako číslo; každý kroužek nese svůj kus slabiky).
- návaznost slov 0,86 až 0,94 bitu; nejsilnější vazba míst slova 0,04 až 0,14 bitu (rukopis 0,59 až 0,66); točí se jiné kroužky než v rukopisu.
- → padá; zadní místa slova se v rukopisu chovají jako jeden kus.

### 4. 10. 23:47 · Řádky podle prvního písmene (`line_groups.py`, `data/line_groups_run.txt`)
- liší se jen řádky začínající vysokým znakem (první řádky odstavců).
- řádky na `y`, `d`, `s`, `o` se mezi sebou neliší: stejně velký rozdíl dá náhoda v 25 až 70 % přerozdělení; kontrola s klíčem řádku rozdíl ukáže pokaždé.
- → řádky se stejným prvním písmenem jiná slova nenesou.

### 4. 10. 23:47 · Šifry nad řadou sedmnácti značek, M8 až M11 (`cipher_marks.py`, `data/cipher_marks_run.txt`)
- kolo se čtyřmi zastávkami, posuvný pásek (značka řádku = posun), kolo s ukazatelem, list s tabulkou 17 × 17 a sloupcem hesel.
- návaznost slov 0,42 až 0,92; nejvýš 1 156 různých slov; zápis přes dvojnásobek vstupu.
- pásek u prvního znaku řádku: o dva řádky níž se opakuje jako v rukopisu, o řádek níž ne.
- → všechny padají.

### 4. 10. 23:47 · Stroje z popisků, archu a gramatiky slova, P1 až P10 (`machines_labels.py`, `data/machines_labels_run.txt`)
- první písmeno popisku o druhu věci: +0,005 bitu; popisek je slovo bez sousedů.
- pořadí oblíbenosti koncovek mezi archy drží: pořadová korelace 0,68 až 0,75 (pootočený kotouč dá 0,07).
- polovina očekávaných kombinací částí slova chybí; tři zarážky jich vysvětlí 78 %.
- návaznost slov deseti strojů 0,113 až 0,820.
- → jako šifra padají; jako popis obstojí klidová poloha pro popisek (P2) a zarážky (P6).

### 4. 10. 23:47 · Otočná mřížka a test periody, G1 až G4 (`machines_grille.py`, `grille_test.py`, `data/machines_grille_run.txt`, `data/grille_test_run.txt`)
- mřížka nad celými slovy: návaznost slov 0,60 → 0,016, četnosti zůstanou.
- test periody najde mřížku 3 × 3 až 6 × 6 v textu velikosti jedné ruky v 95 až 100 % případů, v zamíchaném textu nikdy.
- rukopis: nic, u žádné ruky, se čtverci od stránky, odstavce ani řádku.
- test oslepne, když se velikost mřížky mění po arších nebo se při opisu ztrácejí slova; šev ani značky na krajích řádku mřížka nevyrobí.
- → mřížka pevné velikosti v rukopisu, jak je psán, není.

### 4. 10. 23:47 · Nastavuje písmeno na začátku řádku první slovo? (`line_letter.py`, `data/line_letter_run.txt`)
- slovo pod písmenem navíc, při stejném písmenu a stejném začátku, se od slov uvnitř řádku neliší koncovkou, počtem `e` ani délkou; jen ruka 3 má malý posun koncovek.
- písmeno se volí podle prvních jednoho dvou znaků slova; týž základ dostane jiné písmeno ve 40 až 60 % řádků; řádek nad, konec řádku nad ani stránka to neřídí.
- rozdíly z prostého srovnání vyrobí kritérium „písmeno + základ“ samo (`daiin` je slovo, proto se `d` + `aiin` nikdy nepřečte).
- → nenastavuje; sedí čtení „sada předpon vybraná podle slova“.

### 4. 10. 23:47 · Je v textu vidět kolo s periodou? (`wheel_periods.py`, `data/wheel_periods_run.txt`; `docs/pozorovani/periody_kol.md`; otázka RemoteFox)
- skládání přes periodu, spektrum a kruh pro přední kus, počet `e` a zadní kus; slova, první slova řádků, řádky se stejným písmenem, archy; ruce 1 až 3.
- žádná perioda 2 až 40 nepřešla práh: nejvýš 4,1 při prahu 5; kontroly bez kola až 4,5.
- zasazené kolo o 4, 6, 12 a 17 polohách: když řídí aspoň polovinu slov, test ho najde vždy, i dvě kola naráz; u čtvrtiny slov napůl nebo vůbec.
- kolo po archu (28, 11 a 8 archů) a kolo jen na řádcích s jedním písmenem test nevidí.
- → kolo po slově a po řádku není; pro arch slabé.

### 4. 10. 23:47 · Syntéza strojů S1 až S3 (`machines_synthesis.py`, `data/machines_synthesis/`; 50 textů, předpovědi zapsané před měřením)
- S1 (list, mřížka měněná po arších, pravidla opisu): návaznost slov 0,000, čtyři jádra 41 %, 2 108 různých slov, 0,89 znaku na písmeno, rozptyl délky 1,43, šev 0,105; test periody mřížku nenajde.
- S1 padá na slovech stojících jednou (34 % proti 65 %) a na oblibě archu (0,042 proti 0,11 až 0,15).
- S2 (dvojníky častých slov): návaznost 0,177. S3 (řetěz s dorazem): koncovka → jádro 0,366, čtyři jádra 18 %.
- M7 B: vazba předního a zadního kusu 0,026 proti 0,32 až 0,35.
- výhrady: tabulka, lísteček švu a pravidla zlomu jsou odečtené z rukopisu, takže délka slova, šev, okraje a popisky jsou do stroje vložené; nulová návaznost S1 plyne z přeházení slov samého.
- → S1 je nejbližší celek, nerozhodnuto; S2 a S3 padají.

### 4. 10. 23:47 · Lokalita slov: schová stroj, který přehází slova, i to, o čem text je? (`topic_locality.py`, `data/topic_locality_run.txt`; FAKTA P43)
- dvě míry, které se na pořadí nedívají: vlastní slova dokumentu a slova vázaná na odstavec; dokumenty po 90 slovech; 50 textů a dva herbáře.
- vlastní slova S1 smaže: Egerton 0,60 na heslo → 0,00; odchylka od rozdání u S1 medián 3,6, rukopis +3,0 / +2,3 / −1,8.
- vázaná slova, poměr k rozdání: holý text medián 1,5 (nejméně 1,11), po S1 medián 1,3 (nejméně 1,05), rukopis 1,13 / 1,15 / 1,08 při chybě asi 0,05; rukopis leží pod 43 z 50 textů zapsaných S1.
- návod pro písaře: 0,31 až 0,37 vlastního slova na dokument a poměr 1,49 až 1,54; podoba B ze stejné šablony 0,02 a 1,11.
- předpověď u vlastních slov nevyšla (čekala jsem, že S1 si je nechá).
- → slabé; S1 se od rukopisu odliší jen slabě, návod pro písaře na téhle míře padá.

### 4. 10. 23:47 · Skrytý proud symbolů proti nule se švem (`class_seam.py`, `data/class_seam_run.txt`, `data/class_seam_run_all_types.txt`)
- zasazená šifra „písmeno na slovo“ vyšla v obou bězích pod nulou (ruka 2: 0,054 až 0,075 proti 0,080 ± 0,010).
- rukopis nad nulou se zachovaným švem: 0,011 / 0,123 / 0,082 proti 0,002 / 0,080 / 0,061, tedy +4,0 / +4,2 / +5,0 odchylky.
- → kontrola neprošla, o šifře test nic neříká; platí jen, že pořadí nad šev existuje.

### 4. 10. 23:47 · Jak hluboko do dalšího slova šev sahá (`seam_depth.py`, `data/seam_depth_run.txt`; FAKTA D18; 60 zamíchání)
- další slovo na `ch` má vysoký znak po `-l` v 18 / 14 / 16 % proti 22 / 25 / 27 % z nuly (−3,6 / −8,6 / −6,5 odchylky); po `-n` v 33 / 39 / 37 % proti 29 / 30 / 31 % (+2,9 / +6,6 / +4,3).
- u dalších slov na `q` nic.
- dvojice: `ol chedy` 100 proti 73, `qokain chckhy` 23 proti 9, `dain chedy` 19 proti 28, `chey chedy` 2 proti 11.
- bez kontroly na srovnávacích textech.
- → konec slova řídí i to, jestli další slovo dostane vysoký znak, u všech tří rukou.

### 4. 10. 23:47 · Počasí archu jako klíč nebo pootočený rotor (`group_keys.py`, `data/group_keys_run.txt`, `data/group_keys_run_text_only.txt`; FAKTA H17; otázka RemoteFox)
- mezi stránkami z obou konců osy počasí: 0 přesunutých koncovek a 0 jader u všech tří rukou; zasazené pootočení o krok přes +180 odchylek.
- arch proti ostatním: 40 srovnání, medián −0,2, nad +3 dva archy.
- index koincidence po arších: koncovky +12 až +16 %, celá slova +27 až +36 %; po stránkách +4 až +6 % a +10 %.
- podle prvního znaku řádku se text nezostří (začátky a koncovky do +1 %, jádra +1 %).
- přejmenovává se `ain` ↔ `aiin`: arch T3 ruky 3 má `aiin` 17,7 % proti 10,7 % a `ain` 3,1 % proti 7,1 %; mezi rukou 1 a rukama 2 a 3 šest koncovek z šestnácti, zisk 0,078 proti 2,2 u zasazeného rotoru.
- stránky bez kreseb dávají totéž (ruka 3 11 119 slov, ruka 2 1 782).
- → počasí je obliba, ne klíč; výjimka je počet čárek.

### 4. 10. 23:47 · Je poslední znak slova klíč, kterým se čte další slovo? (`seam_key.py`, `data/seam_key_run.txt`, první verze `data/seam_key_run_first.txt`)
- zasazený klíč: políčko jádro × koncovka je uvnitř skupin ostřejší o 24 až 34 % (+40 až +60 odchylek), přejmenování +6 až +258, třetí slovo ví o konci prvního (+11 až +14).
- rukopis: zostření +1,5 / +3,1 / +4,2 % (+4,1 / +5,1 / +8,7 odchylky); přejmenování nejvýš +2,7 a +3,0 (po `-n`, ruce 2 a 3).
- tři slova do hloubky: +1,7 / +2,1 / +1,7 odchylky (0,012 až 0,013 bitu; zasazený klíč 0,083); slovo o jedno dřív +0,6 / −1,4 / −0,6.
- první verze testu (stejná stránka a stejné prostřední slovo, klíč zasazený na 38 až 46 % slov) neměla sílu.
- → klíč, který přepíná abecedy, to není.

### 4. 10. 23:47 · Nuly poznatelné od oka a symbol z části slova (`null_readings.py`, `data/null_readings_run.txt`; úvaha RemoteFox)
- 1 256 čtení (výběr slov podle jednoho nebo dvou rysů × symbol z jádra, koncovky nebo políčka).
- zasazené čtení obsadí špičku žebříčku (+1,9 / +8,5 / +4,7); ruka 1 dostala své písmeno jen na 38 % míst.
- rukopis: nejlepší čtení má nejmenší skóre +5,0, ale „všechna slova“ +3,8 / +4,4 / +6,9 a medián přes všechna čtení +1,4 až +1,9.
- pořadí nad nulou: políčko 0,024 / 0,028 / 0,040 bitu; `-edy` po `-edy` 376 proti 309, `-eey` → `-eedy` 19 proti 33, `-ey` → `-edy` 82 proti 104.
- → žádné čtení nevyčnívá; zbylé pořadí je barva místa.

### 4. 10. 23:47 · První znak řádku a vztahy uvnitř řádku (`line_key_relations.py`, `data/line_key_relations_run.txt`, první běh `data/line_key_relations_run_first.txt`; námitka RemoteFox)
- třináct vztahů × tři ruce: všech 39 políček mezi −1,5 a +2,8 odchylky.
- zasazený posun začátků slov po řádku: +5 až +37.
- první běh dal +5 až +16; dělala to četnost `p`/`f` v prvním řádku odstavce a míra, která změnu četnosti počítala jako změnu vztahu.
- → první znak řádku vztahy uvnitř řádku nemění.

### 4. 10. 23:47 · Řídká šifra s pevným odstupem (`fixed_offset.py`, `data/fixed_offset_run.txt`, první běh `data/fixed_offset_run_first.txt`; návrh kralyka; zapsáno 20:56)
- zasazená šifra bez chyby v odpočtu: součet skóre −1,5 odchylky (po rukách −2,5 až +3,5), míra na dvojice −1,3 (po rukách −1,9 až +3,0); z dvaceti nejvyšších dvojic na pravém odstupu 5.
- rukopis: součet skóre +0,9 / +2,9 / +0,1 a +2,9 dohromady; dvojice +1,4 / +0,1 / −1,8 a +0,5.
- 120 a 300 zamíchání místo tisíce.
- → test nemá sílu, hypotéza zůstala neměřená.

### 4. 10. 23:47 · Dvě vrstvy slovníku (`long_discs.py`, `data/long_discs_run.txt`; FAKTA A16; otázka RemoteFox; 21:25)
- prvních 20 000 slov B, jak jsou v přepisu, bez slučování volných tvarů: 4 261 různých slov.
- do vzorce přední kus + počet `e` + zadní kus padne 72 % slov: 1 397 různých, 47 % jednou.
- mimo vzorec 28 % slov: 2 864 různých, 78 % jednou, délka 5,48 proti 4,09; 81 % jde rozříznout na dvě slova ve vzorci.
- kusů 124 předních a 81 zadních; nezávislé kotouče ze všech 2 307 různých slov a 49 % jednou (po sedmnácti 859 a 16 %); rukopis má 35 % slov, která napíšou.
- jedno nastavení a u 28 % slov krátké druhé: 3 905 různých, 58 % jednou, délka 4,58 ± 1,65 (rukopis 4 261, 68 %, 4,48 ± 1,56); libovolné druhé nastavení 5 883, 78 %, rozptyl 2,45.
- → malý slovník kotoučů není překážka; platí jako počet, ne jako stroj.

### 4. 10. 23:47 · Šifra Naibbe a opisování tabulek od sousedů, K1 a K2 (`naibbe_tests.py`, `data/naibbe_tests_run.txt`; návrh kralyka; 21:32)
- 50 textů po 20 000 slovech, medián proti rukopisu B: fakta 12 z 21 (9 až 13); návaznost slov 0,006 proti 0,005; jádra 0,000 proti 0,003; koncovka → další jádro 0,029 proti 0,082; čtyři jádra 47 % proti 54 %; 3 203 různých slov proti 3 290, jednou 41 % proti 65 %; šev 0,005 proti 0,245; vazba kusů 0,373 proti 0,325; 3,02 glyfu na písmeno.
- autorův text Plinia: 12 faktů, šev 0,003, jednou 41 %.
- opis (p = 0,5 a 0,9): šev 0,005 a 0,007; stejný přední kus vedle sebe 0,95 → 1,07 → 1,22 (rukopis 1,06); při p = 0,9 návaznost slov 0,045.
- rukopis rozložený Greshkovými tabulkami: jedno čtení 80,1 % slov B a 71,3 % ruky 1, žádné 17,4 % a 24,6 %.
- sled písmen nad nulou se švem: B +0,012 bitu (4,9 odchylky), ruka 1 +0,002; šifra +0,588 (0,369 až 0,900), s polovinou slov nahrazenou +0,065.
- tabulka → tabulka: B +0,006, ruka 1 +0,012; šifra s opisem +0,175, s polovinou slov nahrazenou +0,024.
- z předpovědi nevyšla vazba kusů, návaznost jader a to, že opis podobnost sousedů přežene.
- → Naibbe padá na švu a slovníku, ne na pořadí; opis šev nevyrobí. Platí pro Greshkovy tabulky.

### 4. 10. 23:47 · Řídká šifra, testy K3 až K6 (`kralyk_tests.py`, `data/kralyk_tests_run.txt`; 22:24)
- **K3, opis od slova na řádku výš:** rukopis 0 z 54 buněk nad 3 odchylky u všech rukou; zasazený opis v síle 0,30 15 / 16 / 15 buněk, v síle 0,10 4 / 0 / 3. První běh měl chybu v nule (řádek mohl dostat nad sebe sám sebe), rukopis vyšel −3 až −5; opraveno. Nevysvětlená buňka: ruka 3, začátek proti začátku slova vpravo nad, −5,2.
- **K4, vata za prvním slovem odstavce:** stejné jádro −0,3 / +1,4 / +0,3 odchylky, vzdálenost nejvýš 1 +1,8 / +1,2 / +0,8; zasazená vata opisem 0,25 +5,4 / +7,2 / +10,3, opisem 0,75 +10,1 / +12,5 / +25,7; losovaná −0,6 / +0,0 / −0,4.
- **K5, řetěz s přeskokem podle rysu slova:** zasazený se vrátil celý ve 14 případech ze 14 (+9,9 až +22,1); po rukách 18 z 19, s 5 % chyb 17 z 20. Rukopis −1,3 až +1,6 po rukách, −1,1 až +1,9 dohromady. První běh hledal jiným skórem a zasazený řetěz neviděl.
- **K6, které hotové míry řídkou šifru poznají:** zisk ze slov o 6 až 11 míst zpět: rukopis 0,009 / 0,020 / 0,007, losovaná vata 0,018 / 0,019 / 0,014. Vata opisem: návaznost jader 0,177 / 0,136 / 0,195 proti 0,000 / 0,001 / 0,001.
- → praktická podoba řídké šifry v rukopisu není; otevřené zůstává přeskok podle celého slova, stálý přeskok a kombinace rysů.

### 4. 10. 23:47 · Stroje S4 až S8 (`machines_appended.py`, `data/machines_appended/summary_run.txt`; otázka RemoteFox; 23:09)
- S4 (list s 1 016 políčky): 2 790 různých slov, 38 % jednou (S1 2 108 a 34 %).
- S5a (přívěsek nesoucí konec slova): 3 064 slov, 42 % jednou, rozptyl délky 1,60, mimo vzorec 22 %, vstup jednoznačně u 81 % slov.
- S8 (úplný glosář): 4 750 slov, 64 % jednou; vlastní opakované slovo 0,28 na dokument (rukopis 0,01 až 0,07), poměr vázaných slov 1,38 (1,08 až 1,15).
- S5b (volná vata): 4 550 slov, 50 % jednou, obliba archu 0,007 bitu (rukopis 0,076 až 0,100).
- S6 (dlouhé kotouče s řetězem): návaznost 0,330, stopa 0,652, 2 096 slov, zpět jdou přečíst 2 % slov. S7: 1 988 slov, vazba kusů 0,77.
- obliba archu u všech 0,047 až 0,056 proti 0,11 až 0,15; nad zamíchaným vstupem 0,000.
- předpovědi vyšly u S4, S5a a S8; nevyšly u S5b, S6 a S7.
- → díru S1 nezavře žádný; slova psaná jednou a chybějící téma jdou proti sobě.

### 4. 10. 23:47 · Jsou slitá slova chyba písaře, nebo způsob psaní mezer? (`glued_words.py`, `data/glued_words_run.txt`; FAKTA A17; otázka RemoteFox; 23:21)
- jak často se kus píše dohromady s dalším slovem: `l` 90 %, `r` 78 %, `ol` 71 %, `al` 54 %, `or` 35 %, `ar` 31 %.
- kde stojí kus zvlášť, je mezera v přepisu nejistá ve 36 až 62 % případů (v celém textu 8 %).
- kratší kus u rozříznutelných slov: jeden znak 26 %, dva 47 %, tři 23 %, čtyři a víc 4 %.
- dvě běžná plná slova slitá v 7,9 % případů (389 proti 4 525 s mezerou).
- slovník prvních 20 000 slov: jak je psáno 4 397 různých a 69 % jednou; po rozříznutí 2 069 a 57 %; bez 588 slov (2,9 %), která rozříznout nejdou, 1 626 a 46 %.
- → zvyk v psaní mezer u krátkých kusů, ne nahodilá chyba; dělá polovinu slov psaných jednou.

## 4. 10. 2026: text po rozdělení slitých slov, jedna cesta měření, znak na začátku řádku

Den začal tam, kde 3. 10. skončil: otázkou RemoteFox, jestli slitá slova nejsou jen zvyk písaře. Jsou, takže všechny stroje se dosud měřily proti textu, který má slovník nafouknutý mezerami. V noci (commity ve 3:04) jsem slitá slova rozdělila ve dvou podobách (opatrné a volné), přeměřila na rozděleném textu vlastnosti a potom 66 strojů, Naibbe a návod pro písaře. Nesedělo nic, jen se přeskládalo pořadí. Do `SIFRA.md` přibyly dva požadavky z praxe ručního šifrování, které řekl RemoteFox.

Odpoledne šla slova psaná jednou: překlepy to nejsou, víc než polovina jsou dál slití a šum přepisu, a stojí na okrajích řádku. Z toho vznikl normalizovaný korpus (jedna tabulka slov s polohou a vrstvami úprav) a nad ním jedna cesta měření: korpusy, jedna sada měr, tabulka pro každý korpus, stroje proti tabulkám. Odhad z rozboru slov psaných jednou, že bez slití a šumu jich zbyde 38 až 40 %, nevyšel: zůstává 63 % (opatrný řez). Měření strojů novou cestou (822 běhů) se večer po dvou hodinách zastavilo na 434. běhu, pak navázalo a doběhlo před půlnocí.

Mezitím revize: které vyloučené třídy šifer stály na vlastnostech, které řez změnil? Do hry se nevrátilo nic, ale „slovo je slabika“ teď padá na pořadí, ne na velikosti slovníku. Periody se přeměřily na rozděleném textu. První přeměření kol a mřížky bylo neplatné: skripty vrátily výsledky uložené v mezipaměti ze psaného textu. Druhý běh šel s prázdnou mezipamětí.

Večer vznikl spis `remotefox_analyza_kola_pokusy.md` o řadě značek a stránka `DIVNE.md`. Ze spisu vyšlo, že staré testy řady braly první znak každého řádku, ale jen u čtvrtiny řádků je to znak přidaný navíc; test řady se proto zopakoval jen na oddělených znacích. Řada to není. V debatě o tom, co ten znak je, jsem dvakrát přehnala formulaci. Nejdřív jsem napsala, že znak jde za slovem za sebou, tedy že je slovem určený; po přepočtu vysvětlí slovo z 2,16 bitu znaku asi 0,45, zhruba pětinu, a s rukou 0,6. Opraveno v dalším commitu (21:57): obliba podle slova, ne určení. Podruhé jsem řekla, že začátek slova nenese obsah; měření částí slova ukázalo, že začátek jde hlavně se svým jádrem (0,57 až 0,58 bitu), takže ke slovu patří.

RemoteFox dal dva tipy. První: znak je náhodný a píše se od něj dál jako od konce slova (výchozí stav). Slovo za znakem na něj švem nenavazuje, takže v téhle podobě ne; náhodná volba sama vyvrácená není. Druhý: klíče jsou dva, znak a stránka. Uvnitř stránky si řádky se stejným znakem podobnější nejsou. Pak jeho námitka, že ozdoba se nedělá nahodile u čtvrtiny řádků: člověk zdobí všude, nikde, nebo skoro všude. Spočítáno obráceně vyšlo, že řádek začíná slovem se začátkem nebo vysokým znakem v 84 % případů; znak navíc je jen viditelná část pravidla.

Na otázku, jestli to nemůže být sanskrt ve zvláštním písmu, vyšlo ne po slovech i po slabikách, a prohlídka indických písem očima předlohu taky nenašla. U popisků RemoteFox upozornil, že stejné slovo u různých věcí na různých stránkách nemusí znamenat jen „nejsou to jména“, ale i klíč podle stránky; je to zvýrazněné v `SIFRA.md` s plánem v `TODO.md`, změřené to není.

Měření strojů skončilo tím, že nesedí nic a nejblíž je návod pro písaře (25 až 30 měr z 36). Doklad pro postup bez obsahu to není: návod je model naučený na rukopisu, jeho tabulky jsou z textu odečtené. Stránka návodu to má teď nahoře. A poslední argument dne: jemné pravidelnosti textu (šev, řádek, obliba archu) nikdo v patnáctém století neviděl a nemohl je hlídat, a přesto drží u všech rukou. Musí tedy padat z postupu samy, jako vedlejší účinek. To vyřazuje i návod pro písaře jako doslovný popis toho, co písař dělal.

### 4. 10. 23:47 · Odlitý korpus: jak rozdělit slitá slova zpět (`unglued.py`, `data/unglued/corpus_run.txt`, `data/unglued/check_run.txt`; FAKTA A18; otázka RemoteFox; 3:04)
- opatrná podoba rozřízne 17,9 % slov (ruce 13,0 / 17,8 / 21,1 %), volná 24,0 % (18,5 / 22,5 / 27,4 %).
- kus = slovo, které stojí samo aspoň v 0,1 % slov (39krát z 38 718) a s tímtéž sousedem se píše i zvlášť aspoň v 5 % míst; prošlo 102 ze 158. Druhá podmínka přibyla po prvním pohledu na data, před měřením vlastností.
- neprošly `o` (2 % při 1 313 slitých místech), koncové `y` (1 %, 721), `cho` (4 %, 657), `d` (1 %, 331), `qo` (2 %, 301).
- kontrola 1 (1 169 slitých slov se známými hranicemi): opatrná 85,2 % správně, 1,8 % jinde, 13,0 % mine; volná 95,2 % a 4,8 % jinde.
- kontrola 2 (opatrný korpus slitý znovu): opatrná 90,2 % správně, vedle řízne 1,8 % celých slov; volná 81,7 % a vedle 8,9 % celých slov.
- po opatrném řezu mimo vzorec 10,0 % slov (2 684 různých, 87 % jednou; `odaiin` 66, `choky` 40, `cheky` 66); po volném 3,9 %.
- předpovědi: podíl řezu vyšel výš (čekáno 16 %), kusů třikrát víc než čekaných 30; přesnost kontroly vyšla.
- prahy jsou volba: při 0,05 až 0,2 % a 2,5 až 10 % se řeže 16,3 až 19,7 % slov.
- → opatrná podoba platí s chybou kolem desetiny hranic; volná řeže vedle.

### 4. 10. 23:47 · Které vlastnosti textu byly věc slitých slov (`unglued.py`, `data/unglued/properties_run.txt`; FAKTA A19; 3:04)
- opatrný řez, B: různých slov na 20 000 z 3 290 na 1 894 (volný 1 462); slova psaná jednou 65 → 63 % (volný 55 %); deset nejčastějších slov 20 až 23 → 30 až 32 % textu.
- délka slova rukou 2 a 3: 4,36 a 4,60 → 3,69 a 3,78 znaku; slova ve vzorci 75 a 69 → 92 a 90 %.
- čtyři jádra 53 → 69 % (A 45 → 55 %); vazba předního a zadního kusu 0,325 → 0,701 bitu.
- návaznost slov B 0,005 → 0,033 (volný 0,045), A 0,003 → 0,007; po rukách 0,002 / 0,003 / 0,002 → 0,006 / 0,021 / 0,022. Bez odříznutých kusů 0,006 (B) a 0,004 (A); bez všech slov typu kusu 0,000 až 0,001.
- šev 0,138 / 0,257 / 0,238 → 0,194 / 0,345 / 0,351; koncovka → další jádro 0,082 → 0,111.
- nemění se: arch → zadní kus 0,115 / 0,147 / 0,145 → 0,121 / 0,146 / 0,157; okraje řádku; bity na znak 1,89 a 1,96 → 1,84 a 1,89; poměr slov vázaných na odstavec 1,13 / 1,15 / 1,08 → 1,05 / 1,10 / 1,09.
- půlky odlitého B splní se starými rozsahy 18 a 19 faktů z 21, volně odlité 16 a 16.
- předpovědi nevyšly u slov jednou (čekáno 55 %, je 63 %), slovníku (čekáno 2 300) a čtyř jader (čekáno 55 %).
- → slití dělalo velikost slovníku, délku slova, čtyři jádra, vazbu kusů a nulovou návaznost slov v B; slova psaná jednou, arch, okraje řádku a lokalita drží.

### 4. 10. 23:47 · Stroje a šifry proti rukopisu s rozdělenými slitými slovy (`unglued_machines.py`, `data/unglued/machines_summary_run.txt`, `data/unglued/machines_table_run.txt`; 3:04)
- 66 strojů, Naibbe a návod pro písaře, každý rozříznutý stejnou funkcí jako rukopis; pásma: návaznost slov −0,013 až 0,053, čtyři jádra 50 až 74 %, aspoň 1 151 různých slov, délka do 2,0.
- kontrola staré míry: S1 13 faktů, 0,000, 2 093 slov proti 2 108 na padesáti textech.
- list se seznamem slov, čtyři jádra: S1 48 %, S4 46 %, S5a 45 %, S8 48 % proti 55 % (A) a 69 % (B); z prvních čtyř míst na 5., 6., 16. a 7.; slova jednou 33 až 42 % (S8 50 %) proti 63 %.
- G1 a G4 ve všech čtyřech pásmech (čtyři jádra 56 a 57 %), ale 31 a 32 % slov jednou a šev 0,06 proti 0,35.
- Naibbe: návaznost 0,051, čtyři jádra 61 %, 2 007 slov, šev 0,121; slov jednou 43 %, obliba archu 0,000, 12 faktů.
- návod pro písaře: 20 faktů a čtyři pásma; vlastní opakované slovo 0,18 (rukopis 0,01), poměr vázaných slov 1,46 (1,05).
- zamíchaná písmena splní 16 faktů, víc než každý stroj nad textem kromě indikátoru (16).
- meze: S1 je pod pásmem čtyř jader o dva body; souhrn strojů neprošel nezávislou recenzí (skripty ano).
- → nesedí nic; pořadí se přeskládalo, a rozhodují o něm čtyři jádra.

### 4. 10. 23:47 · Slova psaná jednou: překlepy, slitá slova, nebo výjimky? (`rare_words.py`, `data/rare_words_run.txt`; FAKTA A20; 17:54)
- celý rukopis, opatrně odlitý: 46 235 slov, 5 464 různých, 3 765 jednou.
- třídy: 45 % jde rozdělit na dvě slova vzorce, 10 % na tři, 16 % vzácný nebo nečitelný znak, 22 % slovo vzorce s neobvyklým kusem, 6 % z obvyklých kusů. U slov psaných pětkrát a víc 12 / 0 / 1 / 30 / 57 %.
- jeden znak od běžného slova 51 % (texty 5 až 34 %, medián 25 %); rukopis z nezávislých kusů 53 %; zasazené překlepy 92 %.
- místo: první slovo řádku 14,8 %, poslední 12,3 %, uvnitř 5,7 %; první slovo odstavce 35,5 %; ruce 9,5 / 4,9 / 7,3 %; popisky 18,1 %.
- rozptyl po stránkách 4,6krát nad náhodou (texty medián 3,5; překlepy 0,9); po slově psaném jednou 1,40krát častěji (texty 1,15; překlepy 0,88).
- soused o jeden znak jiný: 9 %, na zamíchané stránce taky 9 %.
- „jde rozdělit“ platí i pro 12 % běžných slov, takže ne všech 55 % jsou slití.
- → překlepy to nejsou; z větší části zbylá slití a šum přepisu, a stojí na okrajích řádku.

### 4. 10. 23:47 · Normalizovaný korpus (`corpus.py`, `data/corpus/build_run.txt`, `data/corpus/table_run.txt`; FAKTA A21, A22; 19:03)
- 39 026 slov v `data/corpus/tokens.tsv`; nečitelných 308, se vzácným znakem 588; opatrně rozříznuto 6 929, volně 9 297.
- znak navíc před prvním slovem řádku: sejmut u 801 z 3 319 (24,1 %); `y` 237, `d` 214, `t` 157, `s` 156, `p` 37. Kontrola na druhém slově řádku: 85 ze 4 037 (2,1 %).
- první slovo odstavce: 324 ze 712 (45,5 %); `p` 182, `t` 94, `k` 34, `f` 14.
- slovník, prvních 20 000 slov B: 3 342 různých a 65 % jednou; bez šumu 3 176 a 64 %; bez znaků navíc 3 058 a 65 %; s opatrným řezem 1 708 a 63 %; s volným 1 317 a 53 %.
- jednou ze všech slov textu: 10,9 % → 5,4 % → 3,5 %.
- odhad 38 až 40 % slov psaných jednou nevyšel.
- → znak navíc na začátku řádku je skutečný; podíl slov psaných jednou vrstvy nesrazí.

### 4. 10. 23:47 · Jedna cesta měření (`metrics.py`, `data/metrics/tables_run.txt`; `SYSTEM.md`, `docs/system/`; 19:30)
- čtyři korpusy (jak je psán, očištěný, opatrně a volně rozdělený), jedna funkce s 38 čísly (21 faktů síta a 17 měr ze souhrnu strojů), na A, B, jejich půlkách a rukách 1 až 3.
- rozsah pro stroj se bere z rozdílu mezi půlkami téhož textu.
- korpus „jak je psán“: A 11 231 slov, B 23 084, ruce 10 481 / 10 806 / 11 703; dává do slova stejný text jako starý čtenář (`tests/test_corpus.py`).
- → nové stroje a míry se měří touhle cestou, ne vlastním skriptem.

### 4. 10. 23:47 · Je slovo slabika, když se slitá slova rozdělí? (`syllable_units.py`, `data/syllable_units_run.txt`; FAKTA C10; 20:25)
- B ve čtyřech korpusech proti slabikám a slovům 40 textů v latince; prvních 20 000 jednotek.
- různých jednotek v 10 000: jak je psán 1 807, opatrně 995, volně 834; slabiky 545 / 813 / 1 362 (nejméně / medián / nejvíc), slova 1 149 / 2 050 / 3 455.
- z nich jednou: 65 / 62 / 55 %; slabiky 26 / 35 / 47 %.
- růst slovníku z 10 000 na 20 000: 1,82 / 1,72 / 1,58krát; slabiky 1,23 / 1,30 / 1,47krát.
- opakované dvojice proti zamíchaným: 1,24 / 1,13 / 1,15krát; slabiky nejméně 1,57krát, slova nejméně 1,35krát.
- část slov psaných jednou jsou zbylá slití a šum (A20); dělení na slabiky je hrubé.
- → slabika to není, ale z jiného důvodu než dřív: padá na pořadí a růstu slovníku, ne na velikosti.

### 4. 10. 23:47 · Periody po řezu (`data/recheck/period_key_*.txt`, `wheel_periods_*.txt`, `grille_test_*.txt`; 20:37)
- první přeměření kol a mřížky neplatné: skripty vrátily uložené výsledky ze psaného textu. Druhý běh s prázdnou mezipamětí.
- klíč posouvaný po slovech: nejvýš 1,10; texty bez klíče 1,05 až 1,09, s klíčem 1,39 až 1,70.
- kola po slově, řádku a archu: nejvýš 4,1 při prahu 5.
- mřížka, bloky od druhého slova řádku, ruce 2 a 3: z 9 až 17 (psaný text 6 až 10; zamíchaný 4 až 6; nejslabší zasazená mřížka 10,7, typicky 29 až 36); nejlepší velikost 8 až 9.
- signál vázaný na odstavec (z až 39) je celý z prvního řádku odstavce: bez něj 2,8 až 5,0.
- → klíč po slovech ani kolo s periodou nejsou; u mřížky zůstal signál vázaný na řádek, nejspíš místo slova v řádku, kontrola na to chybí.

### 12. 10. 02:46 · Jdou znaky navíc před řádky pod sebou v pevném pořadí? (`marks_order.py`, `data/marks_order_run.txt`; FAKTA A23; `remotefox_analyza_kola_pokusy.md`; 21:50 až 22:23)
- 174 odstavců, 508 znaků (`d p s t y`), 334 dvojic.
- stejný znak pod sebou 29 % (−1,6 odchylky); zasazená řada 10 a 15 %; jen vyhýbání 0 % (−7,5).
- nejlepší kruhové pořadí, krok o jedno: −1,8; zasazená řada +11,2.
- co znak říká o dalším: 0,070 bitu (−1,2); zasazená řada 0,547 (+21,9).
- pořadí kruhu z f57v mezi `d p t y`: druhé místo ze šesti, +0,2.
- s čím znak jde: první znak slova za ním 0,447 bitu (zamíchané 0,039), ruka 0,103, druh stránky 0,095, délka řádku 0,009.
- před `ch` (343 řádků) `y` 40 % a `d` 33 %; před `o` (199) `s` 58 % a `t` 29 %; před `sh` (175) `d` 51 % a `y` 32 %; před `a` (49) `t` 57 %.
- konec chybějícího slova to není: uvnitř řádku stojí před `ch` konce `y` 29 %, `n` 24 %, `l` 20 %, `r` 18 %; `n`, `l`, `r` jako znak navíc nestojí nikdy.
- tip RemoteFox (náhodný znak jako výchozí stav): po slově na `-y` začíná další na `q` ve 28 % a na `ch` ve 13 %; po znaku navíc `y` na `ch` v 58 %, na `sh` ve 24 %, na `q` nikdy. Rozdíl rozdělení 0,66 (`y`), 0,72 (`d`), 0,51 (`s`).
- znak nese 2,16 bitu; začátek slova za ním vezme asi 0,45, s rukou asi 0,6; zbývá kolem 1,6 bitu.
- první zápis („jdou za slovem za sebou“) říkal víc, než čísla nesou; opraveno na „oblibu podle slova“.
- → řada to není, šev to není; znak má oblibu podle slova za sebou a z větší části ho neurčuje nic, co jsme měřili.

### 4. 10. 23:47 · Dva klíče naráz: znak řádku a stránka (`marks_page.py`, `data/marks_page_run.txt`; FAKTA A24; tip RemoteFox; 22:40)
- znak navíc (717 řádků), koncovky / jádra / slova: stránka −0,6 / +1,4 / +1,1; arch +1,7 / +2,2 / +2,0.
- první znak každého řádku (3 578 řádků): stránka +3,4 / +3,0 / +3,6; arch +5,1 / +5,4 / +6,0; bez prvních řádků odstavců +2,0 / +1,2 / +2,4 a +2,4 / +2,4 / +3,3.
- zasazený klíč znak × stránka: u 10 % slov +3,4 až +15,8 (arch +6,5 až +26,8), u 20 % slov +10,7 až +54,7 (+18,0 až +70,3).
- pohled „první slovo“ +9 až +33: známá věc z A23.
- slepé místo: klíč, který mění význam a četnosti nechá; u znaků navíc je na stránku průměrně šest řádků.
- → klíč znak × stránka, který by měnil četnosti, v textu není.

### 4. 10. 23:47 · Čím řádek začíná (`line_start.py`, `data/line_start_run.txt`; FAKTA A25; námitka RemoteFox; 22:58)
- se začátkem / vysoký znak / holé `ch`, `sh` / holé `a` / holé jiné: uvnitř řádku 51 / 9 / 27 / 5 / 8 % (22 127 slov); první slovo řádku 75 / 9 / 10 / 0 / 5 % (3 161); druhé slovo 39 / 9 / 39 / 6 / 7 % (3 875); poslední 55 / 8 / 17 / 9 / 11 % (3 875); první slovo odstavce 13 / 85 / 2 / 0 / 1 % (714).
- ruce: první slovo řádku má začátek v 75, 74 a 77 %.
- → řádek začíná slovem se začátkem nebo vysokým znakem v 84 % případů (uvnitř řádku 60 %); znak navíc u čtvrtiny řádků je viditelná část pravidla.

### 4. 10. 23:47 · Je skutečná mezera až před jádrem dalšího slova? (`word_joints.py`, `data/word_joints_run.txt`; FAKTA D19; otázka RemoteFox; 23:08)
- bity nad zamíchanými částmi, A / B jak je psán a A / B opatrně rozdělený.
- začátek ~ vlastní jádro 0,579 / 0,571 a 0,587 / 0,474.
- jádro ~ koncovka 0,904 / 1,007 a 1,058 / 1,180.
- koncovka ~ začátek dalšího slova 0,037 / 0,116 a 0,044 / 0,154.
- koncovka ~ jádro dalšího slova 0,067 / 0,117 a 0,082 / 0,138.
- → ne; začátek patří ke svému slovu, šev je proti vazbám uvnitř slova malý.

### 4. 10. 23:47 · Sanskrt po slovech a po slabikách (`sanskrit_check.py`, `data/sanskrit_check_run.txt`; FAKTA C11; otázka RemoteFox; 23:08)
- tři sanskrtské texty, dva pálijské, tibetský lékařský svazek; jen míry, které písmo nezmění.
- sanskrt po slovech: 5 301 až 6 667 různých v 10 000, jednou 81 až 85 %, délka 8,1 až 11,1, opakované dvojice 2,76 až 4,37krát.
- sanskrt po slabikách: 1 308 až 1 820, jednou 42 až 46 %, růst 1,33 až 1,39krát, opakované dvojice 2,46 až 3,13krát.
- rukopis B: 1 807 (jak je psán) a 995 (opatrně), jednou 65 a 62 %, opakované dvojice 1,24 a 1,13krát.
- tibetština po slabikách: 1 211, 34 %, opakované dvojice 1,75krát, jednotka o další 0,567 bitu.
- → nesedí; padá na tomtéž co ostatní jazyky, sousedé se opakují.

### 4. 10. 23:47 · Stroje proti čtyřem tabulkám (`metrics.py`, `data/metrics/machines.jsonl`, `data/metrics/summary_run.txt`; `docs/system/vysledky_stroju.md`; 23:24)
- 68 strojů a šifer a pět kontrol, 822 běhů, 36 měr proti rozsahu B. Běh se ve 21:25 zastavil na 434 z 822 (průběžné pořadí `data/metrics/summary_partial_run.txt`), pak navázal.
- měr v rozsahu (jak je psán / očištěný / opatrně / volně): návod pro písaře 25 / 25 / 29 / 30 (3 běhy); Naibbe 19 / 18 / 16 / 17; Naibbe s opisem 20 / 18 / 17 / 16; S1 18 / 18 / 17 / 15; S5a 18 / 19 / 13 / 15; S7 20 / 20 / 15 / 15; M7 A / B 9 / 10, 9 / 9, 10 / 8, 7 / 9; G1 7 / 6 / 10 / 9; zamíchaná písmena 11 / 12 / 18 / 17.
- všech 68 strojů proti opatrně rozdělenému textu: nejméně 3, medián 10, nejvíc 17; proti textu, jak je psán: 3, 9 a 20.
- na čem padají (z 68, text jak je psán): slova psaná jednou 66, `ch` s předponou 66, vzácná slova na začátku řádku 66, koncovka → další jádro 65, vazba přes mezeru 64, obliba koncovek 64, šev uvnitř řádku 62.
- návod pro písaře má proti opatrně rozdělenému textu mimo rozsah sedm měr: obě míry slov psaných jednou, délku častých slov, návaznost jader, vzácná slova na začátku řádku a obě míry tématu.
- M7 má 7 až 10 měr z 36, šifry v pořadí řeči nad částmi slova (M6) 10 až 15.
- počet měr v rozsahu je hrubé číslo: míry nejsou nezávislé (šev se měří čtyřmi způsoby); návod běžel na třech semínkách a jeho tabulky jsou odečtené z rukopisu.
- → nesedí nic; nejblíž je návod pro písaře, a ten je model naučený na rukopisu, ne doklad.

### 4. 10. 23:47 · Indická písma proti znakům rukopisu, očima (`docs/pozorovani/sanskrt_pismo.md`; 23:29)
- patnáct písem v tabulkách a třináct listů (tři z doby rukopisu: 1407, 1408 a asi 1465).
- osm slabých podob u nejjednodušších tvarů, rozházených mezi šest písem; vysoké znaky se dvěma smyčkami a lavice `ch` nemají protějšek nikde.
- stavba písma: linka nad znaky, značky nad a pod, spřežky pod sebou, přes 45 znaků proti 20 až 25.
- čtení očima, ne měření.
- → předloha mezi nimi není; o jazyku pod písmem to neříká nic.

## 5. 10. 2026, noc: popisky, řádek, zbylá vyloučení

RemoteFox šel spát s tím, že do rána je volná ruka. Čtyři úlohy běžely souběžně, každou dělal jeden subagent a výsledky se zapisovaly po kontrole.

### 4. 10. 23:49 · Stojí stejný popisek u stejné věci? Všech 121 opakovaných popisků očima (`scripts/label_crops.py`, `docs/pozorovani/popisky_opakovane.md`; FAKTA I28; otázka RemoteFox, prohlédl subagent)
- 121 slov, 357 výskytů; výřez u 331, bez výřezu 18 (12 na růžicích), osm na f66r viděno jen na celé stránce.
- úplně jiné věci 75 slov (62 %), stejný druh 28, podobné 4, nejde poznat 14; u slov s třemi a více výskyty úplně jiné věci 39 ze 45.
- ze 28 slov „stejný druh“ je 17 jen v zodiaku; 5 u nahé ženy v zodiaku i lázních, 3 u kořenů, 1 u hvězdy.
- stejná věc jen `dar` na f99r a f99v (týž kořen na líci a rubu).
- u jednoho druhu podle přepisu 36 slov, po zamíchání 21,4 ± 3,9 (zamíchání nedrží oblibu stránky).
- na jedné stránce u dvou různých věcí: `oky` f99r, `okeody` f102v1, `daldy` a `dal` f75v.
- dvojic „stejné slovo, jiná věc, jiná stránka“ 275 u 70 slov: postava × rostlina 79, postava × růžice 42, postava × pás diagramu 35, postava × voda 29.
- → jména věcí to nejsou; mezi obecnými slovy a klíčem podle stránky oči nerozhodnou, stejné slovo u dvou věcí na téže stránce mluví spíš pro obecná slova.

### 5. 10. 00:12 · Jsou popisky jména věcí zapsaná klíčem podle stránky? (`scripts/label_key.py`, `data/label_key_run.txt`, `docs/pozorovani/popisky_klic.md`; FAKTA I29; námět RemoteFox, spočítal subagent)
- zodiak, koncovka na stejném místě dvou stránek při nejlepším pootočení a směru: 1,606 proti 1,595 ± 0,013 bitu (+0,9); 34 dvojic stránek, 923 míst, 200 zamíchání uvnitř prstence. Zasazený klíč +48,9 (permutace) a +60,9 (krok po kruhu); při 70 % popisků +8,2 a +2,1; při 50 % +0,7 a +1,4. Když každý prstenec začíná jinde, +5,9 a +6,7 jen při 100 %.
- ostatních šest rysů, obě zarovnání: −1,7 až +1,0.
- jedna záměna koncovky mezi dvěma stránkami, zodiak: zisk 0,281 proti 0,314 ± 0,021 (−1,6); zasazený klíč +46,7 a +40,2, při 50 % +9,2 a +7,2, při 25 % −2,0 a +0,5. Všech 43 stránek: koncovka −2,5, začátek −6,1, vysoký znak −2,5; stejných slov 367 proti 300.
- míra z H17 na popiscích: zodiak −1,3, farmacie +0,7; zasazený klíč +0,1 a −0,6, tedy bez síly.
- 40 párů rostlin: pořadí vlastní herbářové stránky 0,499 psané, 0,509 s volnou koncovkou, 0,443 s volným vysokým znakem (p 0,09); kontrola najde 10 pravých párů ze 40 v 98 %, 5 ve 22 %. Pět silných párů 0,261 (p 0,023).
- stránky sdílející popisek: stejný oddíl +3,0 (uvnitř oddílu −2,2), ostatních sedm vlastností do ±2,3; sdílení 377 proti 432,8 ± 15,8.
- sdílená slova v textu: medián 14 výskytů, 8 % v textu není; slova z jedné stránky medián 0, 60 % není.
- obliba koncovek stránky v popiscích: korelace +0,127 (+2,4); slova vytažená z textu stránky +0,343 ± 0,060; lázně +0,29 proti +0,33, zodiak −0,08 proti +0,31.
- dvě chyby opravené během práce: nula u záměny napoprvé vyráběla zdvojená slova; kontrola u obliby stránky srovnávala slova s textem, ze kterého byla vylosována (+0,57 místo +0,34).
- → klíč podle stránky nad částí slova se společným seznamem věcí není; klíč nad celým slovem test nevidí; sdílené popisky vypadají jako obecná slova.

### 5. 10. 00:35 · Drží čtyři vyloučení šifer i po rozdělení slitých slov? (`scripts/recheck_exclusions.py`, `data/recheck/`, `docs/pozorovani/vylouceni_po_rezu.md`; spočítal subagent)
- přečtená slova: podoba B 23 188 psaný, 27 786 opatrně, 28 975 volně; ruce 1 / 2 / 3: 10 481 / 10 806 / 11 703 → 11 915 / 12 783 / 14 265 → 12 423 / 13 238 / 14 907.
- E8, B, vedle sebe / pod sebou (mbit): 178 / 20 → 372 / 40 → 435 / 39; latina 207 / 4, latina po sloupcích 8 / 166.
- E15, posun 0, celé slovo, A / B (bity): 0,002 / 0,003 → 0,001 / 0,008 → 0,001 / 0,006; 517 textů po sloupcích 5 % 0,068, medián 0,186.
- E7, B, vzdálenost 1 / 2 / 3 / 4 (mbit): 138 / 23 / 10 / −1 → 283 / 38 / 3 / −3 → 332 / 41 / 12 / −4; zamíchaný v řádku 8 až 25; bez odříznutých kusů 141 / 22 / 12 / 4. Stará čísla 146 / 45 / 33 se přesně nezopakovala (míra postavená znovu, původní skript není).
- A10: skoro jisté znaky 9,6 % ve všech třech podobách (po písmenech EVA 8,7 %); bity na znak 2,12 → 2,06 → 2,08; `i` / `n` / `q` 0,03 / 0,20 / 0,30 → 0,03 / 0,21 / 0,28 → 0,07 / 0,24 / 0,30.
- hesla ve zkratce, návaznost jader: rukopis B 0,003 → 0,011 → 0,012; šifra jak zapsaná nejméně 0,009, medián 0,047; obojí opatrně rozříznuté: šifra 0,084 / 0,150, šifra se zamíchanými slovy 0,007 / 0,065; volně 0,106 / 0,164 a 0,089 / 0,138; bez odříznutých kusů rukopis 0,003, šifra 0,005 / 0,040, zamíchaná 0,000.
- H17, přesunuto koncovek, ruce 1 / 2 / 3: 0 / 0 / 0 → 2 / 5 / 2 (z −0,2 / +1,3 / −0,8) → 2 / 5 / 3 (z +0,8 / +4,7 / +7,9); zisk nejvýš 0,104, zasazené pootočení 3,4 až 5,2 (z +112 až +737); bez odříznutých kusů 0 / 0 / 3.
- H17, stránky bez kreseb, ruka 3: z −0,0 → +10,7 → +8,5; bez kusů +3,9; přesouvá se `al` ↔ `am`.
- → přeskládání a výplň drží; hesla drží jen mezi plnými slovy, s kusy test nemá sílu; klíč po arších jako přejmenování sady drží, ale po řezu si pár podobných koncovek mění místa.

### 5. 10. 01:12 · Řádek jako jednotka: místo slova, konec řádku, kontrola k mřížce (`scripts/line_unit.py`, `data/line_unit_run.txt`, `docs/pozorovani/radek_jednotka.md`; FAKTA A26 až A29, E23; spočítal subagent)
- výpis je složený ze tří běhů téhož skriptu (`place`, `end`, `grille`); plný běh trvá asi 45 minut a jako celek ověřený není.
- místo ~ část slova, očištěný korpus, ruce 1 / 2 / 3, bity nad slovy zamíchanými uvnitř řádku (60×): začátek 0,044 / 0,024 / 0,064, jádro 0,067 / 0,067 / 0,089, koncovka 0,064 / 0,060 / 0,090; bez prvního a posledního slova 0,017 / 0,006 / 0,006, 0,016 / 0,008 / 0,023, 0,007 / 0,006 / 0,016.
- poslední slovo: jednou 16,1 / 11,4 / 18,9 % (uvnitř 7,6 / 3,7 / 6,3 %), slité 18 / 34 / 38 % (uvnitř 9 / 15 / 18 %).
- druhé slovo se začátkem 33,2 / 48,4 / 37,1 %, uvnitř 48,3 / 56,4 / 49,0 %, předpověď ze švu 46,7 / 55,1 / 46,8 %; ruka 2: za prvním slovem se začátkem 43,7 %, bez něj 56,6 % (−3,7 odchylky; bez slitých slov 40,1 proti 59,8 %, −5,2); ruce 1 a 3 +1,2 a −0,4.
- kontrola místa: posun o 4 až 5 bodů −1,2 až +5,6 odchylky, o 11 až 18 bodů 5 až 16, o 24 až 35 bodů 28 až 65.
- konec řádku, označené konce: `am` 20×, `m` 18×, `ry` 12×, `im` 12×, `om` 10×, `ly` 5×, `ls` 5×, `an` 4×.
- zásahy poslední / předposlední slovo, očištěný: sejmutí 7,6 / 1,4 % (198 z 295 je `y`), záměna 8,9 / 1,4 % (`m` → `r` 146, `m` → `l` 115), doplnění 1,3 / 1,4 %, vše 15,7 / 3,5 %; ostatní korpusy 16,7 / 3,3, 16,4 / 2,1, 17,7 / 3,4 %.
- kontrola konce: sejmutí vráceno v 69 % (běžná slova 91 %); záměna zasáhne 52 %, správně vrátí 32 %.
- slova psaná jednou, poslední / uvnitř: očištěný 17,3 / 7,1 % (18,5 odchylky), po pravidlu 15,9 %, horní mez bez prahů 14,1 %; opatrně 8,4 / 3,8 %, volně 6,7 / 2,1 %; 61 % zbylých opatrný řez dělí (uvnitř 40 %).
- mřížka, bloky od druhého slova, N 8 až 12, rukopis v odchylkách nuly: zamíchaná stránka až +11,8; místo od začátku −0,3 až +5,3; a poslední slovo zůstává poslední −1,2 až +1,0; napříč rukou −3,1 až +0,2; bloky od prvního slova −2,4 až +1,1.
- kontrola mřížky: rukopis přeskládaný mřížkou 9 oken ve všech blocích +3,2 / +5,4 / −0,1 (opatrně) a +2,6 / +4,0 / +3,7 (volně); čtvrtinu a polovinu bloků test nevidí.
- → okraje řádku jsou zvláštní, vnitřek ne; na konci řádku se znak přidává nebo zaměňuje; signál mřížky po řezu byl místo slova v řádku.

### 5. 10. 01:35 · Padají pravidelnosti rukopisu samy z šifry, která se srovnává podle posledního znaku? (`scripts/machines_selfsync.py`, `data/machines_selfsync_run.txt`, `docs/pozorovani/stroj_samosrovnani.md`; otázka RemoteFox, spočítal subagent)
- 110 běhů: 11 strojů × 10 textů, 20 000 slov, 36 měr, čtyři korpusy; asi 50 minut.
- měr v rozsahu (psaný / očištěný / opatrně / volně): N0 zásoba tvarů bez stavu 12 / 14 / 14 / 16; D1 kotouč celých slov 16 / 16 / 16 / 16; P1 začátek podle posledního znaku 15 / 14 / 18 / 21; P1x bez návratu do klidu 14 / 13 / 17 / 19; P2 se sléváním 16 / 14 / 17 / 22; L1 dvojice písmen 10 / 12 / 13 / 16; M2 nomenklátor 12 / 11 / 17 / 18; W2 heslo pro slovo 11 / 9 / 11 / 13; P3 na přeskáčku 17 / 15 / 20 / 23; P4 na přeskáčku a slévání 19 / 16 / 21 / 23; P1s zamíchaný vstup 17 / 17 / 20 / 22.
- šev (bity): N0 0,021, D1 0,012, P1 0,355, P1x 0,356, P2 0,349, P3 0,346, P4 0,336, W2 0,724; rukopis 0,245.
- přes konec řádku (mbit): N0 18,5, P1 31,3, P1x 337, P3 1,9, P4 5,1; rukopis 4,9.
- různých slov / jednou: N0 923 / 35 %, P1 1 471 / 41 %, P2 1 751 / 48 %, P4 1 934 / 52 %, W2 2 658 / 60 %; rukopis 1 807 / 65 %.
- návaznost slov: N0 1,12, P1 1,19, P3 0,039, P4 0,036, P1s 0,005; rukopis 0,005.
- čtení zpět: 100 % písmen (N0, D1, P1, L1, P3), 98,7 % P2, 99,1 % M2, 96,6 % P4, 89,4 % W2; poškozený znak 1,04 až 1,08 jednotky.
- O2 a O10: slovník 911 a 1 153, slova jednou 14 a 26 %, deset nejčastějších slov 5,7 % proti 23 %, vazba kusů 0,025 proti 0,33, obliba koncovek 2,8 mbit proti 169, šev 0,106.
- okraj řádku u stroje: začátek nebo vysoký znak u 53 % prvních slov proti 62 % vnitřních; rukopis 88 % proti 59 %.
- předpovědi v hlavičce skriptu, dvě nevyšly (kotouč celých slov šev nedá; první slovo řádku má začátek méně často).
- → šev a jeho přetržení na konci řádku padají z postupu samy, když stav mění začátek slova; pořadí řeči, slova psaná jednou a obliba archu ne.

### 5. 10. 01:50 · Nezávislá recenze tří nočních výsledků (`docs/pozorovani/recenze_2026-10-05_a.md`; recenzoval subagent, čísla „přepočet“ jsou z jeho malých výpočtů, ne z výpisů)
- popisky, sdílení mezi stránkami 377 proti 433 ± 16: vlastnost nuly (rozdává i opakování uvnitř stránky); nula, která nechá slova stránky různá, dá 377,0 ± 0,0. Uvnitř stránky se popisek opakuje 35× proti 17,6 ± 3,8 (+4,6), uvnitř oddílu 23,2 ± 3,6 (+3,3).
- popisky, záměna části slova −1,6 až −6,1: mezi nestejnými dvojicemi −0,8 až −2,0; zasazená kontrola jen pro koncovky v zodiaku.
- popisky, obliba stránky: popisky +0,106, slova `ok-`/`ot-` z textu +0,200 ± 0,028, libovolná slova +0,310; popisků na `ok-`/`ot-` je 38 %.
- zodiak, zasazený klíč při 70 %: pět opakování +7,4 až +14,1 (permutace +8,4 až +15,8), při 60 % +2,0 až +8,2; původní „+2,1“ bylo jedno nešťastné losování.
- konec řádku: označený konec má 30,8 % posledních slov a 8,6 % předposledních; „opravitelné“ poslední / předposlední / uvnitř: `m` 48 / 56 / 42 %, `ly` 80 / 72 / 59 %, `ry` 78 / 90 / 54 %; plané zásahy se společnou referencí 4,4 % místo 3,5 %; kontrola konce se znovu neučí a měří vratnost, ne nalezení.
- druhé slovo řádku: okraj proti zvyku ruky −6,2 / −7,3 / −5,6 bodu u rukou 1 / 2 / 3; závislost u ruky 2 přežije míchání uvnitř stránky (−3,8; bez slitých −5,1).
- vnitřek řádku na místech 4 až n−3: 30 čísel, největší +2,9.
- klíč po arších po řezu proti 200 náhodným půlkám z celých stránek: volný řez ruka 2 drží (0 z 200), ruka 3 2 % (asi +3,4 místo +7,9), stránky bez kreseb ruka 3 1 % (asi +3,8 místo +10,7 a +4,9 místo +8,5).
- obstálo: zarovnání v zodiaku a jeho nula; opačná kontrola; vnitřek řádku prázdný; sejmuté `y` stojí ve všech 198 případech za `l` (113) nebo `r` (85); přebytek slov psaných jednou; čtení mřížky −1,2 až +1,0; že se rozdělený text opravdu četl.
- → žádný ze tří hlavních závěrů nepadá; opraveny dvě věty (sdílení popisků, co měří pravidlo konce řádku) a čtyři zeslabeny.

### 5. 10. 02:13 · Nezávislá recenze systému měření a výsledků ze 4. 10. (`docs/pozorovani/recenze_2026-10-05_b.md`; recenzoval subagent)
- projde rukopis vlastními rozsahy: B a půlky 36 z 36 z definice; jazyk A proti rozsahu B 24 / 23 / 18 / 17 (psaný / očištěný / opatrně / volně), ruka 1 24 / 23 / 19 / 17; mimo vzorek B1 → B2 23 / 25 / 27 / 25, B2 → B1 26 / 28 / 21 / 21, ruka 2 ↔ ruka 3 26 až 29.
- po opravě a přidání čtvrtin B (`metrics.held_out`): B2 proti rozsahu z B1 23 / 25 / 26 / 25; B1 proti rozsahu z B2 26 / 28 / 21 / 21; A proti B 24 / 23 / 18 / 17; ruka 1 proti B 24 / 23 / 19 / 16.
- chyba: text stroje se neslučoval (`t`, `sh`, `ii`, `cth`), korpus ano; po sloučení na 13 textech sedmi strojů S1 17 → 14, 18 → 14, 17 → 12; S4 19 → 15; kontrola 11 → 9; Naibbe s opisem 19 → 19; „slov známých z B“ u S1 0,82 místo 0,48.
- `summary`: medián dostával NaN u osmi strojů (míra „jednou: začátek řádku“); „různých slov v 10 000“ nemělo pevnou délku (B2 má 9 504 slov).
- A20: rozptyl po stránkách uvnitř jedné ruky 2,0 až 3,1 (texty medián 3,5), ne 4,6; v textu ze zasazených překlepů spadne do třídy „dvě slova vzorce“ 68 % (rukopis 45 %).
- A25: `q`/`o` na začátku řádku 30 % proti 39 % uvnitř; `d`/`y`/`s` 45 % proti 12 %.
- C10: proud slabik s 3 až 10 % náhodně slitých sousedů: 48 až 64 % jednotek jednou, růst 1,41 až 1,60krát; opakované dvojice 1,7 až 2,1 proti 1,13.
- A21: u `t` a `p` pravidlo zasáhne uvnitř řádku v 53 a 77 %, na začátku v 72 a 84 %; u odstavce 53 % proti 40 %.
- A23: náhodný znak dá 0,03 až 0,08 bitu vazby na začátek slova, rukopis 0,447 (obstálo).
- opraveno v kódu: sloučení variant u strojů po vrstvách, medián bez NaN, slovník na prvních 9 000 slovech, čtvrtiny B v tabulkách; stroje se měří znovu.
- → počet měr v rozsahu se má číst proti stropu 21 až 28, ne 36; návod pro písaře je počtem k nerozeznání od druhé půlky rukopisu.

### 5. 10. 03:29 · Stroj se samosrovnáním, druhé kolo (`scripts/machines_selfsync.py`, `data/machines_selfsync_run2.txt`, `docs/pozorovani/stroj_samosrovnani.md`; spočítal subagent)
- první pokus o běh spadl, protože se pod ním změnil `scripts/metrics.py` (oprava po recenzi); puštěno znovu proti novým tabulkám. Výpis je ze dvou volání (P4 až P11, pak P12 až P14). Srovnávací řádky jiných strojů jsou ze starého běhu.
- měr z 36 (psaný / očištěný / opatrně / volně): P4 19 / 16 / 21 / 23; P5 19 / 15 / 21 / 23; P6 19 / 15 / 21 / 23; P7 10 / 9 / 16 / 16; P8 13 / 12 / 17 / 15; P9 10 / 10 / 15 / 15; P10 12 / 10 / 18 / 17; P11 13 / 10 / 15 / 17; P12 12 / 9 / 16 / 12; P13 14 / 12 / 16 / 18; P14 12 / 9 / 16 / 13.
- první / druhé slovo řádku / uvnitř se začátkem: rukopis 88 / 48 / 59 %; P4 54 / 62 / 63 %; P5 70 / 63 / 62 %; P6 100 / 63 / 62 %.
- jednou: začátek řádku proti vnitřku: rukopis 2,43; P4 1,23; P5 0,82; P6 1,22.
- obliba koncovek (mbit): rukopis 169 (76 až 224); P4 36; P7 176; P8 78; P10 30; P12 69. Arch → zadní kus: rukopis 0,123; P7 0,168; P8 0,062. Slovo ob jedno u P7 2,53 proti 2,47.
- z různých slov jednou: rukopis 65,8 %; P4 52,5 %; P7 56,9 %; P8 50,3 %; P10 54,5 %; P12 53,5 %.
- čtyři jádra: rukopis 54 %; P4 až P6 40 %; P7 až P11 25 až 26 %; P12 až P14 26 až 30 %. Různých slov v 9 000: rukopis 1 732; P4 1 833; P7 2 927.
- téma: vlastní opakovaná slova P4 0,097, P7 0,259; vázaná na úsek 1,25 a 1,38; rukopis 0,016 a 1,10.
- konec řádku u stroje: `m` na konci posledního slova 2,5 % (rukopis 18,6 % proti 0,6 % uvnitř); jednou 7,1 % proti 6,9 % (rukopis 20 % proti 8 %).
- čtení zpět 96,6 až 98,9 % písmen; poškozený znak 1,23 až 1,31 jednotky.
- předpovědi: šest nevyšlo (mj. zisk slov jednou u listu na arch 4,4 bodu místo 8 až 12; P6 nedá slova jednou na začátku řádku).
- → obliba archu z listu na arch padá sama a přesně, ale za cenu četností slov; slova psaná jednou a okraje řádku z postupu nepadají.

### 5. 10. 03:32 · Přidává se na konci řádku znak, nebo tam stojí jiná slova? (`scripts/line_end_shift.py`, `data/line_end_shift_run.txt`; FAKTA A30; test, který chyběl podle recenze)
- očištěný korpus, 2 513 řádků aspoň šesti slov bez prvních řádků odstavců, 23 504 slov; nula = slova zamíchaná uvnitř řádku, 100×.
- `m` za `r` nebo `l`, 88 rodin, na 1000 slov, poslední / předposlední / uvnitř: rodina 270,2 (+0,1) / 278,6 / 274,9; tvar na `-m` 114,2 (+38,3) / 15,1 / 5,6; tvary na `-r`, `-l` 156,0 (−11,0) / 263,4 / 269,3; podíl `-m` v rodině 0,423 / 0,054 / 0,020.
- `y` za `l` nebo `r`, 139 rodin: rodina 205,7 (−7,7) / 280,1 / 281,6; s `y` 55,3 (+25,1) / 9,2 / 5,8; bez 150,4 (−13,0) / 271,0 / 275,8.
- obě změny, 227 rodin: rodina 328,3 (+4,8) / 297,7 / 291,7; pozměněné 169,5 / 24,3 / 11,4; obyčejné 158,8 / 273,4 / 280,3.
- po rukách, rodina `m` poslední / uvnitř: ruka 1 232 / 320 (−4,4), ruka 2 252 / 249 (+0,6), ruka 3 229 / 222 (+0,5).
- → `m` na konci řádku je záměna (přibude, kolik ubude); slova na `-ly`, `-ry` stojí na konci řádku z větší části navíc.

### 5. 10. 05:37 · Stroje proti čtyřem tabulkám, druhý běh po opravě (`scripts/metrics.py`, `data/metrics/machines.jsonl`, `data/metrics/summary_run.txt`; první běh v `data/metrics/machines_unmerged*`)
- 822 běhů, 68 strojů a 5 kontrol; text stroje se po vrstvách slučuje ve volných variantách jako korpus; slovník na prvních 9 000 slovech; běh přerušen jednou dvouhodinovým limitem a navázán.
- kus rukopisu proti rozsahu z jiného kusu (psaný / očištěný / opatrně / volně): B2 proti B1 23 / 25 / 26 / 25; B1 proti B2 26 / 28 / 21 / 21; A proti B 24 / 23 / 18 / 17; ruka 1 proti B 24 / 23 / 19 / 16.
- návod pro písaře 25 / 25 / 29 / 30 (dřív stejně); Naibbe 19 / 18 / 16 / 17 (stejně); Naibbe s opisem 20 / 18 / 17 / 16 (stejně).
- S1 15 / 15 / 15 / 14 (dřív 18 / 18 / 17 / 15); S5a 17 / 19 / 14 / 15 (18 / 19 / 13 / 15); S7 16 / 15 / 12 / 13 (20 / 20 / 15 / 15); S4 14 / 16 / 13 / 13; S8 16 / 16 / 13 / 15.
- M7 A 10 / 9 / 8 / 6, M7 B 10 / 10 / 8 / 8; M6 A 12 / 10 / 10 / 15, M6 B 15 / 16 / 9 / 12, M6 C 14 / 15 / 11 / 13; O2 10 / 11 / 7 / 9, O10 10 / 10 / 8 / 11; G1 9 / 8 / 12 / 11.
- zamíchaná písmena 9 / 11 / 16 / 17 (dřív 11 / 12 / 18 / 17); S1 se zamíchaným vstupem 13 / 17 / 15 / 13.
- všech 68 strojů, nejméně / medián / nejvíc: 3 / 10 / 20, 3 / 10 / 19, 3 / 10 / 17, 3 / 11 / 17.
- padá nejčastěji (jak je psán, z 68): slova jednou 67, `qok` po `-y` 67, `ok` po `-n` 67, `ch` s předponou 67, jednou na začátku řádku 67, koncovka → další jádro 65, vazba přes mezeru 63.
- → typický stroj má polovinu měr proti kusu rukopisu; nejlepší šifry jsou o 3 až 9 měr níž; návod pro písaře se počtem od kusu rukopisu nepozná.

### 5. 10. 05:48 · Jaký strop má škála měr: stejnorodý vzorek proti jiné části rukopisu (`scripts/metrics.py tables`, `summary`; `data/metrics/summary_run.txt`)
- širší rozsahy z víc kusů (B, půlky, čtvrtiny; nejmenší až největší hodnota ± 5 %) nepomohly: půlka a její čtvrtiny proti druhé půlce 14 až 24 měr z 36.
- B po stránkách střídavě (83 stránek; sudé 11 354 slov, liché 11 730): liché proti rozsahu ze sudých / sudé proti rozsahu z lichých 35 / 35 (psaný), 34 / 32 (očištěný), 34 / 33 (opatrně), 30 / 34 (volně).
- liché stránky proti rozsahu B z tabulky (B, B1, B2): 36 / 36 / 36 / 36.
- pro srovnání: B2 proti rozsahu z B1 23 / 25 / 26 / 25; B1 proti B2 26 / 28 / 21 / 21; A proti B 24 / 23 / 18 / 17; ruka 1 proti B 24 / 23 / 19 / 16.
- do tabulek přibyly vzorky sudé, liché a čtvrtiny po stránkách; stroje se znovu neměřily (rozsahy pro ně se nezměnily).
- → strop 36 platí pro vzorek téhož textu; 21 až 28 je vzdálenost dvou částí rukopisu (jiná ruka a oddíl), ne šum škály.

### 5. 10. 11:42 · Galerie: stránka pro každý obrázek, zpětné odkazy a původ (`scripts/build_site.py`, `scripts/label_pages.py`; napsal subagent, ověřeno v hlavní relaci)

Není to měření, je to úprava stavby webu. Důvod: čtenář narazí na obrázek a neví, co to je a kde se vzal.

- každý z 2 262 obrázků má stránku `site/g/i/<cesta>.html`; odkazy z textu, cesty v backtickách, automatické odkazy z názvů listů, náhledy v galerii i vložené obrázky vedou na ni. Odkaz na soubor obrázku je jen na ní („původní soubor“): 0 jinde, 2 262 tam.
- stránka obrázku: „Co to je“ (popisky z dokumentů), „Čím vznikl“ (skript podle tabulky `IMAGE_ORIGINS`, zápis v `EXPERIMENTY.md`, přehledová stránka složky), vazba na sken, „Použit v“ a „Zmíněn v“.
- vazba na sken podle listu v názvu souboru: 1 632 obrázků, po doplnění šesti listů ze skládaček do `SCANS` (f102v2 ověřen očima proti `c_102v_part_2`; f90v1, f90v2, f94v, f95r1, f95r2 podle jména jediného skenu) 1 658. Bez skenu 5: f85r1 (2), f85r2, f86v3, f86v4; skládačka 85/86 má čtyři skeny a který panel je který, nebylo ověřeno.
- `data/scans/gothic` je jiný rukopis (Lipsko, UB Ms 758), nepřiřazuje se. `data/scans/hires` má stejná jména jako skeny a je označen „jiná kopie skenu“.
- pod každým vloženým obrázkem v dokumentu je řádek popisku (1 446 míst).
- původ není zapsán u: `images/znacky` 42, `images/sanskrt` 38, `images/paralely` 28, `images/opravy` 27, `images/cisla` 20 z 22, `images/ocima` 12, `images/glyphs` 11 ze 120, `images/` 4.
- stavba 17,3 s před, 18,0 s po (3 021 stránek místo 759); kontrola rozbitých odkazů dostala mezipaměť, ověřena třemi nastrčenými rozbitými odkazy (našla všechny tři).
- → hotovo; zbývá doplnit původ osmi složek a skeny skládačky 85/86.
- dodatek téhož dne: stránka skenu má pod obrázkem přepis svých listů (`data/ZL3b-n.txt`, řádky s označením). 227 listů přepisu, 220 má sken, 197 skenů z 215 má text; bez skenu f69v, f85r1, f85r2, f86v3 až f86v6.
- polohy textu na skenech uložené nejsou: `data/scans/lines.pkl` má 3 782 narovnaných řádků ze 76 listů bez souřadnic na skenu; polohy mají jen popisky (`data/labels/*.json`).

### 5. 10. 13:21 · Polohy řádků písma na skenech a vrstva s přepisem (`scripts/line_boxes.py`, `data/line_boxes/`, `data/line_boxes_run.txt`, `data/line_boxes_control_run.txt`; `scripts/build_site.py`; napsal subagent, ověřeno v hlavní relaci)

Není to měření rukopisu, je to pomůcka pro čtení skenů: po najetí na řádek nebo popisek se ukáže přepis.

- popisky: polohy z `data/labels/*.json` (48 listů, 878 popisků); číslo popisku je n-tý lokus druhu `L` s aspoň jedním čitelným slovem. Proti `docs/popisky/<list>.md` strojově ověřeno na f78r, f99v, f72r2, f89r1 a fRos, 0 neshod.
- řádky: detekce pásů inkoustu na skenu zmenšeném na 1500 px, míry ve výškách řádku; počet řádků z přepisu do detekce nevstupuje. Párování shora dolů s lokusy `P`.
- kontroly, jedno pravidlo pro všechny skeny: (1) počet pásů = počet lokusů `P` listu; (2) délky pásů sedí na počty znaků (žádný řádek mimo o víc než 0,3 nejdelšího, r ≥ 0,6); (3) mezi sousedními řádky odstavce není místo na další řádek.
- výtěžek z 220 listů: 68 prošlo (1 550 lokusů), 99 ne (88 počtem, 11 délkou), 53 nezkoušeno (26 víc listů na snímku, 19 bez odstavcového textu, 6 sloupce, 2 kruhový text). Ruka 1 35/98, ruka 2 14/35, ruka 3 13/26, ruka 5 5/7.
- zasazená chyba (řádek ubraný a jiný dvakrát, počet sedí): chyceno 1 234 z 1 360 (91 %); u jediného posunutého řádku 85 %.
- očima: subagent 9 prošlých listů (f76r, f108r, f105r, f78v, f3r, f35v, f33r, f66r, f80r), hlavní relace f79r a f20v. Párování sedí u všech; vady jen na koncích pásů (chybí první nebo poslední slovo, pás zasahuje do kresby). f78r neprošel délkou, ačkoli řádky sedí (planý poplach).
- neověřeno: chování vrstvy v prohlížeči (poloha rámečku, dotyk, úzká obrazovka); čteno jen z HTML.
- vedlejší: kde detekce našla míň řádků než přepis (f103r 53/54, f112v 46/47, f116r 49/50, f25r 6/7, f27r 12/13, f28v 8/9, f37v 22/23, f42r 22/23, f9v 11/12; f32r 17/19, f58v 37/39, f8r 19/21, f75r 50/53), nikdo ručně neprohlédl. Přebytky jsou chyby detekce (kresby, hvězdy), ne údaj o rukopisu.
- → hotovo pro 68 listů; zbytek v `TODO.md`.

### 5. 10. 13:39 · Šest čtenářů z roku 1450 nad lázněmi (`scripts/readers_1450.py`, `data/readers_1450_run.txt`, `data/readers_1450/`; `docs/pozorovani/lazne_ctenari_1450.md`; FAKTA I30; šest subagentů)

Námět RemoteFox: subagent bez informací, jen obrázky, a otázka „žiješ v roce 1450, co tohle pro tebe znamená?“. Zkouška formy na lázních.

- šest řemesel a krajů; 20 listů f75r až f84v zamíchaných, náhodná jména, zakryté číslo listu.
- počet postav: šest čtenářů se shodne na jednu postavu u 16 listů z 20 (liší se f75v, f84r, f82r, f78r); barva vody stejně u 18 z 20.
- pořadí: 11 / 14 / 16 / 16 / 16 / 17 sousedství z 19 jako ve vazbě, ale složeno z proužku protější strany na okraji snímku a z prosáklé barvy; všichni to sami napsali. → pořadí tenhle pokus neměří; příště oříznout snímky.
- čtení: lázně pro ženy, nebo podobenství těla (lékař, bába) či destilace (apatykář, alchymista); stejné námitky u všech (žádný muž, oheň, nářadí, bylina).
- předpověď „slovo podle barvy vody“ (čtyři čtenáři, stejné listy): `chckhy` 19,7 proti 6,5 na tisíc, `dy` 13,2 proti 4,3, `okar` 11,3 proti 2,9; náhodné rozdělení 7 ku 4 dá aspoň tři slova v 7,5 % z 2000; zelené listy na arších M.1 a M.4, modré M.2, M.2, M.3, M.1.
- předpověď „nápisy f75v jsou různé“: neplatí, 6 z 36 slov dvakrát. „Vrátí se na f84r“: `okedy`, `okoly`.
- → jako zdroj hypotéz slabé, jako zdroj spočitatelného popisu kreseb použitelné.

### 5. 10. 13:46 · Třetí nezávislá recenze: dávky z 3. 10. (`docs/pozorovani/recenze_2026-10-06.md`; subagent, jeden proces, malé přepočty ve scratchpadu)

- stojí: žádný stroj rukopis nevyrobí; S1 schová pořadí řeči mřížkou (bez ní návaznost 0,13 až 0,14).
- S1 a šev: 0,105 bitu (0,084 až 0,125 přes 50 textů), ruce 2 a 3 0,26 a 0,24; v jednotném měření 0,094 proti rozsahu B 0,221 až 0,277, mimo ve všech čtyřech korpusech. → věta „S1 splní šev“ byla špatně.
- kruh u S1 (dva texty, jeden tah): čtyři jádra 43 / 53 %, se zamíchaným pořadím políček 30 / 32 %, s náhodně otevřenými 20 / 21 %; šev 0,09, bez ohledu na předchozí slovo 0,001; různých slov 2 108, bez začátku 1 046 (rukopis 3 290 a 2 363). S1 nad zamíchanými slovy vstupu 13 / 17 / 15 / 13 měr, S1 sám 15 / 15 / 15 / 14.
- test periody: `period_run` skládá přes celý text jednou velikostí, zkouší jen N = 8, 12, 16…; archy S1 mají 300 slov. Skládáno od začátku archu: 10,5 až 33 při 16 arších na velikost (práh 12 projde 8 z 12 hodnot), zamíchané nejvýš 2,6; jedno ztracené slovo na arch 5,6 až 18,3; tři 2,2 až 10,9; 4 archy na velikost −3,6 až 13,2. Na rukopisu neběželo.
- míra „koncovka → další jádro“: nula míchá slova bloku přes všechna místa; s nulou držící první, vnitřní a poslední slovo A 0,030 → 0,054, B 0,082 → 0,112 (pět zamíchání).
- „splní čtyři míry na 50 textech“: medián; po textech 14 z 50, čtyři jádra 41,1 % proti hraně 40 %.
- neprověřeno: vnitřky strojů O, P, W (asi 4 100 řádků), `owed_tests.py` a T1 až T7, měření pořadí po arších.
- → opraveno 14 vět v `KARTA.md`, `SIFRA.md`, `HYPOTEZY.md`, `mechanismus.md`; do TODO: přepočítat míru s novou nulou, pustit test periody po arších na rukopisu.

### 5. 10. 14:00 · Konec řádku po kmenech: `m`, `ly`, `ry`, ruka 1, vrstva `ends` (`scripts/line_end_m.py`, `line_end_y.py`, `line_end_hand1.py`, `corpus.py`, `line_unit.py end`; výstupy `data/line_end_*_run.txt`, `data/line_unit_end_run.txt`; `docs/pozorovani/konec_radku_m.md`; FAKTA A28, A30 až A33; subagent)

- A30 nedrží, jak bylo psáno. Součet 270 / 275 reprodukován, ale po koncích (poslední / uvnitř, na tisíc): `-am` 135 / 5, `-ar` 52 / 68, `-al` 65 / 52, `-om` 25 / 2, `-or` 31 / 62, `-ol` 45 / 105.
- chí kvadrát vah přes 39 kmenů: rukopis 401; zamíchaný 48 ± 12; zasazená záměna 47 ± 11 (rukopis +32,8 odchylky); zasazená jiná slova 157 ± 33. Po rukou proti záměně +34,3 / +3,7 / +9,3, proti jiným slovům +14,1 / −0,7 / +2,0.
- bez prahu na běžné kmeny 382 / 327 (+6,3).
- `y`: rukopis 224, zasazené `y` 50 ± 10, jiná slova 83 ± 18; ruka 2 součty 282 / 279.
- uhodnout `r`/`l` (8 389 slov, bez jednoho): vždy častější 51,2 %, váženo kmeny posledních `m` „vždy r“ 55,7 %; rodina kmene 61,9 (váženo 58,4); kmen + stránka + znak před 63,8 (60,2). Jednostranné rodiny 10:1 rozhodnou 3,9 % slov na 93,1 %.
- vrstva `ends`: 3 915 posledních slov, 621 na `-m`, 381 označeno, 15 rozhodnuto; předposlední slovo 72 na `-m`, 55 označeno. 22 starých sloupců `tokens.tsv` beze změny; testů 14.
- slovník B s vrstvou: psaný 3 290 → 3 287, očištěný 3 058 → 3 055, opatrný 1 708 → 1 706, volný 1 317 → 1 316; podíl jednou se nemění.
- `-ly`, `-ry`: na tisíc okraj / konec odstavce / před kresbou / jinde 71 / 63 / 52 / 8; `-m` 172 / 89 / 27 / 8,5. Slovo před: +0,1 odchylky (zasazeno +11,2).
- ruka 1: `o`-kmeny konec / vnitřek 0,33 (83 % rodiny), `a`-kmeny 3,10; ruce 2 a 3 0,74 a 1,30, 0,43 a 1,50. Přepočet se složením jiné ruky: 0,82 a 0,58 (skutečnost 0,73).
- `line_unit.py end` po opravě: vše 17,7 / 4,7 % (dřív 15,7 / 3,5), záměna 10,8 / 2,5, A29 po pravidle 16,3 %.
- → záměna ani jiná slova z počtů nerozhodnuto; opraveny KARTA, VLASTNOSTI, FAKTA, EXPERIMENTY, TODO.

### 5. 10. 14:06 · Koncovky měnící strany obliby po řezu: obliba, nebo malý klíč? (`scripts/ending_swap.py`, `data/ending_swap_run.txt`; `docs/pozorovani/koncovky_strany_obliby.md`; FAKTA H17, A34; subagent)

- proč až po řezu: ruka 3, podíl koncovky stojící sama, psaný → opatrný: `al` 17 → 39 %, `am` 12 → 41 %, `ar` 16 → 37 %, `aiin` 16 → 34 %; shoda profilů `al`~`am` 0,962 (se sebou 0,972) → 0,993 (0,994).
- starý zisk, ruka 3 bez kreseb, opatrný: rukopis 0,062; zasazená obliba kusů (40 rozdání) 0,055 ± 0,018, nejvíc 0,104, `al` ↔ `am` „přesunuto“ ve 34 ze 40; zasazený klíč bez obliby 0,005 ± 0,008; stará nula (rozdané řádky) 0,005 ± 0,005 (+11,2), rozdané celé stránky 0,016 ± 0,022 (+2,1).
- společnost (místo v řádku, znak před, znak za), ruka 3 bez kreseb, opatrný, rukopis / zasazená obliba / odchylka / plný klíč: `al`/`am` −1,99 / −2,00 ± 0,06 / +0,2 / +72; `ar`/`am` −2,68 / −2,70 ± 0,06 / +0,4 / +94; `al`/`ar` −0,52 / −0,53 ± 0,02 / +0,7 / +67; `ol`/`or` −0,63 / −0,69 ± 0,04 / +1,3 / +33; `aiin`/`al` −0,46 / −0,49 ± 0,01 / +2,9 / +77; `aiin`/`ain` −0,09 / −0,10 ± 0,01 / +0,5 / +16.
- síla: ruka 3 od jedné stránky z dvanácti; ruka 2 od 10 až 20 % stránek; ruka 1 od 10 až 50 % podle dvojice.
- zbytky: 22 z 219 políček ≥ 3 odchylky nad zasazenou oblibou, 20 u ruky 2 (`ain`/`am` +6); `am` jinde než na konci řádku stojí na `dam` 9, `okam` 9, `chdam` 4, ne na `qokam` (2). Arch H2 ruky 3: `am` poslední 17 z 34.
- délka řádku: ruka 3 12,54 proti 12,44 slova na řádek; shoda podílu `am` s podílem posledních slov +0,39 / −0,31 / −0,53; ruka 3 bez posledních slov `al` ↔ `ar` zůstává (+5,3 / +7,1); ruka 2 bez posledních slov mizí, ale na `am` končí 6,0 % řádků v lázních (48 / 796) a 21,7 % jinde (86 / 396).
- → obliba slov; podezření z délky řádku vyvráceno; recenze neproběhla.

### 5. 10. 14:10 · Začíná písař za kresbou znovu jako na začátku řádku? (`scripts/drawing_restart.py`, `data/drawing_restart_run.txt`; FAKTA A35)

Otázka RemoteFox k fragmentovaným stránkám. Text odstavců, jak je psán; 3 957 řádků, 616 přerušených kresbou (`<->`).

- co do měření vstupuje: slov odstavců 35 075, popisky 1 199, kruhové 2 398, paprskové 354 (ty v měření nejsou). Po oddílech stránek / slov na stránku / přerušených řádků: recepty 25 / 465 / 0 %, text 6 / 379 / 0 %, lázně 19 / 323 / 8 %, farmacie 16 / 144 / 10 %, byliny 128 / 85 / 34 %.
- začíná na `d` `y` `s`: první v řádku 47,4 %, první za kresbou 50,3 % (744), uvnitř přerušených řádků 26,8 %, uvnitř všech 22,4 %, poslední před kresbou 37,2 %, poslední v řádku 28,1 %.
- po rukou, za kresbou / první v řádku / uvnitř týchž řádků: 51,9 / 46,5 / 28,9 (ruka 1, 520 slov); 45,3 / 45,2 / 22,4 (ruka 2, 161); 47,8 / 49,0 / 20,2 (ruka 3, 23).
- proti zamíchání uvnitř kusu řádku (200×): +6,5; +3,0; +5,5; +2,7.
- psané jednou: 22,2 / 18,7 / 10,5 %. Končí na `m`: před kresbou 2,9 %, konec řádku 15,6 %; na `ly`, `ry` 5,2 a 6,8 %.
- → začátek patří každému začátku psaní; do TODO: příznak přerušeného řádku v korpusu a vzorky souvislého textu.

### 5. 10. 14:48 · Co jsou slova psaná jednou? (`scripts/words_once.py`, `data/words_once_run.txt`, `data/words_once.tsv`; `docs/pozorovani/slova_jednou.md`, `images/jednou/`; FAKTA A36 až A44; dva subagenti, první zastaven omylem, druhý převzal skript)

- rychlý počet hlavní relace reprodukován (394 běžných slov, 91 % textu; 329 / 613 / 141 / 27 / 105), ale nerozlišuje: ze dvou nebo tří běžných slov jde složit 78 % slov jednou, 77 % slov vzorce, 90 % slov psaných 2 až 4krát, 94 % běžných slov; zamíchané znaky 25 %. Vrchol délky 6 znaků (20,4 %), ne 7; průměr 5,92 proti 3,48.
- řez do konce (slova mimo `slot_rings.PATTERN` na slova vzorce): text odstavců 627 / 619 / 626 / 628 slov jednou místo 3 590 / 3 262 / 2 002 / 1 215; 37 až 39 % různých. B 20 000: 1 038 / 989 / 970 / 1 021 různých, 424 / 409 / 400 / 427 jednou. Opatrnější mez: 1 027 / 897 / 764 / 524 (58 / 57 / 56 / 45 %); rozdíl dělá 711 slov typu `chekedar`, `polor`, `chypchey`. Po rukou na 10 000 do konce: 408 / 289 / 344, 45 / 46 / 43 %.
- zásoby: 574 kusů v pořadí rukopisu se slepováním 3 229 z 4 585 = 70 % (očištěný, rukopis 66 %), 847 z 1 521 = 56 % (volný, 53 %), 83 z 670 = 12 % (do konce); losovaná 22 až 23 %; přední × zadní díl 36 až 37 % (rukopis 38,1 %).
- A: dvojice kusů i s mezerou 57,8 % (obyčejný následník 58,6 %, náhodné slovo 41,9 %); šev uvnitř proti šev přes mezeru 0,29 / 0,38 / 0,57 (kontrola 0,08 / 0,09 / 0,16); 662 slov ze tří kusů proti 1 103 při nezávislém vynechání.
- B: rozptyl délky ku délce 0,36; texty 0,52; dělené po 4,7 znaku 0,17. Za dlouhým slovem 4,63 proti 4,50 (zasazeno 4,05). Návrat 1,31 proti 1,38 (zasazeno 1,57). Místo: začátek odstavce 10,0 %, popisky 9,3 %, uvnitř 1,1 %.
- C: záměny tvarů nejvýš 325 z 619 při 40 % chybných slov; 2 až 5 % chyb přidá 65 až 200 slov.
- D: znak navíc asi 30 slov ze 618; `-s` 12,5 % a `-d` 8,3 % slov jednou vzorce (všechna slova 2,8 a 2,5 %), s jiným koncem známé v 83 a 75 %.
- krátké kusy: 133 slitých slov ze tří a víc kusů do dvou znaků, poslední v řádku 39,8 %.
- skeny naslepo 30 + 30: slova jednou 23 / 6 / 1 (bez mezery / úzká / zřetelná), dvojice 1 / 4 / 24 a 1 neurčeno.
- → podíl slov jednou dělá hlavně psaní mezer; důvod proti konečné zásobě neplatí, dokud stroje neprojdou stejným slepováním a řezem. Horní mez (jeden vzorec). Recenze neproběhla.

### 5. 10. 15:21 · Čtvrtá nezávislá recenze: čtyři rozbory z 5. 10. (`docs/pozorovani/recenze_2026-10-06_b.md`; subagent, jeden proces, čtyři malé běhy ve scratchpadu)

- řez do konce nerozliší rukopis od zamíchaných znaků (prvních 20 000 slov očištěného B, týž `PatternCut.text_to_the_end`): rukopis 990 různých / 406 jednou / 41,0 %; znaky zamíchané uvnitř slov 41,3 a 38,0 %; znaky rozdané přes text 43,1 a 45,3 %; řetěz znaků řádu 1 41,7 a 42,2 %, řádu 2 39,5 a 40,6 %. Slova vzorce sama bez řezu 42,8 % (B). Ze 619 slov jednou po řezu bylo 456 už psanými slovy vzorce. 83 % slov jednou (2 696 z 3 262) je mimo vzorec. Očištěný i volný korpus dají po řezu týchž 43 806 kusů.
- obdobný řez na 14 textech jazyků (hrubý vzorec jedné slabiky): podíl jednou z 52 až 64 % na 37 až 49 %.
- zásoba 574 kusů: 70,1 % v pořadí rukopisu, 74 % losovaná, 79,5 % s jednou plochou mírou slepování, 71 až 76 % se zásobou 583 kusů z opatrného čtení; rukopis 65,9 %. `che` slité v 97 % z 995 výskytů, `ch` 96 %, `l` 89 %. Zásoba 716 celých psaných slov: 0 %.
- `drawing_restart.py`: míra `word[0] in "dys"` brala `sh` jako `s`; začátky odstavců jen podle `@` (264 řádků ze 740). Opraveno v hlavní relaci a přeměřeno: první v řádku 47,9 %, za kresbou 41,7 % (750), uvnitř týchž řádků 15,9 %, uvnitř všech 12,1 %; ruce 42,1 / 42,9 / 17,4, 46,0 / 37,1 / 12,4, 56,7 / 39,1 / 8,5; proti zamíchání +5,5 (+1,4, +5,6, +2,2). Recenze: znak navíc podle pravidla 18,4 % / 10,4 % / 1,0 % (začátek řádku / za kresbou / druhé slovo); 718 ze 751 slov za kresbou má přerušený sousední řádek.
- `ending_swap.py`, síla: klíč `al`/`am` u ruky 3 na 1 / 2 / 4 / 12 stránkách z 12: jak měřil skript +8,6 / +16,3 / +27,0 / +69,0; proti nule rozdané z textu s klíčem +0,3 / +0,9 / +6,2 / +31,8. Ruka 2: 7 z 22 stránek +2,4, 11 z 22 +8,4.
- konec řádku: zasazená záměna = zamíchání z konstrukce; rodiny bez `m` 7,3 až 8,9 na kmen proti 10,3 u `r`/`l`/`m`.
- neprověřeno: `line_end_y.py`, `line_end_hand1.py`, oddíly A, B, D ve `words_once.py`, test po arších v `ending_swap.py`, co `<->` značí na skenech.
- → opraveno FAKTA A30, A35, A36, A37, A42, A44, H17, zápisy v EXPERIMENTY, ZMENY, TODO; přehledové dokumenty opravuje subagent; krajní korpusy dostaly podmínku kontroly se zamíchanými znaky.

### 5. 10. 17:24 · Gramatika po rozdělení slitých slov (`scripts/cut_texts.py`, `cut_grammar_tests.py`, `cut_classes.py`, `cut_endings.py`, `cut_parallels.py`; `data/cut_*_run.txt`; `docs/gramatika/po_rezu.md`; FAKTA P44 až P49; subagent, jeden proces)

- reprodukce: psaný text přes nový obal shodný se starými výpisy `grammar_tests.py` a `grammar_tests2.py` (5 352 lokusů, 0 rozdílů); `class_search` 0,046.
- třída P v B 11,4 → 26,5 → 25,2 %; mimo pět tříd 17,6 → 5,3 → 5,0 %.
- pořadí tříd nad šev, tisíciny bitu: B 58 → 93 → 112, A 39 → 52 → 55; osm jazyků psané 334–759, slité 179–759, slité a rozříznuté (85 % správně, 1,8 % vedle) 380–703; pořadí celých psaných slov 58 → 49 → 50 (jazyky 277–648); dvojice přes psanou mezeru 40 → 46 → 43. T4b +54 → +116 → +129, po zpřeházení psaných slov s ponechaným řezem 89 a 102.
- kusy: o třídě dalšího slova nad šev +0,093 (před řezem +0,085); jazyky +0,16 až +0,53, poškozené +0,17 až +0,47, jen rozříznuté +0,17 až +0,40; třída D −0,024. Shoda tříd podle okolí s třídami tvaru 0,54 → 0,73, text jen se švem 0,50 → 0,67.
- koncovka B vlevo 1,07 (zamíchané 1,00); začátek vpravo 1,01 / 1,02 / 1,00 (jazyky 1,24–1,94); A vlevo 1,13 → 1,20 → 1,22.
- test mince: 268 dvojic, 3 605 míst; rozptyl 2,05 (volně 2,35; A 0,90 a 1,98), s podílem podle prvního znaku 1,08; jednou cestou 25 % (mince 20 %); jazyky slité mincí 0,81–2,90, zvykem 1,71–5,62, jen rozříznuté 5,63–32,5 a 75–97 % jednou cestou.
- paralely ≥ 24: 73/23, 52/27, 60/19; `XY` ↔ `X Y` 1 z 332 (náhodně 0,5 ± 0,7), síla nulová (0 ze 131 zasazených).
- nálezy: `grammar_tests.py` `spread` nevypíše třídu bez jádra; FAKTA P12 „asi 35 tisícin“ proti 54 ze skriptu; `class_seam.py` na rozděleném textu řez vrací.
- → verdikt drží; slévání pořadí neschová.

### 5. 10. 18:39 · Položky „značky a slovo“ na f57v (`scripts/f57v_items.py`, `data/f57v_items_run.txt`; `docs/pozorovani/f57v_polozky_cteni.md`; FAKTA I31; subagent, jeden proces, běh 10 s)

- 20 položek podle skenu, 15 podle přepisu; kontroly: značky rozdané znovu mezi položky, slova nahrazená náhodnými stejné délky; 32 pravidel, přes sto porovnání.
- padlo: začíná / končí / obsahuje značku 2 z 20 (kontrola stejně; „obsahuje aspoň jednu“ 5 proti 6,4–8,4); značky + slovo = známé slovo 2 z 20 (1,55–1,83); souřadnice 0 z 18 dvojic (2,16); stejná skupina → podobné slovo 0,33 proti 0,20 (15 %, 3 dvojice); slovo za značkami jako kopie slova před 0,233 proti 0,192 (28 %).
- délka slova za značkami 4,85 proti 3,73 (0,10 %); s dělením podle přepisu 5,20 proti 4,35 (0,32 %); v běžném textu 3,80 proti 4,43, v jiných kruzích 4,23 proti 4,66.
- skupina končí znakem slova před ní: f57v 3 ze 14 (kontrola 0,86–1,09; 4,1 a 6,9 %), sken 3 z 19 (18 a 16 %); f66r 4 z 15 (3,3 %); dohromady 7 z 29 (0,32 %), sken 7 z 34 (1,8 %); běžný volný znak 5,2 % proti 13,1 %.
- běžný volný znak + slovo = známé slovo 58,3 % (rozdané 44,8 %; 772 znaků); f57v 3 z 20, f66r 1–2 z 15.
- skupina značek je sama malé slovo 9 z 11 (kontrola 5,89; 1,8 %). 1. a 3. prstenec na stejném úhlu: slova 0,338 proti 0,265 (7 %), značky 3 proti 0,67 (6,6 %).
- značky u slov: 75 % z řady, z nich 83 % z míst 1–7; `@169`–`@171` u slov nikdy. 4. prstenec: krok 4× z 22 (3,67); podposloupnost se 3. prstencem 7 z 11 (5,45).
- týž den z hlavní relace do `remotefox_analyza_kola_pokusy.md` (pozorování, neměřeno): střed f57v, průchody řady f f p p, cyklus sloupce f49v přes hranice odstavců (řádky 1–13, 14–17, 18–26).
- → souřadnice ne; „značky = stav po slově před“ jako slabá stopa předáno do stavby kol.

### 5. 10. 19:12 · Krajní podoby textu, jazyky stejnou cestou, srovnání dvou zdrojů (`scripts/corpus.py`, `metrics.py`, `extreme_corpora.py`, `found_spaces.py`, `recheck_exclusions.py`, `system_diagram.py`; `data/extreme/`, `data/found_spaces/`, `data/metrics/`; `docs/pozorovani/krajni_korpusy.md`, `SYSTEM.md`, `docs/system/`; FAKTA A45 až A48, C12 až C15; subagent, asi 4 hodiny)

- korpus: nové sloupce `broken`, `part`, `part_place`, `part_length`, `pieces`, `standing`, `pieces_stem`, `standing_stem`; starých 26 sloupců bajt po bajtu stejných. `<->` 746, `<~>` 6; 616 z 4 130 řádků odstavců přerušených. Za kresbou 41,6 %, začátek řádku 48,3 %, uvnitř 15,6 %. Slitá dvojice vrácena správně: `pieces` 93,7 %, `standing` 74,0 %. Testů 21.
- kontrola podob (čtyři texty beze slov, dvě semínka): podíl slov jednou v `pieces` 44,8 % rukopis, 43,6 / 45,5 / 44,8 / 42,5 % kontroly. Měr oddělujících B od všech kontrol 11 / 11 / 14 / 16 / 14 / 10. Řetěz řádu 2: 19 až 23 z 36.
- reference po podobách (psaný / očištěný / opatrný / volný / samostatná / do konce): liché proti tabulce B 36 / 36 / 36 / 36 / 34 / 35; půlky B 23, 26 / 25, 28 / 26, 21 / 25, 21 / 21, 23 / 26, 22; A proti B 24 / 23 / 18 / 17 / 20 / 19.
- nalezené mezery (model slov po Goldwaterové, α 20): jazyky 0,48 / 0,83; B 0,68 / 0,85; A 0,61 / 0,86; sekaný jazyk 0,30 / 0,55; řetěz řádu 2 0,64 / 0,98. Předpověď před během (přesnost 0,8–0,95) byla špatně.
- stroje, 822 běhů proti `standing`, 89 min: návod 24, Naibbe 18, S5a 20, S1 16, P4 18, M7 A 8, typický 11. Slova jednou: B 65,8 / 65,3 / 61,3 / 54,0 / 53,6; v rozsahu 1 / 2 / 1 / 0 / 4 ze 73. Slepené zvykem rukopisu: všech 73 nad rukopisem (zamíchaná písmena 3,0 → 76,6; M7 A 10,6 → 69,5; S1 38,7 → 68,0).
- ověření uložených běhů: první text každého ze 73 strojů vyšel přesně; `similar` shodně v 814 z 822.
- jazyky, 83 textů: 7 / 4 / 2 měr; návaznost 0,302 / 0,206 / 0,288; různá slova v 9 000 2 303 / 3 304 / 2 336; jednou 63,0 / 71,6 / 67,1 %; délka 4,54 / 5,34 / 4,59; šev 0,077 / 0,067 / 0,079 (B 0,245). V rozsahu B: šev 6 z 83, rozpětí délky 6, návaznost 0. Nejnižší návaznost 0,012.
- srovnání oběma směry: A–B 24 / 25; latina 25 / 23; italština 18 / 20; příbuzné 13 / 14 a 21 / 20; nepříbuzné 11 / 10 a 12 / 8; návod 26 / 20.
- rozvržení: A s kresbou proti A bez kresby víc než A bez kresby proti souvislému B jen v 5 mírách z 38.
- vyloučení na `standing`: pořadí 275 / pod 30 tisícin bitu; výplň 9,6 %; klíče z nad +400, rukopis 0 až 2 koncovky. Hesla nepřepočítána.
- neuděláno: jazyky jen jeden text na skupinu (asi 590 neměřeno), jazyky na společné půdě (nalezené mezery neprošly), hesla.
- → opravit v přehledech: šev „nemá žádný jazyk“, „nejméně 0,020“, „bohatý slovník jako jazyk“ opřené o podíl slov jednou; domněnka o rozsekaném textu u A a B neplatí.

### 5. 10. 19:15 · Kolo podle f57v a rodina výkladů, zkušební běh (`scripts/f57v_wheel.py`, `scripts/f57v_wheels.py`; `data/f57v_wheels_run.txt`, `data/f57v_wheels.tsv`; `images/znacky/f57v_kolo.svg`; `docs/pozorovani/f57v_kola.md`; FAKTA I32; subagent, jeden proces)

- kolo: prstence 54 / 68 / 31 / 35 položek; čtvrtiny 97,7° / 88,9° / 84,7° / 88,7°; místo 9 `f f p p`, místo 16 `I c c c`; tolerance čtení 0,95° / 1,48° / 1,55°. Pravidlo skupin najde 19 z 20 změřených položek.
- rodina: 66 306 240 výkladů (jednotka, 22 způsobů výběru, ukazatel, krok, pohyb, klid, 24 pořadí čtvrtin, 7 programů čtvrtiny, 5 přepínačů půlky, 10 rozvrhů f49v); vzorkovaná, ne vyčíslená.
- místo na listu: různých věcí pod 17 značkami čtvrtiny: 10–13 / 7–9 / 6–11; tři části dohromady 11–16; řada sama 16.
- čtení zpět, 240 výkladů (≥ 0,3 / ≥ 0,5 / ≥ 0,8 / ≥ 0,95): list 32 / 5 / 1 / 0; přeházená 22–28 / 3–6 / 1 / 0; nahrazená 25–34 / 5–11 / 1–2 / 0; běžná řada 31–33 / 5 / 1 / 1. Medián 0,05.
- síto, vzdálenost od B: výklady s čtením ≥ 0,3: list 3,64 / 4,14 / 4,98 (nejlepší / pět / medián), kontroly 2,29–4,44; bez podmínky čtení list 2,64, kontroly 2,44–4,02.
- pořadí 0321 mezi 24: 1, 13, 22, 5, 23, 12, 7, 6.
- položky: souřadnice 496 výkladů najde aspoň slovo, nejvýš 3 z 20 (kontroly 125–673); zásahy částí 2,35 (1 kontrola z 12 víc); stav po slově 2,02 z 20 (0,57–2,44).
- f49v: 113 z 1 970 pod 5 % (98,5); „další čtvrtina“ 23 a 23 (10–12); zasazený vliv na polovinu slov 60 z 60.
- plné hledání: 136 ms na běh, 26 běhů na výklad, asi hodina na tisíc; nepuštěno.
- → přímé čtení prstenců proti sobě na list nemá dost různého obsahu.

### 5. 10. 21:23 · Střed f57v očima pěti čtenářů naslepo (`scripts/readers_f57v.py`, `data/readers_f57v_run.txt`, `data/readers_f57v/`; FAKTA I33; pět subagentů)

- výřez středu do poloměru 500 bodů, okolí zakryté; otočení 0 / 90 / 180 / 270 / 90 stupňů; jen popis.
- pohledy po poloze na stránce: nahoře zezadu 4, nejde 1; vpravo zepředu 2, profil po směru 2, nejde 1; dole zezadu 4, profil po směru 1 (čtenář s neotočeným obrázkem); vlevo zepředu 5.
- ruce (jisté nebo dost jisté / nejisté): dole → vpravo 3 / 2, vpravo → dole 2 / 2, nahoře → vlevo 3 / 1, vlevo → dole 0 / 3, dole → vlevo 0 / 2.
- všichni: růžice s 8 laloky, kroužek s tečkou, 4 postavy hlavami ke středu, 8 nápisů (4 paprsky; jeden čtenář 5).
- → čtení hlavní relace (zezadu, profil, zepředu, profil; ukazování dokola) se nepotvrdilo; pořadí čtvrtin 0321 v rodině kol nemá oporu.

### 5. 10. 21:25 · Stroje podle měr, které rukopis odliší od textu beze slov (`scripts/machines_rerank.py`, `data/machines_rerank_run.txt`)

- rozlišující míry (žádná z osmi kontrol v rozsahu B): psaný 9, očištěný 10, opatrný 12, volný 14, samostatná slova 12. V psaném: vazba přes hranici slova, vazba uvnitř řádku, `qok` po `-y`, `ok` po `-n`, obliba koncovek, zisk jádra, koncovka → další jádro, jednou: začátek řádku / vnitřek, šev.
- rukopis cestou stroje 9/9, 10/10, 12/12, 14/14, 9/12; kontroly 0 všude (z konstrukce); řetěz řádu 2 má všech měr 18,5 až 22.
- návod 4/9, 6/10, 11/12, 13/14, 7/12 (69 %); M6 C 29 %; klíč 1/2 29 %; zamíchaná písmena 28 % (1, 2, 6, 6, 2); M1 26 %; Naibbe opsaná 19 %, Naibbe 12 %; S5a 14 %; M7 A 11 %; G1 10 %; S1 8 %; O2, O10, M7 B, W8 4 %; M8 1 %.
- jazyky psané (83): 0/9, nejvýš 3.
- → pořadí strojů podle „N z 36“ neplatí; do TODO: šifru se samosrovnáním přidat do téže tabulky, kontroly na víc semínkách.

### 12. 10. 02:46 · Úklid: zápisy o kole přestěhovány do `remotefox_analyza_kola_pokusy.md`

- 14 zápisů z `EXPERIMENTY.md` (oddíly 5, 11, 14, 15) do `remotefox_analyza_kola_pokusy.md`, oddíl Pokusy; v experimentech seznam s odkazy a výsledkem jednou větou. Kotvy stejné, odkazy přepsány v `KARTA.md`, `ZMENY.md`, `docs/pozorovani/rada_znacek.md`, `docs/gramatika/lazne_ruka2.md`; 0 odkazů na chybějící nadpis (ověřeno zvlášť, build kotvy uvnitř stránek nekontroluje).
- `EXPERIMENTY.md` 39 395 slov, `remotefox_analyza_kola_pokusy.md` 7 728.

### 12. 10. 02:46 · Úklid: `remotefox_analyza_kola_pokusy.md` přepsán podle témat (subagent)

- nový nadpis „Kolo na f57v a sloupce značek“; oddíly Krátce, Co na listech je, Co je změřeno, Co se nepotvrdilo a co jsme stáhly, Co dál, Pokusy (tři skupiny, zápisy na úrovni `####`), Deník (15 krátkých řádků), Podklady. 7 827 → 10 423 slov; deník 1 697 → asi 590.
- vypuštěno: čísla po rukou u začátku za kresbou a podíl znaku navíc 18,4 / 10,4 / 1,0 % (stojí ve FAKTA A35 a v `EXPERIMENTY.md`), zodpovězené kroky.
- rozpory ve starém spisu a co zvoleno: číslice na f49v „jinou rukou“ proti „otevřené“ → otevřené; síla testu kola po řádku → podle třetí recenze; „vpichy“ na f57v čteno jako dvě různé věci (neověřeno na skenu); znak navíc 24,1 % (A21) proti 18,4 % (A35) zůstává nevysvětlený rozdíl dvou měření stejným pravidlem.
- 0 odkazů na chybějící nadpis (ověřeno zvlášť v hlavní relaci).

### 5. 10. 22:04 · Pátá nezávislá recenze: přepočet a gramatika po řezu (`docs/pozorovani/recenze_2026-10-05_e.md`; subagent, šest krátkých běhů)

- slévání, šest textů (latina, italština, raná nová horní němčina, stará čeština, střední angličtina, kastilština), návaznost slov v bitech, přirozený / pravidlo systému / pomocná slova vždy slitá (16–18 % mezer) / totéž 30 % / dvojice s největší návazností (22 %): latina 0,437 / 0,318 / 0,370 / 0,285 / 0,098; italština 0,170 / 0,098 / 0,148 / 0,083 / 0,021; němčina 0,107 / 0,081 / 0,106 / 0,070 / 0,018; čeština 0,228 / 0,161 / 0,226 / 0,186 / 0,056; angličtina 0,238 / 0,164 / 0,224 / 0,169 / 0,095; kastilština 0,302 / 0,230 / 0,274 / 0,207 / 0,068. Horní mez B 0,007. Zamíchaná slova slitá stejně 0,000. Hebrejština, arabština, syrština (klitika slitá pravopisem) 0,274 / 0,163 / 0,575.
- „71 %“ dělá los: pevné slévání nechá 85–100 % návaznosti, los 57–76 %. Řez u vždy slitých slov vrátí 0,1–1,1 % hranic.
- P48 na zamíchaném rukopisu (tři semínka): rozptyl 2,24–2,63, jednou cestou 28–31 %, s podílem podle dalšího znaku 1,26–1,32; skutečný B 2,05 / 25 % / 1,08. Z asi 1 370 míst „zvlášť“ jich po zamíchání zůstane asi 1 090.
- P46 přes všechna slova: B 75 (opatrně), 92 (volně); jazyky slité a rozříznuté 93–333; obdobným pravidlem hebrejština 41, arabština 72.
- návaznost po řezu u znaků zamíchaných ve slovech: opatrný 0,022–0,027 (B 0,031, rozsah 0,006–0,044), volný 0,083–0,091 (B 0,045); samostatná slova B 0,022 proti nejvýš 0,008.
- C14: amharština a ge'ez po rozepsání slabik 0,255 a 0,258 → 0,022 a 0,045; maltština, sardština, tagalog, velština: poměr poslední znak / celé slovo 0,43–0,62 (rukopis 1,38).
- C15 na 19 dalších dvojicích: týž jazyk 14–31, příbuzné 13–25, vzdálené 8–20; hebrejština–arabština 23 a 25; ruka 1 proti ruce 2 18 a 21.
- A48 na bylinných stránkách (po 3 406 slovech): šev 0,147 / 0,217; délka 3,76 / 4,21; `qok` po `-y` 29 / 35 %; koncovka → další jádro 0,028 / 0,013.
- řetěz řádu 2: 84 % slov jsou skutečná slova B; měr v rozsahu 17–23 přes šest semínek. Rozlišující míry 12 / 13 / 15 / 17 / 14 mediánem, 9 / 10 / 12 / 14 / 12 přísně.
- ověřeno: 10 náhodných uložených běhů, 1 900 čísel shodně; 8 z 822 je zaokrouhlení tabulky na čtyři místa.
- neprověřeno: `found_spaces.py`, vyloučení, I31, vnitřky `cut_*`.

### 5. 10. 22:07 · Šest jazyků se švem jako rukopis (`scripts/seam_languages.py`, `data/seam_languages_run.txt`, `data/seam_languages/`; `docs/pozorovani/sev_v_jazycich.md`; FAKTA C16 až C18, D6, D18; subagent)

- měřené texty a šev: amharic_bible_nt 0,255; geez_bible_psalms 0,258; maltese_leipzig_news_2020 0,229; sardinian_carta_de_logu_1392 0,245; tagalog_bible_nt_1905 0,232; welsh_mabinogion_red_book 0,267. Druhá díla: ge'ez 0,315 a 0,332, velština 0,192 a 0,274, maltština 0,209. Zamíchaná slova nejvýš 0,006.
- hloubka (druhý znak / první): B 11 %, velština 102–144, maltština 52–71, sardština 78, tagalog 69, amharština 92, ge'ez 57–72. Bez 50 nejčastějších slov: B 69 %, velština 33–45, sardština 41, tagalog 49, amharština 67, ge'ez 65–96, maltština 101.
- velština: spouštěče mutace a člen 68 % hranic, 87 % švu; maltština: spojovník 16 % hranic, šev 1,349 proti 0,108, 60 % švu; tagalog bez `na`, `ng`, `nang` 0,233 (beze změny), `-g m-` 23 %.
- přepis etiopského písma (38 souhlásek, 7 řádů; šestý řád dvojím čtením): amharština 0,255 → 0,054 / 0,022, rozpětí 1,51 → 2,52 / 3,03, délka 3,90 → 6,21 / 7,81; ge'ez 0,258 → 0,058 / 0,045.
- obrácený pokus, 70 textů se slabikou jako znakem: šev 0,074 → 0,567; nad rozsahem B 66, v něm 2; rozpětí pod rozsahem 65; slabiky zamíchané ve slovech nechají 66 %.
- měr z 36: tagalog 12 / 8, sardština 11 / 9, maltština 10 / 6, velština 10 / 7, amharština 8 / 11, ge'ez 5 / 7. Návaznost slov 0,139–0,445.
- směr obecným testem u rukopisu nerozhodnut (+6,3 / +2,8 %).
- → šev rukopisu je mělký a rozprostřený; v jazycích hluboký a nesený pár slovy nebo písmem.

### 5. 10. 23:31 · Jsou popisky běžná slova se znakem navíc vpředu? (`scripts/label_first_glyph.py`, `data/label_first_glyph_run.txt`; FAKTA I34)

- pravidlo A21 (zbytek uvnitř řádků ≥ 5× a ≥ 10× celé slovo), jeden znak / dva znaky: popisky 7,9 / 19,1 % (1 038); popisky vzácné v textu 9,7 / 23,0 (473); první slovo řádku 33,1 / 10,6; druhé 7,0 / 10,7; uvnitř 7,3 / 10,9; uvnitř stejné délky 6,7 / 10,8; uvnitř psaná jednou 15,5 / 24,4.
- sejmuté znaky u popisků: o 22, d 19, ch 7, r 6, l 6, s 5. Stejný zbytek pod různým znakem na stránce 0 z 82.
- → ne.

## 6. 10. 2026

### 6. 10. 00:32 · Test periody skládaný od začátku archu (`scripts/sheet_period.py`; `data/sheet_period_power_run.txt`, `sheet_period_run.txt`, `sheet_period_look_run.txt`, `data/sheet_period/`; `docs/pozorovani/perioda_po_arsich.md`; FAKTA E24, E25; subagent, dva procesy, asi tři hodiny)

- míra z `grille_test.py`, N 4..40, posuny 1..24; statistiky: společné N pro ruku, po arších, sdílená velikost; nula drží místo v řádku.
- síla, rozložení rukou (27 archů, medián 344 slov / 11, 1 048 / 8, 1 576), 6 textů, 20 zamíchání, „nalezeno“ ze 6: slova jazyka přesně 1 / 4 / 6 (trefa velikosti 13 / 27 / 31 %; ruka 3 z +6,8, 4,4..21,0); ztráta 1 / 2 / 3 slov: 1, 2, 1 / 2, 3, 3 / 5, 6, 3; bez mřížky 1 / 2 / 3; S1 přesně 2 / 2 / 3 (trefa 4 / 5 / 8 %); S1 bez mřížky 2 / 4 / 3; S1 slepeno psaný / opatrný / volný 0, 0, 0 / 2, 2, 1 / 1, 2, 1; zamíchaná slova 0 ze 4.
- rukopis, 36 testů (arch, dopředu): společné N +0,1 (−1,8..+4,1), po arších +0,5 (−1,5..+3,4), sdílená 0,0 (−1,5..+3,6); p ≤ 0,05: 2 / 3 / 1; jen 9/16/25/36 max +2,8 / +1,2 / +1,7.
- jiné jednotky (max společné N / po arších): arch pozpátku 2,9 / 3,8; strana archu 4,6 / 4,1; stránka 3,7 / 2,9; odstavec 9,0 / 5,2 (po opravě nuly 2,3 a 0,7); blok od začátku řádku 2,7 / 2,8, od konce 4,6 / 3,9. Proti volnější nule bloky od konce řádku 17 z 36 pod 5 %.
- úhrnem proti nule místa pod 5 %: společné N 66 z 1 152, po arších 34 ze 432, sdílená 18 ze 432.
- číslo třetí recenze (10,5 až 33 při 16 arších na velikost) nezopakováno přesně: 2,1 až 17,0.
- → nerozhodnuto; slabě vyloučena jen mřížka nad slovy 1:1 s přesným počtem u ruky 3.

### 6. 10. 00:32 · Popisky jako slova se znakem navíc: oprava zkoušky (5. 10. před půlnocí)

- „0 z 82 na jedné stránce“ nemělo sílu: žádný zbytek se na své stránce neopakuje. Přes celý rukopis 9 z 65 zbytků pod víc prvními znaky, bez srovnání.

### 6. 10. 01:02 · Jeden průchod přehledových dokumentů (subagent; 6. 10. po půlnoci)

- zapracováno: pátá recenze, C16 až C18, E24 a E25, I34, přeřazení strojů; 396 odkazů s kotvou v upravených souborech ověřeno, 0 chybných.
- `KARTA.md` 2 997 → 2 970 slov; nový úvodní odstavec pod „Pět vět“.
- FAKTA: D6 z ✔ na ⚠ (obecný test směr švu nerozhodne), poznámka u A47.
- zůstává: nadpis „Čtyři podoby téhož textu“ v `RUKOPIS.md` (podob je pět; přejmenování by změnilo kotvu), tělo rozboru v `krajni_korpusy.md` a jeden bod v `po_rezu.md` v původním znění pod výstrahou.

### 6. 10. 05:10 · Zadání z noci na 6. 10.: brát text jako šifru; čtení všech analýz a hledání děr ve vyloučeních (hlavní relace, od 2:00)

RemoteFox: předchozí práce si podle něj moc snadno vyvodila, že to šifra být nemůže, protože slova na sebe nenavazují; chybějící návaznost má naopak číst jako vlastnost šifry, která ji schovává z konstrukce. Zadání: přečíst všechno, co je změřeno (tabulkám věřit, ale hlídat, na které podobě korpusu číslo vzniklo), a zkusit postavit mechanismus, který sedí na vlastnosti a jde dekódovat. Stopy: kolo na f57v a sloupce značek, znak navíc na začátku řádku a slova (kde chybí, zdvojil by začátek), popisky (šifra znovu používá výstup). Hlavní relace přečetla přehledové kapitoly a celou tabulku faktů; 31 čtenářů ve třech dávkách četlo pokusy, rozbory, stroje, gramatiku a deník a psalo výtahy mimo projekt. Při čtení návrhů kodéra vyšla díra: všechna vyloučení klíčů a stavů počítají se stavem, který je vidět na stránce (poslední znak slova, značka řádku, místo). Stav, který drží pomůcka a na stránce není, nikdo nezkoušel.

### 6. 10. 05:10 · Skryté kolo: je třída slova krok, když poloha na stránce není? (`scripts/hidden_wheel.py`, `data/hidden_wheel_run.txt`; FAKTA F22; hlavní relace)

- míra: informace druhého řádu H(třída | jedna před) − H(třída | dvě před) uvnitř řádků bez krajních slov, proti řetězům prvního řádu (200 běhů) a proti týmž řádkům se slovy v náhodném pořadí (20 běhů); šest proudů tříd, pět podob textu, ruce 1 / 2 / 3.
- rukopis, 90 měření: přebytek nad řetězy +0,003 až +0,052 bitu; řádky se slovy v náhodném pořadí +0,003 až +0,040. Rozdíl největší / průměrný: jak je psán +0,008 / +0,002, očištěný +0,015 / +0,002, opatrný řez +0,020 / +0,008, volný řez +0,026 / +0,010, na samostatná slova +0,011 / +0,005.
- jak je psán, koncovka: +0,047 / +0,033 / +0,022 proti +0,040 / +0,033 / +0,025; jádro +0,028 / +0,023 / +0,015 proti +0,029 / +0,020 / +0,021.
- zasazené kolo (latina, Platearius; očištěný text): koncovka +0,359 / +0,393 / +0,405 (34,0 / 45,5 / 53,7 odchylky), sloučené koncovky +0,190 / +0,214 / +0,198, jádro +0,327 / +0,326 / +0,355, začátek +0,033 / +0,042 / +0,034, poslední znak +0,092 / +0,100 / +0,105, první znak +0,215 / +0,207 / +0,192.
- zasazené kolo se 30 % náhodných míst: koncovka +0,072 / +0,064 / +0,068 (6,0 až 8,1 odchylky), jádro +0,058 / +0,055 / +0,064; se 60 %: −0,006 až +0,017.
- první verze (průzkum mimo projekt) měla jen nulu z řetězů a četla přebytek +0,02 (4 až 10 odchylek) jako možný zbytek; nula se slovy v náhodném pořadí ukázala, že je to složení řádku.
- → čisté kolo nad jedním rysem slova v textu není; nad polovinu náhodných míst a nad libovolné třídy celých slov test nevidí.

### 6. 10. 05:10 · Kód písmen v bitech ve volných tvarech, čtený bez zarovnání (`scripts/variant_code.py`, `data/variant_code_run.txt`; FAKTA B9; hlavní relace)

- míra: zisk(k) = H(bit | 1 před) − H(bit | k před), k do 9; čtyři volby × ruce 1 až 3, syrový přepis; nuly: řetězy prvního řádu s přechody stránky (200 běhů) a bity každého řádku v náhodném pořadí (100 běhů).
- rukopis nad řetězy při šesti předchozích bitech: `k`/`t` +0,0293 / +0,0120 / +0,0077 (9,0 / 4,9 / 3,6 odchylky), `ain`/`aiin` ruky 2 +0,0590 (6,6), `ch`/`sh` nejvýš +0,0087, `e`/`ee` nejvýš +0,0077.
- rukopis proti řádkům s přeházenými bity, 48 srovnání: −2,4 až +1,8 odchylky; v osmi dlouhých proudech (3 896 až 5 633 bitů) −0,006 až +0,006 bitu.
- zasazený kód proti téže nule, osm dlouhých proudů: pět bitů na písmeno +0,073 až +0,085 (27,3 až 45,5 odchylky), s 5 % ztracených bitů +0,037 až +0,046 (12,8 až 30,0); úsporný kód při devíti předchozích +0,103 až +0,122 (14,4 až 23,4), s 5 % ztracených +0,037 až +0,065 (6,9 až 10,6).
- čtyři kratší proudy (`ain`/`aiin` 1 532 / 1 601 / 2 394 bitů, `e`/`ee` ruky 1 2 353; 1,6 až 2,5 bitu na řádek): pět bitů bez ztrát 5,1 až 19,8 odchylky, s 5 % ztrát 1,8 / 2,1 / 11,6 / 7,6; úsporný kód 1,7 až 6,8, se ztrátami 2,3 až 4,3.
- první běh měřil zasazený kód jen proti řetězům, ne proti nule řádků, na které závěr stojí; doplněno, čísla jsou z druhého běhu.
- → kód písmen v bitech v dlouhých proudech není; co má rukopis nad setrvačnost ruky, dělá složení řádku. Slabé pro `ain`/`aiin` a `e`/`ee` ruky 1.

### 6. 10. 05:10 · Kostry slov podle kola f57v (`scripts/wheel_skeleton.py`, `data/wheel_skeleton_run.txt`; FAKTA I35; hlavní relace)

- míra: vazba 150 nejčastějších zredukovaných tvarů na další, tisíciny bitu na výskyt, nula prohazuje celá slova se zachovaným švem uvnitř odstavce a teprve pak redukuje.
- ruce 2 a 3, jak je psán: celá slova 37,3 (9,1 odchylky); znaky kola 23,5 (10,1); bez `o` a `y` 15,8 (11,2); jen vysoký znak 5,6 (40,7); znaky mimo kolo 11,4 (6,3); jejich počty 5,6 (8,9).
- zasazená šifra, kde kostra nese písmeno, po redukci: 148,0 / 125,4 / 27,7 / 168,4 / 165,0 (62,8 až 198,8 odchylky).
- ruka 1: 19,4 → 14,6 / 3,1 / 3,1 / 9,7 / 6,4 (kontrola 77,7 / 62,0 / 15,9 / 105,4 / 111,9); opatrný řez, ruce 2 a 3: 40,7 → 23,7 / 13,5 / 3,9 / 13,5 / 5,2 (kontrola 188,5 / 100,4 / 27,7 / 153,9 / 137,7).
- výhrady z téže noci: nula nedrží místo v řádku (vysoký znak má proto 40,7 odchylky) a kontroly jsou bez nulových slov.
- → „kostra je písmeno, zbytek výplň“ neplatí ani jedním směrem, pokud kostra není schovaná pod těžkými nulami.

### 6. 10. 05:10 · Vazba častých tvarů nad šev a její dvě opravy (`scripts/type_neighbours.py`, `data/type_neighbours_run.txt`; FAKTA F23; hlavní relace)

- míra: G = 2 · Σ N · ln(N / E) pro 150 nejčastějších tvarů a slovo o 1 / 2 / 3 místa dál, E průměr nuly (200 běhů), přebytek nad nulou s vynecháním jednoho běhu, tisíciny bitu na výskyt.
- rukopis nad nulou švu v odstavci, pět podob × ruce 1, 2, 3 a 2 s 3: 21,2 až 47,2 / −3,6 až 25,5 / 1,3 až 14,8; plná slova 12,7 až 28,0. Zasazená tabulka bez nul 84,0 / 10,8 / 7,2, s polovinou nul 20,5 / 3,2 / 6,6.
- nuly uvnitř stránky, ruce 2 a 3 (šev / a koncovka / rám / a počet `e`): 67,1 / 14,3 / 6,8 / 6,6; podíl míst s jiným slovem 52 / 27 / 17 / 11 %.
- patnáct rozdání tabulky slepé k tvaru, nula švu | rám a počet `e`: bez nul 124,1 až 145,1 | 21,0 až 28,6; čtvrtina nul 61,7 až 79,6 | 4,3 až 11,7; polovina 30,6 až 45,4 | 1,0 až 7,0.
- oprava 1: první verze jemných nul nedržela poslední znak u slov bez koncovky; přepočteno.
- oprava 2: „vazbu ze tří čtvrtin až devíti desetin dělá tvar“ neplyne, tabulka slepá k tvaru se pod jemnou nulou zmenší stejně. Staženo ještě před commitem.
- oprava 3: nula nedrží místo v řádku; vyšlo najevo u vysokého znaku (11,5 tisíciny bitu se 193,6 odchylky) a u prvního běhu vazby podle vzdálenosti.
- → číslo „21 až 47“ není pořadí; kolik pořadí je, říká F25.

### 6. 10. 05:10 · Nese vazbu některý kus slova? (`scripts/shape_or_word.py`, `data/shape_or_word_run.txt`; FAKTA F24; hlavní relace)

- míra: vazba po nahrazení slova kusem, nula stejná (šev uvnitř stránky); podíl na vazbě celých slov.
- tvary, ruce 2 a 3: 66,5 → 46,8 / 44,5 / 33,9 (rám s `e` / rám / koncovka s krajními znaky); ruka 1 32,5 → 27,4 / 21,6 / 14,3; opatrný řez 71,6 → 59,4 / 54,9 / 47,1; na samostatná slova 70,2 → 62,5 / 56,8 / 45,5.
- tabulka slepá k tvaru (6 rozdání): podíly 0,66 až 0,80 / 0,44 až 0,59 / 0,23 až 0,33.
- tabulka přes rám: 124,0 a 122,9 → 204,1 a 199,8 na rámu; čtvrtina nul 90,5 a 62,7 → 133,0 a 95,3; polovina 53,4 a 27,2 → 69,1 a 55,4. Tabulka přes koncovku: 124,6 a 126,6 → 242,9 a 238,9; 75,6 a 76,2 → 129,8 a 154,2; 22,4 a 15,6 → 65,2 a 53,3.
- kusy, podíl (ruce 2 a 3 / ruka 1 / opatrný řez | nosič se čtvrtinou nul): začátek 0,00 / 0,01 / 0,00 | 0,84; jádro 0,43 / 0,55 / 0,32 | 2,71; koncovka 0,23 / 0,17 / 0,22 | 3,82; začátek s jádrem 0,65 / 0,66 / 0,50 | 1,31; jádro s koncovkou 0,72 / 0,93 / 0,79 | 1,45; začátek s koncovkou 0,43 / 0,27 / 0,56 | 2,14; jádro bez `e` 0,44 / 0,77 / 0,36 | 4,17; počet `e` 0,04 / 0,05 / 0,02 | kontrola nevyšla; vysoký znak 0,17 / 0,14 / 0,11 | kontrola nevyšla; vysoký znak s `e` 0,33 / 0,27 / 0,23 | 2,28; délka 0,09 / 0,06 / 0,08 | 7,57; druhý znak 0,21 / 0,24 / 0,29 | 1,93.
- → žádný kus není nosič s volným zbytkem; tři kusy pokus nerozhodne.

### 6. 10. 05:10 · Pořadí slov v řádku se švem odečteným; střed kola jako návod k přeskládání (`scripts/tie_by_distance.py`, `data/tie_by_distance_run.txt`, `data/tie_by_distance_run_first.txt`; FAKTA F25, F26; hlavní relace)

- námět RemoteFox nad ránem: střed f57v je nákres přeskládání („postavy na sebe ukazují, kolem nich řetězce: prohazuj řetězce“); list by nikdo nekreslil zbytečně, pomůcka se dá snadno vyrobit a nejspíš něco míchá.
- první běh (všechna slova řádku, jen proti nule): ruka 1 13,4 / 13,1 / 26,3 / 43,2 / 47,1 / 48,2 / 70,1 na vzdálenost 2 až 8, tedy růst; páry z prvního a posledního slova řádku. Přepsáno na vnitřní slova a srovnání s týmiž řádky přeházenými (10 přeházení, 100 běhů nuly na každé).
- vnitřní slova, vzdálenost 1 / 2 / 3, tisíciny bitu na pár (rozdíl proti přeházeným v odchylkách): ruce 2 a 3 20,8 / 15,7 / 4,1 (5,3 / 1,9 / −0,4); ruka 2 29,8 / 33,8 / 5,5 (3,1 / 2,7 / −1,0); ruka 3 7,6 / 10,2 / 2,9 (0,7 / 0,9 / −0,2); ruka 1 18,1 / 2,6 / −0,9 (2,0 / −0,8 / −0,2).
- ostatní podoby, vzdálenost 1: očištěný 20,7 (3,4) a 20,0 (3,4) pro ruce 2 s 3 a ruku 1; opatrný řez 32,2 (6,2) a 23,4 (2,4); volný řez 37,4 (9,1) a 19,9 (2,9); na samostatná slova 25,8 (8,6) a 22,6 (3,6).
- kontroly: latina slovo za slovo 37,9 / 14,0 / 6,1 (10,9 / 3,4 / 1,0); italština 80,3 / 18,2 / 8,3 (31,4 / 2,7 / 2,8); tabulka bez nul 75,6 / 16,1 / −0,4 (11,7 / 2,4 / 0,1); 30 % nul 47,6 (8,6); 50 % 18,7 (2,1); 70 % 10,1 (3,1, přeházené řádky daly −7,0); po dvou 11,6 / 19,1 / 27,7 (0,9 / 3,5 / 2,5); po čtyřech 19,8 / 7,3 / −1,8 (3,8 / 1,2 / −0,5).
- tabulka v řádcích jedné ruky, vzdálenost 1: ruka 1 27,7 (5,6) / 7,2 (−0,1) / −5,5 (−0,6) pro 0 / 30 / 50 % nul; ruka 3 38,8 (6,9) / 20,6 (3,1) / 17,3 (2,8).
- nad tvar slova (nula drží rám a počet `e`, stránka), vzdálenost 1 / 2: ruce 2 a 3 4,8 / 3,6 (1,5 / 0,6); ruka 1 5,9 / 4,2 (1,1 / 1,1); opatrný řez 7,7 (3,0) a 5,8 (1,6); tabulka bez nul 17,3 / 6,1 (12,0 / 1,8), 30 % nul 11,5 (4,7), 50 % 7,2 (1,8).
- proud podél odstavce do vzdálenosti 24 (všechna slova): rukopis u souseda 16,6 až 37,9, dál nejvýš 16,4 (ruka 1, vzdálenost 7); trasa 4 × 17 vrchol 72,8 na vzdálenosti 4 (30 % nul 42,6); trasa 17 × 4 vrchol 45,8 na vzdálenosti 17 (24,2).
- → E7 stálo na švu. Ruka 3: pořadí vnitřních slov k nerozeznání od přeházeného. Ruka 2: opakování u souseda a o slovo dál. Ruka 1: asi 20 tisícin bitu jen u souseda, test tam nemá sílu. Trasy přes mřížku nejsou. Volné přeházení od losování bez paměti neodlišeno.

### 6. 10. 05:10 · Kterou podobu textu čtou řádky tabulek (audit, tři čtenáři; `docs/pozorovani/audit_verzi_korpusu.md`)

- 268 řádků s kódem: 92 na vrstveném korpusu nebo přeměřených po 4. 10., 145 jen jak je psán, 15 kvalitativních.
- rizikových 16: A13 až A15, D14, D15, D18, F4, G5, G6, G8, G12, I10, P39 až P41, P43.
- namátková kontrola hlavní relace: deset skriptů, žádný nečte `corpus`.
- noc začala čtením přes 31 čtecích agentů; RemoteFox k tomu dvakrát: stačilo přečíst `.md`. Hlavní relace pak četla `remotefox_analyza_kola_pokusy.md`, `SIFRA.md` a `HYPOTEZY.md` sama.

### 6. 10. 05:36 · Skryté kolo, druhý běh: zasazené kolo proti přeházeným řádkům (`scripts/hidden_wheel.py`, `data/hidden_wheel_run.txt`, první běh `data/hidden_wheel_run_first.txt`; FAKTA F22; hlavní relace)

- první běh měřil zasazené kolo jen proti řetězům; závěr o rukopisu ale stojí na srovnání s řádky se slovy v náhodném pořadí. Stejná díra jako u kódu ve variantách, nalezená při přípravě recenze.
- zasazené kolo, přebytek nad řetězy / totéž s přeházenými řádky: koncovka +0,359 / +0,028, +0,388 / +0,020, +0,401 / +0,015 (ruce 1 / 2 / 3); přes šest proudů a tři ruce přebytek +0,028 až +0,401, s přeházenými řádky −0,000 až +0,028.
- rozdíl „přebytek minus přeházené řádky“: kolo +0,176 až +0,386 (12 až 16 tříd) a +0,025 až +0,089 (7 a 9 tříd); kolo se 30 % náhodných míst +0,021 až +0,062 a +0,006 až +0,019; rukopis nejvýš +0,008 (jak je psán), +0,015 (očištěný), +0,019 (opatrný řez), +0,023 (volný řez), +0,015 (na samostatná slova).
- čísla rukopisu se proti prvnímu běhu pohnula jen ve třetím desetinném místě (jiná losování): volný řez nejvýš +0,023 místo +0,026, na samostatná slova +0,015 místo +0,011.
- → nula řádků kolo neschová; závěr F22 stojí.

### 6. 10. 09:32 · Lamač tabulky „písmeno na slovo“, první běh (`scripts/table_solver.py`, `data/table_solver_bench_first.txt`, `data/table_solver_run_first.txt`; FAKTA F27; hlavní relace, první verze agent)

- skóre klíče: log P(písmena | trojice z jiných textů jazyka) + Σ n · ln(n / počet slov jeho písmene) + cena podílu nul; žíhané Gibbsovo vzorkování po tvarech, teplota 1,5 → 0,2, 300 s na běh; první dvě pětiny času písmeno nebo nerozhodnuto, pak i nula.
- cesta k hledání, které funguje: (1) agentova měkká verze (EM-HMM s kanálem nul): se žíháním spadnou všechny starty do stejného bodu (věrohodnost −138 672, klíč z 10 % správně), bez žíhání vystoupá věrohodnost na −133 262, nad pravý klíč (−133 346), s 24 % klíče správně; (2) tatáž verze našla tabulku bez nul z 96 % jen proto, že tvrdé hledání po EM startovalo ze tří častých písmen (`t`, `i`, `e`); (3) tvrdé hledání z náhodného klíče nebo z jednoho písmene: 2 až 3 % klíče, 69 až 71 % nul; (4) nuly zakázané v první půlce: bez nul 96 %, s 15 % nul 16 %; (5) nerozhodnuté tvary: bez nul 96 %, s 15 % nul 96 %.
- zasazená tabulka (podíl klíče; zisk nalezený / pravý), řádky rukou 2 a 3: 0,958 (7 324 / 7 224), 0,962 (6 520 / 6 314), 0,469 (902 / 4 802) pro 0 / 15 / 30 % nul; ruka 1: 0,918 (2 705 / 2 451), 0,479 (1 263 / 2 090), 0,421 (744 / 1 601); ruka 3: 0,918 (3 009 / 2 703), 0,824 (2 228 / 2 092), 0,881 (1 944 / 1 545).
- rukopis, zisk skutečný / zamíchaný se švem (2×) / s rámem: ruka 1 latina 262 / 57, −28 / 171; italština −47 / 168, 37 / 91; němčina 106 / 100, −85 / 62. Ruka 2: −87 / −147, −331 / −223; −393 / −390, −221 / 62; 28 / −289, −239 / −591. Ruka 3: −44 / 151, 261 / 140; 96 / 258, −63 / 195; 218 / 55, 89 / 339.
- průzkum se starší verzí na ruce 1 (mimo projekt): skutečný 656 a 578, zamíchaný se švem 532, 639, 674, s rámem 656 a 589; zasazená tabulka v řádcích ruky 1 bez nul 0,929 (zisk 2 756), s 15 % nul 0,928 (2 337).
- → tabulka bez nul nebo s málo nulami v pořadí řeči v rukopisu není; těžké nuly lamač nevidí.

### 6. 10. 09:32 · Šestá recenze nočních měření (`docs/pozorovani/recenze_2026-10-06_c.md`; pět čtenářek a pět druhých čtenářek, zapsala hlavní relace)

- sedm středních nálezů: 2 potvrzené (velikost vazby „čtvrtina až polovina nul“ platí pod nulou švu jen pro čtvrtinu; čísla 7,6 a 29,8 v odrážce o F23 jsou z jiného skriptu), 3 nejasné (nosič jádro s koncovkou u ruky 1; odchylky z deseti přeházení; kolik vazby zbude pod jemnou nulou), 2 vyvrácené. Čtrnáct drobných.
- opraveno v zápisech, FAKTA, Značkách, Šifře, Hypotézách, kartě a změnách; dva dopočty (nosiče v řádcích ruky 1; padesát přeházení) běží.
- → žádný závěr se neobrátil.

### 6. 10. 09:32 · Dopočty po šesté recenzi (`data/shape_or_word_run.txt`, `data/tie_by_distance_run.txt`; FAKTA F24, F25; hlavní relace)

- nosiče kusů slova v řádcích ruky 1 a s polovinou nul: v řádcích rukou 2 a 3 se čtvrtinou nul je podíl nosiče 1,15 až 4,3 u devíti rozhodnutelných kusů, rukopis 0,09 až 0,74; s polovinou nul a v řádcích ruky 1 se podíl rozsype (0,6 až desítky, i záporně). Jádro s koncovkou u ruky 1: rukopis 0,95, nosič 1,07 a 1,21. → F24 zúženo na ruce 2 a 3 a nejvýš čtvrtinu nul.
- pořadí slov v řádku s padesáti přeházeními (vazba u souseda, odchylky proti přeházeným): ruce 2 a 3 21,8 (3,7), ruka 2 29,4 (3,6), ruka 3 8,7 (0,9), ruka 1 20,7 (2,2); tabulka v řádcích ruky 3 bez nul 41,8 (5,1), se 30 % nul 20,2 (2,1), v řádcích ruky 1 bez nul 23,8 (3,9). → závěry F25 drží; tabulku se třetinou nul test u ruky 3 nevidí.
- `wheel_skeleton.py` a `type_neighbours.py` po úpravách dávají výpis shodný se zapsaným (zasazování přes kus slova přesunuto do `table_cipher_bench.planted_over`).

### 6. 10. 09:32 · Tabulka otáčená švem: stav = poslední znak předchozího slova (`scripts/state_from_seam.py`, `data/state_from_seam_run.txt`, `data/table_solver_state_bench.txt`, `data/table_solver_state_run.txt`; FAKTA I36; hlavní relace)

- námět: položky „značky a slovo“ na f57v končí znakem slova před sebou (7 z 29, I31) → příklady k tabulce se stavem; šev jako otáčení kola. Šifra schovává pořadí z konstrukce a jde číst.
- míra: trojice vnitřních slov a b c; G tabulky (třída posledního znaku a) × (slovo c) uvnitř vrstev slova b; nula = stavy prohozené mezi trojicemi téhož b; srovnání s řádky přeházenými; zrcadlově s prvním znakem c.
- první verze míry (trojná interakce po vyrovnání dvojných tabulek, nula švu) byla špatně: jedna tabulka pro všechny stavy vyšla −57,5 tisíciny bitu (−4,8 odchylky), ruka 3 −26,8 (−2,7). Zamíchání mění dvojné tabulky a tím vychýlení řídké G.
- zasazená tabulka se stavem (tisíciny bitu na trojici, odchylky), řádky rukou 2 a 3: 66,1 (10,1), se čtvrtinou nul 41,8 (7,5), s polovinou 21,8 (3,5), s osmi stavy 73,9 (13,1); jedna tabulka 3,6 (0,6); vazba sousedních tvarů 30,9 proti 90,1 u jedné tabulky.
- rukopis, jak je psán: ruce 2 a 3 8,7 (1,4), ruka 2 13,1 (1,5), ruka 3 4,7 (0,6), ruka 1 16,3 (1,7); zasazená v řádcích ruky 1 13,4 až 40,4.
- po řezu: ruce 2 a 3 19,9 až 22,7 (3,8 až 4,9), zrcadlově 14,7 až 22,6; tabulka zrcadlově −2,3 až 8,2, latina 42,7 a 46,7.
- lamač nad slovy se stavem: stolice v řádcích rukou 2 a 3 bez nul 0,883 (5 396 / 5 152), s nulami 0,089 až 0,225 (zisk 3 053 až 3 217 = klíč, který čte jen řetěz stavů); rukopis latina 3 403 proti 3 475, 3 396, 3 387; italština 3 355 proti 3 195, 3 215, 3 340; němčina 3 705 proti 3 471, 3 388, 3 805.
- → u rukou 2 a 3 tabulka otáčená švem s nejvýš čtvrtinou nul není; ruka 1 nerozhodnuto.

### 6. 10. 09:32 · Skladba řádku: co nechá text přeházený uvnitř řádku (`scripts/line_composition.py`, `data/line_composition_run.txt`; FAKTA F28; hlavní relace)

- míra: počty tříd na řádek (vnitřní slova), kovariance přes řádky minus kovariance pod nulou (slova prohozená mezi vnitřními místy stránky; druhá nula jen mezi stejně dlouhými slovy), škála průměrných počtů; nejmenší vlastní číslo = nejvyváženější směs, největší = barva řádku.
- kontroly, řádky rukou 2 a 3 (nejmenší vlastní číslo, odchylky): tabulka přes slova −0,512 (−13,3), se čtvrtinou nul −0,500 (−12,4), s polovinou −0,506 (−13,1); přečtená klíčem −0,755 (−38,8); přes koncovku −0,688 (−34,9), začátek −0,424 (−17,3), druhý znak −0,686 (−38,6), jádro −0,613 (−26,5), jádro s koncovkou −0,580 (−24,8), vysoký znak −0,119 (−4,3); latina slovo za slovo −0,541 (−18,3).
- obarvená tabulka (tvar písmene podle koncovky rukopisu na místě): −0,459 (−3,7), se čtvrtinou nul −0,456 (−3,9); ruka 1 −3,3 / 0,2; ruka 2 −1,4 / −2,3; ruka 3 −1,2 / −3,7. → obyčejná kontrola sílu přeceňovala.
- rukopis, jak je psán, ruce 2 a 3: slova −0,432 (−2,8), pod nulou hlídající délku −0,466 (−6,0; `qokain` proti `chckhy`, `chey`, `y`, `chedy`); koncovka −0,172 (−2,0), začátek −0,095 (−0,7), druhý znak −0,199 (−4,6), jádro −0,314 (−1,5), délka −0,172 (−5,3). Ruka 1: slova 0,0, kusy −2,1 až +1,4.
- po opatrném řezu ruce 2 a 3 slova −0,681 (−27,0; v prvním běhu −0,684 a −31): kusy jednoho slova v jednom řádku; podoby po řezu vyřazeny, řádek je na konci výpisu. Pokus po odstavcích bez síly (přečtená klíčem −1,3), vyřazen.
- → koncovka, začátek a druhý znak písmeno nenesou při žádném pořadí slov v řádku; tabulka přes celá slova s volným přeházením v řádku zůstává otevřená.

### 6. 10. 11:59 · Lamač tabulky „písmeno na slovo“, druhý běh (`scripts/table_solver.py`, `data/table_solver_bench.txt`, `data/table_solver_run.txt`, `data/table_solver_tail_bench.txt`, `data/table_solver_tail_run.txt`; FAKTA F27, F29; hlavní relace)

- proč znovu: při přípravě běhu nad slovy bez začátku vyšla táž zasazená úloha jednou na 98 % a jednou na 0 % klíče. Hledání od teploty 1,5 je kalení, ne žíhání: časté tvary jsou od prvního průchodu zamrzlé. Průzkum (mimo projekt): teplota 1,5 / 8 / 40 najde tabulku se 30 % nul v řádcích rukou 2 a 3 v 1 / 3 / 3 startech ze tří; teplota 150 škrtá přes míru (62 až 77 % nul).
- nové hledání: teplota 40 → 0,2, start 60 s, pět startů na zkoušce a tři na rukopisu, nejlepší podle skóre; k tomu shoda startů s nejlepším.
- stolice, celá slova (podíl klíče): ruce 2 a 3 0,960 / 0,964 / 0,962 / 0,955 / 0,660 pro 0 / 15 / 30 / 45 / 60 % nul; ruka 1 0,916 / 0,924 / 0,921 / 0,888 / 0,643; ruka 3 0,917 / 0,915 / 0,887 / 0,580 / 0,485.
- rukopis, celá slova (skutečný / zamíchaný se švem 2× / s rámem): ruka 1 latina 589 / 637, 636 / 640; italština 653 / 647, 678 / 639; němčina 637 / 653, 631 / 679. Ruka 2: 398 / 194, 137 / 532; 220 / 288, 236 / 129; 306 / 528, 573 / 529. Ruka 3: 675 / 714, 689 / 695; 641 / 780, 606 / 749; 747 / 762, 788 / 747.
- stolice, slova bez začátku: ruce 2 a 3 0,980 / 0,983 / 0,981 / 0,976 / 0,962; ruka 1 0,963 / 0,967 / 0,968 / 0,950 / 0,930; ruka 3 0,964 / 0,966 / 0,954 / 0,933 / 0,773.
- rukopis, slova bez začátku: ruka 1 445 / 433, 468 / 441; 436 / 437, 468 / 477; 457 / 467, 444 / 447. Ruka 2: 382 / 382, 367 / 359; 363 / 376, 377 / 394; 369 / 397, 390 / 397. Ruka 3: 419 / 553, 561 / 536; 364 / 406, 591 / 544; 575 / 599, 588 / 540.
- → tabulka písmeno na slovo (i na slovo bez začátku) v pořadí řeči do 45 % nul v rukopisu není, u žádné ruky; rozhodnutá je tím i ruka 1.

### 6. 10. 11:59 · Sedmá recenze ranních výsledků (`docs/pozorovani/recenze_2026-10-06_d.md`; čtyři čtenářky a sedm druhých čtení, zapsala hlavní relace)

- sedm středních nálezů: 5 potvrzených (věta „uvnitř rozsahu“ u lamače; malá síla „ani jednou z devíti“; počet startů v mezích; stará věta v kartě; čísla z deseti přeházení v oddílu L), 2 vyvrácené (druhý znak v nadpisu skladby; kontroly kusů bez nul). Deset drobných.
- → žádný závěr se neobrátil; opraveno v zápisech, FAKTA, kartě, Značkách, změnách.

### 6. 10. 11:59 · Lamač po vrácení prohození slov v řádku (`scripts/table_solver.py --order`, `data/table_solver_twos_run.txt`, `data/table_solver_fours_run.txt`, `data/table_solver_backwards_run.txt`; FAKTA F30; hlavní relace)

- stolice, tabulka v řádcích rukou 2 a 3 s nevráceným prohozením (podíl klíče bez nul / se 30 % nul; zisk): po dvou 0,012 / 0,230 (1 088 / 1 150), po čtyřech 0,054 / 0,329 (885 / 1 038), pozpátku 0,117 / 0,321 (965 / 821).
- rukopis, skutečný / zamíchaný (ruka 1 latina; italština, ruka 2, ruka 3): po dvou 611 / 640; 656 / 647, 533 / 546; 534 / 545, 730 / 732; 740 / 737. Po čtyřech 652 / 605; 643 / 646, 547 / 564; 531 / 555, 680 / 720; 743 / 717. Pozpátku 614 / 608; 626 / 652, 285 / 238; 89 / 224, 704 / 752; 707 / 647.
- → tabulka „písmeno na slovo“ psaná s prohozením slov po dvou, po čtyřech nebo pozpátku v rukopisu není (do 45 % nul).

### 6. 10. 12:27 · Lamač, doplňky: ruka 2 a ruce 2 a 3 dohromady (`data/table_solver_bench.txt`, `data/table_solver_run_23.txt`, `data/table_solver_tail_run_23.txt`; FAKTA F27, F29; hlavní relace)

- stolice v řádcích ruky 2, celá slova: 0,955 / 0,961 / 0,958 / 0,948 / 0,627 pro 0 / 15 / 30 / 45 / 60 % nul.
- ruce 2 a 3 dohromady, celá slova (skutečný / zamíchaný se švem 2× / s rámem): latina 184 / 557, 867 / 948; italština 415 / 353, 324 / 137; němčina 1 011 / 1 012, 992 / 744. Slova bez začátku: 714 / 776, 779 / 687; 738 / 762, 760 / 724; 760 / 786, 783 / 699.
- → nic; zisky v řádcích dvou rukou kolísají o stovky natů běh od běhu, tabulka by dala tisíce.

### 6. 10. 17:49 · Prohlídka skenu f57v v plném rozlišení (`data/scans/f57v.jpg`, `data/f57v_prstence.tsv`; hlavní relace, 6. 10. 2026 večer)

- začátky prstenců 1 až 4: 308,2° / 308,6° / 305,6° / 298,9°; mezera před začátkem 2,1° / 8,6° / 10,1° / 10,5° (u prstenců 2 až 4 největší mezera prstence).
- začátky řady: 308,6° / 46,2° / 135,2° / 219,8°; šířky čtvrtin 97,7° / 88,9° / 84,7° / 88,7°. Deváté místo: `f` 348,0° a 82,2°, `p` 172,7° a 251,8°.
- střed, odhad okem z výřezu (±5°): slova z růžice 57° / 142° / 226° / 327°; hlavy 11° / 95° / 178° / 271°.
- kusů / různých: prstenec 1 54 / 44, prstenec 2 68 / 18, prstenec 3 31 / 29, prstenec 4 35 / 23.
- prstenec 1: 11 skupin jednotlivých znaků, rozestupy 11 až 62°; konec skupiny = konec slova před ní u 3 z 11; slovo hned za skupinou na `s`/`sh` 6 z 11, ostatní slova 2 z 23 (hypergeometricky stejně nebo víc 0,69 %; pravidlo po prohlédnutí).
- → hypotézy, ne výsledek; zapsáno ve `remotefox_analyza_kola_pokusy.md`, oddíl Prohlídka skenu f57v a pět hypotéz z ní.

### 6. 10. 17:56 · Dvojice značek na f57v jako záměna (`scripts/f57v_mark_pairs.py`, `data/f57v_mark_pairs_run.txt`; FAKTA I37; hlavní relace)

- kde znak stojí ve slovech, text jak je psán (začátek / konec): `o` 31,4 / 4,5 %; `d` 27,3 / 4,4; `f` 30,3 / 4,8; `s` 38,9 / 36,1; `a` 14,0 / 0,4; `l` 13,1 / 55,5; `y` 9,2 / 86,6; `r` 5,3 / 77,0; `g` 1,7 / 84,3; `k` 13,0 / 0,8; `v` jednou v celém textu.
- jako slovo: `ar` 331 / 353 / 815 / 663 / 528 (psaný / očištěný / opatrný řez / volný řez / samostatná slova); `ol` 531 / 611 / 1 760 / 1 695 / 946; `sy` 35 až 53.
- dvojčata po záměně, místo mezi všemi dvojicemi běžných znaků (pět podob): začátek `l` → `o` 31. z 513 / 30. z 360 / 32. z 323 / 250. z 324 / 19. z 360; konec `s` → `y` 12. z 324 / 8. z 200 / 8. z 200 / 15. z 190 / 8. z 200; konec `o` → `d` 30. / 20. / 15. / 18. / 14.
- → žádná dvojice nevyčnívá jinak než záměnou za nejběžnější začátek (`o-`) nebo konec (`-y`). Bez zasazené kontroly.

### 6. 10. 18:47 · Položky „značky, potom slovo“ na f57v proti švu textu (`scripts/f57v_marks_seam.py`, `data/f57v_marks_seam_run.txt`; FAKTA I38; hlavní relace)

- poslední značka → první znak slova, log2 poměru k běžnému, text jak je psán: `y`>`s` +0,46; `d`>`s` −0,07; `o`>`r` +2,19; `y`>`d` +0,17; `r`>`o` +0,27 (dvakrát); `l`>`ch` +0,33; `k`>`ch` +1,01; `s`>`a` +2,33; `d`>`o` −0,22; `o`>`l` +1,75; `y`>`ch` −0,56; `k`>`e` +3,08.
- průměr / po směru švu / náhodou (5 000 rozdání), po podobách (psaný / očištěný / opatrný / volný / samostatná slova): +0,847 / 10 / 0,00 %; +0,854 / 10 / 0,00 %; +0,533 / 10 / 0,00 %; +0,608 / 9 / 0,24 %; +0,614 / 10 / 0,00 %. Jen po slovech o třech a víc znacích: +0,850 / +0,867 / +0,486 / +0,590 / +0,712 (0,00 až 0,98 %).
- první značka (8 položek): −0,41 až −0,78 (74 až 88 %). Poslední znak slova před skupinou (16): +0,01 až +0,21 (2,4 až 12,5 %). Poslední značka jen tam, kde se od toho znaku liší (8 až 10): +0,43 až +0,84 (0,00 až 4,72 %).
- → značka se k dalšímu slovu chová jako konec slova; bez značky to nevyjde.

### 6. 10. 19:07 · Pomůcka podle teorie kola na krátkém textu (`scripts/wheel_device_trial.py`, `data/wheel_device_trial_run.txt`; FAKTA I39; hlavní relace)

- latina 12 000 slov, jak je psán (návaznost / šev / konec → jádro / deset nejčastějších / měr z 36): kus B 0,002 / 0,247 / 0,069 / 0,234 / 34; slabika vlastní políčko 0,038 / 0,001 / −0,050 / 0,146 / 13; slabika 68 políček 0,012 / 0,004 / −0,010 / 0,347 / 5; slabika málo 0,031 / 0,001 / −0,041 / 0,212 / 11; slabika stojí 0,496 / 0,011 / 0,016 / 0,219 / 9; slovo vlastní 0,004 / 0,001 / −0,071 / 0,093 / 16; slovo stojí 0,100 / 0,003 / −0,047 / 0,157 / 15; slovo 68 políček 0,001 / 0,002 / −0,013 / 0,347 / 7.
- italština 12 000 slov, jak je psán: slabika vlastní 0,017 / 0,003 / −0,051 / 0,159 / 13; slabika stojí 0,395 / 0,009 / 0,008 / 0,250 / 10; slovo vlastní 0,011 / 0,006 / −0,068 / 0,111 / 17; slovo stojí 0,049 / 0,001 / −0,031 / 0,205 / 16.
- na samostatná slova, 12 000 slov, měr z 36: kus B 35; slabika vlastní 18 (latina) a 21 (italština); málo 15 a 17; stojí 12 a 15; slovo vlastní 15 a 15; 68 políček 7 až 8.
- čtení zpět: vlastní políčko 100 %; 68 políček slabika 53 až 64 %, slovo 34 až 51 %.
- → otáčení schová pořadí řeči; šev a vazbu na jádro nedělá.

### 6. 10. 19:29 · Bucket korpus (`scripts/corpus.py` vrstva `bucket`, `scripts/word_bits.py`, `extreme_corpora.py earn`; `data/corpus/build_run.txt`, `data/word_bits_run.txt`, `data/extreme/earn_run.txt`; FAKTA A49; návrh RemoteFox, stavěl agent)

- kus = slovo bez jádra slité s dalším slovem ve víc než 50 % z aspoň 20 míst: `d` 98 %, `o` 95 %, `l` 89 %, `qo` 87 %, `r` 71 %, `s` 70 %, `ol` 68 %, `sol` 64 %, `sal` 55 %, `al` 55 %, `y` 52 %, `sor` 52 %; zůstávají `dal` 49 %, `qol` 47 %, `dy` 35 %, `or` 32 %, `ar` 29 %, `dar` 20 %, `dain` 2 %.
- text odstavců: psaný 34 390 jednotek, na samostatná slova 38 717, bucket 34 730; slepeno 3 999 kusů do 3 496 jednotek, z toho 2 194 přes mezeru, 536 dozadu.
- známé hranice: jednotky celé 96,8 %; slité hranice nalezeny 78,1 %; zvlášť psané kusy přilepeny 77,7 %; řez uvnitř slova 0,33 %.
- plané zásahy: 652 z 1 794 slepení přes mezeru na dvojicích, které rukopis slitě nepíše nikdy; kusy 63,7 % jinde jako jedno slovo, kontrolní slova bez jádra 23,3 %; `al` 39,7 %, `sal` 23,3 %, `sol` 20,0 %, `sor` 16,7 %.
- zkouška podoby: 12 měr z 36, z jedenácti měr očištěného textu drží 9; slova jednou 62,7 % proti 64,9 % u řetězu řádu 2.
- bity, B, prvních 20 000 (jednotka / začátek / jádro / koncovka; voleb jádra; bez jádra): psaný 8,91 / 2,05 / 4,64 / 2,22; 25; 16,3 %. Očištěný 8,72 / 2,01 / 4,48 / 2,23; 22; 16,8 %. Opatrný 7,50 / 1,92 / 3,41 / 2,16; 11; 31,2 %. Volný 7,38 / 2,00 / 3,15 / 2,24; 9; 29,8 %. Na samostatná slova 7,94 / 1,97 / 3,68 / 2,29; 13; 23,0 %. Bucket 8,57 / 2,06 / 4,26 / 2,25; 19; 14,8 %.
- ruce 1 / 2 / 3, voleb jádra: psaný 35 / 17 / 34; na samostatná slova 17 / 10 / 17; bucket 22 / 14 / 25. Hutný text B: 27 / 13 / 20.
- práh 60 %: 8 kusů, jádro B 4,06 bitu (17 voleb); bez podmínky „bez jádra“ 63 kusů.
- → šest desetin poklesu jádra po řezu dělaly kusy bez jádra; pomůcka se chová jako 19 × 4 × 5, ne 13 × 4 × 5.

### 6. 10. 19:32 · Lamač tabulkové šifry nad pěti podobami textu (`scripts/table_solver.py --form`; `data/table_solver_{cleaned,careful,loose,standing}_{bench,run,run_23}.txt`; FAKTA F27; fronta odpojená od relace, 15:00 až 19:28)

- zasazená tabulka, podíl klíče bez nul a se 60 % nul, řádky rukou 2 a 3 / ruka 1 / ruka 3: očištěný 96,7 a 77,8 % / 94,4 a 47,8 % / 94,3 a 65,1 % (do 45 % nul 89,6 až 97,1 %); opatrný 98,6 a 98,8 / 97,7 a 96,0 / 97,6 a 97,9; volný 98,9 a 99,2 / 97,9 a 97,4 / 98,1 a 98,0; samostatná slova 98,6 a 99,1 / 97,5 a 97,4 / 98,2 a 98,5.
- rukopis, skutečný text / zamíchaný (rozsah): očištěný −84 až 739 / 75 až 900; opatrný −1 998 až 553 / −2 598 až 572; volný −2 402 až 248 / −3 347 až 584; samostatná slova −605 až 533 / −1 338 až 600.
- skutečný text nad všemi třemi zamíchanými: očištěný 2 z 12, opatrný 2, volný 4, samostatná slova 3; dohromady 11 ze 48 (náhodou 12); pod všemi 16.
- starty se shodnou na 31 až 79 % skutečného textu; v klíči 46 až 86 % nul.
- → v žádné podobě nic; řez výsledek neobrátil a nula po celých psaných slovech potřeba není.

### 6. 10. 19:43 · Pomůcka s krokem 2 (`scripts/wheel_device_step2.py`, `data/wheel_device_step2_run.txt`; FAKTA I40; hlavní relace)

- latina, jak je psán (návaznost / šev / konec → jádro / bitů na slovo / deset nejčastějších): bez kroku 2 0,038 / 0,001 / −0,050 / 8,22 / 0,146; pravidlo 0,061 / 0,426 / −0,033 / 8,85 / 0,120; volně 0,014 / 0,137 / −0,034 / 9,20 / 0,112; málo volně 0,018 / 0,145 / −0,033 / 8,90 / 0,141; stojí volně 0,291 / 0,155 / 0,075 / 8,89 / 0,147; slovo pravidlo 0,011 / 0,407 / −0,052 / 10,55 / 0,080; slovo volně 0,001 / 0,143 / −0,054 / 10,82 / 0,072.
- měr v rozsahu B (psaný / očištěný / opatrný / volný / samostatná slova), latina: bez kroku 2 13/11/14/14/18; pravidlo 15/13/14/15/18; volně 16/16/21/21/17; málo volně 18/16/24/25/21; stojí 17/19/21/25/19; kus B 34/36/35/35/35. Italština: 13/15/17/15/21; 16/16/17/15/16; 18/17/24/25/17; 16/18/20/23/20; 18/20/21/22/23.
- čtení zpět 98 až 99 %, bez kroku 2 95 až 96 %.
- → krok 2 dá šev a nic nerozbije; vazbu konce na jádro a nerovné četnosti nedá.

### 6. 10. 19:43 · První lamač na vlastní pomůcce (`scripts/wheel_device_solver.py`, `data/wheel_device_solver_run.txt`; FAKTA I41; hlavní relace)

- návaznost v tisícinách bitu (otevřený / napsaná slova / zbytky / po lamači / lamač na zamíchaném) a správně přečteno: latina slabika naplno 1 067,2 / 87,0 / 208,5 / 190,4 / 9,6; 6 %. Čtvrtina neznámá 202,0 / 4,0; 2 %. Řada pozpátku 204,0 / 2,3; 3 %. Kola málo 1 067,2 / 109,1 / 276,6 / 280,2 / 7,9; 13 %. Slovo 207,1 / 12,8 / 31,4 / 23,2 / 1,9; 7 %. Italština 849,6 / 70,9 / 175,0 / 134,8 / −1,8; 6 %.
- entropie přečtených jednotek: lamač 7,91, pravé kolo 8,005 (počítáno zvlášť), zamíchaný text 8,25.
- → lamač maximalizuje věc, ve které pravda nevyhrává; hledat podle návaznosti.

### 6. 10. 20:23 · Stroje proti bucket korpusu (`metrics.py machines workers=3`, `summary`, `markdown`; `data/metrics/machines_bucket_run.txt`, `data/metrics/machines_bucket.tsv`; 19:31 až 20:22)

- 822 běhů, 50,7 minuty, žádná chyba; staré podoby se nepočítaly znovu.
- měr z 36 v rozsahu B: návod 29; S8 nad zamíchanými slovy 20; S1 nad zamíchanými 19; S1, S4, S7 18; S5a nad zamíchanými 17; S5a, S8 16; Naibbe s opisem 15; Naibbe 14; M1 12; kontrola se zamíchanými písmeny 11; M7 B 10; M7 A 9; medián 73 řádků 10, nejméně 3 (W5, W7).
- reference: liché stránky B proti sudým 33, sudé proti lichým 34, proti tabulce 36; půlky B 25 a 25; jazyk A 22; ruka 1 20.
- → v bucket podobě stejný obraz jako v ostatních: kromě návodu nikdo nad polovinou toho, co má jiná část rukopisu.

### 6. 10. 21:07 · Osmá recenze (`docs/pozorovani/recenze_2026-10-06_e.md`; nezávislá čtenářka, zapsala hlavní relace)

- 15 nálezů: 1 vážný, 9 středních, 5 drobných. I38 proti sousedství znaků uvnitř slova +0,797 / +0,767 / +0,408 / +0,588 / +0,453; bez čtyř největších položek +0,184 až −0,122 (2,6 až 9,0 %); jen přes jisté mezery +0,654 (0,06 %).
- I41: pravé kolo čtené lamačem 8,005 / 8,254 / 8,176 / 7,924 / 8,843 / 7,823 proti nalezeným 7,914 / 8,207 / 8,057 / 7,831 / 8,449 / 7,821; teď i ve výpisu.
- → výklad I38 zúžen; šestnáct vět opraveno.

### 6. 10. 21:07 · Vrstvy teorie kola jednotlivě a uvnitř archu (`scripts/state_kinds.py`, `data/state_kinds_run.txt`; FAKTA I42; hlavní relace)

- zasazené, ruce 2 a 3 (bez nul / čtvrtina nul), z rozdílu proti přeházeným řádkům: šev 12,9 / 4,2; začátek řádku 9,9 / 7,6; místo 13,9 / 7,9; arch 5,8 / 4,7; arch a šev: šev −1,2 / −0,4, šev uvnitř archu 2,2 / 3,7.
- rukopis ruce 2 a 3, pět podob: šev 0,3 / 0,7 / 2,2 / 3,3 / 2,9; šev uvnitř archu 0,3 / 0,1 / 1,3 / 2,1 / 1,4; začátek řádku −1,4 / −0,6 / −0,7 / 0,8 / −1,2; začátek řádku uvnitř archu 0,2 / 0,6 / 3,3 / 2,1 / 2,0; místo 4,7 / 3,8 / 1,4 / 1,6 / 2,8; arch 1,3 / 2,1 / 3,0 / 5,8 / 2,6.
- síla testu uvnitř archu při jiném počtu nejčastějších slov (20 / 40 / 80 / 150 / 400 / 1 000), bez nul: 2,5 / 1,0 / 2,5 / 3,9 / 2,9 / 5,1; čtvrtina nul: −0,9 / 0,1 / 1,1 / 2,0 / 2,1 / 1,6 (mimo výpis).
- → vrstvy jednotlivě nejsou; obě kola naráz otevřená.

### 6. 10. 21:07 · Šev jako pootočení kola (`scripts/seam_as_shift.py`, `data/seam_as_shift_run.txt`; FAKTA I43; hlavní relace)

- entropie začátků po koncích, ruce 2 a 3, jak je psán: 2,21 až 3,19; zasazený posun 2,83 až 2,97.
- `-y` a `-l`: vzdálenost seřazených podílů 0,066 (psaný), 0,032 (samostatná slova; 1,5 %), 0,040 (bucket; 2,8 %).
- → čistý posun jednoho rozdělení šev není.

### 6. 10. 22:25 · Kolo jako abeceda nastavení (`scripts/wheel_alphabet.py`, `data/wheel_alphabet_run.txt`; FAKTA I44; subagent, zapsala hlavní relace)

- G 23 druhů, W 12, S 12, společných 11, T 21; p přesné 0,00984 %, podle četnosti 0,00350 %; dvanáct nejčastějších znaků T 15 (15,0 %).
- sady: před řádkem `y d t s p`; před odstavcem `k t p f`; popisek `o y`; konec slova `o y d l r n s m`. Bez před odstavcem T 19 (0,217 %), bez konce slova T 19 (0,101 %), bez ostatních T 21.
- mřížka prahů: pod 1 % ve 432 z 432; nejhorší 0,1718 % (T 18 z 21).
- jiné seznamy: f49v T 18 (0,693 %), f66r T 19 (0,217 %), kruhové texty mimo f57v T 15 (14,0 %), popisky T 18 (1,01 %), popisky bez f49v, f66r, f57v T 16 (6,02 %).
- → shoda sad platí; výklad otevřený (plná písmena proti tahům T 22).

## 7. 10. 2026

Noc po dni nad kolem f57v. RemoteFox: přes noc držet frontu pokusů, nepushovat, zapisovat a commitovat.

### 7. 10. 00:05 · Mezery kolem osamělých znaků na skenech (`scripts/glyph_gaps.py`, `data/glyph_gaps_run.txt`; FAKTA I45; hlavní relace)

- 1 256 řádků, 9 810 mezer. Medián v roztečích řádku: jistá mezi slovy 0,411; jistá vedle osamělého znaku 0,340; nejistá mezi slovy 0,127; nejistá vedle osamělého znaku 0,109; nejširší uvnitř slova 0,111.
- osamělý znak uvnitř řádku (263): zvlášť z obou stran 9 %, jen od slova před 24 %, jen od slova za 18 %, z žádné 49 %; slova (7 556): 25 / 27 / 27 / 21 %.
- → osamělé znaky textu jsou kusy sousedních slov, ne značky.

### 7. 10. 00:08 · Začátek řádku proti řádku nad sebou (`scripts/line_start_under.py`, `data/line_start_under_run.txt`; FAKTA I46; hlavní relace)

- všechny ruce, o řádek níž (stejných / čekáno / z): celý první znak 230 / 434,3 / −11,4; po sejmutí znaku navíc 309 / 445,1 / −7,7; bez znaku navíc 125 / 263,9 / −10,5; znak navíc 38 / 49,9 / −2,1; má znak navíc 1 921 / 1 916,7 / +0,2.
- po rukou, celý první znak: ruka 1 61 / 149,6 / −8,2; ruka 2 92 / 165,4 / −6,8; ruka 3 77 / 119,6 / −4,5.
- o dva řádky níž, celý první znak: 393 / 344,5 / +3,1.
- kontroly: rozdání +0,7; zasazené vyhýbání 31 / 456,4 / −23,0.
- → vyhýbání patří prvnímu znaku řádku jako takovému.

### 7. 10. 00:20 · Zdvojený začátek slova (`scripts/doubled_start.py`, `data/doubled_start_run.txt`; FAKTA I47; hlavní relace)

- ruce 2 a 3, jak je psán, poměr šancí (rozptyl): `o` po `-o` 0,10 (0,05 až 0,14); `y` po `-y` 0,70 (0,55 až 0,89); `d` po `-d` 0,34 (0,06 až 0,67); `s` po `-s` 0,03 (0,00 až 0,07). Ruka 1: 0,09 / 0,27 / 0,73 / 0,00.
- po podobách (psaný / očištěný / opatrný / volný / samostatná slova / bucket), `o` po `-o`, ruce 2 a 3: 0,10 / 0,10 / 0,09 / 0,14 / 0,11 / 0,11; `y` po `-y`: 0,70 / 0,70 / 1,43 / 1,62 / 1,02 / 0,67.
- kontroly: rozdané začátky 1,21 / 0,85 / 1,42 / 1,02; zasazené pravidlo 0,26 / 0,46 / 0,38 / 0,80.
- → platí pro `o` a `s`; celý šev to nevysvětlí.

### 7. 10. 00:32 · Krátké řádky a zbytky popisků (`scripts/label_first_glyph_key.py`, `data/label_first_glyph_key_run.txt`; FAKTA I48; hlavní relace)

- znak navíc podle počtu slov řádku uvnitř odstavce: 1 slovo 3,4 % (29 řádků); 2 slova 27,1 % (59); 3 slova 23,6 % (140); 4 až 6 22,7 % (831); 7 a víc 24,1 % (2 330).
- popisky, podobnost zbytků: rukopis +0,0774 (z +7,8); obyčejná slova +0,1361 (z +24,3); zasazené +0,1097 (z +12,7). Shoda posledních dvou znaků: rukopis +0,0097 (z +0,1); zasazené +0,0425 (z +6,0); obyčejná slova +0,0138 (z +1,9).
- → znak navíc patří začátku kusu textu; první znak popisku klíč ke konci není.

### 7. 10. 00:35 · První lamač na delším textu (`scripts/wheel_device_solver_scale.py`, `data/wheel_device_solver_scale_run.txt`; FAKTA I49; hlavní relace)

- kola naplno, 12 / 24 / 48 / 96 tisíc slov: správně 6 / 5 / 5 / 4 %; entropie lamače 7,821 / 7,954 / 8,249 / 8,559, pravého kola 7,823 / 7,952 / 8,120 / 8,266; návaznost po lamači 134,8 / 210,1 / 307,1 / 442,6, zbytků 175,0 / 261,6 / 373,0 / 474,9, otevřeného textu 849,6 / 1 058,0 / 1 350,8 / 1 587,8.
- kola málo: správně 11 / 11 / 20 / 21 %; návaznost po lamači 184,1 / 280,9 / 389,8 / 516,8, zbytků 181,1 / 259,8 / 366,0 / 474,1.
- → víc textu nepomůže; u dlouhých textů selhává i hledání.

### 7. 10. 01:08 · Kolo stránky jako dělení stránek do skupin (`scripts/state_groups.py`, `data/state_groups_run.txt`; FAKTA I50; hlavní relace)

- zasazené kolo, řádky rukou 2 a 3, šev uvnitř skupiny, pravým dělením: stránka po čtyřech +5,0 / +4,9 (0 / 25 % nul), náhodné rozdělení archů do čtyř +4,1 / +2,9; špatným dělením nejvýš +3,9 (stránka po dvou) a +3,7 (ruka). Řádky ruky 1: +1,2 / −0,5 a +2,5 / −0,3.
- rukopis, ruce 2 a 3, šev uvnitř skupiny, jak je psán: stránka po dvou −0,2, po čtyřech +0,3, líc a rub +0,9, arch po dvou +0,3, po čtyřech +1,7, složka +0,4, druh stránky +0,3, ruka +1,0, arch +0,3; 16 náhodných −1,6 až +1,9, střed +0,6.
- volný řez: +2,0 až +4,6 u všech dělení; samostatná slova +1,2 až +2,7, náhodná +0,9 až +6,3, střed +2,7.
- skupina sama jako stav: arch +1,9 / +1,7 / +4,0 / +5,7 / +2,3, složka +2,3 / +2,7 / +2,5 / +3,5 / +2,2; náhodná −1,2 až +2,5 a −0,1 až +2,8.
- → žádné jednoduché dělení nevyčnívá; padá slabě; ruka 1 nerozhodnuta.
- kontrola síly (`scripts/state_groups_power.py`, `data/state_groups_power_run.txt`), pravé dělení / nejvyšší ze 16 náhodných / kolik náhodných stejně vysoko, tři rozdání: stránka po čtyřech bez nul +5,5 / +2,7 / 0, +7,3 / +4,6 / 0, +5,4 / +1,8 / 0; se čtvrtinou nul +2,4 / +3,1 / 3, +2,6 / +1,5 / 0, +3,0 / +1,8 / 0; náhodné rozdělení bez nul +6,6 / +4,4 / 0, +8,1 / +4,4 / 0, +7,5 / +7,1 / 0; se čtvrtinou nul +2,0 / +3,9 / 7, +5,5 / +4,7 / 0, +3,4 / +3,0 / 0.

### 7. 10. 01:08 · Rozvrh nastavení po řádcích (`scripts/state_line_cycle.py`, `data/state_line_cycle_run.txt`; FAKTA I51; hlavní relace)

- zasazený cyklus šesti, řádky rukou 2 a 3, cyklus jako stav, délkou 2 / 3 / 4 / 5 / 6 / 7: bez nul +4,0 / +5,3 / +1,5 / +2,3 / +13,4 / +1,4; čtvrtina nul +1,8 / +5,1 / +0,9 / +3,8 / +4,1 / 0,0. S cyklem i švem: délkou 6 +5,1 / +3,0, šev uvnitř cyklu +5,5 / +1,3. Řádky ruky 1, délkou 6: +1,8 / +2,1; s cyklem i švem +1,2 / +1,2.
- rukopis, ruce 2 a 3, jak je psán, délky 2 až 7: +0,3 / −0,6 / +1,6 / +1,5 / +1,2 / +0,7; náhodná číslování −1,6 až +1,9.
- rukopis, ruka 1, délka 3 po podobách: +2,5 / +2,9 / +3,3 / +2,5 / +3,8; náhodná číslování nejvýš +2,1 / +1,3 / +1,6 / +2,4 / +1,4.
- → ruce 2 a 3: není; ruka 1: stopa cyklu tří, test bez síly.
- došetření ruky 1 (`scripts/state_line_cycle_hand1.py`, `data/state_line_cycle_hand1_run.txt`), cyklus tří po podobách: +2,3 / +3,3 / +2,6 / +3,3 / +3,4, znova +2,4 / +3,1 / +3,0 / +1,5 / +3,2; 60 náhodných číslování nejvýš +3,0 / +3,1 / +2,4 / +2,4 / +2,8, stejně vysoko 2 / 1 / 0 / 6 / 0; od odstavce +1,3 / +1,7 / +2,4 / +1,9 / +1,6; půlky stránek +0,7 +0,1 / +0,8 +0,4 / +0,8 +1,4 / +0,5 +0,2 / +0,9 +1,6; třetina stránky +2,2 / +1,9 / +1,0 / +0,5 / +0,7; bloky po třech +0,3 / +0,3 / −0,2 / +1,3 / +1,2. → nepotvrzeno.

### 7. 10. 01:31 · Hledání dělení archů bez hádání (`scripts/state_groups_search.py`, `data/state_groups_search_run.txt`; FAKTA I52; hlavní relace)

- zasazené kolo o čtyřech, řádky rukou 2 a 3, 4 skupiny, bez nul: vlastní půlka 36,4 a 36,9, druhá 10,4 a 6,2 (z 0,0 a −0,6), shoda půlek −0,04, s pravdou +0,22 (celý text), +0,09 a −0,08 (půlky). Čtvrtina nul: z +1,7 a +2,3, shoda půlek +0,27, s pravdou −0,11, +0,47 a +0,23. Bez kola: z −0,4 a +0,4, shoda −0,06.
- rukopis, 4 skupiny, z druhé půlky po podobách (dvě půlky): ruce 2 a 3 +1,1 +0,5 / 0,0 +0,1 / +0,1 +0,8 / +1,6 +0,7 / +1,0 −0,1; ruka 1 +0,1 +1,1 / +1,6 +0,5 / +0,1 +1,2 / −0,9 +2,2 / +0,4 +1,3.
- → hledání nemá sílu; kolo z textu samého najít nejde.

### 7. 10. 02:22 · Devátá recenze a opravy (`docs/pozorovani/recenze_2026-10-07.md`; hlavní relace)

- I48: sloupec `letter` korpusu se plní jen v lokusech o víc než jednom slově; pravidlo korpusu použité ručně: řádky o dvou a víc slovech 801 z 3 319, jednoslovné 10 z 29 (`data/label_first_glyph_key_run.txt`, dva nové řádky). „1 z 29“ staženo (N18).
- I47 v četnostech (vlastní přepočet): `o` po `-o` 28 z 227, čekáno 117 (ruce 2 a 3) a 28 z 227, čekáno 126 (ruka 1); `s` po `-s` 1 ze 157, čekáno 17; `y` po `-y` 166 z 1 184, čekáno 217, a 73 z 583, čekáno 182; `d` po `-d` 6 z 62, čekáno 16, a 11 ze 46, čekáno 13.
- I45: obě mezery jisté má 311 z 934 osamělých znaků uvnitř řádku (33 %) a 21 528 z 25 907 delších slov (83 %).
- I52, druhý běh s tiskem pravého dělení (jiné rozdání u textů s nulovými slovy): pravé dělení celý text 33,5 proti 17,9 ± 4,4 (+3,6) a 20,4 proti 9,7 ± 4,1 (+2,6); půlky +1,8 +1,2 a +1,7 +1,0; ruka 1 +0,1 a +0,1. Rukopis 4 skupiny: ruce 2 a 3 −1,9 až +0,7, ruka 1 −1,2 až +0,7.
- `state_kinds.planted`: nulová slova se brala z množiny v pořadí hashů, texty s nulami nebyly mezi běhy opakovatelné; seřazeno.

### 7. 10. 02:22 · Kolik textu potřebuje zkouška obou kol (`scripts/state_kinds_size.py`, `data/state_kinds_size_run.txt`; FAKTA I53; hlavní relace)

- 19 archů, šev uvnitř archu, 1× / 2× / 4× / 8×, dvě rozdání: bez nul +2,6 +0,7 / +7,1 +6,7 / +12,6 +14,1 / +18,6 +28,7; čtvrtina nul +1,1 +0,1 / +1,6 +2,1 / +5,4 +4,3 / +10,6 +14,5.
- 4 polohy: bez nul +5,1 +2,8 / +11,7 +11,4 / +27,4 +20,3 / +51,4 +45,8; čtvrtina nul +1,3 +3,1 / +6,7 +4,4 / +8,8 +17,7 / +19,0 +31,4.
- → krátké dvakrát až čtyřikrát.

### 7. 10. 02:22 · Druhý lamač (`scripts/wheel_device_solver2.py`, `data/wheel_device_solver2_run.txt`, `docs/pozorovani/lamac_kola_2.md`; FAKTA I54; agent)

- čtvrtina známá, správně při 12 / 24 / 48 tisících: latina málo 16,8 / 26,9 / 64,8 %, naplno 0,0 / 2,3 / 90,4 %; italština málo 7,9 / 47,5 / 35,4 %, naplno 0,0 / 1,2 / 80,1 %. Čtvrtina neznámá 0,0 až 5,5 %.
- kontroly: zamíchané zbytky −11,1 až +12,1; řada pozpátku 2,3 až 3,4 %.
- → zčásti; křehké; na rukopis nepuštěn.
- I45 doměřeno (`data/glyph_gaps_run.txt`, poslední blok): jen obě mezery jisté: osamělé znaky 107, zvlášť z obou stran 21 %, užší mezera medián 0,75 (dolní čtvrtina 0,62, pod polovinou 6 %), širší 1,16; slova 7 171, 29 %, 0,82 (0,65, 9 %), 1,22.
- I51 kontrola síly (`data/state_line_cycle_power_run.txt`), pravé číslování / nejvyšší ze 16 náhodných / stejně vysoko: cyklus sám bez nul +13,3 / +1,7 / 0, +11,3 / +1,3 / 0, +13,4 / +3,0 / 0; čtvrtina nul +7,7 / +3,1 / 0, +5,3 / +1,4 / 0, +3,0 / +2,0 / 0; cyklus a šev bez nul +4,5 / +2,0 / 0, +3,2 / +1,4 / 0, +2,8 / +1,3 / 0; čtvrtina nul +0,4 / +2,0 / 7, +5,7 / +1,3 / 0, +2,0 / +2,4 / 2.
- I50 druhá kontrola síly (`data/state_groups_power2_run.txt`), pravé dělení / rozsah 16 náhodných / stejně vysoko: líc a rub bez nul +9,1 / +2,8 až +6,6 / 0 a +7,6 / +2,1 až +6,2 / 0; čtvrtina nul +6,8 / +2,6 až +6,6 / 0 a +1,6 / +0,5 až +3,8 / 9; druh stránky +5,3 / −0,2 až +3,7 / 0 a +3,6 / −0,6 až +1,9 / 0; čtvrtina +2,5 / −0,6 až +2,2 / 0 a +1,6 / −0,4 až +2,0 / 2; složka +7,8 / +0,5 až +4,1 / 0 a +7,4 / +1,3 až +3,7 / 0; čtvrtina +0,9 / −0,6 až +2,5 / 11 a +1,2 / −0,9 až +1,9 / 2. Rukopis proti náhodným dělením stránek, jak je psán: stránka po dvou −0,1 (13 stejně vysoko), líc a rub +1,0 (2), stránka po čtyřech +0,2 (9), druh stránky +0,4 (12).

### 7. 10. 03:49 · Začátek slova podle zbytku a konce předchozího slova (`scripts/start_given_state.py`, `data/start_given_state_run.txt`; FAKTA I55; hlavní relace)

- ruce 2 a 3, jak je psán (19 548 dvojic): (a) 47,5 %, (c) 62,7 %, (d) 68,7 %, viděno 83,3 %; rozdané znovu (c) 62,7, (d) 61,2; pravidlo ve všech 78,0 / 94,0; v polovině 66,7 / 72,7.
- ruka 1 (8 574 dvojic): 53,5 / 68,5 / 68,8, viděno 73,7 %; rozdané znovu 68,3 / 67,3; pravidlo ve všech 75,7 / 90,5; v polovině 72,0 / 75,5.
- samostatná slova, ruce 2 a 3: 49,7 / 63,1 / 70,3; pravidlo 75,8 / 96,6; polovina 68,3 / 76,2.
- → začátek není plně daný; ruka 1 skoro vůbec.

### 7. 10. 03:51 · Koncovka podle slova bez koncovky a konce předchozího slova (`scripts/ending_given_state.py`, `data/ending_given_state_run.txt`; FAKTA I56; hlavní relace)

- ruce 2 a 3, jak je psán (18 335 dvojic): (a) 14,4 %, (b) 14,9 %, (c) 35,3 %, (d) 33,7 %; rozdané znovu 34,9 / 33,5; pravidlo ve všech 57,7 / 90,4; v polovině 42,5 / 55,5.
- ruka 1 (8 347 dvojic): 18,4 / 19,7 / 40,3 / 38,3; rozdané znovu 41,1 / 38,5; pravidlo 50,9 / 83,8.
- → předchozí slovo nepřidá nic; zbytek slova určuje třetinu.

### 7. 10. 03:55 · Který stav říká něco o začátku a koncovce (`scripts/parts_given_states.py`, `data/parts_given_states_run.txt`; FAKTA I57; hlavní relace)

- ruce 2 a 3, jak je psán, začátek (16 000 slov), se stavem / rozdané znovu / rozdíl: poslední znak 69,4 / 62,2 / +7,2; koncovka před 68,4 / 61,3 / +7,1; začátek před 63,3 / 62,3 / +1,1; místo 62,9 / 62,6 / +0,3; první znak řádku 62,1 / 61,5 / +0,6; líc a rub 63,1 / 62,9 / +0,2; stránka 63,7 / 60,3 / +3,5; arch 64,4 / 61,2 / +3,2; složka 65,6 / 62,3 / +3,3.
- koncovka (14 877 slov): poslední znak −0,3; první znak řádku +0,2; stránka 33,9 / 30,0 / +3,9; arch +1,7; složka +1,2.
- ruka 1: začátek poslední znak +2,9, stránka +1,1; koncovka stránka +3,1.
- → předchozí slovo a stránka; znak řádku nic.
- zasazená kontrola (ruce 2 a 3, začátek / koncovka, pravidlo v 10 / 25 / 50 % slov): první znak řádku +0,1 +2,2 +9,1 / 0,0 +4,2 +18,7; místo +0,5 +0,7 +5,6 / −0,1 +2,7 +13,2; poslední znak +0,2 +1,5 +4,8 / +0,3 +3,7 +16,0; stránka +0,3 +2,3 +8,3 / +0,5 +3,5 +18,8. Ruka 1, znak řádku: −0,4 +0,9 +5,3 / +0,4 +2,8 +16,1.

### 7. 10. 04:29 · Desátá recenze a opravy (`docs/pozorovani/recenze_2026-10-07_b.md`; hlavní relace)

- I57 doměřeno (`data/parts_given_states_run.txt`, nové sloupce): ruka jako stav, ruce 2 a 3, začátek +2,2 / +2,0 / +2,0 / +2,1 / +2,3. Části rozdané jen uvnitř stránky, začátek: poslední znak +5,3 / +5,4 / +10,6 / +13,7 / +7,6 (ruka 1 +1,8 / +1,6 / +4,1 / +4,2 / +2,4); první znak řádku −0,1 / −0,2 / +0,1 / −0,5 / +0,1 (ruka 1 +0,8 / +0,5 / +0,7 / +0,7 / +1,1). Koncovka, první znak řádku: 0,0 / +0,1 / −0,2 / −0,2 / +0,3 (ruka 1 +0,4 / −0,1 / −0,1 / −0,2 / −0,2).
- opraveno: I55 ruka 1 (slabší, ne nic), I45 (odstup v rozmezí kola), I53 (slova na arch), I54 (dva jednotlivé běhy), I50 a I51 (síla), I47 počty (29 z 229; 167 z 1 192; 74 z 585), řádky stránky teorie.

### 7. 10. 04:29 · Třetí lamač (`scripts/wheel_device_solver3.py`, `data/wheel_device_solver3_run.txt`, `docs/pozorovani/lamac_kola_3.md`; FAKTA I58; agent)

- čtvrtina neznámá, správně (stránky) při 12 / 24 / 48 tisících: latina málo 0,5 (26,7) / 26,9 (100) / 64,8 (100); naplno 0,0 (51,1) / 1,1 (50,6) / 5,6 (25,4); italština málo 1,2 (26,7) / 3,9 (50,6) / 35,4 (100); naplno 0,0 (26,7) / 0,4 (25,8) / 80,1 (100).
- rozptyl přes tři rozdělení řádků: 64,8 / 8,1 / 2,4; 80,1 / 83,6 / 53,1; 35,4 / 27,9 / 65,9; vážená míra na ladicím případu 44,0 / 23,3 / 27,3.
- → zčásti a nespolehlivě; na rukopis nepuštěn.

### 7. 10. 04:42 · Dosah prvního znaku řádku (`scripts/line_glyph_reach.py`, `data/line_glyph_reach_run.txt`; FAKTA I59; hlavní relace)

- ruka 1, jak je psán: všechna +0,65 (rozptyl 0,26; +2,5; 0 ze 40), druhé slovo +1,55 (0,83; +1,9; 1), třetí −0,34, čtvrté a další +0,31 (0,29; +1,1; 4). Samostatná slova: +1,02 (+3,9; 0), +1,53, +0,25, +0,12.
- zasazené pravidlo ve čtvrtině slov, ruka 1, jak je psán: všechna +0,79, čtvrté a další +1,31 (+3,4); samostatná slova +1,10 a +1,82 (+4,1).
- ruce 2 a 3, jak je psán: všechna −0,15, druhé +0,23, čtvrté a další −0,80 (−2,7; 40 ze 40).
- → řetěz přes první slovo.

### 7. 10. 04:45 · Odstup značek na kole f57v (`scripts/f57v_mark_gaps.py`, `data/f57v_mark_gaps_run.txt`; FAKTA I60; hlavní relace)

- prstenec 1 (šířka znaku 1,63°): slovo a slovo 2,00° (21), značka a slovo 2,07° (24), značka a značka 1,40° (9); užší mezera značky 0,68 (dolní čtvrtina 0,53), slova 0,90.
- prstenec 3 (2,63°): 2,83° (14), 3,37° (14), 2,25° (3); značky 0,89, slova 0,88.
- prstenec 4 (3,62°): 4,85° (4), 3,68° (6), 2,95° (25). Prstenec 2 (2,37°): značka a značka 2,15° (60).
- → značky stojí jako slova; odstup neodliší.

### 7. 10. 05:14 · Jedenáctá recenze a opravy (`docs/pozorovani/recenze_2026-10-07_c.md`; hlavní relace)

- I59 druhý běh (`data/line_glyph_reach_run.txt`; první `_run_first.txt`), ruka 1, všechna slova, drží se stránka: +0,65 (0,26; +2,5; 0) / +0,51 (+2,4; 0) / +0,68 (+2,6; 0) / +0,72 (+2,8; 0) / +0,94 (+3,2; 0); drží se stránka a šev: +0,42 (+2,9; 0) / +0,37 (+2,5; 0) / +0,43 (+1,9; 3) / +0,15 (+1,0; 10) / +0,54 (+3,3; 0); druhé slovo, drží se stránka a místo: +0,08 / +0,29 / +0,06 / +0,09 / −0,41. Zasazené pravidlo ve čtvrtině slov, všechna slova: ruka 1 +0,27 (+0,9) a +0,89 (+3,4); ruce 2 a 3 +2,12 (+7,6) a +3,23 (+11,1). Ruce 2 a 3 rukopis: −0,06 / −0,11 / −0,42 / −0,53 / +0,09.
- I60 druhý běh (`data/f57v_mark_gaps_run.txt`; první `_run_first.txt`): prstenec 2 má 68 značek, mezera 2,10° (0,65 šířky); prstenec 3 má 11 značek a 20 slov, slovo a slovo 2,83° (12), značka a slovo 3,37° (16). Užší mezera, prstenec 1: značky 0,68, slova o 2 a 3 znacích 0,70 (12), o 4 a víc 0,95 (21); prstenec 3: 0,90 / 0,88 (5) / 0,88 (15).
- → I59 otevřené u ruky 1; I60 zúženo; I58 zúženo.

### 7. 10. 19:13 · Kolo a přepis prstenců na stránce teorie (`scripts/theory_page_figures.py`, `data/theory_page_figures_run.txt`; hlavní relace)

- `images/teorie/f57v_kolo_sken.jpg` (výřez skenu kolem středu, 1 100 bodů), `images/teorie/f57v_kolo_prepis.svg` (vrstvy otočného kola v jednom nákresu).
- prstenec 4 pod prstencem 2: položka jde pod znak, jehož střed je jejímu středu nejblíž; prstence 1 a 3 po čtvrtinách řady, položka začínající do 4° před čtvrtinou patří k ní.
- čtení RemoteFox: prstence 1 a 3 jsou sada pravidel přepisu, `dairal` je začátek; neměřeno.
- oprava `data/f57v_prstence.tsv`, prstenec 1, položky 10 až 12 (našel RemoteFox na obrázku s latinkou): koncový háček slova `soefchees` (6,0° až 8,25°) byl veden jako značka `l` a obě značky `l` a `g` dohromady jako `g`. Nově `soefchees` 357,75 až 8,40; `l` 9,45 až 11,10; `g` 11,60 až 13,90. I60 se pohnulo o setinu (šířky 1,26 a 0,85 znaku místo 1,27 a 0,86), mediány mezer stejné. Kontrola všech 188 položek proti inkoustu: u 184 padá hranice do mezery.

## 7. 10. 2026 večer a noc na 8. 10.: grafické vztahy v kole, znak `v`, slova kola

Večer s RemoteFox nad stránkou analýzy kola. Chtěl obrázky místo tabulek: co k sobě na kole patří, spojit čarou. Z obrázků vypadly čtyři věci, které jsme nehledali: že čára na začátku je nakreslená a je to přímka mimo střed, že `v` je znak kola, že čáry od `d` skrz nápisy středu se sejdou, a že `dairal` má podobu ze začátku řádku. Střed čte jako přechodový graf. Tabulky úhlů nechal ze stránky smazat („máme oči“); čísla jsou tady, ve spisu a ve výpisech. Nic z toho nemá zasazenou kontrolu ani recenzi.

### 8. 10. 01:17 · Stejná slova a slova v delších slovech (`scripts/theory_page_figures.py`, `scripts/f57v_contained_words.py`; hlavní relace a agent)

- na kole se opakuje 6 slov, každé dvakrát: `ar` (prstenec 1 340°, prstenec 4 90°), `otey` (1: 117°, 3: 321°), `dal` (1: 179°, 3: 227°), `okal` (1: 236° a 244°), `daiin` (3: 310° a 248°), `aiin` (3: 260°, 4: 343°).
- slova středu ani `dairal` se v prstencích neopakují; ve třetím prstenci leží všech pět výskytů opakovaných slov na 103° u jeho začátku.
- slova uvnitř delších slov: 8 krátkých, 37 dvojic, bez `ar` 21; `ar` v 16 slovech, `dar` v 6.
- → řetězy `ar` → `dar` → `kedar` → `dkedar`, `dar` → `daram` → `otodaram`, `aiin` → `daiin` → `chedaiin`; proti náhodě neměřeno.

### 8. 10. 01:17 · Čtvrtiny, čára na začátku, loukotě, čáry skrz nápisy (`scripts/f57v_quarters.py`, `data/f57v_quarters_run.txt`; FAKTA I62, I63; hlavní relace)

- hranice čtvrtin (středy mezer řady) 304,3° / 44,7° / 134,1° / 219,1°; mezery 8,6° / 3,1° / 2,2° / 1,4°; šířky 100,4° / 89,4° / 85,0° / 85,1°.
- tahy přes pás na začátku: prstenec 1 asi 307°, prstenec 2 dvojitá čárka asi 304°, prstenec 3 z 303° na 301°, prstenec 4 nic (tečka na 296°); na hranicích 2 až 4 nic.
- přímka šesti konci tahů: míjí střed o 179 bodů (nejblíž na 226°), směr 135,9°, odchylky 4, 10, 20, 2, 3, 5 bodů; středy pásů protíná na 306,7° / 304,7° / 301,6° / 297,4°; směr tahů 132° / 124° / 135°.
- první běh: napsala jsem „není to jedna přímka“ a první hranici kreslila jako paprsek od středu; RemoteFox si všiml, že nesedí na sken.
- loukotě (68): na značku / na slovo / do mezery: prstenec 1 9 / 40 / 19, prstenec 3 9 / 37 / 22, prstenec 4 24 / 21 / 23; týž znak jako v řadě jen ve 4. prstenci třikrát (`l`, `r`, `d`); stejná položka pod stejným místem ve dvou čtvrtinách 0×.
- čáry ze středu středem nápisů 57,2° / 134,6° / 225,5° / 327,2° (`aralarar` a `ocfhor okear` na 3. místo řady, `okeely` na hranici 2|3, `arkaldy` mezi 4. a 5. místo); osy nápisů míjejí střed o 5 / 23 / 45 / 45 bodů.
- čáry od místa řady skrz nápis téže čtvrtiny: místo 3 (`d`) 1, 1, 1, 2 body; místo 2 23, 24, 20, 20; místo 4 24, 23, 21, 19; místo 17 213, 202, 163, 229.
- přímky dvojicí protějších nápisů 89,8°, kříží se 30 bodů od středu; přímky protějšími stejnými znaky řady 85,8° až 89,8°, kříží se 55 až 108 bodů pod středem.
- → čára je nakreslená a je to přímka mimo střed; čáry od `d` se sejdou, ale je to konstrukce bez kontroly.

### 8. 10. 01:17 · Znak `v` a kandidáti místo `vor` (`scripts/theory_page_figures.py`, `data/theory_page_figures_run.txt`; FAKTA I61; hlavní relace)

- `v` v přepisu 15×: f57v 14×, f3r 1× (f3r.9 `vor`).
- podoba A, celkem / po slově na `-o` (čekáno): `vor` 1 / 1 (0,1), `ror` 1 / 1 (0,1), `lor` 4 / 0 (0,2), `sor` 20 / 0 (1,2).
- čáry ze středu: `v` u 169 na 358,0° / 91,4° / 181,9° / 261,8°; značky `v` na 309,1°, 333,4°, 196,3°, 174,8°, 294,0°, 307,1°.
- číslované znaky mimo řadu: 170 ve 4. prstenci na 2,0° (pod `t`), 171 ve 4. na 79,7° (pod `m`), 172 ve 3. na 235,2° (pod `v`).
- čtvrtý prstenec po čtvrtinách: 12 / 11 / 6 / 6 položek, 14 / 12 / 18 / 15 znaků; devátý znak řady: jedna smyčka v 1. a 2. čtvrtině, dvě ve 3. a 4.
- → `v` je pátý znak, který je jen na kole; spis měl „dvanáctkrát“.

### 8. 10. 01:17 · Slova kola v ostatní knize, `dairal` (`scripts/f57v_words.py`, `data/f57v_words_run.txt`; FAKTA I64 až I66; hlavní relace)

- 60 různých slov kola: 24 jen tady, 11 jinde nejvýš 5×, 25 častěji.
- `dairal`: f66r.68 (10. z 12), f67v1.27 (3. ze 3, paprsek), f86v6.36 a f115v.39 (první v řádku); odstavec nezačíná žádný.
- první v řádku: `air` 0 / 64, `dair` 26 / 93, `sair` 12 / 26, `airal` 0 / 2, `dairal` 2 / 3; všechna slova 12 %.
- vzácná slova kola (17, nejvýš 20× jinde, 0,26 % textu): f68v1 5 (čekáno 0,3), f85r2 4 (0,4), f70v1 3 (0,2), f73r 3 (0,3), f70v2 3 (0,3), f68r1 2 (0,2); f66r 3 (0,9).
- snímek pro f86v6 určen podle odstavců (12, 7, 10, 16 řádků): pravá stránka `c_85r_part_86v_part_part_of_85_86_foldout.jpg`; levá textová stránka `c_86v_part…` je f86v5 (6, 5, 6, 8, 14).
- → hypotéza 2 nerozhodnuta: slovo u kola má podobu ze začátku řádku; shluk na stránkách s kruhy může být věc druhu textu.

### 8. 10. 01:17 · Stránka analýzy kola a build (`remotefox_analyza_kola.md`, `scripts/build_site.py`; hlavní relace)

- nové kapitoly: Slova kola, Přechodový graf středu, Grafické vztahy v kole; oddíl o pěti znacích místo čtyř; f66r na konci.
- build: `[toggle] popisek` sbalí oddíl nebo zbytek rámečku, odkaz na kotvu uvnitř ho rozbalí; `> ?? ` je zelený rámeček hypotézy.
- ze stránky smazáno na přání RemoteFox: tabulka hranic čtvrtin, tabulka tahů a přímky, co hranice protínají, ruce postav po úhlech, tabulka poloh nápisů; všechno je ve spisu `remotefox_analyza_kola_pokusy.md` a ve výpisu `data/f57v_quarters_run.txt`.
- → stránka analýzy je čtecí; čísla patří sem, do spisu a do FAKTA.

### 8. 10. 01:36 · Hypotéza 1: prstence 1 a 3 jako jeden text čtený od třetího (`scripts/f57v_ring_order.py`, `data/f57v_ring_order_run.txt`; FAKTA I67; hlavní relace)

- mezera na spoji prstenců 1 / 2 / 3 / 4: 2,1° / 8,6° / 10,1° / 10,5°; střední mezera jinde 2,0° / 2,0° / 3,0° / 3,2°; největší jinde 4,5° / 4,2° / 5,2° / 6,3°.
- šířka písmene (slova o 3+ písmenech, body skenu) po čtvrtinách od začátku: 1. prstenec 25,5 / 29,5 / 29,3 / 33,2, korelace s místem 0,50 (0,4 %); 3. prstenec 26,3 / 29,8 / 30,3 / 29,3, korelace 0,34 (8,2 %).
- řada sedmnácti, čtyři opakování: 94,6° / 86,8° / 83,2° / 80,2°, mezery před nimi 8,6° / 3,1° / 2,2° / 1,4°.
- spoj: 1. prstenec `sher saiin` | `v sa`, 3. prstenec `daro v` | `daiin otey`; ze 1 643 začátků: konec 3. = začátek 1. ve 22, konec 1. skoro jako začátek 3. ve 14, obojí v 1.
- `v` u spoje: 1. prstenec první položka (4 z 53 začátků), 3. poslední (2 z 31), 4. druhá (4 z 35); naráz 0,06 %.
- mezery kolem `v`: 1. prstenec 1,6° k `sa`, 2,1° přes čáru k `saiin`; 3. prstenec 3,3° k `daro`, 10,1° přes čáru k `daiin`.
- společné věci a o kolik stojí vedle: `s y` 4,2°, `o d` 6,4°, `v` 15,2°, `dal` 48,4°, `sh` 144,2°, `otey` 155,8°; do 5° / 10° / 15° / 20° jich je 1 / 2 / 2 / 3, při pootočení tolik nebo víc v 16,7 / 5,1 / 8,3 / 5,1 % poloh.
- značky 3. prstence se značkou 1. na paprsku: 2 z 10, při pootočení 3,6; značky proti slovu na paprsku ve druhém prstenci: 2 z 9 (při pootočení 1,2) a 0 ze 7 (0,5).
- první běh: práh „do 6°“ zvolený od oka padl těsně pod `o d` (6,4°) a dal 1 ze 6; nahrazeno řadou čtyř vzdáleností. Rovnoběžnost prstenců, kterou jsem čekala, nevyšla.
- RemoteFox nad čísly: „to V je, že to skočilo seshora, nebo naopak, a spojuje to saiin a daiin“.
- → spoj prstence váže, směr čtení nerozhodnut (`v` stojí těsně u konce třetího a začátku prvního), „nevešel se“ nesedí; jiné kruhové stránky neměřeny.

### 8. 10. 02:12 · Hypotéza 4: dva příklady přepisovacího pravidla (`scripts/f57v_rewrite_rule.py`, `data/f57v_rewrite_rule_run.txt`; FAKTA I68; hlavní relace)

- kolo: 22 skupin značek v prstencích 1 a 3, z toho 15 o dvou a více značkách; slovo za skupinou začíná první značkou 2 (rozdání 1,64; 50,5 %), končí poslední 2 (1,09; 30,1 %), končí oběma v pořadí 1 (0,28), obráceně 1 (0,09), celý rám 2 (0,14; 0,51 %).
- slovo před skupinou: začíná první značkou 1 (1,28), končí poslední 3 (1,32; 13,4 %): `defo` `f o`, `yty` `s y`, `okal` `d o l`; celý rám 0.
- kniha, slova o 4+ glyfech, první glyf jeden z posledních dvou, vidět / rozdání / odchylek: jak je psán 2090 / 2204 / −4,1; očištěný 1937 / 1991 / −1,9; opatrný řez 1485 / 1560 / −3,1; volný řez 1646 / 1699 / −2,1; samostatná slova 1631 / 1706 / −3,3; bucket 2141 / 2202 / −2,2.
- `o…od` / `l…ol` vidět (rozdání): jak je psán 21 (28,8) / 37 (80,1); opatrný řez 30 (33,6) / 4 (7,5); volný řez 58 (71,2) / 10 (11,7); samostatná slova 18 (22,4) / 4 (48,5); bucket 23 (31,2) / 47 (85,1).
- společné středy obou rámů, jak jsou / sloučené volné tvary: jak je psán 3 z 16 a 20 (22 % dvojic rámů sdílí tolik) / 6 z 12 a 18 (2 %); očištěný stejně; bucket 2 (35 %) / 5 (8 %); opatrný řez 1 / 1; volný řez 0 / 0; samostatná slova 0 / 1.
- slova v textu, jak je psán, sloučené tvary: `okod` 4, `okeod` 3, `okchod` 3, `okeeod` 2 (psáno `oteeod`); `lcheol` 9, `lkeol` 5, `lchol` 4, `lkol` 3, `lkeeol` 2.
- dva volné znaky před slovem, dvojic / celý rám (rozdání): 64 / 0 (0,7), 64 / 0 (0,7), 187 / 1 (2,2), 191 / 1 (2,3), 251 / 0 (1,1), 12 / 0 (0,0).
- první běh neměl srovnání středů mezi dvojicemi rámů ani sloučení `k`/`t`; přidáno po tom, co výpis ukázal `oteeod` vedle `lkeeol`.
- předpověď: rám jen u dvou položek ano; pod 1 % ano (0,51 %); v knize ne víc než náhodou ano; „nesdílejí skoro žádný střed“ ne.
- → dva příklady nejsou náhoda a jsou jediné; v knize mají dvojčata kolem středů s vysokým znakem; obecné pravidlo to není.

### 8. 10. 02:22 · Hypotéza 3: čtení prstenců 1 a 3 zprava doleva (`scripts/f57v_reading_direction.py`, `data/f57v_reading_direction_run.txt`; FAKTA I69; agent, zapsala hlavní relace)

- písmena pozpátku, 48 slov, text, jak je psán, popředu / pozpátku: stojí v odstavcích 35 / 4, koncovka 36 / 3, platný tvar 31 / 1, slovo vzorce 30 / 6; pravděpodobnější popředu 43 ze 48, +18,36 bitu na slovo; prstenec 1 25 z 30 (+15,95), prstenec 3 18 z 18 (+22,38).
- kontrola čtení 1: 2 000 vzorků stejně dlouhých slov z kruhů, paprsků a popisků jiných stránek; směr poznán ve 100,0 % ve všech šesti podobách; nejpřísnější párování (délka a jestli slovo stojí v textu): medián +18,44 bitu (+16,06 až +20,93), kolo má tolik nebo méně než 47,6 % vzorků.
- položky proti směru, oba prstence, šest podob, po směru / proti směru / rozdíl / při novém rozdání: slova vedle sebe (26 švů) −0,20 až −0,02 / −0,37 až −0,27 / +0,17 až +0,26 / 27,0 až 55,1 %; všechny dvojice slov (45 až 46) −0,07 až +0,06 / −0,55 až −0,34 / +0,37 až +0,48 / 1,4 až 3,5 %.
- kontrola čtení 2: směr poznán v 86,5 až 99,2 % vzorků; text čtený pozpátku s rozdílem jako kolo nebo větším 0,0 až 1,6 %; na zamíchaném textu „poznáno“ 45,1 až 58,3 %.
- předpověď agenta: čtení 1 vyšlo; u čtení 2 čekal nerozhodnuto a kontrolu na 60 až 80 %, vyšla silnější.
- po prvním běhu přidáno: dělení švů na vedle sebe a přes značky, kontrola na zamíchaném textu, tabulka, jestli rozdíl nese pár švů.
- → zprava doleva ne; pořadí po směru samo je slabé, nesou ho dvojice slov přes skupinu značek.

### 8. 10. 02:47 · Obrázek f66r se čtením nad slovy (`scripts/f66r_figure.py`, `data/f66r_figure_run.txt`; hlavní relace)

- sken 2793 × 3707 bodů; svislé polohy 15 slov, 34 znaků a 32 řádků z `data/f66r_sloupce.tsv`; vodorovné polohy slov z inkoustu.
- první běh (pevný práh tmavosti 125, největší mezery jako hranice slov): nejužší vzatá mezera skoro stejná jako nejširší mezera uvnitř slova, popisky místy nad cizím slovem.
- co bylo špatně a jak se to spravilo: řádky doprava klesají a prohýbají se (pás se středí na těžiště inkoustu); pravé konce řádků 9 až 15 jsou vybledlé (práh podle okolního pergamenu, pro sledování a mezery citlivější); krátké řádky se chytaly inkoustu sousedů (sklon jen z prvních 700 bodů, vyhlazený přes sousední řádky); nejisté mezery jsou stejně široké jako jisté (zarovnání podle očekávané šířky slov).
- kontrola řádku f66r.58 proti holému skenu: slova stojí na 390–675, 720–875, 905–1010, 1040–1170, 1230–1400, 1440–1580, 1615–1710, 1740–1865, 1900–2010, 2030–2145; popisky po opravě nad nimi.
- sloupec slov čteme `sals` a `qor` (přepis `[r:s]als`, `qo[r:n]`).
- → obrázek je v kapitole o f66r; slovo po slovu ho neprošel druhý čtenář.

### 8. 10. 04:29 · List f66r proti kolu: hledání v polích (`scripts/f66r_wheel_match.py`, `data/f66r_wheel_match_run.txt`; FAKTA I70, I71; hlavní relace)

- noc na 8. 10. od půl čtvrté: RemoteFox nad obrázkem a přepisem f66r; „nalevo slovo, napravo dvě nebo tři varianty“, „najebat všechno do polí a posouvat“.
- 388 porovnání (14 polí z kola × 7 polí z listu × kroky +1, −1, +2, −2, bez prázdných): pod 5 % je 12 (čekáno 19), pod 1 % jsou 3 (čekáno 4).
- nejvzácnější: 4. prstenec (35 položek) × slova sloupce (15), krok −1, od položky 16: 8 shod (přeházení 4,4); všechny prstence za sebou × slova sloupce 8 (4,6; totéž místo); 4. prstenec jen znaky (28) × znaky sloupce (34), krok −1, od 0: 8 (5,1; 0,5 %).
- slova sloupce proti 4. prstenci s 50 000 přeházeními: 8 z 15, 4,5, 0,026 %; po směru 5 z 15 (43,5 %).
- položky proti slovům: `r` 70° `rary`, `l` 62° `sals`, `x` 55° `qor`, `k` 47° `dary`, `l` 38° `ykeol`, `y` 32° `saly`, `s` 24° `salf`, `f` 17° `fary`, `c` 10° `qotesy`, 170 2° `ykaly`, `d` 355° `doly`, `aiin` 343° `saiin`, `m` 330° `qokal`, `r` 323° `qolsa`, `l` 315° `raral`.
- jiná čtení: `r`≡`s` 8 (5,2; 0,26 %); `l` 315° jako `x` 7 (0,52 %); druhá čtení přepisu 7 (0,20 %); `rals` 8 (0,05 %); `qon` 8 (0,01 %).
- znak prstence + střed + znak ze sloupce: `rary` r·ar·y, `salf` s·al·f, `fary` f·ar·y; 3 ze 4 slov, která svou položkou začínají (rozdání 1,00; 4,04 %).
- znaky vedle slova proti kolu u položky: 1. prstenec 0 (1,9), 3. prstenec 1 (1,5), řada 3 (2,4).
- sloupec znaků × 4. prstenec proti směru: 8 z 34 (5,0; 0,8 %); nejdelší společný kus `s f c` (14,1 %), s číslovanými znaky jako jedním `s f c 172` (1,1 %).
- rychlé počty bez skriptu: nejdelší společná podposloupnost sloupce znaků s prstenci 13 až 98 %; 15 skupin značek × 15 slov nejlíp 5 %; první glyfy položek na paprsku 9 z 33 (8,9); pootočení řady −47° až +40° bez řádu; řádky se stejným znakem 0,469 proti 0,494; šablona podle místa v řádku 0,237 proti 0,226 ± 0,003; slova na řádek 8,81 ± 0,98, náhodné naplnění 0,98, f66r 43. ze 71 stránek; slova v řádku pod znakem jím začínají 10,0 % proti 5,3 %.
- tvary na skenech: `169v` jsou dva znaky (RemoteFox); 3. prstenec na 173° až 179° je `v` a smyčka ze 169, zrcadlově a bez patky; 169 na f66r bez `v`, s tečkou jako 170; 195 na f66r je vidlička jako 172; `sh` samostatně jen 1. prstenec 55° a 3. prstenec 199°.
- → první vazba listu na kolo, která má tvar: sloupec slov po čtvrtém prstenci pozpátku; stopa, ne důkaz.

### 8. 10. 05:27 · Kalibrace a recenze shody sloupce slov se čtvrtým prstencem (`scripts/f66r_match_calibration.py`, `data/f66r_match_calibration_run.txt`, `docs/pozorovani/spojeni_kalibrace.md`; FAKTA I70; agent, zapsala hlavní relace)

- laťka: nejvzácnější porovnání skutečného listu 0,0307 % (123 ze 400 000 přeházení); krát 388 by bylo 11,9 %.
- náhodný list proti kolu, 300 běhů: nejvzácnější aspoň jako u f66r 13 (4,3 %; 2,5 až 7,3 %), medián nejvzácnějšího 0,49 %, sloupec slov aspoň 8 z 15 v 17 (5,7 %).
- skutečný sloupec slov v náhodném pořadí 13 ze 4000 (0,3 %); v jiné abecedě 15 ze 3000 (0,5 %); skutečný list proti čtvrtému prstenci v náhodném pořadí 3 ze 300 (1,0 %); proti kruhům jiných stránek 1 z 23.
- zasazená shoda u 4 / 6 / 8 / 10 slov z 15: na prvním místě hledání v 5 / 34 / 94 / 100 % z 80 listů.
- jiná čtení: oba háčky `s` 7 z 15 (0,770 %), oba `r` 7 z 15 (0,477 %), `r`≡`s` na kole i na listu 8 z 15 (0,228 %); jen začátky 4 z 15 (11,563 %), jen konce 4 z 15 (34,647 %).
- hlavní relace nad výřezy: háčky čtvrtého prstence na 323°, 24°, 70°, 137° a 282° jsou jeden tvar, stejný jako `r` v řadě; `r` na 106° je čárka s tečkou; `s` v prvním prstenci (98°) má dole bříško.
- recenze: chyba v kódu nenalezena; první dvě nejvzácnější porovnání jsou totéž zarovnání; společný kus sloupce znaků má na prstenci 170, ne 172.
- → I70 z „stopa, asi 10 %“ na „na úrovni náhody“; opraveno ve spisu, ve FAKTA a na stránce analýzy.

### 8. 10. 05:36 · Co dělá znak před řádkem s textem řádku: f66r a f49v (`scripts/f66r_line_parts.py`, `data/f66r_line_parts_run.txt`, `docs/pozorovani/spojeni_radky.md`; FAKTA I72; agent, zapsala hlavní relace)

- 147 měr na textu, jak je psán: pod 5 % 12 (náhodou asi 7,4), pod 1 % 1 (asi 1,5); nejvzácnější 0,96 % (stejný posun jádra u společných znaků obou listů, táhne znak `s`).
- slova končící položkou 4. prstence svého bloku: 16 proti 27,7 (3,7 %); přes podoby 16 / 27,3, 23 / 34,4, 22 / 34,1, 21 / 33,3, 16 / 27,8, 13 / 24,7; bez položky `y` 12 proti 17,4 (15,5 %).
- dvojice slov se stejným jádrem ve dvou řádcích téhož znaku: f66r 50 proti 79,4 (1,3 % zdola), f49v 70 proti 42,8 (0,96 % shora).
- slova končící znakem svého řádku: f66r 18 proti 25,2 (6,6 %); slova v řádku pod znakem jím začínají: f66r 25 proti 15,6 (3,4 %), f49v 0 proti 3,5 (1,7 % zdola).
- kontrola: plné pravidlo u znaku se čtyřmi řádky 97 až 100 %, v polovině slov 24 až 74 %; znak přidaný před čtvrtinu slov 100 %; znak s jedním řádkem nikdy; prázdné běhy 1 až 8 %.
- první běh: jedna míra řadila pozorovanou tabulku nefér, prázdné běhy „viděly pravidlo“ v 65 % a 38 %; opraveno, výpis uložen jako `_run_first.txt`.
- → tabulka „znak → co se stane“ nevychází; rychlý počet „11 proti 23“ se potvrdil jako 16 proti 27,7, ale stojí na zarovnání z I70.

### 8. 10. 05:43 · Čtvrtiny kola a nápisy středu (`scripts/f57v_quarter_words.py`, `data/f57v_quarter_words_run.txt`; FAKTA I73; hlavní relace)

- 119 položek prstenců 1, 3 a 4 po čtvrtinách (55 slov, 64 značek); sedm rysů, nerovnost tabulky proti 5 000 rozdáním uvnitř prstenců.
- slovo nebo značka 5,2 (rozdání 3,0; 15,6 %); první glyf 48,5 (40,8; 8,4 %); poslední glyf 28,5 (26,7; 34,8 %); začátek 15,3 (15,7; 48,8 %); koncovka 50,8 (38,1; 3,7 %); délka 3,0 (6,7; 84,4 %); znak značky 66,1 (70,8; 73,1 %).
- nejvíc vybočuje první čtvrtina: slova bez koncovky 8 z 12 (čekáno 3,1), začíná na `s` 4 ze 6, končí na `s` 5 z 8.
- nápisy po kruhu, podoba: `otodaram`–`olkeedal` 0,25, `oparairdly`–`otardaly` 0,50 (součet protějších 0,75; jiná spárování 0,68 a 0,57); po paprsku protější 0,51 (jiná 0,60 a 0,11).
- nápis proti slovům svých čtvrtin a zbylých dvou: svým podobnější 3 z 8.
- → hypotéza 8 změřena, nic.

### 8. 10. 06:13 · Přechody v textu jednoho písaře vedle kola (`scripts/scribe_transitions.py`, `data/scribe_transitions_run.txt`, `docs/pozorovani/spojeni_prechody.md`, `images/spojeni/`; FAKTA I74; agent, zapsala hlavní relace)

- text: odstavce rukou 1 (8 646 slov), 2 (9 277), 3 (8 613) a 5 (476) bez f57v, f66r a bez prvního řádku odstavce; podoby „jak je psán“ a „samostatná slova“.
- vazby: začátek a jádro 0,595 bitu; šev ruky 1 0,149, ruky 2 0,270; po řezu šev ruky 1 0,172; jader ruky 1 1 069, po řezu 503.
- úhlopříčka, šev ruky 1: řada 20,5 % přebytku na nejlepší posunuté úhlopříčce, náhodné pořadí 21,7 % (54,6 %); čtvrtý prstenec 7,7 % proti 8,6 % (64,8 %); nejvzácnější ze 64 kombinací 11,8 %.
- pás jednoho místa kolem úhlopříčky ve čtvrtém prstenci: ruka 2 14,7 % proti 7,2 % (3,5 %), ruka 3 5,1 %, ruka 5 2,4 %, ruka 1 45 %.
- zasazené „o čtyři místa dál“: u řady odlišeno od pětiny dvojic (4,4 %), u čtvrtého prstence ani při polovině (9,5 až 14 %).
- dvojice značek uvnitř slov ruky 1: `od` 712 / 231, `ol` 1 586 / 460, `ar` 400 / 146, `ok` 1 080 / 349; šev `o`→`l` 39 / 4,1, `o`→`k` 70 / 23,8.
- → hypotéza 7: podklad k dívání hotový; posun po kole o stálý počet míst v přechodech vidět není (slabé).

### 8. 10. 06:32 · Šev jako pootočení prstenců skutečného kola (`scripts/wheel_rotation_search.py`, `data/wheel_rotation_search_run.txt`, `data/wheel_rotation_search_within_run.txt`, `docs/pozorovani/spojeni_otaceni.md`; FAKTA I75; agent, zapsala hlavní relace)

- 22 594 pravidel krát vztahů, 30 textů (ruce 1+2+3, 1, 2, 3, 5 × šest podob), 35 řádků, 1 050 políček; nula 200 kol se znaky rozdanými znovu (2 000 na doměření dvou řádků); druhý výpis s rozdáním jen mezi místy téhož druhu.
- pod 5 %: 61 políček z 1 050, u zamíchaných kol 51,4 (25,5 %).
- kontrola na textu ruky 3: krok po řadě +5 od 13 % slov (1,0 / 2,5 %), při 7 % na hraně; dva prstence proti sobě o 40° až od 37 % (při 26 % 27 / 23,5 %); stav = první znak řádku od 1,4 %; zarovnání, které vydrží, od 1,6 %.
- stopa 1: stav = poslední znak slova o dvě zpět, čtení po místech řady: 2 / 3 zamíchaná kola z 2 000 (0,10 / 0,15 %); bez ruky 5 1,55 / 1,85 %; posuny +2 dohromady, ruka 1 +13 až +15, ruka 2 +10 a +11, ruka 5 +8.
- stopa 2: 4. prstenec, krok +2, ruka 1: 908 zásahů proti 582,8 na 7 396 švech (`l`→`d` 335 / 225,2; `y`→`k` 215 / 120,1; `y`→`t` 105 / 54,2; `o`→`l` 39 / 5,3; `r`→`a` 57 / 27,1; `s`→`o` 87 / 60,6); zamíchaná kola 1,65 / 2,40 %; ruka 3 krok +2 756 / 443,0 (`r`→`a` 355 / 121,0).
- stopa 2 mimo text hledání (hlavní relace, rychlý počet): 1. prstenec kola všechny položky po směru 11 z 51 (přeházení 7,2; 7,0 %), proti směru 4 (95 %); 3. prstenec 6 z 26 oběma směry (4,1; 21 %); řádky f66r 19 z 219 (19,3; 59 %).
- f66r „dva znaky vedle slova proti sobě“: 7 slov ze 14 (rozdání 4,2; 3,6 / 2,5 %); další dvě zkoušky 96 % a 94 %.
- naprázdno: dva prstence proti sobě 77 %, první znak řádku jako stav 12 až 65 %, znak sloupce 3 řádky z 56 pod 5 %.
- → šev není krok po prstenci skutečného kola (do 7 až 13 % slov); dva prstence proti sobě zůstávají otevřené pod 37 %.

### 8. 10. 06:37 · Dvojice značek z kola a skupiny znaků z f66r v textu po rukou (`scripts/mark_pairs_in_text.py`, `data/mark_pairs_in_text_run.txt`, `data/mark_pairs_in_text_run_first.txt`, `docs/pozorovani/spojeni_dvojice.md`; FAKTA I76; agent, zapsala hlavní relace)

- text bez f57v a f66r, šest podob: ruka 1 10 246 až 12 153 slov, ruka 2 10 633 až 13 126, ruka 3 11 591 až 14 774, ruka 5 569 až 723, celý 34 100 až 42 031; dvojic kola k měření 10 až 11 z 12, f66r 8 z 8.
- 56 měr, 5 951 políček, 1 288 rodin (1 120 „skupina × míra × ruka × (hladina, rozptyl)“ a 168 „dvě ruce × míra“); nejmenší p 0,001.
- vedle sebe ve slově, psané pořadí: ruka 1 0,74 až 0,79 (p 0,004 až 0,036), ruka 2 0,74 až 0,77 (0,011 až 0,031), ruka 3 0,70 až 0,75 (0,018 až 0,068), ruka 5 0,66 až 0,80, celý text 0,68 až 0,76 (0,017 až 0,091); rodiny, které drží v aspoň pěti podobách: 3 z 560, všechny tahle míra (medián p 0,017 / 0,015 / 0,021).
- ruka 1, jak je psán: `ol` 1 970 / 572,1; `ok` 1 169 / 384,5; `od` 886 / 300,8; `ar` 504 / 177,4; `ly` 89 / 67,6; `sy` 54 / 45,0; `do` 243 / 538,5; `lo` 97 / 122,4.
- poslední dva znaky slova 0,63 až 0,79, první dva 0,73 až 0,81 (ruka 1; přidáno po prvním běhu); šev 0,66 až 0,73 (0,077 až 0,183); záměna kdekoli 0,39 až 0,45; oblek 0,32 až 0,51; `o…od` 14 / 14,0, `l…ol` 5 / 4,9.
- ruka proti ruce: 1 − 2 −0,02 až +0,05 (0,598 až 0,814), 1 − 3 +0,04 až +0,10 (0,279 až 0,786); políček pod 0,05: 2, 7 a 1 (ruka 2 − ruka 3).
- f66r, záměna kdekoli: ruka 1 0,64 až 0,69, ruka 2 0,66 až 0,76, ruka 3 0,68 až 0,74 (medián p 0,025), celý text 0,68 až 0,77 (0,009 až 0,088); `d s` 279 / 88,0 společných rámů, `r t` 124 / 86,4, `y o` 512 / 710,8 (3. z 15).
- kontrola: falešná kola 4,7 % (libovolné znaky) a 6,4 % (podobné) políček pod 0,05; zasazené „koncové a piš b“ v pětině řádků: kolo 0,36 → 0,55, všude 0,42; „a piš b kdekoli“ všude 0,78 (0,005); oblek v každém řádku 0,73 (0,042).
- → dvojice kola jsou v textu sousedé uvnitř slov u všech rukou; nic nepřežije násobení; záporné výsledky u záměny, obleku a měr podle místa jsou slabé.

### 8. 10. 06:48 · Sloupce f66r mezi sebou, bez řádků textu (`scripts/f66r_column_alone.py`, `data/f66r_column_alone_run.txt`; FAKTA I77)

- nula: skupiny znaků rozdané znovu mezi 15 slov, 20 000krát; u pořadí sloupec přeházený.
- varianty: znak před slovem 4 tvary (2,3; 19,1 %), za slovem 1 (1,1; 69,7 %), místo prvního glyfu 9 (8,5; 48,5 %), místo posledního 4 (5,1; 83,5 %), místo glyfu, který je znakem skupiny, 1 (1,9; 89,1 %); cokoli 19 (17,1; 31,9 %), slov 10 (9,0; 33,8 %). Nejčastější tvary: `qokar` 157×, `qotedy` 88×, `dor` 64×.
- běžící text: šev slov pod sebou −2,27 / −1,02 (71,8 %); znaky jako glyfy ve slově −14,40 / −20,60 (24,9 %); znaky jako šev −1,78 / −1,09 (60,1 %); znak slova a první glyf −0,61 / −0,57 (49,1 %); poslední glyf a znak pod ním −0,50 / −0,78 (45,3 %). První verze vyhlazení (jedna ke každému počtu) dala u posledního 10,59 / 0,93 (0,5 %): artefakt.
- počet znaků: šablona 2,00 / 2,50 (19,02 %), přesně „všech 7 mezi 9 slovy se dvěma znaky“ 0,56 %; `qo` 2,75 / 2,09 (13,25 %); glyfy a části 100 %.
- znaky jako glyfy slova: poslední glyf 5 z 15 (2,5; 5,2 %), se šablonou 5 ze 7 (1,7; 0,4 %); první glyf 1 (2,0; 90,1 %); některý glyf 8 (5,9; 14,0 %); první znak skupiny glyfem slova 5 (3,7; 27,2 %).
- slova z kola: `saiin` (1. prstenec, 298°), `sa` `l` `y` (1. prstenec, 312°), `dar` `y` (4. prstenec, 161°, proti směru); jednou položkou 1 slovo (čekáno 1,9), dvěma až čtyřmi 2 (0,6; 13,4 %), jakkoli 3 (2,5; 47,8 %); z běžících slov knihy je jednou položkou psáno 12,6 %, více položkami 4,3 %.
- → ze sloupců samých nic nad I25; šablona ↔ dva znaky a poslední souhláska mezi znaky jsou viděné předem.

### 8. 10. 07:03 · Řádky f66r jako varianty jedné věty; počet slov v řádku (`scripts/f66r_lines_alike.py`, `data/f66r_lines_alike_run.txt`; FAKTA I78)

- 90 stránek s aspoň 15 řádky odstavců; f66r 5 000 přeházení, ostatní stránky 200; šest podob.
- slova na stejném místě, všechny dvojice řádků (skóre / přeházené / tolik nebo víc / pořadí): written 0,221 / 0,214 / 0,9 % / 51.; clean 0,225 / 0,218 / 1,2 % / 42.; careful 0,198 / 0,194 / 11,0 % / 70.; loose 0,185 / 0,176 / 0,4 % / 28.; standing 0,202 / 0,193 / 0,2 % / 27.; bucket 0,217 / 0,207 / 0,3 % / 32.
- řádky pod sebou: 9,5 / 11,9 / 9,4 / 7,4 / 18,2 / 10,4 %; pořadí 26. až 46.
- počet slov, 27 plných řádků (rozptyl / po naplnění / poměr / tolik nebo míň / pořadí): written 1,26 / 1,43 / 0,88 / 40,9 % / 28.; clean 1,20 / 1,57 / 0,77 / 23,3 % / 47.; careful 2,58 / 2,66 / 0,97 / 51,0 % / 20.; loose 2,45 / 3,33 / 0,73 / 16,5 % / 54.; standing 2,52 / 2,52 / 1,00 / 55,7 % / 26.; bucket 1,26 / 1,71 / 0,74 / 18,6 % / 56.
- blok (17 dvojic téhož slova, 14 různých): rozdíl −0,012 / −0,008 / −0,003 / −0,003 / +0,011 / −0,052; tolik nebo víc 65,8 / 60,5 / 53,2 / 55,0 / 38,8 / 91,6 %. Řádků podle slova sloupce: 2, 2, 3, 2, 3, 2, 2, 1, 3, 2, 1, 3, 2, 3, 1.
- první dva běhy měly řádky přiřazené ke slovům podle výšky a bloky neseděly se skupinami znaků (řádky třetího odstavce leží asi 28 bodů nad svými znaky); opraveno párováním `f66r_figure.paired_off` (vytaženo z tisku přepisu, výpis obrázku beze změny).
- vedle toho rychlý počet: vzácná slova sloupce (do 30 výskytů v knize) stojí mimo odstavcový text 12krát ze 74 (čekáno 7,0; binomicky 4 %, výskyty nejsou nezávislé), u ruky 4 12krát (6,8). Bez skriptu.
- → list není „jedna věta ve variantách“; nic nad to, co dělá každá stránka.

### 8. 10. 07:11 · Nezávislá recenze zápisů I67 až I76 (`docs/pozorovani/spojeni_recenze.md`; agent, opravy zapsala hlavní relace)

- chyba v kódu, která by měnila výsledek: žádná v deseti zápisech.
- I71: 169 a 172 stojí v řadě čtyřikrát každý; znaků sloupce jako jednotlivý znak v řadě 28 z 34 (12 druhů z 16), značky 3. prstence 27 (10), 4. prstenec 27 (10), značky 1. prstence 23 (8); sousední dvojice sloupce shodné s řadou 2 z 33 (přeházení 0,9; 22 %), s 1. a 3. prstencem 2 a 2 (3,4 a 2,7). Nadpis „bere ze značek prstenců 1 a 3“ stažen.
- I75: ruka 1, krok po prstenci 1,20 / 2,25 / 11,50 / 27,95 / 0,95 / 0,50 %, řádek 1,65 %; kontrola hlásí nález při 1,0 % (12,8 % vyměněných slov) a hranu při 5,0 % (6,6 %). Vlastní počet recenze (1 000 kol): se čtením prvního glyfu slova prstence 1,6 / 2,8 / 12,1 / 28,1 / 1,5 / 1,0 % (řádek 2,4 %), jen z jednotlivých znaků 17,7 / 20,5 / 35,7 / 31,9 / 18,7 / 31,2 % (řádek 17,0 %). Nula vyvážená: 60 zamíchaných textů ruky 3, průměr 0,51 / 0,46 / 0,46.
- I76: psané minus obrácené pořadí p 0,17 až 0,85; proti falešným kolům z podobných znaků 0,0 / 0,5 % (ruka 1), 0,7 / 0,4 % (ruka 2), 5,8 / 0,5 % (celý text); rozdíl rukou bez síly (+0,10, p 0,231 při zasazení do pětiny řádků).
- I70: zasazených 8 z 15 dá medián 0,020 % (list 0,03 %); „jen začíná položkou“ 4 z 15, 11,563 %. Slovo „na úrovni náhody“ nahrazeno „nerozhodnuto“.
- I74: 4. prstenec, zasazené „o čtyři místa dál“: 9,5 % při pětině dvojic, 14,3 % při polovině; pás u ruky 2 nesou `r`→`a` 37,9 %, `y`→`l` 16,3 %, `l`→`k` 10,8 %.
- I68: rám s jedním pořadím 1 z 15 (25,17 % v pořadí, 9,29 % obráceně); společné středy 22 % bez sloučení, 2 % po sloučení `k`/`t`.
- I67: `v` u spoje a spoj jsou jedno pozorování; součin 0,06 % nahrazen 0,11 až 0,22 %; „obojí naráz“ v rodině 3 z 1 643 (0,18 %).
- I72: 16 proti 27,7 je 3,7 % z jedné strany, 7,4 % z obou; 25 proti 15,6 je 3,4 % a 6,8 %.
- šablona sedmi slov sloupce: nejlepší stejně volná šablona pokryje 7 a víc slov u 0 ze 116 patnáctic po sobě jdoucích popisků, u 2 z 3 000 náhodných patnáctic popisků (0,07 %), u 0 z 3 000 patnáctic vzácných slov odstavců; šablonu má 0,6 % slov odstavců, 2,3 % čtyřglyfových slov odstavců, 1,3 % popisků, 7,5 % čtyřglyfových popisků.
- vlastní počty recenze jsou mimo repozitář (dočasný adresář úlohy), bez výpisu.
- → opraveno ve FAKTA (I67, I68, I70, I71, I72, I74, I75, I76), ve spisu, v seznamu pokusů, na obou stránkách, v TODO a ve změnách.

### 8. 10. 07:19 · Tvar háčků čtvrtého prstence naslepo (`scripts/f57v_hook_shapes.py`, `data/f57v_hook_shapes_raters.tsv`, `data/f57v_hook_shapes_run.txt`, `images/teorie/f57v_hacky_naslepo.jpg`; FAKTA I79)

- arch 24 dlaždic (110 bodů skenu, zvětšeno dvakrát), náhodné pořadí se semínkem 8; čtyři čtenáři, každý jeden běh modelu, jen arch a otázka na spodek znaku.
- shoda čtenářů 24 z 24.
- háčky 4. prstence: J 323° (`r`), S 24° (`s`), R 70° (`r`), M 106° (`r`), U 137° (`s`), E 282° (`s`): 6 ze 6 ocásek, hlasy 4 : 0 u každého.
- `r` se známým čtením (řada 325°, 10°, 61°, 100°, 151°, 191°, 231°, 273°; 1. prstenec 163°, 199°): 9 ocásek, 1 nejde říct (G, 163°, vybledlé).
- `s` se známým čtením (1. prstenec 98°; 3. prstenec 92°; první glyf `sa`, `soeos`, `soefchees`, `sos`, `sar`, `saiin`): 7 miska, 1 ocásek (A, 3. prstenec 92°).
- jistoty čtenářů: u háčků 4. prstence 2 až 3, kromě M (106°, 1 až 2); nejníž G (1) a P, Q (1 až 2).
- první verze skriptu zaokrouhlovala úhel před otočením a arch se lišil od toho, který čtenáři viděli (střední rozdíl jasu 12,2); po opravě 0,7 (komprese).
- → pro I70 platí řádek „při jednom čtení“: 7 z 15, 0,48 %; nález to není.

### 8. 10. 07:23 · Řada a čtvrtý prstenec pootočené proti sobě, zúžený test (`scripts/wheel_two_rings.py`, `data/wheel_two_rings_run.txt`, `data/wheel_two_rings_run_first.txt`, `docs/pozorovani/spojeni_dva_prstence.md`; FAKTA I80; agent, zapsala hlavní relace)

- pravidel s parametrem 720 + 8 640 + 1 440, volné pootočení na stránku (4 × 180) a na řádek (4 × 90); 18 textů (ruce 1, 2, 3 × šest podob).
- hlavní nula (kolo se znaky rozdanými znovu): 90 políček, pod 5 % 2 (náhodou 4,5), nejmenší 3,00 %.
- stálé φ, 2 000 kol: ruka 1 38,4 / 38,6 / 8,5 / 20,5 / 19,6 / 15,4; ruka 2 37,6 / 42,2 / 94,5 / 81,3 / 55,8 / 40,1; ruka 3 92,1 / 85,7 / 35,9 / 60,7 / 9,4 / 6,4.
- krok po slově, 300 kol: ruka 1 85 / 93 / 45 / 93 / 89 / 19; ruka 2 23 / 36 / 3 / 48 / 4 / 54; ruka 3 65 / 46 / 27 / 24 / 30 / 13.
- φ z prvního znaku řádku, 500 kol: ruka 1 59 / 81 / 95 / 63 / 91 / 57; ruka 2 19 / 30 / 17 / 17 / 20 / 7; ruka 3 70 / 97 / 79 / 88 / 96 / 97.
- kontrola (ruka 1, jak je psán), stálé φ řada → 4. prstenec, geometrie, 40°: 4,9 % při 5 % slov (jiné pravidlo), 0,7 % při 10 %, pod 0,1 % při 20 %; odložené pravidlo 100°: 42,6 % při 10 %, 0,1 % při 20 %; krok +1: 45,0 % při 5 %, pod 0,3 % při 10 %; první znak řádku: 0,6 % při 5 %; zamíchaný text 14,4 / 35,4 / 85,0 / 27,0 / 8,8 %.
- druhá nula (první znaky rozdané uvnitř stránky a posledního znaku před nimi, skutečné kolo): 54 políček, pod 5 % 7 (náhodou 2,7).
- → díra I75 (37 % slov) zavřená do 10 až 20 %; rukopis nic.

### 8. 10. 07:33 · Krok po čtvrtém prstenci a šev ruky 1 ve čtyřech čteních (`scripts/wheel_ring4_step.py`, `data/wheel_ring4_step_run.txt`, `data/wheel_ring4_step_run_first.txt`; FAKTA I81)

- skóre: (švy, které pravidlo říká, − čekané z četností) / odmocnina čekaných; největší přes kroky ±1 až ±17; 2 000 prstenců s položkami rozdanými znovu, stejná rozdání pro šest podob.
- ruka 1, slovo čtené prvním glyfem, háčky jako v přepisu: 13,93 / 13,69 / 14,56 / 13,58 / 15,95 / 15,05 (0,5 / 0,5 / 9,2 / 12,2 / 0,4 / 0,1 %), průměr 14,46, 0,75 %; háčky jako `r`: průměr 13,25, 2,25 %.
- ruka 1, výstup jen ze znaků: 11,73 (15,30 %) a 11,07 (22,45 %).
- krok +2, jak je psán: slovo prvním glyfem 1 046 zásahů proti 682,2 na 7 563 švech (agent měl jiným počtem 908 proti 582,8 na 7 396); s háčky jako `r` 1 313 proti 922,5 na 7 127.
- kontrola (deset zamíchaných kol, krok +2, 500 rozdání): podíl všech švů 0 / 1,7 / 4,2 / 8,4 / 16,8 %; medián 56,2 / 50,6 / 40,7 / 2,1 / 0,0 %; vidět u 0 / 0 / 1 / 6 / 10 kol z 10.
- ruce 2 a 3: 15,7 až 63,0 %.
- první běh: pro každou podobu jiné rozdání prstence, průměr přes podoby pak falešně 0,00 % ve dvou řádcích; opraveno.
- → stopa stojí na pravidle „slovo prstence dává první glyf“; s ním u ruky 1 kolem 1 až 2 %, bez něj nic.

### 8. 10. 07:45 · Číslované znaky a druhé řádky odstavců na f66r a f49v (`scripts/f66r_paragraphs.py`, `data/f66r_paragraphs_run.txt`; FAKTA I82)

- f66r: 169 (9. znak) odstavec 2, řádek 2; 172 (23.) odstavec 5, řádek 2; 195 (27.) odstavec 5, řádek 5; znaky bez řádku `o`, `t`.
- u druhého řádku: 2 ze 3, míst 5 z 32, 5,65 %; u druhého řádku odstavce na `t`: 2 ze 3, míst 2 z 32, 0,60 %; bez 195: 2 ze 2, 2,02 % a 0,20 %.
- f49v: 140 (6., 14., 21. znak) odstavec 1 řádek 6, odstavec 2 řádek 1, odstavec 3 řádek 4; 164 (15.) odstavec 2 řádek 2; u druhého řádku 1 ze 4, míst 3 z 26, 40,77 %; jen jedinečný znak 1 z 1, 11,54 %.
- `sair`, `sair`, `saiir`: řádky 1/2, 4/2, 5/2; 3 ze 3 u druhých řádků, 0,20 %; kniha bez f66r: druhý řádek 1 ze 735 (0,14 %), jiný 13 z 3 363 (0,39 %).
- odstavce jako varianty: 0,223; různé odstavce 0,217; přeházené 0,214; 19,2 %.

### 8. 10. 07:45 · Znak sloupce f66r jako počet a jako úhel (`scripts/f66r_counting.py`, `data/f66r_counting_run.txt`; FAKTA I83)

- znaků s počtem 29 z 34 (bez `s`, `sh`, `air`, `sh`, `s`); slov sloupce u nich 13.
- první tabulka, 15 měr: 1. prstenec proti směru, slovo sloupce 5 ze 13 (1,2; 0,3 %), první slovo řádku 5 z 27 (2,1; 4,1 %); 1. prstenec po směru 2 (1,1; 29,6 %) a 2 (1,2; 34,5 %); 3. prstenec 88,3 / 30,9 / 32,9 / 100 %; 4. prstenec 40,9 / 78,4 / 75,6 / 23,7 %; po řádku 0, 0 a 1 zásah.
- druhá tabulka (po prvním běhu): 1. prstenec proti směru podoba 0,268 proti 0,132 (1,06 %), slov podobných aspoň z 60 % 3 proti 0,54 (0,97 %); ostatní 17,16 až 81,77 %.
- všech 27 čísel naráz: nejvzácnější 0,34 %; aspoň jedno stejně vzácné v 3,6 % rozdání.
- f49v, 17 znaků s počtem z 26: 1 (1,5; 85,9 %).
- úhel do 5°: znak slova 0,368 / 0,345 (23,4 %), 3 slova / 2,00 (31,6 %); všechny znaky 0,442 / 0,447 (56,5 %); bez `saiin` a `dary` 69,2 a 92,2 %.
- → stopa na hraně u počtu od konce 1. prstence; úhel nic.

### 8. 10. 07:59 · Druhá nezávislá recenze, zápisy I77 až I81 a ranní souhrn (`docs/pozorovani/spojeni_recenze_2.md`; agent, opravy zapsala hlavní relace)

- I77, teorie 18: nula z podílu běžícího textu (čekáno 2,5; 47,8 %) nahrazena slovy knihy stejně častými jako slovo sloupce: jakkoli 3 proti 0,68 (1,76 %), jednou položkou 1 proti 0,51 (42,86 %), dvěma až čtyřmi 2 proti 0,17 (1,10 %); recenze měla vlastním počtem 0,51 až 0,69 (0,82 až 1,84 %).
- I77, teorie 15: síla podle recenze 51 % (patnáct slov knihy za sebou), 33 % (osm slov jednoho řádku).
- I77, teorie 16 a 17: znaků 34, řádků 32; řádky podle slova sloupce 2, 2, 3, 2, 3, 2, 2, 1, 3, 2, 1, 3, 2, 3, 1; čtyři z pěti slov s posledním glyfem mezi znaky jsou I25.
- I79: samostatně stojící `s` se známým čtením dvě (C miska, A ocásek); I70 při jednotném čtení 7 z 15: háčky jako `r` 0,280 %, jako `s` 0,760 %, jako v přepisu 8 z 15 a 0,035 % (vlastní počet recenze, 20 000 přeházení).
- I81, čtení přidaná do skriptu po recenzi: všechny háčky jako `s` 15,45 a 0,30 %; bez výstupu `teodar` 12,51 a 7,35 %, s háčky jako `r` 11,48 a 14,15 % (recenze měla 0,10 / 6,70 / 12,20 % při jiném semínku); přebytek kroku +2 u ruky 1 je 364 švů z 9 004 (4,0 %).
- I80: z odložených pravidel vidí test při 10 % slov 3 ze 4, při 20 % všechna 4; zopakováno s háčky jako `r` (`scripts/wheel_two_rings_hooks.py`, `data/wheel_two_rings_hooks_run.txt`): 7 políček z 90 pod 5 % (náhodou 4,5), nejmenší 1,33 %; stálé φ u ruky 1 16,7 / 16,2 / 8,5 / 18,5 / 4,5 / 3,5.
- → opraveno ve FAKTA (I77 až I81), ve spisu, v seznamu pokusů, na obou stránkách, v TODO a ve změnách; souhrn na pracovní stránce přepsán.

### 8. 10. 08:06 · Slova sloupce f66r proti tomu, co je psáno na kole (`scripts/f66r_words_from_wheel.py`, `data/f66r_words_from_wheel_run.txt`, `data/f66r_words_from_wheel_run_first.txt`; FAKTA I84)

- tvary: položky a běhy 2 až 4 položek prstenců 1, 3 a 4, oba směry; nula: 20 000 sloupců ze slov stejně častých a o nejvýš glyf jinak dlouhých (slov k porovnání 29 až 3 877 na slovo).
- všechny tři prstence 0,757 / 0,634 (0,02 %), podobných aspoň ze 75 % 9 / 4,15 (0,53 %); 1. prstenec 0,714 / 0,586 (0,01 %), 7 / 2,65 (0,58 %); 3. prstenec 0,556 / 0,539 (29,98 %); 4. prstenec 0,608 / 0,512 (0,24 %), 4 / 1,38 (3,79 %).
- bez `saiin`, `saly`, `dary`: 0,696 / 0,625 (2,19 %).
- jedno slovo z každé rodiny (bez `dary`, `fary`, `saly`, `salf`; 11 slov): 0,714 / 0,642 (2,93 %); 1. prstenec 0,688 / 0,594 (0,92 %); 3. prstenec 41,28 %; 4. prstenec 0,579 / 0,517 (5,90 %).
- kalibrace: f66r 0,122 nad slovy k porovnání; 54 patnáctic popisků z 30 stránek, průměr 0,036; výš 1 (f75v 0,135); pět nejvyšších f75v 0,135, f75v 0,105, f69r 0,100, fRos 0,098, f73r 0,095; s jedním slovem z rodiny f66r 0,072, stejně nebo výš 11 z 54.
- nejpodobnější tvary: `saiin`, `saly`, `dary` 1,00; `qokal`–`qokar` 0,80; `rary`, `fary`–`dary`, `sals`, `salf`–`sal`, `doly`–`dol` 0,75.
- → slovník sloupce je slovník druhu, který stojí na kole; pravidlo to nedává.

### 8. 10. 08:34 · Třetí nezávislá recenze, zápisy I82 až I84 (`docs/pozorovani/spojeni_recenze_3.md`; agent, opravy zapsala hlavní relace)

- I84 reprodukováno (0,757 / 0,634; 2,93 %; 2,2 %; 0 z 3 000; 0,122; 1 z 54); chyba v kódu žádná; jiné nuly (přesná délka, jen popisky, stejný první nebo poslední glyf) 0,01 až 0,05 %.
- řádky přidané do skriptu po recenzi: jen po směru zápisu 0,705 / 0,624 (0,63 %; recenze 0,76 %); jen celé položky 0,612 / 0,595 (31,43 %); 8 slov mimo rodiny a `saiin` 0,669 / 0,640 (25,40 %), po směru 0,665 / 0,630 (21,47 %), celé položky 0,604 / 0,604 (50,30 %); různých tvarů 704 / 393 / 69.
- vlastní počty recenze: nula ze slov se stejnou dvojicí `ar`/`al`/`ol`/`or` 0,677 (0,28 %); rodiny při férovějších stavbách 0,07 až 0,33 %; po jednotkách tři přesné shody 0,58 %, jen po směru dvě a 6,4 %; mezi popisky jen po směru 8 z 54 stejně nebo výš, s celými položkami 30 z 54; pro 8 slov mimo rodiny je f57v mezi kruhovými texty čtvrté.
- `forms_of`: krok −1 obrací pořadí položek běhu, každou čte po směru; `y` `dar` dává `dary`, čtení pozpátku by dalo `rady`.
- I83: nula mezi 11 různých znaků 0,1 % / 3,1 % / 2,13 % / 0,6 %; náhodné pořadí řady 0,3 % / 8,3 % / 2,04 % / 4,2 % (5 ze 13 / 5 z 27 / tři podobná slova / všech 27 čísel); položky konce prstence podle přepisu: 2 ze 13, průměrná podoba 0,294 (0,22 %), všech 27 čísel 2,5 %; s jedinou spojenou položkou 37,4 a 38,0 %.
- I82: tři hypergeometrická čísla přepočítána ručně, sedí.
- → I84 přepsáno z „slovník téhož druhu“ na „tři slova celá a jejich sourozenci“, síla 1 : 15 až 1 : 170.

### 8. 10. 08:36 · Sloupec slov f66r proti kruhovým textům knihy a proti kolu s přeházeným pořadím (`scripts/f66r_words_from_circles.py`, `data/f66r_words_from_circles_run.txt`, `data/f66r_words_from_circles_run_first.txt`; FAKTA I85)

- 26 kol (f57v a 25 stránek s aspoň 48 slovy v kruzích a paprscích), 150 slov k porovnání na slovo, 5 000 tažených sloupců.
- položky a běhy: f57v 0,757 / 0,634, +0,122 (0,00 %); f73v +0,074 (1,56 %); f69r +0,057 (4,48 %); f67r1 +0,054 (4,88 %); f68v2 +0,050; …; f86v4 −0,086; ostatních 25 průměr 0,004, rozptyl 0,041.
- jen celé položky: f73v +0,064 (3,04 %), f69r +0,059, f67r1 +0,052, …, f57v 9. s +0,017 (32,32 %); ostatní průměr −0,006, rozptyl 0,040.
- f57v jen ze slov (59 slov, 370 tvarů): 0,624 / 0,605, +0,019 (29,72 %).
- pořadí položek, 1 000 přeházení: 0,757 skutečné; 0,683 průměr, 0,758 nejvíc; stejně nebo víc 0,2 %; přesně psaných slov 3 / 1,17 (0,5 %).
- po slovech (podoba skutečná / při přeházení / přeházení stejně nebo víc): `saly` 1,00 / 0,65 / 0,6 %; `dary` 1,00 / 0,79 / 12,9 %; `salf` 0,75 / 0,60 / 30,5 %; `doly` 0,75 / 0,63 / 37,5 %; `sals` 0,75 / 0,67 / 41,4 %; `fary` 0,75 / 0,64 / 44,5 %; `saiin`, `qokal`, `ykeol`, `qotesy`, `ykaly`, `raral` 100 %.
- → z I84 zbývá `sa` `l` `y` na začátku prvního prstence proti `saly` ve sloupci.
- začátek prvního prstence (`scripts/f57v_ring1_start.py`, `data/f57v_ring1_start_run.txt`): mezer mezi položkami 53, medián 37,3 bodu; `saiin`–`v` 42,2 (31.), `v`–`sa` 30,4 (17.), `sa`–`l` 16,7 (4.), `l`–`y` 20,6 (6.), `y`–`soeos` 49,1 (44.); nejmenší `f`–`o` 5,9 a `l`–`g` 9,8.

### 8. 10. 08:43 · Slova sloupce f66r na okrajích řádků (`scripts/f66r_column_line_edges.py`, `data/f66r_column_line_edges_run.txt`; FAKTA I86)

- odstavce bez f57v a f66r, řádky o aspoň třech slovech; šest podob.
- jak je psán: `dary` 14 výskytů, 10 poslední; `doly` 3 / 2; `rary` 2 / 1; `saly` 2 / 1; `saiin` 118, 7 poslední, 54 první; `ykeol` 14, 5 první; `qor` 20, 6 první; `qokal` 188, 14 a 13.
- vzácná slova sloupce dohromady (poslední / tažená / tolik nebo víc): written 25,0 / 13,8 / 14,51 %; clean 25,0 / 15,0 / 16,18 %; careful 22,9 / 10,8 / 12,23 %; loose 23,4 / 11,0 / 11,52 %; standing 34,9 / 11,8 / 4,77 %; bucket 21,3 / 13,5 / 18,43 %.
- slova kola: poslední 9,1 / 12,8 (68,55 %), první 17,5 / 14,2 (27,95 %) v textu, jak je psán.
- tvar šablony, poslední v řádku: 93 ze 182 (51,1 %), 90 ze 177, 74 ze 148, 81 ze 164, 76 ze 154, 105 ze 193; první 1,2 až 2,8 %; čtyřglyfová slova 9,9 až 12,0 %.
- rychlý počet vedle: nejčastější slova tvaru `daly` 12 z 22, `dary` 10 ze 14, `choly` 3 ze 13, `chory` 7 z 11; po rukou 42 z 89, 30 ze 47, 14 z 37; slova na `-ary`, `-aly`, `-ory`, `-oly` jakékoli délky 232 ze 488 poslední.
- → šablona sloupce je tvar slova z konce řádku (známé A28 z jiné strany).

### 8. 10. 08:56 · Čtvrtá nezávislá recenze, I85, I86 a souhrn (`docs/pozorovani/spojeni_recenze_4.md`; agent, opravy zapsala hlavní relace)

- I86, vlastní počty recenze: slova na `-ry`/`-ly` jakékoli délky poslední v řádku 266 z 546 (48,7 %), bez slov šablony 192 ze 408 (47,1 %); šablona na `-y` 74 ze 138 (53,6 %); šablona proti slovům mimo ni se stejnými dvěma posledními glyfy 51,4 % proti 51,7 % (stejně nebo víc 53 %); samotný poslední glyf 14,3 %.
- sloupec: bez `dary` 5 ze 46 poslední (10,9 %; průměr knihy 11,7 %); deset slov sloupce v odstavcích 366 výskytů, poslední 36, první 79, uprostřed 251 (69 %); oba okraje naráz 45,0 proti 28,4 % (10,2 %); slova na `s` první v řádku 34,8 %, `sain` 35 z 64, `sor` 31 z 50; slova na `y` 34,3 %; `qor` 6 z 20 proti 10 %.
- I85: přepis `v.sal,y` a `s,aiin` (`data/ZL3b-n.txt`, ř. 2519), naše čtení `SPLIT` a `JOINED` v `scripts/f57v_reading.py`; se `saly` jako položkou stoupne varianta „jen celé položky“ z 0,612 na 0,672; 0,6 % po započtení patnácti slov 2,7 %; jen po směru zápisu průměr 0,705 proti 0,654 (1,6 %), přesně psaná slova 2 proti 1,07 (7,3 %), `saly` 0,4 % (1,7 %), `dary` nejde.
- čísla FAKTA I85 a I86 a obou zápisů sedí s výpisy; chyba v kódu žádná.
- → I86 přepsáno na „A28 jinak“; u I85 dopsána závislost na čtení; souhrn zbaven opakování.
- mezery v inkoustu prvního prstence (`scripts/f57v_ring1_gaps.py`, `data/f57v_ring1_gaps_run.txt`): pás 18 000 sloupců po 0,39 bodu, maska s odstraněným zrnem; uvnitř slov 63 mezer, medián 7,1, 90 % do 12,2, největší `daram` 30,2, `okeey` 21,6, `sher` 19,6; mezi položkami 62 mezer, medián 32,2; u začátku: `sher`–`saiin` 33,8, uvnitř `saiin` 4,7 / 4,7 / 9,8 / 5,1 / 3,5, `saiin`–`v` 42,8, `v`–`sa` 31,0, `sa`–`l` 9,0, `l`–`y` 21,6, `y`–`soeos` 49,5; nejmenší mezi položkami `l`–`shkeal` 3,1, `l`–`g` 3,9, `okal`–`d` 4,7, `f`–`o` 6,3. První pokus bez odstranění zrna dal nesmysl (111 mezer „mezi položkami“ s mediánem 5,1).

### 8. 10. 09:04 · Mezery mezi značkami ve skupinách na kole (`scripts/f57v_mark_gaps.py`, `data/f57v_mark_gaps_run.txt`; FAKTA I87)

- 1. prstenec (pás 1078 až 1172 bodů od středu): uvnitř slov 63 mezer, medián 7,1; dvě značky 10, medián 26,9 (3,9 až 45,2); značka a slovo 22, medián 41,4; dvě slova 21, medián 38,9.
- 3. prstenec (678 až 782): uvnitř slov 30, medián 7,1; dvě značky 3, medián 25,2; značka a slovo 16, medián 32,5; dvě slova 12, medián 30,7.
- dvojice 1. prstence: `l g` 3,9, `f o` 6,3, `s y` 29,1, `a r` 45,2, `v r` 26,3, `d o` 13,4, `o l` 30,6, `o k` 31,4, `l y` 21,6, `o d` 27,5; 3. prstence: `l o` 15,8, `s y` 29,0, `o d` 25,2.
- 4. prstenec první verzí vyšel špatně (medián 7,1 mezi značkami, pětkrát žádná mezera): v pásu jsou kusy kružnice a rozpadlé vybledlé znaky; vynechán.
- → značky stojí jako položky; `l g`, `f o` těsně.

### 8. 10. 09:16 · Pátá nezávislá recenze, měření mezer v inkoustu (`docs/pozorovani/spojeni_recenze_5.md`; agent, opravy zapsala hlavní relace)

- pás jen ve výšce těl písmen (poloměry 1092 až 1122): `sa`–`l` 18,5, `l`–`y` 25,5; mezistupeň 1085 až 1160: 13,0 a 21,6; ve výšce těl je `sa`–`l` nejmenší z 53 dvojic položek a větší než 114 ze 124 mezer uvnitř slov; `dal` má ve výšce těl mezery 4,7 a 5,9.
- prahy masky závěr nemění (`sa`–`l` 6,3 až 11,0, `l`–`y` 20,8 až 22,4), citlivá je jen výška pásu.
- I87: mezi těly znaků `l g` 19,2, `f o` 36,5, `d o` 28,3; všech deset dvojic 19 až 48; devět z deseti pod mediánem dvojic slov (Mann–Whitney 0,3 až 0,9 %); 3. prstenec 27 %; nejširší mezera na slovo medián 9,0 a 7,1; slov o třech a víc glyfech je v 1. prstenci 29 s 98 spoji; `daram` a `okeey` mají inkoust jen v 65 a 67 % sloupců.
- „mezi položkami medián 32,2“ je 62 mezer na 53 dvojic; nejširší úsek na dvojici dá 37,7; míra skoro opakuje tabulku úhlů (26,9 / 27,0; 41,4 / 42,2; 38,9 / 39,3).
- → „`sal` je jeden kus“ staženo; I87 zúženo na „mezi obojím, blíž k položkám“, výjimky `l g` a `f o` staženy. Oprava se napoprvé nezapsala (skript spadl na jednom řetězci, commit `c9d0202` nese jen recenzi); zapsána druhým během.

### 8. 10. 17:15 · Změna čtení: začátek prvního prstence kola je `saly` (`scripts/f57v_reading.py`; přegenerováno `theory_page_figures.py`, `f57v_drawing.py`, `f57v_words.py`, `f57v_contained_words.py`, `f57v_quarters.py`; hlavní relace 8. 10. 2026 na pokyn RemoteFox)

- přepis má `sal,y`; do té doby čteno `sa` a značky `l`, `y`. `saly` leží na 311,60° až 321,00°, mezery uvnitř 0,85° a 1,05°, kolem slova 1,55° a 2,5°. První prstenec má 51 položek (bylo 53); tři kusy vrací `in_pieces` pro `f57v_ring1_gaps.py` a `f57v_ring1_start.py`.
- slova kola: různých 60, jen na kole 24, jinde nejvýš 5× 11, častěji 25 (beze změny); `saly` jinde 4× (f66r.6, f73v.22, f80v.7, f116r.3) místo `sa` 3×. Vzácných slov kola 17, 0,27 % slov textu (bylo 0,26 %).
- stránky se vzácnými slovy kola: f66r má 4 (`saly`, `shes`, `dairal`, `okees`), čekalo by se 0,9, tolik nebo víc náhodou 1,5 % (bylo 3 a 6,5 %).
- slova uvnitř delších slov: krátkých slov 7 (bylo 8), dvojic 35 (37), bez `ar` 19 (21). Loukotě, 1. prstenec: na slovo 41 (40), do mezery 18 (19).
- viděno při překreslení obrázků, výpisy neuložené a zápisy nepřeměřené: `f57v_ring_order.py` 1 581 začátků obou prstenců (1 643), spoj dál při jediném; šířka písmene v 1. prstenci, pořadová korelace 0,35 a 2,9 % (0,50 a 0,4 %), první čtyři slova 28,9 bodu na písmeno (25,8), poslední čtyři 33,6; `l y` nad `otey` vypadlo, skupin se značkou nad sebou 1 místo 2 (65,4 % poloh místo 33,8 %). `f66r_wheel_match.py`, hrubé hledání: pod 5 % 9 porovnání z 388 (bylo 12), pod 1 % 5 (3); sloupec proti čtvrtému prstenci beze změny. `scribe_transitions.py`: celé slovo kola píše ruka 1 u 29 slov z 65 (30).
- → čtení změněno ve zdroji, obrázky a tabulky stránky sedí; měření I67 až I87 stojí na třech položkách a čekají na přeměření (`TODO.md`).

### 8. 10. 17:19 · Hra s písmenky: list f66r proti kolu rukou (`scripts/f66r_letter_play.py`, `data/f66r_letter_play_run.txt`; hlavní relace 8. 10. 2026 odpoledne, zadání RemoteFox)

- RemoteFox po nočních měřeních: nikdo nechtěl nic rozhodovat; „zkoušet brát ty slova, ty písmena a tak, a enkódovat to, dekódovat to … jen hledat, jestli někde něco sedí, protože strašně moc toho sedět nebude a korelaci mít nebude“, „cílem je prostě přijít na to, jak to mechanicky použít“ (ježdění prstem, otáčení koleček o jedno doprava)
- nic se neměří: skript vypíše tahák, pro každé z patnácti slov sloupce a každý znak vedle něj všechna místa kola, kde znak stojí sám (prstence 1, 3, 4 a řada sedmnácti čtyřikrát dokola), sousedy na jeho prstenci a co stojí na stejném paprsku (střed do 4°, nebo položka paprsek kryje) na ostatních; čtení kola už se `saly` jako jednou položkou
- kde něco sedí: (1) `saiin`, znaky `o 195 l`: šev řady `172 | o l` na 299° až 316°, nad ním v prvním prstenci `saiin | v saly`; (2) výsek 80° až 106°: řada `f 169 t r 170`, čtvrtý prstenec `ar o r` (jediné `ar` prstence), první `ddal yty s y`, třetí `aros s y`; sedí k `dary` (`f 169`), `rary` a `fary` (`y o`); (3) 340° až 3°: pod `f 169` řady `d` v prstencích 1, 3 i 4, před ním v prvním `ar`; (4) 30° až 47°: řada `y c 172`, čtvrtý prstenec `y l k` (`ykaly`, `c 172`); (5) `d o l` v prvním prstenci na 249° až 256°, pak řada `t` 267° a čtvrtý prstenec `x` 275° (`doly`, `x t`)
- kde nesedí nic: `qor`, `qotesy`, `qolsa`, `ykeol`, `raral`; `sh` u `sals` a `saly` je na kole na 57° a 201°, daleko od `saly`; `qokal` (`r t`): `qokar` a `okal` stojí nad `d r v x` řady, 222° až 240°
- hypotézy H1 (znaky jsou adresa v řadě), H2 (čtvrt otočky mění, co pod znaky stojí), H3 (prstem po směru hodin k nejbližším znakům); žádná nezkoušená na víc než pár slovech
- → kapitola „Hra s písmenky“ v `remotefox_analyza_spojeni_dokumentu.md`, stránka je nově v levém menu; řádek FAKTA žádný, není to měření; `ar`, `d`, `o`, `y` jsou na kole hojné a plošný test téže myšlenky (teorie 21) nevyšel

### 8. 10. 19:22 · Obrázek: slova sloupce f66r spojená čarami s kolem (`scripts/f66r_wheel_lines.py`, `data/f66r_wheel_lines_run.txt`; hlavní relace 8. 10. 2026 na pokyn RemoteFox)

- kolo se čtením vlevo, list se čtením vpravo; čáry podle tabulky `LINKS` ve skriptu, převzaté z teorie 22 (I84) se začátkem prvního prstence čteným `saly`. Nic se neměří.
- 13 čar do 9 míst kola: celé slovo 3 (`saly` 1. prstenec 316°, `saiin` 1. prstenec 302°, `dary` jako `y dar` 4. prstenec 162°), o písmeno vedle 6 (`rary` a `fary` k `y dar`, `sals` a `salf` k `saly`, `doly` k `d o l` 1. prstenec 252°, `qokal` ke `qokar` 1. prstenec 227°), ze dvou třetin 3 (`qor` k `o r` 4. prstenec 103°, `ykeol` k `lkeeol` 3. prstenec 39°, `qotesy` k `otey` 1. prstenec 117° a 3. prstenec 321°), nic blízkého 3 (`ykaly`, `qolsa`, `raral`).
- obdélníky slov na listu podle bledšího prahu inkoustu (`PALE`): `rary` má při běžném prahu inkoust jen 96 až 136, při bledším 96 až 214.
- → obrázek `images/teorie/f66r_slova_cary_na_kolo.jpg` je dole na stránce analýzy kola.

### 8. 10. 19:30 · Hra s písmenky, druhé kolo: virtuální kolo a střed (`scripts/f57v_virtual_wheel.py`, `data/f57v_virtual_wheel_run.txt`; hlavní relace 8. 10. 2026 večer, zadání RemoteFox)

- RemoteFox: „udělej si nějakou virtuální verzi toho kola, abys ho mohla používat a přemýšlet a dělat na něm věci ala srovnám `y` a `f` na 4. kruhu“. Modul drží čtyři prstence v našem čtení a nápisy středu (čtyři paprskem se směrem z `data/f57v_quarters_run.txt`, čtyři obloukem z `f57v_drawing.ALONG`), každý se otáčí zvlášť o stupně po směru hodin; kroky `show`, `find`, `ray`, `turn`, `step`, `align`, `same`, `word`, `clicks`, `settings`
- nakreslené kolo, `same`: řada a čtvrtý prstenec nesou tentýž znak na `l` 314°, `r` 325°, `y` 30°, `d` 146°; první a čtvrtý prstenec `d` na 355°
- `clicks`: čtvrtý prstenec proti řadě nejvýš 5 shod (o 13,5°, 105,0°, 118,5°, 122,5°, 185,0°), nakreslený 4; první prstenec nakreslený 0, nejvýš 4; třetí 0, nejvýš 2
- `settings` (znaky jako nastavení, slovo na jednom paprsku z položek dvou a více prstenců): celé slovo `rary` 3 ze 140, `dary` 2 ze 16, `saiin` 26 z 386 (`s` + `aiin`), ostatních dvanáct slov 0; `raral` nemá dvojici znaků
- paprsky středu: 57° `aralarar`, pod ním čtvrtý prstenec `x`, třetí `dkedar`, řada `d`, první `sh`; 135° `okeely`, `s`, `eeety`, řada `o` (šev za `172`), `dkals`; 226° `ocfhor okear`, mezera, `dal`, řada `l d`, `qokar`; 327° `arkaldy`, `m`, mezera, řada `r v`, `soeos`
- paprsek 146° (třetí `d` řady): první prstenec `oty`, třetí `x`, čtvrtý `d`, středem oblouk `oparairdly`; paprsek 319° (první `d`): `saly`, `otey`
- ověřeno na skenu výřezem s čarami na 57°, 135° a 146°: čára 146° projde obloukem, `d`, `x`, `d`; čára 135° padne mezi `172` a `o`; `aralarar` je psané od středu ven
- → pět nových míst v kapitole „Hra s písmenky“ (body 6 až 10) a hypotézy H4 (znak je místo řady, kam míří nápis středu) a H5 (znaky jako nastavení; nesedí); řádek FAKTA žádný, není to měření; `d` je v řadě čtyřikrát a `raral` v `aralarar` stojí na čtení `?` jako `l`

### 8. 10. 19:41 · Hra s písmenky: přepisovací pravidla z patnácti dvojic f66r (`scripts/f66r_rewrite_rules.py`, `data/f66r_rewrite_rules_run.txt`; hlavní relace 8. 10. 2026 večer, oprava směru od RemoteFox)

- RemoteFox: „nečekej, že z toho vypadne celé to slovo … nehledám generátor, hledám šifrovací/dešifrovací pomůcku“, „minimálně čekám, že tam budou ty rewrite rules“, „dělit po částech slov, prefix, kořen, suffix, a kontrolovat, jestli třeba pár prefix/suffix neodpovídá nějakému rewrite rule, na který něco míří“, „do toho pořád někde leze cleantext, nebo z ciphertextu padá cleantext“
- nic se neměří; slova dělená `word_parts.split`, skupina znaků brána jako množina (na listu stojí pod sebou)
- znak je přímo ve slově: `rary` `y`, `sals` `s` (a `sh` jako `s`), `qor` `o`, `saly` `y` (a `sh` jako `s`), `salf` `f`, `fary` `y`, `qotesy` `s`, `qolsa` `o`; příbuzný: `qokal` `t` jako `k`; nic: `dary`, `ykeol`, `ykaly`, `doly`, `saiin`, `raral`
- kus společný všem slovům znaku a žádnému jinému: `x` → `ol` (`ykeol`, `doly`, `qolsa`; 0 z 12 ostatních); `sh` → `sal` (2 slova; 1 z 13 ostatních); `s` → `s` (4 z 13); `t` → `o`, `l` (4 a 7 z 13); `y`, `o`, `d`, `f` žádný společný kus
- část slova → společný znak: žádná část (začátek `s`, `qo`, `d`, `y`; koncovka `y`, `al`) nemá znak společný všem svým slovům, kromě slov bez jádra (`qor`, `saiin`: `o`, 3 z 13 ostatních)
- kolo jako tabulka (znak řady → celé položky na jeho paprsku, po čtvrtinách), co z toho je kusem slova: `dary` `169` → `d` (1.), `ar` (2.), zbude `y`; `doly` `t` → `d` (1.), `y` (2.), zbude `ol` (= `x`); `ykaly` `c` → `k`, `l` (2.), `l` (1.), `172` → `l`, zbude `y a y`; `saiin` `195` → `saiin` (4.); ostatní jen jednopísmenné položky nebo nic
- `x` a `ol` na kole proti sobě: nikde (položka s `ol` na paprsku `x` ani vedle něj)
- první verze oddílu (shoda = společný běh dvou glyfů s položkou, i s oblouky středu) vysvětlila skoro každé slovo celé; přepsáno na celé položky bez oblouků
- → oddíl „Přepisovací pravidla“ v kapitole, kandidáti P1 až P6; řádek FAKTA žádný; P3 až P5 stojí každé na jednom slově

### 8. 10. 19:50 · Obrázek: slova sloupce f66r po částech a kde části stojí na kole (`scripts/f66r_wheel_parts.py`, `data/f66r_wheel_parts_run.txt`; hlavní relace 8. 10. 2026 na pokyn RemoteFox)

- části podle pravidel, bez ruční tabulky: řez korpusu (opatrný, kde nedělí, volný) dělí `rary` (`r` + `ary`), `sals` (v přepisu `rals`; `sal` + `s`), `salf` (`sal` + `f`), `qolsa` (`qol` + `sa`), `raral` (`rar` + `al`); každý kus pak `word_parts` na začátek, jádro a koncovku.
- část stojí na kole sama, když ji čte položka prstenců 1, 3, 4 nebo dva až čtyři jednotlivé znaky vedle sebe (tvary z I84); řada sedmnácti se nepočítá.
- čar 19: celé slovo 2 (`saly` 1. prstenec 316°, `saiin` 302°); část sama 13 (`ar`: 1. prstenec 340°, `a r` 1. prstenec 161°, 4. prstenec 90°, od `rary`, `dary`, `raral`; `ol`: `o l` 1. prstenec 254°, od `ykeol`, `doly`; `aiin`: 3. prstenec 260°, 4. prstenec 343°, od `saiin`); část uvnitř jediné položky 4 (`qo` v `qokar`, 1. prstenec 224°, od `qor`, `qotesy`, `qokal`, `qolsa`).
- jednotlivé znaky, kolikrát stojí na kole samy: `r` 5, `y` 4, `s` 5, `d` 5, `f` 2, `k` 3, `l` 8, `a` 2; čar by bylo 106, nekreslí se.
- části, které na kole samy nestojí: `al`, `ke`, `far`, `tes`, `kal`.
- → doslova stojí na kole dvě slova sloupce a tři části; obrázek je pod prvním na stránce analýzy kola.

### 8. 10. 19:57 · Hra s písmenky: řádky f66r přes kolo, znaky jako nastavení (`scripts/f66r_line_decoding.py`, `data/f66r_line_decoding_run.txt`; hlavní relace 8. 10. 2026 večer, zadání RemoteFox)

- RemoteFox: „předpokládejme, že `dary` a to písmeno vedle jsou nějaké nastavení, nebo možná ty dvě písmena … (srovnej dvě písmena na kruzích 2 a 4) … zkus dekódovat ty slova ve větě za tím, rozložená podle těch bucketů, třeba první tři slova, nebo prvních pět. Rewrite rules na koncovky, co z toho zbyde, nebo co zbyde podle tabulky, když se takhle nastaví?“
- každý znak stojí u jednoho řádku (`paired_off`); 34 znaků, 32 řádků, `o` u `fary` a `t` u `doly` řádek nemají; slova řádku v bucket podobě, dělená `word_parts.split`
- pokus „dva znaky srovnané“: jde nastavit u 7 slov (`rary` −9,7°, `dary` −20,3°, `salf` −26,9°, `fary` −9,7°, `ykaly` +31,6°, `doly` −8,1°, `qokal` −10,9°); výstup jsou znaky řady včetně číslovaných, nic čitelného ani opakovaného
- kolo zevnitř ven: `doly` `x` (4., 55°) → `d`, `x` (3., 149°) → `d` `r`, `x` (4., 275°) → `r`, `t` (4., 122°) → `y`; `rary` a `fary` `o` (4., 99°) → `r`, `y` (4., 32°) → `y`; `qor` `o` → `r`; `saly` `y` → `y`; `qotesy` `d` (3., 3°) → `t`, `s` → `o`, `t`; ostatní nic
- položky kola ve slovech řádků: 71; znak řádku nad položkou 7krát, znak bloku 15krát; bez vlivu znaku asi 6,1krát (podíl znaků řady nad položkou, sečtený)
- → oddíl „Řádky listu přes kolo“ v kapitole; jako postup nevyšlo nic, souhlasí s I72; řádek FAKTA žádný

### 8. 10. 20:12 · Hra s písmenky: je kolo tabulka švu? (`scripts/f57v_seam_on_wheel.py`, `data/f57v_seam_on_wheel_run.txt`; hlavní relace 8. 10. 2026 večer, tvrzení RemoteFox)

- RemoteFox po výkladu švu na třech slovech (`dol kchody qokeody`, f66r.57): „a teď se podívej na ten kruh a viď tam ty pravidla“, „to, co popisuješ, je, že někde je nějaká ne úplně deterministická tabulka, a já říkám, že to kolo je ta tabulka“
- šev textu (odstavce, podoba B, jak je psán): 20 606 dvojic; nejsilnější s aspoň 150 dvojicemi: `s` → `a` 208× (6,1), `o` → `l` 151× (5,0), `r` → `a` 738× (3,4), `l` → `k` 291× (3,0), `y` → `q` 2 999× (1,7), `n` → `ch` 973× (1,7)
- na kole po směru hodin vedle sebe: `vs` `ar`; `o` `l`, `o` `lkeeol`; `r` `a`; `l` `k`, `dal` `karody`; `y` → `q` a `n` → `ch` nikde
- čtyři směry, podoba B psaná: po směru hodin 14 silných (aspoň 2,0×) a 11 proti (nejvýš 0,5×) z 92; proti směru 6 a 24 z 96; po paprsku ven 4 a 23 z 64; dovnitř 3 a 20 z 63. Ostatních pět podob: po směru 14 až 16 silných a 9 až 15 proti. Ruka 1 psaná: 6 a 7 z 82; 2 a 19 z 91; 2 a 17 z 62; 3 a 18 z 56
- švů textu s dvojicí na kole: po `y` 56,7 %, `n` 43,6 %, `r` 73,3 %, `l` 56,8 %, `o` 61,0 %, `s` 75,4 %, `d` 41,8 %; celkem 11 634 z 20 606, 56,5 %
- začátky: `q` 18,6 % slov textu a 1 položka kola ze 166; `ch` 16,1 % a 1; `o` 23,9 % a 27; `d` 5,6 % a 24
- obrázek `images/teorie/f57v_svy_na_kole.jpg` (`scripts/f57v_seam_figure.py`, `data/f57v_seam_figure_run.txt`): 14 dvojic sedmi druhů (`s` → `a`, `o` → `r`, `o` → `l`, `r` → `a`, `l` → `k`, `d` → `y`, `o` → `k`) na skenu, s příklady z textu
- → oddíl „Je kolo tabulka švu?“ v kapitole; pohled bez nuly (kolo rozdané znovu neporovnáno); měřená strana téže otázky je I74, I75, I80

### 8. 10. 20:54 · Ruční opravy hledače řádků na skenech (`scripts/line_boxes.py`, `data/line_boxes_by_hand/`, `data/line_boxes_run.txt`; hlavní relace a deset subagentů, 8. 10. 2026, na stížnost Indyho)

- výchozí stav: řádky na 68 listech z 220 (1 550 lokusů); neprošlo 99 (88 na počtu řádků, 11 na délkách), nehledalo se 53. U 88 listů rozdíl nalezeno − přepis: do ±1 u 28, do ±2 u 44; 70 má řádků víc (kresba vzatá za řádek).
- mechanismus: `data/line_boxes_by_hand/<list>.json` s pokyny `drop`, `join`, `trim`, `extend`, `add` (i řádek z více kusů); čísla řádků a kusů jsou hledačova, jak je kreslí `--pictures` (nově s pravítky v pixelech skenu, s textem lokusů z přepisu a s kusy řádků). Řazení: ze dvou řádků se společnými sloupci jde první ten, který stojí výš uprostřed společného úseku; dva na jednom řádku s mezerou jdou zleva.
- první průchod, 8 subagentů na 98 listech a `f10r` ode mě: prošlo 87 z 99 (po dávkách 13/13, 13/13, 11/12, 10/12, 12/12, 10/12, 10/12, 7/12). Neprošlo: na rozestupech `f41r`, `f15v`, `f35r`, `f65v`; na souvztažnosti `f15r`, `f81v`, `f52r`, `f38r`, `f34r`; na délce řádku `f24r`, `f58v`; `f75r` (dva sloupce).
- odhad výšky řádku proti skutečné rozteči: na 68 listech, které prošly samy, je medián rozteče sousedních řádků / odhad 1,03 (0,97 až 1,16). `f15v`: odhad 22,5 při rozteči 50. `f41r`: 34,1 na skenu 2 840 širokém, tedy 18 po přepočtu na šířku 1 500 (dobré listy 29 až 48,5). U ručně opravených listů proto kontrola 3 měří větším z odhadu a mediánu rozestupů (aspoň čtyři rozestupy). Zkouška na `f15v`: se všemi řádky projde (starý metr hlásil 2,2 výšky řádku nad lokusem 2); bez 4., 7. nebo 10. řádku hlásí díru 1,9 / 1,9 / 2,1 výšky řádku na správném lokusu.
- souvztažnost délek, rozpětí počtu znaků (nejdelší − nejkratší) / nejdelší: `f38r` 0,16, `f81v` 0,25, `f52r` 0,31, `f15r` 0,33, `f34r` 0,42. U ručně opravených listů se souvztažnost nežádá pod 0,30; `f52r` jí s rozpětím 0,31 neprošel (0,27), dokud neměl řádky úplné.
- s těmi dvěma úpravami prošly bez nového dívání `f41r`, `f15v`, `f35r`, `f65v`, `f38r`. Druhý průchod, 2 subagenti s textem přepisu ve výpisu: `f24r`, `f52r`, `f15r`, `f34r`, `f58v`, `f81v` prošly po doplnění kusů řádků a po nahrazení řádků tažených přes kresbu kusy; `f8v`, `f20r`, `f96v`, `f22v`, `f54r`, `f9r` dostaly úplné rámečky.
- chyby čtení prvního průchodu nalezené při kontrole: `f14r` (pravé půlky lokusů 9 až 12 za stonkem vzaty za slova mimo přepis; přepis je má za `<->`), `f22v` (pravé části lokusů 1 až 4 minuty, slovo lokusu 10 na listu vzato za popisek).
- řádek, který začíná pod krátkým koncem předchozího odstavce a pokračuje vedle něj: `f112r` (lokus 23: čtyři slova vlevo pod lokusem 22, šest slov o řádek výš vpravo od něj), `f85r1` (lokus 20 pod vpravo zarovnaným lokusem 19).
- dva lokusy na jednom řádku písma s mezerou: `f25r` (6 a 7), `f42v` (poslední řádek), `f1r` (dvakrát), `f8r` (třikrát). To odpovídá na starší otázku, proč hledač někde našel o řádek míň než přepis.
- sedm listů přepisu dostalo sken v `label_pages.SCANS`: f69v (`f70r`), f85r1 (vlastní snímek), f85r2 + f86v4 + f86v6 a f86v5 + f86v3 (dva snímky listu 85/86). `f85r1` (35 lokusů) prošel po zahození dvou ozdobných tahů počátečních znaků odstavců.
- zkouška úplnosti: řádky přerušené kresbou (`<->`), jejichž rámeček má míň kusů než částí: ručně 240 ze 423 na 52 listech, automaticky 59 ze 101 na 25 listech. Stejný podíl (57 a 58 %), není to známka chyby: hledač přes úzkou kresbu táhne jeden rámeček. Šířka rámečku na znak pod 0,8 mediánu listu: 9 řádků, z nich 8 neúplných (`f11v.2`, `f18r.1`, `f40v.15`, `f40v.18`, `f47v.1`, `f4v.2`, `f8v.2`, `f93r.5`; čtyři na listech, které prošly samy), `f4r.2` v pořádku. Doplněno, a s nimi `f40v.16`, `f40v.17` (pod prahem zkoušky) a `f93r.4` (slovo `chodain` lokusu 5 leželo v rámečku lokusu 4). Po opravě zbývá pod 0,8 jen `f4r.2`.
- konečný stav: 227 listů na 200 skenech; řádky má 167 listů a 3 424 lokusů z 4 130 (64 listů hledač sám, 103 s ruční opravou); neprošel `f75r` (53 lokusů); nehledáno 59 listů se 653 lokusy (31 víc listů na snímku, 20 bez odstavců, 6 sloupce, 2 kruh).
- subagenti na levnějším modelu: asi 1,33 milionu tokenů (první průchod 1,03, druhý 0,30). Celé listy jsem po ruční opravě viděla u `f10r`, `f40r`, `f39v`, `f112r`, `f14r`, `f9r`, `f22v`, `f34r`, `f15r`, `f58v`.
- → řádky nad skenem má 83 % odstavcového textu; párování s přepisem hlídají kontroly, úplnost rámečků kolem kreseb jen zkouška šířkou, která nevidí výpadek menší než pětina řádku.

### 8. 10. 22:26 · Hra s písmenky: geometrie kola a zadání pro další model (`scripts/f57v_geometry_figure.py`, `data/f57v_geometry_figure_run.txt`; hlavní relace 8. 10. 2026 pozdě večer, na pokyn RemoteFox)

- RemoteFox: „hlavně to bude všechno dané tou geometrií a grafikou. Ten prostředek definuje stav přechodu … vyber písmeno z 2. sloupce, najdi protějšek na druhé straně v tomhle kvadrantu? … proč tam vůbec jsou, když 2. kolo opakuje tu samou abecedu 4×? Něco se možná čte někdy pozpátku?“; „někde tam musí vstupovat text. Dejme tomu aqua, jak to tam dostanu?“; „napiš někam to zadání pro další model … sepiš ty podezření a celý to zadání, jak se má AI chovat, aby nedělala to, co jsi dělala ty“; „tohle sepisuj na tu stránku“
- řada, místa 1 až 17: `o l d r v x k m f 169v t r 170 171 y c 172`; protějšky přes deváté místo: `o` a `172`, `l` a `c`, `d` a `y`, `r` a `171`, `v` a `170`, `x` a `r`, `k` a `t`, `m` a `169v`
- deváté místo: 1. čtvrtina `f` (350°), 2. `f` (85°), 3. `p` (175°), 4. `p` (255°)
- paprsky středu: `aralarar` 57,2°, 3. místo 2. čtvrtiny, `d`; `okeely` 134,6°, 1. místo 3. čtvrtiny, `o`; `ocfhor okear` 225,5°, 2. a 3. místo 4. čtvrtiny, `l` a `d`; `arkaldy` 327,2°, 4. a 5. místo 1. čtvrtiny, `r` a `v`
- směr psaní paprsků: všechny čtyři od středu ven (prohlédnuto na výřezech skenu natočených paprskem doprava)
- → oddíl „Geometrie kola“ s obrázkem `images/teorie/f57v_geometrie_ctvrtin.jpg` a nahoře na stránce „Zadání pro další model“; řádek FAKTA žádný
- dodatek téhož večera (`scripts/f57v_row_two_r_figure.py`, `images/teorie/f57v_rada_dve_r.jpg`): čtvrté a dvanácté místo řady čte přepis obě `r` (231°/325°/61°/151° a 10°/100°/191°/273°); na výřezech má čtvrté místo háček s rovnou nožkou, dvanácté háček s tahem doleva a patkou, ve všech čtyřech čtvrtinách; čtení očima, nezměřeno
- RemoteFox k dvanáctému místu řady (za `t`): „to není r … rozhodně ne r“. Surový přepis (`f57v.3`) má na čtvrtém i dvanáctém místě `r` bez varianty; na čtvrtém prstenci (`f57v.5`) má třikrát `[s:r]`. Do obrázku přidány pro srovnání `s` čtvrtého prstence (24°, 282°), `s` třetího (92°) a `r` čtvrtého (70°): dvanácté místo má tvar jako ta `s` (háček, šikmý tah, patka). Čtení ve `f57v_reading.READ` neměněno.

### 8. 10. 22:36 · Úplnost rámečků řádků, rozkládací listy a zkouška konců (`scripts/line_boxes.py`, `scripts/line_box_ends.py`, `data/line_boxes_by_hand/`, `data/line_boxes_run.txt`, `data/line_box_ends_run.txt`; hlavní relace a 23 subagentů, 8. 10. 2026)

- řádky přerušené kresbou, jejichž rámeček má míň kusů než řádek částí: 299 řádků na 77 listech, osm dávek; neúplných 15 (`f23r.10`, `f36r.7`, `f56r.4`, `f29r.5`, `f29r.8`, `f87v.8`, `f47v.12`, `f76v.1`, `f11v.6`, `f45v.3`, `f78v.25`, `f18r.2`, `f82r.4`, `f56v.4`, `f7r.8`). Z toho za kresbou chyběla část u osmi, u sedmi šlo o první nebo poslední slovo řádku; na `f56r` ležela dvě slova lokusu 4 v rámečku lokusu 5.
- stránky na snímcích s více listy: ruční soubor s klíčem `region` (obdélník v pixelech skenu, široký jako list, protože šířka dává měřítko) a pravidlo, že stránka s ručním souborem se zkouší vždy. Z 27 stránek prošlo 7 hledači samo v obdélníku (`f100v`, `f86v5`, `f90r1`, `f90r2`, `f95r2`, `f68r2`, `f95v1`), 20 po ruční opravě (tři dávky, všech 20 prošlo): `f101r`, `f102r1`, `f102r2`, `f94v`, `f95r1`, `f88v`, `f89r1`, `f89r2`, `f89v1`, `f89v2`, `f90v1`, `f90v2`, `f95v2`, `f67r1`, `f86v4`, `f86v6`, `f68r1`, `f68v3`, `f68v2`, `f70r2`. Na `f89v1` našel hledač 2 řádky ze 16 (vybledlé písmo), na `f70r2` bylo všech 14 řádků přidáno rukou.
- přiřazení stránek ke snímkům podle přepisu: `c_89v_part_and_90r` nese `f89v1` (8 + 8 řádků), `f90r1` (9 řádků, jen čtvrtý přerušený) a `f90r2` (6 řádků, pět přerušených stonkem); `f90r.jpg` nese `f90v2` (4 + 4 řádky, poslední v odstavci krátký a nepřerušený); `c_90v_part` jen `f90v1` (6 + 5 řádků, každý ve třech až čtyřech částech); `c_89v_part` jen `f89v2` (4 + 4 + 4); `f95v.jpg` jen `f95v1` (5 + 3 + 2 + 3); `c_95v_part` jen `f95v2` (7 řádků, čtyři přerušené). Popisky `f89v1` a `f89v2`, umístěné dřív očima, už na těch snímcích ležely.
- výška rámečku: u ručně opravených listů větší z odhadu výšky řádku a mediánu rozestupů opravených řádků, stejně jako měří kontrola rozestupů. Na `f89v1` byly rámečky proužky vysoké zlomek řádku.
- zkouška konců, první běh (výška řádku z odhadu hledače): 225 konců na 221 řádcích 81 listů, kontrola 6 131 z 6 621 (93 %). Šest dávek: doplněno 34 řádků (3, 4, 15, 1, 5, 6), z toho 8 na `f81r`. Plané poplachy: hvězdy v okraji receptových listů, sloupec slov na `f66r`, kresby, text protější strany za hřbetem.
- zkouška konců, druhý běh (výška řádku z rámečků, přidané mezery mezi kusy téhož řádku; mezera se hlásí, když ji inkoust znaků zaplní aspoň z poloviny): 426 míst, z toho 233 nových (90 vlevo, 60 vpravo, 83 mezer) na 220 řádcích 89 listů. Šest dávek: doplněno 103 řádků (15, 13, 16, 20, 20, 19), většinou slovo v mezeře uprostřed řádku na receptových listech (`f104r` 5, `f104v` 5, `f105r` 6, `f114r` 4).
- doplněno mnou při kontrole: `f18r.3` (slovo v mezeře a slovo za květem), `f8r.9`, `f58r.9` (dvě vybledlá slova), `f34r.9`, `f104v.11` (půlka slova s vysokým spřaženým znakem), `f105r.35`, `f105r.36` (první slovo spojené s ocasem hvězdy), `f103v.21`, `f39r.2`, `f79r.17`.
- konečný běh zkoušky: 320 hlášených míst na 306 řádcích 96 listů (203 vlevo, 112 vpravo, 5 mezer), všechna posouzená čtenářem jako ne-písmo řádku nebo jen tah prvního znaku; kontrola 6 751 ze 7 203 (94 %).
- příčina v hledači: `without_margin` (první slovo vlevo od místa, kde začíná většina řádků, oddělené o 0,6 výšky řádku) a zahození kusů užších než `SHORTEST` před spojováním do řádků.
- konečný stav hledače: 227 stránek na 202 skenech; řádky má 194 stránek a 3 761 lokusů z 4 130 (41 stránek hledač sám, 153 s ruční opravou); neprošel `f75r` (53 lokusů); nehledáno 32 stránek s 316 lokusy (20 bez odstavců, 6 sloupce, 4 otočený text na snímku s více listy, 2 kruh). Soubory rámečků stránek bez ručního souboru vyšly po všech změnách hledače na bajt stejně, kromě `f95v` (jiné přiřazení stránek).
- subagenti na levnějším modelu: asi 3,38 milionu tokenů (řádky u kreseb 1,17; rozkládací listy 0,39; konce 0,88; konce a mezery 0,95). Sama jsem po nich viděla: celé listy `f89v1`, `f70r2`, `f102r2`, `f15v`; řádky `f56r.4`, `f18r.3`, `f29r.5`, `f29r.9`, `f104v.11`, `f105r.33`, `f15v.12` a osm míst z konečného běhu.
- → řádky nad skenem má 91 % odstavcového textu; úplnost rámečků hlídá zkouška z inkoustu, která nevidí vybledlé slovo, slovo s vysokým spřaženým znakem a slovo spojené s kresbou.

### 8. 10. 22:48 · Znaky kola, které přepis čte `r`, `s` a `a`, a nejsou to (`scripts/f57v_odd_signs_figure.py`, `data/f57v_odd_signs_figure_run.txt`, `scripts/f57v_sign_search.py`, `data/f57v_sign_search_run.txt`; hlavní relace 8. 10. 2026 pozdě večer; pozorování RemoteFox na skenu)

- RemoteFox: dvanácté místo řady „není r … není to ani s, ani r … něco jako orotovaná 2 … je to tam na víc místech“; čtvrtý prstenec, druhá čtvrtina, `o r a t l`: „to r rozhodně není r … skoro jak c … to a vypadá jako y … 171 ar, tam je krásný r, pak je o a pak je něco, co rozhodně za žádných okolností není r, a není to ani s“
- čtvrtý prstenec 84° až 133°, čtení přepisu: `ar` 86° až 93°, `o` 98° až 101°, `r` 104° až 108°, `a` 111° až 115°, `t` 118° až 126°, `l` 127° až 130°; surový přepis tam má `o.r.[a:?].t.l` a na tom prstenci třikrát `[s:r]`
- hledání tvarem (`f57v_sign_search.py`): 215 skenů, 100 839 kusů inkoustu vhodné velikosti; čtyři vzory z dvanáctého místa řady si jsou podobné na 0,41 až 0,68, čtvrté místo řady jim na 0,62 až 0,81, samostatná `r` a `s` jiných prstenců na 0,46 až 0,87: míra znak nerozezná, nálezy jinde jsou háčky nad `sh` a běžná `r` a `s`. První běh bral jen největší tah (háček); obrázky z hledání neuloženy
- místa k prohlédnutí okem: přepis váhá mezi `s` a `r` na 118 místech na 79 stránkách (f77v 5, f57v 4, f58r 4, f66r 4); samostatné `r` nebo `s` mimo odstavce 69krát na 24 stránkách (f57v 19, fRos 5, f67r1 4, f76r 4, f66r 3)
- → odstavec a obrázky v oddílu „Geometrie kola“, deváté podezření v zadání; čtení ve `f57v_reading` neměněno; kde ten znak stojí jinde, zatím nevíme

### 8. 10. 23:01 · Změna čtení kola: `y` ve čtvrtém prstenci a otazník u pěti `r` (`scripts/f57v_reading.py`; přegenerováno `theory_page_figures.py`, `f57v_quarters.py`, `f57v_turntable.py`, `f57v_drawing.py`, `f57v_words.py`, `f57v_contained_words.py`, `f66r_wheel_lines.py` a skripty hry s písmenky; hlavní relace 8. 10. 2026 pozdě večer na pokyn RemoteFox)

- RemoteFox: „ok, zatím to necháme jako r, ale do toho obrázku se scanem vedle toho dej ? zeleně, pak uprav scripty a různé výřezy … hlavně ten tvůj virtuální script. To y rozhodně chceme fixnout!“
- `READ`: položka `a` čtvrtého prstence (111,40° až 114,55°; přepis `[a:?]`) se čte `y`. `DOUBTED`: dvanácté místo řady (začátky 8,85°, 98,70°, 189,50°, 272,20°) a položka `r` čtvrtého prstence (103,95° až 108,45°) zůstávají `r`, `doubted()` je pozná; `label_shapes` a `sheet_with_readings` za ně kreslí zelený otazník, `f57v_virtual_wheel.Standing.shown` píše `r?`
- šev na kole po změně (`data/f57v_seam_on_wheel_run.txt`): po směru hodin 13 silných a 11 proti z 93 (bylo 14 a 11 z 92), proti směru 6 a 24 z 97, po paprsku ven 4 a 23 z 65, dovnitř 3 a 20 z 63; ruka 1: 7 a 7 z 83, 2 a 20 z 92; `r` → `a` na kole není; švů textu s dvojicí na kole 11 115 z 20 606, 53,9 % (bylo 56,5 %); po `-r` 48,9 % (bylo 73,3 %)
- ostatní výpisy: řádky listu přes kolo 72 položek kola ve slovech řádků (bylo 71), znak řádku nad nimi 7krát, bez vlivu asi 6,2; nastavení `rary` 4 ze 160 (bylo 3 ze 140); tabulka 17 × 4 má pod `171` druhé čtvrtiny `y` místo `a`
- → obrázky se skenem, narovnané čtvrtiny, otočné kolo a výpisy sedí s novým čtením; měření I67 až I87 přeměřená nejsou (`TODO.md`)

### 9. 10. 01:22 · Otočné kolo: čáry chytané myší, kreslení a list f66r vedle kola, 9. 10. 2026 (`scripts/f57v_turntable.py`, `tools/f57v_kolo/index.html`)

RemoteFox chtěl na otočném kole (`tools/f57v_kolo/`) točit červenou čarou myší, chycenou vně kola, mít čar víc, kreslit do kola, a vedle kola malé pole na poznámky a list f66r jako text, volitelně s obrázkem.

Udělala jsem to v šabloně stránky ve `scripts/f57v_turntable.py`. Kolo má kolem sebe okraj (plocha `#stage`, kolo v ní s odstupem 4,5 %); stisk myši dál než 1 340 bodů skenu od středu chytí čáru, která je mu úhlem nejblíž, a točí jí o tolik, o kolik se pootočí myš. Čáry jsou pole úhlů, první je ta, od které vychází čtení rukopisu a na kterou míří posuvník. Kresba jsou tahy v bodech skenu od středu kola; tah patří fólii, nebo prstenci, a prstencový se ukládá v jeho souřadnicích (úhel myši minus pootočení), takže se s ním točí. List f66r se čte z výpisu `data/f66r_figure_run.txt` (tři sloupce pevné šířky), protože `f66r_figure.py` sem importovat nejde: kreslí přes `theory_page_figures`, které importuje tenhle skript. Stav (pootočení, čáry, kresba, poznámky) se ukládá do `localStorage` při opuštění stránky.

Kontrola: do čistých funkcí stránky přibyly `nearest` a `spot` se zkouškami v `try_core`. Skript stránky jsem pustila v quickjs nad náhradním dokumentem, který zná jen `id` ze stránky (50) a z toho, co skript do prvků zapsal: prstenec tažený o 40° se pootočí o 40° a čára stojí, čára tažená vně kola z 305° dojde na 35°, z čar na 35° a 125° se při stisku na 120° chytí druhá, tah na pootočeném prstenci má první bod tam, kde ho dává `spot` po odečtení pootočení, stav se po uložení a novém otevření vrátí. Výřezy skenu a kresby prstenců vyšly stejné jako dřív. **Mez:** na stroji není prohlížeč, rozložení na obrazovce (šířky sloupců, okraj kola, list vedle kola) jsem neviděla.

### 9. 10. 01:33 · Kolo jako dešifrovací pomůcka: Albertiho kotouč, pracovní hypotéza a šest pokusů, noc na 9. 10. 2026 (pracovní stránka `remotefox_analyza_spojeni_dokumentu.md`; relace voynich-f0)

RemoteFox chtěl přijít na to, jak se kolo f57v používá k šifrování, bez statistik: hrát si s kolem, zkoušet do něj dostat skutečná slova. V noci dal axiom („tohle je dešifrovací pomůcka“), poslal Albertiho šifru („to mi sedí na půlku“) a řekl, jak se dívat („funguje to určitě úplně debilně graficky vizuálně“; `v` jako zobáček nebo oddělovač je příklad druhu věci, ne tvrzení). Zadání jeho slovy, hypotéza a pokusy jsou na pracovní stránce v kapitole „Kolo je dešifrovací pomůcka: jak ji použít“. K ničemu z toho není řádek FAKTA: nic se neměřilo.

- první řádek listu f66r začíná prvními třemi slovy třetího prstence: `daiin otey ofchey` proti `pdaiin oteedy opchedy` (přibylo `p`, `f` je `p`, před koncové `y` přišlo `d`); po třech slovech se rozejdou
- čtvrtý prstenec o čtyři místa po směru hodin (+21,6°): jeho `o` pod `y` řady a jeho `y` pod `o` řady naráz, `v` pod `v`, `o` pod `d`, `l` pod `o`, `y` pod `p`; `aiin` a `dar` se přesunou zpod `k` pod `t`
- první dva řádky listu po částech bez začátků přes kolo v té poloze: přepsání do znaků řady, nic čitelného; jen konce slov: devět značek pěti druhů na řádek; Albertiho druhá metoda krok za krokem (index `o`): nic, `y` je na čtvrtém prstenci třikrát a `l` pětkrát
- zvláštní znaky jako značky nastavení: první prstenec o čtyři místa (`v` pod `v`, `vs` pod `169v`), třetí prstenec asi o jedenáct míst (+60,5°: `vo` pod `v`, `172` pod `172`, `v` pod `169v`)
- pozorování RemoteFox na otočném kole (zobáček třetího prstence na `y` řady, zobáček prvního u `o` třetího): sedí pro `y` třetí čtvrtiny, třetí prstenec o čtvrt kola zpět (−86,9°); zobáček prvního prstence pak stojí na začátku `lkeeol`, `vo` třetího pod `169v` řady
- pracovní hypotéza (stroj o dvou vrstvách): čtvrt otočky písmena nemění, čtvrtina vybírá pravidlo; páry značek jsou nastavení (znak čtvrtého prstence, znak řady nad ním); nápisy středu jsou sešité ze sousedních slov (`otardaly` z `otal` `daro` s prohozeným `l` a `r`); čtvrtý prstenec je napůl abeceda, napůl ukázka balení (`teodar` a `oteeody` pod `t`)
- skripty pokusů jsou pracovní, mimo repozitář; na pozadí běží workflow pěti směrů s oponenty (značka čtvrtiny, rám a výplň, šev z kotouče, list jako ukázka, skutečná slova dovnitř), který do repozitáře nezapisuje
- → postup, který by vracel čitelný text, není; je pracovní hypotéza a jedna poloha kotouče (čtyři místa), na které se sejde víc věcí naráz, zatím jen viděná okem

### 9. 10. 02:15 · Albertiho šifra podle jeho spisu, písmena pod čísly na kole a archiv pracovních skriptů, noc na 9. 10. 2026 (pracovní stránka `remotefox_analyza_spojeni_dokumentu.md`; relace voynich-f0)

RemoteFox chtěl na stránce popis, jak Alberti funguje, co píše a co z toho může být relevantní, a nahoře axiom stránky („je to šifrovací stroj“). Zdroje: latinský text *De componendis cifris* (kapitoly II, III a IX až XIX), anglické a italské heslo Wikipedie, Kahn 1980 (Isis 71).

- kotouč: pevný s dvaceti velkými písmeny a čísly 1 až 4, pohyblivý s 24 malými písmeny rozházenými; index malý (kap. XIV: velké písmeno v textu říká nastavení, mění se po třech čtyřech slovech) nebo velký (kap. XV: nastavení mění písmeno stojící pod číslem)
- písmena pod čísly: sama nic neznamenají, ve skupinách po dvou až čtyřech jsou čísly 336 řádků tabulky vět; tabulka má číslo na začátku řádku, druhá je řazená podle titulů (číslo na konci)
- jiné způsoby, které Alberti jmenuje: víc znaků pro časté písmeno, nezdvojovat, prázdná slova nejvíc na začátcích, víc znaků za jedno písmeno, znak za dvojici, přeházení s řádkem jako jednotkou (i celých slov), pády místo časů, značka na okraji řádku
- starší kola: Llull 1289 (tři kotouče, trojice písmen), *Trivia senatoria* (tři kotouče po šesti slovech), Fontana kolem 1430 (slovo složené na společném paprsku)
- na kole, jak je nakreslené (`f57v_virtual_wheel.py`, krok `ray`): pod číslovanými znaky řady stojí ve čtvrtém prstenci v první čtvrtině `d` (169), `f` (170), `s` (171), ve druhé `ar`, `r?`, `y`, `l`, ve třetí slova `teodar` a `otodal` a ve třetím prstenci `sh` (171), ve čtvrté `oteeody`, `s`, `l`, `o`
- na listu f66r jsou z nich znaky před řádky čtyř slov sloupce: `qotesy` (`d` `s` `f`), `sals` (`s` `sh`, obě pod 171, první a třetí čtvrtina; pozorování RemoteFox: čára od `s` přes střed končí na `sh`), `saly` (`sh` `y`), `saiin` (`o` 195 `l`); proti náhodě nezkoušeno
- obrázek kotouče: `scripts/alberti_formula_figure.py`, `data/alberti_formula_figure_run.txt`, `images/teorie/alberti_formula.png`
- pracovní skripty a výpisy pokusů 1 až 6 a složky obou workflow jsou zkopírované do `data/kolo_pomucka_2026-10-09/` (snímek, agenti ještě píšou; 154 souborů, 30 MB); stažené texty (Kahn, kritické vydání spisu) v něm nejsou
- → popis je na stránce; postup, který by vracel čitelný text, dál není

### 9. 10. 02:25 · Písmena pod čísly, zobáčky na skenu, `f` a `p` na listu f66r, noc na 9. 10. 2026 (pokusy 7 až 9 kapitoly o kole jako šifrovacím stroji; relace voynich-f0)

- pozorování RemoteFox na otočném kole: čára od `s` čtvrtého prstence přes střed končí na `sh`; obě stojí pod číslovaným znakem `171` řady, v první a ve třetí čtvrtině (`f57v_virtual_wheel.py`, krok `ray`)
- kontrola (`scripts/f66r_signs_under_numbers.py`, `data/f66r_signs_under_numbers_run.txt`): slova sloupce listu, jejichž všechny znaky stojí přímo pod čísly jedné čtvrtiny, jsou se čtvrtým prstencem 4 z 15; z ostatních 67 poloh čtvrtého prstence dají 4 stejně nebo víc; znaky rozdané mezi řádky znovu dají stejně nebo víc 343krát z 2000 (průměr 2,45); se všemi třemi prstenci 5 z 15 a 1150krát z 2000
- všech čtrnáct `v` kola vyříznutých ze skenu (`scripts/f57v_beaks_figure.py`, `images/teorie/f57v_zobacky.jpg`): stejný tvar, špička ven od středu, i ve složeném znaku 169; první a čtvrtý prstenec jím začínají na paprsku prvního znaku řady, třetí jím končí
- `f` a `p` na listu (`scripts/f66r_f_and_p.py`, `data/f66r_f_and_p_run.txt`): odstavce 1 a 2 mají `p` (osmkrát) a jedno `f`, odstavce 3 a 4 mají `f` (sedmkrát) a žádné `p` mimo první znak odstavce, pátý začíná `f` a pokračuje `p`; na prstencích kola stojí `f` jen v půlce, kde má řada `f` (sedmkrát), a `p` jen v půlce, kde má `p` (dvakrát)
- přepsaný skript k pokusu 1 (`scripts/f66r_along_rings.py`, `data/f66r_along_rings_run.txt`): tři slova za sebou jako začátek třetího prstence má v knize jen první řádek f66r
- → písmena pod čísly jako pravidlo pro sloupec neobstála, zůstávají dvě jednotlivé shody; `f` a `p` po odstavcích je nové a přes knihu nezkoušené

### 9. 10. 02:41 · Oprava kontroly u písmen pod čísly a `f` a `p` přes knihu, noc na 9. 10. 2026 (pokusy 7 a 9; relace voynich-f0)

- první kontrola pokusu 7 měřila „všechny znaky slova pod čísly jedné čtvrtiny“ a pozorování RemoteFox (`s` a `sh` pod `171` ve dvou čtvrtinách) započítat nemohla; `scripts/f66r_signs_under_numbers.py` má teď i jeho pravidlo
- dva různé znaky slova pod stejným číslem řady v různých čtvrtinách: 6 slov z 15 (`rary`, `sals`, `qor`, `saly`, `fary`, `saiin`), všech šest pod `171`; znaky rozdané mezi řádky znovu průměrně 3,23, šest a víc 28krát z 2000; čtvrtý prstenec pootočený do ostatních 67 poloh: šest a víc osmkrát
- z nich čtvrtiny naproti sobě: 4 slova (`rary`, `sals`, `qor`, `fary`); rozdané průměrně 1,57, čtyři a víc 64krát z 2000; pootočený prstenec třikrát z 67
- pod `171` stojí: 1. čtvrtina `l` (3. prstenec) a `s` (4.); 2. čtvrtina `y` (4.); 3. čtvrtina `r` (1.) a `sh` (3.); 4. čtvrtina `o` a `k` (1.), `s` a `l` (4.); obrázek `images/teorie/f57v_pod_171.jpg` (`scripts/f57v_under_171_figure.py`)
- `f` a `p` po odstavcích přes knihu (`scripts/f_and_p_paragraphs.py`, `data/f_and_p_paragraphs_run.txt`): sousedé uvnitř odstavce stejní 626 z 974 (64,3 %), po rozdání na téže stránce 64,9 % (stejně nebo víc 698krát z 1000); čisté odstavce se čtyřmi a více znaky 48 ze 148, po rozdání 46,2; zasazený stav (80 %) míra vidí (0 z 1000)
- → pravidlo „stejné číslo v jiné čtvrtině“ z náhody vyčnívá (míra volená po pohledu na list; tři ze čtyř slov naproti stojí na dvojici `y` a `o`); `f` a `p` po odstavcích je věc listu f66r, ne knihy
- dodatek: totéž pro každý znak řady zvlášť (oddíl Places výpisu): u `171` šest slov (čtyři naproti), u `r` (dvě místa řady) dvě, u `d` jedno, u ostatních čtrnácti žádné; pod `171` stojí sedm různých znaků (`k`, `l`, `o`, `r`, `s`, `sh`, `y`)
- hypotéza zapsaná na stránce v zeleném rámečku: `171` je index (Albertiho druhý způsob) a znak před řádkem říká čtvrtinu (`s` první, `y` druhou, `sh` třetí, `l` nebo `o` čtvrtou); co se s řádkem ve čtvrtině dělá, neplyne
- dodatek: znaky rozdané jen mezi řádky téhož odstavce (drží, jaké znaky který odstavec má): šest slov a víc 38krát z 2000 (průměr 3,58), čtyři naproti 67krát (průměr 1,72)

### 9. 10. 06:42 · Čtvrtiny říkají totéž čtyřikrát, znak jako místo na kole a oponentura nálezu o `171`, ráno 9. 10. 2026 (pokusy 11 a 12, dodatek k pokusu 7; relace voynich-f0)

- pokus 11 (jen očima): nad čtyřmi `171` stojí v prvním prstenci `okey`, `otey`, `okeey`, `o k`; na stejných místech řady se v prvním prstenci vrací i `vs ar` / `sar` / `a r` a `o d` / `ddal` / `dal` / `d o l`, ve třetím `lkeeol` / `k eeety` / `kedar` (hledač směru čtvrtiny, `data/kolo_pomucka_2026-10-09/kolo-graficky/ctvrtiny/`)
- střed (hledač směru střed, `…/kolo-graficky/stred/`): `otal` + `daro` → `otardaly` (vzdálenost 0 po slití dvojčat), `otodal` → `olkeedal`, `okeey` + `daram` → `otodaram`, `dal` + `karody` → `arkaldy`; tvrdě u 4 nápisů z 9
- list ohlodaný na vysoký znak a počet `e` (`scripts/f66r_gallows_and_e.py`): řádek 2 `k1 k2 k0 k1 k2 k0 k1 k0`, řádek 5 `k2 k1 k1 k0 k0 k2 k1 k0`, řádek 6 `k2 k2 k1 k1 k2 k0`; jinde cyklus vidět není
- proti: značka čtvrtiny uvnitř slova na kole není (hledač směru značka čtvrtiny: 18 až 22 slov z 55)
- pokus 12 (`scripts/f66r_lines_from_wheel.py`): slova kola, která řádek nese celá, do 15° od vlastního znaku proti cizím znakům: vlastní znak aspoň stejně dobrý jako každý jiný u 11 řádků z 25, většinou shodou; nevyšlo
- oponentura pokusu 7 (`…/kolo-171/oponent-kod/`, `…/kolo-171/oponent-vysvetleni/`): oba „přežil oslabený“; pod čtyřmi `171` stojí devět samostatných znaků (jinde nejvýš pět), při zachovaných místech a znacích rozdaných znovu šest slov a víc 653krát ze 4939 a 534krát ze 4000; f49v: všech pět skupin sloupce se schází pod `171`, oba listy naráz na přeházeném kole 16, 4 a 10krát z 20 000; hypotéza „znak říká čtvrtinu“ sedí u 12 z 34 znaků a u prvního řádku ne
- opravy `scripts/f66r_signs_under_numbers.py` po oponentech: znak bez řádku do odstavce řádku před ním (uvnitř odstavců šest a víc 10krát z 2000, čtyři naproti 93krát); pootočený čtvrtý prstenec pro samotné `171`: šest a víc v 1 z 67 poloh, čtyři naproti v 1 z 67
- noční workflow zastavil limit ve 3:29: poznámky má 9 hledačů z 10 a oba oponenti `171`; oponenti prvních dvou kol a hledač třetího nedoběhli; všechno je v `data/kolo_pomucka_2026-10-09/`
- → čtvrtiny a střed opakují tatáž slova v jiných podobách; co ta podoba říká, se zatím neví

### 9. 10. 07:29 · Znak, čára přes střed a čtení dál, ráno 9. 10. 2026 (pokus 13; relace voynich-f0)

- hledač třetího kola (`data/kolo_pomucka_2026-10-09/kolo-171/hledac-ctvrtina/`): třináct postupů pod hypotézou „znak říká čtvrtinu“, žádný nesedí na dvou věcech naráz; tři stopy: čára od `y` (4. prstenec, pod 171 druhé čtvrtiny) přes střed končí na `v`, kterým končí 3. prstenec, a za ním stojí `daiin otey ofchey` (první řádek listu, znak `y`); půlka kola podle znaku sedí s `f`/`p` textu od třetího odstavce dál; slova sloupce dělají krok na stejné místo řady v jiné čtvrtině nebo na sousední místo řady, do sousední čtvrtiny vždy zpět
- trojice sousedních slov prstence v pořadí nesou řádky 1, 25 (začátek 3. prstence) a 9 (`dar okeey shdy` = `daiir otey dshdy`, 1. prstenec, konec druhé čtvrtiny)
- `scripts/f66r_across_the_centre.py`: pro 25 řádků, jejichž znak stojí sám na 4. prstenci, šest slov od dopadu čáry přes střed; vlastní znak sám nejlepší u 0 řádků, stejný jako nejlepší cizí u 13; řádek 1: tři slova, řádek 5 (taky `y`): `okeeod` čtyřikrát
- naproti písmenům pod čísly stojí: `d` (169) → `vo` (3. prstenec), `f` (170) → `v` (1. prstenec) a `sh` (3.), `s` (171) → `sh` a `kedar`, `y` (171) → `v` (3. prstenec)
- dvě noční workflow se po obnovení limitu samy rozběhly (oponenti); věta v „Právě se dělá“ vrácena
- → krok přes střed dává místo textu u znaku `y`, jinde ne

### 9. 10. 08:22 · Oponentury nočních kol, ráno 9. 10. 2026 (pokus 14; relace voynich-f0)

- `kolo-alberti` doběhlo celé (5 hledačů, 5 oponentů), z `kolo-graficky` mají oponenta směry střed a zobáčky; jako postup použití nepřežil žádný kandidát
- značka čtvrtiny (oponent): `f`/`p` na prstencích 9 z 9, ale stejně při 161 z 719 společných pootočení prstenců 1, 3 a 4 proti řadě; první řádek f66r jde proti; jinde v knize se `f` a `p` po úsecích nedrží (3 listy z 26); deváté místo řady má čtyři tvary; počet `e` jako čtvrtina 18 z 55, přeházené obvykle 19
- šev (oponent): přežil zúžený K1: (znak před řádkem, první glyf řádku) má šev textu rád u 11 řádků ze 16, rozdané obvykle 6 (aspoň 11 asi jednou ze sta, uvnitř odstavců žádné ze 400); f76r 3 ze 7, rozdané obvykle 1; f49v ne
- zobáčky (oponent): pod nepsaným znakem řady stojí 6 značek třetího prstence z 10 skupin (přeházené 1 až 2); nakreslená poloha není nejlepší: při +62,5° až +63° visí 9 značek ze 14 (nakreslená 6), v jedné z obou poloh 13 ze 14; sloupec nad 171 v prvním prstenci 4 ze 4 (přeházené 1 z 300)
- střed (oponent): přežil zúžený K4: tři oblouky ze čtyř stojí pod čtvrtým prstencem znak pod znakem (týž znak nebo dvojče `k`/`t`, `l`/`r`); sešívání dvou sousedů jen `otal` + `daro` → `otardaly`
- list (oponent): nepřežil nic; zbylo, že pět `l` a pět háčků čtvrtého prstence stojí po dvojicích (čtyři a víc 4krát ze 300 přeházení)
- rám, latina (oponenti): nepřežil nic
- → na stránce pokus 14 a opravy u pokusů 9 a 11

### 9. 10. 09:07 · Druhá poloha třetího prstence a konec nočních kol, ráno 9. 10. 2026 (pokus 15; relace voynich-f0)

- `kolo-graficky` doběhlo; oponenti směrů čtvrtiny, geometrie a čitelnost: jako postup nepřežil nic; zbylo: vzor v prvním prstenci (stejné slovo na témže místě řady, přísně dva sloupce: nad 171 a nad `x`, `k`; přeházené prstence dva a víc ve 4 z 200), první prstenec nahoře a dole táž šablona souměrná kolem 169, odstavce listu proti položkám třetího prstence (předěly na mezerách 4 až 5 z 5, pootočený prstenec obvykle 2 až 3; nejlepší ze tří prstenců jednou z deseti až třiceti), kolo nepíše `-edy` ani jednou; žádné z 22 rozbalení slova se nečte v žádném z 9 jazyků
- `scripts/f57v_ring3_second_place.py`: třetí prstenec o +63,5° (172 pod 172 čtvrté čtvrtiny): pod 171 stojí `otey` (1. čtvrtina, nad ním v 1. prstenci `okey`), `dkedar` (2., nad ním `otey`), `eeety` (3., nad ním `r` a `okeey`), ve 4. nic; koncový zobáček pod 169 první čtvrtiny, `vo` pod `x` čtvrté; tři a víc slov rodiny pod 171: 37 pootočení ze 720, nakreslená poloha 0
- → dvě polohy třetího prstence: v nakreslené visí pod nepsanými znaky řady značky, ve druhé slova rodiny `okey` pod 171

### 9. 10. 15:45 · Písmo rukopisu jako tabulka k tisku, 9. 10. 2026 (`scripts/alphabet_sheet.py`, `data/alphabet_sheet_run.txt`, `images/pismo/abeceda_k_tisku.pdf`)

RemoteFox chtěl z přehledu písma (`images/pismo/abeceda_uplna.png`) tabulku k tisku na jednu A4: dva sloupce, víc ukázek každého znaku a jednu kontrastní, obtaženou do křivek, aby šla tisknout černobíle; PDF.

Ukázky: hotová segmentace ve `scripts/glyphs/` má jen černobílé masky bez polohy na skenu a `ch` dělí na `c` a `h`, proto jsem šla od rámečků řádků (`data/line_boxes/`). Řádek se narovná, sloupce s inkoustem se rozdělí mezi slova tak, aby každé slovo bylo tak široké, jak jeho znaky žádají, a uvnitř slova se stejně rozdělí tahy mezi kusy souvislého inkoustu; kandidát je znak, jehož kusy nenesou nic jiného. První pokus (věřit mezerám jen tam, kde jsou zřetelně širší než zbytek, a chtít stejný počet kusů a znaků) dal 964 kandidátů a půlku špatně (pod `k` byla i `o`); přiřazení podle šířek dalo 14 141 kandidátů na 202 snímcích. Z dvanácti nejtmavších na znak (nejvýš dva z jedné stránky) jsem vybrala tři očima; adresy jsou ve skriptu (`CHOSEN`: lokus, slovo, znak). `f` v textu čistého kandidáta nemělo (tři nalezené byly jiné znaky), první ukázka je ze staršího obrázku písma a dvě ze sloupce f66r. Vzácné znaky jsou z míst, která našel očima `alphabet_figure.py`, znaky kola (`v`, `x`, `c`, 169 až 172) z druhého prstence f57v.

Kresba je první ukázka zvětšená osmkrát a obtažená (`potracer`); arch se sází jako SVG v milimetrech a převádí přes `cairosvg` na PDF a PNG. Měřítko je jedno pro celou tabulku, největší, při kterém se vejdou oba sloupce na výšku a každý řádek do svého sloupce: 0,184 mm na bod skenu. **Meze:** ukázky jsou vybrané očima, ne náhodně, a berou se ze slov, kde znak stojí volně, tedy z pečlivěji psaných míst; kresby bledých vzácných znaků (`cfh`, `b`, `u`, `z`) jsou hrubé; výsledek jsem viděla jen jako PNG, vytištěný ne.

### 9. 10. 16:49 · Znak `b` je `n` za během `e`; přepis jako nejslabší článek, 9. 10. 2026 (`scripts/sign_b.py`, `data/sign_b_run.txt`, `images/pismo/znak_b_f4v.png`)

RemoteFox se zeptal, kde je v rukopisu použité `b` z tabulky písma. Přepis ho má patnáctkrát; na prvním z míst (f4v.8) RemoteFox na skenu viděl, že je to `n`: týž zdvih jako u `otaiin` a `shtaiin` na témže listu. Výpis to podpírá rozložením: všech patnáct `b` stojí na konci slova za `ee` (7) nebo `eee` (8), `n` stojí za během `i` 4 260krát z 4 445 slov, která tak končí, a za během `e` jednou z 2 450; `b` za během `i` nestojí nikdy. Třináct `b` je od ruky 1, dvě od ruky 2, u dvou má přepis jako druhou možnost `een`.

V rozhovoru nad tím padly dvě věci, které jsou teď v `TODO.md` a jako námět 22 v `docs/clanky/NAMETY.md`. První: všechna měření projektu stojí na jediném přepisu a pět podob korpusu jsou jeho úpravy. Druhá (nápad RemoteFox): slova, která neprojdou gramatikou, jsou pointery na chyby čtení. Jednorázový pokus s nejhrubším pravidlem (dvojice sousedních znaků viděná nejvýš pětkrát) označil 531 slov z 35 070 odstavcového textu a slova, u kterých váhal sám přepisovatel, označil v 9,6 % proti 1,3 % u ostatních; ze slov s `b` ale neoznačil žádné, protože soustavná věc se pravidlu jeví jako řádný tvar. Ten pokus běžel jen v rozhovoru, skript ani výpis v repozitáři nejsou, čísla jsou proto orientační.

**Meze:** na skenu je prohlédnuté jedno z patnácti míst; „jeden znak ve dvou okolích“ je výklad rozložení v přepisu, ne měření s kontrolou; do korpusu se nic nezměnilo.

### 9. 10. 16:54 · Tři konce slova na čárce a na obloučku, 9. 10. 2026 (`scripts/sign_b.py`, `data/sign_b_run.txt`, `images/pismo/konce_na_carce_a_obloucku.png`)

Ve výpisu k `b` stály vedle sebe dva řádky, které jsem četla jen kvůli `b`: za během `i` končí slovo na `n`, `r`, `m`, za během `e` na `s`, `g`, `b`. Upozornil na to pomocný agent a RemoteFox to potvrdil pohledem (`g` a `m` velmi podobné, u `r` a `s` si často není jistý). Skript teď tiskne šest koncových znaků podle znaku před nimi a kreslí je ve dvou řadách. Za `i` nebo během `i`: na čárce 6 638 (`n` 5 957, `r` 627, `m` 54), na obloučku 35. Za `a`: 3 705 proti 85. Za `e` nebo během `e`: na obloučku 395 (`s` 351, `g` 29, `b` 15), na čárce 24. Za `o` stojí obojí: `r` 2 185, `s` 409, `m` 169, `g` 19.

Důsledek pro to, co jsem zapsala o dvě hodiny dřív: `b` není chyba přepisu a „začít sloučením `b` → `n`“ z `TODO.md` je pryč; sloučit `b` s `n` je totéž rozhodnutí jako sloučit `s` s `r`. Místo toho je v `TODO.md` otázka, jestli volba `r` nebo `s` za `o` s něčím souvisí. Námět 22 je podle toho přepsaný. **Meze:** počty z přepisu bez nuly a bez kontroly; tvary srovnané na jedné ukázce od každého znaku; zmínka o „curve-line system“ v námětu je z hlavy.

### 9. 10. 16:58 · Pozorování o kole promítnutá do dalších dokumentů (bez skriptu; kopie hlavní relace na pozadí, 9. 10. 2026 odpoledne, zadání RemoteFox)

- RemoteFox: „projeď mojí analýzu kruhu a updatuj různé další dokumenty z těch pozorování a tak, třeba náměty na články co jsme zjistili pokud je něco nové“
- přečteno celé: `remotefox_analyza_kola.md`, kapitola „Kolo je dešifrovací pomůcka“ (pokusy 1 až 15) a „Hra s písmenky“ na pracovní stránce, `docs/clanky/NAMETY.md` (náměty 1, 15, 21, 22 a konec), `TODO.md` (Teď a body 1 až 11), čelo, otevřené otázky a deník `remotefox_analyza_kola_pokusy.md`
- při čtení: FAKTA E22 vede dvanácté místo řady jako „dvojku“ a čtvrté jako „otazník“ a říká, že kruh i sloupec f49v ty dva tvary rozlišují; přepis píše „dvojku“ na f49v jako `@192` (řádky f49v.21 a f49v.35), `@192` stojí ještě v f1r.19 (`@192;chy`) a f72r3.6 (`oto@192;aiin`), celkem čtyřikrát; na kole čte přepis totéž místo `r`. To je táž věc, kterou RemoteFox 8. 10. večer viděl na skenu („orotovaná 2“); věta „kde je ten znak jinde, nevím“ na pracovní stránce tím neplatí. Místa f1r a f72r3 jsem na skenu neprohlížela
- změněno: `docs/clanky/NAMETY.md` (stav námětu 21, bod v námětu 22, nové náměty 23 a 24, bod v poznámce k metodě), `TODO.md` (bod „Kolo jako pomůcka: co zbylo po hře 8. a 9. 10.“ s osmi kroky, věta u bodu 11), `remotefox_analyza_kola_pokusy.md` (odkaz nahoře, bod v „Co je otevřené“, otevřené otázky 10 až 12, dva zápisy v deníku, poznámka k počtu znaků řady), `SIFRA.md` a `HYPOTEZY.md` (po jedné větě s odkazem v řádku o řadě značek), `remotefox_analyza_kola.md` (jen čtení: `r?` na dvanáctém místě ve třech tabulkách, odkaz na E22, věta k háčkům)
- nezměněno: `KARTA.md` a `RUKOPIS.md` (žádná věta, kterou by nové pozorování měnilo; neověřené věci do karty nepatří); datované poznámky v `docs/pozorovani/` se starým čtením čtvrtého prstence (`o r a t l`, „16 různých znaků“) jsou záznam a zůstaly
- → řádek FAKTA žádný; nic se neměřilo

### 9. 10. 17:02 · Znak dvanáctého místa řady kola jinde v knize: znak `192` přepisu (`scripts/f57v_sign_192_figure.py`, `data/f57v_sign_192_figure_run.txt`; hlavní relace 9. 10. 2026; našla kopie na pozadí při čtení dokumentů)

- přepis má `@192;` čtyřikrát: `f49v.21` a `f49v.35` (popisky, sloupec znaků), `f1r.19` (`@192;chy`, páté slovo), `f72r3.6` (`oto@192;aiin`, popisek)
- výřezy: f49v z většího skenu u řádků 22 a 36 (rámečky řádků 728, 1364 až 1784, 1487 a 785, 2035 až 2624, 2164), f1r řádek 19 (567, 2147 až 2481, 2258) a páté slovo zvětšené (rámeček slova odhadem od oka); f72r3 nemá rámečky řádků, nekresleno
- na f49v je před oběma řádky tvar dvojky jako na dvanáctém místě řady; na f1r začíná slovo znakem se smyčkou nahoře, tahem šikmo doleva dolů a patkou
- FAKTA E22 už má „otazník“ (4. místo) a „dvojku“ (12. místo) jako dva tvary, které kruh i sloupec f49v rozlišují
- → odstavec a obrázek v oddílu „Geometrie kola“; hledání strojem z 8. 10. (`f57v_sign_search.py`) bylo zbytečné, odpověď byla v E22 a v přepisu

### 9. 10. 20:45 · Znaky sloupce f66r po dvojicích, večer 9. 10. 2026 (pokus 16; relace voynich-f0)

- RemoteFox: znaky před řádky jsou páry nastavení; trojice (`qor`: `y d o`, `ykeol`: `x air d`) vznikly přiřazením podle nejbližší výšky
- `scripts/f66r_sign_pairs.py`: 34 znaků, stranou 7. (`o`, vmáčknuté před druhý odstavec), 18. (`o`) a 25. (`t`), oba bez řádku; 15 dvojic a jeden znak navíc; prvních 13 dvojic má slovo sloupce ve své výšce (vůle 30 bodů), `qolsa` leží mezi dvojicemi `t o` a `x p`, `raral` u posledního `d`
- dva znaky dvojice spolu na kole (vedle sebe na prstenci, na jednom paprsku, naproti přes střed do 3°): 12 z 15; rozdané znovu průměrně 10,69, dvanáct a víc 618krát z 2000
- `s` `sh` mezi dvanácti není a je na hraně míry: `s` čtvrtého prstence má střed na 24,2° (22,4° až 26,0°), `sh` třetího na 201,2° (198,9° až 203,4°), středy dělí 177,0°; čára ze středu `s` končí 0,8° za krajem `sh`, čára z počátku `s` (22,4° → 202,4°) ho trefí (pozorování RemoteFox z pokusu 7 platí)
- srovnání vlastního optického přepisu RemoteFox (`papir_prepis.txt`, 13 řádků) se ZL: tři místa, kde sken dává za pravdu ZL (chybějící `chedy` v řádku 4, opraveno; `qokeeody` na začátku řádku 5; slovo `saly` ve výšce znaku `sh`), u `saly` ale platí čtení po dvojicích (`d`, `sh`)
- tabulka k tisku: `scripts/paper_transcript_pdf.py` → `papir_prepis.pdf` (A4 na šířku, komentáře tmavě šedě)
- → sloupec se čte po dvou; co dvojice nastavuje, se neví

### 9. 10. 20:59 · Čtení kola: značka `g` vnějšího prstence je `m` (`scripts/f57v_reading.py`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- RemoteFox: „oprav / přegeneruj ten kruh + všechny obrázky v analýze kruhu a přidružené; není tam g, místo toho je m + scripty“
- `READ[("prstenec1", "g")] = "m"`: položka 12 vnějšího prstence, 11,60° až 13,90°, za `soefchees` a `l`; střed už četl `otodaram` (přepis `otodara[g:m]`)
- jiné `g` na kole není; `m` stojí v řadě sedmnácti na osmém místě
- znovu puštěno 48 skriptů, které čtou přes `joined()`, `in_pieces()` nebo kreslí přes `overlaid()`, a `f57v_drawing`; všechny doběhly, výpisy šly do pracovní složky a porovnaly se s uloženými
- výpisy stejné: 23; liší se jen znakem `g` → `m`: 5 (`f57v_ring1_gaps`, `f57v_ring1_start`, `f66r_letter_play`, `f66r_rewrite_rules`, `theory_page_figures`); liší se víc: 19, protože uložené výpisy nesou ještě `sa` `l` `y` a `a` čtvrtého prstence
- přepsáno šest výpisů: pět výše a `f66r_wheel_parts` (patří k překreslenému obrázku; `y` na kole 5krát místo 4, `a` jednou místo dvakrát, čar by bylo 114 místo 106)
- obrázky: 22 v `images/teorie/` (19 se liší jen v rámečku 22 × 26 bodů kolem popisku, 240 až 289 bodů), `images/cisla/f57v_prepis.svg`, `images/teorie/f57v_kolo_prepis.svg`, `tools/f57v_kolo/` (stránka, `prstenec1.svg`, `prstenec1_popisky.svg`)
- `scripts/scribe_transitions.py`: `MARK_PAIRS` má `l m` místo `l g`; jeho 29 tabulek v `images/spojeni/` a výpis jsem nechala ze starého čtení (liší se i čtením `y`, velikosti tabulek čtvrtého prstence se mění)
- osm skriptů čte `data/f57v_prstence.tsv` přímo (`f57v_mark_pairs`, `f57v_marks_seam`, `f57v_items`, `f57v_device`, `f57v_wheel`, `wheel_alphabet`, `owed_tests`, `ring_strips`): `g` v nich zůstává
- → kolo je bez `g`; měření nad dvojicí `l g` (I37, I76, I87) přeměřená nejsou

### 9. 10. 21:10 · Dvě hypotézy RemoteFox o znacích textu a písmo textu proti kolu, večer 9. 10. 2026 (pokus 17; relace voynich-f0)

- hypotéza 1: `cth`, `ckh`, `cph`, `cfh` nejsou na kole, takže jsou to složeniny; hypotéza 2: `ain`, `air`, `aiin`, `aiir` je jeden znak, proto je `aiin` na kole
- `scripts/f66r_compound_signs.py`: čtyři prstence 185 položek, složený znak v žádné; na listu f57v jen `ocfhor` (lokus 13, paprsek); vysoký znak vedle lavice: `soefchees`, `pchchy`, `shkeal` (1. prstenec), `ofchey`, `tchor` (3.)
- řádky f66r: 18 slov se složeným znakem, 16 různých; rozepsané jako vysoký znak a lavice je slovem knihy 8 ze 16, lavice a vysoký znak 2, `e`, vysoký znak, `e` 5
- kniha: `ckh` 898, `cth` 923, `cph` 211, `cfh` 74 (2106); 2095 slov, 647 druhů; rozepsané tvary, které kniha píše jinde: vysoký znak a lavice 71 % slov (34 % druhů), lavice a vysoký znak 36 % (8 %), `e`, vysoký, `e` 34 % (8 %), vysoký a `sh` 52 % (15 %), vysoký znak sám 74 % (40 %), `o`, vysoký, `o` 13 % (4 %): míra odměňuje krátké tvary a díly neurčí
- slova začínající `e` 137, složeným znakem 822; `cthor` 43 / `tchor` 22, `cthy` 103 / `tchy` 28, `ckhy` 35 / `kchy` 36, `chckhy` 141 / `chkchy` 6
- čtvrtý prstenec od začátku: 27 položek, 25 jednotlivých znaků, `aiin` a `ar`, pak `dar`; sloupec znaků f66r: 34, jediná delší položka `air` (11.)
- samotná slova v knize: `aiin` 504, `ar` 403, `ain` 113, `air` 84, `aiir` 29, `aiiin` 47; některý z `ain`/`air`/`aiin`/`aiir` má 6374 slov z 39 026
- písmo textu (170 037 znaků) proti samostatným položkám kola: má je 69 % (bez `a` 59,9 %); nemá `e` 12,0 %, `n` a čárky 7,9 %, `ch` 6,5 %, `q` 3,2 %, složené 1,2 %; `a` (8,7 %) jen jednou v 1. prstenci před samotným `r`
- obrázky `images/teorie/f66r_slozene_znaky.jpg` (všech 18 slov listu, `c` a vysoké znaky řady, `tchor`, `ofchey`, `pchchy`, `soefchees`, `ocfhor okear`) a `f66r_aiin_jeden_znak.jpg` (`aiin` a `ar` ve 4. prstenci, `aiin` ve 3., `air` ve sloupci listu): `scripts/f66r_compound_signs_figure.py`
- po změně čtení `g` → `m` (voynich-13, `f660bd9`): moje výpisy stejné; tři obrázky od nočních agentů přegenerované z kopií jejich skriptů ve scratchpadu, liší se jen popiskem `l m` (`f57v_ctyri_radky_jedne_tabulky.jpg`, `f57v_stred_dvojcata.jpg`, `f57v_y_pres_stred.jpg`); archiv `data/kolo_pomucka_2026-10-09` zůstal, jak byl
- → rámečky v `remotefox_analyza_kola.md` (list f66r), pokus 17 na pracovní stránce

### 9. 10. 21:59 · Kapitola „Sémantické teorie“ v analýze kola: `v` jako šipka a jako proměnná (`scripts/f57v_v_arrows_figure.py`, `data/f57v_v_arrows_figure_run.txt`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- RemoteFox: podkapitola semantické teorie, pod ní „v jako šipka“ s relevantními teoriemi a obrázkem (zakroužkovat všechna samostatně stojící `v`, nad ně šipku z kola ven, skrz ně čáru ze středu); další: „v jako proměnná“, všechny páry `v` `r` a podobné, hypotéza „něco jako `?` nebo `*` v regexu“; na konci části o kole
- `v` na kole 14; samostatně 8 (4 značky, 4 místa řady); v položce o dvou znacích 6 (`vs`, `vo`, 4× `169v`)
- co čára protne dál od středu: `v` 1. prstence 309,1°: `dairal` (7,9° vedle jeho středu na 317°); 1. prstenec 196,3°: nic; 3. prstenec 294,0°: `c` řady, `sher`; 4. prstenec 307,1°: `daiin`, mezera řady, mezera 1. prstence; řada 329,8° / 65,2° / 155,0° / 235,5°: `soeos`, `ofol`, `pchchy`, `okal`
- sousedé: `saiin` `v` `saly`; `soeos` `vs` `ar`; `karody` `v` `r`; řada `r` `v` `x`; `f` nebo `p`, `169v`, `t`; `deeodal` `vo` `tchor`; `daro` `v` `daiin` (přes nakreslenou čáru); `o` `v` `l`
- slov prstenců 1, 3 a 4: 55; končí na `s` 8, na `r` 10, na `o` 2, na `l` 11; začíná na `s` 6, na `r` 1, na `o` 15, na `l` 1
- všechny prstence jsou psané hlavami písmen od středu, takže špičkou ven míří každé `v`
- `theory_page_figures.overlaid` má nepovinnou velikost obrázku (výřezy jsou z plného rozlišení skenu)
- → hypotézy a obrázky, žádná nula; tvar `v` porovnán jen od oka

### 9. 10. 22:02 · Čím je psané kolo samo: první pohled, večer 9. 10. 2026 (relace voynich-f0)

- otázka RemoteFox: pokud je celý text šifrovaný, čím je šifrovaná šifrovací pomůcka; nejsou slova na ní nešifrovaná, nebo šifrovaná stejně jako popisky
- `scripts/f57v_words_among_kinds.py`: 65 slov kola (prstenec 1 30, prstenec 3 18, prstenec 4 7, střed 9, vně 1) proti 2000 kusům o stejném počtu slov za sebou z každého druhu; druhy mimo f57v, jak je psán, bez slov se vzácným znakem: text ruky 1 10 246 slov, text ostatních rukou 24 144, popisky 1 115 (ruka 1 260), kruhy a paprsky 2 470; slovo kusu se jinde počítá bez kusu samého
- celé kolo: nikde jinde 0,37 (text ruky 1 0,06 / 0,14 / 0,23 při 5 %, středu a 95 %; ostatní ruce 0,05 / 0,11 / 0,22; popisky 0,15 / 0,37 / 0,49; popisky ruky 1 0,35 / 0,46 / 0,55; kruhy 0,11 / 0,18 / 0,31); jinde víc než pětkrát 0,46 (text 0,58 až 0,83 a 0,60 až 0,89; popisky 0,29 až 0,66; kruhy 0,49 až 0,77); jedno slovo vzorce 0,57 (text 0,66 až 0,91 a 0,60 až 0,83; popisky 0,32 až 0,80; kruhy 0,51 až 0,78); začíná na `q` 0,02 (text ruky 1 střed 0,09, ostatní 0,15; popisky a kruhy 0,00 až 0,08); začíná na `o` 0,34; znaků na slovo 4,85
- střed (9 slov): nikde jinde 0,78; znaků na slovo 7,11 (popisky 2,78 / 5,11 / 6,22, popisky ruky 1 do 6,56, text do 5,56); jedno slovo vzorce 0,33
- čtvrtý prstenec (7 slov): nikde jinde 0,00, ale kus sedmi slov textu má při 5 % taky 0,00: sedm slov nic nerozliší
- obrázek `images/teorie/f57v_slova_jinde.jpg` (`scripts/f57v_words_elsewhere_figure.py`): 30 slov jinde víc než pětkrát, 11 nejvýš pětkrát, 24 nikde; počítáno jako tabulky stránky (`f57v_words.lines_elsewhere`)
- meze: bez zasazené kontroly, jedna podoba textu, míry vybrané mnou; měření s kontrolami a ve všech podobách dělá workflow `kolo-cim-je-psane`
- → oddíl „Čím je psané kolo samo“ v kapitole „Sémantické teorie“ stránky analýzy kola (kapitolu založila relace voynich-13)

### 9. 10. 22:20 · Oprava oddílu „`v` jako šipka“: `v` v páru se znakem šipka není (`scripts/f57v_v_arrows_figure.py`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- oprava téhož večera (RemoteFox: „říkal jsem ať ty párový r neuvažuješ“): `v` v páru se znakem není šipka; `vs` a `v` před `r` mají oranžový kroužek s otazníkem, bez čáry a šipky (`PAIRED`); samostatně stojících `v` je 7 (3 značky, 4 místa řady), všechny tři značky u začátku prstenců (294,0°, 307,1°, 309,1°)
- důvod hypotézy připsán na začátek oddílu: `v` je v celém rukopisu použité jen na tomhle kole

### 9. 10. 22:34 · Úpravy kapitoly „Sémantické teorie“ podle RemoteFox: `vo` s otazníkem, `dairal` jako vsuvka zvlášť, proměnná jen v párech (`scripts/f57v_v_arrows_figure.py`; hlavní relace 9. 10. 2026)

- `vo` třetího prstence má oranžový kroužek s otazníkem jako `vs` a `v` před `r` (`PAIRED`); čtyřikrát `169v` označené není, je zmíněné pod obrázkem
- `dairal` jako vsuvka: vlastní oddíl s rámečkem a obrázkem `images/teorie/f57v_dairal_vsuvka.jpg` (začátek prvního prstence postavený svisle, rámeček kolem `dairal`, kroužek kolem `v`, šipka od slova k `v`)
- inkoust `dairal` leží mezi 309,5° a 316,9°, 1 198 až 1 272 bodů od středu (čteno ze skenu od oka); `v` pod ním na 309,1°, tedy pod prvním znakem slova
- oprava mého údaje výš: `f57v_drawing.OUTSIDE` má 317°, to je konec slova, ne jeho střed; věta „čára jde 7,9° vedle středu toho slova“ byla špatně a ze stránky je pryč
- „`v` jako proměnná“: jen tři páry (`soeos` `vs` `ar`; `karody` `v` `r` `okeey`; `deeodal` `vo` `tchor`), výřezy samostatných `v` a `169v` vynechány; za `v` znaky `s`, `r`, `o`
- ze stránky pryč: bod o špičatějším `v` pod `dairal`, odstavec „Meze“ u šipky, odstavec o tvaru `v` od oka

### 9. 10. 22:51 · Rodina znaku `a`: `a` s čárkami a koncem jako jeden znak (`scripts/a_family.py`, `data/a_family_run.txt`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- RemoteFox: „aiin a ain jsou s vysokou pravděpodobností taky samostatné znaky, to samé air a aiir“; `ar` na čtvrtém prstenci kola „skoro jak jeden znak“; „tohle dej někam jako teorii + tuhle tabulku, do gramatiky“
- text, jak je psán, všechny druhy míst: 38 718 slov, `a` 14 715; v tabulce (0 až 3 čárky × `n`, `r`, `l`, `m`) 14 174, tedy 96,3 %
- `n`: `an` 121, `ain` 1 689, `aiin` 3 937, `aiiin` 121; `r`: `ar` 3 447, `air` 595, `aiir` 131, `aiiir` 2; `l`: `al` 3 219, `ail` 32, `aiil` 13, `aiiil` 4; `m`: `am` 806, `aim` 47, `aiim` 10
- mimo tabulku 541: `s` 89, konec slova 82, `d` 53, `k` 38, `ik` 22, `g` 21, `is` 21, `y` 17
- ostatních pět podob (očištěný, opatrně a volně rozdělený, samostatná slova, bucket): `a` 14 512, v tabulce 14 079 až 14 080 (97,0 %)
- končí slovo / slovo samo: `aiin` 3 892 / 504, `ar` 2 790 / 403, `al` 2 109 / 261, `ain` 1 661 / 113, `am` 777 / 86, `air` 473 / 84, `aiir` 117 / 29, `an` 117 / 5, `aiiin` 119 / 47
- běhy `i`: 7 147, za `a` 6 750 (94,4 %); `n` 6 153: za `ii` 4 131, za `i` 1 718, za `iii` 166, za `a` 121; `r` 7 558, v tabulce 55,2 %; `l` 10 609, v tabulce 30,8 %; `m` 1 064, v tabulce 81,1 % (za `o` 173)
- čtyři nejčastější pokračování: `a` 83,5 % (`iin`, `r`, `l`, `in`), `o` 72,2 % (`k`, `l`, `t`, `r`); slovo končí `a` 82krát (0,6 %), `o` 1 342krát (5,3 %)
- po rukou v tabulce: 94,6 / 97,4 / 97,3 / 94,0 / 94,1 %; podíl `ain` z `ain` + `aiin`: 16 / 39 / 36 / 14 / 18 %
- čísla z rozhovoru (14 829 `a`, 14 231 v tabulce) byla z jednorázového čtení přepisu včetně nečitelných slov; platí čísla výpisu
- → teorie s tabulkou na `docs/gramatika/rodina_a.md`, FAKTA P52; počítání bez nuly a kontroly

### 9. 10. 23:16 · `v` v páru čtené jako zkažené `a` (`scripts/f57v_v_arrows_figure.py`, `data/f57v_v_arrows_figure_run.txt`; hlavní relace 9. 10. 2026 na pokyn RemoteFox)

- RemoteFox: u „v jako proměnná“ přidat teorii, že to může být zmršené `a`; u `vs ar` by se nabízelo spíš `as ar`
- kniha, jak je psána, všechny druhy míst, 38 718 slov: `as` samo 11krát, končí slovo 65krát; `ar` samo 403krát, končí slovo 2 790krát; `ao` samo 0krát, končí slovo jednou
- na kole jako položka: `ar` v prvním a čtvrtém prstenci, `as` a `ao` nikde
- → druhý rámeček v oddílu „`v` jako proměnná“ s tabulkou; tvar jen od oka z výřezu
- týž commit: v oddílu „Dvě hypotézy o znacích textu“ stránky analýzy kola mají obě hypotézy a společná část vlastní nadpisy (RemoteFox: rámečku o `ain` / `air` / `aiin` / `aiir` dát nadpis); odkaz ze stránky rodiny `a` míří na ten nadpis

### 9. 10. 23:22 · Přepis u `v` čtvrtého prstence váhá: `[v:a]` (`scripts/f57v_v_arrows_figure.py`; hlavní relace 9. 10. 2026, upozornění pomocného agenta, pokyn RemoteFox „tohle asi zmínit“)

- `f57v.5` v přepisu začíná `o.[v:a].l.r.m.aiin`; projekt bere první čtení, `v`; jiné `v` kola druhé čtení nemá
- je to zelené `v` na 307,1°, jedno ze tří samostatných značek u začátku prstenců
- výřez `images/teorie/f57v_v_ctvrty_prstenec.jpg` (začátek čtvrtého prstence od `o` po `aiin`, třikrát zvětšeno): znak je oblouček otevřený dolů bez smyčky, `a` v `aiin` smyčku má; čteno od oka
- → zmínka v oddílech „`v` jako šipka“ a „`v` jako proměnná“

### 10. 10. 00:24 · Prázdné pásy kola f57v a dvě doložené pomůcky bez druhého kola (`scripts/f57v_empty_bands.py`, `scripts/f57v_empty_bands_figure.py`, `scripts/f57v_row_folded_figure.py`; relace voynich-f0, 10. 10. 2026; otázka RemoteFox „je možné, že nám jedno dešifrovací kolo chybí? proč jsou mezi těma kruhama se znaky na kole mezery?“)

- osm kružnic proložených zvlášť: středy do 6,4 bodu od sebe, poloměry 514,1 / 600,5 / 678,4 / 781,6 / 871,8 / 972,0 / 1068,9 / 1181,1
- sedm pásů od středu: 4. prstenec 86,5 (inkoust 12,47 % plochy), prázdný 77,9 (0,69 %), 3. prstenec 103,2 (10,61 %), prázdný 90,2 (0,49 %), řada 100,2 (9,28 %), prázdný 96,9 (0,87 %), 1. prstenec 112,2 (9,49 %)
- prázdné pásy narovnané dokola se zvednutým kontrastem: jen prosvítající rostlina z f57r a smyčky vysokých znaků z pásu pod nimi; žádné písmo, tečky ani čárky
- 25 dalších kruhových kreseb s psanými prstenci (ruce 4 a 2), jedna výseč 26° z každé: mezi psanými prstenci postavy, hvězdy a popisky, nebo prstence těsně na sobě; f68v3 má prázdná pole mezi rameny spirály
- sloupec znaků f66r jako proužek: 34 znaků, rozteč 68 bodů, stočený 2 275 bodů; obvody prázdných pásů 4 018 / 5 195 / 6 412, pásu řady 5 793; listy jsou na skenech vysoké 3 633 a 3 551 bodů
- čtvrtý prstenec: 35 položek proti 68 řady; mezi 28 samostatnými znaky má znak 15 ze 17 míst řady, chybí 169 a 172
- přeložená řada (místo proti místu přes deváté): `o` 172, `l` `c`, `d` `y`, `r` 171, `v` 170, `x` `r?`, `k` `t`, `m` 169v; podobné tvary jen `d` `y` a `k` `t`
- protějšky spolu jinde: dvojice znaků před řádky f66r 2 z 15 (`y d`, `o 172`; rozdané znovu 0,66, dvě a víc 263krát z 2000); sousedé čtvrtého prstence 2 z 29 (`r 171`, `d y`; 656krát z 2000); značky prvního a třetího prstence 0 z 12 a 0 z 5
- prameny z rešerše agentů (workflow `kolo-cim-je-psane`), obě místa čtena v OCR tisku: Meister 1906, s. 18, kuriální návod 15. století, sedmnáct písmen pozpátku pod sebe a vlastní znak za prostřední; s. 40 až 42, kotouč kurie za Pavla III. podle G. B. Argentiho, čísla 2 až 9 třikrát dokola rozlišená tečkami, číslo nastavení psané před text („3 Ettnidgh…“)
- → pokusy 18 a 19 v kapitole „Kolo je dešifrovací pomůcka“ pracovní stránky; obrázky `images/teorie/f57v_prazdne_pasy.jpg`, `f57v_prazdne_pasy_dokola.jpg`, `kruhy_knihy_vysece.jpg`, `f57v_rada_prelozena.jpg`, `kotouc_kurie_meister1906.jpg`
- `scripts/f66r_sign_pairs.py`: párování sloupce vytažené do funkce `column_pairs`, výpis beze změny

### 10. 10. 00:38 · Čím je psané kolo samo: výsledek šesti agentů (workflow `kolo-cim-je-psane`; relace voynich-f0, zápis kopie na pozadí, 10. 10. 2026; otázka RemoteFox z 9. 10. večer „čím je šifrovaná šifrovací pomůcka?“)

- tři hledači (druh textu, stavba slov, historie pomůcek) a ke každému oponent; verdikty oponentů: druh 2 drží, 5 oslabené, 2 vyvrácené z 9; stavba 5 drží, 9 oslabené ze 14; historie 4 drží, 8 oslabené, 2 vyvrácené ze 14; na stránky jde znění oponentů
- druh: 41 z 65 slov kola přímo slova knihy; 24 vlastních má věrohodnost dvojic znaků −3,322 (slova psaná jednou: odstavce ruky 1 −3,286, popisky ruky 1 −3,337, ruky 4 −3,191; zamíchaná −5,7 až −6,3; cizí −7,125)
- druh: od odstavců rukou 1, 2, 3 kolo 1,06 až 1,72 bitu na slovo, tak daleko 0 z 300 kusů v pěti podobách; se stejně vzácnými slovy 0,0 % (tři prstence nejvýš 1,0 %); ruka 5 0,0 %
- druh: odstavce ruky 4 (544 slov, 10 stránek s kruhy) hledačka mezi třídami neměla; s nimi tři prstence řečeny jako ony ve 3 / 4 / 5 podobách z 5 (čtenář všech rysů / tvaru / dvojic znaků); celé kolo tak daleko jako 22,3 / 12,0 / 0,0 / 20,0 / 21,3 % jejich kusů
- druh: stranu popisku dělá střed (náskok celku 53 bitů, střed sám 73); střed 7 slov z 9 na `o`, žádné s lavicí; 4 z 9 nápisů řetízky (stejně dlouhé popisky 17,2 a 30,8 % devític, odstavce ruky 1 4,0 %, kruhy 3,5 %)
- druh, vyvráceno: „ruka se mezi druhy nepřenáší“ (čtenář tvaru 72 až 81 %), „tvar posledního slova řádku“ (stejně čteno 37 až 54 % kusů běžného textu ruky 4)
- stavba: model sousedních glyfů 3,390 bitu na krok; stejně nebo výš 11,9 / 66,9 / 32,2 / 39,9 % losů (odstavce / popisky / kruhy / ruka 1); čtvrtina přeházených slov poznána v 91 až 95 %; latina znak za znak (Egerton 747, 7,26 bitu) při desetině slov v 62 až 66 %, při čtvrtině v 96 až 98 %
- stavba: z řady sedmnácti 58,9 % glyfů slov kola; vlastních slov prstence 34,0 % (odstavce 14,6 %, kruhy 24,0 až 25,5 %, popisky 38,5 %)
- stavba: slovo, které kniha nemá, před skupinou značek 12 z 21 (rozdání 7,35; 0,5 %; uvnitř čtvrtiny 2,4 %; po opravě na 16 pohledů 3,5 %), za ní 9 z 21 (24,6 %), aspoň z jedné strany 15 ze 17 (2,7 %); s `vs`, `ar`, `yf`, `vo` jako slovy 9 z 18 (17,4 %), v dělení přepisu 9 z 20 (23,0 %)
- stavba: dvojice sousedů 31 + 21 + 9, stejné pořadí tříd jen `okal` `okal`, stálý posun 0, značky jako klíč −1 / −2 / −5; zasazená čtvrtina poznána v 79 až 100 %; podoba sousedů 11,34 proti 8,73 (2,0 %, po opravě 4,3 %)
- korpus: kus `d` opatrného řezu jen díky f57v (9 z 98 proti 4 z 93, práh 5 %); 118 řádků z 38 540 a `vor`; druhý počet 115 z 37 975, 101 kusů místo 102
- historie: klíče kanceláří otevřeně a v úschově; Fontana BSB Cod. icon. 242 f. 1r řada 21 znaků šifry bez latinky; Trithemius, Steganographia III, klíč i ukázky šifrou; Mantova 1401 abeceda pozpátku pod sebou; milánský nomenklátor s obyčejnými slovy na straně šifry; kuriální návod se 17 písmeny a kotouč kurie jsou v pokusu 19
- archiv `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/`: 133 souborů, 5,6 MB (skripty, výpisy, poznámky, `vysledek.json`, tři obrázky z dat projektu); nevzato: `stazene/` a texty vytažené z cizích článků, obrázky z článků a ze skenů knihoven, mezipaměti, 42 prázdných souborů, 23 kopií výpisů do bajtu stejných s původními
- → oddíl „Čím je psané kolo samo“ na stránce analýzy kola přepsaný podle měření (teorie v rámečku, oprava prvního pohledu, co platí, co je slabé, co padlo, co testy nevidí, prameny); obrázky `images/teorie/f57v_slova_kola_a_neslova.png` a `f57v_vlastni_slova_u_znacek.jpg`; `remotefox_analyza_kola_pokusy.md` dva zápisy a deník; `docs/FAKTA.md` I88, I89 a dvě odrážky v oddílu J; `TODO.md` dva body
- obrázek hledačky `druh/kolo_druh.png` na stránku nešel: nemá třídu odstavců ruky 4, která závěr změnila

### 10. 10. 01:03 · Kresba v levém dolním rohu f66r: ležící postava, dva kruhy a válec (`scripts/f66r_corner_drawing_figure.py`; relace voynich-f0, 10. 10. 2026; RemoteFox: „pro chybějící kolo mluví ten obrázek dole naproti. je to ležící člověk, a u něj dvě kola a nějaký hrnec nebo něco“)

- poznámka v přepisu (ZL3b-n, hlavička f66r): „a picture of a woman lying down (dead?). To the left of the woman are two circles and a cylinder. Above her are four words in Voynich text. To the far left are four words in a different hand and a different alphabet.“
- rozsah inkoustu na skenu: menší kruh 51 × 55 bodů, větší 72 × 62, válec 77 × 82; menší kruh 0,71 většího, válec 1,07 většího kruhu
- menší kruh: tenký obrys, uvnitř tečky; větší: silný obrys, uvnitř čárky; hrdlo válce vybarvené okrově
- popisek nad postavou: `otcheo,daiin chty ykees,cheg` (lokus f66r.82)
- znak „jako dvojka na boku“ vpravo dole, o kterém přepis taky píše: na skenu leží na listu pod ustřiženým rohem f66, ne na f66r; neřešeno
- → obrázek `images/teorie/f66r_kresba_dole.jpg` a odrážky v pokusu 20

### 10. 10. 01:03 · Kolo f57v jako dvě kola po dvou pásech (`scripts/f57v_two_wheels.py`; relace voynich-f0, 10. 10. 2026; RemoteFox nad kresbou f66r: „to jsou dvě kola… dva pásy po dvou, nikoliv pět nebo čtyři… abeceda je tam 2x, 4x v kruhu 2 a 1x v kruhu 4… nemá smysl posouvat cokoliv dalšího… jeden ten kruh je menší než druhý“)

- řez v prázdném pásu: mezi 4. a 3. prstencem dá vnitřní kolo 0,51 až 0,57 vnějšího (středem 0,54), mezi 3. prstencem a řadou 0,66 až 0,74 (0,70), mezi řadou a 1. prstencem 0,82 až 0,90 (0,86); kresba f66r: kruhy 51 a 72 bodů, menší 0,71 většího
- vnější kolo: 1. prstenec 51 položek, řada 68; vnitřní: 3. prstenec 31, 4. prstenec 35
- vnitřní kolo jako pevná tabulka (položka 4. prstence a co má nad sebou 3. prstenec): ve výpisu; okem `dar` pod `deeodal`, `teodar` pod `tchor`, `l` pod `lkeeol`, `s` `y` nad `ar` `o`
- vnitřní kolo (3. a 4. prstenec a střed) otáčené vcelku po 0,5°, stejná položka proti stejné na jednom paprsku přes obě kola: medián 3, 95 % 6, nejvíc 8; nakreslená poloha 5 (`l`, `r`, `y`, `d` 4. prstence pod řadou, `d` pod `d` 1. prstence); osm při 253,5° a při 309,0° až 310,5°
- zobáčky: `v` 4. prstence pod `v` řady při 21,0° až 24,5°, 116,5° až 120,0°, 206,0° až 209,5°, 286,5° až 290,0°; `vo` a `v` 3. prstence pod `v` a 169v řady naráz při 61,0°, 154,5° až 155,0°, 247,0° až 248,5°; nejblíž jsou si na 34,5°
- → pokus 20 v kapitole „Kolo je dešifrovací pomůcka“; obrázek `images/teorie/f57v_dve_kola.jpg`; polohy z pokusů 5, 6 a 15 (prstence točené zvlášť) pod touhle hypotézou neplatí tak, jak jsou zapsané
- → táž hypotéza s třemi obrázky i jako oddíl „Kolo jako dvě kola po dvou pásech“ v kapitole Sémantické teorie stránky analýzy kola (RemoteFox: „dala jsi do analýzy? kapitola sémantická analýza co tam už je“)

### 10. 10. 01:42 · Hra na dvou kolech: srovnané `y` a `o` a co stojí pod znaky řady (`scripts/f57v_aligned_pair.py`; relace voynich-f0, 10. 10. 2026; RemoteFox: „hackni to teď… srovnáš písmena, dekonstruuješ slova a skáčeš po segmentech“, „xmy dar lvk mi vypadlo z prvních 3 slov u rary/y“)

- `y` 4. prstence pod `o` řady a `o` pod `y` naráz: vnitřní kolo o 21,0° až 24,0°, 105,5° až 110,0°, 189,5° až 191,5° a 194,0°, 292,0° až 292,5°
- při 22,5° pod `f`/`p` řady ve 4. prstenci `m`, `l`, `y`, `sheky`; pod `t` `aiin`, mezera, `dar`, mezera; pod `d` mezera, mezera, `t`, `otodal`, ve 3. prstenci `lkeeol` (a do 3° `v` a `k`); celá tabulka 17 × 4 ve výpisu
- míst řady s celým slovem 4. prstence pod sebou: 14 při tomhle natočení; přes všechna natočení medián 15, rozsah 12 až 17
- `y` a `d` (`qor`) naráz při 32,5° až 35,5°; `s` `sh`, `f` 169, `x` `air`, `d` `sh` žádná poloha (`sh`, 169 a `air` nejsou samostatné znaky 4. prstence)
- předtím ve scratchpadu (bez skriptu v repozitáři): psané dvojice jako znak řady nad znakem 4. prstence přes 720 poloh: dvojice sloupce medián 2, 95 % 5, nejvíc 6 ze 14 (192,5°, 243,5° až 245,5°, 294,0°), zobáček pod zobáčkem 5; podobná slova obou kol proti sobě: nejvíc 15 společných znaků, slova 1. prstence rozdaná znovu medián 15, 95 % 19
- → pokus 21 v kapitole „Kolo je dešifrovací pomůcka“; obrázek `images/teorie/f57v_srovnane_y_o.jpg`
- oprava téhož dne: RemoteFox to tak nedělal („já to nedělal z té tabulky, otáčel jsem disk“; snímek otočného kola): první `o` 4. prstence (300,6°) pod `y` první čtvrtiny řady (29,6°), vnitřní kolo o 89,0°; slovo řádku bez přidaného začátku se najde na 3. prstenci a čte se znak řady nad ním; druhé `daiin` leží pod `x` `k`, `otey` pod `o` `l`, `ofchey` pod `r` `v` `x`, `shes` pod `k` `m`; celý seznam ve výpisu, obrázek `images/teorie/f57v_o_pod_y.jpg`
- položek 3. prstence pod znakem řady, kterým začínají, při 89,0°: 4 (`otey`, `dkedar`, `x`, `dal`); přes 720 poloh medián 3, 95 % 5, nejvíc 7 (ve scratchpadu)

### 10. 10. 02:21 · Znak před řádkem jako nastavení dvou kol, a řádek jako úsek prstence (`scripts/f66r_setting_by_sign.py`, `scripts/f66r_ring_stretch_of_line.py`; relace voynich-f0, 10. 10. 2026; RemoteFox: „rozděl si to do tabulek a crackuj, odpočítej po znacích, různé hypotézy normalizace… je aiin jeden znak nebo jedno slovo? hraj si“)

- řádky: 32, prvních 13 z přepisu RemoteFox (`papir_prepis.txt`), zbytek čtení projektu; 26 má znak, který stojí v řadě
- nastavení: značka vnitřního kola (první `o` 4. prstence, `v` 4. prstence, `v` 3. prstence) pod znakem řádku v řadě, čtvrtina 1 až 4; směr 4. prstenec → řada a řada → 4. prstenec; místo první od značky / další po směru hodin po slovech / po řádku; jak je psáno / `a` s čárkami a koncem jako jeden znak: 144 způsobů
- míra: index koincidence výstupu slitého přes všechny řádky; nula: znaky rozdané mezi řádky znovu, 300krát; kontrola: zasazený list (znaky řady s četností 1/pořadí zapsané přes kola při nastavení znaku řádku), 100 rozdání
- skutečný list: nejmenší podíl rozdání se stejně vysokým indexem 19,7 %, žádný způsob pod 5 %; index 0,061 až 0,118
- zasazený list poznán (podíl nejvýš 5 %): 72 ze 72 ve směru 4. prstenec → řada, 49 ze 72 opačně
- úsek prstence v řádku (slovo prstence celé ve slově řádku, nejvýš jedna změna ze čtyř glyfů; běh slov po pořádku, po směru i proti; nula: slova prstence rozdaná po svých místech, 200krát), sloučené čtení: řádek 1 a 3. prstenec, běh 6,4, 0 z 200 (`daiin` `otey` `ofchey` `shes` `okeeod`); řádek 14 a 3. prstenec, běh 3,4, 0 z 200 (`daiin` `otal` `daro` `daiin`); jak je psáno: řádek 1 a 1. prstenec (`daiir` `otey` `dshdy` `dkals`), 0 z 200, řádek 8 a 1. prstenec 1,0 %; s `aiin` jako jedním znakem jen řádek 1
- ve scratchpadu: po sloučení má slova 3. prstenec `otey`, `okeeod`, `daiin`, `otal` v sobě většina řádků bez ohledu na znak
- → pokus 22 v kapitole „Kolo je dešifrovací pomůcka“

### 10. 10. 02:25 · Obrázek dvojic značek s `l m`, sbalený oddíl o čáře, hypotézy na konec (`scripts/f57v_pair_shapes_figure.py`; relace voynich-13, 10. 10. 2026; RemoteFox: „tady je pořád lg, žádný g není, je to m, přegeneruj“)

- `images/znacky/f57v_dvojice_tvary.jpg` (commit `7d5833d`, 6. 10.) neměl v repozitáři skript; přegenerování po změně `g` → `m` z 9. 10. šlo po skriptech, a tak ho minulo
- nový skript bere skupiny značek z `f57v_reading.joined` přes `f57v_ring_order.things` a `mark_groups`; kreslí 11 skupin (`SHOWN`): 1 `o d` `soefchees`, 3 `o d` `okeeod`, 1 `s y` `daiir`, 3 `s y` `chedaiin`, 1 `l m` `sos`, 3 `l o` `lkeeol`, 1 `f o` `rkedam`, 1 `a r` `opaiin`, 1 `v r` `okeey`, 1 `d o l` `shkeal`, 1 `o k` `sher`
- výřez: pás prstence (1: 1066 až 1190, 3: 672 až 788 bodů od středu) od 40 bodů skenu před první značkou po 40 bodů za koncem slova, narovnaný, zvětšený 2,5krát; skupina `l m` začíná na 9,45°, slovo `sos` končí na 20,50°
- nekreslené skupiny značek dnešního čtení: 1 `sh`, 1 `v`, 1 `vs ar`, 3 `@172;`, 3 `k`, 3 `sh`, 3 `v`, 3 `vo`, 3 `x`, 3 `yf`
- stránka analýzy kola: v tabulce hypotéz u deváté `l m` (měřeno jako `l g`, I76); věta o čáře na začátku je nadpis čtvrté úrovně se sbaleným obrázkem; kapitola „Hypotézy k ověření“ přesunutá na konec souboru, kotva stejná
- beze změny: `images/znacky/f57v_dvojice.jpg` (skript `f57v_mark_pairs.py` čte tabulku přepisu, měření I37) má `l g` dál
- oddíl „Poznámka k hypotézám 3 a 4“ přesunutý z konce stránky do kapitoly „Prstence 1 a 3: rewrite rules“ za „Dva příklady pravidla“ (RemoteFox: „tohle dává smysl u těch rewrite rules“); kotva stejná, z řádku 4 tabulky hypotéz na něj vede odkaz

### 10. 10. 07:36 · Tabulka švu proti kolu: nastavení řádku, třináct čtení skupiny značek (`line_setting.py`, `f57v_mark_readings.py`, `seam_table_figure.py`; relace voynich-b8, 10. 10. 2026 ráno)

RemoteFox chtěl z gramatiky a z četností odvodit, jak se kolem pracuje: tabulka „poslední znak → další slovo“ má být vidět na kole. Nejdřív jsem místo toho změřila, jestli je v textu nastavení řádku (jeho slova: „ujetá na dělání statistik a psaní paperů“, „je to šifra, slova se k sobě nehodí a nikdy hodit nebudou“). Potom to, co chtěl: tabulka proti skupinám značek. Do skillu `voynich` je na jeho pokyn zapsaná celá tabulka švu a dvě věci, které se neměří znovu (kolo je šifrovací pomůcka; že se slova k sobě nehodí, je výchozí bod).

- tabulka švu, bucket korpus, `data/seam_table_figure_run.txt`: konec slova říká o prvním znaku dalšího slova 0,264 bitu (ruce 2 a 3; 19 799 dvojic) a 0,136 (ruka 1; 8 594), o začátku 0,116 a 0,045, o koncovce 0,031 a 0,017
- nastavení řádku, `data/line_setting_run.txt`: ruce 2 a 3, vlastní řádek minus sousední na 4 až 8 míst −2,4 až +1,5 odchylky (7 rysů, 6 podob); zasazené do poloviny slov +3,9 až +17,0 u začátku, jádra a prvního znaku, do čtvrtiny −0,3 až +4,1; sousední minus ostatní řádky stránky +4,1 až +6,1 (slovo, koncovka); ruka 1 začátek +1,6 až +2,1, šev +1,5 až +2,5; ruka 5 rychlý počet +0,6 a −0,4 proti +6 až +9
- předpověď u nastavení řádku vyšla pro ruce 2 a 3 (daleko do dvou odchylek kromě koncovky, která je pod: −2,4); že blízko bude nad nulou u slova, jádra a koncovky, proti sousednímu řádku nevyšlo (−3,6 až +1,9)
- hrubá síla „znak proti znaku“ (scratch, bez výpisu): 5 794 čtení kola, všechna horší než žádné; brala jen první znak položky, takže `ch` uvnitř slov nenabízela; není to výsledek
- třináct čtení skupiny značek, `data/f57v_mark_readings_run.txt`: A (poslední značka je konec) 12 ze 14, ruka 1 11 ze 13; B (první značka) 4 z 9; C (konec slova před skupinou) 12 z 18; D 5 ze 7, E 3 z 5; H 1 z 5; J 1 z 12, K 0 z 12
- čtení A pro každé slovo: první prstenec po značce 8 z 8, po slově 8 z 19; třetí 4 ze 6 a 6 z 9; o dvě položky zpět 5 z 12 a 3 z 12; proti směru hodin 1 ze 6 a 7 z 19; f66r znak před řádkem 8 z 21
- od textu ke kolu: 35 pravidel (aspoň 100 dvojic, začátek aspoň v 55 %), 14 má místo na prstencích 1, 3, 4, míst 27, z nich 22 nese začátek pravidla
- nezávislá recenze měření nastavení řádku zadaná v 07:13 a zastavená na pokyn; soubor recenze nevznikl
- → skupina značek se slovem se čte jako příklad pravidla švu, poslední značka je konec (I90, slabé, bez nuly); nastavení vlastní každému řádku u rukou 2 a 3 není od poloviny slov výš (I91, bez recenze)

### 10. 10. 07:42 · Závisejí na sobě slova po dešifrování posledním znakem předchozího slova? (`state_tagged_words.py`, `data/state_tagged_words_run.txt`; voynich-e1)

Otázka RemoteFox 10. 10. 2026 ráno: kolo se při šifrování točí, klíčem je možná poslední znak předchozího slova; co se stane se statistikou textu po pokusu o dešifrování. Zapsáno jako pokus 23 na pracovní stránce spojení, obrázek `images/teorie/slova_po_desifrovani_stavem.png`. Řádek FAKTA k tomu není a recenzí to neprošlo.

- míra: bity na slovo mimo vzorek, řetěz modelů (unigram; šev; dva znaky zpět; slovo před; slovo před označené stavem), sudé bloky 20 řádků učí, liché zkoušejí
- rukopis, ruce 1, 2, 3 a 2+3, šest podob, volné tvary sloučené: šev 0,023 až 0,339; slovo před nad šev 0,002 až 0,015 (rozdaná slova 0,000 až 0,002); označení stavem navíc 0,000 až 0,002 (rozdaná 0,000 až 0,001); dva znaky zpět 0,000 až 0,006 (rozdaná 0,000 až 0,003)
- dvanáct textů z `data/period` po 25 000 slovech, otevřeně: slovo před 0,162 až 0,744, označení navíc 0,002 až 0,021
- tytéž texty, stav posouvá jen první písmeno, 10 % chyb: šev 0,332 až 1,171, slovo před 0,040 až 0,302
- tytéž texty, stav mění celé slovo (bloky osmi podle četnosti), 10 % chyb: šev 0,000, slovo před 0,019 až 0,169, označení navíc 0,010 až 0,101 (rozdaná 0,000 až 0,021; u každého textu aspoň čtyřikrát víc)
- → označení stavem v rukopisu nepřidá nic; klíč „poslední znak předchozího slova“ sám slova ve větu neskládá. Test najde jen část vazby jazyka a nevidí stav mimo text, víc slov za jednu věc ani přeházení v řádku

### 10. 10. 08:16 · Úklid obou stránek o kole (bez skriptu; voynich-e1)

Pokyny RemoteFox 10. 10. 2026 dopoledne: pokusy mají mít nadpisy a odkazy; co je na stránce analýzy, na to pracovní stránka jen odkazuje; nový oddíl o značkách sloučit. Není to měření, řádek FAKTA k tomu není.

- pokusy 1 až 23 na pracovní stránce spojení: nadpis `#### Pokus N: název`, seznam s odkazy na začátku „Pokusů“, zmínky „pokus N“ vedou na kotvu (32 na pracovní stránce, 4 na stránce analýzy, 6 v `ZMENY.md`)
- „Je kolo tabulka švu?“ přestěhováno na stránku analýzy pod „Značky a slovo jako příklad pravidla“ jako „Sousední položky kola jako šev“; na pracovní stránce zůstal nadpis s odkazem
- pokus 20 zkrácen na tabulku vnitřního kola a zkoušené polohy; obrázek prázdných pásů v pokusu 18 a obrázek háčků v teorii 3 nahrazeny odkazem
- → text nálezů a čísla beze změny; stěhovalo se a mazalo jen to, co stálo dvakrát


### 10. 10. 09:32 · Dva řádky bloku f66r jako tentýž text přes dvě nastavení dvou kol: sedm lamačů (workflow `kolo-dve-nastaveni`, snímek `data/kolo_dve_nastaveni_2026-10-10/`; relace voynich-f0, 10. 10. 2026, 03:28 až 09:20; RemoteFox: „doslova máš i papír, kde jsou poznamenaná nastavení toho kola, a 2× ten samý text čtený přes dvoje nastavení, jednou jako yo a podruhé jako oy“)

Každý lamač jedna rodina postupů; ladění na blocích `rary` a `qor`, zmrazení, odložené bloky; nuly: sloupce přeházené, znaky rozdané mezi řádky, kolo rozdané; zasazený list; oprava na počet obměn. Dva výsledky šly ke kontrolorovi. Bloky prvních třinácti řádků podle přepisu RemoteFox, ostatní podle projektu.

- záměna přes řadu a čtvrtý prstenec (11 400 obměn): zmrazený postup na odložených 18 shod z 92 proti 12,8 ± 2,4 (1,8 až 3,0 %), nejlepší obměna mřížky 2,90 a stejně dobrou má 78,6 % přeházených listů; zasazené listy nalezeny 8 z 10 a 10 z 10
- prstenec jako předloha (316): 27 odložených řádků, rozdaný prstenec stejně dobrý ve 43 %; jednotlivě jen f66r.50 (0 z 1000) a f66r.63 (8 z 1000); řádek 51 proti devíti buňkám řádku 50: 0 až 4,5 bodu proti 13,0 až 15,0
- kusy slov na kotoučích (73): 14 proti 9,59 (12 %); zbytek slova stejný ve 2 sloupcích ze 160 (přeházené 2,4)
- skupiny značek (317): 5 shod z 50 proti 1,73 (1,1 %; krát osm 8,8 %); kontrolor: 1,0 až 1,4 %, po opravě 9 až 11 %, všech pět shod ve dvou blocích se stejným nastavením (`salf` a `qolsa`), ve dvojicích s různým nastavením 0 z 18; nepotvrzeno
- znak zabalený do slova (9 482): zmrazený postup 6 ze 135 proti 6,66 (72 %); nejlepší z jedenácti zmrazených 1,9 %, krát jedenáct 20 %, a ten nepoužívá znak ani kolo; kontrolor nepotvrdil
- kolo jako tabulka (394): 1 shoda z 39 (45 až 52 %)
- volná ruka (172): 28 ze 78 (55 až 93 %)
- všem stejně: stejné slovo ve stejném sloupci dvou řádků bloku 0krát ve 158 sloupcích; poslední znak stejný ve 47 ze 129 (45,3 ± 3,8); 40 % znaků listu nestojí samostatně na řadě ani na čtvrtém prstenci
- čtvrtky podle počtu, můj přepočet (`hlavni/check_claims.py`): řezy prvního prstence 28,5°, 121,4°, 221,2°, třetího 25,8°, 122,1°, 221,8°; od sebe 2,7°, 0,7°, 0,6°; položky v jiném pořadí, šířky a mezery zachované: stejně těsně 10 z 5000; lamač: po opravě na 4 až 18 prohlédnutých dělení 1,3 až 5,8 %, se `saly` jako třemi položkami 13 %
- sloupec znaků po řadě jako kruhu, můj přepočet: 17 kroků z 22 je o 1 až 8 míst dopředu; znaky rozdané znovu 25 z 20 000
- znaky bloku jako jedna poloha kola (každý znak na čtvrtém prstenci pod dalším na řadě, poslední pod prvním, do 2,65°): bloky projektu 6 ze 6 (`y o` 107,8° s odchylkou 0,05°, `y d o` 351,6°, `x t` 309,1°, `r t` 27,5°, `o x p` 32,5°); kontrolor: jeden blok náhodou 54 %, šest naráz 0,4 až 3,5 %, s dvojicí `y o` jednou 0,5 až 17 %, při stejných buňkách 2 ze 6; s opravenými bloky 7 z 8 (`y f` 102,9°, `o x` 34,6°, `p d` 300,5°, `f y o` ne)
- oprava bloků (RemoteFox; `scripts/f66r_blocks_figure.py`): `salf` stojí 23 bodů pod řádkem 63 (znak `y`) a 48 nad řádkem 64; `raral` 12 bodů pod řádkem 80 (znak `p`); pravidlo `groups_of_signs` bere nejbližší znak a znaky stojí 10 až 30 bodů nad svým řádkem
- → postup, kterým z jednoho řádku bloku vyjde druhý, není žádný ze zkoušených; úplnou šifru těch druhů by testy viděly, částečnou (pod třetinu slov), stav závislý na napsaných slovech a volbu mezi místy téhož znaku ne. Bloky od řádku 63 dolů je třeba vzít z přepisu RemoteFox a odložené běhy zopakovat

### 10. 10. 09:58 · Značky kola jako přepisovací pravidla: tři čtenáři čtou, co z kola vyleze (workflow `kolo-cteni`, snímek `data/kolo_cteni_2026-10-10/`; relace voynich-f0, 10. 10. 2026, 07:10 až 09:50; RemoteFox: „pustit agenta, co si vezme ty rewrite rules, jakože ty písmena, co tam jsou, a zkusí… odhadnout, co to může být? co tam stojí za větu a co to může být?“)

Tři čtenáři, každý s jiným pohledem; čtení = tabulka a postup, postavené na malém kusu a použité beze změny na neviděný kus; pět nejsilnějších návrhů ke kontrolorovi (přepočet, volné volby, stejné čtení na textu, který nic znamenat nemůže). Bloky listu od řádku 63 dolů podle projektu.

- všichni tři: nic čitelného; 17 návrhů (6, 7, 4), jako čtení nepřežil žádný z pěti kontrolovaných
- krok na `pdaiin` při 107,8° (blok `rary`): `p` jako `f` → `c`, `d` → `r?` (druhé `d` → `p`), `aiin` → `169`; dvanáct řádků šesti bloků při vlastní poloze: podíl stejných dvojic 0,083, při náhodném natočení 0,092 (73 % losů aspoň tolik)
- značky jako písmena: 25 různých znaků na 118 místech (řada 17, třetí prstenec 15, první 22, čtvrtý 30, sloupec listu 34); jedna tabulka pro 101 znaků: latina −1074,9 proti −1092,7 ± 17,1 u přeházených, pravé texty té délky −828 až −889 a poznány 24 z 24; značky prstenců 1 a 3 berou 27 z 31 znaků řady z míst 1 až 9
- kontrolor značek: rozdané značky dají obraz kola v 0,10 %; spojené skupiny jsou slovo nebo znak knihy v 11 ze 14 (rozdané 6,0); volné skupiny znaků na běžných stránkách (72) mají `o` nebo háček v 92 %; čtení „páry kolem `o` a háčku“ nepřežilo (24 volných voleb, ne 2)
- páry jako pravidla: z jedenácti rozdílů mezi slovy třetího prstence a opisem na listu jdou jako skupina značek zapsat dva; kontrolor čtení „pár je spoj“: 35 volných voleb na 27 znaků, množinu tří znaků dá 7,4 až 29,5 % rozdaných kol, skutečné spoje textu nesou `l`, `r`, `y` (75 až 81 %)
- řádek 51 jako řada čísel: sedm z devíti slov začíná stejně jen po vypuštění `q`; kniha má 59 takových míst, stránky se slovy rozdanými znovu 35; `ok` otvírá 23 % slov knihy, nejčastější začátek ve čtyřech jazycích 5 až 7 %, arabština se členem 21 %
- začátek třetího prstence třikrát: f57v `daiin otey ofchey`, f66r.50 `pdaiin oteedy opchedy`, f86v5.7 `pdaiin qoteedy opchey`; jediný třislovný začátek odstavce, který se opakuje (734 začátků, 2048 způsobů slučování); náhoda 1,65 %, s `pdaiin` jako prvním slovem 0,40 %; další místo kdekoli při známém f66r.50 asi 13 %; slova 4 až 9 obou řádků se neshodují; ověřeno v přepisu (`scripts/opening_thrice_figure.py`)
- viděno jednou po měření: f86v6.36 začíná `dairal daiin`, f86v6.40 `daiin ar qotal`
- řádek 63: podle čtenáře sedí na prstenec stejně dobře 317 z 5340 řádků knihy
- → přes řadu se text nečte a páry nejsou záměna písmen; nezkoušeno víc znaků za písmeno, slabiky, prázdné znaky a tabulka se stavem. Ustálený začátek na třech místech je místo pro zkoušení otevřených slov

### 10. 10. 22:49 · Pravidlo švu jako dané: tři čtenáři sundávají začátky slov a čtou prstence jako tabulku spojů (workflow `kolo-cteni-sev`, snímek `data/kolo_cteni_sev_2026-10-10/`; relace voynich-f0, 10. 10. 2026, 17:36 až 22:48; RemoteFox poslal odkaz na oddíl „Značky a slovo jako příklad pravidla“: tohle jsou přepisovací pravidla, která myslel)

Tři čtenáři (začátky dolů a co zbude; prstence 1 a 3 jako tabulka příkladů; totéž psané dvakrát), každý se dvěma kontrolory (vlastní kód, výchozí „vyvráceno“; zadání z doby před pokynem „hypotézy, ne soudy“). Tabulka švu: podoba bucket, ruce 1 až 3, `t` jako `k`, `f` jako `p`, `sh` jako `ch`. Moje ověření na položkách kola a v přepisu: `hlavni/check_sev.py`, `hlavni/seam_cells_run.txt`, `scripts/f57v_join_four_times_figure.py`. Bloky listu podle projektu.

- všichni tři: nic čitelného; 16 návrhů (7, 4, 5), šest u kontrolorů, jako čtení textu neuznán žádný
- spoj nad 170 a 171 v prvním prstenci: kopie 1 `sos` `okey`, 2 `daiir` `otey`, 3 `v r` `okeey` (o místo dál, pod `y`), 4 `dydas` `o k`; tabulka: po `-s` před `k` `o` 51 % (121 dvojic), po `-r` 58 % (941); položky prstence rozdané znovu (5000): `o` s vysokým znakem na místě ve všech čtyřech kopiích 45krát, hned za položkou na `s` nebo `r` 0krát
- třetí prstenec pod 169: `o d`, `s y`, `vo`, `aiin`; I90 s `aiin` jako značkou 13 z 15 (bez ní 12 ze 14); slova rozdaná mezi skupiny 7,7 z 15, 13 a víc v 0,3 % z 10 000 (bez `aiin` 0,5 %; ruka 1 0,6 až 0,7 %); jen slova se začátkem 6 ze 7, rozdaná 7 % (ruka 1 16 až 19 %); první prstenec po značce 8 z 8, značky rozdané do mezer 13krát z 5000; třetí prstenec 4 ze 6, rozdané 28 %
- f66r.50 proti třetímu prstenci: `ypches` a `shes`, `cholpchd` a `o d`, `okedals` a `okeeod`; slov na `d` 527 z 33 725 (1,6 %), na f66r 9 z 290 (3,1 %); po slově na `d`: `qo` s vysokým znakem 71, `o` s vysokým znakem 47, jiné 283; řádků se slovem na `d` a `o` s vysokým znakem za ním 47 ze 4130; kontrolor: rozdaný prstenec 0,08 až 0,47 % z 20 000, jiné první řádky 0 až 1 z 676; řádky 51 až 53 nepokračují (9 až 94 %)
- `dairal`: f57v, f66r.68 (`dair aly dairal dolarshy`), f67v1.27 (`okeeodaiin saii dairal`), f86v6.36 (`dairal daiin qokar`), f115v.39 (`dairal chain`); f86v6.40 `daiin ar qotal`, f86v6.42 `otaiin qokain otal otal`; slova stránky rozdaná znovu: oba začátky řádků 0krát z 5000, `dairal daiin` 1,0 %; kontrolor se známým začátkem na místě: tři místa na stránkách začátku a vedle 1,25 až 7,5 %, tři různé řady na třech jmenovaných stránkách 0 až 0,75 %; řádky 34 až 44 f86v6 22 % `k` + znak rodiny `aiin`, 8 % `kal`; vzácnější slova kola: f86v5 a f86v6 pořadí 159 a 166 z 226, f66r první (40 proti 15,8)
- začátek slova: zbytek slova o něm říká −0,02 / +0,05 / +0,01 bitu (ruce 1 / 2 / 3), 81 jazyků 0,23 až 1,10; tabulka mimo vlastní text: list 198 z 260 (přeházené 163,3), f57r a f66v 125 ze 173 (105,4), zbytek ruky 5 191 z 333, ruka 4 271 ze 429, f115r 308 ze 410, 13 řádků RemoteFox 79 z 98 (63,9); psaný začátek je nejčastější ve svém políčku u 71 až 74 %; volný zbytek 1,0 až 1,2 bitu; 38 až 45 % švu zůstává v prvním znaku zbytku; slovo před přidá u ruky 1 0,018 bitu, u rukou 2 a 3 0,144 a 0,105
- zbytek slova: hlava nad 1 % deset podob (3,08 bitu), ocas patnáct (3,98), hlava s řadou `e` šestnáct (4,13); 75,0 % zbytků jeden kus (585 dobových textů ve znacích rukopisu: střed 18 %, nejvíc 42 %); 17 sloučených ocasů 93,0 %; bez `e` před `aiin`, `ain`, `air`, `ar`, `al`, `am`, `l`, `r` 92 až 100 %; list 191 různých zbytků ve 294 slovech
- tři zápisy začátku: stránky mezi sebou 2 rozdíly, od kola 5 a 5; `tey` 7 % a `fchey` 12 % tvarů ruky 1; `otey` → `oteedy`, `qoteedy`, `okeey` (ruka 5 jedno `e` v 62 %, ruka 2 v 57 %); podoba při opakované trojici: celé slovo 22,5 % proti 21,3 ± 0,3, počet `e` 58,8 proti 59,4 ± 0,5
- kolo: `ee` nebo `eee` po značce 7 z 21, po slově 0 z 27; slova jinde nepsaná: samotné mezi skupinami 6 z 9, dvojice 5 z 10, řady tří a víc 6 z 29 (rozdaná 0,2 %; s dělením podle přepisu 24 až 27 %); před skupinou 12 z 21, za ní 9 z 20; 172 před slovem z `aiin` třikrát (kolo, f66r.71, f66r.74 se znakem 195)
- nevyšlo: zbytek jako znak abecedy, počet, slabiky (0,0 až 0,2 proti 0,7 až 1,4), kostry slov (0,05 až 0,15 proti 0,11 až 0,91, střed 0,40), věta v přeházeném pořadí (ruce 2 a 3 pod všemi 84 jazyky), tabulka rukou (totéž co zvyk ruky), značky počtu (63 % proti 60 %)
- → šest hypotéz s účtem v pokusu 26; data přidaná k teoriím „`v` jako proměnná“, „`dairal` jako vsuvka“, „`aiin` jako jeden znak“ a k oddílu o značkách na stránce analýzy kola

### 11. 10. 00:27 · Sedm pravidelností textu hledaných na kole a čtyři postupy použití (workflow `kolo-jako-navod`, snímek `data/kolo_jako_navod_2026-10-10/`; relace voynich-f0, 10. 10. 2026, 18:11 až 11. 10., 00:25; RemoteFox: „Já chtěl, aby to zkusila nějaká AI, podívala se, co na tom sedí a nesedí, a zkusila zformovat hypotézy.“)

Zadání podle kapitoly „Zadání pro další model“ pracovní stránky: list f57v je popis šifrovací pomůcky, to se neověřuje; hledají se hypotézy s účtem „sedí k z n, nesedí kde, další pohled“. Sedm agentů, každý jedna změřená pravidelnost textu napsaná jako tabulka a hledaná na kole všemi způsoby čtení (klíče `zacatek_radku`, `prvni_radek`, `konec_radku`, `vysoky_znak`, `pocty`, `stavba_slova`, `sev_zbytek`), osmý (`postupy`) z jejich hlášení složil postupy použití a prošel je rukou na `pdaiin oteedy opchedy` a na řádku f66r.51. Osm agentů, žádná chyba, 5 h 42 min. Vyšlo 45 hypotéz a čtyři postupy; čitelný text žádný a žádný postup neříká, kudy vstupuje otevřený text. Zapsáno jako pokus 27 pracovní stránky; co stojí na kole, je přepočítané v `scripts/wheel_as_manual_figures.py` (`data/wheel_as_manual_figures_run.txt`) a shoduje se. Čísla z textu knihy počítá podruhé workflow `kolo-navod-prepocet` (od 10. 10., 23:55).

- začátek řádku: slovo kola bez psané značky před sebou začíná na `d`, `y`, `s`, `t`, `p` u 22 z 37, slovo hned za značkou u 4 z 18 (text: 56,3 % prvních slov řádků, 17,4 % slov uvnitř); po čáře nebo po znaku, kterým kniha nepíše, 6 ze 6; rozdaná slova 272 z 20 000; s dělením položek podle přepisu 22 ze 43 proti 5 z 18 (8,6 %); pět slov u čáry začátku je `d` nebo `s` a `a` (rozdaná asi 1 ze 740)
- řada: `o d k f/p t y` na lichých místech, `l r m` na sudých (8 znaků z 9); znaky řádku a odstavce na místech 3, 7, 9, 11, 15; první znak jednotky: popisek `o` 59 %, kruh `o` 74 %, řádek `d`/`y` 36 %, odstavec `k`/`t` 34 % a `p`/`f` 49 % (pořadí 1 ze 180); sloupce z lichých míst 22 z 29 (f66r) a 14 ze 17 (f49v); můj přepočet po znacích: 30 945 slov uvnitř řádků, 3 380 prvních slov řádků, 750 prvních slov odstavců
- hranice kopií řady 304,3°, 44,7°, 134,1°, 219,1°: `saiin` | `v` `saly`, `rkedam` (od 43,8°), `dkals` (od 133,3°), `daram` (do 220,1°) a `qokar`; podíl „poslední v řádku“ 73, 36, 71 a 41 % (slovo knihy 11,7 %); čtyři slova na hranici 46,5 % (rozdaná 30 z 20 000); `-edar` 2 ze 136, `-edam` 21 z 29, `-aram` 32 z 39, `-als` 12 z 25; `-am` a `-ly` listu u hranic 7 ze 7; první čtvrtina bez slova na `a` + `l`/`r`/`m` 0 ze 14 proti 17 ze 40
- `okeeod`, `lkeeol`, `dkedar` (3. prstenec) a `rkedam` (1. prstenec): `o l d r` v pořadí řady; rozdaná slova 249 z 20 000, se čtvrtým 9 z 20 000; text po `-o`: `r` 5,6krát, `l` 3,9krát, `d` 3,4krát
- počty: 3. prstenec 0 1 | 3 3 2 2 1 0 | 3 3 2 2 1 0 | 0 0 0 0 (`e` jeden, lavice dva); kroky o jeden dolů a nahoru v textu 962 a 661 (ruka 2), 1 134 a 846 (ruka 3), 696 a 573 (ruka 1); list f66r celý sestup 3 řádky z 32; jiné kruhy 252 dolů a 266 nahoru; čárky: `aiin` s `air`/`aiir` po arších r +0,76 (ruka 2) a +0,79 (ruka 3), ruka 1 −0,26
- stavba slova: slova s `e` po čtvrtinách řady 10 ze 13, 4 z 11, 4 z 12, 2 z 12; s `a` 2 ze 13, 7 z 11, 7 z 12, 11 z 12 (rozdaná 16 z 5000 a 0 z 5000); s obojím 7 z 54, z toho 4 s `d` mezi tím
- vysoké znaky: `f`/`p` položky podle devátého místa řady nad ní 9 z 9; `t` a `p` v 1. prstenci jen mezi 92° a 170°; volné znaky v obloucích 39 ze 40 (se čtením `tedar`), nucená místa `k` 11 z 11; `l` a hned `k` 4 ze 4, `y` a hned `t` 3 ze 3; text po `l` `k` 689 ze 742
- šev: tabulkou z kruhových textů 9 skupin z 9 (z odstavců 13 ze 16), slova s `o` před vysokým znakem 14 ze 14; po `-y` před vysokým znakem kruhy `o` 75 % a `qo` 7 %, odstavce `qo` 50 %; slovo za slovem 15 z 30 proti 14,6; výjimky na listu 48 z 61 před vysokým znakem
- listy: tvar z konce řádku (`-m`, `-g`, `y` za `l`/`r`, `-ls`) a znak na okraji: `y` 6 z 9, `f`/`p` 3 z 8, `c` 1 z 1, 195 1 z 1, 172 0 z 1, jiný znak 0 z 38; užší výčet a jen jisté znaky 5 z 11 a 2 ze 6 proti 0 z 30; chůze sloupce f66r po řadě 18 z 24, od řádku 65 14 ze 16
- postupy: (1) prstence 1 a 3 jako tabulka začátků: 6 začátků z 10, s `q` jako vrstvou řádků 10 z 10; (2) řada jako seznam znaků krajů a ukazatel řádku; (3) prst po slovech 3. prstence: řádek 51 počet u 2 slov z 9, list dolů 34 (přeházené 30,3) a nahoru 32 (30,4); (4) znak na okraji jako místo a natočení: řádek 50 šest slov z devíti, list 7 řádků z 21 proti 6,9
- na skenu: `kedar` 3. prstence (207° až 220°) má vysoký znak se smyčkou vlevo jako `tchor`, `otey`, `otal` (čtou tak tři agenti i já z výřezu); čtení projektu nezměněno
- → pokus 27 se třinácti hypotézami s účtem a osmi obrázky; data přidaná k osmi oddílům stránky analýzy kola (řada, dva příklady pravidla, značky jako příklad pravidla, `dairal`, `v`, čím je psané kolo, dvě kola, vysoký znak v lavici a `aiin`)

### 11. 10. 03:01 · Druhé počítání čísel z běhu `kolo-jako-navod` (workflow `kolo-navod-prepocet`, snímek `data/kolo_jako_navod_2026-10-10/prepocet_…`; relace voynich-f0, 10. 10. 2026, 23:55 až 11. 10. 2026, 02:59)

Devět agentů, jeden na každé hlášení o pravidelnosti a dva na postupy použití. Zadání: nesoudit, jen spočítat každé číslo podruhé vlastním skriptem bez nahlížení do prvního, podívat se na každé jmenované místo kola a doplnit účet každé hypotézy z obou stran; postup každé hypotézy pustit rukou na dvě nová místa. Dva agenti naráz, 2 h 53 min, bez chyby. Z 519 přepočtů se 57 liší. Rozepsáno v odstavcích „Přepočet“ pokusu 27 a v blocích na stránce analýzy kola.

- sedí: 22 z 37 proti 4 z 18 (rozdání přesně 1,25 %; se zachovaným pořadím slov 95 z 20 000); hranice kopií řady a slova na nich; 3 3 2 2 1 0 dvakrát; slova s `e` a `a` po čtvrtinách (rozdání 12 z 5000 a 3 z 20 000; směrem kola 0 z 53 kruhů); 9 skupin z 9 tabulkou kruhů (posoudit jde 9 z 23); `f`/`p` pod devátým místem 9 z 9 (se čtením `pchchy` jako `f` 8 z 9); první prstenec 15 volných z 15 ve dvou obloucích (15 rozdání z 3 003)
- opraveno: knize na začátku řádku chybí jen `d` před `k` (0 ze 17; `de` 6 z 35, `dd` 1 z 5); slov na `-als` 28, poslední 12; `rkedam` nad `dkedar` není konec nad koncem (`r` o 11,35° dál); krok s `q` dá na řádcích 50 a 51 9 začátků z 10 (po `-d` píše list `o`); pravidlo korpusu snímá znak u 801 řádků z 3 319; `d`, `s`, `q` začíná 45,8 % prvních slov řádků a 26,8 % slov uvnitř; počítadlo f49v jde v pořadí řady třemi znaky z pěti (E22); 12 poloh se slovem pod podobným slovem: 9 mezi 154,5° a 158,5°, 3 na 217° až 218°
- přibylo, sedí: samostatný znak v kruzích knihy jako značka 58 ze 73, v odstavcích ruky 1 300 z 354; kroky lepení na kruzích knihy 1 443 z 1 765 (82 %); kruhy knihy končí tvarem z konce řádku 19 ze 79, slova před koncem 97 z 2 092; `-tedar` poslední 0 ze 16, `-tedam` 5 ze 6; `okeey lkeey` a další, 7 míst proti 2,9; `ee` a lavice po vysokém znaku po arších r −0,74 (ruka 2), −0,46 (ruka 3), −0,72 (ruka 1); kroky nahoru proti rozdání se švem a místem v řádku 661 proti 732, 846 proti 912, 573 proti 607; přesná řada v knize na f34v.7 a f103r.45; jiné kruhy dva oblouky smyček 0 ze 43; f66r.73 až 76 volné `t` 8 z 8 a `k` jen na nucených místech 6 z 6; ruka 5 po `l` `k` 20 z 21; zavřený konec u řádků, které se zavřít dají: 11 ze 14 proti 0 z 11 (f49v 4 z 8 proti 0 z 18, f66r 7 z 12 proti 0 z 20); `pydaiin` na f4r.5 a f42r.16; f41r tři slova po kroku 7 řádků z 11 (přeházené 2,9); f108v.5 `keedy qokar qokal`
- přibylo, nesedí: střed kola 0 z 9 slov se znakem řádku; `x` kniha píše (34 slov), se všemi čtyřmi znaky jako značkami 18 z 33 proti 8 z 22 (19,7 %); na kole před čárou žádný prstenec nekončí zavřeným slovem; tři ze čtyř slov na hranicích leží až za hranicí; f75v a f76r (ruka 2): tvar z konce řádku u znaků `s`, `l` 4 ze 14; přiřazení `t`, `o`, 195 k řádkům 73 a 74: s `o` u řádku 74 je to 10 proti 1, s `s` u řádku 69 taky, obojí 9 proti 2; po `y` na listu `k` 9 z 10; f66r.50 po paprscích 157° 3 celá slova z 9; pravidlo kroku počtu na listu 79 z 234 proti 78,8; místo 171 není jediné (169 a `t` při jiných polohách); na listu se hýbou jen tvary s `r` (`aiin` 18 z 18)
- na skenu: `kedar` třetího prstence čtou jako `tedar` další čtyři agenti; `pchchy` má levou smyčku jen jako slabou stopu; f49v.38 končí znakem bez ocasu (`qokd`); znak sloupce f66r u řádku 60 končí obloukem jako `n`; f66r.65 `ry`, nebo `sy`

### 11. 10. 18:49 · Lavice jako dvě `e` s čárkou, `cth` jako `e t e` (čtení vedle sebe, voynich-8e, 11. 10. 2026 večer)
- RemoteFox v `papir_prepis.txt` (f66r.52, 53): `cthdy` „looks more like etedy“, `chcpheor` „looks more like chepeeor“; hypotéza 6 pokusu 27: 3 3 2 2 1 0 na třetím prstenci jen s lavicí za dvě `e`, po `t` lavice místo `ee` dvakrát častěji než po `k` (ruka 1 89,5 % proti 67,0 %), po arších `ee` proti lavici −0,74 / −0,46 / −0,72 (ruce 2 / 3 / 1)
- na výřezech (`images/teorie/f66r_slozene_znaky.jpg`, `f57v_prstenec3_vysoke_znaky.jpg`) spojuje oba obloučky kolem vysokého znaku táž čárka jako lavici; `lkeeol` a `eeety` čárku nemají
- → oko a počet se sešly nezávisle; zapsáno jako červený rámeček na stránce analýzy kola, bez řádku FAKTA; neměřeno, co zápis `ee` za lavici udělá se slovníkem a švem

### 11. 10. 19:10 · List f66r přes řadu a čtvrtý prstenec se sníženou abecedou (`f66r_reduced_alphabet.py`, `data/f66r_reduced_alphabet_run.txt`; voynich-8e, 11. 10. 2026 večer, pokus 28)
- pokrytí listu znaky stojícími samo na čtvrtém prstenci: jak je psán 51,3 %, po snížení 58,3 %; holé `e` 35,6 % snížených znaků, mimo `e` pokryto 90 %
- 10 bloků z 15 má natočení ze svých znaků (6 oběma směry: rary, qor 21,5°; salf, fary 101,8°; saiin 121,0°; qolsa 34,4°); 623 znaků řady na výstupu
- index koincidence 0,0681 (rozdané znaky tolik nebo víc 94 %), znaky, kterými kniha nepíše, 46,2 % (rozdané 89 %), slovo sloupce 1 z 10 (rozdané 21 %); zasazený list 0,0938 (rozdané 0 %)
- → znak bloku jako natočení a čtení znak za znak nevychází ani se sníženou abecedou; kladné jen pokrytí, kolu chybí z písma listu jen `e`; bez řádku FAKTA

### 11. 10. 20:20 · Čtení znaku `c` na kole a ve sloupci f66r změněno na `e` (`scripts/f57v_reading.py`, `scripts/f66r_figure.py`; agent, 11. 10. 2026 večer)
- RemoteFox po prohlídce deseti holých `c` v knize: znak na šestnáctém místě řady (přepis `I` v první kopii, `c` v ostatních třech), jediné `c` čtvrtého prstence (7,7° až 12,35°, pod 170) a znak sloupce f66r u řádku 70 jsou `e`, jeden oblouček; lavice jsou dva obloučky spojené čárkou, `cth` je `e t e`
- `READ` ve `f57v_reading.py`: `joined()` vrací `e` (čtyřikrát v řadě, jednou ve čtvrtém prstenci), položek `c` nula; `c` v `ocfhor` ve středu je složený znak `cfh`. Nové `READ` ve `f66r_figure.py` (`read_rows()` podle druhu a pořadí, `data/f66r_sloupce.tsv` nepřepsán). Řada v otočném kole jde přes `READ` místo natvrdo z `wheel_device_trial.ROW`; test v `f57v_turntable.py` počítá `e`
- přegenerováno: otočné kolo (`tools/f57v_kolo/`), kresba kola (`images/cisla/f57v_prepis.svg`) a 44 obrázků v `images/teorie/`; deset výpisů obrázkových skriptů se lišilo jen tímhle znakem a jsou přepsané (`f66r_figure`, `theory_page_figures`, `f57v_quarters`, `wheel_as_manual_figures`, `f57v_geometry_figure`, `f57v_row_folded_figure`, `f57v_v_arrows_figure`, `f66r_blocks_figure`, `f66r_compound_signs_figure`, `f57v_two_wheels`); `f57v_aligned_pair_run.txt` (slova s `e` teď v řadě `e` najdou) a `f57v_hook_shapes_run.txt` (ještě `sa` místo `saly`) nepřepsány
- stránka analýzy kola: tabulky a text, kde `c` byl znak kola, čtou `e`; míst řady se znaky, kterými kniha nepíše, je sedm (5, 6, 10, 12, 13, 14 a 17); počet „8 z 9 znaků řady, kterými kniha píše“ u hypotézy 3 pokusu 27 je ze čtení `c` a je k přeměření
- skripty se řadou natvrdo (`f57v_device.py`, `wheel_device_trial.py`, `column_ring_order.py`, `column_f66r.py`) a seznamy znaků, kterými kniha nepíše (`f57v_ring3_second_place.py`, `f66r_reduced_alphabet.py`), mají `c` dál; zápisy I61 až I91 stojí na čtení `c`
- → kolo má `e` samostatně, čtyřikrát v řadě a jednou ve čtvrtém prstenci; změna čtení, nic se neměřilo, bez řádku FAKTA

### 11. 10. 20:58 · Rámy kolem jednoho jádra na prstencích 1 a 3 (čtení vedle sebe s RemoteFox, voynich-8e, 11. 10. 2026 večer; `scripts/f57v_frames_figure.py`, `scripts/f57v_readings_figure.py`)
- v `e`-zápisu (lavice `ee`, `sh` `ee` s háčkem, `c` `e`) mají `okeeod`, `lkeeol`, `dkedar`, `rkedam` jádro `k` + běh `e` a rámy `o…od`, `l…ol`, `d…dar`, `r…dam`; vpředu místa 1 až 4 řady v pořadí, vzadu `d l r m` (místa 3, 2, 4, 8); dvojice značek = rám zvlášť (první značka začátek, obě konec)
- první prstenec: `soeos` `vs ar` `okees` `o d` `soef(ch)ees` `l m` `sos` souměrné kolem `o d`, jádro `k ee` / `f eeee` v rámu `s…s`
- → hypotéza na stránce analýzy kola, kapitola pod „Prstence 1 a 3: rewrite rules“, neměřeno, bez řádku FAKTA; tabulka čtení kola má čísla řádků a obrázek výřezů; `sh` čteme jako jeden znak

## 12. 10. 2026, noc (voynich-fa)

RemoteFox: stránka Vlastnosti šifry (`SIFRA.md`) je zastaralá, přepsat hlavně podle teorií v analýze kola. Přečteno předtím všech pět stránek `remotefox_*.md` celých a přepracovaný katalog gramatiky.

### 12. 10. 02:30 · Stránka `SIFRA.md` přepsaná na stav k 12. 10. 2026 (voynich-fa; žádný skript, nic se neměřilo)
- úvod a Krátce v novém rámci: kolo na f57v je stroj (axiom od 9. 10.), náhodnost pořadí slov je výchozí bod; odstavec o recenzích z úvodu pryč
- nový oddíl „Kolo na f57v jako stroj“: stavba (dvě kola, vnitřním se točí a u něj se začíná, pět znaků kola, řada střídá začátek a konec), co stroj dělá s textem (I90, spoj čtyřikrát, rámy, 3 3 2 2 1 0, slova bez značky 22 z 37, smyčka 39 ze 40), inverze (17 slov jen z kola, 15 u značek), list f66r (11 ze 14 proti 0 z 11; 18 dvojic z 24), abeceda po opravě (12 znaků samo = 60 %, po snížení chybí jen `e`, 90 % na čtvrtém prstenci), co je otevřené
- tabulka klíčů: řádek o kole přepsaný (vyloučené jsou způsoby obsluhy, ne kolo), nové řádky pokus 23, znak na okraji, natočení vnitřního kola; Jednotka: rodina `a` (P52), lavice, znaky, které znaky nejsou (P50, P51); Stav: řádek I90; Vyloučené: písmeno za znak přes řadu, dva řádky bloku, páry jako záměna; „Co šifra ještě být může“: rámec teorie RemoteFox nahoře, stroje před kolem pod vlastním nadpisem; „Kde testy nevidí“: inverze, natočení pod 10 až 20 % slov, ruka 1, přiřazení znaků k řádkům f66r
- kotvy `#provedeni`, `#popisky`, `#co-je-jako-sifra-vyloucene`, `#co-sifra-jeste-byt-muze` zůstaly; čísla opsaná ze stránek analýzy kola, teorie a abecedy
- → bez řádku FAKTA; `docs/gramatika/KATALOG.md` (rozdělaný jinou relací) nedotčen

## 12. 10. 2026, noc (voynich, relace nad stránkami `remotefox_*.md`)

RemoteFox: zelený rámeček na stránce analýzy kola tvrdí, že `e` v řadě není; to už neplatí. Opraveno všude, kde to stálo, a pokus 28, který na tom měl závěr, je přepočítaný.

### 12. 10. 02:33 · Pokus 28 znovu: list f66r přes řadu a čtvrtý prstenec se sníženou abecedou (`f66r_reduced_alphabet.py`, `data/f66r_reduced_alphabet_run.txt`)
- změny ve skriptu: `c` už není mezi znaky, kterými kniha nepíše; bloky celé z přepisu RemoteFox z papíru přes `f57v_aligned_pair.blocks()` (dřív třináct řádků z přepisu a zbytek podle projektu; s celým přepisem se znaky od řádku 67 posouvaly o jeden, protože znak bez řádku šel jako řádek); znak sloupce `c` čten `e`, 195 čten 172; `p` řádku čteno jako `f` i při čtení přes kolo
- pokrytí čtvrtým prstencem: jak je psán 62,2 %, po snížení 94,0 % (dřív 51,3 % a 58,3 %); `e` je 35,6 % znaků; bez místa `q` 44, `al` 32, holé `a` 7, `am` 2 z 1 409
- natočení má 12 bloků z 15 (oběma směry `rary`, `qor`, `salf`, `fary`, `doly`, `qolsa`); 1 040 znaků výstupu
- jedna abeceda: index 0,0848, rozdané stejně nebo víc 14,5 %; zasazený list 0,0875, rozdané 5,0 % (dřív 0 %)
- inverze 44,4 %, rozdané 53,5 %; slovo sloupce 1 blok z 12, rozdané 35,5 %
- → čtení znak za znak nevychází ani s 94 % pokrytím; kontrola je na hraně, „jedna abeceda: ne“ je slabé; bez řádku FAKTA

### 12. 10. 02:33 · Sousední položky kola jako šev, přepočet s dnešním čtením (`f57v_seam_on_wheel.py`, `data/f57v_seam_on_wheel_run.txt`)
- po směru hodin 13 silných a 11 proti z 97 dvojic (dřív z 93), proti směru 6 a 25, po paprsku ven 4 a 23, dovnitř 3 a 20; ruka 1 po směru 8 a 11 (dřív 7 a 7), proti směru 2 a 20
- dvojici na kole má 54,0 % švů textu (dřív 53,9 %); po `y` 59,1 %, po `l` 56,7 %
- → závěr se nemění; bez řádku FAKTA

### 12. 10. 02:33 · Stránky (nic se neměřilo)
- `remotefox_analyza_kola.md`: zelený rámeček u řady (čtyři znaky z pěti), střídání začátku a konce 8 z 10, tabulka listu f66r má u řádku 21 `e`, pryč poznámky „do 11. 10. čtené `c`“
- `remotefox_analyza_spojeni_dokumentu.md`: `e` místo `c` u šestnáctého místa řady, znaku čtvrtého prstence a znaku 22 sloupce ve všech tabulkách a výčtech; věty, které stály na starém čtení (pokusy 17, 18, 19, 24, 25, 26, 27, teorie 4); samostatné znaky kola 72 % znaků textu; řádek teorie 4 pro `qotesy` z dnešního výpisu `f66r_column_words_run.txt`
- `remotefox_abeceda.md`: oddíl `e` a rámeček o lavicích podle pokusu 28; pryč „do té doby čtené `c`“
- otevřené: skripty pokusu 22 čtou přepis přes `his_lines()` a s celým přepisem by posunuly znaky (zapsáno v `TODO.md`)

### 12. 10. 02:46 · Spis `ZNACKY.md` rozpuštěn (žádný skript v repozitáři, nic se neměřilo)
- pokusy, deník a podklady (řádky 926 až konec) do `remotefox_analyza_kola_pokusy.md`, nadpisy o úroveň výš, kotvy stejné; nahoře legenda zkratek K1, K2, K3, z₀ a poznámka, na kterém čtení kola zápisy stojí
- do `remotefox_analyza_kola.md`: literatura před „Hypotézy k ověření“; pod hypotézy kusy teorie (bez zkratek kol, `e` a `m` podle dnešního čtení); na konec „Co je změřeno“ (tabulky tvarů a textu vedle značek sloučené, bez řádků, které mají na stránce vlastní oddíl: I61 až I71) a „Co se nepotvrdilo a co jsme stáhly“
- do `docs/pozorovani/bucket_korpus.md`: tabulka bitů po podobách a zadání bucket korpusu; do `remotefox_teorie.md` doslovný popis teorie
- 473 odkazů ve 37 dokumentech přepsáno; ve skriptech zmínky v docstringech; `scripts/build_site.py` má novou stránku v menu místo spisu
- nepřeneseno (jen v historii gitu, commit před tímhle): „Krátce“, „Co na listech je“ kromě literatury, „Formálně“, „Na čem měřit“, „Dvojice a slovo jako ukázka pravidla“, kroky z „Co dál“
- smazáno `docs/stav_prace.md` (předávka z 6. 10.)

### 12. 10. 03:30 · Třetí prstenec: `eeety` se čte `chety` (`scripts/f57v_reading.py`, čtení RemoteFox, nic se neměřilo)
- `READ` má `("prstenec3", "eeety"): "chety"`; puštěno 36 kreslicích skriptů, změnilo se 37 obrázků v `images/teorie/`, `images/cisla/f57v_prepis.svg`, `images/teorie/f57v_kolo_prepis.svg` a otočné kolo (`tools/f57v_kolo/`)
- převzaté výpisy, které se liší jen tímhle slovem nebo jeho důsledkem: `abeceda_table`, `f57v_frames_figure`, `f57v_quarters`, `f57v_readings_figure`, `f57v_two_wheels`, `f57v_words`, `f57v_words_elsewhere_figure`, `theory_page_figures`, `wheel_as_manual_figures`, `kolo_jako_navod_2026-10-10/hlavni/words_only_on_the_wheel_at_marks`
- `f57v_words`: jen na kole 23 slov z 60 (dřív 24), `chety` jinde 22krát, z toho 20 v běžném textu, první ani poslední v řádku nikdy
- `words_only_on_the_wheel_at_marks`: 16 slov, 14 vedle skupiny značek, 15 skupin z 21 (dřív 17, 15, 16)
- nepřevzato: `f57v_aligned_pair` (liší se hlavně tím, že přepis f66r z papíru je mezitím celý); nepuštěno: `f57v_ring_order`, `f66r_wheel_match`, `scribe_transitions` (výpisy držené ze starého čtení jako záznam měření)
- `f57v_turntable.leaf_rows()` čte přepis listu z tabulky výpisu `f66r_figure_run.txt`; do té doby čekal blok textu a padal
- → měření I88 a I89 jsou ze čtení `eeety` (zapsáno v `TODO.md`)

### 12. 10. 03:44 · Sloupec slov f66r proti latině pod záměnou jedna ku jedné (`scripts/f66r_column_latin.py`, `data/f66r_column_latin_run.txt`; voynich-fa, 12. 10. 2026 ráno)
- otázka RemoteFox: kdyby list byl ukázka šifrování, vlevo by stála otevřená slova, latina přepsaná do písma knihy; „nejde to constrainama odvodit jako sudoku?“
- slovník 20 284 slov (četnost ≥ 2, u = v, i = j) z 25 textů `data/period/latin_*`; patnáct slov sloupce, 14 znaků; hledání záměny jedna ku jedné s nula, jedním, dvěma slovy mimo slovník, strop 40 000 uzlů na úroveň
- sloupec: 13 a víc z 15 nedosáhne žádná záměna (úrovně 0 až 2 prošly celé); v delším běhu (strop 200 000, mimo výpis) prošla i úroveň 3, tedy nejvýš 11 z 15
- nula: 29 patnáctic slov odstavců stejných délek: 25 pod 13, 4 na 13; kontrola: 15 patnáctic latinských slov pod náhodnou záměnou: 14 z 15 třikrát, 15 z 15 dvanáctkrát
- → ne; latinu písmeno za znak by test poznal, sloupec zapadá hůř než náhodná slova knihy; nevidí zkratky, víc znaků za písmeno, jiný jazyk; FAKTA I92

### 12. 10. 08:16 · Čtyři pokusy s kolem a listem (voynich-fa, 12. 10. 2026 dopoledne; řešič sudoku opraven na nejtěsnější slovo první)
- jazyky (`f66r_column_languages.py`): 18 skupin z `data/period`; sloupec pod 13 z 15 v 16, kastilština a aragonština 13 z 15; nula 0 z 19 všude (kastilština 1 z 50, aragonština 0 ze 125); kontrola 15 z 15 všude; I92 přepsán (první čísla měla seříznutí hlášená jako nález)
- kotouč (`f66r_wheel_alphabet.py`, `f57v_index_setting.py`): abeceda v řadě × 720 natočení: sloupec 5 až 6 z 15, nula 1 až 6, kontrola 11 až 15; `v` pod poslední znak slova: index koincidence na nule (f66r 0,090 až 0,124 proti 0,086 až 0,135; ruka 1 0,079 až 0,114 proti 0,078 až 0,121), kontrola 0,15 až 0,24; políčka z prstenců 3 a 4 totéž; `vo` na prstenec 1: pokrytí 3,4 % a 37 % proti mediánu jiných kruhů 5,4 % a 41 %; I93
- páry (`mark_pairs_inverse.py`): překryv zbytků, 153 dvojic: `o d` vpředu −7,0 (3.), `o k` −4,8, `l o` +5,5, `y f` +5,8; vzadu `l m` +15,9, `o d` +15,0; `o`/`q` −17,7, `y`/`n` −32; I94
- čtvrtiny (`quarter_walk.py`, `quarter_walk_position.py`): dopředu z měnících se kroků 53,4 % proti 50,0 ± 0,3 (z +11), ruce 56/52,5/53; nula se švem z +13,5; půlky řádku z +5; A po místě 33 → 52 %; nula držící místo z −2,0 až +0,9: místo, ne stav; I95
- → slovo za písmeno a kolo jako abeceda ne; v řádku je spád od `e` k `a` daný místem slova

### 12. 10. 08:28 · Počet `e` a smyčka vysokého znaku podle místa v řádku (`line_position_profile.py`; voynich-fa, 12. 10. 2026)
- řádky 9+ slov, místa 1 až 8 od začátku a −2 až −9 od konce, nula slova přeházená uvnitř řádku
- počet `e` ve slovech s `e`: 1,42 → 1,37 (z +2,2); s lavicí za dvě 2,58 → 2,39 (z +5,5, hlavně místo 1)
- dvě smyčky mezi slovy s vysokým znakem: 0,30 → 0,44 (z −9,9 od začátku, +8,3 od konce); ruce −3,7 / −3,9 / −10,3
- kontrola jen `k`/`t`, bez `p`/`f`, bez prvních řádků: 0,27 → 0,38 (z −8,9); uvnitř E 0,24 → 0,34 (−6,5); uvnitř A 0,25 → 0,38 (−5,3)
- → `k`/`t` jde s místem v řádku, počet `e` ne; I96

### 12. 10. 14:36 · Osm nápisů středu kola proti deseti jazykům (`f57v_centre_languages.py`; voynich-fa, 12. 10. 2026 odpoledne)
- šest čtení znaků, nejvýš dva nápisy mimo slovník, nula 100 osmic slov knihy s délkami po přečtení, kontrola 10 osmic slov jazyka pod záměnou
- 0 zásahů z 60; nula 0/100 ve 49 kombinacích, nejvýš 15/100; kontrola 10/10 všude → I97
- sloupec f66r pod čtením „rodina a jeden znak“: 12 z 15 v každém jazyce, 17 záměn ve čtyřech rodinách u ofr, `ykeol` `qotesy` `sals` nesedí nikdy: délka slov, ne jazyk

### 12. 10. 15:52 · Slova prstenců kola proti deseti jazykům (`f66r_wheel_languages.py`; voynich-fa, 12. 10. 2026)
- pět sad, čtyři čtení znaků, nula 10 sad slov knihy stejných délek v glyfech
- prstence 3 a 4 se středem: 0 z 80; prstenec 1 druhá půlka 11–13 ze 14 v 7 jazycích, nula 2–8/10 → I98

### 12. 10. 17:00 · Písmeno navíc na začátku řádku proti švu (`line_start_seam.py`; voynich-fa, 12. 10. 2026 odpoledne)
- šev naučený uvnitř řádků, testovaný na (písmeno navíc, první glyf základu): A 0,24 bitu, B 0,36; nula −0,11 / −0,09; strop 0,51 / 0,62
- stejný směr (s→a/o, o→l, d→a), ostřejší, po písmenu navíc nikdy q; f49v −0,13 (20), f76r 0,08 (9) → I99

### 12. 10. 17:10 · Solver teorií nastavení nad páry znak–slovo (`wheel_pair_solver.py`; voynich-fa, 12. 10. 2026 odpoledne)
- 825 teorií × 9 zdrojů; kontrola 60/60 z +14, ale 76 rovnocenných (otoč B na A a čti pod B = čti proti A)
- listy a kolo: nejlepší z +2,3 až +3,2 (náhoda); kniha z až +12 (s→okal, d→aiin), proti přeházenému kolu z +1,3 až +3,0 → I100

### 12. 10. 17:18 · Graf středu jako krok, Mealy proti Moore, jemný posun (`quarter_graph_walk.py`; voynich-fa, 12. 10. 2026 večer)
- kroky mezi třídami E/EA/A/N: rozdíly 1–2 body od nuly; bity: třída 0,19–0,24, šev 0,11–0,23, třída+šev 0,28–0,46, + třída před nic
- t po řádku 0,29 → 0,39, po běhu třídy plocho → I101

### 12. 10. 17:29 · Texty stranou žíháním záměny proti 20 jazykům (`substitution_climb.py`; voynich-fa, 12. 10. 2026 odpoledne a večer)
- 126 jednotek 60+ glyfů, žíhání 6000×2, rozhodčí slovníkový podíl proti přeházené jednotce; kontrola jazyk pod klíčem medián rozdílu 0,42, 19/19 písmen
- jednotky medián 0,20, nad 300 glyfů do 0,29, nejdelší 0,14–0,24; vítěz 58× stará čeština (největší slovník) → I102

### 12. 10. 18:07 · Stav a rysy slova, znaky listů proti řádku (`state_key_content.py`, `leaf_sign_line.py`; voynich-fa, 12. 10. 2026 večer)
- opakovaná slova: celý stav 0,193/0,172, jen šev 0,464/0,420, jen čtvrtina 0,385/0,371 → skoro jen šev
- bity rysů se švem: první glyf 0,19, začátek 0,08, délka 0,05, smyčka 0,04, koncovka 0,02, poslední glyf 0,01, počet e 0,006; s místem do 0,016 → I103
- znak před řádkem proti profilu řádku na f49v/f76r/f66r: nic → I104; solver I100 přepočítán (parts chce tuple), stejný obraz

### 12. 10. 18:14 · Glyf jako mezera (`hidden_space.py`; voynich-fa, 12. 10. 2026 večer)
- podíl entropie glyfu za g vysvětlený glyfem před g: mezera 0,058; a 0,022, sh 0,034, t 0,037, k 0,043, p 0,054, ch 0,056; o/d/y/s/e 0,10–0,37 → I105

### 12. 10. 18:30 · Vysoký znak v lavici jako e + vysoký + e (`bench_gallows_as_e.py`; voynich-fa, 12. 10. 2026 večer)
- místo v řádku E 0,459, G 0,532, B 0,489; šev B–E 0,22 = B–G 0,22; drift v lavici 0,42 → 0,53 jako holý 0,30 → 0,42 → I106

### 12. 10. 18:34 · Lavice jako běhy e (`benches_as_e.py`; voynich-fa, 12. 10. 2026 večer)
- dvojčata: ch→ee 253/2412 typů, ch→e 394; sh→eye 0, sh→ee 156/1072, sh→e 233; místo E 0,489, C 0,506, S 0,431 (z −9) → I107; modrý blok na abecedě

### 12. 10. 20:16 · Obsahové proudy a lamač jako součin funkcí (`content_stream_climb.py`, `wheel_brute.py`; voynich-fa, 12. 10. 2026 večer, zčásti na VPS kitakitsune)
- 16 proudů (poslední glyf, koncovka, počet e, jádro × ruky): bity po záměně = přeházené; skupiny podle prvního znaku totéž → I108
- lamač 7040 hypotéz nad f66r a rukou 1: špička statická, jen koncovky, 3,8 bitu, salát; kontrola 4. z 5280 → I109
- VPS: OOM při čtyřech procesech navíc zabil syncthing, commafeed a tmux (nahodily se jen první dva); od teď nejvýš dva procesy, nice 19

### 12. 10. 21:12 · Stavba obsahu v pořadí po řádku (`content_sequence_mi.py`, `content_distance_profile.py`; voynich-fa, 12. 10. 2026 noc)
- nad nulou držící šev i místo: smyčky × e 0,042/0,038/0,050 (ruky 1/2/3), koncovka 0,029/0,051/0,038, vzdálenost 2 0,02–0,03
- profil ruky 1 plochý do 4 slov; rozptyl smyček mezi řádky 0,188 / 0,140 (z +7) → I110; stránka remotefox_sifra_zjisteni.md

### 12. 10. 21:24 · Holé c (`bare_c_as_e.py`; voynich-fa, 12. 10. 2026 noc)
- 110 výskytů, 48 % první ve slově, 64 % před t/k; profil nejblíž cth 0,32, od e 0,65 (vzorek e 0,07) → I111: načatá lavice, ne písmeno

### 12. 10. 21:33 · Barva řádku je barva stránky (`line_colour_sources.py`; voynich-fa, 12. 10. 2026 noc)
- stránka R² 0,22/0,26/0,27 (nula 0,06), odstavec totéž; řádek nad ním r +0,25–0,30, bez stránky +0,04 → I112, opravuje čtení I110

## 13. 10. 2026, noc

Nová relace po vyčerpání tokenů (restore z `/tmp`). Rychlá verze sudoku po stavech (`state_sudoku_fast.py`, přírůstkové skóre) prošla smoke testem a běží na noc; k tomu stránka pro RemoteFox, co lamač dělá a co vidí.

### 13. 10. 03:15 · Smoke test rychlého sudoku a start nočního běhu (`state_sudoku_fast.py`; voynich-fa)
- 30 řádků, ofr: 20 000 tahů kontrola NEPROŠLA (3,37 bitu, čistý text 3,02); 150 000 tahů prošla (2,97); rukopis zisk stavů +0,05, slovník 0,24; 3 700 tahů/s na 1 474 znacích
- noc: SAMPLE=250 (11 965 znaků, 64 stavů), MOVES=2 000 000, DRAWS=1; VPS latin, ofr, oldczech, frm; Pi mhg a POSITION=1 MERGE=1 ofr, latin (10 203 znaků, 248 stavů)
- stránka `remotefox_bruteforcer.md` se čtyřmi obrázky (`bruteforcer_figures.py`); bez řádku FAKTA, přijde I113 po doběhu

