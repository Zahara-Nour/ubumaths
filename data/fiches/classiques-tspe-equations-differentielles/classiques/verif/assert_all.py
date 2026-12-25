"""Vérification des résultats des corrigés — « Équations différentielles · Grands classiques » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Chaque solution
annoncée est dérivée puis remplacée dans son équation ; les programmes sont lus dans les corrigés et exécutés.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-equations-differentielles/classiques/verif/assert_all.py
"""

import re
from pathlib import Path

from sympy import (E, Rational as R, S, Symbol, diff, exp, limit, ln, oo, pi,
                   simplify, solve, sqrt, symbols)

DIR = Path(__file__).resolve().parent.parent
n = 0


def ok(cond, label):
    global n
    assert bool(cond), label
    n += 1


def nul(e, label):
    ok(simplify(e) == 0, label)


def arr(e, k, v, label):
    """L'arrondi de e à k décimales est v."""
    ok(abs(float(S(e).evalf(30)) - v) <= 0.5 * 10**-k * (1 + 1e-9), f'{label} : {S(e).evalf(8)} contre {v}')


x, t, a, C, X = symbols('x t a C X', real=True)
p = Symbol('p', positive=True)

# ---------------------------------------------------------------- C01
fa, da = symbols('fa da', nonzero=True)
nul(da * ((a - fa / da) - a) + fa, 'C01 1b abscisse de T')
f = C * exp(x / 2)
nul(diff(f, x) - f / 2, 'C01 2 équation')
nul(f / diff(f, x) - 2, 'C01 2 TH = 2')
f = exp(x / 2)
ok(f.subs(x, 0) == 1, 'C01 2 f(0)')
for x0, droite, coupe in ((0, x / 2 + 1, -2), (2, E * x / 2, 0)):
    nul(f.subs(x, x0) + diff(f, x).subs(x, x0) * (x - x0) - droite, f'C01 3a tangente en {x0}')
    ok(solve(droite, x) == [coupe] and x0 - coupe == 2, f'C01 3a point T en {x0}')
nul(f.subs(x, x + 2 * ln(2)) - 2 * f, 'C01 3c doublement')
arr(2 * ln(2), 2, 1.39, 'C01 3c')
f = C * exp(-x / 2)
nul(diff(f, x) + f / 2, 'C01 4 équation')
nul(-f / diff(f, x) - 2, 'C01 4 TH = 2')
nul(1 - (-(x - 2) / 2 + x / 2), 'C01 5b solution particulière')
g = x - 2 + C * exp(-x / 2)
nul(diff(g, x) + g / 2 - x / 2, 'C01 5c solutions')
nul(diff(g, x) - (x - g) / 2, 'C01 5a pente')
ok(solve(g.subs(x, 0), C) == [2], 'C01 5c origine')
g = g.subs(C, 2)
nul(diff(g, x) - (1 - exp(-x / 2)), 'C01 6a dérivée')
ok(diff(g, x).subs(x, 0) == 0 and g.subs(x, 0) == 0 and simplify(diff(g, x, 2) - exp(-x / 2) / 2) == 0, 'C01 6a minimum')
ok(diff(g, x).subs(x, -1) < 0 < diff(g, x).subs(x, 1), 'C01 6a signes')
ok(limit(g - (x - 2), x, oo) == 0, 'C01 6b limite')
# Figure : tangente en M(1.6 ; e^0.8), T(-0.4 ; 0)
m = exp(R(8, 10))
arr(m, 4, 2.2255, 'C01 figure M')
ok(R(16, 10) - 2 == R(-4, 10), 'C01 figure T')
for xx, yy in ((-0.8, -0.4451), (2.7, 3.4494)):
    ok(abs(float(m + m / 2 * (xx - 1.6)) - yy) < 2e-4, 'C01 figure tangente')

# ---------------------------------------------------------------- C02
y = 1 / (C - t)
nul(diff(y, t) - y**2, 'C02 1c réciproque')
nul(diff(1 / y, t) + 1, "C02 1a z' = -1")
f = 1 / (1 - t)
nul(diff(f, t) - f**2, 'C02 2a')
ok(f.subs(t, 0) == 1 and limit(f, t, 1, '-') == oo, 'C02 2a 2b')
ok(diff(exp(t), t) == exp(t) and limit(exp(t), t, oo) == oo, 'C02 2c')
ok((1 - t).subs(t, 1) == 0, 'C02 3b z(1) = 0')
y = 1 / (1 / p - t)
nul(diff(y, t) - y**2, 'C02 4a')
ok(y.subs(t, 0) == p and limit(1 / (R(1, 3) - t), t, R(1, 3), '-') == oo, 'C02 4a explosion')
nul(1 / (1 / X - t) - X / (1 - X * t), 'C02 4a autre écriture')
nul(diff(X / (1 - X * t), t) - (X / (1 - X * t)) ** 2, 'C02 autonome 2')
nul(1 / (2 * p) - (1 / p) / 2, 'C02 4a deux fois plus tôt')
y = -1 / (1 + t)
nul(diff(y, t) - y**2, 'C02 4b')
ok(y.subs(t, 0) == -1 and limit(y, t, oo) == 0, 'C02 4b')
ok(limit(1 / (-R(1, 3) - t), t, oo) == 0, 'C02 autonome A < 0')
for d in ('sol', 'sol-en'):
    code = re.search(r'```python\n(.*?)```', (DIR / d / 'C02-guided.md').read_text(), re.S).group(1)
    ns = {}
    exec(re.sub(r'(?m)^ {6}', '', code), ns)
    for k, dec, v in ((10, 2, 6.13), (100, 1, 30.4), (1000, 0, 193)):
        arr(ns['euler'](k), dec, v, f'C02 5b euler({k})')
    ok(ns['euler'](10**5) > 10 * ns['euler'](1000), 'C02 5b grandit encore')
P = 200 / (2027 - t)
nul(diff(P, t) - P**2 / 200, 'C02 6a')
nul(P**2 - 40000 / (2027 - t) ** 2, 'C02 autonome 4')
for an, v in ((1700, 0.61), (1800, 0.88), (1900, 1.57), (1960, 2.99), (2000, 7.41), (2020, 28.57)):
    arr(P.subs(t, an), 2, v, f'C02 6b {an}')
ok(P.subs(t, 2020) > 3 * R(78, 10), 'C02 6b plus de trois fois')
nul(P.subs(t, t + (2027 - t) / 2) - 2 * P, 'C02 6c doublement')
ok(R(2027 - 1700, 2) == R(1635, 10) and R(2027 - 1960, 2) == R(335, 10), 'C02 6c durées')
nul(exp(p * (t + ln(2) / p)) - 2 * exp(p * t), 'C02 6c exponentielle')

# ---------------------------------------------------------------- C03
ok(20 * 5 == 100 and R(20, 1000) == R(1, 50), 'C03 1 bilan')
Q = 5000 * (1 - exp(-t / 50))
nul(diff(Q, t) - (100 - Q / 50), 'C03 2a')
nul(diff(Q, t) - 100 * exp(-t / 50), 'C03 2b dérivée')
ok(Q.subs(t, 0) == 0 and limit(Q, t, oo) == 5000, 'C03 2b')
nul(Q.subs(t, 50 * ln(5)) - 4000, 'C03 2c')
arr(50 * ln(5), 1, 80.5, 'C03 2c')
arr(50 * ln(5), 2, 80.47, 'C03 2c courbe')
r = 5000 * exp(-t / 50)
nul(diff(r, t) + r / 50, 'C03 3a')
ok(r.subs(t, 0) == 5000, 'C03 3a')
nul(r.subs(t, 50 * ln(50)) - 100, 'C03 3b')
arr(50 * ln(50), 1, 195.6, 'C03 3b')
arr(1000 * ln(50), 0, 3912, 'C03 3b volume')
s = 500000 / (100 + t)
nul(diff(s, t) + 10 * s / (1000 + 10 * t), 'C03 4b')
nul(diff(s, t) + s / (100 + t), 'C03 4c')
nul(diff((100 + t) * s, t), 'C03 4c P constante')
ok(s.subs(t, 0) == 5000 and s.subs(t, 100) == 2500 and 1000 + 10 * 100 == 2000, 'C03 4d')
ok(R(2500, 2000) == R(125, 100), 'C03 4d 1.25')
arr(r.subs(t, 100), 0, 677, 'C03 4d R(100)')
arr(r.subs(t, 100) / 1000, 2, 0.68, 'C03 4d 0.68')

# ---------------------------------------------------------------- C04
g98, k14, k02, k28 = R(98, 10), R(14, 10), R(2, 10), R(28, 10)
ok(diff(R(49, 10) * t**2, t) == g98 * t, 'C04 1a')
tc = R(100, 7)
ok(R(49, 10) * tc**2 == 1000 and g98 * tc == 140 and 140 * R(36, 10) == 504 and 140 / 7 == 20, 'C04 1b')
arr(tc, 1, 14.3, 'C04 1b')
v = 7 * (1 - exp(-k14 * t))
nul(diff(v, t) - (g98 - k14 * v), 'C04 2a')
nul(diff(v, t) - g98 * exp(-k14 * t), 'C04 2b')
ok(v.subs(t, 0) == 0 and limit(v, t, oo) == 7, 'C04 2b')
d = 7 * t - 5 * (1 - exp(-k14 * t))
nul(diff(d, t) - v, 'C04 2c')
ok(d.subs(t, 0) == 0, 'C04 2c')
t1 = ln(100) / k14
nul(v.subs(t, t1) - R(693, 100), 'C04 2d')
arr(t1, 1, 3.3, 'C04 2d')
arr(d.subs(t, t1), 1, 18.1, 'C04 2d distance')
ok(solve(g98 - k02 * X**2, X) == [-7, 7], 'C04 3a')
vt = Symbol('vt', nonnegative=True)
u = (7 - vt) / (7 + vt)
nul(diff(u, vt) + 14 / (7 + vt) ** 2, 'C04 3b dérivée')
nul(diff(u, vt) * (g98 - k02 * vt**2) + k28 * u, "C04 3b u' = -2.8u")
ok(u.subs(vt, 0) == 1, 'C04 3b u(0)')
e = exp(-k28 * t)
v = 7 * (1 - e) / (1 + e)
nul(diff(v, t) - (g98 - k02 * v**2), 'C04 3c équation')
nul((7 - v) / (7 + v) - e, 'C04 3c u')
nul(diff(v, t) - R(392, 10) * e / (1 + e) ** 2, 'C04 3c vérification')
ok(v.subs(t, 0) == 0 and limit(v, t, oo) == 7, 'C04 3c')
t2 = ln(199) / k28
ok(R(7, 100) / R(1393, 100) == R(1, 199), 'C04 3d')
nul(v.subs(t, t2) - R(693, 100), 'C04 3d')
arr(t2, 1, 1.9, 'C04 3d')
ok(t2 < t1, 'C04 3d plus tôt')
nul(v - (7 - 14 * e / (1 + e)), 'C04 4a')
nul((1 - X) / (1 + X) - (1 - 2 * X / (1 + X)), 'C04 autonome égalité')
nul(v - (7 + 5 * diff(1 + e, t) / (1 + e)), 'C04 4b')
d2 = 7 * t + 5 * ln(1 + e) - 5 * ln(2)
nul(diff(d2, t) - v, 'C04 4b distance')
ok(d2.subs(t, 0) == 0, 'C04 4b')
nul(d2.subs(t, t2) - (7 * t2 + 5 * ln(R(200, 199)) - 5 * ln(2)), 'C04 4c')
arr(d2.subs(t, t2), 1, 9.8, 'C04 4c')
nul(R(49, 10) * (100 * sqrt(2) / 7) ** 2 - 2000, 'C04 5')
nul(g98 * 100 * sqrt(2) / 7 - 140 * sqrt(2), 'C04 5')
arr(140 * sqrt(2), 0, 198, 'C04 5')

# ---------------------------------------------------------------- C05
k196, h0 = R(196, 10), R(25, 10)
ok(sqrt(k196 * h0) == 7 and (R(100) / 2) ** 2 == 2500, 'C05 1a')
T = R(12500, 7)
ok(simplify(5000 * sqrt(h0) / sqrt(k196) - T) == 0 and sqrt(R(25, 196)) == R(5, 14), 'C05 2b')
arr(T, 0, 1786, 'C05 2b')
ok(round(float(T)) == 29 * 60 + 46, 'C05 2b 29 min 46 s')
hp = Symbol('hp', positive=True)
nul(-sqrt(k196 * hp) / 2500 / (2 * sqrt(hp)) + sqrt(k196) / 5000, "C05 2a z'")
z = sqrt(h0) - sqrt(k196) / 5000 * t
nul(z - sqrt(h0) * (1 - t / T), 'C05 2c')
h = h0 * (1 - t / T) ** 2
nul(diff(h, t) + R(7, 2500) * (1 - t / T), 'C05 2c dérivée')
nul(k196 * h - (7 * (1 - t / T)) ** 2, 'C05 2c racine')
ok(h.subs(t, 0) == h0 and h.subs(t, T) == 0 and 5 / T == R(7, 2500), 'C05 2c')
tm = T * (1 - 1 / sqrt(2))
nul(h.subs(t, tm) - R(125, 100), 'C05 3a')
arr(tm, 0, 523, 'C05 3a')
ok(tm < T / 3 and h.subs(t, T / 2) == R(625, 1000) == h0 / 4, 'C05 3a')
ok(h0 / R(7, 2500) == R(6250, 7) == T / 2, 'C05 3b')
arr(R(6250, 7), 0, 893, 'C05 3b')
T0 = Symbol('T0', positive=True)
fg = h0 * ((T0 - t) / T) ** 2
nul(fg / (t - T0) + h0 * (T0 - t) / T**2, 'C05 4a taux')
ok(limit(-h0 * (T0 - t) / T**2, t, T0) == 0, 'C05 4a limite')
nul(diff(fg, t) + R(7, 2500) * (T0 - t) / T, 'C05 4b dérivée')
nul(k196 * fg - (7 * (T0 - t) / T) ** 2, 'C05 4b racine')
rr, w, tr = symbols('r w s', positive=True)
sol = (pi * rr**2 * w / tr) ** 2 / k196
nul(sol - pi**2 * w**2 / (k196 * tr**2) * rr**4, 'C05 5a')
ok(R(4, 10) / R(2, 10) ** 4 == 250, 'C05 5b K')
rm = sqrt(sqrt(R(8, 10000)))
nul(250 * rm**4 - R(2, 10), 'C05 5b')
arr(rm, 3, 0.168, 'C05 5b')
ok(sqrt(k196 * R(4, 10)) == R(28, 10) and R(1, 10) / 3600 == R(1, 36000), 'C05 5c')
aire = pi * R(4, 100) / (36000 * R(28, 10))
arr(aire * 10**6, 2, 1.25, 'C05 5c mm²')
nul(pi**2 * R(1, 36000) ** 2 / (k196 * aire**2) - 250, 'C05 5c cohérence avec K')
ok(R(40, 10) == 4, 'C05 5c 4 heures')

# ---------------------------------------------------------------- Fichiers : mêmes mathématiques en français et en anglais
for fr, en in (('md', 'en'), ('sol', 'sol-en')):
    noms = sorted(q.name for q in (DIR / fr).glob('*.md'))
    ok(len(noms) == 10 and noms == sorted(q.name for q in (DIR / en).glob('*.md')), 'fichiers')
    for nom in noms:
        A, B = ((DIR / dd / nom).read_text() for dd in (fr, en))
        for motif in (r'\$\$.*?\$\$', r'(?m)^ *(?:\d+\.|[a-z]\.)(?= |$)', r'```python.*?```'):
            ok(re.findall(motif, A, re.S) == re.findall(motif, B, re.S), f'{nom} : {fr} et {en} diffèrent ({motif})')
        for motif in (r'(?<!\$)\$[^$\n]+\$(?!\$)', r'~[^~\n]+~'):
            x1, x2 = (sorted(re.findall(motif, q)) for q in (A, B))
            ecart = [q for q in set(x1) | set(x2) if x1.count(q) != x2.count(q)]
            ok(not ecart, f'{nom} : formules différentes {ecart}')

print(f'{n} vérifications, toutes passées.')
