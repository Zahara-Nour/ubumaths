"""Écrit les 9 modèles neufs du groupe « Points alignés, droites parallèles ou sécantes » (objectifs 20 à 24).

Usage : python3 docs/wip/questions/objectifs-2de-droites/g5.py scripts/questions/2de-objectifs-droites-positions
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], INTER, N)
XY = [var('xa', '-5..5'), var('ya', '-5..5')]
A, B = point('A', '{{xa}}', '{{ya}}'), point('B', E('xa+u'), E('ya+v'))

# --- Objectif 20 : points alignés -----------------------------------------------------------------------------
def aligner(k1, k2, variables, conditions):
    def p(x, y):
        return f'xa+({x})', f'ya+({y})'
    justes = [p(f'{k1}*u', f'{k1}*v'), p(f'{k2}*u', f'{k2}*v')]
    faux = [(*p('2*u', '2*v+1'), ('Presque aligné', 'Ce point est tout près de la droite, mais pas dessus : vérifie par le calcul.')),
            (*p('v', 'u'), ('Coordonnées échangées', 'Le déplacement à partir de A est échangé : horizontal et vertical ne jouent pas le même rôle.')),
            (*p('u', '-v'), ('Mauvais sens', 'La droite qui passe par A et ce point monte quand (AB) descend, ou l\'inverse.'))]
    options = [f'$({E(x)}\\,;\\,{E(y)})$' for x, y in justes + [f[:2] for f in faux]]
    return cocher(f'Dans un repère, on considère les points ${A}$ et ${B}$.\n\nCoche les coordonnées de tous les points alignés avec $A$ et $B$.', options, [f[2] for f in faux], [*XY, *variables],
                  [f'La pente de $(AB)$ est $\\dfrac{{ {{{{v}}}} }}{{ {{{{u}}}} }}={E("v/u")}$.', f'Pour $({E(justes[0][0])}\\,;\\,{E(justes[0][1])})$ et $({E(justes[1][0])}\\,;\\,{E(justes[1][1])})$, la pente calculée à partir de $A$ est aussi ${E("v/u")}$ : ces points sont alignés avec $A$ et $B$.',
                   'Pour les trois autres points, on trouve une pente différente.'], 'Compare la pente de $(AB)$ à celle de la droite qui passe par $A$ et le point proposé. Tu peux aussi utiliser une équation de $(AB)$ ou des vecteurs.', conditions + ['abs(u) != abs(v)'] + neq(*justes, *[f[:2] for f in faux]))


modele('O20a-cocher-points-alignes', 'Dire si trois points sont alignés', 'Coordonnées seules, méthode au choix.', '2-317',
       [aligner(-1, 3, [var('u', '1'), var('v', '2..4;±')], []), aligner(-1, 2, [var('u', '2..4'), var('v', '1..5;±')], ['gcd(u,abs(v)) == 1'])],
       [{'xa': 2, 'ya': -1, 'u': 1, 'v': 3}, {'xa': -3, 'ya': 4, 'u': 3, 'v': -2}], noeud=COLIN, delay=90)

# --- Objectif 21 : parallèles, sécantes, confondues -----------------------------------------------------------
POS = ['sécantes', 'parallèles et distinctes', 'confondues']
MSG = {0: {1: ('Parallèles', 'Ces droites n\'ont pas la même direction : compare leurs pentes.'), 2: ('Confondues', 'Ces droites n\'ont pas la même direction : compare leurs pentes.')},
       1: {0: ('Sécantes', 'Ces droites ont la même direction : compare leurs pentes.'), 2: ('Confondues', 'Elles ont la même direction, mais un point de l\'une n\'est pas sur l\'autre.')},
       2: {0: ('Sécantes', 'Ces droites ont la même direction : compare leurs pentes.'), 1: ('Distinctes', 'Les deux équations sont équivalentes : elles décrivent la même droite.')}}
H21 = 'Compare les pentes des deux droites. Si elles sont égales, regarde si un point de l\'une est sur l\'autre.'


def position(e1, e2, juste, variables, etapes, conditions=None):
    return qcm(f'Les droites $d$ d\'équation ${e1}$ et $d\'$ d\'équation ${e2}$ sont :', POS, juste, MSG[juste], variables, etapes, H21, conditions)


M, P, R = var('m', '2..6;±'), var('p', '1..9;±'), var('r', '1..9;±')
RED = 'y={{m}}x{{p;+}}'
QN = [var('q', '2|3|5'), var('n', '1..4;±'), var('n2', 'eval:2*n'), var('q2', 'eval:2*q')]
F1, F2 = 'y=' + frac('n', 'q') + 'x{{p;+}}', 'y=' + frac('n2', 'q2') + 'x'
MF = 'Les pentes sont égales : $' + frac('n2', 'q2') + '=' + frac('n', 'q') + '$.'
modele('O21a-deux-reduites', 'Dire si deux droites sont parallèles ou sécantes avec leurs équations : cas 1', 'Deux équations réduites.', '2-318',
       [position(RED, 'y={{r}}{{m;+}}x', 1, [M, P, R], ['Les deux pentes sont égales à ${{m}}$ : les droites ont la même direction.', 'Les ordonnées à l\'origine, ${{p}}$ et ${{r}}$, sont différentes : les droites sont parallèles et distinctes.'], ['p != r', 'r != m']),
        position(RED, 'y={{eval:-m}}x{{p;+}}', 0, [M, P], ['Les pentes sont ${{m}}$ et ${{eval:-m}}$ : elles sont différentes, donc les droites sont sécantes. Elles se coupent en $(0\\,;\\,{{p}})$.']),
        position(F1, F2 + '{{p;+}}', 2, [*QN, P], [MF, 'Les ordonnées à l\'origine sont aussi égales : c\'est la même droite.'], ['gcd(abs(n),q) == 1']),
        position(F1, F2 + '{{r;+}}', 1, [*QN, P, R], [MF, 'Les ordonnées à l\'origine, ${{p}}$ et ${{r}}$, sont différentes : les droites sont parallèles et distinctes.'], ['gcd(abs(n),q) == 1', 'p != r'])],
       [{'m': 3, 'p': 5, 'r': -2}, {'m': -4, 'p': 1}, {'q': 3, 'n': -2, 'p': 4}, {'q': 5, 'n': 1, 'p': -3, 'r': 6}], delay=45)
ABC = [var('a', '1..5;±'), var('b', '1..5;±'), var('c', '1..6;±')]
C1 = carte('a', 'b', 'c')
KV = var('k', '2|3|-2')
PROP = 'On multiplie les coefficients de $x$ et de $y$ de la première équation par ${{k}}$ : on trouve ceux de la seconde. Les droites ont la même direction.'


def prop(c2, juste, fin, conditions=()):
    return position(C1, '{{a2}}x{{b2;+}}y{{c2;+}}=0', juste, [*ABC, KV, var('a2', 'eval:k*a'), var('b2', 'eval:k*b'), c2], [PROP, fin], ['abs(a) != abs(b)', *conditions])


modele('O21b-deux-cartesiennes', 'Dire si deux droites sont parallèles ou sécantes avec leurs équations : cas 2', 'Deux équations cartésiennes.', '2-318',
       [prop(var('c2', '1..9;±'), 1, 'Mais ${{k}}\\times{{c;()}}={{eval:k*c}}$, et non ${{c2}}$ : les droites sont parallèles et distinctes.', ['c2 != k*c']),
        prop(var('c2', 'eval:k*c'), 2, 'Le terme constant est lui aussi multiplié par ${{k}}$ : les deux équations sont équivalentes, les droites sont confondues.'),
        position(C1, '{{a2}}x{{b2;+}}y{{c;+}}=0', 0, [*ABC, KV, var('a2', 'eval:k*a'), var('b2', 'eval:-k*b')],
                 ['Les pentes sont $' + E('-a/b') + '$ et $' + E('a/b') + '$ : elles sont différentes, donc les droites sont sécantes.'], ['abs(a) != abs(b)']),
        position(C1, '{{b}}x{{a;+}}y{{c;+}}=0', 0, ABC, ['Les pentes sont $' + E('-a/b') + '$ et $' + E('-b/a') + '$ : elles sont différentes, donc les droites sont sécantes.'], ['abs(a) != abs(b)'])],
       [{'a': 2, 'b': -3, 'c': 1, 'k': -2, 'c2': 5}, {'a': -1, 'b': 4, 'c': 3, 'k': 3}, {'a': 3, 'b': 2, 'c': -5, 'k': 2}, {'a': 4, 'b': -1, 'c': 2}], delay=60)
BV = var('b', '2..4;±')
ISO = 'On isole $y$ dans la seconde équation : '
modele('O21c-une-de-chaque', 'Dire si deux droites sont parallèles ou sécantes avec leurs équations : cas 3', 'Une équation réduite et une cartésienne, ou x = k.', '2-318',
       [position(RED, carte('a', 'b', 'c'), 1, [M, P, BV, R, var('a', 'eval:-m*b'), var('c', 'eval:-r*b')], [ISO + '$y={{m}}x{{r;+}}$.', 'Même pente, ordonnées à l\'origine différentes : les droites sont parallèles et distinctes.'], ['p != r']),
        position(RED, carte('a', 'b', 'c'), 2, [M, P, BV, var('a', 'eval:-m*b'), var('c', 'eval:-p*b')], [ISO + '$y={{m}}x{{p;+}}$.', 'C\'est la même équation réduite : les droites sont confondues.']),
        position(RED, carte('a', 'b', 'c'), 0, [M, P, BV, R, var('a', 'eval:m*b'), var('c', 'eval:-r*b')], [ISO + '$y={{eval:-m}}x{{r;+}}$.', 'Les pentes ${{m}}$ et ${{eval:-m}}$ sont différentes : les droites sont sécantes.']),
        position(RED, 'x={{r}}', 0, [M, P, R], ['La droite $d\'$ est verticale, et $d$ ne l\'est pas : elle a pour pente ${{m}}$.', 'Les droites sont sécantes.'])],
       [{'m': 3, 'p': 2, 'b': -2, 'r': 5}, {'m': -2, 'p': 4, 'b': 3}, {'m': 5, 'p': -1, 'b': 2, 'r': 3}, {'m': 3, 'p': 2, 'r': 3}], delay=60)

# --- Objectif 22 : calculer le point d'intersection -----------------------------------------------------------
def intersection(e1, e2, x, y, ex, ey, variables, etapes, hint, conditions):
    return variation(f'Les droites $d$ d\'équation ${e1}$ et $d\'$ d\'équation ${e2}$ se coupent en $I$.\n\n$$I(?\\,;\\,?)$$', variables, [nombre(E(x), ex), nombre(E(y), ey)], etapes, hint,
                     conditions + distinctes(x, *[e['answer'][7:-2] for e in ex]) + distinctes(y, *[e['answer'][7:-2] for e in ey]))


SX = 'Signe', 'Vérifie les signes : un terme qui change de membre change de signe.'
MEL = 'Équations mélangées', 'Tu as mélangé les deux équations : calcule y avec une seule des deux.'
XI = '(p2-p1)/(m1-m2)'
H22 = 'Au point d\'intersection, les deux équations donnent le même $y$ : quelle équation d\'inconnue $x$ obtiens-tu ?'


def deux_reduites(variables, conditions):
    y = f'm1*({XI})+p1'
    return intersection('y={{m1}}x{{p1;+}}', 'y={{m2}}x{{p2;+}}', XI, y, [err(E(f'-({XI})'), *SX), err(E('(p2-p1)'), 'Division oubliée', 'Il reste à diviser par le coefficient de x.')],
                        [err(E(f'm1*({XI})+p2'), *MEL), err(E(f'-m1*({XI})+p1'), 'Signe du produit', 'Vérifie le signe du produit quand tu remplaces x par sa valeur.')], variables,
                        ['On résout ${{m1}}x{{p1;+}}={{m2}}x{{p2;+}}$.', f'${E("m1-m2")}x={E("p2-p1")}$, donc $x={E(XI)}$.', f'On remplace dans la première équation : $y={{{{m1}}}}\\times{E(XI, "()")}{{{{p1;+}}}}={E(y)}$.'], H22, ['m1 != m2', 'p1 != p2', 'abs(m1-m2) != 1'] + conditions)


M1, M2 = var('m1', '2..5;±'), var('m2', '2..5;±')
modele('O22a-deux-equations-reduites', 'Calculer les coordonnées du point d\'intersection de deux droites : cas 1', 'Deux équations réduites.', '2-319',
       [deux_reduites([var('x0', '1..5;±'), var('y0', '-6..6'), M1, M2, var('p1', 'eval:y0-m1*x0'), var('p2', 'eval:y0-m2*x0')], ['p1 != 0', 'p2 != 0', 'y0 != 0']),
        deux_reduites([M1, M2, var('p1', '1..9;±'), var('p2', '1..9;±')], ['mod(abs(p2-p1),abs(m1-m2)) != 0', 'abs(m1-m2) <= 6'])],
       [{'x0': -2, 'y0': 3, 'm1': 4, 'm2': 2}, {'m1': 3, 'm2': -2, 'p1': 1, 'p2': 4}], delay=120)
H22B = 'L\'une des équations donne directement une coordonnée du point : remplace-la dans l\'autre équation.'
MM, X0 = var('m', '2..5;±'), var('k', '1..6;±')
modele('O22b-droite-parallele-a-un-axe', 'Calculer les coordonnées du point d\'intersection de deux droites : cas 2', 'L\'une des droites est parallèle à un axe.', '2-319',
       [intersection('x={{k}}', 'y={{m}}x{{p;+}}', 'k', 'm*k+p', [err(E('m*k+p'), 'Coordonnées échangées', 'L\'équation x = … donne directement l\'abscisse du point.')], [err(E('k'), 'Coordonnées échangées', 'Ce nombre est l\'abscisse du point : l\'ordonnée se calcule avec l\'autre équation.'), err(E('-m*k+p'), 'Signe du produit', 'Vérifie le signe du produit.')],
                     [X0, MM, P], ['Tous les points de $d$ ont l\'abscisse ${{k}}$, donc $x=' + E('k') + '$.', '$y={{m}}\\times{{k;()}}{{p;+}}=' + E('m*k+p') + '$.'], H22B, []),
        intersection('y={{k}}', 'y={{m}}x{{p;+}}', '(k-p)/m', 'k', [err(E('m*k+p'), 'Ordonnée prise pour l\'abscisse', 'L\'équation y = … donne l\'ordonnée du point : c\'est y qu\'il faut remplacer.'), err(E('(k+p)/m'), *SX)], [err(E('(k-p)/m'), 'Coordonnées échangées', 'L\'équation y = … donne directement l\'ordonnée du point.')],
                     [X0, MM, P], ['Tous les points de $d$ ont l\'ordonnée ${{k}}$, donc $y=' + E('k') + '$.', 'On résout ${{k}}={{m}}x{{p;+}}$ : ${{m}}x=' + E('k-p') + '$, donc $x=' + E('(k-p)/m') + '$.'], H22B, ['k != p'])],
       [{'k': -3, 'm': 2, 'p': 5}, {'k': 4, 'm': 3, 'p': -2}], delay=75)

# --- Objectif 23 : lire le point d'intersection ---------------------------------------------------------------
def lire(sy, m1, q1, m2, q2, variables, conditions):
    f = 'f(x) = %s*(({{%s}})/({{%s}}))*(x-({{a}}))+(%s)   bleu   nom=d_1'
    corps = (f % (sy, m1, q1, E(f'{sy}*b'))) + '\n' + (f % (sy, m2, q2, E(f'{sy}*b'))).replace('f(x)', 'g(x)').replace('bleu', 'rouge').replace('nom=d_1', 'nom=d_2')
    fen = {'y': f'{-6 * sy} ; {6 * sy}', 'grille': f'1 ; {sy}'}
    x, y = 'a', f'{sy}*b'
    return variation('Les droites $d_1$ et $d_2$ tracées ci-dessous se coupent en $I$.\n\n' + courbe(corps, f'Deux droites sécantes d_1 et d_2, axe des ordonnées gradué de {sy} en {sy}.', **fen) + '\n\n$$I(?\\,;\\,?)$$', variables,
                     [nombre(E(x), [err(E(y), 'Coordonnées échangées', 'Tu as échangé les coordonnées : l\'abscisse, écrite en premier, se lit sur l\'axe horizontal.')]),
                      nombre(E(y), [err(E(x), 'Coordonnées échangées', 'Tu as échangé les coordonnées : l\'ordonnée se lit sur l\'axe vertical.')] + ([err(E('b'), 'Carreaux comptés', 'Regarde les graduations de l\'axe vertical : un carreau ne vaut pas 1.')] if sy > 1 else [err(E('-b'), 'Signe', 'Vérifie le signe de l\'ordonnée : le point est-il au-dessus ou en dessous de l\'axe des abscisses ?')]))],
                     [courbe(corps + f'\npoints: {pt("I", x, y)}', 'Les deux droites et leur point d\'intersection I.', **fen), f'Les droites se croisent en ${point("I", E(x), E(y))}$.'], 'Repère le point où les droites se croisent, puis lis son abscisse et son ordonnée sur les axes gradués.',
                     ['a != b', 'a != 0', 'b != 0', f'a != {y}', 'a != -b'] + conditions)


AB_ = [var('a', '-4..4'), var('b', '-4..4')]
modele('O23a-lire-intersection', 'Lire les coordonnées du point d\'intersection de deux droites sur un graphique', 'Le point est sur le quadrillage.', '2-319',
       [lire(1, 'm', 'q', 'n', 'r', [*AB_, var('m', '1..3'), var('q', '1|2'), var('n', '-3..-1'), var('r', '1|2')], []), lire(5, 'm', 'q', 'n', 'r', [*AB_, var('m', '1..3'), var('q', '1|2'), var('n', '-2..0'), var('r', '1|2')], [])],
       [{'a': 2, 'b': -1, 'm': 1, 'q': 1, 'n': -2, 'r': 1}, {'a': -3, 'b': 2, 'm': 1, 'q': 2, 'n': -1, 'r': 1}], delay=45)

# --- Objectif 24 : trouver un nombre --------------------------------------------------------------------------
H24 = 'La pente de $(AC)$ doit être égale à celle de $(AB)$. Tu peux aussi chercher une équation de $(AB)$.'
UV = [var('u', '1..4;±'), var('v', '1..5;±'), var('k', '-3|-2|-1|2|3|4')]
XB, YB, XC, YC = 'xa+u', 'ya+v', 'xa+k*u', 'ya+k*v'
CPT = {True: f'C({E(XC)}\\,;\\,?)', False: f'C(?\\,;\\,{E(YC)})'}


def alignes(ordonnee):
    bon, a0, inv, dep = (YC, 'ya', f'ya+k*u*u/v', 'k*v') if ordonnee else (XC, 'xa', f'xa+k*v*v/u', 'k*u')
    dd = f'\\dfrac{{y_C-{{{{ya;()}}}}}}{{{E("k*u")}}}={E("v/u")}' if ordonnee else f'\\dfrac{{{E("k*v")}}}{{x_C-{{{{xa;()}}}}}}={E("v/u")}'
    let = 'y_C' if ordonnee else 'x_C'
    return variation(f'Dans un repère, les points ${A}$, ${B}$ et ${CPT[ordonnee]}$ sont alignés.', [*XY, *UV],
                     [nombre(E(bon), [err(E(dep), 'Déplacement donné', 'Tu as trouvé le déplacement à partir de A : ajoute la coordonnée de A.'), err(E(f'{a0}-{dep}'), 'Signe', 'Vérifie le signe : dans quel sens se déplace-t-on à partir de A ?'),
                                      err(E(inv), 'Pente renversée', 'Tu as renversé la pente : c\'est l\'écart des ordonnées divisé par l\'écart des abscisses.')])],
                     [f'La pente de $(AB)$ est $\\dfrac{{ {{{{v}}}} }}{{ {{{{u}}}} }}={E("v/u")}$. Les points sont alignés quand $(AC)$ a la même pente.', f'${dd}$, donc ${let}-{{{{{a0};()}}}}={E(dep)}$.', f'${let}={E(bon)}$.'], H24,
                     ['abs(u) != abs(v)', f'{a0} != 0'] + distinctes(bon, dep, f'{a0}-{dep}', inv))


modele('O24a-nombre-points-alignes', 'Trouver un nombre pour que des points soient alignés ou des droites parallèles : cas 1', 'Une coordonnée, pour un alignement.', '2-317',
       [alignes(True), alignes(False)], [{'xa': 2, 'ya': -1, 'u': 3, 'v': -2, 'k': 3}, {'xa': -4, 'ya': 1, 'u': 2, 'v': 5, 'k': -2}], noeud=COLIN, delay=120)
modele('O24b-nombre-droites-paralleles', 'Trouver un nombre pour que des points soient alignés ou des droites parallèles : cas 2', 'Un coefficient, pour deux droites parallèles.', '2-318',
       [variation(f'Les droites $d$ d\'équation $y=mx{{{{p;+}}}}$ et $d\'$ d\'équation ${C1}$ sont parallèles quand $m=?$', [*ABC, P],
                  [nombre(E('-a/b'), [err(E('a/b'), 'Signe', 'Vérifie le signe : en isolant y, le terme en x change de membre, donc de signe.'), err(E('-b/a'), 'Quotient renversé', 'Tu as renversé le quotient : on divise par le coefficient de y.'), err('{{a}}', 'Coefficient de x', 'Il faut d\'abord isoler y dans la seconde équation.')])],
                  ['La droite $d$ a pour pente $m$.', 'On isole $y$ dans l\'équation de $d\'$ : sa pente est $' + E('-a/b') + '$.', 'Les droites sont parallèles quand leurs pentes sont égales : $m=' + E('-a/b') + '$.'], 'Deux droites parallèles ont la même pente : quelle est celle de $d\'$ ?', ['abs(a) != abs(b)', 'abs(b) != 1']),
        variation(f'Les droites $d$ d\'équation ${C1}$ et $d\'$ d\'équation ${{{{a2}}}}x+my{{{{r;+}}}}=0$ sont parallèles quand $m=?$', [*ABC, KV, var('a2', 'eval:k*a'), R],
                  [nombre(E('k*b'), [err('{{b}}', 'Même coefficient recopié', 'Le coefficient de x a changé : celui de y doit changer de la même façon.'), err(E('b+k*a-a'), 'Addition au lieu de multiplication', 'On passe d\'un coefficient de x à l\'autre par une multiplication, pas par une addition.'), err(E('-k*b'), 'Signe', 'Vérifie le signe : les deux coefficients sont multipliés par le même nombre.')])],
                  ['Les droites sont parallèles quand les coefficients de $x$ et de $y$ sont proportionnels.', 'On passe de ${{a}}$ à ${{a2}}$ en multipliant par ${{k}}$, donc $m={{k}}\\times{{b;()}}=' + E('k*b') + '$.'], 'Par quel nombre a-t-on multiplié le coefficient de $x$ ? Fais pareil avec celui de $y$.',
                  ['abs(a) != abs(b)'] + distinctes('k*b', 'b', 'b+k*a-a', '-k*b'))],
       [{'a': 3, 'b': -4, 'c': 1, 'p': 2}, {'a': 2, 'b': 5, 'c': -3, 'k': -2, 'r': 7}], delay=75)
