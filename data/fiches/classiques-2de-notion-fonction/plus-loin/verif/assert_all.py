"""Vérification des résultats des corrigés — « Généralités sur les fonctions · Pour aller plus loin » (Seconde).

UNE assertion par résultat des corrigés : chaque valeur est recalculée ET cherchée dans sol/ et sol-en/.
Les programmes sont LUS dans les .md et exécutés ; ceux des énoncés, à trous, doivent redonner
exactement celui du corrigé. Les figures sont relues : les points tracés sont recalculés en degrés.
Usage : scripts/fiches/.venv/bin/python -I <dossier plus-loin>/verif/assert_all.py
"""

import contextlib
import io
import math
import re
import textwrap
from fractions import Fraction
from math import cos, dist, pi, radians, sin, sqrt
from pathlib import Path

ICI = Path(__file__).resolve().parent.parent
VERSIONS = ("guided", "autonomous")
DOSSIERS = ("md", "sol", "en", "sol-en")
nb = 0


def ok(cond, label):
    global nb
    assert bool(cond), label
    nb += 1


def lire(chemin):
    return (ICI / chemin).read_text(encoding="utf8")


def proche(x, y, d=2):
    """y est l'arrondi de x à d décimales."""
    return abs(x - y) <= 0.5 * 10**-d + 1e-12


def dans_corriges(texte, versions=VERSIONS):
    """Texte (formule) présent dans les corrigés des deux langues."""
    for d in ("sol", "sol-en"):
        for v in versions:
            ok(texte in lire(f"{d}/P01-{v}.md"), f"{d} {v} : « {texte} » absent")


def blocs(chemin, genre):
    trouves = re.findall(rf"^( *)```{genre}\n(.*?)^\1```$", lire(chemin), re.S | re.M)
    return [textwrap.dedent(code) for _, code in trouves]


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
    """Formules, hors lettres seules (~x~-coordinate n'existe qu'en anglais)."""
    lues = re.findall(r"\$\$.*?\$\$|\$[^$]+\$|~[^~]+~", sans_code(chemin), re.S)
    return sorted(f for f in lues if len(f.strip("$~")) > 1)


ATTENDU = {"guided": "abc abc abcd abc abc abc", "autonomous": "abc ab abc ab"}
for v in VERSIONS:
    ref = [(str(i), s) for i, l in enumerate(ATTENDU[v].split(), 1) for s in ["", *l]]
    for d in DOSSIERS:
        ok(numeros(f"{d}/P01-{v}.md") == ref, f"{d} {v} numérotation")
    for a, b in (("md", "en"), ("sol", "sol-en")):
        fa, fb = formules(f"{a}/P01-{v}.md"), formules(f"{b}/P01-{v}.md")
        ok(len(fa) > 40 and set(fa) == set(fb), f"{v} mêmes formules {a} / {b} : {set(fa) ^ set(fb)}")
        nettes = [
            [re.sub(r"^description:.*$", "", f, flags=re.M) for f in blocs(f"{x}/P01-{v}.md", "figure")]
            for x in (a, b)
        ]
        ok(nettes[0] == nettes[1], f"{v} mêmes figures {a} / {b}")
        ok(len(nettes[0]) == (1 if a == "md" else 4), f"{v} nombre de figures {a}")

# ── Programmes ───────────────────────────────────────────────────────────────
progs = [blocs(f"{d}/P01-{v}.md", "python") for d in ("sol", "sol-en") for v in VERSIONS]
ok(all(len(p) == 1 for p in progs) and len({p[0] for p in progs}) == 1, "un seul programme, le même partout")
PROG = progs[0][0]
for d in ("md", "en"):
    ok(blocs(f"{d}/P01-autonomous.md", "python") == [], f"{d} autonome sans programme donné")
    (trou,) = blocs(f"{d}/P01-guided.md", "python")
    ok(trou.count("............") == 4, f"{d} quatre trous")
    motif = r"[^\n]+".join(re.escape(p) for p in trou.split("............"))
    ok(re.fullmatch(motif, PROG), f"{d} énoncé complété = corrigé")
    ok(max(map(len, trou.splitlines())) <= 45, f"{d} lignes de l'énoncé")
ok(max(map(len, PROG.splitlines())) <= 45, "lignes de 45 caractères au plus")
ok(not re.search(r"[\[\]]", PROG), "ni liste ni compréhension")
espace = {}
exec(PROG, espace)  # noqa: S102 - code de la fiche elle-même
x, y = espace["x"], espace["y"]


def arche(n):
    sortie = io.StringIO()
    with contextlib.redirect_stdout(sortie):
        espace["arche"](n)
    return [float(s) for s in sortie.getvalue().split()]


for n, longueur, aire in [(12, "7.9776", "9.2832"), (100, "7.9997", "9.4227"), (1000, "8.0000", "9.4248")]:
    obtenu = [f"{s:.4f}" for s in arche(n)]
    ok(obtenu == [longueur, aire], f"arche({n}) : {obtenu}")
    dans_corriges(f"| ${n}$ | ${longueur}$ | ${aire}$ |")
L, A = arche(20000)
ok(abs(L - 8) < 1e-6 and abs(A - 3 * pi) < 1e-6, "conjectures : 8 et 3 pi")
ok(f"{3 * pi:.4f}" == "9.4248" and 8 == 4 * 2, "3 pi, quatre diamètres")

# ── Notions de l'énoncé ──────────────────────────────────────────────────────
ok(proche(pi / 2, 1.57) and 2 * pi / 4 == pi / 2, "quart de tour")
ok(all(math.isclose(2 * pi * a / 360, pi * a / 180) for a in range(361)), "arc pour un angle a")
P = [(2 * a, a + 1) for a in (0, 1, 2)]
ok(P == [(0, 1), (2, 2), (4, 3)], "exemple : trois points")
ok((4 - 2) * (2 - 1) == (2 - 0) * (3 - 2), "exemple : alignés")
ok(proche(radians(180), 3.14) and proche(sin(radians(30)), 0.5), "exemples de radians")
ok(math.isclose(sin(pi), 0, abs_tol=1e-12) and cos(pi) == -1, "sinus et cosinus de 180")
ok(math.isclose(cos(radians(30)), sqrt(3) / 2) and math.isclose(sin(radians(60)), sqrt(3) / 2), "rappel sqrt(3)/2")
ok(math.isclose(sin(radians(30)), 0.5) and math.isclose(cos(radians(60)), 0.5), "rappel 1/2")


# ── Positions : modèle indépendant (rotation du point autour du centre) ──────
def position(a, r=1.0):
    """Départ sous le centre, rotation dans le sens des aiguilles d'une montre, centre avancé de l'arc."""
    t = radians(-90 - a)
    return radians(a) + r * cos(t), 1 + r * sin(t)


for a in range(361):
    ok(dist(position(a), (x(a), y(a))) < 1e-12, f"formules vraies pour a={a}")
    ok(dist((2 * pi - x(a), y(a)), (x(360 - a), y(360 - a))) < 1e-12, f"symétrie a={a}")
for a in range(91, 180):
    s = radians(180 - a)
    ok(dist((radians(a) - sin(s), 1 + cos(s)), position(a)) < 1e-12, f"formules 90<a<180, a={a}")

R3 = sqrt(3) / 2
EXACTES = {
    0: ((0, 0), r"$M(0\,;0)$", VERSIONS),
    90: ((pi / 2 - 1, 1), r"$M\left(\dfrac{\pi}{2}-1\,;1\right)$", VERSIONS),
    180: ((pi, 2), r"$M(\pi\,;2)$", VERSIONS),
    270: ((3 * pi / 2 + 1, 1), r"$M\left(\dfrac{3\pi}{2}+1\,;1\right)$", ("guided",)),
    360: ((2 * pi, 0), r"$M(2\pi\,;0)$", ("guided",)),
    30: ((pi / 6 - 0.5, 1 - R3), r"$M\left(\dfrac{\pi}{6}-\dfrac{1}{2}\,;1-\dfrac{\sqrt{3}}{2}\right)$", VERSIONS),
    60: ((pi / 3 - R3, 0.5), r"$M\left(\dfrac{\pi}{3}-\dfrac{\sqrt{3}}{2}\,;\dfrac{1}{2}\right)$", VERSIONS),
    120: ((2 * pi / 3 - R3, 1.5), r"$M\left(\dfrac{2\pi}{3}-\dfrac{\sqrt{3}}{2}\,;\dfrac{3}{2}\right)$", VERSIONS),
    150: ((5 * pi / 6 - 0.5, 1 + R3), r"$M\left(\dfrac{5\pi}{6}-\dfrac{1}{2}\,;1+\dfrac{\sqrt{3}}{2}\right)$", VERSIONS),
}
for a, (p, ecrit, versions) in EXACTES.items():
    ok(dist(p, position(a)) < 1e-12, f"coordonnées exactes a={a}")
    dans_corriges(ecrit, versions)
for a, u, w, versions in [
    (90, "0.57", "1", VERSIONS), (270, "5.71", "1", ("guided",)),
    (30, "0.02", "0.13", VERSIONS), (60, "0.18", "0.5", VERSIONS),
    (120, "1.23", "1.5", VERSIONS), (150, "2.12", "1.87", VERSIONS),
    (210, "4.17", "1.87", ("guided",)), (240, "5.05", "1.5", ("guided",)),
    (300, "6.10", "0.5", ("guided",)), (330, "6.26", "0.13", ("guided",)),
]:
    ok(proche(position(a)[0], float(u)) and proche(position(a)[1], float(w)), f"arrondis a={a}")
    dans_corriges(rf"$({u}\,;{w})$", versions)
ok(math.isclose(2 * pi - (5 * pi / 6 - 0.5), 7 * pi / 6 + 0.5), "abscisse de 210")
ok(proche(6.28 - 2.12, 4.16), "4.16 avec des valeurs arrondies")
for num, den, a in [(1, 6, 30), (1, 3, 60), (2, 3, 120), (5, 6, 150)]:
    ok(Fraction(a, 180) == Fraction(num, den), f"pi*{a}/180")
for d in ("sol", "sol-en"):
    for v in VERSIONS:
        lignes = re.findall(r"^ *\| " + r" \| ".join([r"\$([\d.]+)\$"] * 5) + r" \|$", lire(f"{d}/P01-{v}.md"), re.M)
        ok([int(li[0]) for li in lignes] == list(range(0, 181, 30)), f"{d} {v} sept lignes")
        for li in lignes:
            a, xa, ya, b, xb = map(float, li)
            ok(a + b == 360 and proche(x(a), xa) and proche(y(a), ya), f"{d} {v} tableau a={a}")
            ok(proche(x(b), xb) and proche(y(b), ya), f"{d} {v} tableau a={b}")

# ── Vitesse ──────────────────────────────────────────────────────────────────
G = ("guided",)
ok(proche(pi / 6, 0.52), "centre : 0.52")
bas, haut = dist(position(0), position(30)), dist(position(150), position(180))
ok(proche(bas, 0.136, 3) and proche(haut, 1.032, 3), "distances du plan")
ok(proche(bas, 0.14) and proche(haut, 1.03), "0.14 et 1.03")
ok(proche(x(30), 0.024, 3) and proche(y(30), 0.134, 3), "écarts 0 à 30")
ok(proche(x(180) - x(150), 1.024, 3) and proche(y(180) - y(150), 0.134, 3), "écarts 150 à 180")
ok(proche(sqrt(0.024**2 + 0.134**2), 0.14) and proche(sqrt(1.024**2 + 0.134**2), 1.03), "calculs écrits")
ok(proche(dist((0, 0), (0.02, 0.13)), 0.13) and proche(dist((2.12, 1.87), (3.14, 2)), 1.03), "coordonnées arrondies")
ok(1.9 < haut / (pi / 6) < 2, "environ deux fois plus vite que le centre")
for t in (r"$$\sqrt{0.024^2+0.134^2}\approx0.14$$", r"$$\sqrt{1.024^2+0.134^2}\approx1.03$$", "~0.52~"):
    dans_corriges(t, G)

# ── Vélo ─────────────────────────────────────────────────────────────────────
ok(math.isclose(2 * pi * 35, 70 * pi) and proche(70 * pi, 220, 0), "un tour : 220 cm")
ok(8 * 35 == 280, "280 cm")
ok(math.isclose(280 / (70 * pi), 4 / pi) and proche(4 / pi, 1.27), "rapport 1.27")
ok(proche(10 * 4 / pi, 12.7, 1), "12.7 km")
for t in ("~220~ cm", "~280~ cm", r"$$\dfrac{280}{70\pi}=\dfrac{4}{\pi}\approx1.27$$", "~12.7~ km"):
    dans_corriges(t)

# ── Train ────────────────────────────────────────────────────────────────────
for a in range(91):
    ok(
        dist(position(a, 1.2), (radians(a) - 1.2 * sin(radians(a)), 1 - 1.2 * cos(radians(a)))) < 1e-12,
        f"formules de N, a={a}",
    )
ok(dist(position(0, 1.2), (0, -0.2)) < 1e-12, "N au départ")
for a, u, w in [(30, -0.08, -0.04), (60, 0.01, 0.4)]:
    ok(proche(position(a, 1.2)[0], u) and proche(position(a, 1.2)[1], w), f"N pour a={a}")
ok(math.isclose(1 - 1.2 / 2, 0.4), "ordonnée 0.4 exacte")
for t in (r"$N(0\,;-0.2)$", r"$(-0.08\,;-0.04)$", r"$(0.01\,;0.4)$"):
    dans_corriges(t)
ok(all(position(a + 1, 1.2)[0] < position(a, 1.2)[0] for a in range(30)), "N recule de 0 à 30")
ok(all((position(a + 0.001, 1.2)[0] < position(a, 1.2)[0]) == (position(a, 1.2)[1] < 0) for a in range(-90, 91)), "N recule exactement sous le rail")


# ── Figures : le script relu, sin et cos en degrés ───────────────────────────
def evalue(expr, **noms):
    env = {"sin": lambda d: sin(radians(d)), "cos": lambda d: cos(radians(d)), "PI": pi, **noms}
    return eval(expr.replace("\\pi", "PI"), {"__builtins__": {}}, env)  # noqa: S307 - figures de la fiche


for v in VERSIONS:
    f_haut, f_arche, f_train, f_boucle = blocs(f"sol/P01-{v}.md", "figure")
    (f_roue,) = blocs(f"md/P01-{v}.md", "figure")
    for f, a in ((f_roue, 60), (f_haut, 120)):
        pts = {n: (evalue(p), evalue(q)) for n, p, q in re.findall(r"^(\w) = point\((.+?), (.+?), couleur", f, re.M)}
        ok(dist(pts["M"], position(a)) < 1e-12, f"{v} figure a={a} : M")
        ok(dist(pts["C"], (radians(a), 1)) < 1e-12 and dist(pts["I"], (radians(a), 0)) < 1e-12, f"{v} a={a} : C, I")
        ok(dist(pts["H"], (radians(a), position(a)[1])) < 1e-12, f"{v} a={a} : H")
    for f, r, pas, debut, dernier in ((f_arche, 1, 5, 0, 72), (f_train, 1.2, 5, -90, 108), (f_boucle, 1.2, 5, -90, 36)):
        ex, ey = re.search(r"P\[i\] = point\((.+), (1 - .+), visible", f).groups()
        ok(f"pour i de 0 a {dernier}:" in f and f"pour i de 0 a {dernier - 1}:" in f, f"{v} boucles")
        for i in range(dernier + 1):
            p = evalue(ex, i=i), evalue(ey, i=i)
            ok(dist(p, position(pas * i + debut, r)) < 1e-12, f"{v} courbe r={r} i={i}")
        fen = [float(s) for s in re.search(r"fenetre: (.*)", f)[1].split(";")]
        ok(fen[0] < 0 < fen[1] and fen[2] < 1 - r, f"{v} fenêtre r={r}")
    ex, ey = re.search(r"^    point\((.+), (1 - .+), couleur", f_arche, re.M).groups()
    for k in range(13):
        ok(dist((evalue(ex, k=k), evalue(ey, k=k)), position(30 * k)) < 1e-12, f"{v} position {30 * k}")
    marques = [(evalue(p), evalue(q)) for p, q in re.findall(r"^point\((.+?), (.+), couleur=\"orange\"", f_boucle, re.M)]
    ok(len(marques) == 3 and all(dist(p, position(a, 1.2)) < 1e-12 for p, a in zip(marques, (0, 30, 60))), f"{v} N marqué")
    ok(not re.search(r"sin|cos|0\.5|0\.18", re.search(r"description:.*", f_roue)[0]), f"{v} description sans réponse")

print(f"OK : {nb} assertions")
