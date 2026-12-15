"""Vérification des résultats des corrigés de la fiche « Continuité · Entraînement technique ».
Une assertion par résultat annoncé dans sol/ (et sol-en/, identique).
Lancer : scripts/fiches/.venv/bin/python -I data/fiches/continuite-tspe/technique/verif/assert_all.py
"""
from fractions import Fraction as F
import sympy as sp

x, h, a, l = sp.symbols("x h a l", real=True)
n = sp.symbols("n", positive=True, integer=True)
oo = sp.oo
E = sp.E
nb = 0


def ok(cond, msg):
    global nb
    assert bool(cond), msg
    nb += 1


def lim(expr, var, pt, d="+-"):
    return sp.limit(expr, var, pt, d)


# --- T01 : courbe du bloc (mêmes expressions que le bloc ```courbe) ---
f1 = lambda t: 3 - 2*abs(t + 1)   # sur [-3 ; 1[
g1 = lambda t: 3 - t              # sur [1 ; 4]
ok(f1(-3) == -1 and f1(-1) == 3 and g1(4) == -1, "T01 sommets de la courbe")
ok(lim(3 - 2*sp.Abs(x + 1), x, -1, "-") == 3, "T01 lim gauche en -1")
ok(lim(3 - 2*sp.Abs(x + 1), x, -1, "+") == 3, "T01 lim droite en -1")
ok(f1(-1) == 3, "T01 f(-1)=3 → continue")
ok(lim(3 - 2*sp.Abs(x + 1), x, 1, "-") == -1, "T01 lim gauche en 1")
ok(lim(3 - x, x, 1, "+") == 2 and g1(1) == 2, "T01 lim droite et f(1)")
ok(-1 != 2, "T01 non continue en 1")

# --- T02 ---
ok(lim(x**2 + 1, x, 2, "-") == 5 and lim(3*x - 1, x, 2, "+") == 5 and 3*2 - 1 == 5, "T02 1 continue")
ok(lim(2*x + 1, x, 1, "-") == 3 and lim(x**2 + 1, x, 1, "+") == 2 and 1**2 + 1 == 2, "T02 2 valeurs")
ok(3 != 2, "T02 2 non continue")
ok(lim(sp.exp(x), x, 0, "-") == 1 and lim(x + 1, x, 0, "+") == 1, "T02 3 continue")

# --- T03 ---
ok(sp.solve(sp.Eq(1 + a, 3*1 - 1), a) == [1], "T03 1 a=1")
ok(sp.solve(sp.Eq(2*a + 2, 2**2 - 1), a) == [sp.Rational(1, 2)], "T03 2 a=1/2")
ok(sp.solve(sp.Eq(a*sp.exp(0), 0 + 3), a) == [3], "T03 3 a=3")

# --- T04 ---
ok(lim(sp.Abs(h)/h, h, 0, "-") == -1 and lim(sp.Abs(h)/h, h, 0, "+") == 1, "T04 2 |x| non dérivable en 0")
ok(lim(sp.sqrt(x), x, 0, "+") == 0, "T04 4 racine continue en 0")
hp = sp.symbols("hp", positive=True)
ok(sp.simplify(sp.sqrt(hp)/hp - 1/sp.sqrt(hp)) == 0, "T04 4 taux = 1/sqrt(h)")
ok(lim(1/sp.sqrt(hp), hp, 0, "+") == oo, "T04 4 limite +inf")

# --- T05 ---
ok(lim(-x, x, 0, "-") == 0 and lim(x, x, 0, "+") == 0 and sp.Abs(0) == 0, "T05 1 continue en 0")
hn = sp.symbols("hn", negative=True)
ok(sp.simplify(sp.Abs(hn)/hn) == -1, "T05 2a h<0 : -1")
ok(sp.simplify(sp.Abs(hp)/hp) == 1, "T05 2a h>0 : 1")

# --- T06 ---
f6 = x**3 + x - 1
ok(f6.subs(x, 0) == -1 and f6.subs(x, 1) == 1, "T06 1 f(0), f(1)")
g6 = sp.exp(x) - 3*x
ok(g6.subs(x, 0) == 1, "T06 2 g(0)=1")
ok(round(float(g6.subs(x, 1)), 2) == -0.28 and float(g6.subs(x, 1)) < 0, "T06 2 g(1)=e-3≈-0.28<0")
h6 = x**3 - 3*x
ok(h6.subs(x, 1) == -2 and h6.subs(x, 2) == 2, "T06 3 h(1), h(2)")
ok(-2 <= 0 <= 4, "T06 4a 0 entre -2 et 4")
ok(not (-2 <= 5 <= 4), "T06 4b 5 hors de [-2;4]")
c6 = 4 - F(3, 2)*(x + 1)
ok(c6.subs(x, -1) == 4 and c6.subs(x, 3) == -2, "T06 4b contre-exemple : images")
ok(sp.solveset(sp.Eq(c6, 5), x, sp.Interval(-1, 3)) == sp.EmptySet, "T06 4b contre-exemple ne prend pas 5")

# --- T07 ---
f7 = lambda t: t - 1 if t < 0 else t + 1
ok(f7(-1) == -2 and f7(1) == 2, "T07 1")
ok(sp.solveset(sp.Eq(x - 1, 0), x, sp.Interval.Ropen(-1, 0)) == sp.EmptySet
   and sp.solveset(sp.Eq(x + 1, 0), x, sp.Interval(0, 1)) == sp.EmptySet, "T07 2 aucune solution")
ok(lim(x - 1, x, 0, "-") == -1 and f7(0) == 1, "T07 3 discontinuité en 0")

# --- T08 : on réalise le tableau par un polynôme de degré 3 qui a ces variations ---
# f croît de -inf à f(-1)=3, décroît jusqu'à f(2)=-5, croît vers +inf.
p = sp.symbols("p0:4")
P = p[0]*x**3 + p[1]*x**2 + p[2]*x + p[3]
sol = sp.solve([P.diff(x).subs(x, -1), P.diff(x).subs(x, 2), P.subs(x, -1) - 3, P.subs(x, 2) + 5], p)
f8 = P.subs(sol)
ok(sp.limit(f8, x, -oo) == -oo and sp.limit(f8, x, oo) == oo, "T08 limites du modèle")
nsol = lambda k: len(sp.Poly(f8 - k, x).real_roots())
nsol_distinct = lambda k: len(set(sp.Poly(f8 - k, x).real_roots()))
ok(nsol_distinct(0) == 3, "T08 f(x)=0 : 3 solutions")
ok(nsol_distinct(4) == 1, "T08 f(x)=4 : 1 solution")
ok(nsol_distinct(3) == 2, "T08 f(x)=3 : 2 solutions")
ok(nsol_distinct(-5) == 2, "T08 f(x)=-5 : 2 solutions")
ok(nsol_distinct(-6) == 1, "T08 f(x)=-6 : 1 solution")
r0 = [float(r) for r in sp.Poly(f8, x).real_roots()]
ok(sum(r < -1 for r in r0) == 1 and sum(-1 < r < 2 for r in r0) == 1 and sum(r > 2 for r in r0) == 1,
   "T08 f(x)=0 : une solution par intervalle")

# --- T09 ---
f9 = x**3 + 3*x - 5
ok(sp.expand(f9.diff(x) - (3*x**2 + 3)) == 0, "T09 1a f'(x)=3x²+3")
ok(sp.solveset(f9.diff(x) <= 0, x, sp.S.Reals) == sp.EmptySet, "T09 1a f'>0")
ok(f9.subs(x, 1) == -1 and f9.subs(x, 2) == 9, "T09 1b f(1)=-1, f(2)=9")
ok(len(sp.solveset(sp.Eq(f9, 0), x, sp.Interval(1, 2))) == 1, "T09 1b unique α dans [1;2]")
g9 = sp.exp(x) + x
ok(sp.simplify(g9.diff(x) - (sp.exp(x) + 1)) == 0, "T09 2a g'(x)=e^x+1")
ok(sp.limit(g9, x, -oo) == -oo, "T09 2b limite -inf")
ok(sp.limit(g9, x, oo) == oo, "T09 2b limite +inf")
ok((g9 - 2).subs(x, 0) < 0 < (g9 - 2).subs(x, 1), "T09 2c la solution existe (changement de signe sur [0;1])")

# --- T10 ---
fv = lambda t: t**3 + 3*t - 5
ok(fv(F(1)) == -1, "T10 tableau f(1)")
ok(fv(F("1.1")) == F("-0.369"), "T10 f(1.1)=-0.369")
ok(fv(F("1.2")) == F("0.328"), "T10 f(1.2)=0.328")
ok(round(float(fv(F("1.3"))), 3) == 1.097, "T10 f(1.3)≈1.097")
ok(round(float(fv(F("1.4"))), 3) == 1.944, "T10 f(1.4)≈1.944")
ok(round(float(fv(F("1.13"))), 3) == -0.167, "T10 f(1.13)≈-0.167")
ok(round(float(fv(F("1.14"))), 3) == -0.098, "T10 f(1.14)≈-0.098")
ok(fv(F("1.15")) == F("-0.029125"), "T10 f(1.15)=-0.029125")
ok(fv(F("1.16")) == F("0.040896"), "T10 f(1.16)=0.040896")
ok(round(float(fv(F("1.17"))), 3) == 0.112, "T10 f(1.17)≈0.112")
ok(fv(F("1.1")) < 0 < fv(F("1.2")), "T10 1 : 1.1<α<1.2 (signes)")
ok(fv(F("1.15")) < 0 < fv(F("1.16")), "T10 2 : 1.15<α<1.16 (signes)")
ok(round(float(fv(F("1.155"))), 3) == 0.006 and fv(F("1.155")) > 0, "T10 3 f(1.155)≈0.006>0")
alpha = sp.nsolve(f9, x, 1.15)
ok(1.15 < alpha < 1.155 and round(float(alpha), 2) == 1.15, "T10 3 arrondi de α au centième = 1.15")

# --- T11 ---
ok(sp.limit(sp.exp(1/n), n, oo) == 1, "T11 1")
ok(sp.limit((2 + 1/n)**2, n, oo) == 4, "T11 2")
ok(sp.limit(sp.sqrt(4 + F(3)/n), n, oo) == 2, "T11 3")

# --- T12 ---
ok(sp.solve(sp.Eq(l, F(1, 2)*l + 3), l) == [6], "T12 1 ℓ=6")
ok(set(sp.solve(sp.Eq(l**2, l + 6), l)) == {3, -2}, "T12 2 ℓ=3 ou -2")
ok(sp.sqrt(3 + 6) == 3, "T12 2 ℓ=3 vérifie ℓ=√(ℓ+6)")
ok(set(sp.solve(sp.Eq(l*(l + 1), 4*l), l)) == {0, 3}, "T12 3 ℓ=0 ou 3")
ok(F(4*3, 3 + 1) == 3, "T12 3 ℓ=3 vérifie")
# sanity : les suites convergent bien vers ces limites
u = F(0)
for _ in range(80):
    u = u/2 + 3
ok(abs(float(u) - 6) < 1e-9, "T12 1 convergence numérique")
u = 1.0
for _ in range(60):
    u = (u + 6) ** 0.5
ok(abs(u - 3) < 1e-9, "T12 2 convergence numérique")
u = 1.0
for _ in range(80):
    u = 4*u/(u + 1)
ok(abs(u - 3) < 1e-9, "T12 3 convergence numérique")

print(f"{nb} assertions vérifiées, toutes vraies.")
