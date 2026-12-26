"""Vérification des résultats — « Vecteurs de l'espace · Pour aller plus loin » (Tle spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes formules), plus les blocs
figure (exactement ceux de figures.py) et leur géométrie.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import importlib.util
import itertools
import math
import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("figures", ICI / "verif" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def comb(*termes):
    return tuple(sum(F(c) * v[i] for c, v in termes) for i in range(len(termes[0][1])))


def rang(vecteurs):
    m, r = [[F(x) for x in v] for v in vecteurs], 0
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(r + 1, len(m)):
            q = m[i][c] / m[r][c]
            m[i] = [x - q * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def libre(*v):
    return rang(v) == len(v)


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


# ---------- Textes : figures exactes, mêmes formules en français et en anglais, mots interdits
CLES = [f"P0{i}-{v}" for i in (1, 2, 3) for v in ("guided", "autonomous")]


def sans_figure(texte):
    return re.sub(r"^ *```figure\n.*?^ *```$", "", texte, flags=re.S | re.M)


def centrees(chemin):
    return re.findall(r"\$\$(.*?)\$\$", sans_figure(lire(chemin)), re.S)


def enligne(chemin):
    t = re.sub(r"\$\$.*?\$\$", "", sans_figure(lire(chemin)), flags=re.S)
    return sorted(re.findall(r"\$([^$\n]+)\$", t)) + sorted(re.findall(r"~([^~\n]+)~", t))


for d in ("md", "sol", "en", "sol-en"):
    ok(sorted(f.stem for f in (ICI / d).glob("*.md")) == sorted(CLES), f"fichiers de {d}")
    for cle in CLES:
        t = lire(f"{d}/{cle}.md")
        trouves = re.findall(r"^( *)(```figure\n.*?^\1```)$", t, re.S | re.M)
        blocs = [re.sub(rf"^{m}", "", b, flags=re.M) for m, b in trouves]
        ok(blocs == fig.blocs(d, cle), f"figures {d}/{cle}")
        ok("@@" not in t and t.count("```") == 2 * len(blocs), f"repères {d}/{cle}")
        for mot in ("barycent", "produit scalaire", "scalar product", "dot product", "normal", "paramétrique", "parametric"):
            ok(mot not in t.lower(), f"« {mot} » dans {d}/{cle}")
for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(centrees(f"{fr}/{cle}.md") == centrees(f"{en}/{cle}.md"), f"formules centrées {fr}/{cle}")
        x, y = enligne(f"{fr}/{cle}.md"), enligne(f"{en}/{cle}.md")
        ok(x == y, f"formules en ligne {fr}/{cle} : {set(x) ^ set(y)}")
# Calculs numériques écrits ~…=…~ dans les corrigés
for cle in CLES:
    for calcul in re.findall(r"~([-\d+*()]+)=(-?\d+)~", lire(f"sol/{cle}.md")):
        ok(eval(calcul[0]) == int(calcul[1]), f"{cle} : {calcul}")

# ---------- P01, outils
f, g, m = (1, 2, 0, 1), (0, 1, 1, 0), (2, 3, -1, 2)
ok(comb((2, f), (-1, g)) == m, "P01 exemple")
ok(not libre(f, g, m), "P01 exemple lié")
ok(libre(f, g), "P01 exemple libre")
ESSAIS = [(F(2, 3), -5, 7, F(1, 2)), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-3, 4, F(9, 7), 11)]
for x, y, z, t in ESSAIS:
    ok(comb((x, f), (y, g)) == (x, 2 * x + y, y, x), "P01 exemple, coordonnées")
    ok(comb((x, (1, 0)), (y, (0, 1))) == (x, y), "P01 outil 3")
# 1
u, v, w, r = (1, 0, 2, -1), (0, 1, 1, 3), (3, -2, 4, -9), (1, 1, 1, 1)
ok(comb((2, u), (-1, v)) == (2, -1, 3, -5), "P01 1a")
for x, y, *_ in ESSAIS:
    ok(comb((x, u), (y, v)) == (x, y, 2 * x + y, -x + 3 * y), "P01 1b coordonnées")
ok(comb((3, u), (-2, v)) == w, "P01 1b")
ok(comb((1, u), (1, v))[2] == 3 and rang((u, v, r)) == 3, "P01 1c")
ok(libre(u, v), "P01 1d libre")
ok(not libre(u, v, w), "P01 1d liée")
ok(libre(u, v, r), "P01 autonome 1, (u, v, r) libre")
# 3
a, b, c, d = (1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 1, 0), (1, 1, 1, 1)
ok(libre(a, b, c, d), "P01 3a")
for x, y, z, t in ESSAIS:
    ok(comb((x, a), (y, b), (z, c), (t, d)) == (x + y + z + t, y + z + t, z + t, t), "P01 3a coordonnées")
    ok(comb((x - y, a), (y - z, b), (z - t, c), (t, d)) == (x, y, z, t), "P01 3b")
ok(comb((2, a), (1, b), (3, c), (-1, d)) == (5, 3, 2, -1), "P01 3c")
# 4 : trois vecteurs de R² toujours liés (coefficients entiers de -2 à 2)
R2 = list(itertools.product(range(-2, 3), repeat=2))
ok(all(rang(t3) < 3 for t3 in itertools.combinations(R2, 3)), "P01 4")
# 5
p, q, k, h = (3, 8, 0), (0, 0, 2), (1, 0, 2), (0, 2, 1)
ok(not libre(p, q, k, h) and rang((p, q, k, h)) == 3, "P01 5a, une seule relation à un facteur près")
for x, y, z, t in ESSAIS:
    ok(comb((x, p), (y, q), (z, k), (t, h)) == (3 * x + z, 8 * x + 2 * t, 2 * y + 2 * z + t), "P01 5b système")
    ok(comb((x, p), (5 * x, q), (-3 * x, k), (-4 * x, h)) == (0, 0, 0), "P01 5b")
ok(comb((1, p), (5, q)) == comb((3, k), (4, h)) == (3, 8, 10), "P01 5c, équation et contrôle")

# ---------- P02, avec A, B, C = base (calcul formel sur les coefficients)
A, B, C = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def moins(P, Q):
    return comb((1, P), (-1, Q))


def alignes(*P):
    return rang([moins(P[1], P[0]), moins(P[2], P[0])]) < 2


# Outil
N = comb((F(1, 4), A), (F(3, 4), B))
ok(alignes(A, B, N), "P02 outil, exemple sur (AB)")
ok(not alignes(A, B, comb((1, A), (1, B))), "P02 outil, exemple hors de (AB)")
for s, t in itertools.product([F(i, 3) for i in range(-6, 7)], repeat=2):
    ok(alignes(A, B, comb((s, A), (t, B))) == (s + t == 1), "P02 outil")
# 2
A1, B1, C1 = comb((2, A)), comb((3, B)), comb((F(3, 2), C))
K, L, M = comb((4, A), (-3, B)), comb((-1, B), (2, C)), comb((-2, A), (3, C))
ok(K == comb((2, A1), (-1, B1)), "P02 2b")
ok(L == comb((F(-1, 3), B1), (F(4, 3), C1)), "P02 2c, L")
ok(M == comb((-1, A1), (2, C1)), "P02 2c, M")
ok(alignes(A, B, K) and alignes(A1, B1, K), "P02 2b intersection")
ok(alignes(B, C, L) and alignes(B1, C1, L), "P02 2c intersection L")
ok(alignes(C, A, M) and alignes(C1, A1, M), "P02 2c intersection M")
ok(moins(L, K) == (-4, 2, 2), "P02 2d KL")
ok(moins(M, K) == (-6, 3, 3), "P02 2d KM")
ok(moins(M, K) == comb((F(3, 2), moins(L, K))), "P02 2d alignés")
# Version autonome : s et t de K, L, M
for s, t, x, y, nom in ((4, 2, 2, 3, "K"), (-1, F(-1, 3), 3, F(3, 2), "L"), (-2, -1, 2, F(3, 2), "M")):
    ok(s == x * t and 1 - s == y * (1 - t), f"P02 autonome 2, {nom}")
# 3
VAL = [F(2), F(3), F(3, 2), F(-1), F(-5, 2), F(1, 3), F(7)]
for a, b, c in itertools.permutations(VAL, 3):
    al, be, ga = (x / (1 - x) for x in (a, b, c))
    ok(al - be == (a - b) / ((1 - a) * (1 - b)) != 0, "P02 3a")
    A1, B1, C1 = comb((a, A)), comb((b, B)), comb((c, C))
    K = comb((al / (al - be), A), (-be / (al - be), B))
    L = comb((be / (be - ga), B), (-ga / (be - ga), C))
    M = comb((ga / (ga - al), C), (-al / (ga - al), A))
    ok(alignes(A, B, K), "P02 3b")
    ok(1 + al == 1 / (1 - a) == al / a and comb((al, A)) == comb((1 + al, A1)), "P02 3c")
    ok(comb((al - be, K)) == comb((1 + al, A1), (-(1 + be), B1)) and alignes(A1, B1, K), "P02 3c, (A'B')")
    ok(alignes(B, C, L) and alignes(B1, C1, L) and alignes(C, A, M) and alignes(C1, A1, M), "P02 3d, L et M")
    ok(comb((al - be, K), (be - ga, L), (ga - al, M)) == (0, 0, 0), "P02 3d somme")
    ok(comb((be - ga, moins(L, K)), (ga - al, moins(M, K))) == (0, 0, 0), "P02 3d")
    ok(alignes(K, L, M), "P02 3d alignés")
al, be, ga = (x / (1 - x) for x in (F(2), F(3), F(3, 2)))
ok((al, be, ga) == (-2, F(-3, 2), -3) and be - ga == F(3, 2) and ga - al == -1, "P02 3d contrôle")
# 4
for a, c in itertools.permutations(VAL, 2):
    al, ga = a / (1 - a), c / (1 - c)
    ok(moins(comb((a, B)), comb((a, A))) == comb((a, moins(B, A))), "P02 4a")
    L = comb((al / (al - ga), B), (-ga / (al - ga), C))
    M = comb((ga / (ga - al), C), (-al / (ga - al), A))
    ok(alignes(comb((a, B)), comb((c, C)), L) and alignes(comb((a, A)), comb((c, C)), M), "P02 4b, L et M")
    ok(comb((al - ga, moins(L, M))) == comb((al, moins(B, A))) and al != 0, "P02 4b")


# ---------- P02, figures
def proj(P):
    return P[:2]


def dist_droite(P, Q, R):
    """Distance de P à la droite (QR), dans le plan du dessin."""
    (x, y), (a, b), (c, d) = proj(P), proj(Q), proj(R)
    return abs((x - a) * (d - b) - (y - b) * (c - a)) / math.dist((a, b), (c, d))


def coll(P, Q, R):
    s, t = [y - x for x, y in zip(P, Q)], [y - x for x, y in zip(P, R)]
    return all(abs(s[i] * t[j] - s[j] * t[i]) < 1e-9 for i in range(len(P)) for j in range(i))


for S, rap in ((fig.ESP, fig.RAP_ESP), (fig.PLAN, fig.RAP_PLAN)):
    P = fig.config(S, rap)
    for x, y, z in (("A", "B", "K"), ("B", "C", "L"), ("C", "A", "M")):
        ok(coll(P[x], P[y], P[z]) and coll(P[x + "'"], P[y + "'"], P[z]), f"P02 figure, {z}")
    ok(coll(P["K"], P["L"], P["M"]), "P02 figure, alignement")
    ok(min(math.dist(proj(P[x]), proj(P[y])) for x, y in itertools.combinations(P, 2)) > 0.6, "P02 figure, points séparés")
P = fig.config(fig.PLAN, fig.RAP_PLAN)
ok((P["K"], P["L"], P["M"]) == ((2, 5), (4, 1), (5, -1)), "P02 figure plane, K, L, M du plan")


def det3(p, q, s):
    return sum(p[i] * (q[(i + 1) % 3] * s[(i + 2) % 3] - q[(i + 2) % 3] * s[(i + 1) % 3]) for i in range(3))


P = fig.config(fig.ESP, fig.RAP_ESP)
moinsf = lambda X, Y: tuple(x - y for x, y in zip(X, Y))
ok(abs(det3(P["A"], P["B"], P["C"])) > 1, "P02 figure, O hors du plan (ABC)")
ok(abs(det3(moinsf(P["B"], P["A"]), moinsf(P["C"], P["A"]), moinsf(P["A'"], P["A"]))) > 1, "P02 figure, deux plans différents")
# [AC] et [A'C'] derrière le rayon [OB'] : au croisement du dessin, leur profondeur est plus petite
for X, Z in (("A", "C"), ("A'", "C'")):
    (x1, y1, z1), (x2, y2, z2), (bx, by, bz) = P[X], P[Z], P["B"]
    t = (x1 * by - y1 * bx) / ((x1 - x2) * by - (y1 - y2) * bx)
    s = ((1 - t) * y1 + t * y2) / by
    ok(0 < t < 1 and 0 < s < fig.RAP_ESP[1] and (1 - t) * z1 + t * z2 < s * bz, f"P02 figure, tirets de [{X}{Z}]")
for d in ("md", "en"):
    for cle in ("P02-guided", "P02-autonomous"):
        for bloc in fig.blocs(d, cle):
            ok(not re.search(r"^[KLM] =|\bK, L\b", bloc, re.M), f"P02 énoncé sans K, L, M ({d}/{cle})")

# ---------- P03 : morceaux énumérés un par un
def morceaux(n, k):
    return sum(1 for m in itertools.product("01*", repeat=n) if m.count("*") == k)


ok([morceaux(2, k) for k in range(3)] == [4, 4, 1], "P03 1a")
ok([morceaux(3, k) for k in range(4)] == [8, 12, 6, 1], "P03 1b")
ok([morceaux(4, k) for k in range(5)] == [16, 32, 24, 8, 1], "P03 2a, 3a")
ok(all(sum(s in e for e in [(x, y) for x, y, _ in fig.ARETES]) == 4 for s in fig.SOMMETS), "P03 2b, 4 arêtes par sommet")
ok(16 * 4 == 64 and F(64, 2) == 32, "P03 2b")
ok(math.comb(4, 2) * 2**2 == 6 * 4 == 24 and math.comb(4, 3) * 2 == 8, "P03 3a")
ok(16 - 32 + 24 - 8 == 0 and 8 - 12 + 6 == 2, "P03 3b")
for n in range(1, 8):
    ok(all(morceaux(n, k) == math.comb(n, k) * 2 ** (n - k) for k in range(n + 1)), f"P03 4a, n = {n}")
    ok(sum(morceaux(n, k) for k in range(n + 1)) == 3**n, f"P03 4b, n = {n}")
ok(3**4 == 81 == 16 + 32 + 24 + 8 + 1, "P03 4b, n = 4")
ok(math.dist((1, 0, 2, -1), (3, 1, 0, -1)) == 3, "P03 outil 3")
for s in fig.SOMMETS:
    ok(math.isclose(math.dist(s, (0,) * 4), math.sqrt(sum(s))), "P03 5a, distance")
ok([sum(1 for s in fig.SOMMETS if sum(s) == k) for k in range(5)] == [math.comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1], "P03 5a, effectifs")
ok(4 + 6 + 4 + 1 == 15, "P03 autonome 3")
ok([n for n in range(1, 17) if math.isqrt(n) ** 2 == n] == [1, 4, 9, 16], "P03 5b")
# Outil 2, exemples
ok([s for s in fig.SOMMETS if (s[0], s[2], s[3]) == (1, 0, 1)] == [(1, 0, 0, 1), (1, 1, 0, 1)], "P03 outil 2, arête")
ok({s for s in fig.SOMMETS if (s[1], s[3]) == (0, 1)} == {(0, 0, 0, 1), (1, 0, 0, 1), (0, 0, 1, 1), (1, 0, 1, 1)}, "P03 outil 2, face")
# Dessin
I = fig.IMAGE
ok(len({(round(x, 6), round(y, 6)) for x, y in I.values()}) == 16, "P03 dessin, 16 images distinctes")
ecart = min(math.dist(x, y) for x, y in itertools.combinations(I.values(), 2))
ok(ecart > 1.2, f"P03 dessin, écart minimal {ecart}")


def dist_segment(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return math.dist(p, (a[0] + t * dx, a[1] + t * dy))


marge = min(dist_segment(I[s], I[x], I[y]) for s in fig.SOMMETS for x, y, _ in fig.ARETES if s not in (x, y))
ok(marge > 0.8, f"P03 dessin, aucun sommet sur une arête étrangère ({marge})")
ok(len(fig.ARETES) == 32 and all(sum(1 for *_, i in fig.ARETES if i == j) == 8 for j in range(4)), "P03 6b, 8 par couleur")
for x, y, i in fig.ARETES:
    ok(all(abs(I[y][j] - I[x][j] - fig.DIR[i][j]) < 1e-9 for j in (0, 1)), "P03 6b, vecteur de l'arête")
ok(I[1, 0, 1, 0] == fig.comb((1, fig.DIR[0]), (1, fig.DIR[2])), "P03 6a, M")
ok(I[1, 1, 0, 1] == fig.comb((1, fig.DIR[0]), (1, fig.DIR[1]), (1, fig.DIR[3])), "P03 6a, N")

print(f"✅ {nb} assertions passées")
