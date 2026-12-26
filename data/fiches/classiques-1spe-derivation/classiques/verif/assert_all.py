"""Vérification des résultats des corrigés — « Dérivation · Grands classiques » (1re spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Le programme Python est LU dans les corrigés et exécuté ; celui à trous de l'énoncé
est complété par celui du corrigé (même squelette, vérifié ligne à ligne).
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-derivation/classiques/verif/assert_all.py
"""

import importlib.util
import json
import re
import textwrap
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

DIR = Path(__file__).resolve().parent.parent
n = 0
x, a, h, k, R, r = sp.symbols("x a h k R r", positive=True)
X, H, b, c, d = sp.symbols("X H b c d", real=True)
A3 = sp.symbols("A3", real=True, nonzero=True)
Q = sp.Rational
rac = sp.sqrt


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def nul(expr, label):
    ok(sp.simplify(sp.expand(expr)) == 0, label)


def arrondi(expr, decimales, attendu, label):
    ok(f"{sp.N(expr, 40):.{decimales}f}" == attendu, label)


def tangente(f, v, a0, t):
    """Ordonnée, à l'abscisse t, de la tangente à la courbe de f au point d'abscisse a0."""
    return f.subs(v, a0) + sp.diff(f, v).subs(v, a0) * (t - a0)


def programmes(dossier, nom):
    texte = (DIR / dossier / f"{nom}.md").read_text()
    return [textwrap.dedent(p) for p in re.findall(r"^[ ]*```python\n(.*?)^[ ]*```", texte, re.S | re.M)]


def meme_squelette(trous, complet):
    """Le programme à trous, trous remplis, est bien celui du corrigé."""
    u, v = trous.splitlines(), complet.splitlines()
    return len(u) == len(v) and all(
        re.fullmatch(".+".join(re.escape(m) for m in re.split(r" ?\.{3,} ?", p)), q) if "..." in p else p == q
        for p, q in zip(u, v)
    )


# ── Fichiers : FR et EN au complet, mêmes programmes, mêmes formules hors texte ─
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C06", "C01", "C02", "C03", "C05", "C04"], "plan : six exercices")
attendus = {f"{cle}-{v}" for cle in cles for v in ("guided", "autonomous")}
for dossier in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / dossier).glob("*.md")} == attendus, f"fichiers de {dossier}/")
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(programmes(fr, nom) == programmes(en, nom), f"{nom} programmes {fr} = {en}")
        blocs = [re.findall(r"^\s*\$\$.*\$\$$", (DIR / z / f"{nom}.md").read_text(), re.M) for z in (fr, en)]
        ok(blocs[0] == blocs[1], f"{nom} formules centrées {fr} = {en}")

# ── Figures : les blocs des énoncés sont ceux de figures.py ─────────────────
spec = importlib.util.spec_from_file_location("figures", DIR / "verif/figures.py")
figures = importlib.util.module_from_spec(spec)
spec.loader.exec_module(figures)
for nom, fig in figures.FIGURES.items():
    ok(fig() in (DIR / "md" / f"{nom}.md").read_text(), f"{nom} figure FR")
    ok(fig(en=True) in (DIR / "en" / f"{nom}.md").read_text(), f"{nom} figure EN")

# ── C06 calculer sans machine ───────────────────────────────────────────────
f = rac(x)
ok(f.subs(x, 1) == 1 and sp.diff(f, x).subs(x, 1) == Q(1, 2), "C06 f(1), f'(1)")
nul(tangente(f, x, 1, 1 + h) - (1 + h / 2), "C06 formule 1+h/2")
ok(1 + Q(2, 100) / 2 == Q(101, 100), "C06 √1.02 ≈ 1.01")
ok(1 - Q(2, 100) / 2 == Q(99, 100), "C06 √0.98 ≈ 0.99")
nul((1 + h / 2) ** 2 - (1 + h + h**2 / 4), "C06 développement")
ecart = 1 + h / 2 - rac(1 + h)
nul(ecart * (1 + h / 2 + rac(1 + h)) - h**2 / 4, "C06 quantité conjuguée")
for v in (Q(0), Q(1, 49), Q(2, 100), Q(4, 100), Q(1), Q(3), Q(100)):
    ok(0 <= ecart.subs(h, v) <= v**2 / 8, f"C06 encadrement h={v}")
    ok(1 + v / 2 + rac(1 + v) >= 2, f"C06 somme >= 2, h={v}")
ok(Q(2, 100) ** 2 / 8 == Q(5, 100000), "C06 majorant 0.00005")
ok(0 < Q(101, 100) - rac(Q(102, 100)) <= Q(5, 100000), "C06 erreur √1.02")
ok(rac(50) == 7 * rac(1 + Q(1, 49)), "C06 √50")
ok(7 * (1 + Q(1, 98)) == 7 + Q(1, 14), "C06 7+1/14")
arrondi(7 + Q(1, 14), 4, "7.0714", "C06 7.0714")
ok(7 * Q(1, 49) ** 2 / 8 == Q(1, 8 * 343) == Q(1, 2744) < Q(4, 10000), "C06 majorant √50")
ok(0 < 7 + Q(1, 14) - rac(50) <= Q(1, 2744), "C06 erreur √50")
ok(25 * Q(104, 100) == 26 and 5 * Q(102, 100) == Q(51, 10), "C06 √26 ≈ 5.1")
ok(5 * Q(4, 100) ** 2 / 8 == 5 * Q(2, 10000) == Q(1, 1000), "C06 majorant √26")
ok(0 < Q(51, 10) - rac(26) <= Q(1, 1000), "C06 erreur √26")
ok(1 + Q(3, 2) == Q(5, 2) and rac(1 + 3) == 2 and ecart.subs(h, 3) == Q(1, 2), "C06 h=3")
nul(tangente(x**3, x, 1, 1 + h) - (1 + 3 * h), "C06 (1+h)³ ≈ 1+3h")
nul(tangente(1 / x, x, 1, 1 + h) - (1 - h), "C06 1/(1+h) ≈ 1-h")
nul((1 + h) ** 3 - (1 + 3 * h) - (3 * h**2 + h**3), "C06 écart cube")
nul(1 / (1 + h) - (1 - h) - h**2 / (1 + h), "C06 écart inverse")
arrondi(1 / Q(102, 100), 2, "0.98", "C06 1/1.02")
ok(Q(101, 100) ** 3 == Q(1030301, 1000000), "C06 1.01³")
arrondi(rac(Q(104, 100)) - 1, 4, "0.0198", "C06 taux 1.98 %")
ok(rac(Q(104, 100)) < Q(102, 100), "C06 √1.04 ≈ 1.02")

# ── C01 Newton ──────────────────────────────────────────────────────────────
f = x**3 - 2
alpha = sp.cbrt(2)
nul(sp.diff(f, x) - 3 * x**2, "C01 f'")
ok(f.subs(x, 1) == -1 and f.subs(x, 2) == 6 and sp.simplify(f.subs(x, alpha)) == 0, "C01 f(1), f(2), f(α)")
ok(1 < alpha < 2, "C01 1<α<2")
nul(tangente(f, x, 2, X) - (12 * X - 18), "C01 tangente en 2")
ok(sp.solve(12 * X - 18, X) == [Q(3, 2)], "C01 point (3/2 ; 0)")
nul(tangente(f, x, a, X) - (3 * a**2 * X - 2 * a**3 - 2), "C01 tangente en a")
suivant = (2 * a**3 + 2) / (3 * a**2)
nul(sp.solve(3 * a**2 * X - 2 * a**3 - 2, X)[0] - suivant, "C01 intersection")
nul(a - f.subs(x, a) / sp.diff(f, x).subs(x, a) - suivant, "C01 a-f(a)/f'(a)")
xs = [F(2)]
for _ in range(6):
    xs.append((2 * xs[-1] ** 3 + 2) / (3 * xs[-1] ** 2))
ok(xs[1] == F(18, 12) == F(3, 2) and xs[2] == F(35, 27), "C01 x_1, x_2")
ok((2 * F(27, 8) + 2, 3 * F(9, 4)) == (F(35, 4), F(27, 4)), "C01 calcul de x_2")
arrondi(Q(35, 27), 4, "1.2963", "C01 x_2 à 4 décimales")
for i, v in ((2, "1.296296"), (3, "1.260932"), (4, "1.259922"), (5, "1.259921")):
    arrondi(Q(xs[i].numerator, xs[i].denominator), 6, v, f"C01 x_{i}")
for nom in ("C01-guided", "C01-autonomous"):
    (prog,) = programmes("sol", nom)
    espace = {}
    exec(prog, espace)
    ok(all(abs(espace["newton"](i) - float(xs[i])) < 1e-12 for i in range(6)), f"{nom} newton(n)")
ok(meme_squelette(programmes("md", "C01-guided")[0], programmes("sol", "C01-guided")[0]), "C01 programme à trous complété")
nul((x - a) ** 2 * (x + 2 * a) - (x**3 - 3 * a**2 * x + 2 * a**3), "C01 développement")
nul((x**2 - 2 * a * x + a**2) * (x + 2 * a) - (x**3 + 2 * a * x**2 - 2 * a * x**2 - 4 * a**2 * x + a**2 * x + 2 * a**3), "C01 ligne intermédiaire")
nul(f - (3 * a**2 * x - 2 * a**3 - 2) - (x - a) ** 2 * (x + 2 * a), "C01 courbe - tangente")
nul(suivant - a + (a**3 - 2) / (3 * a**2), "C01 x_{n+1}-x_n")
ok(all(v**3 >= 2 for v in xs), "C01 x_n >= α")
ok(all(u > v for u, v in zip(xs, xs[1:])), "C01 (x_n) décroissante")
arrondi(Q(125992, 100000) ** 3, 6, "1.999995", "C01 1.25992³")
arrondi(Q(125993, 100000) ** 3, 6, "2.000043", "C01 1.25993³")
ok(F(125992, 100000) ** 3 < 2 < F(125993, 100000) ** 3, "C01 encadrement de α")
ok(xs[4] < F(1259922, 1000000), "C01 x_4 < 1.259922")
ok(0 <= sp.N(Q(xs[4].numerator, xs[4].denominator) - alpha, 40) < Q(2, 1000000), "C01 erreur sur x_4")

# ── C02 miroir parabolique ──────────────────────────────────────────────────
f = x**2 / 4
ok(f.subs(x, 4) == 4 and sp.diff(f, x).subs(x, 4) == 2, "C02 M(4;4), f'(4)=2")
nul(tangente(f, x, 4, X) - (2 * X - 4), "C02 tangente en 4")
ok(tangente(f, x, 4, 0) == -4, "C02 T(0;-4)")
ok(rac(16 + 9) == 5 == 1 - (-4), "C02 FM=FT=5")
nul(tangente(f, x, a, X) - (a * X / 2 - a**2 / 4), "C02 tangente en a")
nul(tangente(f, x, a, 0) + a**2 / 4, "C02 T")
nul(a**2 + (a**2 / 4 - 1) ** 2 - (a**2 / 4 + 1) ** 2, "C02 FM²=FT²")
nul((a**2 / 4) ** 2 + a**2 / 2 + 1 - (a**2 / 4 + 1) ** 2, "C02 ligne intermédiaire")
ok(sp.diff(f, x).subs(x, 0) == 0, "C02 tangente horizontale en O")
g = k * x**2
nul(tangente(g, x, a, X) - (2 * k * a * X - k * a**2), "C02 tangente à y=kx²")
nul(tangente(g, x, a, 0) + k * a**2, "C02 T, cas général")
nul(2 * k * a**2 / (4 * k) - a**2 / 2, "C02 double produit")
nul(a**2 + (k * a**2 - 1 / (4 * k)) ** 2 - (k * a**2 + 1 / (4 * k)) ** 2, "C02 FM=FT, cas général")
# La réflexion elle-même : le symétrique de la direction du rayon par rapport à la tangente pointe vers F.
u = sp.Matrix([1, 2 * k * a])  # direction de la tangente
i = sp.Matrix([0, -1])  # rayon descendant
refl = 2 * i.dot(u) / u.dot(u) * u - i
vers_f = sp.Matrix([-a, 1 / (4 * k) - k * a**2])
nul(refl[0] * vers_f[1] - refl[1] * vers_f[0], "C02 rayon réfléchi colinéaire à MF")
ok(sp.simplify(refl.dot(vers_f) * (1 + 4 * k**2 * a**2)).subs({a: 3, k: Q(1, 4)}) > 0, "C02 rayon réfléchi de même sens que MF")
ok(Q(10, 40**2) == Q(1, 160) and 1 / (4 * Q(1, 160)) == 40, "C02 antenne")

# ── C03 hyperbole ───────────────────────────────────────────────────────────
f = 1 / x
ok(f.subs(x, 2) == Q(1, 2) and sp.diff(f, x).subs(x, 2) == -Q(1, 4), "C03 f(2), f'(2)")
nul(tangente(f, x, 2, X) - (-X / 4 + 1), "C03 tangente en 2")
ok(tangente(f, x, 2, 4) == 0 and tangente(f, x, 2, 0) == 1 and Q(4 * 1, 2) == 2, "C03 A(4;0), B(0;1), aire 2")
nul(tangente(f, x, a, X) - (-X / a**2 + 2 / a), "C03 tangente en a")
nul(tangente(f, x, a, 2 * a), "C03 A(2a;0)")
nul(tangente(f, x, a, 0) - 2 / a, "C03 B(0;2/a)")
nul(2 * a * (2 / a) / 2 - 2, "C03 aire 2")
nul((2 / a) / 2 - f.subs(x, a), "C03 M milieu de [AB]")
nul(1 / x - (-x / a**2 + 2 / a) - (x - a) ** 2 / (a**2 * x), "C03 courbe - tangente")
AB2 = 4 * a**2 + 4 / a**2
nul((2 * a) ** 2 + (2 / a) ** 2 - AB2, "C03 AB²")
nul(4 * (a - 1 / a) ** 2 + 8 - AB2, "C03 AB², forme avec un carré")
ok(sp.solve(a - 1 / a, a) == [1] and rac(AB2.subs(a, 1)) == 2 * rac(2), "C03 minimum 2√2 pour a=1")
g = k / x
nul(tangente(g, x, a, X) - (-k * X / a**2 + 2 * k / a), "C03 tangente à y=k/x")
nul(tangente(g, x, a, 2 * a), "C03 A(2a;0), cas k")
nul(2 * a * tangente(g, x, a, 0) / 2 - 2 * k, "C03 aire 2k")

# ── C05 cubique ─────────────────────────────────────────────────────────────
f = X**3 - 3 * X**2 + 1
f1 = sp.diff(f, X)
nul(f1 - 3 * X * (X - 2), "C05 f'")
ok(f.subs(X, 0) == 1 and f.subs(X, 2) == -3, "C05 f(0), f(2)")
ok(f1.subs(X, -1) > 0 > f1.subs(X, 1) and f1.subs(X, 3) > 0, "C05 signe de f'")
ok(-Q(-6, 2 * 3) == 1 and f1.subs(X, 1) == -3, "C05 pente minimale")
nul(f1 - (3 * (X - 1) ** 2 - 3), "C05 f' minimale en 1")
ok(f.subs(X, 1) == -1, "C05 Ω(1;-1)")
nul(tangente(f, X, 1, H) - (-3 * H + 2), "C05 tangente en Ω")
nul(f.subs(X, 1 + H) - (H**3 - 3 * H - 1), "C05 f(1+h)")
nul(f.subs(X, 1 - H) - (-(H**3) + 3 * H - 1), "C05 f(1-h)")
nul(f.subs(X, 1 + H) + f.subs(X, 1 - H) + 2, "C05 somme -2")
g = f.subs(X, 1 + H) - f.subs(X, 1)
nul(g - (H**3 - 3 * H), "C05 g(h)")
nul(g.subs(H, -H) + g, "C05 g impaire")
nul(f - (-3 * X + 2) - (X - 1) ** 3, "C05 (x-1)³")
nul((X - 1) ** 3 - (X**3 - 3 * X**2 + 3 * X - 1), "C05 développement")
u = A3 * X**3 + b * X**2 + c * X + d
u1 = sp.diff(u, X)
x0 = -b / (3 * A3)
nul(u1 - (3 * A3 * X**2 + 2 * b * X + c), "C05 u'")
nul(sp.diff(u1, X).subs(X, x0), "C05 extremum de u' en x_0")
nul(u.subs(X, x0 + H) - (A3 * H**3 + u1.subs(X, x0) * H + u.subs(X, x0)), "C05 u(x_0+h)")
z = sp.symbols("z")
nul(u.subs(X, z + H) - (A3 * H**3 + (3 * A3 * z + b) * H**2 + (3 * A3 * z**2 + 2 * b * z + c) * H + u.subs(X, z)), "C05 développement général")
nul(u.subs(X, x0 + H) + u.subs(X, x0 - H) - 2 * u.subs(X, x0), "C05 centre de symétrie")

# ── C04 cylindre dans une sphère ────────────────────────────────────────────
r2 = 36 - x**2 / 4
V = sp.pi * (36 * x - x**3 / 4)
nul(sp.pi * r2 * x - V, "C04 V(x)")
nul(sp.diff(V, x) - sp.pi * (36 - 3 * x**2 / 4), "C04 V'")
nul(sp.diff(V, x) - 3 * sp.pi / 4 * (48 - x**2), "C04 V' factorisée")
xm = 4 * rac(3)
ok(rac(48) == xm and 0 < xm < 12, "C04 x=4√3")
ok(sp.diff(V, x).subs(x, 6) > 0 > sp.diff(V, x).subs(x, 7), "C04 signe de V'")
ok(r2.subs(x, xm) == 24 and rac(24) == 2 * rac(6), "C04 r=2√6")
nul(V.subs(x, xm) - 96 * rac(3) * sp.pi, "C04 volume maximal")
arrondi(xm, 2, "6.93", "C04 hauteur")
arrondi(2 * rac(6), 2, "4.90", "C04 rayon")
arrondi(96 * rac(3) * sp.pi, 1, "522.4", "C04 volume arrondi")
sphere = Q(4, 3) * sp.pi * 6**3
nul(sphere - 288 * sp.pi, "C04 sphère")
arrondi(sphere, 1, "904.8", "C04 sphère arrondie")
nul(V.subs(x, xm) / sphere - rac(3) / 3, "C04 rapport √3/3")
arrondi(rac(3) / 3, 3, "0.577", "C04 57.7 %")
nul(2 * 2 * rac(6) / xm - rac(2), "C04 diamètre/hauteur")
VR = sp.pi * (R**2 * x - x**3 / 4)
nul(sp.pi * (R**2 - x**2 / 4) * x - VR, "C04 V, rayon R")
nul(sp.diff(VR, x) - 3 * sp.pi / 4 * (4 * R**2 / 3 - x**2), "C04 V', rayon R")
xR = 2 * R / rac(3)
nul(sp.diff(VR, x).subs(x, xR), "C04 V'(2R/√3)=0")
nul(xR.subs(R, 6) - xm, "C04 cohérence R=6")
rR2 = R**2 - xR**2 / 4
nul(rR2 - 2 * R**2 / 3, "C04 r², rayon R")
nul(VR.subs(x, xR) / (Q(4, 3) * sp.pi * R**3) - rac(3) / 3, "C04 rapport, rayon R")
nul(4 * rR2 / xR**2 - 2, "C04 (diamètre/hauteur)²=2")

print(f"✅ {n} assertions")
