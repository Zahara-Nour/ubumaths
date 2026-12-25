"""Vérification des résultats des corrigés — « Convexité · Grands classiques » (Terminale complémentaires).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Aucun programme
Python dans cette fiche. Polynômes : listes de Fraction, coefficient de x^i au rang i.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tcomp-convexite/classiques/verif/assert_all.py
"""

import json
import math
import re
from fractions import Fraction as F
from itertools import zip_longest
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


def proche(valeur, ecrit):
    """La valeur s'arrondit bien au nombre écrit (texte : ses décimales donnent la précision)."""
    dec = len(ecrit.split(".")[1]) if "." in ecrit else 0
    return abs(float(valeur) - float(ecrit)) < 0.5 * 10**-dec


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
    return sum((c * x**i for i, c in enumerate(p)), F(0))


# ── Fichiers : FR et EN au complet, même numérotation, mêmes formules, mots interdits ──
cles = [e["key"] for e in json.loads((DIR / "plan.json").read_text())["exercises"]]
ok(cles == ["C01", "C02"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
QUESTION = re.compile(r"^(\d\.|   [a-e]\.)", re.M)
INTERDIT = r"\\ln|\\log|\bln\b|logarith|\\int|int[ée]gral|\baires?\b|\bareas?\b|\bgini\b|jensen|p[ée]tersbourg.{0,3}paradox|\\quad|\\qquad|\\phantom|\\boxed|\\varphi|\\varepsilon|binomial"


def formules(t):
    """Formules et blocs, dans l'ordre, sans la description ni les mots de liaison (et, and)."""
    t = re.sub(r"description:.*", "", t)
    t = re.sub(r"~[xy]~-(coordinates?|axis|intercept)", "", t)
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
        existants, courant = set(), ""
        for x in QUESTION.findall(t):
            courant = x[0] if x[0] != " " else courant
            existants.add((courant, "" if x[0] != " " else x.strip()[0]))
        for q, s in re.findall(r"question (\d)\)(?: ([a-e])\))?", t):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")

# ── C01 données de l'Insee ──────────────────────────────────────────────────
V = [9960, 15890, 19400, 22430, 25310, 28290, 31670, 36040, 43010, 76970]
for d in DOSSIERS[::2]:
    for v in ("guided", "autonomous"):
        ligne = re.findall(r"^\| \d+(?:er|e|st|nd|rd|th) \| \$(\d+)\\,(\d+)\$ \|$", lire(d, f"C01-{v}"), re.M)
        ok([int(a + b) for a, b in ligne] == V, f"C01 tableau {d}/{v}")
S = sum(V)
ok(S == 308970, "C01 somme")
ok(F(S, 10) == 30897, "C01 moyenne")
ok(V == sorted(V), "C01 rangés")
cumul = [sum(V[:k]) for k in range(11)]
for k, c in ((2, 25850), (4, 67680), (5, 92990), (6, 121280), (8, 188990), (9, 232000)):
    ok(cumul[k] == c, f"C01 somme cumulée {k}")
ecrits = ["0", "0.032", "0.084", "0.146", "0.219", "0.301", "0.393", "0.495", "0.612", "0.751", "1"]
for k, y in enumerate(ecrits):
    ok(proche(F(cumul[k], S), y), f"C01 part cumulée {k}")
ok(proche(F(100 * cumul[5], S), "30.1") and proche(F(100 * cumul[9], S), "75.1"), "C01 parts en %")
ok(proche(F(100 * V[9], S), "24.9") and round(100 - 75.1, 1) == 24.9, "C01 dixième le plus aisé")
pentes = [F(cumul[k + 1] - cumul[k], S) / F(1, 10) for k in range(10)]
ok(all(p == F(v, 30897) for p, v in zip(pentes, V)), "C01 pente = quotient")
ok(proche(pentes[0], "0.32") and proche(pentes[9], "2.49"), "C01 pentes extrêmes")
ok(all(a < b for a, b in zip(pentes, pentes[1:])), "C01 pentes croissantes")
ok([k + 1 for k, p in enumerate(pentes) if p > 1][0] == 7 and V[5] < 30897 < V[6], "C01 7e dixième")

# ── C01 modèle L ────────────────────────────────────────────────────────────
L = lambda x: x * math.exp(x - 1)
L1 = lambda x: (1 + x) * math.exp(x - 1)
L2 = lambda x: (2 + x) * math.exp(x - 1)
grille = [i / 200 for i in range(201)]
ok(L(0) == 0 and L(1) == 1, "C01 L(0), L(1)")
eps = 1e-5
ok(all(abs((L(x + eps) - L(x - eps)) / (2 * eps) - L1(x)) < 1e-8 for x in grille), "C01 L'")
ok(all(abs((L1(x + eps) - L1(x - eps)) / (2 * eps) - L2(x)) < 1e-8 for x in grille), "C01 L''")
ok(all(L1(x) > 0 and L2(x) > 0 for x in grille), "C01 croissante et convexe")
ok(all(L(x) <= x for x in grille), "C01 L(x) <= x")
for x, y in ((0.2, "0.090"), (0.4, "0.220"), (0.5, "0.303"), (0.6, "0.402"), (0.8, "0.655"), (0.9, "0.814")):
    ok(proche(L(x), y), f"C01 L({x})")
ok(all(abs(L(k / 10) - cumul[k] / S) < 0.01 for k in range(7)), "C01 écart < 0.01 jusqu'à 0.6")
ok(all(L(k / 10) - cumul[k] / S > 0.01 for k in (7, 8, 9)), "C01 écart ensuite")
ok(proche(100 * (1 - L(0.9)), "18.6"), "C01 18.6 %")
ok(proche(L1(0), "0.37") and abs(L1(0) - math.exp(-1)) < 1e-15 and L1(1) == 2, "C01 L'(0), L'(1)")
ok(proche(L1(0.557), "0.9998") and proche(L1(0.558), "1.0014"), "C01 encadrement de c")
a, b = 0.557, 0.558
for _ in range(60):
    m = (a + b) / 2
    a, b = (m, b) if L1(m) < 1 else (a, m)
c = a
ok(0.557 < c < 0.558 and proche(100 * c, "56"), "C01 c, 56 %")
ok(all((1 - L1(x) > 0) == (x < c) for x in grille), "C01 signe de d'")
ok(max(grille, key=lambda x: x - L(x)) in (0.555, 0.56), "C01 écart maximal en c")
ok(abs(math.exp(c - 1) - 1 / (c + 1)) < 1e-12, "C01 e^(c-1)")
ok(abs(c - L(c) - c * c / (c + 1)) < 1e-12, "C01 d(c)")
ok(all(proche(t * t / (t + 1), "0.20") for t in (0.557, c, 0.558)), "C01 d(c) = 0.20 sur tout l'encadrement")
ok(abs((1 - L(c)) - (1 - c) - (c - L(c))) < 1e-15, "C01 excédent")
ok(proche(L(c), "0.358") and proche(c, "0.557") and proche(c - L(c), "0.1993"), "C01 figure P, Q, tangente")

# ── C01 comparaison ─────────────────────────────────────────────────────────
ok(math.exp(0) == 1 and all(math.exp(x - 1) >= x for x in (i / 10 - 5 for i in range(101))), "C01 e^(x-1) >= x")
ok(all(L(x) >= x * x for x in grille), "C01 L >= M")
M, N = poly(0, 0, 1), poly(0, F(1, 2), 0, 0, F(1, 2))
ok(val(N, 0) == 0 and val(N, 1) == 1, "C01 N(0), N(1)")
ok(der(N) == poly(F(1, 2), 0, 0, 2), "C01 N'")
ok(der(der(N)) == poly(0, 0, 6), "C01 N''")
cub = fois(poly(-1, 1), poly(-1, 1, 1))
ok(cub == poly(1, -2, 0, 1), "C01 développement")
D = plus(N, M, -1)
ok(D == fois(poly(0, F(1, 2)), cub), "C01 N - M")
r = (math.sqrt(5) - 1) / 2
ok(1 + 4 == 5 and abs(r * r + r - 1) < 1e-15 and proche(r, "0.618") and (-1 - math.sqrt(5)) / 2 < 0, "C01 r")
ok(all((val(D, F(i, 200)) > 0) == (i / 200 < r) for i in range(1, 200)), "C01 signe de N - M")
ok(proche(r * r, "0.382"), "C01 point R")
ok(val(M, F(1, 2)) == F(1, 4) and 1 - val(M, F(9, 10)) == F(19, 100), "C01 pays B")
ok(proche(val(N, F(1, 2)), "0.281") and proche(1 - val(N, F(9, 10)), "0.222"), "C01 pays C")
ok(proche(100 * val(N, F(1, 2)), "28.1") and proche(100 - 100 * val(N, F(9, 10)), "22.2"), "C01 pays C en %")

# ── C02 un navire ───────────────────────────────────────────────────────────
p = F(5, 100)
ok(36 + 64 == 100, "C02 fortune si arrivée")
EX = 100 * (1 - p) + 36 * p
ok(EX == F(968, 10) and 36 * p == F(18, 10), "C02 E(X)")
ok(100 - EX == F(32, 10) == 64 * p, "C02 perte moyenne")
ok(F(36, 10) - F(32, 10) == F(4, 10), "C02 surcoût 0.4")
ok(100 - F(36, 10) == F(964, 10) and EX - F(964, 10) == F(4, 10), "C02 assuré")
u = math.sqrt
u2 = lambda x: -1 / (4 * x * u(x))
ok(all(abs((1 / (2 * u(x + eps)) - 1 / (2 * u(x - eps))) / (2 * eps) - u2(x)) < 1e-6 for x in (1, 2.5, 36, 100)), "C02 u''")
ok(u(100) - u(36) == 4 and proche(u(164) - 10, "2.81"), "C02 gains de satisfaction")
AB = lambda x: F(x) / 16 + F(15, 4)
ok(AB(36) == 6 and AB(100) == 10 and F(4, 64) == F(1, 16) and 6 - F(36, 16) == F(15, 4), "C02 (AB)")
ES = 6 * p + 10 * (1 - p)
ok(ES == F(98, 10) and 6 * p == F(3, 10) and 10 * (1 - p) == F(95, 10), "C02 E(S)")
ok(AB(EX) == ES and EX / 16 == F(605, 100), "C02 K sur (AB)")
ok(36 <= EX <= 100 and EX >= ES**2 and proche(u(EX), "9.84"), "C02 u(E(X)) >= E(S)")
ok(ES**2 == F(9604, 100) and 100 - ES**2 == F(396, 100), "C02 prix maximal")
ok(F(36, 10) <= F(396, 100) and proche(u(96.4), "9.82") and F(964, 10) > ES**2, "C02 accepte 3.6")

# ── C02 risque p, riche marchand, deux navires ──────────────────────────────
ESp = plus(poly(0, 6), fois(poly(10), poly(1, -1)))
ok(ESp == poly(10, -4), "C02 E(S) = 10 - 4p")
mp = plus(poly(100), fois(ESp, ESp), -1)
ok(mp == poly(0, 80, -16), "C02 m(p)")
ok(val(mp, p) == F(396, 100) and 80 * p == 4 and 16 * p * p == F(4, 100), "C02 m(0.05)")
marge = plus(mp, poly(0, 64), -1)
ok(marge == fois(poly(0, 16), poly(1, -1)), "C02 marge")
ok(all((val(marge, F(i, 50)) > 0) == (0 < i < 50) for i in range(51)), "C02 marge nulle en 0 et 1")
ok(val(marge, F(1, 2)) == 4 == max(val(marge, F(i, 50)) for i in range(51)), "C02 marge maximale")
ok(225 + 64 == 289 == 17**2 and 15**2 == 225, "C02 riche marchand")
ER = 17 * (1 - p) + 15 * p
ok(ER == F(169, 10) and 17 * (1 - p) == F(1615, 100) and 15 * p == F(75, 100), "C02 satisfaction 16.9")
ok(ER**2 == F(28561, 100) and 289 - ER**2 == F(339, 100) < F(36, 10), "C02 prix maximal 3.39")
ok(225 + F(36, 10) == F(2286, 10) and F(2286, 10) - 64 == F(1646, 10), "C02 assureur : fortunes")
sat = 0.95 * u(228.6) + 0.05 * u(164.6)
ok(proche(sat, "15.005") and sat > 15, "C02 assureur : satisfaction")
loi = {100: (1 - p) ** 2, 68: 2 * p * (1 - p), 36: p**2}
ok(64 / 2 == 32 and 36 + 32 == 68, "C02 un seul navire arrive")
ok(loi == {100: F(9025, 10000), 68: F(95, 1000), 36: F(25, 10000)} and sum(loi.values()) == 1, "C02 loi de Y")
ok(sum(x * q for x, q in loi.items()) == EX, "C02 E(Y) = E(X)")
ok([x * q for x, q in loi.items()] == [F(9025, 100), F(646, 100), F(9, 100)], "C02 termes de E(Y)")
s2 = sum(u(x) * float(q) for x, q in loi.items())
ok(proche(s2, "9.823") and s2 > 9.8, "C02 satisfaction avec deux navires")
ok(proche(100 - s2**2, "3.50") and 100 - s2**2 < 3.6, "C02 prix maximal 3.50")
ok(100 * loi[36] == F(25, 100) and 100 * p == 5, "C02 tout perdre : 0.25 %")

print(f"OK : {n} assertions")
