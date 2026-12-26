"""Vérification des résultats des corrigés — « Pour aller plus loin », produit scalaire dans l'espace (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les calculs avec le
nombre d'or sont EXACTS (classe Z5 : a + b√5, a et b rationnels). Les formules avec des lettres (p, q, s, c)
sont vérifiées exactement sur assez de valeurs ; les identités vectorielles, sur des points tirés au sort.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import importlib.util
import random
import re
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import acos, degrees, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def dot(u, v):
    return sum((a * b for a, b in zip(u, v)), start=0 * u[0])


def vec(a, b):
    return tuple(y - x for x, y in zip(a, b))


def plus(*vs):
    return tuple(sum(c[1:], start=c[0]) for c in zip(*vs))


def fois(k, v):
    return tuple(k * x for x in v)


def d2(a, b):
    return dot(vec(a, b), vec(a, b))


def mil(a, b):
    return fois(F(1, 2), plus(a, b))


def colineaires(u, v):
    return all(u[i] * v[j] == u[j] * v[i] for i, j in combinations(range(3), 2))


def centre(a, b, c, d):
    """Centre de la sphère circonscrite : AM·AB = AB²/2, etc. (Cramer, rationnels exacts)."""
    m = [vec(a, x) for x in (b, c, d)]
    s = [dot(u, u) / F(2) for u in m]

    def det(r):
        return (
            r[0][0] * (r[1][1] * r[2][2] - r[1][2] * r[2][1])
            - r[0][1] * (r[1][0] * r[2][2] - r[1][2] * r[2][0])
            + r[0][2] * (r[1][0] * r[2][1] - r[1][1] * r[2][0])
        )

    dd = det(m)
    if dd == 0:
        return None
    x = [det([[s[i] if j == k else m[i][j] for j in range(3)] for i in range(3)]) / dd for k in range(3)]
    return plus(a, tuple(x))


# ════════════════════════ P01 ════════════════════════
random.seed(1)


def hasard():
    return tuple(F(random.randint(-9, 9)) for _ in range(3))


# 1) a) et b) : identités, puis équivalences (points du plan médiateur, points hors du plan)
for _ in range(40):
    a, b, m = hasard(), hasard(), hasard()
    i, ab = mil(a, b), vec(a, b)
    ok(d2(m, b) - d2(m, a) == -2 * dot(vec(i, m), ab), "1a MB² − MA² = −2 IM·AB")
    ok(plus(vec(m, a), vec(m, b)) == fois(2, vec(m, i)), "1a MA + MB = 2 MI")
    ok(dot(vec(i, m), ab) == dot(vec(a, m), ab) - F(1, 2) * d2(a, b), "1b IM·AB = AM·AB − AB²/2")
    ok((d2(m, a) == d2(m, b)) == (dot(vec(a, m), ab) == d2(a, b) / 2), "1b équivalence")

# 2) existence, unicité, et 5) point de Monge, sur des tétraèdres au hasard
faits = 0
while faits < 30:
    pts = [hasard() for _ in range(4)]
    w = centre(*pts)
    if w is None:
        continue
    faits += 1
    ok(len({d2(w, x) for x in pts}) == 1, "2d ΩA = ΩB = ΩC = ΩD")
    a, b, c, d = pts
    n_ = fois(F(1, 2), plus(*(vec(w, x) for x in pts)))
    N = plus(w, n_)
    ok(vec(mil(a, b), N) == fois(F(1, 2), plus(vec(w, c), vec(w, d))), "5a IN = ½(ΩC + ΩD)")
    for x, y in combinations(range(4), 2):
        u, v = (k for k in range(4) if k not in (x, y))
        ok(dot(vec(mil(pts[x], pts[y]), N), vec(pts[u], pts[v])) == 0, "5c N dans les six plans")

# 3) l'exemple
A, B, C, D = [tuple(map(F, t)) for t in ((0, 0, 0), (4, 0, 0), (6, 6, 0), (0, 2, 6))]
k = (F(0), F(0), F(1))
ok(not colineaires(vec(A, B), vec(A, C)), "3a AB et AC non colinéaires")
ok(dot(k, vec(A, B)) == 0 and dot(k, vec(A, C)) == 0, "3a k normal à (ABC)")
ok(vec(A, D) == (0, 2, 6) and dot(vec(A, D), k) == 6, "3a AD·k = 6")
ok((d2(A, B), d2(A, C), d2(A, D)) == (16, 72, 40), "3b carrés des longueurs")
W = (F(2), F(4), F(2))
x, y, z = W
ok(4 * x == 8 and 6 * x + 6 * y == 36 and 2 * y + 6 * z == 20, "3b système")
ok(centre(A, B, C, D) == W, "3b Ω(2 ; 4 ; 2)")
ok({d2(W, p) for p in (A, B, C, D)} == {24}, "3c ΩA² = ... = 24")
ok(vec(W, D) == (-2, -2, 4), "3c vecteur ΩD")
ok(24 == 2**2 * 6 and f"{sqrt(24):.2f}" == "4.90", "3c 2√6 ≈ 4.90")

# 4) a) le pavé ; b) c) le tétraèdre régulier
for p, q, s in ((1, 1, 1), (2, 3, 5), (F(1, 2), 7, 4), (6, 2, 9)):
    p, q, s = F(p), F(q), F(s)
    o = F(0)
    w = centre((o, o, o), (p, o, o), (o, q, o), (o, o, s))
    ok(w == (p / 2, q / 2, s / 2), "4a centre")
    ok(p * w[0] == p**2 / 2 and q * w[1] == q**2 / 2 and s * w[2] == s**2 / 2, "4a équations")
    ok({d2(w, m) for m in product((o, p), (o, q), (o, s))} == {(p * p + q * q + s * s) / 4}, "4a huit sommets")
for c in (F(1), F(3), F(5, 2)):
    o = F(0)
    T = [(o, o, o), (c, c, o), (c, o, c), (o, c, c)]
    ok({d2(u, v) for u, v in combinations(T, 2)} == {2 * c * c}, "4b six arêtes c√2")
    ok([vec(u, v) for u, v in combinations(T, 2)] == [(c, c, 0), (c, 0, c), (0, c, c), (0, -c, c), (-c, 0, c), (-c, c, 0)], "4b vecteurs")
    n = (F(1), F(-1), F(-1))
    ok(dot(n, vec(T[0], T[1])) == 0 and dot(n, vec(T[0], T[2])) == 0, "4b n normal")
    ok(not colineaires(vec(T[0], T[1]), vec(T[0], T[2])), "4b non colinéaires")
    ok(dot(n, vec(T[0], T[3])) == -2 * c, "4b n·AD = −2c")
    w = centre(*T)
    ok(w == (c / 2,) * 3 and d2(w, T[0]) == 3 * c * c / 4, "4c centre et rayon c√3/2")
    ok(d2(w, T[0]) == 2 * c * c * F(6, 16), "4c r² = 6a²/16 avec a² = 2c²")

# 5) d) le point de Monge de l'exemple
W4 = [vec(W, p) for p in (A, B, C, D)]
ok(W4 == [(-2, -4, -2), (2, -4, -2), (4, 2, -2), (-2, -2, 4)], "5d vecteurs")
ok(plus(*W4) == (2, -8, -2), "5d somme")
N = plus(W, fois(F(1, 2), plus(*W4)))
ok(vec(W, N) == (1, -4, -1) and N == (3, 0, 1), "5d N(3 ; 0 ; 1)")
I = mil(A, B)
ok(I == (2, 0, 0) and vec(I, N) == (1, 0, 1) and vec(C, D) == (-6, -4, 6), "5d I, IN, CD")
ok(1 * (-6) + 0 * (-4) + 1 * 6 == 0 == dot(vec(I, N), vec(C, D)), "5d IN·CD = 0")


# ════════════════════════ P02 ════════════════════════
class Z5:
    """Nombre a + b√5, avec a et b rationnels : calcul exact."""

    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    @staticmethod
    def de(x):
        return x if isinstance(x, Z5) else Z5(x)

    def __add__(self, o):
        o = Z5.de(o)
        return Z5(self.a + o.a, self.b + o.b)

    def __neg__(self):
        return Z5(-self.a, -self.b)

    def __sub__(self, o):
        return self + (-Z5.de(o))

    def __rsub__(self, o):
        return Z5.de(o) - self

    def __mul__(self, o):
        o = Z5.de(o)
        return Z5(self.a * o.a + 5 * self.b * o.b, self.a * o.b + self.b * o.a)

    __radd__, __rmul__ = __add__, __mul__

    def __eq__(self, o):
        o = Z5.de(o)
        return (self.a, self.b) == (o.a, o.b)

    def __hash__(self):
        return hash((self.a, self.b))

    def __float__(self):
        return float(self.a) + float(self.b) * sqrt(5)


# 1) angles
angle = lambda p: F(180 * (p - 2), p)  # noqa: E731
ok([angle(p) for p in (3, 4, 5, 6)] == [60, 90, 108, 120], "1b angles")

# 2) équivalence et couples
for p, q in product(range(3, 60), repeat=2):
    assert (q * angle(p) < 360) == (F(q * (p - 2), p) < 2) == ((p - 2) * (q - 2) < 4), "2 équivalences"
    assert 4 - (p - 2) * (q - 2) == 2 * p + 2 * q - p * q, "3c dénominateur"
nb += 2
couples = [(p, q) for p, q in product(range(3, 60), repeat=2) if q * angle(p) < 360]
ok(couples == [(3, 3), (3, 4), (3, 5), (4, 3), (5, 3)], "2c cinq couples")

# 3) S, E, F
TABLEAU = {(3, 3): (4, 6, 4), (3, 4): (6, 12, 8), (3, 5): (12, 30, 20), (4, 3): (8, 12, 6), (5, 3): (20, 30, 12)}
for (p, q), (S, E, Fa) in TABLEAU.items():
    ok(E == F(2 * p * q, 4 - (p - 2) * (q - 2)), f"3d E {p, q}")
    ok(p * Fa == 2 * E == q * S, f"3b {p, q}")
    ok(S - E + Fa == 2, f"3a Euler {p, q}")
    ok(TABLEAU[(q, p)] == (Fa, E, S), f"3e échange {p, q}")
NOMS = {
    "": {(3, 3): "tétraèdre", (3, 4): "octaèdre", (3, 5): "icosaèdre", (4, 3): "cube", (5, 3): "dodécaèdre"},
    "-en": {(3, 3): "tetrahedron", (3, 4): "octahedron", (3, 5): "icosahedron", (4, 3): "cube", (5, 3): "dodecahedron"},
}
for lg, noms in NOMS.items():
    for v in ("guided", "autonomous"):
        t = lire(f"sol{lg}/P02-{v}.md")
        for (p, q), (S, E, Fa) in TABLEAU.items():
            ok(f"| $({p}\\,;{q})$ | ${S}$ | ${E}$ | ${Fa}$ | {noms[(p, q)]} |" in t, f"3d ligne du tableau {lg}{v}")

# 4) l'icosaèdre, exactement
phi = Z5(F(1, 2), F(1, 2))
zero, un = Z5(0), Z5(1)
ok(phi * phi == phi + 1 == Z5(F(3, 2), F(1, 2)), "4a φ² = φ + 1")
R = (1, -1)
P12 = (
    [(zero, s * un, t * phi) for s in R for t in R]
    + [(s * un, t * phi, zero) for s in R for t in R]
    + [(s * phi, zero, t * un) for s in R for t in R]
)
ok(len(set(P12)) == 12 and {dot(u, u) for u in P12} == {phi + 2}, "4a douze points, OM² = φ + 2")
A, B, C = (zero, un, phi), (zero, -un, phi), (phi, zero, un)
D, G, H = (un, phi, zero), (-un, phi, zero), (-phi, zero, un)
tour = [B, C, D, G, H]
ok(vec(A, B) == (0, -2, 0) and vec(D, G) == (-2, 0, 0), "4b AB, DG")
ok(vec(A, C) == (phi, -1, 1 - phi) and vec(A, D) == (1, phi - 1, -phi), "4b AC, AD")
ok(vec(B, C) == (phi, 1, 1 - phi) and vec(C, D) == (1 - phi, phi, -1), "4b BC, CD")
ok(phi * phi + 1 + (phi - 1) * (phi - 1) == 2 * phi * phi - 2 * phi + 2 == 4, "4b somme = 4")
for m in tour:
    ok(d2(A, m) == 4, "4b AM = 2")
    ok(dot(m, A) == phi, "4c OM·OA = φ")
    ok(dot(vec(B, m), A) == 0, "4c BM·OA = 0")
for u, v in zip(tour, tour[1:] + tour[:1]):
    ok(d2(u, v) == 4, "4b côtés du pentagone")
ok((-C[0], C[1], C[2]) == H and (-D[0], D[1], D[2]) == G and A[0] == B[0] == 0, "4b abscisses opposées")
ok({m for m in P12 if d2(A, m) == 4} == set(tour), "4d A n'a que cinq voisins")
# Faits ADMIS dans l'énoncé, contrôlés ici : 12 sommets, 30 arêtes, 20 faces, convexité
ar = {frozenset(e) for e in combinations(range(12), 2) if d2(P12[e[0]], P12[e[1]]) == 4}
fa = [t for t in combinations(range(12), 3) if all(frozenset(e) in ar for e in combinations(t, 2))]
ok((len(ar), len(fa)) == (30, 20), "4 : 30 arêtes et 20 faces")
ok(all(sum(i in t for t in fa) == 5 for i in range(12)), "4 : cinq faces autour de chaque sommet")
for t in fa:
    nor = plus(*(P12[i] for i in t))  # centre × 3 : normal à la face, car les trois sommets sont à égale distance de O
    h = dot(nor, P12[t[0]])
    ok(all(dot(nor, P12[i]) == h for i in t), "4 : normale")
    ok(all(float(h - dot(nor, m)) > 1e-9 for i, m in enumerate(P12) if i not in t), "4 : convexité")

# 5) l'angle
I = fois(F(1, 2), plus(A, B))
IC, IH = vec(I, C), vec(I, H)
ok(I == (0, 0, phi) and IC == (phi, 0, 1 - phi) and IH == (-phi, 0, 1 - phi), "5b vecteurs")
ok(dot(IC, vec(A, B)) == 0 == dot(IH, vec(A, B)), "5a perpendiculaires à (AB)")
ok(dot(IC, IH) == 1 - 2 * phi == Z5(0, -1), "5b IC·IH = −√5")
ok(dot(IC, IC) == 3 == dot(IH, IH), "5b IC² = IH² = 3")
ok(f"{degrees(acos(-sqrt(5) / 3)):.2f}" == "138.19", "5c 138.19°")

# 6) deux tétraèdres collés : sommets 0, 1 (libres) et 2, 3, 4 (face commune)
bi = [(s, *e) for s in (0, 1) for e in combinations((2, 3, 4), 2)]
ok(len(bi) == 6 and [sum(i in t for t in bi) for i in range(5)] == [3, 3, 4, 4, 4], "6 faces autour des sommets")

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
ok((len(fig.aretes()), len(fig.faces())) == (30, 20), "figure : 30 arêtes, 20 faces")
ia = fig.SOMMETS.index(fig.NOMS["A"])
ok(all(fig.visible(f, fig.VUE2) > 0.1 for f in fig.faces() if ia in f), "figure : les cinq faces en A sont visibles")
# Contour : un sommet est caché si toutes ses faces le sont ; une arête cachée a ses deux faces cachées
vis = {f for f in fig.faces() if fig.visible(f, fig.VUE2) > 0}
ok(all(not (set(e) <= set(f)) for e in fig.cachees(fig.VUE2) for f in vis), "figure : arêtes cachées")
# Par symétrie de centre O : autant d'arêtes toutes devant que cachées ; le reste est le contour
devant = [e for e in fig.aretes() if sum(set(e) <= set(f) for f in vis) == 2]
contour = [e for e in fig.aretes() if sum(set(e) <= set(f) for f in vis) == 1]
ok(len(vis) == 10 and len(contour) == 6, "figure : dix faces visibles, contour à six côtés")
ok(len(devant) == len(fig.cachees(fig.VUE2)) == 12, "figure : 12 arêtes cachées")

INTERDITS = re.compile(r"\\(?:quad|boxed|phantom|varphi|varepsilon|widehat|imath|jmath)|\d,\d")
CONCLUSIONS = {
    "P01": ["2\\sqrt{6}\\approx4.90", "\\Omega(2\\,;4\\,;2)", "N(3\\,;0\\,;1)", "\\dfrac{a\\sqrt{6}}{4}"],
    "P02": ["138.19^\\circ", "-\\dfrac{\\sqrt{5}}{3}", "E=\\dfrac{2pq}{4-(p-2)(q-2)}"],
}
for d in ("md", "en", "sol", "sol-en"):
    for cle in ("P01", "P02"):
        for v in ("guided", "autonomous"):
            t = lire(f"{d}/{cle}-{v}.md")
            ok(not INTERDITS.search(re.sub(r"```.*?```", "", t, flags=re.S)), f"notation interdite {d}/{cle}-{v}")
            if d.startswith("sol"):
                ok(all(c in t for c in CONCLUSIONS[cle]), f"conclusions {d}/{cle}-{v}")

# FR et EN : mêmes formules, dans le même ordre
for a, b in (("md", "en"), ("sol", "sol-en")):
    for cle in ("P01", "P02"):
        for v in ("guided", "autonomous"):
            f1, f2 = (
                [x for x in re.findall(r"\$\$[^$]+\$\$|\$[^$]+\$", re.sub(r"```.*?```", "", lire(f"{d}/{cle}-{v}.md"), flags=re.S)) if x not in ("$x$", "$y$", "$z$")]
                for d in (a, b)
            )
            dif = [(x, y) for x, y in zip(f1, f2) if x != y]
            ok(sorted(f1) == sorted(f2), f"formules FR/EN {a}/{cle}-{v} : {dif[:2]}")

print(f"OK : {nb} assertions")
