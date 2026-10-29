# Řada jako abeceda s otáčením

## Myšlenka

Řada sedmnácti značek na kole (prstenec 2) by mohla být abeceda po pořádku: místo 1 = jedno písmeno, místo 2 další a tak dál. Kolo se před slovem otočí a otočení o k kroků posune čtené písmeno o k míst v abecedě. Když glyfy textu přečteme přes jejich místo v řadě a správné otočení, musí vyjít jazyk. Zadání RemoteFox 12. 10.: vzít text a projít ho všemi způsoby, jak kolo otočit, s detektory jazyků na konci.

## Jak

Každá hypotéza je součin malých voleb; text je odstavcový blok f66r (32 řádků, 294 slov), zvlášť i ruka 1.

- **Abeceda**: latinka 23 písmen nebo italská 21; které písmeno stojí na místě 1 (start) a jestli jde s řadou, nebo proti ní (směr).
- **Otočení před slovem**: žádné; podle místa posledního glyfu slova před (šev); podle místa slova v řádku (krok po slově, na začátku řádku znovu); podle čtvrtiny řádku; podle písmene navíc na začátku řádku.
- **Jednotka**: všechny glyfy slova, jen ty s místem v řadě, jen koncovka, jen jádro.
- **Čtení**: jak je psáno; lavice jako `e e`; vysoký znak v lavici jako vysoký + `e e`; rodina `a` jako jeden znak.

Celkem 7 040 hypotéz. Míra: bity na písmeno podle jazykového modelu, nejlepší z osmi jazyků, a podíl slov ve slovníku. **Nula** je pole samo: tisíce špatných hypotéz dávají rozdělení skóre a pravá musí z něj vyčnívat (odstup od mediánu pole v sd).

## Kontrola

Stará francouzština (273 slov) zašifrovaná jednou hypotézou pole (latinka 23, start 5, po řadě, otočení podle švu). Ve stejném poli (5 280 hypotéz) je zasazená hypotéza 4. a nad ní stojí jen tytéž hypotézy s jiným čtením lavic, které na tomhle textu dávají totéž; skóre 4,14 bitu, +12,4 sd nad polem. **Prošla.**

## Co vyšlo

Na f66r je nejlepší 3,80 bitu (+6,4 sd nad mediánem pole 5,41): kolo stojí, čte se jen koncovka, italská abeceda od místa 18 pozpátku. Všech 15 nejlepších hypotéz je bez otáčení a z koncovek; výstup je salát (`dert sese dsee sese`), tedy přejmenování koncovek `y` / `dy`. Ruka 1: 3,76 bitu. Jazyk by měl 3,0 až 3,3 bitu.

Verdikt: **slabé, přepočítává se**: čtení `lines.GLYPHS` nad EVA ([audit](../../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md) ř. 17).

## Co z toho plyne pro stroj

Řada sedmnácti není abeceda po pořádku, kterou by kolo před slovem posouvalo, ani podle švu, místa v řádku, čtvrtiny nebo písmene navíc. Kolo nepíše text tak, že by otočení jen posunulo abecedu.

## Meze

- Jen blok f66r a začátek ruky 1; jen dvě abecedy a otočení před slovem, ne uvnitř slova.
- Glyfy bez místa v řadě se zahazují.

## Soubory a kódy

- Script: `scripts/archive/wheel_brute.py`.
- Výpisy: `data/results/2026-10-12_wheel_brute/wheel_brute_run.txt`, `data/results/2026-10-12_wheel_brute_ruka1/wheel_brute_ruka1_run.txt`.
- FAKTA: I109 v [tabulkách měření](../../FAKTA.md).
- Zápis: [řada jako abeceda s otáčením](../../../remotefox/remotefox_analyza_kola_pokusy.md#cte-rada-jako-abeceda-po-poradku-s-nekterym-otacenim-list-f66r).

Stav: **hotovo** (12. 10.).
