"""Vérification des résultats des corrigés — « Intégration · Grands classiques » (Tle spé).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres) : intégrales par Simpson,
valeurs exactes par Fraction, programmes des corrigés exécutés, figures comparées à verif/figures.py.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-integration/classiques/verif/assert_all.py
"""

import importlib.util
import json
import re
from fractions import Fraction as F
from math import cos, e, exp, isclose, log as ln, pi, sin, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def arr(x, texte, label):
    """x, arrondi au nombre de décimales de `texte`, s'écrit `texte`."""
    d = len(texte.split(".")[1]) if "." in texte else 0
    ok(f"{x:.{d}f}" == texte, f"{label} : {x} écrit {texte}")


def simpson(f, a, b, n=2000):
    h = (b - a) / n
    s = f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))
    return s * h / 3


def pres(x, y, label, tol=1e-9):
    ok(isclose(x, y, rel_tol=tol, abs_tol=1e-9), f"{label} : {x} / {y}")


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


# ── Fichiers : au complet, même numérotation, mêmes formules en FR et EN, interdits, renvois ──
cles = [x["key"] for x in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04", "C05"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
QUESTION = re.compile(r"^(\d\.|   [a-d]\.)", re.M)
INTERDITS = r"\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\lfloor|\\rfloor|\\sum|\\arctan|\\tan|\\ln [^(i]|\d\{,\}\d|begin\{align\*\}(?:(?!align\*).)*\\int"


def formules(t):
    t = re.sub(r"```(?:figure|courbe).*?```", "", t, flags=re.S)
    t = t.replace("~x~-coordinates", "").replace("~x~-coordinate", "").replace("~x~-axis", "")
    t = re.sub(r"\\text\{[^}]*\}", "", t)
    return re.findall(r"```.*?```|\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", t, re.S)


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    nums = [QUESTION.findall(lire(d, nom)) for d in DOSSIERS]
    ok(all(x == nums[0] for x in nums), f"{nom} : même numérotation partout")
    premier = sum(x[0] != " " for x in nums[0])
    ok(premier <= 6 if nom.endswith("guided") else 2 <= premier <= 4, f"{nom} : nombre de questions")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(formules(lire(fr, nom))), sorted(formules(lire(en, nom)))
        ecart = [x for x in set(a) | set(b) if a.count(x) != b.count(x)]
        ok(not ecart, f"{fr}/{nom} : formules différentes {ecart}")
    for d in DOSSIERS:
        t = lire(d, nom)
        ok(not re.search(INTERDITS, t, re.S), f"{d}/{nom} : {re.search(INTERDITS, t, re.S)}")
        existants, courant = set(), ""
        for x in QUESTION.findall(t):
            courant = x[0] if x[0] != " " else courant
            existants.add((courant, "" if x[0] != " " else x.strip()[0]))
        for q, s in re.findall(r"questions? (\d)\)(?: ([a-d])\))?", t):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")

spec = importlib.util.spec_from_file_location("figures", DIR / "verif" / "figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
for nom, blocs in figures.attendus().items():
    trouves = [
        "\n".join(ligne.removeprefix(m[1]) for ligne in m[0].split("\n"))
        for m in figures.MOTIF.finditer((DIR / f"{nom}.md").read_text())
    ]
    ok(trouves == blocs, f"{nom} : figures calculées")
ok(isclose(1.2**2 + 1.6**2, 2**2), "C02 figure : M sur le cercle")


def programme(dossier, nom):
    """Exécute le programme du corrigé et rend ses fonctions."""
    blocs = re.findall(r"^( *)```python\n(.*?)^ *```", lire(dossier, nom), re.S | re.M)
    ok(len(blocs) == 1, f"{dossier}/{nom} : un programme")
    marge, code = blocs[0]
    espace = {}
    exec("\n".join(ligne.removeprefix(marge) for ligne in code.split("\n")), espace)
    return espace


def trous(nom):
    """Le programme à compléter est celui du corrigé, aux trous près."""
    for dossiers in (("md", "sol"), ("en", "sol-en")):
        a, b = (re.search(r"```python\n(.*?)```", lire(d, nom), re.S)[1].split("\n") for d in dossiers)
        ok(len(a) == len(b), f"{nom} : mêmes lignes")
        for x, y in zip(a, b):
            ok(re.fullmatch(re.escape(x).replace(re.escape("........."), ".+"), y), f"{nom} : {x} / {y}")


# ── C01 parabole ────────────────────────────────────────────────────────────
G = lambda x: F(x * x, 2) + 2 * x - F(x**3, 3)  # noqa: E731
ok(G(2) == F(10, 3) and G(-1) == F(-7, 6) and G(2) - G(-1) == F(9, 2), "C01 aire 9/2")
pres(simpson(lambda x: x + 2 - x * x, -1, 2), 4.5, "C01 aire 9/2 (Simpson)")
ok(F(5, 2) - F(1, 4) == F(9, 4), "C01 CD")
ok(F(1, 2) * F(9, 4) * 3 == F(27, 8) and F(9, 2) / F(27, 8) == F(4, 3), "C01 triangle, 4/3")


def triangle(p, q, r):
    return abs((q[0] - p[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - p[1])) / 2


for a, b in ((F(-1), F(2)), (F(1), F(4)), (F(-7, 3), F(5, 2))):
    c = (a + b) / 2
    for x in (F(0), F(3, 7), F(-5, 2)):
        ok((a + b) * x - a * b - x * x == (x - a) * (b - x) == (b - a) * (x - a) - (x - a) ** 2, "C01 factorisation")
    seg = (b - a) ** 3 / 6
    pres(simpson(lambda x: float((x - a) * (b - x)), float(a), float(b), 200), float(seg), "C01 segment (b-a)³/6")
    ok((c - a) * (b - c) == (b - a) ** 2 / 4, "C01 CD général")
    ok((b * b - a * a) / (b - a) == a + b == 2 * c, "C01 tangente parallèle")
    T = triangle((a, a * a), (b, b * b), (c, c * c))
    ok(T == (b - a) ** 3 / 8 and seg / T == F(4, 3), "C01 triangle (b-a)³/8")
    # la méthode d'Archimède, triangles réellement construits
    cordes, S = [(a, b)], F(0)
    for n in range(5):
        aire, suite = F(0), []
        for p, q in cordes:
            m = (p + q) / 2
            aire += triangle((p, p * p), (q, q * q), (m, m * m))
            suite += [(p, m), (m, q)]
        ok(aire == T / 4**n, "C01 aire ajoutée T/4ⁿ")
        S, cordes = S + aire, suite
        ok(S == F(4, 3) * T * (1 - F(1, 4 ** (n + 1))), "C01 S_n")
        ok(seg - S == seg / 4 ** (n + 1), "C01 reste")
ok(8 - F(8, 100) * 100 == 0, "C01 arche, pieds")
ok(160 - F(160, 3) == F(320, 3) == F(2, 3) * 160, "C01 arche 320/3")
pres(simpson(lambda x: 8 - 0.08 * x * x, -10, 10), 320 / 3, "C01 arche (Simpson)")
arr(320 / 3, "106.67", "C01 arche")
for h, r in ((8, 10), (3, 1.7)):
    pres(simpson(lambda x: h - h / r**2 * x * x, -r, r), 4 * h * r / 3, "C01 arche 4hr/3")

# ── C02 boule ───────────────────────────────────────────────────────────────
for R in (1, 2.5, 15):
    s = lambda z: pi * (R * R - z * z)  # noqa: E731, B023
    pres(simpson(s, -R, R), 4 / 3 * pi * R**3, "C02 boule")
    pres(simpson(s, 0, R), 2 / 3 * pi * R**3, "C02 demi-boule = cylindre moins cône")
    pres(simpson(lambda z: pi * z * z, 0, R), pi * R**3 / 3, "C02 cône")
    pres(4 / 3 * pi * R**3 / (2 * pi * R**3), 2 / 3, "C02 deux tiers du cylindre")
    V = lambda h: pi * h * h * (3 * R - h) / 3  # noqa: E731, B023
    for t in (0.3, 1, 1.6, 2):
        pres(simpson(s, R - t * R, R), V(t * R), "C02 calotte")
    pres(V(R), 2 / 3 * pi * R**3, "C02 calotte h = R")
    pres(V(2 * R), 4 / 3 * pi * R**3, "C02 calotte h = 2R")
    for H in (0.5 * R, 1.4 * R):
        trou2 = R * R - H * H / 4
        pres(simpson(lambda z: s(z) - pi * trou2, -H / 2, H / 2), pi * H**3 / 6, "C02 anneau πH³/6")
ok(F(2, 3) * 15**3 == 2250, "C02 contenance 2250π")
arr(2250 * pi / 1000, "7.07", "C02 litres")
g = lambda h: 45 * h * h - h**3  # noqa: E731
ok(g(0) == 0 and g(15) == 6750 and 3 * 1125 == 3375, "C02 g aux bornes")
ok(g(9.785) < 3375 < g(9.795), "C02 h ≈ 9.79")
for h in (0.1, 4, 15):
    pres(90 * h - 3 * h * h, 3 * h * (30 - h), "C02 g'")
    ok(3 * h * (30 - h) > 0, "C02 g' > 0")
    pres(simpson(lambda z: pi * (225 - z * z), -15, h - 15), pi * h * h * (45 - h) / 3, "C02 eau, depuis le fond")
ok(F(15, 2) ** 2 * F(75, 2) == F("2109.375") and F("2109.375") / 6750 == F(5, 16) < F(1, 3), "C02 5/16")
ok(F(1, 4) - F(1, 12) == F(1, 6) and F(6**3, 6) == 36, "C02 anneau, H = 6")
arr(36 * pi, "113", "C02 anneau 6 cm")

# ── C03 trompette ───────────────────────────────────────────────────────────
for a in (1.5, 4, 9):
    aire = lambda f: simpson(f, 1, a)  # noqa: E731, B023
    pres(aire(lambda x: pi / x**2), pi * (1 - 1 / a), "C03 V(a)")
    A = 2 * pi * aire(lambda x: sqrt(1 + 1 / x**4) / x)
    ok(2 * pi * ln(a) <= A <= 2 * pi * sqrt(2) * ln(a), "C03 encadrement de A(a)")
    pres(aire(lambda x: 1 / x), ln(a), "C03 aire f")
    pres(aire(lambda x: 1 / x**2), 1 - 1 / a, "C03 aire g")
    pres(aire(lambda x: 1 / sqrt(x)), 2 * sqrt(a) - 2, "C03 aire h")
    pres(aire(lambda x: pi / x**4), pi / 3 * (1 - 1 / a**3), "C03 volume g")
    pres(aire(lambda x: pi / x), pi * ln(a), "C03 volume h")
for x in (1, 1.3, 40):
    ok(1 <= sqrt(1 + 1 / x**4) <= sqrt(2), "C03 racine entre 1 et √2")
ok(3.14 < pi < 3.15, "C03 3.15 litres")
arr(56 * pi * ln(10), "405.1", "C03 minorant 10²⁸")
arr(56 * pi * sqrt(2) * ln(10), "572.9", "C03 majorant 10²⁸")
ok(405 < 56 * pi * ln(10) and 56 * pi * sqrt(2) * ln(10) < 573 < 600, "C03 405 à 573 dm², moins de 6 m²")
arr(10**4 / (2 * pi * ln(10)), "691.2", "C03 seuil")
ok(2 * pi * 692 * ln(10) > 10**4 > 2 * pi * 691 * ln(10), "C03 n = 692")

# ── C04 Wallis ──────────────────────────────────────────────────────────────
W = [simpson(lambda x: sin(x) ** n, 0, pi / 2) for n in range(42)]  # noqa: B023
for n, v in enumerate((pi / 2, 1, pi / 4, 2 / 3, 3 * pi / 16, 8 / 15)):
    pres(W[n], v, f"C04 W{n}")
for n in range(40):
    ok(W[n + 1] < W[n] and W[n] >= pi / 3 / 2**n > 0, "C04 décroissante, positive")
    pres(W[n + 2], (n + 1) / (n + 2) * W[n], "C04 récurrence")
    J = simpson(lambda x: cos(x) ** 2 * sin(x) ** n, 0, pi / 2)  # noqa: B023
    pres(J, W[n] - W[n + 2], "C04 J")
    pres((n + 1) * W[n] * W[n + 1], pi / 2, "C04 produit constant")
    ok((n + 1) / (n + 2) <= W[n + 1] / W[n] <= 1, "C04 encadrement du quotient")
    pres(n * W[n] ** 2, pi / 2 * n / (n + 1) * W[n] / W[n + 1], "C04 n W²")
pres(W[2] / (pi / 2), 0.5, "C04 valeur moyenne de sin²")
arr(sqrt(pi / 2), "1.2533", "C04 √(π/2)")
num = den = den2 = 1
P = 1.0
for n in range(1, 20):
    num, den, den2 = num * 2 * n, den * (2 * n - 1), den2 * (2 * n + 1)
    P *= (2 * n) ** 2 / ((2 * n - 1) * (2 * n + 1))
    pres(W[2 * n], pi / 2 * den / num, "C04 W_2n")
    pres(W[2 * n + 1], num / den2, "C04 W_2n+1")
    pres(P, pi / 2 * W[2 * n + 1] / W[2 * n], "C04 P_n")
pres(W[1] / W[0], 2 / pi, "C04 q_0")
trous("C04-guided")
for d in ("sol", "sol-en"):
    wallis = programme(d, "C04-guided")["wallis"]
    for n, texte in ((10, "3.0677"), (100, "3.1338"), (1000, "3.1408")):
        arr(wallis(n), texte, f"C04 wallis({n})")
        ok(0 <= pi - wallis(n) <= pi / (2 * n + 2), "C04 erreur")
        ok(9 < (pi - wallis(n)) / (pi - wallis(10 * n)) < 11, "C04 erreur divisée par 10 environ")
    ok(pi - wallis(1570) < 0.001, "C04 n = 1570 réel")
arr(500 * pi - 1, "1569.8", "C04 seuil 0.001")
ok(pi / (2 * 1570 + 2) < 0.001 < pi / (2 * 1569 + 2), "C04 n = 1570")

# ── C05 série harmonique ────────────────────────────────────────────────────
H = [0.0]
for k in range(1, 4001):
    H.append(H[-1] + 1 / k)
R_ = U = 0.0
for n in range(1, 2001):
    R_, U = R_ + 1 / sqrt(n), U + 1 / n**2
    ok(1 / (n + 1) <= ln((n + 1) / n) <= 1 / n, "C05 intégrale sur [k ; k+1]")
    ok(ln(n + 1) <= H[n] <= 1 + ln(n), "C05 encadrement H_n")
    ok(2 * sqrt(n + 1) - 2 <= R_ <= 2 * sqrt(n) - 1 + 1e-12, "C05 R_n")
    ok(U <= 2 - 1 / n + 1e-12, "C05 U_n")
    T = H[2 * n] - H[n]
    ok(ln((2 * n + 1) / (n + 1)) <= T <= ln(2), "C05 T_n")
for n in range(1, 40):
    alt = sum(F((-1) ** (k + 1), k) for k in range(1, 2 * n + 1))
    ok(alt == sum(F(1, k) for k in range(n + 1, 2 * n + 1)), "C05 A_n = T_n")
    ok(F(2 * n + 1, n + 1) == 2 - F(1, n + 1), "C05 2 - 1/(n+1)")
h6 = r6 = 0.0
for k in range(10**6, 0, -1):
    h6, r6 = h6 + 1 / k, r6 + 1 / sqrt(k)
arr(ln(10**6 + 1), "13.816", "C05 borne basse")
arr(1 + ln(10**6), "14.816", "C05 borne haute")
ok(13.8 <= ln(10**6 + 1) <= h6 <= 1 + ln(10**6) <= 14.9, "C05 H(10⁶)")
ok(1998 < 2 * sqrt(10**6 + 1) - 2 <= r6 <= 1999, "C05 R(10⁶)")
arr(exp(20) - 1, "485165194.4", "C05 e²⁰ - 1")
ok(485165195 >= e**20 - 1 > 485165194, "C05 rang garanti")
arr(exp(19) / 1e8, "1.78", "C05 e¹⁹")
trous("C05-guided")
for d in ("sol", "sol-en"):
    A1000 = programme(d, "C05-guided")["alternee"](1000)
    arr(A1000, "0.69290", "C05 A_1000")
    ok(0 < ln(2) - A1000 < 0.0003, "C05 écart à ln 2")
arr(ln(2), "0.69315", "C05 ln 2")

print(f"{n_ok} assertions vérifiées")
