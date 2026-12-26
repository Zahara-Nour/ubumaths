"""Figures des énoncés et des corrigés — « Ensembles de nombres · Grands classiques ».

Chaque fonction rend le bloc ```figure exact du markdown (FR, ou EN avec en=True) ;
assert_all.py vérifie que les fichiers contiennent ces blocs. Les coordonnées sont calculées ici.
"""

from math import hypot, sqrt


def bloc(entete, desc_fr, desc_en, corps):
    def rend(en=False):
        d = desc_en if en else desc_fr
        return f"```figure\n{entete.strip()}\ndescription: {d}\n---\n{corps.strip(chr(10))}\n```"

    return rend


def f(v):
    """Nombre court : 3 décimales au plus, sans zéro inutile ni « -0 »."""
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ── C01 : carré de côté 1 et sa diagonale (longueur non écrite) ─────────────
carre = bloc(
    """fenetre: -0.5 ; 1.4 ; -0.35 ; 1.2
taille: petite""",
    "Un carré de côté 1 et l'une de ses diagonales.",
    "A square with side 1 and one of its diagonals.",
    """
P = point(0, 0, visible=faux)
Q = point(1, 0, visible=faux)
R = point(1, 1, visible=faux)
S = point(0, 1, visible=faux)
polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
segment(P, R, couleur="orange", epaisseur=2)
angle(P, Q, R, marque="carre", couleur="bleu")
texte(0.5, -0.17, "1")
texte(1.14, 0.5, "1")
""",
)

# ── C03 : feuille coupée en deux ; carré et diagonale (largeur 3) ───────────
LARG = 3
LONG = LARG * sqrt(2)

feuille = bloc(
    """fenetre: -0.8 ; 4.8 ; -0.8 ; 3.4
taille: moyenne""",
    "Une feuille rectangulaire de longueur L et de largeur ℓ, coupée en deux moitiés par un trait en pointillé.",
    "A rectangular sheet with length L and width ℓ, cut into two halves by a dashed line.",
    f"""
P = point(0, 0, visible=faux)
Q = point({f(LONG)}, 0, visible=faux)
R = point({f(LONG)}, {LARG}, visible=faux)
S = point(0, {LARG}, visible=faux)
polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
segment(point({f(LONG / 2)}, 0, visible=faux), point({f(LONG / 2)}, {LARG}, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
texte({f(LONG / 2)}, -0.4, "L")
texte(-0.4, {f(LARG / 2)}, "ℓ")
""",
)

pli = bloc(
    """fenetre: -0.8 ; 4.8 ; -0.8 ; 3.4
taille: moyenne""",
    "La feuille de longueur L et de largeur ℓ, le carré de côté ℓ et sa diagonale. Un arc de cercle reporte la diagonale sur la longueur de la feuille.",
    "The sheet with length L and width ℓ, the square with side ℓ and its diagonal. An arc of a circle carries the diagonal over to the length of the sheet.",
    f"""
P = point(0, 0, visible=faux)
Q = point({f(LONG)}, 0, visible=faux)
R = point({f(LONG)}, {LARG}, visible=faux)
S = point(0, {LARG}, visible=faux)
polygone(P, Q, R, S, couleur="bleu", epaisseur=2)
T = point({LARG}, 0, visible=faux)
U = point({LARG}, {LARG}, visible=faux)
segment(T, U, couleur="bleu", trait="tirets")
segment(P, U, couleur="orange", epaisseur=2)
arc(P, rayon={f(LONG)}, debut=0, fin=45, couleur="gris", trait="tirets")
texte({f(LONG / 2)}, -0.4, "L")
texte(-0.4, {f(LARG / 2)}, "ℓ")
texte(1.5, 2.65, "ℓ")
""",
)


# ── C04 : spirale de Théodore ───────────────────────────────────────────────
def spirale(n):
    """Points A₁ … A_n : A_{k+1} = A_k + vecteur unitaire perpendiculaire à (OA_k)."""
    pts = [(1.0, 0.0)]
    while len(pts) < n:
        x, y = pts[-1]
        r = hypot(x, y)
        pts.append((x - y / r, y + x / r))
    return pts


INDICES = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def corps_debut():
    pts = spirale(5)
    lignes = ["O = point(0, 0, etiquette=\"bas\")"]
    for i, (x, y) in enumerate(pts, 1):
        lignes.append(f'A{i} = point({f(x)}, {f(y)}, etiquette="aucune")')
    for i in range(1, 6):
        lignes.append(f'segment(O, A{i}, couleur="bleu", epaisseur=2)')
    for i in range(1, 5):
        lignes.append(f'segment(A{i}, A{i + 1}, couleur="orange", epaisseur=2)')
        lignes.append(f'angle(O, A{i}, A{i + 1}, marque="carre", couleur="orange")')
    for i, (x, y) in enumerate(pts, 1):
        r = hypot(x, y)
        lignes.append(f'texte({f(x * (1 + 0.23 / r))}, {f(y * (1 + 0.23 / r))}, "{("A" + str(i)).translate(INDICES)}")')
    lignes.append('texte(0.5, -0.17, "1")')
    for (x, y), (u, v) in zip(pts, pts[1:]):
        mx, my = (x + u) / 2, (y + v) / 2
        r = hypot(mx, my)
        lignes.append(f'texte({f(mx * (1 + 0.18 / r))}, {f(my * (1 + 0.18 / r))}, "1")')
    return "\n".join(lignes)


def corps_complet():
    pts = spirale(17)
    lignes = ["O = point(0, 0, visible=faux)"]
    for i, (x, y) in enumerate(pts, 1):
        lignes.append(f"A{i} = point({f(x)}, {f(y)}, visible=faux)")
    for i in range(1, 18):
        lignes.append(f'segment(O, A{i}, couleur="bleu")')
    for i in range(1, 17):
        lignes.append(f'segment(A{i}, A{i + 1}, couleur="orange", epaisseur=2)')
    for i, (x, y) in enumerate(pts, 1):
        if i in (1, 4, 9, 16, 17):
            r = hypot(x, y)
            d = 0.42
            nom = ("A" + str(i)).translate(INDICES)
            dx, dy = (0.42, 0.16) if i == 1 else (x / r * d, y / r * d)
            lignes.append(f'texte({f(x + dx)}, {f(y + dy)}, "{nom}")')
    return "\n".join(lignes)


theodore = bloc(
    """fenetre: -2.2 ; 1.6 ; -0.45 ; 2.2
taille: moyenne""",
    "Les quatre premiers triangles de la spirale : ils ont tous le sommet O, et les côtés qui forment le bord extérieur mesurent 1.",
    "The first four triangles of the spiral: they all have the vertex O, and the sides which form the outer edge have length 1.",
    corps_debut(),
)

theodore_complet = bloc(
    """fenetre: -4.6 ; 4.9 ; -4.4 ; 3.8
taille: moyenne""",
    "La spirale complète, formée de seize triangles, du point A₁ au point A₁₇.",
    "The complete spiral, made of sixteen triangles, from the point A₁ to the point A₁₇.",
    corps_complet(),
)

# ── C05 : construction de √a (figure faite avec a = 2.4) ────────────────────
VAL = 2.4
HAUT = sqrt(VAL)
MIL = (1 + VAL) / 2

COMMUN = f"""
B = point(0, 0, etiquette="bas-gauche")
C = point({f(1 + VAL)}, 0, etiquette="bas-droite")
H = point(1, 0, etiquette="bas")
I = point({f(MIL)}, 0, etiquette="bas")
A = point(1, {f(HAUT)}, etiquette="haut")
segment(B, C, couleur="noir", epaisseur=2)
arc(I, rayon={f(MIL)}, debut=0, fin=180, couleur="bleu", epaisseur=2)
segment(A, H, couleur="orange", epaisseur=2)
angle(C, H, A, marque="carre", couleur="orange")
"""

racine = bloc(
    """fenetre: -0.5 ; 3.9 ; -0.8 ; 2.1
taille: moyenne""",
    "Un demi-cercle de diamètre BC et de centre I. Le point H de BC est à la distance 1 de B et à la distance a de C. La perpendiculaire à BC en H coupe le demi-cercle en A.",
    "A semicircle with diameter BC and centre I. The point H of BC is at distance 1 from B and at distance a from C. The perpendicular to BC at H meets the semicircle at A.",
    COMMUN
    + f"""
segment(point(0, -0.45, visible=faux), point(1, -0.45, visible=faux), couleur="gris")
segment(point(1, -0.45, visible=faux), point({f(1 + VAL)}, -0.45, visible=faux), couleur="gris")
segment(point(0, -0.51, visible=faux), point(0, -0.39, visible=faux), couleur="gris")
segment(point(1, -0.51, visible=faux), point(1, -0.39, visible=faux), couleur="gris")
segment(point({f(1 + VAL)}, -0.51, visible=faux), point({f(1 + VAL)}, -0.39, visible=faux), couleur="gris")
texte(0.5, -0.63, "1")
texte({f(1 + VAL / 2)}, -0.63, "a")
""",
)

racine_preuve = bloc(
    """fenetre: -0.5 ; 3.9 ; -0.5 ; 2.1
taille: moyenne""",
    "La même construction avec le triangle ABC, rectangle en A, et le rayon IA en pointillé.",
    "The same construction with the triangle ABC, right-angled at A, and the radius IA as a dashed line.",
    COMMUN
    + """
segment(A, B, couleur="noir")
segment(A, C, couleur="noir")
angle(B, A, C, marque="carre", couleur="noir")
segment(I, A, couleur="bleu", trait="tirets")
""",
)

NOMS = {
    "carre": carre,
    "feuille": feuille,
    "pli": pli,
    "theodore": theodore,
    "theodore_complet": theodore_complet,
    "racine": racine,
    "racine_preuve": racine_preuve,
}

FIGURES = {
    ("md", "C01-guided"): (carre,),
    ("md", "C01-autonomous"): (carre,),
    ("md", "C03-guided"): (feuille,),
    ("md", "C03-autonomous"): (feuille,),
    ("md", "C04-guided"): (theodore,),
    ("md", "C04-autonomous"): (theodore,),
    ("md", "C05-guided"): (racine,),
    ("md", "C05-autonomous"): (racine,),
    ("sol", "C03-guided"): (pli,),
    ("sol", "C04-guided"): (theodore_complet,),
    ("sol", "C04-autonomous"): (theodore_complet,),
    ("sol", "C05-guided"): (racine_preuve,),
    ("sol", "C05-autonomous"): (racine_preuve,),
}
