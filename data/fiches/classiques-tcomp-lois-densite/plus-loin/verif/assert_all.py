"""Vérification des résultats des corrigés — « Lois à densité · Pour aller plus loin » (Tle complémentaires).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres) : calcul exact quand c'est
possible, intégrales contrôlées par la méthode de Simpson. Les programmes sont LUS dans les .md puis exécutés,
avec une graine fixée.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import math
import random
import re
from fractions import Fraction as F
from math import comb, cos, erf, exp, pi, sin, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def proche(a, b, eps=1e-6):
    return abs(a - b) < eps


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def ecrit(valeur, *cles):
    """La valeur figure dans tous les corrigés cités, en français et en anglais."""
    for cle in cles:
        for d in ("sol", "sol-en"):
            ok(valeur in lire(f"{d}/{cle}.md"), f"{d}/{cle} : {valeur} écrit")


def simpson(h, a, b, n=2000):
    p = (b - a) / n
    s = h(a) + h(b) + sum((4 if i % 2 else 2) * h(a + i * p) for i in range(1, n))
    return s * p / 3


def programme(chemin):
    """Le seul bloc Python du fichier, sans son retrait."""
    blocs = []
    for retrait, corps in re.findall(r"^( *)```python\n(.*?)^ *```", lire(chemin), re.S | re.M):
        blocs.append("\n".join(x[len(retrait):] for x in corps.split("\n")))
    ok(len(blocs) == 1, f"{chemin} : un programme")
    ok(all(len(x) <= 45 for x in blocs[0].split("\n")), f"{chemin} : lignes courtes")
    return blocs[0]


# ═══ P01 — la loi normale ═══
DEUX = ("P01-guided", "P01-autonomous")


def f(x):
    return exp(-x * x / 2) / sqrt(2 * pi)


def rep(z):
    return (1 + erf(z / sqrt(2))) / 2


XS = [i / 7 for i in range(-28, 29)]
ok(all(f(-x) == f(x) for x in XS), "f paire")
ok(f(12) < 1e-30 and f(-12) < 1e-30, "limites nulles")
H = 1e-4
ok(all(proche((f(x + H) - f(x - H)) / (2 * H), -x * f(x)) for x in XS), "f'(x) = -x f(x)")
ok(all(proche((f(x + H) - 2 * f(x) + f(x - H)) / H**2, (x * x - 1) * f(x), 1e-5) for x in XS), "f''")
ok(max(XS, key=f) == 0 and f"{f(0):.4f}" == "0.3989", "maximum en 0")
ok(f"{f(1):.4f}" == "0.2420" and f"{f(1):.3f}" == "0.242", "ordonnée des points d'inflexion")
ecrit("0.3989", *DEUX)
ecrit("0.2420", *DEUX)

TABLE = {"1": "0.84134", "1.1": "0.86433", "1.96": "0.97500", "2": "0.97725", "3": "0.99865"}
for z, v in TABLE.items():
    ok(f"{rep(float(z)):.5f}" == v, f"table, z = {z}")
    ok(proche(simpson(f, -12, float(z)), rep(float(z)), 1e-9), f"aire à gauche de {z}")
    for d in ("md", "en"):
        for cle in DEUX:
            ok(f"| ${z}$ | ${v}$ |" in lire(f"{d}/{cle}.md"), f"{d}/{cle} : ligne de la table")
ok(proche(simpson(f, -12, 12), 1, 1e-9), "aire totale 1")
ok(proche(rep(0), 0.5), "P(Z <= 0)")
ok(all(proche(rep(-a), 1 - rep(a), 1e-12) for a in (0.3, 1, 2.2)), "symétrie des aires")
for z, v in (("1", "0.6827"), ("1.96", "0.9500"), ("2", "0.9545"), ("3", "0.9973"), ("1.1", "0.7287")):
    a = float(z)
    ok(f"{2 * float(TABLE[z]) - 1:.4f}" == v == f"{simpson(f, -a, a):.4f}", f"P(-{z} <= Z <= {z}), table et intégrale")
    ecrit(v, "P01-guided")
    if z != "1.96":
        ecrit(v, "P01-autonomous")

for a in (0.5, 1, 2, 5):
    ok(proche(simpson(lambda x: x * f(x), -a, a), 0, 1e-9), "intégrale de x f(x)")
    ok(proche(simpson(lambda x: x * x * f(x), -a, a), simpson(f, -a, a) - 2 * a * f(a), 1e-9), "intégrale de x² f(x)")
ok(all(proche(((x + H) * f(x + H) - (x - H) * f(x - H)) / (2 * H), f(x) - x * x * f(x)) for x in XS), "g'")
ok(12 * f(12) < 1e-29, "a f(a) tend vers 0")
ok(proche(simpson(lambda x: x * x * f(x), -12, 12), 1, 1e-9), "variance 1")

mu, sigma = F(90, 100), F(8, 100)
ok(mu - F(196, 100) * sigma == F(7432, 10000) and mu + F(196, 100) * sigma == F(10568, 10000), "bornes exactes")
ok(f"{0.7432:.2f}" == "0.74" and f"{1.0568:.2f}" == "1.06", "bornes arrondies")
ok(F(975, 1000) * 2 - 1 == F(95, 100), "2P - 1 = 0.95")
ok(f"{1 - 0.95**20:.4f}" == "0.6415", "au moins une analyse en dehors")
for v in ("0.7432", "1.0568", "0.6415", "~0.74~", "~1.06~", "~64~"):
    ecrit(v, *DEUX)

ok(100 * F(1, 2) == 50 and 100 * F(1, 4) == 25 == 5**2, "espérance et écart type de S")


def binom(m):
    return F(sum(comb(100, k) for k in range(m + 1)), 2**100)


ok(f"{float(binom(55) - binom(44)):.4f}" == "0.7287", "P(45 <= S <= 55)")
ok((F(445, 10) - 50) / 5 == F(-11, 10) and (F(555, 10) - 50) / 5 == F(11, 10), "bornes -1.1 et 1.1")

# ═══ P02 — la corde ═══
DEUX = ("P02-guided", "P02-autonomous")
A, B, C = (0, 1), (cos(7 * pi / 6), sin(7 * pi / 6)), (cos(11 * pi / 6), sin(11 * pi / 6))
ok(proche(math.dist(B, C), sqrt(3)) and proche(math.dist(A, B), sqrt(3)) and proche(math.dist(A, C), sqrt(3)), "côté √3")
ok(proche(-B[1], 0.5) and proche(cos(pi / 3), 0.5) and proche(sin(pi / 3), sqrt(3) / 2), "distance 1/2")
for i in range(100):
    d = i / 100
    corde = 2 * sqrt(1 - d * d)
    ok(proche(math.dist((-sqrt(1 - d * d), d), (sqrt(1 - d * d), d)), corde), "longueur d'une corde")
    ok(i == 50 or (corde > sqrt(3)) == (d < 0.5), "longue ssi d < 1/2")
n = 3000
longues = sum(math.dist(A, (cos(t), sin(t))) > sqrt(3) for t in (pi / 2 + 2 * pi * (i + 0.5) / n for i in range(n)))
ok(F(longues, n) == F(1, 3), "premier tirage : 1/3, découpage régulier du cercle")
arc = [pi / 2 + 2 * pi * (i + 0.5) / n for i in range(n)]
ok(all((math.dist(A, (cos(t), sin(t))) > sqrt(3)) == (7 * pi / 6 < t < 11 * pi / 6) for t in arc), "arc opposé à A")
ok(proche(simpson(lambda x: 1, 0, 0.5), 0.5), "deuxième tirage : 1/2")
g = [((i + 0.5) / 200 - 1, (j + 0.5) / 200 - 1) for i in range(400) for j in range(400)]
rayons = [math.hypot(*p) for p in g if math.hypot(*p) <= 1]
for x in (0.25, 0.5, 0.8):
    ok(proche(sum(r <= x for r in rayons) / len(rayons), x * x, 2e-3), "P(D <= x) = x², quadrillage")
ok(F(1, 2) ** 2 == F(1, 4), "troisième tirage : 1/4")
ok(proche(simpson(lambda x: 2 * x, 0, 1), 1) and proche(simpson(lambda x: 2 * x * x, 0, 1), 2 / 3), "densité, E(D)")
ok(proche(sum(rayons) / len(rayons), 2 / 3, 1e-3), "distance moyenne, quadrillage")
ok(proche(simpson(lambda t: 2 * cos(t) ** 2, 0, pi / 2), pi / 2, 1e-9), "longueur moyenne π/2 (x = sin t)")
ok(f"{pi / 2:.4f}" == "1.5708" and f"{pi / 2:.2f}" == "1.57" and f"{sqrt(3):.2f}" == "1.73", "valeurs approchées")
ok(pi / 2 < sqrt(3), "longueur moyenne inférieure au côté")
ecrit("1.5708", *DEUX)
ecrit("1.73", *DEUX)
ok(all(((c / 100) <= 1) == ((c / 100) ** 2 <= 1) for c in range(201)), "même évènement")
for s in (0.5, 1, 2, 3.24, 4):
    part = sum(((i + 0.5) / 5000) ** 2 <= s for i in range(10000)) / 10000
    ok(proche(part, sqrt(s) / 2, 2e-4), "répartition de Y")
ok(sqrt(1) / 2 == 0.5 != 1 / 4, "Y n'est pas uniforme")

# Programmes : fonctions de l'énoncé, puis suite du corrigé, avec le nombre d'essais du texte
for enonce, corrige in (("md", "sol"), ("en", "sol-en")):
    random.seed(2026)
    espace, affiche = {}, []
    espace["print"] = lambda *x: affiche.extend(x)
    exec(programme(f"{enonce}/P02-guided.md"), espace)
    exec(programme(f"{corrige}/P02-guided.md"), espace)
    ok(len(affiche) == 3 and espace["n"] == 100000, "trois fréquences, 100 000 essais")
    for freq, p in zip(affiche, (1 / 3, 1 / 2, 1 / 4)):
        # 0.005 : plus de trois écarts types, car sqrt(0.25 / 100000) < 0.0016
        ok(abs(freq - p) < 0.005, f"{corrige} : fréquence proche de {p:.3f}")
ok(3 * sqrt(0.25 / 100000) < 0.005, "écart rarement supérieur à 0.005")

# Figures : points sur le cercle, corde longue ou courte, milieu
for x, y in ((-0.966, 0.259), (0.5, -0.866), (0.985, 0.174), (0.5, 0.866), (0.342, -0.940), (0.25, 0.968), (0.8, 0.6),
             (-0.9165, 0.4), (-0.9396, -0.3417), (0.5396, 0.8417)):
    ok(proche(math.hypot(x, y), 1, 1e-3), "extrémité sur le cercle")
ok(math.dist((-0.966, 0.259), (0.5, -0.866)) > sqrt(3) > math.dist((0.985, 0.174), (0.5, 0.866)), "figure : longue, courte")
ok(proche((-0.9396 + 0.5396) / 2, -0.2) and proche((-0.3417 + 0.8417) / 2, 0.25), "figure : milieu I")

# ═══ Lecture des fichiers : parité FR / EN, questions, renvois ═══
FORMULE = re.compile(r"\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", re.S)


def questions(texte):
    texte = re.sub(r"^ *```.*?^ *```", "", texte, flags=re.S | re.M)
    return re.findall(r"^(\d\.|   [a-z]\.)", texte, re.M)


for cle in ("P01", "P02"):
    for version in ("guided", "autonomous"):
        nom = f"{cle}-{version}.md"
        for fr, en in (("md", "en"), ("sol", "sol-en")):
            a, b = lire(f"{fr}/{nom}"), lire(f"{en}/{nom}")
            fa, fb = FORMULE.findall(a), FORMULE.findall(b)
            ok(len(fa) > 10 and sorted(fa) == sorted(fb), f"{fr}/{en} {nom} : mêmes formules")
            ok(questions(a) == questions(b), f"{fr}/{en} {nom} : mêmes questions")
            ok(re.findall(r"\d\) [a-z]\)", a) == re.findall(r"\d\) [a-z]\)", b), f"{fr}/{en} {nom} : mêmes renvois")
            ok(a.count("```figure") == b.count("```figure"), f"{fr}/{en} {nom} : mêmes figures")
        ok(questions(lire(f"md/{nom}")) == questions(lire(f"sol/{nom}")), f"{nom} : une réponse par question")
        existe, numero = set(), ""
        for x in questions(lire(f"md/{nom}")):
            if x[0] != " ":
                numero = x[0] + ")"
                existe.add(numero)
            else:
                existe.add(f"{numero} {x.strip()[0]})")
        for dossier in ("md", "sol"):
            for renvoi in re.findall(r"question (\d\)(?: [a-z]\))?)", lire(f"{dossier}/{nom}")):
                ok(renvoi in existe, f"{dossier}/{nom} : renvoi {renvoi}")

print(f"OK — {nb} assertions")
