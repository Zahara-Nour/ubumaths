"""Vérification exacte (fractions) de tous les résultats des deux sujets."""
from fractions import Fraction as F

# Sujet A, questions courtes
assert F('.4') * F('.75') == F('.3')
assert F('.12') / F('.3') == F('.4')
assert F('.5') + F('.4') - F('.15') == F('.75')
assert F('.5') * F('.4') == F('.2')
assert F('.4') * F('.5') == F('.2') != F('.25')
assert F(3, 12) == F(1, 4)
assert F('.3') * F('.5') + F('.7') * F('.2') == F('.29')
# Sujet A, problème
pAR = F('.6') * F('.7')
pR = pAR + F('.4') * F('.3')
assert pAR == F('.42') and pR == F('.54') and pAR / pR == F(7, 9)
assert F('.6') * pR == F('.324') != pAR

# Sujet B, questions courtes
assert F('.6') * F('.3') == F('.18')
assert F('.15') / F('.5') == F('.3')
assert F('.3') + F('.6') - F('.1') == F('.8')
assert F('.2') * F('.7') == F('.14')
assert F('.5') * F('.6') == F('.3')
assert F(4, 10) == F('.4')
assert F('.6') * F('.5') + F('.4') * F('.25') == F('.4')
# Sujet B, problème
pAB = F('.4') * F('.25')
pB = pAB + F('.6') * F('.4')
assert pAB == F('.1') and pB == F('.34') and pAB / pB == F(5, 17)
assert F('.4') * pB == F('.136') != pAB

print('Tous les résultats sont justes.')
