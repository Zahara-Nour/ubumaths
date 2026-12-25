"""Figures des énoncés (FR et EN), toutes CALCULÉES. Aucune ne porte de valeur.

Usage : python figures.py [--ecrire]
Sans option, affiche les blocs. Avec --ecrire, remplace dans md/ et en/ les blocs ```figure existants.
`assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
"""

import re
import sys
from math import cos, dist, pi, radians, sin, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent


def n(x):
    return f"{round(x, 3) + 0:g}"


def pt(p):
    return f"point({n(p[0])}, {n(p[1])}, visible=faux)"


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def moins(u, v):
    return tuple(a - b for a, b in zip(u, v))


def plus(u, v):
    return tuple(a + b for a, b in zip(u, v))


def vect(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def vue(azimut, elevation):
    """(droite, haut) : base orthonormée du plan de projection."""
    t, e = radians(azimut), radians(elevation)
    return (-sin(t), cos(t), 0), (-sin(e) * cos(t), -sin(e) * sin(t), cos(e))


def projeter(p, v):
    return (dot(p, v[0]), dot(p, v[1]))


def ecart(p, a, b):
    """Distance de p au segment [ab]."""
    ab = moins(b, a)
    t = max(0, min(1, dot(moins(p, a), ab) / dot(ab, ab)))
    return dist(p, (a[0] + t * ab[0], a[1] + t * ab[1]))


def cercle(c, r, k=72):
    """Cercle approché par des segments, pour placer les étiquettes."""
    ps = [(c[0] + r * cos(2 * pi * i / k), c[1] + r * sin(2 * pi * i / k)) for i in range(k + 1)]
    return list(zip(ps, ps[1:]))


def place(p, traits, rayons):
    """Place d'une étiquette près de p : la plus loin de tous les traits."""
    essais = [(p[0] + r * cos(k * pi / 36), p[1] + r * sin(k * pi / 36)) for r in rayons for k in range(72)]
    return max(essais, key=lambda q: min(ecart(q, a, b) for a, b in traits) - 0.3 * dist(p, q))


def nomme(cle, nom, p, traits, rayons):
    return [
        f'{cle} = point({n(p[0])}, {n(p[1])}, couleur="noir", etiquette="aucune")',
        'texte({}, {}, "{}")'.format(*map(n, place(p, traits, rayons)), nom),
    ]


def seg(a, b, style):
    return f"segment({pt(a)}, {pt(b)}, {style})"


def droit(p, a, b, c):
    """Marque d'angle droit en p, côté c, vers a et vers b (deux segments)."""
    u, v = (tuple(c * x / dist(p, q) for x in moins(q, p)) for q in (a, b))
    s = plus(plus(p, u), v)
    return [seg(plus(p, u), s, 'couleur="noir"'), seg(s, plus(p, v), 'couleur="noir"')]


def bloc(fenetre, description, lignes, taille="moyenne"):
    corps = "\n".join(lignes)
    f = " ; ".join(n(x) for x in fenetre)
    return f"```figure\nfenetre: {f}\ntaille: {taille}\ndescription: {description}\n---\n{corps}\n```"


# ── P01 : u, v, le parallélogramme et u ∧ v (longueur exacte, vue en perspective) ──
VUE1 = vue(-62, 24)
U1, V1 = (2.6, 0, 0), (0.7, 1.2, 0)


def produit_vectoriel(en=False):
    o, u, v, s, w = (projeter(p, VUE1) for p in ((0, 0, 0), U1, V1, plus(U1, V1), vect(U1, V1)))
    signe = "×" if en else "∧"
    lignes = [f'polygone({", ".join(map(pt, (o, u, s, v)))}, couleur="bleu", remplissage="bleu", opacite_fond=0.15)']
    for q, coul in ((u, "bleu"), (v, "bleu"), (w, "orange")):
        lignes.append(f'vecteur({pt(o)}, {pt(q)}, couleur="{coul}", epaisseur=3)')
    lignes.append(f'texte({n(u[0] / 2)}, {n(u[1] / 2 - 0.3)}, "u")')
    lignes.append(f'texte({n(v[0] / 2 - 0.05)}, {n(v[1] / 2 + 0.36)}, "v")')
    lignes.append(f'texte({n(w[0] - 0.62)}, {n(w[1] - 0.5)}, "u {signe} v")')
    d = (
        "Seen in perspective, two vectors drawn from the same point and the parallelogram built on these two vectors. Their vector product is drawn from the same point."
        if en
        else "Vus en perspective, deux vecteurs tracés à partir du même point et le parallélogramme construit sur ces deux vecteurs. Leur produit vectoriel est tracé à partir du même point."
    )
    xs, ys = zip(o, u, v, s, w)
    return bloc((min(xs) - 1.3, max(xs) + 0.4, min(ys) - 0.45, max(ys) + 0.3), d, lignes)


# ── P02 : coupe de la sphère par un plan contenant Ω et T ──
R2, D2 = 1.5, 3.2


def contacts():
    """Points de contact des tangentes issues de T(D2 ; 0) au cercle de centre (0 ; 0) et de rayon R2."""
    x = R2**2 / D2
    return (x, sqrt(R2**2 - x**2)), (x, -sqrt(R2**2 - x**2))


def tangentes(en=False):
    o, t = (0, 0), (D2, 0)
    b, c = contacts()
    traits = cercle(o, R2) + [(o, t), (o, b), (o, c), (t, b), (t, c)]
    lignes = [f'cercle({pt(o)}, rayon={n(R2)}, couleur="bleu", epaisseur=2)']
    lignes += [seg(o, t, 'couleur="gris", trait="tirets"')]
    for q in (b, c):
        bout = plus(q, tuple(0.6 * x / dist(q, t) for x in moins(q, t)))
        traits.append((q, bout))
        lignes += [seg(o, q, 'couleur="noir", epaisseur=2'), seg(t, bout, 'couleur="orange", epaisseur=2')]
        lignes += droit(q, o, t, 0.17)
    for cle, nom, p in (("Oc", "Ω", o), ("T", "T", t), ("B", "B", b), ("C", "C", c)):
        lignes += nomme(cle, nom, p, traits, (0.26, 0.3))
    d = (
        "Cross-section of a sphere with centre Ω by a plane containing Ω and an outside point T: a circle. Two lines passing through T touch the circle at B and at C; they are perpendicular to the radii drawn to these points."
        if en
        else "Coupe d'une sphère de centre Ω par un plan contenant Ω et un point extérieur T : un cercle. Deux droites passant par T touchent le cercle en B et en C ; elles sont perpendiculaires aux rayons tracés jusqu'à ces points."
    )
    return bloc((-R2 - 0.35, D2 + 0.55, -R2 - 0.45, R2 + 0.45), d, lignes)


# ── P03 : deux satellites, deux cercles (schéma plan) ──
C3, R3 = ((-1.1, 0.3), (1.2, -0.1)), (1.7, 1.5)


def communs():
    """Les deux points communs aux deux cercles."""
    (a, b), (r, s) = C3, R3
    d = dist(a, b)
    x = (r * r - s * s + d * d) / (2 * d)
    y = sqrt(r * r - x * x)
    e = tuple(q / d for q in moins(b, a))
    return [(a[0] + x * e[0] - k * y * e[1], a[1] + x * e[1] + k * y * e[0]) for k in (1, -1)]


def satellites(en=False):
    m, k = communs()
    traits = [t for c, r in zip(C3, R3) for t in cercle(c, r)] + [(c, m) for c in C3]
    lignes = [
        f'cercle({pt(c)}, rayon={n(r)}, couleur="{coul}", epaisseur=2)'
        for c, r, coul in zip(C3, R3, ("bleu", "orange"))
    ]
    lignes += [seg(c, m, f'couleur="{coul}", trait="tirets"') for c, coul in zip(C3, ("bleu", "orange"))]
    for i, (c, nom) in enumerate(zip(C3, ("S₁", "S₂")), 1):
        q = place(c, traits, (0.3, 0.34))
        lignes.append(f'Q{i} = point({n(c[0])}, {n(c[1])}, couleur="noir", etiquette="aucune")')
        lignes.append(f'texte({n(q[0])}, {n(q[1])}, "{nom}")')
    lignes += nomme("M", "M", m, traits, (0.28, 0.33))
    lignes += [f'K = point({n(k[0])}, {n(k[1])}, couleur="noir", etiquette="aucune")']
    lignes += ['texte({}, {}, "?")'.format(*map(n, place(k, traits, (0.28, 0.33))))]
    d = (
        "Diagram in a plane: two circles centred at the satellites S1 and S2 meet at two points. One of them is the receiver M, the other is marked with a question mark."
        if en
        else "Schéma dans un plan : deux cercles centrés sur les satellites S1 et S2 se coupent en deux points. L'un est le récepteur M, l'autre est marqué d'un point d'interrogation."
    )
    xs = [c[0] + e * r for c, r in zip(C3, R3) for e in (-1, 1)]
    ys = [c[1] + e * r for c, r in zip(C3, R3) for e in (-1, 1)]
    return bloc((min(xs) - 0.2, max(xs) + 0.2, min(ys) - 0.2, max(ys) + 0.2), d, lignes)


# ── P04 : coupe du cône et des boules de Dandelin par le plan y = 0 ; un point (x ; z) ──
S4 = tuple(7 * sqrt(2) / (4 * sqrt(2) + e * 5) for e in (1, -1))
FEN4 = (-7.6, 10.4, -0.9, 9.6)


def foyer(s):
    """Projeté orthogonal de (0 ; s) sur la droite 3x − 4z + 7 = 0."""
    t = (4 * s - 7) / 25
    return (3 * t, s - 4 * t)


def dandelin(en=False):
    (s1, s2), z1 = S4, FEN4[3]
    o, w1, f1, f2 = (0, 0), (0, s1), foyer(s1), foyer(s2)
    r1, r2 = s1 / sqrt(2), s2 / sqrt(2)
    g, h = (-7.4, 7.4), (9.4, 9.4)
    p, q = [(x, (3 * x + 7) / 4) for x in (-3.1, 9.8)]
    # arc visible de la grande boule : là où z ≤ z1 − 0.2
    bord = z1 - 0.2
    demi = sqrt(r2**2 - (bord - s2) ** 2)
    a, b = (-demi, bord), (demi, bord)
    traits = cercle(w1, r1) + cercle((0, s2), r2, 144) + [(o, g), (o, h), (p, q)]
    lignes = [
        seg(o, g, 'couleur="noir", epaisseur=2'),
        seg(o, h, 'couleur="noir", epaisseur=2'),
        f'cercle({pt(w1)}, rayon={n(r1)}, couleur="bleu", epaisseur=2)',
        f'arc({pt(a)}, {pt((0, s2))}, {pt(b)}, couleur="bleu", epaisseur=2)',
        seg(p, q, 'couleur="orange", epaisseur=2'),
    ]
    for cle, nom, m in (("O", "O", o), ("F1", "F₁", f1), ("F2", "F₂", f2)):
        lignes.append(f'{cle} = point({n(m[0])}, {n(m[1])}, couleur="noir", etiquette="aucune")')
        e = place(m, traits, (0.75, 0.85))
        lignes.append(f'texte({n(e[0])}, {n(e[1])}, "{nom}")')
    lignes.append(f'texte({n(q[0] + 0.1)}, {n(q[1] - 1.1)}, "Π")')
    d = (
        "Cross-section by the plane y = 0: two half-lines from O form the cone, a slanted line is the trace of the plane. A small circle, above O and below the slanted line, touches it at F1; a large circle, of which only the lower part is drawn, lies above the slanted line and touches it at F2. Both circles touch the two half-lines."
        if en
        else "Coupe par le plan y = 0 : deux demi-droites issues de O forment le cône, une droite inclinée est la trace du plan. Un petit cercle, au-dessus de O et sous la droite inclinée, la touche en F1 ; un grand cercle, dont seul le bas est tracé, est au-dessus de la droite inclinée et la touche en F2. Les deux cercles touchent les deux demi-droites."
    )
    return bloc(FEN4, d, lignes, "grande")


FIGURES = {"P01": produit_vectoriel, "P02": tangentes, "P03": satellites, "P04": dandelin}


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


if __name__ == "__main__":
    if "--ecrire" in sys.argv:
        ecrire()
    else:
        for nom, blocs in attendus().items():
            print(f"== {nom}", *blocs, sep="\n")
