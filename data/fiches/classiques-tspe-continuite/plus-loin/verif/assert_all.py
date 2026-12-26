"""Vérification des résultats des corrigés — « Pour aller plus loin », continuité (Tle spé).

UNE assertion par résultat vérifiable des corrigés (sol/ et sol-en/, mêmes nombres). Un nombre
n'est ni rationnel ni irrationnel en virgule flottante : les réels de la forme r + s√2 (r et s
rationnels) sont donc représentés exactement, ce qui rend la fonction de Dirichlet calculable.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import json
import math
import re
from collections import Counter
from fractions import Fraction as F
from functools import total_ordering
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


@total_ordering
class R2:
    """Réel r + s√2, avec r et s rationnels : rationnel si et seulement si s = 0."""

    def __init__(self, r, s=0):
        self.r, self.s = F(r), F(s)

    @staticmethod
    def de(x):
        return x if isinstance(x, R2) else R2(x)

    def __add__(self, o):
        o = R2.de(o)
        return R2(self.r + o.r, self.s + o.s)

    def __neg__(self):
        return R2(-self.r, -self.s)

    def __sub__(self, o):
        return self + (-R2.de(o))

    def __mul__(self, o):
        o = R2.de(o)
        return R2(self.r * o.r + 2 * self.s * o.s, self.r * o.s + self.s * o.r)

    def signe(self):
        r, s = self.r, self.s
        if r >= 0 and s >= 0:
            return int(r > 0 or s > 0)
        if r <= 0 and s <= 0:
            return -1
        plus_grand = r * r > 2 * s * s  # |r| > |s|√2
        return (1 if r > 0 else -1) if plus_grand else (1 if s > 0 else -1)

    def __eq__(self, o):
        return (self - o).signe() == 0

    def __lt__(self, o):
        return (self - o).signe() < 0

    def __abs__(self):
        return -self if self.signe() < 0 else self

    def rationnel(self):
        return self.s == 0

    def entiere(self):
        k = math.floor(float(self.r) + float(self.s) * math.sqrt(2))
        while R2(k) > self:
            k -= 1
        while R2(k + 1) <= self:
            k += 1
        return k


RAC2 = R2(0, 1)
REELS = [R2(F(p, 3), F(s, 5)) for p in range(-5, 6) for s in range(-4, 5)]


def troncature(x, n):
    return F((R2.de(x) * 10**n).entiere(), 10**n)


# ── Fichiers : les cinq variantes, en quatre exemplaires, mêmes formules en français et en anglais ──
VARIANTES = ["P01-guided", "P01-autonomous", "P02-guided", "P02-autonomous", "P03-guided"]
for dossier in ("md", "sol", "en", "sol-en"):
    ok(sorted(f.stem for f in (ICI / dossier).glob("*.md")) == sorted(VARIANTES), f"fichiers {dossier}")
cles = [e["key"] for e in json.loads(lire("plan.json"))["exercises"]]
ok(cles == ["P01", "P02", "P03"], "clés du plan")


def formules(texte):
    texte = texte.replace("vraie au rang ~0~", "vraie pour ~n=0~")  # « true for ~n=0~ » en anglais
    blocs = re.findall(r"\$\$.+?\$\$|\$[^$]+\$|~[^~]+~", texte, re.S)
    normalise = [
        re.sub(r"\s+", " ", b)
        .replace(r"\text{si }", r"\text{if }")
        .replace("est rationnel", "is rational")
        .replace("est irrationnel", "is irrational")
        for b in blocs
    ]
    return Counter(normalise)


for v in VARIANTES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = formules(lire(f"{fr}/{v}.md")), formules(lire(f"{en}/{v}.md"))
        ok(a == b, f"{v} : formules différentes {fr}/{en} : {(a - b) + (b - a)}")
        ok(sum(a.values()) > 30, f"{v} {fr} : formules trouvées")
        retraits = [re.findall(r"^ *(?:\d\.|[a-c]\.)", lire(f"{d}/{v}.md"), re.M) for d in (fr, en)]
        ok(retraits[0] == retraits[1], f"{v} {fr}/{en} même numérotation")


# ── P01 : dichotomie ──
def dichotomie(f, a, b, etapes):
    """La construction de l'énoncé, mot pour mot (exacte avec des Fraction)."""
    suite = [(a, b)]
    for _ in range(etapes):
        m = (a + b) / 2
        if f(m) <= 0:
            a = m
        else:
            b = m
        suite.append((a, b))
    return suite


def cube(x):
    return x**3 - 2


ok((cube(F(1)), cube(F(2))) == (-1, 6), "P01 1a g(1), g(2)")
ok(cube(F(3, 2)) == F(27, 8) - 2 == F(11, 8), "P01 1a g(3/2)")
ok(cube(F(5, 4)) == F(125, 64) - 2 == F(-3, 64), "P01 1b g(5/4)")
ok(f"{float(cube(F(11, 8))):.3f}" == "0.600", "P01 1b g(11/8)")
ok(f"{float(cube(F(21, 16))):.3f}" == "0.261", "P01 1b g(21/16)")
s = dichotomie(cube, F(1), F(2), 40)
ok(
    s[1:5] == [(1, F(3, 2)), (F(5, 4), F(3, 2)), (F(5, 4), F(11, 8)), (F(5, 4), F(21, 16))],
    "P01 quatre étapes",
)
ok(s[4][1] - s[4][0] == F(1, 16), "P01 1c longueur")


def u(x):
    return -1 if x < F(1, 3) else 1


def v2(x):
    return x * x - 2


# Construction : f(a) ≤ 0 ≤ f(b), y compris les cas d'égalité (f(a) = 0, f(b) = 0, f(m) = 0, f nulle)
CAS = [
    ("cube", cube, F(1), F(2)),
    ("u", u, F(0), F(1)),
    ("v", v2, F(1), F(2)),
    ("racine au milieu", lambda x: x - F(1, 2), F(0), F(1)),
    ("racine en a", lambda x: x, F(0), F(1)),
    ("racine en b", lambda x: x - 1, F(0), F(1)),
    ("nulle", lambda x: F(0), F(-2), F(5)),
    ("trois racines", lambda x: (x + 1) * x * (x - 1), F(-2), F(3)),
    ("k - f décroissante", lambda x: 5 - (7 - x**3), F(0), F(2)),
]
for nom, f, a, b in CAS:
    s = dichotomie(f, a, b, 40)
    ok(f(a) <= 0 <= f(b), f"P01 {nom} : hypothèse")
    ok(all(a <= x <= y <= b and f(x) <= 0 <= f(y) for x, y in s), f"P01 2a {nom}")
    ok(all(y - x == (b - a) / 2**n for n, (x, y) in enumerate(s)), f"P01 2b {nom}")
    ok(all(s[n][0] <= s[n + 1][0] for n in range(40)), f"P01 3a {nom} croissante")
    if nom != "u":
        ok(abs(f(s[-1][0])) < F(1, 10**9) and abs(f(s[-1][1])) < F(1, 10**9), f"P01 4 {nom} f(c) = 0")

s = dichotomie(u, F(0), F(1), 60)
ok(all(x < F(1, 3) <= y for x, y in s), "P01 6a a_n < 1/3 ≤ b_n")
ok(all(u(x) == -1 and u(y) == 1 for x, y in s) and u(F(1, 3)) == 1, "P01 6a images")
ok(F(1, 3) - s[-1][0] < F(1, 10**15) and s[-1][1] - F(1, 3) < F(1, 10**15), "P01 6a limite 1/3")
s = dichotomie(v2, F(1), F(2), 60)
ok(v2(1) == -1 and v2(2) == 2, "P01 6b v(1), v(2)")
ok(all(isinstance(x, F) and isinstance(y, F) and x * x < 2 < y * y for x, y in s), "P01 6b rationnels")
ok(abs(float(s[-1][0]) - math.sqrt(2)) < 1e-15, "P01 6b limite √2")
ok(all(p * p != 2 * q * q for q in range(1, 400) for p in range(1, 800)), "P01 6c pas de rationnel")

# ── P02 : f(x + y) = f(x) + f(y) ──
PTS = [F(i, 7) for i in range(-15, 16)]
for a in (F(-3), F(0), F(5, 2)):
    ok(all(a * (x + y) == a * x + a * y for x in PTS for y in PTS), "P02 1a linéaire")
    ok(a * 0 == 0 and all(a * (-x) == -(a * x) for x in PTS), "P02 1b 1c")
    for b in (F(0), F(-4), F(7, 3)):

        def aff(x, a=a, b=b):
            return a * x + b

        ok(all(aff((x + y) / 2) == (aff(x) + aff(y)) / 2 for x in PTS for y in PTS), "P02 5c affine")

        def vv(x, aff=aff, b=b):
            return aff(x) - b

        ok(vv(0) == 0 and all(vv(x / 2) == vv(x) / 2 for x in PTS), "P02 5a 5b")
        ok(all(vv(x + y) == vv(x) + vv(y) for x in PTS for y in PTS), "P02 5b (E)")

    def w(x, a=a):
        return x * x + a * x

    ok(all(w(x + y) == w(x) + w(y) + 2 * x * y for x in PTS for y in PTS), "P02 A4 réciproque")
    ok(all(w(x) - x * x == a * x for x in PTS), "P02 A4 g linéaire")
# Témoins : le contrôle distingue bien les fonctions qui ne conviennent pas
ok(any((x + y) ** 2 != x * x + y * y for x in PTS for y in PTS), "P02 témoin carré, (E)")
ok(any(((x + y) / 2) ** 2 != (x * x + y * y) / 2 for x in PTS for y in PTS), "P02 témoin carré, (M)")
# Sans continuité : r + s√2 ↦ r vérifie (E) sans être linéaire (sur ces réels)
ok(all((x + y).r == x.r + y.r for x in REELS for y in REELS), "P02 autre solution vérifie (E)")
ok(R2(1).r == 1 and RAC2.r == 0, "P02 autre solution non linéaire")

ok([math.floor(F(37, 10)), math.floor(F(5)), math.floor(F(-13, 10))] == [3, 5, -2], "partie entière")
ok([troncature(RAC2, n) for n in range(4)] == [1, F(14, 10), F(141, 100), F(1414, 1000)], "P02 3a d_n")
ok(
    [f"{10 * math.sqrt(2):.1f}", f"{100 * math.sqrt(2):.1f}", f"{1000 * math.sqrt(2):.1f}"]
    == ["14.1", "141.4", "1414.2"],
    "P02 3a produits",
)
ok(f"{math.sqrt(2):.6f}"[:7] == "1.41421" and f"{math.sqrt(2):.5f}" == "1.41421", "P02 3a √2")
for x in REELS:
    ok(
        all(x - F(1, 10**n) < R2(troncature(x, n)) <= x for n in range(9)),
        "P02 3b, P03 3a encadrement de d_n",
    )


# ── P03 : fonction de Dirichlet ──
def D(x):
    return 1 if R2.de(x).rationnel() else 0


ok((D(F(1, 3)), D(F(3, 4)), D(RAC2), D(R2(1, 1))) == (1, 1, 0, 0), "P03 1 images")
ok(F("0.75") == F(3, 4) and R2(1, 1) - 1 == RAC2, "P03 1 calculs")
ok(all((0 if F(-1, n) < 0 else 1) == 0 for n in range(1, 50)), "P03 2 exemple H")

RATIONNELS = [x for x in REELS if x.rationnel()]
IRRATIONNELS = [x for x in REELS if not x.rationnel()]
ok(len(RATIONNELS) == 11 and len(IRRATIONNELS) == 88, "P03 échantillon")


def f3(x):
    return R2.de(x) * D(x)


def g3(x):
    return R2.de(x) * x * D(x)


for r in RATIONNELS:
    suite = [r + RAC2 * F(1, n) for n in range(1, 60)]
    ok(all((t - r) * n == RAC2 for n, t in enumerate(suite, 1)), "P03 2b √2 = n(u_n − r)")
    ok(all(D(t) == 0 for t in suite) and D(r) == 1, "P03 2c")
    ok(abs(suite[-1] - r) < F(1, 40), "P03 2a u_n → r")
    ok(all(f3(t) == 0 and g3(t) == 0 for t in suite), "P03 5b 6b f(u_n), g(u_n)")
    ok(f3(r) == r and g3(r) == r * r, "P03 5b 6b f(r), g(r)")
    ok((r == 0) == (f3(r) == 0) == (g3(r) == 0), "P03 non nul")
for x in IRRATIONNELS:
    suite = [troncature(x, n) for n in range(8)]
    ok(all(D(d) == 1 for d in suite) and D(x) == 0, "P03 3b")
    ok(abs(x - suite[-1]) < F(1, 10**7), "P03 3a d_n → x")
    ok(all(f3(d) == d and g3(d) == d * d for d in suite), "P03 5b 6b f(d_n), g(d_n)")
    ok(f3(x) == 0 and g3(x) == 0 and not x == 0, "P03 5b 6b f(x), g(x)")
for T in (F(1, 7), F(2), F(1, 1000)):
    ok(all(D(x + T) == D(x) for x in REELS), "P03 4a période")
ok(any(D(x + RAC2) != D(x) for x in REELS), "P03 témoin : √2 n'est pas une période")
for T in (F(1, 7), F(3), F(1, 1000)):
    n = math.floor(1 / T) + 1
    ok(0 < F(1, n) < T and all(D(x + F(1, n)) == D(x) for x in REELS), "P03 4b période plus petite")
ok(all(abs(f3(x)) <= abs(x) for x in REELS), "P03 5a |f(x)| ≤ |x|")
ok(f3(0) == 0 and g3(0) == 0, "P03 5a 6a f(0), g(0)")
ok(all(g3(h) - g3(0) == f3(h) * h for h in REELS), "P03 6a taux de variation")

print(f"OK : {nb} assertions")
