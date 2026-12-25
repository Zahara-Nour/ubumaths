"""Vérification des résultats des corrigés — « Sommes et concentration · Grands classiques » (Tle spé).

Chaque résultat des corrigés est recalculé (Fraction, dénombrement complet), puis le texte est LU
dans les .md : programmes extraits et exécutés, nombres annoncés cherchés en français et en anglais.
Usage : <python> -I data/fiches/classiques-tspe-grands-nombres/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import random
import re
import textwrap
from decimal import Decimal, getcontext
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import ceil, comb, exp, factorial, lgamma, log
from pathlib import Path

getcontext().prec = 50
DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
NUMEROS = [f"C0{i}" for i in range(1, 6)]
CLES = [f"{c}-{v}" for c in NUMEROS for v in ("guided", "autonomous")]
GRAINE = 2026  # rend les simulations reproductibles
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def lire(dossier, cle):
    return (DIR / dossier / f"{cle}.md").read_text()


def dit(cle, *extraits, dossiers=("sol", "sol-en")):
    """Le corrigé, FR et EN, contient chaque résultat vérifié."""
    for d in dossiers:
        for e in extraits:
            ok(e in lire(d, cle), f"{d}/{cle} ne contient pas « {e} »")


def deux(num, *extraits):
    dit(f"{num}-guided", *extraits)
    dit(f"{num}-autonomous", *extraits)


def dec(x):
    return Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, F) else Decimal(x)


def arrondi(x, attendu, label):
    """`attendu` est bien l'arrondi de x (erreur d'au plus une demi-unité du dernier chiffre)."""
    x, a = dec(x), Decimal(attendu)
    ok(abs(x - a) <= Decimal(5).scaleb(a.as_tuple().exponent - 1), f"{label} : {x} / {attendu}")


def programmes(dossier, cle):
    motif = r"^[ ]*```python\n(.*?)^[ ]*```"
    return [textwrap.dedent(p) for p in re.findall(motif, lire(dossier, cle), re.S | re.M)]


def executer(dossier, cle, lesquels=slice(None)):
    """Exécute à la suite des programmes du corrigé, graine fixée : (variables, texte affiché)."""
    espace, sortie = {}, io.StringIO()
    random.seed(GRAINE)
    code = "\n".join(programmes(dossier, cle)[lesquels])
    with contextlib.redirect_stdout(sortie):
        exec(compile(code, f"{dossier}/{cle}", "exec"), espace)
    return espace, sortie.getvalue()


def meme_squelette(trous, complet):
    """Le programme complété est celui de l'énoncé (le corrigé peut ajouter l'appel à la fin)."""
    u, v = trous.splitlines(), complet.splitlines()
    return len(u) <= len(v) and all(
        re.fullmatch(".+".join(re.escape(m) for m in p.split(".........")), q) for p, q in zip(u, v)
    )


def esperance(loi):
    return sum(x * w for x, w in loi.items())


def variance(loi):
    return sum(x * x * w for x, w in loi.items()) - esperance(loi) ** 2


# ── Fichiers : complets, mêmes formules, mêmes questions et mêmes programmes en FR et en EN ──
EN_NOM = {
    "bien_placees": "well_placed", "lettres": "letters", "moyenne": "mean", "essais": "trials",
    "choix": "pick", "des": "dice", "liste": "result", "sommes": "sums", "ordinaire": "ordinary", "cible": "target",
    "risque": "risk", "serie": "run", "rouges": "reds", "ecarts": "gaps",
}
plan = json.loads((DIR / "plan.json").read_text())
ok([e["key"] for e in plan["exercises"]] == NUMEROS, "plan.json")
for d in DOSSIERS:
    ok(sorted(p.stem for p in (DIR / d).glob("*.md")) == sorted(CLES), f"fichiers de {d}")


def formules(texte):
    texte = re.sub(r"^[ ]*```.*?^[ ]*```", "", texte, flags=re.S | re.M)
    return re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", texte, re.S)


def puces(texte):
    return re.findall(r"^\s*(\d+\.|[a-z]\.|-)(?=\s)", texte, re.M)


def nombres_code(texte):
    """Nombres écrits entre backticks (affichages annoncés)."""
    texte = re.sub(r"^[ ]*```.*?^[ ]*```", "", texte, flags=re.S | re.M)
    return [m for m in re.findall(r"`([^`]+)`", texte) if not re.search(r"[A-Za-z]", m)]


INTERDITS = (r"\quad", r"\boxed", r"\phantom", r"\varphi", r"\varepsilon", r"\lfloor", r"\rfloor", "{,}")
for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        u, v = lire(fr, cle), lire(en, cle)
        ok(sorted(formules(u)) == sorted(formules(v)), f"{cle} {fr}/{en} : formules différentes {set(formules(u)) ^ set(formules(v))}")
        ok(puces(u) == puces(v), f"{cle} {fr}/{en} : questions différentes")
        ok(nombres_code(u) == nombres_code(v), f"{cle} {fr}/{en} : affichages différents")
        pu = [re.sub(r"\w+", lambda m: EN_NOM.get(m[0], m[0]), p) for p in programmes(fr, cle)]
        ok(pu == programmes(en, cle), f"{cle} {fr}/{en} : programmes différents")
    ok(puces(lire("md", cle)) == puces(lire("sol", cle)), f"{cle} : énoncé et corrigé, questions différentes")
    ok(len(re.findall(r"^\d+\.", lire("md", cle), re.M)) <= 6, f"{cle} : plus de 6 questions")
    for d in DOSSIERS:
        t = lire(d, cle)
        ok(not any(m in t for m in INTERDITS), f"{d}/{cle} : commande interdite")
        ok(not re.search(r"\d,\d", re.sub(r"```.*?```", "", t, flags=re.S)), f"{d}/{cle} : virgule décimale")
        ok(not re.search(r"![ ]?=", re.sub(r"```.*?```", "", t, flags=re.S)), f"{d}/{cle} : factorielle suivie de =")
        for ligne in "\n".join(programmes(d, cle)).splitlines():
            ok(len(ligne) <= 44, f"{d}/{cle} : ligne Python trop longue")
    for avec, sans in (("md", "sol"), ("en", "sol-en")):
        for trous, complet in zip(programmes(avec, cle), programmes(sans, cle)):
            ok("........." in trous and meme_squelette(trous, complet), f"{cle} {avec} : programme à trous")
    for d in DOSSIERS:
        ok(("```courbe" in lire(d, cle)) == (d.startswith("sol") and cle.startswith("C03")), f"{d}/{cle} : courbe")

DEMI = F(1, 2)


def binomiale(n, k, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


# ── C01 Lettres mal adressées ───────────────────────────────────────────────
for n in range(2, 8):
    rangements = list(permutations(range(n)))
    ok(len(rangements) == factorial(n), "C01 n!")
    fixes = [[s[i] == i for i in range(n)] for s in rangements]
    N = len(rangements)
    loi = {}
    for f in fixes:
        loi[sum(f)] = loi.get(sum(f), 0) + F(1, N)
    ok(n - 1 not in loi, "C01 jamais n-1")
    ok(esperance(loi) == 1 and variance(loi) == 1, "C01 E = V = 1")
    ok(sum(x * x * w for x, w in loi.items()) == 2, "C01 E(X²) = 2")
    ok(F(sum(f[0] for f in fixes), N) == F(factorial(n - 1), N) == F(1, n), "C01 P(X_i=1)")
    ok(F(sum(f[0] and f[1] for f in fixes), N) == F(factorial(n - 2), N) == F(1, n * (n - 1)), "C01 E(XiXj)")
    ok(n * (F(1, n) - F(1, n * n)) == 1 - F(1, n) != 1, "C01 somme des variances")
    ok(sum(w for x, w in loi.items() if x >= 5) == sum(w for x, w in loi.items() if abs(x - 1) >= 4) <= F(1, 16), "C01 X≥5")
    if n == 3:
        ok(loi == {0: F(1, 3), 1: DEMI, 3: F(1, 6)} and F(1, 3) - F(1, 9) == F(2, 9), "C01 n=3")
lignes = re.findall(r"^\s*\| \$(\d)\$ \| \$(\d)\$ \| \$(\d)\$ \| \$(\d)\$ \|$", lire("sol", "C01-guided"), re.M)
ok(sorted(l[:3] for l in lignes) == sorted(permutations("123")), "C01 les six rangements")
ok(all(sum(l[i] == str(i + 1) for i in range(3)) == int(l[3]) for l in lignes), "C01 X de chaque rangement")
sous_factorielle = [1, 0]
for i in range(2, 31):
    sous_factorielle.append((i - 1) * (sous_factorielle[-1] + sous_factorielle[-2]))
exact = 1 - sum(F(comb(30, k) * sous_factorielle[30 - k], factorial(30)) for k in range(5))
arrondi(exact, "0.0037", "C01 n=30")
arrondi(F(1, 16) / exact, "17", "C01 17 fois")
ok(F(1, 16) == F("0.0625"), "C01 1/16")
dit("C01-guided", "0.0037", dossiers=DOSSIERS)
dit("C01-guided", "~17~")
deux("C01", r"\dfrac{1}{16}=0.0625", r"| $P(X=k)$ | $\dfrac{1}{3}$ | $\dfrac{1}{2}$ | $\dfrac{1}{6}$ |")
for d in ("sol", "sol-en"):
    aff = executer(d, "C01-guided")[1].split()
    ok(aff == ["0.994", "1.0037"] and all(abs(float(x) - 1) < 0.05 for x in aff), f"C01 {d} simulation {aff}")
dit("C01-guided", "`0.994`", "`1.0037`")

# ── C02 Dés de Sicherman ────────────────────────────────────────────────────
ROUGE, BLEU, ORD = (1, 2, 2, 3, 3, 4), (1, 3, 4, 5, 6, 8), (1, 2, 3, 4, 5, 6)


def comptes(u, v):
    r = {}
    for a, b in product(u, v):
        r[a + b] = r.get(a + b, 0) + 1
    return r


attendus = dict(zip(range(2, 13), (1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1)))
ok(comptes(ROUGE, BLEU) == comptes(ORD, ORD) == attendus, "C02 loi")
for v in ("guided", "autonomous"):
    t = lire("sol", f"C02-{v}")
    for b in BLEU:
        ok(f"| ${b}$ | " + " | ".join(f"${a + b}$" for a in ROUGE) + " |" in t, "C02 tableau")
    cases = [int(x) for l in re.findall(r"\| cases \|(.*)", t) for x in re.findall(r"\d+", l)]
    ok(cases == list(attendus.values()), "C02 nombre de cases")


def uniforme(faces):
    loi = {}
    for x in faces:
        loi[x] = loi.get(x, 0) + F(1, 6)
    return loi


ok([esperance(uniforme(x)) for x in (ROUGE, BLEU, ORD)] == [F(5, 2), F(9, 2), F(7, 2)], "C02 E")
ok([variance(uniforme(x)) for x in (ROUGE, BLEU, ORD)] == [F(11, 12), F(59, 12), F(35, 12)], "C02 V")
ok([sum(a * a for a in x) for x in (ROUGE, BLEU, ORD)] == [43, 151, 91], "C02 sommes des carrés")
ok(F(11, 12) + F(59, 12) == F(70, 12) == F(35, 6) == 2 * F(35, 12), "C02 V somme")
u, w = {-1: DEMI, 1: DEMI}, {-2: F(1, 8), 0: F(3, 4), 2: F(1, 8)}
ok(sum(w.values()) == 1 and esperance(u) == esperance(w) == 0 and variance(u) == variance(w) == 1, "C02 contre-exemple")
ok(sum(a == b for a, b in product(ROUGE, BLEU)) == 4 and sum(a == b for a, b in product(ORD, ORD)) == 6, "C02 doubles")
arrondi(F(1, 6), "0.167", "C02")
arrondi(F(1, 9), "0.111", "C02")
deux("C02", r"\dfrac{4}{36}=\dfrac{1}{9}", r"\approx 0.167", r"\approx 0.111")


def fois(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def code(faces):
    return [faces.count(k) for k in range(max(faces) + 1)]


r, b, d_, q = code(ROUGE), code(BLEU), code(ORD), [1, -1, 1]
ok(r == [0, 1, 2, 2, 1] and b == [0, 1, 0, 1, 1, 1, 1, 0, 1], "C02 r et b")
ok(fois(r, q) == d_ and fois(d_, q) == b and fois(r, b) == fois(d_, d_), "C02 factorisation")
ok(all(fois(r, b)[s] == n for s, n in attendus.items()) and fois(r, b)[5] == 1 + 2 + 1, "C02 coefficients")
# Unicité, sans l'aide des questions 5) a) et b) : tous les dés à faces entre 1 et 11
par_max = [f for f in combinations_with_replacement(range(1, 12), 6) if f.count(1) >= 1]
ref = fois(d_, d_)
trouves = set()
for f in par_max:
    # le second dé est déterminé par la division de d² par le code du premier
    p, reste, quotient = code(f), ref[:], []
    p, reste = p[1:], reste[2:]  # on simplifie par x (code) et x² (d²)
    if p[0] != 1:
        continue
    for i in range(len(reste) - len(p) + 1):
        c = reste[i]
        quotient.append(c)
        for j, y in enumerate(p):
            reste[i + j] -= c * y
    if any(reste) or min(quotient) < 0 or sum(quotient) != 6:
        continue
    g = tuple(k + 1 for k, c in enumerate(quotient) for _ in range(c))
    ok(comptes(f, g) == attendus, "C02 unicité, somme")
    trouves.add(frozenset((f, g)))
ok(trouves == {frozenset((ORD,)), frozenset((ROUGE, BLEU))}, "C02 deux paires seulement")
LIGNES = ["[1, 2, 2, 3, 3, 4] [1, 3, 4, 5, 6, 8]", "[1, 2, 3, 4, 5, 6] [1, 2, 3, 4, 5, 6]"]
for d in ("sol", "sol-en"):
    ok(executer(d, "C02-guided")[1].splitlines() == LIGNES, f"C02 {d} programme")
dit("C02-guided", *[f"`{l}`" for l in LIGNES])

# ── C03 Œufs et placements ──────────────────────────────────────────────────
P_TOMBE = F(1, 10)
for k in (1, 2, 3, 4, 6, 12):
    loi = {F(12, k) * j: binomiale(k, j, P_TOMBE) for j in range(k + 1)}
    ok(esperance(loi) == F("1.2") and variance(loi) == F("12.96") / k, f"C03 k={k}")
    ok(loi[12] == P_TOMBE**k and 1 - loi[0] == 1 - F(9, 10) ** k, "C03 tout, au moins un")
ok(F("3.6") ** 2 == F("12.96") and F("12.96") / 2 == F("6.48") and F("12.96") / 12 == F("1.08"), "C03 variances")
arrondi(Decimal("6.48").sqrt(), "2.55", "C03 σ2")
arrondi(Decimal("1.08").sqrt(), "1.04", "C03 σ12")
ok(1 - F(9, 10) ** 2 == F("0.19"), "C03 0.19")
arrondi(1 - F(9, 10) ** 12, "0.718", "C03 0.718")
deux("C03", "1.04", "0.718", "10^{-12}", "~80~", "=0.64$", "=2.4$")
dit("C03-guided", "2.55", "~0.19~", "~0.0625~")
gain = {150: DEMI, -50: DEMI}
ok(esperance(gain) == 50 and variance(gain) == 10000, "C03 X")


def loi_gain(n):
    return {F(200 * s, n) - 50: binomiale(n, s, DEMI) for s in range(n + 1)}


for n in (1, 2, 4, 5, 20, 80):
    g = loi_gain(n)
    ok(esperance(g) == 50 and variance(g) == F(10000, n), "C03 G_n")
    ok(all((F(200 * s, n) - 50 < 0) == (4 * s < n) for s in range(n + 1)), "C03 S < n/4")
    ok(sum(w for x, w in g.items() if x <= 0) <= F(4, n), "C03 majoration")
perte = {n: sum(w for x, w in loi_gain(n).items() if x < 0) for n in (1, 2, 4, 20)}
ok([perte[n] for n in (1, 2, 4)] == [F("0.5"), F("0.25"), F("0.0625")] and loi_gain(4)[0] == F(1, 4), "C03 pertes")
arrondi(perte[20], "0.0059", "C03 n=20")
arrondi(sum(w for x, w in loi_gain(20).items() if x <= 0), "0.0207", "C03 n=20, ≤ 0")
dit("C03-guided", r"P(S\leqslant 4)\approx 0.0059")
dit("C03-autonomous", r"P(S\leqslant 5)\approx 0.0207")
ok(F(4, 80) == F("0.05") < F(4, 79), "C03 80")
for i in range(101):
    t = F(i, 100)
    ok(25 * t * t - 32 * t + 16 == 9 * t * t + 16 * (1 - t) ** 2 >= F("5.76"), "C03 v")
ok(25 * F("0.64") ** 2 - 32 * F("0.64") + 16 == F("5.76") == F("2.4") ** 2, "C03 minimum")
ok(25 * F("0.64") ** 2 == F("10.24") and 32 * F("0.64") == F("20.48") and 25 - 32 + 16 == 9, "C03 calcul de v(0.64)")
deux("C03", "v(x) = 25*x^2-32*x+16")

# ── C04 Sondage ─────────────────────────────────────────────────────────────


def taille(alpha, delta):
    return ceil(1 / (4 * F(alpha) * F(delta) ** 2))


ok([taille("0.05", "0.03"), taille("0.05", "0.015"), taille("0.025", "0.03")] == [5556, 22223, 11112], "C04 tailles")
ok(4 * F("0.0009") == F("0.0036"), "C04 0.0036")
arrondi(1 / (F("0.0036") * F("0.05")), "5555.6", "C04")
arrondi(1 / (4 * F("0.05") * F("0.015") ** 2), "22222.2", "C04")
deux("C04", r"5\,555.6", r"$5\,556$", r"$22\,223$")
dit("C04-autonomous", r"$11\,112$")
for i in range(101):
    p = F(i, 100)
    ok(F(1, 4) - p * (1 - p) == (p - DEMI) ** 2 >= 0, "C04 p(1-p)")


def risque(n):
    """Condition écrite avec des fractions, indépendamment du programme."""
    return F(sum(comb(n, k) for k in range(n + 1) if abs(F(k, n) - DEMI) >= F(3, 100)), 2**n)


ok(risque(1000) == F(sum(comb(1000, k) for k in range(1001) if k <= 470 or k >= 530), 2**1000), "C04 470, 530")
arrondi(risque(1000), "0.0620", "C04 n=1000")
arrondi(risque(1100), "0.04997", "C04 n=1100")
arrondi(1 / F("3.6"), "0.278", "C04 majorant")
ok(F("0.0036") * 1000 == F("3.6"), "C04 3.6")


def log_binomiale(n, k, p):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * log(p) + (n - k) * log(1 - p)


# « cas le plus défavorable » (admis dans l'énoncé) : contrôle sur une grille de valeurs de p
for n in (1000, 1100):
    for i in range(20, 50):
        p = i / 100
        s = sum(exp(log_binomiale(n, k, p)) for k in range(n + 1) if 100 * abs(100 * k - i * n) >= 300 * n)
        ok(s < float(risque(n)), f"C04 défavorable n={n} p={p}")
ok(F(1, 4 * 2_000_000) / F("0.01") ** 2 == F(1, 800) == F("0.00125"), "C04 Literary Digest")
deux("C04", "`0.062`", "`0.04997`", r"\approx 0.278", r"\dfrac{1}{800}=0.00125")
for d in ("sol", "sol-en"):
    for v in ("guided", "autonomous"):
        esp, aff = executer(d, f"C04-{v}")
        ok(aff.split() == ["0.062", "0.04997"], f"C04 {d} {v} affichage")
        ok(esp["risque" if d == "sol" else "risk"](1000) == float(risque(1000)), "C04 fonction")

# ── C05 Roulette ────────────────────────────────────────────────────────────
p = F(18, 37)
arrondi(p, "0.4865", "C05 p")
arrondi(p**10, "0.00074", "C05 p^10")
arrondi(p**11, "0.00036", "C05 p^11")
ok(1300 < 1 / p**10 < 1400 and abs(1 / p**10 - 1350) < 5, "C05 une chance sur 1350")
arrondi(991 * p**10, "0.74", "C05 E(N)")
ok(1000 - 10 + 1 == 991 and 12 - 10 + 1 == 3, "C05 991")
deux("C05", r"\approx 0.00074", r"\approx 0.00036")
dit("C05-guided", r"1\,350", r"\approx 0.74")
# Valeur exacte de P(au moins une série) par récurrence sur la longueur de la série en cours
etat, fini = [Decimal(1)] + [Decimal(0)] * 9, Decimal(0)
for _ in range(1000):
    fini += etat[9] * dec(p)
    etat = [sum(etat) * dec(1 - p)] + [x * dec(p) for x in etat[:9]]
arrondi(fini, "0.31596", "C05 série exacte")
arrondi(fini, "0.32", "C05 0.32")
for d in ("sol", "sol-en"):
    aff = executer(d, "C05-guided", slice(0, 1))[1].split()
    ok(aff == ["0.3151"] and abs(Decimal(aff[0]) - fini) < Decimal("0.02"), f"C05 {d} simulation {aff}")
dit("C05-guided", "`0.3151`", "~0.32~")
for n, a in ((100, "0.5332"), (1000, "0.4916"), (10000, "0.4870")):
    arrondi((10 + n * p) / (n + 10), a, "C05 E(T_n)")
    dit("C05-guided", rf"$\approx {a}$")
ok(p * (1 - p) == F(342, 1369) < F(1, 4) and 4 * 342 == 1368, "C05 pq")
arrondi(F(342, 1369), "0.2498", "C05 pq")
arrondi(F(342, 1369) / F("0.000005"), "49963.5", "C05 taille")
ok(ceil(F(342, 1369) / F("0.000005")) == 49964, "C05 49964")
deux("C05", r"49\,963.5", r"$n=49\,964$", r"\dfrac{342}{1\,369}")
TABLE = {100: ("0.955", "0.842"), 1000: ("0.473", "0.527"), 10000: ("0.159", "0.045")}
for n, (a, c) in TABLE.items():
    # poids entiers 18^k 19^(n-k) C(n,k), par récurrence exacte
    poids, liste = 19**n, []
    for k in range(n + 1):
        liste.append(poids)
        poids = poids * 18 * (n - k) // (19 * (k + 1))
    total = 37**n
    ok(sum(liste) == total, f"C05 loi n={n}")
    ecart = [abs(k - n * p) for k in range(n + 1)] if n < 10000 else None
    d37 = [abs(37 * k - 18 * n) for k in range(n + 1)]
    if ecart:
        ok(all((e <= 10) == (d <= 370) and (e / n >= F(1, 100)) == (100 * d >= 37 * n) for e, d in zip(ecart, d37)), "C05 conditions")
    arrondi(F(sum(w for w, d in zip(liste, d37) if d <= 370), total), a, f"C05 nombre n={n}")
    arrondi(F(sum(w for w, d in zip(liste, d37) if 100 * d >= 37 * n), total), c, f"C05 fréquence n={n}")
    large = F(sum(w for w, d in zip(liste, d37) if d * d >= 1369 * n), total)
    strict = F(sum(w for w, d in zip(liste, d37) if d * d > 1369 * n), total)
    ok(F("0.042") < large == strict < F("0.046") and 5 * large < F(342, 1369), f"C05 écart √n, n={n}")
    ligne = f"| ${n if n < 1000 else f'{n // 1000}' + chr(92) + ',000'}$ | ${a}$ | ${c}$ |"
    dit("C05-guided", ligne)
    dit("C05-autonomous", ligne, dossiers=("md", "en"))
dit("C05-guided", "~0.159~", "~0.045~", "~0.042~", "~0.046~", dossiers=("md", "en"))
for d in ("sol", "sol-en"):
    aff = executer(d, "C05-guided", slice(1, 2))[1].split()
    ok(aff == ["100", "0.955", "0.842", "1000", "0.473", "0.527"], f"C05 {d} tableau {aff}")

print(f"{n_ok} vérifications, tout est juste.")
