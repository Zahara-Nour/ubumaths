"""Vérification des résultats des corrigés — « Loi géométrique · Grands classiques » (Tle maths complémentaires).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les corrigés et exécutés, avec une graine fixée pour les simulations.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import contextlib
import io
import itertools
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


# ── Fichiers : au complet, même numérotation, mêmes nombres, renvois ────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
INTERDITS = r"récurrence|induction|variance|\\sum|\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\sim|densité|density|\d,\d"


def nombres(texte):
    texte = re.sub(r"^[ ]*```python.*?^[ ]*```", "", texte, flags=re.S | re.M)
    return sorted(re.findall(r"\d+(?:\.\d+)?", texte))


def formules(texte):
    """Formules affichées et tableaux : identiques d'une langue à l'autre."""
    return re.findall(r"\$\$.*?\$\$", texte, re.S)


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    numeros = [re.findall(r"^(\d\.|   [a-d]\.)", lire(d, nom), re.M) for d in DOSSIERS]
    ok(all(x == numeros[0] for x in numeros), f"{nom} : même numérotation partout")
    ok(sum(x[0] != " " for x in numeros[0]) <= (6 if "guided" in nom else 4), f"{nom} : nombre de questions")
    ok(programmes("md", nom) == programmes("en", nom) == [], f"{nom} : pas de programme dans l'énoncé")
    ok(len(programmes("sol", nom)) == len(programmes("sol-en", nom)), f"{nom} : autant de programmes FR et EN")
    for a, b in (("md", "en"), ("sol", "sol-en")):
        ok(nombres(lire(a, nom)) == nombres(lire(b, nom)), f"{nom} : mêmes nombres dans {a} et {b}")
        ok(formules(lire(a, nom)) == formules(lire(b, nom)), f"{nom} : mêmes formules dans {a} et {b}")
    existants, courant = set(), ""
    for x in numeros[0]:
        if x[0] != " ":
            courant = x[0]
            existants.add((courant, ""))
        else:
            existants.add((courant, x.strip()[0]))
    for d in DOSSIERS:
        hors_code = re.sub(r"```python.*?```|`[^`\n]*`", "", lire(d, nom), flags=re.S)
        ok(not re.search(INTERDITS, hors_code, re.I), f"{d}/{nom} : notation ou outil interdit")
        for q, s in re.findall(r"question (\d)\)(?: ([a-d])\))?", hors_code):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")


def attente(p):
    """Espérance d'une loi géométrique, retrouvée par une somme partielle très longue."""
    q, s = 1 - float(p), 0.0
    for k in range(1, 20000):
        s += k * q ** (k - 1) * float(p)
    return s


# ── C01 Le collectionneur de vignettes ──────────────────────────────────────
G1, A1 = "C01-guided", "C01-autonomous"
ok(F(2, 6) == F(1, 3) and F(2, 3) * F(1, 3) == F(2, 9), "C01 P(X=2)")
ecrit([G1], F(2, 9), "0.2222", "C01 P(X=2)")
ok(F(2, 3) ** 5 == F(32, 243), "C01 P(X>5)")
ecrit([G1], F(32, 243), "0.1317", "C01 P(X>5)")
ok(1 / F(1, 3) == 3 and abs(attente(F(1, 3)) - 3) < 1e-9, "C01 E(X)")
moyennes = [1 / F(6 - i, 6) for i in range(6)]
ok(moyennes == [F(6, 6 - i) for i in range(6)] == [1, F("1.2"), F("1.5"), 2, 3, 6], "C01 attentes")
ok(all(abs(attente(1 / m) - m) < 1e-9 for m in moyennes), "C01 attentes, contrôle par somme")
ok(sum(moyennes) == F("14.7"), "C01 E(N)")
ok(sum(moyennes[:3]) == F("3.7") and sum(moyennes[3:]) == 11, "C01 deux moitiés")
ok(F("2.9") < 11 / F("3.7") < F("3.1"), "C01 environ trois fois plus")
ok(F(5, 6) ** 16 / F(5, 6) ** 10 == F(5, 6) ** 6, "C01 absence de mémoire")
ecrit([G1, A1], F(5, 6) ** 6, "0.3349", "C01 plus de 6 paquets")


def album(m):
    return m * sum(F(1, k) for k in range(1, m + 1))


ok(album(6) == F("14.7"), "C01 formule n=6")
ok(album(50) == sum(1 / F(50 - i, 50) for i in range(50)), "C01 formule, réindexation")
ecrit([G1], album(50), "225", "C01 n=50")
ecrit([G1], album(100), "518.7", "C01 n=100")
ecrit([G1, A1], album(660), "4666", "C01 n=660")
dernieres = sum(F(660, k) for k in range(1, 51))
ok(dernieres == F(660, 50) * album(50), "C01 50 dernières, par moyenne(50)")
ecrit([G1, A1], dernieres, "2969", "C01 50 dernières")
ecrit([G1, A1], 100 * dernieres / album(660), "63.6", "C01 part des 50 dernières")
ecrit([G1], 100 * F(2969, 4666), "63.6", "C01 part, avec les valeurs arrondies")
seconde = sum(F(660, k) for k in range(1, 331))
ok(seconde == 2 * album(330), "C01 seconde moitié, par moyenne(330)")
ecrit([G1], seconde, "4209", "C01 seconde moitié")
ecrit([G1], album(660) - seconde, "457", "C01 première moitié")
ok(4666 - 4209 == 457, "C01 différence écrite")

ecart_type = sqrt(sum((1 - 1 / m) * m * m for m in moyennes)) / 100
ok(F("0.3") / F(ecart_type) > 4, "C01 simulation : 14.4 à 15 = plus de 4 écarts types")
for dossier, fonction in (("sol", "moyenne"), ("sol-en", "mean")):
    prog = programmes(dossier, G1)
    ok(len(prog) == 3, f"C01 {dossier} : trois programmes")
    espace, sortie = lancer(prog[0])
    ok(sortie == "6 14.7\n50 225.0\n100 518.7\n660 4666.3\n", f"C01 {dossier} : {fonction}")
    ok(round(660 / 50 * espace[fonction](50)) == 2969, f"C01 {dossier} : 50 dernières")
    ok(round(660 / 330 * espace[fonction](330)) == 4209, f"C01 {dossier} : seconde moitié")
    for expr in (f"`660 / 50 * {fonction}(50)`", f"`660 / 330 * {fonction}(330)`"):
        ok(expr in lire(dossier, G1), f"C01 {dossier} : {expr}")
    for graine in (1, 2, 3):
        ok(14.4 < float(lancer(prog[1] + prog[2], graine)[1]) < 15, f"C01 {dossier} : simulation {graine}")
    prog = programmes(dossier, A1)
    ok(len(prog) == 2, f"C01 autonome {dossier} : deux programmes")
    ok(lancer(prog[0])[1] == "4666\n2969\n0.636\n", f"C01 autonome {dossier} : achats")
    ok(14.4 < float(lancer(prog[1])[1]) < 15, f"C01 autonome {dossier} : simulation")

# ── C02 Des naissances jusqu'à la première fille ────────────────────────────
G2, A2 = "C02-guided", "C02-autonomous"
d = F(1, 2)
loi_x = [d**k for k in range(1, 7)]
ok(loi_x[:3] == [F(1, 2), F(1, 4), F(1, 8)] and d**4 == F(1, 16), "C02 loi de X")
for k, texte in enumerate(("50", "25", "12.5", "6.3", "3.1", "1.6"), 1):
    ok(abs(100 * loi_x[k - 1] - F(texte)) <= F(1, 20), f"C02 barre {k}")
    for nom, dossier in itertools.product((G2, A2), ("sol", "sol-en")):
        ok(re.search(rf"^ +{k} = {re.escape(texte)} %$", lire(dossier, nom), re.M), f"C02 {dossier}/{nom} : barre {k}")
ok(1 / d == 2 and abs(attente(d) - 2) < 1e-9 and 1 / d - 1 == 1, "C02 E(X) et E(G)")

# Règle « au plus quatre enfants » : toutes les familles, énumérées.
familles = {"F": d, "GF": d**2, "GGF": d**3, "GGGF": d**4, "GGGG": d**4}
ok(sum(familles.values()) == 1, "C02 total 1")


def loi(f):
    sortie = {}
    for famille, p in familles.items():
        sortie[f(famille)] = sortie.get(f(famille), 0) + p
    return sortie


def esperance(f):
    return sum(f(famille) * p for famille, p in familles.items())


filles, garcons = (lambda s: s.count("F")), (lambda s: s.count("G"))
part = lambda s: F(s.count("F"), len(s))  # noqa: E731
ok(loi(len) == {1: F(1, 2), 2: F(1, 4), 3: F(1, 8), 4: F(1, 8)}, "C02 loi de Y")
ok(esperance(len) == F(15, 8) == F("1.875") == F(4 + 4 + 3 + 4, 8), "C02 E(Y)")
ok(loi(filles) == {1: F(15, 16), 0: F(1, 16)} and esperance(filles) == F(15, 16), "C02 filles")
ok(loi(garcons) == {0: F(1, 2), 1: F(1, 4), 2: F(1, 8), 3: F(1, 16), 4: F(1, 16)}, "C02 loi de H")
ok(esperance(garcons) == F(15, 16) == F(4 + 4 + 3 + 4, 16), "C02 garçons")
ok(esperance(filles) + esperance(garcons) == esperance(len), "C02 somme des moyennes")
ok(loi(part) == {1: F(1, 2), d: F(1, 4), F(1, 3): F(1, 8), F(1, 4): F(1, 16), 0: F(1, 16)}, "C02 loi de R")
ok(esperance(part) == F(131, 192) == d + F(1, 8) + F(1, 24) + F(1, 64), "C02 E(R)")
ecrit([G2, A2], F(131, 192), "0.68", "C02 E(R)")
seize = {s: 16 * p for s, p in familles.items()}
ok(seize["F"] == 8 and seize["GGGF"] + seize["GGGG"] == 2, "C02 seize familles")
ok(filles("GGGFGGGG") == 1 and garcons("GGGFGGGG") == 7, "C02 deux familles de quatre")
ok([sum(c * f(s) for s, c in seize.items()) for f in (len, filles, garcons)] == [30, 15, 15], "C02 trente enfants")
ok(F(100, 205) == F(20, 41) and 1 / F(20, 41) == F("2.05"), "C02 p réel et E(X)")
ecrit([G2], F(20, 41), "0.4878", "C02 p réel")
ok(F("2.05") - 1 == F("1.05") == F(105, 100), "C02 garçons pour une fille")


def une_de_chaque(k):
    """Probabilité de s'arrêter exactement au k-ième enfant, par énumération."""
    s = 0
    for t in itertools.product("FG", repeat=k):
        s += len(set(t)) == 2 and len(set(t[:-1])) == 1
    return F(s, 2**k)


ok(all(une_de_chaque(k) == d ** (k - 1) for k in range(2, 11)), "C02 loi de Z")
ok(1 + 2 == 3 and abs(sum(k * float(d) ** (k - 1) for k in range(2, 200)) - 3) < 1e-9, "C02 E(Z)")
ok(1 - sum(une_de_chaque(k) for k in (2, 3, 4)) == F(1, 8) == d**3, "C02 P(Z>4)")

# ── C03 La crue centennale ──────────────────────────────────────────────────
G3, A3 = "C03-guided", "C03-autonomous"
q = F("0.99")
ok(1 / F("0.01") == 100 and abs(attente(0.01) - 100) < 1e-6, "C03 E(X)")
ecrit([G3, A3], 1 - q**10, "0.0956", "C03 10 ans")
ecrit([G3], 1 - q**30, "0.2603", "C03 30 ans")
ecrit([G3, A3], 1 - q**100, "0.6340", "C03 100 ans")
ok(1 - q**30 > F(1, 4), "C03 plus d'une chance sur quatre en 30 ans")
s0, s1 = [comb(100, k) * F("0.01") ** k * q ** (100 - k) for k in (0, 1)]
ok(s1 == q**99, "C03 P(S=1) = 0.99^99")
ecrit([G3, A3], s0, "0.3660", "C03 P(S=0)")
ecrit([G3, A3], s1, "0.3697", "C03 P(S=1)")
ecrit([G3, A3], 1 - s0 - s1, "0.2642", "C03 P(S>=2)")
ok(s0 > F(1, 3) and 1 - s0 - s1 > F(1, 4) and round(100 * s1) == 37, "C03 commentaires")
ecrit([G3, A3], log(0.1) / log(0.99), "229.1", "C03 quotient des logarithmes")
ok(next(k for k in range(1, 999) if 1 - q**k > F("0.9")) == 230, "C03 seuil 230")
ecrit([G3], q**229, "0.1001", "C03 0.99^229")
ecrit([G3], q**230, "0.0991", "C03 0.99^230")
ok((q**110 - q**120) / q**110 == 1 - q**10, "C03 absence de mémoire")


def risque(t, ans):
    return 1 - (1 - F(1, t)) ** ans


ecrit([G3], risque(100, 50), "0.3950", "C03 digue T=100")
ecrit([G3], risque(1000, 50), "0.0488", "C03 digue T=1000")
pmax = 1 - exp(log(0.95) / 50)
ecrit([G3, A3], pmax, "0.001025", "C03 p maximal")
ecrit([G3, A3], 1 / pmax, "975.3", "C03 T minimal")
ok(risque(976, 50) <= F("0.05") < risque(975, 50), "C03 T entier minimal 976")
ok(all("976" in lire(x, y) for x in ("sol", "sol-en") for y in (G3, A3)), "C03 976 écrit")
ok(1 / F("0.02") == 50, "C03 période de retour 50 ans")
ecrit([G3], 1 - F("0.98") ** 30, "0.4545", "C03 climat 30 ans")
for t, texte in ((10, "0.6513"), (50, "0.6358"), (100, "0.6340"), (1000, "0.6323")):
    ecrit([A3], risque(t, t), texte, f"C03 crue de période {t}")
ok(all(F("0.63") < risque(t, t) for t in range(2, 301)), "C03 conjecture : au-dessus de 0.63")
ok(all(risque(t + 1, t + 1) < risque(t, t) for t in range(2, 200)), "C03 conjecture : décroissance")
ok(all(float(risque(t, t)) < 2 / 3 for t in (10, 50, 100, 1000)), "C03 moins de deux chances sur trois")

print(f"{n} assertions vérifiées")
