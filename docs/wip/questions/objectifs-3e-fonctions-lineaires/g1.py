"""Groupe « Calculer avec une fonction linéaire » : O1a, O1b, O2a, O3a, O3b, O4a, O4b, O4c.

Usage : python3 docs/wip/questions/objectifs-3e-fonctions-lineaires/g1.py scripts/questions/3e-objectifs-fonctions-lineaires-calculer
"""
import sys

from lineaire import *  # noqa: F403

modele = groupe(sys.argv[1], LIN)

# --- O1a, O1b : reconnaître à la formule ---------------------------------------------------------------------
COCHE = 'Coche toutes les fonctions linéaires.'
H1 = 'Une fonction linéaire multiplie toujours $x$ par le même nombre, et n\'ajoute rien.'
REGLE = 'Une fonction linéaire s\'écrit $f(x)=ax$ : on multiplie $x$ par un nombre fixe, sans rien ajouter.'
AJOUT = ('Nombre ajouté', 'Un nombre est ajouté ou soustrait : l\'image de zéro n\'est pas zéro.')
CARRE = ('Carré', 'Ici, on multiplie le carré de $x$, pas $x$ : ce n\'est pas linéaire.')
INV = ('Division par x', 'Ici, on divise par $x$ au lieu de le multiplier par un nombre.')


def m(formule):
    return '$x \\mapsto ' + formule + '$'


AB = [var('a', '2..9'), var('b', '2..9')]
modele('O1a-formule-simple', 'Reconnaître des fonctions linéaires à leur formule : cas 1', 'Coefficient visible.', '3-041', [
    cocher(COCHE, [m('{{a}}x'), m('-{{b}}x'), m('{{a}}x+{{b}}'), m('{{a}}x^2'), m(frac('{{b}}', 'x'))], [0, 1], {2: AJOUT, 3: CARRE, 4: INV}, AB,
           [REGLE, '$x \\mapsto {{a}}x$ et $x \\mapsto -{{b}}x$ sont linéaires, de coefficients ${{a}}$ et $-{{b}}$.',
            'Les autres ne le sont pas : l\'une ajoute un nombre, l\'autre utilise $x^2$ et la dernière divise par $x$.'], H1, differents('a', 'b')),
    cocher(COCHE, [m('{{eval:k/10;d}}x'), m('-{{a}}x'), m('{{b}}x'), m('{{a}}x-{{b}}'), m('{{b}}x^2')], [0, 1, 2], {3: AJOUT, 4: CARRE}, [*AB, var('k', '2..9')],
           [REGLE, '$x \\mapsto {{eval:k/10;d}}x$, $x \\mapsto -{{a}}x$ et $x \\mapsto {{b}}x$ sont linéaires.',
            'Les deux autres ne le sont pas : l\'une soustrait un nombre et l\'autre utilise $x^2$.'], H1, differents('a', 'b')),
], [{'a': 3, 'b': 5}, {'a': 4, 'b': 7, 'k': 6}], delay=45)

H1B = 'Cherche si la formule peut s\'écrire « un nombre fois $x$ », sans rien d\'autre.'
modele('O1b-formule-deguisee', 'Reconnaître des fonctions linéaires à leur formule : cas 2', 'Coefficient caché.', '3-041', [
    cocher(COCHE, [m(frac('x', '{{b}}')), m('{{a}}x-{{b}}x'), m('{{a}}-x'), m('x+{{b}}')], [0, 1], {2: AJOUT, 3: AJOUT}, [var('b', '2..5'), var('d', '2..5'), var('a', 'eval:b+d')],
           [REGLE, '$' + frac('x', '{{b}}') + '=' + frac('1', '{{b}}') + '\\times x$ : cette fonction est linéaire.', '${{a}}x-{{b}}x={{d}}x$ : celle-ci aussi.',
            '$x \\mapsto {{a}}-x$ et $x \\mapsto x+{{b}}$ ajoutent un nombre : elles ne sont pas linéaires.'], H1B),
    cocher(COCHE, [m('-x'), m('{{a}}(x+{{b}})-{{eval:a*b}}'), m(frac('x+{{a}}', '{{b}}')), m('{{b}}'), m('{{b}}-{{a}}x')], [0, 1],
           {2: AJOUT, 3: ('Fonction constante', 'Cette fonction donne toujours le même nombre : elle ne multiplie pas $x$.'), 4: AJOUT}, [var('a', '2..6'), var('b', '2..6')],
           [REGLE, '$-x=-1\\times x$ : cette fonction est linéaire.', '${{a}}(x+{{b}})-{{eval:a*b}}={{a}}x+{{eval:a*b}}-{{eval:a*b}}={{a}}x$ : celle-ci aussi.',
            'Les autres ne le sont pas : l\'image de $0$ n\'y est pas $0$.'], H1B, differents('a', 'b')),
], [{'b': 3, 'd': 2}, {'a': 3, 'b': 2}], delay=60)

# --- O2a : image, coefficient en fraction ---------------------------------------------------------------------
H2 = 'Remplace $x$ par ${{n}}$ : on prend la fraction de ce nombre. Simplifie avant de multiplier si tu peux.'


def image(signe, n, variables, conditions=()):
    s, c = ('-' if signe < 0 else ''), ('-p' if signe < 0 else 'p')
    return variation(DEF % (s + frac() + 'x') + '\n\n$f({{n}})=?$', variables + [var('n', n)], [nombre('{{eval:%s*n/q}}' % c, [
        err('{{eval:%s*n}}' % c, 'Division oubliée', 'Tu as multiplié par le numérateur ; il reste à diviser par ${{q}}$.'),
        err('{{eval:%sq*n/p}}' % s, 'Fraction renversée', 'Tu as renversé la fraction : on multiplie par ${{p}}$ et on divise par ${{q}}$.'),
        err('{{eval:-(%s)*n/q}}' % c, 'Signe', 'Vérifie le signe du produit.')])],
        ['On remplace $x$ par ${{n}}$ : $f({{n}})=' + s + frac() + '\\times{{eval:n;()}}$.', '$f({{n}})={{eval:%s*n/q}}$.' % c], H2,
        ['gcd(p, q) == 1', 'p != q', *differents('%s*n/q' % c, '%s*n' % c, '%sq*n/p' % ('-1*' if s else ''), '-1*(%s)*n/q' % c), *conditions])


PQ = [var('p', '2..7'), var('q', '2..6')]
M = [*PQ, var('k', '2..5')]
modele('O2a-image-fraction', 'Calculer une image par une fonction linéaire : coefficient en fraction', 'Nombre positif ou négatif.', '3-064', [
    image(1, 'eval:k*q', M), image(1, 'eval:-k*q', M), image(-1, 'eval:k*q', M), image(1, '2..7', PQ, ['gcd(n, q) == 1']),
], [{'p': 2, 'q': 3, 'k': 4}, {'p': 3, 'q': 4, 'k': 2}, {'p': 5, 'q': 2, 'k': 3}, {'p': 2, 'q': 3, 'n': 5}], delay=45)

# --- O3a, O3b : antécédent --------------------------------------------------------------------------------------
H3 = 'L\'antécédent est le nombre $x$ tel que $f(x)={{k}}$ : il reste une équation à résoudre.'
CHERCHE = '\n\nL\'antécédent de ${{k}}$ par $f$ est $?$.'
IMAGE = ('Image calculée', 'Tu as calculé l\'image de ce nombre : ici, il est le résultat.')
modele('O3a-antecedent-entier', 'Calculer un antécédent par une fonction linéaire : cas 1', 'Coefficient entier.', '3-064', [
    variation(DEF % '{{a}}x' + CHERCHE, [var('a', a), var('n', n), var('k', 'eval:a*n')], [nombre('{{n}}', [
        err('{{eval:a*k}}', *IMAGE), err('{{eval:k-a}}', 'Soustraction', 'Tu as soustrait le coefficient : il multiplie $x$, donc il faut diviser.'),
        err('{{eval:-n}}', 'Signe', 'Vérifie le signe du quotient.')])],
        ['On cherche $x$ tel que ${{a}}x={{k}}$.', '$x=' + frac('{{k}}', '{{a}}') + '={{n}}$.'], H3, differents('n', 'a*k', 'k-a', '-n'))
    for a, n in [('2..9', '3..9'), ('2..9', '-9..-2'), ('-9..-2', '2..9'), ('-9..-2', '-9..-2')]
], [{'a': 4, 'n': 7}, {'a': 5, 'n': -3}, {'a': -3, 'n': 6}, {'a': -6, 'n': -4}], delay=40)


def antecedent(signe):
    s = '-' if signe < 0 else ''
    return variation(DEF % (s + frac() + 'x') + CHERCHE, [*PQ, var('m', '2..6'), var('k', 'eval:%sp*m' % s), var('n', 'eval:q*m')], [nombre('{{eval:%sk*q/p}}' % s, [
        err('{{eval:%sk*p/q}}' % s, *IMAGE), err('{{eval:k*q}}', 'Numérateur oublié', 'Tu as multiplié par ${{q}}$ ; il reste à diviser par ${{p}}$.'),
        err('{{eval:k/p}}', 'Dénominateur oublié', 'Tu as divisé par ${{p}}$ ; il reste à multiplier par ${{q}}$.')])],
        ['On cherche $x$ tel que $' + s + frac() + 'x={{k}}$.', 'Diviser par une fraction, c\'est multiplier par son inverse : $x={{k}}\\times\\left(' + s + frac('{{q}}', '{{p}}') + '\\right)={{n}}$.'
         if s else 'Diviser par une fraction, c\'est multiplier par son inverse : $x={{k}}\\times' + frac('{{q}}', '{{p}}') + '={{n}}$.'], H3,
        ['gcd(p, q) == 1', 'p != q', *differents('%sk*q/p' % ('-1*' if s else ''), '%sk*p/q' % ('-1*' if s else ''), 'k*q', 'k/p')])


modele('O3b-antecedent-fraction', 'Calculer un antécédent par une fonction linéaire : cas 2', 'Coefficient en fraction ou décimal.', '3-064', [
    antecedent(1), antecedent(-1),
    variation(DEF % '{{eval:c/2;d}}x' + CHERCHE.replace('{{k}}', '{{eval:k;d}}'), [var('c', '1|3|5|7'), var('n', '2..9;±'), var('k', 'eval:c*n/2')], [nombre('{{n}}', [
        err('{{eval:k*c/2}}', *IMAGE), err('{{eval:k-c/2}}', 'Soustraction', 'Tu as soustrait le coefficient : il multiplie $x$, donc il faut diviser.'),
        err('{{eval:n/10}}', 'Virgule', 'Vérifie la place de la virgule dans ta division.')])],
        ['On cherche $x$ tel que ${{eval:c/2;d}}x={{eval:k;d}}$.', '$x=' + frac('{{eval:k;d}}', '{{eval:c/2;d}}') + '={{n}}$.'], H3.replace('{{k}}', '{{eval:k;d}}'),
        differents('n', 'c*n*c/4', 'c*n/2-c/2', 'n/10')),
], [{'p': 2, 'q': 3, 'm': 4}, {'p': 3, 'q': 5, 'm': 2}, {'c': 5, 'n': 6}], delay=60)

# --- O4a, O4b, O4c : trouver la formule -------------------------------------------------------------------------
H4 = 'Une fonction linéaire s\'écrit $f(x)=ax$. Cherche le nombre $a$ par lequel on a multiplié pour passer de $x$ à $f(x)$.'
FDEX = '\n\n$f(x)=?$'
RENV = ('Quotient renversé', 'Tu as renversé le quotient : on divise l\'image par le nombre de départ.')
ADD = ('Addition', 'Tu as ajouté un nombre : une fonction linéaire multiplie, elle n\'ajoute pas.')
PRIS = ('Image prise comme coefficient', 'Ce nombre est une image : pour trouver le coefficient, divise-la par le nombre de départ.')


def coefficient(n, a):
    return variation(LINEAIRE % ('{{n}}', '{{eval:a*n}}') + FDEX, [var('n', n), var('a', a)], [expression('{{a}}x', [
        err('\\frac{x}{ {{a}} }', *RENV), err('x{{eval:a*n-n;+}}', *ADD), err('{{eval:a*n}}x', *PRIS)])],
        ['$f(x)=ax$, donc $a\\times{{eval:n;()}}={{eval:a*n}}$.', '$a=' + frac('{{eval:a*n}}', '{{n}}') + '={{a}}$, donc $f(x)={{a}}x$.'], H4)


modele('O4a-formule-coefficient-entier', 'Trouver la formule d\'une fonction linéaire : cas 1', 'Coefficient entier.', '3-043',
       [coefficient('2..6', '2..9'), coefficient('2..6', '-9..-2'), coefficient('-6..-2', '2..9'), coefficient('-6..-2', '-9..-2')],
       [{'n': 3, 'a': 5}, {'n': 3, 'a': -4}, {'n': -2, 'a': 7}, {'n': -5, 'a': -3}], delay=45)


def non_entier(signe):
    s = '-' if signe < 0 else ''
    return variation(LINEAIRE % ('{{eval:q*m}}', '{{eval:%sp*m}}' % s) + FDEX, [var('p', '1..7'), var('q', '2..7'), var('m', '2..4')], [expression(s + '\\frac{ {{p}} }{ {{q}} }x', [
        err(s + '\\frac{ {{q}} }{ {{p}} }x', *RENV), err('x{{eval:%sp*m-q*m;+}}' % s, *ADD), err('{{eval:%sp*m}}x' % s, *PRIS)])],
        ['$f(x)=ax$, donc $a\\times{{eval:q*m}}={{eval:%sp*m}}$.' % s, '$a=' + frac('{{eval:%sp*m}}' % s, '{{eval:q*m}}') + '=' + s + frac() + '$, donc $f(x)=' + s + frac() + 'x$.'], H4,
        ['gcd(p, q) == 1'])


modele('O4b-formule-coefficient-non-entier', 'Trouver la formule d\'une fonction linéaire : cas 2', 'Coefficient non entier.', '3-043',
       [non_entier(1), non_entier(-1)], [{'p': 2, 'q': 3, 'm': 2}, {'p': 5, 'q': 4, 'm': 2}], delay=60)

modele('O4c-formule-tableau', 'Trouver la formule d\'une fonction linéaire : tableau de valeurs', 'Images données dans un tableau.', '3-043', [
    variation('La fonction $f$ est linéaire. Voici un tableau de valeurs de $f$.\n\n' + tableau(['{{n}}', '{{r}}'], [ev % 'n', ev % 'r']) + FDEX,
              [*variables, var('n', n), var('r', r)], [expression(attendu, [err('\\frac{x}{ ' + co + ' }', *RENV), err('x{{eval:%s-n;+}}' % brut, *ADD), err((ev % 'n') + 'x', *PRIS)])],
              ['Dans chaque colonne, on passe de $x$ à $f(x)$ en multipliant par le même nombre $a$.', '$a=' + frac(ev % 'n', '{{n}}') + '=' + co + '$, donc $f(x)=' + co + 'x$.'], H4, conditions)
    for variables, n, r, ev, brut, co, attendu, conditions in [
        ([var('a', '2..9')], '2..5', '6..9', '{{eval:a*%s}}', 'a*n', '{{a}}', '{{a}}x', []),
        ([var('a', '-9..-2')], '2..5', '6..9', '{{eval:a*%s}}', 'a*n', '{{a}}', '{{a}}x', []),
        ([var('c', '3|5|7|9')], '2|4', '6|8|10', '{{eval:c*%s/2}}', 'c*n/2', '{{eval:c/2;d}}', '{{eval:c/2;d}}x', [])]
], [{'a': 4, 'n': 3, 'r': 7}, {'a': -5, 'n': 2, 'r': 6}, {'c': 5, 'n': 4, 'r': 6}], delay=45)
