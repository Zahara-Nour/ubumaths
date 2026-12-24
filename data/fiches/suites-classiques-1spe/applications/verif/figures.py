"""Blocs ```figure des énoncés, coordonnées CALCULÉES (jamais à la main).

Usage : scripts/fiches/.venv/bin/python -I data/fiches/suites-classiques-1spe/applications/verif/figures.py
Affiche les blocs ; `assert_all.py` vérifie que les énoncés contiennent exactement ces blocs.
"""

import cmath
import math

R3 = math.sqrt(3)


def f(v):
    """Nombre court, sans -0 ni zéros inutiles."""
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s == "-0" else s


class Script:
    def __init__(self):
        self.lignes, self.noms = [], {}

    def point(self, z):
        cle = (f(z.real), f(z.imag))
        if cle not in self.noms:
            nom = f"P{len(self.noms)}"
            self.noms[cle] = nom
            self.lignes.append(f"{nom} = point({cle[0]}, {cle[1]}, visible=faux)")
        return self.noms[cle]

    def polygone(self, zs, style):
        pts = ", ".join(self.point(z) for z in zs)
        self.lignes.append(f"polygone({pts}, {style})")

    def segment(self, a, b, style):
        self.lignes.append(f"segment({self.point(a)}, {self.point(b)}, {style})")

    def texte(self, x, y, t):
        self.lignes.append(f'texte({f(x)}, {f(y)}, "{t}")')


def bloc(fenetre, taille, description, s):
    tete = ["```figure", "fenetre: " + " ; ".join(f(v) for v in fenetre), f"taille: {taille}", f"description: {description}", "---"]
    return "\n".join(tete + s.lignes + ["```"])


def koch_suivant(zs):
    """Sommets de l'étape suivante (bosse à droite d'un parcours direct, donc vers l'extérieur)."""
    out = []
    for a, b in zip(zs, zs[1:] + zs[:1]):
        t = (b - a) / 3
        out += [a, a + t, a + t + t * cmath.exp(-1j * math.pi / 3), a + 2 * t]
    return out


def koch(en=False):
    s = Script()
    mot = "stage" if en else "étape"
    for k in range(3):
        d = 3.8 * k
        zs = [complex(d, 0), complex(d + 3, 0), complex(d + 1.5, 1.5 * R3)]
        for _ in range(k):
            zs = koch_suivant(zs)
        s.polygone(zs, 'couleur="bleu", remplissage="bleu", opacite_fond=0.15')
        s.texte(d + 1.5, -1.4, f"{mot} {k}")
    desc = (
        "Stages 0, 1 and 2 of the Koch snowflake: an equilateral triangle, a six-pointed star, then the same star with a smaller triangle on each side."
        if en
        else "Étapes 0, 1 et 2 du flocon de Koch : un triangle équilatéral, une étoile à six branches, puis la même étoile avec un petit triangle sur chaque côté."
    )
    return bloc((-0.3, 10.9, -1.9, 2.8), "grande", desc, s)


def sierpinski_suivant(ts):
    out = []
    for a, b, c in ts:
        ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2
        out += [(a, ab, ca), (ab, b, bc), (ca, bc, c)]
    return out


def sierpinski(en=False):
    s = Script()
    mot = "stage" if en else "étape"
    for k in range(3):
        d = 3.8 * k
        ts = [(complex(d, 0), complex(d + 3, 0), complex(d + 1.5, 1.5 * R3))]
        for _ in range(k):
            ts = sierpinski_suivant(ts)
        for t in ts:
            s.polygone(t, 'couleur="bleu", remplissage="bleu", opacite_fond=0.5')
        s.texte(d + 1.5, -0.6, f"{mot} {k}")
    desc = (
        "Stages 0, 1 and 2 of the Sierpinski triangle: a shaded triangle, then the same triangle with its middle triangle removed, then the same operation in each remaining triangle."
        if en
        else "Étapes 0, 1 et 2 du triangle de Sierpiński : un triangle coloré, puis ce triangle privé de son triangle central, puis la même opération dans chaque triangle restant."
    )
    return bloc((-0.3, 10.9, -1.1, 2.8), "grande", desc, s)


def carres(en=False):
    s = Script()
    zs = [complex(0, 0), complex(10, 0), complex(10, 10), complex(0, 10)]
    for k in range(4):
        s.polygone(zs, f'couleur="{("bleu", "orange")[k % 2]}", epaisseur=2')
        zs = [(a + b) / 2 for a, b in zip(zs, zs[1:] + zs[:1])]
    s.texte(5, -0.9, "10 cm")
    desc = (
        "Four nested squares: the vertices of each square are the midpoints of the sides of the previous one. The largest has side 10 cm."
        if en
        else "Quatre carrés emboîtés : les sommets de chaque carré sont les milieux des côtés du précédent. Le plus grand a pour côté 10 cm."
    )
    return bloc((-0.6, 10.6, -1.7, 10.4), "petite", desc, s)


def hanoi(en=False):
    s = Script()
    for k, nom in enumerate("ABC"):
        x = 4 * k
        s.segment(complex(x, 0), complex(x, 2.6), 'couleur="gris", epaisseur=3')
        s.texte(x, -0.5, nom)
    s.segment(complex(-1.8, 0), complex(9.8, 0), 'couleur="gris", epaisseur=3')
    for k, demi in enumerate((1.5, 1.1, 0.7)):
        y = 0.6 * k
        s.polygone(
            [complex(-demi, y), complex(demi, y), complex(demi, y + 0.5), complex(-demi, y + 0.5)],
            'couleur="bleu", remplissage="bleu", opacite_fond=0.5',
        )
    desc = (
        "Three rods A, B and C; three discs are stacked on rod A, from the largest at the bottom to the smallest at the top."
        if en
        else "Trois tiges A, B et C ; trois disques sont empilés sur la tige A, du plus grand en bas au plus petit en haut."
    )
    return bloc((-2, 10, -1, 2.8), "moyenne", desc, s)


FIGURES = {"C01": koch, "C02": hanoi, "C08": sierpinski, "C09": carres}

if __name__ == "__main__":
    for cle, fig in FIGURES.items():
        print(cle, fig(), fig(en=True), sep="\n")
