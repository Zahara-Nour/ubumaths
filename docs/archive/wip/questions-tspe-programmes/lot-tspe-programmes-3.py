"""Écrit les 7 modèles du lot 3 « programmes Python à écrire : intégration » de la Tle spé
dans scripts/questions/tspe-programmes-3/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-tspe-programmes » (journal docs/archive/wip/questions-tspe-programmes-progress.md),
décisions D1 (tri) et D2 (forme, rangement, accès) de David (2026-12-01) : un modèle par point,
rangé sur le nœud du point ; énoncé en mots, début de fonction fourni (`depart:`), 3 variations ;
boucle exigée ; niveau au-dessus du modèle « lire un programme » du même point (relevé prod du
2026-12-01 : 450 → 3, 474 → 1, 498 → 2, 610 → 3, 611 → 4, 499 → 3, 500 → 5).

| # | Point    | Titre                                                            | Niv. | Nœud                                                     |
| 1 | TSPE-450 | Programmer l'algorithme de Briggs pour le logarithme en Python   | 4    | Fonctions > Logarithmes                                  |
| 2 | TSPE-474 | Programmer la méthode d'Euler en Python                          | 2    | Équations différentielles > Généralités > méthode d'Euler |
| 3 | TSPE-498 | Programmer la méthode des rectangles en Python                   | 3    | Intégration > Calcul d'intégrales > méthode des rectangles |
| 4 | TSPE-610 | Programmer la méthode des milieux en Python                      | 4    | idem                                                     |
| 5 | TSPE-611 | Programmer la méthode des trapèzes en Python                     | 5    | idem                                                     |
| 6 | TSPE-499 | Programmer la méthode de Monte-Carlo pour une intégrale en Python | 4    | Intégration > Intégrale et aire                          |
| 7 | TSPE-500 | Programmer l'algorithme de Brouncker pour ln 2 en Python         | 6    | Intégration > Calcul d'intégrales > méthode des rectangles |

Résultats décimaux : chaque bloc porte `tolérance: 1e-9`. Hasard (499) : les lignes qui tirent
au hasard sont DONNÉES dans le départ ; la case refixe la graine 0 avant chaque appel ; la
vérification essaie aussi chaque erreur sur les graines 1 à 29.

Pièges (lots précédents) : jamais `i` ni `e` en variable du moteur ; `\\ldots`, pas `\\dots` ;
`{{…}}` collé tel quel dans le code (entiers seulement) ; `exiger: boucle` refuse une liste en
compréhension seule ; un départ `while ...:` boucle sans fin (2 s par essai) : lancer en fond.

    python3 docs/archive/wip/questions-tspe-programmes/lot-tspe-programmes-3.py scripts/questions/tspe-programmes-3
"""
import itertools
import json
import os
import random
import re
import signal
import sys

DOSSIER = sys.argv[1]
TOLERANCE = 1e-9  # chaque bloc porte `tolérance: 1e-9`
GRAINE_CASE = 0  # judge-python-case.ts : `seed: 0`, refixée avant chaque appel

# ---------------------------------------------------------------------------
# Gabarit
# ---------------------------------------------------------------------------

def modele(nom, rangement, title, description, level, variations):
    return nom, {'rangement': rangement, 'title': title, 'description': description,
                 'grades': ['T_SPE'], 'level': level, 'delay': 240, 'status': 'draft',
                 'variations': [v['json'] for v in variations]}, variations


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def bloc(fonction, depart, solution, essais, exiger):
    def litteral(code):
        return '|\n' + '\n'.join('  ' + l if l else '' for l in code.strip('\n').split('\n'))
    lignes = ['```python-a-ecrire', 'fonction: ' + fonction,
              'depart: ' + litteral(depart), 'solution: ' + litteral(solution),
              'essais: ' + ' ; '.join(essais), 'exiger: ' + exiger, 'tolérance: 1e-9']
    return '\n'.join(lignes) + '\n```'


def variation(consigne, variables, fonction, depart, solution, essais, erreurs, justes, steps,
              hint, exiger='boucle'):
    """`erreurs` : programmes faux typiques ; `justes` : autres écritures justes (vérification)."""
    statement = consigne + '\n\n' + bloc(fonction, depart, solution, essais, exiger)
    return {'json': {'statement': statement, 'variables': variables,
                     'correction': {'steps': steps}, 'hint': hint},
            'check': {'fonction': fonction, 'depart': depart, 'solution': solution,
                      'essais': essais, 'erreurs': erreurs, 'justes': justes,
                      'variables': variables, 'exiger': exiger}}


ABS = 'En Python, $|y|$ s\'écrit `abs(y)`.'

GARDER = ('Garde telles quelles les lignes qui tirent au hasard : ton programme est essayé avec'
          ' les mêmes tirages que la solution.')

# ---------------------------------------------------------------------------
# 1. TSPE-450 : algorithme de Briggs
# ---------------------------------------------------------------------------

BRIGGS = ('Pour $x > 0$, en prenant $n$ fois de suite la racine carrée de $x$, on obtient un'
          ' nombre $y$ proche de $1$, et $\\ln x = 2^n \\ln y \\approx 2^n (y - 1)$'
          ' (algorithme de Briggs).')


def briggs_n(bornes='range(n)', calcul='x = sqrt(x)', fin='2**n * (x - 1)'):
    return ('from math import sqrt\n\ndef briggs(x, n):\n    for k in ' + bornes + ':\n        '
            + calcul + '\n    return ' + fin)


V450_N = variation(
    BRIGGS + '\n\nÉcris la fonction `briggs(x, n)` qui prend $n$ fois la racine carrée de `x`,'
    ' puis renvoie $2^n(y - 1)$. En Python, $2^n$ s\'écrit `2**n`. Utilise une boucle `for`.',
    [var('a', '3|5|10')],
    'briggs',
    'from math import sqrt\n\ndef briggs(x, n):\n    for k in range(...):\n        ...\n'
    '    return ...',
    briggs_n(),
    ['briggs(2, 1)', 'briggs({{a}}, 5)', 'briggs({{a}}, 15)', 'briggs(0.5, 10)'],
    [briggs_n('range(n - 1)'),
     briggs_n(fin='2**n * x - 1'),
     briggs_n(fin='(x - 1) / 2**n'),
     briggs_n(calcul='x = x**2'),
     briggs_n(fin='2 * n * (x - 1)')],
    [briggs_n(calcul='x = x ** 0.5'),
     'from math import sqrt\n\ndef briggs(x, n):\n    k = 0\n    while k < n:\n'
     '        x = sqrt(x)\n        k = k + 1\n    return 2**n * (x - 1)'],
    ['La boucle tourne $n$ fois (`range(n)`) et remplace à chaque tour `x` par sa racine carrée :'
     ' `x = sqrt(x)`.',
     'À la sortie de la boucle, `x` contient $y$ : on renvoie `2**n * (x - 1)`.'],
    'On peut réutiliser la variable `x` pour ranger chaque nouvelle racine carrée.')


def briggs_eps(condition='abs(x - 1) >= eps', corps='        x = sqrt(x)\n        n = n + 1'):
    return ('from math import sqrt\n\ndef briggs(x, eps):\n    n = 0\n    while ' + condition
            + ':\n' + corps + '\n    return 2**n * (x - 1)')


V450_EPS = variation(
    BRIGGS + '\n\nÉcris la fonction `briggs(x, eps)` qui prend des racines carrées successives'
    ' de `x` tant que $|x - 1| \\geqslant$ `eps`, en comptant leur nombre $n$, puis renvoie'
    ' $2^n(x - 1)$. ' + ABS + ' Utilise une boucle `while`.',
    [var('a', '3|5|10')],
    'briggs',
    'from math import sqrt\n\ndef briggs(x, eps):\n    n = 0\n    while ...:\n        ...\n'
    '    return 2**n * (x - 1)',
    briggs_eps(),
    ['briggs(2, 0.1)', 'briggs({{a}}, 0.001)', 'briggs(0.5, 0.0001)', 'briggs({{a}}, 0.0000001)'],
    [briggs_eps('abs(x - 1) < eps'),
     briggs_eps('x - 1 >= eps'),
     briggs_eps(corps='        x = sqrt(x)'),
     briggs_eps(corps='        x = sqrt(x)\n    n = n + 1')],
    [briggs_eps('not abs(x - 1) < eps'),
     briggs_eps(corps='        n = n + 1\n        x = x ** 0.5')],
    ['La boucle tourne tant que `x` n\'est pas assez proche de $1$ :'
     ' `while abs(x - 1) >= eps`.',
     'À chaque tour, on prend la racine carrée (`x = sqrt(x)`) et on en compte une de plus'
     ' (`n = n + 1`), car le résultat dépend de $n$.'],
    'Pour $x < 1$, $x - 1$ est négatif : il faut la valeur absolue.')


def briggs_liste(bornes='range(1, n + 1)',
                 corps='        x = sqrt(x)\n        L.append(2**k * (x - 1))'):
    return ('from math import sqrt\n\ndef approximations(x, n):\n    L = [x - 1]\n    for k in '
            + bornes + ':\n' + corps + '\n    return L')


V450_LISTE = variation(
    BRIGGS + '\n\nÉcris la fonction `approximations(x, n)` qui renvoie la liste des $n + 1$'
    ' valeurs $2^k(y_k - 1)$ pour $k$ allant de $0$ à $n$, où $y_k$ est le nombre obtenu après'
    ' $k$ racines carrées de $x$ (ainsi $y_0 = x$). Utilise une boucle `for`.',
    [var('a', '3|5|10')],
    'approximations',
    'from math import sqrt\n\ndef approximations(x, n):\n    L = [x - 1]\n'
    '    for k in range(...):\n        ...\n    return L',
    briggs_liste(),
    ['approximations(2, 1)', 'approximations({{a}}, 4)', 'approximations(0.5, 8)'],
    [briggs_liste('range(n)'),
     briggs_liste(corps='        x = sqrt(x)\n        L.append(2**n * (x - 1))'),
     briggs_liste(corps='        L.append(2**k * (x - 1))\n        x = sqrt(x)'),
     briggs_liste('range(1, n)'),
     briggs_liste(corps='        x = sqrt(x)\n        L.append(x - 1)')],
    [briggs_liste('range(n)', '        x = sqrt(x)\n        L.append(2**(k + 1) * (x - 1))'),
     'from math import sqrt\n\ndef approximations(x, n):\n    L = [x - 1]\n    p = 1\n'
     '    for k in range(n):\n        x = sqrt(x)\n        p = 2 * p\n        L = L + [p * (x - 1)]\n'
     '    return L'],
    ['`k` va de $1$ à $n$ : `range(1, n + 1)` (la valeur pour $k = 0$ est déjà dans la liste).',
     'À chaque tour : `x = sqrt(x)` donne $y_k$, puis on ajoute `2**k * (x - 1)` à la liste.'],
    'Le facteur $2^k$ change à chaque tour : il dépend de `k`, pas de `n`.')

# ---------------------------------------------------------------------------
# 2. TSPE-474 : méthode d'Euler
# ---------------------------------------------------------------------------

EULER = ('La méthode d\'Euler de pas $h$ construit des valeurs approchées $y_k$ de $f(kh)$, où $f$'
         ' est la solution de l\'équation différentielle telle que $f(0) = y_0$ : on passe de'
         ' $y_k$ à $y_{k+1}$ en ajoutant $h \\times y\'$, la dérivée étant calculée avec $y_k$.')


def euler_aff(bornes='range(n)', calcul='y = y + h * ({{a}} * y + {{b}})'):
    return 'def euler(y, h, n):\n    for k in ' + bornes + ':\n        ' + calcul + '\n    return y'


V474_AFFINE = variation(
    EULER + '\n\nPour l\'équation $y\' = {{a}}\\,y + {{b}}$, écris la fonction `euler(y, h, n)`'
    ' qui part de $y_0 =$ `y`, applique $n$ pas de la méthode d\'Euler et renvoie $y_n$.'
    ' Utilise une boucle `for`.',
    [var('a', '-3|-2|2|3'), var('b', '1|4|5')],
    'euler',
    'def euler(y, h, n):\n    for k in range(...):\n        ...\n    return y',
    euler_aff(),
    ['euler(1, 0.1, 1)', 'euler(0, 0.5, 4)', 'euler(2, 0.01, 100)', 'euler(-1, 0.2, 10)'],
    [euler_aff(calcul='y = y + ({{a}} * y + {{b}})'),
     euler_aff(calcul='y = h * ({{a}} * y + {{b}})'),
     euler_aff('range(n - 1)'),
     euler_aff(calcul='y = y + h * {{a}} * y + {{b}}')],
    [euler_aff(calcul='y = (1 + h * {{a}}) * y + h * {{b}}'),
     'def euler(y, h, n):\n    k = 0\n    while k < n:\n        y = y + h * ({{a}} * y + {{b}})\n'
     '        k = k + 1\n    return y'],
    ['Un pas de la méthode : $y_{k+1} = y_k + h \\times ({{a}}\\,y_k + {{b}})$, soit'
     ' `y = y + h * ({{a}} * y + {{b}})`.',
     'On répète ce pas $n$ fois : `for k in range(n)`.'],
    'Ici $y\' = {{a}}\\,y + {{b}}$ : la dérivée se calcule avec la valeur actuelle de `y`.')


def f474(c):
    return 'def f(x):\n    return x**2 - ' + c + ' * x\n'


def euler_f(corps='        y = y + h * f(x)\n        x = x + h'):
    return (f474('{{c}}') + '\ndef euler(x, y, h, n):\n    for k in range(n):\n' + corps
            + '\n    return y')


V474_F = variation(
    'Pour l\'équation différentielle $y\' = f(x)$, avec $f(x) = x^2 - {{c}}x$, la méthode'
    ' d\'Euler de pas $h$ part d\'un point $(x\\,;\\,y)$ et, à chaque pas, remplace $y$ par'
    ' $y + h \\times f(x)$, puis $x$ par $x + h$.\n\n'
    'Écris la fonction `euler(x, y, h, n)` qui applique $n$ pas et renvoie la dernière valeur'
    ' de $y$. Utilise une boucle `for`.',
    [var('c', '2|3|4')],
    'euler',
    f474('{{c}}') + '\ndef euler(x, y, h, n):\n    for k in range(...):\n        ...\n    return y',
    euler_f(),
    ['euler(0, 1, 0.5, 2)', 'euler(1, 0, 0.1, 10)', 'euler(-1, 2, 0.01, 200)'],
    [euler_f('        x = x + h\n        y = y + h * f(x)'),
     euler_f('        y = y + f(x)\n        x = x + h'),
     euler_f('        y = y + h * f(y)\n        x = x + h'),
     euler_f('        y = y + h * f(x)')],
    [euler_f('        x, y = x + h, y + h * f(x)'),
     f474('{{c}}') + '\ndef euler(x, y, h, n):\n    for k in range(n):\n'
     '        y = y + h * f(x + k * h)\n    return y'],
    ['Dans la boucle, d\'abord `y = y + h * f(x)` avec l\'abscisse actuelle, puis on avance :'
     ' `x = x + h`.',
     'Si on avance `x` avant de calculer `y`, la dérivée est prise au mauvais point.'],
    'Deux lignes dans la boucle : le nouveau $y$, puis le nouveau $x$. L\'ordre compte.')


def ordonnees(bornes='range(n)', corps='        y = y + h * {{a}} * y\n        L.append(y)'):
    return ('def ordonnees(h, n):\n    y = 1\n    L = [y]\n    for k in ' + bornes + ':\n'
            + corps + '\n    return L')


V474_LISTE = variation(
    EULER + '\n\nPour l\'équation $y\' = {{a}}\\,y$ avec $y_0 = 1$, écris la fonction'
    ' `ordonnees(h, n)` qui renvoie la liste $[y_0, y_1, \\ldots, y_n]$ des $n + 1$ valeurs'
    ' calculées. Utilise une boucle `for`.',
    [var('a', '-2|2|3')],
    'ordonnees',
    'def ordonnees(h, n):\n    y = 1\n    L = [y]\n    for k in range(...):\n        ...\n'
    '    return L',
    ordonnees(),
    ['ordonnees(0.5, 1)', 'ordonnees(0.1, 5)', 'ordonnees(0.01, 30)'],
    [ordonnees(corps='        L.append(y)\n        y = y + h * {{a}} * y'),
     ordonnees('range(n + 1)'),
     ordonnees(corps='        y = h * {{a}} * y\n        L.append(y)'),
     ordonnees(corps='        y = y + h * {{a}} * y\n        L.append(h * y)')],
    [ordonnees(corps='        y = (1 + {{a}} * h) * y\n        L = L + [y]'),
     ordonnees(corps='        L.append(L[-1] + h * {{a}} * L[-1])')],
    ['À chaque tour : un pas de la méthode, `y = y + h * {{a}} * y`, puis on range la nouvelle'
     ' valeur : `L.append(y)`.',
     'La liste contient déjà $y_0$ : $n$ tours (`range(n)`) donnent bien $n + 1$ valeurs.'],
    'On calcule d\'abord la nouvelle valeur, puis on l\'ajoute à la liste.')

# ---------------------------------------------------------------------------
# 3. TSPE-498 : méthode des rectangles
# ---------------------------------------------------------------------------

RECT = ('On découpe $[a\\,;\\,b]$ en $n$ intervalles de même longueur $h = \\dfrac{b - a}{n}$ ;'
        ' leurs bornes sont $x_k = a + kh$, pour $k$ allant de $0$ à $n$.')
F498 = 'def f(x):\n    return x**2 + {{c}}\n'


def rect(nom, bornes, image='f(a + k * h)', f=F498):
    return (f + '\ndef ' + nom + '(a, b, n):\n    h = (b - a) / n\n    s = 0\n    for k in '
            + bornes + ':\n        s = s + ' + image + '\n    return s * h')


def rect_depart(nom, f):
    return (f + '\ndef ' + nom + '(a, b, n):\n    h = (b - a) / n\n    s = 0\n'
            '    for k in range(...):\n        ...\n    return s * h')


V498_GAUCHE = variation(
    RECT + ' La méthode des rectangles **à gauche** donne pour hauteur au rectangle de base'
    ' $[x_k\\,;\\,x_{k+1}]$ l\'image $f(x_k)$ de sa borne de gauche.\n\n'
    'Avec $f(x) = x^2 + {{c}}$, écris la fonction `gauche(a, b, n)` qui renvoie la somme des'
    ' aires des $n$ rectangles. Utilise une boucle `for`.',
    [var('c', '1|2|3')],
    'gauche',
    rect_depart('gauche', F498),
    rect('gauche', 'range(n)'),
    ['gauche(0, 1, 1)', 'gauche(0, 1, 4)', 'gauche(1, 3, 10)', 'gauche(-1, 2, 100)'],
    [rect('gauche', 'range(1, n + 1)'),
     rect('gauche', 'range(n)', 'f(k * h)'),
     rect('gauche', 'range(n)', 'f(a + k)'),
     rect('gauche', 'range(n + 1)')],
    [F498 + '\ndef gauche(a, b, n):\n    h = (b - a) / n\n    s = 0\n    x = a\n'
     '    for k in range(n):\n        s = s + f(x)\n        x = x + h\n    return s * h',
     F498 + '\ndef gauche(a, b, n):\n    h = (b - a) / n\n    s = 0\n    for k in range(n):\n'
     '        s = s + h * f(a + k * h)\n    return s'],
    ['Les bornes de gauche sont $x_0, \\ldots, x_{n-1}$ : `k` parcourt `range(n)` et on ajoute'
     ' `f(a + k * h)`.',
     'Chaque rectangle a pour largeur $h$ : la somme des hauteurs est multipliée par `h` à la'
     ' fin.'],
    'Le dernier rectangle a pour base $[x_{n-1}\\,;\\,x_n]$ : quelle borne donne sa hauteur ?')

F498_INV = 'def f(x):\n    return 1 / x\n'

V498_DROITE = variation(
    RECT + ' La méthode des rectangles **à droite** donne pour hauteur au rectangle de base'
    ' $[x_k\\,;\\,x_{k+1}]$ l\'image $f(x_{k+1})$ de sa borne de droite.\n\n'
    'Avec $f(x) = \\dfrac{1}{x}$ (et $0 < a < b$), écris la fonction `droite(a, b, n)` qui'
    ' renvoie la somme des aires des $n$ rectangles. Utilise une boucle `for`.',
    [],
    'droite',
    rect_depart('droite', F498_INV),
    rect('droite', 'range(1, n + 1)', f=F498_INV),
    ['droite(1, 2, 1)', 'droite(1, 2, 10)', 'droite(2, 5, 100)', 'droite(1, 3, 7)'],
    [rect('droite', 'range(n)', f=F498_INV),
     rect('droite', 'range(1, n)', f=F498_INV),
     rect('droite', 'range(1, n + 1)', 'f(a + k)', f=F498_INV),
     rect('droite', 'range(1, n + 1)', 'f(k * h)', f=F498_INV)],
    [rect('droite', 'range(n)', 'f(a + (k + 1) * h)', f=F498_INV),
     F498_INV + '\ndef droite(a, b, n):\n    h = (b - a) / n\n    s = 0\n    x = a\n'
     '    for k in range(n):\n        x = x + h\n        s = s + f(x)\n    return s * h'],
    ['Les bornes de droite sont $x_1, \\ldots, x_n$ : `k` parcourt `range(1, n + 1)` et on'
     ' ajoute `f(a + k * h)`.',
     'La somme des hauteurs est multipliée par la largeur `h` à la fin.'],
    'Le premier rectangle a pour base $[x_0\\,;\\,x_1]$ : sa hauteur est $f(x_1)$.')

F498_EXP = 'from math import exp\n\ndef f(x):\n    return exp(x)\n'


def encadrement(corps='        g = g + f(a + k * h)\n        d = d + f(a + (k + 1) * h)',
                bornes='range(n)', fin='[g * h, d * h]'):
    return (F498_EXP + '\ndef encadrement(a, b, n):\n    h = (b - a) / n\n    g = 0\n    d = 0\n'
            '    for k in ' + bornes + ':\n' + corps + '\n    return ' + fin)


V498_ENCADREMENT = variation(
    RECT + ' La fonction exponentielle est croissante : sur $[a\\,;\\,b]$, la méthode des'
    ' rectangles à gauche donne une valeur approchée **par défaut** de'
    ' $\\displaystyle\\int_a^b \\text{e}^x\\,\\mathrm{d}x$, celle à droite une valeur approchée'
    ' **par excès**.\n\n'
    'Écris la fonction `encadrement(a, b, n)` qui calcule les deux sommes dans la **même**'
    ' boucle et renvoie la liste `[g * h, d * h]` (à gauche, puis à droite). Utilise une'
    ' boucle `for`.',
    [],
    'encadrement',
    F498_EXP + '\ndef encadrement(a, b, n):\n    h = (b - a) / n\n    g = 0\n    d = 0\n'
    '    for k in range(...):\n        ...\n    return [g * h, d * h]',
    encadrement(),
    ['encadrement(0, 1, 1)', 'encadrement(0, 1, 10)', 'encadrement(-1, 2, 100)',
     'encadrement(1, 3, 7)'],
    [encadrement(fin='[d * h, g * h]'),
     encadrement('        g = g + f(a + k * h)\n        d = d + f(a + k * h)'),
     encadrement('        g = g + f(a + k * h)\n        d = d + f(a + k * h + 1)'),
     encadrement(bornes='range(n + 1)')],
    [encadrement('        g = g + f(a + k * h)\n        d = d + f(a + k * h + h)'),
     F498_EXP + '\ndef encadrement(a, b, n):\n    h = (b - a) / n\n    g = 0\n'
     '    for k in range(n):\n        g = g + f(a + k * h)\n    d = g - f(a) + f(b)\n'
     '    return [g * h, d * h]'],
    ['Dans la boucle, pour `k` de $0$ à $n - 1$ : `g = g + f(a + k * h)` (borne de gauche) et'
     ' `d = d + f(a + (k + 1) * h)` (borne de droite).',
     'Les deux sommes ne diffèrent que par $f(a)$ et $f(b)$ : $d = g - f(a) + f(b)$.'],
    'Le rectangle numéro $k$ a pour base $[a + kh\\,;\\,a + (k + 1)h]$.')

# ---------------------------------------------------------------------------
# 4. TSPE-610 : méthode des milieux
# ---------------------------------------------------------------------------

F610 = 'def f(x):\n    return x**3 + {{c}}\n'
MILIEUX = (RECT + ' La méthode des milieux donne pour hauteur au rectangle de base'
           ' $[x_k\\,;\\,x_{k+1}]$ l\'image du milieu $a + \\left(k + \\dfrac{1}{2}\\right)h$ de'
           ' cette base.')

V610_MILIEUX = variation(
    MILIEUX + '\n\nAvec $f(x) = x^3 + {{c}}$, écris la fonction `milieux(a, b, n)` qui renvoie'
    ' la somme des aires des $n$ rectangles. Utilise une boucle `for`.',
    [var('c', '1|2|5')],
    'milieux',
    rect_depart('milieux', F610),
    rect('milieux', 'range(n)', 'f(a + (k + 0.5) * h)', F610),
    ['milieux(0, 1, 1)', 'milieux(0, 2, 4)', 'milieux(-1, 3, 10)', 'milieux(1, 2, 50)'],
    [rect('milieux', 'range(n)', 'f(a + k * h)', F610),
     rect('milieux', 'range(n)', 'f(a + k * h / 2)', F610),
     rect('milieux', 'range(n)', 'f((k + 0.5) * h)', F610),
     rect('milieux', 'range(n)', 'f(a + k + 0.5)', F610)],
    [rect('milieux', 'range(n)', 'f(a + (2 * k + 1) * h / 2)', F610),
     F610 + '\ndef milieux(a, b, n):\n    h = (b - a) / n\n    s = 0\n    x = a + h / 2\n'
     '    for k in range(n):\n        s = s + f(x)\n        x = x + h\n    return s * h'],
    ['Le milieu de $[x_k\\,;\\,x_{k+1}]$ est $a + (k + 0{,}5)h$ : on ajoute'
     ' `f(a + (k + 0.5) * h)` pour `k` dans `range(n)`.',
     'La somme des hauteurs est multipliée par la largeur `h` à la fin.'],
    'Le milieu de $[x_k\\,;\\,x_k + h]$ est $x_k + \\dfrac{h}{2}$.')

F610_PI = 'def f(x):\n    return 4 / (1 + x**2)\n'


def approx_pi(image='f((k + 0.5) * h)', bornes='range(n)'):
    return (F610_PI + '\ndef approx_pi(n):\n    h = 1 / n\n    s = 0\n    for k in ' + bornes
            + ':\n        s = s + ' + image + '\n    return s * h')


V610_PI = variation(
    'On admet que $\\displaystyle\\int_0^1 \\dfrac{4}{1 + x^2}\\,\\mathrm{d}x = \\pi$. La méthode'
    ' des milieux découpe $[0\\,;\\,1]$ en $n$ intervalles de longueur $h = \\dfrac{1}{n}$ et'
    ' donne au rectangle de base $[kh\\,;\\,(k + 1)h]$ la hauteur $f\\left(\\left(k +'
    ' \\dfrac{1}{2}\\right)h\\right)$.\n\n'
    'Écris la fonction `approx_pi(n)` qui renvoie cette valeur approchée de $\\pi$. Utilise une'
    ' boucle `for`.',
    [],
    'approx_pi',
    F610_PI + '\ndef approx_pi(n):\n    h = 1 / n\n    s = 0\n    for k in range(...):\n'
    '        ...\n    return s * h',
    approx_pi(),
    ['approx_pi(1)', 'approx_pi(2)', 'approx_pi(10)', 'approx_pi(1000)'],
    [approx_pi('f(k * h)'),
     approx_pi('f((k + 1) * h)'),
     approx_pi('f(k + 0.5)'),
     approx_pi(bornes='range(1, n)')],
    [approx_pi('f((2 * k + 1) / (2 * n))'),
     approx_pi('h * f((k + 0.5) * h) / h')],
    ['Le milieu de $[kh\\,;\\,(k + 1)h]$ est $(k + 0{,}5)h$ : on ajoute `f((k + 0.5) * h)` pour'
     ' `k` dans `range(n)`.',
     'Par exemple `approx_pi(1)` vaut $f(0{,}5) = \\dfrac{4}{1{,}25} = 3{,}2$.'],
    'Le premier rectangle a pour base $[0\\,;\\,h]$, de milieu $\\dfrac{h}{2}$.')

F610_SEUIL = ('from math import log\n\ndef f(x):\n    return 1 / x\n\ndef milieux(n):\n'
              '    h = 1 / n\n    s = 0\n    for k in range(n):\n'
              '        s = s + f(1 + (k + 0.5) * h)\n    return s * h\n')


def seuil610(condition='abs(milieux(n) - log(2)) >= eps', corps='        n = n + 1'):
    return F610_SEUIL + '\ndef seuil(eps):\n    n = 1\n    while ' + condition + ':\n' + corps + '\n    return n'


V610_SEUIL = variation(
    'On a $\\displaystyle\\int_1^2 \\dfrac{1}{x}\\,\\mathrm{d}x = \\ln 2$. La fonction'
    ' `milieux(n)` fournie renvoie la valeur approchée de cette intégrale par la méthode des'
    ' milieux avec $n$ rectangles ; en Python, $\\ln 2$ s\'écrit `log(2)`.\n\n'
    'Complète la fonction `seuil(eps)` pour qu\'elle renvoie le plus petit entier $n \\geqslant'
    ' 1$ tel que l\'écart entre `milieux(n)` et $\\ln 2$ soit strictement inférieur à `eps`. '
    + ABS + ' Utilise une boucle `while`.',
    [],
    'seuil',
    F610_SEUIL + '\ndef seuil(eps):\n    n = 1\n    while ...:\n        ...\n    return n',
    seuil610(),
    ['seuil(0.1)', 'seuil(0.001)', 'seuil(0.00001)', 'seuil(0.000001)'],
    [seuil610('abs(milieux(n) - log(2)) < eps'),
     seuil610('milieux(n) - log(2) >= eps'),
     seuil610(corps='        n = n * 2'),
     seuil610('abs(milieux(n) - log(2)) >= eps', '        n = n + 10')],
    [seuil610('not abs(milieux(n) - log(2)) < eps'),
     seuil610('log(2) - milieux(n) >= eps')],
    ['On essaie $n = 1, 2, 3, \\ldots$ tant que l\'écart est trop grand :'
     ' `while abs(milieux(n) - log(2)) >= eps:` puis `n = n + 1`.',
     'Ici la méthode des milieux donne une valeur un peu trop petite, d\'où la valeur'
     ' absolue (ou l\'écart `log(2) - milieux(n)`).'],
    'Le `while` porte sur le contraire de la condition d\'arrêt « écart < `eps` ».')

# ---------------------------------------------------------------------------
# 5. TSPE-611 : méthode des trapèzes
# ---------------------------------------------------------------------------

F611 = 'def f(x):\n    return x**3 - {{c}} * x\n'
TRAPEZES = (RECT + ' La méthode des trapèzes remplace l\'aire sous la courbe sur'
            ' $[x_k\\,;\\,x_{k+1}]$ par celle du trapèze d\'aire'
            ' $\\dfrac{f(x_k) + f(x_{k+1})}{2} \\times h$.')

V611_TRAPEZES = variation(
    TRAPEZES + '\n\nAvec $f(x) = x^3 - {{c}}x$, écris la fonction `trapezes(a, b, n)` qui renvoie'
    ' la somme des aires des $n$ trapèzes. Utilise une boucle `for`.',
    [var('c', '2|3|4')],
    'trapezes',
    rect_depart('trapezes', F611),
    rect('trapezes', 'range(n)', '(f(a + k * h) + f(a + (k + 1) * h)) / 2', F611),
    ['trapezes(0, 1, 1)', 'trapezes(0, 2, 4)', 'trapezes(-1, 3, 10)', 'trapezes(1, 2, 50)'],
    [rect('trapezes', 'range(n)', 'f(a + k * h) + f(a + (k + 1) * h)', F611),
     rect('trapezes', 'range(n)', 'f(a + k * h) + f(a + (k + 1) * h) / 2', F611),
     rect('trapezes', 'range(n)', '(f(a + k * h) + f(a + k * h + 1)) / 2', F611),
     rect('trapezes', 'range(n + 1)', '(f(a + k * h) + f(a + (k + 1) * h)) / 2', F611)],
    [rect('trapezes', 'range(1, n + 1)', '(f(a + (k - 1) * h) + f(a + k * h)) / 2', F611),
     F611 + '\ndef trapezes(a, b, n):\n    h = (b - a) / n\n    s = (f(a) + f(b)) / 2\n'
     '    for k in range(1, n):\n        s = s + f(a + k * h)\n    return s * h'],
    ['Pour `k` dans `range(n)`, on ajoute la moyenne des images des deux bornes :'
     ' `(f(a + k * h) + f(a + (k + 1) * h)) / 2`.',
     'Les parenthèses comptent : sans elles, seule $f(x_{k+1})$ serait divisée par $2$.'],
    'Les deux bornes de $[x_k\\,;\\,x_{k+1}]$ sont $a + kh$ et $a + (k + 1)h$.')

F611_GAUSS = 'from math import exp\n\ndef f(x):\n    return exp(-x**2)\n'


def regroupee(bornes='range(1, n)', image='f(a + k * h)'):
    return (F611_GAUSS + '\ndef trapezes(a, b, n):\n    h = (b - a) / n\n    s = (f(a) + f(b)) / 2\n'
            '    for k in ' + bornes + ':\n        s = s + ' + image + '\n    return s * h')


V611_REGROUPEE = variation(
    TRAPEZES + ' En regroupant, chaque image intérieure est comptée deux fois :\n\n'
    '$T = h\\left(\\dfrac{f(a) + f(b)}{2} + f(x_1) + f(x_2) + \\ldots + f(x_{n-1})\\right)$.\n\n'
    'Avec $f(x) = \\text{e}^{-x^2}$ (en Python, `exp(-x**2)`), complète la fonction'
    ' `trapezes(a, b, n)` qui renvoie $T$. Utilise une boucle `for`.',
    [],
    'trapezes',
    F611_GAUSS + '\ndef trapezes(a, b, n):\n    h = (b - a) / n\n    s = (f(a) + f(b)) / 2\n'
    '    for k in range(...):\n        ...\n    return s * h',
    regroupee(),
    ['trapezes(0, 1, 1)', 'trapezes(0, 1, 4)', 'trapezes(-1, 2, 10)', 'trapezes(0, 3, 100)'],
    [regroupee('range(n)'),
     regroupee('range(1, n + 1)'),
     regroupee('range(n - 1)'),
     regroupee(image='f(a + k)')],
    [regroupee('range(n - 1)', 'f(a + (k + 1) * h)'),
     F611_GAUSS + '\ndef trapezes(a, b, n):\n    h = (b - a) / n\n    s = (f(a) + f(b)) / 2\n'
     '    x = a + h\n    for k in range(n - 1):\n        s = s + f(x)\n        x = x + h\n'
     '    return s * h'],
    ['Les images intérieures sont $f(x_1), \\ldots, f(x_{n-1})$ : `k` parcourt'
     ' `range(1, n)` et on ajoute `f(a + k * h)`.',
     'Pour $n = 1$, `range(1, 1)` est vide : il ne reste que $\\dfrac{f(a) + f(b)}{2}\\times h$.'],
    '$f(a)$ et $f(b)$ sont déjà dans `s` au départ.')

F611_INV = 'def f(x):\n    return 1 / x\n'


def trapezes_y(corps='        x = x + h\n        z = f(x)\n        s = s + (y + z) / 2 * h\n'
               '        y = z'):
    return (F611_INV + '\ndef trapezes(a, b, n):\n    h = (b - a) / n\n    s = 0\n    x = a\n'
            '    y = f(a)\n    for k in range(n):\n' + corps + '\n    return s')


V611_Y = variation(
    TRAPEZES + ' Chaque image $f(x_k)$ sert à deux trapèzes : pour ne la calculer qu\'une fois,'
    ' la variable `y` garde l\'image de la borne de gauche du trapèze en cours.\n\n'
    'Avec $f(x) = \\dfrac{1}{x}$ (et $0 < a < b$), complète la fonction `trapezes(a, b, n)` :'
    ' à chaque tour, on avance `x` à la borne de droite, on calcule `z = f(x)`, on ajoute l\'aire'
    ' du trapèze à `s`, puis `z` devient l\'image de gauche du trapèze suivant. Utilise une'
    ' boucle `for`.',
    [var('c', '3|5|10')],
    'trapezes',
    F611_INV + '\ndef trapezes(a, b, n):\n    h = (b - a) / n\n    s = 0\n    x = a\n    y = f(a)\n'
    '    for k in range(...):\n        ...\n    return s',
    trapezes_y(),
    ['trapezes(1, 2, 1)', 'trapezes(1, 2, 10)', 'trapezes(1, {{c}}, 100)', 'trapezes(2, 4, 7)'],
    [trapezes_y('        x = x + h\n        z = f(x)\n        s = s + (y + z) / 2 * h'),
     trapezes_y('        x = x + h\n        z = f(x)\n        y = z\n        s = s + (y + z) / 2 * h'),
     trapezes_y('        x = x + h\n        z = f(x)\n        s = s + (y + z) / 2\n        y = z'),
     trapezes_y('        z = f(x)\n        x = x + h\n        s = s + (y + z) / 2 * h\n'
                '        y = z')],
    [trapezes_y('        z = f(a + (k + 1) * h)\n        s = s + h * (y + z) / 2\n        y = z'),
     trapezes_y('        x = x + h\n        s = s + (y + f(x)) / 2 * h\n        y = f(x)')],
    ['Dans la boucle : `x = x + h`, `z = f(x)`, `s = s + (y + z) / 2 * h`, puis `y = z`.',
     'Sans `y = z`, `y` resterait égal à $f(a)$ pour tous les trapèzes.'],
    'L\'image de droite d\'un trapèze est l\'image de gauche du suivant.')

# ---------------------------------------------------------------------------
# 6. TSPE-499 : méthode de Monte-Carlo
# ---------------------------------------------------------------------------

MONTE_CARLO = ('`random()` renvoie un nombre au hasard dans $[0\\,;\\,1[$. On tire $N$ points au'
               ' hasard dans un rectangle qui contient le domaine sous la courbe ; la proportion de'
               ' points tombés sous la courbe approche le quotient de l\'aire de ce domaine par'
               ' l\'aire du rectangle.')


def mc_exp(test='y <= exp(x)', compte='c = c + 1', fin='exp(1) * c / N'):
    return ('from random import random\nfrom math import exp\n\ndef monte_carlo(N):\n    c = 0\n'
            '    for k in range(N):\n        x = random()\n        y = exp(1) * random()\n'
            '        if ' + test + ':\n            ' + compte + '\n    return ' + fin)


MC_ESSAIS = ['monte_carlo(1)', 'monte_carlo(10)', 'monte_carlo(1000)', 'monte_carlo(10000)']

V499_EXP = variation(
    MONTE_CARLO + '\n\nOn estime $I = \\displaystyle\\int_0^1 \\text{e}^x\\,\\mathrm{d}x$ avec le'
    ' rectangle $[0\\,;\\,1] \\times [0\\,;\\,\\text{e}]$, d\'aire $\\text{e}$ (en Python,'
    ' $\\text{e}$ s\'écrit `exp(1)`). Complète la fonction `monte_carlo(N)` : compte dans `c`'
    ' les points $(x\\,;\\,y)$ sous la courbe, c\'est-à-dire tels que $y \\leqslant \\text{e}^x$,'
    ' puis renvoie l\'estimation de $I$. ' + GARDER,
    [],
    'monte_carlo',
    'from random import random\nfrom math import exp\n\ndef monte_carlo(N):\n    c = 0\n'
    '    for k in range(N):\n        x = random()\n        y = exp(1) * random()\n        ...\n'
    '    return ...',
    mc_exp(),
    MC_ESSAIS,
    [mc_exp(fin='c / N'),
     mc_exp(test='y >= exp(x)'),
     mc_exp(fin='exp(1) * c'),
     mc_exp(test='x <= exp(y)'),
     mc_exp(compte='c = 1')],
    [mc_exp(test='y < exp(x)', compte='c += 1'),
     mc_exp(fin='c / N * exp(1)')],
    ['Dans la boucle : `if y <= exp(x):` puis `c = c + 1`.',
     'La proportion `c / N` approche $\\dfrac{I}{\\text{e}}$ : on renvoie `exp(1) * c / N`.'],
    'La proportion de points sous la courbe est `c / N` ; par quoi la multiplier ?')


def mc_carre(test='y <= x**2', fin='{{b3}} * c / N'):
    return ('from random import random\n\ndef monte_carlo(N):\n    c = 0\n    for k in range(N):\n'
            '        x = {{b}} * random()\n        y = {{b2}} * random()\n        if ' + test
            + ':\n            c = c + 1\n    return ' + fin)


V499_CARRE = variation(
    MONTE_CARLO + '\n\nOn estime $I = \\displaystyle\\int_0^{ {{b}} } x^2\\,\\mathrm{d}x$ avec le'
    ' rectangle $[0\\,;\\,{{b}}] \\times [0\\,;\\,{{b2}}]$. Complète la fonction `monte_carlo(N)` :'
    ' compte dans `c` les points sous la courbe de $x \\mapsto x^2$, puis renvoie l\'estimation'
    ' de $I$. ' + GARDER,
    [var('b', '2|3'), var('b2', 'eval:b^2'), var('b3', 'eval:b^3')],
    'monte_carlo',
    'from random import random\n\ndef monte_carlo(N):\n    c = 0\n    for k in range(N):\n'
    '        x = {{b}} * random()\n        y = {{b2}} * random()\n        ...\n    return ...',
    mc_carre(),
    MC_ESSAIS,
    [mc_carre(fin='c / N'),
     mc_carre(fin='{{b}} * c / N'),
     mc_carre(test='y <= x'),
     mc_carre(test='y >= x**2')],
    [mc_carre(fin='{{b}} * {{b2}} * c / N'),
     mc_carre(test='x**2 >= y', fin='c / N * {{b3}}')],
    ['Dans la boucle : `if y <= x**2:` puis `c = c + 1`.',
     'Le rectangle a pour aire ${{b}} \\times {{b2}} = {{b3}}$ : on renvoie `{{b3}} * c / N`.'],
    'Quelle est l\'aire du rectangle dans lequel on tire les points ?')


def mc_pi(test='x**2 + y**2 <= 1', fin='4 * c / N'):
    return ('from random import random\n\ndef monte_carlo(N):\n    c = 0\n    for k in range(N):\n'
            '        x = random()\n        y = random()\n        if ' + test
            + ':\n            c = c + 1\n    return ' + fin)


V499_PI = variation(
    MONTE_CARLO + '\n\nLe quart de disque de centre $O$ et de rayon $1$ contenu dans le carré'
    ' $[0\\,;\\,1] \\times [0\\,;\\,1]$ a pour aire $\\displaystyle\\int_0^1 \\sqrt{1 - x^2}\\,'
    '\\mathrm{d}x = \\dfrac{\\pi}{4}$ ; un point $(x\\,;\\,y)$ du carré est dans ce quart de disque'
    ' quand $x^2 + y^2 \\leqslant 1$.\n\n'
    'Complète la fonction `monte_carlo(N)` pour qu\'elle compte dans `c` les points du quart de'
    ' disque, puis renvoie une valeur approchée de $\\pi$. ' + GARDER,
    [],
    'monte_carlo',
    'from random import random\n\ndef monte_carlo(N):\n    c = 0\n    for k in range(N):\n'
    '        x = random()\n        y = random()\n        ...\n    return ...',
    mc_pi(),
    MC_ESSAIS,
    [mc_pi(fin='c / N'),
     mc_pi(test='x + y <= 1'),
     mc_pi(fin='4 * c'),
     mc_pi(test='x**2 + y**2 >= 1')],
    [mc_pi(test='y**2 <= 1 - x**2'),
     mc_pi(fin='c / N * 4')],
    ['Dans la boucle : `if x**2 + y**2 <= 1:` puis `c = c + 1`.',
     'La proportion `c / N` approche $\\dfrac{\\pi}{4}$ (le carré a pour aire $1$) : on renvoie'
     ' `4 * c / N`.'],
    'La proportion de points dans le quart de disque approche $\\dfrac{\\pi}{4}$.')

# ---------------------------------------------------------------------------
# 7. TSPE-500 : algorithme de Brouncker
# ---------------------------------------------------------------------------

BROUNCKER = ('La somme de Brouncker $S_n = \\dfrac{1}{1 \\times 2} + \\dfrac{1}{3 \\times 4} +'
             ' \\dfrac{1}{5 \\times 6} + \\ldots + \\dfrac{1}{(2n - 1) \\times 2n}$ converge vers'
             ' $\\ln 2$ ; elle est croissante, donc $S_n < \\ln 2$.')


def brouncker(bornes='range(1, n + 1)', terme='1 / ((2 * k - 1) * (2 * k))'):
    return ('def brouncker(n):\n    s = 0\n    for k in ' + bornes + ':\n        s = s + ' + terme
            + '\n    return s')


V500_SOMME = variation(
    BROUNCKER + '\n\nÉcris la fonction `brouncker(n)` qui renvoie $S_n = \\displaystyle\\sum_{k=1}^{n}'
    ' \\dfrac{1}{(2k - 1) \\times 2k}$. Utilise une boucle `for`.',
    [],
    'brouncker',
    'def brouncker(n):\n    s = 0\n    for k in range(...):\n        ...\n    return s',
    brouncker(),
    ['brouncker(1)', 'brouncker(2)', 'brouncker(10)', 'brouncker(1000)'],
    [brouncker(terme='1 / (k * (k + 1))'),
     brouncker('range(n)'),
     brouncker(terme='1 / (2 * k - 1) * (2 * k)'),
     brouncker(terme='1 / ((2 * k + 1) * (2 * k + 2))')],
    [brouncker('range(n)', '1 / ((2 * k + 1) * (2 * k + 2))'),
     brouncker(terme='1 / (2 * k - 1) - 1 / (2 * k)')],
    ['`k` va de $1$ à $n$ : `range(1, n + 1)`, et on ajoute `1 / ((2 * k - 1) * (2 * k))`.',
     'Les parenthèses autour du produit sont indispensables : `1 / (2 * k - 1) * (2 * k)`'
     ' multiplierait par $2k$ au lieu de diviser.'],
    'Pour $k = 1$, le terme vaut $\\dfrac{1}{1 \\times 2}$ ; pour $k = 2$, $\\dfrac{1}{3 \\times 4}$.')


def seuil500(condition='log(2) - s >= 10**(-p)',
             corps='        n = n + 1\n        s = s + 1 / ((2 * n - 1) * (2 * n))'):
    return ('from math import log\n\ndef seuil(p):\n    n = 0\n    s = 0\n    while ' + condition
            + ':\n' + corps + '\n    return n')


V500_SEUIL = variation(
    BROUNCKER + '\n\nÉcris la fonction `seuil(p)` qui renvoie le plus petit entier $n$ tel que'
    ' $\\ln 2 - S_n < 10^{-p}$ (avec $S_0 = 0$). En Python, $\\ln 2$ s\'écrit `log(2)` et'
    ' $10^{-p}$ s\'écrit `10**(-p)`. Utilise une boucle `while`.',
    [],
    'seuil',
    'from math import log\n\ndef seuil(p):\n    n = 0\n    s = 0\n    while ...:\n        ...\n'
    '    return n',
    seuil500(),
    ['seuil(0)', 'seuil(1)', 'seuil(2)', 'seuil(4)'],
    [seuil500('log(2) - s < 10**(-p)'),
     seuil500('s - log(2) >= 10**(-p)'),
     seuil500(corps='        n = n + 1\n        s = s + 1 / (n * (n + 1))'),
     seuil500(corps='        s = s + 1 / ((2 * n + 1) * (2 * n + 2))')],
    [seuil500('abs(s - log(2)) >= 10**(-p)'),
     seuil500(corps='        s = s + 1 / ((2 * n + 1) * (2 * n + 2))\n        n = n + 1')],
    ['Tant que `log(2) - s >= 10**(-p)`, on passe au rang suivant (`n = n + 1`) et on ajoute'
     ' le terme `1 / ((2 * n - 1) * (2 * n))`.',
     'Comme $S_n < \\ln 2$, l\'écart $\\ln 2 - S_n$ est positif : pas besoin de valeur'
     ' absolue.'],
    'Si on ajoute le terme avant d\'augmenter `n`, il faut l\'écrire avec $n + 1$.')


def sommes(bornes='range(1, n + 1)',
           corps='        s = s + 1 / ((2 * k - 1) * (2 * k))\n        L.append(s)'):
    return ('def sommes(n):\n    s = 0\n    L = []\n    for k in ' + bornes + ':\n' + corps
            + '\n    return L')


V500_LISTE = variation(
    BROUNCKER + '\n\nÉcris la fonction `sommes(n)` qui renvoie la liste $[S_1, S_2, \\ldots, S_n]$'
    ' des $n$ premières sommes. Utilise une boucle `for`.',
    [],
    'sommes',
    'def sommes(n):\n    s = 0\n    L = []\n    for k in range(...):\n        ...\n    return L',
    sommes(),
    ['sommes(1)', 'sommes(3)', 'sommes(20)'],
    [sommes(corps='        L.append(s)\n        s = s + 1 / ((2 * k - 1) * (2 * k))'),
     sommes(corps='        s = s + 1 / ((2 * k - 1) * (2 * k))\n'
            '        L.append(1 / ((2 * k - 1) * (2 * k)))'),
     sommes('range(n)'),
     sommes('range(1, n + 1)', '        s = 1 / ((2 * k - 1) * (2 * k))\n        L.append(s)')],
    [sommes(corps='        s = s + 1 / ((2 * k - 1) * (2 * k))\n        L = L + [s]'),
     sommes('range(n)', '        s = s + 1 / ((2 * k + 1) * (2 * k + 2))\n        L.append(s)')],
    ['À chaque tour, on ajoute le terme à la somme (`s = s + 1 / ((2 * k - 1) * (2 * k))`),'
     ' puis on range la somme dans la liste : `L.append(s)`.',
     'La liste reçoit la **somme** $S_k$, pas le terme ajouté.'],
    'On met à jour `s` avant de la ranger dans la liste.')

MODELES = [
    modele('01-briggs', {'noeud': 'Fonctions > Logarithmes > propriétés algébriques', 'point': 'TSPE-450'},
           'Programmer l\'algorithme de Briggs pour le logarithme en Python',
           'Écrire en Python l\'algorithme de Briggs : n racines carrées, précision eps, liste'
           ' des approximations de ln x',
           4, [V450_N, V450_EPS, V450_LISTE]),
    modele('02-euler', {'noeud': 'Équations différentielles > Généralités > méthode d\'Euler',
                        'point': 'TSPE-474'},
           'Programmer la méthode d\'Euler en Python',
           'Écrire en Python la méthode d\'Euler pour y\' = ay + b, y\' = f(x), et la liste des'
           ' valeurs approchées',
           2, [V474_AFFINE, V474_F, V474_LISTE]),
    modele('03-rectangles', {'noeud': 'Intégration > Calcul d\'intégrales > méthode des rectangles',
                             'point': 'TSPE-498'},
           'Programmer la méthode des rectangles en Python',
           'Écrire en Python les sommes des rectangles à gauche et à droite, et l\'encadrement'
           ' d\'une intégrale',
           3, [V498_GAUCHE, V498_DROITE, V498_ENCADREMENT]),
    modele('04-milieux', {'noeud': 'Intégration > Calcul d\'intégrales > méthode des rectangles',
                          'point': 'TSPE-610'},
           'Programmer la méthode des milieux en Python',
           'Écrire en Python la méthode des milieux, une valeur approchée de pi, et un seuil de'
           ' précision',
           4, [V610_MILIEUX, V610_PI, V610_SEUIL]),
    modele('05-trapezes', {'noeud': 'Intégration > Calcul d\'intégrales > méthode des rectangles',
                           'point': 'TSPE-611'},
           'Programmer la méthode des trapèzes en Python',
           'Écrire en Python la méthode des trapèzes : trapèze par trapèze, formule regroupée,'
           ' images calculées une seule fois',
           5, [V611_TRAPEZES, V611_REGROUPEE, V611_Y]),
    modele('06-monte-carlo', {'noeud': 'Intégration > Intégrale et aire > aire algébrique', 'point': 'TSPE-499'},
           'Programmer la méthode de Monte-Carlo pour une intégrale en Python',
           'Écrire en Python le comptage des points sous une courbe et l\'estimation d\'une'
           ' intégrale ou de pi',
           4, [V499_EXP, V499_CARRE, V499_PI]),
    modele('07-brouncker', {'noeud': 'Intégration > Calcul d\'intégrales > méthode des rectangles',
                            'point': 'TSPE-500'},
           'Programmer l\'algorithme de Brouncker pour ln 2 en Python',
           'Écrire en Python la somme de Brouncker, un seuil de précision et la liste des'
           ' sommes',
           6, [V500_SOMME, V500_SEUIL, V500_LISTE]),
]

# ---------------------------------------------------------------------------
# Vérification en vrai Python (reprise du lot 4 de la 1re spé)
# ---------------------------------------------------------------------------

def tirages(variables):
    """Tous les tirages (plages `a..b`, listes `a|b`, `eval:` simple)."""
    libres = [(v['name'], v['expression']) for v in variables
              if not v['expression'].startswith('eval:')]
    calcules = [(v['name'], v['expression'][5:]) for v in variables
                if v['expression'].startswith('eval:')]
    domaines = []
    for nom, expr in libres:
        if '..' in expr:
            a, b = expr.split('..')
            domaines.append([str(k) for k in range(int(a), int(b) + 1)])
        else:
            domaines.append(expr.split('|'))
    for valeurs in itertools.product(*domaines):
        t = dict(zip([n for n, _ in libres], valeurs))
        for nom, expr in calcules:
            t[nom] = str(eval(expr.replace("^", "**"), {}, {k: int(v) for k, v in t.items()}))
        yield t


def resoudre(texte, t):
    return re.sub(r'\{\{(\w+)\}\}', lambda m: t[m.group(1)], texte)


class TropLong(Exception):
    pass


def _trop_long(signum, frame):
    raise TropLong('ne s\'arrête pas')


signal.signal(signal.SIGALRM, _trop_long)


def resultats(code, fonction, essais, graine=GRAINE_CASE):
    ns = {}
    try:
        exec(code, ns)
        f = ns[fonction]
    except Exception as erreur:  # le code ne se charge pas : tout essai rate
        return [('erreur', repr(erreur))] * len(essais)
    out = []
    for essai in essais:
        random.seed(graine)  # comme runOneGeneratorRefCase, avant chaque appel
        signal.setitimer(signal.ITIMER_REAL, 2)  # un départ `while ...:` ne s'arrête jamais
        try:
            out.append(('ok', eval(essai, {fonction: f})))
        except Exception as erreur:
            out.append(('erreur', repr(erreur)))
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
    return out


def proches(a, b):
    """Règle du worker avec `tolérance: t` : écart ≤ max(t, t × max(|a|, |b|)), listes terme à terme."""
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(proches(x, y) for x, y in zip(a, b))
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= max(TOLERANCE, TOLERANCE * max(abs(a), abs(b)))
    return a == b


def egaux(r1, r2):
    (k1, a), (k2, b) = r1, r2
    return k1 == 'ok' and k2 == 'ok' and proches(a, b)


def passe(code, solution, fonction, essais, graine):
    attendu = resultats(solution, fonction, essais, graine)
    obtenu = resultats(code, fonction, essais, graine)
    return all(egaux(a, b) for a, b in zip(obtenu, attendu))


def verifier(nom, variations):
    problemes = []
    for vi, v in enumerate(variations):
        c = v['check']
        n = 0
        fragiles = 0
        hasard = 'random' in c['solution']
        for t in tirages(c['variables']):
            n += 1
            essais = [resoudre(e, t) for e in c['essais']]
            solution = resoudre(c['solution'], t)
            attendu = resultats(solution, c['fonction'], essais)
            for k, r in enumerate(attendu):
                if r[0] != 'ok':
                    problemes.append(f'{nom} v{vi} {t} : la solution plante sur {essais[k]} {r[1]}')
            if 'def ' + c['fonction'] + '(' not in c['solution']:
                problemes.append(f'{nom} v{vi} : solution sans def {c["fonction"]}(')
            for faux in [c['depart']] + c['erreurs']:
                code = resoudre(faux, t)
                if passe(code, solution, c['fonction'], essais, GRAINE_CASE):
                    problemes.append(f'{nom} v{vi} {t} : erreur non détectée :\n{code}')
                if hasard:
                    fragiles += sum(passe(code, solution, c['fonction'], essais, g)
                                    for g in range(1, 30))
            for juste in c['justes']:
                code = resoudre(juste, t)
                obtenu = resultats(code, c['fonction'], essais)
                rates = [essais[k] for k, (a, b) in enumerate(zip(obtenu, attendu)) if not egaux(a, b)]
                if rates:
                    problemes.append(f'{nom} v{vi} {t} : variante juste refusée sur {rates} :\n{code}')
            if c['exiger'] == 'boucle' and not re.search(r'\b(for|while)\b', c['solution']):
                problemes.append(f'{nom} v{vi} : solution sans boucle')
        print(f'  {nom} v{vi} : {n} tirage(s), {len(c["erreurs"])} erreur(s) typique(s),'
              f' {len(c["justes"])} variante(s) juste(s)'
              + (f', {fragiles} passage(s) d\'une erreur sur les graines 1-29' if hasard else ''))
    return problemes


os.makedirs(DOSSIER, exist_ok=True)
tous = []
for nom, contenu, variations in MODELES:
    tous += verifier(nom, variations)
    chemin = os.path.join(DOSSIER, nom + '.json')
    if os.path.exists(chemin):  # garder l'`id` posé après la création en base
        ancien = json.load(open(chemin, encoding='utf-8'))
        if 'id' in ancien:
            contenu = {'id': ancien['id'], **contenu}
    with open(chemin, 'w', encoding='utf-8') as fichier:
        json.dump(contenu, fichier, ensure_ascii=False, indent='\t')
        fichier.write('\n')

if tous:
    print('\n'.join(tous))
    sys.exit(1)
print(f'{len(MODELES)} modèles écrits dans {DOSSIER}, vérification : 0 problème')
