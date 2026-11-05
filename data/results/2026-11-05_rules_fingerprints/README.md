# 2026-11-05 rules_fingerprints

```toml
jmeno = "rules_fingerprints"
datum = 2026-11-05
co = "Dvě ostré stopy pravidel kola (wheel_rules.py, I278) místo celkového V: (1) zdvojená slova při otáčení o čtvrtinu po slově (RemoteFoxova anti-písmena), (2) menší rozmanitost ocasů q-slov při skoku pod qokar (q_aim). Dopředně: planty ve tvaru f58r psané týmž strojem s pravidlem a bez, proti f58r."
otazka = "Liší se podíl zdvojených slov, resp. rozmanitost ocasů q-slov, mezi plantem s pravidlem a bez něj natolik, aby rukopis jednu stranu vybral?"
mira = "(1) podíl sousedních slov řádku, která jsou stejná (přesně, a se sloučenými běhy e/i); (2) entropie první a druhé jednotky ocasu q-slov (po předponě qok) dělená entropií téže jednotky ostatních slov."
nula = "plant bez pravidla (1: pravidla vypnutá; 2: jen odříznutá předpona qok, kontrola skoku podle wheel_rules)"
kontrola = "planty: (1) turn word o 17, 34, 51 míst a turn line o 17 proti vypnutým; (2) q_prefix qok s q_aim proti bez; 3 až 4 losy, 3 až 4 programy (s řezem unit i bez), bez chyb písaře, ztráta písmen jako sonda pravidel"
skript = "scripts/analysis/kolo/rules_doublets.py, scripts/analysis/kolo/rules_qtail.py, scripts/analysis/kolo/rules_qtail_pages.py"
commit = ""
verdikt = "nerozlišitelné (kontrola neprošla: planty s pravidlem a bez se překrývají)"
vysledek = "(1) f58r 0,6 % zdvojených sousedních slov (2 z ~330); planty 0 až 5,7 % podle losu s pravidlem i bez, bez odlišení. (2) f58r 28 q-slov, poměr entropií 0,91 / 0,83; plant se skokem 0,75 až 0,99, jen předpona 0,79 až 1,12, překryv. Obě stopy jsou na jedné stránce pod rozlišením; u (2) navíc entropie z 28 výskytů vychází posunutá dolů, proto poměr pod 1 i bez skoku."
fakta = []
soubory = ["rules_doublets_run.txt", "rules_qtail_run.txt", "rules_qtail_pages_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 5. 11. 2026)"
```

**Co se dělalo.** Sonda pravidel (I278, `try` `708b77` a `dafadb`) dala u otáčení, skoku `q` i autoklíče nic nad nulou se stejnou volností: celkové V pravidlo nevidí, protože pravidlo přidává volnost. Tady dvě úzké předpovědi, každá s plantem psaným týmž strojem (`wheel_rules.write`) s pravidlem a bez.

**Výsledek:** Ani jedna stopa na jedné stránce pravidlo od jeho vypnutí neodliší; rozptyl mezi losy je větší než rozdíl mezi pravidly. Nerozlišitelné, ne „ne“.

**Meze:** jedna stránka (f58r) a málo událostí (2 zdvojení, 28 q-slov); dopředný chod jen pro jedno číslo; bez chyb písaře. Víc dat dá jen víc stránek, a ty mají podle teorie každá vlastní nastavení, takže by se míra musela počítat po stránkách a sčítat.

**Soubory:** `rules_doublets_run.txt`, `rules_qtail_run.txt`.

**Po stránkách ruky 2** (`rules_qtail_pages.py`, `rules_qtail_pages_run.txt`; 44 ze 46 stránek s aspoň 5 q-slovy):
- **Míra:** d = entropie první (druhé) jednotky ocasu q-slov minus průměrná entropie stejně velkých náhodných výběrů ostatních slov stránky; S = součet přes stránky.
- **Kontrola neprošla, a ne počtem stránek.** Plant se skokem (`q_aim`) vyšel u první jednotky ve 3 ze 4 losů *rozmanitější* než plant jen s předponou (−0,35 proti −2,26; −0,53 proti −3,29; −2,49 proti −0,18; −0,74 proti −2,00). Pevná poloha disku je pevná záměna, takže rozmanitost ocasu kopíruje rozmanitost písmen, ne polohu. Předpověď „skok zúží ocasy“ byla chybná a žádný počet stránek ji nezachrání.
- **Rukopis:** S −12,4 / −37,3, ale to dělá poloha ve slově (po šibenici přijde skoro vždy `e`, `a` nebo `ch`). Při srovnání stejné polohy (ocas po `qok` proti ocasu po `ok` u slov bez `q`; 12 stránek, 97 a 151 slov) je S jen −1,0 / −2,3, zhruba −0,1 / −0,2 bitu na stránku. Ocasy q-slov jsou skoro stejné jako ocasy ok-slov: `q` se chová jako předpona na obyčejném ok-slově, ne jako samostatný režim ocasu.
