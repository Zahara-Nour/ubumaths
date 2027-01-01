"""Groupe « La droite d'une fonction affine » : O6a, O7a, O7b, O8a.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions-affines/g2.py scripts/questions/3e-objectifs-fonctions-affines-droite
"""
import sys

from affines import *  # noqa: F403

modele = groupe(sys.argv[1], DROITE)

# --- O6a : cocher les tracés ----------------------------------------------------------------------------------------
Q6 = 'Coche les tracés qui représentent une fonction affine.'
H6 = 'Quelle forme a toujours la représentation graphique d\'une fonction affine ?'
COURBE6 = 'Courbe', 'Ce tracé n\'est pas une droite.'
BRISEE = 'Ligne brisée', 'Ce tracé change de direction : ce n\'est pas une seule droite.'
TEINTES = ['bleu', 'rouge', 'vert', 'orange']


def traces(lignes, justes, erreurs, variables, etapes, conditions=None):
    corps = '\n'.join(f'{nom}(x) = {f}   {t}   nom=d_{i}' for i, (nom, f, t) in enumerate(zip('fghk', lignes, TEINTES), 1))
    return coches(Q6 + '\n\n' + courbe('-6 ; 6', '-6 ; 6', corps, 'Quatre tracés d1, d2, d3 et d4 dans un même repère.'), ['$d_%d$' % i for i in range(1, 5)], justes, erreurs, variables, etapes, H6, conditions, melanger=False)


modele('O6a-cocher-traces', 'Cocher les tracés qui représentent une fonction affine', 'Droites, parabole, ligne brisée.', '3-044',
       [traces(['({{a}})*x+({{b}})', '0.5*x^2-5', '{{c}}', 'abs(x+3)-3'], (0, 2), {1: COURBE6, 3: BRISEE}, [var('a', '1|2|-1|-2'), var('b', '-2..2'), var('c', '3|4|5')],
               ['Une fonction affine est représentée par une droite.', '$d_1$ et $d_3$ sont des droites ; $d_3$ est horizontale, elle représente une fonction constante, qui est affine.', '$d_2$ est une courbe et $d_4$ est une ligne brisée : ces tracés ne représentent pas une fonction affine.']),
        traces(['4-abs(x-2)', '({{a}})*x-{{b}}', '({{c}})*x', '5-0.5*(x+2)^2'], (1, 2), {0: BRISEE, 3: COURBE6}, [var('a', '-2|-1'), var('b', '1..3'), var('c', '1|2')],
               ['Une fonction affine est représentée par une droite.', '$d_2$ et $d_3$ sont des droites ; $d_3$ passe par l\'origine, elle représente une fonction linéaire, qui est affine.', '$d_1$ est une ligne brisée et $d_4$ est une courbe : ces tracés ne représentent pas une fonction affine.']),
        traces(['0.1*x^3-2', 'abs(x-1)-5', '{{c}}', '({{a}})*x+({{b}})'], (2, 3), {0: COURBE6, 1: BRISEE}, [var('a', '-2|-1'), var('b', '-2..2'), var('c', '3|4|5')],
               ['Une fonction affine est représentée par une droite.', '$d_3$ et $d_4$ sont des droites ; $d_3$ est horizontale, elle représente une fonction constante, qui est affine.', '$d_1$ est une courbe et $d_2$ est une ligne brisée : ces tracés ne représentent pas une fonction affine.'])],
       [{'a': 1, 'b': 2, 'c': 4}, {'a': -2, 'b': 1, 'c': 1}, {'a': -1, 'b': 2, 'c': 3}], delay=45)

# --- O7 : cocher les points de la droite --------------------------------------------------------------------------------
Q7 = DEFA + '\n\nCoche les points qui sont sur la droite qui représente $f$.'
H7 = 'Un point est sur la droite si l\'image de son abscisse est égale à son ordonnée.'
P = '$(%s\\,;%s)$'
INV = 'Coordonnées échangées', 'Tu as échangé les deux coordonnées : c\'est l\'image de l\'abscisse qui donne l\'ordonnée.'
VERIF = 'Recalcule l\'image de l\'abscisse : elle n\'est pas égale à l\'ordonnée.'
modele('O7a-cocher-points-entier', 'Cocher les points de la droite d\'une fonction affine : cas 1', 'Coefficient directeur entier.', '3-066',
       [coches(Q7 % '{{a}}x{{b;+}}', [P % ('{{n}}', '{{eval:a*n+b}}'), P % ('{{m}}', '{{eval:a*m+b}}'), P % ('{{eval:a*n+b}}', '{{n}}'), P % ('{{p}}', '{{eval:-a*p+b}}'), P % ('0', '{{a}}')], (0, 1),
               {2: INV, 3: ('Signe du produit', VERIF + ' Attention au signe du produit.'), 4: ('Nombres échangés', 'L\'image de $0$ est l\'ordonnée à l\'origine, pas le coefficient directeur.')},
               [var('a', '2..4;±'), var('b', '1..6;±'), var('n', '-4..-1'), var('m', '1..4'), var('p', '-5..-1')],
               ['On calcule l\'image de chaque abscisse.', '$f({{n}})={{a}}\\times({{n}}){{b;+}}={{eval:a*n+b}}$ et $f({{m}})={{a}}\\times{{m}}{{b;+}}={{eval:a*m+b}}$ donc ces deux points sont sur la droite.',
                '$f({{eval:a*n+b}})={{eval:a*(a*n+b)+b}}$, $f({{p}})={{eval:a*p+b}}$ et $f(0)={{b}}$ donc les trois autres points n\'y sont pas.'], H7,
               ['a != b', 'p != n', 'a*n+b != 0', 'a*n+b != n', 'a*(a*n+b)+b != n', 'a*n+b != p', 'a*n+b != m'])],
       [{'a': 2, 'b': 3, 'n': -1, 'm': 2, 'p': -3}], delay=75)


def points_fraction(signe):
    s = '-' if signe else ''
    f = ('{{b}}-' if signe else '') + '\\dfrac{ {{k}} }{ {{q}} }x' + ('' if signe else '{{b;+}}')
    return coches(Q7 % f, [P % ('{{q}}', '{{eval:%sk+b}}' % s), P % ('{{eval:-q*t}}', '{{eval:-(%sk*t)+b}}' % s), P % ('{{k}}', '{{eval:%sq+b}}' % s), P % ('1', '{{eval:%sk+b}}' % s), P % ('{{eval:%sk+b}}' % s, '{{q}}')], (0, 1),
                  {2: ('Fraction renversée', VERIF + ' Attention à ne pas renverser la fraction.'), 3: ('Dénominateur oublié', VERIF + ' N\'oublie pas de diviser par le dénominateur.'), 4: INV},
                  [var('q', '2..5'), var('k', '2..5'), var('b', '1..6;±'), var('t', '1..2')],
                  ['On calcule l\'image de chaque abscisse.', '$f({{q}})={{eval:%sk}}{{b;+}}={{eval:%sk+b}}$ et $f({{eval:-q*t}})={{eval:-(%sk*t)}}{{b;+}}={{eval:-(%sk*t)+b}}$ donc ces deux points sont sur la droite.' % (s, s, s, s),
                   'Les trois autres points n\'y sont pas : l\'image de leur abscisse n\'est pas égale à leur ordonnée.'], H7,
                  ['gcd(k,q) == 1', f'{s}k+b != q', f'{s}k+b != 1', f'{s}k*({s}k+b)+b*q != q*q', f'{s}k+b != k', f'{s}k+b != -q*t'])


modele('O7b-cocher-points-fraction', 'Cocher les points de la droite d\'une fonction affine : cas 2', 'Coefficient directeur en fraction.', '3-066',
       [points_fraction(False), points_fraction(True)], [{'q': 3, 'k': 2, 'b': 4, 't': 1}, {'q': 4, 'k': 3, 'b': -2, 't': 1}], delay=90)

# --- O8a : tracer une droite horizontale (geste : specs à la main) ----------------------------------------------------------
REPERE = 'x: -6 ; 6\ny: -6 ; 6\ngrille: 1 ; 1\n'


def horizontale(valeurs):
    return variation('La fonction $f$ est définie par $f(x)={{b}}$ pour tout nombre $x$.\n\nTrace la droite qui la représente : place deux de ses points.\n\n```courbe\n' + REPERE
                     + 'tracer: y = {{b}}\ntaille: moyenne\ndescription: Repère gradué de 1 en 1, de −6 à 6 sur les deux axes.\n```', [var('b', valeurs)], [],
                     ['Tous les nombres ont la même image. Par exemple, $f(0)={{b}}$ et $f(2)={{b}}$.', 'On place $A(0\\,;{{b}})$ et $B(2\\,;{{b}})$ donc la droite est horizontale.',
                      droite('0', '{{b}}', points='A(0 ; {{b}}), B(2 ; {{b}})', description='Droite horizontale représentant f et deux de ses points, A et B.')],
                     'Calcule l\'image de deux nombres, par exemple $0$ et $2$.')


def s8(vi, b):
    return [spec('juste', vi, f'0;{b}/2;{b}', 'correct', {'b': b}), spec('deux autres points', vi, f'-4;{b}/3;{b}', 'correct', {'b': b}),
            spec('droite verticale', vi, f'{b};0/{b};2', 'incorrect', {'b': b}), spec('droite par l\'origine', vi, f'0;0/1;{b}', 'incorrect', {'b': b})]


modele('O8a-tracer-constante', 'Tracer la droite d\'une fonction affine : cas 3', 'Fonction constante : droite horizontale.', '3-044', [horizontale('1..5'), horizontale('-5..-1')], [{'b': 4}, {'b': -3}],
       s8(0, 4) + s8(1, -3), delay=45)
