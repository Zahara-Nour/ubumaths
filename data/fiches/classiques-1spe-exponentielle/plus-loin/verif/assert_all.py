"""Vérification des résultats des corrigés — « Fonction exponentielle · Pour aller plus loin » (1re spécialité).

UNE assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres).
Les programmes sont LUS dans les .md et exécutés ; celui de l'énoncé, à trous, doit
redonner exactement celui du corrigé une fois les pointillés remplis.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-exponentielle/plus-loin/verif/assert_all.py
"""

import json
import re
import textwrap
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import factorial
from pathlib import Path

import sympy as sp

getcontext().prec = 60
ICI = Path(__file__).resolve().parent.parent
E = Decimal(1).exp()
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def zero(expr, label):
    ok(sp.simplify(expr) == 0, label)


def arrondi(valeur, chiffres):
    """Écriture à `chiffres` décimales, arrondie."""
    return round(Decimal(valeur), chiffres)


def sci(valeur):
    """Mantisse à deux décimales et exposant."""
    mantisse, exposant = f"{Decimal(valeur):.2e}".split("e")
    return Decimal(mantisse), int(exposant)


x, h = sp.symbols("x h", real=True)
t, A = sp.symbols("t A", positive=True)
n = sp.symbols("n", integer=True, positive=True)

# ── Lecture des .md ─────────────────────────────────────────────────────────
DOSSIERS = ("md", "sol", "en", "sol-en")
CLES = {
    "P01": ("guided",),
    "P02": ("guided", "autonomous"),
    "P03": ("guided", "autonomous"),
    "P04": ("guided",),
}


def lire(dossier, cle, version):
    return (ICI / dossier / f"{cle}-{version}.md").read_text(encoding="utf8")


def blocs(texte, langage):
    trouves = re.findall(rf"^( *)```{langage}\n(.*?)^\1```$", texte, re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


# ── P01 courbe en cloche ────────────────────────────────────────────────────
u = sp.Function("u")
zero(sp.diff(sp.exp(u(x)), x) - sp.diff(u(x), x) * sp.exp(u(x)), "P01 règle")
zero(sp.diff(sp.exp(x**3), x) - 3 * x**2 * sp.exp(x**3), "P01 exemple x^3")
zero(sp.diff(sp.exp(3 * x), x) - 3 * sp.exp(3 * x), "P01 1a")
zero(sp.diff(sp.exp(2 * x + 1), x) - 2 * sp.exp(2 * x + 1), "P01 1b règle")
zero(sp.diff(sp.E * sp.exp(2 * x), x) - 2 * sp.exp(2 * x + 1), "P01 1b produit")
zero(sp.diff(sp.exp(x**2), x) - 2 * x * sp.exp(x**2), "P01 1c")
f = sp.exp(-(x**2) / 2)
zero(f.subs(x, -x) - f, "P01 2a paire")
zero(sp.diff(f, x) + x * f, "P01 2b")
ok(sp.solveset(sp.diff(f, x), x, sp.S.Reals) == {0} and f.subs(x, 0) == 1, "P01 2c maximum")
ok(sp.diff(f, x).subs(x, -1) > 0 > sp.diff(f, x).subs(x, 1), "P01 2c signe de f'")
ok(arrondi(Decimal("-4.5").exp(), 3) == Decimal("0.011"), "P01 2d f(3)")
ok(f.subs(x, 3) == sp.exp(-sp.Rational(9, 2)) and f.subs(x, 5) == sp.exp(-sp.Rational(25, 2)), "P01 2d exposants")
ok(arrondi(Decimal("-12.5").exp(), 7) == Decimal("0.0000037"), "P01 2d f(5)")
ex = x**3 - x
ok(sp.diff(ex, x) == 3 * x**2 - 1 and sp.diff(ex, x, 2) == 6 * x, "P01 exemple h', h''")
zero(ex - (-x) - x**3, "P01 exemple écart à la tangente")
ok(ex.subs(x, 0) == 0 and sp.diff(ex, x).subs(x, 0) == -1, "P01 exemple tangente y=-x")
f2 = sp.diff(f, x, 2)
zero(f2 - (x**2 - 1) * f, "P01 3a")
zero(x**2 - 1 - (x - 1) * (x + 1), "P01 3b factorisation")
ok(sp.solveset(f2, x, sp.S.Reals) == {-1, 1}, "P01 3c zéros")
ok(f2.subs(x, -2) > 0 and f2.subs(x, 0) < 0 and f2.subs(x, 2) > 0, "P01 3b signe")
ok(f.subs(x, 1) == f.subs(x, -1) == sp.exp(-sp.Rational(1, 2)), "P01 3c ordonnées")
ok(arrondi(Decimal("-0.5").exp(), 3) == Decimal("0.607"), "P01 3c valeur")
for a0 in (1, -1):
    tangente = f.subs(x, a0) + sp.diff(f, x).subs(x, a0) * (x - a0)
    zero(tangente - sp.exp(-sp.Rational(1, 2)) * (2 - a0 * x), f"P01 3d tangente en {a0}")
    ok(sp.solve(tangente, x) == [2 * a0], f"P01 3d axe en {2 * a0}")
g = sp.exp(-((x - 170) ** 2) / 98)
zero((x - 170) ** 2 - (x**2 - 340 * x + 28900), "P01 4a développement")
zero(sp.diff(g, x) + (x - 170) / 49 * g, "P01 4a g'")
ok(sp.solveset(sp.diff(g, x), x, sp.S.Reals) == {170}, "P01 4a maximum")
ok(sp.diff(g, x).subs(x, 169) > 0 > sp.diff(g, x).subs(x, 171), "P01 4a signe")
g2 = sp.diff(g, x, 2)
zero(g2 - ((x - 170) ** 2 - 49) / 2401 * g, "P01 4b g''")
zero((x - 170) ** 2 - 49 - (x - 177) * (x - 163), "P01 4b factorisation")
ok(49**2 == 2401 and sp.solveset(g2, x, sp.S.Reals) == {163, 177}, "P01 4b inflexions")
ok(g2.subs(x, 160) > 0 and g2.subs(x, 170) < 0 and g2.subs(x, 180) > 0, "P01 4b signes")
ok(177 - 170 == 170 - 163 == 7 and 2 * 7**2 == 98, "P01 4c écart type")

# ── P02 croissances comparées ───────────────────────────────────────────────
TABLEAU = {
    2: ("1.02", 3, "7.39", 0),
    10: ("1.00", 10, "2.20", 4),
    35: ("2.76", 15, "1.59", 15),
    36: ("3.66", 15, "4.31", 15),
    50: ("9.77", 16, "5.18", 21),
}
for v, (m1, e1, m2, e2) in TABLEAU.items():
    ok(sci(v**10) == (Decimal(m1), e1), f"P02 1a {v}^10")
    ok(sci(Decimal(v).exp()) == (Decimal(m2), e2), f"P02 1a e^{v}")
ok(abs(Decimal(10) ** 10 / Decimal(10).exp() - 450000) < 5000, "P02 1b rapport en 10")
ok(abs(Decimal(50).exp() / 50**10 - 53000) < 500, "P02 1b rapport en 50")
d1, d2, d3 = sp.exp(x) - x, sp.exp(x) - x**2 / 2, sp.exp(x) - x**3 / 6
zero(sp.diff(d1, x) - (sp.exp(x) - 1), "P02 2a dérivée")
zero(sp.diff(d2, x) - d1, "P02 2b dérivée")
zero(sp.diff(d3, x) - d2, "P02 2c dérivée")
ok([d.subs(x, 0) for d in (d1, d2, d3)] == [1, 1, 1], "P02 2 valeurs en 0")
grille = [Decimal(i) / 10 for i in range(1, 600)]
ok(all(v.exp() > max(v, v**2 / 2, v**3 / 6) for v in grille), "P02 2 inégalités")
ok(all((6 * a).exp() / (6 * a) ** 2 > a for a in grille), "P02 2d x=6A suffit")
ok(100**2 == 10000 and all(5 - 1 / v < 5 for v in grille), "P02 définition, exemples")
for m in range(1, 12):
    c = Decimal((m + 1) ** (m + 1))
    ok(all(v.exp() > v ** (m + 1) / c for v in grille), f"P02 3a n={m}")
    ok(all(v.exp() / v**m > v / c for v in grille), f"P02 3b n={m}")
    ok(all(0 < v**m * (-v).exp() < c / v for v in grille), f"P02 3c n={m}")
zero(sp.powsimp(sp.exp(t / (n + 1)) ** (n + 1)) - sp.exp(t), "P02 3a exposant")
ok(11**11 == 285311670611 and sci(11**11) == (Decimal("2.85"), 11), "P02 4a 11^11")
q = sp.exp(t) / t**10
zero(sp.diff(q, t) - (t - 10) * sp.exp(t) / t**11, "P02 4b h'")
zero((sp.exp(t) * t**10 - sp.exp(t) * 10 * t**9) - t**9 * (t - 10) * sp.exp(t), "P02 4b factorisation")
ok(arrondi(Decimal(36).exp() / 36**10, 2) == Decimal("1.18"), "P02 4b h(36)")
ok(Decimal(35).exp() < 35**10, "P02 4b 35 ne suffit pas")

# ── P03 factorielles ────────────────────────────────────────────────────────
S = [F(1)]
for m in range(1, 40):
    S.append(S[-1] + F(1, factorial(m)))
ok(factorial(4) == 24 and factorial(5) == 120 and factorial(0) == 1, "P03 factorielles")
ok(all(2**m > m and 2**m >= m + 1 for m in range(100)), "P03 exemple 2^n>n")
ok(S[4] == F(65, 24) and S[5] == F(326, 120) == F(163, 60), "P03 1a S4, S5")


def P(m):
    return sum(x**k / sp.factorial(k) for k in range(m + 1))


def Q(m):
    return P(m) + 3 * x ** (m + 1) / sp.factorial(m + 1)


ok(all(F(m, factorial(m)) == F(1, factorial(m - 1)) for m in range(1, 30)), "P03 1c n/n!")
for m in range(1, 12):
    zero(sp.diff(P(m), x) - P(m - 1), f"P03 1c P_{m}'")
    zero(sp.diff(Q(m), x) - Q(m - 1), f"P03 3b Q_{m}'")
    ok(P(m).subs(x, 0) == 1 and Q(m).subs(x, 0) == 1, f"P03 valeurs en 0, n={m}")
zero(P(4) - (1 + x + x**2 / 2 + x**3 / 6 + x**4 / 24), "P03 1b P_4")
zero(Q(0) - (1 + 3 * x), "P03 3a n=0")
ok(2 < E < 3, "P03 2<e<3")


def polynome(m, v):
    return sum(v**k / factorial(k) for k in range(m + 1))


for m in range(12):
    ok(all(v.exp() >= polynome(m, v) for v in grille[:200]), f"P03 2 minoration n={m}")
    ok(
        all((v := Decimal(i) / 50).exp() <= polynome(m, v) + 3 * v ** (m + 1) / factorial(m + 1) for i in range(1, 51)),
        f"P03 3 majoration n={m}",
    )


def dec(fr):
    return Decimal(fr.numerator) / Decimal(fr.denominator)


ok(all(0 < E - dec(S[m]) <= Decimal(3) / factorial(m + 1) for m in range(30)), "P03 4a encadrement")
ok(factorial(9) == 362880 and factorial(10) == 3628800, "P03 4b factorielles")
ok(f"{3 / factorial(9):.1e}" == "8.3e-06" and f"{3 / factorial(10):.1e}" == "8.3e-07", "P03 4b valeurs")
ok(min(m for m in range(30) if F(3, factorial(m + 1)) <= F(1, 10**6)) == 9, "P03 4b n=9")
ok(arrondi(E, 9) == Decimal("2.718281828"), "P03 e")
ok(0 < E - dec(S[10]) < Decimal("3e-8"), "P03 4c écart")
gros = (1 + Decimal(1) / 10**6) ** 10**6
ok(arrondi(gros, 9) == Decimal("2.718280469"), "P03 4d valeur")
ok(sci(E - gros) == (Decimal("1.36"), -6) and E - gros > Decimal("1e-6") > E - dec(S[9]), "P03 4d écart")

for version in ("guided", "autonomous"):
    codes = []
    for corrige, enonce in (("sol", "md"), ("sol-en", "en")):
        progs = blocs(lire(corrige, "P03", version), "python")
        ok(len(progs) == 1, f"P03 {version} {corrige} : un programme")
        codes.append(progs[0])
        trous = blocs(lire(enonce, "P03", version), "python")
        if version == "guided":
            ok("......" in trous[0], f"P03 {enonce} énoncé à trous")
            motif = r".+?".join(re.escape(p) for p in re.split(r"\.{6,}", trous[0]))
            ok(re.fullmatch(motif, progs[0]), f"P03 {enonce} énoncé complété = corrigé")
        else:
            ok(trous == [], "P03 autonome : aucun programme donné")
    ok(codes[0] == codes[1], f"P03 {version} même programme en français et en anglais")
    espace = {}
    exec(codes[0], espace)  # noqa: S102 - code de la fiche elle-même
    ok(round(espace["somme"](10), 9) == 2.718281801, f"P03 somme(10) {version}")
    ok(all(abs(espace["somme"](m) - float(S[m])) < 1e-14 for m in range(20)), f"P03 somme = S_n {version}")

# ── P04 irrationalité ───────────────────────────────────────────────────────
ok(24 * S[4] == 65, "P04 1a")
ok(F(factorial(6), factorial(4)) == 30, "P04 1b 6!/4!")
ok(all(factorial(m) % factorial(k) == 0 for m in range(25) for k in range(m + 1)), "P04 1b entier")
ok(all((factorial(m) * S[m]).denominator == 1 for m in range(1, 40)), "P04 1c n!S_n entier")
ok(F(24 * 3, 120) == F(3, 5) and 65 + F(3, 5) == F(656, 10), "P04 2a bornes")
ok(0 < 24 * E - 65 <= Decimal("0.6"), "P04 2a encadrement")
ok([d for d in range(1, 25) if 24 % d == 0] == [1, 2, 3, 4, 6, 8, 12, 24], "P04 2c diviseurs")
ok(all(factorial(m) % d == 0 for m in range(1, 25) for d in range(1, m + 1)), "P04 3a q divise n!")
ok(all(F(3 * factorial(m), factorial(m + 1)) == F(3, m + 1) <= F(3, 4) < 1 for m in range(3, 40)), "P04 3b")
ok(all(0 < factorial(m) * (E - dec(S[m])) < 1 for m in range(3, 30)), "P04 3b numérique")
p_, q_ = sp.symbols("p q", positive=True)
zero(p_ / q_ - 1 - (p_ - q_) / q_, "P04 4 1+e")
frac = Decimal(193) / 71
ok(arrondi(frac, 5) == Decimal("2.71831") and arrondi(E, 5) == Decimal("2.71828"), "P04 5 valeurs")
ok(arrondi(frac, 4) == arrondi(E, 4) == Decimal("2.7183"), "P04 5 quatre décimales")
ok(f"{frac - E:.1e}" == "2.8e-5", "P04 5 écart")

# ── Fichiers de la fiche ────────────────────────────────────────────────────
plan = json.loads((ICI / "plan.json").read_text(encoding="utf8"))
ok([e["key"] for e in plan["exercises"]] == list(CLES), "plan : P01 à P04")
attendus = {f"{cle}-{v}.md" for cle, versions in CLES.items() for v in versions}
for d in DOSSIERS:
    ok({p.name for p in (ICI / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def sans_texte(bloc):
    return [ligne for ligne in bloc.splitlines() if not ligne.startswith("description:")]


# Dans `~…~`, « 0!=1 » se lit « 0 différent de 1 » : une factorielle suivie de = s'écrit en `$…$`
for d in DOSSIERS:
    for chemin in (ICI / d).glob("*.md"):
        ok(not re.search(r"~[^~\n$]*!=[^~\n$]*~", chemin.read_text(encoding="utf8")), f"{d}/{chemin.name} : != entre ~")

for cle, versions in CLES.items():
    for version in versions:
        for fr, en in (("md", "en"), ("sol", "sol-en")):
            a, b = lire(fr, cle, version), lire(en, cle, version)
            for langage in ("courbe", "variation", "python"):
                fa, fb = blocs(a, langage), blocs(b, langage)
                ok([sans_texte(i) for i in fa] == [sans_texte(i) for i in fb], f"{cle} {version} {fr}/{en} {langage}")
            formules = [re.findall(r"\$\$.*?\$\$", i, re.S) for i in (a, b)]
            ok(formules[0] == formules[1], f"{cle} {version} {fr}/{en} formules hors ligne")
ok(len(blocs(lire("md", "P01", "guided"), "courbe")) == 1, "P01 figure d'énoncé trouvée")
ok(sum(len(blocs(lire("sol", c, "guided"), "courbe")) for c in CLES) == 3, "trois courbes au corrigé")

print(f"✅ {nb} assertions passées")
