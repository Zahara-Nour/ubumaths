"""Vérification des résultats des corrigés — « Fonctions trigonométriques · Pour aller plus loin » (1re spécialité).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), plus la
cohérence des formules et des blocs entre le français et l'anglais, et celle des figures.
Usage : <python avec sympy> -I data/fiches/classiques-1spe-trigonometrie/plus-loin/verif/assert_all.py
"""

import math
import re
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

ICI = Path(__file__).resolve().parent.parent
R = sp.Rational
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def zero(expr, label):
    ok(sp.simplify(sp.expand_trig(expr)) == 0, label)


def arrondi(valeur, ecrit, decimales, label):
    ok(round(float(valeur), decimales) == ecrit, f"{label} : {float(valeur)}")


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def blocs(texte, langage):
    trouves = re.findall(rf"^( *)```{langage}\n(.*?)^ *```$", texte, flags=re.S | re.M)
    return ["\n".join(ligne[len(marge) :] for ligne in corps.split("\n")) for marge, corps in trouves]


x, a, b, h = sp.symbols("x a b h", real=True)
cos, sin, pi, rac = sp.cos, sp.sin, sp.pi, sp.sqrt

# ── Fichiers : mêmes noms, mêmes formules et mêmes blocs en français et en anglais ──
CLES = ["P01-guided", "P01-autonomous", "P02-guided", "P03-guided"]


def formules(chemin):
    """Formules $$…$$, $…$ et ~…~ hors blocs, triées ; \\text{…} neutralisé."""
    texte = re.sub(r"^ *```.*?^ *```$", "", lire(chemin), flags=re.S | re.M)
    texte = re.sub(r"\\text\{.*?\}", "", texte)
    return re.findall(r"\$\$.+?\$\$|\$[^$]+\$|~[^~]+~", texte)


for dossier in ("md", "sol", "en", "sol-en"):
    ok(sorted(p.stem for p in (ICI / dossier).glob("*.md")) == sorted(CLES), f"{dossier} : quatre fichiers")
for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        t_fr, t_en = lire(f"{fr}/{cle}.md"), lire(f"{en}/{cle}.md")
        f_fr, f_en = formules(f"{fr}/{cle}.md"), formules(f"{en}/{cle}.md")
        ok([f for f in f_fr if f[:2] == "$$"] == [f for f in f_en if f[:2] == "$$"], f"{cle} {fr} centrées")
        ok(set(f_fr) ^ set(f_en) <= {"~x~", "~y~"}, f"{cle} {fr} formules {set(f_fr) ^ set(f_en)}")
        for langage in ("figure", "courbe", "python"):
            sans = [re.sub(r"description:.*", "", c) for c in blocs(t_fr, langage)]
            ok(sans == [re.sub(r"description:.*", "", c) for c in blocs(t_en, langage)], f"{cle} {fr} {langage}")

# ── P01 ─────────────────────────────────────────────────────────────────────
for v, q in ((0.5, 0.958851), (0.1, 0.998334), (0.01, 0.999983)):
    arrondi(math.sin(v) / v, q, 6, f"P01 1 quotient en {v}")
arrondi(math.sin(0.1), 0.0998, 4, "P01 sin 0.1")
M, T = sp.Matrix([cos(x), sin(x)]), sp.Matrix([1, sin(x) / cos(x)])
zero(M[0] * T[1] - M[1] * T[0], "P01 2c T sur (OM)")
zero(pi * x / (2 * pi) - x / 2, "P01 2b secteur")
zero((cos(x) - 1) ** 2 + sin(x) ** 2 - (2 - 2 * cos(x)), "P01 3a IM²")
for i in range(1, 157):
    v = i / 100
    s_, c_ = math.sin(v), math.cos(v)
    assert s_ / 2 < v / 2 < s_ / (2 * c_), "P01 2d aires"
    assert 1 - v * v / 2 <= c_ < s_ / v < 1, "P01 3b"
    assert 0 < v - s_ < v**3 / 2, "P01 3b erreur"
    assert -v / 2 <= (c_ - 1) / v <= 0 <= (math.cos(-v) - 1) / (-v) <= v / 2, "P01 4b"
nb += 4
ok(F(1, 10) ** 3 / 2 == F(5, 10000), "P01 3b 0.0005")
ok(sp.limit(sin(h) / h, h, 0) == 1 and sp.limit((cos(h) - 1) / h, h, 0) == 0, "P01 4")
ok(sin(pi / 6) * cos(pi / 3) + cos(pi / 6) * sin(pi / 3) == 1 == sin(pi / 6 + pi / 3), "P01 5a")
zero((sin(a + h) - sin(a)) / h - (sin(a) * (cos(h) - 1) / h + cos(a) * sin(h) / h), "P01 5b")
ok(sp.diff(sin(a), a) == cos(a), "P01 5c")
ok(cos(pi / 3) == R(1, 2) and sin(pi / 3) == rac(3) / 2, "P01 5c tangente")
deg = math.pi / 180
arrondi(deg, 0.017453, 6, "P01 6a 1°")
arrondi(deg**3 / 2, 0.0000027, 7, "P01 6a erreur")
ok(abs(math.sin(deg) - 0.01745) < 1e-5 and abs(deg - 0.01745) + deg**3 / 2 < 1e-5, "P01 6a à 10⁻⁵ près")
arrondi(math.sin(deg), 0.017452, 6, "P01 6a sin 1°")
arrondi(1 / 60, 0.0167, 4, "P01 6b rad")
arrondi(math.degrees(1 / 60), 0.95, 2, "P01 6b degrés")
arrondi(3474 / 384400, 0.0090, 4, "P01 6b Lune rad")
arrondi(math.degrees(3474 / 384400), 0.52, 2, "P01 6b Lune degrés")
ok(sp.limit(sin(pi * x / 180) / x, x, 0) == pi / 180, "P01 6c")
arrondi(math.degrees(0.7), 40.107, 3, "P01 figure, angle")

fig = blocs(lire("md/P01-guided.md"), "figure")[0]
ok(f"M = point({math.cos(0.7):.4f}, {math.sin(0.7):.4f}" in fig, "P01 figure, M")
ok(f"T = point(1, {math.tan(0.7):.4f}" in fig and f"H = point({math.cos(0.7):.4f}, 0" in fig, "P01 figure, T et H")

# ── P02 ─────────────────────────────────────────────────────────────────────
ok(cos(0) == 1 and cos(0) + cos(0) == 2, "P02 1 contre-exemple")
mn2 = (cos(b) - cos(a)) ** 2 + (sin(b) - sin(a)) ** 2
zero(mn2 - (2 - 2 * (cos(a) * cos(b) + sin(a) * sin(b))), "P02 2a")
zero((cos(a - b) - 1) ** 2 + sin(a - b) ** 2 - (2 - 2 * cos(a - b)), "P02 2b")
zero(mn2 - (2 - 2 * cos(a - b)), "P02 2c distances égales")
zero(cos(a + b) - (cos(a) * cos(b) - sin(a) * sin(b)), "P02 3a")
zero(sin(a + b) - (sin(a) * cos(b) + cos(a) * sin(b)), "P02 3b")
zero(sin(a - b) - (sin(a) * cos(b) - cos(a) * sin(b)), "P02 3c")
ok(R(1, 3) + R(1, 4) == R(7, 12), "P02 3d somme")
zero(cos(7 * pi / 12) - (rac(2) - rac(6)) / 4, "P02 3d cos")
zero(sin(7 * pi / 12) - (rac(6) + rac(2)) / 4, "P02 3d sin")
zero(sin(2 * a) - 2 * sin(a) * cos(a), "P02 4a sin")
zero(cos(2 * a) - (2 * cos(a) ** 2 - 1), "P02 4a cos")
zero(cos(2 * a) - (1 - 2 * sin(a) ** 2), "P02 4a cos bis")
zero(rac(2) * cos(x - pi / 4) - cos(x) - sin(x), "P02 4b")
ok(cos(pi / 4) + sin(pi / 4) == rac(2), "P02 4b maximum")
zero(sin(2 * (pi / 2 - a)) - sin(2 * a), "P02 5b")
for angle, d in ((45, 40.8), (30, 35.3), (60, 35.3)):
    r = math.radians(angle)
    arrondi(2 * 400 * math.sin(r) * math.cos(r) / 9.81, d, 1, f"P02 5c {angle}°")
zero(cos(3 * a) - (4 * cos(a) ** 3 - 3 * cos(a)), "P02 6a")
k = sp.Symbol("k")
zero(((2 * k**2 - 1) * k - 2 * (1 - k**2) * k) - (4 * k**3 - 3 * k), "P02 6a en k")
zero(sin(2 * a) * sin(a) - 2 * (1 - cos(a) ** 2) * cos(a), "P02 6a sin(2a) sin a")
c = math.cos(math.pi / 9)
ok(abs(8 * c**3 - 6 * c - 1) < 1e-12, "P02 6b équation")
arrondi(c, 0.9397, 4, "P02 6b valeur")
for r, d in ((0.8, 45.837), (2.2, 126.051), (1.4, 80.214)):
    arrondi(math.degrees(r), d, 3, "P02 figure, angles")

fig = blocs(lire("md/P02-guided.md"), "figure")[0]
ok(f"M = point({math.cos(2.2):.4f}, {math.sin(2.2):.4f}" in fig, "P02 figure, M")
ok(f"N = point({math.cos(0.8):.4f}, {math.sin(0.8):.4f}" in fig, "P02 figure, N")
ok(f"M2 = point({3.3 + math.cos(1.4):.2f}, {math.sin(1.4):.4f}" in fig, "P02 figure, M′")

# ── P03 ─────────────────────────────────────────────────────────────────────
S = [x, x - x**3 / 6, x - x**3 / 6 + x**5 / 120]
C = [1 - x**2 / 2, 1 - x**2 / 2 + x**4 / 24]
zero(sp.diff(x - sin(x), x) - (1 - cos(x)), "P03 1a u′")
zero(sp.diff(cos(x) + x**2, x) - (-sin(x) + 2 * x), "P03 1a v′")
zero(sp.diff(3 * sin(x) + cos(x), x) - (3 * cos(x) - sin(x)), "P03 exemple")
escalier = [S[0] - sin(x), cos(x) - C[0], sin(x) - S[1], C[1] - cos(x), S[2] - sin(x)]
ok(all(e.subs(x, 0) == 0 for e in escalier), "P03 2 nulles en 0")
for avant, apres in zip(escalier, escalier[1:]):
    zero(sp.diff(apres, x) - avant, "P03 2 chaque dérivée est la fonction précédente")
ok(S[1].subs(x, R(1, 2)) == R(23, 48) and S[2].subs(x, R(1, 2)) == R(1841, 3840), "P03 3a exact")
arrondi(F(23, 48), 0.4791667, 7, "P03 3a bas")
arrondi(F(1841, 3840), 0.4794271, 7, "P03 3a haut")
ok(0.479166 < F(23, 48) < math.sin(0.5) < F(1841, 3840) < 0.479428, "P03 3a encadrement")
d10 = math.pi / 18
arrondi(d10 - d10**3 / 6, 0.173647, 6, "P03 3b")
arrondi(d10**5 / 120 * 1e6, 1.35, 2, "P03 3b majorant")
ok(0 < math.sin(d10) - (d10 - d10**3 / 6) < d10**5 / 120 < 1.4e-6, "P03 3b erreur")


def termes(v, n):
    t = [v]
    for k in range(n - 1):
        t.append(-t[k] * v**2 / ((2 * k + 2) * (2 * k + 3)))
    return t


t = termes(x, 6)
zero(t[1] + x**3 / 6, "P03 4a t1")
zero(t[2] - x**5 / 120, "P03 4a t2")
zero(t[3] + x**7 / 5040, "P03 4a t3")
zero(t[5] + x**11 / 39916800, "P03 4d t5")
u = termes(F(1), 6)
ok(u[4] == F(1, 362880) and u[5] == -F(1, 362880 * 110), "P03 4c t4, t5")
arrondi(u[4] * 10**6, 2.8, 1, "P03 4c t4")
arrondi(u[5] * 10**8, -2.5, 1, "P03 4c t5")
ok(abs(u[4]) > F(1, 10**6) > abs(u[5]), "P03 4c cinq termes")
ok(sum(u[:5]) == F(305353, 362880), "P03 4c somme")
arrondi(sum(u[:5]), 0.841471, 6, "P03 4c valeur")
arrondi(2**11 / 39916800 * 1e5, 5.1, 1, "P03 4d en 2")
arrondi((math.pi - 2) ** 11 / 39916800 * 1e7, 1.1, 1, "P03 4d en π−2")
for v in [i / 10 for i in range(0, 41)]:  # borne admise à la question 4c
    tt = termes(v, 9)
    for n in range(1, 9):
        assert abs(math.sin(v) - sum(tt[:n])) <= abs(tt[n]) + 1e-12, "P03 borne admise"
nb += 1

for enonce, corrige in (("md", "sol"), ("en", "sol-en")):
    (trous,), (prog,) = (blocs(lire(f"{d}/P03-guided.md"), "python") for d in (enonce, corrige))
    motif = re.escape(trous).replace(re.escape("............"), ".+")
    ok(re.fullmatch(motif, prog), f"P03 {enonce} : le corrigé complète le programme donné")
    espace = {}
    exec(prog, espace)  # noqa: S102 - code de la fiche elle-même
    ok(abs(espace["sinus"](1, 5) - 305353 / 362880) < 1e-15, "P03 4c sinus(1, 5)")
    ok(espace["sinus"](F(1), 1) == 1 and espace["sinus"](F(1, 2), 3) == F(1841, 3840), "P03 4b n termes")
    ok(abs(espace["sinus"](math.pi - 2, 5) - math.sin(2)) < 1.1e-7, "P03 4d")

print(f"OK : {nb} assertions")
