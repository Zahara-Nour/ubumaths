"""Vérification des résultats des corrigés — « Convexité · Grands classiques » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Aucun programme
Python dans cette fiche. Polynômes : listes de Fraction, coefficient de x^i au rang i.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-convexite/classiques/verif/assert_all.py
"""

import json
import math
import re
from fractions import Fraction as F
from itertools import product, zip_longest
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def poly(*c):
    c = [F(x) for x in c]
    while c and c[-1] == 0:
        c.pop()
    return c


def plus(p, q, k=1):
    return poly(*(a + k * b for a, b in zip_longest(p, q, fillvalue=F(0))))


def fois(p, q):
    r = [F(0)] * (len(p) + len(q))
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return poly(*r)


def der(p):
    return poly(*(i * c for i, c in enumerate(p) if i))


def val(p, x):
    return sum((c * x**i for i, c in enumerate(p)), F(0))


# ── Fichiers : FR et EN au complet, même numérotation, mêmes formules, mots interdits ──
cles = [e["key"] for e in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(cles == ["C01", "C02", "C03"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
QUESTION = re.compile(r"^(\d\.|   [a-d]\.)", re.M)


def formules(t):
    """Formules et blocs, dans l'ordre, sans la description ni les mots de liaison (et, and)."""
    t = re.sub(r"description:.*", "", t)
    t = t.replace("~x~-coordinates", "").replace("~x~-coordinate", "").replace("~y~-coordinate", "").replace("~x~-axis", "")
    t = t.replace(r"\text{ and }", r"\text{ et }")
    return re.findall(r"```.*?```|\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", t, re.S)


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    nums = [QUESTION.findall(lire(d, nom)) for d in DOSSIERS]
    ok(all(x == nums[0] for x in nums), f"{nom} : même numérotation partout")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = formules(lire(fr, nom)), formules(lire(en, nom))
        # L'ordre des mots peut changer d'une langue à l'autre : on compare les formules triées.
        ok(sorted(a) == sorted(b), f"{fr}/{nom} : formules {set(a) ^ set(b)} ou répétitions")
    for d in DOSSIERS:
        t = lire(d, nom)
        ok(not re.search(r"\\ln|\\log|\bln\b|logarith|\\sin|\\cos|\bTaylor|\\sum|\\quad|\\qquad|\\phantom|\\boxed", t), f"{d}/{nom} : hors programme")
        ok("```python" not in t, f"{d}/{nom} : pas de programme")
        existants, courant = set(), ""
        for x in QUESTION.findall(t):
            courant = x[0] if x[0] != " " else courant
            existants.add((courant, "" if x[0] != " " else x.strip()[0]))
        for ligne in re.findall(r"questions? \d\)[^.,;:]{0,16}", t):
            for q, s in re.findall(r"(\d)\)(?: ([a-d])\))?", ligne):
                ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")
for v in ("guided", "autonomous"):
    for d in ("md", "en"):
        bloc = re.search(r"```courbe.*?```", lire(d, f"C01-{v}"), re.S).group()
        ok("f(x)" not in bloc and "I(" not in bloc, f"{d}/C01-{v} : la figure d'énoncé ne montre pas le raccord")
        ok(("même échelle" if d == "md" else "same scale") in lire(d, f"C01-{v}").split("```")[0], "C01 échelle annoncée")

# ── C01 raccord de degré 3 ──────────────────────────────────────────────────
a, b = F(-1, 8000), F(60, 8000)
ok(64000 * a + 1600 * b == 4 and 4800 * a + 80 * b == 0, "C01 système")
ok(F(4, 40) == F(1, 10) and 1600 * a + 40 * b == F(1, 10) and 60 * a + b == 0, "C01 système simplifié")
ok(64000 * 80 - 1600 * 4800 != 0, "C01 solution unique")
ok(1600 - 2400 == -800 and F(1, 10) / -800 == a and F(4, 64000 - 96000) == a, "C01 a")
f = poly(0, 0, b, a)
ok(f == [c / 8000 for c in fois(poly(0, 0, 1), poly(60, -1))], "C01 f factorisée")
f1, f2 = der(f), der(der(f))
ok((val(f, 0), val(f1, 0), val(f, 40), val(f1, 40)) == (0, 0, 4, 0), "C01 quatre conditions")
ok(f1 == [c / 8000 for c in fois(poly(0, 3), poly(40, -1))], "C01 f'")
ok(f2 == [c * F(3, 4000) for c in poly(20, -1)], "C01 f''")
ok(val(f, 20) == 2 and val(f1, 20) == F(15, 100) and val(f2, 20) == 0, "C01 I et pente 15 %")
ok(all((val(f2, x) > 0) == (x < 20) for x in range(41) if x != 20), "C01 signe de f''")
ok(all(val(f1, x) < F(15, 100) for x in range(41) if x != 20), "C01 pente maximale en 20 seulement")
cube = fois(fois(poly(-20, 1), poly(-20, 1)), poly(-20, 1))
ok(cube == poly(-8000, 1200, -60, 1), "C01 (x-20)³")
tangente = poly(-1, F(15, 100))
ok(tangente == poly(2 - 20 * F(15, 100), F(15, 100)), "C01 équation de la tangente")
ok(plus(f, tangente, -1) == [-c / 8000 for c in cube], "C01 écart à la tangente")
ok(val(f2, 0) == F(15, 1000) == -val(f2, 40), "C01 f''(0), f''(40)")
ok(100 * val(f2, 0) == F(3, 2) and 100 * val(f2, 40) == -F(3, 2), "C01 ±1.5 m/s²")
for v in (F(3), F(10)):  # y(t) = f(vt)
    y = poly(*(c * v**i for i, c in enumerate(f)))
    ok(all(val(der(y), t) == v * val(f1, v * t) for t in range(5)), "C01 y'(t)")
    ok(all(val(der(der(y)), t) == v * v * val(f2, v * t) for t in range(5)), "C01 y''(t)")
for L in (F(40), F(49), F(100), F(7, 3)):
    fl = poly(0, 0, 12 / L**2, -8 / L**3)
    d1, d2 = der(fl), der(der(fl))
    ok((val(fl, 0), val(fl, L), val(d1, 0), val(d1, L)) == (0, 4, 0, 0), "C01 f_L convient")
    ok(d1 == poly(0, 24 / L**2, -24 / L**3) and d2 == poly(24 / L**2, -48 / L**3), "C01 f_L', f_L''")
    ok(val(d2, 0) == 24 / L**2 == -val(d2, L), "C01 24/L²")
ok(poly(0, 0, F(12, 1600), F(-8, 64000)) == f, "C01 f_40 = f")
ok(100 * 24 == 2400 and f"{math.sqrt(2400):.2f}" == "48.99" and 48**2 < 2400 <= 49**2, "C01 49 m")

# ── C01 raccord g ───────────────────────────────────────────────────────────
p = [4 * c for c in poly(0, 0, 0, 10, -15, 6)]
p1 = der(p)
unmoins = poly(1, -1)
ok(p1 == [4 * c for c in poly(0, 0, 30, -60, 30)], "C01 p' développée")
ok(p1 == [120 * c for c in fois(poly(0, 0, 1), fois(unmoins, unmoins))], "C01 p' factorisée")
g1 = [c / 40 for c in p1]  # g'(x) en fonction de s
g2 = [c / 40 for c in der(g1)]  # g''(x) en fonction de s
q = poly(0, 1, -3, 2)
ok(g1 == poly(0, 0, 3, -6, 3), "C01 g'")
ok(g2 == [c / 40 for c in poly(0, 6, -18, 12)] == [F(3, 20) * c for c in q], "C01 g''")
ok(q == fois(poly(0, 1), fois(unmoins, poly(1, -2))), "C01 q factorisée")
ok((val(p, 0), val(p, 1), val(g1, 0), val(g1, 1), val(g2, 0), val(g2, 1)) == (0, 4, 0, 0, 0, 0), "C01 conditions sur g")
ok(val(p, F(1, 2)) == 2 and val(g2, F(1, 2)) == 0 and val(g1, F(1, 2)) == F(3, 16), "C01 I et pente de g")
ok(float(F(3, 16)) == 0.1875 and F(3, 16) > F(15, 100), "C01 pente de g plus forte")
ok(all((val(g2, F(k, 100)) > 0) == (k < 50) for k in range(1, 100) if k != 50), "C01 signe de g''")
ok(der(q) == poly(1, -6, 6) and 36 - 24 == 12, "C01 q'")
r3 = math.sqrt(3)
s1, s2 = (3 - r3) / 6, (3 + r3) / 6
ok(0 < s1 < s2 < 1 and all(abs(1 - 6 * s + 6 * s * s) < 1e-12 for s in (s1, s2)), "C01 racines")
ok(F(9 - 3, 36) == F(1, 6) and abs(s1 * s2 - 1 / 6) < 1e-12 and abs(1 - 2 * s1 - r3 / 3) < 1e-12, "C01 produits")
ok(abs(float(val(q, F(s1))) - r3 / 18) < 1e-12 and abs(float(val(q, F(s2))) + r3 / 18) < 1e-12, "C01 q(s1), q(s2)")
ok(max(abs(float(val(q, F(k, 2000)))) for k in range(2001)) <= r3 / 18 + 1e-12, "C01 maximum de |q|")
ok(abs(3 / 20 * r3 / 18 - r3 / 120) < 1e-15 and f"{r3 / 120:.4f}" == "0.0144" and r3 / 120 < 0.015, "C01 max |g''|")
ok(f"{100 * r3 / 120:.2f}" == "1.44", "C01 1.44 m/s²")

# ── C02 inégalité des moyennes ──────────────────────────────────────────────
ok(all(math.exp(k / 50) > 1 + k / 50 for k in range(-400, 401) if k), "C02 e^x > 1+x si x non nul")
ok(math.exp(0) == 1 + 0, "C02 égalité en 0")
VALEURS = [F(1, 3), F(1), F(2), F(7, 2), F(9)]
for k in (1, 2, 3, 4):
    for t in product(VALEURS, repeat=k):
        m, P = sum(t) / k, math.prod(t)
        assert sum(x / m - 1 for x in t) == 0
        assert math.prod(x / m for x in t) == P / m**k
        assert P <= m**k and (P == m**k) == (len(set(t)) == 1)
    ok(True, f"C02 inégalité et égalité, n={k}")
ok(F(1 + 4 + 16, 3) == 7 and 1 * 4 * 16 == 64 == 4**3, "C02 m=7, g=4")
ok(F(48, 4) == 12 and F(12, 3) == 4 and 4**3 == 64 and 4 * (4 + 4 + 4) == 48, "C02 somme des arêtes")
ok(F(24, 2) == 12 and 8**2 == 64 and 2 * 3 * 2 * 2 == 24 and 2**3 == 8, "C02 aire fixée")
for u, v, w in product([F(k, 2) for k in range(1, 9)], repeat=3):
    assert (u * v * w) ** 2 == (u * v) * (v * w) * (w * u)
    assert (u * v == v * w == w * u == 4) == (u == v == w == 2)
ok(True, "C02 V² et cas d'égalité")
ok(30 - 10 - 20 == 0 and F(13, 10) * F(9, 10) * F(8, 10) == F(936, 1000), "C02 0.936")
ok(F(936, 1000) - 1 == F(-64, 1000), "C02 baisse de 6.4 %")
ok(all(x * x + 2 / x >= 3 and (x * x + 2 / x == 3) == (x == 1) for x in (F(k, 40) for k in range(1, 400))), "C02 minimum 3")

# ── C03 dérivées n-ièmes : f = p(x) e^x, de dérivée (p + p') e^x ────────────
pf, pk = poly(0, 1), poly(0, 0, 1)
for k in range(30):
    ok(pf == poly(k, 1), f"C03 f^({k})")
    ok(pk == poly(k * (k - 1), 2 * k, 1), f"C03 k^({k})")
    ok(val(pf, -(k + 1)) == -1 and val(pf, -(k + 2)) == -2, f"C03 M_{k}, I_{k}")
    ok(val(poly(k + 1, 1), -(k + 1)) == 0 == val(poly(k + 2, 1), -(k + 2)), f"C03 zéros de f^({k + 1}), f^({k + 2})")
    ok((2 * k) ** 2 - 4 * k * (k - 1) == 4 * k, f"C03 discriminant {k}")
    if k:
        for x in (-k - math.sqrt(k), -k + math.sqrt(k)):
            ok(abs(x * x + 2 * k * x + k * (k - 1)) < 1e-9, f"C03 racines {k}")
    pf, pk = plus(pf, der(pf)), plus(pk, der(pk))
ok([k * (k - 1) for k in (1, 2, 3, 4)] == [0, 2, 6, 12], "C03 constantes")
ok(math.factorial(4) == 24 and math.factorial(0) == 1, "C03 4!, 0!")
coef = 1  # g^(k) = coef / x^(k+1), de dérivée -(k+1) coef / x^(k+2)
for k in range(20):
    ok(coef == (-1) ** k * math.factorial(k), f"C03 g^({k})")
    for x in (F(1, 3), F(1), F(5, 2)):
        hk = coef * (1 / x ** (k + 1) - 1 / (x + 1) ** (k + 1))
        ok((hk > 0) == (k % 2 == 0) and hk != 0, f"C03 signe de h^({k})")
        if k == 0:
            ok(hk == 1 / (x * (x + 1)), "C03 décomposition de h")
        if k == 3 and x == 1:
            ok(hk == F(-45, 8) == -6 * F(15, 16), "C03 h^(3)(1)")
    coef *= -(k + 1)

print(f"OK : {n} assertions")
