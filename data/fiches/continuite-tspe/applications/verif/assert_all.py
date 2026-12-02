"""Vérification des résultats des corrigés — « Continuité · Applications » (Terminale spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Usage : scripts/fiches/.venv/bin/python -I data/fiches/continuite-tspe/applications/verif/assert_all.py
"""

import math
from fractions import Fraction as F

import sympy as sp

x, k = sp.symbols("x k", real=True)
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def r(v, d):
    """Valeur décimale arrondie à d chiffres."""
    return round(float(v), d)


Q = sp.Rational

# ── A01 seuil de rentabilité ────────────────────────────────────────────────
B = -x**3 + 3 * x**2 + 9 * x - 21
dB = sp.diff(B, x)
ok(sp.expand(dB - (-3 * x**2 + 6 * x + 9)) == 0, "A01 1a B'(x)=-3x²+6x+9")
ok(sp.expand(dB - (-3 * (x - 3) * (x + 1))) == 0, "A01 1a B'(x)=-3(x-3)(x+1)")
ok(sp.solve_univariate_inequality(dB > 0, x, relational=False).intersect(sp.Interval(0, 5)) == sp.Interval.Ropen(0, 3), "A01 1b B'>0 sur [0;3[")
ok(sp.solve_univariate_inequality(dB < 0, x, relational=False).intersect(sp.Interval(0, 5)) == sp.Interval.Lopen(3, 5), "A01 1b B'<0 sur ]3;5]")
ok(B.subs(x, 0) == -21, "A01 1b B(0)=-21")
ok(B.subs(x, 3) == 6, "A01 1b B(3)=6")
ok(B.subs(x, 5) == -26, "A01 1b B(5)=-26")
roots = sorted(r for r in sp.Poly(B, x).nroots() if r.is_real and 0 <= r <= 5)
ok(len(roots) == 2, "A01 2 exactement deux racines dans [0;5]")
al, be = float(roots[0]), float(roots[1])
ok(0 < al < 3 < be < 5, "A01 2 alpha dans [0;3], beta dans [3;5]")
ok(r(B.subs(x, Q(189, 100)), 3) == -0.025, "A01 3 B(1.89)≈-0.025")
ok(r(B.subs(x, Q(190, 100)), 3) == 0.071, "A01 3 B(1.90)≈0.071")
ok(B.subs(x, Q(189, 100)) < 0 < B.subs(x, Q(190, 100)), "A01 3 1.89<alpha<1.90")
ok(r(B.subs(x, Q(393, 100)), 3) == 0.006, "A01 3 B(3.93)≈0.006")
ok(r(B.subs(x, Q(394, 100)), 3) == -0.132, "A01 3 B(3.94)≈-0.132")
ok(B.subs(x, Q(393, 100)) > 0 > B.subs(x, Q(394, 100)), "A01 3 3.93<beta<3.94")
ok(all((B.subs(x, Q(t, 1000)) > 0) == (al < t / 1000 < be) for t in range(0, 5001, 7)), "A01 4a B>0 ssi x∈]alpha;beta[")
ok(r(100 * al, 1) == 189.3, "A01 4b 100 alpha≈189.3")
ok(r(100 * be, 2) == 393.05, "A01 4b 100 beta≈393.05")
objets = [N for N in range(0, 501) if B.subs(x, Q(N, 100)) > 0]
ok(objets[0] == 190 and objets[-1] == 393 and len(objets) == 393 - 190 + 1, "A01 4b de 190 à 393 objets")

# ── A02 (x-1)e^x ────────────────────────────────────────────────────────────
f = (x - 1) * sp.exp(x)
df = sp.diff(f, x)
ok(sp.simplify(df - x * sp.exp(x)) == 0, "A02 1a f'(x)=x e^x")
ok(sp.limit(f, x, sp.oo) == sp.oo, "A02 1b lim +inf = +inf")
ok(sp.limit(x * sp.exp(x), x, -sp.oo) == 0, "A02 1c lim x e^x en -inf = 0")
ok(sp.limit(f, x, -sp.oo) == 0, "A02 1c lim -inf = 0")
ok(f.subs(x, 0) == -1, "A02 1d f(0)=-1")
ok(all(f.subs(x, -Q(t, 10)) < 0 for t in range(0, 300)), "A02 2a f<0 sur ]-inf;0]")


def nb_solutions(kv):
    """Nombre de solutions de f(x)=kv, d'après les variations (vérifié numériquement)."""
    sols = set()
    for a_, b_ in ((-60, 0), (0, 10)):
        g = sp.lambdify(x, f - kv)
        xs = [a_ + (b_ - a_) * i / 20000 for i in range(20001)]
        for u, v in zip(xs, xs[1:]):
            if g(u) == 0:
                sols.add(round(u, 6))
            elif g(u) * g(v) < 0:
                sols.add(round(u, 3))
    return len(sols)


ok(nb_solutions(-2) == 0, "A02 2b k<-1 : 0 solution")
ok(sp.solve(sp.Eq(f, -1), x) == [0], "A02 2b k=-1 : x=0")
ok(nb_solutions(Q(-1, 2)) == 2, "A02 2b -1<k<0 : 2 solutions")
ok(sp.solve(sp.Eq(f, 0), x) == [1], "A02 2b k=0 : x=1 seulement")
ok(nb_solutions(1) == 1, "A02 2b/3a k>=0 : 1 solution")
ok(f.subs(x, 1) == 0, "A02 3b f(1)=0")
ok(f.subs(x, 2) == sp.exp(2) and r(sp.exp(2), 2) == 7.39, "A02 3b f(2)=e²≈7.39")
ok(r(f.subs(x, Q(127, 100)), 3) == 0.961, "A02 3c f(1.27)≈0.961")
ok(r(f.subs(x, Q(128, 100)), 3) == 1.007, "A02 3c f(1.28)≈1.007")
alpha2 = sp.nsolve(f - 1, x, 1.3)
ok(1.27 < alpha2 < 1.28, "A02 3c 1.27<alpha<1.28")

# ── A03 u(n+1) = sqrt(2+u(n)) ───────────────────────────────────────────────
fs = sp.sqrt(2 + x)
ok(sp.simplify(sp.diff(fs, x) - 1 / (2 * sp.sqrt(2 + x))) == 0, "A03 1a f'(x)=1/(2√(2+x))")
ok(fs.subs(x, 0) == sp.sqrt(2), "A03 1b f(0)=√2")
ok(fs.subs(x, 2) == 2, "A03 1b f(2)=2")
u = [sp.Integer(0)]
for _ in range(30):
    u.append(sp.sqrt(2 + u[-1]))
ok([r(t, 2) for t in u[1:4]] == [1.41, 1.85, 1.96], "A03 2 u1≈1.41, u2≈1.85, u3≈1.96")
ok(all(0 <= float(u[i]) <= float(u[i + 1]) <= 2 for i in range(30)), "A03 3 0<=u_n<=u_{n+1}<=2 (30 rangs)")
ok(sp.expand((x - 2) * (x + 1)) == x**2 - x - 2, "A03 4c factorisation")
ok(set(sp.solve(sp.Eq(x**2, 2 + x), x)) == {2, -1}, "A03 4c l=2 ou l=-1")
ok(sp.solve(sp.Eq(x, sp.sqrt(2 + x)), x) == [2], "A03 4c l=2")
ok(abs(float(u[30]) - 2) < 1e-12, "A03 4c u_n -> 2")

# ── A04 dichotomie ──────────────────────────────────────────────────────────
g = x**3 + x - 1
ok(sp.diff(g, x) == 3 * x**2 + 1, "A04 1a f'(x)=3x²+1")
ok(g.subs(x, 0) == -1 and g.subs(x, 1) == 1, "A04 1b f(0)=-1, f(1)=1")
ok(r(sp.nsolve(g, x, 0.7), 4) == 0.6823, "A04 alpha≈0.6823")
tableau = [
    (F(0), F(1), F(1, 2), F(-3, 8), (F(1, 2), F(1))),
    (F(1, 2), F(1), F(3, 4), F(11, 64), (F(1, 2), F(3, 4))),
    (F(1, 2), F(3, 4), F(5, 8), None, (F(5, 8), F(3, 4))),
    (F(5, 8), F(3, 4), F(11, 16), None, (F(5, 8), F(11, 16))),
]
fF = lambda t: t**3 + t - 1  # noqa: E731
for i, (a_, b_, m_, fm, nouv) in enumerate(tableau, 1):
    ok((a_ + b_) / 2 == m_, f"A04 2a étape {i} milieu")
    if fm is not None:
        ok(fF(m_) == fm, f"A04 2a étape {i} f(m) exact")
    ok(nouv == ((a_, m_) if fF(a_) * fF(m_) <= 0 else (m_, b_)), f"A04 2a étape {i} nouvel intervalle")
ok(float(F(11, 64)) == 0.171875, "A04 2a f(0.75)=0.171875")
ok(round(float(fF(F(5, 8))), 3) == -0.131, "A04 2a f(0.625)≈-0.131")
ok(round(float(fF(F(11, 16))), 3) == 0.012, "A04 2a f(0.6875)≈0.012")
ok(F(3, 4) - F(1, 2) == F(1, 4) and F(3, 4) - F(5, 8) == F(1, 8), "A04 2a amplitudes 0.25 puis 0.125")
ok(F(11, 16) - F(5, 8) == F(1, 16) and float(F(1, 16)) == 0.0625, "A04 2a amplitude finale 0.0625")


# Programme du corrigé, exécuté tel quel
def f(x):  # noqa: F811
    return x**3 + x - 1


def dichotomie(a, b, e):
    while b - a > e:
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return a, b


ok(dichotomie(0, 1, 0.1) == (0.625, 0.6875), "A04 3b dichotomie(0, 1, 0.1)")
lo, hi = dichotomie(0, 1, 0.001)
ok(lo < 0.6823278 < hi and hi - lo <= 0.001, "A04 3 encadrement à 10^-3 correct")


def etapes(a, b, e):
    c = 0
    while b - a > e:
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
        c += 1
    return c


ok(etapes(0, 1, 0.1) == 4, "A04 2a quatre étapes")
ok(2**9 == 512 and 2**10 == 1024, "A04 4b puissances de 2")
ok(min(m for m in range(1, 30) if F(1, 2**m) <= F(1, 1000)) == 10, "A04 4b n=10")
ok(etapes(0, 1, 0.001) == 10, "A04 4b la boucle fait 10 étapes")

# ── A05 prolongement ────────────────────────────────────────────────────────
fa = (x**2 - 4) / (x - 2)
ok(sp.simplify(fa - (x + 2)) == 0, "A05 1a f(x)=x+2")
ok(sp.limit(fa, x, 2) == 4, "A05 1b limite 4")
ga = (sp.exp(x) - 1) / x
ok(sp.diff(sp.exp(x), x).subs(x, 0) == 1, "A05 2b exp'(0)=1")
ok(sp.limit(ga, x, 0) == 1, "A05 2b limite 1")
ok(sp.limit(1 / x, x, 0, "-") == -sp.oo and sp.limit(1 / x, x, 0, "+") == sp.oo, "A05 3 limites infinies")

# ── A06 tarif ───────────────────────────────────────────────────────────────
a = sp.symbols("a", real=True)
C1 = 2 * x + 5
C2 = Q(3, 2) * x + a
ok(C1.subs(x, 10) == 25, "A06 1a C(10)=25")
ok(sp.limit(C1, x, 10, "-") == 25, "A06 1b limite à gauche 25")
ok(sp.expand(sp.limit(C2, x, 10, "+") - (15 + a)) == 0, "A06 1b limite à droite 15+a")
ok(sp.solve(sp.Eq(15 + a, 25), a) == [10], "A06 2 a=10")
ok(C2.subs({a: 8, x: Q(21, 2)}) == Q(2375, 100), "A06 3a C(10.5)=23.75 avec a=8")
ok(Q(3, 2) * Q(21, 2) == Q(1575, 100), "A06 3a 1.5*10.5=15.75")
ok(C2.subs({a: 8, x: Q(21, 2)}) < C1.subs(x, 10), "A06 3b plus long, moins cher")
ok(15 + 8 == 23, "A06 3b limite à droite 23 avec a=8")
ok(C2.subs({a: 10, x: 20}) == 40 and C2.subs({a: 8, x: 20}) == 38, "A06 courbes : C(20)=40 / 38")

print(f"{n} assertions : toutes vérifiées.")
