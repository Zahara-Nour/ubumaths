"""Vérification des résultats des corrigés — « Fonction exponentielle · Grands classiques » (1re spé).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes Python sont LUS dans les corrigés et exécutés ; ceux à trous des énoncés
sont complétés par ceux du corrigé (même squelette, vérifié ligne à ligne).
Usage : <python avec sympy> -I data/fiches/classiques-1spe-exponentielle/classiques/verif/assert_all.py
"""

import contextlib
import io
import json
import math
import re
import textwrap
from fractions import Fraction as F
from pathlib import Path

import sympy as sp

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
n = 0
x, a, t, h, m = sp.symbols("x a t h m", real=True)
N = sp.symbols("n", positive=True)


def ok(cond, label):
    global n
    assert cond, label
    n += 1


def nul(expr, label):
    ok(sp.simplify(sp.expand(expr)) == 0, label)


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, genre):
    motif = rf"^[ ]*```{genre}\n(.*?)^[ ]*```"
    return [textwrap.dedent(b) for b in re.findall(motif, lire(dossier, nom), re.S | re.M)]


def lancer(code):
    """Exécute un programme de corrigé ; rend (espace de noms, sortie)."""
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


def meme_squelette(trous, complet):
    """Le programme à trous, trous remplis, est bien celui du corrigé."""
    p, q = trous.splitlines(), complet.splitlines()
    return len(p) == len(q) and all(
        re.fullmatch(".+".join(re.escape(z) for z in re.split(r"\.{3,}", u)), v) if "..." in u else u == v
        for u, v in zip(p, q)
    )


def ecrit(nom, *textes):
    """Chaque valeur vérifiée est bien celle qui est écrite, dans les deux langues."""
    for d in ("sol", "sol-en"):
        for texte in textes:
            ok(texte in lire(d, nom), f"{nom} {d} : « {texte} » absent")


def arrondi(valeur, texte):
    """`texte` est l'arrondi de `valeur`, avec autant de décimales."""
    dec = len(texte.partition(".")[2])
    return f"{float(valeur):.{dec}f}" == texte


# ── Fichiers : FR et EN au complet, mêmes programmes, mêmes figures ─────────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C02", "C04", "C03", "C01", "C05"], "plan : C01 à C05")
attendus = {f"{c}-guided" for c in cles} | {f"{c}-autonomous" for c in ("C01", "C02", "C04", "C05")}
for d in DOSSIERS:
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def sans_description(bloc):
    return re.sub(r"^description:.*$", "", bloc, flags=re.M)


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(blocs(fr, nom, "python") == blocs(en, nom, "python"), f"{nom} programmes {fr} = {en}")
        ok(blocs(fr, nom, "variation") == blocs(en, nom, "variation"), f"{nom} tableaux {fr} = {en}")
        for genre in ("courbe", "figure"):
            b_fr, b_en = blocs(fr, nom, genre), blocs(en, nom, genre)
            ok([*map(sans_description, b_fr)] == [*map(sans_description, b_en)], f"{nom} {genre} {fr} = {en}")
            ok(all(u != v for u, v in zip(b_fr, b_en)), f"{nom} {genre} description traduite")
        # Mêmes nombres dans le même ordre, à l'ordre des mots près
        nombres = [sorted(re.findall(r"\d+(?:\.\d+)?", lire(d, nom))) for d in (fr, en)]
        ok(nombres[0] == nombres[1], f"{nom} mêmes nombres {fr} = {en} : {set(nombres[0]) ^ set(nombres[1])}")
        for d in (fr, en):
            ok(not re.search(r"\\ln|\\lim|\\log|converge|conve[xc]|récurrence|by induction|boxed|\\quad", lire(d, nom)), f"{nom} {d} hors programme")
    if "..." in "".join(blocs("md", nom, "python")):
        ok(meme_squelette(blocs("md", nom, "python")[0], blocs("sol", nom, "python")[0]), f"{nom} programme à trous complété")

# ── C02 méthode d'Euler ─────────────────────────────────────────────────────
y = [F(1)]
for k in range(4):
    y.append(y[-1] * F(3, 2))
ok([float(v) for v in y] == [1, 1.5, 2.25, 3.375, 5.0625], "C02 y_0 à y_4")
ok(all(y[k] == (1 + F(1, 2)) ** k for k in range(5)), "C02 y_k=(1+h)^k")
ok(all(float(v) < math.exp(k / 2) for k, v in enumerate(y) if k), "C02 points sous la courbe")
# Tout segment de la ligne brisée est sous la courbe (hors départ)
for k in range(4):
    for j in range(0 if k else 1, 51):
        u = j / 50
        ok(float(y[k] + (y[k + 1] - y[k]) * F(j, 50)) < math.exp((k + u) / 2), "C02 ligne brisée sous la courbe")
ok(arrondi(math.exp(2), "7.389"), "C02 e²")
nul((1 + 1 / N) * (1 - 1 / N) - (1 - 1 / N**2), "C02 produit des facteurs")
for q, y_n, ecart in ((10, "2.5937", "0.1245"), (100, "2.7048", "0.0135"), (1000, "2.7169", "0.0014")):
    v = (1 + F(1, q)) ** q
    ok(arrondi(v, y_n), f"C02 y_n pour n={q}")
    ok(arrondi(math.e - float(v), ecart), f"C02 écart pour n={q}")
    ok(v * (1 - F(1, q)) ** q == (1 - F(1, q * q)) ** q, f"C02 produit pour n={q}")
e_n = [math.e - (1 + 1 / 10**k) ** (10**k) for k in (1, 2, 3)]
ok(all(9 < u / v < 10.1 for u, v in zip(e_n, e_n[1:])), "C02 écart divisé par 10 environ")
ok(arrondi(0.99**100, "0.3660") and arrondi(1 / math.e, "0.3679"), "C02 f(-1)")
ok(arrondi(1 / math.e - 0.99**100, "0.002"), "C02 écart en -1")
ok(arrondi((1 - 1e-4) ** 100, "0.990") and arrondi((1 - 1e-6) ** 1000, "0.999"), "C02 produits")
ok(arrondi(math.e, "2.7183"), "C02 e")
for nom in ("C02-guided", "C02-autonomous"):
    euler = lancer(blocs("sol", nom, "python")[0])[0]["euler"]
    ok(euler(0.5, 4) == ([0, 0.5, 1, 1.5, 2], [1, 1.5, 2.25, 3.375, 5.0625]), f"{nom} euler(0.5, 4)")
    X, Y = euler(0.01, 100)
    ok(math.isclose(X[-1], 1) and arrondi(Y[-1], "2.7048") and len(X) == len(Y) == 101, f"{nom} euler(0.01, 100)")
    X, Y = euler(-0.01, 100)
    ok(math.isclose(X[-1], -1) and arrondi(Y[-1], "0.3660"), f"{nom} euler(-0.01, 100)")
    for q in (10, 100, 1000):
        X, Y = euler(1 / q, q)
        ok(math.isclose(X[-1], 1) and math.isclose(Y[-1], (1 + 1 / q) ** q), f"{nom} euler(1/{q}, {q})")
    courbe = blocs("sol", nom, "courbe")[0]
    donnees = re.search(r"^données: (.*?)   bleu$", courbe, re.M).group(1)
    points = [tuple(map(float, z.split(" ; "))) for z in re.findall(r"\(([^)]*)\)", donnees)]
    ok(points == [(k / 2, float(v)) for k, v in enumerate(y)] and "f(x) = e^x " in courbe, f"{nom} dessin")
    ecrit(nom, "$5.0625$", "$2.5937$ | $2.7048$ | $2.7169$", "$0.1245$ | $0.0135$ | $0.0014$", r"\approx0.3660", r"\approx0.3679", r"e^2\approx7.389", "~0.990~", "~0.999~")

# ── C04 une seule fonction égale à sa dérivée ───────────────────────────────
# E est une fonction INCONNUE : on n'injecte que E'=E, comme dans l'énoncé.
E, f, u = sp.Function("E"), sp.Function("f"), sp.Function("u")


def avec_regles(expr):
    """Remplace E'(x), f'(x) et u'(x) par leurs valeurs imposées ; rien d'autre."""
    expr = expr.subs(sp.Derivative(f(x), x), f(x)).subs(sp.Derivative(u(x), x), -2 * u(x))
    return expr.subs(sp.Derivative(E(x), x), E(x))


moins, translate = sp.Function("M"), sp.Function("T")  # M(x)=exp(-x), M'=-M ; T(x)=exp(x+a), T'=T
derivee_h = sp.diff(E(x) * moins(x), x).subs(sp.Derivative(moins(x), x), -moins(x))
nul(avec_regles(derivee_h), "C04 h'=0")
nul(avec_regles(sp.diff(f(x) / E(x), x)), "C04 q'=0")
Ea = sp.symbols("Ea", nonzero=True)
nul(sp.diff(translate(x) / Ea, x).subs(sp.Derivative(translate(x), x), translate(x)) - translate(x) / Ea, "C04 g'=g")
nul(avec_regles(sp.diff(E(x) * E(x), x)) - 2 * E(x) * E(x), "C04 dérivée de exp(2x)")
nul(avec_regles(sp.diff(u(x) * E(x) ** 2, x)), "C04 w'=0")
inverse = avec_regles(sp.diff(5 / E(x) ** 2, x))
nul(inverse + 2 * 5 / E(x) ** 2, "C04 5/exp(2x) convient")
nul(avec_regles(sp.diff(3 * E(x), x)) - 3 * E(x), "C04 3exp est égale à sa dérivée")
ok(3 * sp.exp(0) == 3 != 1, "C04 v(0)=3")
sol = 5 * sp.exp(-2 * x)
ok(sol.subs(x, 0) == 5 and sp.simplify(sp.diff(sol, x) + 2 * sol) == 0, "C04 solution 5e^(-2x)")
nul(sp.exp(x + a) - sp.exp(x) * sp.exp(a), "C04 exp(x+a)")
for d in DOSSIERS:  # ni signe ni règle de calcul invoqués
    for nom in ("C04-guided", "C04-autonomous"):
        ok(not re.search(r"strictement positi|croissant|strictly positive|increasing", lire(d, nom)), f"{nom} {d} : signe ou variations utilisés")
for nom in ("C04-guided", "C04-autonomous"):
    ecrit(nom, r"x\mapsto5\exp(-2x)", r"x\mapsto5e^{-2x}", r"\exp(-x)=\dfrac{1}{\exp(x)}")

# ── C03 intérêts de Bernoulli ───────────────────────────────────────────────


def c(q):
    return (1 + F(1, q)) ** q


ok(c(1) == 2 and c(2) == F(9, 4) == F("2.25"), "C03 u_1, u_2")
ok(arrondi(c(12), "2.6130") and arrondi(c(365), "2.7146"), "C03 u_12, u_365")
ok(round(100 * float(c(365) - c(12))) == 10, "C03 10 centimes")
g = sp.exp(x) - 1 - x
nul(sp.diff(g, x) - (sp.exp(x) - 1), "C03 f'")
ok(sp.solveset(sp.diff(g, x), x, sp.S.Reals) == sp.FiniteSet(0) and g.subs(x, 0) == 0, "C03 minimum 0 en 0")
ok(all(math.exp(k / 10) - 1 - k / 10 > 0 for k in range(-100, 101) if k), "C03 e^x>1+x hors de 0")
nul(sp.exp(x).diff(x).subs(x, 0) * x + 1 - (1 + x), "C03 tangente en 0")
nul(1 - 1 / (N + 1) - N / (N + 1), "C03 1-1/(n+1)")
for q in [*range(1, 60), 100, 365, 1000]:
    u_n = c(q)
    e_ = sp.E.evalf(40)
    ok(sp.Rational(u_n.numerator, u_n.denominator) < e_, f"C03 u_{q}<e")
    haut = u_n * (1 + F(1, q))
    ok(haut == (1 + F(1, q)) ** (q + 1) and sp.Rational(haut.numerator, haut.denominator) > e_, f"C03 e<u_{q}(1+1/{q})")
    ok(0 < math.e - float(u_n) < float(u_n) / q < 3 / q, f"C03 0<e-u_{q}<3/{q}")
ok(F("1.2") ** 6 == F("2.985984") < 3, "C03 1.2^6")
ok(arrondi(3 / 365, "0.0082") and 3 / 365 < 0.01 and math.e < 2.72, "C03 moins d'un centime")
_, sortie = lancer(blocs("sol", "C03-guided", "python")[0]) if blocs("sol", "C03-guided", "python") else lancer(blocs("md", "C03-guided", "python")[0])
affiche = {int(k): v for k, v in (ligne.split() for ligne in sortie.splitlines())}
ok(list(affiche) == list(range(1, 17)), "C03 16 lignes affichées")
for k, texte in ((1, "2.59374"), (2, "2.70481"), (3, "2.71692"), (6, "2.71828")):
    ok(arrondi(affiche[k], texte), f"C03 k={k}")
v = [float(affiche[k]) for k in range(1, 17)]
ok(all(p < q for p, q in zip(v[:6], v[1:6])) and arrondi(math.e, "2.718282"), "C03 croissant de k=1 à 6")
ok(arrondi(affiche[15], "3.035") and affiche[16] == "1.0", "C03 k=15 et k=16")
ok(v[14] > math.e and math.e - v[15] > 1 > 3 / 10**16, "C03 résultats impossibles")
ok(all(z < math.e for z in v[:8]) and all(z > math.e for z in v[8:12]), "C03 dépasse e à partir de k=9")
ok(1 + 1 / 10**16 == 1 and 1 + 1 / 10**15 != 1, "C03 arrondi à 1")
ok(F(1 + 1 / 10**15) != 1 + F(1, 10**15), "C03 1+10^-15 mal arrondi")
ok(len(str(10**16 + 1)) == 17, "C03 17 chiffres significatifs")
ok(all((1 + 0.03 / q) ** q < math.exp(0.03) for q in (1, 12, 365, 10000)), "C03 (1+x/n)^n<e^x")
ok(arrondi(math.exp(0.03), "1.03045") and 0 < math.exp(0.03) - 1.03 < 0.0005, "C03 au plus 0.05 centime")
ecrit("C03-guided", "2.6130", "2.7146", "2.985984", "0.0082", "1.03045", "~0.0005~", "~0.05~", "~3.035~", "`1.0`", "$2.59374$ | $2.70481$ | $2.71692$ | $2.71828$")

# ── C01 carbone 14 ──────────────────────────────────────────────────────────
L = F("0.000121")
ok(L == F("1.21") / 10**4 and 5730 * L == F("0.69333"), "C01 5730λ")
p = lambda s: math.exp(-float(L) * s)  # noqa: E731
ok(arrondi(p(5730), "0.4999") and abs(p(5730) - 0.5) < 0.001, "C01 λ convient")
lam = sp.log(2) / 5730  # valeur exacte de λ, pour contrôle seulement
ps = sp.exp(-lam * t)
nul(sp.simplify(ps.subs(t, t + 5730) / ps) - sp.Rational(1, 2), "C01 p(t+5730)=p(t)/2")
ok(all(sp.simplify(ps.subs(t, 5730 * k)) == sp.Rational(1, 2**k) for k in range(12)), "C01 p(5730n)=(1/2)^n")
l_ = sp.symbols("lambda", positive=True)
nul(sp.diff(sp.exp(-l_ * t), t) + l_ * sp.exp(-l_ * t), "C01 p'=-λp")
ok(all(math.isclose(p(s) - p(s + 1), float(L) * p(s), rel_tol=1e-3) for s in (0, 100, 5000, 50000)), "C01 perte par an")
ok(100 * L == F("0.0121") and arrondi(math.exp(-0.0121), "0.988") and arrondi(100 * (1 - math.exp(-0.0121)), "1.2"), "C01 1.2 % par siècle")
for nom in ("C01-guided", "C01-autonomous"):
    age = lancer(blocs("sol", nom, "python")[0])[0]["age"]
    for q, attendu in ((0.53, 5247), (0.54, 5093), (0.52, 5405)):
        ok(age(q) == attendu and p(attendu) <= q < p(attendu - 1), f"{nom} age({q})={attendu}")
        ok(math.ceil(-math.log(q) / float(L)) == attendu, f"{nom} age({q}) par une autre voie")
    ecrit(nom, "`age(0.53)`", "`5247`", "`5093`", "`5405`", "~5090~", "~5410~", "0.69333", r"\approx0.4999", r"e^{-6.05}\approx0.0024")
ok(5090 <= 5093 and 5405 <= 5410 and round((5405 - 5093) / 100) == 3, "C01 300 ans environ")
ok(50000 * L == F("6.05") and arrondi(p(50000), "0.0024") and arrondi(100 * p(50000), "0.24"), "C01 50 000 ans")
ok(11500 < F(66 * 10**6, 5730) < 11600, "C01 11 500 demi-vies")
courbe = blocs("sol", "C01-guided", "courbe")[0]
points = re.findall(r"[A-C]\((\d+) ; ([\d.]+)\)", re.search(r"^points: (.*)$", courbe, re.M).group(1))
ok([(int(s), F(q)) for s, q in points] == [(5730 * k, F(1, 2**k)) for k in (1, 2, 3)], "C01 points du dessin")
ok(all(abs(p(int(s)) - float(q)) < 0.001 for s, q in points) and "e^(-0.000121*x)" in courbe, "C01 points sur la courbe")

# ── C05 chaînette ───────────────────────────────────────────────────────────
ch = (sp.exp(x) + sp.exp(-x)) / 2
dch = (sp.exp(x) - sp.exp(-x)) / 2
nul(ch.subs(x, -x) - ch, "C05 f(-x)=f(x)")
nul(sp.diff(ch, x) - dch, "C05 f'")
ok(all((float(dch.subs(x, k / 10)) > 0) == (k > 0) for k in range(-10, 11) if k) and dch.subs(x, 0) == 0, "C05 signe de f'")
ok(ch.subs(x, 0) == 1, "C05 f(0)=1")
f1, f05 = float(ch.subs(x, 1)), float(ch.subs(x, 0.5))
ok(arrondi(f1, "1.5431") and arrondi(10 * f1, "15.43") and arrondi(10 * (f1 - 1), "5.43"), "C05 hauteurs et flèche")
ok(F("15.43") - 10 == F("5.43"), "C05 15.43-10")
p05 = 1 + 0.25 * (f1 - 1)
ok(arrondi(f1 - 1, "0.5431") and arrondi(f05, "1.1276") and arrondi(p05, "1.1358"), "C05 parabole")
ok(arrondi(p05 - f05, "0.0081") and arrondi(1000 * (p05 - f05), "8"), "C05 8 cm")
nul(ch**2 - (sp.exp(2 * x) + 2 + sp.exp(-2 * x)) / 4, "C05 f²")
nul(dch**2 - (sp.exp(2 * x) - 2 + sp.exp(-2 * x)) / 4, "C05 f'²")
nul(ch**2 - dch**2 - 1, "C05 f²-f'²=1")
long = 2 * dch.subs(x, 1)
nul(long - (sp.E - 1 / sp.E), "C05 longueur e-1/e")
ok(arrondi(long, "2.3504") and arrondi(10 * float(long), "23.50"), "C05 23.50 m")
morceaux = 20000  # la longueur admise, recalculée par une ligne brisée très fine
polyg = sum(math.hypot(2 / morceaux, math.cosh(-1 + 2 * (k + 1) / morceaux) - math.cosh(-1 + 2 * k / morceaux)) for k in range(morceaux))
ok(abs(polyg - float(long)) < 1e-6, "C05 longueur par ligne brisée")
pente = float(dch.subs(x, 1))
ok(arrondi(pente, "1.1752"), "C05 pente")
ok(arrondi(math.degrees(math.atan(pente)), "49.6") and arrondi(math.degrees(math.atan(pente)), "50"), "C05 angle")
for nom in ("C05-guided", "C05-autonomous"):
    ecrit(nom, r"\approx1.5431", "~15.43~", r"\approx0.5431", r"\approx1.1276", r"\approx1.1358", "~0.0081~", r"\approx2.3504", "~23.50~", r"\approx1.1752", r"49.6^\circ", r"50^\circ")
    ok("p(x) = 1+0.5431*x^2" in blocs("sol", nom, "courbe")[0] and "f(x) = (e^x+e^(-x))/2" in blocs("sol", nom, "courbe")[0], f"{nom} dessin")
    figure = blocs("md", nom, "figure")[0]
    cable = [(float(u_), float(v_)) for u_, v_ in re.findall(r"^C\d+ = point\((-?[\d.]+), ([\d.]+), visible=faux\)$", figure, re.M)]
    ok(len(cable) == 21 and all(abs(v_ - math.cosh(u_)) < 1e-4 for u_, v_ in cable), f"{nom} câble sur la courbe")
    ok(set(re.findall(r'texte\(.*"(.*)"\)', figure)) == {"-1", "0", "1"}, f"{nom} aucune hauteur sur la figure")

print(f"{n} assertions : toutes vérifiées.")
