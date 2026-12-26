"""Vérification des résultats des corrigés — « Limites de fonctions · Grands classiques » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les identités
sont vérifiées en Fraction (plus de points que le degré), les valeurs approchées en Decimal, les
limites par des valeurs de plus en plus proches et par les encadrements écrits.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-limites-fonctions/classiques/verif/assert_all.py
"""

import math
import re
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
getcontext().prec = 60
D = Decimal
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def sig(x, k):
    """x arrondi à k chiffres significatifs (demi supérieur), en Decimal."""
    x = D(x)
    q = D(1).scaleb(x.adjusted() - k + 1)
    return x.quantize(q, rounding='ROUND_HALF_UP')


# ---------------------------------------------------------------- C01
M = D('0.511')


def E(x):
    return M * (1 / (1 - x * x).sqrt() - 1)


def C(x):
    return M * x * x / 2


for x, e, c in [('0.1', '0.00257', '0.00256'), ('0.5', '0.0791', '0.0639'), ('0.9', '0.661', '0.207'),
                ('0.99', '3.11', '0.250'), ('0.999', '10.9', '0.255')]:
    ok(sig(E(D(x)), 3) == D(e), f'C01 1a E({x})')
    ok(sig(C(D(x)), 3) == D(c), f'C01 1a C({x})')
ok(3 < E(D('0.9')) / C(D('0.9')) < D('3.3'), 'C01 1b trois fois plus grande')
grille = [D(i) / 1000 for i in range(1000)]
ok(all(E(a) < E(b) for a, b in zip(grille, grille[1:])), 'C01 2a E strictement croissante')
ok(all(E(1 - D(10) ** -(2 * k)) > D(10) ** (k - 1) for k in range(2, 20)), 'C01 2b limite infinie en 1')
ok(C(D(1)) == D('0.2555'), 'C01 2d limite de C')
for s in (F(i, 23) for i in range(1, 23)):  # s² = 1 − x²
    ok(1 / s - 1 == (1 - s * s) / (s * (1 + s)), 'C01 3a identité')
for x in grille[1:]:
    s = (1 - x * x).sqrt()
    assert 1 - x * x <= s <= 1 and abs(E(x) / C(x) - 2 / (s * (1 + s))) < D('1e-45'), 'C01 3b, 3c'
n += 2
ok(abs(E(D('1e-8')) / C(D('1e-8')) - 1) < D('1e-15'), 'C01 3c limite 1')


def V(y):
    g = 1 + y / M
    return (1 - 1 / (g * g)).sqrt()


for y in map(D, ('0', '0.01', '0.511', '3', '1000', '104500')):
    g = 1 + y / M
    ok(abs(E(V(y)) - y) < D('1e-30') and 0 <= V(y) < 1, 'C01 4a V réciproque')
    ok(1 - 1 / g**2 <= V(y) <= 1, 'C01 4b encadrement')
ok(1 - V(D('1e12')) < D('1e-24'), 'C01 4b limite 1')
ok(abs(V(M) - D(3).sqrt() / 2) < D('1e-50') and sig(V(M), 3) == D('0.866'), 'C01 4c')
ok(abs(C(D(2).sqrt()) - M) < D('1e-50') and sig(D(2).sqrt(), 3) == D('1.41'), 'C01 4c classique')
g = 1 + D(104500) / M
x = V(D(104500))
ok(round(g) == 204502, 'C01 5a g')
ok(round(x, 12) == D('0.999999999988'), 'C01 5a affichage')
ok(abs((1 - x) - 1 / (g * g * (1 + x))) < D('1e-50'), 'C01 5b')
ok(1 / (2 * g * g) <= 1 - x <= 1 / (g * g), 'C01 5b encadrement')
c = D(300000000)
ok(sig(c / g**2, 3) == D('0.00717'), 'C01 5c majorant')
ok(D('0.0035') <= c / (2 * g * g) and c / (g * g) <= D('0.0072'), 'C01 5c encadrement')
ok(sig(c * (1 - x), 2) == D('0.0036') and c * (1 - x) < D('0.01'), 'C01 5c écart')

# ---------------------------------------------------------------- C02


def I(x, f=50):
    return F(f) * x / (x - f)


def L(x, f=50):
    return F(f) * x / (f - x)


for f0 in (F(20), F(50), F(135, 2)):
    for k in range(1, 12):
        x = f0 + F(k * k, 3)
        ok(1 / x + 1 / I(x, f0) == 1 / f0, 'C02 relation')
        ok(I(x, f0) == f0 + f0**2 / (x - f0), 'C02 forme décomposée')
        dist = x + I(x, f0)
        ok(dist == x * x / (x - f0) and dist - 4 * f0 == (x - 2 * f0) ** 2 / (x - f0), 'C02 distance objet-image')
        z = f0 * F(k, 12)
        ok(L(z, f0) / z == f0 / (f0 - z) and L(z, f0) == -I(z, f0), 'C02 loupe')
    ok(I(2 * f0, f0) == 2 * f0, 'C02 image de même taille')
    ok(L(4 * f0 / 5, f0) / (4 * f0 / 5) == 5, 'C02 grossissement 5')
ok(all(I(F(a)) > I(F(a + 1)) for a in range(51, 500)), 'C02 1b décroissante')
ok(I(F(450)) == F('56.25') and I(F(450)) - 50 == F('6.25'), 'C02 3a')
ok(I(F(25050)) - 50 == F('0.1') and I(F(25049)) - 50 > F('0.1') > I(F(25051)) - 50, 'C02 3b')
ok(0 < I(F(10**9)) - 50 < F(1, 10**5) and I(50 + F(1, 10**6)) > 10**9, 'C02 2 limites')
ok(100 + I(F(100)) == 200 and I(F(100)) == 100, 'C02 4b 4c')
ok(180 < 200, 'C02 4d')
ok(L(F(25)) / 25 == 2 and L(F(40)) / 40 == 5, 'C02 5b')
ok(L(F(1, 10**6)) < F(2, 10**6) and L(50 - F(1, 10**6)) > 10**9, 'C02 5a limites')
# Figure : objet (−5 ; 1.5), foyers ±2, image (10/3 ; −1), trois rayons
xi, yi = F(10, 3), F(-1)
ok(F(1, 5) + 1 / xi == F(1, 2), 'C02 figure : relation')
ok(F(3, 2) / -5 == yi / xi, 'C02 figure : rayon par le centre')
ok(F(3, 2) * (1 - xi / 2) == yi, "C02 figure : rayon par F'")
ok(F(3, 2) - F(3, 2) / 3 * 5 == yi, 'C02 figure : rayon par F')

# ---------------------------------------------------------------- C03
f = lambda x: math.sin(1 / x)
for k in (10, 100, 1000):
    ok(abs(f(1 / (k * math.pi))) < 1e-9, f'C03 1a k={k}')
for k in range(200):
    ok(F(4 * k + 1, 2) == F(1, 2) + 2 * k, 'C03 1b inverse de b_k (en multiples de pi)')
    ok(abs(f(2 / ((4 * k + 1) * math.pi)) - 1) < 1e-9, 'C03 1b f(b_k) = 1')
ok([k for k in range(1, 2000) if 0.001 <= 1 / (k * math.pi) <= 1] == list(range(1, 319)), 'C03 2b 318 zéros')
ok(round(1000 / math.pi, 1) == 318.3, 'C03 2b 1000/pi')
for i in range(0, 4001):
    t = i / 200
    assert t - t**3 / 6 <= math.sin(t) + 1e-15 and math.sin(t) <= t, 'C03 4 encadrement admis'
    x = (i + 1) / 100
    assert 1 / x - 1 / (6 * x**3) <= f(x) + 1e-12 and f(x) <= 1 / x, 'C03 4a'
    assert 1 - 1 / (6 * x * x) <= x * f(x) + 1e-12 and x * f(x) <= 1, 'C03 4b'
    assert -x <= x * f(x) <= x and -x * x <= x * x * f(x) <= x * x, 'C03 5a, 5c'
n += 4
ok(abs(f(1e6)) < 2e-6 and abs(1e6 * f(1e6) - 1) < 1e-9, 'C03 4 limites en +infini')
# Tracés : bornes = zéros, et au moins 20 pas de tracé par oscillation la plus serrée (300 pas par morceau)
P = 1 / math.pi
for a, b in [(P / 16, P / 8), (P / 8, P / 4), (P / 4, P), (P, 1)]:
    ok(abs(f(a)) < 1e-9, 'C03 courbe : borne = zéro')
    ok(2 * math.pi * a * a / ((b - a) / 300) > 20, 'C03 courbe : tracé assez fin')
ok(0.035 < P / 8 < 0.045 and 0.0195 < P / 16 < 0.0205, 'C03 légendes : début des tracés')

# ---------------------------------------------------------------- C04


def fd(x):
    return (-1 / D(x)).exp() if x > 0 else D(0)


def s(x):
    return fd(x) / (fd(x) + fd(1 - x))


ok((-1 / D('1e-3')).exp() < D('1e-400') and (1 / D('1e-3')).exp() > D('1e400'), 'C04 1a')
ok(all(abs((-1 / D(v)).exp() - 1) < D('1e-8') for v in ('1e9', '-1e9')), 'C04 1b')
pts = [D(i) / 100 for i in range(1, 500)]
ok(all(fd(a) < fd(b) for a, b in zip(pts, pts[1:])) and all(0 < fd(a) < 1 for a in pts), 'C04 2a 2b')
ok(sig(fd(D('0.1')), 2) == D('0.000045'), 'C04 2c f(0.1)')
ok(sig(fd(D('0.07')), 2) == D('6.2E-7') and fd(D('0.07')) < D('1e-6'), 'C04 2c f(0.07)')
for p in range(1, 13):
    for v in ('0.5', '0.1', '0.01'):
        X = 1 / D(v)
        ok(abs(fd(D(v)) / D(v) ** p / (X**p / X.exp()) - 1) < D('1e-50'), 'C04 3a identité')
    ok(fd(D('0.001')) / D('0.001') ** p < D('1e-300'), 'C04 3a limite')
    ok(s(D('0.001')) / D('0.001') ** p < D('1e-300'), 'C04 5d limite')
ok(sig(fd(D(1) / 20), 2) == D('2.1E-9') and sig((D(1) / 20) ** 10, 2) == D('9.8E-14'), 'C04 3c 1/20')
ok(sig(fd(D(1) / 50), 2) == D('1.9E-22') and sig((D(1) / 50) ** 10, 2) == D('1.0E-17'), 'C04 3c 1/50')
ok(fd(D(1) / 20) > (D(1) / 20) ** 10 and fd(D(1) / 50) < (D(1) / 50) ** 10, 'C04 3c comparaison')
ok([p for p in range(1, 30) if D('1e-9') ** (10 - p) < D('1e-6')] == list(range(1, 10)), 'C04 3d')
ok(all(fd(a) < a * a for a in pts), 'C04 courbe : f sous x²')
ok(fd(D('0.21')) < D('0.21') ** 3 and fd(D('0.22')) < D('0.22') ** 3 * D('1.01') and fd(D('0.23')) > D('0.23') ** 3,
   'C04 courbe : croisement avec x³ vers 0.22')
ok(all(fd(a) < a**3 for a in (D(i) / 1000 for i in range(1, 215))), 'C04 courbe : f sous x³ ensuite')
for i in range(-200, 301):
    a = D(i) / 100
    assert fd(a) + fd(1 - a) > 0 and abs(s(a) + s(1 - a) - 1) < D('1e-50'), 'C04 5a 5b'
    assert (i > 0 or s(a) == 0) and (i < 100 or s(a) == 1), 'C04 5a valeurs'
    if 0 < i <= 50:
        assert 0 < s(a) <= D(2).exp() * fd(a) * (1 + D('1e-50')) and fd(1 - a) >= D(-2).exp(), 'C04 5c'
n += 3
ok(s(D('0.5')) == D('0.5'), 'C04 5b s(1/2)')
ok(round(s(D('0.2')), 3) == D('0.023') and round(s(D('0.3')), 3) == D('0.130'), 'C04 5b valeurs')
ok(1 / (1 - D('0.2')) == D('1.25') and 1 / D('0.2') == 5, 'C04 5b exposants')

# ---------------------------------------------------------------- Fichiers : mêmes mathématiques en français et en anglais
for fr, en in (('md', 'en'), ('sol', 'sol-en')):
    noms = sorted(p.name for p in (DIR / fr).glob('*.md'))
    ok(len(noms) == 8 and noms == sorted(p.name for p in (DIR / en).glob('*.md')), 'fichiers')
    for nom in noms:
        a, b = ((DIR / d / nom).read_text() for d in (fr, en))
        for t in (r'\$\$.*?\$\$', r'(?m)^ *(?:\d+\.|[a-z]\.)(?= |$)'):
            ok(re.findall(t, a, re.S) == re.findall(t, b, re.S), f'{nom} : {fr} et {en} diffèrent ({t})')
        for t in (r'(?<!\$)\$[^$\n]+\$(?!\$)', r'~[^~\n]+~'):
            x1, x2 = (sorted(re.findall(t, z)) for z in (a, b))
            diff = [z for z in set(x1) ^ set(x2)] + [z for z in set(x1) & set(x2) if x1.count(z) != x2.count(z)]
            diff = [z for z in diff if z not in ('~x~',)]  # « x~-axis » : lettre en plus en anglais
            ok(not diff, f'{nom} : formules différentes {diff}')

print(f'{n} vérifications, toutes passées.')
