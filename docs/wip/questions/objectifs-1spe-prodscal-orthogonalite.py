"""Écrit les 11 modèles neufs des objectifs « Orthogonalité » (13 à 17), 1re spé.

Paquets validés par David le 2026-12-29 : docs/archive/wip/objectifs-1spe-produit-scalaire-progress.md, « Étape 2 ».

Usage : python3 docs/wip/questions/objectifs-1spe-prodscal-orthogonalite.py scripts/questions/1spe-objectifs-produit-scalaire-orthogonalite
"""
import sys

from objectifs_1spe_prodscal_commun import (COULEUR, F, PROPRIETES, Plan, U, UV, V, co, dot, e, fr, groupe, liste, moins, norme, oui_non, poly, produits, ps, racine, reponse, var, variation, vec, vides)
from objectifs_tspe_suites_ranger import ranger

modele = groupe(sys.argv[1], PROPRIETES)
BASE = 'Dans une base orthonormée, on considère '
REP = 'Dans un repère orthonormé, on considère les points '
NUL = 'Deux vecteurs sont orthogonaux quand leur produit scalaire est nul, et seulement dans ce cas.'

# --- Objectif 13 : deux vecteurs orthogonaux ou non --------------------------------------------------------------------------
T13 = 'Dire si deux vecteurs du plan sont orthogonaux : cas %d'
O13 = ['orthogonaux', 'non orthogonaux']
S13 = f'Donc ${U}$ et ${V}$ sont'


def erreurs(u, v):
    return [(fr(u[0] * v[0] - u[1] * v[1]), 'Produits soustraits', 'Les deux produits s\'ajoutent.'), (fr(u[0] * v[1] - u[1] * v[0]), 'Déterminant', 'Tu as calculé le déterminant, qui sert à la colinéarité.'),
            (fr(-dot(u, v)), 'Signe', 'Vérifie les signes de chaque produit.')]


def coord13(u, v):
    u, v = tuple(map(F, u)), tuple(map(F, v))
    x = dot(u, v)
    return oui_non(f'{BASE}{co(U, u)} et {co(V, v)}.\n\n${UV}=?$', [reponse(fr(x), *erreurs(u, v))], S13, O13, 0 if x == 0 else 1, [f'${UV}={produits(u, v)}={COULEUR % fr(x)}$.'],
                   'Calcule le produit scalaire, puis regarde s\'il est nul.', NUL)


V13A = [coord13(*x) for x in [((6, -4), (2, 3)), ((5, 2), (-2, 4)), ((-3, 7), (7, 3)), ((4, -1), (3, 11)), ((8, 6), (-3, 4)), ((F(1, 2), 3), (12, -2)), ((2, 5), (5, 2))]]
modele('O13a-coordonnees', T13 % 1, 'Avec des coordonnées.', '1SPE-415', V13A, vides(V13A), delay=60)


def normes13(a, b, c2, s):
    """‖u‖ = a, ‖v‖ = b, ‖u + s v‖² = c2."""
    x = F(s * (c2 - a * a - b * b), 2)
    somme, sg = norme(f'{U}{"+" if s == 1 else "-"}{V}'), '+' if s == 1 else '-'
    return oui_non(f'${norme(U)}={a}$, ${norme(V)}={b}$ et ${somme}={racine(c2)}$.\n\n${UV}=?$',
                   [reponse(fr(x), (fr(2 * x), 'Moitié oubliée', 'Le double produit donne deux fois le produit scalaire : divise par $2$.'), (fr(-x), 'Signe', 'Vérifie le signe du double produit.'), (fr(a * b), 'Produit des normes', 'Le produit des normes ne donne le produit scalaire que pour des vecteurs de même sens.'))],
                   S13, O13, 0 if x == 0 else 1, [f'On développe : ${somme}^2={norme(U)}^2{sg}2\\,{UV}+{norme(V)}^2$.', f'${c2}={a}^2{sg}2\\,{UV}+{b}^2$, donc ${UV}={COULEUR % fr(x)}$.'],
                   f'Développe ${somme}^2$ pour trouver le produit scalaire.', NUL)


V13B = [normes13(*x) for x in [(3, 4, 25, 1), (4, 5, 36, 1), (2, 3, 13, -1), (6, 3, 49, -1), (5, 12, 169, -1), (2, 4, 20, 1), (3, 5, 30, 1)]]
modele('O13b-normes', T13 % 2, 'Sans repère, avec des normes.', '1SPE-311', V13B, vides(V13B), level=2, delay=100)

# --- Objectif 14 : coordonnée inconnue ------------------------------------------------------------------------------------------
T14 = 'Trouver une coordonnée pour que deux vecteurs du plan soient orthogonaux : cas %d'
H14 = 'Écris le produit scalaire en fonction de $m$ : il doit être nul.'


def m_tex(a, b):
    """« a m + b » ; a, b entiers."""
    a, b = int(a), int(b)
    t = '' if a == 0 else ('' if a == 1 else '-' if a == -1 else str(a)) + 'm'
    return (t + (f'+{b}' if b > 0 else str(b) if b else '')) if t else str(b)


def facteur(x, debut=False):
    t = m_tex(*x)
    return f'({t})' if (x[0] and x[1]) or (t[0] == '-' and not debut) else t


def solution(a, b):
    return [(fr(F(b, a)), 'Signe', 'Vérifie le signe quand tu isoles $m$.'), (fr(F(-a, b)), 'Division inversée', 'Vérifie par quel nombre tu divises pour isoler $m$.')]


def inconnue(u, v):
    a, b = sum(p[0] * q[1] + p[1] * q[0] for p, q in zip(u, v)), sum(p[1] * q[1] for p, q in zip(u, v))
    assert a and b and all(p[0] * q[0] == 0 for p, q in zip(u, v))
    col = lambda w: f'\\begin{{pmatrix}}{m_tex(*w[0])}\\\\{m_tex(*w[1])}\\end{{pmatrix}}'
    s = F(-b, a)
    prod = f'{facteur(u[0], True)}\\times {facteur(v[0])}+{facteur(u[1])}\\times {facteur(v[1])}'
    return variation(f'{BASE}${U}{col(u)}$ et ${V}{col(v)}$, où $m$ est un réel.\n\n${U}$ et ${V}$ sont orthogonaux pour $m=?$.', [], [reponse(fr(s), *solution(a, b))],
                     [f'${UV}={prod}={m_tex(a, b)}$.', f'${U}$ et ${V}$ sont orthogonaux quand ${m_tex(a, b)}=0$, soit $m={COULEUR % fr(s)}$.'], H14)


V14A = [inconnue(*x) for x in [(((0, 3), (1, 0)), ((0, 4), (0, -6))), (((0, -2), (0, 5)), ((1, 0), (0, 4))), (((1, 0), (0, 7)), ((0, 3), (0, 2))), (((0, 6), (0, -1)), ((0, 2), (1, 5))), (((1, -1), (0, 4)), ((0, 2), (0, -3)))]]
modele('O14a-un-seul-vecteur', T14 % 1, 'L\'inconnue est dans un seul vecteur.', '1SPE-415', V14A, vides(V14A), delay=75)
V14B = [inconnue(*x) for x in [(((1, 0), (0, 2)), ((0, 3), (1, 5))), (((1, -1), (0, 4)), ((0, 2), (1, 0))), (((1, 0), (0, -1)), ((0, 4), (1, 6))), (((2, 0), (0, 3)), ((0, 1), (1, -5))), (((1, 3), (0, 1)), ((0, 2), (-1, 0)))]]
modele('O14b-deux-vecteurs', T14 % 2, 'L\'inconnue est dans les deux vecteurs.', '1SPE-415', V14B, vides(V14B), level=2, delay=100)


def rectangle(sommet, s, p, q, rang):
    """ABC rectangle en `sommet` ; la coordonnée `rang` du dernier des deux autres points est m."""
    n1, n2 = [n for n in 'ABC' if n != sommet]
    u, v = moins(p, s), moins(q, s)
    autre = 1 - rang
    assert u[rang]
    m = F(s[rang]) - u[autre] * v[autre] / u[rang]
    xs = {sommet: s, n1: p}
    ecrit = {n: f'${n}({fr(x[0])}\\,;{fr(x[1])})$' for n, x in xs.items()}
    cq = [fr(q[0]), fr(q[1])]
    cq[rang] = 'm'
    ecrit[n2] = f'${n2}({cq[0]}\\,;{cq[1]})$'
    mm = m_tex(1, -s[rang])
    cv = [fr(v[0]), fr(v[1])]
    cv[rang] = mm
    a, b = vec(sommet + n1), vec(sommet + n2)
    aff = m_tex(u[rang], u[autre] * v[autre] - u[rang] * s[rang])
    return variation(f'{REP}{ecrit["A"]}, {ecrit["B"]} et {ecrit["C"]}, où $m$ est un réel.\n\nLe triangle $ABC$ est rectangle en ${sommet}$ pour $m=?$.', [],
                     [reponse(fr(m), (fr(m - s[rang]), 'Coordonnée du sommet oubliée', f'Calcule bien les coordonnées des vecteurs qui partent de ${sommet}$.'), (fr(2 * F(s[rang]) - m), 'Signe', 'Vérifie le signe quand tu isoles $m$.'))],
                     [f'{co(a, u)} et ${b}\\begin{{pmatrix}}{cv[0]}\\\\{cv[1]}\\end{{pmatrix}}$.', f'${a}\\cdot{b}={aff}$.', f'L\'angle en ${sommet}$ est droit quand ${aff}=0$, soit $m={COULEUR % fr(m)}$.'],
                     'L\'angle droit est au sommet indiqué : quels sont les deux vecteurs qui partent de ce point ?')


V14C = [rectangle(*x) for x in [('A', (1, 2), (3, 5), (4, 0), 1), ('B', (2, 1), (-1, 3), (0, 5), 0), ('A', (-1, 3), (1, 4), (2, 0), 1), ('B', (3, -2), (1, 1), (0, 2), 0), ('C', (2, 3), (4, 2), (3, 0), 1)]]
modele('O14c-coordonnees-d-un-point', T14 % 3, 'L\'inconnue est dans les coordonnées d\'un point.', '1SPE-415', V14C, vides(V14C), level=2, delay=120)

# --- Objectif 15 : droites perpendiculaires --------------------------------------------------------------------------------------
T15 = 'Dire si deux droites sont perpendiculaires avec un produit scalaire : cas %d'
O15 = ['perpendiculaires', 'non perpendiculaires']
M15 = 'Deux droites sont perpendiculaires quand le produit scalaire de leurs vecteurs directeurs est nul, et seulement dans ce cas.'


def coord15(a, b, c, d):
    u, v = moins(b, a), moins(d, c)
    x = dot(u, v)
    return oui_non(f'{REP}{liste({"A": a, "B": b, "C": c, "D": d})}.\n\n${ps("AB", "CD")}=?$', [reponse(fr(x), *erreurs(u, v))], 'Donc les droites $(AB)$ et $(CD)$ sont', O15, 0 if x == 0 else 1,
                   [f'{co(vec("AB"), u)} et {co(vec("CD"), v)}.', f'${ps("AB", "CD")}={produits(u, v)}={COULEUR % fr(x)}$.'], 'Calcule les coordonnées d\'un vecteur directeur de chaque droite.', M15)


V15A = [coord15(*x) for x in [((1, 2), (4, 4), (0, 5), (2, 2)), ((0, 1), (5, 3), (2, 4), (4, 0)), ((-2, 3), (2, 1), (1, -1), (3, 3)), ((3, 0), (-1, 1), (2, 2), (3, 5)), ((-1, -2), (2, 4), (5, 1), (1, 3)), ((2, 5), (4, -1), (0, 0), (5, 2))]]
modele('O15a-quatre-points', T15 % 1, 'Avec les coordonnées de quatre points.', '1SPE-318', V15A, vides(V15A), delay=90)
CARRE = lambda *pts: Plan(('AB', 'AD'), ((4, 0), (0, 4)), points=pts)
RECT = lambda *pts: Plan(('AB', 'AD'), ((5, 0), (0, 2.6)), egaux=False, points=pts)
RECT2 = lambda *pts: Plan(('AB', 'AD'), ((5, 0), (0, 2.5)), egaux=False, points=pts)
I, J, K = ('I', 'AB'), ('J', 'BC'), ('K', 'CD')


def figure15(plan, donnees, description, pq, rs, variables, conditions=()):
    p = {k: x for k, x in plan.ps(pq, rs).items() if x}
    juste = poly(p)
    nul = not p or 'nul' in conditions
    faux = [(e(poly({k: -x for k, x in p.items()})), 'Signe', 'Vérifie le sens de chaque vecteur.')] if not nul else [(e('a^2'), 'Développement', 'Décompose chaque vecteur avec deux côtés perpendiculaires, puis développe.')]
    return oui_non(f'{donnees}\n\n{plan.bloc(description, pq, rs)}\n\n${ps(pq, rs)}=?$', [reponse(e(juste), *faux)], f'Donc les droites $({pq})$ et $({rs})$ sont', O15, 0 if nul else 1, plan.developper(pq, rs),
                   'Décompose les deux vecteurs avec la relation de Chasles, en suivant les côtés, puis développe.', M15, variables)


A = [var('a', '2|4|6|8')]
AB = lambda a, b: [var('a', str(a)), var('b', str(b))]
DC = '$ABCD$ est un carré de côté ${{a}}$'
DR = '$ABCD$ est un rectangle tel que $AB={{a}}$ et $AD={{b}}$'
V15B = [
    figure15(CARRE(I, J), DC + ', $I$ est le milieu de $[AB]$ et $J$ celui de $[BC]$.', 'Carré ABCD, I milieu de AB, J milieu de BC, segments AJ et DI.', 'AJ', 'DI', A),
    figure15(CARRE(J), DC + ' et $J$ est le milieu de $[BC]$.', 'Carré ABCD, J milieu de BC, segments AJ et DB.', 'AJ', 'DB', A),
    figure15(CARRE(J, K), DC + ', $J$ est le milieu de $[BC]$ et $K$ celui de $[CD]$.', 'Carré ABCD, J milieu de BC, K milieu de CD, segments AJ et BK.', 'AJ', 'BK', A),
    figure15(RECT2(K), DR + ', et $K$ est le milieu de $[CD]$.', 'Rectangle ABCD, K milieu de CD, segments AK et BK.', 'AK', 'BK', AB(8, 4), ('nul',)),
    figure15(RECT(K), DR + ', et $K$ est le milieu de $[CD]$.', 'Rectangle ABCD, K milieu de CD, segments AK et BK.', 'AK', 'BK', AB(6, 4)),
    figure15(RECT(), DR + '.', 'Rectangle ABCD et ses diagonales.', 'AC', 'BD', AB(6, 3)),
]
JA = [{'a': '2'}, {'a': '6'}]
modele('O15b-figure-sans-repere', T15 % 2, 'Dans une figure sans repère, avec la relation de Chasles.', '1SPE-318', V15B, [JA, JA, JA, [{'a': '8', 'b': '4'}], [{'a': '6', 'b': '4'}], [{'a': '6', 'b': '3'}]], level=2, delay=150)

# --- Objectif 16 : triangle rectangle, et en quel sommet ----------------------------------------------------------------------------
T16 = 'Dire si un triangle est rectangle avec des produits scalaires : %s'
O16 = ['rectangle en $A$', 'rectangle en $B$', 'rectangle en $C$', 'non rectangle']
PAIRES = {'A': ('AB', 'AC'), 'B': ('BA', 'BC'), 'C': ('CA', 'CB')}


def trois(points):
    q = dict(zip('ABC', points))
    r = {}
    for s, (x, y) in PAIRES.items():
        u, v = moins(q[x[1]], q[x[0]]), moins(q[y[1]], q[y[0]])
        r[s] = (u, v, dot(u, v))
    zeros = [i for i, s in enumerate('ABC') if r[s][2] == 0]
    assert len(zeros) <= 1
    return q, r, zeros[0] if zeros else 3


def lignes16(r):
    return [f'${ps(*PAIRES[s])}={produits(u, v)}={COULEUR % fr(x)}$.' for s, (u, v, x) in r.items()]


def fin16(j):
    return 'Aucun de ces produits scalaires n\'est nul.' if j == 3 else f'L\'angle en ${"ABC"[j]}$ est droit.'


def triangle16(*points):
    q, r, j = trois(points)
    m = {i: ('Mauvais sommet', f'Calcule le produit scalaire des deux vecteurs qui partent de ${"ABC"[i]}$ : il n\'est pas nul.') for i in range(3)}
    m[3] = ('Angle droit non vu', 'Calcule les trois produits scalaires, un par sommet : l\'un d\'eux est nul.')
    from objectifs_1spe_prodscal_commun import au_choix
    return au_choix(f'{REP}{liste(q)}.\n\nLe triangle $ABC$ est :', O16, j, m, [], [*lignes16(r), fin16(j), f'Le triangle $ABC$ est **{O16[j]}**.'], 'Un sommet à la fois : calcule le produit scalaire des deux vecteurs qui partent de ce point.')


V16A = [triangle16(*x) for x in [((1, 1), (3, 2), (0, 3)), ((0, 4), (1, 1), (7, 3)), ((-1, 2), (4, 1), (0, -1)), ((-2, 0), (3, 1), (1, 4)), ((2, -1), (5, 5), (0, 0)), ((0, 0), (4, 1), (1, 5)), ((-3, 1), (1, 3), (2, 1))]]
modele('O16a-sommets', T16 % 'cas 1', 'Coordonnées des trois sommets ; mêmes quatre choix.', '1SPE-318', V16A, vides(V16A), level=2, delay=150)


def guide16(*points):
    q, r, j = trois(points)
    return oui_non(f'{REP}{liste(q)}.\n\n' + '\n\n'.join(f'${ps(*PAIRES[s])}=?$' for s in 'ABC'), [reponse(fr(x), *erreurs(u, v)) for u, v, x in r.values()], 'Donc le triangle $ABC$ est', O16, j, [*lignes16(r), fin16(j)],
                   'Calcule les coordonnées des vecteurs, puis cherche un produit scalaire nul : ses deux vecteurs partent du sommet de l\'angle droit.', 'Relis tes trois résultats : l\'angle droit est au sommet dont le produit scalaire est nul, s\'il y en a un.')


V16E = [guide16(*x) for x in [((0, 1), (2, 4), (3, -1)), ((1, 5), (2, 2), (5, 3)), ((-1, 0), (3, 2), (1, 5)), ((4, 0), (0, 2), (1, -1))]]
modele('O16e-guide', T16 % 'pas à pas', 'Guidé : un produit scalaire par sommet, puis la conclusion.', '1SPE-318', V16E, vides(V16E), delay=150)

# --- Objectif 17 : ranger une démonstration ------------------------------------------------------------------------------------------
T17 = 'Ranger la démonstration d\'une orthogonalité dans le plan : cas %d'


def demo_coord(a, b, c, d):
    u, v = moins(b, a), moins(d, c)
    assert dot(u, v) == 0
    return (f'{REP}{liste({"A": a, "B": b, "C": c, "D": d})}. On veut démontrer que les droites $(AB)$ et $(CD)$ sont perpendiculaires. Remets les étapes dans l\'ordre.', [
        f'On calcule les coordonnées des vecteurs : {co(vec("AB"), u)} et {co(vec("CD"), v)}.', f'On calcule le produit scalaire avec ces coordonnées : ${produits(u, v)}$.', f'Ce calcul donne zéro : ${ps("AB", "CD")}=0$.',
        'Le produit scalaire est nul, donc les deux vecteurs sont orthogonaux.', 'Ces vecteurs dirigent $(AB)$ et $(CD)$ : les droites sont perpendiculaires.'])


ranger(modele, 'O17a-coordonnees', T17 % 1, 'Droites perpendiculaires, avec des coordonnées.', '1SPE-318', 'Commence par ce qu\'il faut pour calculer un produit scalaire, et finis par la phrase qui conclut.',
       ['Pour un produit scalaire en coordonnées, il faut d\'abord les coordonnées des deux vecteurs.', 'Il est nul : les vecteurs sont orthogonaux, puis les droites sont perpendiculaires.'],
       [demo_coord((1, 2), (4, 4), (0, 5), (2, 2)), demo_coord((-2, 3), (2, 1), (1, -1), (3, 3)), demo_coord((0, -1), (5, 1), (3, 4), (5, -1))], level=2, delay=100)

v = vec
D2 = '\\dfrac{1}{2}'


def demo_chasles(donnees, pq, rs, chasles, remplace, developpe, egalite):
    return (f'{donnees} On veut démontrer que les droites $({pq})$ et $({rs})$ sont perpendiculaires. Remets les étapes dans l\'ordre.', [
        f'Relation de Chasles : {chasles}.', f'On écrit tout avec ${v("AB")}$ et ${v("AD")}$ : {remplace}.', f'On développe, avec ${ps("AB", "AD")}=0$ : ${ps(pq, rs)}={developpe}$.' if 'losange' not in donnees else f'On développe : ${ps(pq, rs)}={developpe}$.',
        f'Or {egalite}, donc ${ps(pq, rs)}=0$.', f'Les vecteurs sont orthogonaux : $({pq})$ et $({rs})$ sont perpendiculaires.'])


ranger(modele, 'O17b-relation-de-chasles', T17 % 2, 'Droites perpendiculaires, avec la relation de Chasles.', '1SPE-318', 'Commence par la relation de Chasles et finis par la phrase qui conclut.',
       ['On décompose les deux vecteurs, on les écrit avec deux côtés de la figure, puis on développe.', 'Le produit scalaire est nul : les droites sont perpendiculaires.'],
       [demo_chasles('$ABCD$ est un carré, $I$ est le milieu de $[AB]$ et $J$ celui de $[BC]$.', 'AJ', 'DI', f'${v("AJ")}={v("AB")}+{v("BJ")}$ et ${v("DI")}={v("DA")}+{v("AI")}$', f'${v("AJ")}={v("AB")}+{D2}{v("AD")}$ et ${v("DI")}=-{v("AD")}+{D2}{v("AB")}$', f'{D2}AB^2-{D2}AD^2', '$AB=AD$'),
        demo_chasles('$ABCD$ est un losange.', 'AC', 'BD', f'${v("AC")}={v("AB")}+{v("BC")}$ et ${v("BD")}={v("BA")}+{v("AD")}$', f'${v("AC")}={v("AB")}+{v("AD")}$ et ${v("BD")}=-{v("AB")}+{v("AD")}$', 'AD^2-AB^2', '$AB=AD$'),
        demo_chasles('$ABCD$ est un rectangle tel que $AB=2AD$, et $K$ est le milieu de $[CD]$.', 'AK', 'BK', f'${v("AK")}={v("AD")}+{v("DK")}$ et ${v("BK")}={v("BC")}+{v("CK")}$', f'${v("AK")}={v("AD")}+{D2}{v("AB")}$ et ${v("BK")}={v("AD")}-{D2}{v("AB")}$', 'AD^2-\\dfrac{1}{4}AB^2', '$AB=2AD$')], level=3, delay=150)
