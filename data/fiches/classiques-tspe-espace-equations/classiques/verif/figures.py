"""Figures des énoncés et des corrigés (textes FR et EN), coordonnées projetées calculées ici.

Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-espace-equations/classiques/verif/figures.py
Affiche les blocs ; `assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
"""

from math import cos, hypot, radians, sin, sqrt


def nb(x):
    t = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def pt(p):
    return f"point({nb(p[0])}, {nb(p[1])}, visible=faux)"


def seg(p, q, style):
    return f"segment({pt(p)}, {pt(q)}, {style})"


def fleche(p, q, style):
    return f"vecteur({pt(p)}, {pt(q)}, {style})"


def poly(points, style):
    return f"polygone({', '.join(pt(p) for p in points)}, {style})"


def nomme(nom, p, cote):
    return f'{nom} = point({nb(p[0])}, {nb(p[1])}, etiquette="{cote}")'


def texte(p, t, d=(0, 0)):
    return f'texte({nb(p[0] + d[0])}, {nb(p[1] + d[1])}, "{t}")'


def bloc(entete, lignes, en, descriptions):
    fr, ang = descriptions
    tete = [*entete, f"description: {ang if en else fr}", "---"]
    return "\n".join(["```figure", *tete, *lignes, "```"])


def oeil(azimut, hauteur):
    """Projection orthogonale : œil à `azimut` degrés de l'axe des x, `hauteur` degrés au-dessus du sol."""
    a, h = radians(azimut), radians(hauteur)

    def proj(p):
        x, y, z = p
        avant = x * cos(a) + y * sin(a)
        return (y * cos(a) - x * sin(a), z * cos(h) - avant * sin(h))

    return proj


CACHE = 'couleur="{}", trait="tirets"'

# ─── C01 : un plan, un point A, son projeté H et un point M du plan ───
PLAN = {"A": (0, 0.6, 3), "H": (0, 0.6, 0), "M": (0.6, -1.9, 0)}


def plan(en=False):
    proj = oeil(0, 28)
    a, h, m = (PLAN[n] for n in "AHM")
    # Angle droit en H, dans le plan (AHM)
    d = [u - v for u, v in zip(m, h)]
    k = 0.32 / hypot(*d)
    c1 = tuple(v + k * u for u, v in zip(d, h))
    c2, c3 = (*c1[:2], 0.32), (*h[:2], 0.32)
    coins = [(2.4, -3.4, 0), (2.4, 2.2, 0), (-2.4, 3.4, 0), (-2.4, -2.2, 0)]
    lignes = [
        poly([proj(p) for p in coins], 'couleur="gris", remplissage="bleu", opacite_fond=0.18, epaisseur=1'),
        nomme("A", proj(a), "haut"),
        nomme("H", proj(h), "bas-droite"),
        nomme("M", proj(m), "bas-gauche"),
        'segment(A, H, couleur="orange", epaisseur=2)',
        'segment(A, M, couleur="bleu", epaisseur=2)',
        'segment(H, M, couleur="noir", trait="tirets")',
        seg(proj(c1), proj(c2), 'couleur="orange"'),
        seg(proj(c2), proj(c3), 'couleur="orange"'),
        texte(proj((-2.4, 3.4, 0)), "P", (-0.55, -0.32)),
    ]
    return bloc(
        ["fenetre: -3.7 ; 3.7 ; -1.5 ; 3.2", "taille: moyenne"],
        lignes,
        en,
        (
            "Un plan P, un point A hors du plan et son projeté orthogonal H. Un autre point M du plan est relié à A et à H. L'angle AHM est droit.",
            "A plane P, a point A outside the plane and its orthogonal projection H. Another point M of the plane is joined to A and to H. The angle AHM is a right angle.",
        ),
    )


# ─── C02 : le cube, le sol et le rayon qui passe par E ───
U = (1, 2, -2)
CUBE = {
    "A": (0, 0, 0), "B": (2, 0, 0), "C": (2, 2, 0), "D": (0, 2, 0),
    "E": (0, 0, 2), "F": (2, 0, 2), "G": (2, 2, 2), "H": (0, 2, 2),
}  # fmt: skip
ARETES = ("AB", "BC", "CD", "DA", "EF", "FG", "GH", "HE", "AE", "BF", "CG", "DH")


def ombre2(p):
    """Ombre sur le sol z = 0 des rayons dirigés par U."""
    t = p[2] / 2
    return (p[0] + t * U[0], p[1] + t * U[1], 0)


def cube(en=False):
    proj = oeil(25, 24)
    cotes = {"A": "haut-droite", "B": "gauche", "C": "bas", "D": "droite", "E": "haut-droite", "F": "gauche", "G": "bas-droite", "H": "droite"}
    e = CUBE["E"]
    e1 = ombre2(e)
    depart = tuple(c - 0.75 * u for c, u in zip(e, U))
    lignes = [
        poly([proj(p) for p in ((-1, -1.2, 0), (3.6, -1.2, 0), (3.6, 4, 0), (-1, 4, 0))], 'couleur="gris", remplissage="gris", opacite_fond=0.15, epaisseur=1'),
        *(nomme(n, proj(p), cotes[n]) for n, p in CUBE.items()),
        nomme("E'", proj(e1), "bas-droite"),
    ]
    for m, n in ARETES:
        style = CACHE.format("bleu") if "A" in (m, n) else 'couleur="bleu", epaisseur=2'
        lignes.append(f"segment({m}, {n}, {style})")
    lignes += [
        seg(proj(depart), proj(e), 'couleur="orange", epaisseur=2'),
        fleche(proj(depart), proj(tuple(c - 0.35 * u for c, u in zip(e, U))), 'couleur="orange", epaisseur=2'),
        "segment(E, E', couleur=\"orange\", epaisseur=2, trait=\"tirets\")",
        texte(proj(tuple(c - 0.55 * u for c, u in zip(e, U))), "u\u20d7", (0.28, 0.12)),
    ]
    return bloc(
        ["fenetre: -2.8 ; 4.2 ; -2.1 ; 3.6", "taille: moyenne"],
        lignes,
        en,
        (
            "Le cube ABCDEFGH posé sur le sol, arêtes cachées en tirets. Un rayon du Soleil, en orange, passe par E et touche le sol en E'.",
            "The cube ABCDEFGH on the ground, with hidden edges dashed. A ray of sunlight, in orange, passes through E and hits the ground at E'.",
        ),
    )


# ─── C02, corrigé : l'ombre vue de dessus ───
def ombre(en=False):
    hexagone = [CUBE["A"], CUBE["B"], *(ombre2(CUBE[n]) for n in "FGH"), CUBE["D"]]
    lignes = [poly([p[:2] for p in hexagone], 'couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2')]
    cotes = {"A": "bas-gauche", "B": "bas-droite", "C": "haut-gauche", "D": "gauche"}
    for n, c in cotes.items():
        lignes.append(nomme(n, CUBE[n], c))
    for n, c in {"E": "haut", "F": "droite", "G": "haut-droite", "H": "haut-gauche"}.items():
        lignes.append(nomme(n + "'", ombre2(CUBE[n]), c))
    lignes += [
        'segment(B, C, couleur="noir", trait="tirets")',
        'segment(C, D, couleur="noir", trait="tirets")',
        seg((-0.8, 3), (4.6, 3), 'couleur="orange", epaisseur=2'),
        'texte(4.6, 3.12, "y = 3", ancre="bas-droite")',
    ]
    return bloc(
        ["fenetre: -0.8 ; 4.6 ; -0.7 ; 4.7", "grille: 1", "taille: moyenne"],
        lignes,
        en,
        (
            "L'ombre du cube vue de dessus, sur un quadrillage : l'hexagone ABF'G'H'D, en bleu. Le carré ABCD, sous le cube, est en tirets. La ligne y = 3 est en orange.",
            "The shadow of the cube seen from above, on a grid: the hexagon ABF'G'H'D, in blue. The square ABCD, under the cube, is dashed. The line y = 3 is in orange.",
        ),
    )


# ─── C02, corrigé : l'hexagone régulier, dans le plan x + y - z = 0 vu de face ───
def ecran2(p):
    """Projeté orthogonal sur x + y - z = 0, dans la base orthonormée (1 ; -1 ; 0)/√2, (1 ; 1 ; 2)/√6."""
    x, y, z = p
    return ((x - y) / sqrt(2), (x + y + 2 * z) / sqrt(6))


def hexagone(en=False):
    noms = {"A": "A", "B": "B₂", "F": "F", "G": "G₂", "H": "H", "D": "D₂"}
    centre = ecran2(CUBE["E"])
    q = {n: ecran2(CUBE[n]) for n in noms}
    lignes = [poly([q[n] for n in noms], 'couleur="bleu", remplissage="bleu", opacite_fond=0.25, epaisseur=2')]
    for n in noms:
        lignes.append(seg(centre, q[n], 'couleur="gris", trait="tirets"'))
    lignes.append(f'point({nb(centre[0])}, {nb(centre[1])}, etiquette="aucune")')
    for n, t in noms.items():
        lignes.append(f'point({nb(q[n][0])}, {nb(q[n][1])}, etiquette="aucune")')
        d = [0.17 * (a - c) for a, c in zip(q[n], centre)]
        lignes.append(texte(q[n], t, d))
    lignes.append(texte(centre, "K", (0.3, 0)))
    return bloc(
        ["fenetre: -2.1 ; 2.1 ; -0.5 ; 3.8", "taille: petite"],
        lignes,
        en,
        (
            "L'image du cube sur le plan R, vue de face : un hexagone régulier de centre K, découpé en six triangles équilatéraux.",
            "The image of the cube on the plane R, seen from the front: a regular hexagon with centre K, cut into six equilateral triangles.",
        ),
    )


# ─── C03 : l'œil, la fenêtre, le cube et un rayon ───
def cube3():
    """Sommets du cube de C03 : A, B, C, D devant (y = 4), A1, B1, C1, D1 derrière (y = 6)."""
    face = {"A": (1, -3), "B": (3, -3), "C": (3, -1), "D": (1, -1)}
    return {n + s: (x, y, z) for s, y in (("", 4), ("1", 6)) for n, (x, z) in face.items()}


ARETES3 = [a + b for a, b in ("AB", "BC", "CD", "DA")]


def aretes3():
    for m, n in ARETES3:
        yield m, n
        yield m + "1", n + "1"
    for m in "ABCD":
        yield m, m + "1"


def scene(en=False):
    proj = oeil(-32, 18)
    s = cube3()
    m = s["D"]
    m1 = tuple(c * 2 / m[1] for c in m)
    o = proj((0, 0, 0))
    lignes = []
    # Vu d'ici (du côté x > 3, en avant et au-dessus), le sommet caché du cube est A1
    for a, b in aretes3():
        style = CACHE.format("bleu") if "A1" in (a, b) else 'couleur="bleu", epaisseur=2'
        lignes.append(seg(proj(s[a]), proj(s[b]), style))
    lignes += [
        poly([proj(p) for p in ((-0.7, 2, -2.1), (2.1, 2, -2.1), (2.1, 2, 0.7), (-0.7, 2, 0.7))], 'couleur="noir", remplissage="jaune", opacite_fond=0.25, epaisseur=2'),
        nomme("O", o, "haut-gauche"),
        nomme("M'", proj(m1), "haut-droite"),
        nomme("M", proj(m), "haut"),
        "segment(O, M', couleur=\"orange\", epaisseur=2)",
        "segment(M', M, couleur=\"orange\", epaisseur=2)",
        texte(proj((-0.7, 2, 0.7)), "P", (0.25, -0.4)),
    ]
    return bloc(
        ["fenetre: -0.6 ; 7.1 ; -3 ; 1.5", "taille: grande"],
        lignes,
        en,
        (
            "À gauche, l'œil O. Au milieu, la fenêtre P, un carré vertical. À droite, derrière la fenêtre, un cube. La droite qui joint O à un sommet M du cube traverse la fenêtre en M'.",
            "On the left, the eye O. In the middle, the window P, a vertical square. On the right, behind the window, a cube. The line joining O to a vertex M of the cube passes through the window at M'.",
        ),
    )


# ─── C03, corrigé : le dessin sur la fenêtre y = 2 ───
def image(p):
    return (2 * p[0] / p[1], 2 * p[2] / p[1])


FIN = 'couleur="orange", epaisseur=1'


def cube_vu():
    """Les douze arêtes du cube sur la fenêtre ; cachées : les trois arêtes issues de B1."""
    q = {n: image(p) for n, p in cube3().items()}
    for a, b in aretes3():
        style = CACHE.format("bleu") if "B1" in (a, b) else 'couleur="bleu", epaisseur=2'
        yield seg(q[a], q[b], style)


def dessin(en=False):
    q = {n: image(p) for n, p in cube3().items()}
    lignes = [seg(q[n], (0, 0), FIN) for n in ("A1", "C1", "D1")]
    lignes.append(seg(q["B1"], (0, 0), FIN + ', trait="tirets"'))
    lignes += cube_vu()
    decal = {
        "A": ("A'", (-0.08, -0.07)), "B": ("B'", (0.08, -0.07)), "C": ("C'", (0.1, 0)), "D": ("D'", (0.1, 0.06)),
        "A1": ("A₁'", (-0.11, 0)), "B1": ("B₁'", (0.12, 0.07)), "C1": ("C₁'", (0.08, 0.08)), "D1": ("D₁'", (-0.12, -0.02)),
    }  # fmt: skip
    for n, (t, d) in decal.items():
        lignes.append(f'point({nb(q[n][0])}, {nb(q[n][1])}, etiquette="aucune")')
        lignes.append(texte(q[n], t, d))
    lignes.append('F = point(0, 0, etiquette="haut-gauche")')
    return bloc(
        ["fenetre: -0.25 ; 1.75 ; -1.65 ; 0.15", "taille: grande"],
        lignes,
        en,
        (
            "Le cube dessiné sur la fenêtre, en bleu, arêtes cachées en tirets. En orange, les images des arêtes perpendiculaires à la fenêtre se prolongent jusqu'à F.",
            "The cube drawn on the window, in blue, with hidden edges dashed. In orange, the images of the edges perpendicular to the window extend to F.",
        ),
    )


# ─── C03, corrigé : la ligne d'horizon et les points de distance ───
def distance(en=False):
    q = {n: image(p) for n, p in cube3().items()}
    v1, v2 = (2, 0), (-2, 0)
    horizon = "horizon line" if en else "ligne d'horizon"
    lignes = [
        seg((-2.25, 0), (2.25, 0), 'couleur="gris", epaisseur=1'),
        *cube_vu(),
        seg(q["D"], v1, 'couleur="orange", epaisseur=2'),
        seg(q["C"], v2, 'couleur="orange", epaisseur=2'),
    ]
    for p, n, d in (((0, 0), "F", (0, 0.17)), (v1, "V₁", (0, 0.17)), (v2, "V₂", (0, 0.17)), (q["D"], "D'", (0.14, -0.15)), (q["C"], "C'", (0.17, 0))):
        lignes.append(f'point({nb(p[0])}, {nb(p[1])}, etiquette="aucune")')
        lignes.append(texte(p, n, d))
    lignes.append(f'texte(-1, 0.08, "{horizon}", ancre="bas")')
    return bloc(
        ["fenetre: -2.3 ; 2.3 ; -1.6 ; 0.35", "taille: grande"],
        lignes,
        en,
        (
            "Le même dessin, avec la ligne d'horizon. Les images des diagonales de la face de dessus, en orange, se prolongent jusqu'à V1 et V2, sur la ligne d'horizon, de part et d'autre de F.",
            "The same drawing, with the horizon line. The images of the diagonals of the top face, in orange, extend to V1 and V2, on the horizon line, on either side of F.",
        ),
    )


# ─── C04, corrigé : trois plans vus dans la direction de d, échelle réduite dans le sens de la largeur ───
REDUCTION = 0.25


def coupe2(p):
    """Coordonnées dans la base orthonormée (1 ; -1 ; 0)/√2, (5 ; 5 ; 2)/√54, orthogonale à (1 ; 1 ; -5), origine (0 ; -5 ; 49)."""
    x, y, z = p[0], p[1] + 5, p[2] - 49
    return (REDUCTION * (x - y) / sqrt(2), (5 * x + 5 * y + 2 * z) / sqrt(54))


def sommets_prisme():
    """Un point de P1 ∩ P2, de P1 ∩ P et de P2 ∩ P, où P : 5x + 5y + 2z = 80."""
    # P1 et P : (P) - 2 (P1) donne -x + y = 2 ; P2 et P : (P) - 2 (P2) donne x - y = 12
    return (0, -5, 49), (0, 2, 35), (12, 0, 10)


def coupe(en=False):
    d, a, b = (coupe2(p) for p in sommets_prisme())
    haut = a[1]

    def trait(origine, vers, k0, k1):
        return [tuple(o + k * (v - o) for o, v in zip(origine, vers)) for k in (k0, k1)]

    lignes = []
    for dx, y3, nom in ((-1.95, 0, "a)"), (1.95, haut, "b)")):
        for q, cote in ((a, "P₁"), (b, "P₂")):
            p, r = trait(d, q, -0.75, 1.35)
            p, r = (p[0] + dx, p[1]), (r[0] + dx, r[1])
            lignes.append(seg(p, r, 'couleur="bleu", epaisseur=2'))
            lignes.append(texte(r, cote, (0, 0.18)))
        lignes.append(seg((dx - 1.65, y3), (dx + 1.65, y3), 'couleur="orange", epaisseur=2'))
        lignes.append(f'point({nb(dx)}, 0, etiquette="aucune")')
        lignes.append(texte((dx, 0), "d", (0, -0.27)))
        lignes.append(texte((dx, -1.15), nom))
    return bloc(
        ["fenetre: -3.7 ; 3.7 ; -1.35 ; 1.75", "taille: grande"],
        lignes,
        en,
        (
            "Les trois plans vus dans la direction de la droite d : chaque plan apparaît comme une droite. Le troisième plan est en orange. a) Avec 73 dou, il passe par d. b) Avec 80 dou, les trois droites forment un triangle. Les angles ne sont pas respectés.",
            "The three planes seen along the direction of the line d: each plane appears as a line. The third plane is in orange. a) With 73 dou, it passes through d. b) With 80 dou, the three lines form a triangle. The angles are not to scale.",
        ),
    )


# (fonction, retrait dans le fichier, « enonce » md/en ou « corrige » sol/sol-en, fichier)
FIGURES = [
    (plan, 0, "enonce", "C01-guided.md"),
    (plan, 0, "enonce", "C01-autonomous.md"),
    (cube, 0, "enonce", "C02-guided.md"),
    (cube, 0, "enonce", "C02-autonomous.md"),
    (ombre, 6, "corrige", "C02-guided.md"),
    (ombre, 3, "corrige", "C02-autonomous.md"),
    (hexagone, 6, "corrige", "C02-guided.md"),
    (scene, 0, "enonce", "C03-guided.md"),
    (scene, 0, "enonce", "C03-autonomous.md"),
    (dessin, 6, "corrige", "C03-guided.md"),
    (distance, 6, "corrige", "C03-guided.md"),
    (dessin, 3, "corrige", "C03-autonomous.md"),
    (distance, 3, "corrige", "C03-autonomous.md"),
    (coupe, 6, "corrige", "C04-guided.md"),
    (coupe, 3, "corrige", "C04-autonomous.md"),
]
DOSSIERS = {"enonce": ("md", "en"), "corrige": ("sol", "sol-en")}


def attendus():
    """(chemin relatif, texte du bloc tel qu'il est écrit dans le fichier)."""
    for f, retrait, genre, fichier in FIGURES:
        for en, d in enumerate(DOSSIERS[genre]):
            bloc_texte = f(bool(en))
            yield f"{d}/{fichier}", "\n".join(" " * retrait + ligne for ligne in bloc_texte.split("\n"))


if __name__ == "__main__":
    for f in (plan, cube, ombre, hexagone, scene, dessin, distance, coupe):
        for en in (False, True):
            print(f(en), end="\n\n")
