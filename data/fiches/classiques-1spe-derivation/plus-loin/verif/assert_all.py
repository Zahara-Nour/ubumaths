"""Vérification des résultats des corrigés — « Dérivation · Pour aller plus loin » (1re spécialité).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), plus la
cohérence des formules entre le français et l'anglais et celle des figures.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-derivation/plus-loin/verif/assert_all.py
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
    ok(sp.simplify(expr) == 0, label)


def arrondi(valeur, ecrit, decimales, label):
    ok(round(float(valeur), decimales) == ecrit, f"{label} : {float(valeur)}")


x, a, b, d, h, t = sp.symbols("x a b d h t", positive=True)
r = sp.Symbol("r", real=True)
s = sp.Symbol("s", real=True)

# ── Fichiers : mêmes noms, mêmes formules en français et en anglais ─────────
CLES = ["P01-guided", "P01-autonomous", "P02-guided", "P03-guided", "P04-guided"]


def formules(chemin):
    """Formules $$…$$, $…$ et ~…~ hors blocs, dans l'ordre ; \\text{…} neutralisé."""
    texte = (ICI / chemin).read_text(encoding="utf8")
    texte = re.sub(r"^ *```.*?^ *```$", "", texte, flags=re.S | re.M)
    texte = re.sub(r"\\text\{.*?\}", "", texte)
    return re.findall(r"\$\$.+?\$\$|\$[^$]+\$|~[^~]+~", texte)


for dossier in ("md", "sol", "en", "sol-en"):
    presents = sorted(p.stem for p in (ICI / dossier).glob("*.md"))
    ok(presents == sorted(CLES), f"{dossier} : cinq fichiers")
for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        blocs_fr = [f for f in formules(f"{fr}/{cle}.md") if f.startswith("$$")]
        blocs_en = [f for f in formules(f"{en}/{cle}.md") if f.startswith("$$")]
        ok(blocs_fr == blocs_en, f"{cle} {fr}/{en} : mêmes formules centrées")
        ok(set(formules(f"{fr}/{cle}.md")) <= set(formules(f"{en}/{cle}.md")), f"{cle} {fr}/{en} : formules")

# ── P01 maître-nageur ───────────────────────────────────────────────────────
u = sp.Function("u", positive=True)
taux = (sp.sqrt(u(x + h)) - sp.sqrt(u(x))) / h
zero(taux - (u(x + h) - u(x)) / h / (sp.sqrt(u(x + h)) + sp.sqrt(u(x))), "P01 1a taux de variation")
zero(sp.diff(sp.sqrt(u(x)), x) - sp.diff(u(x), x) / (2 * sp.sqrt(u(x))), "P01 1b (√u)′")
zero(sp.diff(sp.sqrt(r**2 + 1), r) - r / sp.sqrt(r**2 + 1), "P01 1c entraînement")
ME = sp.sqrt(s**2 + 100)
EN = sp.sqrt((39 - s) ** 2 + 1296)
T = ME / R("4.8") + EN / 2
dT = s / (R("4.8") * ME) - (39 - s) / (2 * EN)
ok(36**2 == 1296, "P01 2a 36²")
ok(T.subs(s, 39) == sp.sqrt(1621) / R("4.8") + 18, "P01 2c t(39) exact")
arrondi(math.sqrt(1621) / 4.8, 8.39, 2, "P01 2c course")
arrondi(T.subs(s, 39), 26.39, 2, "P01 2c t(39)")
droite = sp.solve(sp.Eq(36 * s, 390 - 10 * s), s)
ok(droite == [R(390, 46)], "P01 2d x = 390/46")
arrondi(droite[0], 8.48, 2, "P01 2d x")
arrondi(T.subs(s, droite[0]), 26.33, 2, "P01 2d ligne droite")
zero(sp.sqrt(39**2 + 46**2) - (ME + EN).subs(s, droite[0]), "P01 2d E est bien sur [MN]")
zero(sp.expand((39 - s) ** 2 + 1296) - (s**2 - 78 * s + 2817), "P01 3a développement")
zero(sp.diff(s**2 - 78 * s + 2817, s) + 2 * (39 - s), "P01 3a v′")
zero(sp.diff(T, s) - dT, "P01 3a t′")
zero(x / sp.sqrt(x**2 + 100) - 1 / sp.sqrt(1 + 100 / x**2), "P01 3b écriture")
ok(sp.simplify(sp.diff(x / sp.sqrt(x**2 + 100), x)).is_positive, "P01 3b croissant")
zero(d / sp.sqrt(d**2 + 1296) - 1 / sp.sqrt(1 + 1296 / d**2), "P01 3c écriture")
ok(sp.simplify(sp.diff(d / sp.sqrt(d**2 + 1296), d)).is_positive, "P01 3c croissant en d")
valeurs = [float(dT.subs(s, F(i, 4))) for i in range(157)]
ok(all(v < w for v, w in zip(valeurs, valeurs[1:])), "P01 3c t′ strictement croissante")
ok(ME.subs(s, 24) == 26 and EN.subs(s, 24) == 39, "P01 3d 26 et 39")
ok(R(24) / (R("4.8") * 26) == R(5, 26) and R(15, 78) == R(5, 26), "P01 3d 5/26")
ok(dT.subs(s, 24) == 0, "P01 3d t′(24)=0")
ok(valeurs[0] < 0 < valeurs[-1], "P01 3d signe de t′")
ok(T.subs(s, 24) == R(299, 12), "P01 3d t(24)")
arrondi(R(299, 12), 24.92, 2, "P01 3d 24.92")
arrondi(T.subs(s, droite[0]) - R(299, 12), 1.4, 1, "P01 3d gain")
ok(R(24, 26) == R(12, 13) and R(15, 39) == R(5, 13), "P01 4b sinus")
ok(R(12, 13) / R(5, 13) == R(12, 5) == R("2.4") == R("4.8") / 2, "P01 4b rapport 2.4")
ok((39 - s).subs(s, 39) == 0 and ME.subs(s, 39) > 0, "P01 4b cas x = 39")
arrondi(0.5 / 1.33, 0.376, 3, "P01 4c sin r")
arrondi(math.degrees(math.asin(0.5 / 1.33)), 22, 0, "P01 4c r")
ok(math.degrees(math.asin(0.5 / 1.33)) < 30, "P01 4c vers la perpendiculaire")

# ── P02 convexité ───────────────────────────────────────────────────────────


def tangente(f, var, en):
    return sp.expand(f.subs(var, en) + sp.diff(f, var).subs(var, en) * (var - en))


al = sp.Symbol("al", real=True)
ok(sp.diff(r**3, r) == 3 * r**2 and sp.diff(r**3, r, 2) == 6 * r, "P02 exemple x³")
zero(tangente(r**2, r, al) - (2 * al * r - al**2), "P02 1a tangente")
zero(r**2 - (2 * al * r - al**2) - (r - al) ** 2, "P02 1b factorisation")
ok(sp.diff(r**2, r, 2) == 2, "P02 1b f″")
f = sp.Function("f")
G = f(r) - f(al) - sp.Subs(sp.diff(f(t), t), t, al) * (r - al)
zero(G.subs(r, al).doit(), "P02 2a g(a)=0")
zero(sp.diff(G, r) - (sp.diff(f(r), r) - sp.Subs(sp.diff(f(t), t), t, al)), "P02 2a g′")
ok(sp.diff(1 / x, x) == -1 / x**2 and sp.diff(1 / x, x, 2) == 2 / x**3, "P02 3a inverse")
ok((2 / x**3).is_positive, "P02 3a signe")
ok(sp.diff(r**4, r) == 4 * r**3 and sp.diff(r**4, r, 2) == 12 * r**2, "P02 3b dérivées")
zero(tangente(r**4, r, 1) - (4 * r - 3), "P02 3b tangente")
zero(r**4 - 4 * r + 3 - (r - 1) ** 2 * ((r + 1) ** 2 + 2), "P02 3b inégalité (contrôle direct)")
zero(sp.diff(2 * sp.sqrt(x), x) - 1 / sp.sqrt(x), "P02 3c v′")
zero((2 * sp.sqrt(x)) ** 2 - 4 * x, "P02 3c v²")
zero(sp.diff(sp.sqrt(x), x, 2) + 1 / (4 * x * sp.sqrt(x)), "P02 3c f″")
zero(tangente(sp.sqrt(x), x, 1) - (x + 1) / 2, "P02 3d tangente")
zero((x + 1) / 2 - sp.sqrt(x) - (sp.sqrt(x) - 1) ** 2 / 2, "P02 3d inégalité (contrôle direct)")
zero(b * sp.sqrt(a / b) - sp.sqrt(a * b), "P02 3e membre de gauche")
zero(b * (a / b + 1) / 2 - (a + b) / 2, "P02 3e membre de droite")
f4 = r**3 - 6 * r**2 + 9 * r
zero(sp.diff(f4, r) - (3 * r**2 - 12 * r + 9), "P02 4a f′")
zero(sp.diff(f4, r, 2) - 6 * (r - 2), "P02 4a f″")
ok(f4.subs(r, 2) == 8 - 24 + 18 == 2, "P02 4b f(2)")
ok(sp.diff(f4, r).subs(r, 2) == 12 - 24 + 9 == -3, "P02 4b f′(2)")
zero(tangente(f4, r, 2) - (-3 * r + 8), "P02 4b tangente")
zero((r - 2) * (r**2 - 4 * r + 4) - (r**3 - 6 * r**2 + 12 * r - 8), "P02 4c développement")
zero(f4 - (-3 * r + 8) - (r - 2) ** 3, "P02 4c différence")

# ── P03 Rolle et accroissements finis ───────────────────────────────────────
f3 = r * (r - 4) ** 2
ok(f3.subs(r, 0) == 0 == f3.subs(r, 4), "P03 2a f(0)=f(4)")
zero(f3 - (r**3 - 8 * r**2 + 16 * r), "P03 2a développement")
zero(sp.diff(f3, r) - (3 * r**2 - 16 * r + 16), "P03 2a f′")
ok(sp.discriminant(sp.diff(f3, r), r) == (-16) ** 2 - 4 * 3 * 16 == 64, "P03 2a Δ")
ok(sorted(sp.solve(sp.diff(f3, r), r)) == [R(4, 3), 4], "P03 2a c = 4/3")
ok(abs(-1) == abs(1) == 1 and sp.diff(-r, r) == -1 and sp.diff(r, r) == 1, "P03 2b valeur absolue")
fa, fb, p = sp.symbols("fa fb p")
zero((fb - fa - p * (b - a)).subs(p, (fb - fa) / (b - a)), "P03 3a g(b)=0")
zero((b**2 - a**2) / (b - a) - (a + b), "P03 4a pente")
ok(sp.solve(sp.Eq(2 * s, a + b), s) == [(a + b) / 2], "P03 4a c")
ok((R(1, 4) - 1) / (4 - 1) == -R(1, 4), "P03 4b pente")
ok(sp.solve(sp.Eq(-1 / x**2, -R(1, 4)), x) == [2], "P03 4b c = 2")
ok(R(75) / R("0.5") == 150, "P03 5b vitesse")
c = 1 / (4 * (sp.sqrt(x + 1) - sp.sqrt(x)) ** 2)
# Deux nombres positifs de même carré sont égaux (sympy ignore le signe de √(x+1) − √x)
zero(1 / (4 * c) - (sp.sqrt(x + 1) - sp.sqrt(x)) ** 2, "P03 5c valeur de c")
ok(all(m < c.subs(x, m).evalf(30) < m + 1 for m in (R(1, 10), 1, 7, 10000)), "P03 5c x<c<x+1")
ok(F(1, 200) == F("0.005"), "P03 5d borne de droite")
ok(F("100.2") ** 2 == F("10040.04") and F("10040.04") > 10001, "P03 5d √10001<100.2")
ok(F("200.4") * F("0.00499") == F("0.999996"), "P03 5d produit")
ecart = sp.sqrt(10001).evalf(30) - 100
ok(R("0.00499") < ecart < R("0.005"), "P03 5d encadrement")
# Figure : C est bien le point où la tangente est parallèle à la sécante
fig = 4 - (r - 1) / 2 - R("0.08") * (r - 1) * (5 - r) * (7 - r)
ok(fig.subs(r, 1) == 4 and fig.subs(r, 5) == 2, "P03 figure A et B")
ok(abs(sp.diff(fig, r).subs(r, R("2.5695")) + R(1, 2)) < R("0.001"), "P03 figure tangente parallèle")
ok(abs(fig.subs(r, R("2.5695")) - R("1.863")) < R("0.001"), "P03 figure ordonnée de C")

# ── P04 L'Hôpital ───────────────────────────────────────────────────────────


def lim(expr, en):
    return sp.limit(expr, x, en)


ok(lim(x**2 + 1, 3) == 10, "P04 exemple de limite")
ok(sp.limit(5 * r / r, r, 0) == 5 and sp.limit(r**2 / r, r, 0) == 0, "P04 formes 0/0")
f1, g1 = x**2 + x - 6, x**2 - 4
ok(f1.subs(x, 2) == 0 == g1.subs(x, 2), "P04 2a forme 0/0")
ok(sp.diff(f1, x).subs(x, 2) == 5 and sp.diff(g1, x).subs(x, 2) == 4, "P04 2a dérivées")
ok(lim(f1 / g1, 2) == R(5, 4), "P04 2a limite")
zero((x - 2) * (x + 3) - f1, "P04 2b numérateur")
zero((x - 2) * (x + 2) - g1, "P04 2b dénominateur")
ok(((x + 3) / (x + 2)).subs(x, 2) == R(5, 4), "P04 2b contrôle")
ok(sp.diff(sp.sqrt(x) - 1, x).subs(x, 1) == R(1, 2), "P04 2c f′(1)")
ok(sp.diff(x**3 - 1, x).subs(x, 1) == 3, "P04 2c g′(1)")
ok(lim((sp.sqrt(x) - 1) / (x**3 - 1), 1) == R(1, 6), "P04 2c limite")
ok(
    all(lim((x**n - 1) / (x**m - 1), 1) == R(n, m) for n in range(1, 6) for m in range(1, 6)),
    "P04 2d n/m",
)
ok(lim((x + 1) / (x + 2), 1) == R(2, 3), "P04 3 limite 2/3")
ok(sp.diff(x + 1, x) / sp.diff(x + 2, x) == 1, "P04 3 quotient des dérivées")
ff, gg = sp.Function("ff"), sp.Function("gg")
k = ff(t) * gg(x) - gg(t) * ff(x)
zero(k.subs({ff(t): 0, gg(t): 0}), "P04 4a k(a)")
zero(k.subs(t, x), "P04 4a k(x)")
zero(sp.diff(k, t) - (sp.diff(ff(t), t) * gg(x) - sp.diff(gg(t), t) * ff(x)), "P04 4b k′")
f5, g5 = x**3 - 3 * x + 2, x**2 - 2 * x + 1
ok(f5.subs(x, 1) == 0 == g5.subs(x, 1), "P04 5a f(1)=g(1)=0")
ok(sp.diff(f5, x) == 3 * x**2 - 3 and sp.diff(g5, x) == 2 * x - 2, "P04 5a dérivées")
ok(sp.diff(f5, x).subs(x, 1) == 0 == sp.diff(g5, x).subs(x, 1), "P04 5a f′(1)=g′(1)=0")
zero(sp.diff(f5, x) / sp.diff(g5, x) - 3 * (x + 1) / 2, "P04 5a quotient simplifié")
ok(lim(f5 / g5, 1) == 3, "P04 5a limite 3")
zero(sp.expand((x - 1) ** 2 * (x + 2)) - f5, "P04 5b développement")
zero(f5 / g5 - (x + 2), "P04 5b quotient")
f6, g6 = 2 * sp.sqrt(x) - x - 1, (x - 1) ** 2
zero(sp.diff(f6, x) - (1 - sp.sqrt(x)) / sp.sqrt(x), "P04 5c f′")
zero(sp.diff(g6, x) - 2 * (x - 1), "P04 5c g′")
zero((sp.sqrt(x) - 1) * (sp.sqrt(x) + 1) - (x - 1), "P04 5c x−1")
zero(sp.diff(f6, x) / sp.diff(g6, x) + 1 / (2 * sp.sqrt(x) * (1 + sp.sqrt(x))), "P04 5c quotient")
ok(f6.subs(x, 1) == 0 == g6.subs(x, 1), "P04 5d forme 0/0")
ok((2 * sp.sqrt(x) * (1 + sp.sqrt(x))).subs(x, 1) == 4, "P04 5d dénominateur 4")
ok(lim(f6 / g6, 1) == -R(1, 4), "P04 5d limite −1/4")
zero(f6 + (sp.sqrt(x) - 1) ** 2, "P04 5d carré")
zero(f6 / g6 + 1 / (sp.sqrt(x) + 1) ** 2, "P04 5d contrôle")

print(f"{nb} assertions vérifiées")
