"""Vérification des résultats des corrigés — « Équations différentielles · Grands classiques » (Terminale complémentaires).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Aucun programme
Python dans cette fiche. Polynômes : listes de Fraction, coefficient de t^i au rang i.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tcomp-primitives/classiques/verif/assert_all.py
"""

import json
import math
import re
from collections import Counter
from fractions import Fraction as F
from itertools import zip_longest
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
NOMS = [f"{c}-{v}" for c in ("C01", "C02") for v in ("guided", "autonomous")]
n = 0
exp, ln = math.exp, math.log


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def proche(valeur, ecrit):
    """La valeur s'arrondit bien au nombre écrit (texte : ses décimales donnent la précision)."""
    dec = len(ecrit.split(".")[1]) if "." in ecrit else 0
    return abs(float(valeur) - float(ecrit)) < 0.5 * 10**-dec


def egal(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1, abs(a), abs(b))


def derivee(f, x, e=1e-5):
    return (f(x + e) - f(x - e)) / (2 * e)


def verifie(fp, f, xs):
    """fp est la dérivée de f aux points xs (quotient symétrique)."""
    return all(abs(derivee(f, x) - fp(x)) < 1e-5 for x in xs)


def poly(*c):
    c = [F(x) for x in c]
    while c and c[-1] == 0:
        c.pop()
    return c


def plus(p, q, k=1):
    return poly(*(a + k * b for a, b in zip_longest(p, q, fillvalue=F(0))))


def fois(p, q):
    r = [F(0)] * (len(p) + len(q))
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return poly(*r)


def der(p):
    return poly(*(i * c for i, c in enumerate(p) if i))


def val(p, x):
    return sum((c * F(x) ** i for i, c in enumerate(p)), F(0))


# ── fichiers : présence, déclarations, concordance FR / EN ──────────────────
plan = json.loads((DIR / "plan.json").read_text())
ok([e["key"] for e in plan["exercises"]] == ["C01", "C02"], "plan : clés")
ok(all((DIR / d / f"{x}.md").exists() for d in DOSSIERS for x in NOMS), "16 fichiers")
generic = dict(l.split(": ") for l in (DIR / "generic.txt").read_text().split("\n") if l)
ok(generic == {"C01": "L,T,R,B", "C02": "v,d,f,z,w,Q,u,p,g,h"}, "generic.txt")


def maths(t):
    """Formules du texte, sans les blocs courbe ni les mots des \\text{…}."""
    t = re.sub(r"```courbe.*?```", "", t, flags=re.S)
    t = re.sub(r"\\text\{[^}]*\}", "", t)
    return Counter(re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", t, flags=re.S))


def courbes(t):
    """Lignes des blocs courbe, sans la description ni les titres des axes (traduits)."""
    lignes = "\n".join(re.findall(r"```courbe(.*?)```", t, flags=re.S)).split("\n")
    return [l.strip() for l in lignes if not l.strip().startswith(("description", "axes"))]


for fr, en in (("md", "en"), ("sol", "sol-en")):
    for x in NOMS:
        a, b = lire(fr, x), lire(en, x)
        ok(maths(a) == maths(b), f"{x} {fr}/{en} : {maths(a) - maths(b)} | {maths(b) - maths(a)}")
        ok(courbes(a) == courbes(b), f"{x} {fr}/{en} : mêmes courbes")
        struct = r"^(?:   )?(?:\d|[a-e])\."
        ok(re.findall(struct, a, re.M) == re.findall(struct, b, re.M), f"{x} {fr}/{en} : mêmes questions")
tout = {(d, x): lire(d, x) for d in DOSSIERS for x in NOMS}
ok(not any("```" in tout[d, x] for d in ("md", "en") for x in NOMS), "aucune figure dans les énoncés")
ok(all(tout[d, x].count("```courbe") == 2 == tout[d, x].count("description:") for d in ("sol", "sol-en") for x in NOMS), "deux figures par corrigé")
ok(not any(re.search(r"\\quad|\\boxed|\\phantom|\\varphi|\\varepsilon|\\int\b", t) for t in tout.values()), "commandes interdites")
ok(not any(re.search(r"intégrale|integral|récurrence|induction|\d,\d", t, re.I) for t in tout.values()), "mots interdits, décimaux au point")

XS = (0.5, 1, 3, 7, 20)

# ── C01 couches et lac clair ────────────────────────────────────────────────
ok(F(1, 10) * 1 == F(10, 100) and 1 - F(1, 10) == F(9, 10), "C01 couche de 1 m : 10 %")
ok(F(1, 10) * F(1, 2) == F(5, 100) and 10 / F(1, 2) == 20, "C01 couche de 0.5 m : 5 %, 20 couches")
ok(F(1, 10) * F(1, 10) == F(1, 100) and 10 / F(1, 10) == 100, "C01 couche de 0.1 m : 1 %, 100 couches")
couches = [100 * 0.9**10, 100 * 0.95**20, 100 * 0.99**100]
ok(proche(couches[0], "34.87"), "C01 34.87")
ok(proche(couches[1], "35.85"), "C01 35.85")
ok(proche(couches[2], "36.60"), "C01 36.60")
ok(couches[2] - couches[1] < couches[1] - couches[0], "C01 le résultat change de moins en moins")
L = lambda x: 100 * exp(-0.1 * x)
ok(L(0) == 100 and verifie(lambda x: -0.1 * L(x), L, XS), "C01 L' = -0.1 L, L(0) = 100")
ok(verifie(lambda x: -10 * exp(-0.1 * x), L, XS), "C01 L'(x) = -10 e^(-0.1x)")
ok(egal(L(10), 100 / math.e) and proche(L(10), "36.79"), "C01 L(10)")
ok(couches[0] < couches[1] < couches[2] < L(10), "C01 les couches approchent L(10) par défaut")
ok(0 < L(500) < 1e-19, "C01 limite 0, jamais nulle")
a = 10 * ln(2)
ok(egal(L(a), 50) and proche(a, "6.93"), "C01 moitié")
ok(all(egal(L(x + a), L(x) / 2) for x in XS), "C01 L(x + a) = L(x)/2")
ok(egal(L(2 * a), 25) and proche(2 * a, "13.86"), "C01 25 % à 2a")

# ── C01 algues, Secchi ──────────────────────────────────────────────────────
lim = 10 * ln(100)
ok(egal(L(lim), 1) and proche(lim, "46.05") and proche(lim, "46"), "C01 1 % dans le lac clair")
ok(all(egal(100 * exp(-k * ln(100) / k), 1) for k in (0.02, 0.1, 0.35, 0.85)), "C01 limite ln(100)/k")
ok(proche(ln(100) / 1.7, "2.7"), "C01 2.7 s")
ok(all(egal(ln(100) / (1.7 / s), ln(100) / 1.7 * s) for s in (1, 2, 9)), "C01 limite en fonction de s")
ok(all(egal(100 * exp(-(1.7 / s) * s), 100 * exp(-1.7)) for s in (1, 2, 9)) and proche(100 * exp(-1.7), "18.3"), "C01 18.3 %")
ok(F(17, 10) / 2 == F(85, 100) and proche(ln(100) / 0.85, "5.42") and egal(2 * ln(100) / 1.7, ln(100) / 0.85), "C01 étang")

# ── C01 couche trouble ──────────────────────────────────────────────────────
T1 = lambda x: 100 * exp(-0.5 * x)
T2 = lambda x: 100 * exp(-1.2 - 0.1 * x)
ok(T1(0) == 100 and verifie(lambda x: -0.5 * T1(x), T1, (0.5, 1, 2)), "C01 T sur [0 ; 3]")
ok(egal(T1(3), 100 * exp(-1.5)) and proche(T1(3), "22.3") and T1(3) < 25, "C01 T(3), plus des trois quarts absorbés")
ok(egal(T2(3), T1(3)) and F(-15, 10) + F(3, 10) == F(-12, 10), "C01 raccord en 3, C = 100 e^(-1.2)")
ok(verifie(lambda x: -0.1 * T2(x), T2, (4, 10, 30)), "C01 T' = -0.1 T après 3 m")
ok(egal(T2(lim - 12), 1) and proche(lim - 12, "34.05"), "C01 limite après l'orage")
ok(F(5, 10) * 3 == F(15, 10) == F(1, 10) * 15 and 15 - 3 == 12, "C01 3 m troubles = 15 m clairs")
ok(all(egal(T2(x), L(x + 12)) for x in XS), "C01 courbe de L décalée de 12")
ok(all(T1(x) < L(x) for x in (0.5, 1, 3)) and all(T2(x) < L(x) for x in (3, 20, 50)), "C01 T sous L")

# ── C01 couleurs ────────────────────────────────────────────────────────────
R = lambda x: 100 * exp(-0.35 * x)
B = lambda x: 100 * exp(-0.02 * x)
ok(proche(R(5), "17.4") and proche(B(5), "90.5"), "C01 à 5 m")
ok(proche(R(20), "0.09") and R(20) < 0.1 and egal(R(20), 100 * exp(-7)), "C01 rouge à 20 m")
ok(proche(B(20), "67.0") and abs(B(20) / 100 - 2 / 3) < 0.01, "C01 bleu à 20 m, deux tiers")
ok(F(35, 100) - F(2, 100) == F(33, 100) and all(egal(B(x) / R(x), exp(0.33 * x)) for x in XS), "C01 B/R")
x100 = ln(100) / 0.33
ok(egal(B(x100) / R(x100), 100) and proche(x100, "13.96"), "C01 B/R = 100")
ok(F(35, 100) * 2 == F(7, 10) and proche(exp(-0.7), "0.497") and proche(100 * exp(-0.7), "49.7"), "C01 lampe")
ok(proche(B(25), "61") and R(15) < 1, "C01 description de la figure")

# ── C02 la bonne loi ────────────────────────────────────────────────────────
v, d = poly(0, F(98, 10)), poly(0, 0, F(49, 10))
ok(der(v) == poly(F(98, 10)) and val(v, 0) == 0, "C02 v")
ok(der(d) == v and val(d, 0) == 0, "C02 d")
ok(fois(poly(0, F(1, 2)), v) == d, "C02 règle de Galilée")
ok(val(v, 3) == F(294, 10) and val(d, 3) == F(441, 10) == 3 * F(147, 10), "C02 T = 3")

# ── C02 la fausse piste ─────────────────────────────────────────────────────
f = lambda t: 0.01 * exp(2 * t)
ok(f(0) == 0.01 and verifie(lambda t: 2 * f(t), f, (0.1, 1, 2)), "C02 f' = 2f, f(0) = 0.01")
t1 = ln(100) / 2
ok(egal(f(t1), 1) and proche(t1, "2.30"), "C02 1 m")
ok(egal(f(ln(100)), 100) and egal(ln(10000) / 2, ln(100)) and egal(ln(100) - t1, t1), "C02 de 1 m à 100 m, même durée")
ok((100 - 1) / (1 - F(1, 100)) == 100 and 1 - F(1, 100) == F(99, 100), "C02 distance 100 fois plus grande")
ok(egal(4.9 * math.sqrt(1 / 4.9) ** 2, 1) and proche(math.sqrt(1 / 4.9), "0.45"), "C02 1 m en 0.45 s")

# ── C02 la pierre lancée ────────────────────────────────────────────────────
w, z = poly(F(245, 10), F(-98, 10)), poly(F(294, 10), F(245, 10), F(-49, 10))
ok(der(w) == poly(F(-98, 10)) and val(w, 0) == F(245, 10), "C02 w")
ok(der(z) == w and val(z, 0) == F(294, 10), "C02 z")
ok(F(245, 98) == F(5, 2) and val(w, F(5, 2)) == 0 and val(w, 2) > 0 > val(w, 3), "C02 sommet à 2.5 s")
ok(val(z, F(5, 2)) == F(60025, 1000) == F(-30625, 1000) + F(6125, 100) + F(294, 10), "C02 hauteur maximale")
ok(fois(poly(F(-49, 10)), poly(-6, -5, 1)) == z, "C02 factorisation par -4.9")
ok(25 + 24 == 49 == 7**2 and val(z, 6) == 0 == val(z, -1), "C02 racines -1 et 6")
ok(val(w, 6) == F(-343, 10) and F(98, 10) * 6 == F(588, 10), "C02 w(6)")
ok(F(343, 10) * F(36, 10) == F(12348, 100) and proche(123.48, "123"), "C02 123 km/h")
q = lambda w, z: plus(fois(w, w), fois(poly(F(196, 10)), z))
Q0 = F(117649, 100)
ok(q(w, z) == [Q0], "C02 Q constante")
ok(F(245, 10) ** 2 == F(60025, 100) and F(196, 10) * F(294, 10) == F(57624, 100), "C02 termes de Q(0)")
ok(F(60025, 100) + F(57624, 100) == Q0 == F(343, 10) ** 2, "C02 Q = 34.3^2")
wb, zb = poly(F(-245, 10), F(-98, 10)), poly(F(294, 10), F(-245, 10), F(-49, 10))
ok(der(zb) == wb and der(wb) == der(w) and q(wb, zb) == [Q0], "C02 vers le bas : même constante")
ok(val(wb, 1) == F(-343, 10) and val(zb, 1) == 0, "C02 vers le bas : 1 s, 34.3 m/s")
ok(val(z, 5) == F(294, 10) and val(w, 5) == F(-245, 10) and 6 - 5 == 1, "C02 repasse à la falaise à 5 s")

# ── C02 freiner ─────────────────────────────────────────────────────────────
for u0 in (14, 20, 28, F(37, 3)):
    u, p = poly(u0, -7), poly(0, u0, F(-7, 2))
    ok(der(u) == poly(-7) and der(p) == u and val(u, 0) == u0 and val(p, 0) == 0, f"C02 u et p, u0 = {u0}")
    ok(val(u, F(u0) / 7) == 0 and val(p, F(u0) / 7) == F(u0) ** 2 / 14, f"C02 arrêt, u0 = {u0}")
    ok(plus(fois(u, u), fois(poly(14), p)) == poly(F(u0) ** 2), f"C02 u^2 + 14p constant, u0 = {u0}")
ok(F(14, 7) == 2 and F(14**2, 14) == 14 and 14 * F(36, 10) == F(504, 10), "C02 14 m/s")
ok(F(28, 7) == 4 and F(28**2, 14) == 56 == 4 * 14 and 28 * F(36, 10) == F(1008, 10), "C02 28 m/s, distance × 4")
ok(400 - 14 * 14 == 204 and proche(math.sqrt(204), "14.3"), "C02 racine de 204")
ok(proche(math.sqrt(204) * 3.6, "51.4") and proche(math.sqrt(204) * 3.6, "51"), "C02 51 km/h")
ok(20 * F(36, 10) == 72 and math.sqrt(204) > 14, "C02 72 km/h ; plus vite que 14 m/s")

# ── C02 la voiture qui démarre ──────────────────────────────────────────────
g = lambda t: 30 - 30 * exp(-0.2 * t)
h = lambda t: 30 * t + 150 * exp(-0.2 * t) - 150
ok(g(0) == 0 and verifie(lambda t: 6 * exp(-0.2 * t), g, XS), "C02 g")
ok(verifie(lambda t: exp(-0.2 * t), lambda t: -5 * exp(-0.2 * t), XS), "C02 primitive de e^(-0.2t)")
ok(h(0) == 0 and verifie(g, h, XS), "C02 h")
ok(all(g(t) < 30 for t in XS) and egal(g(200), 30) and 30 * F(36, 10) == 108, "C02 limite 30 m/s = 108 km/h")
ok(proche(g(10), "25.9"), "C02 g(10)")
ok(egal(h(10), 150 + 150 * exp(-2)) and proche(h(10), "170.3") and proche(h(10), "170"), "C02 h(10)")
ok(der(poly(0, 0, 3)) == poly(0, 6) and 6 * 10 == 60 and 3 * 10**2 == 300 and 60 * F(36, 10) == 216, "C02 accélération constante")
ok(F(9, 10) * 30 == 27 and egal(g(5 * ln(10)), 27) and proche(5 * ln(10), "11.5"), "C02 90 % de la limite")
ok(all(egal(-0.2 * g(t) + 6, 6 * exp(-0.2 * t)) for t in XS), "C02 g solution de y' = -0.2y + 6")
ok(F(-2, 10) * 30 + 6 == 0, "C02 solution constante 30")

print(f"OK : {n} assertions")
