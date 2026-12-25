"""Blocs ```figure (énoncés de P01) et ```barres (corrigés de P01), textes FR et EN.

`assert_all.py` vérifie que les .md contiennent exactement ces blocs.
Usage : python -I data/fiches/classiques-1spe-probabilites/plus-loin/verif/figures.py
"""

DESCRIPTION = {
    False: "Planche de Galton à 4 rangées de clous : 1 clou en haut, puis 2, 3 et 4 clous. En bas, 5 cases numérotées de 0 à 4, de gauche à droite. Un trajet orange rebondit à droite, à gauche, à droite, puis à droite, et finit dans la case 3.",
    True: "Galton board with 4 rows of nails: 1 nail at the top, then 2, 3 and 4 nails. At the bottom, 5 bins numbered from 0 to 4, from left to right. An orange path bounces right, left, right, then right, and ends in bin 3.",
}
TRAJET = "DGDD"
RANGEES = 4


def clous():
    """Rangée i (de 1 à 4) : i clous espacés de 1, centrés en 0."""
    return [(j - (i - 1) / 2, 4.8 - 0.8 * i) for i in range(1, RANGEES + 1) for j in range(i)]


def points_trajet():
    """La bille touche un clou par rangée, puis part d'une demi-unité à droite (D) ou à gauche (G)."""
    x, pts = 0.0, [(0.0, 4.9)]
    for i, rebond in enumerate(TRAJET, 1):
        pts.append((x, 4.8 - 0.8 * i + 0.14))
        x += 0.5 if rebond == "D" else -0.5
    return [*pts, (x, 0.9), (x, 0.3)]


def planche(en=False):
    lignes = [
        "```figure",
        "fenetre: -3 ; 3 ; -0.5 ; 5.1",
        f"description: {DESCRIPTION[en]}",
        "---",
    ]
    for i, (x, y) in enumerate(clous(), 1):
        lignes.append(f'C{i} = point({x:g}, {y:g}, etiquette="aucune", couleur="noir")')
    lignes.append('segment(point(-2.5, 0, visible=faux), point(2.5, 0, visible=faux), couleur="noir")')
    for s in range(RANGEES + 2):
        x = s - 2.5
        lignes.append(f'segment(point({x:g}, 0, visible=faux), point({x:g}, 1.1, visible=faux), couleur="noir")')
    pts = points_trajet()
    for (a, b), (c, d) in zip(pts, pts[1:]):
        lignes.append(f'segment(point({a:g}, {b:g}, visible=faux), point({c:g}, {d:g}, visible=faux), couleur="orange", epaisseur=2)')
    for k in range(RANGEES + 1):
        lignes.append(f'texte({k - 2}, -0.25, "{k}", couleur="noir")')
    return "\n".join([*lignes, "```"])


CHEMINS_8 = [1, 8, 28, 56, 70, 56, 28, 8, 1]


def barres(en=False):
    titre = "Loi de X pour n = 8" if not en else "Distribution of X for n = 8"
    axes = "valeur de X ; probabilité (en %)" if not en else "value of X ; probability (in %)"
    lignes = ["```barres", f"titre: {titre}", f"axes: {axes}"]
    lignes += [f"{k} = {100 * c / 256:.1f} %" for k, c in enumerate(CHEMINS_8)]
    lignes.append("valeurs: oui")
    return "\n".join([*lignes, "```"])


if __name__ == "__main__":
    for en in (False, True):
        print(planche(en), barres(en), sep="\n\n")
