"""Vérification des résultats des corrigés — « Représentation paramétrique · Vecteur normal et équation cartésienne · Grands classiques ».

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Calcul exact (Fraction ; une racine carrée se compare par son carré), `math` pour les arrondis.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-espace-equations/classiques/verif/assert_all.py
"""

import importlib.util
import re
import sys
from fractions import Fraction as Q
from itertools import combinations, product
from math import asin, atan, degrees, sqrt
from pathlib import Path

sys.dont_write_bytecode = True
DIR = Path(__file__).resolve().parent.parent
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def egal(a, b, label):
    ok(a == b, f"{label} : {a} != {b}")


def arrondi(x, decimales, attendu, label):
    egal(f"{x:.{decimales}f}", attendu, label)


def proche(a, b, label, tol=1e-9):
    ok(abs(a - b) < tol, f"{label} : {a} != {b}")


def v(p, q):
    return tuple(b - a for a, b in zip(p, q))


def ps(a, b):
    return sum(x * y for x, y in zip(a, b))


def n2(a):
    return ps(a, a)


def d2(p, q):
    return n2(v(p, q))


def k(t, a):
    return tuple(t * x for x in a)


def plus(*vs):
    return tuple(sum(c) for c in zip(*vs))


def det(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def colineaires(a, b):
    return all(a[i] * b[j] == a[j] * b[i] for i, j in combinations(range(len(a)), 2))


def aire(points):
    """Aire d'un polygone plan (coordonnées (x ; y))."""
    return abs(sum(Q(p[0] * q[1] - p[1] * q[0]) for p, q in zip(points, points[1:] + points[:1]))) / 2


O = (0, 0, 0)
GRILLE = list(product((-7, -2, 0, 1, 3, Q(5, 2)), repeat=3))

# ═══ C01 — Distance d'un point à un plan ═══
np = (2, -1, 2)


def kp(m):
    return ps(np, m) - 3


A, B, H = (4, -1, 6), (1, 3, -1), (0, 1, 2)
for t in range(-4, 5):
    egal(kp(plus(A, k(t, np))), 18 + 9 * t, "1a 18 + 9t")
egal(plus(A, k(-2, np)), H, "1a H")
egal(kp(H), 0, "1a H dans P")
egal(v(A, H), (-4, 2, -4), "1a AH")
egal(16 + 4 + 16, 36, "1a somme des carrés")
egal(d2(A, H), 6**2, "1a AH = 6")
for x, y in product(range(-3, 4), repeat=2):
    m = (x, y, Q(3 - 2 * x + y, 2))
    egal(kp(m), 0, "1b M dans P")
    egal(ps(v(A, H), v(H, m)), 0, "1b orthogonalité")
    egal(d2(A, m), d2(A, H) + d2(H, m), "1b Pythagore")
for nn, d, e in (((2, -1, 2), -3, A), ((1, 5, -3), 7, (2, 0, -4)), ((0, 3, 0), 1, (5, 5, 5)), ((-2, 1, 4), 0, (1, 2, 0))):
    t = -Q(ps(nn, e) + d, n2(nn))
    g = plus(e, k(t, nn))
    egal(ps(nn, g) + d, 0, "2a G dans R")
    egal(d2(e, g), Q(ps(nn, e) + d) ** 2 / n2(nn), "2b EG²")
egal((2 * 4 - (-1) + 2 * 6 - 3, 2**2 + (-1) ** 2 + 2**2, 18 / 3), (18, 9, 6), "2b application")
egal((kp(A), kp(B), 2 - 3 - 2 - 3), (18, -6, -6), "3a k(A), k(B)")
egal(Q(6, 3), 2, "3a distance de B")
egal(v(A, B), (-3, 4, -7), "3b AB")
for s in (0, Q(1, 5), Q(3, 4), 1):
    ms = plus(A, k(s, v(A, B)))
    egal(ms, (4 - 3 * s, -1 + 4 * s, 6 - 7 * s), "3b M_s")
    egal(kp(ms), 18 - 24 * s, "3b 18 - 24s")
    egal(kp(ms), (1 - s) * kp(A) + s * kp(B), "3c fonction affine de k(A) à k(B)")
I = plus(A, k(Q(3, 4), v(A, B)))
egal((I, kp(I)), ((Q(7, 4), 2, Q(3, 4)), 0), "3b I")
for x, y in product(range(-3, 4), repeat=2):
    for d, val in ((9, -12), (-9, 6), (3, -6)):
        egal(kp((x, y, Q(-d - 2 * x + y, 2))), val, "4 k constant sur un plan parallèle")
egal((Q(12, 3), Q(6, 3)), (4, 2), "4 distances")
nq = (2, 2, -1)
egal((n2(np), n2(nq)), (9, 9), "5a normes 3")
for m in GRILLE:
    a, b = kp(m), ps(nq, m) - 3
    f1, f2 = m[1] - m[2], 4 * m[0] + m[1] + m[2] - 6
    egal((b - a, a + b), (3 * f1, f2), "5a différence et somme")
    egal(abs(a) == abs(b), f1 == 0 or f2 == 0, "5a équivalence")
egal(ps((0, 1, -1), (4, 1, 1)), 0, "5b perpendiculaires")
U, V, W = (12, 0, 0), (0, 6, 0), (0, 0, 6)


def kuvw(m):
    return ps((1, 2, 2), m) - 12


egal([kuvw(p) for p in (U, V, W, O)], [0, 0, 0, -12], "6a plan (UVW)")
ok(not colineaires(v(U, V), v(U, W)), "6a non alignés")
egal((Q(12, 12), Q(12, 6)), (1, 2), "auto 3 coefficients pour d = -12")
egal(n2((1, 2, 2)), 9, "6b norme 3")
for r in (Q(3, 2), 6):
    egal(kuvw((r, r, r)), 5 * r - 12, "6b 5r - 12")
    egal(abs(Q(5 * r - 12)) / 3, r, "6b r est solution")
egal([r for r in (Q(i, 4) for i in range(0, 100)) if abs(5 * r - 12) == 3 * r], [Q(3, 2), 6], "6b deux solutions")
ok(5 * Q(3, 2) - 12 < 0 < 5 * 6 - 12, "6b côté de O pour 3/2 seulement")
contact = plus((Q(3, 2),) * 3, k(Q(1, 2), (1, 2, 2)))
ok(kuvw(contact) == 0 and min(contact) > 0, "6b le point de contact est dans la face UVW")
ok(all(kuvw(p) < 0 for p in ((0, 1.5, 1.5), (1.5, 0, 1.5), (1.5, 1.5, 0))), "6b les trois autres points de contact sont dans les faces")
egal(Q(12 * 6, 2), 36, "6c aire de OUV")
egal(Q(1, 3) * 36 * 6, 72, "6c volume")
egal(Q(abs(det(U, V, W)), 6), 72, "6c volume, autre calcul")
egal(Q(12, 3), 4, "6c distance de O")
egal(Q(3 * 72, 4), 54, "6c aire de UVW")
egal(n2(v(U, V)) * n2(v(U, W)) - ps(v(U, V), v(U, W)) ** 2, (2 * 54) ** 2, "6c aire de UVW, autre calcul")
egal((Q(12 * 6, 2), Q(6 * 6, 2), 36 + 36 + 18 + 54), (36, 18, 144), "6c aires")
egal((Q(144, 3), Q(72, 48)), (48, Q(3, 2)), "6c r")

# ═══ C04 — Les trois gerbes ═══
L1, L2, L3 = (3, 2, 1, 39), (2, 3, 1, 34), (1, 2, 3, 26)


def vaut(eq, m):
    return ps(eq[:3], m)


def combi(a, x, b, y):
    return plus(k(a, x), k(b, y))


def pd(t):
    return (t, t - 5, 49 - 5 * t)


ok(not colineaires(L1[:3], L2[:3]), "1b sécants")
egal(combi(1, L1, -1, L2), (1, -1, 0, 5), "2a x - y = 5")
for t in (-3, 0, 5, Q(37, 4), 20):
    egal((vaut(L1, pd(t)), vaut(L2, pd(t))), (39, 34), "2c dans P1 et P2")
    egal(vaut(L3, pd(t)), 137 - 12 * t, "3 137 - 12t")
    egal(vaut((0, 5, 1), pd(t)), 24, "4b contient d")
    egal(vaut((5, 5, 2), pd(t)), 73, "5 vaut 73 sur d")
    for m in (0, Q(3, 5), 1, 3, 10):
        egal(vaut((1, 2, m), pd(t)) - 26, (3 - 5 * m) * t - (36 - 49 * m), "6 équation en t")
egal(v(pd(0), pd(1)), (1, 1, -5), "2c vecteur directeur")
egal((137 - 26, Q(111, 12)), (111, Q(37, 4)), "3 t")
sol = (Q(37, 4), Q(17, 4), Q(11, 4))
egal(pd(Q(37, 4)), sol, "3 point commun")
egal(tuple(map(float, sol)), (9.25, 4.25, 2.75), "3 décimaux")
egal([vaut(e, sol) for e in (L1, L2, L3)], [39, 34, 26], "3 vérification")
R1, R2 = combi(3, L2, -2, L1), combi(3, L3, -1, L1)
egal((R1, R2), ((0, 5, 1, 24), (0, 4, 8, 39)), "4a combinaisons")
egal(combi(5, R2, -4, R1), (0, 0, 36, 99), "4a 36z = 99")
egal((5 * 39, 4 * 24, Q(99, 36)), (195, 96, Q(11, 4)), "4a z")
egal((24 - Q(11, 4), Q(85, 4) / 5), (Q(85, 4), Q(17, 4)), "4a y")
egal((2 * Q(17, 4), 39 - Q(34, 4) - Q(11, 4), Q(111, 4) / 3), (Q(34, 4), Q(111, 4), Q(37, 4)), "4a x")
ok(not colineaires((0, 5, 1), (3, 2, 1)), "4b sécant à P1")
egal(combi(1, L1, 1, L2), (5, 5, 2, 73), "5a somme de L1 et L2")
for t in [Q(i, 10) for i in range(-20, 150)]:
    egal(min(pd(t)) > 0, 5 < t < Q(98, 10), "5a volumes strictement positifs")
    egal(min(pd(t)) >= 0, 5 <= t <= Q(98, 10), "auto 3 volumes positifs")
for a, b in combinations(((3, 2, 1), (2, 3, 1), (5, 5, 2)), 2):
    ok(not colineaires(a, b), "5b sécants deux à deux")
egal(ps((5, 5, 2), (1, 1, -5)), 0, "5b parallèle à d")
egal(3 - 5 * Q(3, 5), 0, "6 m = 3/5")
egal((49 * Q(3, 5), 36 - 49 * Q(3, 5)), (Q(147, 5), Q(33, 5)), "6 second membre")
for m in (0, 1, 2, 3, Q(1, 2)):
    t = (36 - 49 * m) / Q(3 - 5 * m)
    egal([vaut((1, 2, m), pd(t)), vaut(L1, pd(t)), vaut(L2, pd(t))], [26, 39, 34], "6 un point commun")

# ═══ C02 — L'ombre d'un cube ═══
u = (1, 2, -2)
A, B, C, D = (0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0)
E, F, G, H = (plus(p, (0, 0, 2)) for p in (A, B, C, D))


def rayon(p, t, w=u):
    return plus(p, k(t, w))


def ombre(p):
    return rayon(p, Q(p[2], 2))


for a, b, c in GRILLE:
    egal(ombre((a, b, c)), (a + Q(c) / 2, b + c, 0), "1a formule")
egal([ombre(p) for p in (E, F, G, H)], [(1, 2, 0), (3, 2, 0), (3, 4, 0), (1, 4, 0)], "1b ombres")
egal([ombre(p) for p in (A, B, C, D)], [A, B, C, D], "1b points du sol")
egal(d2(A, ombre(E)), 5, "2a AE' = √5")
arrondi(sqrt(5), 2, "2.24", "2a")
arrondi(degrees(atan(2 / sqrt(5))), 1, "41.8", "2a angle")
proche(atan(2 / sqrt(5)), asin(2 / 3), "2a sinus 2/3 (plan)")
for h in (1, 2, 3, Q(7, 2)):
    egal(d2(A, ombre((0, 0, h))), Q(5) * h * h / 4, "2b (h√5/2)²")
    egal(d2((4, -1, 0), ombre((4, -1, h))), Q(5) * h * h / 4, "2b ailleurs")
for (p, q, r), m in product(((1, 2, 3), (0, -4, 5), (2, 0, 0)), GRILLE[::17]):
    egal(v(ombre(m), ombre(plus(m, (p, q, r)))), (p + Q(r, 2), q + r, 0), "3a M'N'")
for p, q in ((E, F), (F, G), (E, H)):
    egal(v(ombre(p), ombre(q)), v(p, q), "3b face EFGH")
hexa = [A, B, ombre(F), ombre(G), ombre(H), D]
egal((v(A, B), v(ombre(H), ombre(G))), ((2, 0, 0), (2, 0, 0)), "4a")
egal((v(B, ombre(F)), v(D, ombre(H))), ((1, 2, 0), (1, 2, 0)), "4a")
egal((v(ombre(F), ombre(G)), v(A, D)), ((0, 2, 0), (0, 2, 0)), "4a")
egal((aire(hexa), 3 * 4 - 2 * Q(1 * 2, 2)), (10, 10), "4b aire")
egal(aire(hexa) - aire([A, B, C, D]), 6, "4b hors du cube")
# L'hexagone est convexe et contient les ombres des huit sommets
for p, q in zip(hexa, hexa[1:] + hexa[:1]):
    for s in (A, B, C, D, E, F, G, H):
        w, z = v(p, q), v(p, ombre(s))
        ok(w[0] * z[1] - w[1] * z[0] >= 0, "4 enveloppe convexe")
G1, H1 = rayon(G, Q(1, 2)), rayon(H, Q(1, 2))
egal((G1, H1), ((Q(5, 2), 3, 1), (Q(1, 2), 3, 1)), "5a G1, H1")
egal((rayon(F, 1), rayon(F, Q(3, 2))[1]), ((3, 2, 0), 3), "5a rayon de F")
I, J = k(Q(1, 2), plus(F, G)), k(Q(1, 2), plus(D, H))
egal((I, J), ((2, 1, 2), (0, 2, 1)), "5b milieux")
I1, J1 = ombre(I), ombre(J)
egal((I1, J1), ((3, 3, 0), (Q(1, 2), 3, 0)), "5b I', J'")
egal((v(J1, I1), v(H1, G1), v(J1, H1)), ((Q(5, 2), 0, 0), (2, 0, 0), (0, 0, 1)), "5c vecteurs")
egal(ps(v(J1, H1), v(J1, I1)), 0, "5c trapèze rectangle")
egal((aire([(p[0], p[2]) for p in (I1, G1, H1, J1)]), (Q(5, 2) + 2) / 2), (Q(9, 4), Q(9, 4)), "5c aire sur le mur")
egal(aire([J1, I1, ombre(G), ombre(H)]), Q(9, 4), "5c trapèze au-delà")
egal((aire([A, B, ombre(F), I1, J1, D]), 10 - Q(9, 4)), (Q(31, 4), Q(31, 4)), "5c aire au sol 7.75")
# Contrôle : les points du cube éclairés dont le rayon touche le mur tombent dans le trapèze
for i, j, l in product(range(9), repeat=3):
    p = (Q(i, 4), Q(j, 4), Q(l, 4))
    m = rayon(p, (3 - p[1]) / 2)
    if m[2] >= 0:
        ok(m[2] <= 1 and Q(1, 2) <= m[0] <= 3 - m[2] / 2, "5c ombre sur le mur dans le trapèze")

w = (1, 1, -1)
egal((v(E, C), ps(w, w)), ((2, 2, -2), 3), "6a EC = 2v")


def ecran(p):
    return rayon(p, Q(p[2] - p[0] - p[1], 3), w)


for m in GRILLE:
    egal(ps(w, ecran(m)), 0, "6a image dans R")
egal([Q(p[2] - p[0] - p[1], 3) for p in (E, C, B, D, G, A, F, H)], [Q(2, 3), Q(-4, 3), Q(-2, 3), Q(-2, 3), Q(-2, 3), 0, 0, 0], "6b t")
K = ecran(E)
egal((K, ecran(C)), ((Q(2, 3), Q(2, 3), Q(4, 3)),) * 2, "6b K")
B2, D2, G2 = map(ecran, (B, D, G))
egal(B2, (Q(4, 3), -Q(2, 3), Q(2, 3)), "6b B2")
egal(D2, (-Q(2, 3), Q(4, 3), Q(2, 3)), "6b D2")
egal(G2, (Q(4, 3), Q(4, 3), Q(8, 3)), "6b G2")
egal([ecran(p) for p in (A, F, H)], [A, F, H], "6b A, F, H")
egal(v(K, A), (-Q(2, 3), -Q(2, 3), -Q(4, 3)), "6c KA")
egal(v(K, B2), (Q(2, 3), -Q(4, 3), -Q(2, 3)), "6c KB2")
egal(v(K, F), (Q(4, 3), -Q(2, 3), Q(2, 3)), "6c KF")
egal((v(K, G2), v(K, H), v(K, D2)), (v(A, K), v(B2, K), v(F, K)), "6c opposés")
reg = [A, B2, F, G2, H, D2]
egal((v(A, B2), v(B2, F), v(F, G2)), (v(K, F), v(K, G2), v(K, H)), "6c côtés")
for p, q in zip(reg, reg[1:] + reg[:1]):
    egal((d2(K, p), d2(p, q)), (Q(8, 3), Q(8, 3)), "6c rayons et côtés")
egal(Q(4 * 6, 9), Q(8, 3), "6c (2√6/3)²")
egal(6 * Q(1, 4) * Q(8, 3), 4, "6c aire 4√3")
arrondi(4 * sqrt(3), 2, "6.93", "6c")

# ═══ C03 — La fenêtre de Dürer ═══
S0 = {"A": (1, 4, -3), "B": (3, 4, -3), "C": (3, 4, -1), "D": (1, 4, -1)}
cube = {**S0, **{c + "1": (x, 6, z) for c, (x, _, z) in S0.items()}}


def im(p):
    return (Q(2 * p[0]) / p[1], Q(2 * p[2]) / p[1])


for p in [m for m in GRILLE if m[1] > 2]:
    q = k(Q(2) / p[1], p)
    egal((q[1], (q[0], q[2])), (2, im(p)), "1a M' sur la fenêtre et sur (OM)")
    egal(im(k(3, p)), im(p), "1b même image")
attendu = {
    "A": (Q(1, 2), -Q(3, 2)), "B": (Q(3, 2), -Q(3, 2)), "C": (Q(3, 2), -Q(1, 2)), "D": (Q(1, 2), -Q(1, 2)),
    "A1": (Q(1, 3), -1), "B1": (1, -1), "C1": (1, -Q(1, 3)), "D1": (Q(1, 3), -Q(1, 3)),
}  # fmt: skip
for c, p in cube.items():
    egal(im(p), attendu[c], f"2a image de {c}")
for s, cote in (("", 1), ("1", Q(2, 3))):
    a, b, c, d = (attendu[x + s] for x in "ABCD")
    egal((v(a, b), v(d, c), v(a, d)), ((cote, 0), (cote, 0), (0, cote)), "2a carré")
# 2b : (axe, valeur, sommets de la face) ; visible si O et le cube sont de part et d'autre
visibles = []
for axe, val in product((0, 1, 2), (0, 1)):
    bornes = sorted({p[axe] for p in cube.values()})
    plan, autre = bornes[val], bornes[1 - val]
    if (0 - plan) * (autre - plan) < 0:
        visibles.append((axe, plan))
egal(visibles, [(0, 1), (1, 4), (2, -1)], "2b faces visibles : x = 1, y = 4, z = -1")
egal([c for c, p in cube.items() if not any(p[a] == b for a, b in visibles)], ["B1"], "2b sommet caché")
for (a, b, c), m in product(((0, 1, 0), (1, 1, 0), (-1, 1, 0), (3, 2, -5)), ((1, 4, -3), (-2, 3, 7))):
    x, z = im(plus(m, k(10**9, (a, b, c))))
    proche(float(x), 2 * a / b, "3a limite X", 1e-7)
    proche(float(z), 2 * c / b, "3a limite Z", 1e-7)
for t in range(-3, 4):
    egal(im(plus((1, 4, -3), k(t, (5, 0, 7)))), plus(im((1, 4, -3)), k(t, (Q(10, 4), Q(14, 4)))), "3c b = 0")
egal((v(cube["D"], cube["C1"]), v(cube["C"], cube["D1"])), ((2, 2, 0), (-2, 2, 0)), "4a diagonales")
V1, V2 = (Q(2 * 2, 2), 0), (Q(2 * -2, 2), 0)
egal((V1, V2), ((2, 0), (-2, 0)), "4a points de fuite")
egal(v(attendu["D"], attendu["C1"]), (Q(1, 2), Q(1, 6)), "4a D'C1'")
egal(v(attendu["D"], V1), (Q(3, 2), Q(1, 2)), "4a D'V1")
egal(v(attendu["D"], V1), k(3, v(attendu["D"], attendu["C1"])), "4a alignés")
ok(colineaires(v(attendu["C"], V2), v(attendu["C"], attendu["D1"])), "figure : C', D1', V2 alignés")
for c in "ABCD":
    ok(colineaires(attendu[c], attendu[c + "1"]), "figure : les fuyantes passent par F")
egal((n2(V1), n2(V2), n2((0, 2, 0))), (4, 4, 4), "4b distances égales à 2")
centre = k(Q(1, 2), plus(cube["D"], cube["C1"]))
egal((centre, k(Q(1, 2), plus(cube["C"], cube["D1"]))), ((2, 5, -1), (2, 5, -1)), "5 centre")
S1 = im(centre)
egal(S1, (Q(4, 5), -Q(2, 5)), "5 S'")
for a, b in (("D", "C1"), ("C", "D1")):
    p, q = attendu[a], attendu[b]
    ok(colineaires(v(p, S1), v(p, q)) and 0 < ps(v(p, S1), v(p, q)) < n2(v(p, q)), "5 sur le segment")
ok(not colineaires(v(attendu["D"], attendu["C1"]), v(attendu["C"], attendu["D1"])), "5 non parallèles")
milieu = k(Q(1, 2), plus(attendu["D"], attendu["C1"]))
egal(milieu, (Q(3, 4), -Q(5, 12)), "5 milieu")
ok(d2(S1, attendu["C1"]) < d2(S1, attendu["D"]), "5 plus proche de C1'")
for x, y in product((-4, 0, 1, 3), (3, 4, 6, 10)):
    X, Z = im((x, y, -3))
    egal((-6 / Z, -3 * X / Z), (y, x), "6 formules")
egal((Q(-6, -1), Q(-3 * 1, -1)), (6, 3), "6 point B1")

# ═══ Fichiers : huit par dossier, figures identiques à celles de figures.py, mêmes nombres en français et en anglais ═══
spec = importlib.util.spec_from_file_location("figures", DIR / "verif/figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
CLES = [f"C0{i}-{x}.md" for i in range(1, 5) for x in ("guided", "autonomous")]
DOSSIERS = ("md", "sol", "en", "sol-en")
blocs = dict.fromkeys(((d, c) for d in DOSSIERS for c in CLES), 0)
for chemin, texte in figures.attendus():
    ok(texte in (DIR / chemin).read_text(), f"figure périmée dans {chemin}")
    blocs[tuple(chemin.split("/"))] += 1
for d in DOSSIERS:
    egal(sorted(p.name for p in (DIR / d).glob("*.md")), sorted(CLES), f"fichiers de {d}")
    for c in CLES:
        egal((DIR / d / c).read_text().count("```figure"), blocs[d, c], f"aucune autre figure dans {d}/{c}")


def nombres(texte):
    """Tous les nombres du texte, figures exclues, dans l'ordre croissant."""
    texte = re.sub(r"```.*?```", "", texte, flags=re.S).replace("\\,", "")
    return sorted(re.findall(r"\d+(?:\.\d+)?", texte))


for fr, en in (("md", "en"), ("sol", "sol-en")):
    for cle in CLES:
        a, b = nombres((DIR / fr / cle).read_text()), nombres((DIR / en / cle).read_text())
        egal(a, b, f"mêmes nombres dans {fr}/{cle} et {en}/{cle}")

# Figures : données identiques à celles des corrigés
egal({c: figures.CUBE[c] for c in "ABCDEFGH"}, dict(zip("ABCDEFGH", (A, B, C, D, E, F, G, H))), "figure C02 cube")
egal([figures.ombre2(p) for p in (E, F, G, H)], [ombre(p) for p in (E, F, G, H)], "figure C02 ombres")
egal(figures.cube3(), cube, "figure C03 cube")
a, h, m = (figures.PLAN[x] for x in "AHM")
egal((h[2], m[2], v(h, a)[:2]), (0, 0, (0, 0)), "figure C01 : H et M dans le plan, (AH) orthogonale")
pr = [figures.ecran2(p) for p in reg]
for p, q in zip(pr, pr[1:] + pr[:1]):
    proche(d2(p, q), 8 / 3, "figure C02 hexagone régulier")
d0, a0, b0 = figures.sommets_prisme()
egal([vaut(L1, d0), vaut(L2, d0)], [39, 34], "figure C04 d")
egal([vaut(L1, a0), vaut((5, 5, 2), a0)], [39, 80], "figure C04 P1 et le plan 80")
egal([vaut(L2, b0), vaut((5, 5, 2), b0)], [34, 80], "figure C04 P2 et le plan 80")
proche(figures.coupe2(a0)[1], figures.coupe2(b0)[1], "figure C04 troisième plan horizontal")

print(f"OK : {n} assertions")
