"""Vérification des résultats des corrigés — « Fonctions trigonométriques · Grands classiques » (1re spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les longueurs et
les angles sont aussi recalculés sur les points construits par coordonnées, indépendamment du raisonnement.
Aucun programme Python dans cette fiche.
Usage : python -I data/fiches/classiques-1spe-trigonometrie/classiques/verif/assert_all.py
"""

import importlib.util
import json
import re
from pathlib import Path

import sympy as sp

DIR = Path(__file__).resolve().parent.parent
n = 0
Q = sp.Rational
rac = sp.sqrt
pi = sp.pi
deg = pi / 180


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def nul(expr, label):
    e = sp.simplify(sp.expand(expr))
    ok(e == 0 or (abs(sp.N(e, 60)) < 1e-50 and sp.minimal_polynomial(e) == sp.Symbol("x")), label)


def arrondi(expr, decimales, attendu, label):
    ok(f"{sp.N(expr, 40):.{decimales}f}" == attendu, label)


def dist(a, b):
    return rac((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)


def angle(a, s, b):
    """Angle géométrique ASB, en radians (numérique, 40 chiffres)."""
    u = (a[0] - s[0], a[1] - s[1])
    v = (b[0] - s[0], b[1] - s[1])
    return sp.N(sp.acos((u[0] * v[0] + u[1] * v[1]) / (rac(u[0] ** 2 + u[1] ** 2) * rac(v[0] ** 2 + v[1] ** 2))), 40)


def egal(a, b, label):
    ok(abs(sp.N(a - b, 40)) < 1e-30, label)


# ---------------------------------------------------------------- Fichiers
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C03", "C04", "C02"], "ordre du plan")
noms = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({f.stem for f in (DIR / d).glob("*.md")} == noms, f"fichiers de {d}/")

spec = importlib.util.spec_from_file_location("figures", DIR / "verif" / "figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
for d in ("md", "sol", "en", "sol-en"):
    for nom in noms:
        texte = (DIR / d / f"{nom}.md").read_text()
        trouves = [
            "\n".join(ligne[len(m.group(1)) :] for ligne in m.group(0).split("\n"))
            for m in figures.MOTIF.finditer(texte)
        ]
        ok(trouves == figures.blocs(d, nom), f"figures de {d}/{nom}")
        ok(not re.search(r"\\quad|\\boxed|\\phantom|\\varphi|\\lim", texte), f"commandes interdites {d}/{nom}")


# Mêmes nombres et mêmes formules dans le français et l'anglais
def nombres(texte):
    texte = figures.MOTIF.sub("", texte).replace("3rd century", "IIIe siècle")
    return sorted(re.findall(r"\d+(?:\.\d+)?|\\[a-z]?frac\{[^}]*\}|\\sqrt\{[^}]*\}", texte))


for fr, en in (("md", "en"), ("sol", "sol-en")):
    for nom in noms:
        a, b = (nombres((DIR / d / f"{nom}.md").read_text()) for d in (fr, en))
        ok(a == b, f"nombres {fr}/{en} {nom}")

# ---------------------------------------------------------------- C01
al = 2 * pi / 50
nul(al - pi / 25, "C01 π/25")
ok(Q(360, 50) == Q(72, 10), "C01 7.2°")
nul(Q(72, 10) * deg - al, "C01 degrés = radians")
Rs = 5000 / al
nul(Rs - 125000 / pi, "C01 R en stades")
arrondi(Rs, 0, "39789", "C01 R arrondi")
nul(2 * pi * Rs - 250000, "C01 tour")
ok(50 * 5000 == 250000, "C01 tour sans R")
ok(250000 * Q(1575, 10000) == 39375, "C01 39375 km")
arrondi(39375 / (2 * pi), 0, "6267", "C01 6267 km")
ok(250000 * Q(185, 1000) == 46250, "C01 46250 km")
arrondi(Q(40008 - 39375, 40008), 3, "0.016", "C01 1.6 %")
arrondi(Q(46250 - 40008, 40008), 3, "0.156", "C01 15.6 %")
arrondi(sp.atan(Q(126, 1000)) / deg, 1, "7.2", "C01 bâton")
arrondi(sp.tan(Q(72, 10) * deg), 3, "0.126", "C01 ombre")
b, H, R = sp.symbols("b H R", positive=True)
nul(sp.solve(sp.Eq((R + H) * b, R), R)[0] - H * b / (1 - b), "C01 formule d'Al-Biruni")
# Tangente construite par coordonnées : rayon 4, hauteur 1.2
cb = Q(4) / Q(52, 10)
sb = rac(1 - cb**2)
M0, T0 = (Q(0), Q(52, 10)), (4 * sb, 4 * cb)
egal(angle(M0, (0, 0), T0), angle(T0, M0, (1, Q(52, 10))), "C01 MOT = β")
egal(angle((0, 0), T0, M0), pi / 2, "C01 angle droit en T")
Rk = lambda d: sp.cos(d * deg) / (1 - sp.cos(d * deg))
r102, r101 = Rk(Q(102, 100)), Rk(Q(101, 100))
ok(round(sp.N(r102) / 10) * 10 == 6310, "C01 β=1.02°")
ok(round(sp.N(r101) / 10) * 10 == 6440, "C01 β=1.01°")
ok(sp.N(r101 - r102) > 120, "C01 plus de 120 km")


# ---------------------------------------------------------------- C03
def poulies(G, r, d, croisee):
    """(TT', arc grande, arc petite, longueur) par coordonnées, sans le raisonnement du corrigé."""
    c = Q(G + r if croisee else G - r, d)
    s = rac(1 - c**2)
    e = -1 if croisee else 1
    T, T2 = (G * c, G * s), (d + e * r * c, e * r * s)
    O, O2 = (0, 0), (d, 0)
    egal(angle(O, T, T2), pi / 2, "C03 tangente en T")
    egal(angle(O2, T2, T), pi / 2, "C03 tangente en T'")
    a1 = 2 * pi - 2 * angle(T, O, O2)
    a2 = 2 * pi - 2 * angle(T2, O2, O)
    return dist(T, T2), a1, a2, 2 * dist(T, T2) + G * a1 + r * a2


t, a1, a2, L = poulies(25, 5, 40, False)
ok(25 - 5 == 20 and Q(20, 40) == Q(1, 2) and sp.acos(Q(1, 2)) == pi / 3, "C03 angle π/3")
nul(t - 20 * rac(3), "C03 brin")
ok(rac(1200) == 20 * rac(3), "C03 √1200")
egal(a1, 4 * pi / 3, "C03 angle grande poulie")
egal(a2, 2 * pi / 3, "C03 angle petite poulie")
nul(25 * 4 * pi / 3 - 100 * pi / 3, "C03 arc grande")
nul(5 * 2 * pi / 3 - 10 * pi / 3, "C03 arc petite")
egal(L, 40 * rac(3) + 110 * pi / 3, "C03 longueur")
arrondi(40 * rac(3) + 110 * pi / 3, 1, "184.5", "C03 184.5")
arrondi(50 * pi, 0, "157", "C03 157 cm/s")
nul(50 * pi / (2 * pi * 5) - 5, "C03 5 tours/s")
nul(5 * 2 * pi - 10 * pi, "C03 10π rad/s")
for G, r in ((25, 5), (20, 10)):
    t, a1, a2, L = poulies(G, r, 60, True)
    ok(G + r == 30, "C03 croisée OK=30")
    nul(t - 30 * rac(3), "C03 croisée brin")
    egal(a1, 4 * pi / 3, "C03 croisée grande")
    egal(a2, 4 * pi / 3, "C03 croisée petite")
    egal(L, 60 * rac(3) + 40 * pi, "C03 croisée longueur")
ok(rac(2700) == 30 * rac(3), "C03 √2700")
arrondi(60 * rac(3) + 40 * pi, 1, "229.6", "C03 229.6")

# ---------------------------------------------------------------- C04
A, B, C, D = (0, 0), (rac(3), 0), (rac(3), 1), (-2, 0)
egal(angle(B, A, C), pi / 6, "C04 BAC")
nul(dist(A, C) - 2, "C04 AC")
nul(dist(A, B) - rac(3), "C04 AB")
nul(dist(A, D) - dist(A, C), "C04 AD=AC")
egal(angle(C, A, D), 5 * pi / 6, "C04 CAD")
egal(angle(A, D, C), pi / 12, "C04 ADC")
nul(dist(D, B) - (2 + rac(3)), "C04 DB")
nul(dist(D, C) ** 2 - (8 + 4 * rac(3)), "C04 DC²")
nul((rac(6) + rac(2)) ** 2 - (8 + 4 * rac(3)), "C04 carré")
c15, s15 = (rac(6) + rac(2)) / 4, (rac(6) - rac(2)) / 4
nul(sp.cos(pi / 12) - c15, "C04 cos π/12")
nul(sp.sin(pi / 12) - s15, "C04 sin π/12")
nul((2 + rac(3)) / (rac(6) + rac(2)) - c15, "C04 quotient cos")
nul(1 / (rac(6) + rac(2)) - s15, "C04 quotient sin")
nul((2 + rac(3)) * (rac(6) - rac(2)) - (2 * rac(6) - 2 * rac(2) + 3 * rac(2) - rac(6)), "C04 développement")
arrondi(c15, 4, "0.9659", "C04 0.9659")
arrondi(s15, 4, "0.2588", "C04 0.2588")
nul(1 / (2 + rac(3)) - (2 - rac(3)), "C04 tan 15°")
nul(sp.cos(5 * pi / 12) - s15, "C04 cos 5π/12")
nul(sp.cos(11 * pi / 12) + c15, "C04 cos 11π/12")
nul(sp.sin(13 * pi / 12) - (rac(2) - rac(6)) / 4, "C04 sin 13π/12")
x = sp.symbols("x", real=True)
nul((1 + sp.cos(x)) ** 2 + sp.sin(x) ** 2 - (2 + 2 * sp.cos(x)), "C04 DC² général")
nul(sp.cos(x / 2) ** 2 - (1 + sp.cos(x)) / 2, "C04 cos²(x/2)")
nul(Q(1, 2) * (1 + rac(2) / 2) - (2 + rac(2)) / 4, "C04 cos² π/8")
nul(1 - (2 + rac(2)) / 4 - (2 - rac(2)) / 4, "C04 sin² π/8")
egal(sp.cos(pi / 8), rac(2 + rac(2)) / 2, "C04 cos π/8")
egal(sp.sin(pi / 8), rac(2 - rac(2)) / 2, "C04 sin π/8")
Mm, Nn = (sp.cos(pi / 6), sp.sin(pi / 6)), (1, 0)
egal(dist(Mm, Nn), 2 * s15, "C04 côté du dodécagone")
nul(2 * s15 - (rac(6) - rac(2)) / 2, "C04 côté exact")
ok(12 * Q(1, 2) * sp.sin(pi / 6) == 3 and pi > 3, "C04 aire 3")

# ---------------------------------------------------------------- C02
r0 = 1 / (2 * sp.sin(pi / 5))
P5 = [(r0 * sp.cos(pi / 2 + 2 * k * pi / 5), r0 * sp.sin(pi / 2 + 2 * k * pi / 5)) for k in range(5)]
A, B, C, D, E = P5
d36, d72, d108, d54 = (v * deg for v in (36, 72, 108, 54))
phi = (1 + rac(5)) / 2
egal(dist(C, D), 1, "C02 côté 1")
egal(angle(A, (0, 0), B), d72, "C02 AOB")
egal(angle((0, 0), A, B), d54, "C02 OAB")
egal(angle(B, A, E), d108, "C02 BAE")
egal(angle(B, A, C), d36, "C02 BAC")
egal(angle(D, A, E), d36, "C02 DAE")
egal(angle(C, A, D), d36, "C02 CAD")
egal(angle(A, C, D), d72, "C02 ACD")
egal(angle(A, D, C), d72, "C02 ADC")
egal(dist(A, C), phi, "C02 AC = φ")
egal(dist(A, D), phi, "C02 AD = φ")
Fp = tuple(A[i] + (D[i] - A[i]) / phi for i in (0, 1))
egal(angle(A, C, Fp), d36, "C02 (CF) bissectrice")
egal(angle(Fp, C, D), d36, "C02 (CF) bissectrice, 2")
egal(angle(C, Fp, D), d72, "C02 CFD")
egal(dist(C, Fp), 1, "C02 CF")
egal(dist(Fp, A), 1, "C02 FA")
egal(dist(Fp, D), phi - 1, "C02 FD")
ok(set(sp.solve(x**2 - x - 1, x)) == {phi, (1 - rac(5)) / 2} and (1 - rac(5)) / 2 < 0, "C02 solutions")
ok(sp.discriminant(x**2 - x - 1, x) == 5, "C02 discriminant")
c36, c72, s36 = (1 + rac(5)) / 4, (rac(5) - 1) / 4, rac(10 - 2 * rac(5)) / 4
egal(sp.cos(pi / 5), c36, "C02 cos π/5")
nul(phi / 2 - c36, "C02 x/2")
arrondi(c36, 4, "0.8090", "C02 0.8090")
egal(sp.cos(2 * pi / 5), c72, "C02 cos 2π/5")
nul(1 / (2 * phi) - c72, "C02 1/(2x)")
arrondi(c72, 4, "0.3090", "C02 0.3090")
egal(sp.sin(pi / 5), s36, "C02 sin π/5")
nul(1 - c36**2 - (10 - 2 * rac(5)) / 16, "C02 sin²")
egal(sp.cos(4 * pi / 5), -c36, "C02 cos 4π/5")
egal(sp.cos(6 * pi / 5), -c36, "C02 cos 6π/5")
egal(sp.cos(8 * pi / 5), c72, "C02 cos 8π/5")
nul(1 + 2 * c72 - 2 * c36, "C02 somme nulle")
egal(dist((1, 0), (sp.cos(2 * pi / 5), sp.sin(2 * pi / 5))), 2 * s36, "C02 côté")
arrondi(2 * s36, 3, "1.176", "C02 1.176")
KJ = dist((-Q(1, 2), 0), (0, 1))
nul(KJ - rac(5) / 2, "C02 KJ")
nul(-Q(1, 2) + KJ - (rac(5) - 1) / 2, "C02 abscisse de P")
nul((-Q(1, 2) + KJ) / 2 - c72, "C02 médiatrice")

print(f"✅ {n} assertions")
