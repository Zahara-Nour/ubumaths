"""Écrit les 15 modèles neufs des objectifs « Plans et équations cartésiennes » (5 à 10), équations dans l'espace, Tle spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-tspe-equations-espace-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-tspe-equations-plans.py scripts/questions/tspe-objectifs-equations-plans
"""
import sys

from objectifs_equations_commun import (COULEUR, DROITE, F, N, NORMAL, OPTIONS, P, Q, REPERE, U, au_choix, case, case_equation, case_vecteur, choix, colineaires, dot, droite, eq, err, fr, groupe, lineaire, moins, par_point, plus, produits, pt, remplace, rep, reponse, valeur, variation, ve, vec, vides)
from objectifs_espace_commun import col

modele = groupe(sys.argv[1], NORMAL, ('T_SPE',))
LU = 'Dans une équation $ax+by+cz+d=0$, les coefficients de $x$, $y$ et $z$ sont les coordonnées d\'un vecteur normal.'

# --- Objectif 5 : donner un vecteur normal ------------------------------------------------------------------------------------
T5 = 'Donner un vecteur normal à un plan donné par une équation : cas %d'


def lire5(ecrite, plan, *erreurs):
    n = plan[:3]
    pas = [] if ecrite == eq(plan) else [f'L\'équation s\'écrit aussi ${eq(plan)}$.']
    absents = [x for x, k in zip('xyz', n) if not k]
    if absents:
        pas.append(' et '.join(f'${x}$' for x in absents) + (' est absent : son coefficient est $0$.' if len(absents) == 1 else ' sont absents : leurs coefficients sont $0$.'))
    return variation(REPERE + f'le plan ${P}$ d\'équation :\n\n$${ecrite}$$\n\nUn vecteur normal à ${P}$ est ${N}$ $?$.', [], [case_vecteur(n, *erreurs)],
                     [*pas, f'Les coefficients de $x$, $y$ et $z$ donnent ${COULEUR % ve(N, n)[1:-1]}$. Tout vecteur colinéaire non nul convient aussi.'], LU)


COTE = ('Terme de l\'autre côté', 'Mets d\'abord tous les termes du même côté : un terme qui change de côté change de signe.')
ABSENT = ('Variable absente', 'Une variable absente a pour coefficient $0$. La constante n\'est pas une coordonnée du vecteur normal.')
DESORDRE = ('Ordre des variables', 'Lis les coefficients dans l\'ordre $x$, $y$, $z$.')
V5A = [lire5('2x-3z+5=0', (2, 0, -3, 5), ((2, -3, 5), *ABSENT), ((2, 0, 3), 'Signe', 'Garde le signe du coefficient de $z$.')), lire5('x+4y=2z-3', (1, 4, -2, 3), ((1, 4, 2), *COTE)), lire5('z=3x-y+2', (3, -1, -1, 2), ((3, -1, 1), *COTE), ((3, -1, 2), 'Constante', 'La constante n\'est pas une coordonnée du vecteur normal.')),
       lire5('5y-z=4', (0, 5, -1, -4), ((5, -1, 4), *ABSENT), ((5, -1, 0), *DESORDRE)), lire5('3z-2x+y-6=0', (-2, 1, 3, -6), ((3, -2, 1), *DESORDRE)), lire5('4x+1=3y', (4, -3, 0, 1), ((4, 3, 0), *COTE), ((4, 1, 3), 'Constante', 'La constante n\'est pas une coordonnée du vecteur normal.'))]
modele('O5a-lire', T5 % 1, 'Une variable absente, des termes des deux côtés ou dans le désordre.', 'TSPE-565', V5A, vides(V5A), delay=60)


def coche5(plan, k, i):
    n = plan[:3]
    bons = [n, tuple(k * x for x in n)]
    dans = (n[1], -n[0], 0) if n[0] or n[1] else (1, 0, 0)
    faux = [(tuple(-x if j == i else x for j, x in enumerate(n)), 'Un signe changé', 'Compare avec les coefficients : une seule coordonnée a changé de signe.'), ((n[0], n[1], plan[3]), 'Constante', 'La constante n\'est pas une coordonnée d\'un vecteur normal.'),
            (dans, 'Vecteur du plan', 'Ce vecteur est orthogonal au vecteur normal : il dirige le plan.')]
    assert n[i] and not any(colineaires(n, w) for w, *_ in faux) and len({w for w, *_ in faux}) == 3
    return variation(REPERE + f'le plan ${P}$ d\'équation :\n\n$${eq(plan)}$$\n\nLes vecteurs normaux à ${P}$ sont :\n\n' + choix([f'${col(*map(fr, x))}$' for x in [*bons, *(w for w, *_ in faux)]], plusieurs=True), [],
                     [case('0;1', [err(str(j + 2), a, m) for j, (_, a, m) in enumerate(faux)])],
                     [f'Les coefficients de $x$, $y$ et $z$ donnent le vecteur normal ${COULEUR % col(*map(fr, n))}$.', f'Tout vecteur colinéaire non nul convient aussi : ${COULEUR % col(*map(fr, bons[1]))}={"-" if k == -1 else fr(k)}{col(*map(fr, n))}$.'], 'Un plan a une infinité de vecteurs normaux : ils sont tous colinéaires.')


V5B = [coche5(*x) for x in [((2, -1, 3, 4), -1, 0), ((1, 3, -2, 5), 2, 1), ((3, 2, -1, -4), -2, 2), ((1, -4, 2, 3), 3, 1), ((4, 2, -6, 1), F(1, 2), 0), ((-1, 5, 3, 2), -1, 2)]]
modele('O5b-cocher', T5 % 2, 'Cocher tous les vecteurs normaux.', 'TSPE-565', V5B, vides(V5B), delay=75)

# --- Objectifs 6 et 7 : équation d'un plan ------------------------------------------------------------------------------------------
FORME = 'Un plan de vecteur normal $\\vec{n}\\begin{pmatrix}a\\\\b\\\\c\\end{pmatrix}$ a une équation $ax+by+cz+d=0$. On trouve $d$ avec un point du plan.'
SUITE = f'\n\nUne équation cartésienne de ${P}$ est $?$.'


def erreurs6(n, a, *autres):
    p = par_point(n, a)
    e = [*autres, ((*n, dot(n, a)), 'Signe de la constante', 'Remplace $x$, $y$, $z$ par les coordonnées du point : le membre de gauche doit donner $0$.'), ((*n, 0), 'Constante oubliée', 'Vérifie que les coordonnées du point donnent bien $0$ : il manque la constante.')]
    if any(a):
        e.append((par_point(a, n), 'Point et vecteur échangés', 'Les coefficients de $x$, $y$ et $z$ sont les coordonnées du vecteur normal, pas celles du point.'))
    return case_equation(p, *e)


def calcul6(n, a, nom='A'):
    p = par_point(n, a)
    base = (*n, 0)
    return [f'${P}$ a une équation de la forme ${lineaire(n)}+d=0$.', f'${nom}$ est dans ${P}$ : ${remplace(base, a)}+d=0$, donc $d={fr(p[3])}$.', f'Une équation de ${P}$ est ${COULEUR % eq(p)}$. Toute équation proportionnelle convient aussi.']


def plan6(a, n):
    return variation(REPERE + f'le plan ${P}$ passant par {pt("A", a)} et de vecteur normal {ve(N, n)}.' + SUITE, [], [erreurs6(n, a)], calcul6(n, a), FORME)


T6 = 'Écrire une équation d\'un plan avec un vecteur normal : %s'
V6A = [plan6(*x) for x in [((1, 2, -1), (3, -1, 2)), ((0, -3, 2), (2, 1, 4)), ((4, 1, 3), (1, 0, -2)), ((-2, 5, 1), (-1, 3, 1)), ((3, -1, 0), (2, 5, -3)), ((1, -2, 4), (0, 3, -1))]]
modele('O6a-point-et-normal', T6 % 'cas 1', 'Un point et un vecteur normal donnés.', 'TSPE-367', V6A, vides(V6A), delay=90, options=OPTIONS)


def plan6d(a, u, n):
    assert dot(u, n) == 0
    return variation(REPERE + droite('d', a, u) + f'\n\nLe plan ${P}$ contient $d$ et a pour vecteur normal {ve(N, n)}.' + SUITE, [], [erreurs6(n, a, (par_point(u, a), 'Vecteur directeur pris pour normal', 'Le vecteur directeur de $d$ dirige le plan : il n\'est pas normal au plan.'))],
                     [f'$d$ est dans ${P}$ : le point de $d$ de paramètre $t=0$, {pt("A", a)}, est aussi dans ${P}$.', *calcul6(n, a)], f'Trouve un point de $d$ : il est aussi dans ${P}$.')


V6B = [plan6d(*x) for x in [((1, 0, 2), (1, 2, -1), (2, -1, 0)), ((3, -1, 1), (2, 1, 1), (1, -3, 1)), ((-2, 4, 1), (0, 1, 3), (2, -3, 1)), ((0, 5, -1), (-1, 1, 2), (3, 1, 1)), ((2, 1, -3), (3, 0, -1), (1, 2, 3)), ((4, -2, 0), (1, -1, 4), (4, 4, 0))]]
modele('O6b-droite-contenue', T6 % 'cas 2', 'Un vecteur normal et une droite contenue dans le plan.', 'TSPE-367', V6B, vides(V6B), level=2, delay=120, options=OPTIONS)


def guide6(a, n):
    s = dot(n, a)
    return variation(REPERE + f'le plan ${P}$ passant par {pt("A", a)} et de vecteur normal {ve(N, n)}.\n\nUne équation de ${P}$ est de la forme ${lineaire(n)}+d=0$.\n\nAvec les coordonnées de $A$ : ${lineaire(n)}=?$.\n\nDonc $d=?$.' + SUITE, [],
                     [reponse(fr(s), (fr(sum(abs(x * y) for x, y in zip(n, a))), 'Signes oubliés', 'Garde le signe de chaque coordonnée.')), reponse(fr(-s), (fr(s), 'Signe', 'Le membre de gauche doit valoir $0$ : $d$ est l\'opposé de la valeur trouvée.')), erreurs6(n, a)],
                     [f'${remplace((*n, 0), a)}={COULEUR % fr(s)}$.', f'${fr(s)}+d=0$, donc $d={COULEUR % fr(-s)}$.', f'Une équation de ${P}$ est ${COULEUR % eq(par_point(n, a))}$.'], 'Les coordonnées de $A$ vérifient l\'équation du plan : elles donnent $d$.')


V6E = [guide6(*x) for x in [((2, 1, -1), (1, 3, 2)), ((-1, 0, 4), (2, -5, 1)), ((3, -2, 1), (1, 1, -4)), ((0, 2, -3), (4, -1, 2))]]
modele('O6e-guide', T6 % 'pas à pas', 'Guidé : la constante d avec les coordonnées du point.', 'TSPE-367', V6E, vides(V6E), delay=120, options=OPTIONS)

T7 = 'Écrire une équation d\'un plan sans vecteur normal donné : %s'


def parallele(a, plan):
    n = plan[:3]
    return variation(REPERE + f'le point {pt("A", a)} et le plan ${Q}$ d\'équation ${eq(plan)}$.\n\n${P}$ est le plan passant par $A$ et parallèle à ${Q}$.' + SUITE, [], [erreurs6(n, a, (plan, 'Équation de l\'autre plan', 'Ce plan ne passe pas par $A$ : change la constante.'))],
                     [f'Deux plans parallèles ont les mêmes vecteurs normaux. ${Q}$ donne {ve(N, n)}.', *calcul6(n, a)], 'Quels vecteurs normaux deux plans parallèles ont-ils ?')


V7A = [parallele(*x) for x in [((1, -1, 2), (2, 1, -3, 5)), ((3, 0, -2), (1, -4, 1, 2)), ((-1, 2, 1), (3, 0, 2, -4)), ((2, 3, -1), (-1, 2, 5, 1)), ((0, 4, 1), (2, -1, 3, -6)), ((-2, 1, 3), (1, 5, 0, 3))]]
modele('O7a-plan-parallele', T7 % 'cas 1', 'Plan parallèle à un plan donné par une équation.', 'TSPE-367', V7A, vides(V7A), delay=90, options=OPTIONS)


def orthogonal(a, b, u):
    return variation(REPERE + f'le point {pt("A", a)} et {droite("d", b, u)}\n\n${P}$ est le plan passant par $A$ et orthogonal à $d$.' + SUITE, [], [erreurs6(u, a, (par_point(u, b), 'Point de la droite', 'Le plan passe par $A$ : c\'est ce point qui donne la constante.'), *([(par_point(b, a), 'Point lu au lieu du vecteur', 'Le vecteur directeur de $d$ se lit sur les coefficients de $t$.')] if any(b) else []))],
                     [f'Un vecteur directeur de $d$ est normal à ${P}$ : {ve(U, u)}.', *calcul6(u, a)], 'Quel vecteur de la droite est normal à un plan orthogonal à cette droite ?')


V7B = [orthogonal(*x) for x in [((2, 1, 0), (1, -3, 4), (3, -1, 2)), ((-1, 3, 2), (0, 5, 1), (1, 2, -4)), ((4, 0, -1), (2, 1, 3), (-2, 3, 1)), ((1, 1, -2), (-4, 0, 2), (5, 0, -1)), ((0, -2, 3), (3, 1, -1), (1, -3, 2)), ((3, 2, 1), (1, 4, 0), (0, 2, -3))]]
modele('O7b-orthogonal-a-une-droite', T7 % 'cas 2', 'Plan orthogonal à une droite donnée par une représentation paramétrique.', 'TSPE-367', V7B, vides(V7B), delay=120, options=OPTIONS)


def milieu(a, b):
    return tuple((F(x) + y) / 2 for x, y in zip(a, b))


def mediateur(a, b):
    n, i = moins(b, a), milieu(a, b)
    return variation(REPERE + f'les points {pt("A", a)} et {pt("B", b)}.\n\n${P}$ est le plan médiateur du segment $[AB]$.' + SUITE, [], [erreurs6(n, i, (par_point(n, a), 'Plan passant par A', 'Le plan médiateur passe par le milieu du segment, pas par $A$.'), (par_point(n, b), 'Plan passant par B', 'Le plan médiateur passe par le milieu du segment, pas par $B$.'))],
                     [f'Le plan médiateur passe par le milieu $I$ de $[AB]$ et il est orthogonal à $(AB)$ : {pt("I", i)} et {ve(vec("AB"), n)}.', *calcul6(n, i, 'I')], 'Par quel point de $[AB]$ passe ce plan ? Quel vecteur lui est normal ?')


V7C = [mediateur(*x) for x in [((1, 2, 0), (3, 0, 4)), ((-1, 3, 2), (3, 1, 0)), ((2, -2, 1), (0, 4, 3)), ((0, 1, -3), (4, 3, 1)), ((5, 0, 2), (1, 2, -4)), ((-2, -1, 1), (2, 5, 3))]]
modele('O7c-plan-mediateur', T7 % 'cas 3', 'Plan médiateur d\'un segment.', 'TSPE-367', V7C, vides(V7C), level=2, delay=150, options=OPTIONS)


def guide7(enonce, n, m, nom, pas, faux_n):
    s = dot(n, m)
    return variation(REPERE + enonce + f'\n\nUn vecteur normal à ${P}$ est ${N}$ $?$.\n\nUn point de ${P}$ est ${nom}(?\\,;\\,?\\,;\\,?)$' + (', le milieu de $[AB]$.' if nom == 'I' else ', donné par l\'énoncé.') + SUITE, [],
                     [case_vecteur(n, *faux_n), *(reponse(str(x), (str(2 * x), 'Moitié oubliée', 'La coordonnée du milieu est la moitié de la somme.')) if x and nom == 'I' else reponse(str(x), (str(x + 1) if x == 0 else str(-x), 'Coordonnée à revoir', 'Vérifie cette coordonnée dans l\'énoncé.')) for x in m), erreurs6(n, m)],
                     [pas, *calcul6(n, m, nom)], 'Il faut un vecteur normal et un point du plan. Le point donne la constante.')


def g7p(a, plan):
    return guide7(f'le point {pt("A", a)} et le plan ${Q}$ d\'équation ${eq(plan)}$.\n\n${P}$ est le plan passant par $A$ et parallèle à ${Q}$.', plan[:3], a, 'A', f'${P}$ et ${Q}$ ont les mêmes vecteurs normaux : ${COULEUR % ve(N, plan[:3])[1:-1]}$.', [(a, 'Point pris pour le vecteur', 'Le vecteur normal se lit sur l\'équation de l\'autre plan.')])


def g7o(a, b, u):
    return guide7(f'le point {pt("A", a)} et {droite("d", b, u)}\n\n${P}$ est le plan passant par $A$ et orthogonal à $d$.', u, a, 'A', f'Un vecteur directeur de $d$ est normal à ${P}$ : ${COULEUR % ve(N, u)[1:-1]}$.', [(b, 'Point lu au lieu du vecteur', 'Le vecteur directeur de $d$ se lit sur les coefficients de $t$.')])


def g7m(a, b):
    i = milieu(a, b)
    return guide7(f'les points {pt("A", a)} et {pt("B", b)}.\n\n${P}$ est le plan médiateur du segment $[AB]$.', moins(b, a), i, 'I', f'${vec("AB")}$ est normal à ${P}$ : ${COULEUR % ve(N, moins(b, a))[1:-1]}$. Le milieu est ${COULEUR % pt("I", i)[1:-1]}$.', [(tuple(x + y for x, y in zip(a, b)), 'Somme au lieu de la différence', f'Les coordonnées de ${vec("AB")}$ sont des différences.')])


V7E = [g7m((1, 0, 3), (3, 4, 1)), g7p((2, -1, 1), (1, 3, -2, 4)), g7o((1, 2, -1), (3, 0, 4), (2, -1, 3)), g7m((-1, 2, 0), (3, 0, 2))]
modele('O7e-guide', T7 % 'pas à pas', 'Guidé : un vecteur normal, un point du plan, puis l\'équation.', 'TSPE-367', V7E, vides(V7E), level=2, delay=180, options=OPTIONS)

# --- Objectif 8 : point d'un plan ou non ----------------------------------------------------------------------------------------------
T8 = 'Dire si un point appartient à un plan donné par une équation%s'
TEST8 = 'Un point est dans le plan quand ses coordonnées vérifient l\'équation.'


def coche8(plan, bons, faux):
    """`faux` : (point, nom, message)."""
    assert all(valeur(plan, m) == 0 for m in bons) and all(valeur(plan, m) for m, *_ in faux)
    tous = [*bons, *(m for m, *_ in faux)]
    return variation(REPERE + f'le plan ${P}$ d\'équation :\n\n$${eq(plan)}$$\n\nLes points de ${P}$ sont :\n\n' + choix([pt('', m) for m in tous], plusieurs=True), [],
                     [case('0;1', [err(str(i + 2), a, m) for i, (_, a, m) in enumerate(faux)])],
                     ['On remplace $x$, $y$ et $z$ par les coordonnées de chaque point.', *[f'{pt("", m)} : ${remplace(plan, m)}={fr(valeur(plan, m))}$.' for m in tous], f'Les points de ${P}$ sont ${COULEUR % pt("", bons[0])[1:-1]}$ et ${COULEUR % pt("", bons[1])[1:-1]}$.'], TEST8)


CONSTANTE = ('Constante oubliée', 'Avec la constante, le membre de gauche ne vaut pas $0$.')
NORMAL8 = ('Vecteur normal', 'Ce sont les coordonnées d\'un vecteur normal, pas d\'un point du plan.')
SIGNE8 = ('Signe', 'Refais le calcul en gardant les signes : le membre de gauche ne vaut pas $0$.')
V8 = [coche8((2, -1, 3, -4), [(1, 1, 1), (3, 2, 0)], [((1, 2, 0), *CONSTANTE), ((2, -1, 3), *NORMAL8), ((1, 1, -1), *SIGNE8)]), coche8((1, 2, -1, 3), [(0, -1, 1), (-1, 0, 2)], [((1, 1, 3), *CONSTANTE), ((1, 2, -1), *NORMAL8), ((0, 1, 1), *SIGNE8)]),
      coche8((3, 1, -2, 1), [(1, 0, 2), (0, 3, 2)], [((1, 1, 2), *CONSTANTE), ((3, 1, -2), *NORMAL8), ((-1, 0, 2), *SIGNE8)]), coche8((1, -3, 2, 5), [(1, 2, 0), (0, 1, -1)], [((1, 1, 1), *CONSTANTE), ((1, -3, 2), *NORMAL8), ((1, -2, 0), *SIGNE8)]),
      coche8((4, 0, -1, -2), [(1, 5, 2), (0, 3, -2)], [((1, 0, 4), *CONSTANTE), ((4, 0, -1), *NORMAL8), ((0, 1, 2), *SIGNE8)]), coche8((-1, 2, 4, -6), [(0, 1, 1), (2, 0, 2)], [((2, 1, 0), *CONSTANTE), ((-1, 2, 4), *NORMAL8), ((-2, 0, 2), *SIGNE8)])]
modele('O8a-cocher', T8 % '', 'Cocher les points du plan.', 'TSPE-368', V8, vides(V8), delay=120)
O8 = ['$M$ seulement', '$K$ seulement', '$M$ et $K$', 'aucun des deux']


def guide8(plan, m, k):
    x, y = valeur(plan, m), valeur(plan, k)
    j = 2 if x == y == 0 else 0 if x == 0 else 1 if y == 0 else 3
    d = plan[3]

    def c(p, v):
        return reponse(fr(v), (fr(v - d), 'Constante oubliée', 'N\'oublie pas la constante de l\'équation.'), (fr(valeur((*(abs(a) for a in plan[:3]), d), p)), 'Signes oubliés', 'Garde le signe de chaque coefficient.'))
    return variation(REPERE + f'le plan ${P}$ d\'équation ${eq(plan)}$ et les points {pt("M", m)} et {pt("K", k)}.\n\nAvec les coordonnées de $M$ : ${eq(plan)[:-2]}=?$.\n\nAvec les coordonnées de $K$ : ${eq(plan)[:-2]}=?$.\n\nLe plan ${P}$ contient :\n\n' + choix(O8, melanger=False), [],
                     [c(m, x), c(k, y), case(str(j), [err(str(i), 'Test mal lu', 'Un point est dans le plan quand le calcul donne $0$.') for i in range(4) if i != j])],
                     [f'Pour $M$ : ${remplace(plan, m)}={COULEUR % fr(x)}$.', f'Pour $K$ : ${remplace(plan, k)}={COULEUR % fr(y)}$.', f'Un point est dans le plan quand on trouve $0$ : ${P}$ contient **{O8[j].replace("$M$ et $K$", "les deux points")}**.' if j == 2 else f'Un point est dans le plan quand on trouve $0$ : ${P}$ contient {O8[j]}.' if j < 2 else f'Un point est dans le plan quand on trouve $0$ : ${P}$ ne contient aucun des deux.'], TEST8)


V8E = [guide8((2, 1, -1, 3), (1, -2, 3), (0, 1, 2)), guide8((1, -2, 3, -5), (1, 1, 1), (4, 1, 1)), guide8((3, -1, 2, -4), (1, 1, 1), (2, 0, -1)), guide8((1, 4, -2, 1), (2, 1, 3), (1, -1, 0))]
modele('O8e-guide', T8 % ' : pas à pas', 'Guidé : la valeur du membre de gauche pour deux points.', 'TSPE-368', V8E, vides(V8E), delay=120)

# --- Objectif 9 : reconnaître un ensemble de points -----------------------------------------------------------------------------------------
T9 = 'Reconnaître l\'ensemble des points décrit par une équation : cas %d'
O9 = ['un plan', 'une droite', 'un point']


def nature(ecrite, j, raison):
    m = {0: ('Un plan', 'Compte les conditions indépendantes : il y en a plus d\'une.'), 1: ('Une droite', 'Dans l\'espace, une seule équation du premier degré décrit un plan, même s\'il manque une lettre.' if j == 0 else 'Les trois coordonnées sont fixées.'), 2: ('Un point', 'Au moins une coordonnée peut encore varier.')}
    return au_choix(REPERE + f'l\'ensemble des points $M(x\\,;\\,y\\,;\\,z)$ tels que :\n\n$${ecrite}$$\n\nCet ensemble est :', O9, j, m, [], [raison, f'Cet ensemble est **{O9[j]}**.'], 'Combien de coordonnées peut-on choisir librement ?')


def sys2(*l):
    return '\\begin{cases}' + '\\\\'.join(l) + '\\end{cases}'


V9A = [nature('2x-y+3=0', 0, 'C\'est une équation $ax+by+cz+d=0$ avec $c=0$ : le vecteur normal est $\\begin{pmatrix}2\\\\-1\\\\0\\end{pmatrix}$.'), nature(rep((1, 0, 2), (2, -1, 3)), 1, 'C\'est une représentation paramétrique : un point et un vecteur directeur.'), nature('y=2x+1', 0, 'Dans l\'espace, $z$ est libre. L\'équation s\'écrit $2x-y+1=0$ : le vecteur normal est $\\begin{pmatrix}2\\\\-1\\\\0\\end{pmatrix}$.'),
       nature(sys2('x=2', 'y=-1'), 1, 'Deux coordonnées sont fixées et $z$ est libre : c\'est une droite dirigée par $\\vec{k}$.'), nature(sys2('x=1', 'y=4', 'z=-2'), 2, 'Les trois coordonnées sont fixées.'), nature('x+y+z=0', 0, 'C\'est une équation $ax+by+cz+d=0$ avec $d=0$ : le plan passe par l\'origine.'), nature('z=x-3y+5', 0, 'L\'équation s\'écrit $x-3y-z+5=0$ : le vecteur normal est $\\begin{pmatrix}1\\\\-3\\\\-1\\end{pmatrix}$.')]
modele('O9a-nature', T9 % 1, 'Un plan, une droite ou un point ; des équations où une lettre manque.', 'TSPE-368', V9A, vides(V9A), delay=60)
O9B = ['un plan parallèle au plan $(xOy)$', 'un plan parallèle au plan $(xOz)$', 'un plan parallèle au plan $(yOz)$', 'une droite']


def repere9(ecrite, x, k):
    j = {'z': 0, 'y': 1, 'x': 2}[x]
    m = {i: ('Mauvais plan du repère', f'Tous les points ont la même coordonnée ${x}$ : cherche le plan du repère où ${x}$ vaut toujours $0$.') for i in range(3)}
    m[3] = ('Une droite', 'Une seule coordonnée est fixée : les deux autres varient librement.')
    return au_choix(REPERE + f'l\'ensemble des points $M(x\\,;\\,y\\,;\\,z)$ tels que :\n\n$${ecrite}$$\n\nCet ensemble est :', O9B, j, m, [], [*([f'L\'équation s\'écrit ${x}={fr(k)}$.'] if ecrite != f'{x}={fr(k)}' else []), f'La coordonnée ${x}$ est fixée et les deux autres varient librement. Le plan du repère d\'équation ${x}=0$ est ${["(xOy)", "(xOz)", "(yOz)"][j]}$.', f'Cet ensemble est **{O9B[j].split(" $")[0]}** ${["(xOy)", "(xOz)", "(yOz)"][j]}$.'], 'Quelle coordonnée est fixée ? Dans quel plan du repère cette coordonnée vaut-elle toujours $0$ ?')


V9B = [repere9('z=3', 'z', 3), repere9('x=-2', 'x', -2), repere9('y=5', 'y', 5), repere9('2z+8=0', 'z', -4), repere9('3x-6=0', 'x', 2), repere9('4-y=0', 'y', 4)]
modele('O9b-plan-du-repere', T9 % 2, 'Plan parallèle à un plan du repère.', 'TSPE-368', V9B, vides(V9B), delay=60)

# --- Objectif 10 : choisir la démarche -------------------------------------------------------------------------------------------------------
T10 = 'Choisir la démarche pour représenter une droite ou un plan : cas %d'
E_ = '\\mathcal{E}'
O10 = [f'un vecteur directeur de ${E_}$ lu dans l\'énoncé', f'un vecteur directeur de ${E_}$ formé avec deux points', f'un vecteur normal à ${E_}$ lu dans l\'énoncé', f'un vecteur normal à ${E_}$ formé avec deux points']


def demarche10(donnees, objet, j, raison):
    est_droite = j < 2
    m = {}
    for i in range(4):
        if (i < 2) != est_droite:
            m[i] = ('Mauvais type de vecteur', 'Une droite se représente avec un vecteur directeur.' if est_droite else 'Une équation de plan s\'écrit avec un vecteur normal.')
        else:
            m[i] = ('Mauvaise origine du vecteur', 'Ce vecteur est déjà donné par l\'énoncé : il n\'y a rien à calculer.' if j % 2 == 0 else 'Ce vecteur n\'est pas donné : il se calcule avec deux points.')
    but = 'écrire une représentation paramétrique' if est_droite else 'écrire une équation cartésienne'
    return au_choix(REPERE + donnees + f'\n\n${E_}$ est {objet}. Pour en {but}, on prend un point de ${E_}$ et :', O10, j, m, [], [raison, f'On prend donc **{O10[j].replace(f" de ${E_}$", "").replace(f" à ${E_}$", "")}**.'], 'Une droite se représente avec un vecteur directeur, un plan avec un vecteur normal. Ce vecteur est-il déjà dans l\'énoncé ?')


A, B, C = (1, 0, 2), (3, -1, 4), (0, 5, 1)
V10A = [demarche10(f'les points {pt("A", A)} et {pt("B", B)}.', 'la droite $(AB)$', 1, f'${vec("AB")}$ dirige la droite $(AB)$ : on calcule ses coordonnées.'), demarche10(f'le point {pt("A", A)} et {droite("d", C, (2, 1, -3))}', 'la droite passant par $A$ et parallèle à $d$', 0, 'Les coefficients de $t$ donnent un vecteur directeur de $d$, donc aussi de sa parallèle.'),
        demarche10(f'le point {pt("A", A)} et le plan ${Q}$ d\'équation $2x-y+4z+1=0$.', f'la droite passant par $A$ et orthogonale à ${Q}$', 0, f'Les coefficients de l\'équation donnent un vecteur normal à ${Q}$ : il dirige toute droite orthogonale à ${Q}$.'), demarche10(f'les points {pt("A", A)}, {pt("B", B)} et {pt("C", C)}.', 'la droite passant par $C$ et parallèle à $(AB)$', 1, f'${vec("AB")}$ dirige $(AB)$, donc aussi sa parallèle : on calcule ses coordonnées.')]
modele('O10a-droite', T10 % 1, 'Une droite à représenter.', 'TSPE-365', V10A, vides(V10A), delay=60, noeud=DROITE)
V10B = [demarche10(f'les points {pt("A", A)} et {pt("B", B)}.', 'le plan médiateur de $[AB]$', 3, f'${vec("AB")}$ est normal au plan médiateur : on calcule ses coordonnées.'), demarche10(f'le point {pt("A", A)} et {droite("d", C, (2, 1, -3))}', 'le plan passant par $A$ et orthogonal à $d$', 2, 'Les coefficients de $t$ donnent un vecteur directeur de $d$ : il est normal à tout plan orthogonal à $d$.'),
        demarche10(f'le point {pt("A", A)} et le plan ${Q}$ d\'équation $2x-y+4z+1=0$.', f'le plan passant par $A$ et parallèle à ${Q}$', 2, f'Les coefficients de l\'équation donnent un vecteur normal à ${Q}$, donc aussi à tout plan parallèle.'), demarche10(f'les points {pt("A", A)}, {pt("B", B)} et {pt("C", C)}.', 'le plan passant par $C$ et orthogonal à la droite $(AB)$', 3, f'${vec("AB")}$ dirige $(AB)$, donc il est normal au plan : on calcule ses coordonnées.')]
modele('O10b-plan', T10 % 2, 'Un plan à représenter.', 'TSPE-367', V10B, vides(V10B), delay=60)
