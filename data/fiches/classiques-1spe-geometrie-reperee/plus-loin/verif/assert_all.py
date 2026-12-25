"""Vérification des résultats des corrigés — « Géométrie repérée · Pour aller plus loin » (1re spécialité).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), plus la
cohérence des formules entre le français et l'anglais et celle des figures.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-geometrie-reperee/plus-loin/verif/assert_all.py
"""

import math
import re
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent.parent
x, y, z, k, a, b, c, d, X, Y = sp.symbols("x y z k a b c d X Y", real=True)
R, S = sp.symbols("R S", positive=True)
r = sp.Rational
n = 0


def ok(condition, nom):
    global n
    assert bool(condition), nom
    n += 1


def nul(expression, nom):
    ok(sp.simplify(sp.expand(expression)) == 0, nom)


def d2(p, q):
    return sum((u - v) ** 2 for u, v in zip(p, q))


# ---------------------------------------------------------------- P01
xa, ya, za, xb, yb, zb = sp.symbols("xa ya za xb yb zb", real=True)
A, B = (xa, ya, za), (xb, yb, zb)
K, H = (xb, ya, za), (xb, yb, za)
nul(d2(A, K) - (xb - xa) ** 2, "P01 1a AK²")
nul(d2(K, H) - (yb - ya) ** 2, "P01 1a KH²")
nul(d2(H, B) - (zb - za) ** 2, "P01 1b HB²")
nul(sum((A[i] - K[i]) * (H[i] - K[i]) for i in range(3)), "P01 AKH rectangle en K")
nul(sum((A[i] - H[i]) * (B[i] - H[i]) for i in range(3)), "P01 AHB rectangle en H")
nul(d2(A, K) + d2(K, H) + d2(H, B) - d2(A, B), "P01 1b formule")
ok(sp.sqrt(d2((0, 0, 0), (2, 3, 4))) == sp.sqrt(29), "P01 exemple OE")
ok([r(u + v, 2) for u, v in zip((2, 3, 4), (4, 3, 0))] == [3, 3, 2], "P01 exemple milieu")
ok([v - u for u, v in zip((2, 3, 4), (4, 3, 0))] == [2, 0, -4], "P01 exemple vecteur")
ok(sp.sqrt(d2((1, 0, 2), (3, 3, 8))) == 7, "P01 1c")
M = (x, y, z)
A, B, O, C = (1, 2, 0), (3, 0, 4), (0, 0, 0), (0, 0, 3)
nul(d2(M, A) - (x**2 + y**2 + z**2 - 2 * x - 4 * y + 5), "P01 2a MA²")
nul(d2(M, B) - (x**2 + y**2 + z**2 - 6 * x - 8 * z + 25), "P01 2a MB²")
plan = x - y + 2 * z - 5
nul(d2(M, A) - d2(M, B) - 4 * plan, "P01 2b plan médiateur")
ok([r(u + v, 2) for u, v in zip(A, B)] == [2, 1, 2], "P01 2c milieu")
ok(plan.subs({x: 2, y: 1, z: 2}) == 0, "P01 2c I dans le plan")
ok(plan.subs({x: 0, y: 0, z: 0}) == -5, "P01 2c O hors du plan")
ok((d2(O, A), d2(O, B)) == (5, 25), "P01 2c OA, OB")
ok([v - u for u, v in zip(A, B)] == [2 * t for t in (1, -1, 2)], "P01 2d colinéaires")
Om = (1, 2, 2)
ok(sp.sqrt(d2(Om, O)) == 3, "P01 3a rayon")
dev = x**2 + y**2 + z**2 - 2 * x - 4 * y - 4 * z
nul(d2(M, Om) - 9 - dev, "P01 3b forme développée")
nul(x**2 - 2 * x - ((x - 1) ** 2 - 1), "P01 3c x")
nul(y**2 - 4 * y - ((y - 2) ** 2 - 4), "P01 3c y")
nul(z**2 - 4 * z - ((z - 2) ** 2 - 4), "P01 3c z")
second = 9 - (k - 2) ** 2
nul(d2((x, y, k), Om) - 9 - ((x - 1) ** 2 + (y - 2) ** 2 - second), "P01 4a coupe")
ok([second.subs(k, t) for t in (0, 5, 6, -1, 2)] == [5, 0, -7, 0, 9], "P01 4b valeurs")
ok(sp.solveset(second > 0, k, sp.S.Reals) == sp.Interval.open(-1, 5), "P01 4c cercle")
nul(4 * d2(M, C) - d2(M, O) - 3 * (x**2 + y**2 + z**2 - 8 * z + 12), "P01 5a équation")
nul(x**2 + y**2 + z**2 - 8 * z + 12 - (d2(M, (0, 0, 4)) - 4), "P01 5b sphère")
ok(d2((0, 0, 2), O) == 4 and d2((0, 0, 2), C) == 1, "P01 5b exemple")

nul(d2(M, Om) - 9 - (x**2 + y**2 + z**2 - 2 * x - 4 * y - 4 * z + 9 - 9), "P01 3b ligne 1")

# ---------------------------------------------------------------- P02
MF2, MFp2 = (x - 4) ** 2 + y**2, (x + 4) ** 2 + y**2


def somme(px, py, cc=4):
    return sp.sqrt((px - cc) ** 2 + py**2) + sp.sqrt((px + cc) ** 2 + py**2)


ok(somme(4, r(9, 5)) == 10, "P02 exemple M")
ok(somme(4, 2) == 2 + sp.sqrt(68) and abs(math.sqrt(68) - 8.25) < 0.005, "P02 exemple N")
ok(somme(3, r(12, 5)) == 10, "P02 figure : M(3 ; 2.4) sur l'ellipse")
ok(all(somme(t, 0) == 8 for t in (-4, 0, r(5, 2), 4)), "P02 1a entre les foyers")
ok(somme(7, 0) == 14 and somme(-7, 0) == 14, "P02 1a au-delà")
ok(all(somme(*p) == 10 for p in ((5, 0), (-5, 0), (0, 3), (0, -3))), "P02 1 sommets")
ok(set(sp.solve(16 + y**2 - 25, y)) == {3, -3}, "P02 1b")
nul(MFp2 - MF2 - 16 * x, "P02 2a")
ok(sp.solve([X + Y - 10, Y - X - 8 * x / 5], [X, Y]) == {X: 5 - 4 * x / 5, Y: 5 + 4 * x / 5}, "P02 2b")
nul(MF2 - (5 - 4 * x / 5) ** 2 - 9 * (x**2 / 25 + y**2 / 9 - 1), "P02 2c équation")
sub = 9 - 9 * x**2 / 25
nul(x**2 - 8 * x + 16 + sub - (16 * x**2 / 25 - 8 * x + 25), "P02 2d ligne 2")
nul(x**2 - 8 * x + 16 + sub - (5 - 4 * x / 5) ** 2, "P02 2d MF²")
nul(x**2 + 8 * x + 16 + sub - (5 + 4 * x / 5) ** 2, "P02 2d MF′²")
ok((5 - 4 * x / 5).subs(x, 5) == 1 and (5 + 4 * x / 5).subs(x, -5) == 1, "P02 2d positivité")
b2 = a**2 - c**2
nul((x + c) ** 2 - (x - c) ** 2 - 4 * c * x, "P02 3a différence")
nul((x - c) ** 2 + y**2 - (a - c * x / a) ** 2 - (b2 * x**2 / a**2 + y**2 - b2), "P02 3a sens direct")
nul((x - c) ** 2 + b2 - b2 * x**2 / a**2 - (a - c * x / a) ** 2, "P02 3a réciproque MF")
nul((x + c) ** 2 + b2 - b2 * x**2 / a**2 - (a + c * x / a) ** 2, "P02 3a réciproque MF′")
ok(sp.sqrt(r(2) ** 2 - r(6, 5) ** 2) == r(8, 5) and 2 * r(8, 5) == r(16, 5), "P02 3c massif")
ok(r(2) ** 2 - r(6, 5) ** 2 == r(256, 100), "P02 3c c²")
ok(somme(2, 0, r(8, 5)) == 4 and somme(0, r(6, 5), r(8, 5)) == 4, "P02 3c sommets du massif")
nul(x**2 / 25 + (3 * y / 5) ** 2 / 9 - (x**2 + y**2) / 25, "P02 4a cercle aplati")
nul(r(3, 5) * (5 * Y / 3) - Y, "P02 4a réciproque")
ok(3**2 + 4**2 == 25 and r(3, 5) * 4 == r(12, 5), "P02 figure du corrigé : P et Q")
aire = sp.integrate(2 * 3 * sp.sqrt(1 - X**2 / 25), (X, -5, 5))
ok(sp.simplify(aire - 15 * sp.pi) == 0 and round(15 * math.pi, 1) == 47.1, "P02 4b aire")
ok(round(17.8 - 17.2, 1) == 0.6 and round(17.8 + 17.2, 1) == 35, "P02 5b Halley")
ok((a - c * x / a).subs(x, a) == a - c and sp.expand((a - c * x / a).subs(x, -a)) == a + c, "P02 5a")

# ---------------------------------------------------------------- P03
Mp = (x, y)


def p(centre, rayon2):
    return sp.expand(d2(Mp, centre) - rayon2)


ex = p((1, 2), 9)
ok(ex.subs({x: 5, y: 5}) == 16 and ex.subs({x: 1, y: 3}) == -8, "P03 exemple")
nul(p((a, b), R**2) - (x**2 + y**2 - 2 * a * x - 2 * b * y + a**2 + b**2 - R**2), "P03 1b")
q = x**2 + y**2 - 6 * x + 5
ok(q.subs({x: 1, y: 4}) == 16 and p((3, 0), 4) == q, "P03 1b puissance de (1 ; 4)")
p1, p2, p3, p4, p5 = p((0, 0), 25), p((5, 5), 5), p((0, 0), 4), p((8, 0), 16), p((2, 6), 1)
nul(p2 - (x**2 + y**2 - 10 * x - 10 * y + 45), "P03 2a")
nul(p1 - p2 - 10 * (x + y - 7), "P03 2b")
nul(x**2 + (7 - x) ** 2 - 25 - 2 * (x - 3) * (x - 4), "P03 2c trinôme")
ok(set(sp.solve([p1, p2], [x, y])) == {(3, 4), (4, 3)}, "P03 2c points communs")
nul(p4 - (x**2 + y**2 - 16 * x + 48), "P03 3a C4")
nul(p3 - p4 - (16 * x - 52), "P03 3a axe")
nul(p3.subs(x, r(13, 4)) - (r(105, 16) + y**2), "P03 3b p3")
nul(p4.subs(x, r(13, 4)) - (r(105, 16) + y**2), "P03 3b p4")
kk = a**2 + b**2 - R**2 - c**2 - d**2 + S**2
nul(p((a, b), R**2) - p((c, d), S**2) - (2 * (c - a) * x + 2 * (d - b) * y + kk), "P03 4a")
nul(p((a, b), R**2) - p((a, b), S**2) - (S**2 - R**2), "P03 4c")
nul(p5 - (x**2 + y**2 - 4 * x - 12 * y + 39), "P03 5a C5")
nul(p3 - p5 - (4 * x + 12 * y - 43), "P03 5a axe")
I = sp.solve([p3 - p4, p3 - p5], [x, y])
ok(I == {x: r(13, 4), y: r(5, 2)}, "P03 5b I")
ok(all(q_.subs(I) == r(205, 16) for q_ in (p3, p4, p5)), "P03 5c-d puissances de I")
ok(sp.sqrt(r(205, 16)) == sp.sqrt(205) / 4 and round(math.sqrt(205) / 4, 2) == 3.58, "P03 5d rayon")
for centre, rayon2, puiss in (((0, 0), 4, p3), ((8, 0), 16, p4), ((2, 6), 1, p5)):
    contacts = sp.solve([puiss, d2(Mp, (I[x], I[y])) - r(205, 16)], [x, y])
    ok(len(contacts) == 2, "P03 5d deux points de contact")
    for t in contacts:
        scal = sum((t[i] - centre[i]) * (t[i] - (I[x], I[y])[i]) for i in range(2))
        nul(scal, "P03 5d tangente perpendiculaire au rayon")
# droites tracées dans la figure du corrigé
for pt, diff in (((r(13, 4), 0), p3 - p4), ((-r(1, 2), r(15, 4)), p3 - p5), ((r(3, 4), 0), p4 - p5)):
    ok(sp.expand(diff).subs({x: pt[0], y: pt[1]}) == 0, f"P03 figure {pt}")

# ---------------------------------------------------------------- français / anglais


def formules(chemin):
    t = chemin.read_text()
    t = re.sub(r"```figure.*?```", "", t, flags=re.S)
    # l'ordre des mots change d'une langue à l'autre : on compare les multi-ensembles
    return sorted(re.findall(r"\$\$.+?\$\$|\$[^$\n]+\$|~[^~\n]+~", t, flags=re.S))


def figures(chemin):
    t = re.sub(r'(description:|texte\().*', "", chemin.read_text())
    return re.findall(r"```figure.*?```", t, flags=re.S)


for fr, en in (("md", "en"), ("sol", "sol-en")):
    noms = sorted(f.name for f in (ICI / fr).glob("*.md"))
    ok(noms == sorted(f.name for f in (ICI / en).glob("*.md")) and len(noms) == 5, f"fichiers {fr}/{en}")
    for nom in noms:
        F_, E_ = formules(ICI / fr / nom), formules(ICI / en / nom)
        ok(F_ == E_, f"formules {fr}/{en} {nom} : {set(F_) ^ set(E_)}")
        ok(figures(ICI / fr / nom) == figures(ICI / en / nom), f"figures {fr}/{en} {nom}")

print(f"OK : {n} assertions")
