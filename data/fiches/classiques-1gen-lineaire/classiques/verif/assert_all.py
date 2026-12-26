"""Vérification des résultats des corrigés — « Variation linéaire · Grands classiques » (1re générale).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Toute relation numérique ou littérale
écrite dans une formule est recalculée en valeur exacte ; « ≈ » est contrôlé à la précision affichée. Fraction, sans sympy.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1gen-lineaire/classiques/verif/assert_all.py
"""

import json
import re
from fractions import Fraction as F
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
DEUX, G, A = ("guided", "autonomous"), ("guided",), ("autonomous",)
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, langue):
    return re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)


def brutes(texte):
    texte = re.sub(r"```.*?```", "", texte, flags=re.S)
    doubles = re.findall(r"\$\$(.+?)\$\$", texte, re.S)
    texte = re.sub(r"\$\$.+?\$\$", "", texte, flags=re.S)
    return doubles + re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$([^$\n]+)\$", texte)


def valeur(e, fonctions, **v):
    """Valeur exacte d'une expression (LaTeX ou notation maison), None si elle n'est pas calculable."""
    e = e.replace("&", "").replace(r"\,", "")
    e = re.sub(r"\\dfrac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", e)
    e = e.replace(r"\times", "*").replace(r"\div", "/").replace(" ", "")
    if r"\ldots" in e:  # 1+2+3+…+100 : somme des entiers
        m = re.fullmatch(r"1\+2(?:\+3)?\+\\ldots\+(\d+)", e)
        return F(sum(range(1, int(m[1]) + 1))) if m else None
    lettres = "".join([*fonctions, *v]) or "@"
    if not e or not re.fullmatch(rf"[\d.+\-*/^(){lettres}]+", e):
        return None
    e = re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m[0]}')", e)
    var = "".join(v)
    e = re.sub(rf"(?<=\))(?=[(F{lettres}])", "*", e)
    if var:
        e = re.sub(rf"(?<=[{var}])(?=[(F{lettres}])", "*", e)
    return eval(e.replace("^", "**"), {"F": F, **fonctions, **{k: F(x) for k, x in v.items()}})


REL = r"(\\approx|\\geqslant|\\leqslant|<=|>=|=|<|>)"


def lignes_calcul(brute):
    brute = re.sub(r"\\(begin|end)\{align\*\}", "", brute)
    return re.sub(r"\\\\\s*&", " ", brute).split("\\\\")


# ── Les fonctions du plan, écrites indépendamment des corrigés ──────────────────
def impot(x):
    """Barème, tranche par tranche (aucune formule réduite ici)."""
    bornes = [(0, 12000, F(0)), (12000, 30000, F("0.11")), (30000, 80000, F("0.30")), (80000, 10**9, F("0.41"))]
    return sum((max(F(0), min(F(x), h) - b) * t for b, h, t in bornes), F(0))


def dalles(n):
    """Comptage sur un quadrillage (n entier)."""
    return sum(1 for i in range(n + 2) for j in range(n + 2) if i in (0, n + 1) or j in (0, n + 1))


demande = lambda x: 800 + (F(x) - 4) * F(500 - 800, 7 - 4)
offre = lambda x: 200 * F(x) - 300
S = lambda n: n * (F(n) + 1) / 2
u1 = lambda n: 20 + 2 * (F(n) - 1)
FONCTIONS = {
    "C01": {"S": S, "u": u1},
    "C02": {"u": lambda n: 4 * F(n) + 4, "v": lambda k: 8 * F(k)},
    "C03": {},
    "C04": {"f": demande, "g": offre, "h": lambda x: offre(x) - 300, "k": lambda x: offre(F(x) - 3), "p": lambda x: 1700 - 200 * F(x)},
}
VARIABLES = {"C01": "n", "C02": "nk", "C03": "x", "C04": "x"}

# ── Fichiers : FR et EN au complet, mêmes formules, tableaux, courbes, numérotation ──
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02", "C03", "C04"], "plan : C01 à C04")
attendus = {f"{c}-{v}" for c in cles for v in DEUX}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")


def num(t):
    return re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)


def sans_texte(bloc):
    return re.sub(r"^\s*(description|axes):.*$", "", bloc, flags=re.M)


for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        a, b = sorted(brutes(lire(fr, nom))), sorted(brutes(lire(en, nom)))
        ok(a == b, f"{nom} formules {fr} = {en} : {[x for x in a if a.count(x) != b.count(x)]} {[x for x in b if a.count(x) != b.count(x)]}")
        for t in ("courbe", "figure"):
            ok([sans_texte(x) for x in blocs(fr, nom, t)] == [sans_texte(x) for x in blocs(en, nom, t)], f"{nom} {t} {fr} = {en}")
    n = [num(lire(d, nom)) for d in ("md", "en", "sol", "sol-en")]
    ok(n[0] == n[1] == n[2] == n[3], f"{nom} même numérotation partout")
    q = len([x for x in n[0] if x[0].isdigit()])
    ok(q <= 6 if nom.endswith("guided") else 3 <= q <= 4, f"{nom} nombre de questions")
    for d in ("md", "en"):
        ok(not blocs(d, nom, "courbe"), f"{d}/{nom} : aucune courbe dans l'énoncé")

# ── Toutes les relations écrites sont recalculées ───────────────────────────────
# Purement numériques : valeur exacte. Avec une variable : identité testée sur un échantillon ; les équations et
# inéquations (membres non identiques) sont comptées à part et résolues plus bas.
relues = litterales = 0
non_identites = set()
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        cle = nom[:3]
        fct = FONCTIONS[cle]
        for brute in brutes(lire(d, nom)):
            for ligne in lignes_calcul(brute):
                m = re.split(REL, ligne)
                for i in range(1, len(m) - 1, 2):
                    x, y, op = valeur(m[i - 1], fct), valeur(m[i + 1], fct), m[i]
                    if x is not None and y is not None:
                        if op == r"\approx":
                            dec = len(m[i + 1].replace(r"\,", "").strip().split(".")[1])
                            vrai = abs(x - y) <= F(1, 2 * 10**dec)
                        else:
                            vrai = {"=": x == y, "<": x < y, ">": x > y, "<=": x <= y, ">=": x >= y, r"\leqslant": x <= y, r"\geqslant": x >= y}[op]
                        ok(vrai, f"{d}/{nom} : {m[i - 1]} {op} {m[i + 1]}")
                        relues += 1
                    elif op == "=":
                        for var in VARIABLES[cle]:
                            t = [(valeur(m[i - 1], fct, **{var: k}), valeur(m[i + 1], fct, **{var: k})) for k in (6, 7, 11)]
                            if None in t[0]:
                                continue
                            if all(p == r for p, r in t):
                                ok(True, "")
                                litterales += 1
                            else:
                                non_identites.add((cle, (m[i - 1] + "=" + m[i + 1]).replace("&", "").replace(" ", "").replace(r"\,", "")))
                            break
ok(relues >= 370, f"relations numériques relues : {relues}")
ok(litterales >= 100, f"identités littérales relues : {litterales}")

# Équations et valeurs de variables : liste fermée, avec leur solution (tout autre écrit faux serait ici en trop).
EQUATIONS = {
    ("C02", "4n+4=202"): F("49.5"), ("C02", "4n=198"): F("49.5"), ("C02", "n=49.5"): F("49.5"),
    ("C03", "0.30x-7020=0.10x"): 35100, ("C03", "0.20x=7020"): 35100, ("C03", "x=35100"): 35100,
    ("C04", "1200-100x=200x-300"): 5, ("C04", "1500=300x"): 5, ("C04", "x=5"): 5,
    ("C04", "1200-100x=200x-600"): 6, ("C04", "1800=300x"): 6, ("C04", "x=6"): 6,
    ("C04", "1200-100x=200x-900"): 7, ("C04", "2100=300x"): 7, ("C04", "x=7"): 7,
    ("C04", "1700-200x=200x-900"): F("6.5"), ("C04", "2600=400x"): F("6.5"), ("C04", "x=6.5"): F("6.5"),
}
TAILLES = {("C02", f"n={k}") for k in range(1, 6)} | {("C04", "x=2")}
ok(non_identites - TAILLES == set(EQUATIONS), f"équations : {non_identites - TAILLES ^ set(EQUATIONS)}")
for (cle, eq), sol in EQUATIONS.items():
    var = VARIABLES[cle][0]
    g, r = (valeur(c, FONCTIONS[cle], **{var: sol}) for c in eq.split("="))
    ok(g == r, f"{cle} : {sol} est solution de {eq}")


# Inéquations : toutes les lignes d'une même résolution sont vraies exactement pour les solutions attendues.
SOLUTIONS = {"C01": lambda t: t >= 16, "C02": lambda t: t <= F("36.5"), "C03": lambda t: t >= F(21600) / F("0.70")}
ESSAIS = [*range(0, 60), F("36.5"), F("36.51"), 30857, 30858, F(21600) / F("0.70"), 35000]
lues = 0
for d in ("sol", "sol-en"):
    for nom in sorted(attendus):
        cle = nom[:3]
        for brute in brutes(lire(d, nom)):
            if "align*" not in brute or not re.search(r"\\[gl]eqslant", brute):
                continue
            for ligne in lignes_calcul(brute):
                x, op, y = re.split(REL, ligne)
                for t in ESSAIS:
                    a, b = (valeur(c, FONCTIONS[cle], **{VARIABLES[cle][0]: t}) for c in (x, y))
                    ok((a >= b if op == r"\geqslant" else a <= b) == SOLUTIONS[cle](t), f"{d}/{nom} : {ligne} en {t}")
                lues += 1
ok(lues == 36, f"lignes d'inéquations lues : {lues}")


def ecrit(cle, *morceaux, versions=DEUX):
    """Chaque résultat vérifié est bien celui qui est écrit dans les corrigés FR et EN."""
    for d in ("sol", "sol-en"):
        for v in versions:
            t = lire(d, f"{cle}-{v}")
            for m in morceaux:
                ok(m in t, f"{d}/{cle}-{v} : « {m} » écrit")


def tableaux(dossier, nom):
    lignes = [x.replace(r"\,", "") for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    cellules = [[F(v) for v in re.findall(r"\$(-?[\d.]+)\$", x)] for x in lignes]
    return [c for c in cellules if c]


# ── C01 Gauss ───────────────────────────────────────────────────────────────────
ok({k + (101 - k) for k in range(1, 51)} == {101} and sum(range(1, 101)) == 50 * 101 == 5050, "C01 50 paires de 101")
ok(all(sum(range(1, n + 1)) == S(n) for n in range(1, 1001)), "C01 S(n) = n(n+1)/2")
ok(sum(range(1, 1001)) == 500500, "C01 S(1000)")
ok(sum(range(1, 53)) == 1378, "C01 une année")
ok(next(n for n in range(1, 100) if sum(range(1, n + 1)) >= 1000) == 45 and 1000 - S(44) == 10, "C01 45 semaines, il manque 10 €")
ok([S(2) - S(1), S(3) - S(2)] == [2, 3], "C01 S pas arithmétique")
rangs = [20]
while len(rangs) < 30:
    rangs.append(rangs[-1] + 2)
ok(all(rangs[n - 1] == 18 + 2 * n == u1(n) for n in range(1, 31)) and rangs[-1] == 78, "C01 u(n) = 18 + 2n, u(30) = 78")
ok(next(n for n in range(1, 31) if rangs[n - 1] >= 50) == 16, "C01 rang 16")
ok({rangs[i] + rangs[29 - i] for i in range(15)} == {98} and rangs[1] == 22 and rangs[28] == 76, "C01 paires de 98")
ok(sum(rangs) == 15 * 98 == 1470, "C01 1 470 places")
ecrit("C01", r"$5\,050$.**", r"$500\,500$.**", r"$1\,378$ €.**", "~45~", "~16~.**", "~78~", "~98~", r"$1\,470$")

# ── C02 carré bordé ─────────────────────────────────────────────────────────────
ok([dalles(n) for n in range(1, 7)] == [8, 12, 16, 20, 24, 28], "C02 premiers termes")
for n in range(1, 60):
    ok(dalles(n) == 4 * (n + 1) == 2 * (n + 2) + 2 * n == (n + 2) ** 2 - n**2 == 4 * (n + 2) - 4 == 4 * n + 4, f"C02 formules n={n}")
ok(dalles(25) == 104, "C02 104 dalles")
ok(max(n for n in range(1, 100) if dalles(n) <= 150) == 36 and dalles(36) == 148 and dalles(37) == 152, "C02 150 dalles : 36 m, reste 2")
ok(F(150 - 4, 4) == F("36.5"), "C02 borne 36.5")
ok(202 not in {dalles(n) for n in range(1, 100)}, "C02 202 impossible")
ok([(n + 1) ** 2 - n**2 for n in range(1, 5)] == [3, 5, 7, 9], "C02 différences des aires")
ok(all((n * n > dalles(n)) == (n >= 5) for n in range(1, 300)), "C02 l'aire dépasse à partir de n = 5")
for d in ("sol", "sol-en"):
    ok(tableaux(d, "C02-guided") == [[*range(1, 7)], [dalles(n) for n in range(1, 7)], [*range(1, 6)], [n * n for n in range(1, 6)]], f"{d}/C02 tableaux")
    ok("u(n) = 4*n+4 pour n de 1 à 6" in blocs(d, "C02-guided", "courbe")[0], f"{d}/C02 nuage")
cote, total = 1, 1
for k in range(1, 11):
    ok(cote == 2 * k - 1 and dalles(cote) == 8 * k, f"C02 bordure {k}")
    total += dalles(cote)
    cote += 2
ok(cote == 21 and total == 441 == 21**2, "C02 10 bordures : 21 m, 441 dalles")
ecrit("C02", "~104~", "~36~ m", "~2~", "~152~")
ecrit("C02", "~20~", "~2*5+1=11~", "~202~", versions=G)
ecrit("C02", "~v(k)=8k~", "~441~", "~21~ m", versions=A)


# ── C03 impôt ───────────────────────────────────────────────────────────────────
reste = lambda x: x - impot(x)
ok(impot(20000) == 880, "C03 exemple")
ok(impot(29900) == 1969 and impot(30100) == 2010, "C03 impôts de Léa")
ok(reste(30100) - reste(29900) == 159, "C03 159 € de plus")
max1, max2 = F("0.11") * 29900, F("0.30") * 30100
ok((max1, 29900 - max1, max2, 30100 - max2) == (3289, 26611, 9030, 21070), "C03 calculs de Max")
ok((29900 - max1) - (30100 - max2) == 5541, "C03 perte selon Max")
for x in range(0, 120001, 500):
    f = 0 if x <= 12000 else F("0.11") * x - 1320 if x <= 30000 else F("0.30") * x - 7020 if x <= 80000 else F("0.41") * x - 15820
    g = x if x <= 12000 else F("0.89") * x + 1320 if x <= 30000 else F("0.70") * x + 7020 if x <= 80000 else F("0.59") * x + 15820
    ok(impot(x) == f and reste(x) == g, f"C03 expressions de f et g en {x}")
    ok(reste(x + 500) > reste(x), f"C03 g croissante en {x}")
for x, a, b in ((12000, 0, F("0.11") * 12000 - 1320), (30000, F("0.11") * 30000 - 1320, F("0.30") * 30000 - 7020), (80000, F("0.30") * 80000 - 7020, F("0.41") * 80000 - 15820)):
    ok(a == b == impot(x), f"C03 pas de saut en {x}")
ok([impot(x) for x in (12000, 30000, 80000, 100000)] == [0, 1980, 16980, 25180], "C03 points de la courbe")
ok(impot(40000) == 4980 and impot(40000) / 40000 == F("0.1245"), "C03 taux moyen 12.45 %")
ok(impot(35100) == 3510 == F("0.10") * 35100 and 30000 < 35100 < 80000, "C03 taux moyen de 10 %")
ok(reste(30000) + 600 == 28620 and reste(30100) == 28090 and 28620 - 28090 == 530, "C03 aide : 530 € de moins")
ok(next(x for x in range(30001, 40000) if reste(x) >= 28620) == 30858, "C03 seuil 30 858 €")
ok(round(float(F(21600) / F("0.70")), 2) == 30857.14, "C03 30 857.14")
ok((reste(30858), reste(30857)) == (F("28620.60"), F("28619.90")), "C03 vérification du seuil")
ecrit("C03", r"$1\,969$ €", r"$2\,010$ €", "~159~ €", r"$5\,541$ €", r"$35\,100$ €", r"$3\,510$ €", r"$28\,620$ €", r"$28\,090$ €", "~530~ €", r"$30\,858$ €")
ecrit("C03", r"$4\,980$ €", "~12.45~ %", versions=G)
for d in ("sol", "sol-en"):
    for v in DEUX:
        t = tableaux(d, f"C03-{v}")
        ok(t[:3] == [[29900, 30100], [max1, max2], [29900 - max1, 30100 - max2]], f"{d}/C03-{v} tableau de Max")
        c = blocs(d, f"C03-{v}", "courbe")
        ok(len(c) == 1, f"{d}/C03-{v} une courbe")
        points = re.findall(r"[A-D]\((\d+) ; ([\d.]+)\)", re.search(r"^\s*points: (.*)$", c[0], re.M)[1])
        ok(len(points) == (4 if v == "guided" else 3), f"{d}/C03-{v} points")
        for x, y in points:
            ok(impot(1000 * int(x)) == 1000 * F(y), f"{d}/C03-{v} point ({x} ; {y})")
        morceaux = re.findall(r"= ([\d.]+)\*x(-[\d.]+)? sur \[(\d+) ; (\d+)\]", c[0])
        ok(len(morceaux) == (4 if v == "guided" else 3), f"{d}/C03-{v} morceaux")
        for a, b, x1, x2 in morceaux:
            ok(all(1000 * (F(a) * int(x) + F(b or 0)) == impot(1000 * int(x)) for x in (x1, x2)), f"{d}/C03-{v} segment {a}x{b}")
    ok(tableaux(d, "C03-guided")[3:] == [[12000, 30000, 80000, 100000], [0, 1980, 16980, 25180]], f"{d}/C03 tableau de f")

# ── C04 offre et demande ────────────────────────────────────────────────────────
f, g, h, k, p = (FONCTIONS["C04"][x] for x in "fghkp")
xs = [F(i, 10) for i in range(20, 121)]
ok(all(f(x) == 1200 - 100 * x for x in xs) and f(12) == 0, "C04 f(x) = 1200 − 100x")
ok(all(h(x) == 200 * x - 600 and k(x) == 200 * x - 900 for x in xs), "C04 h et k")
ok(h(3) == 0 and k(5) == 100 and p(F("8.5")) == 0, "C04 domaines")


def equilibre(d, s):
    e = [x for x in xs if d(x) == s(x)]
    return len(e) == 1 and (e[0], d(e[0]))


ok(equilibre(f, g) == (5, 700), "C04 équilibre (5 ; 700)")
ok((f(3), g(3), f(3) - g(3)) == (900, 300, 600), "C04 à 3 €")
ok((f(7), g(7), g(7) - f(7)) == (500, 1100, 600), "C04 à 7 €")
ok((f(4), g(4), f(4) - g(4)) == (800, 500, 300), "C04 pénurie de 300 kg")
ok(equilibre(f, h) == (6, 600) and h(5) == 400 and h(6) - h(5) == 200, "C04 mauvaise récolte")
ok(equilibre(f, k) == (7, 500) and 7 - 5 == 2 and 5 - (7 - 3) == 1 and F(2, 3) * 3 == 2, "C04 taxe : 2 € et 1 €")
ok(3 * f(7) == 1500, "C04 recette")
ok(equilibre(p, g) == (5, 700) and equilibre(p, k) == (F("6.5"), 400), "C04 clients plus sensibles")
ok(F("6.5") - 5 == 5 - (F("6.5") - 3) == F("1.5"), "C04 partage égal")
ecrit("C04", "~5~ €", "~700~ kg", "~300~ kg", "~7~ €", "~500~ kg", "~2~ €", "~1~ €")
ecrit("C04", "~600~ kg", "~100~ kg", r"$1\,500$ €", r"E(5\,;700)", versions=G)
ecrit("C04", "~6.50~ €", "~400~ kg", "~1.50~ €", versions=A)
for d in ("sol", "sol-en"):
    for v, n in (("guided", 2), ("autonomous", 1)):
        cs = blocs(d, f"C04-{v}", "courbe")
        ok(len(cs) == n, f"{d}/C04-{v} : {n} graphique(s)")
        for c in cs:
            ok("f(x) = 1200-100*x sur [2 ; 12]" in c and "g(x) = 200*x-300 sur [2 ; 8]" in c and "E(5 ; 700)" in c, f"{d}/C04-{v} f, g, E")
        ok("k(x) = 200*x-900 sur [5 ; 11]" in cs[-1] and "T(7 ; 500)" in cs[-1], f"{d}/C04-{v} k, T")

print(f"OK : {nb} assertions ({relues} relations numériques et {litterales} identités littérales relues)")
