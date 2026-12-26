"""Vérification des résultats des corrigés — « Logarithmes · Grands classiques » (Terminale complémentaires).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Aucun programme
Python dans cette fiche. `ecrit` vérifie à la fois la valeur et sa présence dans les corrigés.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tcomp-logarithme/classiques/verif/assert_all.py
"""

import json
import math
import re
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path

getcontext().prec = 40
DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
VERSIONS = ("guided", "autonomous")
ln, exp = math.log, math.exp
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def proche(valeur, texte):
    """La valeur s'arrondit bien au nombre écrit (ses décimales donnent la précision)."""
    dec = len(texte.split(".")[1]) if "." in texte else 0
    return abs(Decimal(float(valeur)) - Decimal(texte)) < Decimal("0.5") * Decimal(10) ** -dec


def ecrit(cle, valeur, texte, label, versions=VERSIONS):
    """Le nombre écrit est le bon arrondi, et il figure dans les corrigés des versions citées, FR et EN."""
    ok(proche(valeur, texte), f"{cle} {label} : {float(valeur)} n'est pas {texte}")
    motif = re.compile(r"(?<![\d.])" + re.escape(texte) + r"(?!\d|\.\d)")
    for v in versions:
        for d in ("sol", "sol-en"):
            ok(motif.search(lire(d, f"{cle}-{v}").replace(r"\,", "")), f"{cle} {label} : {texte} absent de {d}/{v}")


def derivee(f, x, e=1e-5):
    return (f(x + e) - f(x - e)) / (2 * e)


def egal(a, b, tol=1e-7):
    return math.isclose(a, b, rel_tol=tol, abs_tol=tol)


GUIDE = ("guided",)

# ── Fichiers : FR et EN au complet, même numérotation, mêmes formules, mots interdits ──
cles = [e["key"] for e in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(cles == ["C01", "C02", "C03"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in VERSIONS}
QUESTION = re.compile(r"^(\d\.|   [a-e]\.)", re.M)
INTERDIT = (
    r"\\log|\\int|\bint[ée]gral|\bprimitives?\b|antiderivative|[ée]quations? diff[ée]rentielle|differential equation"
    r"|logarithme d[ée]cimal|common logarithm|esp[ée]rance|\\quad|\\qquad|\\phantom|\\boxed|\\varphi|\\varepsilon|binomial"
)


def formules(t):
    """Formules et blocs, dans l'ordre, sans la description, les titres d'axes ni les mots de liaison."""
    t = re.sub(r"(description|axes):.*", "", t)
    t = re.sub(r"~x~-coordinate", "", t)
    t = t.replace(r"\text{ and }", r"\text{ et }")
    return re.findall(r"```.*?```|\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", t, re.S)


for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    nums = [QUESTION.findall(lire(d, nom)) for d in DOSSIERS]
    ok(all(x == nums[0] for x in nums), f"{nom} : même numérotation partout")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = formules(lire(fr, nom)), formules(lire(en, nom))
        diff = [x for x in set(a) | set(b) if a.count(x) != b.count(x)]
        ok(not diff, f"{fr}/{nom} : formules {diff}")
    for d in DOSSIERS:
        t = lire(d, nom)
        trouve = re.search(INTERDIT, t, re.I)
        ok(not trouve, f"{d}/{nom} : hors programme {trouve}")
        ok("```python" not in t, f"{d}/{nom} : pas de programme")
        ok(d in ("sol", "sol-en") or "```courbe" not in t, f"{d}/{nom} : pas de figure dans l'énoncé")
        ok(not re.search(r"\d,\d", t), f"{d}/{nom} : décimaux avec un point")
        ok(not re.search(r"\\ln(?=\s*[\dxX\\]|\{)(?!\\left)", t), f"{d}/{nom} : ln avec des parenthèses")
        existants, courant = set(), ""
        for x in QUESTION.findall(t):
            courant = x[0] if x[0] != " " else courant
            existants.add((courant, "" if x[0] != " " else x.strip()[0]))
        for q, s in re.findall(r"question (\d)\)(?: ([a-e])\))?", t):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")

# ── C01 : la table des puissances de 2 ──────────────────────────────────────
for d in ("md", "en"):
    lignes = re.findall(r"^   \| \$(\d+)\$ \| \$([\d\\,]+)\$ \|$", lire(d, "C01-guided"), re.M)
    ok([(int(a), int(b.replace("\\,", ""))) for a, b in lignes] == [(i, 2**i) for i in range(11)], f"C01 table de 2 {d}")
ok(2**4 == 16 and 2**6 == 64 and 16 * 64 == 1024 == 2**10, "C01 16 x 64")
ok(2**9 == 512 and 2**5 == 32 and F(512, 32) == 16 == 2**4, "C01 512 / 32")
ok(3 not in [2**i for i in range(11)] and 5 not in [2**i for i in range(11)], "C01 3 et 5 absents")

# ── C01 : la table de raison 1.001 ──────────────────────────────────────────
q = Decimal("1.001")
T = {693: "1.99901", 694: "2.00101", 1099: "2.99952", 1100: "3.00252", 1791: "5.99008", 1792: "5.99607", 1793: "6.00207"}
for i, v in T.items():
    ok(proche(q**i, v), f"C01 t_{i}")
for d in ("md", "en"):
    for v in VERSIONS:
        lignes = re.findall(r"^ *\| \$([\d\\,]+)\$ \| \$(\d\.\d{5})\$ \|$", lire(d, f"C01-{v}"), re.M)
        ok({int(a.replace("\\,", "")): b for a, b in lignes} == T, f"C01 extrait {d}/{v}")
ok(all(q ** (i + 1) == q**i + q**i / 1000 for i in range(8)), "C01 t_(n+1) = t_n + t_n/1000")
ecrit("C01", ln(2) / ln(1.001), "693.49", "seuil", GUIDE)
ok(ln(1.001) > 0 and q**693 < 2 <= q**694, "C01 694 est le plus petit")
D = Decimal
ok(2 - D(T[693]) == D("0.00099") and D(T[694]) - 2 == D("0.00101"), "C01 écarts à 2")
ok(3 - D(T[1099]) == D("0.00048") and D(T[1100]) - 3 == D("0.00252"), "C01 écarts à 3")
ok(min(range(3000), key=lambda i: abs(q**i - 2)) == 693, "C01 plus proche de 2")
ok(min(range(3000), key=lambda i: abs(q**i - 3)) == 1099, "C01 plus proche de 3")
ok(693 + 1099 == 1792, "C01 somme des numéros")
ecrit("C01", 6 - q**1792, "0.004", "écart à 6")
ecrit("C01", (6 - q**1792) / 6, "0.0007", "erreur relative")
ok((6 - q**1792) / 6 < D("0.001"), "C01 erreur < 0.1 %")

# ── C01 : du numéro à ln ────────────────────────────────────────────────────
Rh = lambda h, x: ln(x) / ln(1 + h)
Lh = lambda h, x: h * Rh(h, x)
ok(all(egal(Rh(h, (1 + h) ** i), i) for h in (0.1, 0.01, 2) for i in (0, 1, 7, 40)), "C01 numéro de (1+h)^n")
ok(all(egal(Rh(h, 3 * 5.5), Rh(h, 3) + Rh(h, 5.5)) and egal(Lh(h, 16.5), Lh(h, 3) + Lh(h, 5.5)) for h in (0.1, 0.01)), "C01 produit")
for h, v in ((0.1, "0.7273"), (0.01, "0.6966"), (0.001, "0.6935")):
    ecrit("C01", Lh(h, 2), v, f"L_h(2) pour h = {h}")
ok(abs(math.log1p(1e-8) / 1e-8 - 1) < 1e-7, "C01 limite de ln(1+h)/h")
ok(all(abs(1e-8 * ln(x) / math.log1p(1e-8) - ln(x)) < 1e-6 for x in (0.2, 2, 50)), "C01 limite de L_h(x)")
ecrit("C01", ln(2), "0.6931", "ln 2")

# ── C01 : le logarithme de Neper ────────────────────────────────────────────
N = lambda x: 1e7 * ln(1e7 / x)
ok(N(1e7) == 0, "C01 N(10^7)")
ok(all(abs(derivee(N, x) / (-1e7 / x) - 1) < 1e-5 for x in (1, 2.5, 40)), "C01 N'")
ok(N(1e-300) > N(1e-100) > N(1) > N(1e6) > 0, "C01 N décroissante, limite infinie en 0")
ok(N(1) > 0 and N(1 * 1) != 2 * N(1), "C01 contre-exemple a = b = 1")
ok(all(egal(N(a * b / 1e7), N(a) + N(b)) for a, b in ((3e6, 5e5), (12, 9e6), (1, 1))), "C01 N(ab/10^7)")
ok(egal(N(6e6) - N(3e6), N(8e4) - N(4e4)) and not egal(N(6e6) - N(3e6), N(8e4) - N(5e4)), "C01 proportions")
ok(all(ln(x) <= x - 1 for x in (0.01, 0.5, 0.999, 1, 1.001, 2, 30)), "C01 ln X <= X - 1")
X1, X2 = F(9999999, 10**7), F(10**7, 9999999)
ok(X1 - 1 == F(-1, 10**7) and X2 - 1 == F(1, 9999999) and 10**7 * (X2 - 1) == X2, "C01 deux choix de X")
Nv = 10**7 * (D(10**7) / D(9999999)).ln()
ok(1 <= Nv <= D(10**7) / D(9999999), "C01 encadrement de Neper")
ecrit("C01", D(10**7) / D(9999999), "1.0000001", "majorant")

# ── C01 : se servir d'une table ─────────────────────────────────────────────
for v, x in (("0.69315", 2), ("1.09861", 3), ("1.94591", 7), ("0.34359", 1.41), ("0.35066", 1.42)):
    ok(proche(ln(x), v), f"C01 donnée ln {x}")
ok(84 == 2**2 * 3 * 7 and 2 * D("0.69315") == D("1.38630"), "C01 84")
ok(2 * D("0.69315") + D("1.09861") + D("1.94591") == D("4.43082"), "C01 somme")
ecrit("C01", ln(84), "4.43082", "ln 84", GUIDE)
ok(D("0.69315") / 2 == D("0.346575") and egal(ln(math.sqrt(2)), ln(2) / 2), "C01 ln racine de 2")
ok(D("0.34359") < D("0.346575") < D("0.35066") and D("1.41") ** 2 < 2 < D("1.42") ** 2, "C01 encadrement de racine de 2")
ok(D("0.35066") - D("0.34359") == D("0.00707") and D("0.346575") - D("0.34359") == D("0.002985"), "C01 écarts de la corde")
ecrit("C01", D("1.41") + D("0.01") * D("0.002985") / D("0.00707"), "1.4142", "interpolation")
ok(proche(math.sqrt(2), "1.4142"), "C01 racine de 2")

# ── C01 : les seules fonctions ──────────────────────────────────────────────
for k in (-2, 0, 0.7, 5):
    f = lambda x: k * ln(x)
    ok(f(1) == 0 and egal(f(6.5), f(2.6) + f(2.5)), f"C01 k ln convient, k = {k}")
    ok(all(egal(derivee(f, y), k / y) and egal(y * derivee(f, 3 * y), derivee(f, 3)) for y in (0.5, 2, 4)), f"C01 f' = k/y, k = {k}")

# ── C02 : la formule ────────────────────────────────────────────────────────
for R, v in ((2, "2.08"), (4, "4.16"), (8, "6.24")):
    ecrit("C02", 3 * ln(R), v, f"vitesse pour R = {R}")
ok(all(egal(3 * ln(2 * R) - 3 * ln(R), 3 * ln(2)) for R in (1.5, 4, 9)), "C02 doubler R")
ecrit("C02", math.e, "2.72", "e")
ok(3 * ln(2.71) < 3 < 3 * ln(2.72), "C02 v > w si R > e")
vm = lambda m: 3 * ln(100 / m)
ok(all(egal(derivee(vm, m), -3 / m) for m in (100, 10, 37)), "C02 v'(m)")
ok(F(-3, 100) == F("-0.03") and F(-3, 10) == F("-0.3"), "C02 v'(100), v'(10)")
ok(proche(vm(99) - vm(100), "0.03") and proche(vm(9) - vm(10), "0.3"), "C02 effet d'une tonne")

# ── C02 : l'orbite, un étage ────────────────────────────────────────────────
k = 9.4 / 3
R1 = exp(k)
ecrit("C02", R1, "22.95", "R nécessaire")
ecrit("C02", R1, "23", "R, environ", GUIDE)
ecrit("C02", 1 - 1 / R1, "0.956", "part du propergol")
ecrit("C02", 100 * (1 - 1 / R1), "95.6", "part en %")
ok(100 / R1 < 5, "C02 moins de 5 % pour le reste")
ecrit("C02", exp(1 / 3), "1.40", "1 km/s de plus", GUIDE)
RH = exp(9.4 / 4.4)
ecrit("C02", RH, "8.47", "R hydrogène", GUIDE)
ecrit("C02", 1 - 1 / RH, "0.882", "part hydrogène", GUIDE)
ecrit("C02", 100 * (1 - 1 / RH), "88.2", "part hydrogène en %", GUIDE)
Rs = lambda c, s: F(c + 10 * s) / F(c + s)
couples = [(c, s) for c in (1, 5, 40) for s in (1, 3, 200, 10**6)]
ok(all(Rs(c, s) == 10 - F(9 * c, c + s) < 10 for c, s in couples), "C02 R(s)")
ok(all(egal(derivee(lambda s: (c + 10 * s) / (c + s), s), 9 * c / (c + s) ** 2, 1e-5) for c, s in couples[:3] + couples[4:7]), "C02 R'(s)")
ok(10 - Rs(1, 10**6) < F(1, 10**5), "C02 limite de R")
ecrit("C02", 3 * ln(10), "6.91", "vitesse limite")
ok(3 * ln(10) < 9.4, "C02 un étage : impossible")
ecrit("C02", 9.4 / ln(10), "4.08", "vitesse d'éjection minimale", GUIDE)
ok(4.08 * ln(10) < 9.4 < 4.09 * ln(10) and 3 < 9.4 / ln(10), "C02 sens de l'arrondi de 4.08")

# ── C02 : les étages ────────────────────────────────────────────────────────
fac = lambda R: 9 * R / (10 - R)
for R in (F(3, 2), F(3), F(479, 100), F(9)):
    s = (R - 1) * 7 / (10 - R)
    ok(s > 0 and (7 + 10 * s) / (7 + s) == R and 7 + 10 * s == fac(R) * 7, f"C02 étage de rapport {R}")
r2, r3, r4 = (exp(k / i) for i in (2, 3, 4))
ok(egal(r2, exp(9.4 / 6)) and egal(9 * ln(r3), 9.4) and egal(12 * ln(r4), 9.4), "C02 vitesses par étages")
ecrit("C02", r2, "4.79", "R deux étages")
ecrit("C02", fac(r2), "8.28", "facteur d'un étage")
ecrit("C02", fac(r2) ** 2, "68.5", "facteur total")
ecrit("C02", 10 * fac(r2) ** 2, "685", "masse au départ")
ecrit("C02", F(10, 685), "0.015", "part de la charge utile")
ecrit("C02", F(1000, 685), "1.5", "part de la charge utile en %")
for r, i, a, b, c in ((r3, 3, "2.84", "45.6", "456"), (r4, 4, "2.19", "40.4", "404")):
    ecrit("C02", r, a, f"R {i} étages", GUIDE)
    ecrit("C02", fac(r) ** i, b, f"facteur {i} étages", GUIDE)
    ecrit("C02", 10 * fac(r) ** i, c, f"masse {i} étages", GUIDE)
ecrit("C02", 10 * (fac(r2) ** 2 - fac(r3) ** 3), "229", "gain du 3e étage", GUIDE)
ecrit("C02", 10 * (fac(r3) ** 3 - fac(r4) ** 4), "52", "gain du 4e étage", GUIDE)
ok(685 - 456 == 229 and 456 - 404 == 52, "C02 gains, sur les nombres écrits")

# ── C02 : le partage égal ───────────────────────────────────────────────────
ecrit("C02", k - ln(10), "0.83", "borne de I")
ecrit("C02", ln(10), "2.30", "borne de I")
g = lambda x: ln(9 * exp(x) / (10 - exp(x)))
g1 = lambda x: 10 / (10 - exp(x))
ok(all(egal(g(x), ln(9) + x - ln(10 - exp(x))) for x in (-3, 0, 1, 2.2)), "C02 g(x)")
ok(all(egal(derivee(g, x), g1(x)) for x in (-3, 0, 1, 2)), "C02 g'(x)")
ok(all(g1(x / 100) < g1((x + 1) / 100) for x in range(-300, 229)), "C02 g' croissante")
h = lambda x: g(x) + g(k - x)
pts = [k - ln(10) + (2 * ln(10) - k) * i / 200 for i in range(1, 200)]
ok(all((h(b) < h(a)) == (b <= k / 2 + 1e-9) for a, b in zip(pts, pts[1:])), "C02 variations de h")
ok(egal(exp(h(k / 2)), fac(r2) ** 2) and egal(exp(k / 2), r2), "C02 minimum : partage égal")
ok(egal(exp(h(ln(3))), fac(3) * fac(R1 / 3)) and 3 < 10 and R1 / 3 < 10, "C02 e^h(x) = facteur total")
ecrit("C02", R1 / 3, "7.65", "R2 pour R1 = 3")
ecrit("C02", fac(3) * fac(R1 / 3), "113", "facteur pour R1 = 3")
ecrit("C02", 10 * fac(3) * fac(R1 / 3), "1130", "masse pour R1 = 3")

# ── C03 : seuil et échelle ──────────────────────────────────────────────────
p = F(5, 100)
ok(p * 100 == 5 and p * 1000 == 50, "C03 seuils")
ok(p * 2000 == 100 > 60 and p * 500 == 25 <= 60, "C03 sac de 2 kg et de 500 g")
ecrit("C03", ln(2) / ln(1.05), "14.21", "seuil de 200 g")
ok(ln(1.05) > 0 and 100 * F(21, 20) ** 14 < 200 <= 100 * F(21, 20) ** 15, "C03 échelon 15")
E = lambda x: ln(x / 100) / ln(1.05)
ok(all(egal(E(100 * 1.05**i), i) for i in range(60)), "C03 E(m_n) = n")
ecrit("C03", E(200) - E(100), "14.2", "de 100 à 200 g")
ok(proche(E(400) - E(200), "14.2") and egal(E(400) - E(200), E(200)), "C03 de 200 à 400 g")
ecrit("C03", E(1000) - E(100), "47.2", "de 100 g à 1 kg", GUIDE)

# ── C03 : la fonction E ─────────────────────────────────────────────────────
ok(E(100) == 0 and all(egal(E(1.05 * x), E(x) + 1) for x in (100, 333, 5000)), "C03 E(1.05x)")
ok(all(egal(E(c * x) - E(x), ln(c) / ln(1.05)) for c in (1, 2, 7.5) for x in (100, 640)), "C03 E(cx) - E(x)")
E1 = lambda x: 1 / (x * ln(1.05))
E2 = lambda x: -1 / (x * x * ln(1.05))
ok(all(egal(derivee(E, x, 1e-3), E1(x)) and egal(derivee(E1, x, 1e-3), E2(x)) for x in (101, 500, 3000)), "C03 E', E''")
ok(all(E1(x) > 0 > E2(x) for x in (100, 1000, 1e6)), "C03 croissante et concave")
ecrit("C03", E1(100), "0.205", "E'(100)")
ecrit("C03", E1(1000), "0.0205", "E'(1000)")
ok(egal(E1(100), 10 * E1(1000)), "C03 dix fois moins")
ecrit("C03", 100 * 1.05**60, "1868", "échelon 60")
ecrit("C03", 1.05**60, "19", "rapport des masses", GUIDE)
ok(1.05**60 < 19, "C03 presque 19 fois")
for x, y in ((100, "0"), (200, "14.21"), (400, "28.41"), (800, "42.62")):
    ecrit("C03", E(x), y, f"point d'abscisse {x}")
ok(proche(E(400), "28.4") and proche(E(800), "42.6") and E(1000) < 50, "C03 description de la figure")

# ── C03 : les étoiles ───────────────────────────────────────────────────────
M = lambda y: -5 / ln(100) * ln(y)  # y0 = 1
rap = lambda d: exp(d * ln(100) / 5)
ok(M(1) == 0 and all(egal(M(y / 100), M(y) + 5) for y in (0.01, 1, 30)), "C03 éclat divisé par 100")
ok(M(2) < M(1) and egal(M(3) - M(3 * rap(2)), 2), "C03 M décroissante, rapport des éclats")
ecrit("C03", rap(1), "2.51", "une magnitude", GUIDE)
ok(F("6") - F("-1.46") == F("7.46") and F("-12.7") - F("-26.7") == 14, "C03 écarts de magnitude")
ecrit("C03", rap(7.46), "964", "Sirius")
ok(round(rap(14), -3) == 398000 and round(rap(14), -5) == 400000, "C03 Soleil et Lune")
ecrit("C03", 3 - 5 * ln(2) / ln(100), "2.25", "étoile double")

# ── C03 : Stevens ───────────────────────────────────────────────────────────
sens = [F(v) for v in ("10", "13.2", "17.4", "23.0", "30.3")]
for d in ("md", "en"):
    for v in VERSIONS:
        lignes = re.findall(r"^ *\| \$(\d+)\$ \| \$([\d.]+)\$ \|$", lire(d, f"C03-{v}"), re.M)
        ok([(int(a), F(b)) for a, b in lignes] == list(zip((1, 2, 4, 8, 16), sens)), f"C03 données {d}/{v}")
ok([b - a for a, b in zip(sens, sens[1:])] == [F(v) for v in ("3.2", "4.2", "5.6", "7.3")], "C03 différences")
ok(all(proche(b / a, "1.32") for a, b in zip(sens, sens[1:])), "C03 quotients")
a = ln(1.32) / ln(2)
ecrit("C03", a, "0.40", "a")
Fs = lambda x: 10 * exp(a * ln(x))
ok(Fs(1) == 10 and all(egal(Fs(2 * x), exp(a * ln(2)) * Fs(x)) for x in (1, 3, 16)), "C03 F(2x)/F(x)")
ecrit("C03", F("30.3") * F("1.32"), "40", "prévision pour 32")
ok(proche(10 * 32**0.40, "40") and proche(Fs(32), "40"), "C03 prévision par la formule")
ok(all(abs(Fs(x) - s) < 0.1 for x, s in zip((1, 2, 4, 8, 16), sens)), "C03 la loi de Stevens colle aux données")
ok(all(egal(ln(Fs(x)), ln(10) + a * ln(x)) for x in (1, 5, 32)), "C03 ln F affine de ln x")

print(f"OK : {n} assertions")
