"""Vérification des résultats des corrigés — « Extremums · Grands classiques » (2de).

Une assertion par résultat écrit dans les corrigés (sol/ et sol-en/, mêmes nombres). Les programmes Python sont LUS dans
les .md et exécutés ; celui à trous est comparé ligne à ligne à celui du corrigé. Les figures (triangle, pliage, boîte,
patrons) sont LUES et contrôlées : milieux, alignements, faces, arêtes cachées. Bibliothèque standard seulement.
Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-2de-variations/classiques/verif/assert_all.py
"""

import contextlib
import io
import itertools
import json
import math
import re
import textwrap
from fractions import Fraction as Fr
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
nb = 0


def ok(cond, label):
    global nb
    assert cond, label
    nb += 1


def proche(a, b, tol=1e-9):
    return abs(a - b) <= tol


def lire(dossier, nom):
    return (DIR / dossier / f"{nom}.md").read_text()


def blocs(dossier, nom, langue):
    return [
        textwrap.dedent(b)
        for b in re.findall(rf"^[ ]*```{langue}\n(.*?)^[ ]*```", lire(dossier, nom), re.S | re.M)
    ]


def lancer(code):
    espace, sortie = {}, io.StringIO()
    with contextlib.redirect_stdout(sortie):
        exec(code, espace)
    return espace, sortie.getvalue()


def formules(texte):
    texte = re.sub(r"\\text\{[^}]*\}", "", texte)
    toutes = re.findall(r"~([^~\n]+)~", texte) + re.findall(r"\$\$?([^$\n]+)\$", texte)
    return sorted(f for f in toutes if re.search(r"[\d=<>]", f))


def tableaux(dossier, nom):
    lignes = [x for x in lire(dossier, nom).splitlines() if x.strip().startswith("|")]
    cellules = [[float(v) for v in re.findall(r"\$(\d+(?:\.\d+)?)\$", x)] for x in lignes]
    return [c for c in cellules if c]


def ecrit(nom, *morceaux):
    for d in ("sol", "sol-en"):
        for m in morceaux:
            ok(m in lire(d, nom), f"{d}/{nom} : « {m} » écrit")


# ── Fichiers : FR et EN au complet, mêmes programmes, formules, tableaux et figures ─────
plan = json.loads((DIR / "plan.json").read_text())
cles = [e["key"] for e in plan["exercises"]]
ok(cles == ["C01", "C02"], "plan : C01 et C02")
attendus = {f"{c}-{v}" for c in cles for v in ("guided", "autonomous")}
for d in ("md", "sol", "en", "sol-en"):
    ok({p.stem for p in (DIR / d).glob("*.md")} == attendus, f"fichiers de {d}/")
sans_mots = lambda b: re.sub(r"^description:.*$", "", b, flags=re.M)
num = lambda t: re.findall(r"^(\d\.|   [a-z]\.)(?= |$)", t, re.M)
for nom in sorted(attendus):
    for fr, en in (("md", "en"), ("sol", "sol-en")):
        ok(blocs(fr, nom, "python") == blocs(en, nom, "python"), f"{nom} programmes {fr} = {en}")
        ok(tableaux(fr, nom) == tableaux(en, nom), f"{nom} tableaux {fr} = {en}")
        ok(formules(lire(fr, nom)) == formules(lire(en, nom)), f"{nom} formules {fr} = {en}")
        for genre in ("figure", "courbe", "variation"):
            f, e = ([sans_mots(b) for b in blocs(d, nom, genre)] for d in (fr, en))
            ok(f == e, f"{nom} blocs {genre} {fr} = {en}")
        for bloc in blocs(fr, nom, "python"):
            ok(all(len(x) <= 45 for x in bloc.splitlines()), f"{nom} lignes Python ≤ 45 caractères")
    ok(num(lire("md", nom)) == num(lire("sol", nom)) == num(lire("en", nom)) == num(lire("sol-en", nom)), f"{nom} numérotation")
    ok(len([x for x in num(lire("md", nom)) if x[0].isdigit()]) <= 6, f"{nom} au plus 6 questions")
    for d, mots in (("md", ("parabole", "fonction carré", "sommet de la courbe")), ("en", ("parabola", "square function"))):
        for dd in (d, d.replace("md", "sol") if d == "md" else "sol-en"):
            ok(not any(m in lire(dd, nom) for m in mots), f"{dd}/{nom} : rien du chapitre suivant")

# Égalités et comparaisons purement numériques : toutes recalculées.
egalites = 0
for d in ("md", "sol", "en", "sol-en"):
    for nom in sorted(attendus):
        t = lire(d, nom)
        for f in re.findall(r"~([^~\n]+)~", t) + re.findall(r"(?<!\$)\$([^$\n]+)\$(?!\$)", t):
            g = re.sub(r"\\dfrac\{([^{}]+)\}\{([^{}]+)\}", r"((\1)/(\2))", f)
            g = re.sub(r"(\d)\\sqrt", r"\1*\\sqrt", g)
            g = re.sub(r"\\sqrt\{([^{}]+)\}", r"((\1)**0.5)", g).replace("\\times", "*").replace("^", "**")
            if not re.fullmatch(r"[\d.+\-*/()<>= ]+", g.replace("\\approx", "=")) or not re.search(r"[<>=]|approx", g):
                continue
            exact, *approches = g.split("\\approx")
            valeurs = re.split(r"(<=|>=|<|>|=)", exact)
            v = [eval(x) for x in valeurs[::2]]
            for x, signe, y in zip(v, valeurs[1::2], v[1:]):
                ok(proche(x, y) if signe == "=" else eval(f"x {signe} y"), f"{d}/{nom} : {f}")
            for a in approches:
                ok(round(v[-1], len(a.partition(".")[2])) == float(a), f"{d}/{nom} : {f}")
            egalites += 1
ok(egalites >= 60, "garde contre un repérage cassé")

# ── C01 : le rectangle dans le triangle ────────────────────────────────────
f = lambda x: 12 * x - Fr(3, 2) * x**2
MN = lambda x: 12 - Fr(3, 2) * x
grille = [Fr(k, 10) for k in range(81)]
ok(MN(2) == 9 == 12 * Fr(6, 8) and f(2) == 18, "C01 x = 2")
ok(all(MN(x) == 12 * (8 - x) / 8 and f(x) == x * MN(x) for x in grille), "C01 formules")
ok(f(0) == f(8) == 0 and MN(0) == 12 and MN(8) == 0, "C01 bornes : [BC] puis [AH]")
for nom in ("C01-guided", "C01-autonomous"):
    ok(tableaux("sol", nom)[:4] == [[0, 1, 2, 3, 4], [f(x) for x in range(5)], [5, 6, 7, 8], [f(x) for x in range(5, 9)]], f"{nom} tableau")
    expr = re.search(r"^f\(x\) = (\S+) sur \[0 ; 8\]", blocs("sol", nom, "courbe")[0], re.M)[1].replace("^", "**")
    ok(all(eval(expr, {"x": x}) == f(x) for x in range(9)), f"{nom} courbe tracée")
    ok(re.findall(r"^  (\d): (\d+), (\w+)$", blocs("sol", nom, "variation")[0], re.M) == [("0", "0", "bottom"), ("4", "24", "top"), ("8", "0", "bottom")], f"{nom} tableau de variations")
couples = [(a, b) for a in grille for b in grille if a < b]
ok(all(f(b) - f(a) == (b - a) * (12 - Fr(3, 2) * (a + b)) for a, b in couples), "C01 f(b) − f(a)")
ok(all(f(a) < f(b) for a, b in couples if b <= 4), "C01 croissante sur [0 ; 4]")
ok(all(f(a) > f(b) for a, b in couples if a >= 4), "C01 décroissante sur [4 ; 8]")
ok(max(map(f, grille)) == 24 == f(4) and [x for x in grille if f(x) == 24] == [4] and MN(4) == 6, "C01 maximum 24, 6 sur 4")
ok(all(f(x) == 24 - Fr(3, 2) * (x - 4) ** 2 for x in grille) and 12 * 8 / 2 == 48 == 2 * f(4), "C01 autre preuve, moitié")
ok(f(6) == 18 and [x for x in grille if f(x) >= 18] == [x for x in grille if 2 <= x <= 6], "C01 au moins 18 : [2 ; 6]")
c = Fr(48, 10)
ok(MN(c) == c and f(c) == Fr(2304, 100) and f(c) / 24 == Fr(96, 100), "C01 carré 4.8, 23.04, 96 %")
for L, h in itertools.product((3, 7, 10, 12), (2, 5, Fr(24, 5), 8)):
    S = Fr(L) * h / 2
    for k in range(11):
        x = h * Fr(k, 10)
        F = L * x * (h - x) / h
        ok(F == S / 2 - Fr(L) / h * (x - Fr(h) / 2) ** 2 == L * x - L * x**2 / h, "C01 cas général")
        ok(F <= S / 2 and (F == S / 2) == (x == Fr(h) / 2), "C01 cas général, maximum")
ok(6**2 + 8**2 == 10**2 and Fr(2 * 24, 10) == Fr(48, 10), "C01 triangle 6, 8, 10 ; hauteur 4.8")
ok([(L / 2 * h / 2, round(2 * (L / 2 + h / 2), 9)) for L, h in ((10, 4.8), (8, 6))] == [(12, 14.8), (12, 14)], "C01 aires 12, périmètres")
ecrit("C01-guided", "~2*(5+2.4)=14.8~", "~2*(4+3)=14~", "$[2\\,;6]$", "~48-18=30~", "~4.8^2=23.04~")


def points(bloc):
    return {n: (float(x), float(y)) for n, x, y in re.findall(r"^(\w) = point\((\S+), (\S+), etiquette", bloc, re.M)}


milieu = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
sur = lambda m, p, q: proche((q[0] - p[0]) * (m[1] - p[1]), (q[1] - p[1]) * (m[0] - p[0])) and min(p[0], q[0]) <= m[0] <= max(p[0], q[0])


def triangle_juste(P, label):
    ok((P["A"], P["B"], P["C"], P["H"]) == ((5, 8), (0, 0), (12, 0), (5, 0)), f"{label} : BC = 12, AH = 8, BH = 5")
    ok(P["H"] != milieu(P["B"], P["C"]), f"{label} : H n'est pas le milieu de [BC]")
    ok(sur(P["M"], P["A"], P["B"]) and sur(P["N"], P["A"], P["C"]), f"{label} : M sur [AB], N sur [AC]")
    ok(P["M"][0] == P["Q"][0] and P["N"][0] == P["P"][0] and P["M"][1] == P["N"][1] and P["P"][1] == P["Q"][1] == 0, f"{label} : rectangle")
    ok(proche(P["N"][0] - P["M"][0], float(MN(Fr(P["M"][1])))), f"{label} : MN = 12 − 1.5x")


def aire(*pts):
    return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


for nom in ("C01-guided", "C01-autonomous"):
    P = points(blocs("md", nom, "figure")[0])
    triangle_juste(P, f"{nom} énoncé")
    ok(P["M"][1] not in (2, 4, 4.8), f"{nom} : la figure ne donne pas la réponse")
    P = points(blocs("sol", nom, "figure")[0])
    triangle_juste(P, f"{nom} pliage")
    ok(P["M"][1] == 4 and P["K"] == milieu(P["A"], P["H"]), f"{nom} : K milieu de [AH]")
    ok(P["Q"] == milieu(P["B"], P["H"]) and P["P"] == milieu(P["H"], P["C"]) and P["M"] == milieu(P["A"], P["B"]), f"{nom} : Q, P et M milieux")
    ok((P["A"][0], 2 * P["M"][1] - P["A"][1]) == P["H"], f"{nom} : A arrive en H")
    ok((2 * P["Q"][0] - P["B"][0], 0) == P["H"] == (2 * P["P"][0] - P["C"][0], 0), f"{nom} : B et C arrivent en H")
    ok(aire(P["H"], P["M"], P["N"]) + aire(P["H"], P["M"], P["Q"]) + aire(P["H"], P["N"], P["P"]) == 24 == aire(P["M"], P["N"], P["P"], P["Q"]), f"{nom} : trois triangles = rectangle")
    ok([aire(P["A"], P["M"], P["N"]), aire(P["B"], P["M"], P["Q"]), aire(P["C"], P["N"], P["P"])] == [aire(P["H"], P["M"], P["N"]), aire(P["H"], P["M"], P["Q"]), aire(P["H"], P["N"], P["P"])], f"{nom} : coins = triangles repliés")
# Remarque x = 2 : chaque point du rectangle est recouvert, et le coin A dépasse sous [BC].
m, n = (1.25, 2), (10.25, 2)


def dans(p, a, b, c):
    s = [(v[0] - u[0]) * (p[1] - u[1]) - (v[1] - u[1]) * (p[0] - u[0]) for u, v in ((a, b), (b, c), (c, a))]
    return all(x >= -1e-9 for x in s) or all(x <= 1e-9 for x in s)


replies = [((5, 2 * 2 - 8), m, n), ((2.5, 0), m, (1.25, 0)), ((20.5 - 12, 0), n, (10.25, 0))]
ok(all(any(dans((1.25 + 9 * i / 60, j / 20), *t) for t in replies) for i in range(61) for j in range(41)), "C01 x = 2 : rectangle recouvert")
ok(replies[0][0][1] == -4 and 48 - f(2) == 30 > f(2), "C01 x = 2 : les coins débordent")

# ── C02 : la fourmi sur la boîte ───────────────────────────────────────────
g = lambda x: math.sqrt(x**2 + 9) + math.sqrt((6 - x) ** 2 + 16)
S3 = dict(A=(0, 0, 0), B=(6, 0, 0), C=(6, 4, 0), D=(0, 4, 0), E=(0, 0, 3), F=(6, 0, 3), G=(6, 4, 3), H=(0, 4, 3))
ok(math.dist(S3["A"], S3["B"]) == 6 and math.dist(S3["B"], S3["C"]) == 4 and math.dist(S3["A"], S3["E"]) == 3, "C02 boîte")
ok(6 + 4 + 3 == 13 and 6**2 + 4**2 == 52 and proche(math.dist(S3["A"], S3["G"]) ** 2, 61) and round(61**0.5, 2) == 7.81, "C02 13 et √61")
ok(all(proche(math.dist(S3["A"], (x, 0, 3)) + math.dist((x, 0, 3), S3["G"]), g(x)) for x in (0, 1.3, 2, 5, 6)), "C02 f(x) = AM + MG")
ok(tableaux("sol", "C02-guided") == [[0, 1, 2, 3], [round(g(x), 2) for x in range(4)], [4, 5, 6], [round(g(x), 2) for x in (4, 5, 6)]], "C02 tableau")
ok([round(g(x), 2) for x in range(7)] == [10.21, 9.57, 9.26, 9.24, 9.47, 9.95, 10.71], "C02 valeurs du plan")
x0 = 18 / 7
fin = [k / 1000 for k in range(6001)]
ok(all(g(a) > g(b) for a, b in zip(fin, fin[1:]) if b <= x0) and all(g(a) < g(b) for a, b in zip(fin, fin[1:]) if a >= x0), "C02 variations")
ok(proche(g(x0), 85**0.5) and all(g(x) >= 85**0.5 - 1e-12 for x in fin) and 2 < x0 < 3 and round(x0, 2) == 2.57, "C02 minimum √85 en 18/7")
ok(Fr(18, 7) / 6 == Fr(3, 7) and 6**2 + 7**2 == 85, "C02 Thalès et Pythagore")
trous, = blocs("md", "C02-guided", "python")
prog, = blocs("sol", "C02-guided", "python")
a, b = trous.splitlines(), prog.splitlines()
ok(len(a) == len(b) and all(re.fullmatch(".+".join(map(re.escape, x.split("......"))), y) for x, y in zip(a, b)), "C02 programme complété")
ok(trous.count("......") == 4 and prog == blocs("sol", "C02-autonomous", "python")[0], "C02 même programme")
esp, sortie = lancer(prog)
ok(round(esp["x_min"], 2) == 2.57 and round(esp["m"], 4) == 9.2195 and round(esp["m"], 2) == 9.22, "C02 balayage")
ok([round(float(v), 4) for v in sortie.split()] == [2.57, 9.2195] and proche(esp["x"], 6) and esp["k"] == 600, "C02 sortie, fin à 6")
ok(esp["m"] > 85**0.5, "C02 le balayage n'atteint pas le minimum exact")
for nom in ("C02-guided", "C02-autonomous"):
    expr = re.search(r"^f\(x\) = (\S+) sur \[0 ; 6\]", blocs("sol", nom, "courbe")[0], re.M)[1].replace("^", "**")
    ok(all(proche(eval(expr, {"x": x, "sqrt": math.sqrt}), g(x)) for x in range(7)), f"{nom} courbe tracée")

# Passages par deux faces : retrouvés par le calcul, puis comparés au corrigé.
faces = {"avant": "ABFE", "dessous": "ABCD", "gauche": "ADHE", "dessus": "EFGH", "droite": "BCGF", "arrière": "CDHG"}
ok(all(any(len({S3[s][i] for s in fa}) == 1 for i in range(3)) for fa in faces.values()), "C02 six faces planes")
passages = {}
for (n1, f1), (n2, f2) in itertools.product(faces.items(), repeat=2):
    if "A" in f1 and "G" in f2 and len(set(f1) & set(f2)) == 2:
        u, v = sorted(set(f1) & set(f2))
        ar = round(math.dist(S3[u], S3[v]))
        passages[f"{n1} puis {n2}"] = (u + v, ar, ar**2 + (13 - ar) ** 2)
ok(passages == {
    "avant puis dessus": ("EF", 6, 85), "dessous puis arrière": ("CD", 6, 85),
    "gauche puis dessus": ("EH", 4, 97), "dessous puis droite": ("BC", 4, 97),
    "avant puis droite": ("BF", 3, 109), "gauche puis arrière": ("DH", 3, 109),
}, "C02 six passages, trois longueurs")
for nom_p, (ar, _, _) in passages.items():
    ok(re.search(rf"{nom_p} par \$\[{ar}\]\$", lire("sol", "C02-autonomous")), f"C02 {nom_p} par [{ar}]")
# Chaque longueur est bien le minimum du trajet réel dans l'espace, M parcourant l'arête.
for ar, _, carre in passages.values():
    p, q = S3[ar[0]], S3[ar[1]]
    pas = [[p[i] + (q[i] - p[i]) * k / 5000 for i in range(3)] for k in range(5001)]
    ok(proche(min(math.dist(S3["A"], z) + math.dist(z, S3["G"]) for z in pas), carre**0.5, 1e-5), f"C02 minimum par [{ar}]")
ok(61 + 24 == 85 and 61 + 36 == 97 and 61 + 48 == 109 and (2 * 4 * 3, 2 * 6 * 3, 2 * 6 * 4) == (24, 36, 48), "C02 règle vérifiée")
for a, b, c in itertools.product(range(1, 7), repeat=3):
    v = {x: x**2 + (a + b + c - x) ** 2 for x in (a, b, c)}
    ok(a**2 + (b + c) ** 2 == a**2 + b**2 + c**2 + 2 * b * c and min(v.values()) == v[max(a, b, c)], "C02 règle générale")
ok(10**2 + 20**2 == 500 and round(500**0.5, 1) == 22.4 and proche(500**0.5, 10 * 5**0.5) and Fr(10 * 10, 20) == 5, "C02 cube, milieu")
ecrit("C02-guided", "$x=\\dfrac{18}{7}\\approx2.57$", "~9.2195~", "~10+10+10=30~", "~85<97<109~")

# La perspective : projection cohérente, arêtes cachées = celles du sommet D.
for nom in ("C02-guided", "C02-autonomous"):
    fig = blocs("md", nom, "figure")[0]
    P = points(re.sub(r', couleur="rouge"', "", fig))
    fuite = (P["C"][0] - P["B"][0], P["C"][1] - P["B"][1])
    ok(all(proche(P[s][0], X + fuite[0] * Y / 4) and proche(P[s][1], Z + fuite[1] * Y / 4) for s, (X, Y, Z) in S3.items()), f"{nom} projection")
    par_pos = {v: k for k, v in P.items()}
    aretes = {}
    for x1, y1, x2, y2, st in re.findall(r"segment\(point\((\S+), (\S+), visible=faux\), point\((\S+), (\S+), visible=faux\), couleur=\"bleu\", (.*)\)", fig):
        aretes["".join(sorted(par_pos[float(x1), float(y1)] + par_pos[float(x2), float(y2)]))] = "tirets" in st
    vraies = {"".join(sorted(u + v)) for u, v in itertools.combinations(S3, 2) if sum(i != j for i, j in zip(S3[u], S3[v])) == 1}
    ok(set(aretes) == vraies and len(vraies) == 12, f"{nom} douze arêtes")
    # On voit avant (y = 0), dessus (z = 3), droite (x = 6) : une arête est cachée si aucune de ses faces n'est vue.
    vues = [set(faces[k]) for k in ("avant", "dessus", "droite")]
    ok(fuite[0] > 0 and fuite[1] > 0, f"{nom} vue de droite et de dessus")
    ok(all(cachee == (not any(set(ar) <= v for v in vues)) for ar, cachee in aretes.items()), f"{nom} arêtes cachées")
    ok({k for k, v in aretes.items() if v} == {"AD", "CD", "DH"}, f"{nom} cachées : AD, CD, DH")
    ok(P["M"][1] == 3 and P["M"][0] not in (2, 2.57, 3), f"{nom} M sur [EF], hors réponse")

# Les patrons : longueurs conservées, segment [AG] à la bonne longueur, traversant l'arête commune.
for nom in ("C02-guided", "C02-autonomous"):
    p1, p2 = blocs("sol", nom, "figure")
    P = points(p1)
    for fa in ("ABFE", "EFGH"):
        ok(all(proche(math.dist(P[u], P[v]), math.dist(S3[u], S3[v])) for u, v in itertools.combinations(fa, 2)), f"{nom} patron {fa}")
    ok(proche(math.dist(P["A"], P["G"]), 85**0.5) and proche(P["M"][0], x0, 1e-3) and P["M"][1] == 3, f"{nom} M au bon endroit")
    rects = [[tuple(map(float, q)) for q in re.findall(r"point\((\S+), (\S+), visible=faux\)", l)] for l in p2.splitlines() if l.startswith("polygone")]
    textes = [(float(x), float(y), t) for x, y, t in re.findall(r'texte\((\S+), (\S+), "([A-H])"\)', p2)]
    diag = [[tuple(map(float, q)) for q in re.findall(r"point\((\S+), (\S+), visible=faux\)", l)] for l in p2.splitlines() if l.startswith("segment")]
    for k, (deux, ar, carre) in enumerate(((("ABFE", "BCGF"), "BF", 109), (("ADHE", "EFGH"), "EH", 97))):
        coins = {q for r in rects[2 * k : 2 * k + 2] for q in r}
        T = {t: min(coins, key=lambda q: math.dist(q, (x, y))) for x, y, t in textes[6 * k : 6 * k + 6]}
        ok(len(set(T.values())) == 6, f"{nom} six sommets nommés")
        for fa, r in zip(deux, rects[2 * k : 2 * k + 2]):
            ok({T[s] for s in fa} == set(r), f"{nom} sommets de {fa}")
            ok(all(proche(math.dist(T[u], T[v]), math.dist(S3[u], S3[v]), 1e-6) for u, v in itertools.combinations(fa, 2)), f"{nom} patron {fa}")
        ok(diag[k] == [T["A"], T["G"]] and proche(math.dist(*diag[k]) ** 2, carre, 1e-6), f"{nom} diagonale √{carre}")
        ok(T[ar[0]][0] == T[ar[1]][0], f"{nom} arête commune [{ar}]")

print(f"OK : {nb} assertions ({egalites} égalités numériques relues)")
