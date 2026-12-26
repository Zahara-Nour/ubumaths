"""Vérification des résultats des corrigés — « Lois à densité · Grands classiques » (Tle maths complémentaires).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les corrigés et exécutés, avec une graine fixée.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import contextlib
import io
import json
import random
import re
import textwrap
from fractions import Fraction as F
from math import comb, exp, log, sqrt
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


def ecrit(noms, valeur, texte, label):
    """`texte` est l'arrondi de `valeur`, et il figure bien dans les corrigés cités, dans les deux langues."""
    d = len(texte.split(".")[1]) if "." in texte else 0
    ok(abs(F(valeur) - F(texte)) <= F(1, 2 * 10**d), f"{label} : {float(valeur)} contre {texte}")
    for nom in noms:
        for dossier in ("sol", "sol-en"):
            ok(re.search(rf"(?<![\d.]){re.escape(texte)}(?!\d|\.\d)", lire(dossier, nom)), f"{label} : {texte} absent de {dossier}/{nom}")


def programmes(dossier, nom):
    return [textwrap.dedent(b) for b in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)]


def lancer(code, graine=2026):
    random.seed(graine)
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


def integrale(f, a, b, m=20000):
    """Point milieu : contrôle numérique, indépendant des primitives du corrigé."""
    pas = (b - a) / m
    return pas * sum(f(a + (i + 0.5) * pas) for i in range(m))


def proche(x, y, tol=1e-6):
    return abs(float(x) - float(y)) < tol


# ── Fichiers : au complet, même numérotation, mêmes nombres, renvois ────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04", "C05"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
INTERDITS = (
    r"récurrence|induction|par parties|by parts|poisson|loi normale|normal distribution|\\sum|\\infty|\\q?quad|\\boxed"
    r"|\\phantom|\\varphi|\\varepsilon|\\sim|\\lfloor|\d,\d"
)


def nombres(texte):
    texte = re.sub(r"^[ ]*```.*?^[ ]*```", "", texte, flags=re.S | re.M)
    return sorted(re.findall(r"\d+(?:\.\d+)?", texte))


def formules(texte):
    return re.findall(r"\$\$.*?\$\$", texte, re.S)


def traces(texte):
    """Blocs figure et courbe, sans les textes traduits : identiques d'une langue à l'autre."""
    blocs = re.findall(r"^[ ]*```(?:figure|courbe)\n(.*?)^[ ]*```", texte, re.S | re.M)
    return [re.sub(r"description:.*|\"[^\"\n]*[A-Za-z][^\"\n]*\"(?=, couleur)", "", b) for b in blocs]


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    numeros = [re.findall(r"^(\d\.|   [a-d]\.)", lire(d, nom), re.M) for d in DOSSIERS]
    ok(all(x == numeros[0] for x in numeros), f"{nom} : même numérotation partout")
    ok(sum(x[0] != " " for x in numeros[0]) <= (6 if "guided" in nom else 4), f"{nom} : nombre de questions")
    ok(sum(x[0] == " " for x in numeros[0]) <= 15, f"{nom} : nombre de sous-questions")
    ok(programmes("md", nom) == programmes("en", nom) == [], f"{nom} : pas de programme dans l'énoncé")
    ok(len(programmes("sol", nom)) == len(programmes("sol-en", nom)), f"{nom} : autant de programmes FR et EN")
    for a, b in (("md", "en"), ("sol", "sol-en")):
        ta, tb = lire(a, nom), lire(b, nom)
        if nom.startswith("C04"):  # « 12 h » s'écrit 12, 12:00 ou 13:00 en anglais
            tb = tb.replace(":00", "")
        ok(nombres(ta) == nombres(tb), f"{nom} : mêmes nombres dans {a} et {b}")
        ok(formules(ta) == formules(tb), f"{nom} : mêmes formules dans {a} et {b}")
        ok(traces(ta) == traces(tb), f"{nom} : mêmes figures dans {a} et {b}")
    existants, courant = set(), ""
    for x in numeros[0]:
        if x[0] != " ":
            courant = x[0]
            existants.add((courant, ""))
        else:
            existants.add((courant, x.strip()[0]))
    for d in DOSSIERS:
        hors_code = re.sub(r"```.*?```|`[^`\n]*`", "", lire(d, nom), flags=re.S)
        ok(not re.search(INTERDITS, hors_code, re.I), f"{d}/{nom} : notation ou outil interdit")
        for q, s in re.findall(r"question (\d)\)(?: ([a-d])\))?", hors_code):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")

# ── C01 L'iode 131 ──────────────────────────────────────────────────────────
G, A = "C01-guided", "C01-autonomous"
lam = log(2) / 8
ok(proche(1 - exp(-lam * 8), 0.5), "C01 demi-vie")
ecrit([G, A], lam, "0.0866", "C01 lambda")
ok(all(proche(exp(-lam * t), 0.5 ** (t / 8)) for t in (0, 1, 5.5, 8, 24, 80)), "C01 P(T>t)")
ecrit([G, A], 8 / log(2), "11.5", "C01 E(T)")
ok(proche(integrale(lambda t: t * lam * exp(-lam * t), 0, 600), 1 / lam, 1e-3), "C01 E(T), contrôle par intégrale")
ecrit([G, A], exp(-1), "0.3679", "C01 P(T>E(T))")
ok(round(100 * exp(-1)) == 37, "C01 37 %")
ok(proche(exp(-24 * lam), F(1, 8)) and F(1, 8) == F("0.125"), "C01 P(T>24)")
ok(proche(exp(-32 * lam) / exp(-24 * lam), 0.5), "C01 absence de mémoire")
ok(proche(exp(-16 * lam), 0.25), "C01 deux demi-vies")
ok(10**6 * F(1, 2) == 500000 and sqrt(10**6 / 4) == 500, "C01 E(R) et écart type")
ok(F(500, 500000) == F("0.001") and 500000 // 100 == 5000 == 10 * 500, "C01 0.1 % et dix écarts types")
h = 1e-4
N = lambda t: 1e6 * exp(-lam * t)  # noqa: E731
ok(all(proche((N(t + h) - N(t - h)) / (2 * h), -lam * N(t), 1e-2) for t in (0, 3, 20)), "C01 y' = -lambda y")
seuil = log(1000) / lam
ok(proche(seuil, 8 * log(1000) / log(2)), "C01 durée exacte")
ecrit([G, A], seuil, "79.7", "C01 déchets")
ok(80 == 10 * 8 and 2**10 == 1024 and F(1, 1024) < F(1, 1000) < F(1, 2**9), "C01 dix demi-vies")
p = 1 - 0.5 ** (1 / 8)
ok(proche(p, 1 - exp(-lam)) and proche((1 - p) ** 8, 0.5), "C01 p et P(K>8)")
ecrit([G, A], p, "0.0830", "C01 p")
# loi exacte du nombre de noyaux restants (10 000 ; q^j), par une queue binomiale approchée à 6 écarts types
for j, sens in ((7, 1), (9, -1)):
    m, s = 10000 * 0.5 ** (j / 8), sqrt(10000 * 0.5 ** (j / 8) * (1 - 0.5 ** (j / 8)))
    ok(sens * (m - 5000) > 6 * s, f"C01 simulation : jour {j}, seuil à plus de 6 écarts types")
plus = 0.5 * (1 - comb(10000, 5000) / 2**10000)
ok(0.49 < plus < 0.5, "C01 un peu plus de 5000 : presque une fois sur deux")
for nom in (G, A):
    for dossier in ("sol", "sol-en"):
        (prog,) = programmes(dossier, nom)
        vus = set()
        for graine in (1, 2, 3):
            sorties = lancer(prog, graine)[1].split()
            ok(len(sorties) == 5 and set(sorties) <= {"8", "9"}, f"C01 {dossier}/{nom} : simulation {graine}")
            vus |= set(sorties)
        ok(vus == {"8", "9"}, f"C01 {dossier}/{nom} : 8 et 9 apparaissent")

# ── C02 Fabriquer une loi exponentielle ─────────────────────────────────────
G, A = "C02-guided", "C02-autonomous"
rep = lambda t: 1 - exp(-0.2 * t)  # noqa: E731
ok([int(6 * F(k - 1, 6)) + 1 for k in range(1, 7)] == [1, 2, 3, 4, 5, 6], "C02 dé : début de chaque intervalle")
ok(all(int(6 * (F(k, 6) - F(1, 1000))) + 1 == k for k in range(1, 7)), "C02 dé : fin de chaque intervalle")
ok(1 / F("0.2") == 5, "C02 E(X)")
ok(all(proche(rep(-5 * log(1 - u)), u) for u in (0, 0.2, 0.5, 0.9, 0.999)), "C02 réciproque de F")
ok(proche(-5 * log(0.5), 5 * log(2)) and proche(-5 * log(0.1), 5 * log(10)), "C02 valeurs exactes")
ecrit([G, A], 5 * log(2), "3.47", "C02 u = 0.5")
ecrit([G, A], 5 * log(10), "11.51", "C02 u = 0.9")
ecrit([G, A], 5 * log(2), "3.5", "C02 lecture 0.5")
ecrit([G, A], 5 * log(10), "11.5", "C02 lecture 0.9")
ecrit([G, A], exp(-1), "0.3679", "C02 P(X>5)")
ok(F(60, 5) == 12, "C02 douze appels par heure")
ok(4 * 5 / 100 == 0.2, "C02 moyenne : 4.8 à 5.2 = 4 écarts types")
s = sqrt(exp(-1) * (1 - exp(-1)) / 10000)
ok((exp(-1) - 0.35) / s > 3.5 and (0.39 - exp(-1)) / s > 3.5, "C02 fréquence : plus de 3.5 écarts types")
ok(0.2 / (sqrt(12) / 100) > 5, "C02 appels : plus de 5 écarts types")
ok(proche(integrale(lambda t: 2 * t, 0, 1), 1) and proche(integrale(lambda t: 2 * t, 0, 0.3), 0.3**2), "C02 densité g, G")
ok(proche(integrale(lambda t: 2 * t * t, 0, 1), F(2, 3)), "C02 E(Z)")
random.seed(1)
essais = 40000  # tolérance 4 écarts types : 4 × 0.5 / 200 = 0.01 ; écart type de Z : 0.236
for nom_loi, tirage in (("racine", lambda: sqrt(random.random())), ("max", lambda: max(random.random(), random.random()))):
    ech = [tirage() for _ in range(essais)]
    ok(all(abs(sum(z <= t for z in ech) / essais - t * t) < 0.01 for t in (0.3, 0.5, 0.8)), f"C02 {nom_loi} : répartition t²")
    ok(abs(sum(ech) / essais - 2 / 3) < 0.005, f"C02 {nom_loi} : moyenne 2/3")


def controle_c02(sortie, label):
    moyenne, frequence, appels = map(float, sortie.split())
    ok(4.8 < moyenne < 5.2, f"{label} : moyenne")
    ok(0.35 < frequence < 0.39, f"{label} : fréquence")
    ok(11.8 < appels < 12.2, f"{label} : appels")


for dossier in ("sol", "sol-en"):
    prog = programmes(dossier, G)
    ok(len(prog) == 3, f"C02 {dossier} : trois programmes")
    for graine in (1, 2, 3):
        controle_c02(lancer("\n".join(prog), graine)[1], f"C02 {dossier}/{G} graine {graine}")
    (prog,) = programmes(dossier, A)
    for graine in (1, 2, 3):
        controle_c02(lancer(prog, graine)[1], f"C02 {dossier}/{A} graine {graine}")
for d in DOSSIERS:
    ok("1-exp(-0.2*x)" in lire(d, G) or d.startswith("sol"), f"C02 {d} : courbe de F")

# ── C03 Le paradoxe du bus ──────────────────────────────────────────────────
G, A = "C03-guided", "C03-autonomous"
ok(F(0 + 10, 2) == 5 and F(10 - 7, 10) == F("0.3"), "C03 bus réguliers")
ok(F(15, 20) == F(3, 4) and F(5, 20) == F(1, 4), "C03 intervalle long")
ok(F(1, 4) * F("2.5") == F("0.625") and F(3, 4) * F("7.5") == F("5.625"), "C03 pondération")
ecrit([G, A], F("0.625") + F("5.625"), "6.25", "C03 attente moyenne")


def attente(t, d=5):
    """Attente du voyageur arrivé à l'instant t du cycle : bus à 10 − d et 20."""
    return 10 - d - t if t <= 10 - d else 20 - t


instants = [(i + F(1, 2)) / 100 for i in range(2000)]
att = [attente(t) for t in instants]
repW = lambda t: F(t, 10) if t <= 5 else F(5 + t, 20)  # noqa: E731
ok(all(F(sum(w <= t for w in att), 2000) == repW(t) for t in range(0, 16)), "C03 répartition de W, par dénombrement")
ok(repW(0) == 0 and F(5, 10) == F(5 + 5, 20) and repW(15) == 1, "C03 raccord en 5")
ok(5 * F(1, 10) + 10 * F(1, 20) == 1, "C03 aire 1")
ok(F(25, 20) + F(225 - 25, 40) == F("1.25") + 5 == F("6.25"), "C03 E(W) par primitives")
ok(proche(integrale(lambda t: t / 10, 0, 5) + integrale(lambda t: t / 20, 5, 15), 6.25), "C03 E(W), contrôle numérique")
ok(1 - repW(10) == F(1, 4), "C03 P(W>10)")
for d in range(0, 11):
    moyenne = F(10 - d, 20) * F(10 - d, 2) + F(10 + d, 20) * F(10 + d, 2)
    ok(moyenne == F(200 + 2 * d * d, 40) == 5 + F(d * d, 20), f"C03 formule d = {d}")
    ok(sum(attente(t, d) for t in instants) / 2000 == moyenne, f"C03 d = {d}, par dénombrement")
ok(5 + F(100, 20) == 10, "C03 d = 10")
ok(F(1, 4) * 5 == F("1.25") and F(3, 4) * 15 == F("11.25"), "C03 longueur moyenne, termes")
ecrit([G, A], F("1.25") + F("11.25"), "12.5", "C03 longueur moyenne")
ok(F("12.5") / 2 == F("6.25"), "C03 la moitié de 12.5")
ecrit([G, A], exp(-1), "0.3679", "C03 P(Z>10)")
ecrit([G, A], exp(-1.5), "0.2231", "C03 P(Z>15)")
ok(exp(-1) > 1 / 3 and exp(-1.5) > 1 / 5, "C03 un sur trois, un sur cinq")
ok(F(10 + 30, 2) == 20 and F(10 * 10 + 30 * 30, 40) == F(1000, 40) == 25, "C03 école")

# ── C04 Deux amis se donnent rendez-vous ────────────────────────────────────
G, A = "C04-guided", "C04-autonomous"
ok(F(35 - 5, 60) == F(1, 2) and F(20, 60) == F(1, 3), "C04 deux exemples")
ok(60 - 15 == 45 and 45**2 == 2025 and 60**2 == 3600, "C04 aires")
ok(F(2025, 3600) == F(9, 16) and 1 - F(9, 16) == F(7, 16) == F("0.4375"), "C04 probabilité")


def aire(pts):
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))) / 2


def polygones(dossier, nom, couleur):
    blocs = re.findall(rf"polygone\((.*?), couleur=\"{couleur}\"", lire(dossier, nom))
    return [[(F(x), F(y)) for x, y in re.findall(r"point\(([\d.]+), ([\d.]+),", b)] for b in blocs]


for nom in (G, A):
    for dossier in ("sol", "sol-en"):
        (bande,) = polygones(dossier, nom, "bleu")
        ok(aire(bande) == 3600 - 2025 and all(abs(x - y) <= 15 for x, y in bande), f"C04 {dossier}/{nom} : bande dessinée")
    for dossier in ("md", "en"):
        ok("remplissage" not in lire(dossier, nom), f"C04 {dossier}/{nom} : carré vide")
pr = lambda a: 1 - (1 - F(a) / 60) ** 2  # noqa: E731
ok(all(pr(a) == 1 - F((60 - a) ** 2, 3600) == F(a, 30) - F(a * a, 3600) for a in range(61)), "C04 p(a)")
ok(pr(15) == 1 - F("0.75") ** 2 == F(7, 16) and pr(0) == 0 and pr(60) == 1, "C04 p(15)")
for cible, texte in ((0.5, "17.6"), (0.9, "41.0")):
    a = 60 * (1 - sqrt(1 - cible))
    ok(proche(pr(a), cible) and 0 <= a <= 60, f"C04 p(a) = {cible}")
    ecrit([G, A], a, texte, f"C04 attente pour {cible}")
f = lambda t: (1 - t / 60) / 30  # noqa: E731
ok(all(proche(integrale(f, 0, t), pr(t)) for t in (10, 15, 40, 60)), "C04 densité de D")
ok(all(proche(t * f(t), t / 30 - t * t / 1800) for t in (0, 10, 60)), "C04 t f(t)")
ok(F(3600, 60) - F(216000, 5400) == 60 - 40 == 20, "C04 E(D)")
ok(proche(integrale(lambda t: t * f(t), 0, 60), 20), "C04 E(D), contrôle numérique")
g = lambda x: (min(60, x + 15) - max(0, x - 15)) / 60  # noqa: E731
formule = lambda x: (x + 15) / 60 if x <= 15 else 0.5 if x <= 45 else (75 - x) / 60  # noqa: E731
ok(all(proche(g(x), formule(x)) for x in range(61)), "C04 g par morceaux")
ok(F(225, 120) == F("1.875") and F(15, 4) == F("3.75"), "C04 première intégrale, termes")
prim = lambda x: F(5 * x, 4) - F(x * x, 120)  # noqa: E731
ok(prim(60) == 75 - 30 == 45 and prim(45) == F("56.25") - F("16.875") == F("39.375"), "C04 troisième intégrale, termes")
for a, b, v in ((0, 15, 5.625), (15, 45, 15), (45, 60, 5.625)):
    ok(proche(integrale(g, a, b), v), f"C04 intégrale de g sur [{a} ; {b}]")
ok(2 * F("5.625") + 15 == F("26.25") and F("26.25") / 60 == F(7, 16), "C04 valeur moyenne")

# ── C05 Le bâton brisé ──────────────────────────────────────────────────────
G, A = "C05-guided", "C05-autonomous"


def morceaux(x, y):
    a, b = sorted((F(x), F(y)))
    return [a, b - a, 1 - b]


def triangle(m):
    m = sorted(m)
    return m[2] < m[0] + m[1]


ok(morceaux("0.2", "0.6") == [F("0.2"), F("0.4"), F("0.4")] and triangle(morceaux("0.2", "0.6")), "C05 0.2 et 0.6")
ok(morceaux("0.1", "0.3") == [F("0.1"), F("0.2"), F("0.7")] and not triangle(morceaux("0.1", "0.3")), "C05 0.1 et 0.3")
grille = [(F(2 * i + 1, 122), F(2 * j + 1, 122)) for i in range(61) for j in range(61)]
ok(all(triangle(morceaux(x, y)) == (max(morceaux(x, y)) < F(1, 2)) for x, y in grille), "C05 condition : moins de 0.5")
ok(2 * F(1, 2) ** 3 == F(1, 4), "C05 première probabilité")


def dedans(pt, pts):
    signes = [(x2 - x1) * (pt[1] - y1) - (y2 - y1) * (pt[0] - x1) for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1])]
    return all(s > 0 for s in signes) or all(s < 0 for s in signes)


for nom in (G, A):
    for dossier in ("sol", "sol-en"):
        (bleu,), (orange,) = polygones(dossier, nom, "bleu"), polygones(dossier, nom, "orange")
        ok(aire(bleu) == aire(orange) == F(1, 8), f"C05 {dossier}/{nom} : aires dessinées")
        ok(
            all(triangle(morceaux(*pt)) == (dedans(pt, bleu) or dedans(pt, orange)) for pt in grille),
            f"C05 {dossier}/{nom} : région dessinée",
        )
    for dossier in ("md", "en"):
        ok("remplissage" not in lire(dossier, nom), f"C05 {dossier}/{nom} : carré vide")
xs = [F(2 * i + 1, 2000) for i in range(1000)]
ok(all(F(sum(max(x, 1 - x) <= F(k, 100) for x in xs), 1000) == 2 * F(k, 100) - 1 for k in range(50, 101)), "C05 loi de L")
ok(2 * F(3, 5) - 1 == (F(3, 5) - F(1, 2)) / (1 - F(1, 2)), "C05 répartition uniforme")
ok(F(1, 2) * (F(1, 2) + 1) == F(3, 4) == F("0.75") and proche(integrale(lambda t: 2 * t, 0.5, 1), 0.75), "C05 E(L)")
q = lambda t: (1 - t) / t  # noqa: E731
for t in (F("0.6"), F("0.75"), F("0.9")):
    cs = [t * F(2 * i + 1, 3600) for i in range(1800)]
    ok(F(sum(triangle([c, t - c, 1 - t]) for c in cs), 1800) == q(t), f"C05 q({t}), par dénombrement")
ok(q(F("0.6")) == F(2, 3) and q(F("0.9")) == F(1, 9), "C05 q(0.6) et q(0.9)")
ok(proche(-2 - (2 * log(0.5) - 1), 2 * log(2) - 1), "C05 primitive")
ok(proche(integrale(lambda t: 2 * q(t), 0.5, 1), 2 * log(2) - 1), "C05 intégrale, contrôle numérique")
ecrit([G, A], 2 * log(2) - 1, "0.3863", "C05 seconde probabilité")
ok(round(100 * (2 * log(2) - 1)) == 39, "C05 39 %")
p2, r = 2 * log(2) - 1, sqrt(100000)
ok(0.006 / (sqrt(0.25 * 0.75) / r) > 4, "C05 simulation 1 : plus de 4 écarts types")
ok(min(p2 - 0.38, 0.393 - p2) / (sqrt(p2 * (1 - p2)) / r) > 4, "C05 simulation 2 : plus de 4 écarts types")
for nom in (G, A):
    for dossier in ("sol", "sol-en"):
        prog = "\n".join(programmes(dossier, nom))
        for graine in (1, 2):
            f1, f2 = map(float, lancer(prog, graine)[1].split())
            ok(0.244 < f1 < 0.256 and 0.38 < f2 < 0.393, f"C05 {dossier}/{nom} : simulation {graine}")

print(f"{n} assertions vérifiées")
