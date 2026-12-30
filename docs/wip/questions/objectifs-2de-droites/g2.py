"""Écrit les 14 modèles neufs du groupe « Utiliser une équation de droite » (objectifs 6 à 10).

Usage : python3 docs/wip/questions/objectifs-2de-droites/g2.py scripts/questions/2de-objectifs-droites-utiliser
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], EQD, N)
REDF = 'y=' + frac('n', 'q') + 'x{{p;+}}'
RED = 'y={{m}}x{{p;+}}'
CART = carte('a', 'b', 'c')

# --- Objectif 6 : dire si un point est sur une droite ---------------------------------------------------------
H6 = 'Remplace $x$ par l\'abscisse du point et $y$ par son ordonnée : l\'égalité est-elle vraie ?'
ECH = 'Coordonnées échangées', 'Les coordonnées sont échangées : l\'abscisse, écrite en premier, remplace x.'


def cocher_points(eq, justes, faux, variables, etapes, conditions):
    options = [f'$({E(x)}\\,;\\,{E(y)})$' for x, y in justes + [f[:2] for f in faux]]
    return cocher(f'Coche les coordonnées de tous les points de la droite $d$ d\'équation ${eq}$.', options, [f[2] for f in faux], variables, etapes, H6,
                  conditions + neq(*justes, *[f[:2] for f in faux]))


def reduite(eq, m, variables, conditions):
    y1, y2 = f'{m}*xr+p', f'{m}*xs+p'
    return cocher_points(eq, [('xr', y1), ('xs', y2)],
                         [(y1, 'xr', ECH), ('xs', f'-{m}*xs+p', ('Signe du produit', 'Vérifie la règle des signes quand tu remplaces x par un nombre négatif.')),
                          ('p', '0', ('Ordonnée à l\'origine mal placée', 'L\'ordonnée à l\'origine est l\'ordonnée du point d\'abscisse 0, pas une abscisse.'))],
                         variables, [f'Pour $x={{{{xr}}}}$, on trouve $y={E(y1)}$ ; pour $x={{{{xs}}}}$, on trouve $y={E(y2)}$.',
                                     'Pour les trois autres points, l\'ordonnée ne correspond pas à l\'abscisse : ils ne sont pas sur $d$.'],
                         conditions + [f'({m})*({y1})+p != xr', f'({m})*p+p != 0'])


P9 = var('p', '1..9;±')
modele('O6a-points-equation-reduite', 'Dire si un point est sur une droite : cas 1', 'Équation réduite.', '2-439',
       [reduite(RED, 'm', [var('m', '2..5;±'), P9, var('xr', '1..5'), var('xs', '-5..-1')], []),
        reduite(REDF, '(n/q)', [var('q', '2|3|4'), var('n', '1..5;±'), P9, var('s', '1..2'), var('t', '1..2'), var('xr', 'eval:q*s'), var('xs', 'eval:-q*t')], ['gcd(abs(n),q) == 1'])],
       [{'m': -3, 'p': 5, 'xr': 4, 'xs': -2}, {'q': 3, 'n': 2, 'p': -4, 's': 2, 't': 1}], delay=75)
PT0 = [var('a', '2..5;±'), var('b', '2..5;±'), var('x0', '1..5;±'), var('y0', '1..5;±'), var('c', 'eval:-(a*x0+b*y0)')]
modele('O6b-points-equation-cartesienne', 'Dire si un point est sur une droite : cas 2', 'Équation cartésienne.', '2-312',
       [cocher_points(CART, [('x0', 'y0'), ('x0-b', 'y0+a')],
                      [('y0', 'x0', ECH), ('-x0', '-y0', ('Signes changés', 'Vérifie les signes : le terme constant est dans le même membre que les autres.')),
                       ('a', 'b', ('Coefficients pris pour un point', 'Ce sont les coefficients de x et de y dans l\'équation, pas les coordonnées d\'un point.'))],
                      PT0, ['Pour $({{x0}}\\,;\\,{{y0}})$ : ${{a}}\\times{{x0;()}}{{b;+}}\\times{{y0;()}}{{c;+}}=0$, le point est sur $d$. On trouve aussi $0$ pour $(' + E('x0-b') + '\\,;\\,' + E('y0+a') + ')$.',
                            'Pour les trois autres points, on ne trouve pas $0$ : ils ne sont pas sur $d$.'],
                      ['c != 0', 'a*y0+b*x0+c != 0', 'a*a+b*b+c != 0'])],
       [[{'a': 2, 'b': -3, 'x0': 4, 'y0': 1}, {'a': -4, 'b': 5, 'x0': -2, 'y0': 3}]], delay=75)

# --- Objectif 7 : coordonnée manquante ------------------------------------------------------------------------
SURD = 'est sur la droite $d$ d\'équation $'
PDT = 'Signe du produit', 'Vérifie le signe du produit : règle des signes.'
SP = 'Signe du terme constant', 'Vérifie le signe du terme constant.'
H7A = 'Remplace $x$ par l\'abscisse du point dans l\'équation, puis calcule $y$.'


def ordonnee(eq, m, produit, variables, conditions):
    return variation(f'Le point $A({{{{xa}}}}\\,;\\,?)$ {SURD}{eq}$.', variables,
                     [nombre(E(f'{m}*xa+p'), [err(E(f'-{m}*xa+p'), *PDT), err(E(f'{m}*xa-p'), *SP), err(E(f'{m}*xa'), 'Terme constant oublié', 'Tu as oublié d\'ajouter le terme constant.')])],
                     [f'$y_A={produit}{{{{p;+}}}}={E(f"{m}*xa")}{{{{p;+}}}}={E(f"{m}*xa+p")}$.'], H7A, conditions)


modele('O7a-ordonnee-manquante', 'Trouver la coordonnée manquante d\'un point d\'une droite : cas 1', 'L\'ordonnée, équation réduite.', '2-439',
       [ordonnee(RED, 'm', '{{m}}\\times{{xa;()}}', [var('m', '2..6;±'), P9, var('xa', '1..6;±')], []),
        ordonnee(REDF, '(n/q)', frac('n', 'q') + '\\times{{xa;()}}', [var('q', '2..5'), var('n', '1..5;±'), P9, var('s', '1..3;±'), var('xa', 'eval:q*s')], ['gcd(abs(n),q) == 1'])],
       [{'m': -4, 'p': 7, 'xa': -3}, {'q': 3, 'n': -2, 'p': 5, 's': 2}], delay=45)
H7B = 'Remplace $y$ par l\'ordonnée du point, puis résous l\'équation d\'inconnue $x$.'


def abscisse(variables, conditions):
    x = '(yb-p)/m'
    return variation(f'Le point $B(?\\,;\\,{{{{yb}}}})$ {SURD}{RED}$.', variables,
                     [nombre(E(x), [err(E('m*yb+p'), 'Ordonnée prise pour l\'abscisse', 'Tu as remplacé x par l\'ordonnée du point : c\'est y qu\'il faut remplacer.'), err(E('(yb+p)/m'), *SP),
                                    err(E('yb-p'), 'Division oubliée', 'Il reste à diviser par le coefficient de x.')])],
                     ['On résout ${{yb}}={{m}}x{{p;+}}$.', f'${{{{m}}}}x={{{{yb}}}}{{{{eval:-p;+}}}}={E("yb-p")}$, donc $x={E(x)}$.'], H7B,
                     conditions + distinctes(x, 'm*yb+p', '(yb+p)/m', 'yb-p'))


modele('O7b-abscisse-manquante', 'Trouver la coordonnée manquante d\'un point d\'une droite : cas 2', 'L\'abscisse, équation réduite.', '2-439',
       [abscisse([var('m', '2..6;±'), P9, var('xb', '1..6;±'), var('yb', 'eval:m*xb+p')], ['yb != 0']),
        abscisse([var('m', '2..7;±'), P9, var('yb', '-9..9')], ['mod(abs(yb-p),abs(m)) != 0', 'yb != 0'])],
       [{'m': 3, 'p': -5, 'xb': -2}, {'m': -4, 'p': 3, 'yb': 8}], delay=60)


def cartesienne(ordonnee_cherchee):
    connu, inconnu, k, d, lettre, autre = ('x0', 'y0', 'a', 'b', 'y', 'x') if ordonnee_cherchee else ('y0', 'x0', 'b', 'a', 'x', 'y')
    pt_ = '({{x0}}\\,;\\,?)' if ordonnee_cherchee else '(?\\,;\\,{{y0}})'
    s = f'{k}*{connu}+c'
    return variation(f'Le point $A{pt_}$ {SURD}{CART}$.', PT0,
                     [nombre(f'{{{{{inconnu}}}}}', [err(E('-' + inconnu), 'Signe', 'Vérifie les signes : un terme qui change de membre change de signe.'),
                                                   err(E(f'{d}*{inconnu}'), 'Division oubliée', f'Il reste à diviser par le coefficient de {lettre}.'),
                                                   err(E(f'(-c-{d}*{connu})/{k}'), 'Coordonnées échangées', f'Tu as remplacé {lettre} au lieu de {autre} : relis dans quel ordre s\'écrivent les coordonnées.')])],
                     [f'On remplace ${autre}$ par ${{{{{connu}}}}}$ : ' + (f'${{{{a}}}}\\times{{{{x0;()}}}}{{{{b;+}}}}y{{{{c;+}}}}=0$.' if ordonnee_cherchee else f'${{{{a}}}}x{{{{b;+}}}}\\times{{{{y0;()}}}}{{{{c;+}}}}=0$.'),
                      f'${{{{{d}}}}}{lettre}={E("-(" + s + ")")}$, donc ${lettre}={{{{{inconnu}}}}}$.'], f'Remplace ${autre}$ par sa valeur dans l\'équation, puis résous l\'équation d\'inconnue ${lettre}$.',
                     ['c != 0'] + distinctes(inconnu, '-' + inconnu, f'{d}*{inconnu}', f'(-c-{d}*{connu})/{k}'))


modele('O7c-equation-cartesienne', 'Trouver la coordonnée manquante d\'un point d\'une droite : cas 3', 'Équation cartésienne.', '2-312',
       [cartesienne(True), cartesienne(False)], [{'a': 2, 'b': -3, 'x0': 4, 'y0': 5}, {'a': -5, 'b': 2, 'x0': 3, 'y0': -4}], delay=75)


def axe(d, nom):
    return [err(E(f'c/{d}'), 'Signe', 'Vérifie le signe : le terme constant change de membre, donc de signe.'), err(E('-c'), 'Division oubliée', f'Il reste à diviser par le coefficient de {nom}.')]


modele('O7d-points-sur-les-axes', 'Trouver la coordonnée manquante d\'un point d\'une droite : cas 4', 'Les points où la droite coupe les axes.', '2-312',
       [variation(f'La droite $d$ d\'équation ${CART}$ coupe l\'axe des ordonnées en $A(0\\,;\\,?)$ et l\'axe des abscisses en $B(?\\,;\\,0)$.', [var('a', '2..6;±'), var('b', '2..6;±'), var('c', '1..12;±')],
                  [nombre(E('-c/b'), axe('b', 'y') + [err(E('-c/a'), 'Points échangés', 'C\'est l\'abscisse de B : pour A, on remplace x par 0.')]),
                   nombre(E('-c/a'), axe('a', 'x') + [err(E('-c/b'), 'Points échangés', 'C\'est l\'ordonnée de A : pour B, on remplace y par 0.')])],
                  ['Pour $x=0$ : ${{b}}y{{c;+}}=0$, donc $y=' + E('-c/b') + '$ et $A(0\\,;\\,' + E('-c/b') + ')$.', 'Pour $y=0$ : ${{a}}x{{c;+}}=0$, donc $x=' + E('-c/a') + '$ et $B(' + E('-c/a') + '\\,;\\,0)$.'],
                  'Sur l\'axe des ordonnées, l\'abscisse vaut $0$ ; sur l\'axe des abscisses, c\'est l\'ordonnée qui vaut $0$.',
                  ['abs(a) != abs(b)'])],
       [[{'a': 2, 'b': -3, 'c': 6}, {'a': -4, 'b': 5, 'c': 10}]], delay=75)

# --- Objectif 8 : pente avec l'équation -----------------------------------------------------------------------
P8 = '\n\nLa pente de $d$ est $m=?$'
D8 = 'La droite $d$ a pour équation $'
ORD = 'Ordonnée à l\'origine', 'Tu as donné le nombre seul : la pente est le nombre qui multiplie x.'
SG = 'Signe', 'Vérifie le signe : la pente est le coefficient de x, avec son signe.'
H8 = 'Quand $y$ est seul dans un membre, la pente est le nombre qui multiplie $x$.'
QD = [var('q', '2..5'), var('n', '1..7;±')]
modele('O8a-pente-equation-reduite', 'Trouver la pente d\'une droite avec son équation : cas 1', 'Équation réduite, termes dans le désordre ou fraction.', '2-442',
       [variation(D8 + 'y={{p}}{{m;+}}x$.' + P8, [var('m', '2..9;±'), P9], [nombre('{{m}}', [err('{{p}}', *ORD), err('{{eval:-m}}', *SG)])],
                  ['On écrit d\'abord le terme en $x$ : $y={{m}}x{{p;+}}$, donc $m={{m}}$.'], H8, ['abs(m) != abs(p)']),
        variation(D8 + 'y={{p}}' + frac('n', 'q', False) + 'x$.' + P8, [*QD, P9], [nombre(E('n/q'), [err('{{p}}', *ORD), err(E('q/n'), 'Fraction renversée', 'La fraction est renversée : recopie-la telle qu\'elle est écrite devant x.')])],
                  ['Le nombre qui multiplie $x$ est $' + frac('n', 'q') + '$, donc $m=' + frac('n', 'q') + '$.'], H8, ['gcd(abs(n),q) == 1', 'p*n != q']),
        variation(D8 + 'y=\\dfrac{ {{n}}x{{r;+}} }{ {{q}} }$.' + P8, [var('q', '2..5'), var('n', '2..7;±'), var('r', '1..9;±')],
                  [nombre(E('n/q'), [err('{{n}}', 'Dénominateur oublié', 'Toute l\'expression est divisée : le nombre qui multiplie x l\'est aussi.'), err(E('r/q'), *ORD)])],
                  ['$y=' + frac('n', 'q') + 'x{{if:r<0|-|+}}\\dfrac{ {{eval:abs(r)}} }{ {{q}} }$, donc $m=' + frac('n', 'q') + '$.'], 'Sépare le quotient en deux : quel nombre multiplie $x$ ?', ['gcd(abs(n),q) == 1', 'gcd(abs(r),q) == 1', 'abs(n) != abs(r)', 'r != n*q'])],
       [{'m': -4, 'p': 7}, {'q': 3, 'n': -2, 'p': 5}, {'q': 4, 'n': 3, 'r': -5}], noeud=DIR, delay=30)
modele('O8b-pente-equation-cartesienne', 'Trouver la pente d\'une droite avec son équation : cas 2', 'Équation cartésienne.', '2-442',
       [variation(D8 + CART + '$.' + P8, [var('a', '1..9;±'), var('b', '2..6;±'), var('c', '1..9;±')],
                  [nombre(E('-a/b'), [err(E('a/b'), 'Signe', 'Vérifie le signe : en isolant y, le terme en x change de membre, donc de signe.'), err(E('-b/a'), 'Quotient renversé', 'Tu as renversé le quotient : on divise par le coefficient de y.'),
                                      err('{{a}}', 'Coefficient de x', 'Il faut d\'abord isoler y : la pente se lit sur l\'équation réduite.')])],
                  ['On isole $y$ : ${{b}}y={{eval:-a}}x{{eval:-c;+}}$.', 'On divise par ${{b}}$ : la pente est $m=' + E('-a/b') + '$.'], 'Isole $y$ dans un membre : que devient le nombre qui multiplie $x$ ?', ['abs(a) != abs(b)'])],
       [[{'a': 6, 'b': -2, 'c': 5}, {'a': 3, 'b': 4, 'c': -7}]], noeud=DIR, delay=60)
TROIS = ['a une pente égale à $0$', 'n\'a pas de pente', 'a une pente différente de $0$']


def existe(eq, juste, erreurs, fin):
    return qcm('La droite d\'équation $' + eq + '$ :', TROIS, juste, erreurs, [var('k', '2..9;±')], [fin], 'Choisis deux points de cette droite : ont-ils la même abscisse, la même ordonnée ?')


PASV = 'Droite verticale', 'Cette droite n\'est pas verticale : ses points n\'ont pas tous la même abscisse.'
modele('O8c-pente-droite-particuliere', 'Trouver la pente d\'une droite avec son équation : cas 3', 'x = k, y = k ou y = kx.', '2-442',
       [existe('y={{k}}', 0, {1: PASV, 2: ('Nombre pris pour la pente', 'Ce nombre est l\'ordonnée de tous les points, pas une pente : il ne multiplie pas x.')},
               'Tous les points ont l\'ordonnée ${{k}}$ : la droite est horizontale, sa pente est $0$ ($y=0x{{k;+}}$).'),
        existe('x={{k}}', 1, {0: ('Pente nulle', 'Une pente égale à 0, c\'est une droite horizontale : ici, tous les points ont la même abscisse.'), 2: ('Nombre pris pour la pente', 'Ce nombre est l\'abscisse de tous les points, pas une pente.')},
               'Tous les points ont l\'abscisse ${{k}}$ : la droite est verticale, elle n\'a pas de pente.'),
        existe('y={{k}}x', 2, {0: ('Pente nulle', 'Le nombre 0 qui n\'est pas écrit est l\'ordonnée à l\'origine, pas la pente.'), 1: PASV}, 'Le nombre qui multiplie $x$ est ${{k}}$ : la pente est ${{k}}$, elle n\'est pas égale à $0$.')],
       [{'k': 4}, {'k': -3}, {'k': 5}], noeud=DIR, delay=20)

# --- Objectif 9 : vecteur directeur avec l'équation -----------------------------------------------------------
def dirige(eq, x, y, erreurs, variables, etapes, hint, conditions=None):
    return variation(f'La droite $d$ a pour équation ${eq}$.\n\nUn vecteur directeur de $d$ est ${U}\\ ?$', variables, [directeur(x, y, erreurs)], etapes, hint, conditions)


FIN9 = ' convient, comme tout vecteur non nul colinéaire.'
modele('O9a-directeur-equation-cartesienne', 'Trouver un vecteur directeur d\'une droite avec son équation : cas 1', 'Équation cartésienne.', '2-443',
       [dirige(CART, E('-b'), '{{a}}', [err('({{a}};{{b}})', 'Coefficients recopiés', 'Tu as recopié les coefficients de x et de y : il faut les échanger et changer un signe.'),
                                        err('({{b}};{{a}})', 'Signe oublié', 'Tu as oublié un signe : la première coordonnée est l\'opposé du coefficient de y.')],
               [var('a', '1..7;±'), var('b', '1..7;±'), var('c', '1..9;±')], [f'Pour une droite d\'équation $ax+by+c=0$, le vecteur ${col("-b", "a")}$ est un vecteur directeur.', f'Ici, $a={{{{a}}}}$ et $b={{{{b}}}}$ : ${U}{col(E("-b"), "{{a}}")}$' + FIN9],
               'Pour une droite d\'équation $ax+by+c=0$, un vecteur directeur s\'écrit avec $a$ et $b$ : dans quel ordre, avec quel signe ?', ['abs(a) != abs(b)'])],
       [[{'a': 3, 'b': -5, 'c': 2}, {'a': -2, 'b': 7, 'c': -4}]], noeud=DIR, delay=30)
RECH = 'Coordonnées échangées', 'Tu as échangé les coordonnées : la première est le déplacement horizontal.'
RPO = 'Ordonnée à l\'origine utilisée', 'Tu as utilisé l\'ordonnée à l\'origine : seule la pente donne la direction de la droite.'
modele('O9b-directeur-equation-reduite', 'Trouver un vecteur directeur d\'une droite avec son équation : cas 2', 'Équation réduite, fractions comprises.', '2-443',
       [dirige(RED, '1', '{{m}}', [err('({{m}};1)', *RECH), err('(1;{{p}})', *RPO), err('({{m}};{{p}})', *RPO)], [var('m', '2..7;±'), P9],
               ['La pente est ${{m}}$ : quand on avance de $1$, on {{if:m>0|monte|descend}} de ${{eval:abs(m)}}$.', f'Donc ${U}{col("1", "{{m}}")}$' + FIN9], 'Quand on avance de $1$ sur la droite, de combien monte-t-on ou descend-on ?',
               ['abs(m) != abs(p)', 'm*p != 1', 'm*m != p']),
        dirige(REDF, '{{q}}', '{{n}}', [err('({{n}};{{q}})', *RECH), err('(1;{{n}})', 'Dénominateur oublié', 'Tu as oublié le dénominateur : on se déplace verticalement du numérateur quand on avance du dénominateur.'), err('(1;{{p}})', *RPO)], [*QD, P9],
               ['La pente est $' + frac('n', 'q') + '$ : quand on avance de ${{q}}$, on {{if:n>0|monte|descend}} de ${{eval:abs(n)}}$.', f'Donc ${U}{col("{{q}}", "{{n}}")}$' + FIN9], 'Quand on avance du dénominateur, de combien monte-t-on ou descend-on ?',
               ['gcd(abs(n),q) == 1', 'p != n', 'p*n != q', 'p*q != n'])],
       [{'m': -3, 'p': 5}, {'q': 4, 'n': 3, 'p': -2}], noeud=DIR, delay=30)
modele('O9c-directeur-droite-particuliere', 'Trouver un vecteur directeur d\'une droite avec son équation : cas 3', 'x = k ou y = k.', '2-443',
       [dirige('x={{k}}', '0', '1', [err('(1;0)', 'Vecteur horizontal', 'Ce vecteur est horizontal : ici, tous les points ont la même abscisse, la droite est verticale.'), err('({{k}};1)', 'Nombre de l\'équation', 'Ce nombre est l\'abscisse des points : il ne donne pas la direction.')], [var('k', '2..9;±')],
               ['Tous les points de $d$ ont l\'abscisse ${{k}}$ : la droite est verticale.', f'Donc ${U}{col("0", "1")}$' + FIN9], 'Choisis deux points de $d$ : quel déplacement fait passer de l\'un à l\'autre ?'),
        dirige('y={{k}}', '1', '0', [err('(0;1)', 'Vecteur vertical', 'Ce vecteur est vertical : ici, tous les points ont la même ordonnée, la droite est horizontale.'), err('(1;{{k}})', 'Nombre de l\'équation', 'Ce nombre est l\'ordonnée des points : il ne donne pas la direction.')], [var('k', '2..9;±')],
               ['Tous les points de $d$ ont l\'ordonnée ${{k}}$ : la droite est horizontale.', f'Donc ${U}{col("1", "0")}$' + FIN9], 'Choisis deux points de $d$ : quel déplacement fait passer de l\'un à l\'autre ?')],
       [{'k': 4}, {'k': -3}], noeud=DIR, delay=20)

# --- Objectif 10 : d'une forme à l'autre ----------------------------------------------------------------------
def vers_reduite(variables, conditions):
    return variation(f'La droite $d$ a pour équation ${CART}$.\n\nSon équation réduite est $?$.', variables,
                     [equation(f'y={E("-a/b")}x{E("-c/b", "+")}', [err(f'y={E("a/b")}x{E("c/b", "+")}', 'Signes non changés', 'Vérifie les signes : un terme qui change de membre change de signe.'),
                                                                 err(f'y={E("-a/b")}x{E("c/b", "+")}', 'Signe du terme constant', 'Vérifie le signe du terme constant : il change de membre, lui aussi.'),
                                                                 err(f'y={E("-a")}x{E("-c", "+")}', 'Division oubliée', 'Il reste à diviser les deux membres par le coefficient de y.')], 'reduite')],
                     ['On isole $y$ : ${{b}}y={{eval:-a}}x{{eval:-c;+}}$.', 'On divise chaque terme par ${{b}}$ : $y=' + E('-a/b') + 'x' + E('-c/b', '+') + '$.'], 'Isole $y$ dans un membre, puis divise chaque terme par le nombre qui le multiplie.', conditions)


B = var('b', '2..5;±')
modele('O10a-vers-equation-reduite', 'Passer d\'une équation cartésienne à l\'équation réduite, et inversement : cas 1', 'Vers l\'équation réduite.', '2-439',
       [vers_reduite([B, var('m', '2..5;±'), var('p', '1..6;±'), var('a', 'eval:-m*b'), var('c', 'eval:-p*b')], []),
        vers_reduite([B, var('a', '1..7;±'), var('c', '1..9;±')], ['mod(abs(a),abs(b)) != 0', 'abs(b) != 1'])],
       [{'b': -2, 'm': 3, 'p': 4}, {'b': 3, 'a': 2, 'c': -5}], delay=75)


def vers_cartesienne(eq, c, p, variables, conditions, etape):
    return variation(f'La droite $d$ a pour équation réduite ${eq}$.\n\nUne équation cartésienne de $d$ est $?$.', variables,
                     [equation(f'{{{{n}}}}x-{{{{q}}}}y{E(c, "+")}=0', [err(f'{{{{n}}}}x+{{{{q}}}}y{E(c, "+")}=0', 'Signe de y', 'Vérifie le signe du terme en y : il change de membre, donc de signe.'), *p], 'cartesienne')],
                     etape, 'Mets tous les termes dans le même membre. Tu peux d\'abord multiplier par le dénominateur pour n\'avoir que des entiers.', ['gcd(abs(n),q) == 1'] + conditions)


modele('O10b-vers-equation-cartesienne', 'Passer d\'une équation cartésienne à l\'équation réduite, et inversement : cas 2', 'Vers une équation cartésienne.', '2-312',
       [vers_cartesienne(REDF, 'q*p', [err('{{n}}x-{{q}}y{{p;+}}=0', 'Terme constant non multiplié', 'Quand on multiplie par le dénominateur, on multiplie tous les termes, le terme constant aussi.'),
                                       err('{{n}}x-y{{p;+}}=0', 'Dénominateur oublié', 'Le dénominateur a disparu : il faut multiplier les deux membres.')], [*QD, P9], [],
                         ['On multiplie les deux membres par ${{q}}$ : ${{q}}y={{n}}x' + E('q*p', '+') + '$.', 'On met tout dans le même membre : ${{n}}x-{{q}}y' + E('q*p', '+') + '=0$.']),
        vers_cartesienne('y=' + frac('n', 'q') + 'x{{if:r<0|-|+}}\\dfrac{ {{eval:abs(r)}} }{ {{q}} }', 'r', [err(f'{{{{n}}}}x-y{E("r", "+")}=0', 'Dénominateur oublié', 'Le dénominateur a disparu : il faut multiplier les deux membres.')],
                         [*QD, var('r', '1..9;±')], ['gcd(abs(r),q) == 1'],
                         ['On multiplie les deux membres par ${{q}}$ : ${{q}}y={{n}}x{{r;+}}$.', 'On met tout dans le même membre : ${{n}}x-{{q}}y{{r;+}}=0$.'])],
       [{'q': 3, 'n': -2, 'p': 4}, {'q': 5, 'n': 3, 'r': -2}], delay=60)
