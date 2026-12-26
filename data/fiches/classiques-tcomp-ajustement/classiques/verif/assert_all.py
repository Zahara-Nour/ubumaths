"""Vérification des résultats des corrigés — « Statistique à deux variables · Grands classiques » (Terminale complémentaires).

Chaque résultat est recalculé à partir des données telles que l'élève les lit (arrondies), puis le texte est LU dans les .md
(français et anglais) : nombres annoncés, tableaux, données des nuages, programmes extraits et exécutés.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tcomp-ajustement/classiques/verif/assert_all.py
"""

import contextlib
import io
import re
import textwrap
from collections import Counter
from decimal import Decimal
from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
CLES = [f"C0{i}" for i in range(1, 7)]
G, A = VERSIONS = ("guided", "autonomous")
SOL = ("sol", "sol-en")
ENONCES = ("md", "en")
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text().replace("\u00a0", " ")


def dit(cle, *extraits, dossiers=SOL, versions=VERSIONS):
    for d, v, e in product(dossiers, versions, extraits):
        ok(e in lire(d, f"{cle}-{v}"), f"{d}/{cle}-{v} ne contient pas « {e} »")


def arrondi(x, attendu, label):
    """`attendu` est bien l'arrondi de x : erreur d'au plus une demi-unité du dernier chiffre écrit."""
    a = Decimal(attendu)
    ok(abs(Decimal(float(x)) - a) <= Decimal(5).scaleb(a.as_tuple().exponent - 1), f"{label} : {float(x)} / {attendu}")


def environ(x, attendu, unite, label):
    """`attendu` est l'arrondi de x à l'unité indiquée (nombres entiers arrondis à la centaine, au millier…)."""
    ok(abs(float(x) - attendu) <= unite / 2, f"{label} : {float(x)} / {attendu}")


def ajuster(xs, ys):
    """Point moyen, pente, ordonnée à l'origine et r, en fractions exactes (sauf r)."""
    xs, ys = [F(x) for x in xs], [F(y) for y in ys]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    p = sum((x - mx) ** 2 for x in xs)
    q = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    r = sum((y - my) ** 2 for y in ys)
    a = q / p
    return mx, my, a, my - a * mx, float(q) / sqrt(p * r)


def nombre(cellule):
    m = re.fullmatch(r"\$(-?[\d.\\,]+)\$", cellule)
    return m[1].replace("\\,", "") if m else cellule


def tableaux(dossier, nom):
    """Tableaux markdown : liste de tableaux, lignes sans l'en-tête, cellules nettoyées."""
    res = []
    for bloc in re.findall(r"(?:^ *\|.*\n)+", lire(dossier, nom), re.M):
        lignes = [[nombre(c.strip()) for c in l.strip().strip("|").split("|")] for l in bloc.strip().splitlines()]
        res.append(lignes[2:])
    return res


def nuages(dossier, nom):
    res = []
    for bloc in re.findall(r"```nuage\n(.*?)```", lire(dossier, nom), re.S):
        c = dict(l.strip().split(": ", 1) for l in bloc.strip().splitlines())
        res.append((c["x"].split(" ; "), c["y"].split(" ; "), c))
    return res


def donnees(cle, xs, ys):
    """Les nuages des énoncés portent exactement les données, sans rien révéler."""
    vus = 0
    for d, v in product(ENONCES, VERSIONS):
        for x, y, c in nuages(d, f"{cle}-{v}"):
            ok((x, y) == (xs, ys), f"{d}/{cle}-{v} : données du nuage")
            ok(not {"ajustement", "indicateurs", "prévoir"} & set(c), f"{d}/{cle}-{v} : le nuage révèle une réponse")
            vus += 1
    ok(vus >= 2, f"{cle} : nuage d'énoncé")


# ------------------------------------------------------------------ C01 — Moore
ANNEES = "1971 1974 1978 1982 1985 1989 1993 1997 2000".split()
X1 = [str(int(a) - 1970) for a in ANNEES]
Y1 = "2.25 6 29 134 275 1180 3100 7500 42000".split()
Z1 = "0.81 1.79 3.37 4.90 5.62 7.07 8.04 8.92 10.65".split()
donnees("C01", X1, Y1)
for d, v in product(ENONCES, VERSIONS):
    ok(tableaux(d, f"C01-{v}")[0] == [list(l) for l in zip(ANNEES, X1, Y1)], "C01 : tableau des données")
for d, v in product(SOL, VERSIONS):
    ok(tableaux(d, f"C01-{v}")[0] == [list(l) for l in zip(X1, Y1, Z1)], "C01 : tableau de z")
    ok(nuages(d, f"C01-{v}")[0][:2] == (X1, Y1), "C01 : nuage du corrigé")
ok(64 * 2**10 == 65536, "C01 1")
dit("C01", r"64\times2^{10}=64\times1\,024=65\,536", versions=[G])
_, _, a, b, r = ajuster(X1, Y1)
arrondi(a, "881.4", "C01 pente"), arrondi(b, "-7587.8", "C01 ordonnée"), arrondi(r, "0.652", "C01 r")
ok(F("881.4") - F("7587.8") == F("-6706.4"), "C01 1971")
dit("C01", r"$y=881.4x-7\,587.8$", r"$r\approx0.652$", r"-6\,706.4")
for y, z in zip(Y1, Z1):
    arrondi(log(float(y)), z, "C01 z")
mx, my, a, b, r = ajuster(X1, Z1)
ok((sum(map(int, X1)), sum(map(F, Z1))) == (139, F("51.17")), "C01 sommes")
arrondi(mx, "15.44", "C01 G"), arrondi(my, "5.69", "C01 G")
arrondi(a, "0.325", "C01 pente z"), arrondi(b, "0.664", "C01 ordonnée z"), arrondi(r, "0.997", "C01 r z")
dit("C01", r"$(15.44\,;5.69)$", versions=[G])
dit("C01", "$z=0.325x+0.664$", r"$r\approx0.997$")
_, _, a, b, r = ajuster(X1, [log(float(y)) for y in Y1])  # valeurs affichées sous la figure (sans arrondir z)
arrondi(a, "0.325", "C01 figure"), arrondi(b, "0.664", "C01 figure"), arrondi(r, "0.997", "C01 figure")
arrondi(exp(0.664), "1.94", "C01 e^0.664"), arrondi(exp(0.325), "1.384", "C01 e^0.325")
arrondi(100 * (exp(0.325) - 1), "38", "C01 %"), arrondi(log(2) / 0.325, "2.13", "C01 doublement")
dit("C01", r"1.94\,e^{0.325x}", r"e^{0.325}\approx1.384", r"\dfrac{\ln(2)}{0.325}\approx2.13", "~38~")
modele = lambda x: exp(0.325 * x + 0.664)
ok(F("0.325") * 40 + F("0.664") == F("13.664") and F("0.325") * 54 + F("0.664") == F("18.214"), "C01 z 2010, 2024")
environ(modele(40), 859000, 1000, "C01 2010"), arrondi(modele(40) / 1e6, "0.86", "C01 2010")
environ(modele(54), 81300000, 100000, "C01 2024"), arrondi(modele(54) / 1e6, "81", "C01 2024")
ok(2.5 < modele(54) / 28e6 < 3, "C01 presque trois fois")
x28 = (log(28e6) - 0.664) / 0.325
arrondi(x28, "50.7", "C01 28 milliards"), arrondi(54 - x28, "3.3", "C01 retard"), ok(0.6 < x28 % 1 < 1, "C01 fin 2020")
dit("C01", r"e^{13.664}\approx859\,000", r"e^{18.214}\approx81\,300\,000", r"\approx50.7", "$54-50.7=3.3$", "~0.86~", "~81~")
xl = (log(1e11) - 0.664) / 0.325
arrondi(xl, "75.9", "C01 limite"), arrondi(1970 + xl, "2046", "C01 limite")
dit("C01", r"\dfrac{\ln(10^{11})-0.664}{0.325}\approx75.9", "2046")

# ------------------------------------------------------------------ C02 — Hubble
H = """0.032 170,0.034 290,0.214 -130,0.263 -70,0.275 -185,0.275 -220,0.45 200,0.5 290,0.5 270,0.63 200,0.8 300,0.9 -30,
0.9 650,0.9 150,0.9 500,1 920,1.1 450,1.1 500,1.4 500,1.7 960,2 500,2 850,2 800,2 1090"""
H = [p.split() for p in H.split(",")]
D2, V2 = [p[0] for p in H], [p[1] for p in H]
ok(len(H) == 24, "C02 : 24 galaxies")
donnees("C02", D2, V2)
for d, v in product(ENONCES, VERSIONS):
    t = tableaux(d, f"C02-{v}")[0]
    ok([l[2 * c : 2 * c + 2] for c in range(3) for l in t] == H, "C02 : tableau des données")
for d, v in product(SOL, VERSIONS):
    ok(nuages(d, f"C02-{v}")[0][:2] == (D2, V2), "C02 : nuage du corrigé")
approche = [float(a) for a, b in H if int(b) < 0]
ok(len(approche) == 5 and max(approche) < 1, "C02 : cinq galaxies proches")
mx, my, a, b, r = ajuster(D2, V2)
arrondi(mx, "0.911", "C02 G"), arrondi(my, "373", "C02 G")
arrondi(a, "454.2", "C02 pente"), arrondi(b, "-40.8", "C02 ordonnée"), arrondi(r, "0.790", "C02 r")
ok(F("454.2") * F("1.5") - F("40.8") == F("640.5"), "C02 1.5 Mpc")
dit("C02", r"$(0.911\,;373)$", versions=[G])
dit("C02", "$v=454.2d-40.8$", r"$r\approx0.790$", r"454.2\times1.5-40.8=640.5")
sdd = sum(F(a) ** 2 for a in D2)
sdv = sum(F(a) * int(b) for a, b in H)
arrondi(sdd, "29.518", "C02 d²"), arrondi(sdv, "12513.7", "C02 dv"), ok(sum(int(b) ** 2 for b in V2) == 6511425, "C02 v²")
ok(2 * F("12513.7") == F("25027.4"), "C02 2dv")
arrondi(F("25027.4") / (2 * F("29.518")), "424", "C02 H"), arrondi(sdv / sdd, "424", "C02 H exact")
S = lambda h: sum((int(b) - h * F(a)) ** 2 for a, b in H)
ok(S(423) > S(424) < S(425), "C02 : 424 est le meilleur entier")
dit("C02", r"29.518H^2-25\,027.4H", r"\dfrac{25\,027.4}{2\times29.518}\approx424", "$v=424d$")
environ(3.09e19 / 3.16e7, 9.78e11, 1e9, "C02 années")
arrondi(978 / 424, "2.3", "C02 âge 424"), arrondi(978 / 500, "1.96", "C02 âge 500")
arrondi(978 / 70 / 10, "1.40", "C02 âge 70"), arrondi(978 / 70, "14.0", "C02 âge 70"), arrondi(500 / 70, "7", "C02 k")
ok(978 / 424 < 4.5, "C02 : contradiction")
dit("C02", r"\approx9.78\times10^{11}", r"\approx2.3\times10^9", r"\approx1.96\times10^9", r"\dfrac{500}{70}\approx7", r"\approx1.40\times10^{10}", "~14.0~")
k = 7
_, _, _, _, rk = ajuster([k * F(a) for a in D2], V2)
ok(abs(rk - r) < 1e-12, "C02 : r ne change pas")
ok(k * sdv / (k * k * sdd) == sdv / sdd / k, "C02 : H divisé par k")

# ------------------------------------------------------------------ C03 — Zipf
RANGS = [10, 20, 50, 100, 200, 500, 1000, 2000]
APP = [1822, 1104, 445, 178, 78, 29, 14, 7]
T3 = "2.30 3.00 3.91 4.61 5.30 6.21 6.91 7.60".split()
Z3 = "7.51 7.01 6.10 5.18 4.36 3.37 2.64 1.95".split()
donnees("C03", list(map(str, RANGS)), list(map(str, APP)))
for d, v in product(ENONCES, VERSIONS):
    ok([(l[0], l[2]) for l in tableaux(d, f"C03-{v}")[0]] == [(str(a), str(b)) for a, b in zip(RANGS, APP)], "C03 : données")
for d in SOL:
    ok(tableaux(d, "C03-guided")[0] == [[str(a), str(b), str(a * b)] for a, b in zip(RANGS, APP)], "C03 : produits")
produits = [a * b for a, b in zip(RANGS, APP)]
ok((min(produits), max(produits), RANGS[-1] // RANGS[0]) == (14000, 22250, 200), "C03 : ordre des produits")
dit("C03", r"$14\,000$", r"$22\,250$", versions=[G])
for x, y, t, z in zip(RANGS, APP, T3, Z3):
    arrondi(log(x), t, "C03 t"), arrondi(log(y), z, "C03 z")
for d, v in product(SOL, VERSIONS):
    ok(tableaux(d, f"C03-{v}")[-1] == [[str(a), str(b), t, z] for a, b, t, z in zip(RANGS, APP, T3, Z3)], "C03 : t et z")
    ok(nuages(d, f"C03-{v}")[0][:2] == (T3, Z3), "C03 : nuage (t ; z)")
_, _, a, b, r = ajuster(T3, Z3)
arrondi(a, "-1.086", "C03 pente"), arrondi(b, "10.17", "C03 ordonnée"), arrondi(r, "-0.999", "C03 r")
dit("C03", "$z=-1.086t+10.17$", r"$r\approx-0.999$")
environ(exp(10.17), 26100, 100, "C03 e^10.17"), arrondi(2**-1.086, "0.47", "C03 rang double")
zipf = lambda x: 26100 / x**1.086
arrondi(zipf(300), "53", "C03 300"), arrondi(zipf(5000), "2.5", "C03 5000"), environ(zipf(5), 4550, 10, "C03 rang 5")
ok(zipf(1) == 26100 and 3.5 < 26100 / 6316 < 4.5, "C03 rang 1")
dit("C03", r"{300^{1.086}}\approx53", r"{5\,000^{1.086}}\approx2.5", r"\dfrac{1}{2^{1.086}}\approx0.47", r"$e^{10.17}\approx26\,100$")
dit("C03", r"{5^{1.086}}\approx4\,550", versions=[G])
environ(exp(10.17 / 1.086), 11700, 100, "C03 dernière apparition")
ok(14639 - 7212 + 1 == 7428 and 7428 <= 11700 <= 14639, "C03 : rangs des mots uniques")
dit("C03", r"x=e^t\approx11\,700", r"$7\,428$", r"$14\,639$")

# ------------------------------------------------------------------ C04 — Galton
X4 = "163.8 166.4 168.9 171.5 174.0 176.5 179.1 181.6 184.2".split()
Y4 = "166.1 169.4 170.3 171.7 172.8 174.5 176.8 178.0 182.6".split()
donnees("C04", X4, Y4)
for d, v in product(ENONCES, VERSIONS):
    ok(tableaux(d, f"C04-{v}")[0] == [list(l) for l in zip(X4, Y4)], "C04 : tableau")
ok(sorted(Y4) == Y4 and [F(y) > F(x) for x, y in zip(X4, Y4)] == [True] * 4 + [False] * 5, "C04 : lecture")
mx, my, a, b, r = ajuster(X4, Y4)
ok(mx == 174, "C04 G"), arrondi(my, "173.6", "C04 G")
arrondi(a, "0.705", "C04 pente"), arrondi(b, "50.8", "C04 ordonnée"), arrondi(r, "0.98", "C04 r")
dit("C04", r"$(174.0\,;173.6)$", versions=[G])
dit("C04", "$y=0.705x+50.8$", r"$r\approx0.98$")
ok(1 - F("0.646") == F("0.354"), "C04 0.354"), arrondi(60.8 / 0.354, "171.8", "C04 taille fixe")
arrondi(0.646 * 171.8 + 60.8, "171.8", "C04 : 171.8 est presque fixe")
ok(F("0.646") * 185 + F("60.8") == F("180.31") and F("0.326") * 185 + F("117.2") == F("177.51"), "C04 185 cm")
arrondi(10 * 0.646**5, "1.1", "C04 cinq générations"), arrondi(0.646 * 10, "6.46", "C04 pente")
arrondi(0.646 * 0.326, "0.211", "C04 produit"), arrondi(0.459**2, "0.211", "C04 r²")
dit("C04", r"\dfrac{60.8}{0.354}\approx171.8", r"0.646\times185+60.8=180.31", r"0.326\times185+117.2=177.51", r"10\times0.646^5\approx1.1")
dit("C04", r"0.646\times0.326\approx0.211", r"0.459^2\approx0.211", versions=[G])

# ------------------------------------------------------------------ C05 — cigognes
P5 = """29 100 83,84 300 87,31 1 118,111 5000 117,43 9 59,544 140 774,357 3300 901,132 2500 106,42 4 188,93 5000 124,301 5 551,
313 30000 610,92 1500 120,238 5000 367,505 8000 439,41 150 82,779 25000 1576"""
P5 = [p.split() for p in P5.split(",")]
S5, X5, Y5 = map(list, zip(*P5))
ok(len(P5) == 17, "C05 : 17 pays")
donnees("C05", X5, Y5)
for d, v in product(ENONCES, VERSIONS):
    ok([l[1:] for l in tableaux(d, f"C05-{v}")[0]] == P5, "C05 : tableau")
_, _, a, b, r = ajuster(X5, Y5)
arrondi(a, "0.0288", "C05 pente"), arrondi(b, "225.0", "C05 ordonnée"), arrondi(r, "0.62", "C05 r")
dit("C05", "$y=0.0288x+225.0$", r"$r\approx0.62$", r"0.0288\times4+225\approx225.1", r"0.0288\times5+225\approx225.1")
ok(F("0.0288") * 1000 == F("28.8"), "C05 1000 couples")
dit("C05", r"$0.0288\times1\,000=28.8$", r"$28\,800$", versions=[G])
arrondi(0.0288 * 4 + 225, "225.1", "C05 Pays-Bas"), arrondi(0.0288 * 5 + 225, "225.1", "C05 Italie")
reste = [p for i, p in enumerate(P5) if i not in (11, 16)]
_, _, a, _, r = ajuster([p[1] for p in reste], [p[2] for p in reste])
ok(len(reste) == 15, "C05 : 15 pays"), arrondi(a, "0.0172", "C05 pente à 15"), arrondi(r, "0.16", "C05 r à 15")
dit("C05", "~0.0172~", versions=[G]), dit("C05", r"$r\approx0.16$", r"$r\approx0.92$", r"$r\approx0.58$")
_, _, a, b, r = ajuster(S5, Y5)
arrondi(a, "1.72", "C05 pente surface"), arrondi(b, "-7.9", "C05 ordonnée surface"), arrondi(r, "0.92", "C05 r(s ; y)")
arrondi(ajuster(S5, X5)[4], "0.58", "C05 r(s ; x)"), dit("C05", "$y=1.72s-7.9$", versions=[G])
xs, ys = [F(x) / F(s) for s, x, _ in P5], [F(y) / F(s) for s, _, y in P5]
arrondi(ajuster(xs, ys)[4], "-0.25", "C05 r pour 1 000 km²"), dit("C05", r"$r\approx-0.25$", dossiers=ENONCES)
rang = {"Pays-Bas": 8, "Netherlands": 8, "Hongrie": 9, "Hungary": 9, "Pologne": 11, "Poland": 11, "Turquie": 16, "Turkey": 16}
for (d, v), n in zip(product(SOL, VERSIONS), (4, 2, 4, 2)):
    t = tableaux(d, f"C05-{v}")[0]
    ok(len(t) == n, "C05 : lignes du tableau")
    for pays, c, y in t:
        arrondi(xs[rang[pays]], c, f"C05 couples {pays}"), arrondi(ys[rang[pays]], y, f"C05 naissances {pays}")
quatre = [8, 9, 11, 16]
ok(min(quatre, key=lambda i: xs[i]) == 8 == max(quatre, key=lambda i: ys[i]), "C05 : Pays-Bas extrêmes parmi les quatre")

# ------------------------------------------------------------------ C06 — moindres carrés
X6, Y6 = [1, 2, 3, 4], [2, 5, 6, 11]
donnees("C06", list(map(str, X6)), list(map(str, Y6)))
ecarts = lambda a, b: [y - (F(a) * x + F(b)) for x, y in zip(X6, Y6)]
carres = lambda a, b: sum(e * e for e in ecarts(a, b))
ok(ecarts(3, -1) == [0, 0, -2, 0] and carres(3, -1) == 4, "C06 D1")
ok(ecarts("2.8", -1) == [F("0.2"), F("0.4"), F("-1.4"), F("0.8")] and carres("2.8", -1) == F("2.8"), "C06 D2")
ok([F("2.8") * x - 1 for x in X6] == [F("1.8"), F("4.6"), F("7.4"), F("10.2")], "C06 : ordonnées sur D2")
ok(ecarts(0, 6) == [-4, -1, 0, 5] and sum(ecarts(0, 6)) == 0 == sum(ecarts("2.8", -1)) and sum(ecarts(3, -1)) == -2, "C06 sommes")
ok(sum(map(abs, ecarts(3, -1))) == 2 and sum(map(abs, ecarts("2.8", -1))) == F("2.8"), "C06 distances")
mx, my, a, b, r = ajuster(X6, Y6)
ok((mx, my, a, b) == (F("2.5"), 6, F("2.8"), -1), "C06 droite"), arrondi(r, "0.966", "C06 r"), arrondi(14 / sqrt(210), "0.966", "C06 r")
Xc, Yc = [x - mx for x in X6], [y - my for y in Y6]
P, Q, R = sum(x * x for x in Xc), sum(x * y for x, y in zip(Xc, Yc)), sum(y * y for y in Yc)
ok((P, Q, R) == (5, 14, 42) and R * (1 - Q * Q / (P * R)) == F("2.8") == 42 * (1 - F(196, 210)), "C06 P, Q, R")
for t in (F(-3), F(0), F(1, 3), F(2), F("2.8")):  # identités polynomiales, vérifiées en plus de points que le degré
    u = [y - t * x for x, y in zip(X6, Y6)]
    m = sum(u) / 4
    ok(m == 6 - F("2.5") * t and sum(u) == 24 - 10 * t, "C06 hauteur")
    ok(carres(t, 6 - F("2.5") * t) == 5 * t * t - 28 * t + 42 == P * t * t - 2 * Q * t + R, "C06 T(a)")
    for h in (F(-2), F(0), F(5, 7), F(4)):
        ok(sum((v - h) ** 2 for v in u) == 4 * h * h - 8 * m * h + sum(v * v for v in u), "C06 trinôme en b")
ok(5 * F("2.8") ** 2 == F("39.2") and 28 * F("2.8") == F("78.4"), "C06 T(2.8)")
for (d, v), i in product(product(SOL, VERSIONS), range(4)):
    x, y = Xc[i], Yc[i]
    ok([F(c) for c in tableaux(d, f"C06-{v}")[0][i]] == [i + 1, x, y, x * x, x * y, y * y], "C06 : tableau")
    ok(nuages(d, f"C06-{v}")[0][:2] == (list(map(str, X6)), list(map(str, Y6))), "C06 : nuage du corrigé")
dit("C06", r"\approx0.966", r"\dfrac{196}{210}\right)=2.8", "$y=2.8x-1$", "$y=8.8x-11$", r"R(1-r^2)")
dit("C06", "$T(a)=5a^2-28a+42$", "T(2.8)=39.2-78.4+42=2.8", r"4b^2-8mb+", versions=[G])
mx, my, a, b, _ = ajuster(X6, [2, 5, 6, 31])
Yd = [y - my for y in (2, 5, 6, 31)]
ok((my, a, b) == (11, F("8.8"), -11) and Yd == [-9, -6, -5, 20], "C06 point aberrant")
ok([x * y for x, y in zip(Xc, Yd)] == [F("13.5"), 3, F("-2.5"), 30] and a > 3 * F("2.8"), "C06 Q = 44")
dit("C06", "Q=13.5+3-2.5+30=44", r"a=\dfrac{44}{5}=8.8", r"b=11-2.5\times8.8=-11", versions=[A])
for d, e in zip(SOL, ENONCES):  # programme du corrigé exécuté ; l'énoncé est le même, à trous
    code = lambda t: textwrap.dedent(re.search(r"```python\n(.*?)```", t, re.S)[1])
    prog, trous = code(lire(d, "C06-guided")), code(lire(e, "C06-guided"))
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(prog, {})
    lignes = sortie.getvalue().split("\n")
    ok(lignes[:2] == ["(2.8, -1.0)", "(8.8, -11.0)"], f"C06 : affichage {lignes}")
    dit("C06", f"`{lignes[0]}`", f"`{lignes[1]}`", dossiers=[d], versions=[G])
    motif = re.escape(trous.strip()).replace(re.escape("........."), ".+")
    ok(trous.count(".........") == 3 and re.match(motif, prog), "C06 : programme à trous")

# ------------------------------------------------------------------ Forme : français = anglais, longueur, interdits
def nombres(texte):
    """Nombres et formules du texte, sans les blocs de code, les titres de figures ni les mots."""
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    texte = re.sub(r"values of ~[xy]~ are not all equal", "", texte)  # « abscisses », « ordonnées » en français
    return Counter(re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~|\b\d{4}(?=s?\b)", texte, re.S))


for c, v, (f, e) in product(CLES, VERSIONS, (ENONCES, SOL)):
    a, b = nombres(lire(f, f"{c}-{v}")), nombres(lire(e, f"{c}-{v}"))
    ok(a == b, f"{c}-{v} {f}/{e} : {dict(a - b)} / {dict(b - a)}")
    q = lambda d: re.findall(r"^(?:\d\.|   [a-h]\.)", lire(d, f"{c}-{v}"), re.M)
    ok(q(f) == q(e) and q("md") == q("sol"), f"{c}-{v} : mêmes questions")
for c, d in product(CLES, ENONCES):
    lignes = lire(d, f"{c}-guided").splitlines()
    questions = [i for i, l in enumerate(lignes) if re.match(r"\d\.", l)]
    sous = 0
    for i, j in zip(questions, questions[1:] + [len(lignes)]):
        sous += max(1, sum(bool(re.match(r"   [a-h]\.", l)) for l in lignes[i:j]))
    ok(len(questions) <= 6 and sous <= 14, f"{d}/{c}-guided : {len(questions)} questions, {sous} sous-questions")
    n = len(re.findall(r"^\d\.", lire(d, f"{c}-autonomous"), re.M))
    ok(3 <= n <= 5, f"{d}/{c}-autonomous : {n} questions")
for d, c, v in product(ENONCES + SOL, CLES, VERSIONS):
    t = lire(d, f"{c}-{v}")
    for mot in ("Σ", r"\sum", r"\quad", r"\boxed", "covarian", "p-val", "0{,}"):
        ok(mot not in t, f"{d}/{c}-{v} : « {mot} »")

print(f"{n_ok} assertions passées")
