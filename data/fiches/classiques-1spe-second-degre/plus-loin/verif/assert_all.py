"""Vérification des résultats des corrigés — « Second degré · Pour aller plus loin » (1re spécialité).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres), plus :
les formules des versions FR et EN sont lues dans les .md et comparées (mêmes blocs, mêmes calculs
en ligne).
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-second-degre/plus-loin/verif/assert_all.py
"""

import json
import re
from pathlib import Path

import sympy as sp
from sympy import I, Rational, sqrt

ICI = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def zero(expr, label):
    ok(sp.simplify(sp.expand(expr)) == 0, label)


def arrondi(valeur, attendu, decimales, label):
    ok(round(float(valeur), decimales) == attendu, f"{label} : {float(valeur)}")


def cubique(t):
    """Racine cubique réelle."""
    return sp.real_root(t, 3)


x, X, y, u, v, p, q, m, n, r = sp.symbols("x X y u v p q m n r")
a, b, c = sp.symbols("a b c")

# ── P01 Bombelli et le nombre i ─────────────────────────────────────────────
ok(sp.discriminant(x**2 - 10 * x + 40, x) == -60, "P01 intro discriminant")
zero((1 + 2 * I) + (4 - I) - (5 + I), "P01 exemple somme")
zero((3 * I) ** 2 + 9, "P01 exemple carré")
zero((1 + 2 * I) * (4 - I) - (6 + 7 * I), "P01 exemple produit")
zero((2 + I) + (3 - 4 * I) - (5 - 3 * I), "P01 1a")
zero((2 + I) * (3 - 4 * I) - (10 - 5 * I), "P01 1b")
zero((1 + I) ** 2 - 2 * I, "P01 1c")
zero((2 + 3 * I) * (2 - 3 * I) - 13, "P01 1d")
zero((I * sqrt(60)) ** 2 + 60, "P01 2a")
s1, s2 = 5 + I * sqrt(15), 5 - I * sqrt(15)
zero(s1 + s2 - 10, "P01 2b somme")
zero(s1 * s2 - 40, "P01 2b produit")
D = sp.symbols("D", negative=True)  # discriminant
zero((I * sqrt(-D)) ** 2 - D, "P01 3a carré")
zero((I * sqrt(-D) / (2 * a)) ** 2 - D / (4 * a**2), "P01 3a quotient")
canon = a * ((x + b / (2 * a)) ** 2 - (b**2 - 4 * a * c) / (4 * a**2))
zero(canon - (a * x**2 + b * x + c), "P01 3 forme canonique")
z1, z2 = (-b - I * sqrt(-D)) / (2 * a), (-b + I * sqrt(-D)) / (2 * a)
zero((a * (x - z1) * (x - z2)).expand().subs(c, 0) - (a * x**2 + b * x + (b**2 - D) / (4 * a)), "P01 3b factorisation")
ok(sp.discriminant(x**2 - 4 * x + 13, x) == -36, "P01 3c discriminant")
ok(set(sp.solve(x**2 - 4 * x + 13, x)) == {2 - 3 * I, 2 + 3 * I}, "P01 3c solutions")
zero((2 + 3 * I) ** 2 - (-5 + 12 * I), "P01 3c carré")
zero(-4 * (2 + 3 * I) - (-8 - 12 * I), "P01 3c vérification")
ok(4**3 == 64 == 15 * 4 + 4, "P01 4a")
zero((2 + I) ** 2 - (3 + 4 * I), "P01 4b carré")
zero((2 + I) ** 3 - (2 + 11 * I), "P01 4b cube")
zero((2 - I) ** 2 - (3 - 4 * I), "P01 4b carré conjugué")
zero((2 - I) ** 3 - (2 - 11 * I), "P01 4b cube conjugué")
ok((2 + I) + (2 - I) == 4, "P01 4c")
zero((x - 4) * (x**2 + 4 * x + 1) - (x**3 - 15 * x - 4), "P01 4d factorisation")
ok(sp.discriminant(x**2 + 4 * x + 1, x) == 12, "P01 4d discriminant")
ok(set(sp.solve(x**3 - 15 * x - 4, x)) == {4, -2 - sqrt(3), -2 + sqrt(3)}, "P01 4d solutions")
arrondi(-2 - sqrt(3), -3.73, 2, "P01 4d approchée 1")
arrondi(-2 + sqrt(3), -0.27, 2, "P01 4d approchée 2")

# ── P02 La formule de Cardan ────────────────────────────────────────────────
ok(cubique(8) == 2 and cubique(-27) == -3, "P02 outil 1 exemples")
zero(sp.root(2, 3) * sp.root(4, 3) - 2, "P02 outil 1 produit")
zero((u + v) ** 3 - (u**3 + v**3 + 3 * u * v * (u + v)), "P02 1a")
zero((u + v) ** 3 - 3 * u * v * (u + v) - (u**3 + v**3), "P02 1b : x³ + px + q = 0 avec p = -3uv, q = -(u³+v³)")
ok((-2) ** 3 == -8 and Rational(-6, 3) == -2, "P02 2a")
ok(sp.discriminant(X**2 - 20 * X - 8, X) == 432, "P02 2b discriminant")
zero(sqrt(432) - 12 * sqrt(3), "P02 2b racine")
ok(set(sp.solve(X**2 - 20 * X - 8, X)) == {10 + 6 * sqrt(3), 10 - 6 * sqrt(3)}, "P02 2b solutions")
zero((10 + 6 * sqrt(3)) * (10 - 6 * sqrt(3)) + 8, "P02 2c produit 100 - 108")
ok(cubique(-8) == -2, "P02 2c uv")
xc = cubique(10 + 6 * sqrt(3)) + cubique(10 - 6 * sqrt(3))
ok(abs(sp.N(xc**3 + 6 * xc - 20, 40)) < 1e-30, "P02 2c solution")
zero((1 + sqrt(3)) ** 2 - (4 + 2 * sqrt(3)), "P02 3a carré")
zero((1 + sqrt(3)) ** 3 - (10 + 6 * sqrt(3)), "P02 3a cube")
zero((1 - sqrt(3)) ** 2 - (4 - 2 * sqrt(3)), "P02 3a carré moins")
zero((1 - sqrt(3)) ** 3 - (10 - 6 * sqrt(3)), "P02 3a cube moins")
ok(abs(sp.N(xc - 2, 40)) < 1e-30, "P02 3a x = 2")
ok(2**3 + 6 * 2 - 20 == 0, "P02 3a vérification")
zero((x - 2) * (x**2 + 2 * x + 10) - (x**3 + 6 * x - 20), "P02 3b factorisation")
ok(sp.discriminant(x**2 + 2 * x + 10, x) == -36, "P02 3b discriminant")
ok(sp.Poly(x**3 + 6 * x - 20, x).count_roots() == 1, "P02 3b une seule solution réelle")
ok(sp.discriminant(X**2 - 2 * X - 1, X) == 8, "P02 4a discriminant")
ok(set(sp.solve(X**2 - 2 * X - 1, X)) == {1 + sqrt(2), 1 - sqrt(2)}, "P02 4a solutions")
zero((1 + sqrt(2)) * (1 - sqrt(2)) + 1, "P02 4a uv")
u4, v4 = cubique(1 + sqrt(2)), cubique(1 - sqrt(2))
x4 = u4 + v4
ok(abs(sp.N(x4**3 + 3 * x4 - 2, 40)) < 1e-30, "P02 4a solution")
ok(not sp.Poly(x**3 + 3 * x - 2, x).factor_list()[1][1:], "P02 4 aucune racine rationnelle")
arrondi(u4, 1.3415, 4, "P02 4b u")
arrondi(v4, -0.7454, 4, "P02 4b v")
arrondi(x4, 0.596, 3, "P02 4b x")
arrondi(0.596**3 + 3 * 0.596 - 2, -0.0003, 4, "P02 4b contrôle 0.596")
arrondi(0.597**3 + 3 * 0.597 - 2, 0.0038, 4, "P02 4b contrôle 0.597")
zero((y - 1) ** 3 - (y**3 - 3 * y**2 + 3 * y - 1), "P02 5a cube")
zero(3 * (y - 1) ** 2 - (3 * y**2 - 6 * y + 3), "P02 5a carré")
zero(9 * (y - 1) - 13 - (9 * y - 22), "P02 5a reste")
P5 = x**3 + 3 * x**2 + 9 * x - 13
zero(P5.subs(x, y - 1) - (y**3 + 6 * y - 20), "P02 5a changement de variable")
ok(P5.subs(x, 1) == 0 and sp.Poly(P5, x).count_roots() == 1, "P02 5b seule solution réelle 1")
ok(Rational(15, 3) == 5 and 5**3 == 125, "P02 6a uv et u³v³")
ok(sp.discriminant(X**2 - 4 * X + 125, X) == -484, "P02 6a discriminant")
ok(4**3 - 15 * 4 - 4 == 0, "P02 6b")

# ── P03 Coefficients et racines au degré 3 ──────────────────────────────────
S1, S2, S3 = a + b + c, a * b + b * c + c * a, a * b * c
zero((x + 2) * x * (x - 2) - (x**3 - 4 * x), "P03 outil 2 exemple")
zero((x - a) * (x - b) - (x**2 - (a + b) * x + a * b), "P03 1a deux facteurs")
zero((x - a) * (x - b) * (x - c) - (x**3 - S1 * x**2 + S2 * x - S3), "P03 1a")
zero(
    (x - a) * (x - b) * (x - c)
    - (x**3 - c * x**2 - (a + b) * x**2 + (a + b) * c * x + a * b * x - a * b * c),
    "P03 1a étape",
)
coefs = sp.Poly(sp.expand((x - a) * (x - b) * (x - c)), x).all_coeffs()
zero(coefs[1] + S1, "P03 1b m")
zero(coefs[2] - S2, "P03 1b n")
zero(coefs[3] + S3, "P03 1b r")
zero(S1**2 - (a**2 + b**2 + c**2 + 2 * S2), "P03 1c")
P2 = x**3 - 4 * x**2 + x + 6
ok(P2.subs(x, -1) == 0, "P03 2b racine -1")
zero((x + 1) * (x**2 - 5 * x + 6) - P2, "P03 2b factorisation")
ok(sp.discriminant(x**2 - 5 * x + 6, x) == 1, "P03 2c discriminant")
ok(set(sp.solve(P2, x)) == {-1, 2, 3}, "P03 2c solutions")
val = {a: -1, b: 2, c: 3}
ok((S1.subs(val), S2.subs(val), S3.subs(val)) == (4, 1, -6), "P03 2c conditions")
ok((Rational(48, 4), Rational(94, 2)) == (12, 47), "P03 3a")
ok(12**2 - 2 * 47 == 50 and sqrt(50) == 5 * sqrt(2), "P03 3b diagonale")
arrondi(5 * sqrt(2), 7.07, 2, "P03 3b approchée")
P3 = x**3 - 12 * x**2 + 47 * x - 60
ok(P3.subs(x, 3) == 0 == 27 - 108 + 141 - 60, "P03 3c racine 3")
zero((x - 3) * (x**2 + p * x + q) - (x**3 + (p - 3) * x**2 + (q - 3 * p) * x - 3 * q), "P03 3c développement")
ok(sp.solve([p - 3 + 12, q - 3 * p - 47, -3 * q + 60], [p, q]) == {p: -9, q: 20}, "P03 3c p et q")
zero((x - 3) * (x**2 - 9 * x + 20) - P3, "P03 3c factorisation")
ok(sp.discriminant(x**2 - 9 * x + 20, x) == 1, "P03 3d discriminant")
ok(set(sp.solve(P3, x)) == {3, 4, 5}, "P03 3d dimensions")
ok(4 * (3 + 4 + 5) == 48 and 2 * (12 + 20 + 15) == 94 and 3 * 4 * 5 == 60, "P03 3d énoncé retrouvé")
ok(9 + 16 + 25 == 50, "P03 3d diagonale")
f = x**3 - 3 * x + 1
ok([f.subs(x, t) for t in (-2, -1, 1, 2)] == [-1, 3, -1, 3], "P03 4a tableau")
rac = sorted(sp.Poly(f, x).nroots(n=40))
ok(len(rac) == 3 and -2 < rac[0] < -1 < rac[1] < 1 < rac[2] < 2, "P03 4a encadrements")
ok(f.subs(x, 0) == 1, "P03 4d f(0)")


def proche(valeur, attendu, label):
    ok(abs(valeur - attendu) < 1e-30, label)


ra, rb, rc = rac
proche(ra + rb + rc, 0, "P03 4b somme")
proche(ra * rb + rb * rc + rc * ra, -3, "P03 4b produits deux à deux")
proche(ra * rb * rc, -1, "P03 4b produit")
proche(sum(t**2 for t in rac), 6, "P03 4c")
proche(sum(1 / t for t in rac), 3, "P03 4d")
for t in rac:
    proche(t**3, 3 * t - 1, "P03 4e t³ = 3t - 1")
proche(sum(t**3 for t in rac), -3, "P03 4e")
app = [-1.879, 0.347, 1.532]
for t, w in zip(rac, app):
    arrondi(t, w, 3, "P03 4f valeur approchée")
arrondi(sum(w**2 for w in app), 5.998, 3, "P03 4f carrés")
arrondi(sum(1 / w for w in app), 3.002, 3, "P03 4f inverses")
arrondi(sum(w**3 for w in app), -2.997, 3, "P03 4f cubes")

# ── Fichiers de la fiche ────────────────────────────────────────────────────
plan = json.loads((ICI / "plan.json").read_text(encoding="utf8"))
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["P01", "P02", "P03"], "plan : P01 à P03")
for d in ("md", "sol", "en", "sol-en"):
    ok({f_.name for f_ in (ICI / d).glob("*.md")} == {f"{k}-guided.md" for k in cles}, f"fichiers de {d}/")


def blocs(chemin):
    """Formules en bloc $$…$$, mots de liaison neutralisés."""
    texte = (ICI / chemin).read_text(encoding="utf8")
    trouves = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    return [t.replace(r"\text{ and }", r"\text{ et }") for t in trouves]


def enligne(chemin):
    """Formules ~…~ du texte, dans l'ordre alphabétique (l'ordre des mots change d'une langue à l'autre)."""
    texte = (ICI / chemin).read_text(encoding="utf8")
    return sorted(re.findall(r"~([^~\n]+)~", texte))


for k in cles:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        A, B = blocs(f"{fr}/{k}-guided.md"), blocs(f"{en}/{k}-guided.md")
        ok(A and A == B, f"{k} : blocs {fr} = {en}")
        A, B = set(enligne(f"{fr}/{k}-guided.md")), set(enligne(f"{en}/{k}-guided.md"))
        ok(A and A == B | (A & {"x"}), f"{k} : formules {fr} = {en} : {A ^ B}")

print(f"✅ {nb} assertions passées")
