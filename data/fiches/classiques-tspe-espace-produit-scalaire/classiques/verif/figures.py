"""Figures des énoncés et des corrigés (textes FR et EN), coordonnées projetées calculées ici.

Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-tspe-espace-produit-scalaire/classiques/verif/figures.py
Affiche les blocs ; `assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
"""

from math import cos, radians, sin


def nb(x):
    t = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if t in ("-0", "") else t


def pt(p):
    return f"point({nb(p[0])}, {nb(p[1])}, visible=faux)"


def seg(p, q, style):
    return f"segment({pt(p)}, {pt(q)}, {style})"


def bloc(entete, lignes, en, descriptions):
    fr, ang = descriptions
    tete = [*entete, f"description: {ang if en else fr}", "---"]
    return "\n".join(["```figure", *tete, *lignes, "```"])


# ─── C01 : le trajet du rayon, projection orthogonale (œil à 15° de l'axe des x, 25° au-dessus du sol) ───
TRAJET = {"A": (5, 4, 6), "P": (2, 1, 0), "Q": (1, 0, 2), "R": (0, 1, 4), "S": (1, 2, 6)}
AZIMUT, HAUTEUR = radians(15), radians(25)


def coin2(p):
    x, y, z = p
    avant = x * cos(AZIMUT) + y * sin(AZIMUT)
    return (y * cos(AZIMUT) - x * sin(AZIMUT), z * cos(HAUTEUR) - avant * sin(HAUTEUR))


def trajet(en=False):
    miroirs = {
        "sol": [(0, 0, 0), (5, 0, 0), (5, 4, 0), (0, 4, 0)],
        "gauche": [(0, 0, 0), (5, 0, 0), (5, 0, 6), (0, 0, 6)],
        "fond": [(0, 0, 0), (0, 4, 0), (0, 4, 6), (0, 0, 6)],
    }
    opacite = {"sol": 0.3, "gauche": 0.18, "fond": 0.08}
    cotes = {"A": "droite", "P": "bas-droite", "Q": "gauche", "R": "haut-gauche", "S": "haut-droite"}
    lignes = []
    for n, sommets in miroirs.items():
        coins = ", ".join(pt(coin2(p)) for p in sommets)
        lignes.append(f'polygone({coins}, couleur="gris", remplissage="bleu", opacite_fond={opacite[n]}, epaisseur=1)')
    lignes.append('O = point(0, 0, etiquette="haut-gauche")')
    for n, p in TRAJET.items():
        x, y = coin2(p)
        lignes.append(f'{n} = point({nb(x)}, {nb(y)}, etiquette="{cotes[n]}")')
    a = TRAJET["A"]
    lignes.append(seg(coin2(a), coin2((a[0], a[1], 0)), 'couleur="gris", trait="tirets"'))
    for m, n in ("AP", "PQ", "QR", "RS"):
        p, q = TRAJET[m], TRAJET[n]
        milieu = coin2([u + 0.6 * (v - u) for u, v in zip(p, q)])
        lignes.append(f'segment({m}, {n}, couleur="orange", epaisseur=2)')
        lignes.append(f'vecteur({m}, {pt(milieu)}, couleur="orange", epaisseur=2)')
    for nom, v, (dx, dy) in (("i", (1, 0, 0), (-0.05, -0.25)), ("j", (0, 1, 0), (0.2, -0.28)), ("k", (0, 0, 1), (-0.25, 0))):
        x, y = coin2(v)
        lignes.append(f'vecteur(O, {pt((x, y))}, couleur="noir", epaisseur=2)')
        lignes.append(f'texte({nb(x + dx)}, {nb(y + dy)}, "{nom}\u20d7")')
    return bloc(
        ["fenetre: -1.7 ; 4.3 ; -2.9 ; 5.7", "taille: grande"],
        lignes,
        en,
        (
            "Le coin formé de trois miroirs, en bleu : le sol et deux murs. Le rayon, en orange, part de A, touche le sol en P, un mur en Q, l'autre mur en R, puis passe par S.",
            "The corner formed by three mirrors, in blue: the floor and two walls. The ray, in orange, starts from A, hits the floor at P, one wall at Q, the other wall at R, then passes through S.",
        ),
    )


# ─── C02 : la sphère, projection orthogonale, œil à la longitude 45°, 20° au-dessus de l'équateur ───
RAYON = 3
OEIL = 20
E = radians(OEIL)


def globe3(lat, dlon, r=RAYON):
    """Point de latitude `lat`, à `dlon` degrés du méridien de l'œil -> (x, y) à l'écran, profondeur."""
    a, b = radians(lat), radians(dlon)
    avant, droite, haut = r * cos(a) * cos(b), r * cos(a) * sin(b), r * sin(a)
    return (droite, haut * cos(E) - avant * sin(E)), haut * sin(E) + avant * cos(E)


def cercle_latitude(lat, couleur):
    """Parallèle en petits segments : continu devant, un segment sur deux derrière (tirets)."""
    out = []
    pas = 10 if lat == 0 else 12
    for i in range(360 // pas):
        d0, d1 = i * pas, (i + 1) * pas
        p, z0 = globe3(lat, d0)
        q, z1 = globe3(lat, d1)
        if z0 + z1 >= 0:
            out.append(seg(p, q, f'couleur="{couleur}", epaisseur=2'))
        else:
            m, _ = globe3(lat, d0 + pas * 0.55)
            out.append(seg(p, m, f'couleur="{couleur}", epaisseur=1'))
    return out


def arc_grand_cercle():
    """De A (45° N, 45° à gauche) à B (45° N, 45° à droite), par le milieu N de l'arc."""
    n = radians(54.7356)
    out = []
    pts = []
    for i in range(-6, 7):
        s = radians(5 * i)
        # OM = cos(s) ON + sin(s) e, e vers l'est au milieu de l'arc ; l'arc AB vaut 60°
        droite = RAYON * sin(s)
        avant, haut = RAYON * cos(s) * cos(n), RAYON * cos(s) * sin(n)
        pts.append((droite, haut * cos(E) - avant * sin(E)))
    for p, q in zip(pts, pts[1:]):
        out.append(seg(p, q, 'couleur="orange", epaisseur=3'))
    return out, pts


def sphere(en=False):
    a, _ = globe3(45, -45)
    b, _ = globe3(45, 45)
    pole, _ = globe3(90, 0)
    arc, _ = arc_grand_cercle()
    equateur = "equator" if en else "équateur"
    nord = "North Pole" if en else "pôle Nord"
    lignes = [
        'O = point(0, 0, etiquette="bas")',
        f'A = point({nb(a[0])}, {nb(a[1])}, etiquette="bas-gauche")',
        f'B = point({nb(b[0])}, {nb(b[1])}, etiquette="bas-droite")',
        f'cercle(O, rayon={RAYON}, couleur="noir", epaisseur=1)',
        *cercle_latitude(0, "gris"),
        *cercle_latitude(45, "bleu"),
        *arc,
        'segment(O, A, couleur="noir", trait="tirets")',
        'segment(O, B, couleur="noir", trait="tirets")',
        'angle(B, O, A, couleur="noir")',
        'texte(0, 0.74, "θ")',
        f'point({nb(pole[0])}, {nb(pole[1])})',
        f'texte(0, 3.2, "{nord}", ancre="bas")',
        f'texte(0, -1.2, "{equateur}", ancre="haut")',
    ]
    return bloc(
        ["fenetre: -3.3 ; 3.3 ; -3.2 ; 3.8", "taille: moyenne"],
        lignes,
        en,
        (
            "La Terre vue comme une sphère de centre O, avec l'équateur et un parallèle. Deux points A et B de ce parallèle sont aussi reliés par un arc de grand cercle. L'angle AOB est noté thêta.",
            "The Earth seen as a sphere with centre O, with the equator and a parallel. Two points A and B of this parallel are also joined by a great circle arc. The angle AOB is marked theta.",
        ),
    )


# ─── C03 : un tétraèdre et une hauteur, projection orthogonale, œil 25° au-dessus de la base ───
T_OEIL = radians(25)
TETRA = {"B": (-3, -0.6, 0), "C": (1.8, -3.5, 0), "D": (3.4, 1.4, 0), "A": (0.4, -0.6, 4.4), "A'": (0.4, -0.6, 0)}


def tetra2(p):
    x, y, z = p
    return (x, y * sin(T_OEIL) + z * cos(T_OEIL))


def tetraedre(en=False):
    q = {n: tetra2(p) for n, p in TETRA.items()}
    pied = TETRA["A'"]
    carre = [tetra2((pied[0] - 0.3, pied[1], 0)), tetra2((pied[0] - 0.3, pied[1], 0.3)), tetra2((pied[0], pied[1], 0.3))]
    noms = {"A": "haut", "B": "gauche", "C": "bas", "D": "droite", "A'": "bas"}
    lignes = [f'{n} = point({nb(q[n][0])}, {nb(q[n][1])}, etiquette="{noms[n]}")' for n in ("A", "B", "C", "D", "A'")]
    for a, b in ("AB", "AC", "AD", "BC", "CD"):
        lignes.append(f'segment({a}, {b}, couleur="bleu", epaisseur=2)')
    lignes.append('segment(B, D, couleur="bleu", trait="tirets")')
    lignes.append("segment(B, A', couleur=\"gris\", trait=\"tirets\")")
    lignes.append("segment(A, A', couleur=\"orange\", epaisseur=2, trait=\"tirets\")")
    lignes.append(seg(carre[0], carre[1], 'couleur="orange"'))
    lignes.append(seg(carre[1], carre[2], 'couleur="orange"'))
    return bloc(
        ["fenetre: -3.7 ; 4.1 ; -2.2 ; 4.5", "taille: moyenne"],
        lignes,
        en,
        (
            "Un tétraèdre ABCD et sa hauteur issue de A, en orange. Elle coupe le plan BCD à angle droit au point A'.",
            "A tetrahedron ABCD and its altitude from A, in orange. It meets the plane BCD at a right angle at the point A'.",
        ),
    )


# ─── C04 : le cube et l'octaèdre, perspective cavalière (axe des x vers l'œil) ───
ECH = 2.4
FUITE = (0.42, 0.3)
OCTA = {"A": (1, 0, 0), "A'": (-1, 0, 0), "B": (0, 1, 0), "B'": (0, -1, 0), "C": (0, 0, 1), "C'": (0, 0, -1)}


def cavaliere(p):
    x, y, z = p
    return (ECH * (y - FUITE[0] * x), ECH * (z - FUITE[1] * x))


def aretes_cube():
    """(p, q, cachée) : cachées = les trois arêtes du sommet du fond (-1 ; -1 ; -1)."""
    s = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    out = []
    for i, p in enumerate(s):
        for q in s[i + 1 :]:
            if sum(a != b for a, b in zip(p, q)) == 1:
                out.append((p, q, (-1, -1, -1) in (p, q)))
    return out


def aretes_octaedre():
    """(nom, nom, cachée) : visible si l'une de ses deux faces est tournée vers l'œil (1 ; 0.42 ; 0.3)."""
    noms = list(OCTA)
    vue = (1, *FUITE)
    out = []
    for i, m in enumerate(noms):
        for n in noms[i + 1 :]:
            if m[0] == n[0]:
                continue
            libre = ({"A", "B", "C"} - {m[0], n[0]}).pop()
            base = [a + b for a, b in zip(OCTA[m], OCTA[n])]
            faces = [[a + b for a, b in zip(base, OCTA[libre + p])] for p in ("", "'")]
            visible = any(sum(a * b for a, b in zip(f, vue)) > 0 for f in faces)
            out.append((m, n, not visible))
    return out


def octaedre(en=False):
    # Noms placés à la main : autour de A et de A', il faut viser entre deux arêtes
    noms = {"A": (-0.5, -0.95), "A'": (0.5, 0.95), "B": (2.72, 0), "B'": (-2.72, 0), "C": (0, 2.72), "C'": (0, -2.72)}
    lignes = []
    for n, p in OCTA.items():
        x, y = cavaliere(p)
        lignes.append(f'{n} = point({nb(x)}, {nb(y)}, etiquette="aucune")')
        lignes.append(f'texte({nb(noms[n][0])}, {nb(noms[n][1])}, "{n}")')
    for p, q, cachee in aretes_cube():
        lignes.append(seg(cavaliere(p), cavaliere(q), 'couleur="gris"' + (', trait="tirets"' if cachee else "")))
    for m, n, cachee in aretes_octaedre():
        style = 'couleur="bleu", trait="tirets"' if cachee else 'couleur="bleu", epaisseur=2'
        lignes.append(f"segment({m}, {n}, {style})")
    return bloc(
        ["fenetre: -3.6 ; 3.6 ; -3.3 ; 3.3", "taille: grande"],
        lignes,
        en,
        (
            "Un cube en perspective cavalière, en gris. Les centres A, A', B, B', C et C' de ses six faces sont les sommets d'un octaèdre, en bleu. Les arêtes cachées sont en tirets.",
            "A cube drawn in perspective, in grey. The centres A, A', B, B', C and C' of its six faces are the vertices of an octahedron, in blue. Hidden edges are dashed.",
        ),
    )


# (fonction, retrait dans le fichier, fichiers sans leur dossier : « énoncé » md/en ou « corrigé » sol/sol-en)
FIGURES = [
    (trajet, 3, "enonce", "C01-guided.md"),
    (trajet, 3, "corrige", "C01-autonomous.md"),
    (sphere, 0, "enonce", "C02-guided.md"),
    (sphere, 0, "enonce", "C02-autonomous.md"),
    (tetraedre, 0, "enonce", "C03-guided.md"),
    (tetraedre, 0, "enonce", "C03-autonomous.md"),
    (octaedre, 0, "enonce", "C04-guided.md"),
    (octaedre, 0, "enonce", "C04-autonomous.md"),
]
DOSSIERS = {"enonce": ("md", "en"), "corrige": ("sol", "sol-en")}


def attendus():
    """(chemin relatif, texte du bloc tel qu'il est écrit dans le fichier)."""
    for f, retrait, genre, fichier in FIGURES:
        for en, d in enumerate(DOSSIERS[genre]):
            texte = f(bool(en))
            yield f"{d}/{fichier}", "\n".join(" " * retrait + ligne for ligne in texte.split("\n"))


if __name__ == "__main__":
    for f in (trajet, sphere, tetraedre, octaedre):
        for en in (False, True):
            print(f(en), end="\n\n")
