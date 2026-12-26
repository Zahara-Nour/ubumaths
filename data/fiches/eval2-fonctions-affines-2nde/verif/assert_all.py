"""Une assertion par résultat des corrigés (évaluation 2 fonctions affines, 2de)."""
from fractions import Fraction as F

# Exercice 2, sujet A : f(x) = 2x - 4, g(x) = -x/2 + 6
fA = lambda x: 2 * x - 4
gA = lambda x: F(-1, 2) * x + 6
assert [fA(x) for x in (3, 4, 5)] == [2, 4, 6]
assert fA(0) == -4 and fA(9) == 14
assert F(fA(4) - fA(3), 1) == 2
assert F(4, 2) == 2 and fA(2) == 0
assert F(9, 2) == F(9, 2) and fA(F(9, 2)) == 5
assert fA(7) == 10 and fA(F(69, 10)) < 10  # f croissante : f(x) >= 10 <=> x >= 7
assert gA(0) == 6 and gA(2) == 5 and gA(4) == 4 and gA(12) == 0
assert F(4 - 6, 4 - 0) == F(-1, 2)
assert fA(4) == gA(4) == 4 and F(5, 2) * 4 == 10
# Dg et Df dans le repère x [-1;12], y [-5;10] ; points de Dg lus aux nœuds
assert all(-5 <= gA(x) <= 10 for x in range(-1, 13))
assert -5 <= fA(0) <= 10 and -5 <= fA(4) <= 10

# Exercice 2, sujet B : f(x) = 3x - 3, g(x) = -x/3 + 7
fB = lambda x: 3 * x - 3
gB = lambda x: F(-1, 3) * x + 7
assert [fB(x) for x in (3, 4, 5)] == [6, 9, 12]
assert fB(0) == -3 and fB(9) == 24
assert fB(1) == 0
assert fB(6) == 15
assert fB(8) == 21
assert gB(0) == 7 and gB(3) == 6 and gB(6) == 5 and gB(9) == 4
assert F(6 - 7, 3) == F(-1, 3)
assert fB(3) == gB(3) == 6 and F(10, 3) * 3 == 10
assert all(-4 <= gB(x) <= 10 for x in range(-1, 11))
assert -4 <= fB(0) <= 10 and -4 <= fB(3) <= 10

# Exercice 3, sujet A : cuve, f(x) = 15x + 200
c = lambda x: 15 * x + 200
assert c(1) == 215 and c(2) == 230 and c(30) == 650
assert c(40) == 800
assert 24 * 15 == 360
s = F(160, 15)
assert s == F(32, 3) and c(s) == 360 and s <= 40
assert (s - 10) * 60 == 40  # 10 min 40 s

# Exercice 3, sujet B : chauffe-eau, f(x) = 0,4x + 15
h = lambda x: F(2, 5) * x + 15
assert h(1) == F(77, 5) and h(2) == F(79, 5)  # 15,4 et 15,8
assert h(30) == 27 and h(100) == 55
t = F(25) / F(2, 5)
assert t == F(125, 2) and h(t) == 40  # 62,5 min
assert t - 60 == F(5, 2)  # 1 h 2 min 30 s
print("OK : toutes les assertions passent")
