"""Vérification des résultats des corrigés — « Fonctions trigonométriques · Grands classiques » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les identités sont
vérifiées en plus de points que leur degré, sur des points EXACTS du cercle (Fraction, triplets
pythagoriciens) quand c'est possible, sinon en flottants ; les variations sur des grilles fines.
Les blocs ```python des énoncés et des corrigés sont exécutés ; les blocs ```figure sont comparés à figures.py.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-sinus-cosinus/classiques/verif/assert_all.py
"""

import contextlib
import importlib.util
import io
import math
import re
import sys
from fractions import Fraction as F
from math import cos, exp, log, pi, sin, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True  # pas de __pycache__ à côté des sources
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def pres(a, b, eps=1e-9):
    return abs(a - b) <= eps


def arr(x, d, attendu):
    """x arrondi à d décimales vaut `attendu`."""
    return pres(round(x, d), attendu, 1e-12)


def grille(a, b, m=2000):
    """m - 1 points strictement entre a et b."""
    return [a + (b - a) * i / m for i in range(1, m)]


def der(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)


# Points exacts (cos ; sin) du premier quart de cercle ouvert
CERCLE = [(F(1 - t * t, 1 + t * t), F(2 * t, 1 + t * t)) for t in (F(i, 17) for i in range(1, 17))]
ok(all(c * c + s * s == 1 and c > 0 and s > 0 for c, s in CERCLE), 'points exacts du cercle')

# ---------------------------------------------------------------- C01
A = lambda t: 100 * sin(t) * (1 + cos(t))
for c, s in CERCLE:
    assert 10 * 10 * s + 2 * (10 * c * 10 * s) / 2 == 100 * s * (1 + c), 'C01 1b'
    assert c * (1 + c) - s * s == 2 * c * c + c - 1 == (2 * c - 1) * (c + 1), 'C01 2a 2b'
n += 2
ok(A(0) == 0 and pres(A(pi / 2), 100), 'C01 1c A(0), A(pi/2)')
ok(pres(A(pi / 4), 50 * sqrt(2) + 50) and arr(A(pi / 4), 1, 120.7), 'C01 1c A(pi/4)')
G = grille(0, pi / 2)
ok(all(pres(der(A, t), 100 * (2 * cos(t) ** 2 + cos(t) - 1), 1e-5) for t in G), 'C01 2a dérivée')
ok(all((2 * cos(t) - 1 > 0) == (t < pi / 3) for t in G if abs(t - pi / 3) > 1e-9), 'C01 2c signe')
ok(pres(A(pi / 3), 75 * sqrt(3)) and arr(A(pi / 3), 1, 129.9), 'C01 2c maximum')
ok(all(A(t) <= A(pi / 3) + 1e-9 for t in G), 'C01 2c maximum sur la grille')
ok(pres(10 + 20 * cos(pi / 3), 20), 'C01 2d ouverture')
hm = 10 * sin(pi / 3)
ok(all(pres(math.hypot(x, y - hm), 10) for x, y in [(-10, hm), (-5, 0), (5, 0), (10, hm)]), 'C01 2d hexagone')
ok(round(75 * sqrt(3) * 50) == 6495 and arr(75 * sqrt(3) * 50 / 1000, 1, 6.5), 'C01 3 débit')
B = lambda x, c, s: 30 * x * s - x * x * s * (2 - c)
for c, s in CERCLE + [(F(0), F(1))]:
    a, b = -s * (2 - c), 30 * s
    x0 = 15 / (2 - c)
    for x in (F(1), F(5), F(10), F(29, 2)):
        assert (30 - 2 * x) * x * s + x * c * x * s == B(x, c, s) == a * x * x + b * x, 'C01 4a'
        assert B(x, c, s) <= B(x0, c, s), 'C01 4b maximum'
    assert a < 0 and -b / (2 * a) == x0 and F(15, 2) <= x0 < 15, 'C01 4b sommet'
    assert B(x0, c, s) == -b * b / (4 * a) == 225 * s / (2 - c), 'C01 4b valeur'
    assert c * (2 - c) - s * s == 2 * c - 1, 'C01 4c'
n += 5
g1 = lambda t: sin(t) / (2 - cos(t))
ok(all(pres(der(g1, t), (2 * cos(t) - 1) / (2 - cos(t)) ** 2, 1e-7) for t in G), "C01 4c g'")
ok(all(g1(t) <= g1(pi / 3) + 1e-12 for t in G) and pres(225 * g1(pi / 3), 75 * sqrt(3)), 'C01 4d')
ok(F(15) / (2 - F(1, 2)) == 10, 'C01 4d x = 10')
R = 30 / pi
ok(arr(R, 1, 9.5) and pres(pi * R * R / 2, 450 / pi) and arr(450 / pi, 1, 143.2), 'C01 5')
ok(arr(143.2 / 129.9, 2, 1.10) and arr(450 / pi / (75 * sqrt(3)), 2, 1.10), 'C01 5 rapport')

# ---------------------------------------------------------------- C02
L = lambda t: 2.56 / sin(t) + 1.08 / cos(t)
N = lambda t: 1.08 * sin(t) ** 3 - 2.56 * cos(t) ** 3
ok(all(pres(der(L, t), N(t) / (sin(t) * cos(t)) ** 2, 1e-4) for t in grille(0.1, 1.45)), "C02 2a L'")
ok(all(N(s) < N(t) for s, t in zip(G, G[1:])), 'C02 2b N croissante')
ok(L(1e-9) > 1e9 and L(pi / 2 - 1e-9) > 1e9, 'C02 1b limites')
c0, s0 = F(3, 5), F(4, 5)
ok(c0**2 + s0**2 == 1, 'C02 2c cercle')
ok(F(108, 100) * s0**3 == F(256, 100) * c0**3 == F('0.55296'), 'C02 2c N = 0')
ok(F(256, 100) / s0 == F('3.2') and F(108, 100) / c0 == F('1.8'), 'C02 2d minimum 5')
t0 = math.acos(0.6)
ok(arr(t0, 3, 0.927) and arr(math.degrees(t0), 1, 53.1), 'C02 2d angle')
ok(all(L(t) >= 5 - 1e-12 for t in G) and pres(L(t0), 5), 'C02 2d minimum sur la grille')
ok(F('5.5') ** 2 - F('2.4') ** 2 == F('24.49') and arr(sqrt(24.49), 2, 4.95), 'C02 4b 5.50 m')
ok(F('2.4') ** 2 == F('5.76') and 25 + F('5.76') == F('30.76') and arr(sqrt(30.76), 3, 5.546), 'C02 4b borne')
ok(F('5.54') ** 2 <= F('30.76') < F('5.55') ** 2, 'C02 4b par défaut')
for p, q, r in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (15, 8, 17), (20, 21, 29)]:
    c, s = F(q, r), F(p, r)
    assert c * c + s * s == 1 and q**3 * s**3 - p**3 * c**3 == 0, 'C02 5a'
    assert p**3 / s + q**3 / c == r**3, 'C02 5b'
n += 2
p, q = 2.56 ** (1 / 3), 1.08 ** (1 / 3)
ok(pres(sqrt(p * p + q * q) ** 3, 5), 'C02 5b, retrouve 5 m')
ok(pres(sqrt(2) ** 3, 2 * sqrt(2)) and arr(2 * sqrt(2), 2, 2.83), 'C02 5b même largeur')
ok(pres(1 / sin(pi / 4) + 1 / cos(pi / 4), 2 * sqrt(2)), 'C02 5b pi/4')

# ---------------------------------------------------------------- C03
angle = lambda x, a=1, b=4: math.atan2(b, x) - math.atan2(a, x)
f = lambda x: x * x + 17 + 16 / (x * x)
X = grille(0, 20, 4000)
ok(all(pres(sin(angle(x)), 3 * x / (sqrt(x * x + 1) * sqrt(x * x + 16))) for x in X), 'C03 1c')
ok(all(0 < angle(x) < pi / 2 for x in X), 'C03 1a angle aigu')
for x in (F(i, 3) for i in range(1, 12)):
    assert 9 * x * x / ((x * x + 1) * (x * x + 16)) == 9 / f(x), 'C03 2b'
    assert 2 * x - 32 / x**3 == 2 * (x - 2) * (x + 2) * (x * x + 4) / x**3, 'C03 3a'
n += 2
ok(all(pres(der(f, x), 2 * x - 32 / x**3, 1e-3) for x in grille(0.5, 10)), "C03 3a f'")
ok(f(F(2)) == 25 and all(f(x) >= 25 - 1e-9 for x in X), 'C03 3b minimum')
ok(pres(sin(angle(2)), 3 / 5), 'C03 3b sinus')
ok(arr(angle(2), 3, 0.644) and arr(math.degrees(angle(2)), 1, 36.9), 'C03 3b angle')
ok(all(angle(x) <= angle(2) + 1e-12 for x in X), 'C03 3b maximum')
ok(f(F(1)) == f(F(4)) == 34 and pres(angle(1), angle(4)), 'C03 3c')
ok(pres(sin(angle(1)), 3 / sqrt(34)) and arr(math.degrees(angle(1)), 1, 31.0), 'C03 3c angle')
r2 = F(5, 2) ** 2
ok(r2 == F('6.25') and F(4) + F(3, 2) ** 2 == r2, 'C03 4a A et B sur le cercle')
ok(F(5, 2) ** 2 == r2, 'C03 4b tangence en (2 ; 0) seulement')
for a, b in [(F(1), F(4)), (F(4), F(9)), (F(9), F(16)), (F(1), F(25))]:
    m = F(math.isqrt(int(a * b)))
    Fx = lambda x: x * x + a * a + b * b + a * a * b * b / (x * x)
    assert m * m == a * b and Fx(m) == (a + b) ** 2, 'C03 5a minimum'
    for x in (F(1, 2), F(3), F(7), F(30)):
        assert (b - a) ** 2 * x * x / ((x * x + a * a) * (x * x + b * b)) == (b - a) ** 2 / Fx(x), 'C03 5'
        assert 2 * x - 2 * a * a * b * b / x**3 == 2 * (x * x - a * b) * (x * x + a * b) / x**3, "C03 5a F'"
        assert Fx(x) >= (a + b) ** 2, 'C03 5a F minimale'
    assert pres(sin(angle(float(m), float(a), float(b))), float((b - a) / (b + a))), 'C03 5a sinus'
n += 5
ok(F(10) * F('15.6') == 156 and arr(sqrt(156), 1, 12.5), 'C03 5b distance')
ok(F('5.6') / F('25.6') == F('0.21875') and arr(math.degrees(math.asin(0.21875)), 1, 12.6), 'C03 5b angle')
ok(pres(angle(sqrt(156), 10, 15.6), math.asin(0.21875)), 'C03 5b contrôle direct')

# ---------------------------------------------------------------- C04
g = lambda x: cos(x) - x
ok(g(0) == 1 and arr(g(1), 2, -0.46), 'C04 1a bornes')
ok(arr(g(0.739), 5, 0.00014) and arr(g(0.740), 4, -0.0015), 'C04 1a encadrement')
ok(all(g(x) > 0 for x in grille(-1, 0)) and g(-1) > 0, 'C04 1b')
lo, hi = 0.0, 1.0
for _ in range(100):
    mi = (lo + hi) / 2
    lo, hi = (mi, hi) if g(mi) > 0 else (lo, mi)
alpha = lo
ok(0.739 < alpha < 0.740 and arr(alpha, 10, 0.7390851332), 'C04 alpha')
k = sin(1)
U = [i / 200 for i in range(201)]
ok(arr(k, 4, 0.8415) and all(0 <= sin(x) <= k for x in U), 'C04 2a')
ok(all(cos(a) + k * a <= cos(b) + k * b for a, b in zip(U, U[1:])), 'C04 2b h croissante')
ok(all(0 <= cos(a) - cos(b) <= k * (b - a) + 1e-15 for a in U for b in U if a <= b), 'C04 2c')
ok(arr(cos(1), 2, 0.54), 'C04 3a cos 1')
for u0 in U:
    u = u0
    for i in range(82):
        assert 0 <= u <= 1 and abs(u - alpha) <= k**i + 1e-15, 'C04 3a 3b'
        u = cos(u)
n += 2
ok(arr(log(1e-6) / log(k), 2, 80.04) and k**81 <= 1e-6 < k**80, 'C04 4a 81')
ok(arr(-sin(alpha), 3, -0.674), 'C04 4c')
ok(pres((cos(alpha + 1e-6) - cos(alpha)) / 1e-6, -sin(alpha), 1e-5), 'C04 4c limite')
for t in (-1000.3, -7, -1, 0, 2.5, 40, 12345.6):
    v = cos(cos(t))
    assert cos(1) <= v <= 1, 'C04 5 deux appuis'
    for _ in range(100):
        v = cos(v)
    assert pres(v, alpha, 1e-12), 'C04 5 limite'
n += 2
cd = lambda x: cos(pi * x / 180)
v1, v2, v3 = cd(1), cd(cd(1)), cd(cd(cd(1)))
ok(arr(v1, 9, 0.999847695) and arr(v2, 9, 0.999847742) and arr(v3, 9, 0.999847742), 'C04 6a affichages')
ok(all(-pi / 180 <= -pi / 180 * sin(pi * x / 180) <= 0 for x in U), "C04 6b c'")
ok(all(pres(der(cd, x), -pi / 180 * sin(pi * x / 180), 1e-9) for x in U), 'C04 6b dérivée')
ok(all(abs(cd(a) - cd(b)) <= pi / 180 * abs(a - b) + 1e-15 for a in U for b in U), 'C04 6c')
ok(arr(pi / 180, 4, 0.0175) and 57 < 180 / pi < 58, 'C04 6c 57')
ok(arr(cd(1), 4, 0.9998) and cd(0) == 1, 'C04 6c valeurs de c')

# ---------------------------------------------------------------- C05
y = lambda t: 10 * exp(-0.7 * t) * cos(2.4 * t)
env = lambda t: 10 * exp(-0.7 * t)
T = 5 * pi / 6
Z = [i / 100 for i in range(2001)]
ok(all(-env(t) <= y(t) <= env(t) for t in Z), 'C05 1a')
ok(F(2) / F('2.4') == F(5, 6) and arr(T, 2, 2.62), 'C05 1b T')
ok(all(pres(y(i * T), env(i * T)) for i in range(6)), 'C05 1b contacts')
ok(all(pres(y(t + T), exp(-0.7 * T) * y(t)) for t in Z), 'C05 1c')
ok(arr(exp(-0.7 * T), 3, 0.160), 'C05 1c valeur')
Np = lambda a: 7 * cos(a) + 24 * sin(a)
dy = lambda t: -exp(-0.7 * t) * Np(2.4 * t)
ok(all(pres(der(y, t), dy(t), 1e-6) for t in Z), "C05 2a y'")
ok(all(Np(a) > 0 for a in grille(0, pi / 2)) and pres(Np(pi / 2), 24) and pres(Np(pi), -7), 'C05 2b')
H = grille(pi / 2, pi)
ok(all(Np(a) > Np(b) for a, b in zip(H, H[1:])), 'C05 2b décroissante')
ok(7 * F(-24, 25) + 24 * F(7, 25) == 0 and F(24, 25) ** 2 + F(7, 25) ** 2 == 1, 'C05 2c')
ok(F(576, 49) + 1 == F(625, 49), 'C05 2c calcul')
th = math.acos(-0.96)
ok(arr(th, 3, 2.858) and pres(sin(th), 0.28) and pi / 2 < th < pi, 'C05 2c angle')
ok(all(pres(Np(a + pi), -Np(a)) for a in Z), 'C05 3a')
t1, t2 = th / 2.4, th / 2.4 + T / 2
ok(pres(pi / 2.4, T / 2) and arr(t1, 2, 1.19) and arr(t2, 2, 2.50) and pres(t2, (th + pi) / 2.4), 'C05 3a t1 t2')
for t in grille(0, T):
    if min(abs(t - t1), abs(t - t2)) > 1e-9:
        assert (dy(t) > 0) == (t1 < t < t2), 'C05 3b signe'
n += 1
ok(pres(y(t1), -9.6 * exp(-0.7 * t1)) and arr(y(t1), 2, -4.17), 'C05 3b y1')
ok(pres(y(t2), 9.6 * exp(-0.7 * t2)) and arr(y(t2), 2, 1.67) and arr(y(T), 2, 1.60), 'C05 3b y2, y(T)')
ok(pres(dy(T), -7 * exp(-0.7 * T)) and pres(der(env, T), dy(T), 1e-6) and t2 < T, 'C05 3c')
qq = exp(-7 * pi / 24)
ok(F(7, 10) * F(5, 12) == F(7, 24) and arr(qq, 3, 0.400) and arr(T / 2, 2, 1.31), 'C05 4a q')
ok(all(pres(y(t + T / 2), -qq * y(t)) for t in Z), 'C05 4a relation')
ok(all(pres(dy(t + T / 2), -qq * dy(t)) for t in Z), 'C05 (autonome) 3 relation de la dérivée')
ok(arr(y(t1 + T), 2, -0.67), 'C05 4a troisième extremum')
ok(arr(log(100) / 0.7, 2, 6.58) and all(abs(y(t)) <= 0.1 for t in Z if t >= 6.6), 'C05 4b')
a1 = abs(y(t1))
ok(arr(10 + a1, 1, 14.2) and arr(a1 + abs(y(t2)), 1, 5.8), 'C05 5a')
for m in range(2, 12):
    ys = [10] + [y(t1 + i * T / 2) for i in range(m)]
    d = sum(abs(b - a) for a, b in zip(ys, ys[1:]))
    assert pres(d, 10 + 2 * a1 * sum(qq**i for i in range(m - 1)) + qq ** (m - 1) * a1), 'C05 5b'
n += 1
ok(arr(10 + 2 * a1 / (1 - qq), 1, 23.9), 'C05 5b limite')
long = sum(abs(y((i + 1) / 1000) - y(i / 1000)) for i in range(40000))
ok(pres(long, 10 + 2 * a1 / (1 - qq), 1e-3), 'C05 5b contrôle direct')
# y = e^(-0.7t)(10C) ; dériver e^(-0.7t)(uC + vS) donne e^(-0.7t)((-0.7u + 2.4v)C + (-0.7v - 2.4u)S)
D1 = lambda u, v: (F(-7, 10) * u + F(12, 5) * v, F(-7, 10) * v - F(12, 5) * u)
y1 = D1(F(10), F(0))
y2 = D1(*y1)
ok(y1 == (-7, -24), 'C05 6 dérivée')
ok(y2 == (F('-52.7'), F('33.6')) and F('16.8') * 2 == F('33.6') and F('4.9') - F('57.6') == F('-52.7'), 'C05 6 y″')
ok(F('1.4') * -7 == F('-9.8') and F('1.4') * -24 == F('-33.6') and F('6.25') * 10 == F('62.5'), 'C05 6 termes')
ok(y2[0] + F('1.4') * y1[0] + F('6.25') * 10 == 0 and y2[1] + F('1.4') * y1[1] == 0, 'C05 6 relation')

# ---------------------------------------------------------------- Programmes et figures
PY = re.compile(r'^( *)```python\n(.*?)^ *```$', re.M | re.S)


def programmes(dossier, nom):
    t = (DIR / dossier / f'{nom}.md').read_text()
    return ['\n'.join(li[len(m) :] for li in corps.split('\n')) for m, corps in PY.findall(t)]


def execute(code):
    s = io.StringIO()
    with contextlib.redirect_stdout(s):
        exec(code, {})  # noqa: S102 — programmes de la fiche elle-même
    return s.getvalue().split()


for d in ('sol', 'sol-en'):
    (code,) = programmes(d, 'C04-guided')
    ok(execute(code) == ['32'], f'{d} C04 programme')
    (trou,) = programmes('md' if d == 'sol' else 'en', 'C04-guided')
    complet = trou.replace('    u = ...', '    u = cos(u)').replace('    n = ...', '    n = n+1')
    ok(complet == code, f'{d} C04 programme à compléter')

spec = importlib.util.spec_from_file_location('figures', DIR / 'verif' / 'figures.py')
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
(ax, ay), (bx, by), (cx, cy) = fig.points_couloir()
ok(pres((bx - ax) * (cy - ay) - (by - ay) * (cx - ax), 0) and 0 < cx < ax, 'figure C02 : C sur [AB]')
ok(pres(math.hypot(ax - bx, ay - by), L(math.radians(fig.COULOIR_DEG))), 'figure C02 : AB = L(θ)')
ok(abs(fig.COULOIR_DEG - math.degrees(t0)) > 10 and abs(fig.GOUTTIERE_DEG - 60) > 10, 'figures : angle non optimal')
ok(fig.TABLEAU_X not in (1, 2, 4), 'figure C03 : place non optimale')
for deg in (fig.GOUTTIERE_DEG, 60):
    s4 = fig.section(deg)
    ok(all(pres(math.dist(a, b), 2) for a, b in zip(s4, s4[1:])), 'figure C01 : trois longueurs égales')
vus = 0
for d in ('md', 'en', 'sol', 'sol-en'):
    fichiers = sorted((DIR / d).glob('*.md'))
    ok(len(fichiers) == 10, f'{d} : 10 fichiers')
    for fi in fichiers:
        t = fi.read_text()
        trouves = [m.group(0) for m in fig.MOTIF.finditer(t)]
        marges = [m.group(1) for m in fig.MOTIF.finditer(t)]
        attendus = [fig.indente(b, m) for b, m in zip(fig.blocs(d, fi.stem), marges)]
        ok(trouves == attendus, f'figures de {d}/{fi.name}')
        vus += len(trouves)
ok(vus == 16, f'16 figures attendues, {vus} vues')

print(f'{n} vérifications passées')
