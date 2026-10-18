# Hrubá síla po programech

## Myšlenka

Každý program kola (písmeno na kruhu 1 až 4, nejvýš dva kroky po kole, opis kusu položky, případně dvě cesty sloučené) je celý šifrovací stroj. Když se pro každý z nich zkusí najít klíč a otočení, pod kterým se rukopis čte jako jazyk, ten pravý by měl vyčnívat.

## Jak

- 384 564 programů dává 111 859 různých tabulek.
- Pro každý program lamač žíhá klíč položka → písmeno a otočení kola na stránku (6 stránek, 20 000 tahů) a měří bity na kus podle trigramů jazyka.
- **Nula**: tentýž program na kole se zpřeházeným textem položek. Verdikt = zisk nad nulou a nad čtením bez kola.
- Prožíháno 3 909 programů: všech 1 031 jednoduchých cest a dvojice, které pokryjí aspoň 40 % textu.

## Kontrola

**Chyběla.** Lamač kola tehdy nenacházel ani zasazený klíč: kvóta zahazování znaků se počítala ze všech položek klíče a hledání neumělo prohodit dvě písmena, takže žíhání končilo na 3,7 až 4,3 bitu, kde zasazený klíč má 3,13. Po opravě vrací lamač 13 až 17 ze 17 písmen, ale hrubá síla po programech vlastní kontrolu nedostala ([audit](../studie/e_audit_testu_lamacu.md)).

## Co vyšlo

Před opravou: ani jeden z 3 909 programů nečetl líp než čtení bez kola, nad nulou medián −0,02. Tato čísla jela přes chybu hledání a jsou **stažená**; nic neříkají.

Žíhání lamačů kola je teď přepsané do C: jeden program 194 s → 2 s, součty shodné s Pythonem. Přepočet se nepouštěl: programy, nad kterými by běžel, jsou bez stavu, a pro tuhle rodinu už [kontrola síta](sito.md) ukázala, že francouzštinu do tvaru rukopisu nedostane.

Verdikt: **staženo**, nepřepočítáno.

## Co z toho plyne pro stroj

Samostatně nic. Co platí pro rodinu „písmeno = položka, otočení jen na stránku a řádek“, říká síto (ne) a stroj podle teorie (ne). Hrubá síla má smysl až nad programy se stavem, a to až s kontrolou.

## Meze

- Bez kontroly; 6 stránek, krátké žíhání, jedna nula na program, jen tři jazyky.
- Dvojice programů s krytím pod 40 % textu (114 873) neprožíhané.

## Soubory a kódy

- Scripty: `scripts/wheel_programs.py`, `scripts/lamac_hruba.py`, `scripts/lamac_hruba_rank.py`, žíhání v C `scripts/lamac_native.py`, `scripts/build_native.py`.
- Výpis: `data/wheel_programs_run.txt`.
- FAKTA: I120 (stažené) v [tabulkách měření](../FAKTA.md).
- Zápisy: [hrubá síla přes postupy na kole](../EXPERIMENTY.md#hruba-sila-pres-postupy-na-kole-cte-nektery-postup-rukopis-lip-nez-zadne-kolo), [stránka lamače](../archiv/remotefox_bruteforcer_2026-10-18.md#hruba-sila-pres-postupy-na-kole-i120), [audit kontrol](../studie/e_audit_testu_lamacu.md), [studie žíhání v C](../studie/d_bytecode_stroj_kola.md).

Stav: **staženo** (14. a 15. 10.), přepočet se nepouští.
