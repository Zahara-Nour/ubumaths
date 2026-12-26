"""Vérification des résultats des corrigés — « Pour aller plus loin », équations dans l'espace (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les nombres avec √2
sont EXACTS (classe Q2 : a + b√2, a et b rationnels). Les identités polynomiales sont vérifiées
exactement sur des valeurs tirées au sort (graine fixe).
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import importlib.util
import random
import re
import sys
from fractions import Fraction as F
from itertools import product
from math import acos, cos, degrees, dist, isclose, pi, radians, sin, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
nb = 0
random.seed(2026)


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def vec(a, b):
    return tuple(y - x for x, y in zip(a, b))


def plus(*vs):
    return tuple(sum(c) for c in zip(*vs))


def fois(k, v):
    return tuple(k * x for x in v)


def vect(u, v):
    """La formule de l'énoncé."""
    (a, b, c), (a1, b1, c1) = u, v
    return (b * c1 - c * b1, c * a1 - a * c1, a * b1 - b * a1)


def tirage(k=3, n=9):
    return tuple(F(random.randint(-n, n), random.randint(1, 4)) for _ in range(k))


class Q2:
    """a + b√2, exact."""

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    @staticmethod
    def de(x):
        return x if isinstance(x, Q2) else Q2(x)

    def __add__(self, o):
        o = Q2.de(o)
        return Q2(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __sub__(self, o):
        return self + -Q2.de(o)

    def __rsub__(self, o):
        return Q2.de(o) - self

    def __mul__(self, o):
        o = Q2.de(o)
        return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = Q2.de(o)
        d = o.a**2 - 2 * o.b**2
        return self * Q2(o.a / d, -o.b / d)

    def __rtruediv__(self, o):
        return Q2.de(o) / self

    def __eq__(self, o):
        o = Q2.de(o)
        return self.a == o.a and self.b == o.b

    def __float__(self):
        return float(self.a) + float(self.b) * sqrt(2)


R = Q2(0, 1)  # √2

# ════════════════ P01 : le produit vectoriel ════════════════
U, V = (1, 2, 2), (2, 1, -2)
ok(2 * -2 - 2 * 1 == -6 and 2 * 2 - 1 * -2 == 6 and 1 * 1 - 2 * 2 == -3, "P01 exemple : les trois produits en croix")
ok(vect(U, V) == (-6, 6, -3), "P01 exemple")
for _ in range(60):
    u, v, w, k = tirage(), tirage(), tirage(), tirage(1)[0]
    n = vect(u, v)
    (a, b, c), (a1, b1, c1) = u, v
    ok(dot(n, u) == 0 == dot(n, v), "P01 1a orthogonal")
    ok(vect(v, u) == fois(-1, n), "P01 1b v∧u = −u∧v")
    ok(
        dot(n, n)
        == b**2 * c1**2 + c**2 * b1**2 + c**2 * a1**2 + a**2 * c1**2 + a**2 * b1**2 + b**2 * a1**2
        - 2 * (b * b1 * c * c1 + a * a1 * c * c1 + a * a1 * b * b1),
        "P01 2a carré de la norme",
    )
    ok(
        dot(u, v) ** 2
        == a**2 * a1**2 + b**2 * b1**2 + c**2 * c1**2 + 2 * (a * a1 * b * b1 + a * a1 * c * c1 + b * b1 * c * c1),
        "P01 2a carré du produit scalaire",
    )
    ok(dot(n, n) + dot(u, v) ** 2 == dot(u, u) * dot(v, v), "P01 2a égalité")
    ok(vect(u, fois(k, u)) == (0, 0, 0), "P01 2c colinéaires : nul")
    if any(n):
        t = dot(w, n) / dot(n, n)
        L = plus(w, fois(-t, n))  # projeté de K sur le plan (SIJ), avec S = O
        ok(dot(L, n) == 0 and dot(vec(L, w), vec(L, w)) * dot(n, n) == dot(n, w) ** 2, "P01 4a KL")
        ok(dot(n, plus(fois(k, u), v)) == 0, "P01 4c coplanaires : nul")
for t in range(0, 181, 15):
    u, v = (2, 0, 0), (3 * cos(radians(t)), 3 * sin(radians(t)), 0)
    ok(isclose(sqrt(dot(vect(u, v), vect(u, v))), 6 * sin(radians(t)), abs_tol=1e-12), "P01 2b ‖u‖‖v‖ sin θ")

O, A, B, C, D, E = (0, 0, 0), (1, 0, 0), (0, 2, 0), (0, 0, 3), (1, 2, 3), (2, -2, 0)
AB, AC, AD, AE = (vec(A, X) for X in (B, C, D, E))
N3 = vect(AB, AC)
ok((AB, AC) == ((-1, 2, 0), (-1, 0, 3)), "P01 3a vecteurs")
ok(N3 == (6, 3, 2) and dot(N3, N3) == 49, "P01 3a produit et norme 7")
ok(all(dot(N3, X) - 6 == 0 for X in (A, B, C)), "P01 3a équation du plan")
t = F(6, 49)
H = fois(t, N3)
ok(H == (F(36, 49), F(18, 49), F(12, 49)) and dot(N3, H) == 6, "P01 3b H")
ok(dot(H, H) == F(6, 7) ** 2 and t * 7 == F(6, 7), "P01 3b OH = 6/7")
ok(F(1, 3) * F(7, 2) * F(6, 7) == 1 == F(1, 3) * F(1 * 2, 2) * 3, "P01 3c volume 1 de deux façons")
ok(abs(dot(vect(A, B), C)) == 6, "P01 3c : un sixième de 6")
ok(AD == (0, 2, 3) and dot(N3, AD) == 12 and F(12, 6) == 2, "P01 4d volume de ABCD")
ok(AE == (1, -2, 0) and dot(N3, AE) == 0 and dot(N3, E) - 6 == 0, "P01 4d E dans (ABC)")
G, N5 = (1, 3, 1), vect(U, V)
ok(dot(G, N5) == -6 + 18 - 3 == 9, "P01 5a OG·n")
ok(dot(N5, N5) == 81, "P01 5b norme 9")
for _ in range(20):
    t, s = tirage(2)
    MN = vec(fois(t, U), plus(G, fois(s, V)))
    ok(MN == (1 + 2 * s - t, 3 + s - 2 * t, 1 - 2 * s - 2 * t), "P01 5c coordonnées de MN")
    ok(dot(MN, N5) == 9 and dot(MN, MN) >= 1, "P01 5b MN·n = 9, MN ≥ 1")
M, N = fois(1, U), plus(G, fois(F(-1, 3), V))
ok(M == (1, 2, 2) and N == (F(1, 3), F(8, 3), F(5, 3)), "P01 5c M et N")
ok(vec(M, N) == fois(F(1, 9), N5) == (F(-2, 3), F(2, 3), F(-1, 3)), "P01 5c MN = n/9")
ok(dot(vec(M, N), vec(M, N)) == 1 and dot(vec(M, N), U) == 0 == dot(vec(M, N), V), "P01 5c distance 1, perpendiculaire")

# ════════════════ P02 : le plan tangent ════════════════
W = (1, 2, 2)


def S(p):
    x, y, z = p
    return x * x + y * y + z * z - 2 * x - 4 * y - 4 * z


for _ in range(30):
    p = tirage()
    ok(S(p) == dot(vec(W, p), vec(W, p)) - 9, "P02 1a équation de S")
    n, q, w = tirage(), tirage(), tirage()
    if any(n):
        h = plus(w, fois(dot(vec(w, q), n) / dot(n, n), n))
        m = plus(q, vect(n, tirage()))  # un point du plan passant par q, normal à n
        ok(dot(vec(h, m), n) == 0, "P02 2a M et H dans P")
        ok(dot(vec(w, m), vec(w, m)) == dot(vec(w, h), vec(w, h)) + dot(vec(h, m), vec(h, m)), "P02 2a Pythagore")
    b = tirage()
    ok(dot(vec(b, p), b) == dot(b, p) - dot(b, b), "P02 3b équation x0x + y0y + z0z = R²")
A2 = (3, 3, 4)
ok(S(O) == 0 == S(A2) and 9 + 9 + 16 - 6 - 12 - 16 == 0, "P02 1b O et A sur S")
ok(vec(W, A2) == (2, 1, 2) and dot((2, 1, 2), A2) - 17 == 0, "P02 3a plan tangent en A")
n = (1, 2, -2)
ok(dot(n, n) == 9 and plus(W, n) == (2, 4, 0) and plus(W, fois(-1, n)) == (0, 0, 4), "P02 4a points de contact")
ok(S((2, 4, 0)) == 0 == S((0, 0, 4)), "P02 4a ils sont sur S")
ok(dot(n, (2, 4, 0)) - 10 == 0 == dot(n, (0, 0, 4)) + 8, "P02 4b les deux plans")
ok({d for d in range(-50, 51) if (dot(n, W) + d) ** 2 == 9 * 9} == {8, -10}, "P02 4b contrôle par la distance")
T = (1, 2, 7)
ok(vec(W, T) == (0, 0, 5) and 25 - 9 == 4**2, "P02 5a ΩT = 5, TB = 4")
ok(2 + F(9, 5) == F(19, 5) and 5 * F(9, 5) == 9, "P02 5b cote 19/5")
ok(9 - F(9, 5) ** 2 == F(144, 25) == F(12, 5) ** 2, "P02 5c rayon 12/5")
for c, s in ((F(3, 5), F(4, 5)), (1, 0), (F(-5, 13), F(12, 13))):
    b = (1 + F(12, 5) * c, 2 + F(12, 5) * s, F(19, 5))
    ok(S(b) == 0 and dot(vec(W, b), vec(b, T)) == 0 and dot(vec(b, T), vec(b, T)) == 16, "P02 5c tangentes")
ok(6771**2 - 6371**2 == 5256800 and round(sqrt(5256800)) == 2293, "P02 6a horizon 2293 km")
ang = degrees(acos(6371 / 6771))
ok(f"{ang:.1f}" == "19.8", "P02 6b angle 19.8°")
ok(round(2 * pi * 6371 * ang / 360) == 2201, "P02 6b arc 2201 km")

# ════════════════ P03 : le GPS ════════════════
S1, S2, S3, S4 = (1, 2, 20), (17, 2, 12), (1, 17, 20), (-14, 2, 20)
ok(F(300000, 15) == 20000 and F(300000, 12) == 25000, "P03 1 durées et distances")


def d2(p, q):
    return dot(vec(p, q), vec(p, q))


for _ in range(30):
    p, b = tirage(), tirage(1)[0]
    x, y, z = p
    ok((x - 1) ** 2 - (x - 17) ** 2 == 32 * x - 288, "P03 2a en x")
    ok((z - 20) ** 2 - (z - 12) ** 2 == -16 * z + 256, "P03 2a en z")
    ok(d2(p, S1) - d2(p, S2) == 16 * (2 * x - z - 2), "P03 2a premier plan")
    ok(d2(p, S3) - d2(p, S1) == -30 * y + 285, "P03 2a en y")
    ok(d2(p, S4) - d2(p, S1) == 30 * x + 195, "P03 5a en x")
    ok((28 - b) ** 2 - (23 - b) ** 2 == 784 - 56 * b - 529 + 46 * b == 255 - 10 * b, "P03 5a seconds membres")
    q = (1 + x, 2, 2 * x)
    ok(2 * q[0] - q[2] - 2 == 0 and d2(q, S1) - 400 == 5 * x**2 - 80 * x, "P03 2b et 3a droite, équation en t")
    s = b
    q = (2 - s, 1 + s, 2 - 2 * s)
    ok(d2(q, S1) == 2 * (s - 1) ** 2 + 4 * (s + 9) ** 2 == 6 * s**2 + 68 * s + 326, "P03 6a premier membre")
    ok((23 - 3 * s) ** 2 == 9 * s**2 - 138 * s + 529, "P03 6a second membre")
    ok((23 - 3 * s) ** 2 - d2(q, S1) == 3 * s**2 - 206 * s + 203, "P03 6a équation")
    ok(2 * q[0] - q[2] - 2 == 0 and 3 * q[1] == 3 + 3 * s and 3 * q[0] == 6 - 3 * s, "P03 5b droite")
    m = (x, y, 2 * x - 2)  # un point du plan 2x − z − 2 = 0
    ok(d2(m, S1) == 80 + d2(m, (9, 2, 16)) == d2(m, S2), "P03 3b S1M² = 80 + HM²")
ok(-30 * 2 + 285 == 225 == 625 - 400, "P03 2a y = 2")
for p in ((1, 2, 0), (17, 2, 32)):
    ok([d2(p, Z) for Z in (S1, S2, S3)] == [400, 400, 625], "P03 3a points communs")
ok(fois(F(1, 2), plus(S1, S2)) == (9, 2, 16) and 2 * 9 - 16 - 2 == 0, "P03 3b H milieu, dans le plan")
ok(vec(S1, (9, 2, 16)) == (8, 0, -4) == fois(4, (2, 0, -1)), "P03 3b S1H normal au plan")
ok(400 - 80 == 320 == 64 * 5, "P03 3b rayon 8√5")
ok(300000 * F(1, 10**6) == F(3, 10), "P03 4a 0.3 km")
ok(all(3 * s**2 - 206 * s + 203 == 0 for s in (1, F(203, 3))), "P03 6a solutions")
ok(3 * F(203, 3) == 203 > 28, "P03 6b solution impossible")
ok([d2((1, 2, 0), Z) for Z in (S1, S2, S3, S4)] == [(r - 3) ** 2 for r in (23, 23, 28, 28)], "P03 6b les quatre équations")
ok(F(3000, 300000) == F(1, 100), "P03 6b 0.01 s")
ok(90**2 + 4 * 5 * 43 == 8960, "P03 autonome : discriminant")
for e in (1, -1):
    x = (90 + e * sqrt(8960)) / 10
    p = (x, 1, 2 * x - 2)
    ok(all(isclose(d2(p, Z), r * r) for Z, r in ((S1, 23), (S2, 23), (S3, 28))), "P03 autonome : b = 0 convient sans S4")

# ════════════════ P04 : les coniques ════════════════


def cone(p):
    return p[0] * p[0] + p[1] * p[1] - p[2] * p[2]


for _ in range(30):
    x, y, X, Y, m, t = tirage(6)
    ok(cone(fois(t, (3 * x, 4 * x, 5 * x))) == 0, "P04 1b génératrice")
    ok(cone((1, y, x)) == 1 + y * y - x * x, "P04 2a X² − Y² = 1")
    ok(cone((x, y, x + 1)) == y * y - (2 * x + 1), "P04 3b y² = 2x + 1")
    xp = F(-1, 2) + X / R
    ok(cone((xp, Y, xp + 1)) == Y * Y - R * X, "P04 3c Y² = √2 X")
    ok(16 * cone((x, y, (3 * x + 7) / 4)) == 7 * (x - 3) ** 2 + 16 * y * y - 112, "P04 4a")
    ok(7 * x * x - 42 * x - 49 == 7 * (x - 3) ** 2 - 63 - 49, "P04 4a étapes")
    p = plus((3, 0, 4), fois(X, (F(4, 5), 0, F(3, 5))), (0, Y, 0))
    ok(3 * p[0] - 4 * p[2] + 7 == 0, "P04 4b repère dans Π")
    ok(16 * cone(p) == 112 * (X**2 / 25 + Y**2 / 7 - 1), "P04 4b ellipse")
    ok(cone((x, y, m * x + 1)) == (1 - m * m) * x * x - 2 * m * x + y * y - 1, "P04 5a")
    if m * m != 1:
        xj = m / (1 - m * m)
        ok(1 + (1 - m * m) * xj**2 == 1 / (1 - m * m), "P04 5b second membre")
        # X² = (1 + m²)(x − x_J)²
        g = (1 - m * m) ** 2 / (1 + m * m) * (1 + m * m) * (x - xj) ** 2 + (1 - m * m) * y * y - 1
        ok(g == (1 - m * m) * cone((x, y, m * x + 1)), "P04 5b équation")
ok(cone((1, 0, 1)) == 0 and dot((1, 0, -1), (1, 0, 1)) == 0, "P04 3a génératrice parallèle à P")
ok(F(-1, 2) + 1 == F(1, 2) and dot((1, 0, 1), (1, 0, 1)) == 2, "P04 3c J dans P, ‖w‖ = √2")
ok(9 - 16 + 7 == 0 and F(4, 5) ** 2 + F(3, 5) ** 2 == 1 and dot((3, 0, -4), (4, 0, 3)) == 0, "P04 4b J et e")
ok(F(112, 7) == 16 and F(112, 16) == 7, "P04 4c projection : 16 et 7")
ok(all(isclose(sqrt(1 + y * y) - y, 1 / (sqrt(1 + y * y) + y)) for y in (0, 0.5, 3, 40)), "P04 2b forme conjuguée")
ok(sqrt(1 + 1e8) - 1e4 < 1e-4, "P04 2b limite 0")

s1, s2 = 7 * R / (4 * R + 5), 7 * R / (4 * R - 5)
ok(5 * s1 == R * (7 - 4 * s1) and 5 * s2 == R * (4 * s2 - 7), "P04 6b les deux équations")
ok(float(s1) < 1.75 < float(s2) and f"{float(s1):.2f} {float(s2):.2f}" == "0.93 15.07", "P04 6b valeurs approchées")
ok((s2 - s1) / R == 10 and 7 / (4 * R - 5) - 7 / (4 * R + 5) == 10, "P04 6d T1T2 = 10")
ok((4 * R) * (4 * R) - 25 == 7, "P04 6d dénominateur 7")
ok(f"{float(s1) / 2:.2f} {float(s2) / 2:.2f}" == "0.46 7.54", "P04 6d cotes de T1 et T2")
ok(4 - F(3 * 5, 5) == 1 and 4 + F(3 * 5, 5) == 7, "P04 6d cote de M entre 1 et 7")
FOY, RAY = [], []
for s in (s1, s2):
    t = (4 * s - 7) / 25
    f = (3 * t, Q2(0), s - 4 * t)
    ok(3 * f[0] - 4 * f[2] + 7 == 0 and 25 * t * t == s * s / 2, "P04 6b F dans Π, distance = s/√2")
    # Sur l'axe de l'ellipse : f = J + X e avec X² = 25 − 7 = 18
    X = (f[0] - 3) * F(5, 4)
    ok(X * X == 18, "P04 foyers : X = ±3√2, c² = a² − b²")
    FOY.append(tuple(map(float, f)))
    RAY.append(float(s) / sqrt(2))
for k in range(48):
    X, Y = 5 * cos(k * pi / 24), sqrt(7) * sin(k * pi / 24)
    M = (3 + 4 * X / 5, Y, 4 + 3 * X / 5)
    om = dist(M, O)
    ok(isclose(cone(M), 0, abs_tol=1e-9) and 1 - 1e-9 <= M[2] <= 7 + 1e-9, "P04 6d M sur le cône, cote")
    d = fois(1 / om, M)
    ts = [fois(s * d[2], d) for s in map(float, (s1, s2))]
    for T_, f, s, r in zip(ts, FOY, map(float, (s1, s2)), RAY):
        ok(isclose(T_[2], s / 2) and isclose(dist(T_, (0, 0, s)), r) and isclose(dist(T_, O), r), "P04 6a T")
        ok(isclose(dist(M, f), dist(M, T_)), "P04 6c MF = MT")
        ok(isclose(dist(M, (0, 0, s)) ** 2, r * r + dist(M, f) ** 2), "P04 6c Pythagore")
    ok(isclose(dist(M, FOY[0]) + dist(M, FOY[1]), 10), "P04 6d somme 10")

# ════════════════ Fichiers ════════════════
sys.dont_write_bytecode = True  # pas de __pycache__ à commiter
spec = importlib.util.spec_from_file_location("figures", ICI / "verif" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
for nom, blocs in fig.attendus().items():
    trouves = [
        "\n".join(ligne[len(m[1]):] for ligne in m[0].split("\n")) for m in fig.MOTIF.finditer(lire(f"{nom}.md"))
    ]
    ok(trouves == blocs, f"figure de {nom}")
for b in fig.contacts():
    ok(isclose(dist(b, (0, 0)), fig.R2) and isclose(dot(b, vec(b, (fig.D2, 0))), 0, abs_tol=1e-12), "figure P02 tangentes")
ok(all(isclose(dist(p, c), r) for p in fig.communs() for c, r in zip(fig.C3, fig.R3)), "figure P03 points communs")
ok(all(isclose(a, float(b)) for a, b in zip(fig.S4, (s1, s2))), "figure P04 centres")
for s, f in zip(fig.S4, FOY):
    x, z = fig.foyer(s)
    ok(isclose(x, f[0]) and isclose(z, f[2]) and isclose(dist((x, z), (0, s)), s / sqrt(2)), "figure P04 foyers")

CLES, VERSIONS = ("P01", "P02", "P03", "P04"), ("guided", "autonomous")
INTERDITS = re.compile(r"\\(?:quad|boxed|phantom|varphi|varepsilon|widehat|imath|jmath)|\d,\d")
# Pièges du PDF : fraction collée à \\ dans une matrice ; valeur absolue ouvrant sur un signe moins
PIEGES = re.compile(r"\\\\\\d?frac|(?<![-|])\|-\d+\|")
CONCLUSIONS = {
    "P01": ["6x+3y+2z-6=0", "\\dfrac{7}{2}", "\\dfrac{6}{7}", "N\\left(\\dfrac{1}{3}\\,;\\dfrac{8}{3}\\,;\\dfrac{5}{3}\\right)"],
    "P02": ["2x+y+2z-17=0", "x+2y-2z-10=0", "x+2y-2z+8=0", "2293", "2201", "19.8^\\circ"],
    "P03": ["(17\\,;2\\,;32)", "M(1\\,;2\\,;0)", "\\dfrac{203}{3}", "=0.01$ s"],
    "P04": ["\\sqrt{2}\\,X", "X^2-Y^2=1", "\\approx15.07", "MF_1+MF_2", "\\dfrac{70}{7}=10"],
}


def sans_blocs(t):
    return re.sub(r"```.*?```", "", t, flags=re.S)


for d, cle, v in product(("md", "en", "sol", "sol-en"), CLES, VERSIONS):
    t = sans_blocs(lire(f"{d}/{cle}-{v}.md"))
    ok(not INTERDITS.search(t), f"notation interdite {d}/{cle}-{v}")
    ok(not PIEGES.search(t), f"piège du PDF {d}/{cle}-{v}")
    if d.startswith("sol"):
        ok(all(c in t for c in CONCLUSIONS[cle]), f"conclusions {d}/{cle}-{v}")

# FR et EN : mêmes formules (∧ en français, × en anglais pour le produit vectoriel)
for (a, b), cle, v in product((("md", "en"), ("sol", "sol-en")), CLES, VERSIONS):
    f1, f2 = (
        sorted(
            x.replace("\\wedge", "\\times")
            for x in re.findall(r"\$\$[^$]+\$\$|\$[^$]+\$", sans_blocs(lire(f"{d}/{cle}-{v}.md")))
            if x not in ("$x$", "$y$", "$z$")
        )
        for d in (a, b)
    )
    ecart = [x for x in f1 if f1.count(x) != f2.count(x)] + [x for x in f2 if f1.count(x) != f2.count(x)]
    ok(f1 == f2, f"formules FR/EN {a}/{cle}-{v} : {ecart[:6]}")

print(f"OK : {nb} assertions")
