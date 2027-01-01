"""Groupe « L'expression d'une fonction affine » : O1a, O1b, O2a à O2c, O3b, O4a, O5a à O5c.

O3a n'existe pas : `3a5e4e20` (notion de fonction) pose déjà la question.
Usage : python3 docs/wip/questions/objectifs-3e-fonctions-affines/g1.py scripts/questions/3e-objectifs-fonctions-affines-expression
"""
import sys

from affines import *  # noqa: F403

modele = groupe(sys.argv[1], DROITE)

# --- O1 : reconnaître ---------------------------------------------------------------------------------------
Q1 = 'Coche les fonctions affines.'
H1 = 'Une fonction affine multiplie $x$ par un nombre, puis ajoute un nombre. Cherche celles qu\'on peut écrire $ax+b$.'
CARRE = ('Carré', 'Dans une fonction affine, $x$ n\'est pas au carré.')
DIVISE = ('Division par x', 'Ici, on divise par $x$ : ce n\'est pas multiplier $x$ par un nombre.')
S = '$x\\mapsto %s$'
V1 = [var('a', '2..9'), var('b', '2..9'), var('c', '2..9'), var('d', '1..9')]
J1 = {'a': 3, 'b': 5, 'c': 4, 'd': 2}
modele('O1a-reconnaitre', 'Cocher les fonctions affines : cas 1', 'Écritures directes, dans le désordre.', '3-044',
       [coches(Q1, [S % '{{b}}-{{a}}x', S % '\\dfrac{x}{ {{c}} }+{{d}}', S % '{{a}}x^2+{{d}}', S % '\\dfrac{ {{b}} }{x}+{{c}}'], (0, 1), {2: CARRE, 3: DIVISE}, V1,
               ['${{b}}-{{a}}x$ s\'écrit $ax+b$ avec $a=-{{a}}$ et $b={{b}}$ donc la fonction est affine.',
                '$\\dfrac{x}{ {{c}} }+{{d}}$ s\'écrit $ax+b$ avec $a=\\dfrac{1}{ {{c}} }$ et $b={{d}}$ donc la fonction est affine.',
                'Les deux autres ne sont pas affines : dans l\'une, $x$ est au carré ; dans l\'autre, on divise par $x$.'], H1),
        coches(Q1, [S % '-{{a}}x', S % '{{b}}', S % '{{c}}-x^2', S % '\\dfrac{ {{d}} }{x}'], (0, 1), {2: CARRE, 3: DIVISE}, V1,
               ['$-{{a}}x$ s\'écrit $ax+b$ avec $a=-{{a}}$ et $b=0$ donc la fonction est affine (et même linéaire).',
                'La fonction qui donne toujours ${{b}}$ s\'écrit $ax+b$ avec $a=0$ et $b={{b}}$ donc elle est affine (et même constante).',
                'Les deux autres ne sont pas affines : dans l\'une, $x$ est au carré ; dans l\'autre, on divise par $x$.'],
               'Dans $ax+b$, les nombres $a$ et $b$ peuvent être égaux à $0$.'),
        coches(Q1, [S % '\\dfrac{ {{a}}x-{{d}} }{ {{c}} }', S % '{{b}}+x', S % '\\dfrac{x^2}{ {{c}} }-{{d}}', S % '{{b}}-\\dfrac{ {{a}} }{x}'], (0, 1), {2: CARRE, 3: DIVISE}, V1,
               ['$\\dfrac{ {{a}}x-{{d}} }{ {{c}} }$ s\'écrit $ax+b$ avec $a=\\dfrac{ {{a}} }{ {{c}} }$ et $b=-\\dfrac{ {{d}} }{ {{c}} }$ donc la fonction est affine.',
                '${{b}}+x$ s\'écrit $ax+b$ avec $a=1$ et $b={{b}}$ donc la fonction est affine.',
                'Les deux autres ne sont pas affines : dans l\'une, $x$ est au carré ; dans l\'autre, on divise par $x$.'], H1, ['gcd(a,c) == 1', 'gcd(d,c) == 1'])],
       [J1, J1, {**J1, 'd': 1}], delay=60)

H1B = 'Développe et réduis chaque expression : reste-t-il un terme en $x^2$ ?'
RESTE = ('Terme en x² restant', 'Développe cette expression : le terme en $x^2$ ne disparaît pas.')
V1B = [var('a', '2..6'), var('b', '1..6'), var('c', '1..6'), var('m', '1..5'), var('n', '1..5')]
J1B = {'a': 3, 'b': 2, 'c': 4, 'm': 1, 'n': 5}
modele('O1b-reconnaitre-developper', 'Cocher les fonctions affines : cas 2', 'Il faut développer pour le savoir.', '3-044',
       [coches(Q1, [S % '{{a}}(x-{{b}})', S % '(x+{{c}})^2-x^2', S % 'x(x-{{b}})', S % '(x+{{m}})(x+{{n}})'], (0, 1), {2: RESTE, 3: RESTE}, V1B,
               ['${{a}}(x-{{b}})={{a}}x-{{eval:a*b}}$ donc la fonction est affine.',
                '$(x+{{c}})^2=x^2+{{eval:2*c}}x+{{eval:c*c}}$ donc, en enlevant $x^2$, il reste ${{eval:2*c}}x+{{eval:c*c}}$ et la fonction est affine.',
                '$x(x-{{b}})=x^2-{{b}}x$ donc il reste un terme en $x^2$, la fonction n\'est pas affine.',
                '$(x+{{m}})(x+{{n}})=x^2+{{eval:m+n}}x+{{eval:m*n}}$ donc il reste un terme en $x^2$, la fonction n\'est pas affine.'], H1B, ['m != n']),
        coches(Q1, [S % '{{c}}-{{a}}(x+{{b}})', S % 'x(x+{{a}})-x^2', S % '(x-{{m}})^2', S % 'x({{a}}-x)'], (0, 1), {2: RESTE, 3: RESTE}, V1B,
               ['${{c}}-{{a}}(x+{{b}})={{c}}-{{a}}x-{{eval:a*b}}=-{{a}}x{{eval:c-a*b;+}}$ donc la fonction est affine.',
                '$x(x+{{a}})-x^2=x^2+{{a}}x-x^2={{a}}x$ donc la fonction est affine.',
                '$(x-{{m}})^2=x^2-{{eval:2*m}}x+{{eval:m*m}}$ donc il reste un terme en $x^2$, la fonction n\'est pas affine.',
                '$x({{a}}-x)={{a}}x-x^2$ donc il reste un terme en $x^2$, la fonction n\'est pas affine.'], H1B, ['c != a*b'])],
       [J1B, J1B], delay=90)

# --- O2 : coefficient directeur et ordonnée à l'origine -----------------------------------------------------------
FIN2 = '\n\nSon coefficient directeur est $a=?$ et son ordonnée à l\'origine est $b=?$.'
H2 = 'Le coefficient directeur est le nombre qui multiplie $x$, avec son signe ; l\'ordonnée à l\'origine est le nombre ajouté, sans $x$.'
ECHA = 'Nombres échangés', 'Le coefficient directeur est le nombre qui multiplie $x$, même s\'il est écrit en second.'
ECHB = 'Nombres échangés', 'Ce nombre multiplie $x$ : c\'est le coefficient directeur. L\'ordonnée à l\'origine est le nombre sans $x$.'
SIGNE2 = 'Signe oublié', 'Garde le signe écrit devant : il fait partie du coefficient directeur.'


def coefs(formule, a, ea, b, eb, variables, etapes, hint=H2, conditions=None, decimal=False):
    return variation(DEFA % formule + FIN2, variables, [nombre(a, [err(r, *e) for r, e in ea], decimal), nombre(b, [err(r, *e) for r, e in eb], decimal)], etapes, hint, conditions)


modele('O2a-coefficients-ordre', 'Donner le coefficient directeur et l\'ordonnée à l\'origine : cas 1', 'Écritures dans le désordre.', '3-044',
       [coefs('{{b}}-{{k}}x', '{{eval:-k}}', [('{{k}}', SIGNE2), ('{{b}}', ECHA)], '{{b}}', [('{{eval:-k}}', ECHB), ('{{k}}', ECHB)], [var('b', '1..9;±'), var('k', '2..9')],
              ['On remet dans l\'ordre : $f(x)=-{{k}}x{{b;+}}$.', 'Le nombre qui multiplie $x$ est $a=-{{k}}$ ; l\'autre nombre est $b={{b}}$.'], conditions=['b != k', 'b != -k']),
        coefs('{{b}}-x', '-1', [('1', SIGNE2), ('{{b}}', ECHA)], '{{b}}', [('-1', ECHB)], [var('b', '2..9;±')],
              ['$-x$ veut dire $-1\\times x$ : on a $f(x)=-1\\times x{{b;+}}$.', 'Le coefficient directeur est $a=-1$ et l\'ordonnée à l\'origine est $b={{b}}$.'],
              'Quand aucun nombre n\'est écrit devant $x$, par quel nombre $x$ est-il multiplié ?'),
        coefs('\\dfrac{x}{ {{c}} }{{b;+}}', '\\frac{1}{ {{c}} }', [('{{c}}', ('Division oubliée', 'Ici, $x$ est divisé par ce nombre, pas multiplié.')), ('{{b}}', ECHA)], '{{b}}', [('\\frac{1}{ {{c}} }', ECHB), ('{{c}}', ECHB)],
              [var('c', '2|4|5'), var('b', '1..9;±')],
              ['Diviser par ${{c}}$, c\'est multiplier par $\\dfrac{1}{ {{c}} }$ : $f(x)=\\dfrac{1}{ {{c}} }x{{b;+}}$.', 'Le coefficient directeur est $a=\\dfrac{1}{ {{c}} }$ et l\'ordonnée à l\'origine est $b={{b}}$.'],
              'Diviser $x$ par un nombre, c\'est le multiplier par quelle fraction ?', ['b != c'], decimal=True)],
       [{'b': 5, 'k': 2}, {'b': 4}, {'c': 4, 'b': -3}], noeud=COEF, delay=45)

ABSENT = 'Nombre absent', 'Aucun nombre n\'est ajouté : l\'ordonnée à l\'origine n\'est pas ce nombre.'
CONSTANTE = 'Nombre seul', 'Ce nombre ne multiplie pas $x$ : c\'est l\'ordonnée à l\'origine.'
H2B = 'Écris la formule en entier, sous la forme $ax+b$ : quel nombre manque, et combien vaut-il ?'
modele('O2b-coefficients-nuls', 'Donner le coefficient directeur et l\'ordonnée à l\'origine : cas 2', 'L\'un des deux nombres est nul.', '3-044',
       [coefs('{{k}}x', '{{k}}', [('0', ('Zéro mal placé', 'C\'est l\'ordonnée à l\'origine qui est nulle : ici, $x$ est multiplié par un nombre.'))], '0', [('{{k}}', ECHB), ('1', ABSENT)], [var('k', '2..9;±')],
              ['Aucun nombre n\'est ajouté au produit ${{k}}x$ donc l\'ordonnée à l\'origine est nulle.', 'Le coefficient directeur est $a={{k}}$ et l\'ordonnée à l\'origine est $b=0$ donc la fonction est linéaire.'], H2B),
        coefs('{{b}}', '0', [('{{b}}', CONSTANTE), ('1', ('x absent', 'Il n\'y a pas de $x$ dans la formule : il est multiplié par $0$, pas par $1$.'))], '{{b}}', [('0', ('Zéro mal placé', 'C\'est le coefficient directeur qui est nul : ici, le nombre écrit est l\'ordonnée à l\'origine.'))], [var('b', '2..9;±')],
              ['On écrit la formule en entier : $f(x)=0\\times x{{b;+}}$.', 'Le coefficient directeur est $a=0$ et l\'ordonnée à l\'origine est $b={{b}}$ donc la fonction est constante.'], H2B),
        coefs('\\dfrac{x}{ {{c}} }', '\\frac{1}{ {{c}} }', [('{{c}}', ('Division oubliée', 'Ici, $x$ est divisé par ce nombre, pas multiplié.'))], '0', [('{{c}}', ABSENT), ('1', ABSENT)], [var('c', '2|4|5')],
              ['Diviser par ${{c}}$ revient à multiplier par $\\dfrac{1}{ {{c}} }$ et aucun nombre n\'est ajouté.', 'Le coefficient directeur est $a=\\dfrac{1}{ {{c}} }$ et l\'ordonnée à l\'origine est $b=0$ donc la fonction est linéaire.'], H2B, decimal=True)],
       [{'k': -3}, {'b': 7}, {'c': 5}], noeud=COEF, delay=45)

H2C = 'Développe et réduis d\'abord, pour obtenir une écriture de la forme $ax+b$.'
modele('O2c-coefficients-developper', 'Donner le coefficient directeur et l\'ordonnée à l\'origine : cas 3', 'Il faut développer ou réduire.', '3-044',
       [coefs('{{k}}(x{{m;+}}){{n;+}}', '{{k}}', [('1', ('Parenthèse non développée', 'Développe la parenthèse : $x$ est multiplié par le nombre écrit devant.'))],
              '{{eval:k*m+n}}', [('{{eval:m+n}}', ('Développement incomplet', 'Le nombre devant la parenthèse multiplie aussi le second terme.')), ('{{n}}', ('Parenthèse oubliée', 'Développe la parenthèse : elle donne aussi un nombre à ajouter.')),
                                 ('{{eval:k*m}}', ('Terme oublié', 'Il reste à ajouter le nombre écrit après la parenthèse.'))],
              [var('k', '2..6'), var('m', '1..6;±'), var('n', '1..9;±')],
              ['On développe : ${{k}}(x{{m;+}}){{n;+}}={{k}}x{{eval:k*m;+}}{{n;+}}$.', 'On réduit : $f(x)={{k}}x{{eval:k*m+n;+}}$.', 'Donc $a={{k}}$ et $b={{eval:k*m+n}}$.'], H2C, ['k*m+n != 0', 'm+n != 0']),
        coefs('{{k}}x{{b;+}}{{p;+}}x', '{{eval:k+p}}', [('{{k}}', ('Un seul terme en x', 'Il y a deux termes en $x$ : réduis-les avant de lire.')), ('{{eval:k-p}}', ('Erreur de signe', 'Regarde le signe écrit devant le second terme en $x$.'))],
              '{{b}}', [('{{eval:k+p}}', ECHB), ('{{p}}', ECHB)], [var('k', '2..9'), var('b', '1..9;±'), var('p', '2..9;±')],
              ['On regroupe les termes en $x$ : ${{k}}x{{p;+}}x={{eval:k+p}}x$.', 'On obtient $f(x)={{eval:k+p}}x{{b;+}}$, donc $a={{eval:k+p}}$ et $b={{b}}$.'], H2C, ['abs(k+p) > 1', 'b != p', 'b != k+p']),
        coefs('{{m}}-{{k}}(x+{{n}})', '{{eval:-k}}', [('{{k}}', SIGNE2)],
              '{{eval:m-k*n}}', [('{{eval:m+k*n}}', ('Erreur de signe', 'Le signe moins devant la parenthèse change aussi le signe du second terme.')), ('{{eval:m-n}}', ('Développement incomplet', 'Le nombre devant la parenthèse multiplie aussi le second terme.')), ('{{m}}', ('Parenthèse oubliée', 'Développe la parenthèse : elle donne aussi un nombre à enlever.'))],
              [var('m', '1..9'), var('k', '2..6'), var('n', '1..6')],
              ['On développe : ${{m}}-{{k}}(x+{{n}})={{m}}-{{k}}x-{{eval:k*n}}$.', 'On réduit : $f(x)=-{{k}}x{{eval:m-k*n;+}}$.', 'Donc $a=-{{k}}$ et $b={{eval:m-k*n}}$.'], H2C, ['m-k*n != 0'])],
       [{'k': 3, 'm': -2, 'n': 1}, {'k': 5, 'b': 4, 'p': -2}, {'m': 7, 'k': 2, 'n': 5}], noeud=COEF, delay=75)

# --- O3b : image, coefficient en fraction -----------------------------------------------------------------------
H3 = 'Calcule d\'abord le produit : multiplie ${{n}}$ par le numérateur, puis divise par le dénominateur.'
FRAC = [var('q', '3..5'), var('k', '2..5'), var('m', '-4..4!0'), var('b', '1..9;±'), var('n', 'eval:q*m')]


def image(signe, s):
    f = '{{b}}-\\dfrac{ {{k}} }{ {{q}} }x' if signe else '\\dfrac{ {{k}} }{ {{q}} }x{{b;+}}'
    produit = f'({s}k*m)'
    calc = '{{b}}-\\dfrac{ {{k}} }{ {{q}} }\\times{{eval:n;()}}={{b}}{{eval:-k*m;+}}' if signe else '\\dfrac{ {{k}} }{ {{q}} }\\times{{eval:n;()}}{{b;+}}={{eval:k*m}}{{b;+}}'
    return variation(DEFA % f + '\n\nL\'image de ${{n}}$ par $f$ est $?$.', FRAC,
                     [nombre('{{eval:%s+b}}' % produit, [err('{{eval:%s+b}}' % f'({s}k*n)', 'Dénominateur oublié', 'Tu as multiplié par le numérateur : il reste à diviser par le dénominateur.'),
                                                       err('{{eval:%s}}' % produit, 'Nombre ajouté oublié', 'Ton produit est juste ; il reste à compter ${{b}}$.'),
                                                       err('{{eval:-%s+b}}' % produit, 'Signe du produit', 'Vérifie le signe du produit.')])],
                     ['On remplace $x$ par ${{n}}$ : le produit se simplifie, car ${{n}}={{q}}\\times{{eval:m;()}}$.', '$f({{n}})=' + calc + '={{eval:%s+b}}$.' % produit], H3,
                     ['gcd(k,q) == 1'] + differents(produit + '+b', f'({s}k*n)+b', produit, f'-{produit}+b'))


modele('O3b-image-fraction', 'Calculer une image par une fonction affine : coefficient en fraction', 'Nombre multiple du dénominateur.', '3-066',
       [image(False, ''), image(True, '-')], [{'q': 3, 'k': 2, 'm': -2, 'b': 5}, {'q': 4, 'k': 3, 'm': 2, 'b': 1}], delay=60)

# --- O4a : antécédent, coefficient en fraction ------------------------------------------------------------------
FIN4 = '\n\nL\'antécédent de ${{y}}$ par $f$ est $?$.'
H4 = 'On connaît le résultat, ${{y}}$. Enlève d\'abord le nombre ajouté, puis cherche par quoi $x$ a été multiplié.'
modele('O4a-antecedent-fraction', 'Calculer un antécédent par une fonction affine : coefficient en fraction', 'Équation du premier degré.', '3-066',
       [variation(DEFA % '\\dfrac{x}{ {{q}} }{{b;+}}' + FIN4, [var('q', '2..9'), var('m', '-9..9!0'), var('b', '1..9;±'), var('y', 'eval:m+b')],
                  [nombre('{{eval:q*m}}', [err('{{m}}', 'Multiplication oubliée', 'Tu as trouvé $x$ divisé par ${{q}}$ : il reste à multiplier par ${{q}}$.'), err('{{eval:q*y-b}}', 'Ordre des opérations', 'Enlève d\'abord le nombre ajouté, puis multiplie.'),
                                           err('{{eval:q*(y+b)}}', 'Signe', 'Le nombre ajouté change de signe quand il passe de l\'autre côté.')])],
                  ['On cherche $x$ tel que $\\dfrac{x}{ {{q}} }{{b;+}}={{y}}$.', 'Alors $\\dfrac{x}{ {{q}} }={{y}}{{eval:-b;+}}={{m}}$.', 'Donc $x={{m}}\\times{{q}}={{eval:q*m}}$.'], H4, ['y != 0'] + differents('q*m', 'm', 'q*y-b', 'q*(y+b)')),
        variation(DEFA % '\\dfrac{ {{k}} }{ {{q}} }x{{b;+}}' + FIN4, [var('q', '2..5'), var('k', '2..5'), var('m', '-4..4!0'), var('b', '1..9;±'), var('y', 'eval:k*m+b')],
                  [nombre('{{eval:q*m}}', [err('{{eval:m}}', 'Dénominateur oublié', 'Tu as divisé par le numérateur : il reste à multiplier par le dénominateur.'), err('{{eval:k*m}}', 'Division oubliée', 'Tu as enlevé le nombre ajouté : il reste à diviser par la fraction.'),
                                           err('{{eval:k*m*k/q}}', 'Multiplication au lieu de division', 'Pour retrouver $x$, divise par la fraction au lieu de multiplier.')])],
                  ['On cherche $x$ tel que $\\dfrac{ {{k}} }{ {{q}} }x{{b;+}}={{y}}$.', 'Alors $\\dfrac{ {{k}} }{ {{q}} }x={{y}}{{eval:-b;+}}={{eval:k*m}}$.', 'Diviser par $\\dfrac{ {{k}} }{ {{q}} }$, c\'est multiplier par $\\dfrac{ {{q}} }{ {{k}} }$.', 'Donc $x={{eval:k*m}}\\times\\dfrac{ {{q}} }{ {{k}} }={{eval:q*m}}$.'],
                  H4, ['gcd(k,q) == 1', 'y != 0'] + differents('q*m', 'm', 'k*m', 'k*m*k/q'))],
       [{'q': 3, 'm': 4, 'b': -2}, {'q': 3, 'k': 2, 'm': -2, 'b': 5}], delay=75)

# --- O5 : f(0) et une autre image ---------------------------------------------------------------------------------
A5, B5 = '$f$ est une fonction affine telle que $f(0)={{b}}$ et $f({{n}})={{y}}$.', '$f$ est une fonction affine telle que $f({{n}})={{y}}$ et $f(0)={{b}}$.'
H5 = 'L\'image de $0$ donne directement l\'un des deux nombres. Ensuite, de $0$ à ${{n}}$, de combien l\'image change-t-elle ?'
V5 = [var('a', '2..5;±'), var('b', '1..9;±'), var('n', '2..5'), var('y', 'eval:a*n+b')]
E5 = ['L\'ordonnée à l\'origine est l\'image de $0$ donc $b={{b}}$.', 'Quand $x$ augmente de ${{n}}$, $f(x)$ passe de ${{b}}$ à ${{y}}$ : la différence est ${{y}}-{{eval:b;()}}={{eval:a*n}}$.', 'Le coefficient directeur est $a=\\dfrac{ {{eval:a*n}} }{ {{n}} }={{a}}$.']
C5 = ['y != 0'] + differents('a', 'b', 'a*n', 'y')
modele('O5a-deux-images-guide', 'Trouver une fonction affine avec f(0) et une autre image, étape par étape', 'Ordonnée à l\'origine, puis coefficient directeur.', '3-066',
       [variation(enonce + '\n\nSon ordonnée à l\'origine est $b=?$.\n\nSon coefficient directeur est $a=?$.', V5,
                  [nombre('{{b}}', [err('{{y}}', 'Autre image', 'L\'ordonnée à l\'origine est l\'image de $0$, pas celle de ${{n}}$.'), err('0', 'Zéro', 'L\'ordonnée à l\'origine n\'est pas $0$, c\'est l\'image de $0$.')]),
                   nombre('{{a}}', [err('{{eval:a*n}}', 'Division oubliée', 'Tu as trouvé la différence des images : il reste à la diviser par ${{n}}$.'), err('{{y}}', 'Image recopiée', 'Ce nombre est une image : calcule de combien l\'image change quand $x$ augmente de $1$.')])], E5, H5, C5)
        for enonce in (A5, B5)], [{'a': 3, 'b': 4, 'n': 2}, {'a': -2, 'b': 5, 'n': 3}], noeud=COEF, delay=75)


def erreurs5(autre):
    return [err('{{y}}x{{b;+}}', 'Image prise pour le coefficient', 'Le coefficient directeur n\'est pas une image : calcule de combien l\'image change, puis divise.'),
            err('{{eval:a*n}}x{{b;+}}', 'Division oubliée', 'Tu as trouvé la différence des images : il reste à la diviser par ${{n}}$.'), *autre]


modele('O5b-deux-images-entier', 'Trouver une fonction affine avec f(0) et une autre image : cas 1', 'Coefficient directeur entier.', '3-066',
       [variation(enonce + '\n\n$f(x)=?$', V5, [expression('{{a}}x{{b;+}}', erreurs5([err('{{b}}x{{a;+}}', 'Nombres échangés', 'Tu as échangé les deux nombres : l\'image de $0$ est le nombre sans $x$.')]))],
                  E5 + ['Donc $f(x)={{a}}x{{b;+}}$.'], H5, C5 + ['abs(b) > 1', 'abs(y) > 1']) for enonce in (A5, B5)], [{'a': 3, 'b': 4, 'n': 2}, {'a': -2, 'b': 5, 'n': 4}], noeud=COEF, delay=90)

V5C = [var('q', '2..5'), var('k', '1..5'), var('b', '2..9;±'), var('y', 'eval:%sk+b')]


def fraction5(enonce, signe):
    s = '-' if signe else ''
    g = s + '\\frac{ {{k}} }{ {{q}} }x{{b;+}}'
    return variation(enonce.replace('{{n}}', '{{q}}') + '\n\n$f(x)=?$', [{**v, 'expression': v['expression'].replace('%s', s)} for v in V5C],
                     [expression(g, [err(s + '\\frac{ {{q}} }{ {{k}} }x{{b;+}}', 'Fraction renversée', 'Divise la différence des images par la différence des nombres de départ, pas l\'inverse.'),
                                     err('{{eval:%sk}}x{{b;+}}' % s, 'Division oubliée', 'Tu as trouvé la différence des images : il reste à la diviser par ${{q}}$.')])],
                     ['L\'ordonnée à l\'origine est l\'image de $0$ donc $b={{b}}$.', 'Quand $x$ augmente de ${{q}}$, $f(x)$ passe de ${{b}}$ à ${{y}}$ : la différence est ${{y}}-{{eval:b;()}}={{eval:%sk}}$.' % s,
                      'Le coefficient directeur est $a=%s\\dfrac{ {{k}} }{ {{q}} }$.' % s, 'Donc $f(x)=%s\\dfrac{ {{k}} }{ {{q}} }x{{b;+}}$.' % s], H5.replace('{{n}}', '{{q}}'), ['k > 1', 'gcd(k,q) == 1', 'y != 0'])


modele('O5c-deux-images-fraction', 'Trouver une fonction affine avec f(0) et une autre image : cas 2', 'Coefficient directeur en fraction.', '3-066',
       [fraction5(A5, False), fraction5(B5, True)], [{'q': 3, 'k': 2, 'b': 4}, {'q': 5, 'k': 2, 'b': -3}],
       [spec('autre ordre', 0, '4+\\frac{2}{3}x', 'correct', {'q': 3, 'k': 2, 'b': 4, 'y': 6}), spec('fraction sur x', 0, '\\frac{2x}{3}+4', 'correct', {'q': 3, 'k': 2, 'b': 4, 'y': 6}),
        spec('décimal', 1, '-0.4x-3', 'correct', {'q': 5, 'k': 2, 'b': -3, 'y': -5})], noeud=COEF, delay=90)
