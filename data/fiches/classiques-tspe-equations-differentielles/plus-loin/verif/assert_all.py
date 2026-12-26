"""Une assertion par résultat des corrigés de « Équations différentielles · Pour aller plus loin »."""
import json
import math
import re
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, nom):
    global nb
    assert bool(cond), nom
    nb += 1


def nul(expr, nom):
    ok(sp.simplify(sp.expand(expr)) == 0, nom)


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf-8")


t, x, u = sp.symbols("t x u", positive=True)
A, B, K, lam, p, n = sp.symbols("A B K lambda p n", real=True)
w = sp.symbols("omega", positive=True)
ln, exp, sqrt, pi, oo = sp.ln, sp.exp, sp.sqrt, sp.pi, sp.oo

# ── P01 ─────────────────────────────────────────────────────────────────────
for s in (sp.cos(w * t), sp.sin(w * t), A * sp.cos(w * t) + B * sp.sin(w * t)):
    nul(sp.diff(s, t, 2) + w**2 * s, "P01 1 solutions")
h = A * sp.cos(w * t) + B * sp.sin(w * t)
nul(sp.diff(h, t) - (-A * w * sp.sin(w * t) + B * w * sp.cos(w * t)), "P01 autonome 1, h'")
Y = sp.Function("Y")(t)
E = sp.diff(Y, t) ** 2 + w**2 * Y**2
nul(sp.diff(E, t) - 2 * sp.diff(Y, t) * (sp.diff(Y, t, 2) + w**2 * Y), "P01 2a E'")
nul(sp.diff(h, t) ** 2 + w**2 * h**2 - w**2 * (A**2 + B**2), "P01 2a E constante")
T0 = sp.symbols("T0", real=True)
Z = sp.Function("Z")
z0, z1 = sp.symbols("z0 z1", real=True)
aux = Z(T0) - z0 * sp.cos(w * T0) - z1 / w * sp.sin(w * T0)
nul(sp.diff(aux, T0, 2) + w**2 * aux - (sp.diff(Z(T0), T0, 2) + w**2 * Z(T0)), "P01 3a u solution")
nul(sp.diff(aux, T0) - (sp.diff(Z(T0), T0) + w * z0 * sp.sin(w * T0) - z1 * sp.cos(w * T0)), "P01 3a u'")
ok(aux.subs(T0, 0) == Z(0) - z0, "P01 3a u(0)")
ok(sp.sqrt(sp.Rational(20) / sp.Rational(1, 5)) == 10, "P01 4a oméga")
y1 = 3 * sp.cos(10 * T0) + 4 * sp.sin(10 * T0)
nul(sp.diff(y1, T0, 2) + 100 * y1, "P01 4a équation")
ok(y1.subs(T0, 0) == 3 and sp.diff(y1, T0).subs(T0, 0) == 40, "P01 4a départ")
nul(sp.diff(y1, T0) ** 2 + 100 * y1**2 - 2500, "P01 4b E = 2500")
ok(40**2 + 100 * 3**2 == 2500 and 2500 / 100 == 25, "P01 4b valeur")
ok(F(3, 5) ** 2 + F(4, 5) ** 2 == 1, "P01 4c cercle")
c = sp.atan2(4, 3)
nul(sp.expand_trig(5 * sp.cos(10 * T0 - c)) - sp.expand_trig(y1), "P01 4c amplitude et phase")
ok(sp.cos(c) == sp.Rational(3, 5) and sp.sin(c) == sp.Rational(4, 5) and 0 < c < pi / 2, "P01 4c réel c")
ok(round(float(c), 4) == 0.9273 and round(float(c), 3) == 0.927, "P01 4c c arrondi")
ok(round(float(c / 10), 3) == 0.093 and abs(float(y1.subs(T0, c / 10)) - 5) < 1e-12, "P01 4d instant")
ok(all(float(y1.subs(T0, c * F(k, 1000) / 10)) < 5 for k in range(0, 1000, 25)), "P01 4d première fois")
ok((c - 2 * pi) / 10 < 0, "P01 4d n = -1 négatif")
nul(sp.expand_trig(sp.cos(w * T0 + 2 * pi) - sp.cos(w * T0)), "P01 5a cos")
nul(sp.expand_trig(sp.sin(w * T0 + 2 * pi) - sp.sin(w * T0)), "P01 5a sin")
ok(round(math.pi / 5, 2) == 0.63 and round(2 * math.pi / 5, 2) == 1.26, "P01 5 périodes")
ok(sp.sqrt(sp.Rational(20) / (4 * sp.Rational(1, 5))) == 5, "P01 5c oméga divisé par 2")

# ── P02 ─────────────────────────────────────────────────────────────────────
a = sp.symbols("a", real=True)
Cx = sp.Function("C")(x)
yy = Cx * exp(a * x)
nul(sp.diff(yy, x) - a * yy - sp.diff(Cx, x) * exp(a * x), "P02 1b")
nul(exp(-a * x) * exp(a * x) - 1, "P02 1a")
for a0, f, Cp, C, sol, nom in (
    (2, exp(3 * x), exp(x), exp(x) + K, exp(3 * x) + K * exp(2 * x), "2a"),
    (2, exp(2 * x), sp.Integer(1), x + K, (x + K) * exp(2 * x), "2c"),
    (-1, 1 / (1 + exp(x)), exp(x) / (1 + exp(x)), ln(1 + exp(x)) + K, exp(-x) * (ln(1 + exp(x)) + K), "3a"),
    (-2, 6 * exp(-x), 6 * exp(x), 6 * exp(x) + K, 6 * exp(-x) + K * exp(-2 * x), "4a"),
    (-1, 6 * exp(-x), sp.Integer(6), 6 * x + K, (6 * x + K) * exp(-x), "4c"),
):
    nul(f * exp(-a0 * x) - Cp, f"P02 {nom} C'")
    nul(sp.diff(C, x) - Cp, f"P02 {nom} C")
    nul(C * exp(a0 * x) - sol, f"P02 {nom} y")
    nul(sp.diff(sol, x) - a0 * sol - f, f"P02 {nom} équation")
g = lam * exp(2 * x)
nul(sp.diff(g, x) - 2 * g, "P02 2b essai")
for v in (-30.0, -2.0, 0.0, 1.5, 20.0):
    ok(abs(math.log(1 + math.exp(v)) - v - math.log(1 + math.exp(-v))) < 1e-9, "P02 3b")
for k in (-1000, 0, 7, 1000):
    ok(sp.limit(x * exp(-x) + exp(-x) * ln(1 + exp(-x)) + k * exp(-x), x, oo) == 0, "P02 3c limite")
q = 6 * (exp(-t) - exp(-2 * t))
ok(q.subs(t, 0) == 0, "P02 4a q(0)")
nul(sp.diff(q, t) + 2 * q - 6 * exp(-t), "P02 4a équation")
nul(sp.diff(q, t) - 6 * exp(-t) * (2 * exp(-t) - 1), "P02 4b q'")
ok(sp.diff(q, t).subs(t, sp.Rational(1, 2)) > 0 > sp.diff(q, t).subs(t, 1), "P02 4b signe")
ok(sp.simplify(q.subs(t, ln(2))) == sp.Rational(3, 2), "P02 4b maximum")
ok(round(math.log(2), 2) == 0.69 and round(60 * math.log(2)) == 42, "P02 4b instant")
r = 6 * t * exp(-t)
ok(r.subs(t, 0) == 0, "P02 4c q(0)")
nul(sp.diff(r, t) + r - 6 * exp(-t), "P02 4c équation")
nul(sp.diff(r, t) - 6 * (1 - t) * exp(-t), "P02 4c q'")
ok(r.subs(t, 1) == 6 / sp.E and round(6 / math.e, 1) == 2.2, "P02 4c maximum")
ok(6 / math.e > 1.5 and 1 > math.log(2), "P02 4c comparaison")
nul(sp.diff(K / x, x) + (K / x) / x, "P02 5a")
s = x**3 + K / x
nul(sp.diff(s, x) + s / x - 4 * x**2, "P02 5b équation")
nul(sp.diff(x * s, x) - 4 * x**3, "P02 5b C'")
ok(sp.limit(x**3 + 2 / x, x, 0, "+") == oo and sp.limit(x**3 - 2 / x, x, 0, "+") == -oo, "P02 5c K non nul")
ok(sp.limit(x**3, x, 0, "+") == 0, "P02 5c K nul")

# ── P03 ─────────────────────────────────────────────────────────────────────
nul(sp.diff(K * exp(2 * t), t) - 2 * K * exp(2 * t), "P03 1a")
nul(sp.diff(K * exp(-3 * t), t) + 3 * K * exp(-3 * t), "P03 1b")
ok(sp.limit(exp(2 * t), t, oo) == oo and sp.limit(exp(-3 * t), t, oo) == 0, "P03 1 limites")
X, V = sp.symbols("X V", positive=True)
ok(sp.solve([X * (2 - V), V * (X - 3)], [X, V], dict=True) == [{X: 3, V: 2}], "P03 2a équilibre")
for X0, V0, sx, sy in ((4, 1, 1, 1), (4, 3, -1, 1), (2, 3, -1, -1), (2, 1, 1, -1)):
    ok(sp.sign(X0 * (2 - V0)) == sx and sp.sign(V0 * (X0 - 3)) == sy, "P03 2b zones")
xp, vp = X * (2 - V), V * (X - 3)
nul(xp * (1 - 3 / X) + vp * (1 - 2 / V), "P03 3 H' = 0")
nul((X - 3) * (2 - V) + (V - 2) * (X - 3), "P03 3 factorisation")
gg = u - 3 * ln(u)
hh = u - 2 * ln(u)
H0 = 4 - 3 * ln(3)
nul(gg.subs(u, 3) + hh.subs(u, 1) - H0, "P03 4a H")
ok(round(float(H0), 3) == 0.704, "P03 4a arrondi")
nul(sp.diff(gg, u) - (u - 3) / u, "P03 4b g'")
nul(H0 - gg.subs(u, 3) - 1, "P03 4b h ≤ 1")
nul(sp.diff(hh, u) - (u - 2) / u, "P03 4c h'")
ok(hh.subs(u, 1) == 1, "P03 4c h(1)")
ok(round(float(hh.subs(u, 2)), 2) == 0.61 and round(float(hh.subs(u, 4)), 2) == 1.23, "P03 4c h(2), h(4)")
hn = lambda z: z - 2 * math.log(z)  # noqa: E731
gn = lambda z: z - 3 * math.log(z)  # noqa: E731
ok(round(hn(3.51), 3) == 0.999 and round(hn(3.52), 3) == 1.003, "P03 4c bêta encadré")
borne = 2 + 2 * math.log(2) - 3 * math.log(3)
nul(H0 - hh.subs(u, 2) - (2 + 2 * ln(2) - 3 * ln(3)), "P03 4d borne")


def racine(f, lo, hi):
    for _ in range(80):
        m = (lo + hi) / 2
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    return lo


u1, u2 = racine(lambda z: gn(z) - borne, 1, 3), racine(lambda z: gn(z) - borne, 3, 9)
ok(round(u1, 3) == 1.723 and round(u2, 3) == 4.790, "P03 4d solutions")
ok(1.72 <= u1 and u2 <= 4.80, "P03 4d encadrement")


def simule(X0, V0, part, pas=1e-3):
    """Runge-Kutta 4 sur un tour complet : retour, bornes, moyennes."""
    f = lambda a, b: (a * (2 - b) - part * a, b * (a - 3) - part * b)  # noqa: E731
    a, b, d, sa, sb = X0, V0, 0.0, 0.0, 0.0
    bornes = [a, a, b, b]
    while True:
        a0, b0 = a, b
        k1 = f(a, b)
        k2 = f(a + pas / 2 * k1[0], b + pas / 2 * k1[1])
        k3 = f(a + pas / 2 * k2[0], b + pas / 2 * k2[1])
        k4 = f(a + pas * k3[0], b + pas * k3[1])
        a += pas / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        b += pas / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        d += pas
        sa += pas * (a0 + a) / 2
        sb += pas * (b0 + b) / 2
        bornes = [min(bornes[0], a), max(bornes[1], a), min(bornes[2], b), max(bornes[3], b)]
        if d > 0.5 and a0 < X0 <= a and b < 2 - part:
            return d, a, b, bornes, sa / d, sb / d


d, a1, b1, bornes, mx, my = simule(3.0, 1.0, 0.0)
ok(abs(a1 - 3) < 1e-2 and abs(b1 - 1) < 1e-2, "P03 5 retour au départ (simulation)")
ok(1.72 <= bornes[0] and bornes[1] <= 4.80 and 1 - 1e-6 <= bornes[2] and bornes[3] <= 3.52, "P03 4 bornes (simulation)")
ok(abs(bornes[0] - u1) < 1e-3 and abs(bornes[1] - u2) < 1e-3 and 3.51 < bornes[3], "P03 4 bornes atteintes")
ok(abs(mx - 3) < 5e-3 and abs(my - 2) < 5e-3, "P03 5 moyennes 3 et 2 (simulation)")
_, _, _, _, mx, my = simule(4.0, 0.6, 1.0)
ok(abs(mx - 4) < 1e-2 and abs(my - 1) < 1e-2, "P03 6b moyennes 4 et 1 (simulation)")
nul(X * (2 - V) - p * X - X * ((2 - p) - V), "P03 6a proies")
nul(V * (X - 3) - p * V - V * (X - (3 + p)), "P03 6a prédateurs")
ok(F(1, 5) == F(20, 100) and F(2, 5) == F(40, 100), "P03 6b parts")
for dossier in ("sol", "sol-en"):  # tous les points de la figure sont sur H = 4 - 3 ln 3
    pts = re.findall(r"C\d+ = point\(([\d.]+), ([\d.]+)", lire(f"{dossier}/P03-guided.md"))
    ok(len(pts) == 60, "P03 figure : 60 points")
    ok(all(abs(gn(float(i)) + hn(float(j)) - float(H0)) < 1e-3 for i, j in pts), "P03 figure sur la courbe")
    ok(float(pts[1][0]) > float(pts[0][0]), "P03 figure : parcours vers la droite au départ")

# ── P04 ─────────────────────────────────────────────────────────────────────
v, W, xx, pp = sp.symbols("v w x_ p_", real=True)
R = sqrt(1 + pp**2)
xpr = -sp.Symbol("W", positive=True) / R
nul(xpr**2 + (pp * xpr) ** 2 - sp.Symbol("W", positive=True) ** 2, "P04 1b norme de la vitesse")
P = sp.Function("P")(t)
Q = P + sqrt(1 + P**2)
nul(sp.diff(Q, t) - sp.diff(P, t) * Q / sqrt(1 + P**2), "P04 2b")
Wp = sp.Symbol("W", positive=True)
xv, vv = sp.symbols("xv vv", positive=True)
nul((-vv / xv) / R - (vv / Wp) * (-Wp / R) / xv, "P04 2c")
nul((R + pp) * (R - pp) - 1, "P04 3a inverse")
qq = R + pp
nul(((qq - (R - pp)) / 2) - pp, "P04 3a p")
nul(((qq + (R - pp)) / 2) - R, "P04 3a racine")
nul(xv**2 + (pp * xv) ** 2 - (xv * R) ** 2, "P04 3b distance")
for k, qk, f, dm in (
    (sp.Rational(1, 2), sqrt(x), x * sqrt(x) / 3 - sqrt(x) + sp.Rational(2, 3), (x * sqrt(x) + sqrt(x)) / 2),
    (1, x, x**2 / 4 - ln(x) / 2 - sp.Rational(1, 4), (x**2 + 1) / 2),
):
    nul(ln(qk) - k * ln(x), "P04 q")
    nul(sp.diff(f, x) - (qk - 1 / qk) / 2, "P04 f'")
    ok(sp.simplify(f.subs(x, 1)) == 0, "P04 f(1)")
    nul(dm - x * (qk + 1 / qk) / 2, "P04 DM")
    # retour au problème : ordonnée du maître y - p x, distance parcourue par le chien w t = v t / k
    maitre = f - x * sp.diff(f, x)
    longueur = sp.diff(maitre / k, x)
    nul(longueur**2 - (1 + sp.diff(f, x) ** 2), "P04 vitesse du chien constante et égale à w")
    ok(sp.simplify(maitre.subs(x, 1)) == 0, "P04 maître en O au départ")
f1 = x * sqrt(x) / 3 - sqrt(x) + sp.Rational(2, 3)
f2 = x**2 / 4 - ln(x) / 2 - sp.Rational(1, 4)
nul(sp.diff(x * sqrt(x), x) - sp.Rational(3, 2) * sqrt(x), "P04 4b dérivée de x√x")
ok(sp.limit(f1, x, 0, "+") == sp.Rational(2, 3), "P04 4c limite de f")
ok(sp.limit((x * sqrt(x) + sqrt(x)) / 2, x, 0, "+") == 0, "P04 4c limite de DM")
ok(round(200 / 3) == 67 and round(400 / 3) == 133, "P04 4c mètres")
dd = 1 / sqrt(3)
nul(sqrt(1 + dd**2) - 2 * dd, "P04 4d")
ok(round(float(dd), 3) == 0.577 and round(100 * float(dd)) == 58 and dd < sp.Rational(2, 3), "P04 4d arrondis")
ok(sp.limit(f2, x, 0, "+") == oo, "P04 5b limite")
ok(sp.limit((x**2 + 1) / 2, x, 0, "+") == sp.Rational(1, 2), "P04 5c limite de DM")
for dossier in ("md", "en"):  # figure : (DM) est bien la tangente à la route, M = y - p x
    s4 = lire(f"{dossier}/P04-guided.md")
    M0 = float(re.search(r"M = point\(0, ([\d.]+)", s4)[1])
    xd, yd = map(float, re.search(r"D = point\(([\d.]+), ([\d.]+)", s4).groups())
    ok(abs(float(f2.subs(x, xd)) - yd) < 1e-3, "P04 figure : D")
    ok(abs(yd - xd * float(sp.diff(f2, x).subs(x, xd)) - M0) < 1e-3, "P04 figure : M")

# ── Fichiers : mêmes noms, mêmes questions et mêmes nombres dans les deux langues ───────────
plan = json.loads(lire("plan.json"))
attendus = {f"{e['key']}-guided.md" for e in plan["exercises"]} | {"P01-autonomous.md", "P02-autonomous.md"}
for dossier in ("md", "sol", "en", "sol-en"):
    ok({f.name for f in (ICI / dossier).glob("*.md")} == attendus, f"fichiers de {dossier}")
MATH = re.compile(r"\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", re.S)
for fr, en in (("md", "en"), ("sol", "sol-en")):
    for nom in sorted(attendus):
        a_, b_ = lire(f"{fr}/{nom}"), lire(f"{en}/{nom}")
        num = lambda z: re.findall(r"^ *(?:\d+|[a-g])\.(?= |$)", z, re.M)  # noqa: E731
        ok(num(a_) == num(b_), f"mêmes numéros : {fr}/{nom}")
        corps = lambda z: sorted(MATH.findall(re.sub(r"^ *description:.*$", "", z, flags=re.M)))  # noqa: E731
        b_ = re.sub(r"~[xy]~-(?=axis|coordinate)", "", b_)  # « axe des ordonnées » = « ~y~-axis »
        ma, mb = corps(a_), corps(b_)
        ecart = [m for m in set(ma) | set(mb) if ma.count(m) != mb.count(m)]
        ok(not ecart, f"mêmes formules : {fr}/{nom} {ecart}")

print(f"{nb} assertions vérifiées")
