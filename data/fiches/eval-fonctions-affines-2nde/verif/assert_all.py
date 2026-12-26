"""Une assertion par résultat des corrigés (évaluation fonctions affines, 2de)."""
from fractions import Fraction as F

fA = lambda x: -2 * x + 3
fB = lambda x: 3 * x - 5
# Exercice 2
assert fA(-4) == 11 and fA(4) == -5
assert fB(-2) == -11 and fB(5) == 10
assert [fA(x) for x in range(-2, 4)] == [7, 5, 3, 1, -1, -3]
assert [fB(x) for x in range(-1, 5)] == [-8, -5, -2, 1, 4, 7]
assert fA(0) == 3 and fA(2) == -1 and fB(0) == -5 and fB(3) == 4
# Les points du tableau tiennent dans le repère
assert all(-6 <= fA(x) <= 8 for x in range(-2, 4))
assert all(-9 <= fB(x) <= 8 for x in range(-1, 5))
# Exercice 3
mA = F(5 - (-7), 3 - (-1)); pA = 5 - mA * 3
assert (mA, pA) == (3, -4) and mA * -1 + pA == -7
mB = F(1 - 11, 2 - (-3)); pB = 1 - mB * 2
assert (mB, pB) == (-2, 5) and mB * -3 + pB == 11
print("OK : toutes les assertions passent")
