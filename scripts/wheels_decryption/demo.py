#!/usr/bin/env python3
"""
Pointa tady tohodle srance je ta, ze proste mam teorii, ze chces vzdycky otacet kolo
o N kroku doleva/doprava, kde jednim krokem se mysli to, ze dojedes na prostredek
dalsiho symbolu/slova.

DecryptionMachine ma jednoduche API.

set_angle umoznuje rucne nastavit uhel primky; defaultne je to nastavene stejne jako v JS
demu, tj. ukazuje to na to jedno slovo dairal, co stoji mimo kruhy.

Pak jsou tam podobjekty wheel1, wheel2, ..., wheel5, kde wheel1 je nejvetsi kolo
(nejzevnejsi) a wheel5 je to uplne prostredni, nejmensi kolo.

wheel1 apod. pak maji metody rotate(steps: int), ktere otoci o patricny pocet kroku
doprava, pokud je cislo kladne, nebo doleva, pokud je zaporne, a dale metodu read, ktera
vrati symbol lezici na te pomyslne primce.

Metoda read() nad celou DecryptionMachine vrati tuple vsech symbolu, od nejvetsiho wheelu
po nejmensi.

Nad timhle bych potom asi zacal delat proste normalne na ferovku nejakej brute-force.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from wheels_decryption import DecryptionMachine

m = DecryptionMachine()
m.wheel5.rotate(1)

print(m.read())

