"""Vérification des résultats des corrigés — « Géométrie repérée · Grands classiques » (1re spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Le programme Python est LU dans les corrigés et exécuté ; celui à trous de l'énoncé
est complété par celui du corrigé (même squelette, vérifié ligne à ligne).
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-geometrie-reperee/classiques/verif/assert_all.py
"""

import importlib.util
import json
import re
import textwrap
from collections import Counter
from math import gcd
from pathlib import Path

import sympy as sp

DIR = Path(__file__).resolve().parent.parent
n = 0
Q = sp.Rational
rac = sp.sqrt
x, y, t, k, u, r, m = sp.symbols("x y t k u r m", real=True)
a, b, c, x0, y0 = sp.symbols("a b c x0 y0", real=True)
p, q = sp.symbols("p q", positive=True)


def ok(cond, label):
    global n
    assert bool(cond), label
    n += 1


def nul(expr, label):
    ok(sp.simplify(sp.expand(expr)) == 0, label)


def d2(M, N):
    return (M[0] - N[0]) ** 2 + (M[1] - N[1]) ** 2


def mil(M, N):
    return ((M[0] + N[0]) / sp.Integer(2), (M[1] + N[1]) / sp.Integer(2))


def vec(M, N):
    return (N[0] - M[0], N[1] - M[1])


def ps(v, w):
    return v[0] * w[0] + v[1] * w[1]


def pt(*coord):
    return tuple(sp.sympify(v) for v in coord)


def programmes(dossier, nom):
    texte = (DIR / dossier / f"{nom}.md").read_text()
    return [textwrap.dedent(z) for z in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", texte, re.S | re.M)]


def meme_squelette(trous, complet):
    """Le programme à trous, trous remplis, est bien celui du corrigé."""
    g, h = trous.splitlines(), complet.splitlines()
    return len(g) == len(h) and all(
        re.fullmatch(".+".join(re.escape(z) for z in re.split(r"\.{3,}", v)), w) if "..." in v else v == w
        for v, w in zip(g, h)
    )


# ── Fichiers : FR et EN au complet, mêmes programmes, mêmes formules ────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04", "C05"], "plan : cinq exercices")
attendus = {f"{cle}-{v}" for cle in cles for v in ("guided", "autonomous")}
for dossier in ("md", "sol", "en", "sol-en"):
    ok({z.stem for z in (DIR / dossier).glob("*.md")} == attendus, f"fichiers de {dossier}/")


def formules(dossier, nom):
    """Toutes les formules (en ligne et centrées), sauf ~x~ et ~y~ : « x-axis » en anglais seulement."""
    texte = (DIR / dossier / f"{nom}.md").read_text()
    texte = re.sub(r"```.*?```", "", texte, flags=re.S).replace(r"\text{ and }", r"\text{ et }")
    centrees = re.findall(r"\$\$[^\n]*\$\$", texte)
    texte = re.sub(r"\$\$[^\n]*\$\$", "", texte)
    ligne = [z for z in re.findall(r"~[^~\n]+~|\$[^$\n]+\$", texte) if z not in ("~x~", "~y~")]
    return centrees, Counter(ligne)


def numeros(dossier, nom):
    return re.findall(r"^(\d+\.| {3}[a-e]\.)", (DIR / dossier / f"{nom}.md").read_text(), re.M)


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(programmes(fr, nom) == programmes(en, nom), f"{nom} programmes {fr} = {en}")
        ok(formules(fr, nom) == formules(en, nom), f"{nom} formules {fr} = {en}")
        ok(numeros(fr, nom) == numeros(en, nom), f"{nom} numérotation {fr} = {en}")
    ok(numeros("md", nom) == numeros("sol", nom), f"{nom} numérotation énoncé = corrigé")

# ── Figures : les blocs des fichiers sont ceux de figures.py ────────────────
spec = importlib.util.spec_from_file_location("figures", DIR / "verif/figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
for dossier, dossier_en in (("md", "en"), ("sol", "sol-en")):
    for nom in sorted(attendus):
        attendues = figures.FIGURES.get((dossier, nom), ())
        for z, en in ((dossier, False), (dossier_en, True)):
            texte = (DIR / z / f"{nom}.md").read_text()
            blocs = [textwrap.dedent(v) for v in re.findall(r"^( *```figure\n.*?^ *```)$", texte, re.S | re.M)]
            ok(blocs == [f(en=en) for f in attendues], f"{nom} figures de {z}/")

# ── C01 le cercle d'Apollonius ──────────────────────────────────────────────
A, B, M = pt(0, 0), pt(6, 0), (x, y)
ok({v for v in sp.solve(2 * (x - 6) - x, x) + sp.solve(-2 * (x - 6) - x, x)} == {12, 4}, "C01 points de l'axe")
for v in (4, 12):
    ok(abs(v) == 2 * abs(v - 6), f"C01 |x| = 2|x-6|, x={v}")
K = pt(8, 4)
ok(d2(K, A) == 80 and d2(K, B) == 20 and rac(80) == 2 * rac(20), "C01 K convient")
F = x**2 + y**2 - 16 * x + 48
nul(4 * d2(M, B) - d2(M, A) - (3 * x**2 + 3 * y**2 - 48 * x + 144), "C01 développement")
nul(d2(M, A) - 4 * d2(M, B) + 3 * F, "C01 MA²-4MB² = -3(…)")
nul(F - ((x - 8) ** 2 + y**2 - 16), "C01 forme canonique")
for v in (pt(4, 0), pt(12, 0), K):
    ok(F.subs({x: v[0], y: v[1]}) == 0, f"C01 {v} sur le cercle")
Om, P, S = pt(8, 0), pt(9, 3), pt(6, 4)
ok(d2(Om, P) == 10 < 16 and d2(Om, S) == 20 > 16, "C01 ΩP, ΩQ")
ok(d2(P, A) > 4 * d2(P, B) and d2(S, A) < 4 * d2(S, B), "C01 ports P et Q")
nul((d2(M, A) - d2(M, B)) - 12 * (x - 3), "C01 k=1 : x=3")
nul(k**2 * d2(M, B) - d2(M, A) - ((k**2 - 1) * (x**2 + y**2) - 12 * k**2 * x + 36 * k**2), "C01 k quelconque")
uk = 6 * k**2 / (k**2 - 1)
nul(
    ((k**2 - 1) * (x**2 + y**2) - 12 * k**2 * x + 36 * k**2) / (k**2 - 1)
    - (x**2 + y**2 - 12 * k**2 / (k**2 - 1) * x + 36 * k**2 / (k**2 - 1)),
    "C01 équation divisée",
)
nul(uk**2 - 36 * k**2 / (k**2 - 1) - 36 * k**2 / (k**2 - 1) ** 2, "C01 rayon au carré")
nul(36 * k**4 - 36 * k**2 * (k**2 - 1) - 36 * k**2, "C01 numérateur")
ok(uk.subs(k, 2) == 8 and Q(6 * 2, 3) == 4 and Q(24, 3) == 8, "C01 contrôle k=2")
for v in (Q(1, 2), Q(1, 3), 3):
    ray = 6 * v / abs(v**2 - 1)
    haut = (uk.subs(k, v), ray)
    ok(d2(haut, A) == v**2 * d2(haut, B), f"C01 sommet du cercle, k={v}")

# ── C02 l'échelle qui glisse ────────────────────────────────────────────────
A, B, O = (a, sp.Integer(0)), (sp.Integer(0), b), pt(0, 0)
nul(d2(A, B) - (a**2 + b**2), "C02 AB²")
for pied, haut in ((3, 4), (4, 3), (5, 0)):
    ok(rac(25 - pied**2) == haut, f"C02 pied à {pied} m")
ok((4 - 3, 3 - 0) == (1, 3), "C02 descentes 1 m puis 3 m")
M2 = mil(A, B)
nul(d2(O, M2) - (a**2 + b**2) / 4, "C02 OM²")
ok(rac(Q(25, 4)) == Q(5, 2), "C02 OM = 5/2")
nul(d2((2 * x, 0), (0, 2 * y)) - 4 * (x**2 + y**2), "C02 réciproque AB²")
ok(4 * Q(25, 4) == 25 and mil((2 * x, 0), (0, 2 * y)) == (x, y), "C02 réciproque milieu")
P = (a + vec(A, B)[0] / 5, vec(A, B)[1] / 5)
nul(P[0] - 4 * a / 5, "C02 x_P")
nul(P[1] - b / 5, "C02 y_P")
nul(d2(A, P) * 25 - d2(A, B), "C02 AP = AB/5")
nul(P[0] ** 2 / 16 + P[1] ** 2 - (a**2 + b**2) / 25, "C02 équation de P")
nul((5 * x / 4) ** 2 + (5 * y) ** 2 - 25 * (x**2 / 16 + y**2), "C02 réciproque P")
nul(P[0].subs(a, 5 * x / 4) - x, "C02 réciproque x")
nul(P[1].subs(b, 5 * y) - y, "C02 réciproque y")
ok(tuple(v.subs({a: 0, b: 5}) for v in P) == (0, 1), "C02 échelle verticale")
ok(tuple(v.subs({a: 5, b: 0}) for v in P) == (4, 0), "C02 échelle au sol")
nul((x / 4) ** 2 + y**2 - (x**2 / 16 + y**2), "C02 S sur le cercle de rayon 1")
ok(tuple(v.subs({a: 3, b: 4}) for v in M2 + P) == (Q(3, 2), 2, Q(12, 5), Q(4, 5)), "C02 figure du corrigé : M et P")

# ── C03 les triplets pythagoriciens ─────────────────────────────────────────
ok((Q(6, 10), Q(8, 10)) == (Q(3, 5), Q(4, 5)), "C03 même point")
nul(x**2 + (t * (x + 1)) ** 2 - 1 - (x + 1) * (x - 1 + t**2 * (x + 1)), "C03 factorisation")
xt, yt = (1 - t**2) / (1 + t**2), 2 * t / (1 + t**2)
nul(xt - 1 + t**2 * (xt + 1), "C03 abscisse de M_t")
nul(xt + 1 - 2 / (1 + t**2), "C03 x+1")
nul(t * (xt + 1) - yt, "C03 ordonnée de M_t")
nul(xt**2 + yt**2 - 1, "C03 M_t sur le cercle")
for v, tri in ((Q(1, 2), (3, 4, 5)), (Q(2, 3), (5, 12, 13)), (Q(1, 4), (15, 8, 17))):
    ok((xt.subs(t, v), yt.subs(t, v)) == (Q(tri[0], tri[2]), Q(tri[1], tri[2])), f"C03 M_t, t={v}")
    ok(tri[0] ** 2 + tri[1] ** 2 == tri[2] ** 2, f"C03 triplet {tri}")
nul((q**2 - p**2) ** 2 + (2 * p * q) ** 2 - (q**2 + p**2) ** 2, "C03 identité")
nul(xt.subs(t, p / q) - (q**2 - p**2) / (q**2 + p**2), "C03 x, t=p/q")
nul(yt.subs(t, p / q) - 2 * p * q / (q**2 + p**2), "C03 y, t=p/q")
ok(len({(xt.subs(t, Q(1, j)), yt.subs(t, Q(1, j))) for j in range(2, 40)}) == 38, "C03 points tous différents")
quatre = [(3, 4, 5), (8, 6, 10), (5, 12, 13), (15, 8, 17), (12, 16, 20), (7, 24, 25)]
for nom in ("C03-guided", "C03-autonomous"):
    (prog,) = programmes("sol", nom)
    espace = {}
    exec(prog, espace)
    ok(espace["triplets"](4) == quatre, f"{nom} triplets(4)")
    grands = espace["triplets"](20)
    ok(len(grands) == 190 and all(v**2 + w**2 == z**2 and v > 0 for v, w, z in grands), f"{nom} triplets(20)")
    texte = (DIR / "sol" / f"{nom}.md").read_text()
    ok(all(f"({v}\\,;{w}\\,;{z})" in texte for v, w, z in quatre), f"{nom} liste écrite")
ok(meme_squelette(programmes("md", "C03-guided")[0], programmes("sol", "C03-guided")[0]), "C03 programme à trous complété")
nul((b / c) / (a / c + 1) - b / (a + c), "C03 t = b/(a+c)")
for v in range(1, 121):
    for w in range(1, 121):
        z = sp.integer_nthroot(v * v + w * w, 2)
        if z[1]:
            f = Q(w, v + z[0])
            pp, qq = f.p, f.q
            ratio = Q(z[0], qq**2 + pp**2)
            assert 0 < f < 1 and (v, w) == (ratio * (qq**2 - pp**2), ratio * 2 * pp * qq), (v, w)
ok(True, "C03 tout triplet (a, b ≤ 120) est proportionnel à un triplet de la formule")
for tri, num, (pp, qq) in (((21, 20, 29), 50, (2, 5)), ((119, 120, 169), 288, (5, 12))):
    ok(tri[0] + tri[2] == num and Q(tri[1], num) == Q(pp, qq) and gcd(pp, qq) == 1, f"C03 t pour {tri}")
    ok((qq**2 - pp**2, 2 * pp * qq, qq**2 + pp**2) == tri, f"C03 p, q pour {tri}")

# ── C04 distance d'un point à une droite ────────────────────────────────────
d = 3 * x + 4 * y - 10
A = pt(5, 5)
nul(d.subs({x: 5 - 3 * k, y: 5 - 4 * k}) - (25 - 25 * k), "C04 25-25k")
H = pt(2, 1)
ok(d.subs({x: 2, y: 1}) == 0 and d2(A, H) == 25, "C04 H(2;1), AH=5")
Md = (2 + 4 * r, 1 - 3 * r)
nul(d.subs({x: Md[0], y: Md[1]}), "C04 point courant de d")
nul(d2(A, Md) - d2(A, H) - d2(H, Md), "C04 AM² = AH² + HM²")
kg = (a * x0 + b * y0 + c) / (a**2 + b**2)
Hg = (x0 - kg * a, y0 - kg * b)
nul(a * Hg[0] + b * Hg[1] + c, "C04 H sur d, cas général")
nul(d2((x0, y0), Hg) - (a * x0 + b * y0 + c) ** 2 / (a**2 + b**2), "C04 AH²")


def dist(co, N):
    return abs(co[0] * N[0] + co[1] * N[1] + co[2]) / rac(co[0] ** 2 + co[1] ** 2)


ok(dist((3, 4, -10), A) == 5 and 15 + 20 - 10 == 25, "C04 formule sur l'exemple")
for h, attendu in ((4, 0), (3, 1), (2, 2)):
    ok(len(sp.solveset(x**2 - (9 - h**2), x, sp.S.Reals)) == attendu, f"C04 points communs, R=3, h={h}")
nul(dist((m, -1, 5), pt(0, 0)) - 5 / rac(m**2 + 1), "C04 distance de O à y=mx+5")
ok(set(sp.solve(9 * (m**2 + 1) - 25, m)) == {Q(4, 3), Q(-4, 3)}, "C04 m = ±4/3")
ok(dist((1, 0, 0), pt(0, 0)) == 0, "C04 x=0 passe par O")
for v in (Q(4, 3), Q(-4, 3)):
    ok(dist((v, -1, 5), pt(0, 0)) == 3, f"C04 tangente m={v}")
    N = pt(-v * Q(9, 5), Q(9, 5))
    ok(d2(N, pt(0, 0)) == 9 and v * N[0] + 5 == N[1], f"C04 figure : point de contact, m={v}")
nul(d - 5 * y - (3 * x - y - 10), "C04 première droite")
nul(d + 5 * y - (3 * x + 9 * y - 10), "C04 seconde droite")
nul(d**2 - 25 * y**2 - (3 * x - y - 10) * (3 * x + 9 * y - 10), "C04 ensemble = réunion des deux droites")
ok(3 * 3 + (-1) * 9 == 0, "C04 perpendiculaires")
ok(sp.solve([3 * x - y - 10, 3 * x + 9 * y - 10], [x, y]) == {x: Q(10, 3), y: 0}, "C04 I(10/3;0)")
ok(d.subs({x: Q(10, 3), y: 0}) == 0, "C04 I sur d")

# ── C05 le cercle des neuf points, exemple ──────────────────────────────────
A, B, C, O = pt(0, 6), pt(-2, 0), pt(6, 0), pt(0, 0)
A1, B1, C1 = mil(B, C), mil(A, C), mil(A, B)
ok((A1, B1, C1) == (pt(2, 0), pt(3, 3), pt(-1, 3)), "C05 milieux")
mm, nn, pp = sp.symbols("mm nn pp")
eqs = [M[0] ** 2 + M[1] ** 2 + mm * M[0] + nn * M[1] + pp for M in (A1, B1, C1)]
ok(eqs == [4 + 2 * mm + pp, 18 + 3 * mm + 3 * nn + pp, 10 - mm + 3 * nn + pp], "C05 système")
nul(eqs[1] - eqs[2] - (8 + 4 * mm), "C05 soustraction")
ok(sp.solve(eqs, [mm, nn, pp]) == {mm: -2, nn: -4, pp: 0}, "C05 m, n, p")
E = x**2 + y**2 - 2 * x - 4 * y
nul(E - ((x - 1) ** 2 + (y - 2) ** 2 - 5), "C05 centre et rayon")


def sur(eq, M):
    return sp.simplify(eq.subs({x: M[0], y: M[1]}, simultaneous=True)) == 0


AC, AB = x + y - 6, 3 * x - y + 6
ok(sur(AC, A) and sur(AC, C) and sur(AB, A) and sur(AB, B), "C05 (AC) et (AB)")
hB, hC = x + 2 - y, x + 3 * y - 6
ok(sur(hB, B) and sur(hC, C), "C05 hauteurs passent par B et C")
ok(ps((1, 1), vec(A, C)) == 0 and ps((3, -1), vec(A, B)) == 0, "C05 hauteurs perpendiculaires aux côtés")
ok(vec(A, B) == (-2, -6), "C05 vecteur AB")
K, L, H = pt(2, 4), pt(Q(-6, 5), Q(12, 5)), pt(0, 2)
sol = sp.solve([AC, hB], [x, y])
ok((sol[x], sol[y]) == K, "C05 K")
sol = sp.solve([AB, hC], [x, y])
ok((sol[x], sol[y]) == L, "C05 L")
nul((x + 3 * (3 * x + 6) - 6) - (10 * x + 12), "C05 10x+12")
ok(sur(hB, H) and sur(hC, H) and H[0] == 0, "C05 H sur les trois hauteurs")
U, V, W = mil(H, A), mil(H, B), mil(H, C)
ok((U, V, W) == (pt(0, 4), pt(-1, 1), pt(3, 1)), "C05 U, V, W")
for nom, M in zip("O K L U V W A' B' C'".split(), (O, K, L, U, V, W, A1, B1, C1)):
    ok(sur(E, M), f"C05 {nom} sur le cercle")
ok(len({O, K, L, U, V, W, A1, B1, C1}) == 9, "C05 neuf points distincts")
ok(Q(36, 25) + Q(144, 25) == Q(180, 25) == Q(36, 5) and Q(48, 5) - Q(12, 5) == Q(36, 5), "C05 calcul pour L")
J = pt(2, 2)
ok(d2(J, A) == d2(J, B) == d2(J, C) == 20 and rac(20) == 2 * rac(5), "C05 cercle circonscrit")
ok(mil(H, J) == (1, 2), "C05 N milieu de [HJ]")

# ── C05 cas général ─────────────────────────────────────────────────────────
A, B, C = (sp.Integer(0), a), (b, sp.Integer(0)), (c, sp.Integer(0))
H = (sp.Integer(0), -b * c / a)
nul(ps(vec(B, H), vec(A, C)), "C05g BH ⟂ AC")
nul(ps(vec(C, H), vec(A, B)), "C05g CH ⟂ AB")
Eg = x**2 + y**2 - (b + c) / 2 * x - (a**2 - b * c) / (2 * a) * y
A1, B1, C1 = mil(B, C), mil(A, C), mil(A, B)
U, V, W = mil(H, A), mil(H, B), mil(H, C)
nul(U[1] - (a**2 - b * c) / (2 * a), "C05g ordonnée de U")
nul(V[1] + b * c / (2 * a), "C05g ordonnée de V")
for nom, M in zip("O A' B' C' U V W".split(), (O, A1, B1, C1, U, V, W)):
    ok(sur(Eg, M), f"C05g {nom} sur E")
nul(Eg - Eg.subs({b: c, c: b}, simultaneous=True), "C05g E inchangé quand on échange b et c")
nul(c**2 / 4 + a**2 / 4 - (b + c) * c / 4 - (a**2 - b * c) / 4, "C05g calcul écrit pour B'")
nul(
    (b**2 - b**2 - b * c) / 4 + (b**2 * c**2 + a**2 * b * c - b**2 * c**2) / (4 * a**2),
    "C05g calcul écrit pour V",
)
N = ((b + c) / 4, (a**2 - b * c) / (4 * a))
nul(Eg - (d2((x, y), N) - d2(O, N)), "C05g centre N, passe par O")
for nom, seg in (("B'V", (B1, V)), ("C'W", (C1, W))):
    Z = mil(*seg)
    nul(Z[0] - N[0], f"C05g milieu de [{nom}], abscisse")
    nul(Z[1] - N[1], f"C05g milieu de [{nom}], ordonnée")
s = sp.symbols("s", real=True)
for nom, sommet, (R1, R2), (Z1, Z2) in (("K", B, (A, C), (B1, V)), ("L", C, (A, B), (C1, W))):
    dirr = vec(R1, R2)
    coef = sp.solve(ps(vec(sommet, (R1[0] + s * dirr[0], R1[1] + s * dirr[1])), dirr), s)[0]
    pied = (R1[0] + coef * dirr[0], R1[1] + coef * dirr[1])
    nul(ps(vec(pied, Z1), vec(pied, Z2)), f"C05g angle droit en {nom}")
    ok(sur(Eg, pied), f"C05g {nom} sur E")
nul(Eg.subs({a: 6, b: -2, c: 6}) - E, "C05g contrôle : cercle de l'exemple")

print(f"✅ {n} assertions")
