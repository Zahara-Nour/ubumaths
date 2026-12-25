"""Vérification des résultats des corrigés — « Pour aller plus loin », suites (Tle complémentaires).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), en calcul
exact (Fraction). Les matrices, les égalités numériques et les figures sont aussi LUES dans les .md.
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import re
from fractions import Fraction as F
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def f(*textes):
    return [F(t) for t in textes]


def fois(ligne, matrice):
    """Produit d'une ligne par une matrice."""
    return [sum(x * rang[j] for x, rang in zip(ligne, matrice)) for j in range(len(matrice[0]))]


def suite(depart, matrice, n):
    lignes = [depart]
    for _ in range(n):
        lignes.append(fois(lignes[-1], matrice))
    return lignes


M = [f("0.9", "0.1"), f("0.3", "0.7")]
T = [f("0.8", "0.2"), f("0.4", "0.6")]
K = [f("0.8", "0.1", "0.1"), f("0.2", "0.7", "0.1"), f("0.2", "0.2", "0.6")]
L = [f("0", "1"), f("1", "0")]
N = 40
D23 = F(2, 3)

# ── Énoncé : exemple de la machine ──
for nom, mat in (("M", M), ("T", T), ("K", K), ("L", L)):
    ok(all(sum(rang) == 1 for rang in mat), f"{nom} : lignes de somme 1")
ok(fois(f("0.6", "0.4"), M) == f("0.66", "0.34"), "exemple : ligne × M")
ok(fois(f("0.75", "0.25"), M) == f("0.75", "0.25"), "exemple : distribution invariante")

# ── Question 1 : le temps ──
sec = [d[0] for d in suite(f("1", "0"), T, N)]
pluie = [d[0] for d in suite(f("0", "1"), T, N)]
ok(sec[1] == F("0.8"), "s_1")
ok(sec[2] == F("0.72"), "s_2")
ok(all(sec[n + 1] == F("0.4") * sec[n] + F("0.4") for n in range(N)), "relation de (s_n)")
ok(all(pluie[n + 1] == F("0.4") * pluie[n] + F("0.4") for n in range(N)), "relation de (r_n)")
ok(D23 == F("0.4") * D23 + F("0.4"), "suite constante 2/3")
ok(sec[0] - D23 == F(1, 3), "premier terme de (s_n - 2/3)")
ok(pluie[0] - D23 == -D23, "premier terme de (r_n - 2/3)")
ok(all(sec[n] == D23 + F(1, 3) * F("0.4") ** n for n in range(N + 1)), "formule de s_n")
ok(all(pluie[n] == D23 - D23 * F("0.4") ** n for n in range(N + 1)), "formule de r_n")
ok(pluie[1:4] == f("0.4", "0.56", "0.624"), "r_1, r_2, r_3")
ok(abs(sec[N] - D23) < F(1, 10**12) and abs(pluie[N] - D23) < F(1, 10**12), "limites 2/3")
T2 = [fois(rang, T) for rang in T]
ok(T2[0] == f("0.72", "0.28"), "T², ligne 1")
ok(T2[1] == f("0.56", "0.44"), "T², ligne 2")
ok(T2[1][0] == pluie[2] and T2[0][0] == sec[2], "T² : passages en deux jours")

# ── Question 2 : les opérateurs ──
parts = suite(f("0.2", "0.3", "0.5"), K, N)
a, b, c = ([d[i] for d in parts] for i in range(3))
ok(parts[1] == f("0.32", "0.33", "0.35"), "distribution après un an")
ok(all(sum(d) == 1 for d in parts), "a_n + b_n + c_n = 1")
ok(all(a[n + 1] == F("0.6") * a[n] + F("0.2") for n in range(N)), "relation de (a_n)")
ok(all(c[n + 1] == F("0.5") * c[n] + F("0.1") for n in range(N)), "relation de (c_n)")
ok(F("0.5") == F("0.6") * F("0.5") + F("0.2"), "suite constante 0.5")
ok(F("0.2") == F("0.5") * F("0.2") + F("0.1"), "suite constante 0.2")
ok(all(a[n] == F("0.5") - F("0.3") * F("0.6") ** n for n in range(N + 1)), "formule de a_n")
ok(all(c[n] == F("0.2") + F("0.3") * F("0.5") ** n for n in range(N + 1)), "formule de c_n")
ok(
    all(b[n] == F("0.3") + F("0.3") * F("0.6") ** n - F("0.3") * F("0.5") ** n for n in range(N + 1)),
    "formule de b_n",
)
LIM = f("0.5", "0.3", "0.2")
ok(all(abs(x - y) < F(1, 10**8) for x, y in zip(parts[N], LIM)), "limites 0.5, 0.3, 0.2")
ok(sum(LIM) == 1 and fois(LIM, K) == LIM, "distribution invariante de K")
ok(1 - K[0][0] == F("0.2") and LIM[0] * (1 - K[0][0]) == F("0.1"), "départs de A")
ok(LIM[1] * K[1][0] + LIM[2] * K[2][0] == F("0.1"), "arrivées chez A")

# ── Question 3 : la lampe ──
ok(fois(f("0.5", "0.5"), L) == f("0.5", "0.5"), "distribution invariante de L")
lampe = suite(f("1", "0"), L, N)
ok(lampe[1:5] == [f("0", "1"), f("1", "0")] * 2, "quatre distributions suivantes")
ok(all(lampe[n][0] == (1 if n % 2 == 0 else 0) for n in range(N + 1)), "pas de limite : 1, 0, 1, 0…")


# ── Lecture des fichiers ──
def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


MATRICE = re.compile(r"(?<!times )([MTKL])(\^2)?=\\begin\{pmatrix\}(.*?)\\end\{pmatrix\}")
ATTENDU = {"M": M, "T": T, "K": K, "L": L, "T^2": T2}
# Suite de sommes et de produits de nombres, puis « = » et un nombre (`&` d'alignement retirés)
EGALITE = re.compile(r"(?<![\w.+\-}^(])(\d[\d.]*(?:(?:\\times|[+\-])\d[\d.]*)+)=(\d+(?:\.\d+)?)(?![\w^]|\.\d|\\(?:times|dfrac))")


def valeur(calcul):
    termes = re.findall(r"([+\-]?)([^+\-]+)", calcul)
    total = F(0)
    for signe, terme in termes:
        produit = F(1)
        for facteur in terme.split("\\times"):
            produit *= F(facteur)
        total += -produit if signe == "-" else produit
    return total


for version in ("guided", "autonomous"):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        textes = [lire(f"{dossier}/P01-{version}.md") for dossier in (fr, en)]
        for dossier, texte in zip((fr, en), textes):
            matrices = MATRICE.findall(texte)
            ok(matrices, f"{dossier} {version} : matrices trouvées")
            for nom, carre, corps in matrices:
                lue = [[F(x) for x in rang.split("&")] for rang in corps.split(r"\\")]
                ok(lue == ATTENDU[nom + carre], f"{dossier} {version} : matrice {nom}{carre}")
            egalites = EGALITE.findall(re.sub(r"\s|&", "", texte.replace("\\\\ ", "\n;")))
            ok(egalites, f"{dossier} {version} : égalités trouvées")
            for calcul, resultat in egalites:
                ok(valeur(calcul) == F(resultat), f"{dossier} {version} : {calcul} = {resultat}")
        # Mêmes formules, dans le même ordre, en français et en anglais (hors mots des formules)
        formules = [
            [re.sub(r"\\text\{.*?\}", "", x) for x in re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", t, re.S)]
            for t in textes
        ]
        if fr == "sol":  # l'anglais nomme la forme u_{n+1}=au_n+b au lieu de « arithmético-géométrique »
            formules[1].remove("~u_{n+1}=au_n+b~")
        ok(formules[0] == formules[1], f"{fr}/{en} {version} : mêmes formules")
        # Mêmes questions
        numeros = [re.findall(r"^(\d\.|   [a-z]\.)", t, re.M) for t in textes]
        ok(numeros[0] == numeros[1], f"{fr}/{en} {version} : mêmes questions")
    questions = [re.findall(r"^(\d\.|   [a-z]\.)", lire(f"{d}/P01-{version}.md"), re.M) for d in ("md", "sol")]
    ok(questions[0] == questions[1], f"{version} : une réponse par question")

print(f"OK — {nb} assertions")
