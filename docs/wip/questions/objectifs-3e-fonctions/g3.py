"""Groupe « Courbes » : O11a, O12a.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions/g3.py scripts/questions/3e-objectifs-fonctions-courbes
"""
import sys

from base3 import *  # noqa: F403

modele = groupe(sys.argv[1], IMAGES3, N3)

# --- O11a : placer les points d'un tableau déjà rempli (geste : specs à la main) -----------------------------
P = 'ABCD'
XS = [['-4..-3', '-2..-1', '1..2', '3..4'], ['-3..-2', '0', '2', '4']]


def placer(domaines):
    xs, ys = ['{{x%d}}' % j for j in range(1, 5)], ['{{y%d}}' % j for j in range(1, 5)]
    repere = 'x: -5 ; 5\ny: -5 ; 5\ngrille: 1 ; 1\n'
    points = [f'{p}({x} ; {y})' for p, x, y in zip(P, xs, ys)]
    return variation('Voici un tableau de valeurs d\'une fonction $f$.\n\n' + tableau(xs, ys)
                     + '\n\nPlace les points $A$, $B$, $C$ et $D$ de la courbe de $f$, dans l\'ordre du tableau.\n\n```courbe\n' + repere + 'placer: '
                     + ' ; '.join(f'{p}=({x} ; {y})' for p, x, y in zip(P, xs, ys)) + '\ntaille: moyenne\ndescription: Repère gradué de 1 en 1 sur les deux axes.\n```',
                     [var(f'x{j}', d) for j, d in enumerate(domaines, 1)] + [var(f'y{j}', '-4..4') for j in range(1, 5)], [],
                     ['Chaque colonne donne un point : $x$ est son abscisse, $f(x)$ est son ordonnée. La première colonne donne $A({{x1}}\\,;{{y1}})$.',
                      '```courbe\n' + repere + 'points: ' + ', '.join(points) + '\ntaille: moyenne\ndescription: Les quatre points A, B, C et D de la courbe de f.\n```'],
                     'Lis le tableau colonne par colonne : le nombre du haut se place sur l\'axe horizontal, celui du bas sur l\'axe vertical.', [f'x{j} != y{j}' for j in range(1, 5)])


def spec_points(vi, jeu, echange=None):
    rep = []
    for j in range(1, 5):
        x, y = jeu[f'x{j}'], jeu[f'y{j}']
        rep.append(f'{y};{x}' if j == echange else f'{x};{y}')
    return spec('coordonnées échangées' if echange else 'juste', vi, rep, 'incorrect' if echange else 'correct', jeu)


J1 = {'x1': -3, 'x2': -1, 'x3': 2, 'x4': 4, 'y1': 2, 'y2': -4, 'y3': 0, 'y4': 3}
J2 = {'x1': -2, 'x2': 0, 'x3': 2, 'x4': 4, 'y1': 1, 'y2': -3, 'y3': -1, 'y4': 2}
modele('O11a-placer-tableau', 'Placer les points d\'un tableau de valeurs', 'Tableau déjà rempli, quatre points à placer.', '3-039',
       [placer(XS[0]), placer(XS[1])], [J1, J2], [spec_points(0, J1), spec_points(0, J1, 1), spec_points(1, J2), spec_points(1, J2, 2)], noeud=GEN3, delay=60)

# --- O12a : un point est-il sur la courbe ? -------------------------------------------------------------------
H12 = 'Calcule l\'image de l\'abscisse, puis compare-la à l\'ordonnée du point.'
VP = [var('a', '2..5;±'), var('b', '1..9;±'), var('n', '-4..-1')]


def point(juste, y, etape):
    image = case('{{eval:a*n+b}}', [err('{{eval:-a*n+b}}', 'Signe du produit', 'Vérifie le signe du produit : ${{a}}$ est multiplié par un nombre négatif.'), err('{{eval:a*n}}', 'Terme constant oublié', 'Ton produit est juste ; il reste à ajouter ${{b}}$.')])
    faux = err('1', 'Oui pris pour non', 'Compare l\'image trouvée à l\'ordonnée de $A$ : elles sont égales.') if juste == 0 else err('0', 'Non pris pour oui', 'Compare l\'image trouvée à l\'ordonnée de $A$ : elles sont différentes.')
    return variation(DEF3 % '{{a}}x{{b;+}}' + '\n\n$f({{n}})=?$\n\nLe point $A({{n}}\\,;{{y}})$ est-il sur la courbe de $f$ ?\n\n' + choix(['Oui', 'Non'], melanger=False), VP + [var('y', 'eval:' + y)],
                     [image, case(str(juste), [faux])], ['$f({{n}})={{a}}\\times({{n}}){{b;+}}={{eval:a*n+b}}$.', etape], H12, differents('a*n+b', '-a*n+b', 'a*n') + ([] if juste == 0 else ['y != a*n+b']))


NON = 'L\'ordonnée de $A$ est ${{y}}$, et non ${{eval:a*n+b}}$ : le point $A$ n\'est pas sur la courbe.'
modele('O12a-point-premier-degre', 'Un point est-il sur la courbe ? Formule du premier degré', 'Calculer une image, puis conclure.', '3-039',
       [point(0, 'a*n+b', 'C\'est l\'ordonnée de $A$ : le point $A$ est sur la courbe.'), point(1, '-a*n+b', NON), point(1, 'a*(n+b)', NON)],
       [{'a': 3, 'b': -1, 'n': -2}, {'a': 2, 'b': 5, 'n': -3}, {'a': -2, 'b': 3, 'n': -1}], noeud=COURBE3, delay=60)
