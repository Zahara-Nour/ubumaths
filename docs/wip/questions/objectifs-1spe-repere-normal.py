"""Écrit les 13 modèles neufs des objectifs « Vecteur normal et équations de droites » (1 à 6), géométrie repérée, 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-geometrie-reperee-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-repere-normal.py scripts/questions/1spe-objectifs-repere-normal
"""
import sys

from objectifs_repere_commun import COULEUR, D, F, N, NORMAL, OPTIONS, REPERE, U, au_choix, case, case_droite, case_normal, choix, cocher, col, det, dot, entiers, eq, err, erreurs_constante, fin, fr, groupe, moins, par_point, plus, produits, pt, reponse, tourne, valeur, variation, ve, vec, vides

m = groupe(sys.argv[1], NORMAL)
N1, N2 = '\\vec{n}_1', '\\vec{n}_2'
DIRECTEUR = ('Vecteur directeur', 'Ce vecteur dirige la droite : un vecteur normal lui est orthogonal.')
TOUS = 'Tout vecteur colinéaire non nul convient aussi.'

# --- Objectif 1 : donner un vecteur normal ----------------------------------------------------------------------------------
T1 = 'Donner un vecteur normal à une droite : cas %d'
H1 = 'Dans une équation $ax+by+c=0$, les coefficients de $x$ et de $y$ sont les coordonnées d\'un vecteur normal.'


def lire1(ecrite, d, *erreurs):
    n = d[:2]
    pas = [f'On écrit l\'équation sous la forme $ax+by+c=0$ : ${eq(d)}$.'] if ecrite != eq(d) else []
    pas += [f'${"y" if not n[1] else "x"}$ est absent : son coefficient est $0$.'] if not all(n) else []
    return variation(REPERE + f'la droite $d$ d\'équation :\n\n$${ecrite}$$\n\nUn vecteur normal à $d$ est ${N}$ $?$.', [], [case_normal(n, *erreurs, (tourne(n), *DIRECTEUR))],
                     [*pas, f'Les coefficients de $x$ et de $y$ donnent ${COULEUR % (N + col(n))}$. {TOUS}'], H1)


ABSENT = ('Variable absente', 'Une variable absente a pour coefficient $0$ ; la constante n\'est pas une coordonnée du vecteur normal.')
COTE = ('Termes des deux côtés', 'Rassemble d\'abord tous les termes du même côté : un terme qui change de côté change de signe.')
V1A = [lire1('2x-5=0', (2, 0, -5), ((2, -5), *ABSENT)), lire1('3x=2y-1', (3, -2, 1), ((3, 2), *COTE)), lire1('3y+6=0', (0, 3, 6), ((3, 6), *ABSENT)),
       lire1('y-4x+2=0', (-4, 1, 2), ((1, -4), 'Ordre des termes', 'La première coordonnée est le coefficient de $x$, même s\'il est écrit en second.')),
       lire1('x=3y+4', (1, -3, -4), ((1, 3), *COTE)), lire1('5+2y=7x', (-7, 2, 5), ((7, 2), *COTE), ((5, 2), 'Constante', 'La constante n\'est pas une coordonnée du vecteur normal.'))]
m('O1a-cartesienne', T1 % 1, 'Équation cartésienne : une variable absente, des termes des deux côtés ou dans le désordre.', '1SPE-417', V1A, vides(V1A), delay=60, options=OPTIONS)


def pente(k, p):
    k, p = F(k), F(p)
    return 'y=' + ('' if k == 1 else '-' if k == -1 else fr(k)) + 'x' + ('' if not p else ('-' if p < 0 else '+') + fr(abs(p)))


def reduite1(k, p):
    d = (F(k), -1, F(p))
    n = d[:2]
    return variation(REPERE + f'la droite $d$ d\'équation réduite :\n\n$${pente(k, p)}$$\n\nUn vecteur normal à $d$ est ${N}$ $?$.', [],
                     [case_normal(n, ((k, 1), 'Signe', 'Rassemble tous les termes du même côté : un terme qui change de côté change de signe.'), ((1, k), *DIRECTEUR), ((k, p), 'Ordonnée à l\'origine', 'L\'ordonnée à l\'origine n\'est pas une coordonnée du vecteur normal.'))],
                     [f'On écrit l\'équation sous la forme $ax+by+c=0$ : ${eq(d)}$.', f'Les coefficients de $x$ et de $y$ donnent ${COULEUR % (N + col(n))}$. {TOUS}'], 'Commence par rassembler tous les termes du même côté du signe égal.')


V1B = [reduite1(*x) for x in [(2, 3), (-3, 1), (F(1, 2), -4), (1, 5), (F(-2, 3), 2), (4, -1)]]
m('O1b-reduite', T1 % 2, 'Équation réduite.', '1SPE-417', V1B, vides(V1B), delay=60, options=OPTIONS)


def cocher1(a, b, c, k):
    n = (a, b)
    opts = [n, (k * a, k * b), (-b, a), (a, -b), (a, c)]
    assert not det(n, opts[1]) and all(det(n, v) for v in opts[2:]) and len(set(opts)) == 5
    return cocher(REPERE + f'la droite $d$ d\'équation :\n\n$${eq((a, b, c))}$$\n\nLes vecteurs normaux à $d$ sont :', [f'${col(v)}$' for v in opts],
                  [DIRECTEUR, ('Un signe changé', 'Compare avec les coefficients : une seule coordonnée a changé de signe.'), ('Constante', 'La constante n\'est pas une coordonnée d\'un vecteur normal.')], [],
                  [f'Les coefficients de $x$ et de $y$ donnent le vecteur normal ${COULEUR % col(n)}$.', f'Tout vecteur colinéaire non nul convient aussi : ${COULEUR % col(opts[1])}={"-" if k == -1 else k}{col(n)}$.', f'${col(opts[2])}$ est un vecteur directeur de $d$.'], 'Une droite a une infinité de vecteurs normaux : ils sont tous colinéaires.')


V1C = [cocher1(*x) for x in [(2, -3, 5, -1), (4, 1, 2, 2), (-1, 2, 3, 3), (3, 5, -1, -2), (1, -4, 2, -1), (5, 2, -3, -2)]]
m('O1c-cocher', T1 % 3, 'Cocher tous les vecteurs normaux, vecteurs directeurs parmi les choix.', '1SPE-417', V1C, vides(V1C), delay=75)

# --- Objectif 2 : deux droites perpendiculaires ou non ------------------------------------------------------------------------
T2 = 'Dire si deux droites données par leurs équations sont perpendiculaires : '
O2 = ['perpendiculaires', 'parallèles', 'sécantes, mais pas perpendiculaires']
M2 = {0: ('Perpendiculaires', 'Calcule le produit scalaire de deux vecteurs normaux : il n\'est pas nul.'), 1: ('Parallèles', 'Les vecteurs normaux ne sont pas colinéaires.'), 2: ('Sécantes seulement', 'Compare à nouveau les vecteurs normaux : ils sont orthogonaux ou colinéaires.')}


def nature2(p, q):
    return 1 if not det(p, q) else 0 if not dot(p[:2], q[:2]) else 2


def pas2(p, q):
    u, v, j = p[:2], q[:2], nature2(p, q)
    x = dot(u, v)
    r = [f'Vecteurs normaux : {ve(N1, u)} et {ve(N2, v)}.']
    if j == 1:
        i = 0 if u[0] else 1
        k = F(v[i]) / F(u[i])
        r.append(f'${N2}={"" if k == 1 else "-" if k == -1 else fr(k)}{N1}$ : ils sont colinéaires.')
    else:
        r.append(f'${N1}\\cdot{N2}={produits(u, v)}={fr(x)}$.' + (' Ils ne sont ni orthogonaux, ni colinéaires.' if j == 2 else ' Ils sont orthogonaux.'))
    return [*r, f'Les droites sont **{O2[j]}**.']


def droites2(p, q, ep=None, eq_=None):
    return au_choix(REPERE + f'deux droites distinctes $d_1$ et $d_2$ d\'équations :\n\n$$d_1 : {ep or eq(p)}$$\n\n$$d_2 : {eq_ or eq(q)}$$\n\nCes droites sont :', O2, nature2(p, q), M2, [], pas2(p, q), 'Compare un vecteur normal à chaque droite : orthogonaux, colinéaires, ou ni l\'un ni l\'autre ?')


def guide2(p, q):
    u, v, j = p[:2], q[:2], nature2(p, q)
    e = lambda w, c: reponse(str(w[1]), (str(-w[1]), 'Signe', 'Garde le signe du coefficient de $y$.'), (str(c), 'Constante', 'La constante n\'est pas une coordonnée du vecteur normal.'))
    x = dot(u, v)
    return variation(REPERE + f'deux droites distinctes $d_1$ et $d_2$ d\'équations :\n\n$$d_1 : {eq(p)}$$\n\n$$d_2 : {eq(q)}$$\n\nDes vecteurs normaux sont ${N1}{col((u[0], "?"))}$ et ${N2}{col((v[0], "?"))}$.\n\n${N1}\\cdot{N2}=?$\n\nCes droites sont :\n\n' + choix(O2, melanger=False), [],
                     [e(u, p[2]), e(v, q[2]), reponse(fr(x), (fr(F(u[0]) * v[0] - F(u[1]) * v[1]), 'Signe', 'On ajoute le produit des abscisses et celui des ordonnées.'), (fr(det(u, v)), 'Déterminant', 'C\'est le calcul qui teste si deux vecteurs sont colinéaires, pas le produit scalaire.')),
                      case(str(j), [err(str(i), *z) for i, z in M2.items() if i != j])], pas2(p, q), 'Produit scalaire nul : droites perpendiculaires. Vecteurs normaux colinéaires : droites parallèles.')


V2E = [guide2(*x) for x in [((2, 3, -1), (3, -2, 4)), ((1, -2, 5), (3, 1, 2)), ((4, 1, 3), (-1, 4, 2)), ((2, -1, 3), (-4, 2, 5))]]
m('O2e-guide', T2 + 'pas à pas', 'Les deux vecteurs normaux, leur produit scalaire, la conclusion.', '1SPE-327', V2E, vides(V2E), delay=120, options=OPTIONS)
V2A = [droites2(*x) for x in [((2, -5, 1), (5, 2, -3)), ((1, 3, -2), (-2, -6, 5)), ((3, 2, 4), (3, -2, 1)), ((4, -6, 1), (3, 2, 0)), ((2, 1, -7), (1, 2, 3)), ((-3, 6, 2), (1, -2, 4)), ((1, 0, -4), (0, 2, 3))]]
m('O2a-cartesiennes', T2 + 'cas 1', 'Deux équations cartésiennes.', '1SPE-327', V2A, vides(V2A), delay=75)


def r2(k, p):
    return (F(k), -1, F(p))


V2B = [droites2(p, q, a, b) for p, q, a, b in [(r2(2, 1), r2(F(-1, 2), 3), pente(2, 1), pente(F(-1, 2), 3)), (r2(3, -2), r2(-3, 1), pente(3, -2), pente(-3, 1)), (r2(-2, 5), (2, 1, 3), pente(-2, 5), None), (r2(4, 0), r2(F(1, 4), 2), pente(4, 0), pente(F(1, 4), 2)), (r2(F(2, 3), 1), (3, 2, -5), pente(F(2, 3), 1), None), (r2(1, 4), r2(-1, 2), pente(1, 4), pente(-1, 2)), (r2(5, 3), r2(5, -1), pente(5, 3), pente(5, -1))]]
m('O2b-reduites', T2 + 'cas 2', 'Deux équations réduites, ou une réduite et une cartésienne.', '1SPE-327', V2B, vides(V2B), delay=90)

# --- Objectif 3 : un point et un vecteur normal ----------------------------------------------------------------------------------


def eq3(a, n):
    d = par_point(n, a)
    return variation(REPERE + f'la droite $d$ passant par {pt("A", a)} et de vecteur normal {ve(N, n)}.\n\nUne équation cartésienne de $d$ est $?$.', [],
                     [case_droite(d, *erreurs_constante(n, a), (par_point(tourne(n), a), 'Vecteur directeur', 'Tu as pris le vecteur donné pour un vecteur directeur : il est normal à la droite.'), ((*a, d[2]), 'Point et vecteur échangés', 'Les coefficients de $x$ et de $y$ sont les coordonnées du vecteur normal, pas celles du point.'))],
                     [f'${N}$ est normal à $d$ : ses coordonnées sont les coefficients de $x$ et de $y$.', *fin('d', n, a, 'A')], 'Quelles sont les coordonnées du vecteur normal dans une équation $ax+by+c=0$ ?')


V3 = [eq3(*x) for x in [((2, 1), (3, -4)), ((-1, 3), (2, 5)), ((4, -2), (0, 3)), ((-3, -2), (1, -2)), ((5, 2), (4, 0)), ((3, -4), (-2, 3))]]
m('O3a-point-et-normal', 'Écrire une équation d\'une droite avec un point et un vecteur normal', 'Point et vecteur normal donnés, parfois une coordonnée nulle.', '1SPE-330', V3, vides(V3), delay=90, options=OPTIONS)

# --- Objectif 4 : perpendiculaire passant par un point ------------------------------------------------------------------------------
T4 = 'Écrire une équation de la perpendiculaire à une droite passant par un point : cas %d'


def erreurs4(n, a):
    """n : normal à la droite cherchée."""
    return [(par_point(tourne(n), a), 'Parallèle', 'Tu as écrit une droite parallèle à la droite donnée, pas une perpendiculaire.'), (par_point((n[0], -n[1]), a), 'Un signe oublié', 'Vérifie que les deux vecteurs normaux sont orthogonaux : leur produit scalaire doit être nul.'), *erreurs_constante(n, a)]


def perp4(d, a, ecrite=None):
    n = entiers(d[:2])
    u = tourne(n)
    pas = [f'L\'équation de $d$ s\'écrit aussi ${eq(d)}$.'] if ecrite else []
    return variation(REPERE + f'la droite $d$ d\'équation ${ecrite or eq(d)}$ et le point {pt("A", a)}.\n\n${D}$ est la droite perpendiculaire à $d$ passant par $A$. Une équation de ${D}$ est $?$.', [], [case_droite(par_point(u, a), *erreurs4(u, a))],
                     [*pas, f'{ve(N, n)} est normal à $d$, donc {ve(U, u)} dirige $d$ : ${N}\\cdot{U}={produits(n, u)}=0$.', f'${D}$ est perpendiculaire à $d$ : ${U}$ est normal à ${D}$.', *fin(D, u, a, 'A')], f'Un vecteur directeur de $d$ est normal à ${D}$.')


V4A = [perp4(*x) for x in [((2, 3, -1), (1, 4)), ((1, -4, 2), (3, -1)), ((5, 2, 0), (-2, 1)), ((-3, 1, 4), (2, 5)), ((1, 0, -3), (4, 2)), ((4, -3, 1), (-1, -2))]]
m('O4a-cartesienne', T4 % 1, 'Droite donnée par une équation cartésienne.', '1SPE-330', V4A, vides(V4A), delay=120, options=OPTIONS)
V4B = [perp4(r2(k, p), a, pente(k, p)) for k, p, a in [(2, 1, (3, 4)), (-3, 2, (1, -2)), (F(1, 2), 3, (2, 5)), (1, -4, (-3, 1)), (F(-2, 3), 1, (4, -1)), (5, 0, (-2, 3))]]
m('O4b-reduite', T4 % 2, 'Droite donnée par une équation réduite.', '1SPE-330', V4B, vides(V4B), level=2, delay=120, options=OPTIONS)


def perp4c(a, b, c):
    n = moins(b, a)
    return variation(REPERE + f'les points {pt("A", a)}, {pt("B", b)} et {pt("C", c)}.\n\n${D}$ est la droite perpendiculaire à $(AB)$ passant par $C$. Une équation de ${D}$ est $?$.', [],
                     [case_droite(par_point(n, c), (par_point(n, a), 'Mauvais point', 'Ta droite passe par $A$ : elle doit passer par $C$.'), *erreurs4(n, c))],
                     [f'${D}$ est perpendiculaire à $(AB)$ : {ve(vec("AB"), n)} est normal à ${D}$.', *fin(D, n, c, 'C')], 'Quel vecteur, formé avec deux des points, est normal à la droite cherchée ?')


V4C = [perp4c(*x) for x in [((1, 2), (4, 1), (2, 5)), ((-1, 3), (1, 6), (4, 0)), ((0, -2), (5, 1), (-1, 2)), ((3, 1), (1, 5), (-2, -1)), ((2, -3), (2, 1), (4, 3)), ((-4, 0), (-1, -2), (1, 4))]]
m('O4c-deux-points', T4 % 3, 'Droite donnée par deux points.', '1SPE-330', V4C, vides(V4C), delay=120, options=OPTIONS)

# --- Objectif 5 : médiatrice ou hauteur --------------------------------------------------------------------------------------------------
T5 = 'Écrire une équation d\'une médiatrice ou d\'une hauteur : cas %d'


def med5(a, b, ensemble=False):
    n, i = moins(b, a), tuple(F(x + y) / 2 for x, y in zip(a, b))
    q = (f'$\\mathcal{{E}}$ est l\'ensemble des points $M$ tels que $MA=MB$. Une équation de $\\mathcal{{E}}$ est $?$.' if ensemble else f'${D}$ est la médiatrice du segment $[AB]$. Une équation de ${D}$ est $?$.')
    nom = '\\mathcal{E}' if ensemble else D
    pas = [f'$\\mathcal{{E}}$ est la médiatrice du segment $[AB]$.'] if ensemble else []
    return variation(REPERE + f'les points {pt("A", a)} et {pt("B", b)}.\n\n{q}', [],
                     [case_droite(par_point(n, i), (par_point(n, a), 'Droite passant par A', 'La droite cherchée passe par le milieu du segment, pas par $A$.'), (par_point(n, b), 'Droite passant par B', 'La droite cherchée passe par le milieu du segment, pas par $B$.'), (par_point(tourne(n), a), 'La droite (AB)', 'C\'est la droite qui porte le segment : la médiatrice lui est perpendiculaire.'), *erreurs_constante(n, i))],
                     [*pas, f'La médiatrice de $[AB]$ passe par le milieu {pt("I", i)} et elle a pour vecteur normal {ve(vec("AB"), n)}.', *fin(nom, n, i, 'I')], 'Par quel point de $[AB]$ passe cette droite ? Quel vecteur lui est normal ?')


V5A = [med5(*x) for x in [((1, 2), (5, 4)), ((-1, 3), (3, -1), True), ((0, -2), (4, 6)), ((2, 5), (-4, 1), True), ((-3, -1), (1, 5)), ((3, 0), (5, -6), True)]]
m('O5a-mediatrice', T5 % 1, 'Médiatrice d\'un segment, ou ensemble des points à égale distance de deux points.', '1SPE-330', V5A, vides(V5A), delay=150, options=OPTIONS)


def haut5(pts, s):
    p, q = [x for x in 'ABC' if x != s]
    P = dict(zip('ABC', pts))
    n, i = moins(P[q], P[p]), tuple(F(x + y) / 2 for x, y in zip(P[p], P[q]))
    return variation(REPERE + f'le triangle $ABC$ avec {pt("A", P["A"])}, {pt("B", P["B"])} et {pt("C", P["C"])}.\n\n${D}$ est la hauteur issue de ${s}$. Une équation de ${D}$ est $?$.', [],
                     [case_droite(par_point(n, P[s]), (par_point(n, i), 'Médiatrice', 'C\'est la médiatrice du côté : la hauteur passe par le sommet opposé.'), (par_point(tourne(n), P[p]), 'Le côté', 'C\'est la droite qui porte le côté : la hauteur lui est perpendiculaire.'), (par_point(moins(P[p], P[s]), P[s]), 'Mauvais côté', 'La hauteur est perpendiculaire au côté opposé au sommet, pas à un côté qui part de ce sommet.'), (par_point(tourne(n), P[s]), 'Parallèle au côté', 'Ta droite est parallèle au côté opposé : la hauteur lui est perpendiculaire.'), *erreurs_constante(n, P[s]))],
                     [f'La hauteur issue de ${s}$ passe par ${s}$ et elle est perpendiculaire à $({p}{q})$ : {ve(vec(p + q), n)} est normal à ${D}$.', *fin(D, n, P[s], s)], f'Quel côté du triangle est perpendiculaire à la hauteur issue de ${s}$ ?')


V5B = [haut5(*x) for x in [(((1, 5), (-2, 1), (4, 3)), 'A'), (((0, 1), (5, 2), (2, 6)), 'B'), (((-3, 2), (3, -1), (1, 4)), 'C'), (((2, -4), (-1, 3), (5, 1)), 'A'), (((-2, -1), (1, 4), (4, 0)), 'B'), (((3, 3), (-1, 5), (0, -2)), 'C')]]
m('O5b-hauteur', T5 % 2, 'Hauteur d\'un triangle, sans figure.', '1SPE-330', V5B, vides(V5B), delay=150, options=OPTIONS)

# --- Objectif 6 : choisir un point et un vecteur normal -------------------------------------------------------------------------------------
AB, BC = f'${vec("AB")}$', f'${vec("BC")}$'
O6 = [f'{AB} et le point $A$', f'{AB} et le point $C$', f'{AB} et le milieu de $[AB]$', f'{BC} et le point $A$']
M6 = {0: ('AB et A', 'Relis l\'énoncé : par quel point passe cette droite, et à quoi est-elle perpendiculaire ?'), 1: ('AB et C', 'Relis l\'énoncé : par quel point passe cette droite, et à quoi est-elle perpendiculaire ?'), 2: ('AB et le milieu', 'Seule la médiatrice passe à coup sûr par le milieu du segment.'), 3: ('BC et A', 'Relis l\'énoncé : à quelle droite celle-ci est-elle perpendiculaire ?')}
V6 = [au_choix(f'Dans un repère orthonormé, on connaît les coordonnées des sommets d\'un triangle $ABC$. On cherche une équation de {quoi}.\n\nLe vecteur normal et le point à utiliser sont :', O6, j, M6, [], [pourquoi, f'On utilise donc **{O6[j]}**.'], 'Fais un dessin à main levée. Par quel point passe la droite ? À quoi est-elle perpendiculaire ?')
      for quoi, j, pourquoi in [('la médiatrice du segment $[AB]$', 2, 'La médiatrice de $[AB]$ passe par le milieu de $[AB]$ et elle est perpendiculaire à $(AB)$.'),
                                ('la hauteur issue de $C$', 1, 'La hauteur issue de $C$ passe par $C$ et elle est perpendiculaire à $(AB)$.'),
                                ('la tangente en $A$ au cercle de centre $B$ passant par $A$', 0, 'La tangente en $A$ passe par $A$ et elle est perpendiculaire au rayon $[AB]$.'),
                                ('la hauteur issue de $A$', 3, 'La hauteur issue de $A$ passe par $A$ et elle est perpendiculaire à $(BC)$.'),
                                ('la perpendiculaire à $(AB)$ passant par $C$', 1, 'Cette droite passe par $C$ et elle est perpendiculaire à $(AB)$.'),
                                ('l\'ensemble des points $M$ tels que $MA=MB$', 2, 'Cet ensemble est la médiatrice de $[AB]$ : elle passe par le milieu de $[AB]$ et elle est perpendiculaire à $(AB)$.'),
                                ('la tangente en $A$ au cercle de diamètre $[AB]$', 0, 'Cette tangente passe par $A$ et elle est perpendiculaire au diamètre $[AB]$.')]]
m('O6a-choisir', 'Choisir un point et un vecteur normal pour écrire une équation de droite', 'Médiatrice, hauteur, perpendiculaire ou tangente.', '1SPE-330', V6, vides(V6), delay=60)
