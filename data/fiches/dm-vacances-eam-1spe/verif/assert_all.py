"""Une assertion par résultat chiffré des corrigés (DM de vacances, annales de l'épreuve anticipée, 1re spé).

Calculs exacts (Fraction, Decimal), sans dépendance : python3 verif/assert_all.py
"""
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction as F

# ---------------------------------------------------------------- Exercice 1
pA, pA_J, pAb_J = F(6, 10), F(4, 10), F(2, 10)
pAb = 1 - pA
pA_Jb = 1 - pA_J
pAb_Jb = 1 - pAb_J
# 1. Arbre complété
assert pAb == F(4, 10)
assert pA_Jb == F(6, 10)
assert pAb_Jb == F(8, 10)
assert pA + pAb == 1 and pA_J + pA_Jb == 1 and pAb_J + pAb_Jb == 1
# 2. P(A ∩ J)
pAJ = pA * pA_J
assert pAJ == F(24, 100)
# 3. Probabilités totales
pAbJ = pAb * pAb_J
assert pAbJ == F(8, 100)
pJ = pAJ + pAbJ
assert pJ == F(32, 100)
# 4. P_J(A) = 3/4 > 1/2
pJ_A = pAJ / pJ
assert pJ_A == F(3, 4) and pJ_A == F(75, 100) and pJ_A > F(1, 2)
assert pA_J == F(4, 10)  # à ne pas confondre avec P_J(A)
# 5.a. Loi de X
loi = {0: pAJ, 2: pA * pA_Jb, 5: pAb}
assert loi[0] == F(24, 100)
assert loi[2] == F(36, 100)
assert loi[5] == F(4, 10)
assert sum(loi.values()) == 1
# 5.b. Espérance
assert 2 * loi[2] == F(72, 100) and 5 * loi[5] == 2
EX = sum(x * p for x, p in loi.items())
assert EX == F(272, 100)

# ---------------------------------------------------------------- Exercice 2
q = F(108, 100)
u = [F(10000)]
for _ in range(30):
    u.append(q * u[-1] - 300)
# 1.
assert q * 10000 == 10800
assert u[1] == 10500
# 2.a.
assert u[0] - 3750 == 6250
# Aide au calcul
assert 10000 - 3750 == 6250
assert q * 4050 == 4374
assert F(4050) / q == 3750
assert 3750 * q == 4050
# 2.b. v_{n+1} = 1,08 v_n (300 + 3750 = 4050)
assert 300 + 3750 == 4050
v = [x - 3750 for x in u]
assert all(v[n + 1] == q * v[n] for n in range(30))
# 2.d./2.e. Forme explicite
assert all(v[n] == 6250 * q**n for n in range(31))
assert all(u[n] == 6250 * q**n + 3750 for n in range(31))


def affichage_tableur(x: F) -> Decimal:
    """Valeur exacte si elle tient en 10 chiffres significatifs, sinon arrondie à 10."""
    d = Decimal(x.numerator) / Decimal(x.denominator)
    entiers = len(str(int(d)))
    return d.quantize(Decimal(1).scaleb(-(10 - entiers)), rounding=ROUND_HALF_UP).normalize()


# Le tableau de l'énoncé (colonne B, lignes 2 à 21), recopié tel qu'affiché
tableau = [
    "10000", "10500", "11040", "11623.2", "12253.056", "12933.30048", "13667.96452",
    "14461.40168", "15318.31381", "16243.77892", "17243.28123", "18322.74373",
    "19488.56323", "20747.64829", "22107.46015", "23576.05696", "25162.14152",
    "26875.11284", "28725.12187", "30723.13162",
]
assert len(tableau) == 20
for n, affiche in enumerate(tableau):
    assert affichage_tableur(6250 * q**n + 3750) == Decimal(affiche).normalize(), (n, affiche)
    assert affichage_tableur(u[n]) == Decimal(affiche).normalize(), (n, affiche)
# 3. Seuil de 19 000
assert round(float(u[11]), 1) == 18322.7 and u[11] < 19000
assert round(float(u[12]), 1) == 19488.6 and u[12] >= 19000
assert min(n for n in range(31) if u[n] >= 19000) == 12
assert all(u[n + 1] > u[n] for n in range(30))  # suite croissante
assert 2020 + 11 == 2031 and 2020 + 12 == 2032 and 2032 - 2 == 2030

# ---------------------------------------------------------------- Exercice 3
f = lambda x: x**2 + 2 * x - 3
g = lambda x: x**2 + x - 6
h = lambda x: x + 3
a, b, c = 1, 2, -3
# 1. Sommet
xS = F(-b, 2 * a)
assert xS == -1
assert (-1) ** 2 == 1 and 2 * (-1) == -2
assert f(xS) == -4
# 2.a. Racines de g
assert 9 - 3 - 6 == 0 and g(-3) == 0
assert 4 + 2 - 6 == 0 and g(2) == 0
# 2.b. Signe de g (a = 1 > 0) : + à l'extérieur des racines, - entre
assert all(g(F(k, 4)) > 0 for k in range(-40, -12))
assert all(g(F(k, 4)) < 0 for k in range(-11, 8))
assert all(g(F(k, 4)) > 0 for k in range(9, 40))
# 3. f - h = g (polynômes de degré 2 égaux en 3 points, et plus)
assert all(f(x) - h(x) == g(x) for x in range(-10, 11))
# 4. Intersections
assert h(-3) == 0 and h(2) == 5
assert f(-3) == 0 and f(2) == 5
assert 9 - 6 - 3 == 0 and 4 + 4 - 3 == 5
# 5. Schéma : les trois points tiennent dans la fenêtre x ∈ [-5 ; 4], y ∈ [-5 ; 6], sur des nœuds
for (x, y) in [(-1, -4), (-3, 0), (2, 5)]:
    assert -5 <= x <= 4 and -5 <= y <= 6
    assert f(x) == y
assert h(-1) == 2  # S n'est pas sur D

print("OK : toutes les assertions passent")
