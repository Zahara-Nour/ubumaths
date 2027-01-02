"""Écrit les 13 modèles neufs du groupe « Utiliser les distances et les milieux » (objectifs 1 à 6).

Usage : python3 docs/wip/questions/objectifs-6e-cercle/g1.py scripts/questions/6e-objectifs-cercle-distances
⚠️ Une fois les `id` écrits dans les JSON, ne plus relancer : corriger les JSON.
"""
import sys

from cercle_commun import *  # noqa: F403

modele = groupe(sys.argv[1])
D, M = '6-160', '6-161'


def cm(x):
    """Une longueur en dixièmes de cm, écrite en décimal."""
    return E(f'({x})/10', 'd') + CM


# --- Objectif 1 : un point sur un segment -------------------------------------------------------------------
T1 = 'Calculer une longueur quand un point est sur un segment : cas '
DEC = [var('p', '16..68'), var('q', '16..68')]
SEP = 'Tu as calculé séparément avant et après la virgule : dix dixièmes font une unité.'


def tout(A, B, C, inverse):
    l = [f'{A}{C}={cm("p")}', f'{C}{B}={cm("q")}']
    return variation(f'Le point ${C}$ est sur le segment $[{A}{B}]$.\n\n' + donnees(*(l[::-1] if inverse else l)) + f'\n\n${A}{B}=?{CM}$', DEC,
                     [case(E('(p+q)/10', 'd'), [
                         err(E('abs(p-q)/10', 'd'), 'Différence au lieu de la somme', 'Tu as soustrait : les deux morceaux mis bout à bout forment le segment entier.'),
                         err(E('floor(p/10)+floor(q/10)+(mod(p,10)+mod(q,10))/100', 'd'), 'Retenue oubliée', SEP),
                         err(E('2*p/10', 'd'), 'Point pris pour le milieu', 'Tu as doublé un morceau : rien ne dit que le point est au milieu du segment.')])],
                     [f'${C}$ est sur $[{A}{B}]$, donc ${A}{B}={A}{C}+{C}{B}$', f'${A}{B}={E("p/10", "d")}+{E("q/10", "d")}={E("(p+q)/10", "d")}{CM}$'],
                     'Fais un dessin à main levée : où sont les deux morceaux par rapport au segment entier ?',
                     ['mod(p,10)+mod(q,10) >= 10', 'mod(p+q,10) != 0'] + distinctes('p+q', 'abs(p-q)', '2*p'))


def morceau(A, B, C, connu):
    autre = f'{C}{B}' if connu == f'{A}{C}' else f'{A}{C}'
    return variation(f'Le point ${C}$ est sur le segment $[{A}{B}]$.\n\n' + donnees(f'{A}{B}={cm("p+q")}', f'{connu}={cm("p")}') + f'\n\n${autre}=?{CM}$', DEC,
                     [case(E('q/10', 'd'), [
                         err(E('(2*p+q)/10', 'd'), 'Somme au lieu de la différence', 'Tu as ajouté : le morceau cherché est plus petit que le segment entier.'),
                         err(E('floor((p+q)/10)-floor(p/10)+abs(mod(p+q,10)-mod(p,10))/10', 'd'), 'Retenue oubliée', 'Attention à la soustraction des dixièmes : tu as enlevé le plus petit chiffre du plus grand.'),
                         err(E('p/10', 'd'), 'Morceau donné', 'C\'est le morceau déjà donné : on cherche l\'autre.')])],
                     [f'${C}$ est sur $[{A}{B}]$, donc ${A}{C}+{C}{B}={A}{B}$', f'${autre}={E("(p+q)/10", "d")}-{E("p/10", "d")}={E("q/10", "d")}{CM}$'],
                     'Fais un dessin à main levée : le segment entier est formé de deux morceaux. Lequel manque ?',
                     ['mod(p+q,10) < mod(p,10)', 'mod(q,10) != 0', 'mod(p,10) != 0', 'mod(p+q,10) != 0'] + distinctes('q', 'p', '2*p+q', '10*(floor((p+q)/10)-floor(p/10))+abs(mod(p+q,10)-mod(p,10))'))


J1 = {'p': 27, 'q': 36 + 2}
modele('O1a-deux-morceaux', T1 + '1', 'Les deux morceaux sont donnés, sans figure.', D,
       [tout('A', 'B', 'C', False), tout('E', 'F', 'M', True)], [J1, J1], delay=45)
modele('O1b-un-morceau', T1 + '2', 'Le segment entier et un morceau sont donnés, sans figure.', D,
       [morceau('A', 'B', 'C', 'AC'), morceau('E', 'F', 'M', 'MF')], [J1, J1], delay=45)

# --- Objectif 2 : trajet direct ou détour -------------------------------------------------------------------
T2 = 'Comparer un trajet direct et un trajet qui fait un détour : cas '
LIGNE = 'Le plus court chemin de $A$ à $B$ est la ligne droite, le segment $[AB]$.'
COMP = ['$AC+CB$ est plus grand que $AB$', '$AC+CB$ est égal à $AB$', '$AC+CB$ est plus petit que $AB$']
COURT = ('Trajet plus court que la ligne droite', 'C\'est impossible : aucun trajet de $A$ à $B$ n\'est plus court que la ligne droite.')


def comparer(phrase, corps, desc, juste, autre, etape, variables):
    return qcm(f'{phrase}\n\n' + figure('0 ; 12 ; 0 ; 7', corps, desc) + '\n\nCompare le trajet de $A$ à $B$ passant par $C$ et le trajet direct.', COMP, juste,
               {1 - juste: autre, 2: COURT}, variables, [LIGNE, etape], 'Pour aller de $A$ à $B$ en passant par $C$, fait-on un détour ?')


DET = ('Détour pris pour la ligne droite', 'Passer par $C$ oblige à faire un détour : le trajet est plus long que la ligne droite.')
modele('O2a-sur-une-figure', T2 + '1', 'Sur une figure, avec ou sans détour ; C peut être aligné avec A et B mais hors du segment.', D,
       [comparer('Les points $A$, $B$ et $C$ ne sont pas alignés.',
                 '\n'.join([pt('A', 1.5, '{{u}}', 'gauche'), pt('B', 10.5, 2, 'droite'), pt('C', '{{x}}', 5.5), 'segment(A, B)', 'segment(A, C)', 'segment(C, B)']),
                 'Un triangle ABC.', 0, DET, '$C$ n\'est pas sur $[AB]$ : passer par $C$ fait un détour, donc $AC+CB>AB$', [var('x', '3..8'), var('u', '1..3')]),
        comparer('Les points $A$, $B$ et $C$ sont alignés.',
                 '\n'.join([pt('A', 1.5, 2), pt('B', 10.5, 5), 'C = point({{eval:1.5+9*t/10;d}}, {{eval:2+3*t/10;d}}, etiquette="haut")', 'segment(A, B)']),
                 'Un segment AB et un point C sur ce segment.', 1,
                 ('Point sur le trajet direct', 'Regarde où est $C$ : il est sur le segment, on passe par lui sans faire de détour.'),
                 '$C$ est sur $[AB]$ : passer par $C$ ne fait pas de détour, donc $AC+CB=AB$', [var('t', '3..7')]),
        comparer('Les points $A$, $B$ et $C$ sont alignés.',
                 '\n'.join([pt('A', 1.5, 2), 'B = point({{eval:1.5+9*t/10;d}}, {{eval:2+3*t/10;d}}, etiquette="haut")', pt('C', 10.5, 5), 'segment(A, C)']),
                 'Trois points alignés, dans l\'ordre A, B, C.', 0,
                 ('Aligné, mais hors du segment', 'Les trois points sont alignés, mais $C$ est plus loin que $B$ : il faut dépasser $B$, puis revenir.'),
                 '$C$ n\'est pas sur $[AB]$ : on dépasse $B$, puis on revient, donc $AC+CB>AB$', [var('t', '4..7')])],
       [{'x': 5, 'u': 2}, {'t': 4}, {'t': 6}], delay=45)


def possibles(phrase, unite, facteur):
    def o(x):
        return f'${E(f"({x})*{facteur}" if facteur > 1 else x)}~\\unit{{{unite}}}$'
    SOMME = ('Somme des deux morceaux', 'Cette longueur est celle du détour : la ligne droite est plus courte.')
    TROP = ('Plus long que le détour', 'La ligne droite ne peut pas être plus longue que le détour.')
    return cocher(phrase, [o('a+b-1'), o('a+b-2'), o('a+b'), o('a+b+1'), o('a+b+3')], [0, 1], {2: SOMME, 3: TROP, 4: TROP}, [var('a', '3..8'), var('b', '3..8')],
                  [f'Le trajet qui fait le détour mesure ${E(f"a*{facteur}")}+{E(f"b*{facteur}")}={E(f"(a+b)*{facteur}")}~\\unit{{{unite}}}$',
                   'La ligne droite est plus courte que ce détour : on garde les longueurs plus petites.'],
                  'Calcule la longueur du détour. La ligne droite est-elle plus longue ou plus courte ?', ['a != b'])


modele('O2b-longueurs-possibles', T2 + '2', 'Sans figure : toutes les longueurs possibles de la ligne droite.', D,
       [possibles(f'Le point $C$ **n\'est pas** sur le segment $[AB]$.\n\n' + donnees('AC={{a}}' + CM, 'CB={{b}}' + CM) + '\n\nCoche **toutes** les longueurs possibles pour $AB$.', 'cm', 1),
        possibles('Pour aller de la maison à l\'école, Inès fait un détour par la boulangerie.\n\n- de la maison à la boulangerie, il y a ${{eval:a*100}}~\\unit{m}$\n'
                  '- de la boulangerie à l\'école, il y a ${{eval:b*100}}~\\unit{m}$\n\nCoche **toutes** les distances possibles, en ligne droite, entre la maison et l\'école.', 'm', 100)],
       [{'a': 4, 'b': 6}, {'a': 3, 'b': 5}], delay=60)

# --- Objectif 3 : trois longueurs ---------------------------------------------------------------------------
T3 = 'Dire si un point est sur un segment quand on connaît trois longueurs : cas '


def quatre_points(ordre):
    """`ordre` : les genres de C, D, E, F. s, t : sur le segment ; d : aligné, mais au-delà de B ; l : pas aligné."""
    L = {'s': ('a', 'n-a'), 't': ('b', 'n-b'), 'd': ('n+c', 'c'), 'l': ('g', 'n-g+f')}
    pts = dict(zip('CDEF', ordre))
    justes = [i for i, g in enumerate(ordre) if g in 'st']
    lignes = [f'A{p}={E(L[g][0])}{CM}$ et ${p}B={E(L[g][1])}{CM}' for p, g in pts.items()]
    msg = {'d': ('Aligné, mais hors du segment', 'Un de tes points est plus loin de $A$ que $B$ : il ne peut pas être entre $A$ et $B$.'),
           'l': ('Somme trop grande', 'Pour un de tes points, la somme des deux distances dépasse $AB$ : il n\'est pas sur le segment.')}
    bons = ' et '.join(f'${"CDEF"[i]}$' for i in justes)
    return cocher(f'On sait que $AB={{{{n}}}}{CM}$. On connaît aussi les distances de quatre points à $A$ et à $B$.\n\n' + donnees(*lignes)
                  + '\n\nCoche **tous** les points du segment $[AB]$.', [f'${p}$' for p in 'CDEF'], justes, {i: msg[g] for i, g in enumerate(ordre) if g in msg},
                  [var('n', '9..13'), var('a', '2..6'), var('b', '2..6'), var('c', '2..4'), var('g', '3..7'), var('f', '1..3')],
                  ['Un point est sur $[AB]$ quand ses distances à $A$ et à $B$ ont pour somme $AB$.',
                   f'C\'est le cas de {bons} : ' + ' et '.join(f'${E(L[ordre[i]][0])}+{E(L[ordre[i]][1])}={{{{n}}}}$' for i in justes)],
                  'Pour chaque point, ajoute ses deux distances. Quand le point est sur le segment, que vaut cette somme ?', ['a != b'], melanger=False)


J3 = {'n': 10, 'a': 4, 'b': 3, 'c': 2, 'g': 6, 'f': 2}
modele('O3a-quatre-points', T3 + '1', 'Distances de quatre points aux deux extrémités.', D,
       [quatre_points(o) for o in ('sdlt', 'dstl', 'ltds')], [J3] * 3, delay=90)


def entre(juste):
    """Le point `juste` est entre les deux autres ; None : aucun."""
    noms = 'ABC'
    lg = {'A': {'AB': 'x', 'AC': 'y', 'BC': 'x+y'}, 'B': {'AB': 'x', 'BC': 'y', 'AC': 'x+y'}, 'C': {'AC': 'x', 'BC': 'y', 'AB': 'x+y'},
          None: {'AB': 'x', 'AC': 'y', 'BC': 'x+y-z'}}[juste]
    i = noms.index(juste) if juste else 3
    faux = ('Point mal choisi', 'Cherche la plus grande des trois longueurs : le point du milieu n\'est pas une de ses extrémités.')
    rien = ('Somme non vérifiée', 'Ajoute les deux plus petites longueurs, puis compare avec la plus grande.')
    erreurs = {j: faux if juste else rien for j in range(4) if j != i}
    if juste:
        erreurs[3] = rien
    grand = max(lg, key=lambda k: len(lg[k]))
    p, q = [k for k in lg if k != grand]
    calc = f'La plus grande longueur est ${grand}={E(lg[grand])}{CM}$. Les deux autres ont pour somme ${E(lg[p])}+{E(lg[q])}={E("x+y")}{CM}$'
    fin = (f'La somme est égale à ${grand}$, donc ${juste}$ est sur le segment $[{grand}]$' if juste
           else f'La somme est plus grande que ${grand}$ : les trois points ne sont pas alignés, aucun n\'est entre les deux autres.')
    return qcm('On connaît les distances entre trois points $A$, $B$ et $C$.\n\n' + donnees(*(f'{k}={E(lg[k])}{CM}' for k in ('AB', 'BC', 'AC')))
               + '\n\nQuel point est sur le segment qui joint les deux autres ?', ['$A$', '$B$', '$C$', 'aucun'], i, erreurs,
               [var('x', '4..8'), var('y', '4..8')] + ([] if juste else [var('z', '1..2')]), [calc, fin],
               'Repère la plus grande des trois longueurs : elle joint les deux points les plus éloignés.', ['x != y'] + ([] if juste else ['x+y-z > max(x,y)']))


modele('O3b-quel-point-est-entre', T3 + '2', 'Trouver lequel des trois points est entre les deux autres, ou aucun.', D,
       [entre('B'), entre('A'), entre('C'), entre(None)], [{'x': 5, 'y': 7}] * 3 + [{'x': 5, 'y': 7, 'z': 1}], delay=60)

# --- Objectif 4 : milieu, calculer --------------------------------------------------------------------------
T4 = 'Calculer une longueur grâce au milieu d\'un segment : cas '
DES = 'Fais un dessin à main levée et code les longueurs égales.'
MIL = 'Le milieu partage le segment en deux longueurs égales.'


def moitie(A, B, I, cherche):
    return variation(f'Le point ${I}$ est le milieu du segment $[{A}{B}]$, et ${A}{B}={cm("2*h")}$.\n\n${cherche}=?{CM}$', [var('h', '25..69')],
                     [case(E('h/10', 'd'), [err(E('4*h/10', 'd'), 'Double au lieu de la moitié', 'Tu as doublé : chaque moitié est plus petite que le segment entier.'),
                                            err(E('2*h/10', 'd'), 'Segment entier', 'C\'est la longueur du segment entier : on cherche celle d\'une moitié.'),
                                            err(E('(h-5)/10', 'd'), 'Moitié d\'une unité oubliée', 'Pour prendre la moitié d\'un nombre impair d\'unités, n\'oublie pas la demi-unité : cinq dixièmes.')])],
                     [MIL, f'${cherche}={E("2*h/10", "d")}\\div2={E("h/10", "d")}{CM}$'], DES,
                     ['mod(floor(h/5),2) == 1', 'mod(h,5) != 0'] + distinctes('h', '4*h', '2*h', 'h-5'))


def entier(A, B, I, donne):
    return variation(f'Le point ${I}$ est le milieu du segment $[{A}{B}]$, et ${donne}={cm("h")}$.\n\n${A}{B}=?{CM}$', [var('h', '25..69')],
                     [case(E('2*h/10', 'd'), [err(E('h/20', 'd'), 'Moitié au lieu du double', 'Tu as pris la moitié : le segment entier est plus long que la longueur donnée.'),
                                              err(E('h/10', 'd'), 'Une seule moitié', 'C\'est la longueur d\'une moitié : on cherche celle du segment entier.'),
                                              err(E('2*floor(h/10)+2*mod(h,10)/100', 'd'), 'Retenue oubliée', SEP)])],
                     [MIL, f'${A}{B}=2\\times{E("h/10", "d")}={E("2*h/10", "d")}{CM}$'], DES,
                     ['mod(h,10) >= 6', 'mod(h,2) == 1'] + distinctes('2*h', 'h/2', 'h', '20*floor(h/10)+2*mod(h,10)/10'))


modele('O4a-segment-donne', T4 + '1', 'Le segment entier est donné, sans figure.', M, [moitie('A', 'B', 'I', 'AI'), moitie('E', 'F', 'K', 'KF')], [{'h': 37}] * 2, delay=45)
modele('O4b-moitie-donnee', T4 + '2', 'Une moitié est donnée, sans figure.', M, [entier('A', 'B', 'I', 'AI'), entier('E', 'F', 'K', 'KF')], [{'h': 37}] * 2, delay=45)
DEUX = 'Le point $I$ est le milieu du segment $[AB]$, et le point $J$ est le milieu du segment $[IB]$.\n\n'
modele('O4c-milieu-d-une-moitie', T4 + '3', 'Le milieu d\'une moitié : deux étapes.', M,
       [variation(DEUX + f'On sait que $AB={{{{eval:4*u}}}}{CM}$.\n\n$AJ=?{CM}$', [var('u', '2..9')],
                  [case(E('3*u'), [err(E('u'), 'Longueur de JB', 'C\'est la longueur du morceau entre $J$ et $B$ : on cherche la distance entre $A$ et $J$.'),
                                   err(E('2*u'), 'Une seule étape', 'C\'est la distance entre $A$ et $I$ : $J$ est plus loin que $I$.')])],
                  [f'$I$ est le milieu de $[AB]$, donc $AI=IB={{{{eval:4*u}}}}\\div2={E("2*u")}{CM}$', f'$J$ est le milieu de $[IB]$, donc $IJ={E("2*u")}\\div2={{{{u}}}}{CM}$',
                   f'$AJ=AI+IJ={E("2*u")}+{{{{u}}}}={E("3*u")}{CM}$'], 'Calcule d\'abord $AI$, puis $IJ$. Un dessin à main levée aide.'),
        variation(DEUX + f'On sait que $IJ={{{{u}}}}{CM}$.\n\n$AB=?{CM}$', [var('u', '2..9')],
                  [case(E('4*u'), [err(E('2*u'), 'Une seule étape', 'C\'est la distance entre $I$ et $B$, la moitié du segment entier : il reste à doubler.'),
                                   err(E('3*u'), 'Longueur de AJ', 'C\'est la distance entre $A$ et $J$ : il manque le morceau entre $J$ et $B$.')])],
                  [f'$J$ est le milieu de $[IB]$, donc $IB=2\\times{{{{u}}}}={E("2*u")}{CM}$', f'$I$ est le milieu de $[AB]$, donc $AB=2\\times{E("2*u")}={E("4*u")}{CM}$'],
                  'Remonte étape par étape : trouve d\'abord $IB$, puis $AB$.')], [{'u': 3}] * 2, delay=60)

# --- Objectif 5 : reconnaître un milieu ---------------------------------------------------------------------
T5 = 'Dire si un point est le milieu d\'un segment : cas '


def scene(n, genre, y):
    """Une figure numérotée ; codes : égalité codée ; egal, pasegal : longueurs écrites ; hors : I pas sur le segment."""
    A, B, I = f'A{n}', f'B{n}', f'I{n}'
    x, h = {'codes': (6.5, 0), 'egal': (6.5, 0), 'pasegal': (6.1, 0), 'hors': (6.5, 1.3)}[genre]
    l = [f'texte(1, {y + .9}, "Figure {n}")', f'{A} = point(3, {y}, etiquette="aucune")', f'{B} = point(10, {y}, etiquette="aucune")', f'{I} = point({x}, {y + h}, etiquette="aucune")',
         f'texte(2.6, {y - .1}, "A")', f'texte(10.4, {y - .1}, "B")', f'texte({x}, {y + h + .55}, "I")', f'segment({A}, {B})']
    if genre == 'hors':
        l += [f'segment({A}, {I})', f'segment({I}, {B})']
    if genre in ('codes', 'hors'):
        l += [f'marque_segment({A}, {I})', f'marque_segment({I}, {B})']
    else:
        g, d = ('{{eval:m/10;d}}', '{{eval:m/10;d}}') if genre == 'egal' else ('{{eval:m/10;d}}', '{{eval:(m+4)/10;d}}')
        l += [f'texte({(3 + x) / 2}, {y - .65}, "{g} cm")', f'texte({(10 + x) / 2}, {y - .65}, "{d} cm")']
    return '\n'.join(l)


def quatre_figures(ordre):
    justes = [i for i, g in enumerate(ordre) if g in ('codes', 'egal')]
    msg = {'pasegal': ('Longueurs différentes', 'Dans une de tes figures, $I$ n\'est pas à la même distance de $A$ et de $B$ : lis les longueurs.'),
           'hors': ('Hors du segment', 'Dans une de tes figures, $I$ est à égale distance de $A$ et de $B$, mais il n\'est pas sur le segment.')}
    return cocher(figure('0 ; 12 ; 0 ; 13.6', '\n'.join(scene(i + 1, g, 11.3 - 3.3 * i) for i, g in enumerate(ordre)), 'Quatre figures numérotées : un segment AB et un point I, avec des codages ou des longueurs.')
                  + '\n\nCoche **toutes** les figures où $I$ est le milieu du segment $[AB]$.', [f'Figure {i + 1}' for i in range(4)], justes,
                  {i: msg[g] for i, g in enumerate(ordre) if g in msg}, [var('m', '26..39')],
                  ['$I$ est le milieu de $[AB]$ quand il est **sur** le segment **et** à la même distance de $A$ et de $B$.',
                   'Les deux conditions sont vraies pour la figure ' + ' et la figure '.join(str(i + 1) for i in justes) + ' seulement.'],
                  'Pour chaque figure, vérifie deux choses : $I$ est-il sur le segment ? Les deux longueurs sont-elles égales ?', melanger=False)


modele('O5a-sur-des-figures', T5 + '1', 'Quatre figures codées ou cotées : pièges, point hors du segment et longueurs différentes.', M,
       [quatre_figures(['codes', 'hors', 'pasegal', 'egal']), quatre_figures(['pasegal', 'egal', 'codes', 'hors']), quatre_figures(['hors', 'codes', 'egal', 'pasegal'])],
       [{'m': 32}] * 3, delay=60)
OUI, NON, SAIT = 'oui', 'non', IMPOSSIBLE_A_SAVOIR


def est_milieu(debut, lignes, juste, erreurs, variables, etapes, conditions=None):
    i = [OUI, NON, SAIT].index(juste)
    return qcm(debut + donnees(*lignes) + '\n\nLe point $I$ est-il le milieu du segment $[AB]$ ?', [OUI, NON, SAIT], i, erreurs, variables, etapes,
               'Deux conditions à vérifier : $I$ est sur le segment $[AB]$, et il est à la même distance de $A$ et de $B$.', conditions)


PAS = ('On peut savoir', 'Les données suffisent : compare la somme des deux morceaux avec la longueur du segment.')
SUR = 'Le point $I$ est sur le segment $[AB]$.\n\n'
modele('O5b-sans-figure', T5 + '2', 'Sans figure, à partir de longueurs : oui, non ou on ne peut pas savoir.', M,
       [est_milieu('', [f'IA={cm("h")}', f'IB={cm("h")}'], SAIT,
                   {0: ('Égalité seule', 'L\'égalité ne suffit pas : $I$ peut être hors du segment, comme le sommet d\'un triangle.'),
                    1: ('Milieu possible', 'Il pourrait l\'être : rien ne dit que $I$ est hors du segment.')}, [var('h', '25..60')],
                   ['$I$ est à la même distance de $A$ et de $B$, mais on ne sait pas s\'il est sur le segment $[AB]$.', 'Il manque la longueur $AB$ : on ne peut pas savoir.']),
        est_milieu('', [f'IA={cm("h")}', f'IB={cm("h")}', f'AB={cm("2*h-d")}'], NON,
                   {0: ('Égalité seule', 'L\'égalité ne suffit pas : ajoute les deux morceaux et compare avec la longueur du segment.'), 2: PAS}, [var('h', '35..60'), var('d', '10..25')],
                   [f'$IA+IB={E("h/10", "d")}+{E("h/10", "d")}={E("2*h/10", "d")}{CM}$, mais $AB={E("(2*h-d)/10", "d")}{CM}$', 'La somme est plus grande que $AB$ : $I$ n\'est pas sur le segment, ce n\'est pas son milieu.']),
        est_milieu('', [f'IA={cm("h")}', f'IB={cm("h")}', f'AB={cm("2*h")}'], OUI,
                   {1: ('Milieu non reconnu', 'Vérifie les deux conditions : les longueurs sont égales, et leur somme donne la longueur du segment.'), 2: PAS}, [var('h', '25..60')],
                   [f'$IA+IB={E("2*h/10", "d")}{CM}=AB$, donc $I$ est sur le segment $[AB]$', 'De plus, $IA=IB$ : $I$ est le milieu de $[AB]$']),
        est_milieu(SUR, [f'AB={cm("2*h")}', f'IA={cm("h")}'], OUI,
                   {1: ('Milieu non reconnu', 'Calcule l\'autre morceau : il a la même longueur que celui qui est donné.'), 2: ('On peut savoir', 'Les données suffisent : calcule l\'autre morceau.')}, [var('h', '25..60')],
                   [f'$I$ est sur $[AB]$, donc $IB={E("2*h/10", "d")}-{E("h/10", "d")}={E("h/10", "d")}{CM}$', '$IA=IB$ et $I$ est sur le segment : $I$ est le milieu de $[AB]$']),
        est_milieu(SUR, [f'AB={cm("2*h+d")}', f'IA={cm("h")}'], NON,
                   {0: ('Sur le segment seulement', 'Être sur le segment ne suffit pas : calcule l\'autre morceau et compare.'), 2: ('On peut savoir', 'Les données suffisent : calcule l\'autre morceau.')},
                   [var('h', '25..50'), var('d', '4..12')],
                   [f'$I$ est sur $[AB]$, donc $IB={E("(2*h+d)/10", "d")}-{E("h/10", "d")}={E("(h+d)/10", "d")}{CM}$', '$IA$ et $IB$ sont différents : $I$ n\'est pas le milieu de $[AB]$'])],
       [{'h': 37}, {'h': 42, 'd': 15}, {'h': 37}, {'h': 37}, {'h': 37, 'd': 6}], delay=60)

# --- Objectif 6 : placer un milieu --------------------------------------------------------------------------
T6 = 'Placer le milieu d\'un segment : cas '


def a_la_regle(x, y, angle):
    return variation('Place le milieu $I$ du segment $[AB]$.\n\n'
                     + construire('0 ; 14 ; 0 ; 9', 'outils: regle, point\nverifier: point I = milieu(A, B)',
                                  f'A = point({x}, {y}, etiquette="gauche")\nB = point(A, longueur={{{{eval:h/5;d}}}}, angle={angle}, etiquette="droite")\nsegment(A, B)'),
                     [var('h', '32..48')], [], [f'On mesure le segment avec la règle graduée : $AB={E("h/5", "d")}{CM}$', f'On calcule la moitié : ${E("h/5", "d")}\\div2={E("h/10", "d")}{CM}$',
                                                f'On place $I$ sur $[AB]$, à ${E("h/10", "d")}{CM}$ de $A$.'],
                     'Mesure d\'abord le segment avec la règle graduée. À quelle distance de $A$ est le milieu ?', ['mod(h,5) != 0'])


def specs_regle(vi, x, y, angle, h):
    def n(c):
        return '%r;%r' % tuple(map(float, c))
    regle = f'regle({x};{y};{n(polaire(x, y, h / 5, angle))};1)|'
    return gestes(vi, {'h': h}, f'{regle}point({n(polaire(x, y, h / 10, angle))})', {
        'Erreur : quatre millimètres trop loin': f'{regle}point({n(polaire(x, y, h / 10 + .4, angle))})',
        'Erreur : point hors du segment': f'{regle}point({n(polaire(x, y + 1, h / 10, angle))})'})


R6 = [(2, 4, 0), (2, 2, 25), (2, 7, -20)]
modele('O6a-a-la-regle-graduee', T6 + '1', 'Sur papier uni, à la règle graduée : longueur avec des millimètres.', M,
       [a_la_regle(*r) for r in R6], [{'h': 37}] * 3, delay=90, en_plus=[s for i, r in enumerate(R6) for s in specs_regle(i, *r, 37)])


def quadrillage(sens):
    y0, yb = ('{{y}}', E('y+2*b')) if sens > 0 else (E('y+2*b'), '{{y}}')
    return variation('Place le milieu $I$ du segment $[AB]$.\n\n'
                     + construire('0 ; 13 ; 0 ; 10', 'outils: point\nverifier: point I = milieu(A, B)', f'A = point({{{{x}}}}, {y0}, etiquette="gauche")\nB = point({E("x+2*a")}, {yb}, etiquette="droite")\nsegment(A, B)', True),
                     [var('x', '1..3'), var('y', '1..3'), var('a', '2..4'), var('b', '1..3')], [],
                     [f'De $A$ à $B$, on avance de {E("2*a")} carreaux vers la droite et de {E("2*b")} vers le {"haut" if sens > 0 else "bas"}.',
                      f'Le milieu est à la moitié de chaque déplacement : à partir de $A$, {E("a")} carreaux vers la droite et {E("b")} vers le {"haut" if sens > 0 else "bas"}.'],
                     'Compte les carreaux de $A$ à $B$ : combien vers la droite, et combien vers le haut ou le bas ? Prends la moitié de chaque nombre.', ['a != b'])


J6 = {'x': 1, 'y': 2, 'a': 4, 'b': 2}
modele('O6b-sur-quadrillage', T6 + '2', 'Segment en biais sur un quadrillage.', M, [quadrillage(1), quadrillage(-1)], [J6] * 2, delay=60,
       en_plus=[s for i in (0, 1) for s in gestes(i, J6, 'point(5;4)', {'Erreur : un carreau trop à droite': 'point(6;4)', 'Erreur : un carreau trop haut': 'point(5;5)'})])
