"""Vérification des résultats des corrigés — « Loi binomiale · Pour aller plus loin » (Tle spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les valeurs des tableaux sont LUES dans les .md et recalculées ; aucun programme Python
n'est donné ni attendu dans ces deux exercices (vérifié aussi).
Usage : scripts/fiches/.venv/bin/python -I <ce fichier>
"""

import json
import math
import re
from fractions import Fraction as F
from itertools import combinations, permutations
from math import comb, exp, factorial, log
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VERSIONS = ("guided", "autonomous")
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


def ligne(chemin, tete, rang=0):
    """Cellules de la ligne de tableau commençant par `tete` (la rang-ième)."""
    return [l[1:] for l in lignes_tableau(chemin) if l[0] == tete][rang]


def affiche(cle, *textes):
    """Les textes sont écrits dans les corrigés français ET anglais."""
    for d in ("sol", "sol-en"):
        for t in textes:
            ok(t in lire(f"{d}/{cle}.md"), f"{d}/{cle} affiche {t}")


# ---------- Fichiers : mêmes formules, tableaux et questions en français et en anglais
CLES = [f"{p}-{v}" for p in ("P01", "P02") for v in VERSIONS]
ok([e["key"] for e in json.loads(lire("plan.json"))["exercises"]] == ["P01", "P02"], "plan")
for d in ("md", "sol", "en", "sol-en"):
    ok({f.stem for f in (ICI / d).glob("*.md")} == set(CLES), f"fichiers de {d}/")


def formules(chemin):
    texte = re.sub(r"```.*?```", "", lire(chemin), flags=re.S)
    centrees = re.findall(r"\$\$(.*?)\$\$", texte, re.S)
    reste = re.sub(r"\$\$.*?\$\$", "", texte, flags=re.S)
    return centrees, sorted(re.findall(r"\$([^$\n]+)\$", reste)), sorted(re.findall(r"~([^~\n]+)~", reste))


def questions(chemin):
    return re.findall(r"^ *(\d|[a-e])\.(?: |$)", lire(chemin), re.M)


for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = f"{fr}/{cle}.md", f"{en}/{cle}.md"
        for i, genre in enumerate(("centrées", "en ligne", "maison")):
            ok(formules(a)[i] == formules(b)[i], f"formules {genre} {a} / {b}")
        ok(questions(a) == questions(b), f"questions {a} / {b}")
        ok("```python" not in lire(a) + lire(b), f"aucun programme {a}")
        ok("```barres" not in lire(a) + lire(b) if fr == "md" else True, f"aucun diagramme à l'énoncé {a}")
    ok(questions(f"md/{cle}.md") == questions(f"sol/{cle}.md"), f"questions énoncé / corrigé {cle}")

# `~0!=1~` se lit « 0 différent de 1 » : une factorielle suivie de « = » s'écrit entre dollars
for d in ("md", "sol", "en", "sol-en"):
    for cle in CLES:
        ok(not re.search(r"~[^~\n$]*!=[^~\n$]*~", lire(f"{d}/{cle}.md")), f"{d}/{cle} : pas de != dans ~…~")

# ---------- Lois


def binomiale(n, p, k):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def poisson(lam, k):
    return exp(-lam) * lam**k / factorial(k)


def hyper(N, R, n, k):
    # comb(a, b) vaut 0 si b > a : c'est la convention de l'énoncé
    return F(comb(R, k) * comb(N - R, n - k), comb(N, n))


# ---------- P01, loi de Poisson
for chemin in ("sol/P01-guided.md", "sol-en/P01-guided.md", "md/P01-autonomous.md", "en/P01-autonomous.md"):
    for k in range(5):
        cellules = ligne(chemin, str(k))
        ok(len(cellules) == 3, f"{chemin} k={k} : trois valeurs")
        for n, t in zip((10, 100, 1000), cellules):
            arrondi(binomiale(n, F(2, n), k), t, f"P01 1b n={n} k={k}")
for chemin in ("md/P01-guided.md", "en/P01-guided.md"):
    for k in range(5):
        dix, cent, mille = ligne(chemin, str(k))
        ok(dix == mille == "", f"{chemin} colonnes à compléter")
        arrondi(binomiale(100, F(2, 100), k), cent, f"P01 énoncé n=100 k={k}")
for lam in (0.3, 1.0, 2.0, 5.5):
    for n in (6, 50, 1000):
        h = -lam / n
        ok(-1 < h < 0, "P01 2c signe de h")
        proche(n, -lam / h, 1e-9, "P01 2c n")
        proche(binomiale(n, lam / n, 0), (1 - lam / n) ** n, 1e-12, "P01 2a")
        proche(log(binomiale(n, lam / n, 0)), -lam * log(1 + h) / h, 1e-9, "P01 2c")
        for k in range(5):
            q = binomiale(n, lam / n, k + 1) / binomiale(n, lam / n, k)
            proche(q, (n - k) / (k + 1) * lam / (n - lam), 1e-9, "P01 3a quotient")
            ok(F(comb(n, k + 1), comb(n, k)) == F(n - k, k + 1), "P01 3a coefficients")
    grand = 10**7
    proche(log(1 - lam / grand) / (-lam / grand), 1, 1e-5, "P01 2b limite")
    proche((1 - lam / grand) ** grand, exp(-lam), 1e-5, "P01 2d limite")
    for k in range(7):
        proche((grand - k) / (grand - lam), 1, 1e-5, "P01 3b limite")
        proche(binomiale(grand, lam / grand, k), poisson(lam, k), 1e-5, "P01 3c limite")
        proche(poisson(lam, k) * lam / (k + 1), poisson(lam, k + 1), 1e-12, "P01 3c hérédité")
    proche(sum(poisson(lam, k) for k in range(60)), 1, 1e-12, "P01 4 somme admise")
    proche(sum(k * poisson(lam, k) for k in range(60)), lam, 1e-12, "P01 4 moyenne admise")
for d in ("sol", "sol-en"):
    for k in range(5):
        (t,) = ligne(f"{d}/P01-guided.md", str(k), 1)
        arrondi(poisson(2, k), t, f"P01 4a k={k}")
        proche(float(binomiale(1000, F(2, 1000), k)), poisson(2, k), 3e-4, "P01 4a écart")
        ok(abs(F(ligne(f"{d}/P01-guided.md", str(k))[2]) - F(t)) <= F(3, 10000), "P01 4a écart lu")

RELEVES = [109, 65, 22, 3, 1]
ok(sum(RELEVES) == 200, "P01 5 total")
ok(sum(k * c for k, c in enumerate(RELEVES)) == 122 and F(122, 200) == F(61, 100), "P01 5a moyenne")
theorie = [200 * poisson(0.61, k) for k in range(5)]
for v in VERSIONS:
    for d, observes, theoriques in (
        ("sol", "Relevés observés", "Effectifs théoriques"),
        ("sol-en", "Observed records", "Theoretical frequencies"),
    ):
        chemin = f"{d}/P01-{v}.md"
        ok(ligne(chemin, observes) == [str(c) for c in RELEVES], f"{chemin} relevé")
        for k, t in enumerate(ligne(chemin, theoriques)):
            arrondi(theorie[k], t, f"{chemin} théorie k={k}")
        # Diagramme : deux séries écrites valeur par valeur
        series = {}
        for nom, valeurs in re.findall(r"^ *données ([^:]+): (.*)$", lire(chemin), re.M):
            series.setdefault(nom, []).extend(int(x) for x in valeurs.split(";"))
        effectifs = [[s.count(k) for k in range(5)] for s in series.values()]
        ok(effectifs == [RELEVES, [round(t) for t in theorie]], f"{chemin} diagramme")
        ok(sum(effectifs[1]) == 200, f"{chemin} diagramme : total théorique")
    for d, tete in (("md", "Nombre de relevés"), ("en", "Number of records")):
        ok(ligne(f"{d}/P01-{v}.md", tete) == [str(c) for c in RELEVES], f"{d}/P01-{v} relevé de l'énoncé")
ok(all(abs(t - c) <= 2 for t, c in zip(theorie, RELEVES)), "P01 5b écart d'au plus 2")

p = F(1, 300)
exact0, exact3 = binomiale(300, p, 0), 1 - sum(binomiale(300, p, k) for k in range(3))
poisson3 = 1 - sum(poisson(1, k) for k in range(3))
ok(exact0 == F(299, 300) ** 300, "P01 6b formule exacte")
arrondi(exact0, "0.3673", "P01 6b exact")
arrondi(exp(-1), "0.3679", "P01 6b Poisson")
arrondi(exact3, "0.0800", "P01 6c exact")
proche(poisson3, 1 - 5 / (2 * math.e), 1e-12, "P01 6c formule")
arrondi(poisson3, "0.0803", "P01 6c Poisson")
ok(abs(float(exact0) - exp(-1)) < 1e-3 and abs(float(exact3) - poisson3) < 1e-3, "P01 6c écarts")
arrondi(exact0, "0.367", "P01 6d proportion")
ok(round(100 * exact0) == round(100 * exp(-1)) == 37, "P01 6d pourcentage")
ok(round(300 * 0.367) == round(300 * exact0) == round(300 * exp(-1)) == 110, "P01 6d pages")
ok(110 > 300 / 3, "P01 6d plus d'un tiers")
for v in VERSIONS:
    affiche(f"P01-{v}", "0.3673", "0.3679", "0.0800", "0.0803", r"300\times0.367\approx110", r"\dfrac{122}{200}=0.61")

# ---------- P02, loi hypergéométrique
# Dénombrement direct : boules 0 à N-1, les R premières sont rouges
for N, R, n in ((10, 4, 3), (5, 2, 4), (4, 1, 2), (6, 6, 2), (3, 1, 1), (2, 2, 2)):
    tirages = [sum(b < R for b in t) for t in combinations(range(N), n)]
    ordonnes = [sum(b < R for b in t) for t in permutations(range(N), n)]
    ok(len(tirages) == comb(N, n) and len(ordonnes) == comb(N, n) * factorial(n), "P02 n! ordres")
    for k in range(n + 1):
        ok(F(tirages.count(k), len(tirages)) == hyper(N, R, n, k), "P02 2a formule")
        ok(F(ordonnes.count(k), len(ordonnes)) == hyper(N, R, n, k), "P02 une à une = d'un coup")
arbre = list(permutations(range(10), 2))
ok(F(sum(a < 4 and b < 4 for a, b in arbre), sum(a < 4 for a, _ in arbre)) == F(3, 9) == F(1, 3), "P02 1a rouge")
ok(F(sum(a >= 4 and b < 4 for a, b in arbre), sum(a >= 4 for a, _ in arbre)) == F(4, 9), "P02 1a non rouge")
ok(comb(10, 3) == 120 and comb(4, 2) * comb(6, 1) == 6 * 6 == 36, "P02 1b")
ok([comb(4, k) * comb(6, 3 - k) for k in range(4)] == [20, 60, 36, 4] and 20 + 60 + 36 + 4 == 120, "P02 1c effectifs")
petite = [hyper(10, 4, 3, k) for k in range(4)]
ok(petite == [F(1, 6), F(1, 2), F(3, 10), F(1, 30)], "P02 1c loi")
avec = [binomiale(3, F(2, 5), k) for k in range(4)]
grande = [hyper(1000, 400, 3, k) for k in range(4)]
FRACTIONS = [r"\dfrac{1}{6}", r"\dfrac{1}{2}", r"\dfrac{3}{10}", r"\dfrac{1}{30}"]
for v in VERSIONS:
    for d in ("sol", "sol-en"):
        chemin = f"{d}/P02-{v}.md"
        ok(ligne(chemin, "P(X=k)") == FRACTIONS, f"{chemin} loi de X")
        ok([F(t) for t in ligne(chemin, "P(Y=k)")] == avec, f"{chemin} loi de Y")
        for k, t in enumerate(ligne(chemin, "P(X=k)", 2 if v == "guided" else 1)):
            arrondi(grande[k], t, f"{chemin} grande urne k={k}")
            proche(float(grande[k]), float(avec[k]), 7e-4, "P02 2c presque la loi de Y")
        if v == "guided":
            for k, t in enumerate(ligne(chemin, "P(X=k)", 1)):
                ok(round(float(petite[k]), 3) == float(t), f"{chemin} 2b arrondi k={k}")
ok(petite[0] < avec[0] and petite[3] < avec[3], "P02 2b extrêmes plus rares")
arrondi(F(399, 999), "0.3994", "P02 2c proportion")
arrondi((1 / 30) ** (1 / 3), "0.32", "P02 1 autonome p")
arrondi(1 - (1 / 6) ** (1 / 3), "0.45", "P02 1 autonome p")
ok(comb(49, 5) == 1906884 and hyper(49, 5, 5, 5) == F(1, 1906884), "P02 3b")
proche(1 / 1906884, 5.2e-7, 5e-9, "P02 3b approché")
ok(comb(5, 3) == 10 and comb(44, 2) == 946 and hyper(49, 5, 5, 3) == F(9460, 1906884), "P02 3c trois")
arrondi(hyper(49, 5, 5, 3), "0.0050", "P02 3c trois")
ok(comb(44, 5) == 1086008 and hyper(49, 5, 5, 0) == F(1086008, 1906884), "P02 3c aucun")
arrondi(hyper(49, 5, 5, 0), "0.5695", "P02 3c aucun")
for a in range(1, 13):
    for b in range(1, 16):
        ok(b * comb(a, b) == a * comb(a - 1, b - 1), "P02 4a égalité")
        if b <= a - 1:
            ok(F(comb(a, b), comb(a - 1, b)) == F(a, a - b), "P02 5b lemme")
    ok(F(comb(a, 0), comb(a - 1, 0)) == 1, "P02 5b lemme b=0")
for N in range(2, 10):
    for R in range(1, N + 1):
        for n in range(1, N + 1):
            for k in range(1, n + 1):
                ok(k * hyper(N, R, n, k) == F(n * R, N) * hyper(N - 1, R - 1, n - 1, k - 1), "P02 4b, 4c")
            ok(sum(hyper(N - 1, R - 1, n - 1, j) for j in range(n)) == 1, "P02 4d somme")
            ok(sum(k * hyper(N, R, n, k) for k in range(n + 1)) == F(n * R, N), "P02 4d espérance")
ok([k * q for k, q in enumerate(petite)][1:] == [F(1, 2), F(3, 5), F(1, 10)], "P02 4e termes X")
ok([k * q for k, q in enumerate(avec)][1:] == [F("0.432"), F("0.576"), F("0.192")], "P02 4e termes Y")
ok(sum(k * q for k, q in enumerate(petite)) == sum(k * q for k, q in enumerate(avec)) == F(12, 10), "P02 4e 1.2")


def L(N):
    return hyper(N, 50, 40, 7)


ok(40 - 7 == 33 and 50 + 33 == 83 and L(82) == 0 and L(83) > 0, "P02 5a")
for N in range(84, 1500):
    q = L(N) / L(N - 1)
    ok(q == F((N - 50) * (N - 40), N * (N - 83)), "P02 5b quotient")
    ok((q > 1) == (N <= 285) == (2000 > 7 * N) and q != 1, "P02 5c comparaison")
    ok((N - 50) * (N - 40) == N * N - 90 * N + 2000 and N * (N - 83) == N * N - 83 * N, "P02 5c développements")
ok(2000 % 7 != 0, "P02 5c pas d'égalité")
arrondi(F(2000, 7), "285.7", "P02 5c")
ok([N for N in range(83, 1500) if L(N) == max(map(L, range(280, 291)))] == [285], "P02 5c maximum unique")
arrondi(F(40 * 50, 7), "286", "P02 5d")
for v in VERSIONS:
    for d in ("sol", "sol-en"):
        ok(ligne(f"{d}/P02-{v}.md", "N") == ["200", "285", "400"], "P02 5e colonnes")
        for N, t in zip((200, 285, 400), ligne(f"{d}/P02-{v}.md", "L(N)")):
            arrondi(L(N), t, f"P02 5e L({N})")
affiche("P02-guided", "1906884", "9460", "1086008", "0.0050", "0.5695", "285.7", "0.3994")
affiche("P02-autonomous", "285.7", "0.3994", r"p\approx0.32", r"p\approx0.45")

print(f"✅ {nb} assertions vérifiées")
