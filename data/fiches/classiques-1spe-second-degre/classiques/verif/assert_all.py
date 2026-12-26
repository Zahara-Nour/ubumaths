"""Vérification des résultats des corrigés — « Second degré · Grands classiques » (1re spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les formules et les blocs de figure sont comparés entre le français et l'anglais.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-second-degre/classiques/verif/assert_all.py
"""

import json
import re
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

DIR = Path(__file__).resolve().parent.parent
n = 0
Q = sp.Rational
x, y, t, d, r, m, X, N = sp.symbols("x y t d r m X n", real=True)
a, b, c, s, p = sp.symbols("a b c s p", real=True)


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def nul(expr, label):
    ok(sp.simplify(sp.expand(expr)) == 0, label)


def racines(expr, var, attendu, label):
    """Solutions RÉELLES exactes de expr = 0."""
    trouve = set(sp.solveset(expr, var, sp.S.Reals))
    ok(trouve == set(map(sp.sympify, attendu)), f"{label} : {trouve}")


def disc(expr, var, attendu, label):
    ok(sp.discriminant(sp.expand(expr), var) == attendu, label)


# ── Fichiers : FR et EN au complet, mêmes formules, mêmes figures ───────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(sorted(cles) == [f"C0{i}" for i in range(1, 8)], "plan : C01 à C07")
AUTONOMES = {"C01", "C03", "C06", "C07"}
attendus = {f"{k}-guided" for k in cles} | {f"{k}-autonomous" for k in AUTONOMES}
for dossier in ("md", "sol", "en", "sol-en"):
    ok({f.stem for f in (DIR / dossier).glob("*.md")} == attendus, f"fichiers de {dossier}/")

BLOC = re.compile(r"^ *```(?:figure|courbe)\n.*?^ *```", re.S | re.M)


def figures(texte):
    return [re.sub(r"description: .*", "", f) for f in BLOC.findall(texte)]


def formules(texte):
    texte = BLOC.sub("", texte)
    trouve = re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", texte, re.S)
    trouve = [re.sub(r"\\text\{ (ou|or|et|and) \}", "", f) for f in trouve]
    return sorted(f for f in trouve if f not in ("~x~", "~y~"))  # « x-coordinate » : anglais seul


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        tfr, ten = ((DIR / dos / f"{nom}.md").read_text() for dos in (fr, en))
        ok(figures(tfr) == figures(ten), f"{nom} figures {fr} = {en}")
        ok(formules(tfr) == formules(ten), f"{nom} formules {fr} = {en}")


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


# ── C03 somme et produit ────────────────────────────────────────────────────
nul((7 + d) * (7 - d) - (49 - d**2), "C03 aire 49-d²")
ok([z for z in sp.solve(49 - d**2 - 48, d) if z >= 0] == [1], "C03 d=1")
ok(8 + 6 == 14 and 8 * 6 == 48, "C03 côtés 8 et 6")
nul((t - x) * (t - y) - (t**2 - (x + y) * t + x * y), "C03 (t-x)(t-y)")
t1, t2 = ((s - e * sp.sqrt(s**2 - 4 * p)) / 2 for e in (1, -1))
nul(t1 + t2 - s, "C03 somme s")
nul(t1 * t2 - p, "C03 produit p")
nul(sp.discriminant(t**2 - s * t + p, t) - (s**2 - 4 * p), "C03 Δ=s²-4p")
nul((s / 2) ** 2 - s**2 / 4, "C03 racine double s/2, produit s²/4")
ok((17**2, 13**2) == (289, 169) and F(289 - 169, 2) == 60, "C03 xy=60")
disc(t**2 - 17 * t + 60, t, 49, "C03 Δ=49")
racines(t**2 - 17 * t + 60, t, {5, 12}, "C03 côtés 12 et 5")
ok(12**2 + 5**2 == 169 and 2 * (12 + 5) == 34, "C03 réciproque")
disc(t**2 - 10 * t + 40, t, -60, "C03 Δ=-60")
racines(t**2 - 10 * t + 40, t, set(), "C03 pas de couple 10, 40")
ok(10**2 == 100 < 160 == 4 * 40, "C03 s²<4p")
disc(t**2 - 14 * t + 48, t, 4, "C03 autonome Δ=4")
racines(t**2 - 14 * t + 48, t, {6, 8}, "C03 autonome 6 et 8")
ok(all(F(i, 7) * (10 - F(i, 7)) <= 25 for i in range(71)) and 5 * 5 == 25, "C03 aire maximale : carré")

# ── C02 Al-Khwârizmî ────────────────────────────────────────────────────────
nul(x**2 + 2 * 5 * x - (x**2 + 10 * x), "C02 aire colorée")
ok(5**2 == 25 and 39 + 25 == 64 == 8**2, "C02 coin 25, grand carré 64")
racines(x**2 + 10 * x - 39, x, {3, -13}, "C02 3 et -13")
ok(55 + 9 == 64 and 3**2 == 9, "C02 grand carré, 2e équation")
racines(x**2 + 6 * x - 55, x, {5, -11}, "C02 5 et -11")
bp, cp = sp.symbols("b c", positive=True)
nul((x + b / 2) ** 2 - (c + b**2 / 4) - (x**2 + b * x - c), "C02 cas général")
sol = sp.sqrt(cp + bp**2 / 4) - bp / 2
nul(sol**2 + bp * sol - cp, "C02 √(c+b²/4)-b/2 est solution")
nul(sp.discriminant(x**2 + bp * x - cp, x) - (bp**2 + 4 * cp), "C02 Δ=b²+4c")
nul(sol - (-bp + sp.sqrt(bp**2 + 4 * cp)) / 2, "C02 formule du cours")
for vb in range(1, 8):
    for vc in range(1, 8):
        z = sp.solve(x**2 + vb * x - vc, x)
        ok(sum(1 for w in z if w > 0) == 1 and len(z) == 2, f"C02 une seule positive ({vb}, {vc})")
nul(x**2 - 10 * x + 21 - ((x - 5) ** 2 - 4), "C02 forme canonique")
racines(x**2 + 21 - 10 * x, x, {3, 7}, "C02 3 et 7")

# ── C04 Bhaskara ────────────────────────────────────────────────────────────


def essaim(v):
    return sp.sqrt(sp.sympify(v) / 2) + Q(8, 9) * v + 2 - v


nul(9 * (x + Q(8, 9) * 2 * x**2 + 2 - 2 * x**2) + (2 * x**2 - 9 * x - 18), "C04 2x²-9x-18")
nul(Q(8, 9) * 2 * x**2 - Q(16, 9) * x**2, "C04 16/9 x²")
disc(2 * x**2 - 9 * x - 18, x, 225, "C04 Δ=225")
racines(2 * x**2 - 9 * x - 18, x, {6, Q(-3, 2)}, "C04 x=6 ou -3/2")
ok(2 * 6**2 == 72 and essaim(72) == 0, "C04 n=72")
ok(sp.sqrt(36) == 6 and Q(8, 9) * 72 == 64 and 6 + 64 + 2 == 72, "C04 vérification")
nul((N / 9 - 2) ** 2 - (N**2 / 81 - 4 * N / 9 + 4), "C04 carré développé")
nul(162 * ((N / 9 - 2) ** 2 - N / 2) - (2 * N**2 - 153 * N + 648), "C04 2n²-153n+648")
nul(162 * (N / 9 - 2) ** 2 - (2 * N**2 - 72 * N + 648), "C04 membre de droite × 162")
ok(153**2 == 23409 and 4 * 2 * 648 == 5184 and 23409 - 5184 == 18225 == 135**2, "C04 Δ=135²")
racines(2 * N**2 - 153 * N + 648, N, {72, Q(9, 2)}, "C04 72 et 9/2")
ok(sp.sqrt(Q(9, 4)) == Q(3, 2) and Q(9, 2) / 9 - 2 == Q(-3, 2), "C04 9/2 : 3/2 et -3/2")
ok(essaim(Q(9, 2)) != 0, "C04 9/2 rejetée")
nul(64 * ((N / 8) ** 2 + 12 - N) - (N**2 - 64 * N + 768), "C04 singes")
ok(64**2 == 4096 and 4 * 768 == 3072 and 4096 - 3072 == 1024 == 32**2, "C04 Δ=32²")
racines(N**2 - 64 * N + 768, N, {16, 48}, "C04 16 ou 48")
ok((16 // 8) ** 2 + 12 == 16 and (48 // 8) ** 2 + 12 == 48, "C04 les deux conviennent")

# ── C01 rectangle d'or ──────────────────────────────────────────────────────
phi = (1 + sp.sqrt(5)) / 2
nul((x * (x - 1) - 1) - (x**2 - x - 1), "C01 x²-x-1")
disc(x**2 - x - 1, x, 5, "C01 Δ=5")
racines(x**2 - x - 1, x, {phi, (1 - sp.sqrt(5)) / 2}, "C01 solutions")
ok((1 - sp.sqrt(5)) / 2 < 0 and 1 < phi < 2, "C01 1<φ<2")
ok(f"{float(phi):.3f}" == "1.618", "C01 φ≈1.618")


def rapport(u, v):
    return max(u, v) / min(u, v)


ok(sp.simplify(rapport(phi, sp.Integer(1)) - rapport(sp.Integer(1), phi - 1)) == 0, "C01 même forme")
ok(all(rapport(F(k, 10) - 1, F(1)) == F(k, 10) - 1 != F(k, 10) for k in range(20, 60)), "C01 x>=2 : pas d'or")
nul(phi**2 - phi - 1, "C01 φ²=φ+1")
nul(sp.radsimp(1 / phi) - (phi - 1), "C01 1/φ=φ-1")
nul(phi**3 - (2 * phi + 1), "C01 φ³=2φ+1")
nul(phi**4 - (3 * phi + 2), "C01 φ⁴=3φ+2")
pA, pB, pC, pM = sp.Point(0, 0), sp.Point(1, 0), sp.Point(1, 1), sp.Point(Q(1, 2), 0)
ok(pM == pA.midpoint(pB) and pM.distance(pC) == sp.sqrt(5) / 2, "C01 MC=√5/2")
ok(pM.distance(pC) ** 2 == Q(5, 4), "C01 MC²=5/4")
nul(pA.distance(pM) + pM.distance(pC) - phi, "C01 AE=φ")
ok(sp.solve(sp.Eq(x, 2 / x), x) == [-sp.sqrt(2), sp.sqrt(2)], "C01 A4 : x²=2")
ok(f"{float(sp.sqrt(2)):.3f}" == "1.414" and sp.sqrt(2) < 2 and sp.sqrt(2) != phi, "C01 A4 ≈1.414, pas d'or")
for dos, nom in (("md", "C01-guided"), ("md", "C01-autonomous"), ("sol", "C01-guided"), ("sol", "C01-autonomous")):
    ok("E = point(1.618, 0" in lire(dos, nom), f"{nom} figure de {dos} à l'échelle")

# ── C05 bicarrées ───────────────────────────────────────────────────────────
A = x**4 - 13 * x**2 + 36
disc(X**2 - 13 * X + 36, X, 25, "C05 Δ=25")
racines(X**2 - 13 * X + 36, X, {4, 9}, "C05 X=4 ou 9")
racines(A, x, {-3, -2, 2, 3}, "C05 quatre solutions")
disc(X**2 - X - 12, X, 49, "C05 Δ=49")
racines(X**2 - X - 12, X, {-3, 4}, "C05 X=-3 ou 4")
racines(x**4 - x**2 - 12, x, {-2, 2}, "C05 -2 et 2")
disc(X**2 + 5 * X + 4, X, 9, "C05 Δ=9")
racines(X**2 + 5 * X + 4, X, {-4, -1}, "C05 X=-4 ou -1")
racines(x**4 + 5 * x**2 + 4, x, set(), "C05 aucune solution")
racines(X**2 - 4 * X, X, {0, 4}, "C05 X=0 ou 4")
racines(x**4 - 4 * x**2, x, {-2, 0, 2}, "C05 -2, 0 et 2")
racines(x**2 - 7, x, {-sp.sqrt(7), sp.sqrt(7)}, "C05 X>0 : deux valeurs")
racines(x**2, x, {0}, "C05 X=0 : une valeur")
racines(x**2 + 7, x, set(), "C05 X<0 : aucune")
nul(A - (x**2 - 4) * (x**2 - 9), "C05 A(x), deux facteurs")
nul(A - (x - 2) * (x + 2) * (x - 3) * (x + 3), "C05 A(x), quatre facteurs")
ok(sp.solveset(X**2 - 13 * X + 36 <= 0, X, sp.S.Reals) == sp.Interval(4, 9), "C05 4<=X<=9")
ok(sp.solveset(A <= 0, x, sp.S.Reals) == sp.Union(sp.Interval(-3, -2), sp.Interval(2, 3)), "C05 inéquation")
racines(x**4 + 4, x, set(), "C05 x⁴+4 sans racine réelle")
nul((x**2 + 2) ** 2 - (2 * x) ** 2 - (x**4 + 4), "C05 différence de carrés")
nul((x**2 - 2 * x + 2) * (x**2 + 2 * x + 2) - (x**4 + 4), "C05 factorisation de x⁴+4")
disc(x**2 - 2 * x + 2, x, -4, "C05 Δ=-4 (1)")
disc(x**2 + 2 * x + 2, x, -4, "C05 Δ=-4 (2)")

# ── C06 troisième degré ─────────────────────────────────────────────────────
P = 2 * x**3 - 3 * x**2 - 11 * x + 6
ok(P.subs(x, -2) == 0 == -16 - 12 + 22 + 6, "C06 P(-2)=0")
nul((x + 2) * (a * x**2 + b * x + c) - (a * x**3 + (b + 2 * a) * x**2 + (c + 2 * b) * x + 2 * c), "C06 développement")
ok(-3 - 2 * 2 == -7 and -11 - 2 * (-7) == 3 and 2 * 3 == 6, "C06 a=2, b=-7, c=3")
nul(P - (x + 2) * (2 * x**2 - 7 * x + 3), "C06 factorisation")
disc(2 * x**2 - 7 * x + 3, x, 25, "C06 Δ=25")
racines(P, x, {-2, Q(1, 2), 3}, "C06 -2, 1/2 et 3")
al, be, ga, de = sp.symbols("alpha beta gamma delta", real=True)
G = al * x**3 + be * x**2 + ga * x + de
nul((x - r) * (x**2 + r * x + r**2) - (x**3 - r**3), "C06 x³-r³")
nul(G - G.subs(x, r) - (al * (x**3 - r**3) + be * (x**2 - r**2) + ga * (x - r)), "C06 P(x)-P(r)")
quotient = al * (x**2 + r * x + r**2) + be * (x + r) + ga
nul(G - G.subs(x, r) - (x - r) * quotient, "C06 facteur x-r")
ok(sp.expand(quotient).coeff(x, 2) == al, "C06 coefficient α")
V = x**3 + 3 * x**2 + 2 * x - 60
nul(x * (x + 1) * (x + 2) - 60 - V, "C06 volume")
ok(27 + 27 + 6 - 60 == 0 == V.subs(x, 3), "C06 racine 3")
ok(3 + 3 * 1 == 6 and 2 + 3 * 6 == 20 and -3 * 20 == -60, "C06 b=6, c=20")
nul(V - (x - 3) * (x**2 + 6 * x + 20), "C06 factorisation du volume")
disc(x**2 + 6 * x + 20, x, -44, "C06 Δ=-44")
racines(V, x, {3}, "C06 une seule solution")
ok(3 * 4 * 5 == 60, "C06 pavé 3, 4, 5")
E = x**3 - (3 * x - 2)
ok(E.subs(x, 1) == 0, "C06 différence nulle en 1")
nul(E - (x - 1) * (x**2 + x - 2), "C06 (x-1)(x²+x-2)")
disc(x**2 + x - 2, x, 9, "C06 Δ=9")
nul(E - (x - 1) ** 2 * (x + 2), "C06 (x-1)²(x+2)")
racines(E, x, {-2, 1}, "C06 abscisses communes")
ok((-2) ** 3 == -8 == 3 * (-2) - 2 and 1**3 == 1 == 3 * 1 - 2, "C06 A(-2 ; -8), B(1 ; 1)")
ok(sp.solveset(E < 0, x, sp.S.Reals) == sp.Interval.open(-sp.oo, -2), "C06 au-dessous avant -2")
ok(sp.solveset(E > 0, x, sp.S.Reals) == sp.Union(sp.Interval.open(-2, 1), sp.Interval.open(1, sp.oo)), "C06 au-dessus après")

# ── C07 famille de paraboles ────────────────────────────────────────────────
f = x**2 - 2 * m * x + m + 2
fig = lire("md", "C07-guided")
for vm, expr in ((-2, "x^2+4*x"), (0, "x^2+2"), (1, "x^2-2*x+3"), (3, "x^2-6*x+5")):
    ok(f"(x) = {expr} " in fig, f"C07 figure, m={vm}")
    nul(f.subs(m, vm) - sp.sympify(expr.replace("^", "**"), locals={"x": x}), f"C07 f_{vm}")
racines(f.subs(m, 0) - f.subs(m, 1), x, {Q(1, 2)}, "C07 P_0 et P_1 : x=1/2")
nul(f.subs(x, Q(1, 2)) - Q(9, 4), "C07 f_m(1/2)=9/4")
delta = sp.discriminant(f, x)
nul(delta - 4 * (m**2 - m - 2), "C07 Δ_m")
nul(delta - 4 * (m + 1) * (m - 2), "C07 Δ_m factorisé")
ok(sp.solveset(delta < 0, m, sp.S.Reals) == sp.Interval.open(-1, 2), "C07 aucune racine")
racines(f.subs(m, -1), x, {-1}, "C07 m=-1")
racines(f.subs(m, 2), x, {2}, "C07 m=2")
x1, x2 = m - sp.sqrt(delta) / 2, m + sp.sqrt(delta) / 2
nul(x1 + x2 - 2 * m, "C07 somme 2m")
nul(x1 * x2 - (m + 2), "C07 produit m+2")
for k in range(-60, 61):
    vm = Q(k, 10)
    z = sorted(sp.solveset(f.subs(m, vm), x, sp.S.Reals))
    ok(len(z) == (0 if -1 < vm < 2 else 1 if vm in (-1, 2) else 2), f"C07 nombre de racines, m={vm}")
    ok((len(z) == 2 and z[0] < 0 < z[1]) == (vm < -2), f"C07 signes contraires, m={vm}")
    ok((len(z) == 2 and z[0] > 0) == (vm > 2), f"C07 strictement positives, m={vm}")
nul(f.subs(x, m) - (-(m**2) + m + 2), "C07 ordonnée du sommet")
nul(f - ((x - m) ** 2 - m**2 + m + 2), "C07 sommet S_m")
q = -(x**2) + x + 2
nul(q - (Q(9, 4) - (x - Q(1, 2)) ** 2), "C07 sommet de Q : (1/2 ; 9/4)")
ok("q(x) = -x^2+x+2 " in lire("sol", "C07-guided") and "A(0.5 ; 2.25)" in lire("sol", "C07-guided"), "C07 figure du corrigé")

print(f"{n} assertions : toutes vérifiées.")
