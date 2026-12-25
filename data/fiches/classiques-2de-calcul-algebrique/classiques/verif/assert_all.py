"""Vérification des résultats des corrigés — « Calcul littéral · Grands classiques » (2de).

Une assertion par résultat des corrigés (sol/ et sol-en/ : mêmes formules, contrôlé). Les identités
sont vérifiées sur des fractions au hasard, les chaînes d'égalités écrites dans les fichiers sont
relues et recalculées, le programme Python est lu dans les fichiers et exécuté.
Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-calcul-algebrique/classiques/verif/assert_all.py
"""

import json
import math
import random
import re
import textwrap
from fractions import Fraction as F
from itertools import product
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
random.seed(2026)
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def proche(x, y, tol):
    return abs(x - y) <= tol


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def alea(positif=False):
    n = random.randint(1, 60)
    return F(n if positif or random.random() < 0.5 else -n, random.randint(1, 12))


def identite(label, *cotes, n=1, positif=False):
    """Toutes les expressions de `cotes` ont la même valeur sur 60 tirages de fractions."""
    for _ in range(60):
        v = [alea(positif) for _ in range(n)]
        r = {c(*v) for c in cotes}
        assert len(r) == 1, (label, v, r)
    ok(True, label)


def premier(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def programmes(dossier, nom):
    return [textwrap.dedent(b) for b in re.findall(r"^ *```python\n(.*?)^ *```", lire(dossier, nom), re.S | re.M)]


# ── Fichiers ────────────────────────────────────────────────────────────────
cles = [e["key"] for e in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(sorted(cles) == [f"C{i:02d}" for i in range(1, 9)], "plan : C01 à C08")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def formules(t):
    t = re.sub(r"```.*?```", "", t, flags=re.S).replace(r"\text{ et }", "").replace(r"\text{ and }", "")
    return sorted(re.findall(r"~([^~\n]+)~", t) + re.findall(r"\$\$(.+?)\$\$", t) + re.findall(r"(?<!\$)\$([^$\n]+)\$(?!\$)", t))


def figures(t):
    """Corps des figures (description retirée : elle est traduite)."""
    return [re.sub(r"description:.*", "", f) for f in re.findall(r"```figure\n(.*?)```", t, re.S)]


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = lire(fr, nom), lire(en, nom)
        ok(formules(a) == formules(b), f"{nom} formules {fr} = {en}")
        ok(figures(a) == figures(b), f"{nom} figures {fr} = {en}")
        ok(programmes(fr, nom) == programmes(en, nom), f"{nom} programmes {fr} = {en}")
    num = [re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", lire(d, nom), re.M) for d in ("md", "sol", "en", "sol-en")]
    ok(num[0] == num[1] == num[2] == num[3], f"{nom} numérotation")
    ok(sum(x[0].isdigit() for x in num[0]) <= (6 if "guided" in nom else 4), f"{nom} nombre de questions")
    for d in ("md", "sol", "en", "sol-en"):
        for gras in re.findall(r"\*\*([^*\n]+)\*\*", lire(d, nom)):
            assert not re.search(r"[~$]", gras), (d, nom, gras)

# ── Toutes les égalités et comparaisons numériques écrites, recalculées exactement ──────


def en_python(s):
    s = s.replace(r"\left", "").replace(r"\right", "").replace(r"\ ", "").replace(r"\,", "").replace("°", "")
    s = re.sub(r"\\sqrt\{([^{}]+)\}", r"@(\1)", s)
    while r"\dfrac" in s:
        t = re.sub(r"\\dfrac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", s)
        if t == s:
            return None
        s = t
    s = s.replace(r"\times", "*").replace(r"\leqslant", "<=").replace(r"\geqslant", ">=")
    s = s.replace("^", "**").replace("{", "(").replace("}", ")").replace("&", "").replace(" ", "")
    if not re.fullmatch(r"[\d+\-*/().<>=@]+", s) or not re.search(r"[<>=]", s):
        return None
    s = re.sub(r"(?<=[\d)])(?=[(@])", "*", s).replace("@", "R")  # produits implicites
    s = re.sub(r"\d+(?:\.\d+)?", lambda m: f'F("{m[0]}")', s)
    return re.sub(r"(?<![<>=])=(?!=)", "==", s)


def R(x):
    r = F(math.isqrt(x.numerator), math.isqrt(x.denominator))
    assert r * r == x, x
    return r


relues = 0
for d in ("sol", "sol-en", "md", "en"):
    for nom in sorted(attendus):
        t = re.sub(r"```.*?```", "", lire(d, nom), flags=re.S)
        brut = re.findall(r"~([^~\n]+)~", t) + re.findall(r"(?<!\$)\$([^$\n]+)\$(?!\$)", t)
        for bloc in re.findall(r"\$\$(.+?)\$\$", t):
            c = re.sub(r"\\(begin|end)\{align\*\}", "", bloc)
            lignes = [x.strip() for x in c.split(r"\\")]
            # chaîne « A = B = C » : la suite d'une ligne commence par « &= » ou « &\ \ \ »
            brut.append("".join(lignes)) if all(x.startswith("&") for x in lignes[1:]) else brut.extend(lignes)
        for f in brut:
            g = en_python(f)
            if g is None:
                continue
            try:
                v = eval(g, {"F": F, "R": R})
            except AssertionError:
                continue
            ok(v, f"{d}/{nom} : {f}")
            relues += 1
ok(relues > 200, "assez d'égalités numériques relues")

# ── C02 identités en images ─────────────────────────────────────────────────
identite("C02 (a+b)²", lambda a, b: (a + b) ** 2, lambda a, b: a * a + 2 * a * b + b * b, n=2)
identite("C02 découpage de a²", lambda a, b: a * a, lambda a, b: (a - b) ** 2 + 2 * b * (a - b) + b * b, n=2)
identite("C02 (a−b)²", lambda a, b: (a - b) ** 2, lambda a, b: a * a - 2 * a * b + b * b, n=2)
identite("C02 a²−b²", lambda a, b: a * a - b * b, lambda a, b: (a - b) * (a + b), n=2)
identite("C02 4ab", lambda a, b: (a + b) ** 2 - (a - b) ** 2, lambda a, b: 4 * a * b, n=2)
identite(
    "C02 trois termes",
    lambda a, b, c: (a + b + c) ** 2,
    lambda a, b, c: a * a + b * b + c * c + 2 * a * b + 2 * b * c + 2 * a * c,
    lambda a, b, c: (a + b) ** 2 + 2 * (a + b) * c + c * c,
    n=3,
)
ok((103**2, 98**2, 47 * 53, 2026**2 - 2025**2) == (10609, 9604, 2491, 4051), "C02 calcul mental")
ok((80**2 - 14**2) == 6204 and 6204 // 4 == 47 * 33 == 1551, "C02 47×33")
ok(111**2 == 12321, "C02 111²")
identite("C02 2n+1", lambda n: (n + 1) ** 2 - n * n, lambda n: 2 * n + 1)
ok(sum(range(1, 100, 2)) == 50**2 == 2500 and len(range(1, 100, 2)) == 50, "C02 somme des impairs")
ok(sum(range(1, 10, 2)) == 25, "C02 1+3+5+7+9")
pts = re.findall(r"point\((\d), (\d), etiquette=\"aucune\", couleur=\"(\w+)\"\)", lire("md", "C02-guided"))
eq = [[c for x, y, c in pts if max(int(x), int(y)) == k] for k in range(5)]
ok([len(e) for e in eq] == [1, 3, 5, 7, 9] and all(len(set(e)) == 1 for e in eq), "C02 équerres de la figure")
ok(
    all(((a + b) ** 2 == a * a + b * b) == (a == 0 or b == 0) for a, b in product(range(-9, 10), repeat=2)),
    "C02 cas d'égalité",
)

# ── C07 cube ────────────────────────────────────────────────────────────────
identite(
    "C07 (a+b)³",
    lambda a, b: (a + b) ** 3,
    lambda a, b: a**3 + 3 * a * a * b + 3 * a * b * b + b**3,
    lambda a, b: a**3 + 2 * a * a * b + a * b * b + a * a * b + 2 * a * b * b + b**3,
    n=2,
)
identite("C07 (a−b)³", lambda a, b: (a - b) ** 3, lambda a, b: a**3 - 3 * a * a * b + 3 * a * b * b - b**3, n=2)
morceaux = ["".join(sorted(m)) for m in product("ab", repeat=3)]
ok([morceaux.count(x) for x in ("aaa", "aab", "abb", "bbb")] == [1, 3, 3, 1], "C07 huit morceaux")
ok(4**3 == 64 and 3**3 + 1 == 28 and 27 + 27 + 9 + 1 == 64, "C07 a=3, b=1")
ok((11**3, 101**3, 99**3) == (1331, 1030301, 970299), "C07 calculs rapides")
ok(F("1.1") ** 3 == F("1.331") and F("1.01") ** 3 == F("1.030301"), "C07 pourcentages")
ok(3 * F("0.1") == F("0.3") and F("33.1") - 30 == F("3.1"), "C07 part des plaques")
identite("C07 différence", lambda a, b: (a + b) ** 3 - a**3 - b**3, lambda a, b: 3 * a * b * (a + b), n=2)
ok(
    all(
        ((a + b) ** 3 == a**3 + b**3) == (a == 0 or b == 0 or a == -b) for a, b in product(range(-9, 10), repeat=2)
    ),
    "C07 cas d'égalité",
)
for n in range(3, 13):
    faces = [sum((c == 0) + (c == n - 1) for c in p) for p in product(range(n), repeat=3)]
    assert [faces.count(k) for k in (3, 2, 1, 0)] == [8, 12 * (n - 2), 6 * (n - 2) ** 2, (n - 2) ** 3], n
    if n == 3:
        ok([faces.count(k) for k in (3, 2, 1, 0)] == [8, 12, 6, 1], "C07 cube peint n=3")
    if n == 10:
        ok([faces.count(k) for k in (3, 2, 1, 0)] == [8, 96, 384, 512], "C07 cube peint n=10")
ok(True, "C07 cube peint, formules")
identite("C07 total n³", lambda n: n**3, lambda n: (n - 2) ** 3 + 6 * (n - 2) ** 2 + 12 * (n - 2) + 8)
identite("C07 (n+1)³−n³", lambda n: (n + 1) ** 3 - n**3, lambda n: 3 * n * n + 3 * n + 1)
u = [3 * n * n + 3 * n + 1 for n in range(10)]
ok(u[:4] == [1, 7, 19, 37] and sum(u[:4]) == 64 and sum(u) == 1000, "C07 sommes")

# ── C03 Pythagore ───────────────────────────────────────────────────────────


def aire(*p):
    return abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(len(p)))) / 2


def scal(u, v, w):
    """Produit scalaire des vecteurs de sommet v."""
    return (u[0] - v[0]) * (w[0] - v[0]) + (u[1] - v[1]) * (w[1] - v[1])


for _ in range(40):
    a, b = alea(True), alea(True)
    c2 = a * a + b * b
    A, E, D, B, C = (0, 0), (b, 0), (a + b, 0), (0, a), (a + b, b)
    assert scal(B, E, C) == 0 and scal(B, E, B) == scal(C, E, C) == c2
    assert aire(A, D, C, B) == (a + b) ** 2 / 2 == a * b + c2 / 2
    assert aire(A, B, D) == a * (a + b) / 2 and aire(B, C, D) == b * (a + b) / 2
    assert aire(A, B, E) == aire(D, E, C) == a * b / 2 and aire(B, E, C) == c2 / 2
    assert (a + b) ** 2 == 4 * a * b / 2 + c2 and c2 == 4 * a * b / 2 + (a - b) ** 2
    q = [(b, 0), (a + b, b), (a, a + b), (0, a)]
    assert all(scal(q[i - 1], q[i], q[(i + 1) % 4]) == 0 for i in range(4)) and aire(*q) == c2
for t in ("C03 angle droit et EB = EC = c", "C03 aire du trapèze", "C03 deuxième preuve", "C03 troisième preuve"):
    ok(True, t)
ok(F(21, 2) + 14 == F("24.5") and 2 * (F("24.5") - 12) == 25 == 3**2 + 4**2, "C03 a=3, b=4")
identite(
    "C03 triplets", lambda m, n: (m * m - n * n) ** 2 + (2 * m * n) ** 2, lambda m, n: (m * m + n * n) ** 2, n=2
)
for (m, n), t in {(2, 1): (3, 4, 5), (3, 2): (5, 12, 13), (4, 1): (15, 8, 17)}.items():
    ok((m * m - n * n, 2 * m * n, m * m + n * n) == t and t[0] ** 2 + t[1] ** 2 == t[2] ** 2, f"C03 {t}")
ok(len({F(4, 3), F(12, 5), F(15, 8)}) == 3, "C03 triangles non semblables")
for d in ("md", "en"):
    ok("BE = " not in lire(d, "C03-guided"), f"C03 {d} : BE non donné par la figure")

# ── C04 lunules (aires en multiples de π) ───────────────────────────────────
demi = lambda d: F(d) ** 2 / 8
ok(6**2 + 8**2 == 10**2 and (demi(6), demi(8), demi(10)) == (F("4.5"), 8, F("12.5")), "C04 demi-disques")
ok(demi(6) + demi(8) - demi(10) == 0 and F(6 * 8, 2) == 24, "C04 aire 24")
ok(5**2 + 12**2 == 13**2 and demi(5) + demi(12) == demi(13) and F(5 * 12, 2) == 30, "C04 aire 30")
identite("C04 demi-disque", lambda d: (d / 2) ** 2 / 2, lambda d: d * d / 8)
identite("C04 carré : disque et demi-disques", lambda s: 2 * s * s / 4, lambda s: 4 * s * s / 8, lambda s: s * s / 2)
identite("C04 hauteur équilatérale au carré", lambda d: d * d - (d / 2) ** 2, lambda d: 3 * d * d / 4)
ok(proche(math.sqrt(3) / 2 / 2, math.sqrt(3) / 4, 1e-12), "C04 aire équilatérale")
# aire d'une lunule par une méthode indépendante : points au hasard d'une grille (triangle 6-8-10)
pas, dans = 0.02, 0
for i in range(-120, 1100):
    for j in range(0, 660):
        x, y = (i + 0.5) * pas, (j + 0.5) * pas
        petits = (x - 1.8) ** 2 + (y - 2.4) ** 2 < 9 or (x - 6.8) ** 2 + (y - 2.4) ** 2 < 16
        dans += petits and (x - 5) ** 2 + y * y > 25
ok(proche(dans * pas * pas, 24, 0.05), "C04 lunules, aire mesurée sur la figure")
fig = lire("md", "C04-guided")
ok("A = point(3.6, 4.8" in fig and proche(3.6**2 + 4.8**2, 36, 1e-9) and proche(6.4**2 + 4.8**2, 64, 1e-9), "C04 figure 6-8-10")

# ── C01 ceinture ────────────────────────────────────────────────────────────
h, terre = 1 / (2 * math.pi), 6371000
ok(round(2 * math.pi * 6371, -1) == 40030, "C01 équateur")
ok(proche(h, 0.159, 5e-4) and round(100 * h) == 16 and 100 * h > 15, "C01 h")
ok(proche(2 * math.pi * (0.11 + h) - 2 * math.pi * 0.11, 1, 1e-12), "C01 ballon")
ok(round(h / 0.11, 2) == 1.45 and round(0.159 / 0.11, 2) == 1.45, "C01 h/R ballon")
ok(proche(h / terre, 2.5e-8, 5e-10) and proche(0.159 / terre, 2.5e-8, 5e-10), "C01 h/R Terre")
ok(round(2 * math.pi * 1.8, 1) == 11.3 and round(2 * math.pi * 1.2, 2) == 7.54, "C01 passer debout, piste")
ok(proche(4 * 3 + 2 * math.pi * h, 4 * 3 + 1, 1e-12) and 8 * F("0.125") == 1, "C01 carré")
identite("C01 coins carrés", lambda c, k: 4 * (c + 2 * k), lambda c, k: 4 * c + 8 * k, n=2)
identite("C01 anneau", lambda r, k: (r + k) ** 2 - r * r, lambda r, k: 2 * r * k + k * k, n=2)
anneau = lambda r: math.pi * (r + h) ** 2 - math.pi * r * r
ok(proche(anneau(0.11), 0.11 + 1 / (4 * math.pi), 1e-12) and round(anneau(0.11), 2) == 0.19, "C01 aire ballon")
ok(round(1 / (4 * math.pi), 2) == 0.08, "C01 1/(4π)")
ok(round(anneau(terre) / 1000) == 6371 and round(anneau(terre) / 1e6, 1) == 6.4, "C01 aire Terre")

# ── C05 moyennes ────────────────────────────────────────────────────────────
for a, b, A, G in ((2, 8, 5, 4), (4, 9, F("6.5"), 6), (5, 5, 5, 5)):
    ok(F(a + b, 2) == A and G * G == a * b, f"C05 moyennes de {a} et {b}")
identite("C05 A−G", lambda r, s: (r * r + s * s) / 2 - r * s, lambda r, s: (r - s) ** 2 / 2, n=2)
ok(all((a + b) ** 2 >= 4 * a * b and ((a + b) ** 2 == 4 * a * b) == (a == b) for a, b in product(range(1, 40), repeat=2)), "C05 inégalité et égalité")
ok(4 * 6 == 24 and 2 * (10 + 10) == 40 and 10 * 10 == 100, "C05 rectangles")
ok(4 * math.sqrt(36) == 24 and F(40**2, 16) == 100, "C05 4√S et P²/16")
identite("C05 OH", lambda a, b: a - (a + b) / 2, lambda a, b: (a - b) / 2, n=2)
identite("C05 MH²", lambda a, b: ((a + b) / 2) ** 2 - ((a - b) / 2) ** 2, lambda a, b: a * b, n=2)
identite("C05 x+1/x−2", lambda x: x + 1 / x - 2, lambda x: (x - 1) ** 2 / x)
ok(-1 + F(1, -1) == -2, "C05 x=−1")
ok(F("1.6") * F("2.5") == 4 and (F("1.6") + F("2.5")) / 2 == F("2.05") and (F("2.05") - 2) * 1000 == 50, "C05 balance")
p, q = F(4), F(5)
ok(2 * p == F("1.6") * q and F("2.5") * p == 2 * q, "C05 balance : bras 4 et 5 possibles")
m_ = re.search(r"M = point\(([\d.]+), ([\d.]+)", lire("md", "C05-guided"))
ok(proche((float(m_[1]) - 2.5) ** 2 + float(m_[2]) ** 2, 2.5**2, 1e-3), "C05 M sur le demi-cercle")

# ── C06 sommes ──────────────────────────────────────────────────────────────
S = lambda n: sum(F(1, k * (k + 1)) for k in range(1, n + 1))
ok([S(n) for n in range(1, 5)] == [F(1, 2), F(2, 3), F(3, 4), F(4, 5)], "C06 S1 à S4")
ok(all(S(n) == F(n, n + 1) == 1 - F(1, n + 1) < 1 for n in range(1, 120)), "C06 formule")
identite("C06 différence", lambda k: 1 / k - 1 / (k + 1), lambda k: 1 / (k * (k + 1)), positif=True)
ok(S(99) == F("0.99") and S(999) == F("0.999"), "C06 S99, S999")
ok(F(1000, 1001) > F("0.999") and not F(999, 1000) > F("0.999"), "C06 plus petit n")
identite(
    "C06 impairs",
    lambda k: 1 / (2 * k + 1) - 1 / (2 * k + 3),
    lambda k: 2 / ((2 * k + 1) * (2 * k + 3)),
    positif=True,
)
ok(sum(F(1, (2 * k - 1) * (2 * k + 1)) for k in range(1, 51)) == F(50, 101) and 2 * 50 - 1 == 99, "C06 50/101")
tri = [k * (k + 1) // 2 for k in range(1, 60)]
ok(tri[:4] == [1, 3, 6, 10] and sum(F(1, t) for t in tri[:4]) == F(8, 5), "C06 triangulaires, n=4")
ok(all(sum(F(1, t) for t in tri[:n]) == F(2 * n, n + 1) < 2 for n in range(1, 59)), "C06 triangulaires")
ok(proche(sum(1 / (math.sqrt(k) + math.sqrt(k + 1)) for k in range(1, 100)), 9, 1e-9), "C06 racines")
identite(
    "C06 trois facteurs",
    lambda k: 1 / (k * (k + 1)) - 1 / ((k + 1) * (k + 2)),
    lambda k: 2 / (k * (k + 1) * (k + 2)),
    positif=True,
)
ok(sum(F(1, k * (k + 1) * (k + 2)) for k in range(1, 9)) == F(11, 45) == F(22, 90), "C06 11/45")
ok(all(F(1, k * k) < F(1, (k - 1) * k) for k in range(2, 101)), "C06 majoration")
T = sum(F(1, k * k) for k in range(1, 101))
ok(T < 1 + S(99) == F("1.99") < 2 and round(float(T), 3) == 1.635, "C06 T")
trous, complet = programmes("md", "C06-guided")[0], programmes("sol", "C06-guided")[0]
ok(all(len(x) <= 45 for x in complet.splitlines()), "C06 lignes Python")
ok(trous.replace("......", "1 / (k * (k + 1))") == complet, "C06 programme complété = corrigé")
espace = {}
exec(trous.replace("......", "1 / (k * (k + 1))"), espace)
ok(proche(espace["somme"](99), 0.99, 1e-12) and espace["somme"](1) == 0.5, "C06 programme exécuté")

# ── C08 Sophie Germain ──────────────────────────────────────────────────────
ok([n**4 + 4 for n in range(1, 6)] == [5, 20, 85, 260, 629], "C08 valeurs")
ok([premier(n**4 + 4) for n in range(1, 6)] == [True, False, False, False, False], "C08 premiers")
ok(not any(premier(n**4 + 4) for n in range(2, 300)), "C08 jamais premier")
identite(
    "C08 n⁴+4",
    lambda n: n**4 + 4,
    lambda n: (n * n + 2) ** 2 - (2 * n) ** 2,
    lambda n: (n * n - 2 * n + 2) * (n * n + 2 * n + 2),
    lambda n: ((n - 1) ** 2 + 1) * ((n + 1) ** 2 + 1),
)
identite(
    "C08 a⁴+4b⁴",
    lambda a, b: a**4 + 4 * b**4,
    lambda a, b: (a * a + 2 * b * b) ** 2 - (2 * a * b) ** 2,
    lambda a, b: (a * a - 2 * a * b + 2 * b * b) * (a * a + 2 * a * b + 2 * b * b),
    n=2,
)
identite("C08 facteur", lambda a, b: a * a - 2 * a * b + 2 * b * b, lambda a, b: (a - b) ** 2 + b * b, n=2)
identite("C08 n⁴+64", lambda n: n**4 + 64, lambda n: (n * n - 4 * n + 8) * (n * n + 4 * n + 8))
ok(10004 == 122 * 82 and 10101 == 91 * 111, "C08 10 004 et 10 101")
ok(4**7 == 4 * 8**4 and 7**4 + 4**7 == 65 * 289 == 18785, "C08 7⁴+4⁷")
geant, a, b = 545**4 + 4**545, 545, 4**136
ok(4**545 == 4 * b**4 and len(str(geant)) > 300, "C08 nombre géant")
ok(geant == (a * a - 2 * a * b + 2 * b * b) * (a * a + 2 * a * b + 2 * b * b), "C08 nombre géant factorisé")
for n in range(2, 200):
    N = n**4 + 4**n
    if n % 2 == 0:
        assert N % 2 == 0 and N > 2
    else:
        b = 2 ** ((n - 1) // 2)
        d = (n - b) ** 2 + b * b
        assert 4**n == 4 * b**4 and N % d == 0 and 1 < b * b <= d < N
ok(True, "C08 n⁴+4ⁿ jamais premier")
identite(
    "C08 n⁴+n²+1",
    lambda n: n**4 + n * n + 1,
    lambda n: (n * n + 1) ** 2 - n * n,
    lambda n: (n * n - n + 1) * (n * n + n + 1),
)
identite("C08 somme", lambda n: 4 * n / (n**4 + 4), lambda n: 1 / ((n - 1) ** 2 + 1) - 1 / ((n + 1) ** 2 + 1))
ok(F(4, 5) + F(8, 20) + F(12, 85) == 1 + F(1, 2) - F(1, 10) - F(1, 17) == F(228, 170) == F(114, 85), "C08 114/85")

print(f"✅ {nb} assertions, dont {relues} égalités numériques relues dans les fichiers")
