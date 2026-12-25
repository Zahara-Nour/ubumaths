"""Vérification des résultats des corrigés — « Orthogonalité et distances dans l'espace · Grands classiques ».

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Calcul exact (Fraction ; un nombre a·√n se compare par son carré), `math` pour les arrondis.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-espace-produit-scalaire/classiques/verif/assert_all.py
"""

import importlib.util
import re
import sys
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import acos, asin, cos, degrees, pi, radians, sin, sqrt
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
    return all(a[i] * b[j] == a[j] * b[i] for i, j in ((0, 1), (0, 2), (1, 2)))


O = (0, 0, 0)

# ═══ C01 — Le catadioptre ═══
I3, J3, K3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
N1, N2, N3 = (Q(1, 3), Q(2, 3), Q(2, 3)), (Q(2, 3), Q(1, 3), Q(-2, 3)), (Q(2, 3), Q(-2, 3), Q(1, 3))


def miroir(u, m):
    return plus(u, k(-2 * ps(u, m), m))


essais = [(2, -3, 5), (-1, -1, -2), (7, 0, 4), (Q(1, 2), Q(-5, 3), 1)]
for u in essais:
    for m in (I3, J3, K3, N1, N2, N3):
        egal(n2(m), 1, "normale unitaire")
        t = plus(u, k(-ps(u, m), m))
        r = miroir(u, m)
        egal(ps(t, m), 0, "1a t orthogonal à n")
        egal(ps(r, m), -ps(u, m), "1b r.n = -u.n")
        egal(n2(r), n2(u), "1b même norme")
        egal(n2(u), ps(u, m) ** 2 + n2(t), "1b carré de la norme")
    a, b, c = u
    egal(miroir(u, K3), (a, b, -c), "2a")
    for base in ((I3, J3, K3), (N1, N2, N3)):
        for ordre in permutations(base):
            r = u
            for m in ordre:
                r = miroir(r, m)
            egal(r, k(-1, u), "2b, 5b trois miroirs, tout ordre")
    egal(miroir(miroir(u, I3), J3), (-a, -b, c), "2c deux miroirs")
    egal(plus(*(k(ps(u, m), m) for m in (N1, N2, N3))), u, "5a décomposition")
    egal(
        miroir(u, N1),
        plus(k(-ps(u, N1), N1), k(ps(u, N2), N2), k(ps(u, N3), N3)),
        "5b premier miroir",
    )
for a, b in combinations((N1, N2, N3), 2):
    egal(ps(a, b), 0, "normales orthogonales")

u = (-1, -1, -2)
A, P, Qp, R, S = (5, 4, 6), (2, 1, 0), (1, 0, 2), (0, 1, 4), (1, 2, 6)
egal(v(A, P), (-3, -3, -6), "3a AP")
egal(v(A, P), k(3, u), "3a AP = 3u")
egal(v(P, Qp), (-1, -1, 2), "3a PQ")
egal(v(Qp, R), (-1, 1, 2), "3a QR")
egal(v(R, S), (1, 1, 2), "3a RS")
egal((P[2], Qp[1], R[0]), (0, 0, 0), "3b miroirs")
egal(miroir(u, K3), v(P, Qp), "3b en P")
egal(miroir(v(P, Qp), J3), v(Qp, R), "3b en Q")
egal(miroir(v(Qp, R), I3), v(R, S), "3b en R")
egal(v(R, S), k(-1, u), "3b RS = -u")


# Autonome : les points se retrouvent en suivant le rayon jusqu'à la première coordonnée nulle
def suivant(p, w):
    t, i = min((Q(-p[i], w[i]), i) for i in range(3) if w[i] < 0 and p[i] > 0)
    return t, i, plus(p, k(t, w))


egal(suivant(A, u), (3, 2, P), "auto P, t = 3")
egal([Q(-A[i], u[i]) for i in range(3)], [5, 4, 3], "auto t = 5, 4, 3")
egal(suivant(P, v(P, Qp)), (1, 1, Qp), "auto Q, t = 1")
egal(suivant(Qp, v(Qp, R)), (1, 0, R), "auto R, t = 1")

egal(v(P, R), (-2, 0, 4), "4a PR")
egal(ps(v(P, R), u), -6, "4a PR.u")
egal(n2(u), 6, "4a |u|²")
H = plus(P, k(Q(-6, 6), u))
egal(H, (3, 2, 2), "4a H")
egal(v(H, R), (-3, -1, 2), "4a HR")
egal(ps(v(H, R), u), 0, "4a HR orthogonal à u")
egal(d2(H, R), 14, "4a HR² = 14")
arrondi(sqrt(14), 2, "3.74", "4a")
egal(v(P, O), (-2, -1, 0), "4b PO")
egal(ps(v(P, O), u), 3, "4b PO.u")
G = plus(P, k(Q(3, 6), u))
egal(G, (Q(3, 2), Q(1, 2), -1), "4b G")
egal(ps(v(O, G), u), 0, "4b OG orthogonal à u")
egal(d2(O, G), Q(7, 2), "4b OG² = 3.5")
egal(4 * d2(O, G), d2(H, R), "4b OG = HR / 2")
ok(colineaires(v(R, k(-1, P)), u), "4b la sortie est la symétrique de l'entrée par rapport à O")
egal(round(299792458 * 2.56 / 2, -3), 383734000, "6 distance en m")
egal(round(299792458 * 2.56 / 2 / 1000, -3), 384000, "6 distance en km")

# ═══ C02 — Paris-New York ═══
T = 6371


def globe(lat, lon):
    a, b = radians(lat), radians(lon)
    return (T * cos(a) * cos(b), T * cos(a) * sin(b), T * sin(a))


def proche(a, b, label, tol=1e-9):
    ok(abs(a - b) < tol, f"{label} : {a} != {b}")


for a, b in product((-70, -12, 0, 33, 90), (-170, -20, 0, 100)):
    proche(sqrt(n2(globe(a, b))), T, "1a OM = R", 1e-6)
    for c, d in ((48.85, 2.35), (-31, 140)):
        La, l, Lb, m = map(radians, (a, b, c, d))
        proche(ps(globe(a, b), globe(c, d)) / T**2, sin(La) * sin(Lb) + cos(La) * cos(Lb) * cos(l - m), "1b")
paris, ny = globe(48.85, 2.35), globe(40.71, -74.01)
cosinus = ps(paris, ny) / T**2
theta = acos(cosinus)
arrondi(2.35 + 74.01, 2, "76.36", "2a écart de longitude")
proche(cosinus, sin(radians(48.85)) * sin(radians(40.71)) + cos(radians(48.85)) * cos(radians(40.71)) * cos(radians(76.36)), "2a")
arrondi(cosinus, 4, "0.6088", "2a cos")
arrondi(degrees(theta), 2, "52.50", "2a degrés")
arrondi(theta, 4, "0.9163", "2b radians")
arrondi(52.50 * pi / 180, 4, "0.9163", "2b radians depuis l'arrondi")
arrondi(T * theta, 0, "5838", "2b distance")
arrondi(5838 / 900, 3, "6.487", "2b durée")
arrondi(0.487 * 60, 0, "29", "2b minutes")
arrondi((T * theta / 900 - 6) * 60, 0, "29", "2b minutes sans arrondi")
corde = sqrt(d2(paris, ny))
proche(corde, 2 * T * sin(theta / 2), "3a corde", 1e-6)
arrondi(corde, 0, "5636", "3a")
arrondi(2 * T * sin(radians(52.50) / 2), 0, "5636", "3a avec 52.50°")
arrondi(T * theta - corde, 0, "202", "3a gain")
egal(5838 - 5636, 202, "3a gain des arrondis")
proche(T - sqrt(n2(k(0.5, plus(paris, ny)))), T * (1 - cos(theta / 2)), "3b", 1e-6)
arrondi(T * (1 - cos(theta / 2)), 0, "657", "3b")
A2, B2 = globe(45, 0), globe(45, 90)
arrondi(pi * T * sqrt(2) / 4, 0, "7076", "4a")
proche(pi * T * sqrt(2) / 4, T * cos(radians(45)) * pi / 2, "4a quart de cercle", 1e-6)
proche(ps(A2, B2) / T**2, 0.5, "4b cos")
proche(acos(0.5), pi / 3, "4b θ")
arrondi(pi * T / 3, 0, "6672", "4b")
arrondi(pi * T * sqrt(2) / 4 - pi * T / 3, 0, "405", "4b écart")
s = plus(A2, B2)
for x, y in zip(s, (T * sqrt(2) / 2, T * sqrt(2) / 2, T * sqrt(2))):
    proche(x, y, "5a somme", 1e-6)
proche(n2(s) / T**2, 3, "5a |s|² = 3R²")
milieu = k(1 / sqrt(3), s)
for x, y in zip(milieu, (T / sqrt(6), T / sqrt(6), 2 * T / sqrt(6))):
    proche(x, y, "5a N", 1e-6)
proche(sqrt(n2(milieu)), T, "5a N sur la sphère", 1e-6)
proche(ps(milieu, A2), ps(milieu, B2), "5a N au milieu", 1e-3)
arrondi(2 / sqrt(6), 4, "0.8165", "5b sinus")
arrondi(degrees(asin(2 / sqrt(6))), 1, "54.7", "5b latitude")
ok(9 < 54.7 - 45 < 10, "5b près de 10°")
proche(sqrt(n2(plus(paris, ny))), 2 * T * cos(theta / 2), "auto 3a norme", 1e-6)
proche(plus(paris, ny)[2] / (2 * T * cos(theta / 2)), (sin(radians(48.85)) + sin(radians(40.71))) / (2 * cos(theta / 2)), "auto 3b")
arrondi(sin(radians(48.85)) + sin(radians(40.71)), 4, "1.4052", "auto 3b numérateur")
arrondi(2 * cos(theta / 2), 4, "1.7937", "auto 3b dénominateur")
arrondi(1.4052 / 1.7937, 4, "0.7834", "auto 3b quotient")
lat = degrees(asin((sin(radians(48.85)) + sin(radians(40.71))) / (2 * cos(theta / 2))))
arrondi(lat, 1, "51.6", "auto 3b latitude")
ok(lat > 48.85 > 40.71, "auto 3b plus au nord que Paris")

# ═══ C03 — Hauteurs d'un tétraèdre ═══
for A, B, C, D, H in (((1, 4, -2), (0, 3, 5), (-6, 2, 2), (7, 7, 1), (2, 9, -4)), ((0, 0, 0), (1, 2, 3), (4, -1, 0), (2, 2, -5), (1, 1, 1))):
    egal(ps(v(A, B), v(C, D)) + ps(v(A, C), v(D, B)) + ps(v(A, D), v(B, C)), 0, "1a identité")
    b, c, d = v(A, B), v(A, C), v(A, D)
    egal((v(C, D), v(D, B), v(B, C)), (v(c, d), v(d, b), v(b, c)), "1a vecteurs")
    egal(ps(v(A, B), v(C, D)), ps(v(A, H), v(C, D)) - ps(v(B, H), v(C, D)), "2")
    for X, Y, Z, W in ((C, B, D, A), (C, A, D, B), (D, B, C, A), (D, A, C, B)):
        egal(ps(v(X, H), v(Y, Z)), ps(v(X, W), v(Y, Z)) + ps(v(W, H), v(Y, Z)), "4 Chasles")
    egal(d2(A, C) + d2(B, D) - d2(A, D) - d2(B, C), -2 * ps(v(A, B), v(C, D)), "6a")
    egal(d2(A, C) - d2(A, D), ps(plus(v(A, C), v(D, A)), plus(v(A, C), v(A, D))), "6a facteur 1")
    egal(d2(B, D) - d2(B, C), ps(plus(v(B, D), v(C, B)), plus(v(B, D), v(B, C))), "6a facteur 2")
    egal(plus(v(B, D), v(B, C), v(C, A), v(D, A)), k(2, v(B, A)), "6a somme 2 BA")
    egal(d2(A, B) + d2(C, D) - d2(A, D) - d2(B, C), -2 * ps(v(A, C), v(B, D)), "6b en échangeant B et C")

A, B, C, D, H = (-2, 0, 0), (3, 0, 0), (0, 3, 0), (0, 2, 2), (0, 2, 1)
for nom, calcul, attendu in (
    ("AB", v(A, B), (5, 0, 0)), ("CD", v(C, D), (0, -1, 2)), ("AC", v(A, C), (2, 3, 0)), ("BD", v(B, D), (-3, 2, 2)),
    ("BC", v(B, C), (-3, 3, 0)), ("AD", v(A, D), (2, 2, 2)), ("AH", v(A, H), (2, 2, 1)), ("BH", v(B, H), (-3, 2, 1)),
    ("CH", v(C, H), (0, -1, 1)), ("DH", v(D, H), (0, 0, -1)),
):  # fmt: skip
    egal(calcul, attendu, f"5a {nom}")
ok(det(v(A, B), v(A, C), v(A, D)) != 0, "5a tétraèdre")
egal((ps(v(A, B), v(C, D)), ps(v(A, C), v(B, D)), ps(v(A, D), v(B, C))), (0, 0, 0), "5a arêtes opposées")
for X, (p1, q1), (p2, q2) in ((A, (B, C), (C, D)), (B, (A, C), (C, D)), (C, (A, B), (A, D)), (D, (A, B), (A, C))):
    egal((ps(v(X, H), v(p1, q1)), ps(v(X, H), v(p2, q2))), (0, 0), "5a H sur la hauteur")
    ok(not colineaires(v(p1, q1), v(p2, q2)), "5a deux directions de la face")
egal((ps((0, 0, 1), v(A, B)), ps((0, 0, 1), v(A, C))), (0, 0), "auto 3 k normal à (ABC)")
for z in range(-5, 6):
    egal(ps(v(C, (0, 2, z)), v(A, D)), -2 + 2 * z, "auto 3 -2 + 2z")

E, F, G, K = (0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)
egal((v(E, G), v(F, K)), ((1, 1, 0), (0, 1, 1)), "auto 4 vecteurs")
egal(ps(v(E, F), v(G, K)), 0, "5b EF.GK")
egal(ps(v(E, G), v(F, K)), 1, "5b EG.FK")
egal(ps(v(E, K), v(F, G)), 1, "5b EK.FG")
ok(det(v(E, F), v(E, G), v(E, K)) != 0, "5b tétraèdre")
egal((ps(v(E, F), v(F, G)), ps(v(E, F), v(F, K))), (0, 0), "5b hauteur issue de E = (EF)")
egal((ps(v(K, G), v(E, F)), ps(v(K, G), v(E, G))), (0, 0), "5b hauteur issue de K = (KG)")
ok(det(v(E, F), v(K, G), v(E, K)) != 0, "5b (EF) et (KG) non coplanaires")
egal(d2(E, F) == d2(F, G) == d2(G, K) == 1 and ps(v(E, F), v(F, G)) == 0 == ps(v(F, G), v(G, K)), True, "5b arêtes d'un cube")
egal((d2(A, B), d2(C, D), d2(A, C), d2(B, D), d2(A, D), d2(B, C)), (25, 5, 13, 17, 12, 18), "6b carrés")
egal((25 + 5, 13 + 17, 12 + 18), (30, 30, 30), "6b sommes")

# ═══ C04 — L'octaèdre caché dans le cube ═══
A, A_, B, B_, C, C_ = (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)
octa = (A, A_, B, B_, C, C_)
cube = list(product((-1, 1), repeat=3))
for X in octa:
    axe = next(i for i in range(3) if X[i])
    face = [p for p in cube if p[axe] == X[axe]]
    egal(k(Q(1, 4), plus(*face)), X, "centre de face du cube")
egal((v(A, B), v(A, C), v(B, C)), ((-1, 1, 0), (-1, 0, 1), (0, -1, 1)), "1a vecteurs")
aretes = [(p, q) for p, q in combinations(octa, 2) if p != k(-1, q)]
egal(len(aretes), 12, "1a douze arêtes")
for p, q in aretes:
    egal(d2(p, q), 2, "1a longueur √2")
    egal(sorted(abs(x) for x in v(p, q)), [0, 1, 1], "1a coordonnées")
faces = list(product((A, A_), (B, B_), (C, C_)))
egal(len(faces), 8, "1b huit faces")
egal(Q(2 * 3, 4), Q(6, 4), "1b hauteur² : 2 × 3/4 = (√6/2)²")
aire2 = Q(1, 4) * 2 * Q(6, 4)
egal(aire2, Q(3, 4), "1b aire² d'une face = (√3/2)²")
egal(Q(12, 16), aire2, "1b √12/4 = √3/2")
egal(64 * aire2, 16 * 3, "1b aire totale² = (4√3)²")
for p, q in ((A, B), (B, A_), (A_, B_), (B_, A)):
    egal(d2(p, q), 2, "2 côtés du carré")
egal((plus(A, A_), plus(B, B_), d2(A, A_), d2(B, B_)), (O, O, 4, 4), "2 diagonales")
egal((ps(C, A), ps(C, B), n2(C)), (0, 0, 1), "2 hauteur")
volume = 2 * Q(1, 3) * 2 * 1
egal(volume, Q(4, 3), "2 volume")
egal(volume / 2**3, Q(1, 6), "2 fraction du cube")
S = (1, 1, 1)
egal((ps(S, v(A, B)), ps(S, v(A, C))), (0, 0), "3a OS normal")
Tc = (Q(1, 3),) * 3
egal(k(3, v(A, Tc)), (-2, 1, 1), "3a 3 AT")
egal(ps(v(A, Tc), S), 0, "3a T dans le plan")
egal(plus(v(Tc, A), v(Tc, B), v(Tc, C)), O, "auto 3a T centre du triangle")
egal((ps(Tc, v(A, B)), ps(Tc, v(A, C))), (0, 0), "auto 3a OT normal")
egal(n2(Tc), Q(3, 9), "3b OT² = (√3/3)²")
egal((v(A_, B_), v(A_, C_)), (k(-1, v(A, B)), k(-1, v(A, C))), "3b plans parallèles")
egal(ps(v(A_, k(-1, Tc)), S), 0, "3b T' dans (A'B'C')")
egal(d2(Tc, k(-1, Tc)), Q(4 * 3, 9), "3b TT'² = (2√3/3)²")
egal((8 * Q(1, 3)) ** 2 * aire2 * n2(Tc), volume**2, "3b contrôle du volume")
Im = k(Q(1, 2), plus(A, B))
egal(Im, (Q(1, 2), Q(1, 2), 0), "4 I")
egal((v(Im, C), v(Im, C_)), ((-Q(1, 2), -Q(1, 2), 1), (-Q(1, 2), -Q(1, 2), -1)), "4 IC, IC'")
egal((ps(v(Im, C), v(A, B)), ps(v(Im, C_), v(A, B))), (0, 0), "4 perpendiculaires")
egal(ps(v(Im, C), v(Im, C_)), -Q(1, 2), "4 produit scalaire")
egal((d2(Im, C), d2(Im, C_)), (Q(3, 2), Q(3, 2)), "4 carrés")
egal(-Q(1, 2) / Q(3, 2), -Q(1, 3), "4 cosinus")
egal(-Q(1, 2) * Q(2, 3), -Q(1, 3), "4 cosinus, produit écrit")
arrondi(degrees(acos(-1 / 3)), 2, "109.47", "4 angle")
U, V, W = (1, -1, -1), (-1, 1, -1), (-1, -1, 1)
for (p, q), attendu, m in (
    ((S, U), (0, -2, -2), A), ((S, V), (-2, 0, -2), B), ((S, W), (-2, -2, 0), C),
    ((U, V), (-2, 2, 0), C_), ((U, W), (-2, 0, 2), B_), ((V, W), (0, -2, 2), A_),
):  # fmt: skip
    egal(v(p, q), attendu, "5a vecteur")
    egal(d2(p, q), 4 * 2, "5a arête 2√2")
    egal(k(Q(1, 2), plus(p, q)), m, "5a milieu")
ok(all(p in cube for p in (S, U, V, W)), "5a sommets du cube")
vol = lambda p, q, r, t: abs(Q(det(v(p, q), v(p, r), v(p, t)), 6))  # noqa: E731
egal(vol(S, U, V, W), Q(8, 3), "5b volume de SUVW")
egal(Q(1, 3) * Q(2 * 2, 2) * 2, Q(4, 3), "5b volume d'un coin")
restants = [p for p in cube if p not in (S, U, V, W)]
egal(len(restants), 4, "5b quatre coins")
for p in restants:
    voisins = [q for q in cube if d2(p, q) == 4]
    ok(all(q in (S, U, V, W) for q in voisins), "5b coin")
    egal(vol(p, *voisins), Q(4, 3), "5b volume d'un coin du cube")
egal(8 - 4 * Q(4, 3), Q(8, 3), "5b 8 - 4 × 4/3")
egal(Q(1, 2) ** 3 * Q(8, 3), Q(1, 3), "5b réduction")
egal(vol(S, A, B, C), Q(1, 3), "5b volume de SABC")
egal(Q(8, 3) - 4 * Q(1, 3), volume, "5b on retrouve 4/3")
egal((v(A, V), v(A, W)), ((-2, 1, -1), (-2, -1, 1)), "5c AV, AW")
egal((ps(v(A, V), v(S, U)), ps(v(A, W), v(S, U))), (0, 0), "5c perpendiculaires")
egal((ps(v(A, V), v(A, W)), d2(A, V), d2(A, W)), (2, 6, 6), "5c calculs")
egal(Q(2, 6), Q(1, 3), "5c cosinus")
arrondi(degrees(acos(1 / 3)), 2, "70.53", "5c angle")
proche(degrees(acos(1 / 3) + acos(-1 / 3)), 180, "5c somme 180°")
centres = [k(Q(1, 3), plus(*f)) for f in faces]
egal(sorted(centres), sorted(product((-Q(1, 3), Q(1, 3)), repeat=3)), "6 centres des faces")
egal(min(d2(p, q) for p, q in combinations(centres, 2)), Q(2, 3) ** 2, "6a arête 2/3")
egal(Q(2, 3) ** 3, Q(8, 27), "6a volume")
egal(Q(8, 27) / 8, Q(1, 27), "6a fraction")
arete = Q(2)
for etape in range(1, 9):
    arete /= 3
    egal(arete**3, Q(8, 27**etape), "6b volume après n étapes")
egal((27**6, 27**7), (387420489, 10460353203), "auto 3c puissances")
ok(27**6 < 10**9 < 27**7, "auto 3c 7 étapes")

# ═══ Fichiers : huit par dossier, figures identiques à celles de figures.py, mêmes formules en français et en anglais ═══
spec = importlib.util.spec_from_file_location("figures", DIR / "verif/figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
for chemin, texte in figures.attendus():
    ok(texte in (DIR / chemin).read_text(), f"figure périmée dans {chemin}")
CLES = [f"C0{i}-{x}.md" for i in range(1, 5) for x in ("guided", "autonomous")]
for d in ("md", "sol", "en", "sol-en"):
    egal(sorted(p.name for p in (DIR / d).glob("*.md")), sorted(CLES), f"fichiers de {d}")


def nombres(texte):
    """Tous les nombres du texte, figures exclues, dans l'ordre croissant."""
    texte = re.sub(r"```.*?```", "", texte, flags=re.S).replace("\\,", "")
    return sorted(re.findall(r"\d+(?:\.\d+)?", texte))


for fr, en in (("md", "en"), ("sol", "sol-en")):
    for cle in CLES:
        a, b = nombres((DIR / fr / cle).read_text()), nombres((DIR / en / cle).read_text())
        egal(a, b, f"mêmes nombres dans {fr}/{cle} et {en}/{cle}")

# Figures : le trajet (P, Q, R sur leurs miroirs) et l'arc de C02 passent bien par les points calculés
egal(figures.TRAJET, {"A": (5, 4, 6), "P": (2, 1, 0), "Q": (1, 0, 2), "R": (0, 1, 4), "S": (1, 2, 6)}, "figure C01")
_, arc = figures.arc_grand_cercle()
for p, lon in ((arc[0], -45), (arc[-1], 45)):
    q, prof = figures.globe3(45, lon)
    proche(p[0], q[0], "figure C02 abscisse", 1e-4)
    proche(p[1], q[1], "figure C02 ordonnée", 1e-4)
    ok(prof > 0, "figure C02 point visible")
egal({m + "-" + q for m, q, cachee in figures.aretes_octaedre() if cachee}, {"A'-B", "A'-B'", "A'-C", "A'-C'"}, "figure C04 arêtes cachées")

print(f"OK : {n} assertions")
