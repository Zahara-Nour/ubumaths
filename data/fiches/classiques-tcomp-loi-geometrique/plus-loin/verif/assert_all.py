"""Vérification des résultats des corrigés — « Loi géométrique · Pour aller plus loin » (Tle complémentaires).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), en calcul exact
(Fraction). Les programmes sont LUS dans les .md puis exécutés, avec une graine fixée.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import math
import random
import re
from fractions import Fraction as F
from itertools import product
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def programmes(chemin):
    """Blocs Python d'un fichier, sans leur retrait."""
    blocs = []
    for retrait, corps in re.findall(r"^( *)```python\n(.*?)^ *```", lire(chemin), re.S | re.M):
        blocs.append("\n".join(ligne[len(retrait):] for ligne in corps.split("\n")))
    ok(blocs, f"{chemin} : programme trouvé")
    ok(all(len(x) <= 45 for b in blocs for x in b.split("\n")), f"{chemin} : lignes de programme courtes")
    return blocs


# ═══ P01 ═══
def S(n, p):
    return sum(k * (1 - p) ** (k - 1) * p for k in range(1, n + 1))


D2 = F(1, 2)
ok([S(n, D2) for n in (1, 2, 3, 4)] == [F(1, 2), F(1), F(11, 8), F(13, 8)], "S_1 à S_4")
ok(f"{float(S(10, D2)):.4f}" == "1.9883", "S_10")
ok(f"{float(S(20, D2)):.4f}" == "2.0000", "S_20")
ok(F(8 + 8 + 6 + 4, 16) == F(13, 8), "S_4 par la définition (autonome)")
ok(2 * F(15, 16) - 4 * F(1, 16) == F(15, 8) - F(2, 8) == F(13, 8), "S_4 par la formule")
for chemin, nom in (("sol/P01-guided.md", "somme"), ("sol-en/P01-guided.md", "partial_sum")):
    espace = {}
    exec(programmes(chemin)[0], espace)
    ok(all(abs(espace[nom](n, 0.5) - float(S(n, D2))) < 1e-12 for n in (1, 4, 10, 20)), f"{chemin} : {nom}")

for p in (F(1, 2), F(1, 6), F(1, 5), F(9, 10), F(1, 50)):
    q = 1 - p
    r = math.sqrt(q)
    for n in range(1, 41):
        U = sum(k * q ** (k - 1) for k in range(1, n + 1))
        ok(S(n, p) == p * U, "S_n = pU_n")
        ok(U - q * U == sum(q**k for k in range(n)) - n * q**n, "U_n - qU_n")
        ok(S(n, p) == (1 - q**n) / p - n * q**n, "formule de S_n")
        ok(all(r**k > r**n for k in range(n)), "chaque puissance dépasse r^n")
        ok(n * r**n <= sum(r**k for k in range(n)) <= 1 / (1 - r), "n r^n majoré")
        ok(0 <= n * q**n <= r**n / (1 - r), "encadrement de n q^n")
    ok(abs(float(S(3000, p) - 1 / p)) < 1e-9, "S_n tend vers 1/p")
    ok(1 / p == p * 1 + q * (1 + 1 / p), "m = p + q(1 + m)")

# L'urne : 1 rouge et i noires avant le tirage i, probabilités construites tirage par tirage
survie, loi, noires = F(1), {}, 1
for i in range(1, 301):
    ok(noires == i, "composition de l'urne")
    loi[i] = survie * F(1, noires + 1)
    survie *= F(noires, noires + 1)
    noires += 1
    ok(survie == F(1, i + 1), "P(Y > k)")
    ok(loi[i] == F(1, i * (i + 1)) == F(1, i) - F(1, i + 1), "P(Y = k)")


def T(n):
    return sum(k * loi[k] for k in range(1, n + 1))


ok(all(T(n) == sum(F(1, j) for j in range(2, n + 2)) for n in range(1, 60)), "T_n")
for k in range(1, 129):
    termes = [F(1, j) for j in range(k + 1, 2 * k + 1)]
    ok(len(termes) == k and min(termes) == F(1, 2 * k) and sum(termes) >= D2, "k termes, somme au moins 1/2")
ok(T(1) == D2, "T_1")
ok(T(3) == T(1) + F(1, 3) + F(1, 4) and T(3) >= 1, "T_3")
ok(T(7) == T(3) + sum(F(1, j) for j in range(5, 9)) and T(7) >= F(3, 2), "T_7")
ok(T(15) == T(7) + sum(F(1, j) for j in range(9, 17)) and T(15) >= 2, "T_15")
ok(all(T(2**j - 1) >= F(j, 2) for j in range(1, 9)), "T dépasse tout nombre")

# ═══ P02 ═══
def rang(serie, motif):
    """Rang du lancer où le motif est complet pour la première fois (None s'il n'y est pas)."""
    i = serie.find(motif)
    return None if i < 0 else i + len(motif)


ok((rang("FFPPF", "PP"), rang("FFPPF", "PF")) == (4, 5), "exemple FFPPF")
ok((rang("PPPF", "PF"), rang("PPPF", "PP")) == (4, 2), "PPPF")
ok((rang("FPFPP", "PF"), rang("FPFPP", "PP")) == (3, 5), "FPFPP")
ok(F(1, 6) * 1 + F(5, 6) * (1 + 6) == 6, "le dé : m = 6")


def series(n):
    return ["".join(s) for s in product("PF", repeat=n)]


N = 14
TOUTES = {n: series(n) for n in range(1, N + 1)}
c = {n: sum("PP" not in s for s in TOUTES[n]) for n in TOUTES}
ok(all(sum(rang(s, "PF") == n for s in TOUTES[n]) == n - 1 for n in range(2, N + 1)), "n - 1 séries")
ok({s for s in TOUTES[4] if rang(s, "PF") == 4} == {"FFPF", "FPPF", "PPPF"}, "séries A = 4")
ok([c[n] for n in (1, 2, 3, 4)] == [2, 3, 5, 8], "c_1 à c_4")
ok(all(c[n] == c[n - 1] + c[n - 2] for n in range(3, N + 1)), "relation de (c_n)")
ok(all(sum("PP" not in s and s[-1] == "F" for s in TOUTES[n]) == c[n - 1] for n in range(3, N + 1)), "dernier : face")
ok(all(sum("PP" not in s and s[-1] == "P" for s in TOUTES[n]) == c[n - 2] for n in range(3, N + 1)), "dernier : pile")
ok(F(sum("PF" not in s for s in TOUTES[4]), 16) == 1 - F(11, 16) == F(5, 16) < F(1, 3), "P(A > 4)")
ok(F(1, 4) + F(2, 8) + F(3, 16) == F(11, 16), "P(A <= 4)")
ok(F(c[4], 16) == F(8, 16) == D2, "P(B > 4)")


# Espérances exactes par limite de sommes partielles (lois exactes : comptage puis récurrences)
def moyenne(proba):
    return float(sum(n * proba(n) for n in range(2, 400)))


for n in range(N + 1, 400):
    c[n] = c[n - 1] + c[n - 2]
c[0] = 1
ok(abs(moyenne(lambda n: F(n - 1, 2**n)) - 4) < 1e-9, "E(A) = 4")
ok(abs(moyenne(lambda n: F(c[n - 1], 2 ** (n - 1)) - F(c[n], 2**n)) - 6) < 1e-9, "E(B) = 6")
ok(1 / D2 == 2 and 2 + 2 == 4, "E(X), E(Y)")
ok(3 + D2 * 0 + D2 * 6 == 6, "équation de b")
ok(3 + D2 * 0 + D2 * 2 == 4, "E(A) après la course")


def victoires(s1, s2, n):
    """Probabilités exactes que s1, puis s2, gagne en n lancers au plus ; durée moyenne tronquée."""
    etats, g1, g2, duree = {"": F(1)}, F(0), F(0), F(0)
    for i in range(1, n + 1):
        suivants = {}
        for debut, pr in etats.items():
            for x in "PF":
                s = (debut + x)[-3:]
                if s.endswith(s1):
                    g1, duree = g1 + pr / 2, duree + i * pr / 2
                elif s.endswith(s2):
                    g2, duree = g2 + pr / 2, duree + i * pr / 2
                else:
                    suivants[s] = suivants.get(s, 0) + pr / 2
        etats = suivants
    return float(g1), float(g2), float(duree)


for s1, s2, p1 in (("PF", "PP", D2), ("FP", "PP", F(3, 4)), ("FPP", "PPP", F(7, 8))):
    g1, g2, duree = victoires(s1, s2, 400)
    ok(abs(g1 - float(p1)) < 1e-9 and abs(g2 - float(1 - p1)) < 1e-9, f"{s1} contre {s2}")
    if s1 == "PF":
        ok(abs(duree - 3) < 1e-9, "durée moyenne de la course : 3")
for m, s2 in ((2, "PP"), (3, "PPP")):
    s1 = "F" + s2[1:]
    for s in TOUTES[10]:
        if s.startswith(s2):
            ok(rang(s, s1) is None or rang(s, s1) > m, "départ tout en pile : Bilal gagne")
        elif s2 in s:
            ok(rang(s, s1) < rang(s, s2), "sinon Ana gagne avant")
ok((0.75, 0.875) == (3 / 4, 7 / 8), "décimaux des probabilités")

# Programmes : la fonction duel de l'énoncé avec la fonction frequence du corrigé
for version in ("guided", "autonomous"):
    for enonce, corrige, nom, duels in (
        ("md", "sol", "frequence", (("FP", "PP", 0.75), ("FPP", "PPP", 0.875))),
        ("en", "sol-en", "frequency", (("TH", "HH", 0.75), ("THH", "HHH", 0.875))),
    ):
        random.seed(2026)
        espace, affiche = {}, []
        espace["print"] = affiche.append
        exec(programmes(f"{enonce}/P02-{version}.md")[0], espace)
        exec(programmes(f"{corrige}/P02-{version}.md")[0], espace)
        for i, (s1, s2, attendu) in enumerate(duels):
            f = affiche[i] if version == "autonomous" else espace[nom](s1, s2)
            ok(abs(f - attendu) < 0.015, f"{corrige} {version} : {nom}({s1}, {s2})")
            ok(f'{nom}("{s1}", "{s2}")' in lire(f"{corrige}/P02-{version}.md"), "appel écrit dans le corrigé")
ok(max(math.sqrt(p * (1 - p) / 10000) for p in (0.75, 0.875)) * 2 < 0.01, "écart rarement supérieur à 0.01")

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
            fa, fb = ([re.sub(r"\\text\{.*?\}", "", x) for x in FORMULE.findall(t)] for t in (a, b))
            # l'ordre des mots change parfois l'ordre des formules d'une phrase : on compare les listes triées
            ok(len(fa) > 10 and sorted(fa) == sorted(fb), f"{fr}/{en} {nom} : mêmes formules")
            ok(questions(a) == questions(b), f"{fr}/{en} {nom} : mêmes questions")
            ra = re.findall(r"\d\)(?: [a-z]\))?", a)
            rb = re.findall(r"\d\)(?: [a-z]\))?", b)
            ok(ra == rb, f"{fr}/{en} {nom} : mêmes renvois")
        ok(questions(lire(f"md/{nom}")) == questions(lire(f"sol/{nom}")), f"{nom} : une réponse par question")
        existe, numero = set(), ""
        for x in questions(lire(f"md/{nom}")):
            if x[0] != " ":
                numero = x[0] + ")"
                existe.add(numero)
            else:
                existe.add(f"{numero} {x.strip()[0]})")
        for dossier in ("md", "sol"):
            for renvoi in re.findall(r"questions? (\d\)(?: [a-z]\))?)(?: et (\d\)(?: [a-z]\))?))?", lire(f"{dossier}/{nom}")):
                ok(all(x in existe for x in renvoi if x), f"{dossier}/{nom} : renvoi {renvoi}")

print(f"OK — {nb} assertions")
