"""Écrit les 4 modèles neufs du groupe « Moyenne et écart type avec Python » (objectifs 24 et 25), 2de.

Pas de listes : les fonctions reçoivent quatre nombres (les listes sont au programme de 1re).

Usage : python3 docs/wip/questions/objectifs-2de-statistiques/g6.py scripts/questions/2de-objectifs-statistiques-python
"""
import sys

from commun import G, case, distinctes, err, groupe, qcm, var, variation

modele = groupe(sys.argv[1], 'Algorithmique > Fonctions Python', G)


def code(*lignes):
    return '```python\n' + '\n'.join(lignes) + '\n```'


DEF = 'def f(a, b, c, d):'
MOYENNE4 = code(DEF, '    s = a + b + c + d', '    return s / 4')
ECART = [DEF, '    m = (a + b + c + d) / 4', '    s = (a - m)**2', '    s = s + (b - m)**2', '    s = s + (c - m)**2', '    s = s + (d - m)**2']
INTRO = 'On considère cette fonction Python.\n\n'

# --- Objectif 24 : dire ce que calcule une fonction -----------------------------------------------------------------
H24 = 'Lis la ligne qui commence par `return` : que contient chaque variable à ce moment-là ?'
QA = ['la somme des quatre valeurs', 'la moyenne des quatre valeurs', 'une moyenne avec des coefficients', 'le nombre de valeurs']
EA = {0: ('Somme', 'Regarde la dernière ligne : la somme est encore divisée.'), 1: ('Moyenne', 'La moyenne simple est la somme divisée par le nombre de valeurs : ce n\'est pas ce que renvoie la dernière ligne.'),
      2: ('Moyenne avec coefficients', 'Aucune valeur n\'est multipliée par un coefficient.'), 3: ('Nombre de valeurs', 'Le nombre de valeurs est seulement le nombre par lequel on divise pour une moyenne.')}


def dire(programme, options, juste, erreurs, etape):
    return qcm(INTRO + programme + '\n\nElle renvoie :', options, juste, {i: e for i, e in erreurs.items() if i != juste}, [], [etape], H24)


modele('O24a-moyenne-ou-somme', 'Dire ce que calcule une fonction Python : cas 1', 'Une moyenne, une somme ou une moyenne avec des coefficients.', '2-233',
       [dire(MOYENNE4, QA, 1, EA, 'La fonction additionne les quatre valeurs, puis divise par $4$ : c\'est leur moyenne.'),
        dire(code(DEF, '    s = a + b', '    s = s + c', '    s = s + d', '    return s'), QA, 0, EA, 'La fonction ajoute les valeurs une à une et renvoie le résultat sans le diviser : c\'est leur somme.'),
        dire(code(DEF, '    s = a + 2*b + 3*c + 4*d', '    return s / 10'), QA, 2, EA, 'Les valeurs sont multipliées par $1$, $2$, $3$ et $4$, et la somme est divisée par $1+2+3+4=10$.')], [{}, {}, {}], delay=60)
QB = ['la moyenne des quatre valeurs', 'l\'écart type des quatre valeurs', 'le carré de leur écart type', 'la somme des carrés des écarts à la moyenne']
EB = {0: ('Moyenne', 'La moyenne est calculée à la première ligne, mais ce n\'est pas elle que la fonction renvoie.'), 1: ('Écart type', 'Pour l\'écart type, il faut la racine carrée de la moyenne des carrés des écarts : relis la dernière ligne.'),
      2: ('Carré de l\'écart type', 'Le carré de l\'écart type est la moyenne des carrés des écarts : relis la dernière ligne.'), 3: ('Somme des carrés', 'La somme des carrés des écarts n\'est qu\'une étape : relis la dernière ligne.')}
RAC = 'from math import sqrt'
modele('O24b-ecart-type', 'Dire ce que calcule une fonction Python : cas 2', 'Un écart type, son carré ou une moyenne.', '2-417',
       [dire(code(RAC, '', *ECART, '    return sqrt(s / 4)'), QB, 1, EB, '`m` est la moyenne et `s` la somme des carrés des écarts. La racine carrée de `s / 4` est l\'écart type.'),
        dire(code(*ECART, '    return s / 4'), QB, 2, EB, '`m` est la moyenne et `s` la somme des carrés des écarts. `s / 4` est le carré de l\'écart type : il manque la racine carrée.'),
        dire(code(*ECART, '    return s'), QB, 3, EB, '`m` est la moyenne et `s` la somme des carrés des écarts : la fonction renvoie cette somme.')], [{}, {}, {}], delay=90)

# --- Objectif 25 : valeur renvoyée ----------------------------------------------------------------------------------
V4 = [var(x, '6..18') for x in 'abcd']
APPEL = '\n\n`f({{a}}, {{b}}, {{c}}, {{d}})` renvoie $?$.'
S = 'a+b+c+d'
P = 'a+2*b+3*c+4*d'
H25 = 'Remplace `a`, `b`, `c` et `d` par leurs valeurs, puis fais les calculs ligne par ligne.'
SANS = err('{{T}}', 'Somme sans division', 'C\'est la valeur de `s` : la dernière ligne la divise encore.')
modele('O25b-moyenne', 'Trouver la valeur renvoyée par une fonction Python : cas 1', 'Une moyenne.', '2-233',
       [variation(INTRO + MOYENNE4 + APPEL, V4 + [var('T', 'eval:' + S)], [case('{{eval:T/4;d}}', [SANS, err('{{eval:a+b+c+d/4;d}}', 'Dernière valeur seule divisée', 'Toute la somme est divisée par 4, pas seulement la dernière valeur.'), err('{{eval:T/2;d}}', 'Division par 2', 'La dernière ligne divise la somme par 4.')])],
                  ['`s` vaut ${{a}}+{{b}}+{{c}}+{{d}}={{T}}$.', 'La fonction renvoie $\\dfrac{ {{T}} }{4}={{eval:T/4;d}}$.'], H25),
        variation(INTRO + code(DEF, '    s = a + 2*b + 3*c + 4*d', '    return s / 10') + APPEL, V4 + [var('T', 'eval:' + P)],
                  [case('{{eval:T/10;d}}', [SANS, err('{{eval:(%s)/4;d}}' % S, 'Coefficients oubliés', 'Tu as fait la moyenne simple : la deuxième ligne multiplie les valeurs par des coefficients.'), err('{{eval:T/4;d}}', 'Division par 4', 'La dernière ligne divise par la somme des coefficients, pas par le nombre de valeurs.')])],
                  ['`s` vaut ${{a}}+2\\times{{b}}+3\\times{{c}}+4\\times{{d}}={{T}}$.', 'La fonction renvoie $\\dfrac{ {{T}} }{10}={{eval:T/10;d}}$.'], H25, distinctes('T/10', f'({S})/4'))],
       [{'a': 12, 'b': 9, 'c': 15, 'd': 10}, {'a': 12, 'b': 9, 'c': 15, 'd': 14}], delay=75)


def ecart(ds, sg):
    """Valeurs m + e·k (e dans ds, de somme nulle), d'écart type sg·k."""
    noms = dict(zip('abcd', ds))
    return variation(INTRO + code(RAC, '', *ECART, '    return sqrt(s / 4)') + APPEL, [var('k', '1..3'), var('m', '22..40')] + [var(x, 'eval:m+(%d)*k' % e) for x, e in noms.items()],
                     [case('{{eval:%d*k}}' % sg, [err('{{eval:%d*k^2}}' % sg ** 2, 'Racine carrée oubliée', '`sqrt` est la racine carrée : la dernière ligne la calcule.'), err('{{m}}', 'Moyenne', 'C\'est la valeur de `m`, la moyenne : la fonction continue ses calculs.'), err('{{eval:%d*k^2}}' % (4 * sg ** 2), 'Somme des carrés', 'C\'est la valeur de `s` : la dernière ligne la divise par 4, puis prend la racine carrée.')])],
                     ['`m` vaut ${{m}}$.', '`s` vaut $' + '+'.join('{{eval:%d*k^2}}' % (e * e) for e in ds) + '={{eval:%d*k^2}}$.' % (4 * sg ** 2), 'La fonction renvoie $\\sqrt{\\dfrac{ {{eval:%d*k^2}} }{4}}=\\sqrt{ {{eval:%d*k^2}} }={{eval:%d*k}}$.' % (4 * sg ** 2, sg ** 2, sg)],
                     H25 + ' En Python, `**2` met au carré.', distinctes(f'{sg}*k', f'{sg ** 2}*k^2', 'm', f'{4 * sg ** 2}*k^2'))


modele('O25c-ecart-type', 'Trouver la valeur renvoyée par une fonction Python : cas 2', 'Un écart type.', '2-417',
       [ecart([7, -1, -7, 1], 5), ecart([-2, 2, 2, -2], 2)], [{'k': 1, 'm': 30}, {'k': 2, 'm': 25}], delay=150)
