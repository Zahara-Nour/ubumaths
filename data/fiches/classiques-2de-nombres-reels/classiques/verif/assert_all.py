"""Vérification des résultats des corrigés — « Ensembles de nombres · Grands classiques » (2de).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les corrigés et exécutés ; celui à trous de l'énoncé
est comparé ligne à ligne à celui du corrigé.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import importlib.util
import io
import re
import textwrap
from contextlib import redirect_stdout
from decimal import Decimal, getcontext
from fractions import Fraction as Q
from math import atan, degrees, gcd, hypot, isclose, isqrt, sqrt
from pathlib import Path

getcontext().prec = 60
DIR = Path(__file__).resolve().parent.parent
n_ok = 0


def ok(cond, label):
    global n_ok
    assert bool(cond), label
    n_ok += 1


def poly(f, g, label, nb=4, plage=range(-5, 6)):
    """Identité polynomiale : égalité exacte sur assez de points (degré ⩽ 4)."""
    from itertools import product

    ok(all(f(*v) == g(*v) for v in product([Q(k, 2) for k in plage], repeat=nb)), label)


def irreductible(p, q):
    return gcd(p, q) == 1


def division(p, q):
    """Chiffres et restes successifs de la partie décimale, jusqu'au premier reste revu."""
    r, chiffres, restes = p % q, [], [p % q]
    while True:
        chiffres.append(10 * r // q)
        r = 10 * r % q
        if r == 0 or r in restes:
            return chiffres, restes + [r]
        restes.append(r)


def periodique(entier, avant, periode):
    """Fraction égale à entier,avant(periode)(periode)…"""
    d = 10 ** len(avant)
    base = Q(int(str(entier) + avant), d)
    return base + Q(int(periode), d * (10 ** len(periode) - 1))


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def programmes(dossier, nom):
    return [
        textwrap.dedent(z)
        for z in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)
    ]


# ── C01 guidée ──────────────────────────────────────────────────────────────
ok(Decimal(2).sqrt().quantize(Decimal("1e-9")) == Decimal("1.414213562"), "C01 affichage de √2")
poly(lambda k: (2 * k + 1) ** 2, lambda k: 4 * k**2 + 4 * k + 1, "C01 1a développement", 1)
poly(lambda k: (2 * k + 1) ** 2, lambda k: 2 * (2 * k**2 + 2 * k) + 1, "C01 1a impair", 1)
ok(all((n % 2 == 0) == (n**2 % 2 == 0) for n in range(500)), "C01 1b parité de n et n²")
poly(lambda k: (2 * k) ** 2, lambda k: 4 * k**2, "C01 2b", 1)
ok(all(isqrt(2 * q * q) ** 2 != 2 * q * q for q in range(1, 5000)), "C01 2 p² = 2q² sans solution")
ok(isclose((3 - sqrt(2)) + sqrt(2), 3), "C01 3c somme 3")
poly(lambda k: (3 * k + 1) ** 2, lambda k: 3 * (3 * k**2 + 2 * k) + 1, "C01 4a 3k+1", 1)
poly(lambda k: (3 * k + 2) ** 2, lambda k: 9 * k**2 + 12 * k + 4, "C01 4a 3k+2 développé", 1)
poly(lambda k: (3 * k + 2) ** 2, lambda k: 3 * (3 * k**2 + 4 * k + 1) + 1, "C01 4a 3k+2", 1)
ok(all((n % 3 == 0) == (n**2 % 3 == 0) for n in range(500)), "C01 4b")
ok(all(isqrt(3 * q * q) ** 2 != 3 * q * q for q in range(1, 5000)), "C01 4c p² = 3q² sans solution")
ok(2**2 % 4 == 0 and 2 % 4 != 0, "C01 5 contre-exemple p = 2")

# ── C01 autonome ────────────────────────────────────────────────────────────
ok(27 * 34 % 10 == 8 == 7 * 4 % 10, "C01a exemple 27 × 34")
ok({n * n % 10 for n in range(100)} == {0, 1, 4, 5, 6, 9}, "C01a chiffres d'un carré")
ok({2 * n * n % 10 for n in range(100)} == {0, 2, 8}, "C01a chiffres du double d'un carré")
ok({0, 1, 4, 5, 6, 9} & {0, 2, 8} == {0}, "C01a seul chiffre commun")
tableau = {(0,): (0, 0), (1, 9): (1, 2), (2, 8): (4, 8), (3, 7): (9, 8), (4, 6): (6, 2), (5,): (5, 0)}
for cs, (carre, double) in tableau.items():
    ok(all((c * c % 10, 2 * c * c % 10) == (carre, double) for c in cs), f"C01a tableau {cs}")
ok([c for c in range(10) if c * c % 10 == 0] == [0], "C01a p finit par 0")
ok([c for c in range(10) if 2 * c * c % 10 == 0] == [0, 5], "C01a q finit par 0 ou 5")
poly(lambda a, b, r: (a + b * r) - (5 - 3 * r), lambda a, b, r: (a - 5) + (b + 3) * r, "C01a 3b", 3)

# ── C02 guidée ──────────────────────────────────────────────────────────────
ok(division(1, 3) == ([3], [1, 1]), "C02 1a reste toujours 1")
for k in range(1, 30):
    ok(1 - Q(10**k - 1, 10**k) == Q(1, 10**k), f"C02 2a 1 − 0.9…9 ({k} chiffres)")
ok(all(Q(1, 10 ** (k + 1)) < Q(1, 10**k) for k in range(1, 30)), "C02 2c 10^-(k+1) < 10^-k")
x = periodique(0, "", "27")
ok(100 * x == 27 + x and x == Q(27, 99) == Q(3, 11) and irreductible(3, 11), "C02 3a 3/11")
u = periodique(0, "", "7")
ok(10 * u == 7 + u and u == Q(7, 9) and irreductible(7, 9), "C02 3b 7/9")
v = periodique(0, "", "123")
ok(1000 * v == 123 + v and v == Q(123, 999) == Q(41, 333) and irreductible(41, 333), "C02 3b 41/333")
ok(333 == 8 * 41 + 5, "C02 3b 333 non multiple de 41")
w = periodique(0, "", "9")
ok(10 * w == 9 + w and w == 1, "C02 3c 0.999… = 1")
y = periodique(1, "2", "34")
ok(1000 * y - 10 * y == 1234 - 12 == 1222 and y == Q(1222, 990) == Q(611, 495), "C02 4 y")
ok(611 == 13 * 47 and 495 == 3**2 * 5 * 11 and irreductible(611, 495), "C02 4 irréductible")
ok(division(3, 7) == ([4, 2, 8, 5, 7, 1], [3, 2, 6, 4, 5, 1, 3]), "C02 5a chiffres et restes")
ok(periodique(0, "", "428571") == Q(3, 7), "C02 5a développement")
for a, c, r in ((30, 4, 2), (20, 2, 6), (60, 8, 4), (40, 5, 5), (50, 7, 1), (10, 1, 3)):
    ok(divmod(a, 7) == (c, r), f"C02 5a étape {a}")
ok(all(len(division(p, 7)[0]) in (1, 6) for p in range(1, 50)), "C02 5b période")

# ── C02 autonome ────────────────────────────────────────────────────────────
z = periodique(2, "0", "45")
ok(1000 * z - 10 * z == 2045 - 20 == 2025 and z == Q(2025, 990) == Q(45, 22), "C02a z")
ok(2025 == 45 * 45 and 990 == 45 * 22 and irreductible(45, 22), "C02a z irréductible")
t = periodique(0, "24", "9")
ok(1000 * t - 100 * t == 249 - 24 == 225 and t == Q(225, 900) == Q(1, 4) == Q("0.25"), "C02a t")
ok(division(1, 13) == ([0, 7, 6, 9, 2, 3], [1, 10, 9, 12, 3, 4, 1]), "C02a 1/13 chiffres et restes")
ok(periodique(0, "", "076923") == Q(1, 13), "C02a 1/13 développement")
for a, c, r in ((10, 0, 10), (100, 7, 9), (90, 6, 12), (120, 9, 3), (30, 2, 4), (40, 3, 1)):
    ok(divmod(a, 13) == (c, r), f"C02a étape {a}")
ok(
    all(len(division(p, q)[0]) <= q - 1 for q in range(2, 60) for p in range(1, q) if division(p, q)[1][-1]),
    "C02a période d'au plus q − 1 chiffres",
)
ok(periodique(0, "4", "27") == Q(4, 10) + Q(27, 990), "C02a exemple de période 27")

# ── C03 ─────────────────────────────────────────────────────────────────────
r2 = sqrt(2)
ok(isclose(r2 / 1, 1 / (r2 / 2)), "C03 1a même forme pour √2")
ok(not isclose(1.5, 1 / (1.5 / 2)), "C03 1a un autre quotient ne convient pas")
ok(Q(10000, 2**4) == 625, "C03 2a 625 cm²")
larg = sqrt(625 / r2)
ok(round(larg, 2) == 21.02 and round(larg * r2, 2) == 29.73, "C03 2b centièmes")
ok(round(larg, 1) == 21.0 and round(larg * r2, 1) == 29.7, "C03 2b dixièmes")
ok(isclose(larg * larg * r2, 625), "C03 2b aire")
ok(Q(297, 210) == Q(99, 70) and irreductible(99, 70), "C03 3 99/70")
ok(99 == 3**2 * 11 and 70 == 2 * 5 * 7, "C03 3 décompositions")
ok(round(99 / 70, 6) == 1.414286 and round(r2, 6) == 1.414214, "C03 3 valeurs approchées")
ok(round(99 / 70 - r2, 6) == 0.000072 and 0 < 99 / 70 - r2 < 1e-4, "C03 3 écart")
ok(Q(80, 16) == 5, "C03 4 masse 5 g")
ok((20 - 5) // 5 == 3, "C03 4 trois feuilles")
ok(round(100 * r2) == 141 and round(r2, 3) == 1.414, "C03 5a 141 %")
ok(round(100 / r2) == 71 and round(1 / r2, 3) == 0.707 and isclose(1 / r2, r2 / 2), "C03 5b 71 %")
ok(isclose(r2**2, 2) and isclose((1 / r2) ** 2, 0.5), "C03 5 aires")
ok(isclose(hypot(larg, larg), larg * r2), "C03 6a le pli mesure L")
ok(round(11 / 8.5, 2) == 1.29 and round(8.5 / 5.5, 2) == 1.55 and 11 / 2 == 5.5, "C03 6b Letter")
ok(Q(100, 4) == 25 and isclose(100 * r2 / 4, 25 * r2) and round(25 * r2, 1) == 35.4, "C03a B4")
lo, la = 100 * r2, 100.0
for _ in range(4):
    lo, la = la, lo / 2
ok(isclose(lo, 25 * r2) and isclose(la, 25), "C03a quatre découpes de B0")

# ── C04 ─────────────────────────────────────────────────────────────────────
spec = importlib.util.spec_from_file_location("figures", DIR / "verif" / "figures.py")
fig = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fig)
pts = fig.spirale(18)
for i, (a, b) in enumerate(pts, 1):
    ok(isclose(hypot(a, b), sqrt(i)), f"C04 OA_{i} = √{i}")
for (a, b), (c, d) in zip(pts, pts[1:]):
    ok(isclose(hypot(c - a, d - b), 1) and abs(a * (c - a) + b * (d - b)) < 1e-9, "C04 côté 1, angle droit")
ok([i for i in range(1, 18) if isqrt(i) ** 2 == i] == [1, 4, 9, 16], "C04 1c entiers")
ok(4 * 2 == 8 and 4 * 3 == 12 and 9 * 2 == 18, "C04 2 formes a√b")
ok([k for k in (8, 12, 18) if Q(k, 2) in (1, 4, 9, 16)] == [8, 18], "C04 2 multiples de OA₂")
ok([k for k in (8, 12, 18) if Q(k, 3) in (1, 4, 9, 16)] == [12], "C04 2 multiples de OA₃")
ok(Q(12, 2) == 6 == Q(18, 3) and isqrt(6) ** 2 != 6 and Q(8, 3).denominator != 1, "C04 2 quotients non entiers")
ang = [degrees(atan(1 / sqrt(k))) for k in range(1, 18)]
ok(isclose(ang[0], 45) and round(ang[1], 1) == 35.3 and isclose(ang[2], 30), "C04 3b angles")
ok(round(sum(ang[:16]), 1) == 351.2 and round(sum(ang), 1) == 364.8, "C04 4b sommes")

progs = [programmes(d, f"C04-{v}")[0] for d in ("sol", "sol-en") for v in ("guided", "autonomous")]
ok(len(set(progs)) == 1, "C04 même programme dans les quatre corrigés")
sortie = io.StringIO()
with redirect_stdout(sortie):
    exec(progs[0], {})
nb, total = sortie.getvalue().split()
ok(nb == "16" and round(float(total), 1) == 351.2, "C04 programme exécuté")
for d in ("md", "en"):
    trous = programmes(d, "C04-guided")[0].splitlines()
    plein = progs[0].splitlines()
    ok(len(trous) == len(plein), f"C04 {d} même nombre de lignes")
    ok(
        all(re.fullmatch(re.escape(a).replace(re.escape("....."), ".+"), b) for a, b in zip(trous, plein)),
        f"C04 {d} programme à trous compatible",
    )
    ok(sum("....." in a for a in trous) == 2, f"C04 {d} deux trous")
    ok(programmes(d, "C04-autonomous")[0] == "from math import atan, degrees\n", f"C04a {d} import")

poly(lambda a, b: (a - b) * (a + b), lambda a, b: a * a - b * b, "C04 5a identité", 2)
ok(isqrt(2500) == 50 and 50**2 == 2500, "C04 5b √2500 = 50")
ecart = lambda k: Decimal(k + 1).sqrt() - Decimal(k).sqrt()
ok(all(ecart(k) < Decimal("0.01") for k in range(2500, 4000)), "C04 5b n ⩾ 2500 convient")
ok(all(ecart(k) > Decimal("0.01") for k in range(1, 2500)), "C04a 3 n ⩽ 2499 ne convient pas")
ok(4**2 - 3**2 == 7 and 2**2 + 3**2 == 13, "C04 6 √7 et √13")

# ── C05 ─────────────────────────────────────────────────────────────────────
for a in (Q(1, 4), 1, 2, 2.4, 3, 5, sqrt(2), 1 + sqrt(3)):
    a = float(a)
    rayon, centre = (1 + a) / 2, (1 + a) / 2
    h = sqrt(rayon**2 - (1 - centre) ** 2)
    ok(isclose(h, sqrt(a)), f"C05 AH = √a (a = {a})")
    ok(isclose((1 + h * h) + (a * a + h * h), (1 + a) ** 2), f"C05 2c (a = {a})")
    ok(isclose(abs(centre - 1), abs(a - 1) / 2), f"C05 3a IH (a = {a})")
ok(round(2 * sqrt(3), 1) == 3.5 and Q("3.5") / 2 == Q("1.75") and round(sqrt(3), 2) == 1.73, "C05 1 mesure")
ok(2 * (1 + 3) == 8, "C05 1 [BC] mesure 8 cm")
poly(lambda a: ((a + 1) / 2) ** 2 - ((a - 1) / 2) ** 2, lambda a: a, "C05 3b", 1)
ok(Q(1, 2) ** 2 == Q(1, 4) and Q(1, 2) > Q(1, 4), "C05 4a")
ok(all(sqrt(k / 100) > k / 100 for k in range(1, 100)), "C05 4b")
poly(lambda p, q: (p + q) ** 2 - p * p - q * q, lambda p, q: 2 * p * q, "C05 5a", 2)
ok(isqrt(2 * 8) == 4 and 4**2 == 16 and 3 * 5 == 15, "C05 5b")
ok(isclose(sqrt(r2) ** 4, 2) and round(sqrt(r2), 2) == 1.19, "C05 6a")
ok(isclose((1 + sqrt(5)) / 2, 1.618033988749895), "C05 6b")
ok(8**2 - 2**2 - 6**2 == 24 and 24 // 2 == 12 == 2 * 6, "C05a 2 AH² = 12")
ok(4 * 3 == 12 and round(2 * sqrt(3), 2) == 3.46, "C05a 2 côté 2√3")

# ── Figures : blocs des fichiers = blocs de figures.py ──────────────────────
vus = 0
for (dossier, nom), figs in fig.FIGURES.items():
    for d, en in ((dossier, False), ({"md": "en", "sol": "sol-en"}[dossier], True)):
        trouves = [textwrap.dedent(z) for z in re.findall(r"^[ ]*```figure\n.*?^[ ]*```$", lire(d, nom), re.S | re.M)]
        ok(trouves == [g(en) for g in figs], f"figure {d}/{nom}")
        vus += len(trouves)
total_figs = sum(p.read_text().count("```figure") for d in ("md", "sol", "en", "sol-en") for p in (DIR / d).glob("*.md"))
ok(vus == total_figs, "aucune figure hors de figures.py")

# ── Fichiers : 10 par dossier, mêmes formules affichées en français et en anglais ──
for fr, en in (("md", "en"), ("sol", "sol-en")):
    noms = sorted(p.name for p in (DIR / fr).glob("*.md"))
    ok(noms == sorted(p.name for p in (DIR / en).glob("*.md")) and len(noms) == 10, f"fichiers {fr}/{en}")
    for nom in noms:
        a, b = ((DIR / d / nom).read_text() for d in (fr, en))
        ok(re.findall(r"\$\$.*?\$\$", a, re.S) == re.findall(r"\$\$.*?\$\$", b, re.S), f"blocs {nom}")

print(f"✅ {n_ok} assertions")
