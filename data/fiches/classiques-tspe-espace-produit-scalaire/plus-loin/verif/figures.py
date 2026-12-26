"""Figures des énoncés (FR et EN) : projections orthogonales CALCULÉES, arêtes cachées comprises.

Usage : python figures.py [--ecrire]
Sans option, affiche les blocs. Avec --ecrire, remplace dans md/ et en/ les blocs ```figure existants.
`assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
"""

import re
import sys
from functools import cache
from itertools import combinations
from math import cos, dist, hypot, pi, radians, sin, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
PHI = (1 + sqrt(5)) / 2


def n(x):
    return f"{round(x, 3) + 0:g}"


def pt(p):
    return f"point({n(p[0])}, {n(p[1])}, visible=faux)"


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def moins(u, v):
    return tuple(a - b for a, b in zip(u, v))


def vect(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def vue(azimut, elevation):
    """(droite, haut, vers l'observateur) : base orthonormée directe de la projection."""
    t, e = radians(azimut), radians(elevation)
    return (
        (-sin(t), cos(t), 0),
        (-sin(e) * cos(t), -sin(e) * sin(t), cos(e)),
        (cos(e) * cos(t), cos(e) * sin(t), sin(e)),
    )


def projeter(p, v, k=1.0):
    return (k * dot(p, v[0]), k * dot(p, v[1]))


def ecart(p, a, b):
    """Distance de p au segment [ab]."""
    ab = moins(b, a)
    t = max(0, min(1, dot(moins(p, a), ab) / dot(ab, ab)))
    return dist(p, (a[0] + t * ab[0], a[1] + t * ab[1]))


def place(p, traits, rayons):
    """Place d'une étiquette près de p : la plus loin de tous les traits."""
    essais = [(p[0] + r * cos(k * pi / 36), p[1] + r * sin(k * pi / 36)) for r in rayons for k in range(72)]
    return max(essais, key=lambda q: min(ecart(q, a, b) for a, b in traits) - 0.3 * dist(p, q))


def bloc(fenetre, description, lignes, taille="moyenne"):
    corps = "\n".join(lignes)
    f = " ; ".join(n(x) for x in fenetre)
    return f"```figure\nfenetre: {f}\ntaille: {taille}\ndescription: {description}\n---\n{corps}\n```"


# ── P01 : le plan médiateur de [AB] ──
VUE1 = vue(38, 20)
A1, B1, I1, M1 = (-3.6, 0, 0), (3.6, 0, 0), (0, 0, 0), (0, 0.5, 1.0)
COINS1 = [(0, -1.6, -1.5), (0, 1.6, -1.5), (0, 1.6, 1.5), (0, -1.6, 1.5)]


def sortie(a, b, poly):
    """Paramètre t où le segment [ab], parti de l'intérieur du polygone convexe, en sort."""
    ts = []
    for c, d in zip(poly, poly[1:] + poly[:1]):
        u, w = moins(b, a), moins(d, c)
        det = u[0] * w[1] - u[1] * w[0]
        if abs(det) < 1e-12:
            continue
        ac = moins(c, a)
        t, s = (ac[0] * w[1] - ac[1] * w[0]) / det, (ac[0] * u[1] - ac[1] * u[0]) / det
        if 1e-9 < t <= 1 and 0 <= s <= 1:
            ts.append(t)
    return min(ts) if ts else None


def mediateur(en=False):
    """L'observateur est du côté de B : [AI] et [AM] sont cachés tant qu'ils sont derrière le plan."""
    P = lambda p: projeter(p, VUE1)  # noqa: E731
    a, b, i, m = map(P, (A1, B1, I1, M1))
    coins = [P(c) for c in COINS1]
    lignes = [f'polygone({", ".join(map(pt, coins))}, couleur="bleu", remplissage="bleu", opacite_fond=0.12)']
    traits = list(zip(coins, coins[1:] + coins[:1]))
    for q, coul in ((i, "noir"), (m, "orange")):
        lignes.append(f'segment({pt(q)}, {pt(b)}, couleur="{coul}", epaisseur=2)')
        t = sortie(q, a, coins)
        s = (q[0] + t * (a[0] - q[0]), q[1] + t * (a[1] - q[1]))
        lignes.append(f'segment({pt(q)}, {pt(s)}, couleur="{coul}", epaisseur=2, trait="tirets")')
        lignes.append(f'segment({pt(s)}, {pt(a)}, couleur="{coul}", epaisseur=2)')
        traits += [(q, a), (q, b)]
    for nom, q in (("A", a), ("B", b), ("I", i), ("M", m)):
        lignes.append(f'{nom} = point({n(q[0])}, {n(q[1])}, couleur="noir", etiquette="aucune")')
        lignes.append('texte({}, {}, "{}")'.format(*map(n, place(q, traits, (0.3, 0.34))), nom))
    d = (
        "A segment [AB] with midpoint I and, seen in perspective, a part of the plane passing through I and perpendicular to (AB). A point M of this plane is joined to A and to B. The parts of the segments behind the plane are dashed."
        if en
        else "Un segment [AB] de milieu I et, vue en perspective, une partie du plan passant par I et perpendiculaire à (AB). Un point M de ce plan est relié à A et à B. Les parties des segments situées derrière le plan sont en tirets."
    )
    xs, ys = zip(a, b, *coins)
    return bloc((min(xs) - 0.5, max(xs) + 0.5, min(ys) - 0.3, max(ys) + 0.3), d, lignes)


# ── P02 : l'icosaèdre ──
SOMMETS = (
    [(0, s, t * PHI) for s in (1, -1) for t in (1, -1)]
    + [(s, t * PHI, 0) for s in (1, -1) for t in (1, -1)]
    + [(s * PHI, 0, t) for s in (1, -1) for t in (1, -1)]
)
NOMS = {
    "A": (0, 1, PHI),
    "B": (0, -1, PHI),
    "C": (PHI, 0, 1),
    "D": (1, PHI, 0),
    "G": (-1, PHI, 0),
    "H": (-PHI, 0, 1),
}
VUE2 = vue(45, 35)
RAYONS2 = (0.3, 0.36, 0.42)


@cache
def aretes():
    return [(i, j) for i, j in combinations(range(12), 2) if abs(dist(SOMMETS[i], SOMMETS[j]) - 2) < 1e-9]


@cache
def faces():
    e = set(aretes())
    return [t for t in combinations(range(12), 3) if {(t[0], t[1]), (t[0], t[2]), (t[1], t[2])} <= e]


def visible(face, v):
    """Une face est visible quand sa normale sortante est tournée vers l'observateur."""
    p, q, r = (SOMMETS[i] for i in face)
    nor = vect(moins(q, p), moins(r, p))
    if dot(nor, p) < 0:
        nor = tuple(-x for x in nor)
    return dot(nor, v[2]) / hypot(*nor)


def cachees(v):
    """Une arête est cachée quand aucune de ses deux faces n'est visible."""
    vues = [f for f in faces() if visible(f, v) > 0]
    return [e for e in aretes() if not any(set(e) <= set(f) for f in vues)]


def icosaedre(en=False):
    P = [projeter(s, VUE2, 1.3) for s in SOMMETS]
    cach = cachees(VUE2)
    idx = {nom: SOMMETS.index(s) for nom, s in NOMS.items()}
    tour = [idx[x] for x in "BCDGH"]
    penta = {tuple(sorted(e)) for e in zip(tour, tour[1:] + tour[:1])}
    lignes = []
    for e in sorted(aretes(), key=lambda e: (e not in cach, e in penta)):
        a, b = pt(P[e[0]]), pt(P[e[1]])
        if e in cach:
            lignes.append(f'segment({a}, {b}, couleur="gris", trait="tirets")')
        else:
            style = 'couleur="orange", epaisseur=3' if e in penta else 'couleur="bleu", epaisseur=2'
            lignes.append(f"segment({a}, {b}, {style})")
    traits = [(P[i], P[j]) for i, j in aretes()]
    for nom, i in idx.items():
        lignes.append(f'{nom} = point({n(P[i][0])}, {n(P[i][1])}, couleur="noir", etiquette="aucune")')
        lignes.append('texte({}, {}, "{}")'.format(*map(n, place(P[i], traits, RAYONS2)), nom))
    d = (
        "A regular icosahedron seen in perspective: twelve vertices and equilateral triangular faces. The vertices B, C, D, G and H, joined in this order, surround the vertex A. The hidden edges are dashed."
        if en
        else "Un icosaèdre régulier vu en perspective : douze sommets et des faces en forme de triangles équilatéraux. Les sommets B, C, D, G et H, reliés dans cet ordre, entourent le sommet A. Les arêtes cachées sont en tirets."
    )
    xs, ys = zip(*P)
    return bloc((min(xs) - 0.5, max(xs) + 0.5, min(ys) - 0.4, max(ys) + 0.5), d, lignes)


FIGURES = {"P01": mediateur, "P02": icosaedre}


def attendus():
    """{fichier: [blocs]}."""
    return {
        f"{d}/{cle}-{v}": [fig(d == "en")]
        for d in ("md", "en")
        for cle, fig in FIGURES.items()
        for v in ("guided", "autonomous")
    }


MOTIF = re.compile(r"^( *)```figure\n.*?^ *```$", re.S | re.M)


def ecrire():
    for nom, blocs in attendus().items():
        f = DIR / f"{nom}.md"
        suite = iter(blocs)

        def remplace(m):
            return "\n".join(m[1] + ligne for ligne in next(suite).split("\n"))

        texte, k = MOTIF.subn(remplace, f.read_text(encoding="utf8"))
        assert k == len(blocs), f"{nom} : {k} blocs, {len(blocs)} attendus"
        f.write_text(texte, encoding="utf8")


def chercher():
    """Choix de la vue de l'icosaèdre : A bien de face, sommets et étiquettes dégagés."""
    res = []
    for az in range(45, 136, 4):
        for el in range(15, 76, 5):
            v = vue(az, el)
            P = [projeter(s, v, 1.3) for s in SOMMETS]
            tr = [(P[i], P[j]) for i, j in aretes()]
            ia = SOMMETS.index(NOMS["A"])
            face = min(visible(f, v) for f in faces() if ia in f)
            sep = min(dist(p, q) for p, q in combinations(P, 2))
            hors = min(ecart(P[k], P[i], P[j]) for k in range(12) for i, j in aretes() if k not in (i, j))
            if face < 0.12 or hors < 0.08:
                continue
            places = [place(P[SOMMETS.index(s)], tr, RAYONS2) for s in NOMS.values()]
            lab = min(ecart(q, a, b) for q in places for a, b in tr)
            note = min(lab / 0.2, hors / 0.15)
            res.append(tuple(round(x, 2) for x in (note, az, el, face, sep, hors, lab)))
    print(*sorted(res, reverse=True)[:15], sep="\n")


if __name__ == "__main__":
    if "--ecrire" in sys.argv:
        ecrire()
    elif "--chercher" in sys.argv:
        chercher()
    else:
        for nom, blocs in attendus().items():
            print(f"== {nom}", *blocs, sep="\n")
