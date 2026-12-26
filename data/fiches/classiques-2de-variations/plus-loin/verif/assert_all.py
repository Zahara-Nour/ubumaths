"""Vérification des résultats — « Extremums · Pour aller plus loin » (Seconde).

Chaque résultat des corrigés est recalculé ET cherché dans sol/ et sol-en/. Les figures et les courbes
sont relues : points, droites et aires sont recalculés à partir du script écrit dans les .md.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import re
import textwrap
from fractions import Fraction as F
from math import cos, dist, isclose, pi, radians, sin, sqrt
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


def proche(x, y, d=0):
    """y est l'arrondi de x à d décimales."""
    return abs(x - y) <= 0.5 * 10**-d + 1e-12


def corrige(cle, *textes, v=VERSIONS):
    for t in textes:
        for d in ("sol", "sol-en"):
            for x in v:
                ok(t in lire(f"{d}/{cle}-{x}.md"), f"{d}/{cle}-{x} : « {t} » absent")


def enonce(cle, *textes, v=VERSIONS):
    for t in textes:
        for d in ("md", "en"):
            for x in v:
                ok(t in lire(f"{d}/{cle}-{x}.md"), f"{d}/{cle}-{x} : « {t} » absent")


def blocs(chemin, genre):
    return [textwrap.dedent(c) for _, c in re.findall(rf"^( *)```{genre}\n(.*?)^\1```$", lire(chemin), re.S | re.M)]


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
    return {f for f in lues if len(f.strip("$~")) > 1}


ATTENDU = {
    ("P01", "guided"): "abc abc abc abc abc", ("P01", "autonomous"): "ab ab ab ab",
    ("P02", "guided"): "abc abc abc abc abc abc", ("P02", "autonomous"): "abc ab ab ab",
}
for (cle, v), plan in ATTENDU.items():
    ref = [(str(i), s) for i, l in enumerate(plan.split(), 1) for s in ["", *l]]
    for d in ("md", "sol", "en", "sol-en"):
        ok(numeros(f"{d}/{cle}-{v}.md") == ref, f"{d}/{cle}-{v} numérotation")
    for a, b in (("md", "en"), ("sol", "sol-en")):
        fa, fb = formules(f"{a}/{cle}-{v}.md"), formules(f"{b}/{cle}-{v}.md")
        ok(len(fa) > 20 and fa == fb, f"{cle}-{v} formules {a}/{b} : {fa ^ fb}")
        for genre in ("figure", "courbe", "variation"):
            nets = [
                [re.sub(r"^description:.*$", "", c, flags=re.M).replace('"sea"', '"mer"') for c in blocs(f"{x}/{cle}-{v}.md", genre)]
                for x in (a, b)
            ]
            ok(nets[0] == nets[1], f"{cle}-{v} mêmes blocs {genre} {a}/{b}")
        for x in (a, b):
            t = lire(f"{x}/{cle}-{v}.md")
            ok(not re.search(r"\\lim|[fdpe]'\(|parabol|\\quad|\\boxed", t), f"{x}/{cle}-{v} notation interdite")
    # L'outil neuf est écrit en entier, à l'identique, dans les deux variantes
for d in ("md", "en"):
    for cle, debut, fin in (("P01", "**Un outil|**A new tool", "~6~."), ("P02", "**Un outil|**A new tool", "~1200~ m².")):
        outils = []
        for v in VERSIONS:
            t = re.sub(r"(?m)^ +", "", lire(f"{d}/{cle}-{v}.md"))
            i = next(t.index(x) for x in debut.split("|") if x in t)
            outils.append(t[i : t.index("\n\na. " if not (cle == "P01" and v == "autonomous") else "\n\n1. ", i)])
        ok(outils[0] == outils[1] and len(outils[0]) > 1200 and outils[0].endswith(fin), f"{d} {cle} outil identique")

# ═════ P01 ═══════════════════════════════════════════════════════════════════
C = "P01"


def d(t):
    return 10 * F(t) ** 2


def p(t):
    return 3 * F(t) ** 2


def e(t):
    return 60 * F(t) - 10 * F(t) ** 2


def taux(f, a, h):
    return (f(F(a) + h) - f(a)) / h


HS = [F(s) for s in ("1", "0.1", "0.01", "-1", "-0.1", "-0.01")]
ok([d(t) for t in range(6)] == [0, 10, 40, 90, 160, 250] and d(5) == 250, "distances ; planche de 2.5 m")
corrige(C, "| $0$ | $10$ | $40$ | $90$ | $160$ | $250$ |", v=G)
corrige(C, "~0~, ~10~, ~40~, ~90~, ~160~", v=AU)
ecarts = [d(t + 1) - d(t) for t in range(5)]
ok(ecarts == [10, 30, 50, 70, 90] and [x / 10 for x in ecarts] == [1, 3, 5, 7, 9], "nombres impairs")
corrige(C, "| $10$ | $30$ | $50$ | $70$ | $90$ |", "| $1$ | $3$ | $5$ | $7$ | $9$ |")
GR = [F(k, 4) for k in range(0, 21)]
for a in GR:
    for b in GR:
        ok(d(b) - d(a) == 10 * (b - a) * (b + a) and (a >= b or d(a) < d(b)), "d croissante")
# exemple p
ok(p(1) == 3 and p(F("1.5")) == F("6.75") and p(F("0.9")) == F("2.43"), "valeurs de p")
ok([taux(p, 1, F(h)) for h in ("0.5", "0.1", "0.01", "-0.01", "-0.1")] == [F(x) for x in ("7.5", "6.3", "6.03", "5.97", "5.7")], "tableau de p")
enonce(C, "$7.5$ | $6.3$ | $6.03$ | $5.97$ | $5.7$", r"\dfrac{2.43-3}{-0.1}=5.7", r"\dfrac{3.75}{0.5}=7.5", "~6+3h~")
for h in HS:
    ok(p(1 + h) - p(1) == 6 * h + 3 * h * h and taux(p, 1, h) == 6 + 3 * h, "taux de p")
    ok(taux(d, 2, h) == 40 + 10 * h, "taux de d en 2")
    for a in GR:
        ok(d(a + h) - d(a) == 20 * a * h + 10 * h * h and taux(d, a, h) == 20 * a + 10 * h, "taux de d")
        ok(e(a + h) == 60 * a + 60 * h - 10 * a * a - 20 * a * h - 10 * h * h, "développement e(a+h)")
        ok(taux(e, a, h) == 60 - 20 * a - 10 * h, "taux de e")
for x in ("sol", "sol-en"):
    for v in VERSIONS:
        lignes = re.findall(r"^ *\| " + r" \| ".join([r"\$(-?[\d.]+)\$"] * 4) + r" \|$", lire(f"{x}/P01-{v}.md"), re.M)
        ok([F(li[0]) for li in lignes] == HS, f"{x} {v} six lignes")
        for li in lignes:
            h, dh, diff, t = map(F, li)
            ok(dh == d(2 + h) and diff == dh - 40 and t == diff / h, f"{x} {v} ligne h={h}")
corrige(C, "h(40+10h)", "h(20a+10h)", "h(60-20a-10h)", "$v(a)=20a$", r"$v(5)=20\times5=100$", r"$100\times5=500$", "~60-20a~ cm/s")
ok(100 * 3600 == 3.6 * 100000 and 500 == 2 * 250 and F(250, 5) == 50, "3.6 km/h, double, vitesse moyenne")
corrige(C, "**~3.6~ km/h**", r"$\dfrac{250}{5}=50$", v=G)
for t in GR:
    ok(d(t) - (40 * t - 40) == 10 * (t - 2) ** 2, "tangente")
    ok((d(t) == 40 * t - 40) == (t == 2) and d(t) >= 40 * t - 40, "contact unique")
corrige(C, "&= 10(t-2)^2", "~k=-40~", v=G)
G6 = [F(k, 4) for k in range(25)]
for t in G6:
    ok(e(t) == 90 - 10 * (t - 3) ** 2 and 90 - e(t) == 10 * (t * t - 6 * t + 9), "forme de e")
    ok(0 <= e(t) <= 90 < 250 and (e(t) == 90) == (t == 3), "maximum de e, bille sur la planche")
    ok((60 - 20 * t > 0) == (t < 3) and (60 - 20 * t == 0) == (t == 3), "signe de la vitesse")
for u, w in zip(G6, G6[1:]):
    ok((e(u) < e(w)) if w <= 3 else (e(u) > e(w)), "variations de e")
corrige(C, "~e(3)=90~", "0: 0, bottom", "3: 90, top", "6: 0, bottom")
# Courbes : les expressions relues
for x in ("sol", "sol-en"):
    for v in VERSIONS:
        for bloc in blocs(f"{x}/P01-{v}.md", "courbe"):
            f = {n: (lambda t, s=s: eval(s.replace("^", "**"), {"__builtins__": {}}, {"x": t})) for n, s in re.findall(r"^(\w)\(x\) = (\S+)", bloc, re.M)}  # noqa: S307
            pts = [(n, F(a), F(b)) for n, a, b in re.findall(r"([A-Z])\((\d+) ; (\d+)\)", bloc)]
            ok(all(f["f"](a) == b for _, a, b in pts) and pts, "points sur la courbe")
            if len(pts) == 3:
                ok(all(f["f"](t) == d(t) and f["g"](t) == 40 * t - 40 for t in GR), "courbe et tangente")
                ok(f["h"](2) == 40 and f["h"](3) == 90 and f["k"](2) == 40 and f["k"](4) == 160, "sécantes")
                ok(taux(d, 2, F(1)) == 50 and taux(d, 2, F(2)) == 60, "pentes 50 et 60")
            else:
                ok(all(f["f"](t) == e(t) for t in G6) and f["g"](0) == 90, "courbe de e")

# ═════ P02 ═══════════════════════════════════════════════════════════════════
C = "P02"
for k in range(101):
    x = F(k, 2)
    ok(x * (100 - 2 * x) == 100 * x - 2 * x * x == 1250 - 2 * (x - 25) ** 2, "aire du rectangle")
    ok(100 * x - 2 * x * x <= 1250 and (100 * x - 2 * x * x == 1250) == (x == 25), "maximum 1250")
ok(10 * 80 == 800 and [100 * x - 2 * x * x for x in range(0, 60, 10)] == [0, 800, 1200, 1200, 800, 0], "tableau")
corrige(C, "~1250~ m²", "~25~ m", "~50~ m")
corrige(C, "| $0$ | $800$ | $1200$ | $1200$ | $800$ | $0$ |", "&= 2(x-25)^2", v=AU)
corrige(C, "~f(25)=1250~", r"\dfrac{50\times50}{2}=1250")
# triangle : aire <= MA.MB/2, d'autant plus grande que l'angle est proche de 90°
for ma, mb in ((50, 50), (20, 63.2), (30, 70)):
    aires = []
    for angle in range(1, 180):
        b = (mb * cos(radians(angle)), mb * sin(radians(angle)))  # M en O, A sur l'axe
        ok(isclose(b[1] ** 2, mb**2 - b[0] ** 2, abs_tol=1e-6), "BK² = MB² - MK²")
        aires.append(ma * b[1] / 2)
    ok(max(aires) == aires[89] and isclose(aires[89], ma * mb / 2), "maximum à 90°")
    ok(all((aires[i] < aires[i + 1]) == (i < 89) for i in range(178)), "l'aire augmente vers 90°")
ok(proche(sqrt(5000), 71), "AB")
corrige(C, r"\sqrt{5000}\approx71", v=G)
hh = sqrt(F(2500, 3))
ok(F(100, 3) ** 2 - F(50, 3) ** 2 == F(7500, 9) == F(2500, 3) and proche(hh, 28.87, 2), "hauteur 28.87")
ok(isclose(3 * (100 / 3) * hh / 2, 50 * hh) and proche(50 * hh, 1443) and isclose(50 * hh, 2500 * sqrt(3) / 3), "1443")
corrige(C, r"\approx28.87", r"50k\approx1443", v=G)
r = 100 / pi
ok(proche(r, 31.8, 1) and isclose(pi * r * r / 2, 50 * r) and proche(5000 / pi, 1592), "demi-disque")
corrige(C, r"\approx31.8$ m", r"$50r=\dfrac{5000}{\pi}\approx1592$")
ok(1250 < 50 * hh < 5000 / pi, "classement")
# exemple 20 x 60 et rectangle 25 x 50
ok(20 + 60 + 20 == 100 and proche(sqrt(4000), 63.2, 1) and proche(20 * sqrt(4000) / 2, 632) and proche(600 + 20 * sqrt(4000) / 2, 1232), "exemple")
enonce(C, r"\approx63.2$", "~632~ m²", "~1232~ m²", "~600~ m²")
ok(25**2 + 50**2 == 3125 and proche(sqrt(3125), 55.9, 1) and proche(25 * sqrt(3125) / 2, 699) and proche(625 + 25 * sqrt(3125) / 2, 1324), "1324")
corrige(C, r"\sqrt{3125}\approx55.9", r"\approx699", "$625+699=1324$", v=G)
ok(isclose(2 * pi * r, 200) and isclose(pi * r * r, 10000 / pi) and proche(10000 / pi, 3183) and (200 / 4) ** 2 == 2500, "plaine")
corrige(C, r"$\dfrac{10000}{\pi}$ m²", "~3183~ m²", "~2500~ m²", "$50^2=2500$")
ok(all(n * n - n == n * (n - 1) and n * n > n for n in range(2, 200)) and 1 * 1 == 1, "n² > n")
corrige(C, "~n^2-n=n(n-1)~", v=G)


# ── Figures de P02 ───────────────────────────────────────────────────────────
def val(s, **noms):
    env = {"cos": lambda x: cos(radians(x)), "sin": lambda x: sin(radians(x)), **noms}
    return eval(s, {"__builtins__": {}}, env)  # noqa: S307 - figures de la fiche


def aire(pts):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2


def points(s):
    return [(float(a), float(b)) for a, b in re.findall(r"point\((-?[\d.]+), (-?[\d.]+)", s)]


def angle_droit(a, m, b, tol=1e-2):
    return abs((a[0] - m[0]) * (b[0] - m[0]) + (a[1] - m[1]) * (b[1] - m[1])) < tol


def convexe(pts):
    s = [(b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]) for a, b, c in zip(pts, pts[1:] + pts[:1], pts[2:] + pts[:2])]
    return all(x > 1e-9 for x in s) or all(x < -1e-9 for x in s)


for v in VERSIONS:
    contour, exemple = blocs(f"md/P02-{v}.md", "figure")
    nom = {n: (float(a), float(b)) for n, a, b in re.findall(r"^(\w) = point\((-?[\d.]+), (-?[\d.]+)", contour, re.M)}
    ex, ey = re.search(r"P\[i\] = point\((.+), (2\.4.+), visible", contour).groups()
    corde = [(val(ex, i=i), val(ey, i=i)) for i in range(31)]
    ok(convexe(corde), "contour sans creux")
    ok(dist(corde[0], nom["A"]) < 1e-9 and dist(corde[30], nom["B"]) < 1e-9 and dist(corde[12], nom["M"]) < 1e-3, "A, B, M sur la corde")
    ok(not angle_droit(nom["A"], nom["M"], nom["B"], 1), "angle AMB non droit")
    morceaux = [points(li) for li in exemple.splitlines() if li.startswith("polygone")]
    ok(len(morceaux) == 2 and all(abs(aire(m) - 600) < 0.01 for m in morceaux), "morceau bleu : 600, deux fois")
    ok(all(abs(dist(morceaux[0][i], morceaux[0][j]) - dist(morceaux[1][i], morceaux[1][j])) < 1e-3 for i, j in ((0, 1), (1, 2), (0, 2))), "morceau non déformé")
    m2, d2, b2 = morceaux[1]
    ok(angle_droit((0, 0), m2, b2) and abs(dist((0, 0), m2) - 20) < 1e-3 and d2[1] > 0, "triangle rectangle en M")
    ok(convexe([(0, 0), m2, d2, b2]) and proche(aire([(0, 0), m2, d2, b2]), 1232), "nouveau terrain : 1232")
    for x in ("md", "en"):
        for bloc in blocs(f"{x}/P02-{v}.md", "figure"):
            ok(not re.search(r"1592|1443|demi-cercle|semicircle", bloc), "figure d'énoncé sans réponse")

    figs = blocs(f"sol/P02-{v}.md", "figure")
    ok(len(figs) == (4 if v == "guided" else 3), f"{v} nombre de figures du corrigé")
    tri, demi, plaine = figs[0], figs[-2], figs[-1]
    n = {k: (float(a), float(b)) for k, a, b in re.findall(r"^(\w) = point\((-?[\d.]+), (-?[\d.]+)", tri, re.M)}
    ok(angle_droit(n["M"], n["K"], n["B"]) and abs((n["K"][0] + 4) * 3 - n["K"][1] * 4) < 1e-6, "K pied de la hauteur")
    n = {k: (float(a), float(b)) for k, a, b in re.findall(r"^(\w) = point\((-?[\d.]+), (-?[\d.]+)", demi, re.M)}
    ok(angle_droit(n["A"], n["M"], n["B"]) and abs(dist(n["M"], (0, 0)) - 3) < 1e-3, "M sur le demi-cercle")
    ex, ey = re.search(r"R\[i\] = point\((.+), (2\*.+), visible", plaine).groups()
    boucle = [(val(ex, i=i), val(ey, i=i)) for i in range(61)]
    n = {k: (float(a), float(b)) for k, a, b in re.findall(r"^(\w) = point\((-?[\d.]+), (-?[\d.]+)", plaine, re.M)}
    i, j = (min(range(60), key=lambda k: dist(boucle[k], n[s])) for s in "QP")
    ok(j == i + 30 and dist(boucle[i], n["Q"]) < 1e-3 and dist(boucle[j], n["P"]) < 1e-3, "P et Q sur la corde")
    longueur = [dist(a, b) for a, b in zip(boucle, boucle[1:])]
    ok(isclose(sum(longueur[i:j]), sum(longueur) / 2) and convexe(boucle[:60]), "deux moitiés, sans creux")
    if v == "guided":
        polys = [aire(points(li)) for li in figs[1].splitlines() if li.startswith("polygone")]
        ok(all(abs(a - b) < 4 for a, b in zip(polys, (1250, 1250, 1443, 1592))) and len(polys) == 4, f"quatre terrains à l'échelle : {polys}")

print(f"OK : {nb} assertions")
