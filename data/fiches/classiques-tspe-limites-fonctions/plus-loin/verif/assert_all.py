"""Une assertion par résultat des corrigés de « Limites de fonctions · Pour aller plus loin »."""
import json
import re
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import pi, sin, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
getcontext().prec = 60
nb = 0


def ok(cond, nom):
    global nb
    assert cond, nom
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf-8")


XS = [F(n, 7) for n in range(-300, 301)] + [F(s * 10**k) for k in range(3, 9) for s in (-1, 1)]

# ── P01 ─────────────────────────────────────────────────────────────────────
ok(all((x - 3 + 1 / x) - (x - 3) == 1 / x for x in XS if x), "P01 exemple : écart 1/x")
ok(F(1, 100) == F("0.01"), "P01 exemple : écart en 100")
f = lambda x: (2 * x * x + 3 * x - 1) / (x + 1)  # noqa: E731
for x in XS:
    if x != -1:
        ok(f(x) == 2 * x + 1 - F(2) / (x + 1), "P01 1a")
        ok((f(x) < 2 * x + 1) == (x > -1), "P01 1c position")
        ok((2 * x + 1) * (x + 1) - 2 == 2 * x * x + 3 * x - 1, "P01 1a numérateur")
ok(abs(f(F(10**9)) - (2 * 10**9 + 1)) < F(1, 10**8) and abs(f(F(-(10**9))) + 2 * 10**9 - 1) < F(1, 10**8), "P01 1b")
ok(f(-1 + F(1, 10**6)) < -(10**6) and f(-1 - F(1, 10**6)) > 10**6, "P01 1d limites en -1")
for a, b, c, x in ((F(2), F(1), F(-2), F(5, 3)), (F(-3), F(4), F(7), F(9, 2))):  # autonome 1
    ok(a * x + b + c / (x + 1) == (a * x * x + (a + b) * x + b + c) / (x + 1), "P01 A1 même dénominateur")
ok(2 + 1 == 3 and 1 - 2 == -1, "P01 A1 coefficients")
for x in XS:  # critère sur l'exemple p
    if x:
        p = x - 3 + 1 / x
        ok(p / x == 1 - 3 / x + 1 / x**2 and p - x == -3 + 1 / x, "P01 critère sur p")
        ok(x * x / x == x, "P01 4a")
    ok(x * x + 4 * x + 5 == (x + 2) ** 2 + 1, "P01 3a")


def g(x):
    x = Decimal(x)
    return (x * x + 4 * x + 5).sqrt()


for n in list(range(-60, 61)) + [10**6, -(10**6), 10**12, -(10**12)]:
    x, e = Decimal(n), Decimal(10) ** -30
    ok(g(x) > abs(x + 2) and g(x) > x + 2 and g(x) > -x - 2, "P01 3f position")
    if n > 0:
        ok(abs(g(x) / x - (1 + 4 / x + 5 / x**2).sqrt()) < e, "P01 3b")
        ok(abs(g(x) - x - (4 * x + 5) / (g(x) + x)) < e, "P01 3c")
        ok(abs(g(x) - x - (4 + 5 / x) / (g(x) / x + 1)) < e, "P01 3d")
    if n < 0:
        ok((x * x).sqrt() == -x and g(x) - x > 0, "P01 3e signe")
        ok(abs(g(x) / x + (1 + 4 / x + 5 / x**2).sqrt()) < e, "P01 3e pente")
        ok(abs(g(x) + x - (4 + 5 / x) / (g(x) / x - 1)) < e, "P01 3e différence")
G = Decimal(10) ** 12
petit = Decimal(10) ** -11
ok(abs(g(G) / G - 1) < petit and abs(g(G) - G - 2) < petit, "P01 3 limites en +inf")
ok(abs(g(-G) / -G + 1) < petit and abs(g(-G) - G + 2) < petit, "P01 3 limites en -inf")
for n in range(1, 200):
    ok(abs((n + sqrt(n)) / n - (1 + 1 / sqrt(n))) < 1e-12, "P01 4b quotient")
    ok(abs(sin(n * pi)) < 1e-10 and abs(sin(pi / 2 + 2 * n * pi) - 1) < 1e-10, "P01 4c")
ok(sqrt(10**12) == 10**6, "P01 4b différence non bornée")

# ── P02 ─────────────────────────────────────────────────────────────────────
for x in XS:
    ok(abs(2 * x + 1 - 3) == 2 * abs(x - 1), "P02 exemple")
    ok(abs(3 * x - 1 - 5) == 3 * abs(x - 2), "P02 1a")
    ok(abs(x * x - 9) == abs(x - 3) * abs(x + 3), "P02 2a")
    if x > -3:
        ok((2 * x + 1) / (x + 3) - 2 == -5 / (x + 3), "P02 7a")
    if x > 0:
        ok(abs((2 * x + 1) / (x + 3) - 2) < 5 / x, "P02 7b")
ok(2 * F("0.05") == F("0.1") and 2 * F("0.0005") == F("0.001"), "P02 exemple réponses")
ok(3 * F("0.003") == F("0.009") < F("0.01"), "P02 1b gagnante")
ok(F("2.004") - 2 < F("0.005") and 3 * F("2.004") - 1 - 5 == F("0.012") > F("0.01"), "P02 1b perdante")
PAS = [F(k, 1000) for k in range(-999, 1000)]  # x = a + k δ, |k| < 1
for eps in (F(100), F(10), F(7), F(1), F(1, 10), F(7, 100), F(1, 10**6)):
    d1, d2 = eps / 3, min(F(1), eps / 7)
    ok(all(abs(3 * (2 + k * d1) - 6) < eps for k in PAS), "P02 1c")
    ok(all(abs((3 + k * d2) ** 2 - 9) < eps for k in PAS), "P02 2c")
    ok(all(k * eps**2 < eps**2 for k in PAS if k > 0), "P02 3b (√x < ε équivaut à x < ε²)")
    A = 5 / eps
    ok(all(abs(F(2 * x + 1) / (x + 3) - 2) < eps for x in (A + F(1, 10**6), 2 * A, 50 * A)), "P02 7c")
    ok(all(1 / x < eps for x in (1 / eps + F(1, 10**6), 9 / eps)), "P02 7 exemple 1/x")
ok(all(abs(3 + k + 3) < 7 for k in PAS), "P02 2b")
ok(min(F(1), F("0.07") / 7) == F("0.01") and F("0.01") * 100 == 1, "P02 2d : 0.01 dm = 1 mm")
ok(F("2.99") ** 2 > F("8.93") and F("3.01") ** 2 < F("9.07"), "P02 2d plaque")
ok(F("0.1") ** 2 == F("0.01"), "P02 3a")
ok((F(3, 7) / 10) ** 2 == F(3, 7) ** 2 / 100, "P02 3b marge / 10, réponse / 100")
s = lambda x: 0 if x < 0 else 1  # noqa: E731
ok(s(F(-1, 10**9)) == 0 and s(F(1, 10**9)) == 1, "P02 4a")
ok(not any(abs(l) < F(1, 2) and abs(1 - l) < F(1, 2) for l in XS), "P02 4b")
for l, lp in ((F(0), F(1)), (F(-3), F(2, 7))):
    eps = (lp - l) / 2
    ok(2 * eps == lp - l, "P02 5b")
    ok(not any(abs(y - l) < eps and abs(y - lp) < eps for y in XS), "P02 5")
for r in XS[::13]:
    for t in XS[::17]:
        ok(abs(r + t) <= abs(r) + abs(t) and abs(r * t) == abs(r) * abs(t), "P02 rappels")
ok(5 / F("0.001") == 5000 and 1 / F("0.01") == 100, "P02 7c A = 5000")
for d in ("md", "en"):  # figure : a = 2, ℓ = 2, ε = 0.8, δ = 0.6
    fig = re.search(r"```figure\n(.*?)```", lire(f"{d}/P02-guided.md"), re.S).group(1)
    P = {k: (F(x), F(y)) for k, x, y in re.findall(r"^(\w+) = point\((-?[\d.]+), (-?[\d.]+),", fig, re.M)}
    # la courbe est un arc du cercle de centre (-1 ; 6) et de rayon 5 : c(x) = 6 - sqrt(25 - (x+1)^2)
    ok(P["C1"] == (-1, 6), "P02 figure : centre de l'arc")
    c = lambda x: 6 - sqrt(25 - (x + 1) ** 2)  # noqa: E731
    ok(all(abs(c(P[k][0]) - P[k][1]) < 1e-3 for k in ("C2", "C3")), "P02 figure : extrémités de l'arc")
    a, l = P["L2"]
    ok(c(a) == l and P["V1"][0] + P["V2"][0] == 2 * a and P["B1"][1] + P["B4"][1] == 2 * l, "P02 figure : bandes centrées")
    gauche, droite = P["V1"][0], P["V2"][0]
    ok(P["B1"][1] < c(gauche) and c(droite) < P["B4"][1], "P02 figure : courbe dans la bande")

# ── Fichiers de la fiche ────────────────────────────────────────────────────
plan = json.loads(lire("plan.json"))
ok([e["key"] for e in plan["exercises"]] == ["P01", "P02"], "plan")
attendus = {"P01-guided.md", "P01-autonomous.md", "P02-guided.md"}
num = lambda t: re.findall(r"^ *(?:\d+|[a-z])\.(?= |$)", t, re.M)  # noqa: E731
sans_mots = lambda l: [re.sub(r"\\text\{[^}]*\}", "", m) for m in l]  # noqa: E731
for d in ("md", "sol", "en", "sol-en"):
    ok({p.name for p in (ICI / d).glob("*.md")} == attendus, f"fichiers de {d}/")
    for nom in attendus:
        t = lire(f"{d}/{nom}")
        ok(not re.search(r"\\(varepsilon|varphi|quad|boxed|phantom|ln)\b", t), f"{d}/{nom} commande interdite")
        ok(not re.search(r"\bcontinu(e|ous|ité|ity)?\b|logarithm", t), f"{d}/{nom} notion pas encore vue")
for fr, en in (("md", "en"), ("sol", "sol-en")):
    for nom in attendus:
        a, b = lire(f"{fr}/{nom}"), lire(f"{en}/{nom}")
        ok(num(a) == num(b), f"{nom} même numérotation {fr}/{en}")
        for motif in (r"\$\$.*?\$\$", r"(?<!\$)\$[^$\n]+\$(?!\$)", r"~[^~\n]+~"):
            x, y = sans_mots(re.findall(motif, a)), sans_mots(re.findall(motif, b))
            if motif.startswith(r"\$\$"):
                ok(x == y, f"{nom} mêmes formules {fr}/{en}")
            else:  # l'ordre des mots change d'une langue à l'autre
                ok(set(x) <= set(y) | {"~x~"} and set(y) <= set(x) | {"~x~", "~y~"}, f"{nom} {set(x) ^ set(y)} {fr}/{en}")
for q, c in (("md", "sol"), ("en", "sol-en")):
    for nom in attendus:
        ok(num(lire(f"{q}/{nom}")) == num(lire(f"{c}/{nom}")), f"{nom} même numérotation énoncé/corrigé")

print(f"✅ {nb} assertions passées")
