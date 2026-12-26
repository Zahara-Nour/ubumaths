"""Vérification des résultats des corrigés — « Intégration · Grands classiques » (Terminale complémentaires).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). `ecrit` vérifie à la fois
la valeur et sa présence dans les corrigés. Les programmes sont lus dans les fichiers, puis exécutés.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tcomp-integration/classiques/verif/assert_all.py
"""

import json
import math
import re
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
VERSIONS = ("guided", "autonomous")
G, A = ("guided",), ("autonomous",)
ln, exp, sqrt, pi = math.log, math.exp, math.sqrt, math.pi
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def pres(a, b, tol=1e-9):
    return abs(a - b) <= tol


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def dit(cle, texte, versions=VERSIONS, dossiers=("sol", "sol-en")):
    """Le texte exact figure dans les fichiers des versions citées."""
    for v in versions:
        for d in dossiers:
            ok(texte in lire(d, f"{cle}-{v}"), f"{cle} : « {texte} » absent de {d}/{v}")


def ecrit(cle, valeur, texte, versions=VERSIONS):
    """Le nombre écrit est le bon arrondi, et il figure dans les corrigés FR et EN."""
    dec = len(texte.split(".")[1]) if "." in texte else 0
    juste = abs(Decimal(float(valeur)) - Decimal(texte)) <= Decimal("0.5") * Decimal(10) ** -dec
    ok(juste, f"{cle} : {float(valeur)} n'est pas {texte}")
    motif = re.compile(r"(?<![\d.])" + re.escape(texte) + r"(?!\d|\.\d)")
    for v in versions:
        for d in ("sol", "sol-en"):
            ok(motif.search(lire(d, f"{cle}-{v}").replace(r"\,", "")), f"{cle} : {texte} absent de {d}/{v}")


def programmes(dossier, nom):
    """Blocs python d'un fichier, sans leur retrait de liste."""
    blocs = re.findall(r"^( *)```python\n(.*?)^ *```$", lire(dossier, nom), re.M | re.S)
    return ["\n".join(l[len(r):] for l in corps.split("\n")) for r, corps in blocs]


def integrale(f, a, b, n=20000):
    """Méthode du milieu, contrôle indépendant des primitives."""
    h = (b - a) / n
    return h * math.fsum(f(a + (i + 0.5) * h) for i in range(n))


def derivee(f, x, e=1e-5):
    return (f(x + e) - f(x - e)) / (2 * e)


# --- Structure ---------------------------------------------------------------------------------------------
plan = json.loads((DIR / "plan.json").read_text())
CLES = [e["key"] for e in plan["exercises"]]
ok(CLES == ["C01", "C02", "C03", "C04"], "clés du plan")
for cle in CLES:
    for v in VERSIONS:
        for d in DOSSIERS:
            t = lire(d, f"{cle}-{v}")
            ok(t.strip(), f"{d}/{cle}-{v} vide")
            ok(not re.search(r"\\(quad|boxed|phantom|varphi|varepsilon|lfloor)", t), f"commande interdite {d}/{cle}-{v}")
        for fr, en in (("md", "en"), ("sol", "sol-en")):
            forme = [
                re.findall(r"^ *(?:\d+\.|[a-z]\.)(?=\s|$)", lire(x, f"{cle}-{v}"), re.M) for x in (fr, en)
            ]
            ok(forme[0] == forme[1], f"{cle}-{v} : numérotation {fr} / {en}")
    ok(len(re.findall(r"^\d+\.", lire("md", f"{cle}-guided"), re.M)) <= 6, f"{cle} : plus de 6 questions")
    ok(3 <= len(re.findall(r"^\d+\.", lire("md", f"{cle}-autonomous"), re.M)) <= 5, f"{cle} : autonome")

# --- C01 : l'aire sous l'hyperbole -------------------------------------------------------------------------
s = lambda n: sum(F(1, n + i) for i in range(1, n + 1))
S = lambda n: sum(F(1, n + i) for i in range(n))
ok(F(1, 4) * (F(4, 5) + F(4, 6) + F(4, 7) + F(4, 8)) == s(4) == F(533, 840), "s_4")
ok(F(1, 4) * (1 + F(4, 5) + F(4, 6) + F(4, 7)) == S(4) == F(319, 420), "S_4")
dit("C01", r"\dfrac{533}{840}")
dit("C01", r"\dfrac{319}{420}")
ecrit("C01", s(4), "0.6345")
ecrit("C01", S(4), "0.7595")
ok(0.634 <= s(4) and S(4) <= 0.760, "bornes arrondies du bon côté")
dit("C01", r"$0.634\leqslant A(1\,;2)\leqslant0.760$")
for n in (1, 2, 4, 10, 57):
    ok(S(n) - s(n) == F(1, 2 * n), "écart 1/(2n)")
    ok(sum(F(1, n) * F(n, n + i) for i in range(1, n + 1)) == s(n), "somme basse")
ok(F(1, 2 * 500) == F(1, 1000) and F(1, 2 * 499) > F(1, 1000), "n = 500")
dit("C01", "n=500")


def bas_haut(a, b, n):
    d = F(b - a) / n
    x = [a + i * d for i in range(n + 1)]
    return d * sum(1 / t for t in x[1:]), d * sum(1 / t for t in x[:-1])


for a, b, k in ((F(1), F(2), F(3)), (F(2), F(7), F(5, 3)), (F(1), F(2), F(10))):
    for n in (1, 3, 8):
        ok(bas_haut(a, b, n) == bas_haut(k * a, k * b, n), "mêmes sommes après étirement")
        ok(bas_haut(a, b, n)[1] - bas_haut(a, b, n)[0] == (b - a) / n * (1 / a - 1 / b), "écart général")
aire = lambda a, b: ln(b / a)
inv = lambda x: 1 / x
for a, b in ((1, 2), (3, 6), (10, 20)):
    ok(pres(integrale(inv, a, b), ln(2), 1e-8), "A(1;2) = A(3;6) = A(10;20)")
ok(2**10 == 1024 and ln(1024) >= 5 and ln(2) >= 0.5, "L(1024)")
ok(F(2001, 2) > 1000, "2^2001 suffit pour 1000")
dit("C01", "2^{2001}", A)
ecrit("C01", math.e, "2.718", G)
ok(all(pres(aire(x, y), ln(2)) for x, y in ((1, 2), (2, 4), (4, 8), (8, 16))), "partage 1 à 16")
ok(pres(aire(3, sqrt(33)), aire(sqrt(33), 11)) and pres(aire(1, 10), aire(10, 100)), "partage en deux")
ecrit("C01", F(101, 2), "50.5")
r = [F(1, 2), F(1, 2) * (F(2, 3) - F(1, 2)), F(1, 4) * (F(4, 5) - F(2, 3)), F(1, 4) * (F(4, 7) - F(1, 2))]
ok(r == [F(1, 2), F(1, 12), F(1, 30), F(1, 56)], "aires de Brouncker")
ok(F(2, 3) - F(1, 2) == F(1, 6) and F(4, 5) - F(2, 3) == F(2, 15) and F(4, 7) - F(1, 2) == F(1, 14), "hauteurs")
ok(r == [F(1, (2 * i - 1) * 2 * i) for i in (1, 2, 3, 4)] and sum(r) == s(4), "somme de Brouncker")
ok(all(840 * x == y for x, y in zip(r, (420, 70, 28, 15))), "dénominateur 840")
# Coins droits sous la courbe : 1/2 en 2, 2/3 en 3/2, 4/5 en 5/4, 4/7 en 7/4
ok(all(1 / x == h for x, h in ((F(2), F(1, 2)), (F(3, 2), F(2, 3)), (F(5, 4), F(4, 5)), (F(7, 4), F(4, 7)))), "coins")
for n in (1, 5, 40):
    ok(sum(F(1, (2 * i - 1) * 2 * i) for i in range(1, n + 1)) == s(n), "identité admise")
for d in ("sol", "sol-en"):
    env = {}
    exec(programmes(d, "C01-guided")[0], env)
    val = env["brouncker"](1000)
    ok(f"{val:.6f}" == "0.692897" and 0 <= ln(2) - val <= 0.0005, "brouncker(1000)")
    ok(0.6928 < val and val + 0.0005 < 0.6934, "encadrement de ln 2")
ecrit("C01", ln(2), "0.693147", G)
ecrit("C01", val, "0.692897", G)

# --- C02 : approcher pi ------------------------------------------------------------------------------------
f = lambda x: sqrt(max(0.0, 1 - x * x))
s5 = 0.2 * (f(0.2) + f(0.4) + f(0.6) + f(0.8) + f(1))
S5 = 0.2 * (f(0) + f(0.2) + f(0.4) + f(0.6) + f(0.8))
ecrit("C02", 4 * s5, "2.637", G)
ecrit("C02", 4 * S5, "3.437", G)
ok(2.63 < 4 * s5 and 4 * S5 < 3.44, "2.63 < pi < 3.44")
ok(4 / 400 == 0.01 and F(4, 4_000_000) == F(1, 10**6), "n = 400 et 4 millions")
dit("C02", r"4\,000\,000")
C = 3 * sqrt(3) / 2


def complete(bloc, lignes):
    """Programme à trous de l'énoncé, complété par les lignes du corrigé."""
    for ligne in lignes.strip().split("\n"):
        gauche = ligne.split("=")[0].strip()
        bloc, k = re.subn(rf"^( *){gauche} = {gauche} \+ \.{{9}}$", lambda m: m[1] + ligne.strip(), bloc, flags=re.M)
        ok(k == 1, f"trou de {gauche}")
    ok("....." not in bloc, "trou oublié")
    return bloc


for enonce, sol, nom in (("md", "sol", "bornes"), ("en", "sol-en", "bounds")):
    env_g, env_a = {}, {}
    trous, rep = programmes(enonce, "C02-guided"), programmes(sol, "C02-guided")
    ok(len(trous) == len(rep) == 2, "deux programmes")
    for t, c in zip(trous, rep):
        exec(complete(t, c), env_g)
    for t in programmes(sol, "C02-autonomous"):
        exec(t, env_a)
    for env in (env_g, env_a):
        for n, b, h, m in (
            (10, "2.9045", "3.3045", "3.1045"),
            (100, "3.1204", "3.1604", "3.1404"),
            (1000, "3.1396", "3.1436", "3.14156"),
        ):
            x, y = env[nom](n)
            ok(x <= pi <= y and pres(y - x, 4 / n), f"bornes({n})")
            ecrit("C02", x, b)
            ecrit("C02", y, h)
            ecrit("C02", (x + y) / 2, m, VERSIONS if n == 1000 else G)
            ok((x + y) / 2 <= pi, "4T_n <= pi")
        ok(pi - (x + y) / 2 < 1e-4, "erreur des trapèzes, n = 1000")
        x, y = env["newton"](100)
        ok(3.141578 < x < pi < y < 3.141600, "newton(100)")
        ok(round(x, 4) == round(y, 4) == 3.1416, "arrondi commun")
        ok(f"{y - x:.3e}" == "2.165e-05", "écart 2.165e-5")
        ok(round(4 / (y - x), -3) == 185000, "185 000 rectangles")
dit("C02", r"185\,000")
dit("C02", r"3.141578<\pi<3.141600")
dit("C02", r"2.165\times10^{-5}")
# Où se fait l'erreur : écart maximal arc-corde sur chacun des cinq intervalles
fleches = []
for i in range(5):
    a, b = i / 5, (i + 1) / 5
    corde = lambda x: f(a) + (f(b) - f(a)) * (x - a) / (b - a)
    fleches.append(max(f(a + j * 0.2 / 1000) - corde(a + j * 0.2 / 1000) for j in range(1001)))
ok(max(fleches) == fleches[4] and fleches[4] > 2 * fleches[3], "dernier intervalle")
J = integrale(f, 0, 0.5)
ok(pres(J, pi / 12 + sqrt(3) / 8, 1e-8) and pres(12 * J - C, pi, 1e-7), "J et pi")
ok(pres(f(0.5), sqrt(3) / 2) and pres(math.degrees(math.acos(0.5)), 60), "P et angle HOP")
ok(F(30, 360) == F(1, 12), "secteur")
for n in (10, 100):
    ok(pres(12 / (2 * n) * (f(0) - f(0.5)), (6 - 3 * sqrt(3)) / n), "écart (6-3√3)/n")
ecrit("C02", 6 - 3 * sqrt(3), "0.804")
ok(4.9 < 4 / (6 - 3 * sqrt(3)) < 5.1, "environ cinq fois")
for i in range(100):  # tangente au milieu : au-dessus de l'arc, aire = largeur × f(m)
    a, d = i / 200, 1 / 200
    m = a + d / 2
    p = -m / f(m)
    t = lambda x: f(m) + p * (x - m)
    ok(t(a) >= f(a) and t(a + d) >= f(a + d) and pres(d * (t(a) + t(a + d)) / 2, d * f(m)), "tangente")

# --- C03 : l'indice de Gini --------------------------------------------------------------------------------
for n in range(1, 30):
    ok(1 - 2 * F(1, n + 1) == F(n - 1, n + 1), "G de x^n")
ok(F(1, 3) == F(2 - 1, 2 + 1) and F(1, 2) == F(3 - 1, 3 + 1), "n = 2 et n = 3")
ok(pres(1 - 2 * integrale(lambda x: x**3, 0, 1), 0.5, 1e-8), "contrôle numérique n = 3")
ecrit("C03", 0.9**20, "0.12")
ok(round(100 * 0.9**20) == 12, "12 % et 88 %")
modele = lambda x: x * exp(x - 1)
ok(all(pres(derivee(lambda u: (u - 1) * exp(u - 1), x), modele(x), 1e-8) for x in (0.1, 0.5, 0.9)), "primitive")
ok(pres(integrale(modele, 0, 1), 1 / math.e, 1e-8), "intégrale 1/e")
ecrit("C03", 1 - 2 / math.e, "0.264", G)
D = [F(x) for x in "0 0.032 0.084 0.146 0.219 0.301 0.393 0.495 0.612 0.751 1".split()]
for d in ("md", "en"):
    for v in VERSIONS:
        lignes = re.findall(r"^ *\| \$([\d.]+)\$ \| \$([\d.]+)\$ \|$", lire(d, f"C03-{v}"), re.M)
        ok([(F(a), F(b)) for a, b in lignes] == [(F(i, 10), D[i]) for i in range(11)], f"tableau {d}/{v}")
pas = [b - a for a, b in zip(D, D[1:])]
ok(pas == sorted(pas), "données convexes")
ok(sum(D[1:-1]) == F("3.033"), "somme des neuf")
dit("C03", "3.033")
T10 = F(1, 10) * (F(1, 2) + sum(D[1:-1]))
ok(T10 == F("0.3533") and 1 - 2 * T10 == F("0.2934"), "10 trapèzes")
ecrit("C03", 1 - 2 * T10, "0.2934")
ecrit("C03", 1 - 2 * T10, "0.293")
T5 = F(1, 5) * (F(1, 2) + D[2] + D[4] + D[6] + D[8])
ok(F(1, 2) + D[2] + D[4] + D[6] + D[8] == F("1.808") and T5 == F("0.3616") and 2 * T5 == F("0.7232"), "5 trapèzes")
ecrit("C03", 1 - 2 * T5, "0.277")
ok(1 - 2 / math.e < 1 - 2 * T10 and 1 - 2 * T5 < 1 - 2 * T10, "modèle plus égalitaire ; 5 < 10")
for t in (F(0), F(2, 5), F(1)):
    for x, L in ((F(1, 2), F(3, 10)), (F(9, 10), F(3, 4))):
        ok(x - ((1 - t) * L + t * x) == (1 - t) * (x - L), "x - K(x)")
ok((1 - F(2, 5)) * F(1, 2) == F(3, 10), "t = 0.4")
# Redistribution contrôlée sur une petite population
R = [F(x) for x in (1, 2, 3, 6, 8)]
for t in (F(2, 5), F(1, 4)):
    R2 = [(1 - t) * x + t * sum(R) / 5 for x in R]
    ok(sum(R2) == sum(R) and R2 == sorted(R2), "total et ordre inchangés")
    ok(all(sum(R2[:j]) / sum(R) == (1 - t) * sum(R[:j]) / sum(R) + t * F(j, 5) for j in range(6)), "K(x)")
M = lambda x: x * x
N = lambda x: (x + 2 * x**3) / 3
ok(N(F(0)) == 0 and N(F(1)) == 1, "N(0), N(1)")
ok(pres(derivee(N, 0.3), (1 + 6 * 0.09) / 3, 1e-8), "N'")
ok(all(pres((N(x + 1e-3) - 2 * N(x) + N(x - 1e-3)) / 1e-6, 4 * x, 1e-6) for x in (0.2, 0.7)), "N''")
ok(F(1, 3) * (F(1, 2) + F(1, 2)) == F(1, 3) and pres(integrale(N, 0, 1), 1 / 3, 1e-8), "intégrale de N")
for i in range(11):
    x = F(i, 10)
    ok(N(x) - M(x) == x * (2 * x - 1) * (x - 1) / 3, "N - M")
    ok((N(x) - M(x) >= 0) if x <= F(1, 2) else (N(x) - M(x) <= 0), "signe de N - M")
for valeur, texte, vs in (
    (M(F(1, 5)), "4", VERSIONS),
    (N(F(1, 5)), "7.2", VERSIONS),
    (1 - M(F(9, 10)), "19", VERSIONS),
    (1 - N(F(9, 10)), "21.4", VERSIONS),
    (M(F(1, 2)), "25", G),
    (N(F(1, 2)), "25", G),
):
    ok(100 * valeur == F(texte), f"part {texte} %")
    ecrit("C03", 100 * valeur, texte, vs)
ok(N(F(9, 10)) - N(F(1, 5)) < M(F(9, 10)) - M(F(1, 5)), "le milieu a moins en C")

# --- C04 : le surplus --------------------------------------------------------------------------------------
maxi = (10, 8, 6, 4, 2)
ok([m - 4 for m in maxi if m >= 4] == [6, 4, 2, 0] and [m - 6 for m in maxi if m >= 6] == [4, 2, 0], "surplus")
d_ = lambda q: 12 / (q + 1)
ok(all(q * q + q - 12 == 0 for q in (3, -4)) and d_(3) == 3, "équilibre")
ok(all(q * q + 3 * q - 10 == 0 for q in (2, -5)) and d_(2) == 4 and d_(2) - 2 == 2, "taxe")
W = lambda q: 12 * ln(q + 1) - q * q / 2
conso = lambda q, p: 12 * ln(q + 1) - p * q
ok(pres(integrale(d_, 0, 3) - 9, conso(3, 3), 1e-7), "contrôle numérique")
ok(pres(integrale(lambda x: d_(x) - x, 0, 3), W(3), 1e-7), "W(3)")
ok(all(pres(derivee(W, q), (3 - q) * (q + 4) / (q + 1), 1e-7) for q in (0.5, 2, 5, 10)), "W'")
ok(max(range(0, 1101), key=lambda i: W(i / 100)) == 300, "maximum en 3")
ecrit("C04", conso(3, 3), "7.6355")
ecrit("C04", W(3), "12.1355", G)
ecrit("C04", conso(2, 2), "9.183")
ecrit("C04", conso(2, 4), "5.183")
ecrit("C04", W(3) - W(2), "0.952")
ok(pres(W(3) - W(2), 12 * ln(4 / 3) - 2.5) and pres(W(3) - W(2), integrale(lambda x: d_(x) - x, 2, 3), 1e-7), "perte")
for valeur, texte in (
    (conso(3, 3), "7636"),
    (9 - 4.5, "4500"),
    (W(3), "12136"),
    (conso(2, 2), "9183"),
    (2 * 2 - 2, "2000"),
    (conso(2, 2) - conso(3, 3), "1548"),
    (4.5 - 2, "2500"),
    (W(3) - W(2), "952"),
    (conso(2, 4), "5183"),
    (2 * 2, "4000"),
):
    ecrit("C04", 1000 * valeur, texte)
ok(pres(conso(2, 2) + 2, W(2)) and pres(conso(2, 4) + 2 + 4, W(2)), "même total : plafond et taxe")

print(f"OK : {n_ok} vérifications")
