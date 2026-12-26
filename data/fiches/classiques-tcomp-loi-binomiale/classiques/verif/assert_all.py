"""Vérification des résultats des corrigés — « Loi binomiale · Grands classiques » (Terminale complémentaires).

Chaque résultat est recalculé, puis le texte est LU dans les .md (français et anglais) : nombres annoncés, tableaux de
P(X <= k), diagrammes, programmes extraits et exécutés. Grands n : logarithmes de factorielles (lgamma), pas de fractions.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tcomp-loi-binomiale/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import re
import textwrap
from decimal import Decimal, getcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import accumulate, product
from math import comb, exp, lgamma, log, sqrt
from pathlib import Path

getcontext().prec = 50
DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
VERSIONS = ("guided", "autonomous")
G, A = VERSIONS
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def dit(nom, *extraits, dossiers=("sol", "sol-en")):
    for d, e in product(dossiers, extraits):
        ok(e in lire(d, nom), f"{d}/{nom} ne contient pas « {e} »")


def deux(num, *extraits, dossiers=("sol", "sol-en")):
    for v in VERSIONS:
        dit(f"{num}-{v}", *extraits, dossiers=dossiers)


def arrondi(x, attendu, label):
    """`attendu` est bien l'arrondi de x (erreur d'au plus une demi-unité du dernier chiffre écrit)."""
    x = Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, F) else Decimal(x)
    a = Decimal(attendu)
    ok(abs(x - a) <= Decimal(5).scaleb(a.as_tuple().exponent - 1), f"{label} : {x} / {attendu}")


@lru_cache(maxsize=None)
def cumul(n, p):
    """Liste des P(X <= k), pour k de 0 à n."""
    p = float(p)
    terme = lambda k: exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(p) + (n - k) * log(1 - p))
    return list(accumulate(terme(k) for k in range(n + 1)))


def intervalle(n, p, bas=0.025, haut=0.975):
    c = cumul(n, p)
    return next(k for k in range(n + 1) if c[k] > bas), next(k for k in range(n + 1) if c[k] >= haut)


def sigma(n, p):
    return sqrt(n * p * (1 - p))


def tableaux(dossier, nom, var):
    """Lignes « | k | P(var <= k) | » d'un corrigé, groupées par tableau."""
    blocs = re.split(r"\| \$k\$ \| \$P\(" + var + r"\\leqslant k\)\$ \|", lire(dossier, nom))[1:]
    return [
        [(int(k.replace("\\,", "")), v) for k, v in re.findall(r"^ *\| \$([\d\\,]+)\$ \| \$([\d.]+)\$ \|$", b.split("\n\n")[0], re.M)]
        for b in blocs
    ]


def tableau_juste(nom, var, rang, n, p, bas=0.025, haut=0.975):
    """Le tableau donne les quatre valeurs qui justifient a et b, et elles suffisent à trancher une fois arrondies."""
    a, b = intervalle(n, p, bas, haut)
    for d in ("sol", "sol-en"):
        t = tableaux(d, nom, var)[rang]
        ok([k for k, _ in t] == [a - 1, a, b - 1, b], f"{d}/{nom} {var} : lignes {t}")
        for k, v in t:
            arrondi(cumul(n, p)[k], v, f"{d}/{nom} P({var} <= {k})")
        v = [float(x) for _, x in t]
        ok(v[0] <= bas < v[1] and v[2] < haut <= v[3], f"{d}/{nom} {var} : arrondis concluants")


def comparaison_juste(nom, n):
    """Tableau à plusieurs probabilités : a, b et les quatre valeurs, colonne par colonne."""
    for d in ("sol", "sol-en"):
        t = lire(d, nom)
        lignes = t[t.index("| | $") :].split("\n\n")[0].splitlines()
        nb = [[x.replace("\\,", "") for x in re.findall(r"\$(?:p=)?([\d.\\,]+)\$", l)] for l in lignes if "---" not in l]
        ok(len(nb) == 7 and len({len(x) for x in nb}) == 1, f"{d}/{nom} : forme du tableau")
        for p, a, b, *v in zip(*nb):
            c = cumul(n, float(p))
            ok((int(a), int(b)) == intervalle(n, float(p)), f"{d}/{nom} : intervalle pour {p}")
            for k, x in zip((int(a) - 1, int(a), int(b) - 1, int(b)), v):
                arrondi(c[k], x, f"{d}/{nom} p={p} k={k}")
            ok(float(v[0]) <= 0.025 < float(v[1]) and float(v[2]) < 0.975 <= float(v[3]), f"{d}/{nom} p={p} concluant")


def barres(nom, n, p, valeurs):
    for d in ("sol", "sol-en"):
        bloc = re.search(r"```barres\n(.*?)```", lire(d, nom), re.S).group(1)
        lus = re.findall(r"^ *(\d+) = ([\d.]+) %$", bloc, re.M)
        ok([int(k) for k, _ in lus] == list(valeurs), f"{d}/{nom} : barres")
        for k, v in lus:
            arrondi(100 * comb(n, int(k)) * p ** int(k) * (1 - p) ** (n - int(k)), v, f"{d}/{nom} barre {k}")


def programmes(dossier, nom):
    return [textwrap.dedent(p) for p in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)]


def executer(source):
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(compile(source, "programme", "exec"), espace)
    return espace, sortie.getvalue().split()


# ── Fichiers : FR et EN au complet, même numérotation, mêmes formules, mots interdits ──
cles = [e["key"] for e in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(cles == ["C01", "C02", "C03"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in VERSIONS}
QUESTION = re.compile(r"^(\d\.|   [a-e]\.)", re.M)
INTERDIT = (
    r"\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\[lr]floor|factorielle|factorial|asymptoti|statisti\w+ signi"
    r"|loi normale|normal distribution|Tchebychev|Chebyshev|khi|chi-squared|fluctuation|variance|loi des grands nombres"
)


def formules(t):
    t = re.sub(r"```python.*?```", "", t, flags=re.S)
    t = re.sub(r"^ *(description|axes|titre):.*", "", t, flags=re.M)
    return re.findall(r"```.*?```|\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", t, re.S)


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    nums = [QUESTION.findall(lire(d, nom)) for d in DOSSIERS]
    ok(nums[0] == nums[2] and nums[1] == nums[3], f"{nom} : numérotation FR / EN")
    ok(nums[0] == nums[1], f"{nom} : numérotation énoncé / corrigé")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = formules(lire(fr, nom)), formules(lire(en, nom))
        ok(sorted(a) == sorted(b), f"{fr}/{nom} : formules {[x for x in set(a) | set(b) if a.count(x) != b.count(x)]}")
    for d in DOSSIERS:
        t = lire(d, nom)
        ok(not re.search(INTERDIT, t, re.I), f"{d}/{nom} : interdit {re.search(INTERDIT, t, re.I)}")
        ok(not re.search(r"\d,\d", t), f"{d}/{nom} : décimaux avec un point")
        texte = re.sub(r"```.*?```|\$\$.*?\$\$|\$[^$]+\$|`[^`]+`", "", t, flags=re.S)
        ok("[" not in texte and "]" not in texte, f"{d}/{nom} : crochet dans le texte")
        ok(d.startswith("sol") or not re.search("```(barres|probtree)", t), f"{d}/{nom} : figure dans l'énoncé")
        existants, courant = set(), ""
        for x in QUESTION.findall(t):
            courant = x[0] if x[0] != " " else courant
            existants.add((courant, "" if x[0] != " " else x.strip()[0]))
        for q, s in re.findall(r"question (\d)\)(?: ([a-e])\))?", t):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")

# La règle : P(a <= X <= b) >= 0.95 dans tous les cas étudiés
CAS = [(82, 0.5), (9901, 0.5), (870, 0.791), (12, 0.791), (870, 0.5), (870, 0.42), (870, 0.43)]
CAS += [(7324, p) for p in (0.24, 0.25, 0.26, 0.27)] + [(8023, 0.25), (600, 0.3709)]
for n, p in CAS:
    a, b = intervalle(n, p)
    ok(abs(cumul(n, p)[n] - 1) < 1e-9, f"somme des probabilités n={n}")
    ok(cumul(n, p)[b] - cumul(n, p)[a - 1] >= 0.95, f"probabilité de l'intervalle n={n} p={p}")
for n in (82, 870):  # le calcul par lgamma redonne le calcul exact
    exact = F(sum(comb(n, k) for k in range(n // 2)), 2**n)
    ok(abs(float(exact) - cumul(n, 0.5)[n // 2 - 1]) < 1e-10, f"lgamma n={n}")

# ── C01 : pile ou face ──────────────────────────────────────────────────────
ok(1710 - 1629 + 1 == 82, "C01 82 années")
for n in (3, 8, 21):  # symétrie : r <= 1/2
    plus = sum(comb(n, k) for k in range(n + 1) if 2 * k > n)
    ok(plus == sum(comb(n, k) for k in range(n + 1) if 2 * k < n) and F(plus, 2**n) <= F(1, 2), "C01 r <= 1/2")
arrondi(F(10**25, 2**82), "2.07", "C01 (1/2)^82")
arrondi(F(10**18 * 10**7, 2**82), "2.07", "C01 nombre moyen de réussites")
ok(F(1, 2**82) < F(1, 10**24) and 10**18 > 4 * 10**17, "C01 comparaisons")
deux("C01", r"2.07\times10^{-25}")
dit("C01-guided", r"2.07\times10^{-7}", "~0.0000002~")
arrondi(sigma(82, 0.5), "4.53", "C01 sigma(S)")
arrondi(41 / sigma(82, 0.5), "9.1", "C01 écarts types")
ok(intervalle(82, 0.5) == (32, 50), "C01 intervalle de S")
arrondi(cumul(82, 0.5)[50] - cumul(82, 0.5)[31], "0.965", "C01 P(32 <= S <= 50)")
dit("C01-guided", "~0.965~")
deux("C01", "4.53", "~9.1~", "~a=32~", "~b=50~", r"[4\,853\,;5\,048]", "~5.4~", "0.99963", r"\approx0.97$")
ok(5218 + 4683 == 9901 and 9901 / 2 == 4950.5 and 5218 - 4950.5 == 267.5, "C01 1629")
arrondi(sigma(9901, 0.5), "49.75", "C01 sigma(G)")
arrondi(267.5 / sigma(9901, 0.5), "5.4", "C01 écarts types 1629")
ok(intervalle(9901, 0.5) == (4853, 5048), "C01 intervalle de G")
for v in VERSIONS:
    tableau_juste(f"C01-{v}", "S", 0, 82, 0.5)
    tableau_juste(f"C01-{v}", "G", 0, 9901, 0.5)
barres("C01-guided", 82, 0.5, range(29, 54))
ok(cumul(82, 0.5)[28] < 0.003, "C01 barres non dessinées")

# ── C01 : le dé à 35 faces, la maternité ────────────────────────────────────
p = F(18, 35)
ok(18 + 17 == 35 and 14000 * p == 7200 and 14000 - 7200 == 6800, "C01 E(X)")
arrondi(p, "0.514", "C01 18/35")
arrondi(sigma(14000, float(p)), "59.14", "C01 sigma(X)")
dit("C01-guided", "59.14", r"6\,800")
q = cumul(14000, float(p))[7000]
arrondi(q, "0.00037", "C01 P(X <= 7000)")
arrondi(1 - q, "0.99963", "C01 r")
arrondi((1 - q) ** 82, "0.97", "C01 r^82")
arrondi(0.99963**82, "0.97", "C01 r^82, valeur arrondie")
P = F(512, 1000)
b20 = [comb(20, k) * P**k * (1 - P) ** (20 - k) for k in range(21)]
for x, t in ((sum(b20[11:]), "0.455"), (b20[10], "0.175"), (sum(b20[:10]), "0.370")):
    arrondi(x, t, "C01 maternité")
    deux("C01", t)
for n, t in ((20, "0.455"), (200, "0.606"), (2000, "0.853"), (14000, "0.998")):
    arrondi(1 - cumul(n, 0.512)[n // 2], t, f"C01 majorité n={n}")
    deux("C01", f"| ${n if n < 1000 else f'{n // 1000}' + chr(92) + ',000'}$ | ${t}$ |")
for d, trou, nom in (("sol", "md", "majorite"), ("sol-en", "en", "majority")):
    complet, vide = programmes(d, "C01-guided")[0], programmes(trou, "C01-guided")[0]
    espace, sortie = executer(complet)
    arrondi(float(sortie[0]), "0.455", "C01 programme 20")
    arrondi(float(sortie[1]), "0.606", "C01 programme 200")
    for u, v in zip(vide.splitlines(), complet.splitlines()):
        ok(re.fullmatch(".+".join(re.escape(m) for m in u.split(".........")), v), f"C01 programme à trous : {u}")
    for n in (2000, 14000):  # ce que dit l'énoncé : le programme ne marche plus
        try:
            espace[nom](n, 0.512)
            ok(False, f"C01 {nom}({n}) aurait dû échouer")
        except OverflowError:
            ok(True, "")
arrondi(F(512, 488), "1.049", "C01 garçons par fille")
arrondi(F(51200, 488), "105", "C01 pour 100 filles")
arrondi(F(484382, 453841), "1.067", "C01 Londres")
arrondi(F(48438200, 453841), "107", "C01 Londres pour 100 filles")
dit("C01-guided", "1.049", "1.067", "~105~", "~107~")

# ── C02 : le modèle, la décision ────────────────────────────────────────────
E = F(870 * 791, 1000)
ok(E == F("688.17") and E - 339 == F("349.17"), "C02 E(X)")
arrondi(sigma(870, 0.791), "11.99", "C02 sigma(X)")
arrondi(349.17 / sigma(870, 0.791), "29.1", "C02 écarts types")
arrondi(F(339, 870), "0.390", "C02 fréquence")
deux("C02", "688.17", "11.99", "29.1", "349.17", "$664$", "$711$", r"[7\,;12]", "~p=0.42~")
ok(intervalle(870, 0.791) == (664, 711), "C02 intervalle à 5 %")
arrondi(cumul(870, 0.791)[711] - cumul(870, 0.791)[663], "0.955", "C02 P(664 <= X <= 711)")
dit("C02-guided", "~0.955~", r"[648\,;727]", "0.390")
ok(intervalle(870, 0.791, 0.0005, 0.9995) == (648, 727), "C02 intervalle à 0.1 %")
for v in VERSIONS:
    tableau_juste(f"C02-{v}", "X", 0, 870, 0.791)
    tableau_juste(f"C02-{v}", "Y", 0, 12, 0.791)
    comparaison_juste(f"C02-{v}", 870)
tableau_juste("C02-guided", "X", 1, 870, 0.791, 0.0005, 0.9995)
tableau_juste("C02-guided", "X", 2, 870, 0.5)

# ── C02 : la probabilité affichée 0 ─────────────────────────────────────────
N = sum(comb(870, k) * 791**k * 209 ** (870 - k) for k in range(340))
ok(F(N, 1000**870) == sum(comb(870, k) * F(791, 1000) ** k * F(209, 1000) ** (870 - k) for k in range(340)), "C02 N/1000^870")
ok(N * 10**144 <= 1000**870 < N * 10**145 and F(N, 1000**870) < F(1, 10**140), "C02 m = 144")
ok(209**870 > 0 and 0.209**870 == 0.0, "C02 P(X = 0) affichée 0")
for d in ("md", "en"):
    espace, sortie = executer(programmes(d, "C02-guided")[0])
    ok(sortie == ["144"] and espace["N"] == N, f"C02 programme {d}")
    dit("C02-guided", "`144`", dossiers=(d,))
dit("C02-guided", "~m=144~", r"10^{-144}<10^{-140}")

# ── C02 : la taille, l'autre proportion ─────────────────────────────────────
ok(12 * F("0.791") == F("9.492") and intervalle(12, 0.791) == (7, 12), "C02 jury de 12")
arrondi(cumul(12, 0.791)[5], "0.0051", "C02 P(Y <= 5)")
ok(190 < 1 / cumul(12, 0.791)[5] < 210, "C02 une fois sur 200")
for n, k, t in ((5, 2, "0.065"), (10, 4, "0.0080"), (20, 8, "0.00016")):
    arrondi(cumul(n, 0.791)[k], t, f"C02 au plus {k} sur {n}")
    ok(F(k, n) == F(2, 5), "C02 40 %")
    dit("C02-guided", t)
dit("C02-guided", "0.0051", "9.492")
barres("C02-guided", 12, 0.791, range(4, 13))
arrondi(100 * cumul(12, 0.791)[6], "2.4", "C02 description")
arrondi(F(700, 12), "58", "C02 7 sur 12")
arrondi(870 * 0.58, "505", "C02 58 % de 870")
dit("C02-autonomous", "~505~")
ok(870 * F("0.65") == F("565.5") and F("565.5") - 339 == F("226.5") and 870 / 2 == 435, "C02 E pour 0.65 et 0.5")
arrondi(sigma(870, 0.65), "14.07", "C02 sigma 0.65")
arrondi(226.5 / sigma(870, 0.65), "16.1", "C02 écarts types 0.65")
arrondi(sigma(870, 0.5), "14.75", "C02 sigma 0.5")
dit("C02-guided", "565.5", "14.07", "~16.1~", "14.75")
dedans = [i for i in range(1, 100) if intervalle(870, i / 100)[0] <= 339 <= intervalle(870, i / 100)[1]]
ok(max(dedans) == 42, "C02 plus grande proportion")

# ── C03 : le modèle, la récolte ─────────────────────────────────────────────
issues = list(product("Rr", repeat=2))
rondes = [i for i in issues if "R" in i]
ok(F(len(issues) - len(rondes), 4) == F(1, 4) and F(rondes.count(("R", "R")), len(rondes)) == F(1, 3), "C03 1/4 et 1/3")
ok(F(1, 4) / F(3, 4) == F(1, 3), "C03 pure sachant ronde")
ok(5474 + 1850 == 7324 and F(7324, 4) == 1831 and 1850 - 1831 == 19, "C03 récolte")
arrondi(sigma(7324, 0.25), "37.06", "C03 sigma(X)")
ok(0.45 < 19 / sigma(7324, 0.25) < 0.55, "C03 un demi-écart type")
arrondi(cumul(7324, 0.25)[1904] - cumul(7324, 0.25)[1758], "0.951", "C03 P(1759 <= X <= 1904)")
dit("C03-guided", "37.06", "~0.951~", r"[1\,686\,;1\,830]", r"[1\,903\,;2\,052]", r"[1\,930\,;2\,082]", "38.79", r"2\,005.75")
deux("C03", r"[1\,759\,;1\,904]", r"[1\,831\,;1\,978]")
for p, i, d in ((0.24, (1686, 1830), False), (0.25, (1759, 1904), True), (0.26, (1831, 1978), True), (0.27, (1903, 2052), False)):
    ok(intervalle(7324, p) == i and (i[0] <= 1850 <= i[1]) == d, f"C03 intervalle p={p}")
tableau_juste("C03-guided", "X", 0, 7324, 0.25)
tableau_juste("C03-guided", "Z", 0, 8023, 0.25)
for v in VERSIONS:
    comparaison_juste(f"C03-{v}", 7324)
ok(6022 + 2001 == 8023 and F(8023, 4) == F("2005.75") and intervalle(8023, 0.25) == (1930, 2082), "C03 graines vertes")
arrondi(sigma(8023, 0.25), "38.79", "C03 sigma(Z)")

# ── C03 : pure ou hybride, Fisher ───────────────────────────────────────────
arrondi(F(3, 4) ** 10, "0.0563", "C03 erreur")
arrondi(F(3, 4) ** 10, "0.056", "C03 erreur")
ok(F(3, 4) ** 10 > F(1, 20), "C03 plus d'une fois sur 20")
arrondi(log(0.01) / log(0.75), "16.008", "C03 seuil")
arrondi(F(3, 4) ** 16, "0.01002", "C03 16 graines")
ok(F(3, 4) ** 17 < F(1, 100) < F(3, 4) ** 16, "C03 17 graines")
dit("C03-guided", "~0.01002~")
pure = F(1, 3) + F(2, 3) * F(3, 4) ** 10
arrondi(pure, "0.3709", "C03 classée pure")
deux("C03", "0.0563", "~0.056~", "16.008", "~17~", "~0.3709~", "222.54", "~223~", r"[199\,;246]", "0.0165", "~0.103~")
ok(600 * F("0.3709") == F("222.54") and 1 - F("0.3709") == F("0.6291"), "C03 E(Y)")
arrondi(sigma(600, 0.3709), "11.83", "C03 sigma(Y)")
dit("C03-guided", "11.83", "0.037$")
for v in VERSIONS:
    tableau_juste(f"C03-{v}", "Y", 0, 600, 0.3709)
c = cumul(600, 0.3709)
for x, t in ((c[201], "0.0370"), (c[198], "0.0205"), (c[201] - c[198], "0.0165"), (c[201], "0.037")):
    arrondi(x, t, "C03 Fisher")
# avec la valeur non arrondie : même intervalle, mêmes conclusions, 0.0166 au lieu de 0.0165
e = cumul(600, float(pure))
ok(intervalle(600, float(pure)) == intervalle(600, 0.3709) == (199, 246), "C03 valeur non arrondie")
arrondi(e[201], "0.037", "C03 non arrondie")
arrondi(e[201] - e[198], "0.0166", "C03 non arrondie")
t = cumul(600, 1 / 3)
arrondi(t[201] - t[198], "0.103", "C03 un tiers")
ok(5.5 < (t[201] - t[198]) / (c[201] - c[198]) < 6.5, "C03 six fois plus")

print(f"{n_ok} vérifications, tout est juste.")
