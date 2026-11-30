"""Écrit les 4 modèles du lot 4 « programmes Python à écrire : probabilités » de la 1re spé
dans scripts/questions/1spe-programmes-4/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-1spe-programmes » (journal docs/archive/wip/questions-1spe-programmes-progress.md),
décisions D1 (tri) et D2 (forme, rangement, accès) de David (2026-11-29) : un modèle par point,
rangé sur le nœud du point ; énoncé en mots, début de fonction fourni (`depart:`), 3 variations ;
boucle exigée ; niveau au-dessus du modèle « lire un programme » du même point (relevé prod du
2026-11-30 : 359 → 5, 431 → 5, 344 → 2, 427 → 3).

| # | Point    | Titre                                                    | Niv. | Nœud                                         |
| 1 | 1SPE-359 | Programmer le calcul d'une espérance en Python           | 6    | Probabilités > Variables aléatoires          |
| 2 | 1SPE-431 | Programmer le calcul d'une variance … en Python          | 6    | Probabilités > Variables aléatoires          |
| 3 | 1SPE-344 | Estimer une aire sous une parabole par Monte-Carlo …     | 3    | Statistiques > Échantillonnage > simulation  |
| 4 | 1SPE-427 | Estimer π par la méthode de Monte-Carlo en Python        | 4    | Statistiques > Échantillonnage > simulation  |

Résultats décimaux : chaque bloc porte `tolérance: 1e-9` (§ 3 sexies du journal) ; la
vérification compare avec la même règle et rejoue, en plus des erreurs typiques (qui doivent
rater), des VARIANTES JUSTES écrites autrement (qui doivent passer).

Hasard (Monte-Carlo, comme le lot 2 de la seconde) : les lignes qui tirent au hasard sont DONNÉES
dans le départ ; la case refixe la graine 0 (`judge-python-case.ts`) juste avant la solution et
juste avant le programme de l'élève, à chaque essai. La vérification fait de même (graine 0) et
compte, pour information, les graines 1 à 29 où une erreur passerait.

Pièges (lots 1 à 3) : jamais `i` ni `e` en variable du moteur ; `\\ldots`, pas `\\dots` ;
`{{…}}` collé tel quel dans le code (entiers seulement) ; `eval:` écrit la puissance `^`.

    python3 docs/archive/wip/questions-1spe-programmes/lot-1spe-programmes-4.py scripts/questions/1spe-programmes-4
"""
import itertools
import json
import os
import random
import re
import signal
import sys

DOSSIER = sys.argv[1]
TOLERANCE = 1e-9
GRAINE_CASE = 0  # judge-python-case.ts : `seed: 0`

# ---------------------------------------------------------------------------
# Gabarit
# ---------------------------------------------------------------------------

def modele(nom, rangement, title, description, level, variations):
    return nom, {'rangement': rangement, 'title': title, 'description': description,
                 'grades': ['1_SPE'], 'level': level, 'delay': 240, 'status': 'draft',
                 'variations': [v['json'] for v in variations]}, variations


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def bloc(fonction, depart, solution, essais, exiger):
    def litteral(code):
        return '|\n' + '\n'.join('  ' + l if l else '' for l in code.strip('\n').split('\n'))
    lignes = ['```python-a-ecrire', 'fonction: ' + fonction,
              'depart: ' + litteral(depart), 'solution: ' + litteral(solution),
              'essais: ' + ' ; '.join(essais), 'exiger: ' + exiger,
              'tolérance: 1e-9']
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


LISTES = ('Une variable aléatoire $X$ prend les valeurs de la liste `valeurs`, avec les'
          ' probabilités de la liste `probas`, dans le même ordre : `probas[k]` est la probabilité'
          ' que $X$ prenne la valeur `valeurs[k]`.')

GARDER = ('Garde telles quelles les lignes qui tirent au hasard : ton programme est essayé avec'
          ' les mêmes tirages que la solution.')

CARRE = ('`random()` renvoie un nombre au hasard dans $[0\\,;1[$ : le point $(x\\,;y)$ est donc'
         ' pris au hasard dans le carré $[0\\,;1]\\times[0\\,;1]$.')

# ---------------------------------------------------------------------------
# 1. 1SPE-359 : espérance
# ---------------------------------------------------------------------------

E_DEBUT = 'def esperance(valeurs, probas):\n    s = 0\n    for k in range(len(valeurs)):\n'


def e359(corps, fin='    return s'):
    return E_DEBUT + corps + '\n' + fin


V359_LISTES = variation(
    LISTES + '\n\nÉcris la fonction `esperance(valeurs, probas)` qui renvoie l\'espérance'
    ' $E(X)$. Utilise une boucle `for`.',
    [],
    'esperance',
    'def esperance(valeurs, probas):\n    s = 0\n    for k in range(...):\n        ...\n    return s',
    e359('        s = s + valeurs[k] * probas[k]'),
    ['esperance([1, 2, 3], [0.2, 0.5, 0.3])', 'esperance([-5, 0, 10], [0.5, 0.3, 0.2])',
     'esperance([4], [1])', 'esperance([0, 1, 2, 3], [0.1, 0.2, 0.3, 0.4])'],
    [e359('        s = valeurs[k] * probas[k]'),
     e359('        s = s + valeurs[k]'),
     e359('        s = s + valeurs[k] * probas[k]', '    return s / len(valeurs)'),
     e359('        s = s + valeurs[k] + probas[k]')],
    [e359('        s = s + probas[k] * valeurs[k]'),
     'def esperance(valeurs, probas):\n    s = 0\n    for k in range(len(probas)):\n'
     '        s += valeurs[k] * probas[k]\n    return s'],
    ['$E(X) = \\sum x_k\\,p_k$ : on ajoute à `s`, pour chaque indice `k`, le produit'
     ' `valeurs[k] * probas[k]`. La boucle parcourt les indices : `range(len(valeurs))`.'],
    'L\'espérance est la somme des produits « valeur × probabilité ».')

V359_DE = variation(
    'On lance un dé à six faces bien équilibré. La liste `gains` contient le gain associé à'
    ' chaque face : `gains[0]` pour la face $1$, `gains[1]` pour la face $2$, …, `gains[5]` pour'
    ' la face $6$.\n\n'
    'Écris la fonction `gain_moyen(gains)` qui renvoie l\'espérance du gain. Utilise une boucle'
    ' `for`.',
    [],
    'gain_moyen',
    'def gain_moyen(gains):\n    s = 0\n    for k in range(...):\n        ...\n    return ...',
    'def gain_moyen(gains):\n    s = 0\n    for k in range(6):\n        s = s + gains[k] / 6\n'
    '    return s',
    ['gain_moyen([1, 2, 3, 4, 5, 6])', 'gain_moyen([0, 0, 0, 0, 0, 12])',
     'gain_moyen([-2, -2, -2, 1, 1, 10])'],
    ['def gain_moyen(gains):\n    s = 0\n    for k in range(6):\n        s = s + gains[k]\n'
     '    return s',
     'def gain_moyen(gains):\n    s = 0\n    for k in range(5):\n        s = s + gains[k] / 6\n'
     '    return s',
     'def gain_moyen(gains):\n    s = 0\n    for k in range(6):\n        s = s + k * gains[k] / 6\n'
     '    return s',
     'def gain_moyen(gains):\n    s = 0\n    for k in range(6):\n        s = s + gains[k]\n'
     '    return s / 5'],
    ['def gain_moyen(gains):\n    s = 0\n    for k in range(6):\n        s = s + gains[k]\n'
     '    return s / 6',
     'def gain_moyen(gains):\n    s = 0\n    for g in gains:\n        s = s + g * (1 / 6)\n'
     '    return s'],
    ['Chaque face a la probabilité $\\dfrac{1}{6}$ : l\'espérance est la somme des'
     ' `gains[k] / 6` pour `k` de $0$ à $5$ (`range(6)`).',
     'On peut aussi additionner les six gains puis diviser la somme par $6$.'],
    'Les six faces ont la même probabilité : laquelle ?')

G_DEBUT = 'def gain_moyen(valeurs, probas, mise):\n    s = 0\n    for k in range(len(valeurs)):\n'

V359_MISE = variation(
    'Pour jouer à un jeu, on paie une mise de `mise` euros, puis on reçoit une somme $X$ :'
    ' $X$ prend les valeurs de la liste `valeurs`, avec les probabilités de la liste `probas`'
    ' (dans le même ordre). Le gain du joueur est $X$ moins la mise.\n\n'
    'Écris la fonction `gain_moyen(valeurs, probas, mise)` qui renvoie l\'espérance du gain.'
    ' Utilise une boucle `for`.',
    [],
    'gain_moyen',
    'def gain_moyen(valeurs, probas, mise):\n    s = 0\n    for k in range(...):\n        ...\n'
    '    return s',
    G_DEBUT + '        s = s + probas[k] * (valeurs[k] - mise)\n    return s',
    ['gain_moyen([0, 5, 20], [0.5, 0.4, 0.1], 3)', 'gain_moyen([0, 10], [0.9, 0.1], 1)',
     'gain_moyen([2, 4, 8], [0.25, 0.5, 0.25], 0)'],
    [G_DEBUT + '        s = s + probas[k] * valeurs[k]\n    return s',
     G_DEBUT + '        s = s + probas[k] * valeurs[k] - mise\n    return s',
     G_DEBUT + '        s = s + probas[k] * (valeurs[k] - mise)\n    return s - mise',
     G_DEBUT + '        s = s + valeurs[k] - mise\n    return s'],
    [G_DEBUT + '        s = s + probas[k] * valeurs[k]\n    return s - mise',
     G_DEBUT + '        s = s + probas[k] * valeurs[k] - probas[k] * mise\n    return s'],
    ['Le gain vaut `valeurs[k] - mise` avec la probabilité `probas[k]` : on ajoute'
     ' `probas[k] * (valeurs[k] - mise)` pour chaque `k`.',
     'Comme la somme des probabilités vaut $1$, c\'est aussi $E(X)$ moins la mise : on peut'
     ' calculer $E(X)$ dans la boucle et retirer la mise une seule fois, après.'],
    'La mise est payée une fois par partie, pas une fois par valeur possible.')

# ---------------------------------------------------------------------------
# 2. 1SPE-431 : variance, écart type
# ---------------------------------------------------------------------------

ESPERANCE = E_DEBUT + '        s = s + valeurs[k] * probas[k]\n    return s\n'
V_DEBUT = (ESPERANCE + '\ndef variance(valeurs, probas):\n    m = esperance(valeurs, probas)\n'
           '    v = 0\n    for k in range(len(valeurs)):\n')


def v431(corps, fin='    return v'):
    return V_DEBUT + corps + '\n' + fin


V431_VARIANCE = variation(
    LISTES + ' La fonction `esperance` (donnée) renvoie $E(X)$.\n\n'
    'Écris la fonction `variance(valeurs, probas)` qui renvoie la variance $V(X)$. Utilise une'
    ' boucle `for`.',
    [],
    'variance',
    ESPERANCE + '\ndef variance(valeurs, probas):\n    m = esperance(valeurs, probas)\n    v = 0\n'
    '    for k in range(...):\n        ...\n    return v',
    v431('        v = v + probas[k] * (valeurs[k] - m)**2'),
    ['variance([1, 2, 3], [0.2, 0.5, 0.3])', 'variance([-5, 0, 10], [0.5, 0.3, 0.2])',
     'variance([4], [1])', 'variance([0, 1], [0.5, 0.5])'],
    [v431('        v = v + (valeurs[k] - m)**2'),
     v431('        v = v + probas[k] * (valeurs[k] - m)'),
     v431('        v = v + (probas[k] * (valeurs[k] - m))**2'),
     v431('        v = v + probas[k] * valeurs[k]**2')],
    [v431('        v = v + probas[k] * (valeurs[k] - m) * (valeurs[k] - m)'),
     v431('        v = v + probas[k] * valeurs[k]**2', '    return v - m**2')],
    ['$V(X) = \\sum p_k\\,(x_k - E(X))^2$ : avec `m` l\'espérance, on ajoute'
     ' `probas[k] * (valeurs[k] - m)**2` pour chaque indice `k`.',
     'Le carré porte sur l\'écart `valeurs[k] - m` seulement, pas sur la probabilité.'],
    'La variance est la moyenne, pondérée par les probabilités, des carrés des écarts à'
    ' l\'espérance.')

T_DEPART = ('from math import sqrt\n\ndef ecart_type(valeurs, probas):\n    m = 0\n'
            '    for k in range(len(valeurs)):\n        ...\n    v = 0\n'
            '    for k in range(len(valeurs)):\n        ...\n    return ...')


def t431(ligne_m, ligne_v, fin='    return sqrt(v)'):
    return ('from math import sqrt\n\ndef ecart_type(valeurs, probas):\n    m = 0\n'
            '    for k in range(len(valeurs)):\n        ' + ligne_m + '\n    v = 0\n'
            '    for k in range(len(valeurs)):\n        ' + ligne_v + '\n' + fin)


M_JUSTE = 'm = m + valeurs[k] * probas[k]'
V_JUSTE = 'v = v + probas[k] * (valeurs[k] - m)**2'

V431_ECART = variation(
    LISTES + '\n\n'
    'Écris la fonction `ecart_type(valeurs, probas)` qui renvoie l\'écart type $\\sigma(X)$ :'
    ' une première boucle calcule l\'espérance `m`, une seconde la variance `v`. En Python,'
    ' $\\sqrt{v}$ s\'écrit `sqrt(v)`.',
    [],
    'ecart_type',
    T_DEPART,
    t431(M_JUSTE, V_JUSTE),
    ['ecart_type([1, 2, 3], [0.2, 0.5, 0.3])', 'ecart_type([-5, 0, 10], [0.5, 0.3, 0.2])',
     'ecart_type([0, 10], [0.5, 0.5])', 'ecart_type([7], [1])'],
    [t431(M_JUSTE, V_JUSTE, '    return v'),
     t431(M_JUSTE, 'v = v + probas[k] * valeurs[k]**2'),
     t431('m = valeurs[k] * probas[k]', V_JUSTE),
     t431(M_JUSTE, V_JUSTE, '    return sqrt(m)')],
    [t431(M_JUSTE, V_JUSTE, '    return v**0.5'),
     t431(M_JUSTE, 'v = v + probas[k] * valeurs[k]**2', '    return sqrt(v - m**2)')],
    ['Première boucle : `m = m + valeurs[k] * probas[k]` donne $E(X)$. Seconde boucle, une fois'
     ' `m` connu : `v = v + probas[k] * (valeurs[k] - m)**2` donne $V(X)$.',
     'L\'écart type est la racine carrée de la variance : `return sqrt(v)`.'],
    'Il faut connaître l\'espérance en entier avant de calculer les écarts à l\'espérance.')

K_DEBUT = ('def variance(valeurs, probas):\n    m = 0\n    m2 = 0\n'
           '    for k in range(len(valeurs)):\n')
K_BOUCLE = ('        m = m + probas[k] * valeurs[k]\n'
            '        m2 = m2 + probas[k] * valeurs[k]**2\n')


def k431(boucle, fin):
    return K_DEBUT + boucle + fin


V431_KONIG = variation(
    LISTES + ' On admet que $V(X) = E(X^2) - E(X)^2$, où $E(X^2) = \\sum p_k\\,x_k^2$.\n\n'
    'Écris la fonction `variance(valeurs, probas)` qui calcule dans une seule boucle `for`'
    ' l\'espérance `m` $= E(X)$ et `m2` $= E(X^2)$, puis renvoie la variance.',
    [],
    'variance',
    'def variance(valeurs, probas):\n    m = 0\n    m2 = 0\n    for k in range(...):\n        ...\n'
    '    return ...',
    k431(K_BOUCLE, '    return m2 - m**2'),
    ['variance([1, 2, 3], [0.2, 0.5, 0.3])', 'variance([-5, 0, 10], [0.5, 0.3, 0.2])',
     'variance([4], [1])', 'variance([0, 1], [0.5, 0.5])'],
    [k431(K_BOUCLE, '    return m2 - m'),
     k431(K_BOUCLE, '    return m**2 - m2'),
     k431('        m = m + probas[k] * valeurs[k]\n'
          '        m2 = m2 + (probas[k] * valeurs[k])**2\n', '    return m2 - m**2'),
     k431(K_BOUCLE, '    return (m2 - m)**2')],
    [k431(K_BOUCLE, '    return m2 - m * m'),
     k431('        m = m + valeurs[k] * probas[k]\n'
          '        m2 = m2 + valeurs[k] * valeurs[k] * probas[k]\n', '    return m2 - m**2')],
    ['Dans la boucle : `m = m + probas[k] * valeurs[k]` et'
     ' `m2 = m2 + probas[k] * valeurs[k]**2` (le carré porte sur la valeur seulement).',
     'Après la boucle : `return m2 - m**2`, soit $E(X^2) - E(X)^2$.'],
    'Pour $E(X^2)$, on remplace chaque valeur par son carré ; les probabilités ne changent pas.')

# ---------------------------------------------------------------------------
# 3. 1SPE-344 : Monte-Carlo, aire sous la parabole
# ---------------------------------------------------------------------------

def mc(fonction, tirage, corps, fin, arguments='n'):
    return ('from random import random\n\ndef ' + fonction + '(' + arguments + '):\n    c = 0\n'
            '    for k in range(n):\n' + tirage + corps + '\n' + fin)


T01 = '        x = random()\n        y = random()\n'
DEPART_CORPS = '        ...'
DEPART_FIN = '    return ...'

V344_AIRE = variation(
    'On note $\\mathcal{D}$ le domaine du carré $[0\\,;1]\\times[0\\,;1]$ situé sous la parabole'
    ' d\'équation $y = x^2$. ' + CARRE + '\n\n'
    'Écris la fonction `aire(n)` qui tire `n` points au hasard dans le carré et renvoie la'
    ' proportion de ceux qui sont dans $\\mathcal{D}$ : c\'est une estimation de l\'aire de'
    ' $\\mathcal{D}$. ' + GARDER,
    [],
    'aire',
    mc('aire', T01, DEPART_CORPS, DEPART_FIN),
    mc('aire', T01, '        if y <= x**2:\n            c = c + 1', '    return c / n'),
    ['aire(1)', 'aire(10)', 'aire(100)', 'aire(10000)'],
    [mc('aire', T01, '        if y >= x**2:\n            c = c + 1', '    return c / n'),
     mc('aire', T01, '        if y <= x**2:\n            c = c + 1', '    return c'),
     mc('aire', T01, '        if x <= y**2:\n            c = c + 1', '    return c / n'),
     mc('aire', T01, '        if y <= x:\n            c = c + 1', '    return c / n')],
    [mc('aire', T01, '        if x * x > y:\n            c = c + 1', '    return c / n'),
     mc('aire', T01, '        if y < x**2:\n            c += 1', '    return c / n')],
    ['Le point $(x\\,;y)$ est dans $\\mathcal{D}$ quand il est sous la parabole : $y \\leqslant'
     ' x^2$. On compte ces points (`c = c + 1`), puis on renvoie la proportion `c / n`.',
     'Pour $n$ grand, `aire(n)` est proche de l\'aire de $\\mathcal{D}$, qui vaut'
     ' $\\dfrac{1}{3}$.'],
    'Un point est sous la courbe quand son ordonnée est plus petite que $x^2$.')

TA = '        x = {{a}} * random()\n        y = {{b}} * random()\n'

V344_RECTANGLE = variation(
    'On note $\\mathcal{D}$ le domaine situé sous la parabole d\'équation $y = x^2$, au-dessus'
    ' de l\'axe des abscisses, pour $0 \\leqslant x \\leqslant {{a}}$. Il est contenu dans le'
    ' rectangle $[0\\,;{{a}}]\\times[0\\,;{{b}}]$. `random()` renvoie un nombre au hasard dans'
    ' $[0\\,;1[$ : le point $(x\\,;y)$ est donc pris au hasard dans le rectangle.\n\n'
    'Écris la fonction `aire(n)` qui tire `n` points au hasard dans le rectangle et renvoie une'
    ' estimation de l\'aire de $\\mathcal{D}$. ' + GARDER,
    [var('a', '2|3'), var('b', 'eval:a^2')],
    'aire',
    mc('aire', TA, DEPART_CORPS, DEPART_FIN),
    mc('aire', TA, '        if y <= x**2:\n            c = c + 1',
       '    return {{a}} * {{b}} * c / n'),
    ['aire(1)', 'aire(10)', 'aire(100)', 'aire(10000)'],
    [mc('aire', TA, '        if y <= x**2:\n            c = c + 1', '    return c / n'),
     mc('aire', TA, '        if y <= x**2:\n            c = c + 1',
        '    return {{b}} * c / n'),
     mc('aire', TA, '        if y <= x:\n            c = c + 1',
        '    return {{a}} * {{b}} * c / n'),
     mc('aire', TA, '        if y >= x**2:\n            c = c + 1',
        '    return {{a}} * {{b}} * c / n')],
    [mc('aire', TA, '        if y <= x * x:\n            c = c + 1',
        '    return c / n * {{a}}**3'),
     mc('aire', TA, '        if y < x**2:\n            c = c + 1',
        '    p = c / n\n    return p * {{a}} * {{b}}')],
    ['On compte les points sous la parabole ($y \\leqslant x^2$). La proportion `c / n` estime'
     ' la part du rectangle occupée par $\\mathcal{D}$.',
     'Le rectangle a pour aire ${{a}} \\times {{b}}$ : l\'aire de $\\mathcal{D}$ est estimée par'
     ' `{{a}} * {{b}} * c / n`.'],
    'La proportion de points dans $\\mathcal{D}$ est une fraction de l\'aire du rectangle, pas'
    ' l\'aire elle-même.')

V344_ENTRE = variation(
    'On note $\\mathcal{D}$ le domaine compris entre la droite d\'équation $y = x$ et la'
    ' parabole d\'équation $y = x^2$, pour $0 \\leqslant x \\leqslant 1$ (la droite est au-dessus'
    ' de la parabole). ' + CARRE + '\n\n'
    'Écris la fonction `aire(n)` qui tire `n` points au hasard dans le carré et renvoie la'
    ' proportion de ceux qui sont dans $\\mathcal{D}$, estimation de son aire. ' + GARDER,
    [],
    'aire',
    mc('aire', T01, DEPART_CORPS, DEPART_FIN),
    mc('aire', T01, '        if x**2 <= y and y <= x:\n            c = c + 1', '    return c / n'),
    ['aire(1)', 'aire(10)', 'aire(100)', 'aire(10000)'],
    [mc('aire', T01, '        if y <= x:\n            c = c + 1', '    return c / n'),
     mc('aire', T01, '        if y >= x**2:\n            c = c + 1', '    return c / n'),
     mc('aire', T01, '        if x <= y and y <= x**2:\n            c = c + 1',
        '    return c / n'),
     mc('aire', T01, '        if x**2 <= y or y <= x:\n            c = c + 1',
        '    return c / n')],
    [mc('aire', T01, '        if x**2 <= y <= x:\n            c = c + 1', '    return c / n'),
     mc('aire', T01, '        if y <= x:\n            if y >= x * x:\n                c = c + 1',
        '    return c / n')],
    ['Le point est dans $\\mathcal{D}$ quand il est au-dessus de la parabole ET sous la droite :'
     ' `x**2 <= y and y <= x`. On renvoie la proportion `c / n`.',
     'Pour $n$ grand, on trouve environ $\\dfrac{1}{2} - \\dfrac{1}{3} = \\dfrac{1}{6}$.'],
    'Deux conditions à la fois : `and`.')

# ---------------------------------------------------------------------------
# 4. 1SPE-427 : Monte-Carlo, π
# ---------------------------------------------------------------------------

QUART = ('Le quart de disque $\\mathcal{Q}$ de centre $O$ et de rayon $1$ situé dans le carré'
         ' $[0\\,;1]\\times[0\\,;1]$ a pour aire $\\dfrac{\\pi}{4}$. ')
SI_Q = '        if x**2 + y**2 <= 1:\n            c = c + 1'

V427_QUART = variation(
    QUART + CARRE + '\n\n'
    'Écris la fonction `estimation_pi(n)` qui tire `n` points au hasard dans le carré, compte'
    ' ceux qui sont dans $\\mathcal{Q}$ et renvoie une estimation de $\\pi$. ' + GARDER,
    [],
    'estimation_pi',
    mc('estimation_pi', T01, DEPART_CORPS, DEPART_FIN),
    mc('estimation_pi', T01, SI_Q, '    return 4 * c / n'),
    ['estimation_pi(1)', 'estimation_pi(10)', 'estimation_pi(100)', 'estimation_pi(10000)'],
    [mc('estimation_pi', T01, SI_Q, '    return c / n'),
     mc('estimation_pi', T01, '        if x + y <= 1:\n            c = c + 1',
        '    return 4 * c / n'),
     mc('estimation_pi', T01, '        if x**2 + y**2 >= 1:\n            c = c + 1',
        '    return 4 * c / n'),
     mc('estimation_pi', T01, SI_Q, '    return c / n / 4')],
    [mc('estimation_pi', T01, '        if x * x + y * y < 1:\n            c = c + 1',
        '    return 4 * c / n'),
     mc('estimation_pi', T01, SI_Q, '    return c / n * 4')],
    ['Le point est dans $\\mathcal{Q}$ quand sa distance à $O$ est au plus $1$ :'
     ' $x^2 + y^2 \\leqslant 1$. La proportion `c / n` estime $\\dfrac{\\pi}{4}$.',
     'Donc $\\pi$ est estimé par `4 * c / n`.'],
    'La proportion de points dans $\\mathcal{Q}$ estime son aire, $\\dfrac{\\pi}{4}$ : que faire'
    ' pour obtenir $\\pi$ ?')

TD = '        x = 2 * random() - 1\n        y = 2 * random() - 1\n'

V427_DISQUE = variation(
    'Le disque $\\mathcal{C}$ de centre $O$ et de rayon $1$, d\'aire $\\pi$, est contenu dans le'
    ' carré $[-1\\,;1]\\times[-1\\,;1]$. `random()` renvoie un nombre au hasard dans $[0\\,;1[$ :'
    ' avec `2 * random() - 1`, le point $(x\\,;y)$ est pris au hasard dans ce carré.\n\n'
    'Écris la fonction `estimation_pi(n)` qui tire `n` points au hasard dans le carré et renvoie'
    ' une estimation de $\\pi$. ' + GARDER,
    [],
    'estimation_pi',
    mc('estimation_pi', TD, DEPART_CORPS, DEPART_FIN),
    mc('estimation_pi', TD, SI_Q, '    return 4 * c / n'),
    ['estimation_pi(1)', 'estimation_pi(10)', 'estimation_pi(100)', 'estimation_pi(10000)'],
    [mc('estimation_pi', TD, SI_Q, '    return c / n'),
     mc('estimation_pi', TD, SI_Q, '    return 2 * c / n'),
     mc('estimation_pi', TD, '        if x + y <= 1:\n            c = c + 1',
        '    return 4 * c / n'),
     mc('estimation_pi', TD, '        if x**2 + y**2 <= 2:\n            c = c + 1',
        '    return 4 * c / n')],
    [mc('estimation_pi', TD, '        if x * x + y * y < 1:\n            c = c + 1',
        '    return 4 * c / n'),
     mc('estimation_pi', TD, SI_Q, '    return c / n * 4')],
    ['Le point est dans le disque quand $x^2 + y^2 \\leqslant 1$. La proportion `c / n` estime'
     ' le rapport des aires $\\dfrac{\\pi}{4}$ (le carré a pour côté $2$, donc pour aire $4$).',
     'Donc $\\pi$ est estimé par `4 * c / n`.'],
    'Quelle est l\'aire du carré $[-1\\,;1]\\times[-1\\,;1]$ ?')


def serie(boucle_c, ajout, debut='    L = []\n'):
    return ('from random import random\n\ndef estimations(n, m):\n' + debut +
            '    for j in range(m):\n' + boucle_c +
            '        for k in range(n):\n            x = random()\n            y = random()\n'
            + ajout + '\n    return L')


C0 = '        c = 0\n'
SI_Q2 = '            if x**2 + y**2 <= 1:\n                c = c + 1'
AJOUT = SI_Q2 + '\n        L.append(4 * c / n)'

V427_SERIE = variation(
    QUART + CARRE + ' Chaque estimation de $\\pi$ par cette méthode donne un résultat'
    ' différent.\n\n'
    'Écris la fonction `estimations(n, m)` qui renvoie la liste de `m` estimations de $\\pi$,'
    ' chacune obtenue avec `n` points tirés au hasard. ' + GARDER,
    [],
    'estimations',
    serie(C0, '            ...\n        ...'),
    serie(C0, AJOUT),
    ['estimations(10, 1)', 'estimations(100, 3)', 'estimations(1000, 5)'],
    [serie('', AJOUT, '    L = []\n    c = 0\n'),
     serie(C0, SI_Q2 + '\n            L.append(4 * c / n)'),
     serie(C0, SI_Q2 + '\n        L.append(c / n)'),
     serie(C0, SI_Q2 + '\n        L = [4 * c / n]')],
    [serie(C0, SI_Q2 + '\n        L = L + [4 * c / n]'),
     serie(C0, '            if x * x + y * y < 1:\n                c += 1\n'
           '        L.append(c / n * 4)')],
    ['Pour chacune des `m` estimations : on remet le compteur à zéro (`c = 0`), on tire les `n`'
     ' points en comptant ceux du quart de disque, puis on ajoute `4 * c / n` à la liste.',
     'L\'ajout se fait après la boucle des `n` points, une fois par estimation.'],
    'Deux boucles : l\'une pour les `m` estimations, l\'autre, dedans, pour les `n` points.')

MODELES = [
    modele('01-esperance', {'noeud': 'Probabilités > Variables aléatoires', 'point': '1SPE-359'},
           'Programmer le calcul d\'une espérance en Python',
           'Écrire en Python l\'espérance d\'une variable aléatoire donnée par la liste de ses'
           ' valeurs et de leurs probabilités, le gain moyen d\'un dé, d\'un jeu avec mise',
           6, [V359_LISTES, V359_DE, V359_MISE]),
    modele('02-variance', {'noeud': 'Probabilités > Variables aléatoires', 'point': '1SPE-431'},
           'Programmer le calcul d\'une variance et d\'un écart type en Python',
           'Écrire en Python la variance d\'une variable aléatoire, son écart type, la variance'
           ' par E(X²) − E(X)²',
           6, [V431_VARIANCE, V431_ECART, V431_KONIG]),
    modele('03-monte-carlo-parabole', {'noeud': 'Statistiques > Échantillonnage > simulation',
                                       'point': '1SPE-344'},
           'Estimer une aire sous une parabole par Monte-Carlo en Python',
           'Écrire en Python la méthode de Monte-Carlo pour l\'aire sous y = x² : dans le carré'
           ' unité, dans un rectangle, entre la droite y = x et la parabole',
           3, [V344_AIRE, V344_RECTANGLE, V344_ENTRE]),
    modele('04-monte-carlo-pi', {'noeud': 'Statistiques > Échantillonnage > simulation',
                                 'point': '1SPE-427'},
           'Estimer π par la méthode de Monte-Carlo en Python',
           'Écrire en Python l\'estimation de π par Monte-Carlo : quart de disque, disque entier,'
           ' liste de plusieurs estimations',
           4, [V427_QUART, V427_DISQUE, V427_SERIE]),
]

# ---------------------------------------------------------------------------
# Vérification en vrai Python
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
