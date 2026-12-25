"""Vérification des résultats — « Équations de droites · Pour aller plus loin » (Seconde).

Chaque résultat des corrigés est recalculé ET cherché dans sol/ et sol-en/. Les nœuds de chaque polygone
cité sont comptés un par un ; les polygones et les nœuds colorés des figures sont relus dans les .md.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import re
import textwrap
from fractions import Fraction as F
from math import gcd, isclose, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VERSIONS = ("guided", "autonomous")
G, AU = ("guided",), ("autonomous",)
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def present(dossiers, cle, textes, v):
    for t in textes:
        for d in dossiers:
            for x in v:
                ok(t in lire(f"{d}/{cle}-{x}.md"), f"{d}/{cle}-{x} : « {t} » absent")


def corrige(cle, *textes, v=VERSIONS):
    present(("sol", "sol-en"), cle, textes, v)


def enonce(cle, *textes, v=VERSIONS):
    present(("md", "en"), cle, textes, v)


def blocs(chemin):
    return [textwrap.dedent(c) for _, c in re.findall(r"^( *)```figure\n(.*?)^\1```$", lire(chemin), re.S | re.M)]


def sans_code(chemin):
    return re.sub(r"^ *```.*?^ *```$", "", lire(chemin), flags=re.S | re.M)


# ── Structure : numérotation, parité des formules et des figures FR / EN ─────
def numeros(chemin):
    res, q = [], None
    for ligne in sans_code(chemin).splitlines():
        if m := re.match(r"(\d)\.( |$)", ligne):
            q = m[1]
            res.append((q, ""))
        elif m := re.match(r"   ([a-f])\. ", ligne):
            res.append((q, m[1]))
    return res


def formules(chemin):
    lues = re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", sans_code(chemin), re.S)
    # Les noms d'axes et les lettres seules ne se répètent pas pareil d'une langue à l'autre
    return sorted(f for f in lues if len(f.strip("$~")) > 1)


ATTENDU = {
    ("P01", "guided"): ("abcd abc abc ab abc", 2, 3),
    ("P01", "autonomous"): ("ab ab ab ab", 2, 3),
    ("P02", "guided"): ("abc abc abc abcd abc abc", 3, 4),
    ("P02", "autonomous"): ("ab abc abc ab", 3, 3),
}
for (cle, v), (plan, nmd, nsol) in ATTENDU.items():
    ref = [(str(i), s) for i, l in enumerate(plan.split(), 1) for s in ["", *l]]
    for d, n in (("md", nmd), ("en", nmd), ("sol", nsol), ("sol-en", nsol)):
        f = f"{d}/{cle}-{v}.md"
        ok(numeros(f) == ref, f"{f} numérotation")
        ok(len(blocs(f)) == n and all("\ndescription: " in b for b in blocs(f)), f"{f} : {n} figures décrites")
        ok(not re.search(r"\\quad|\\boxed|\\phantom|discriminant|Fibonacci|PGCD|\\sum|\\forall", lire(f)), f"{f} mot interdit")
    for a, b in (("md", "en"), ("sol", "sol-en")):
        fa, fb = formules(f"{a}/{cle}-{v}.md"), formules(f"{b}/{cle}-{v}.md")
        ok(len(fa) > 20 and fa == fb, f"{cle}-{v} formules {a}/{b} : {set(fa) ^ set(fb)}")
        nets = [[re.sub(r"^description:.*$", "", c, flags=re.M) for c in blocs(f"{x}/{cle}-{v}.md")] for x in (a, b)]
        ok(nets[0] == nets[1], f"{cle}-{v} mêmes figures {a}/{b}")
# Les outils neufs sont écrits en entier, à l'identique, dans les deux variantes
for d in ("md", "en"):
    for cle, outils in (
        ("P01", (("**Un premier outil", "**A first tool", "$(0\\,;4)$."), ("**Un second outil", "**A second tool", "belts.|ceinture."))),
        ("P02", (("**Les mots", "**The words", "l'aire.|the area."), ("**Un outil", "**A tool", "retrouve le rectangle.|rectangle back."))),
    ):
        for fr, en, fin in outils:
            lus = []
            for v in VERSIONS:
                t = re.sub(r"(?m)^ +", "", lire(f"{d}/{cle}-{v}.md"))
                t = t[t.index(fr if d == "md" else en) :]
                lus.append(re.split(r"\n\n(?=a\. |1\. |\*\*Un second|\*\*A second)", t)[0])
            ok(lus[0] == lus[1] and len(lus[0]) > 600 and lus[0].endswith(tuple(fin.split("|"))), f"{d} {cle} outil identique")

# ═════ P01 ═══════════════════════════════════════════════════════════════════
C = "P01"


def possible(x, y, h=40, cuir=60, ferm=25):
    return x >= 0 and y >= 0 and x + y <= h and 2 * x + y <= cuir and x <= ferm


def meilleur(a, b, **r):
    """Meilleur bénéfice ENTIER par essai de toutes les fabrications, et où il est atteint."""
    val = {(x, y): a * x + b * y for x in range(62) for y in range(62) if possible(x, y, **r)}
    m = max(val.values())
    return m, sorted(p for p, w in val.items() if w == m)


def sommets(contraintes):
    """Sommets de la région : intersections de deux bords qui vérifient tout. Contrainte (a,b,c) : ax+by<=c."""
    res = set()
    for i, (a, b, c) in enumerate(contraintes):
        for a2, b2, c2 in contraintes[i + 1 :]:
            if (det := a * b2 - a2 * b) == 0:
                continue
            x, y = F(c * b2 - c2 * b, det), F(a * c2 - a2 * c, det)
            if all(u * x + v * y <= w for u, v, w in contraintes):
                res.add((x, y))
    return res


# Exemple du demi-plan et des droites de même bénéfice (énoncé)
for x in range(-20, 21):
    for y in range(-20, 21):
        ok((x + 2 * y <= 8) == (y <= F(-1, 2) * x + 4), "x+2y<=8 équivaut à y<=-0.5x+4")
        ok((3 * x + 4 * y == 12) == (y == F(-3, 4) * x + 3) and (3 * x + 4 * y == 24) == (y == F(-3, 4) * x + 6), "12 € et 24 €")
ok(0 + 2 * 0 <= 8 < 6 + 2 * 3 == 12, "contrôles (0;0) et (6;3)")
EX = sommets([(-1, 0, 0), (0, -1, 0), (1, 2, 8)])
ok(EX == {(0, 0), (8, 0), (0, 4)} and {p: 3 * p[0] + 4 * p[1] for p in EX} == {(0, 0): 0, (8, 0): 24, (0, 4): 16}, "exemple")
enonce(C, "$y\\leqslant-0.5x+4$", "$y=-0.75x+3$", "$y=-0.75x+6$", "| $0$ | $24$ | $16$ |", "$6+2\\times3=12$")
enonce(C, "| $2$ | $1$ | $60$ |", "| $1$ | $1$ | $40$ |", "| $1$ | $0$ | $25$ |", "| $50$ | $30$ | |")
# 1. Contraintes, région
for (x, y), dit in {(10, 20): (30, 40, 10, True), (20, 25): (45, 65, 20, False), (25, 12): (37, 62, 25, False)}.items():
    ok((x + y, 2 * x + y, x, possible(x, y)) == dit, f"fabrication {x},{y}")
    corrige(C, f"| $({x}\\,;{y})$ | ${dit[0]}$ | ${dit[1]}$ | ${dit[2]}$ |", v=G)
CONTR = [(-1, 0, 0), (0, -1, 0), (1, 1, 40), (2, 1, 60), (1, 0, 25)]
S = [(0, 0), (25, 0), (25, 10), (20, 20), (0, 40)]
ok(sommets(CONTR) == set(S), "sommets de la région")
corrige(C, *[f"- $({x}\\,;{y})$" for x, y in S])


# 2 et 4. Bénéfices aux sommets, meilleures fabrications (contrôlées sur tous les points entiers)
def tableau(a, b, attendu):
    ok([a * x + b * y for x, y in S] == attendu, f"bénéfices {a},{b}")
    corrige(C, "\n".join(f"      | $({x}\\,;{y})$ | ${w}$ |" for (x, y), w in zip(S, attendu)))


tableau(50, 30, [0, 1250, 1550, 1600, 1200])
tableau(70, 30, [0, 1750, 2050, 2000, 1200])
ok(meilleur(50, 30) == (1600, [(20, 20)]), "50 € : 1600 en (20;20) seulement")
ok(meilleur(70, 30) == (2050, [(25, 10)]), "70 € : 2050 en (25;10) seulement")
SIX = [(20, 20), (21, 18), (22, 16), (23, 14), (24, 12), (25, 10)]
ok(meilleur(60, 30) == (1800, SIX), "60 € : 1800, six fabrications")
corrige(C, *[f"$({x}\\,;{y})$" for x, y in SIX])
ok(F(-50, 30) == F(-5, 3) and F(600, 30) == 20 and F(900, 30) == 30 and F(-70, 30) == F(-7, 3), "pentes")
ok(-2 < F(-5, 3) < -1 and F(-7, 3) < -2 and F(-60, 30) == -2, "ordre des pentes")
corrige(C, "$y=-\\dfrac{5}{3}x+30$", "$-\\dfrac{7}{3}$")
# 3. Démonstration : identité, valeurs de m et n
for x in range(-5, 6):
    for y in range(-5, 6):
        ok(50 * x + 30 * y == 10 * (x + y) + 20 * (2 * x + y) and 60 * x + 30 * y == 30 * (2 * x + y), "identités")
n_, m_ = 50 - 30, 30 - 20
ok((m_, n_) == (10, 20) and m_ + 2 * n_ == 50 and m_ + n_ == 30 and 10 * 40 + 20 * 60 == 1600, "m=10, n=20")
corrige(C, "10\\times40+20\\times60")
# 5. Une ressource de plus
ok(meilleur(50, 30, h=41) == (1610, [(19, 22)]) and 10 * 41 + 20 * 60 == 1610 and 19 + 22 == 41 and 2 * 19 + 22 == 60, "une heure")
ok(meilleur(50, 30, cuir=61) == (1620, [(21, 19)]) and 10 * 40 + 20 * 61 == 1620 and 21 + 19 == 40 and 2 * 21 + 19 == 61, "une feuille")
ok(meilleur(50, 30, ferm=26) == (1600, [(20, 20)]) and 25 - 20 == 5, "un fermoir")
corrige(C, "10\\times41+20\\times60", "10\\times40+20\\times61", "~x=19~", "~x=21~", "1610", "1620")

# ═════ P02 ═══════════════════════════════════════════════════════════════════
C = "P02"


def aire(p):
    return abs(sum(F(a * d - c * b) for (a, b), (c, d) in zip(p, p[1:] + p[:1]))) / 2


def noeuds(p):
    """Compte un par un les nœuds intérieurs et du bord (sans la formule)."""
    xs, ys = [a for a, _ in p], [b for _, b in p]
    dedans, bord = set(), set()
    for x in range(min(xs), max(xs) + 1):
        for y in range(min(ys), max(ys) + 1):
            sur, pair = False, False
            for (a, b), (c, d) in zip(p, p[1:] + p[:1]):
                if (c - a) * (y - b) == (d - b) * (x - a) and min(a, c) <= x <= max(a, c) and min(b, d) <= y <= max(b, d):
                    sur = True
                if (b > y) != (d > y) and x < a + F((y - b) * (c - a), d - b):
                    pair = not pair
            if sur:
                bord.add((x, y))
            elif pair:
                dedans.add((x, y))
    return dedans, bord


def pick(p, attendu=None):
    i, b = map(len, noeuds(p))
    ok(aire(p) == i + F(b, 2) - 1, f"Pick {p}")
    if attendu:
        ok((i, b, aire(p)) == attendu, f"{p} : {i}, {b}, {aire(p)}")
    return i, b, aire(p)


POLY = [(0, 0), (6, 0), (8, 4), (4, 3), (1, 5)]
TRI = [(0, 0), (6, 2), (2, 5)]
FIN = [(0, 0), (5, 2), (13, 5)]
pick([(0, 0), (4, 0), (2, 3)], (4, 6, 6))
pick([(0, 0), (4, 0), (4, 3), (0, 3)], (6, 14, 12))
pick([(0, 0), (4, 0), (0, 3)], (3, 8, 6))
pick(POLY, (20, 11, F(49, 2)))
pick([(0, 0), (12, 0), (12, 8)], (37, 24, 48))
pick([(0, 0), (12, 0), (12, 8), (0, 8)], (77, 40, 96))
pick(TRI, (12, 4, 13))
pick(FIN, (0, 3, F(1, 2)))
enonce(C, "~I=4~", "~B=6~", "$\\mathcal{A}=4+\\dfrac{6}{2}-1=6$")
corrige(C, "~I=20~", "~B=11~", "20+\\dfrac{11}{2}-1=24.5", "| $6$ | $6$ | $6$ | $2$ |", "$I=\\dfrac{77-3}{2}=37$", "$B=13+8+3=24$", "~I=12~", "~B=4~")
corrige(C, "~I=6~", "~B=14~", "~I=3~", "~B=8~", v=G)
D, B = noeuds(POLY)
ok([sum(y == k for _, y in D) for k in (1, 2, 3, 4)] == [6, 6, 6, 2], "lignes du polygone")
ok(B == {(x, 0) for x in range(7)} | {(8, 4), (4, 3), (1, 5), (7, 2)}, "bord du polygone")
# Découpage du rectangle 8 × 5
MORC = [
    ([(6, 0), (8, 0), (8, 4)], 4), ([(0, 0), (1, 5), (0, 5)], F(5, 2)), ([(1, 5), (4, 3), (4, 5)], 3),
    ([(4, 4), (8, 4), (8, 5), (4, 5)], 4), ([(4, 3), (8, 4), (4, 4)], 2),
]
for p, a in MORC:
    pick(p)
    ok(aire(p) == a, f"morceau {p}")
ok(sum(a for _, a in MORC) == F(31, 2) and 40 - F(31, 2) == aire(POLY) == F(49, 2), "40 - 15.5 = 24.5")
corrige(C, "$4+2.5+3+4+2=15.5$", "$40-15.5=24.5$")
# Rectangles et triangles rectangles, cas général
for m in range(1, 13):
    for n in range(1, 13):
        i, b, a = pick([(0, 0), (m, 0), (m, n), (0, n)])
        ok((i, b, a) == ((m - 1) * (n - 1), 2 * (m + n), m * n), "rectangle m × n")
        i, b, a = pick([(0, 0), (m, 0), (m, n)])
        k = sum(1 for x in range(1, m) if (n * x) % m == 0)
        ok(k == gcd(m, n) - 1 and 2 * i == (m - 1) * (n - 1) - k and b == m + n + 1 + k and 2 * i + b == m * n + 2, "triangle rectangle")
ok([x for x in range(1, 12) if F(2, 3) * x == int(F(2, 3) * x)] == [3, 6, 9], "nœuds de l'hypoténuse")
d1 = noeuds([(0, 0), (12, 0), (12, 8)])[0]
ok({(12 - x, 8 - y) for x, y in d1} == noeuds([(0, 0), (12, 8), (0, 8)])[0], "symétrie de centre (6;4)")


# Collage : l'exemple de l'énoncé, puis le triangle dans le rectangle 6 × 5, étape par étape
def colle(p, q, tout, k):
    (i1, b1, a1), (i2, b2, a2), (i, b, a) = pick(p), pick(q), pick(tout)
    communs = noeuds(p)[1] & noeuds(q)[1]
    ok(len(communs) == k + 2 and a == a1 + a2, f"collage : {k} nœuds entre les extrémités")
    ok(i == i1 + i2 + k and b == b1 + b2 - 2 * k - 2, "I et B après collage")
    ok(i + F(b, 2) - 1 == (i1 + F(b1, 2) - 1) + (i2 + F(b2, 2) - 1), "les nombres de Pick s'ajoutent")


pick([(0, 0), (2, 0), (2, 3), (0, 3)], (2, 10, 6))
pick([(2, 0), (4, 0), (2, 3)], (1, 6, 3))
pick([(0, 0), (4, 0), (2, 3), (0, 3)], (5, 10, 9))
colle([(0, 0), (2, 0), (2, 3), (0, 3)], [(2, 0), (4, 0), (2, 3)], [(0, 0), (4, 0), (2, 3), (0, 3)], 2)
enonce(C, "| $2$ | $10$ | $6$ |", "| $1$ | $6$ | $3$ |", "| $5$ | $10$ | $9$ |")
T1, T2, T3 = [(0, 0), (6, 0), (6, 2)], [(6, 2), (6, 5), (2, 5)], [(0, 0), (2, 5), (0, 5)]
ok([aire(t) for t in (T1, T2, T3)] == [6, 6, 5] and 30 - 6 - 6 - 5 == 13, "30 - 6 - 6 - 5 = 13")
E1 = [(0, 0), (6, 2), (2, 5), (0, 5)]
E2 = [(0, 0), (6, 2), (6, 5), (0, 5)]
colle(TRI, T3, E1, 0)
colle(E1, T2, E2, 0)
colle(E2, T1, [(0, 0), (6, 0), (6, 5), (0, 5)], 1)
corrige(C, "$30-6-6-5=13$", "$(3\\,;1)$")
# Partie commune formée de deux côtés qui se suivent (cas signalé dans l'admis) : même calcul
colle([(0, 0), (4, 4), (1, 2), (0, 4)], [(4, 4), (0, 4), (1, 2)], [(0, 0), (4, 4), (0, 4)], 1)
# Le plus petit triangle : tous les triangles d'une grille 5 × 5
G5 = [(x, y) for x in range(5) for y in range(5)]
mini = set()
for q in G5:
    for r in G5:
        t = [(0, 0), q, r]
        if aire(t) > 0:
            i, b, a = pick(t)
            ok(a >= F(1, 2) and b >= 3 and (a == F(1, 2)) == (i == 0 and b == 3), "aire au moins 1/2")
            mini.add(a)
ok(min(mini) == F(1, 2), "1/2 est atteint")
ok(F(5, 13) * 5 == F(25, 13) < 2, "(5;2) au-dessus de la droite")
ok(F(5 * 2, 2) + 8 * 2 + F(8 * 3, 2) == 33 and 33 - F(13 * 5, 2) == F(1, 2) == aire(FIN), "33 - 32.5")
ok(13**2 + 5**2 == 194 and round(sqrt(194), 1) == 13.9, "grand côté")
corrige(C, "$33-32.5=\\dfrac{1}{2}$", "\\sqrt{194}\\approx13.9", v=G)
# Triangle équilatéral : hauteur, aire ; aucun dans une grille 13 × 13
for c in (1.0, 2.5, 7.0):
    ok(isclose(c * sqrt(c * c - c * c / 4) / 2, c * c * sqrt(3) / 4), "aire c²√3/4")
G13 = [(x, y) for x in range(-6, 7) for y in range(-6, 7) if (x, y) != (0, 0)]
ok(not any(a * a + b * b == u * u + w * w == (a - u) ** 2 + (b - w) ** 2 for a, b in G13 for u, w in G13), "aucun équilatéral")
corrige(C, "~2I+B-2~", "\\dfrac{c^2\\sqrt{3}}{4}", "\\sqrt{3}=\\dfrac{2N}{c^2}")
# Ce qui est admis est dit, dans l'énoncé et dans le corrigé
for d, mot in (("md", "**On admet**"), ("en", "**We accept without proof**")):
    for v in VERSIONS:
        ok(lire(f"{d}/{C}-{v}.md").count(mot) == 2, f"{d}/{C}-{v} : deux points admis")
for d, mot in (("sol", "**On a admis**"), ("sol-en", "**We have accepted without proof**")):
    for v in VERSIONS:
        ok(mot in lire(f"{d}/{C}-{v}.md"), f"{d}/{C}-{v} : le découpage admis est rappelé")

# ── Figures relues : polygones, droites, nœuds colorés ───────────────────────
NB = r"(-?[\d.]+)"


def lit_noeuds(b):
    pts = {}
    for l in re.sub(r"\n +", " ", b).splitlines():
        coul = re.search(r'couleur="(\w+)"', l)
        if m := re.match(rf"pour i de (\d+) a (\d+): point\(i, (\d+),", l):
            for x in range(int(m[1]), int(m[2]) + 1):
                pts[(x, int(m[3]))] = coul[1]
        elif m := re.match(rf"point\({NB}, {NB}, ", l):
            pts[(int(m[1]), int(m[2]))] = coul[1]
    return pts


def polys(b):
    return [[(F(x), F(y)) for x, y in re.findall(rf"point\({NB}, {NB}, visible", l)] for l in b.splitlines() if l.startswith("polygone(")]


for d, v, num, pol, bord in (
    ("md", "guided", 0, [(0, 0), (4, 0), (2, 3)], True), ("sol", "guided", 0, POLY, True), ("sol", "guided", 1, [(0, 0), (12, 0), (12, 8)], False),
    ("sol", "guided", 2, TRI, True), ("sol", "autonomous", 0, POLY, True),
):
    b = blocs(f"{d}/P02-{v}.md")[num]
    lus = lit_noeuds(b)
    i, bo = noeuds(pol)
    ok(polys(b)[0] == pol and {p for p, c in lus.items() if c == "orange"} == i, f"{d} {v} figure {num} : intérieur orange")
    ok({p for p, c in lus.items() if c == "bleu"} == (bo if bord else {(3, 2), (6, 4), (9, 6)}), f"{d} {v} figure {num} : bord bleu")
for v in VERSIONS:
    b = blocs(f"md/P02-{v}.md")[1]
    ok(polys(b) == [POLY] and not lit_noeuds(b), f"énoncé {v} : le polygone sans nœud coloré")
    desc = re.search(r"description: (.*)", b)[1]
    ok(not re.search(r"24|\b20\b|\b11\b|intérieur", desc), "la description ne donne pas la réponse")
ok(polys(blocs("sol/P02-guided.md")[3])[0] == FIN, "figure du triangle fin")
for v in VERSIONS:
    fg = blocs(f"sol/P01-{v}.md")
    ok(polys(fg[0])[0] == S and polys(fg[1])[0] == S, "région des figures")
    dr = [[(F(x), F(y)) for x, y in re.findall(rf"point\({NB}, {NB}, visible", l)] for g in fg for l in g.splitlines() if l.startswith("droite(")]
    eq = [(1, 1, 40), (2, 1, 60), (1, 0, 25), (50, 30, 600), (50, 30, 900), (50, 30, 1600), (2, 1, 60)]
    ok(len(dr) == 7 and all(a * x + b * y == c for (a, b, c), l in zip(eq, dr) for x, y in l), "droites des figures")
    ok(set(lit_noeuds(fg[2])) == set(SIX), "six points de la figure")

print(f"OK : {nb} assertions")
