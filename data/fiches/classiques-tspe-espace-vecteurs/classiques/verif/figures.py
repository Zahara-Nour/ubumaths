"""Figures 3D (textes FR et EN) : coordonnées CALCULÉES par une projection cavalière.

Usage : python figures.py [--ecrire]
Sans option, affiche les blocs. Avec --ecrire, remplace les blocs ```figure existants (vides compris).
`assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.

Projection : (x ; y ; z) -> (y - a·x ; z - b·x). L'axe des x vient vers l'observateur, dont la direction est
(1 ; a ; b). Trait en tirets : segment qui n'est sur aucune face visible du solide (convexe). Place du nom d'un
point : celle des huit directions qui s'éloigne le plus des traits, des points et des autres noms.
"""

import re
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
LARGEUR_CM = 7.5  # largeur imprimée approchée d'une figure, pour estimer la taille des noms
SENS = {
    "haut": (0, 1), "bas": (0, -1), "gauche": (-1, 0), "droite": (1, 0),
    "haut-gauche": (-1, 1), "haut-droite": (1, 1), "bas-gauche": (-1, -1), "bas-droite": (1, -1),
}  # fmt: skip


# ── Vecteurs ────────────────────────────────────────────────────────────────
def comb(*termes):
    """Combinaison linéaire : comb((k, P), …)."""
    return tuple(sum(k * p[i] for k, p in termes) for i in range(3))


def moins(p, q):
    return comb((1, q), (-1, p))


def scal(u, v):
    return sum(s * t for s, t in zip(u, v))


def croix(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def moyenne(*pts):
    return comb(*((1 / len(pts), p) for p in pts))


def n(x):
    return f"{round(x, 3) + 0:g}"


class Solide:
    """Solide convexe : points nommés, faces (chaînes de sommets), projection (a, b)."""

    def __init__(self, pts, faces, a, b):
        self.pts, self.a, self.b = dict(pts), a, b
        centre = moyenne(*pts.values())
        self.faces = []
        for f in faces:
            s = [pts[k] for k in f]
            nor = croix(moins(s[0], s[1]), moins(s[0], s[2]))
            if scal(nor, moins(centre, s[0])) < 0:
                nor = comb((-1, nor))
            self.faces.append((nor, s[0], scal(nor, (1, a, b)) > 1e-9))
        self.aretes = [
            (p, q)
            for i, p in enumerate(pts)
            for q in list(pts)[i + 1 :]
            if sum(p in f and q in f for f in faces) == 2
        ]

    def proj(self, p):
        x, y, z = self.pts[p] if isinstance(p, str) else p
        return (y - self.a * x, z - self.b * x)

    def cache(self, p, q):
        """Vrai si [PQ] n'est sur aucune face visible."""
        P, Q = self.pts[p], self.pts[q]
        sur = lambda f, X: abs(scal(f[0], moins(f[1], X))) < 1e-9  # noqa: E731
        return not any(f[2] and sur(f, P) and sur(f, Q) for f in self.faces)


def dist_seg(m, p, q):
    dx, dy = q[0] - p[0], q[1] - p[1]
    t = max(0, min(1, ((m[0] - p[0]) * dx + (m[1] - p[1]) * dy) / (dx * dx + dy * dy)))
    return ((m[0] - p[0] - t * dx) ** 2 + (m[1] - p[1] - t * dy) ** 2) ** 0.5


class Dessin:
    def __init__(self, solide):
        self.s, self.traits, self.lignes, self.textes, self.noms = solide, [], [], [], []

    def segment(self, p, q, couleur, epaisseur=None, tirets=None):
        tirets = self.s.cache(p, q) if tirets is None else tirets
        P, Q = self.s.proj(p), self.s.proj(q)
        self.traits.append((P, Q))
        self.lignes.append(
            f"segment(point({n(P[0])}, {n(P[1])}, visible=faux), point({n(Q[0])}, {n(Q[1])}, visible=faux), "
            f'couleur="{couleur}"'
            + (f", epaisseur={epaisseur}" if epaisseur else "")
            + (', trait="tirets"' if tirets else "")
            + ")"
        )

    def aretes(self, couleur="noir", sauf=()):
        for p, q in self.s.aretes:
            if (p, q) not in sauf:
                self.segment(p, q, couleur)

    def fond(self, noms, couleur, opacite=0.18):
        pts = ", ".join("point({}, {}, visible=faux)".format(*map(n, self.s.proj(k))) for k in noms)
        self.lignes.insert(
            0, f'polygone({pts}, couleur="{couleur}", epaisseur=0, remplissage="{couleur}", opacite_fond={opacite})'
        )

    def texte(self, xy, t, couleur="noir"):
        self.textes.append(f'texte({n(xy[0])}, {n(xy[1])}, "{t}", couleur="{couleur}")')

    def points(self, noms, couleur="noir"):
        self.noms += [(k, couleur) for k in noms]

    def bloc(self, description, marge=0.55):
        pts = [self.s.proj(k) for k, _ in self.noms] + [x for t in self.traits for x in t]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        x0, x1, y0, y1 = min(xs) - marge, max(xs) + marge, min(ys) - marge, max(ys) + marge
        cm = (x1 - x0) / LARGEUR_CM
        poses, sortie = [], []
        for k, coul in self.noms:
            P = self.s.proj(k)
            autres = [self.s.proj(j) for j, _ in self.noms if j != k]

            def libre(d):
                ux, uy = SENS[d]
                r = 0.3 if ux and uy else 0.34
                m = (P[0] + ux * r * cm, P[1] + uy * r * cm)
                return min(
                    [dist_seg(m, *t) for t in self.traits]
                    + [((m[0] - q[0]) ** 2 + (m[1] - q[1]) ** 2) ** 0.5 for q in autres]
                    + [0.7 * ((m[0] - q[0]) ** 2 + (m[1] - q[1]) ** 2) ** 0.5 for q in poses]
                ), m

            d = max(SENS, key=lambda d: libre(d)[0])
            self.espace = min(getattr(self, "espace", 9), libre(d)[0] / cm)
            poses.append(libre(d)[1])
            sortie.append(f'{k} = point({n(P[0])}, {n(P[1])}, couleur="{coul}", etiquette="{d}")')
        corps = "\n".join(self.lignes + sortie + self.textes)
        return (
            f"```figure\nfenetre: {n(x0)} ; {n(x1)} ; {n(y0)} ; {n(y1)}\ntaille: moyenne\n"
            f"description: {description}\n---\n{corps}\n```"
        )


# ── C01 et C02 : un tétraèdre ───────────────────────────────────────────────
def tetraedre(A=(1.3, 2.92, 5.05), C=(4, 2.8, 0), D=(0, 6, 0)):
    return Solide({"A": A, "B": (0, 0, 0), "C": C, "D": D}, ("ABC", "ACD", "ABD", "BCD"), 0.4, 0.5)


def medianes_points(s):
    p = s.pts
    A, B, C, D = (p[k] for k in "ABCD")
    p["A'"], p["B'"], p["C'"], p["D'"] = moyenne(B, C, D), moyenne(A, C, D), moyenne(A, B, D), moyenne(A, B, C)
    p["G"] = moyenne(A, B, C, D)
    return s


def c01(en=False):
    s = medianes_points(tetraedre())
    s.pts["I"] = moyenne(s.pts["C"], s.pts["D"])
    d = Dessin(s)
    d.aretes()
    d.segment("B", "I", "bleu")
    d.segment("A", "A'", "orange", 2)
    d.points(["A", "B", "C", "D", "I", "A'"])
    return d.bloc(
        "A tetrahedron ABCD with vertex A at the top. I is the midpoint of the edge [CD]. In the face BCD, the median [BI] is blue and passes through the centroid A' of this face. The segment [AA'] is orange."
        if en
        else "Un tétraèdre ABCD, de sommet A en haut. I est le milieu de l'arête [CD]. Dans la face BCD, la médiane [BI] est bleue et passe par le centre de gravité A' de cette face. Le segment [AA'] est orange."
    )


def c01_medianes(en=False):
    d = Dessin(medianes_points(tetraedre()))
    d.aretes("gris")
    for k in "ABCD":
        d.segment(k, k + "'", "orange", 2)
    d.points("ABCD")
    d.points(["A'", "B'", "C'", "D'"], "bleu")
    d.points("G")
    return d.bloc(
        "The tetrahedron ABCD, in grey. Its four medians [AA'], [BB'], [CC'] and [DD'], in orange dashes, meet at the point G inside the solid."
        if en
        else "Le tétraèdre ABCD, en gris. Ses quatre médianes [AA'], [BB'], [CC'] et [DD'], en tirets orange, se coupent au point G, à l'intérieur du solide."
    )


def c01_petit(en=False):
    d = Dessin(medianes_points(tetraedre()))
    d.aretes("gris")
    ks = ["A'", "B'", "C'", "D'"]
    for i, p in enumerate(ks):
        for q in ks[i + 1 :]:
            d.segment(p, q, "bleu", 2, tirets=False)
    d.points("ABCD")
    d.points(ks, "bleu")
    return d.bloc(
        "The tetrahedron ABCD, in grey, and inside it the small tetrahedron A'B'C'D', in blue. The small one is upside down: A' is at the bottom and its edges are parallel to those of the large one."
        if en
        else "Le tétraèdre ABCD, en gris, et à l'intérieur le petit tétraèdre A'B'C'D', en bleu. Le petit a la tête en bas : A' est en bas, et ses arêtes sont parallèles à celles du grand."
    )


def varignon():
    """Sommets choisis pour que [IK], [JL], [MN] et [AC] se distinguent bien sur le dessin."""
    s = tetraedre((1, 4.8, 4.4), (2.4, 2.66, 0.1), (0, 6, -0.3))
    p = s.pts
    for k, (u, v) in dict(I="AB", J="BC", K="CD", L="DA", M="AC", N="BD").items():
        p[k] = moyenne(p[u], p[v])
    p["O"] = moyenne(*(p[k] for k in "ABCD"))
    return s


def gauche(d):
    for p, q in ("AB", "BC", "CD", "AD"):
        d.segment(p, q, "bleu", 2)
    for p, q in ("AC", "BD"):
        d.segment(p, q, "gris")


def c02(en=False):
    d = Dessin(varignon())
    gauche(d)
    d.points("ABCDIJKL")
    return d.bloc(
        "Four non-coplanar points A, B, C and D. The sides [AB], [BC], [CD] and [DA] are blue, the diagonals [AC] and [BD] are grey. The midpoints I, J, K and L of the four sides are marked, but not joined."
        if en
        else "Quatre points non coplanaires A, B, C et D. Les côtés [AB], [BC], [CD] et [DA] sont bleus, les diagonales [AC] et [BD] sont grises. Les milieux I, J, K et L des quatre côtés sont marqués, sans être reliés."
    )


def c02_para(en=False):
    d = Dessin(varignon())
    gauche(d)
    d.fond("IJKL", "orange")
    for p, q in ("IJ", "JK", "KL", "LI"):
        d.segment(p, q, "orange", 3)
    d.points("ABCDIJKL")
    return d.bloc(
        "The same figure, where the parallelogram IJKL is drawn in orange: [IJ] and [LK] are parallel to [AC], [JK] and [IL] are parallel to [BD]."
        if en
        else "La même figure, où le parallélogramme IJKL est tracé en orange : [IJ] et [LK] sont parallèles à [AC], [JK] et [IL] sont parallèles à [BD]."
    )


def c02_milieu(en=False):
    d = Dessin(varignon())
    d.aretes("gris")
    for p, q in ("IK", "JL", "MN"):
        d.segment(p, q, "orange", 2)
    d.points("ABCDIJKLMNO")
    return d.bloc(
        "The tetrahedron ABCD, in grey, with the midpoints of its six edges. The segments [IK], [JL] and [MN], in orange dashes, meet at the same point O, inside the solid."
        if en
        else "Le tétraèdre ABCD, en gris, avec les milieux de ses six arêtes. Les segments [IK], [JL] et [MN], en tirets orange, se coupent au même point O, à l'intérieur du solide."
    )


# ── C03 et C04 : un cube ────────────────────────────────────────────────────
CUBE = dict(A=(0, 0, 0), B=(1, 0, 0), C=(1, 1, 0), D=(0, 1, 0), E=(0, 0, 1), F=(1, 0, 1), G=(1, 1, 1), H=(0, 1, 1))
MILIEUX = dict(I="BC", J="CD", K="DH", L="EH", M="EF", N="BF", O="AG")


def cube(milieux=()):
    c = 4
    s = Solide(
        {k: comb((c, p)) for k, p in CUBE.items()}, ("ABCD", "EFGH", "ABFE", "BCGF", "CDHG", "ADHE"), 0.42, 0.36
    )
    for k in milieux:
        u, v = MILIEUX[k]
        s.pts[k] = moyenne(s.pts[u], s.pts[v])
    return s


def c03(en=False):
    d = Dessin(cube("IJK"))
    d.aretes()
    d.points("ABCDEFGH")
    d.points("IJK", "orange")
    return d.bloc(
        "The cube ABCDEFGH in perspective, with ABCD at the bottom. The hidden edges, from A, are dashed. The midpoints I of [BC], J of [CD] and K of [DH] are marked."
        if en
        else "Le cube ABCDEFGH en perspective, avec ABCD en bas. Les arêtes cachées, issues de A, sont en tirets. Les milieux I de [BC], J de [CD] et K de [DH] sont marqués."
    )


def c03_section(en=False):
    d = Dessin(cube("IJKLMNO"))
    d.aretes("gris")
    d.fond("IJKLMN", "orange")
    for p, q in ("IJ", "JK", "KL", "LM", "MN", "NI"):
        d.segment(p, q, "orange", 3)
    for p in "IJKLMN":
        d.segment("O", p, "bleu")
    d.points("ABCDEFGH", "gris")
    d.points("IJKLMNO")
    return d.bloc(
        "The cube in grey and its cross-section, the hexagon IJKLMN, in orange. Its centre O is joined to the six vertices by blue dashed segments, which make six triangles."
        if en
        else "Le cube en gris et sa section, l'hexagone IJKLMN, en orange. Son centre O est relié aux six sommets par des segments bleus en tirets, qui forment six triangles."
    )


def percee(d):
    d.aretes("gris")
    for p, q in ("BD", "DE", "BE"):
        d.segment(p, q, "bleu", 2)
    for p, q in ("CF", "FH", "CH"):
        d.segment(p, q, "orange", 2)
    d.segment("A", "G", "noir", 2)


def c04(en=False):
    d = Dessin(cube())
    percee(d)
    d.points("ABCDEFGH")
    return d.bloc(
        "The cube ABCDEFGH in perspective, in grey, with ABCD at the bottom. The diagonal [AG] is drawn in black dashes, the triangle BDE in blue dashes, the triangle CFH as an orange solid line."
        if en
        else "Le cube ABCDEFGH en perspective, en gris, avec ABCD en bas. La diagonale [AG] est tracée en tirets noirs, le triangle BDE en tirets bleus, le triangle CFH en trait plein orange."
    )


def c04_perce(en=False):
    s = cube()
    s.pts["P"] = moyenne(*(s.pts[k] for k in "BDE"))
    s.pts["Q"] = moyenne(*(s.pts[k] for k in "CFH"))
    d = Dessin(s)
    percee(d)
    d.fond("BDE", "bleu", 0.15)
    d.fond("CFH", "orange", 0.15)
    d.points("ABCDEFGHPQ")
    return d.bloc(
        "The same cube, where the triangles BDE and CFH are shaded. The diagonal [AG] passes through the blue triangle at P and through the orange triangle at Q. These two points cut it into three equal parts."
        if en
        else "Le même cube, où les triangles BDE et CFH sont colorés. La diagonale [AG] traverse le triangle bleu en P et le triangle orange en Q. Ces deux points la coupent en trois parts égales."
    )


# ── C05 : le toit et la pyramide ────────────────────────────────────────────
def toit(en=False):
    """Faîtage suivant l'axe des x ; pans de pentes opposées, chacun coloré."""
    long, w, h = 4, 2.6, 0.9
    pt = lambda x, t: (x * long, t * w, h * (1 - abs(t)))  # t = -1 : gouttière gauche ; 0 : faîtage  # noqa: E731
    s = Solide(tetraedre().pts, ("ABC", "ACD", "ABD", "BCD"), 0.5, 0.6)
    s.pts = {
        "r0": pt(0, 0), "r1": pt(1, 0), "g0": pt(0, -1), "g1": pt(1, -1), "d0": pt(0, 1), "d1": pt(1, 1),
        "R0": pt(-0.18, 0), "R1": pt(1.18, 0), "G0": pt(-0.18, -0.8), "G1": pt(1.18, -0.8),
        "D0": pt(-0.18, 0.8), "D1": pt(1.18, 0.8), "t1": pt(0.5, -0.42), "t2": pt(0.5, 0.4),
        "nr": pt(1.29, 0), "ng": pt(1.29, -0.8), "nd": pt(1.29, 0.8),
    }  # fmt: skip
    d = Dessin(s)
    for c in ("g", "d"):
        d.segment("r0", c + "0", "gris", tirets=False)
        d.segment(c + "0", c + "1", "gris", tirets=False)
        d.segment(c + "1", "r1", "gris", tirets=False)
    d.fond(("r0", "r1", "g1", "g0"), "bleu", 0.15)
    d.fond(("r0", "r1", "d1", "d0"), "gris", 0.2)
    d.segment("R0", "R1", "orange", 3, tirets=False)
    d.segment("G0", "G1", "bleu", 2, tirets=False)
    d.segment("D0", "D1", "bleu", 2, tirets=False)
    d.texte(s.proj("t1"), "P₁")
    d.texte(s.proj("t2"), "P₂")
    d.texte(s.proj("nr"), "Δ", "orange")
    d.texte(s.proj("ng"), "d₁", "bleu")
    d.texte(s.proj("nd"), "d₂", "bleu")
    return d.bloc(
        "The two slopes of a roof, seen from above: the planes P₁ and P₂ meet along the line Δ, the ridge, in orange. The line d₁ is drawn in the plane P₁ and the line d₂ in the plane P₂, both in blue."
        if en
        else "Les deux pans d'un toit, vus d'en haut : les plans P₁ et P₂ se coupent suivant la droite Δ, le faîtage, en orange. La droite d₁ est tracée dans le plan P₁ et la droite d₂ dans le plan P₂, en bleu."
    )


def pyramide():
    p = dict(S=(1.4, 1.7, 4.4), A=(3, 0, 0), B=(0, 0, 0), C=(0, 4.6, 0), D=(3, 4.6, 0))
    s = Solide(p, ("ABCD", "SAB", "SBC", "SCD", "SAD"), 0.45, 0.4)
    s.pts["M"] = comb((2 / 3, p["S"]), (1 / 3, p["A"]))
    s.pts["N"] = comb((2 / 3, p["S"]), (1 / 3, p["D"]))
    return s


def c05_pyramide(en=False):
    d = Dessin(pyramide())
    d.aretes()
    d.points("SABCD")
    d.points("M", "orange")
    return d.bloc(
        "A pyramid with apex S whose base ABCD is a parallelogram, drawn in perspective: [AD] is at the front, [BC] at the back. The hidden edges, from B, are dashed. The point M is on the edge [SA], close to S."
        if en
        else "Une pyramide de sommet S, dont la base ABCD est un parallélogramme, en perspective : [AD] est à l'avant, [BC] à l'arrière. Les arêtes cachées, issues de B, sont en tirets. Le point M est sur l'arête [SA], près de S."
    )


def c05_section(en=False):
    s = pyramide()
    S, A, B, D = (s.pts[k] for k in "SABD")
    for nom, dr in (("u", moins(A, D)), ("v", moins(A, B))):
        s.pts[nom + "0"], s.pts[nom + "1"] = comb((1, S), (0.45, dr)), comb((1, S), (-0.45, dr))
    d = Dessin(s)
    d.aretes("gris")
    d.fond("BCNM", "orange")
    for p, q in ("BC", "CN", "NM", "MB"):
        d.segment(p, q, "orange", 3)
    d.segment("u0", "u1", "bleu", 2, tirets=True)
    d.segment("v0", "v1", "bleu", 2, tirets=True)
    d.points("SABCDMN")
    return d.bloc(
        "The same pyramid. The cross-section BCNM, a trapezium, is orange: [MN] is parallel to [BC] and shorter. Two blue dashed lines pass through S, one parallel to (AD), the other parallel to (AB)."
        if en
        else "La même pyramide. La section BCNM, un trapèze, est orange : [MN] est parallèle à [BC] et plus court. Deux droites en tirets bleus passent par S, l'une parallèle à (AD), l'autre parallèle à (AB)."
    )


ENONCES = {"C01": [c01], "C02": [c02], "C03": [c03], "C04": [c04], "C05": [toit, c05_pyramide]}
CORRIGES = {
    "C01-guided": [c01_medianes, c01_petit],
    "C01-autonomous": [c01_medianes],
    "C02": [c02_para, c02_milieu],
    "C03": [c03_section],
    "C04": [c04_perce],
    "C05": [c05_section],
}


def attendus():
    """{fichier: [blocs]}."""
    sortie = {}
    for cle in ENONCES:
        for v in ("guided", "autonomous"):
            nom = f"{cle}-{v}"
            for d, figs in (("md", ENONCES[cle]), ("sol", CORRIGES.get(nom) or CORRIGES[cle])):
                sortie[f"{d}/{nom}"] = [f() for f in figs]
                sortie[f"{'en' if d == 'md' else 'sol-en'}/{nom}"] = [f(True) for f in figs]
    return sortie


MOTIF = re.compile(r"^( *)```figure\n.*?^ *```$", re.S | re.M)


def ecrire():
    for nom, blocs in attendus().items():
        f = DIR / f"{nom}.md"
        suite = iter(blocs)

        def remplace(m):
            return "\n".join(m[1] + ligne for ligne in next(suite).split("\n"))

        texte, k = MOTIF.subn(remplace, f.read_text())
        assert k == len(blocs), f"{nom} : {k} blocs, {len(blocs)} attendus"
        f.write_text(texte)


if __name__ == "__main__":
    if "--ecrire" in sys.argv:
        ecrire()
    else:
        for nom, blocs in attendus().items():
            print(f"== {nom}", *blocs, sep="\n")
