"""Écrit les 10 modèles neufs du groupe « Trouver une équation de droite » (objectifs 15 à 19).

Usage : python3 docs/wip/questions/objectifs-2de-droites/g4.py scripts/questions/2de-objectifs-droites-equation
"""
import sys

from commun import *  # noqa: F403

modele = groupe(sys.argv[1], EQD, N)
XY = [var('xa', '-6..6'), var('ya', '-6..6')]
A = point('A', '{{xa}}', '{{ya}}')
NZ = ['xa != 0', 'ya != 0', 'xa != ya']
QN = [var('q', '2..5'), var('n', '1..5;±')]
IRR = ['gcd(abs(n),q) == 1']


def passant(dx, dy, x='xa', y='ya'):
    """Équation cartésienne de la droite par (x ; y), de vecteur directeur (dx ; dy)."""
    return f'{E(dy)}x{E(f"-({dx})", "+")}y{E(f"({dx})*({y})-({dy})*({x})", "+")}=0'


def red(m, p):
    return f'y={E(m)}x{E(p, "+")}'


# --- Objectif 15 : par deux points ----------------------------------------------------------------------------
E15 = f'Dans un repère, on considère les points ${A}$ et ${point("B", "{{xb}}", "{{yb}}")}$.\n\nUne équation de la droite $(AB)$ est $?$.'
H15 = 'Compare d\'abord les abscisses des deux points. Si elles sont différentes, calcule la pente, puis sers-toi des coordonnées de $A$.'
INV = 'Pente renversée', 'Tu as renversé la pente : c\'est l\'écart des ordonnées divisé par l\'écart des abscisses.'
SGN = 'Signe de la pente', 'Vérifie le signe de la pente : garde le même ordre pour les ordonnées et les abscisses.'
YA = 'Ordonnée de A prise pour p', 'Tu as pris l\'ordonnée de A comme ordonnée à l\'origine : A n\'est pas sur l\'axe des ordonnées.'


def deux_points(variables, conditions):
    m, p = 'dy/dx', 'ya-dy/dx*xa'
    return variation(E15, [*XY, *variables, var('xb', 'eval:xa+dx'), var('yb', 'eval:ya+dy')],
                     [equation(passant('dx', 'dy'), [err(passant('dy', 'dx'), *INV), err(passant('dx', '-dy'), *SGN), err(red(m, 'ya'), *YA)])],
                     ['Les abscisses sont différentes : $m=\\dfrac{y_B-y_A}{x_B-x_A}=\\dfrac{ {{dy}} }{ {{dx}} }=' + E(m) + '$, donc $y=' + E(m) + 'x+p$.',
                      f'$A$ est sur la droite : ${{{{ya}}}}={E(m)}\\times{{{{xa;()}}}}+p$, donc $p={E(p)}$.', f'Une équation de $(AB)$ est ${red(m, p)}$.'], H15, conditions + NZ + [f'{p} != 0'])


modele('O15a-deux-points-oblique', 'Trouver une équation d\'une droite passant par deux points : cas 1', 'Droite oblique, pente entière ou fraction.', '2-314',
       [deux_points([var('dx', '1..4;±'), var('k', '2..4;±'), var('dy', 'eval:k*dx')], []), deux_points([var('dx', '2..5;±'), var('dy', '1..6;±')], ['mod(abs(dy),abs(dx)) != 0'])],
       [{'xa': 2, 'ya': -1, 'dx': -3, 'k': -2}, {'xa': -4, 'ya': 5, 'dx': 3, 'dy': -2}], delay=120)


def meme(abscisse):
    bon, faux, val, autre = ('x', 'y', 'xa', 'ya') if abscisse else ('y', 'x', 'ya', 'xa')
    mot, dir_ = ('abscisse', 'verticale') if abscisse else ('ordonnée', 'horizontale')
    return variation(E15, [*XY, var('d', '1..6;±'), var('xb', 'eval:xa' + ('' if abscisse else '+d')), var('yb', 'eval:ya' + ('+d' if abscisse else ''))],
                     [equation(f'{bon}={{{{{val}}}}}', [err(f'{faux}={{{{{val}}}}}', 'Mauvaise lettre', f'C\'est l\'{mot} des points qui est toujours la même : quelle lettre la désigne ?'),
                                                        err(f'{faux}={{{{{autre}}}}}', 'Mauvais axe', f'Cette droite passe par A, mais pas par B : place les deux points pour voir.'),
                                                        err(f'{bon}={E("-" + val)}', 'Signe', f'Vérifie le signe : l\'{mot} commune se lit directement sur les points.')])],
                     [f'$A$ et $B$ ont la même {mot}, ${{{{{val}}}}}$ : la droite est {dir_}.', f'Une équation de $(AB)$ est ${bon}={{{{{val}}}}}$.'], H15, NZ)


modele('O15b-deux-points-axe', 'Trouver une équation d\'une droite passant par deux points : cas 2', 'Même abscisse ou même ordonnée.', '2-314',
       [meme(True), meme(False)], [{'xa': 3, 'ya': -2, 'd': 6}, {'xa': -5, 'ya': 4, 'd': 3}], delay=60)

# --- Objectif 16 : un point et la pente -----------------------------------------------------------------------
H16 = 'L\'équation est de la forme $y=mx+p$ : tu connais $m$, et les coordonnées de $A$ vérifient l\'équation.'
SP = 'Signe', 'Vérifie le signe quand tu cherches p : remplace x et y par les coordonnées de A, puis isole p.'


def point_pente(debut, m, ecrite, variables, conditions, erreurs=(), etapes=(), hint=H16):
    p = f'ya-{m}*xa'
    return variation(debut, [*variables, *XY], [equation(red(m, p), [*erreurs, err(red(m, 'ya'), *YA), err(red(m, f'ya+{m}*xa'), *SP)])],
                     [*etapes, f'L\'équation est de la forme $y={ecrite}x+p$. $A$ est sur la droite : ${{{{ya}}}}={ecrite}\\times{{{{xa;()}}}}+p$, donc $p={E(p)}$.', f'Une équation de $d$ est ${red(m, p)}$.'],
                     hint, conditions + NZ + [f'{p} != 0', f'ya+{m}*xa != 0'])


def d16(ecrite):
    return f'La droite $d$ passe par le point ${A}$ et a pour pente ${ecrite}$.\n\nUne équation de $d$ est $?$.'


FR = frac('n', 'q')
modele('O16a-point-et-pente', 'Trouver une équation d\'une droite avec un point et sa pente', 'Pente entière ou fraction.', '2-441',
       [point_pente(d16('{{m}}'), 'm', '{{m}}', [var('m', '2..6;±')], []), point_pente(d16(FR), '(n/q)', FR, QN, IRR)],
       [{'m': -3, 'xa': 2, 'ya': -4}, {'q': 3, 'n': -2, 'xa': 5, 'ya': 1}], delay=75)

# --- Objectif 17 : un point et un vecteur directeur -----------------------------------------------------------
H17 = f'Un point $M(x\\,;\\,y)$ est sur $d$ quand les vecteurs $\\overrightarrow{{AM}}$ et ${U}$ sont colinéaires.'
AM = '\\overrightarrow{AM}'


def d17(u, w):
    return f'La droite $d$ passe par le point ${A}$ et a pour vecteur directeur ${U}{col(u, w)}$.\n\nUne équation de $d$ est $?$.'


modele('O17a-point-et-vecteur-oblique', 'Trouver une équation d\'une droite avec un point et un vecteur directeur : cas 1', 'Droite oblique.', '2-440',
       [variation(d17('{{u}}', '{{v}}'), [*XY, var('u', '1..5;±'), var('v', '1..5;±')],
                  [equation(passant('u', 'v'), [err(f'{{{{u}}}}x{{{{v;+}}}}y{E("-u*xa-v*ya", "+")}=0', 'Coordonnées du vecteur recopiées', 'Tu as pris les coordonnées du vecteur comme coefficients de x et de y : il faut les échanger et changer un signe.'),
                                                err(passant('v', 'u'), 'Coordonnées du vecteur échangées', 'Tu as échangé les coordonnées du vecteur : la première est le déplacement horizontal.'),
                                                err(f'{{{{v}}}}x{E("-u", "+")}y{E("v*xa-u*ya", "+")}=0', 'Signe du terme constant', 'Vérifie le terme constant : les coordonnées de A doivent vérifier ton équation.')])],
                  [f'$M(x\\,;\\,y)$ est sur $d$ quand ${AM}{col("x{{eval:-xa;+}}", "y{{eval:-ya;+}}")}$ et ${U}{col("{{u}}", "{{v}}")}$ sont colinéaires.',
                   'Leur déterminant est nul : ${{v}}(x{{eval:-xa;+}}){{eval:-u;+}}(y{{eval:-ya;+}})=0$.', f'Une équation de $d$ est ${passant("u", "v")}$.'], H17, NZ + ['abs(u) != abs(v)', 'u*ya-v*xa != 0', 'u*xa+v*ya != 0'])],
       [[{'xa': 2, 'ya': -1, 'u': 3, 'v': 2}, {'xa': -3, 'ya': 4, 'u': -1, 'v': 5}]], delay=120)


def vecteur_axe(vertical):
    bon, faux, val, autre = ('x', 'y', 'xa', 'ya') if vertical else ('y', 'x', 'ya', 'xa')
    mot, dir_ = ('abscisse', 'vertical') if vertical else ('ordonnée', 'horizontal')
    return variation(d17('0', '{{u}}') if vertical else d17('{{u}}', '0'), [*XY, var('u', '1..6;±')],
                     [equation(f'{bon}={{{{{val}}}}}', [err(f'{faux}={{{{{autre}}}}}', 'Mauvais axe', f'Le vecteur est {dir_} : en le suivant à partir de A, quelle coordonnée ne change pas ?'),
                                                        err(f'{faux}={{{{{val}}}}}', 'Mauvaise lettre', f'C\'est l\'{mot} des points qui est toujours la même : quelle lettre la désigne ?')])],
                     [f'Le vecteur ${U}$ est {dir_} : tous les points de $d$ ont la même {mot} que $A$, ${{{{{val}}}}}$.', f'Une équation de $d$ est ${bon}={{{{{val}}}}}$.'], H17, NZ)


modele('O17b-point-et-vecteur-axe', 'Trouver une équation d\'une droite avec un point et un vecteur directeur : cas 2', 'Une coordonnée du vecteur est nulle.', '2-440',
       [vecteur_axe(True), vecteur_axe(False)], [{'xa': 3, 'ya': -2, 'u': 4}, {'xa': -1, 'ya': 5, 'u': -3}], delay=60)

# --- Objectif 18 : parallèle passant par un point -------------------------------------------------------------
H18 = 'Deux droites parallèles ont la même pente ou des vecteurs directeurs colinéaires. Il reste à passer par $A$.'
MEME = 'Équation de l\'autre droite', 'C\'est l\'équation de la droite donnée : la parallèle doit passer par A.'


def d18(donnee):
    return f'La droite $d$ passe par le point ${A}$ et est parallèle à la droite {donnee}.\n\nUne équation de $d$ est $?$.'


def par_reduite(m, ecrite, variables, conditions):
    p = f'ya-{m}*xa'
    return point_pente(d18(f'$d\'$ d\'équation $y={ecrite}x{{{{r;+}}}}$'), m, ecrite, [*variables, var('r', '1..9;±')], conditions + [f'r != {p}', 'r != ya', f'r != ya+{m}*xa'],
                       [err(red(m, 'r'), *MEME)], [f'$d$ et $d\'$ sont parallèles : elles ont la même pente, ${ecrite}$.'], H18)


modele('O18a-parallele-reduite', 'Trouver une équation de la parallèle à une droite passant par un point : cas 1', 'La droite est donnée par son équation réduite.', '2-441',
       [par_reduite('m', '{{m}}', [var('m', '2..6;±')], []), par_reduite('(n/q)', FR, QN, IRR)], [{'m': 4, 'r': -7, 'xa': 3, 'ya': 2}, {'q': 2, 'n': -3, 'r': 6, 'xa': 1, 'ya': -5}], delay=90)
K = '-(a*xa+b*ya)'
modele('O18b-parallele-cartesienne', 'Trouver une équation de la parallèle à une droite passant par un point : cas 2', 'La droite est donnée par une équation cartésienne.', '2-441',
       [variation(d18('$d\'$ d\'équation $' + carte('a', 'b', 'c') + '$'), [*XY, var('a', '2..6;±'), var('b', '2..6;±'), var('c', '1..9;±')],
                  [equation(f'{{{{a}}}}x{{{{b;+}}}}y{E(K, "+")}=0', [err(carte('a', 'b', 'c'), *MEME), err(f'{{{{a}}}}x{{{{b;+}}}}y{E("a*xa+b*ya", "+")}=0', 'Signe du terme constant', 'Vérifie le terme constant : les coordonnées de A doivent vérifier ton équation.')])],
                  ['Les deux droites sont parallèles : $d$ a une équation de la forme ${{a}}x{{b;+}}y+c=0$, avec les mêmes coefficients de $x$ et de $y$.',
                   f'$A$ est sur $d$ : ${{{{a}}}}\\times{{{{xa;()}}}}{{{{b;+}}}}\\times{{{{ya;()}}}}+c=0$, donc $c={E(K)}$.', f'Une équation de $d$ est ${{{{a}}}}x{{{{b;+}}}}y{E(K, "+")}=0$.'], H18, NZ + [f'{K} != 0', f'c != {K}', 'c != a*xa+b*ya'])],
       [[{'xa': 2, 'ya': -3, 'a': 4, 'b': 5, 'c': 1}, {'xa': -1, 'ya': 4, 'a': -3, 'b': 2, 'c': 6}]], delay=90)
modele('O18c-parallele-deux-points', 'Trouver une équation de la parallèle à une droite passant par un point : cas 3', 'La droite est donnée par deux points.', '2-441',
       [variation(f'Dans un repère, on considère les points ${A}$, ${point("B", "{{xb}}", "{{yb}}")}$ et ${point("C", "{{xc}}", "{{yc}}")}$. La droite $d$ passe par $A$ et est parallèle à la droite $(BC)$.\n\nUne équation de $d$ est $?$.',
                  [*XY, var('xb', '-6..6'), var('yb', '-6..6'), var('dx', '1..4;±'), var('dy', '1..5;±'), var('xc', 'eval:xb+dx'), var('yc', 'eval:yb+dy')],
                  [equation(passant('dx', 'dy'), [err(passant('dx', 'dy', 'xb', 'yb'), 'Équation de (BC)', 'C\'est une équation de la droite (BC) : la parallèle doit passer par A.'), err(passant('dy', 'dx'), *INV), err(passant('dx', '-dy'), *SGN)])],
                  ['Les droites sont parallèles, elles ont la même pente : $m=\\dfrac{y_C-y_B}{x_C-x_B}=\\dfrac{ {{dy}} }{ {{dx}} }=' + E('dy/dx') + '$.',
                   f'$A$ est sur $d$ : ${{{{ya}}}}={E("dy/dx")}\\times{{{{xa;()}}}}+p$, donc $p={E("ya-dy/dx*xa")}$.', f'Une équation de $d$ est ${red("dy/dx", "ya-dy/dx*xa")}$.'], H18,
                  NZ + ['abs(dx) != abs(dy)', 'dx*ya-dy*xa != 0', 'dx*(yb-ya)-dy*(xb-xa) != 0'])],
       [[{'xa': 1, 'ya': 4, 'xb': -2, 'yb': 3, 'dx': 2, 'dy': -6}, {'xa': -3, 'ya': 2, 'xb': 0, 'yb': -1, 'dx': 3, 'dy': 2}]], delay=120)

# --- Objectif 19 : droite parallèle à un axe ------------------------------------------------------------------
def axe(ordonnees):
    bon, faux, val, autre = ('x', 'y', 'xa', 'ya') if ordonnees else ('y', 'x', 'ya', 'xa')
    mot, nom = ('abscisse', 'ordonnées') if ordonnees else ('ordonnée', 'abscisses')
    return variation(f'La droite $d$ passe par le point ${A}$ et est parallèle à l\'axe des {nom}.\n\nL\'équation réduite de $d$ est $?$.', XY,
                     [equation(f'{bon}={{{{{val}}}}}', [err(f'{faux}={{{{{autre}}}}}', 'Mauvais axe', f'Cette droite est parallèle à l\'autre axe : fais un petit dessin.'),
                                                        err(f'{faux}={{{{{val}}}}}', 'Mauvaise lettre', f'C\'est l\'{mot} des points qui est toujours la même : quelle lettre la désigne ?')], 'reduite')],
                     [f'Tous les points de $d$ ont la même {mot} que $A$, ${{{{{val}}}}}$. L\'équation réduite de $d$ est ${bon}={{{{{val}}}}}$.'], 'Fais un petit dessin : quelle coordonnée est la même pour tous les points de $d$ ?', NZ)


modele('O19a-ecrire-parallele-axe', 'Trouver l\'équation d\'une droite parallèle à un axe : cas 1', 'Écrire l\'équation.', '2-439', [axe(True), axe(False)], [{'xa': 4, 'ya': -3}, {'xa': -2, 'ya': 5}], delay=30)
DESCR = [f'parallèle à l\'axe des {a} et passe par le point ${p}$' for a, p in [('ordonnées', '({{k}}\\,;\\,0)'), ('abscisses', '(0\\,;\\,{{k}})'), ('ordonnées', '(0\\,;\\,{{k}})'), ('abscisses', '({{k}}\\,;\\,0)')]]


def decrire(verticale):
    lettre, mot = ('x', 'abscisse') if verticale else ('y', 'ordonnée')
    juste, axe_faux, pt_faux, tout = (0, 1, 2, 3) if verticale else (1, 0, 3, 2)
    e = {axe_faux: ('Mauvais axe', f'Tous les points de cette droite ont la même {mot} : place-en deux pour voir sa direction.'), pt_faux: ('Point pas sur la droite', 'La direction est bonne, mais ce point ne vérifie pas l\'équation.'),
         tout: ('Direction fausse', f'Tous les points de cette droite ont la même {mot} : place-en deux pour voir sa direction.')}
    return qcm(f'La droite d\'équation ${lettre}={{{{k}}}}$ est :', DESCR, juste, e, [var('k', '2..9;±')],
               [f'Tous les points de cette droite ont l\'{mot} ${{{{k}}}}$ : elle est parallèle à l\'axe des {"ordonnées" if verticale else "abscisses"} et passe par ${"({{k}}\\,;\\,0)" if verticale else "(0\\,;\\,{{k}})"}$.'],
               'Écris les coordonnées de deux points qui vérifient l\'équation, puis place-les.')


modele('O19b-decrire-parallele-axe', 'Trouver l\'équation d\'une droite parallèle à un axe : cas 2', 'De l\'équation à la droite.', '2-439', [decrire(True), decrire(False)], [{'k': 3}, {'k': -4}], delay=30)
