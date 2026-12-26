"""Vérification des résultats des corrigés — « Loi des grands nombres · Pour aller plus loin » (Tle spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les valeurs des tableaux sont LUES dans les .md et recalculées ; les programmes Python sont
extraits des .md et exécutés (simulations avec graine).
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import json
import math
import random
import re
from fractions import Fraction as F
from math import comb, cos, exp, lgamma, log, pi, sin, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VERSIONS = ("guided", "autonomous")
DOSSIERS = ("md", "sol", "en", "sol-en")
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def proche(a, b, tol, label):
    ok(abs(a - b) <= tol, f"{label} : {a} / {b}")


def arrondi(x, texte, label):
    """`texte` est bien l'arrondi de x, au nombre de décimales affichées."""
    d = len(texte.split(".")[1]) if "." in texte else 0
    ok(f"{float(x):.{d}f}" == texte, f"{label} : {float(x)} affiché {texte}")


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def lignes_tableau(chemin):
    """Lignes des tableaux : liste de listes de cellules, sans les dollars."""
    return [
        [c.strip().strip("$") for c in ligne.strip().strip("|").split("|")]
        for ligne in lire(chemin).split("\n")
        if ligne.strip().startswith("|") and "---" not in ligne
    ]


def ligne(chemin, *tetes):
    """Cellules de la première ligne de tableau dont l'en-tête est l'un de `tetes`."""
    return next(l[1:] for l in lignes_tableau(chemin) if l[0] in tetes)


def affiche(cle, *textes):
    """Les textes sont écrits dans les corrigés français ET anglais."""
    for d in ("sol", "sol-en"):
        for t in textes:
            ok(t in lire(f"{d}/{cle}.md"), f"{d}/{cle} affiche {t}")


# ---------- Fichiers : mêmes formules, tableaux, blocs et questions en français et en anglais
CLES = [f"{p}-{v}" for p in ("P01", "P02") for v in VERSIONS]
ok([e["key"] for e in json.loads(lire("plan.json"))["exercises"]] == ["P01", "P02"], "plan")
for d in DOSSIERS:
    ok({f.stem for f in (ICI / d).glob("*.md")} == set(CLES), f"fichiers de {d}/")


def formules(chemin):
    texte = re.sub(r"```.*?```", "", lire(chemin), flags=re.S)
    centrees = re.findall(r"\$\$(.*?)\$\$", texte, re.S)
    reste = re.sub(r"\$\$.*?\$\$", "", texte, flags=re.S)
    return centrees, sorted(re.findall(r"\$([^$\n]+)\$", reste)), sorted(re.findall(r"~([^~\n]+)~", reste))


def questions(chemin):
    return re.findall(r"^ *(\d|[a-f])\.(?: |$)", lire(chemin), re.M)


def blocs(chemin, genre):
    trouves = re.findall(rf"^( *)```{genre}\n(.*?)^\1```$", lire(chemin), re.S | re.M)
    return ["\n".join(l[len(m) :] for l in corps.split("\n")) for m, corps in trouves]


def sans_description(bloc):
    return [l for l in bloc.split("\n") if not l.startswith("description:")]


for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = f"{fr}/{cle}.md", f"{en}/{cle}.md"
        for i, genre in enumerate(("centrées", "en ligne", "maison")):
            ok(formules(a)[i] == formules(b)[i], f"formules {genre} {a} / {b}")
        ok(questions(a) == questions(b), f"questions {a} / {b}")
        for genre in ("figure", "courbe"):
            ok(
                [sans_description(x) for x in blocs(a, genre)] == [sans_description(x) for x in blocs(b, genre)],
                f"blocs {genre} {a} / {b}",
            )
        ok(len(blocs(a, "python")) == len(blocs(b, "python")), f"programmes {a} / {b}")
    ok(questions(f"md/{cle}.md") == questions(f"sol/{cle}.md"), f"questions énoncé / corrigé {cle}")
    n_questions = [q for q in questions(f"md/{cle}.md") if q.isdigit()]
    ok(len(n_questions) <= (6 if "guided" in cle else 4), f"nombre de questions {cle}")
    ok(not blocs(f"md/{cle}.md", "courbe"), f"aucune courbe à l'énoncé {cle}")

# Interdits de CONVENTIONS.md
for d in DOSSIERS:
    for cle in CLES:
        t = lire(f"{d}/{cle}.md")
        for mot in (r"\quad", r"\boxed", r"\phantom", r"\varphi", r"\varepsilon", r"\lfloor", "{,}"):
            ok(mot not in t, f"{d}/{cle} : pas de {mot}")
        ok(not re.search(r"~[^~\n$]*!=[^~\n$]*~", t), f"{d}/{cle} : pas de != dans ~…~")


# ---------- Programmes : extraits des corrigés, exécutés ; l'énoncé guidé est le même à trous
def programme(chemin):
    codes = blocs(chemin, "python")
    ok(len(codes) == 1, f"un programme dans {chemin}")
    espace = {}
    exec(compile(codes[0], chemin, "exec"), espace)  # noqa: S102 - code de la fiche elle-même
    return codes[0], espace


NOMS = {("P01", "sol"): "aire", ("P01", "sol-en"): "area", ("P02", "sol"): "frequence", ("P02", "sol-en"): "frequency"}
CODES = {}
for (cle, d), nom in NOMS.items():
    for v in VERSIONS:
        code, espace = programme(f"{d}/{cle}-{v}.md")
        CODES[cle, d, v] = espace[nom]
        ok(all(len(l) <= 46 for l in code.split("\n")), f"lignes courtes {d}/{cle}-{v}")
        enonce = {"sol": "md", "sol-en": "en"}[d]
        if v == "guided":
            trous = blocs(f"{enonce}/{cle}-guided.md", "python")[0]
            motif = re.escape(trous).replace(re.escape("........."), "(.+)")
            ok(re.fullmatch(motif, code), f"programme à trous {enonce}/{cle}")
        else:
            ok(not blocs(f"{enonce}/{cle}-autonomous.md", "python"), f"pas de programme donné {enonce}/{cle}")
            ok(f"`{nom}(" in lire(f"{enonce}/{cle}-autonomous.md"), f"nom demandé {enonce}/{cle}")


# ====================================================================== P01
def f(z):
    return exp(-(z**2) / 2) / sqrt(2 * pi)


def aire(a, b):
    """Simpson, 2 000 intervalles : indépendant du programme de la fiche."""
    n = 2000
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(a + i * h) for i in range(n + 1))


# Exemple de l'énoncé
ok(F(13 - 10, 2) == F(3, 2), "Z = 1.5 pour S = 13")

# 1) centrer-réduire, sur une loi quelconque ; minorants
loi = {1: F(1, 6), 4: F(1, 2), 9: F(1, 3)}
mu = sum(x * p for x, p in loi.items())
var = sum((x - mu) ** 2 * p for x, p in loi.items())
sig = sqrt(var)
proche(sum((x - mu) / sig * p for x, p in loi.items()), 0, 1e-12, "E(Z) = 0")
proche(sum(((x - mu) / sig) ** 2 * p for x, p in loi.items()), 1, 1e-12, "V(Z) = 1")
ok([1 - F(1, t * t) for t in (1, 2, 3)] == [0, F(3, 4), F(8, 9)], "minorants")
arrondi(F(8, 9), "0.889", "8/9")

# 2) la pièce
for m in (1, 2, 7, 50):
    p = [F(comb(2 * m, k), 2 ** (2 * m)) for k in range(2 * m + 1)]
    esp = sum(k * q for k, q in enumerate(p))
    v = sum((k - esp) ** 2 * q for k, q in enumerate(p))
    ok(esp == m and v == F(m, 2) and m == 2 * v, f"paramètres m={m}")
    ok(sum(p) == 1, f"aire totale m={m}")
    # 3) a) et b)
    for j in range(-m, m):
        ok(p[m + j + 1] / p[m + j] == F(m - j, m + j + 1), f"rapport m={m} j={j}")
        ok(p[m + j + 1] / p[m + j] - 1 == -F(2 * j + 1, m + j + 1), f"variation relative m={m} j={j}")
hauteur = {k: 5 * F(comb(100, k), 2**100) for k in (50, 55, 60)}
for d, tetes in (("sol", (r"Hauteur $5\times P(S=k)",)), ("sol-en", (r"Height $5\times P(S=k)",))):
    for v in VERSIONS:
        for k, t in zip((50, 55, 60), ligne(f"{d}/P01-{v}.md", *tetes)):
            arrondi(hauteur[k], t, f"hauteur {k}")
        ok(ligne(f"{d}/P01-{v}.md", "k") == ["50", "55", "60"], "valeurs de k")
        ok(ligne(f"{d}/P01-{v}.md", "Abscisse du centre", "Abscissa of the centre", "Abscisse $z", "Abscissa $z") == ["0", "1", "2"], "abscisses")
    for z, t in enumerate(ligne(f"{d}/P01-autonomous.md", "f(z)")):
        arrondi(f(z), t, f"f({z})")

# 3) c) et d)
for z in (-1.5, 0.0, 0.4, 2.0):
    for s in (5.0, 40.0):
        m, j = 2 * s**2, z * s
        q = -s * (2 * z * s + 1) / (2 * s**2 + z * s + 1)
        proche(-(2 * j + 1) / (m + j + 1) * s, q, 1e-9, "division par le pas")
        proche(q, -(2 * z + 1 / s) / (2 + z / s + 1 / s**2), 1e-9, "forme divisée par σ²")
    s = 1e7
    proche(-s * (2 * z * s + 1) / (2 * s**2 + z * s + 1), -z, 1e-5, f"limite -z, z={z}")

# 4) la courbe
arrondi(f(0), "0.3989", "f(0)")
arrondi(f(1), "0.2420", "f(1)")
arrondi(f(2), "0.0540", "f(2)")
arrondi(f(1), "0.242", "ordonnée des points A et B")
affiche("P01-guided", r"\approx0.3989", r"\approx0.2420", r"\approx0.0540", "~0.3979~, ~0.2424~")
ok(max(abs(float(hauteur[50 + 5 * z]) - f(z)) for z in range(3)) <= 0.001, "écart au plus 0.001")
for z in (-2.3, -1, 0.3, 1, 1.7):
    h = 1e-4
    proche((f(z + h) - f(z - h)) / (2 * h), -z * f(z), 1e-7, "f' = -zf")
    proche((f(z + h) - 2 * f(z) + f(z - h)) / h**2, (z * z - 1) * f(z), 1e-6, "f'' = (z²-1)f")
    ok(f(z) == f(-z), "f paire")
proche(aire(-12, 12), 1, 1e-10, "aire totale 1")

# 5) les aires, par la fiche et par Simpson
for d in ("sol", "sol-en"):
    for v in VERSIONS:
        prog = CODES["P01", d, v]
        for t in (1, 1.757, 1.96, 2, 3):
            proche(prog(-t, t), aire(-t, t), 1e-6, f"programme {d} {v} t={t}")
        arrondi(prog(-1.757, 1.757), "0.921", "aire entre -1.757 et 1.757")
    chemin = f"{d}/P01-guided.md"
    ts = [float(x) for x in ligne(chemin, "t")]
    ok(ts == [1, 1.96, 2, 3], "valeurs de t")
    for t, x in zip(ts, ligne(chemin, "Aire entre $-t$ et $t", "Area between $-t$ and $t")):
        arrondi(aire(-t, t), x, f"aire t={t}")
    for t, x in zip(ts, next(l[1:] for l in lignes_tableau(chemin) if l[0].startswith(("Minorant", "Lower")))):
        arrondi(1 - 1 / t**2, x, f"minorant t={t}")

# 6) cent dés
ok(F(sum(range(1, 7)), 6) == F(7, 2), "espérance d'un dé")
v_de = F(sum(k * k for k in range(1, 7)), 6) - F(7, 2) ** 2
ok(F(sum(k * k for k in range(1, 7)), 6) == F(91, 6) and v_de == F(35, 12), "variance d'un dé")
ok(100 * v_de == F(875, 3), "variance de la somme")
s100 = sqrt(875 / 3)
arrondi(s100, "17.08", "écart type")
arrondi(F(875, 3 * 900), "0.324", "Bienaymé-Tchebychev")
arrondi(30 / s100, "1.757", "30/σ")
arrondi(1 - aire(-30 / s100, 30 / s100), "0.079", "théorème")
arrondi(1 - aire(-29.5 / s100, 29.5 / s100), "0.084", "théorème avec 29.5")
issues = [1]
for _ in range(100):
    suite = [0] * (len(issues) + 6)
    for i, c in enumerate(issues):
        for k in range(1, 7):
            suite[i + k] += c
    issues = suite
exacte = F(sum(c for i, c in enumerate(issues) if abs(i - 350) >= 30), 6**100)
arrondi(exacte, "0.084", "valeur exacte")

# 6) sondage
for n, p in ((50, 0.3), (1068, 0.5)):
    for s in (3, 20, 41):
        proche((s - n * p) / sqrt(n * p * (1 - p)), (s / n - p) / sqrt(p * (1 - p) / n), 1e-9, "Z_n avec F_n")
for i in range(101):
    p = F(i, 100)
    ok(F(1, 4) - p * (1 - p) == (p - F(1, 2)) ** 2, "1/4 - p(1-p)")
ok(F(196, 100) / 2 == F(98, 100), "1.96/2")
arrondi(F(98, 3) ** 2, "1067.1", "(0.98/0.03)²")
ok(math.ceil(F(98, 3) ** 2) == 1068, "1068")
bt = 1 / (4 * F(5, 100) * F(9, 10000))
arrondi(bt, "5555.6", "borne de l'inégalité")
ok(math.ceil(bt) == 5556 and 5556 / 1068 > 5, "5556, plus de 5 fois")
for v in VERSIONS:
    affiche(f"P01-{v}", "~1068~", "~5556~", "0.079", "~0.084~", r"\approx0.324", r"\approx17.08", "~0.921~")

# ====================================================================== P02
# La figure : aiguille de longueur a = 2.4 < d = 3, inclinée de 35°, qui ne touche rien
fig = blocs("md/P02-guided.md", "figure")[0]
pts = {n: (float(x), float(y)) for n, x, y in re.findall(r"^(\w) = point\(([\d.]+), ([\d.]+)", fig, re.M)}
proche(math.dist(pts["I"], pts["J"]), 2.4, 2e-3, "longueur de l'aiguille")
proche((pts["I"][0] + pts["J"][0]) / 2, pts["M"][0], 1e-3, "milieu, abscisse")
proche((pts["I"][1] + pts["J"][1]) / 2, pts["M"][1], 1e-3, "milieu, ordonnée")
ok(0 < pts["I"][1] and pts["J"][1] < 3 and pts["M"][1] < 1.5, "aiguille entre les rainures, rainure du bas plus proche")
for d in ("en",):
    ok(blocs("md/P02-autonomous.md", "figure")[0] == fig, "même figure dans les deux versions")


# 1) condition de contact, par la géométrie : une extrémité franchit une rainure
def touche(y, theta, a, d):
    """Milieu à la hauteur y (0 ≤ y < d), rainures aux hauteurs 0 et d (et leurs voisines)."""
    h = a / 2 * sin(theta)
    return any(y - h <= r <= y + h for r in (-d, 0, d, 2 * d))


hasard = random.Random(0)
for _ in range(2000):
    d = 1.0
    a, y, theta = hasard.random(), hasard.random() * d, hasard.random() * pi
    x = min(y, d - y)
    ok(0 <= x <= d / 2 and touche(y, theta, a, d) == (x <= a / 2 * sin(theta)), "condition de contact")


# 2) aires
def simpson(g, a, b, n=1000):
    h = (b - a) / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * g(a + i * h) for i in range(n + 1))


proche(simpson(lambda u: u, 0, 1), 1 / 2, 1e-9, "sous la diagonale")
proche(simpson(lambda u: u * u, 0, 1), 1 / 3, 1e-9, "sous la parabole")
for a, d in ((1, 1), (2, 3), (0.5, 4)):
    proche(simpson(lambda t: a / 2 * sin(t), 0, pi), a, 1e-9, "aire sous la courbe = a")
    proche(-a / 2 * cos(pi) + a / 2 * cos(0), a, 1e-12, "primitive")
    proche(a / (pi * d / 2), 2 * a / (pi * d), 1e-12, "p")
    ok(all(a / 2 * sin(i * pi / 200) <= d / 2 for i in range(201)), "courbe dans le rectangle")
arrondi(2 / pi, "0.6366", "2/π")

# 3) le cercle : toujours deux contacts ; c = 2/(πd) ; p = N(a)
for i in range(100):
    y = F(i, 100)  # centre entre les rainures 0 et 1, rayon 1/2
    contacts = sum(2 if abs(y - r) < F(1, 2) else 1 if abs(y - r) == F(1, 2) else 0 for r in (-1, 0, 1, 2))
    ok(contacts == 2, f"cercle, y={y}")
proche(2 / (pi * 3) * (pi * 3), 2, 1e-12, "cπd = 2")

# 4) concentration, encadrement
ok(1 / (4 * F(1, 10000)) == 2500 and F(2500) / F(5, 100) == 50000, "50 000 lancers")
arrondi(2 / (2 / pi + 0.01), "3.093", "borne basse")
arrondi(2 / (2 / pi - 0.01), "3.192", "borne haute")
ok(2 / (2 / pi + 0.01) < 3.1 < pi < 2 / (2 / pi - 0.01), "première décimale non garantie")

# 5) simulations avec graine : le module `random` est celui des programmes
for d in ("sol", "sol-en"):
    for v in VERSIONS:
        random.seed(5)
        premier = CODES["P02", d, v](50000)
        second = CODES["P02", d, v](50000)
        ok((premier, second) == (0.6376, 0.63422), f"seed(5) {d} {v} : {premier}, {second}")
        random.seed(1)
        proche(CODES["P02", d, v](50000), 2 / pi, 0.01, f"fréquence proche de 2/π {d} {v}")
arrondi(2 / 0.6376, "3.137", "première estimation")
arrondi(2 / 0.63422, "3.153", "seconde estimation")
affiche("P02-guided", "~0.6376~", "~0.63422~", r"\approx3.137", r"\approx3.153")
affiche("P02-autonomous", "~0.6376~", r"\approx3.137")

# 6) Lazzarini
ok(F(5, 3) * F(3408, 1808) == F(355, 113), "355/113")
ok(3408 == 16 * 213 and 1808 == 16 * 113 and F(5 * 213, 3) == 355 == 5 * 71, "décomposition")
arrondi(F(355, 113), "3.1415929", "valeur de Lazzarini")
arrondi(pi, "3.1415927", "π")
ok(str(355 / 113)[:8] == str(pi)[:8] == "3.141592" and str(355 / 113)[:9] != str(pi)[:9], "six décimales justes")
arrondi(F(5, 3) * F(3408, 1807), "3.1433", "un contact de moins")
arrondi(F(5, 3) * F(3408, 1809), "3.1399", "un contact de plus")
ok([s for s in range(1, 3409) if abs(5 * 3408 / (3 * s) - pi) <= 0.001] == [1808], "une seule valeur de S")
p = 5 / (3 * pi)
proche(p, 2 / pi * 5 / 6, 1e-12, "p = 5/(3π)")
pb = exp(lgamma(3409) - lgamma(1809) - lgamma(1601) + 1808 * log(p) + 1600 * log(1 - p))
arrondi(pb, "0.0137", "P(S = 1808)")
arrondi(100 * pb, "1.4", "en pourcentage")
for n in range(1, 3409):
    if n % 213 and F(5, 3) * n * 113 / 355 == int(F(5, 3) * n * 113 / 355):
        ok(False, "355/113 seulement pour un multiple de 213")
ok(F(113, 213) == F(5 * 113, 3 * 355), "S = 113n/213")
for v in VERSIONS:
    affiche(f"P02-{v}", r"\approx3.1433", r"\approx3.1399", r"\approx3.1415929", "~50000~", "~3.093~", "~3.192~", "~1.4~")

print(f"{nb} assertions vérifiées : tout est juste.")
