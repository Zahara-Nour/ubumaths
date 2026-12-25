"""Vérification des résultats des corrigés — « Produit scalaire · Pour aller plus loin » (1re spécialité).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), plus la cohérence
des formules entre le français et l'anglais et celle des figures.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-produit-scalaire/plus-loin/verif/assert_all.py
"""

import math
import random
import re
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent.parent
R = sp.Rational
rac = sp.sqrt
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def zero(expr, label):
    ok(sp.simplify(sp.expand(expr)) == 0, label)


def arrondi(valeur, ecrit, decimales, label):
    ok(round(float(valeur), decimales) == ecrit, f"{label} : {float(valeur)}")


def V(*c):
    return sp.Matrix(c)


def norme(u):
    return rac(u.dot(u))


def degres(cosinus):
    return math.degrees(math.acos(float(cosinus)))


# ── Fichiers : mêmes noms, mêmes formules en français et en anglais ─────────
CLES = ["P01-guided", "P02-autonomous", "P02-guided", "P03-guided", "P04-guided"]


def formules(chemin):
    """Formules $$…$$, $…$ et ~…~ hors blocs, dans l'ordre ; \\text{…} neutralisé."""
    texte = (ICI / chemin).read_text(encoding="utf8")
    texte = re.sub(r"^ *```.*?^ *```$", "", texte, flags=re.S | re.M)
    texte = re.sub(r"\\text\{.*?\}", "", texte)
    return re.findall(r"\$\$.+?\$\$|\$[^$]+\$|~[^~]+~", texte)


def figures(chemin):
    """Scripts des figures, sans la description ni les textes."""
    texte = (ICI / chemin).read_text(encoding="utf8")
    blocs = re.findall(r"^ *```figure\n(.*?)^ *```$", texte, flags=re.S | re.M)
    return ["\n".join(l.strip() for l in b.splitlines() if "description:" not in l) for b in blocs]


for dossier in ("md", "sol", "en", "sol-en"):
    ok(sorted(p.stem for p in (ICI / dossier).glob("*.md")) == CLES, f"{dossier} : cinq fichiers")
for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        f, e = formules(f"{fr}/{cle}.md"), formules(f"{en}/{cle}.md")
        ok([t for t in f if t[:2] == "$$"] == [t for t in e if t[:2] == "$$"], f"{cle} {fr}/{en} : centrées")
        ecart = set(f) ^ set(e)
        ok(ecart <= {"~y~"}, f"{cle} {fr}/{en} : formules {ecart}")
        ok(figures(f"{fr}/{cle}.md") == figures(f"{en}/{cle}.md"), f"{cle} {fr}/{en} : figures")

# ── P01 méthane ─────────────────────────────────────────────────────────────
u, v = V(1, 2, 2), V(2, 1, -2)
ok(norme(u) == 3 and norme(v) == 3, "P01 1a normes")
ok(u.dot(v) == 0, "P01 1b orthogonaux")
e, f, g = (V(sp.cos(t), sp.sin(t)) for t in (0, 2 * sp.pi / 3, 4 * sp.pi / 3))
ok(sp.simplify(e + f + g) == sp.zeros(2, 1), "P01 2 somme nulle à 120°")
c = sp.Symbol("c", real=True)
ok(sp.solve(1 + 2 * c, c) == [-R(1, 2)] and sp.acos(-R(1, 2)) == 2 * sp.pi / 3, "P01 2b α = 120°")
S = {"A": V(1, 1, 1), "B": V(1, -1, -1), "C": V(-1, 1, -1), "D": V(-1, -1, 1)}
ok(list(S["B"] - S["A"]) == [0, -2, -2], "P01 3a vecteur AB")
paires = [(p, q) for i, p in enumerate("ABCD") for q in "ABCD"[i + 1 :]]
ok(len(paires) == 6 and all(norme(S[q] - S[p]) == 2 * rac(2) for p, q in paires), "P01 3a six arêtes")
ok(all(sum(1 for x in S[q] - S[p] if x == 0) == 1 for p, q in paires), "P01 3a diagonales de faces")
ok(all(norme(s) == rac(3) for s in S.values()), "P01 3b OA = √3")
ok(all(S[p].dot(S[q]) == -1 for p, q in paires), "P01 3c 3d six produits")
termes = {"AC": (-1, 1, -1), "AD": (-1, -1, 1), "BC": (-1, -1, 1), "BD": (-1, 1, -1), "CD": (1, -1, -1)}
for (p, q), t in termes.items():
    ok(tuple(x * y for x, y in zip(S[p], S[q])) == t, f"P01 3d termes {p}{q}")
ok(S["A"].dot(S["B"]) / (norme(S["A"]) * norme(S["B"])) == -R(1, 3), "P01 3c cosinus")
arrondi(degres(-R(1, 3)), 109.5, 1, "P01 3c angle")
ok(sum(S.values(), sp.zeros(3, 1)) == sp.zeros(3, 1), "P01 4a somme nulle")
ok(sp.solve(1 + 3 * c, c) == [-R(1, 3)], "P01 4b cosinus")
d2 = 109**2 * 2 - 2 * 109**2 * (-R(1, 3))
ok(d2 == 109**2 * R(8, 3), "P01 5a Al-Kashi")
arrondi(rac(d2), 178, 0, "P01 5a distance")
zero(2 * rac(2) / rac(3) - rac(R(8, 3)), "P01 5a même rapport dans le cube")
ok(list(S["D"] - S["C"]) == [0, -2, 2], "P01 5b vecteur CD")
ok((S["B"] - S["A"]).dot(S["D"] - S["C"]) == 0, "P01 5b orthogonaux")

# ── P02 puissance d'un point ────────────────────────────────────────────────
ok([13**2 - 25, 5**2 - 25, 3**2 - 25] == [144, 0, -16], "P02 1a puissances")
ok(6**2 - 2**2 == 32, "P02 autonome, exemple")
# Cas général : O à l'origine, A = R(cos s, sin s), B = R(cos t, sin t), M = A + k(B − A)
s, t, k = sp.symbols("s t k", real=True)
ray = sp.Symbol("R", positive=True)
A, B = ray * V(sp.cos(s), sp.sin(s)), ray * V(sp.cos(t), sp.sin(t))
M, E = A + k * (B - A), -A
zero((A - M).dot(E - B), "P02 2a MA·BE = 0")
zero((A - M).dot(B - M) - (A - M).dot(E - M), "P02 2b MA·MB = MA·ME")
zero((A - M).dot(B - M) - (M.dot(M) - ray**2), "P02 2d MA·MB = MO² − R²")
random.seed(1)
for _ in range(200):  # deux sécantes, dehors comme dedans, et sens des vecteurs
    mx, my = random.uniform(-3, 3), random.uniform(-3, 3)
    p = mx * mx + my * my - 1
    if abs(p) < 0.01:
        continue
    produits = []
    while len(produits) < 2:
        a = random.uniform(0, math.pi)
        b = mx * math.cos(a) + my * math.sin(a)
        if b * b - p > 1e-6:
            r1, r2 = -b - math.sqrt(b * b - p), -b + math.sqrt(b * b - p)
            assert (r1 * r2 > 0) == (p > 0)
            produits.append(abs(r1 * r2))
    assert abs(produits[0] - produits[1]) < 1e-9 and abs(produits[0] - abs(p)) < 1e-9
ok(True, "P02 3 deux sécantes")
ok(rac(144) == 12 and R(144, 9) == 16 and 16 - 9 == 7, "P02 4a MT, MB, AB")
ok(5**2 - R(7, 2) ** 2 == R(51, 4) and float(R(51, 4)) == 12.75, "P02 4a OH²")
arrondi(rac(51) / 2, 3.57, 2, "P02 4a OH")
zero(rac((9 + R(7, 2)) ** 2 + R(51, 4)) - 13, "P02 4a la figure existe : MO = 13")
ok(R(16, 2) == 8 and 2 + 8 == 10 == 2 * 5, "P02 4b diamètre")
h = sp.Symbol("h", positive=True)
zero((ray + h) ** 2 - ray**2 - h * (2 * ray + h), "P02 5a MT²")
ok(abs(2 * 6370 + 0.05 - 12740.05) < 1e-9 and 2 * 6370 + 3 == 12743, "P02 5b sommes")
arrondi(math.sqrt(0.05 * 12740.05), 25.2, 1, "P02 5b phare")
arrondi(math.sqrt(3 * 12743), 195.5, 1, "P02 5b sommet")

# ── P03 barycentre ──────────────────────────────────────────────────────────
a, b, cc = sp.symbols("a b c", positive=True)
P, Q, T, X = (V(*sp.symbols(f"{n}1 {n}2", real=True)) for n in "pqtx")
G2 = P + b / (a + b) * (Q - P)
ok(sp.simplify(a * (P - G2) + b * (Q - G2)) == sp.zeros(2, 1), "P03 1a")
ok(sp.simplify(a * (P - X) + b * (Q - X) - (a + b) * (G2 - X)) == sp.zeros(2, 1), "P03 1c réduction")
ok(R(3, 5) * 10 == 6 and 2 * 6 == 12 == 3 * 4, "P03 1b tige")
G3 = P + (b * (Q - P) + cc * (T - P)) / (a + b + cc)
ok(sp.simplify(a * (P - G3) + b * (Q - G3) + cc * (T - G3)) == sp.zeros(2, 1), "P03 2a")
ok(sp.simplify(a * (P - X) + b * (Q - X) + cc * (T - X) - (a + b + cc) * (G3 - X)) == sp.zeros(2, 1), "P03 2b")
G = (P + Q + 2 * T) / 4
I, K, J = (P + Q) / 2, P + R(2, 3) * (T - P), Q + R(2, 3) * (T - Q)
ok(sp.simplify(G - (I + T) / 2) == sp.zeros(2, 1), "P03 3a milieu de [IC]")
ok(sp.simplify(P - G + 2 * (T - G) - 3 * (K - G)) == sp.zeros(2, 1), "P03 3b réduction en K")
ok(sp.simplify(G - Q - R(3, 4) * (K - Q)) == sp.zeros(2, 1), "P03 3b BG = 3/4 BK")
ok(sp.simplify(G - P - R(3, 4) * (J - P)) == sp.zeros(2, 1), "P03 3c AG = 3/4 AJ")
A, B, C = V(0, 0), V(8, 0), V(2, 6)
G, I = (A + B + 2 * C) / 4, (A + B) / 2
car = lambda w: sp.expand(w.dot(w))
ok(G == V(3, 3), "P03 4a G")
ok([car(A - G), car(B - G), car(C - G)] == [18, 34, 10] and 18 + 34 + 2 * 10 == 72, "P03 4a somme")
niv = car(A - X) + car(B - X) + 2 * car(C - X)
zero(niv - 4 * car(G - X) - 72, "P03 4b")
ok([R(n - 72, 4) for n in (108, 72, 60)] == [9, 0, -3], "P03 4c MG²")
diff = car(A - X) + car(B - X) - 2 * car(C - X)
ok(car(A - C) == 40 and car(B - C) == 72 and 40 + 72 == 112, "P03 5a carrés")
zero(diff - 4 * (C - X).dot(I - C) - 112, "P03 5a formule")
zero(diff - 112 + 4 * (X - C).dot(I - C), "P03 5b perpendiculaire en C")
ok(R(32 - 112, 4) == -20, "P03 5c −20")
ok(I == V(4, 0) and I - C == V(2, -6) and G - C == V(1, -3) and (G - C).dot(I - C) == 20, "P03 5c G est au niveau 32")
zero(diff - 32 - 2 * (car(X - I) - car(X - C)), "P03 5c médiatrice de [CI]")

# ── P04 point de Fermat ─────────────────────────────────────────────────────
e, d = V(R(3, 5), R(4, 5)), V(2, 1)
ok(norme(V(3, 4)) == 5 and norme(e) == 1 and d.dot(e) == 2 and norme(d) == rac(5), "P04 1a")
arrondi(rac(5), 2.24, 2, "P04 1a √5")
ok(2 <= rac(5), "P04 1a inégalité")
ok(3 + 6 * -R(1, 2) == 0 and sp.cos(2 * sp.pi / 3) == -R(1, 2), "P04 1c")
A, B, C, F = V(0, 4), V(-3, 0), V(3, 0), V(0, rac(3))
ok((B - F).dot(C - F) == -6 and norme(B - F) == 2 * rac(3) == norme(C - F), "P04 3a")
zero((A - F).dot(B - F) + rac(3) * (4 - rac(3)), "P04 3b produit")
for p, q in ((A, B), (B, C), (C, A)):
    zero((p - F).dot(q - F) / (norme(p - F) * norme(q - F)) + R(1, 2), "P04 3ab cosinus")
total = sum(norme(p - F) for p in (A, B, C))
zero(total - 4 - 3 * rac(3), "P04 3c exact")
arrondi(total, 9.20, 2, "P04 3c")
G = (A + B + C) / 3
ok(G == V(0, R(4, 3)) and norme(A - B) == 5 == norme(A - C), "P04 3d")
ok(norme(A - G) == R(8, 3) and norme(B - G) == rac(97) / 3, "P04 3d GA, GB")
enG = sum(norme(p - G) for p in (A, B, C))
arrondi(enG, 9.23, 2, "P04 3d carrefour en G")
arrondi((10 - total) * 10, 8, 0, "P04 3d environ 800 m")
arrondi((enG - total) * 100, 4, 0, "P04 3d environ 40 m")
D = V(0, 1)
ok((B - D).dot(C - D) == -8 and norme(B - D) == rac(10) == norme(C - D), "P04 4e")
arrondi(degres(-0.8), 143, 0, "P04 4e angle")
arrondi(2 * rac(10), 6.32, 2, "P04 4e longueur")
alpha = sp.Symbol("alpha", real=True)
zero(car(V(1, 0) + V(sp.cos(alpha), sp.sin(alpha))) - 2 - 2 * sp.cos(alpha), "P04 4a")


def somme(x, y, pts):
    return sum(math.hypot(x - p[0], y - p[1]) for p in pts)


for _ in range(20000):  # aucun point ne fait mieux, dans les deux exemples
    x, y = random.uniform(-4, 4), random.uniform(-2, 5)
    assert somme(x, y, [(0, 4), (-3, 0), (3, 0)]) >= float(total) - 1e-9
    assert somme(x, y, [(0, 1), (-3, 0), (3, 0)]) >= 2 * math.sqrt(10) - 1e-9
ok(True, "P04 minimum vérifié au hasard")
for _ in range(300):  # triangles quelconques avec un angle en A d'au moins 120°
    al, ab, ac = random.uniform(2 * math.pi / 3, math.pi), random.uniform(0.2, 5), random.uniform(0.2, 5)
    pts = [(0, 0), (ab, 0), (ac * math.cos(al), ac * math.sin(al))]
    for _ in range(100):
        assert somme(random.uniform(-3, 3), random.uniform(-3, 3), pts) >= ab + ac - 1e-9
ok(True, "P04 4d meilleur point A")


# ── Figures ─────────────────────────────────────────────────────────────────
def points(chemin, rang=0):
    motif = r"^(\w+) = point\((-?[\d.]+), (-?[\d.]+)"
    return {n: (float(x), float(y)) for n, x, y in re.findall(motif, figures(chemin)[rang], flags=re.M)}


def pres(p, q, tol=0.003):
    return math.dist(p, q) < tol


fig = points("md/P01-guided.md")
for n, s3 in S.items():
    ok(pres(fig[n], (float(s3[1] - 0.6 * s3[0]), float(s3[2] - 0.25 * s3[0]))), f"figure P01 {n}")
for cle in ("P02-guided", "P02-autonomous"):
    fig = points(f"md/{cle}.md")
    ok(all(abs(math.hypot(*fig[n]) - 3) < 0.003 for n in "ABE"), f"figure {cle} : A, B, E sur le cercle")
    ok(pres(fig["E"], (-fig["A"][0], -fig["A"][1])), f"figure {cle} : diamètre")
    (mx, my), (ax, ay), (bx, by) = fig["M"], fig["A"], fig["B"]
    ok(abs((ax - mx) * (by - my) - (ay - my) * (bx - mx)) < 0.02, f"figure {cle} : alignés")
fig = points("md/P03-guided.md")
ok(pres(fig["I"], (4, 0)) and pres(fig["K"], (4 / 3, 4)) and pres(fig["J"], (4, 4)), "figure P03 I, J, K")
ok("G" not in fig, "figure P03 : G n'est pas nommé dans l'énoncé")
ok(pres(points("sol/P03-guided.md")["G"], (3, 3)), "figure P03 corrigé G")
fig = points("md/P04-guided.md")
for p, q in ("AB", "BC", "CA"):
    (x1, y1), (x2, y2) = fig[p], fig[q]
    ok(abs(degres((x1 * x2 + y1 * y2) / math.hypot(x1, y1) / math.hypot(x2, y2)) - 120) < 0.05, "figure P04 120°")

print(f"OK : {nb} assertions")
