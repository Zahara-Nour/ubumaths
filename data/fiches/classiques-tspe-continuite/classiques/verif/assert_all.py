"""Vérification des résultats des corrigés — « Continuité · Grands classiques » (Tle spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les énoncés et les corrigés, puis exécutés.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-continuite/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import re
import textwrap
from fractions import Fraction as F
from math import cos, isclose, pi, sin, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
n = 0


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def zero(x):
    return abs(x) < 1e-9


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, langue):
    motif = rf"^[ ]*```{langue}\n(.*?)^[ ]*```"
    return [textwrap.dedent(b) for b in re.findall(motif, lire(dossier, nom), re.S | re.M)]


def lancer(code):
    """Exécute un programme ; rend (espace de noms, sortie)."""
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


def racine(f, a, b):
    """Racine de f entre a et b (changement de signe), par dichotomie."""
    assert f(a) * f(b) <= 0
    for _ in range(100):
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return a


# ── Fichiers : FR et EN au complet, même numérotation, mêmes formules ───────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04", "C05"], "plan : ordre des exercices")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
NUMERO = r"^(\d\.|   [a-d]\.)(?=\s)"


def formules(texte):
    texte = re.sub(r"```(figure|courbe).*?```", "", texte, flags=re.S)
    texte = re.sub(r"^ *\| (Heure|Time) .*$", "", texte, flags=re.M)  # 18 h = 6 p.m.
    return sorted(re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", texte, re.S))


for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
for nom in sorted(attendus):
    numeros = [re.findall(NUMERO, lire(d, nom), re.M) for d in ("md", "sol", "en", "sol-en")]
    ok(all(x == numeros[0] for x in numeros), f"{nom} : même numérotation partout")
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(blocs(fr, nom, "python") == blocs(en, nom, "python"), f"{nom} : programmes {fr} = {en}")
        a, b = formules(lire(fr, nom)), formules(lire(en, nom))
        # « ~x~-coordinate » (anglais) = « abscisse » : seules les ~x~ peuvent différer en nombre.
        ok([f for f in a if f != "~x~"] == [f for f in b if f != "~x~"], f"{nom} : formules {fr} = {en}")
        for langue in ("figure", "courbe", "variation"):
            sans = [
                [re.sub(r"^(description|axes):.*$", "", x, flags=re.M) for x in blocs(d, nom, langue)] for d in (fr, en)
            ]
            ok(sans[0] == sans[1], f"{nom} : {langue} {fr} = {en}")
    # Tout renvoi « question 2) b) » désigne une question qui existe.
    for d in ("md", "sol", "en", "sol-en"):
        existants, courant = set(), ""
        for x in re.findall(NUMERO, lire(d, nom), re.M):
            if x[0] != " ":
                courant = x[0]
                existants.add((courant, ""))
            else:
                existants.add((courant, x.strip()[0]))
        for q, s in re.findall(r"questions? (\d)\)(?: ([a-d])\))?", lire(d, nom)):
            ok((q, s) in existants, f"{d}/{nom} : renvoi {q}) {s})")
ok(len(blocs("md", "C02-guided", "figure")) == len(blocs("md", "C03-guided", "figure")) == 1, "figures d'énoncé")
ok(len(blocs("sol", "C01-guided", "courbe")) == len(blocs("sol", "C05-guided", "courbe")) == 1, "courbes")


# ── C01 randonneur ──────────────────────────────────────────────────────────
def m(t):
    return F(45, 100) * t**2 - F(3, 100) * t**3


def d(t):
    return 15 - F(5, 2) * t if t <= 6 else F(0)


def h(t):
    return m(t) - d(t)


ok((m(0), m(10), d(0), d(6), d(10)) == (0, 15, 15, 0, 0), "C01 horaires du modèle")
ok((F(45, 100) * 100, F(3, 100) * 1000) == (45, 30), "C01 m(10)=45-30")
ok((h(0), h(10)) == (-15, 15), "C01 h(0), h(10)")
ok((h(F(6)), F(45, 100) * 36, F(3, 100) * 216) == (F(972, 100), F(162, 10), F(648, 100)), "C01 h(6)=16.2-6.48")
grille = [F(k, 100) for k in range(1001)]
for t in grille[1:-1]:
    e = F(1, 10**6)  # dérivée : pente symétrique, exacte à 0.03e² près
    ok(abs((m(t + e) - m(t - e)) / (2 * e) - F(9, 100) * t * (10 - t)) < F(1, 10**10), "C01 m'(t)")
ok(all(F(9, 10) * t - F(9, 100) * t**2 == F(9, 100) * t * (10 - t) for t in grille), "C01 m' factorisée")
ok(all(m(a) < m(b) for a, b in zip(grille, grille[1:])), "C01 m strictement croissante")
ok(all(h(a) < h(b) for a, b in zip(grille[:601], grille[1:601])), "C01 h strictement croissante sur [0;6]")
ok(all(h(t) == m(t) > 0 for t in grille[601:]), "C01 h>0 sur ]6;10]")
ok((f"{float(h(F(393, 100))):.3f}", f"{float(h(F(394, 100))):.4f}") == ("-0.046", "0.0007"), "C01 h(3.93), h(3.94)")
ok((d(F(394, 100)), d(F(393, 100))) == (F(515, 100), F(5175, 1000)), "C01 d(3.94), d(3.93)")
ok((F(93, 100) * 60, F(94, 100) * 60) == (F(558, 10), F(564, 10)), "C01 minutes")
alpha = racine(lambda t: float(h(F(t))), 0.0, 6.0)
ok(round((alpha - 3) * 60) == 56 and round(15 - 2.5 * alpha, 1) == 5.2, "C01 11 h 56, 5.2 km")
ok(abs(alpha - 3.94) < 0.005 and abs(float(m(F(alpha))) - 5.15) < 0.005, "C01 point A de la courbe")
# Contre-exemple : plusieurs lieux (samedi, dimanche) à 8 h, 11 h, 12 h, 18 h.
ecarts = [a - b for a, b in ((0, 15), (6, 5.5), (3, 4), (15, 0))]
ok([e > 0 for e in ecarts] == [False, True, False, True], "C01 trois changements de signe")
# m + n = 15 : k(0)+k(5) = m(10)-m(0) quelle que soit la valeur m(5), et 7.5 est entre les deux.
for v in range(-10, 40):
    k0, k5 = F(v), 15 - F(v)
    ok(k0 + k5 == 15 and min(k0, k5) <= F(15, 2) <= max(k0, k5), "C01 7.5 entre k(0) et k(5)")
ok(m(5) - m(0) + m(10) - m(5) == 15, "C01 k(0)+k(5) du modèle")
# Dimanche 10 h – 16 h : bornes [2 ; 8].
ok((10 - 8, 16 - 8) == (2, 8) and m(2) < 15 and m(8) > 0, "C01 intervalle [2;8]")


# ── C02 équateur ────────────────────────────────────────────────────────────
def T(x):
    return 26 + 3 * cos(x) + 2 * sin(2 * x)


xs = [k * pi / 180 for k in range(-360, 721)]
ok(all(zero(T(x + pi) - T(x) + 6 * cos(x)) for x in xs), "C02 g(x)=-6cos(x)")
ok(all(zero(T(x + pi) - (26 - 3 * cos(x) + 2 * sin(2 * x))) for x in xs), "C02 T(x+pi)")
ok(zero(T(pi / 2) - 26) and zero(T(3 * pi / 2) - 26) and zero(T(0) - T(2 * pi)), "C02 26 degrés")
ok([k for k in range(181) if zero(cos(k * pi / 180))] == [90], "C02 cos nul seulement en pi/2 sur [0;pi]")
ok(all(cos(k * pi / 180) > 0 for k in range(90)) and all(cos(k * pi / 180) < 0 for k in range(91, 181)), "C02 signe")


def T2(k):  # k en demi-degrés, de 0 à 720 (tour complet), fonction discontinue de la question 3
    return 30 if 360 <= k < 720 else 20


ok(T2(0) == T2(720) == 20 and T2(359) == 20 and T2(360) == 30, "C02 saut en pi")
ok([T2(k + 360) - T2(k) for k in range(361)] == [10] * 360 + [-10], "C02 g vaut 10 puis -10")
for f in (T, lambda x: sin(x) ** 3 - cos(5 * x) + 0.3 * sin(2 * x + 1)):
    q = [f(k * pi / 2 + pi / 2) - f(k * pi / 2) for k in range(4)]
    ok(zero(sum(q)) and min(q) <= 1e-9 and max(q) >= -1e-9, "C02 somme des quatre quarts de tour")
    qq = lambda x, f=f: f(x + pi / 2) - f(x)
    i, j = q.index(min(q)), q.index(max(q))
    s = racine(qq, min(i, j) * pi / 2, max(i, j) * pi / 2)
    ok(zero(f(s + pi / 2) - f(s)), "C02 quart de tour : même température")
    t3 = [f((k + 1) * 2 * pi / 3) - f(k * 2 * pi / 3) for k in range(3)]
    ok(zero(sum(t3)), "C02 tiers de tour : somme nulle")


# ── C03 table bancale ───────────────────────────────────────────────────────
def z(x):
    return 2 * cos(2 * x) + cos(x)


def b(x, z=z):
    return z(x) + z(x + pi) - z(x + pi / 2) - z(x + 3 * pi / 2)


ok(all(isclose(z(k * pi / 2), v, abs_tol=1e-9) for k, v in enumerate((3, -2, 1, -2))), "C03 hauteurs en 0")
ok(isclose(b(0), 8), "C03 b(0)=8")
ok(all(zero(b(x) - 8 * cos(2 * x)) for x in xs), "C03 b(x)=8cos(2x)")
ok(all(zero(z(x) + z(x + pi) - 4 * cos(2 * x)) for x in xs), "C03 z(x)+z(x+pi)=4cos(2x)")
ok(all(zero(z(x + pi / 2) + z(x + 3 * pi / 2) + 4 * cos(2 * x)) for x in xs), "C03 -4cos(2x)")
ok([k for k in range(91) if zero(b(k * pi / 180))] == [45], "C03 un seul angle, pi/4")
r2 = sqrt(2) / 2
ok(all(zero(z((2 * k + 1) * pi / 4) - v) for k, v in enumerate((r2, -r2, -r2, r2))), "C03 hauteurs en pi/4")
ok(zero(r2 - r2) and r2 != -r2, "C03 stable, pas horizontale")
ok(zero(pi / 4 - 2 * pi / 8), "C03 pi/4 = un huitième de tour")
z2 = lambda x: 0.7 * sin(x) + cos(2 * x + 1) - 0.4 * sin(4 * x) + 0.2 * cos(6 * x)
ok(all(zero(b(x + pi / 2, z2) + b(x, z2)) for x in xs), "C03 b(x+pi/2)=-b(x)")
for zz in (z, z2):
    s = lambda x, zz=zz: zz(x) + zz(x + pi)
    ok(all(zero(s(x + pi) - s(x)) for x in xs), "C03 s(x+pi)=s(x)")
    mx = max((k * pi / 5000 for k in range(5000)), key=s)
    for c in (0.4, 1.0, pi / 2, 2.5):
        r = lambda x, c=c, s=s: s(x) - s(x + c)
        ok(r(mx) >= -1e-6 and r(mx - c) <= 1e-6, "C03 signes de r(m) et r(m-c)")
        if r(mx) * r(mx - c) < 0:
            x2 = racine(r, mx - c, mx)
            ok(zero(s(x2) - s(x2 + c)), "C03 table rectangulaire calée")
    r = lambda x, s=s: s(x) - s(x + pi / 2)
    ok(all(zero(r(x + pi / 2) + r(x)) and zero(r(x) - b(x, zz)) for x in xs), "C03 cas carré")
s2 = lambda x: z2(x) + z2(x + pi)
ok(not zero((s2(0.3 + 1) - s2(0.3 + 2)) + (s2(0.3) - s2(0.3 + 1))), "C03 c=1 : r(x+c) n'est pas -r(x)")
A = (0.9063, 0.4226)  # figure : A à 25°, B, C, D par quarts de tour
ok(abs(A[0] - cos(25 * pi / 180)) < 1e-4 and abs(A[1] - sin(25 * pi / 180)) < 1e-4, "C03 figure")
ok(abs(cos(40 * pi / 180) - 0.7660) < 1e-4 and abs(sin(40 * pi / 180) - 0.6428) < 1e-4, "C02 figure")


# ── C04 polynômes de degré impair ───────────────────────────────────────────
def P(x):
    return x**5 - 3 * x**2 + 1


ok([P(x) for x in (-1, 0, 1, 2)] == [-3, 1, -1, 21], "C04 P(-1), P(0), P(1), P(2)")
ok((P(-5), P(5)) == (-3199, 3051), "C04 P(-5), P(5)")
ok(1 + abs(-3) + abs(1) == 5, "C04 M=5")
ok(all(5 * x**4 - 6 * x == x * (5 * x**3 - 6) for x in map(F, range(-9, 10))), "C04 P' factorisée")
ok(all((F(x + 1, 7) ** 5 - F(x, 7) ** 5) * 7 > 0 for x in range(-20, 20)), "C04 x^5 croissante")
ok((5 * 1**3, 5 * 2**3) == (5, 40), "C04 5 < 6 < 40")
beta = (6 / 5) ** (1 / 3)
ok(1 < beta < 2 and P(beta) < P(1) == -1, "C04 beta et P(beta)")
pas = [F(k, 100) for k in range(-600, 601)]
ok(all(P(x) < P(y) for x, y in zip(pas, pas[1:]) if y <= 0 or x >= beta), "C04 P croissante")
ok(all(P(x) > P(y) for x, y in zip(pas, pas[1:]) if x >= 0 and y <= beta), "C04 P décroissante")
ok(sum(P(x) * P(y) < 0 for x, y in zip(pas, pas[1:])) == 3, "C04 exactement trois racines")
racines = [racine(P, *i) for i in ((-1.0, 0.0), (0.0, 1.0), (1.0, 2.0))]
ok([f"{x:.3f}" for x in racines] == ["-0.561", "0.599", "1.348"], "C04 racines")
for a in range(-4, 5):
    for bb in range(-4, 5):
        for c in range(-4, 5):
            M = 1 + abs(a) + abs(bb) + abs(c)
            for x in (M, -M):
                ok(abs(a * x * x + bb * x + c) <= (M - 1) * M * M < M**3, "C04 majoration degré 3")
            ok(M**3 + a * M * M + bb * M + c > 0 > -(M**3) + a * M * M - bb * M + c, "C04 signes degré 3")
for coefs in ((3,), (0, -7, 2), (0, 0, -3, 0, 1), (-9, 4, 4, -8, 5, 5, 100)):
    deg, M = len(coefs), 1 + sum(map(abs, coefs))
    for x in (M, -M):
        reste = sum(k * x ** (deg - 1 - i) for i, k in enumerate(coefs))
        ok(abs(reste) <= (M - 1) * M ** (deg - 1) == M**deg - M ** (deg - 1) < M**deg, "C04 majoration degré n")
        ok((x**deg + reste > 0) == (x > 0), "C04 signes degré n")
ok(2**13 == 8192 < 10000 <= 2**14 == 16384, "C04 14 étapes")
for dossier, nom in (("md", "C04-guided"), ("sol", "C04-autonomous")):
    (code,) = blocs(dossier, nom, "python")
    dicho = lancer(code)[0]["dichotomie"]
    ok(lancer(code)[0]["p"](2) == 21, "C04 p")
    for args, sortie in {
        (-5, 5): "(-0.5615234375, -0.5609130859375)",
        (0, 1): "(0.5986328125, 0.599609375)",
        (1, 2): "(1.34765625, 1.3486328125)",
    }.items():
        u, v = dicho(*args, 0.001)
        ok(str((u, v)) == sortie and v - u <= 0.001 and P(u) * P(v) < 0, f"C04 dichotomie{args}")
        ok(all(sortie in lire(s, x) for s in ("sol", "sol-en") for x in ("C04-guided", "C04-autonomous")), "C04 cité")
    etapes = 0
    while dicho(-5, 5, 10 / 2**etapes)[1] - dicho(-5, 5, 10 / 2**etapes)[0] > 0.001:
        etapes += 1
    ok(etapes == 14, "C04 14 étapes comptées")
    ok(all(abs(a - e) <= 0.001 for a, e in zip(racines, (-0.561, 0.599, 1.348))), "C04 à 0.001 près")


# ── C05 point fixe ──────────────────────────────────────────────────────────
def f1(x):
    return x + F(1, 2) if x < F(1, 2) else x - F(1, 2)


cent = [F(k, 1000) for k in range(1001)]
ok(all(0 <= f1(x) <= 1 and abs(f1(x) - x) == F(1, 2) for x in cent), "C05 discontinue : aucun point fixe")
ok(all(F(1, 2) <= f1(x) < 1 for x in cent[:500]) and all(0 <= f1(x) <= F(1, 2) for x in cent[500:]), "C05 valeurs")
ok(f1(F(1, 2)) == 0 and f1(F(1, 2) - F(1, 10**9)) > F(999, 1000), "C05 saut en 1/2")
ok(all(0 < x * x < x < 1 for x in cent[1:-1]), "C05 x² sur ]0;1[ : aucun point fixe")
ok(1 < pi / 2 and all(0 <= cos((k + 1) / 1000) < cos(k / 1000) <= 1 for k in range(1000)), "C05 cos sur [0;1]")
ok(f"{cos(0.73) - 0.73:.4f}" == "0.0152" and f"{cos(0.74) - 0.74:.4f}" == "-0.0015", "C05 encadrement de c")
c = racine(lambda x: cos(x) - x, 0.0, 1.0)
ok(0.73 < c < 0.74 and f"{c:.10f}" == "0.7390851332", "C05 c")
u = [0.0]
for _ in range(60):
    u.append(cos(u[-1]))
ok([f"{x:.4f}" for x in u[1:6]] == ["1.0000", "0.5403", "0.8576", "0.6543", "0.7935"], "C05 u_1 à u_5")
ok(all(0 <= x <= 1 for x in u), "C05 u_n dans [0;1]")
ok(next(k for k, x in enumerate(u) if abs(x - c) <= 1e-6) == 33 and f"{u[33]:.7f}" == "0.7390860", "C05 rang 33")
for nom in ("C05-guided", "C05-autonomous"):
    (code,) = blocs("sol", nom, "python")
    rang, valeur = lancer(code)[1].split()
    ok(rang == "33" and f"{float(valeur):.7f}" == "0.7390860", f"{nom} programme")
fc = lambda x: 0.6 + 0.3 * cos(4 * x)  # courbe du corrigé
ok(all(0 <= fc(k / 1000) <= 1 for k in range(1001)), "C05 courbe dans [0;1]")
signes = [fc(k / 1000) > k / 1000 for k in range(1001)]
ok(signes[0] and not signes[-1] and sum(p != q for p, q in zip(signes, signes[1:])) == 1, "C05 une rencontre")
ok(abs(racine(lambda x: fc(x) - x, 0.0, 1.0) - 0.488) < 0.0005, "C05 point c de la courbe")
fs = lambda x: 4 * (x - 0.3) + 2 * sin(9 * x) * (x - 0.3)  # prend 0 et 1, sort de [0;1]
ok(fs(0.3) == 0 and min(fs(k / 100) for k in range(101)) < 0 and max(fs(k / 100) for k in range(101)) > 1, "C05 sort")
bb = racine(lambda x: fs(x) - 1, 0.3, 1.0)
x0 = racine(lambda x: fs(x) - x, 0.3, bb)
ok(zero(fs(x0) - x0) and 0 <= x0 <= 1 and -0.3 <= 0 <= 1 - bb, "C05 dernière question")

print(f"OK : {n} assertions")
