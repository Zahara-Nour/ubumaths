"""Vérification des résultats des corrigés — « Probabilités · Grands classiques » (1re spé).

Chaque résultat des corrigés est recalculé (Fraction, sympy, dénombrement complet), puis
le texte est LU dans les .md : les programmes sont extraits et exécutés, les nombres
annoncés sont cherchés dans les quatre dossiers concernés.
Usage : <python avec sympy> -I data/fiches/classiques-1spe-probabilites/classiques/verif/assert_all.py
"""

import json
import random
import re
import textwrap
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import sympy as sp

DIR = Path(__file__).resolve().parent.parent
DOSSIERS = ("md", "sol", "en", "sol-en")
CLES = [f"C0{i}-{v}" for i in range(1, 7) for v in ("guided", "autonomous")]
n_ok = 0


def ok(cond, label):
    global n_ok
    assert cond, label
    n_ok += 1


def arrondi(x, decimales, attendu, label):
    val = sp.N(sp.Rational(x.numerator, x.denominator) if isinstance(x, F) else x, 40)
    ok(f"{val:.{decimales}f}" == attendu, f"{label} : {val}")


def lire(dossier, cle):
    return (DIR / dossier / f"{cle}.md").read_text()


def dit(cle, *extraits):
    """Le corrigé, FR et EN, contient bien chaque résultat vérifié."""
    for d in ("sol", "sol-en"):
        for e in extraits:
            ok(e in lire(d, cle), f"{d}/{cle} ne contient pas « {e} »")


def deux(num, *extraits):
    dit(f"{num}-guided", *extraits)
    dit(f"{num}-autonomous", *extraits)


def programmes(dossier, cle):
    motif = r"^[ ]*```python\n(.*?)^[ ]*```"
    return [textwrap.dedent(p) for p in re.findall(motif, lire(dossier, cle), re.S | re.M)]


def executer(source, graine=0):
    espace = {}
    exec(compile(source, "programme", "exec"), espace)
    random.seed(graine)
    return espace


def meme_squelette(trous, complet):
    u, v = trous.splitlines(), complet.splitlines()
    return len(u) == len(v) and all(
        re.fullmatch(".+".join(re.escape(m) for m in p.split(".........")), q) for p, q in zip(u, v)
    )


def esperance(loi):
    return sum(x * p for x, p in loi.items())


def variance(loi):
    return sum(x * x * p for x, p in loi.items()) - esperance(loi) ** 2


# ── Fichiers : complets, mêmes nombres et même structure en français et en anglais ──
EN_NOM = {
    "soiree": "evening", "mise": "stake", "pertes": "losses", "jeu": "game",
}
plan = json.loads((DIR / "plan.json").read_text())
ok([e["key"] for e in plan["exercises"]] == [f"C0{i}" for i in range(1, 7)], "plan.json")
for d in DOSSIERS:
    ok(sorted(p.stem for p in (DIR / d).glob("*.md")) == sorted(CLES), f"fichiers de {d}")


def formules(texte):
    texte = re.sub(r"^[ ]*```.*?^[ ]*```", "", texte, flags=re.S | re.M)
    return re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~\n]+~", texte, re.S)


def puces(texte):
    return re.findall(r"^\s*(\d+\.|[a-z]\.|-)(?=\s)", texte, re.M)


for cle in CLES:
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = lire(fr, cle), lire(en, cle)
        ok(sorted(formules(a)) == sorted(formules(b)), f"{cle} {fr}/{en} : formules différentes")
        ok(puces(a) == puces(b), f"{cle} {fr}/{en} : questions différentes")
        pa = [re.sub(r"\w+", lambda m: EN_NOM.get(m[0], m[0]), p) for p in programmes(fr, cle)]
        ok(pa == programmes(en, cle), f"{cle} {fr}/{en} : programmes différents")
    ok([q for q in puces(lire("md", cle)) if q != "-"] == [q for q in puces(lire("sol", cle)) if q != "-"],
       f"{cle} : l'énoncé et le corrigé n'ont pas les mêmes questions")
    for d in DOSSIERS:
        for ligne in "\n".join(programmes(d, cle)).splitlines():
            ok(len(ligne) <= 45, f"{d}/{cle} : ligne Python trop longue")
        for bloc in re.findall(r"```probtree\n(.*?)```", lire(d, cle), re.S):
            pile = {}
            for ligne in textwrap.dedent(bloc).splitlines():
                if ligne.strip():
                    ok(ligne.count(":") == 1, f"{d}/{cle} : étiquette d'arbre avec « : »")
                    niveau = (len(ligne) - len(ligne.lstrip())) // 2
                    pile[niveau] = pile.get(niveau, 0) + F(ligne.rsplit(":", 1)[1])
                    if pile[niveau] == 1:
                        pile[niveau] = 0
            ok(all(s == 0 for s in pile.values()), f"{d}/{cle} : un nœud de l'arbre ne fait pas 1")

# Programmes : trous de l'énoncé remplis par le corrigé, puis exécution.
fonctions = {}
for num in ("C01", "C03", "C05", "C06"):
    for md, sol in (("md", "sol"), ("en", "sol-en")):
        ok(meme_squelette(programmes(md, f"{num}-guided")[0], programmes(sol, f"{num}-guided")[0]),
           f"{num} : squelette de {md}")
        fonctions[num, sol] = programmes(sol, f"{num}-guided")[0]
    if num != "C06":
        for sol in ("sol", "sol-en"):
            ok(programmes(sol, f"{num}-autonomous")[0] == fonctions[num, sol], f"{num} autonome {sol}")

# ── C01 ─────────────────────────────────────────────────────────────────────────
ok(F(4, 6) == F(24, 36) == F(2, 3), "fractions du joueur")
lancers = list(product(range(1, 7), repeat=4))
p1 = F(sum(6 in t for t in lancers), len(lancers))
ok(p1 == 1 - F(5, 6) ** 4 == F(671, 1296), "p1")
arrondi(p1, 3, "0.518", "p1")
un_six = F(sum(t.count(6) == 1 for t in lancers), len(lancers))
ok(un_six == 4 * F(125, 1296) == F(125, 324), "exactement un 6")
arrondi(un_six, 3, "0.386", "exactement un 6")
p2 = 1 - F(35, 36) ** 24
arrondi(p2, 3, "0.491", "p2")
ok(p1 > F(1, 2) > p2, "favorable / défavorable")
ok(2 * p1 - 1 == F(23, 648), "E(G) pari 1")
arrondi(2 * p1 - 1, 3, "0.035", "E(G) pari 1")
arrondi(2 * p2 - 1, 3, "-0.017", "E(G) pari 2")
arrondi(100 * (2 * p1 - 1), 1, "3.5", "gain total")
arrondi(1 - F(35, 36) ** 25, 3, "0.506", "25 lancers")
ok(min(k for k in range(1, 99) if 1 - F(35, 36) ** k > F(1, 2)) == 25, "minimum exact")
for d in ("sol", "sol-en"):
    ok(executer(fonctions["C01", d])["minimum"]() == 25, "minimum()")
deux("C01", r"\dfrac{671}{1296}", r"\approx0.518", r"\approx0.491", r"\dfrac{23}{648}\approx0.035",
     "-0.017", r"\approx3.5", "~25~", "0.506")
dit("C01-guided", r"\dfrac{625}{1296}", r"\dfrac{125}{324}\approx0.386")


# ── C02 ─────────────────────────────────────────────────────────────────────────
def gagne(a, b, p):
    """Probabilité que A l'emporte au score a à b (premier à 3)."""
    return F(1) if a == 3 else F(0) if b == 3 else p * gagne(a + 1, b, p) + (1 - p) * gagne(a, b + 1, p)


demi = F(1, 2)
for (a, b), proba, part in (((2, 1), F(3, 4), 48), ((2, 0), F(7, 8), 56), ((1, 1), demi, 32), ((1, 0), F(11, 16), 44)):
    ok(gagne(a, b, demi) == proba and 64 * proba == part, f"score {a}-{b}")
ok(F(56 + 32, 2) == 44, "moyenne de Pascal")
issues = list(product("AB", repeat=4))
ok(len(issues) == 16 and sum(t.count("A") <= 1 for t in issues) == 5, "au plus une partie")
ok(sum(t.count("A") >= 2 for t in issues) == 11, "au moins deux parties")
for t in issues:
    a, b = 1, 0
    for g in t:
        a, b = a + (g == "A"), b + (g == "B")
        if 3 in (a, b):
            break
    ok((a == 3) == (t.count("A") >= 2), "Fermat : même vainqueur que le vrai jeu")
arrondi(F(128, 3), 2, "42.67", "proportionnel 2-1")
ok(gagne(2, 1, F(2, 3)) == F(8, 9) and 64 * F(8, 9) == F(512, 9), "A plus fort")
arrondi(F(512, 9), 2, "56.89", "A plus fort")
arrondi(64 - F(512, 9), 2, "7.11", "part de B")
deux("C02", r"\dfrac{3}{4}", r"\dfrac{7}{8}", r"\dfrac{11}{16}", "~48~", "~16~", "~56~", "~8~", "~44~", "~20~",
     "42.67", r"\dfrac{512}{9}\approx56.89", "~7.11~")

# ── C03 ─────────────────────────────────────────────────────────────────────────
des = list(product(range(1, 7), repeat=3))
ok(len(des) == 216, "216 issues")
nb = {s: sum(sum(t) == s for t in des) for s in range(3, 19)}
ok((nb[9], nb[10], nb[11], nb[12]) == (25, 27, 27, 25), "issues par somme")
ok(F(27, 216) == F(1, 8), "P(S=10)")
for d in ("sol", "sol-en"):
    f = executer(fonctions["C03", d])["total"]
    ok(all(f(s) == nb[s] for s in nb), "total(s)")
    for cle in ("C03-guided", "C03-autonomous"):
        lignes = re.findall(r"\| \$(\d\+\d\+\d)\$ \| \$(\d)\$ \| \$(\d\+\d\+\d)\$ \| \$(\d)\$ \|", lire(d, cle))
        for s, col in ((9, 0), (10, 2)):
            lu = {tuple(map(int, l[col].split("+"))): int(l[col + 1]) for l in lignes}
            vrai = {}
            for t in des:
                if sum(t) == s:
                    vrai[tuple(sorted(t))] = vrai.get(tuple(sorted(t)), 0) + 1
            ok(lu == vrai and len(lu) == 6, f"tableau des décompositions de {s}")
    texte = lire(d, "C03-guided")
    for s in (9, 10):
        for t in {tuple(sorted(t)) for t in des if sum(t) == s}:
            ok("~" + "+".join(map(str, t)) + "~" in texte.split("\n2.")[0], f"liste de {s}")
ok(all(sum(7 - x for x in t) == 21 - sum(t) for t in des), "faces cachées")
ok(F(sum(map(sum, des)), 216) == F(21, 2), "E(S)")
loi_y = {1: F(1, 8), 0: F(7, 8)}
ok(esperance(loi_y) == F(1, 8) and variance(loi_y) == F(7, 64), "E(Y), V(Y)")
ok(F(27 - 25, 216) == F(1, 108) < F(1, 100), "écart")
arrondi(F(1, 108), 3, "0.009", "écart")
arrondi(2 * sp.sqrt(sp.Rational(7, 64) / 1000), 3, "0.021", "2σ/√1000")
ok(4 * 108**2 * F(7, 64) == 216**2 * F(7, 64) == 5103, "seuil")
ok(2 * sp.sqrt(sp.Rational(7, 64) / 5103) == sp.Rational(1, 108), "égalité pour n = 5103 : 5104 au moins")
ok(2 * sp.sqrt(sp.Rational(7, 64) / 1000) > 2 * sp.Rational(1, 108), "plus du double")
deux("C03", r"\dfrac{25}{216}", r"\dfrac{27}{216}=\dfrac{1}{8}", "3.5=10.5", r"\dfrac{7}{64}", "=5103", "~5104~",
     r"\approx0.021", r"\approx0.009")

# ── C04 ─────────────────────────────────────────────────────────────────────────
FACES = {"A": (3, 3, 3, 3, 3, 6), "B": (2, 2, 2, 5, 5, 5), "C": (1, 4, 4, 4, 4, 4)}
for d in ("md", "en"):
    for v in ("guided", "autonomous"):
        for nom, faces in FACES.items():
            ok(f"| {nom} | $" + r"\,;".join(map(str, faces)) + "$ |" in lire(d, f"C04-{v}"), f"faces de {nom}")


def loi(tirages):
    tirages = list(tirages)
    return {x: F(tirages.count(x), len(tirages)) for x in sorted(set(tirages))}


def bat(u, v):
    return sum(p * q for x, p in u.items() for y, q in v.items() if x > y)


N = {k: loi(f) for k, f in FACES.items()}
S = {k: loi(x + y for x, y in product(f, repeat=2)) for k, f in FACES.items()}
ok(all(not set(L[a]) & set(L[b]) for L in (N, S) for a, b in ("AB", "BC", "CA")), "pas d'égalité")
ok((bat(N["A"], N["B"]), bat(N["B"], N["C"]), bat(N["C"], N["A"])) == (F(7, 12), F(7, 12), F(25, 36)), "duels")
ok(all(esperance(N[k]) == F(7, 2) for k in "ABC"), "espérances")
ok([variance(N[k]) for k in "ABC"] == [F(5, 4), F(9, 4), F(5, 4)], "variances")
ok([variance(N[k]) + F(49, 4) for k in "ABC"] == [F(27, 2), F(29, 2), F(27, 2)], "E(N²)")
ok(2 * F(25, 36) - 1 == F(7, 18) > 2 * F(7, 12) - 1 == F(1, 6), "E(G)")
ok(S["A"] == {6: F(25, 36), 9: F(10, 36), 12: F(1, 36)}, "loi de S_A")
ok(S["B"] == {4: F(1, 4), 7: F(1, 2), 10: F(1, 4)}, "loi de S_B")
ok(S["C"] == {2: F(1, 36), 5: F(10, 36), 8: F(25, 36)}, "loi de S_C")
ok(bat(S["A"], S["B"]) == bat(S["B"], S["C"]) == F(59, 144) < demi, "deux lancers : A-B et B-C")
ok(bat(S["C"], S["A"]) == F(625, 1296) < demi, "deux lancers : C-A")
ok(bat(S["B"], S["A"]) == F(85, 144), "B bat A")
deux("C04", r"\dfrac{7}{12}", r"\dfrac{25}{36}", r"\dfrac{7}{18}", r"\dfrac{1}{6}", r"\dfrac{59}{144}",
     r"\dfrac{25+30+4}{144}", "=3.5")
dit("C04-guided", r"\dfrac{1+22+36}{144}", r"\dfrac{625}{1296}", "=13.5", "=14.5",
    r"$V(N_A)=\dfrac{5}{4}$, $V(N_B)=\dfrac{9}{4}$")
dit("C04-autonomous", r"\dfrac{85}{144}", r"\dfrac{5}{12}", r"\dfrac{11}{36}")
for v in ("guided", "autonomous"):
    for d in ("md", "en"):
        ok(not re.search(r"59|s'inverse|autre sens|other way|revers", lire(d, f"C04-{v}")), "surprise non annoncée")

# ── C05 ─────────────────────────────────────────────────────────────────────────
q = F(19, 37)
for k in range(1, 12):
    ok(sum(10 * 2**i for i in range(k)) == 10 * (2**k - 1), "pertes")
    ok(10 * 2 ** (k - 1) - 10 * (2 ** (k - 1) - 1) == 10, "gain net")
ok(10 * (2**7 - 1) == 1270, "7 tours")
arrondi(q**7, 4, "0.0094", "q^7")
arrondi(1 - q**7, 4, "0.9906", "1 - q^7")
ok(1 - q**7 > F(99, 100), "plus de 99 soirées sur 100")
esp = -1270 * q**7 + 10 * (1 - q**7)
ok(esp == 10 - 1280 * q**7, "E(G) réduite")
arrondi(esp, 2, "-2.05", "E(G)")
sn, sq = sp.symbols("n q", positive=True)
ok(sp.simplify(-10 * (2**sn - 1) * sq**sn + 10 * (1 - sq**sn) - 10 * (1 - 2**sn * sq**sn)) == 0, "cas général")
gen = [10 * (1 - (2 * q) ** k) for k in range(1, 30)]
ok(2 * q == F(38, 37) and gen[6] == esp, "2q")
ok(all(x < 0 for x in gen) and gen == sorted(gen, reverse=True), "négative, décroissante")
arrondi((1 - q**7) ** 100, 3, "0.388", "100 soirées")
ok((1 - q**7) ** 100 < F(4, 10), "plus de 6 chances sur 10")
for d, nom in (("sol", "soiree"), ("sol-en", "evening")):
    f = executer(fonctions["C05", d], 1)[nom]
    res = [f() for _ in range(200_000)]
    ok(set(res) == {10, -1270}, "valeurs simulées")
    ok(abs(res.count(-1270) / len(res) - float(q**7)) < 0.001, "fréquence simulée")
deux("C05", "10(2^n-1)", "128", r"0.0094", "0.9906", "-2.05", r"\dfrac{38}{37}", r"\approx0.388", "10-1280q^7")

# ── C06 ─────────────────────────────────────────────────────────────────────────


def loi_x(m):
    """Loi obtenue par parcours de l'arbre, sans la formule du corrigé."""
    res, chemin = {}, F(1)
    for k in range(1, m + 1):
        chemin /= 2
        res[2**k] = chemin
    res[0] = chemin
    return res


ok(loi_x(3) == {0: F(1, 8), 2: F(1, 2), 4: F(1, 4), 8: F(1, 8)}, "loi n = 3")
for m in range(1, 25):
    ok(sum(loi_x(m).values()) == 1 and esperance(loi_x(m)) == m, "E(X) = n")
    ok(variance(loi_x(m)) == 2 ** (m + 1) - 2 - m**2, "V(X)")
L20 = loi_x(20)
ok(max(L20) == 1048576, "gain maximal")
sup = sum(p for x, p in L20.items() if x > 20)
ok(sup == F(1, 2**4) - F(1, 2**20), "P(X > 20)")
arrondi(sup, 4, "0.0625", "P(X > 20)")
arrondi(1 - sup, 4, "0.9375", "perte")
ok(20 not in L20 and variance(L20) == 2096750 == 2097152 - 2 - 400, "V(X), n = 20")
sigma = sp.sqrt(2096750)
arrondi(sigma, 0, "1448", "écart type")
ok(sigma > 70 * 20, "plus de 70 fois")
r = 1 / sp.sqrt(2)
ok(sp.simplify(r / (1 - r) - 1 - sp.sqrt(2)) == 0, "r/(1-r)")
ok(sp.expand((1 + sp.sqrt(2)) ** 2 - 3 - 2 * sp.sqrt(2)) == 0, "(1+√2)²")
ok(sp.N(3 + 2 * sp.sqrt(2)) < 6, "sous 6")
arrondi(3 + 2 * sp.sqrt(2), 2, "5.83", "3+2√2")
for m in (1, 3, 10, 40):
    direct = sum(sp.sqrt(x) * sp.Rational(p.numerator, p.denominator) for x, p in loi_x(m).items())
    ok(abs(sp.N(direct - r * (1 - r**m) / (1 - r), 30)) < 1e-20, "E(√X)")
    ok(sp.N(direct, 30) < sp.N(1 + sp.sqrt(2), 30), "majoration")
for d, nom in (("sol", "jeu"), ("sol-en", "game")):
    f = executer(fonctions["C06", d], 2)[nom]
    res = [f(3) for _ in range(100_000)]
    ok(all(abs(res.count(x) / len(res) - float(p)) < 0.01 for x, p in loi_x(3).items()), "simulation n = 3")
    ok(set(res) == {0, 2, 4, 8}, "valeurs n = 3")
deux("C06", r"2^{20}=1048576", r"\dfrac{1}{2^4}-\dfrac{1}{2^{20}}\approx0.0625", "2^{n+1}-2-n^2",
     "= 2096750", r"\approx1448", r"1+\sqrt{2}", r"3+2\sqrt{2}", "5.83", "~94~")

print(f"OK : {n_ok} assertions")
