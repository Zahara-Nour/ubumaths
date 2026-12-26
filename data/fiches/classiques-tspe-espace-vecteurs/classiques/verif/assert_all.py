"""Vérification des résultats des corrigés — « Vecteurs de l'espace · Grands classiques » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes formules) : vecteurs en Fraction sur
des points quelconques non coplanaires, longueurs en flottants, figures comparées à verif/figures.py.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import importlib.util
import json
import random
import re
from fractions import Fraction as F
from itertools import combinations
from math import acos, degrees, isclose, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


# ── Vecteurs ────────────────────────────────────────────────────────────────
def v(p, q):
    return tuple(b - a for a, b in zip(p, q))


def k(c, u):
    return tuple(c * x for x in u)


def s(*us):
    return tuple(sum(c) for c in zip(*us))


def moy(*ps):
    return k(F(1, len(ps)), s(*ps))


def det(u, w, t):
    return (
        u[0] * (w[1] * t[2] - w[2] * t[1]) - u[1] * (w[0] * t[2] - w[2] * t[0]) + u[2] * (w[0] * t[1] - w[1] * t[0])
    )


def colin(u, w):
    return all(u[i] * w[j] == u[j] * w[i] for i, j in ((0, 1), (0, 2), (1, 2)))


def coplanaires(a, *ps):
    return all(det(v(a, p), v(a, q), v(a, r)) == 0 for p, q, r in combinations(ps, 3))


def lg(u):
    return sqrt(sum(float(x) ** 2 for x in u))


NUL = (0, 0, 0)

# ── Fichiers : au complet, même numérotation, mêmes formules en FR et EN, interdits, renvois ──
cles = [x["key"] for x in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04", "C05"], "plan : ordre des exercices")
ok((DIR / "generic.txt").read_text() == "", "generic.txt vide : aucune fonction")
noms = {f"{c}-{x}" for c in cles for x in ("guided", "autonomous")}
QUESTION = re.compile(r"^(\d\.|   [a-d]\.)", re.M)
INTERDITS = r"\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\lfloor|\d\{,\}\d|@|#|\[\[|<<|>>"
HORS_PROGRAMME = (
    r"produit scalaire|vecteur normal|équation de plan|paramétri|barycentre|orthogona"
    r"|dot product|scalar product|normal vector|equation of (?:a|the) plane|parametric|barycent"
)


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def formules(t):
    t = re.sub(r"```figure.*?```", "", t, flags=re.S)
    return sorted(re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", t, re.S))


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == noms, f"fichiers de {d}/")
for nom in sorted(noms):
    nums = [QUESTION.findall(lire(d, nom)) for d in DOSSIERS]
    ok(all(x == nums[0] for x in nums), f"{nom} : même numérotation partout")
    premier = sum(x[0] != " " for x in nums[0])
    ok(premier <= 6 if nom.endswith("guided") else 2 <= premier <= 4, f"{nom} : nombre de questions")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = formules(lire(fr, nom)), formules(lire(en, nom))
        ecart = [(x, a.count(x), b.count(x)) for x in set(a) | set(b) if a.count(x) != b.count(x)]
        ok(not ecart, f"{fr}/{nom} : formules différentes {ecart}")
    for d in DOSSIERS:
        t = lire(d, nom)
        ok(not re.search(INTERDITS, t), f"{d}/{nom} : {re.search(INTERDITS, t)}")
        ok(not re.search(HORS_PROGRAMME, t, re.I), f"{d}/{nom} : {re.search(HORS_PROGRAMME, t, re.I)}")
        texte = re.sub(r"```figure.*?```|\$\$.*?\$\$|\$[^$]+\$", "", t, flags=re.S)
        ok("[" not in texte and texte.count("$") == 0, f"{d}/{nom} : crochet ou dollar isolé")
        existants, courant = set(), ""
        for x in QUESTION.findall(t):
            courant = x[0] if x[0] != " " else courant
            existants.add((courant, "" if x[0] != " " else x.strip()[0]))
        for q, sq in re.findall(r"(?:questions?|to|à|et|and) (\d)\)(?: ([a-d])\))?", t):
            ok((q, sq) in existants, f"{d}/{nom} : renvoi {q}) {sq})")

spec = importlib.util.spec_from_file_location("figures", DIR / "verif" / "figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
for nom, blocs in figures.attendus().items():
    trouves = [
        "\n".join(ligne.removeprefix(m[1]) for ligne in m[0].split("\n"))
        for m in figures.MOTIF.finditer((DIR / f"{nom}.md").read_text())
    ]
    ok(trouves == blocs, f"{nom} : figures calculées")
    for b in blocs:
        coul = set(re.findall(r'(?:couleur|remplissage)="(\w+)"', b))
        ok(len(coul) <= 4, f"{nom} : 4 couleurs au plus")
CACHEES = {
    "tetraedre": {"BD"},
    "varignon": {"BD"},
    "cube": {"AB", "AD", "AE"},
    "pyramide": {"AB", "BC", "SB"},
}
for f, attendu in CACHEES.items():
    sol = getattr(figures, f)()
    ok({p + q for p, q in sol.aretes if sol.cache(p, q)} == attendu, f"figure {f} : arêtes cachées")
g = figures.varignon()
ok([a + b for a, b in ("IJ", "JK", "KL", "LI") if g.cache(a, b)] == ["JK", "LI"], "C02 figure : côtés cachés")
h = figures.cube("IJKLMNO")
ok([a + b for a, b in ("IJ", "JK", "KL", "LM", "MN", "NI") if h.cache(a, b)] == ["IJ", "KL", "MN"], "C03 figure : côtés cachés")
r = figures.cube()
ok(all(r.cache(*x) for x in ("BD", "DE", "BE", "AG")), "C04 figure : BDE et AG en tirets")
ok(not any(r.cache(*x) for x in ("CF", "FH", "CH")), "C04 figure : CFH en trait plein")
ok(not any(x in lire("md", "C04-guided").split("```")[1] for x in ("P =", "Q =")), "C04 énoncé : ni P ni Q")
ok("G =" not in lire("md", "C01-guided").split("```")[1], "C01 énoncé : pas de G")

# ── C01 et C02 : tétraèdres quelconques ─────────────────────────────────────
random.seed(1)


def points(nb):
    while True:
        ps = [tuple(F(random.randint(-9, 9)) for _ in range(3)) for _ in range(nb)]
        if det(v(ps[0], ps[1]), v(ps[0], ps[2]), v(ps[0], ps[3])):
            return ps


for _ in range(20):
    A, B, C, D = points(4)
    I = moy(C, D)
    A1 = s(B, k(F(2, 3), v(B, I)))
    ok(A1 == moy(B, C, D), "C01 : BA' = 2/3 BI, centre de gravité")
    ok(v(A1, B) == k(F(-2, 3), v(B, I)), "C01 : A'B")
    ok(s(v(A1, C), v(A1, D)) == k(2, v(A1, I)) == k(F(2, 3), v(B, I)), "C01 : A'C + A'D")
    ok(s(v(A1, B), v(A1, C), v(A1, D)) == NUL, "C01 : somme nulle")
    ok(v(A, A1) == k(F(1, 3), s(v(A, B), v(A, C), v(A, D))), "C01 : AA'")
    G = s(A, k(F(3, 4), v(A, A1)))
    ok(v(A, G) == k(F(1, 4), s(v(A, B), v(A, C), v(A, D))), "C01 : AG")
    ok(s(*(v(G, X) for X in (A, B, C, D))) == NUL, "C01 : somme nulle en G")
    P = points(4)[0]
    ok(s(*(v(P, X) for X in (A, B, C, D))) == k(4, v(P, G)), "C01 : 4 PG, unicité")
    B1, C1, D1 = moy(A, C, D), moy(A, B, D), moy(A, B, C)
    ok(all(s(X, k(F(3, 4), v(X, Y))) == G for X, Y in ((B, B1), (C, C1), (D, D1))), "C01 : quatre médianes")
    ok(not colin(v(A, B), v(A, A1)) and A1 != B, "C01 : A' hors de (AB)")
    ok(v(A, B1) == k(F(1, 3), s(v(A, C), v(A, D))), "C01 : AB'")
    for (X, X1), (Y, Y1) in combinations(((A, A1), (B, B1), (C, C1), (D, D1)), 2):
        ok(v(X1, Y1) == k(F(-1, 3), v(X, Y)), "C01 : arêtes du petit tétraèdre")
    ok(abs(det(v(A1, B1), v(A1, C1), v(A1, D1))) * 27 == abs(det(v(A, B), v(A, C), v(A, D))), "C01 : volume / 27")
    for X, X1 in ((A, A1), (B, B1), (C, C1), (D, D1)):
        ok(v(G, X1) == k(F(-1, 3), v(G, X)), "C01 : GA' = -1/3 GA")
    ok(moy(A1, B1, C1, D1) == G, "C01 : même point G")

    I, J, K, L, M, N = moy(A, B), moy(B, C), moy(C, D), moy(D, A), moy(A, C), moy(B, D)
    ok(v(I, J) == v(L, K) == k(F(1, 2), v(A, C)), "C02 : IJ = LK")
    ok(v(I, L) == k(F(1, 2), v(B, D)) and not colin(v(I, J), v(I, L)), "C02 : IL, non colinéaires")
    ok(coplanaires(I, J, K, L), "C02 : I, J, K, L coplanaires")
    ok(all(not coplanaires(I, J, K, X) for X in (A, B, C, D)), "C02 : aucun sommet dans le plan")
    ok(det(v(I, J), v(I, K), v(A, C)) == det(v(I, J), v(I, K), v(B, D)) == 0, "C02 : plan parallèle à (AC) et (BD)")
    ok(v(I, M) == v(N, K) == k(F(1, 2), v(B, C)), "C02 : IM = NK")
    ok(moy(I, K) == moy(J, L) == moy(M, N), "C02 : même milieu O")
ok(F(1, 27) == F(1, 3) ** 3 and F(3, 4) * F(1, 3) == F(1, 4), "C01 : 1/27, 1/4")

# C02 : tétraèdre régulier d'arête a = 6 (dans un cube d'arête a/√2)
a = 6.0
t = a / sqrt(2)
A, B, C, D = (0, 0, 0), (t, t, 0), (t, 0, t), (0, t, t)
ok(all(isclose(lg(v(X, Y)), a) for X, Y in combinations((A, B, C, D), 2)), "C02 : régulier")
mil = lambda X, Y: tuple((x + y) / 2 for x, y in zip(X, Y))  # noqa: E731
I, J, K, L = mil(A, B), mil(B, C), mil(C, D), mil(D, A)
ok(isclose(lg(v(A, K)), a * sqrt(3) / 2) and isclose(lg(v(B, K)), a * sqrt(3) / 2), "C02 : AK = BK")
ok(isclose(lg(v(B, L)), lg(v(C, L))), "C02 : BCL isocèle en L")
ok(isclose(lg(v(I, K)) ** 2, a * a / 2) and isclose(lg(v(J, L)) ** 2, a * a / 2), "C02 : IK² = JL² = a²/2")
ok(isclose(lg(v(I, K)), a * sqrt(2) / 2), "C02 : IK = a√2/2")
ok(isclose(lg(v(I, J)), a / 2) and isclose(lg(v(I, L)), a / 2), "C02 : côté a/2")
ok(isclose(lg(v(I, J)) * lg(v(J, K)), 9), "C02 : aire 9 cm²")
ok(F(3, 4) - F(1, 4) == F(1, 2) and 1 - F(1, 4) == F(3, 4), "C02 : Pythagore")

# ── C03 : hexagone ──────────────────────────────────────────────────────────
u = F(1, 2)
CUBE = dict(A=(0, 0, 0), B=(1, 0, 0), C=(1, 1, 0), D=(0, 1, 0), E=(0, 0, 1), F=(1, 0, 1), G=(1, 1, 1), H=(0, 1, 1))
SIX = dict(I=(1, u, 0), J=(u, 1, 0), K=(0, 1, u), L=(0, u, 1), M=(u, 0, 1), N=(1, 0, u))
for nom, ar in dict(I="BC", J="CD", K="DH", L="EH", M="EF", N="BF").items():
    ok(moy(CUBE[ar[0]], CUBE[ar[1]]) == SIX[nom], f"C03 : {nom}")
Z = {**CUBE, **SIX, "O": (u, u, u)}
w = lambda xy: v(Z[xy[0]], Z[xy[1]])  # noqa: E731
COORD = {
    "IJ": (-u, u, 0), "IK": (-1, u, u), "IL": (-1, 0, 1), "IM": (-u, -u, 1), "IN": (0, -u, u),
    "BD": (-1, 1, 0), "EB": (1, 0, -1), "OI": (u, 0, -u),
}  # fmt: skip
for x, c in COORD.items():
    ok(w(x) == c, f"C03 : {x}")
ok(not colin(w("IJ"), w("IK")), "C03 : I, J, K non alignés")
for x, (p, q) in dict(IL=(-2, 2), IM=(-3, 2), IN=(-2, 1)).items():
    ok(w(x) == s(k(p, w("IJ")), k(q, w("IK"))), f"C03 : {x} = {p} IJ + {q} IK")
ok(-u * -2 - 2 == -1 and u * -3 + 1 == -u and F(3, 2) - 2 == -u and u * -2 + u == -u, "C03 : systèmes")
FACES = dict(ABCD="IJ", CDHG="JK", ADHE="KL", EFGH="LM", ABFE="MN", BCGF="NI")
for face, cote in FACES.items():
    dans = {p for p in SIX if coplanaires(*(Z[x] for x in face), Z[p])}
    ok(dans == set(cote), f"C03 : {face} contient {cote}")
ok(not coplanaires(Z["A"], Z["B"], Z["C"], Z["K"]), "C03 : K hors de (ABC)")
ok(all(moy(Z[x], Z[y]) == Z["O"] for x, y in ("IL", "JM", "KN", "AG")), "C03 : O milieu")
MOITIES = dict(IJ="BD", JK="CH", KL="DE", LM="DB", MN="EB", NI="ED", OI="EB", OJ="ED", OK="BD")
for x, y in MOITIES.items():
    ok(w(x) == k(u, w(y)), f"C03 : {x} = 1/2 {y}")
hexa = "IJKLMN"
for i in range(6):
    p, q, r = hexa[i], hexa[(i + 1) % 6], hexa[(i + 2) % 6]
    ok(isclose(lg(w(p + q)), sqrt(2) / 2) and isclose(lg(w("O" + p)), sqrt(2) / 2), "C03 : longueurs c√2/2")
    e, f = w(q + p), w(q + r)
    ang = degrees(acos(float(sum(x * y for x, y in zip(e, f))) / lg(e) / lg(f)))
    ok(isclose(ang, 120), "C03 : angle de 120°")
aire = 6 * sqrt(3) / 4 * (sqrt(2) / 2) ** 2
ok(isclose(aire, 3 * sqrt(3) / 4) and f"{aire:.2f}" == "1.30" and aire > 1, "C03 : aire")
ok(isclose(16 * aire, 12 * sqrt(3)) and f"{16 * aire:.1f}" == "20.8", "C03 : aire pour c = 4")
# Un plan quelconque coupe au plus six arêtes du cube, une section a donc au plus six côtés
ARETES = [(p, q) for p, q in combinations(CUBE.values(), 2) if sum(x != y for x, y in zip(p, q)) == 1]
maxi = 0
for _ in range(3000):
    nor = [random.uniform(-1, 1) for _ in range(3)]
    c0 = sum(x * random.random() for x in nor)
    g = lambda p: sum(x * y for x, y in zip(nor, p)) - c0  # noqa: E731
    maxi = max(maxi, sum(g(p) * g(q) < 0 for p, q in ARETES))
ok(maxi == 6, "C03 : pas d'heptagone")

# ── C04 : diagonale, dans des parallélépipèdes quelconques puis le cube ─────
for essai in range(20):
    if essai:
        A, B, D, E = points(4)
    else:
        A, B, D, E = CUBE["A"], CUBE["B"], CUBE["D"], CUBE["E"]
    C, F_, H = s(B, v(A, D)), s(B, v(A, E)), s(D, v(A, E))
    G = s(C, v(A, E))
    ok(v(A, G) == s(v(A, B), v(A, D), v(A, E)), "C04 : AG")
    P, Q = s(A, k(F(1, 3), v(A, G))), s(G, k(F(1, 3), v(G, A)))
    ok(s(v(P, B), v(P, D), v(P, E)) == NUL, "C04 : P centre de gravité")
    ok(v(B, P) == k(F(1, 3), s(v(B, D), v(B, E))) and coplanaires(B, D, E, P), "C04 : P dans (BDE)")
    ok(not coplanaires(B, D, E, A) and not coplanaires(C, F_, H, G), "C04 : A et G hors des plans")
    ok((v(G, C), v(G, F_), v(G, H)) == (v(E, A), v(D, A), v(B, A)), "C04 : GC, GF, GH")
    ok(s(v(G, C), v(G, F_), v(G, H)) == v(G, A), "C04 : somme GA")
    ok(s(v(Q, C), v(Q, F_), v(Q, H)) == NUL and coplanaires(C, F_, H, Q), "C04 : Q")
    ok(v(A, P) == v(P, Q) == v(Q, G) == k(F(1, 3), v(A, G)), "C04 : trois parts égales")
    ok(v(F_, H) == v(B, D) and v(C, F_) == v(D, E) and not colin(v(B, D), v(D, E)), "C04 : plans parallèles")
    ok(not coplanaires(B, D, E, Q), "C04 : strictement")
    vol = abs(det(v(A, B), v(A, D), v(A, E)))
    ok(abs(det(v(A, B), v(A, D), v(A, E))) / F(6) == vol / F(6), "C04 : volume ABDE")
    ok(abs(det(v(G, C), v(G, F_), v(G, H))) / F(6) == vol / F(6), "C04 : volume GCFH")
ok(3**2 + 4**2 == 25 and 25 + 12**2 == 169 == 13**2 and f"{13 / 3:.1f}" == "4.3", "C04 : pavé")
P = (F(1, 3),) * 3
ok(isclose(lg(P), sqrt(3) / 3), "C04 : AP")
for x in "BDE":
    ok(isclose(lg(v(CUBE[x], P)), sqrt(6) / 3), "C04 : BP = DP = EP")
    ok(isclose(lg(P) ** 2 + lg(v(CUBE[x], P)) ** 2, 1), "C04 : triangle rectangle en P")
ok(all(isclose(lg(w(x)), sqrt(2)) for x in ("BD", "DE", "BE")), "C04 : BDE équilatéral")
ok(isclose(sqrt(3) / 2 * sqrt(2), sqrt(6) / 2) and isclose(2 / 3 * sqrt(6) / 2, sqrt(6) / 3), "C04 : hauteur")
ok(F(1, 3) * F(1, 2) == F(1, 6) and 1 - 2 * F(1, 6) == F(2, 3), "C04 : volumes")

# ── C05 : toit ──────────────────────────────────────────────────────────────
croix = figures.croix
for _ in range(20):
    # Deux plans contenant des droites parallèles (vecteur U) : leur intersection est dirigée par U
    O, U, X, Y = (tuple(F(x) for x in p) for p in points(4))
    n1, n2 = croix(U, X), croix(U, Y)
    if colin(n1, n2) or NUL in (n1, n2):
        continue
    ok(colin(croix(n1, n2), U), "C05 : théorème du toit")
    S, A, B, D = points(4)
    C = s(B, v(A, D))
    plan = lambda p, q, r: croix(v(p, q), v(p, r))  # noqa: E731
    ok(colin(croix(plan(S, A, B), plan(S, C, D)), v(A, B)), "C05 : (SAB) et (SCD)")
    ok(colin(croix(plan(S, A, D), plan(S, B, C)), v(A, D)), "C05 : (SAD) et (SBC)")
    M, N = s(S, k(F(1, 3), v(S, A))), s(S, k(F(1, 3), v(S, D)))
    ok(colin(croix(plan(B, C, M), plan(S, A, D)), v(A, D)), "C05 : (BCM) et (SAD)")
    ok(v(M, N) == k(F(1, 3), v(A, D)) == k(F(1, 3), v(B, C)), "C05 : MN = 1/3 AD = 1/3 BC")
    ok(coplanaires(B, C, M, N) and not coplanaires(S, A, D, B), "C05 : N dans (BCM), B hors de (SAD)")
    ok(not colin(v(B, M), v(C, N)), "C05 : trapèze, pas parallélogramme")
ok(F(6, 3) == 2, "C05 : MN = 2 cm")
S, A, B, C = points(4)
p1, p2, p3 = (croix(v(S, x), v(S, y)) for x, y in ((A, B), (B, C), (A, C)))
ok(det(p1, p2, p3) != 0, "C05 : faces d'un tétraèdre, un seul point commun")
W = v(S, C)
q1, q2, q3 = (croix(v(x, y), W) for x, y in ((A, B), (B, S), (S, A)))
ok(all(colin(croix(x, y), W) for x, y in ((q1, q2), (q2, q3), (q1, q3))), "C05 : prisme, arêtes parallèles")

print(f"{n_ok} assertions vérifiées")
