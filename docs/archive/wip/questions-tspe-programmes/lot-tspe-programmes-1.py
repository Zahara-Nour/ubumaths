"""Écrit les 3 modèles du lot 1 « programmes Python à écrire : dénombrement » de la Tle spé
dans scripts/questions/tspe-programmes-1/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-tspe-programmes » (journal docs/archive/wip/questions-tspe-programmes-progress.md),
décisions D1 (tri) et D2 (forme, rangement, accès) de David (2026-12-01) : un modèle par point,
rangé sur le nœud du point ; énoncé en mots, début de fonction fourni (`depart:`), 3 variations ;
boucle exigée (Q3 : la case n'interdit ni `math.comb` ni `itertools`, la boucle suffit) ; niveau
au-dessus du modèle « lire un programme » du même point (relevé prod du 2026-12-01 : 323 → 3,
324 → 4, 325 → 2). 324 limité au tirage d'une permutation et aux permutations de 3 éléments (Q2).

| # | Point    | Titre                                                     | Niv. | Nœud                                                    |
| 1 | TSPE-323 | Construire le triangle de Pascal en Python                | 4    | Dénombrement > Combinaisons > triangle de Pascal        |
| 2 | TSPE-324 | Programmer des permutations en Python                     | 5    | Dénombrement > Arrangements et permutations > permutations |
| 3 | TSPE-325 | Écrire les parties à 2 ou 3 éléments d'une liste en Python | 3    | Dénombrement > Combinaisons > combinaisons              |

Hasard (324) : les lignes qui tirent au hasard sont DONNÉES dans le départ ; la case refixe la
graine 0 (`judge-python-case.ts`) juste avant la solution et juste avant le programme de l'élève,
à chaque essai. La vérification fait de même (graine 0) et compte, pour information, les graines
1 à 29 où une erreur passerait.

Résultats entiers ou listes d'entiers : pas de `tolérance:` (comparaison exacte).

`exiger: boucle` refuse une liste en compréhension seule (`uses_loop` ne compte que `for` et
`while` écrits en instructions ; vu dans l'aperçu admin) : les consignes demandent des boucles
`for`, les variantes justes en sont donc toutes.

Pièges (lots de 1re spé) : jamais `i` ni `e` en variable du moteur ; `\\ldots`, pas `\\dots` ;
`{{…}}` collé tel quel dans le code (entiers seulement).

    python3 docs/archive/wip/questions-tspe-programmes/lot-tspe-programmes-1.py scripts/questions/tspe-programmes-1
"""
import itertools
import json
import os
import random
import re
import signal
import sys

DOSSIER = sys.argv[1]
TOLERANCE = 0  # aucun bloc ne porte `tolérance:` : égalité exacte, comme la case
GRAINE_CASE = 0  # judge-python-case.ts : `seed: 0`

# ---------------------------------------------------------------------------
# Gabarit
# ---------------------------------------------------------------------------

def modele(nom, rangement, title, description, level, variations):
    return nom, {'rangement': rangement, 'title': title, 'description': description,
                 'grades': ['T_SPE'], 'level': level, 'delay': 240, 'status': 'draft',
                 'variations': [v['json'] for v in variations]}, variations


def bloc(fonction, depart, solution, essais, exiger):
    def litteral(code):
        return '|\n' + '\n'.join('  ' + l if l else '' for l in code.strip('\n').split('\n'))
    lignes = ['```python-a-ecrire', 'fonction: ' + fonction,
              'depart: ' + litteral(depart), 'solution: ' + litteral(solution),
              'essais: ' + ' ; '.join(essais), 'exiger: ' + exiger]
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


GARDER = ('Garde telles quelles les lignes qui tirent au hasard : ton programme est essayé avec'
          ' les mêmes tirages que la solution.')

# ---------------------------------------------------------------------------
# 1. TSPE-323 : triangle de Pascal
# ---------------------------------------------------------------------------

PASCAL = ('Les coefficients binomiaux vérifient la relation de Pascal :'
          ' $\\dbinom{n+1}{k} = \\dbinom{n}{k-1} + \\dbinom{n}{k}$ pour $1 \\leqslant k \\leqslant n$,'
          ' et $\\dbinom{n+1}{0} = \\dbinom{n+1}{n+1} = 1$.')


def suivante(corps, fin='    return M'):
    return 'def suivante(L):\n    M = [1]\n' + corps + '\n' + fin


SUIV = '    for k in range(1, len(L)):\n        M.append(L[k - 1] + L[k])\n    M.append(1)'

V323_SUIVANTE = variation(
    PASCAL + ' La ligne $n$ du triangle de Pascal est la liste'
    ' $\\left[\\dbinom{n}{0}, \\dbinom{n}{1}, \\ldots, \\dbinom{n}{n}\\right]$.\n\n'
    'Écris la fonction `suivante(L)` qui reçoit la ligne $n$ (une liste `L`) et renvoie la'
    ' ligne $n+1$. Par exemple, `suivante([1, 2, 1])` renvoie `[1, 3, 3, 1]`. Utilise une'
    ' boucle `for`.',
    [],
    'suivante',
    'def suivante(L):\n    M = [1]\n    for k in range(...):\n        ...\n    ...\n    return M',
    suivante(SUIV),
    ['suivante([1])', 'suivante([1, 1])', 'suivante([1, 3, 3, 1])',
     'suivante([1, 5, 10, 10, 5, 1])'],
    [suivante('    for k in range(1, len(L)):\n        M.append(L[k - 1] + L[k])'),
     suivante('    for k in range(len(L)):\n        M.append(L[k - 1] + L[k])\n    M.append(1)'),
     suivante('    for k in range(1, len(L)):\n        M.append(L[k])\n    M.append(1)'),
     suivante('    for k in range(1, len(L) - 1):\n        M.append(L[k - 1] + L[k])\n'
              '    M.append(1)')],
    ['def suivante(L):\n    M = [1]\n    for k in range(len(L) - 1):\n'
     '        M.append(L[k] + L[k + 1])\n    M.append(1)\n    return M',
     'def suivante(L):\n    M = [1]\n    k = 1\n    while k < len(L):\n'
     '        M = M + [L[k - 1] + L[k]]\n        k = k + 1\n    return M + [1]'],
    ['La ligne $n+1$ commence par $1$, finit par $1$, et entre les deux chaque coefficient est'
     ' la somme des deux coefficients voisins de la ligne $n$ : `L[k - 1] + L[k]` pour `k`'
     ' de $1$ à `len(L) - 1`, soit `range(1, len(L))`.',
     'On termine par `M.append(1)`, après la boucle.'],
    'La ligne $n+1$ a un élément de plus que la ligne $n$ : les deux $1$ aux bouts, et les sommes'
    ' de deux voisins au milieu.')


def ligne(corps):
    return 'def ligne(n):\n    L = [1]\n' + corps + '\n    return L'


LIGNE = ('    for j in range(n):\n        M = [1]\n        for k in range(1, len(L)):\n'
         '            M.append(L[k - 1] + L[k])\n        M.append(1)\n        L = M')

V323_LIGNE = variation(
    PASCAL + '\n\nÉcris la fonction `ligne(n)` qui renvoie la liste'
    ' $\\left[\\dbinom{n}{0}, \\dbinom{n}{1}, \\ldots, \\dbinom{n}{n}\\right]$ : pars de la'
    ' ligne $0$, `[1]`, et construis les lignes suivantes une par une avec la relation de'
    ' Pascal.',
    [],
    'ligne',
    'def ligne(n):\n    L = [1]\n    for j in range(...):\n        ...\n    return L',
    ligne(LIGNE),
    ['ligne(0)', 'ligne(1)', 'ligne(4)', 'ligne(7)'],
    [ligne(LIGNE.replace('range(n)', 'range(n - 1)')),
     ligne(LIGNE.replace('range(n)', 'range(n + 1)')),
     ligne(LIGNE.replace('        M.append(1)\n', '')),
     ligne(LIGNE.replace('M = [1]', 'M = []'))],
    [ligne('    for j in range(n):\n'
           '        L = [1] + [L[k - 1] + L[k] for k in range(1, len(L))] + [1]'),
     ligne('    for j in range(n):\n        M = [1]\n        for k in range(len(L) - 1):\n'
           '            M.append(L[k] + L[k + 1])\n        L = M + [1]')],
    ['On part de `L = [1]` (ligne $0$) et on fabrique `n` fois la ligne suivante :'
     ' `range(n)`.',
     'Pour passer d\'une ligne `L` à la suivante `M` : `M` commence par $1$, reçoit les sommes'
     ' `L[k - 1] + L[k]` pour `k` de $1$ à `len(L) - 1`, puis finit par $1$. Enfin `L = M`.'],
    'Combien de fois faut-il passer d\'une ligne à la suivante pour aller de la ligne $0$ à la'
    ' ligne $n$ ?')


def triangle(corps):
    return 'def triangle(n):\n    T = [[1]]\n' + corps + '\n    return T'


TRI = ('    for j in range(n):\n        L = T[-1]\n        M = [1]\n'
       '        for k in range(1, len(L)):\n            M.append(L[k - 1] + L[k])\n'
       '        M.append(1)\n        T.append(M)')

V323_TRIANGLE = variation(
    PASCAL + '\n\nÉcris la fonction `triangle(n)` qui renvoie la liste des lignes $0$ à $n$ du'
    ' triangle de Pascal, chaque ligne étant elle-même une liste. Par exemple, `triangle(2)`'
    ' renvoie `[[1], [1, 1], [1, 2, 1]]`. Utilise une boucle `for`.',
    [],
    'triangle',
    'def triangle(n):\n    T = [[1]]\n    for j in range(...):\n        L = T[-1]\n        ...\n'
    '    return T',
    triangle(TRI),
    ['triangle(0)', 'triangle(1)', 'triangle(3)', 'triangle(6)'],
    [triangle(TRI.replace('range(n)', 'range(n + 1)')),
     triangle(TRI.replace('L = T[-1]', 'L = T[0]')),
     triangle(TRI.replace('        M.append(1)\n', '')),
     triangle(TRI.replace('T.append(M)', 'T = [M]'))],
    [triangle('    for j in range(n):\n        L = T[j]\n'
              '        T.append([1] + [L[k - 1] + L[k] for k in range(1, len(L))] + [1])'),
     triangle('    for j in range(1, n + 1):\n        L = T[j - 1]\n        M = [1]\n'
              '        for k in range(1, j):\n            M.append(L[k - 1] + L[k])\n'
              '        M.append(1)\n        T.append(M)')],
    ['`T[-1]` est la dernière ligne construite. On fabrique la suivante `M` avec la relation de'
     ' Pascal ($1$, les sommes `L[k - 1] + L[k]`, $1$), puis on l\'ajoute au triangle :'
     ' `T.append(M)`.',
     'On répète `n` fois pour aller de la ligne $0$ à la ligne $n$ : `range(n)`.'],
    'Chaque tour de boucle ajoute UNE ligne au triangle, calculée à partir de la dernière.')

# ---------------------------------------------------------------------------
# 2. TSPE-324 : permutations
# ---------------------------------------------------------------------------

def sans_remise(corps):
    return ('from random import randint\n\ndef permutation_hasard(L):\n    reste = list(L)\n'
            '    P = []\n    while len(reste) > 0:\n        j = randint(0, len(reste) - 1)\n'
            + corps + '\n    return P')


V324_SANS_REMISE = variation(
    'Pour tirer au hasard une permutation des éléments d\'une liste `L`, on tire un élément'
    ' parmi ceux qui restent, on le place à la suite de la permutation `P` et on le retire de'
    ' `reste`, jusqu\'à ce qu\'il n\'en reste plus. `randint(0, m)` renvoie un entier au hasard'
    ' entre $0$ et $m$ (compris) : `j` est la position de l\'élément tiré dans `reste`.\n\n'
    'Complète la fonction `permutation_hasard(L)`. ' + GARDER,
    [],
    'permutation_hasard',
    sans_remise('        ...'),
    sans_remise('        P.append(reste[j])\n        del reste[j]'),
    ['permutation_hasard([1, 2, 3])', 'permutation_hasard(["a", "b", "c", "d", "e"])',
     'permutation_hasard([10, 20, 30, 40, 50, 60, 70, 80])'],
    [sans_remise('        del reste[j]\n        P.append(reste[j])'),
     sans_remise('        P.append(reste[0])\n        del reste[0]'),
     sans_remise('        P.append(j)\n        del reste[j]'),
     sans_remise('        P.append(reste[j])\n        del reste[-1]')],
    [sans_remise('        P.append(reste.pop(j))'),
     sans_remise('        x = reste[j]\n        P = P + [x]\n        reste.remove(x)')],
    ['L\'élément tiré est `reste[j]` : on l\'ajoute à la permutation (`P.append(reste[j])`),'
     ' puis on l\'enlève de `reste` (`del reste[j]`) pour ne pas le tirer deux fois.',
     'L\'ordre compte : si on supprime d\'abord, `reste[j]` désigne un autre élément.'],
    'Deux gestes à chaque tour : placer l\'élément tiré dans `P`, puis l\'enlever de `reste`.',
    exiger='boucle')


def echanges(corps):
    return ('from random import randint\n\ndef melange(n):\n    L = list(range(1, n + 1))\n'
            '    for k in range(n - 1, 0, -1):\n        j = randint(0, k)\n' + corps +
            '\n    return L')


V324_ECHANGES = variation(
    'On tire au hasard une permutation de $[1, 2, \\ldots, n]$ par échanges : pour `k` allant'
    ' de $n-1$ à $1$, on tire une position `j` au hasard entre $0$ et `k` (compris), puis on'
    ' échange les éléments de positions `k` et `j` de la liste.\n\n'
    'Complète la fonction `melange(n)` en écrivant l\'échange. ' + GARDER,
    [],
    'melange',
    echanges('        ...'),
    echanges('        L[k], L[j] = L[j], L[k]'),
    ['melange(2)', 'melange(5)', 'melange(9)'],
    [echanges('        L[k] = L[j]\n        L[j] = L[k]'),
     echanges('        L[j] = L[k]'),
     echanges('        L[k], L[0] = L[0], L[k]'),
     echanges('        L[k - 1], L[j] = L[j], L[k - 1]')],
    [echanges('        x = L[k]\n        L[k] = L[j]\n        L[j] = x'),
     echanges('        L[j], L[k] = L[k], L[j]')],
    ['Pour échanger deux éléments, il faut garder l\'un d\'eux de côté : `x = L[k]`, puis'
     ' `L[k] = L[j]`, puis `L[j] = x`. En Python, on peut aussi écrire'
     ' `L[k], L[j] = L[j], L[k]`.',
     'Écrire `L[k] = L[j]` puis `L[j] = L[k]` ne marche pas : l\'ancienne valeur de `L[k]` est'
     ' perdue dès la première ligne.'],
    'Que contient `L[k]` juste après `L[k] = L[j]` ?')


def perm3(condition):
    return ('def permutations3(L):\n    P = []\n    for a in range(3):\n'
            '        for b in range(3):\n            for c in range(3):\n'
            '                if ' + condition + ':\n'
            '                    P.append([L[a], L[b], L[c]])\n    return P')


V324_TROIS = variation(
    'Une permutation d\'une liste `L` de $3$ éléments s\'écrit `[L[a], L[b], L[c]]`, où `a`,'
    ' `b` et `c` sont les trois positions $0$, $1$, $2$ dans un certain ordre (deux à deux'
    ' différentes).\n\n'
    'Écris la fonction `permutations3(L)` qui renvoie la liste des $6$ permutations de `L`.'
    ' Parcours `a`, puis `b`, puis `c` de $0$ à $2$ avec trois boucles `for` imbriquées, dans'
    ' cet ordre : la première permutation est `[L[0], L[1], L[2]]`, la deuxième'
    ' `[L[0], L[2], L[1]]`.',
    [],
    'permutations3',
    'def permutations3(L):\n    P = []\n    for a in range(3):\n        for b in range(3):\n'
    '            for c in range(3):\n                ...\n    return P',
    perm3('a != b and a != c and b != c'),
    ['permutations3([1, 2, 3])', 'permutations3(["x", "y", "z"])', 'permutations3([7, 0, 4])'],
    [perm3('a != b and b != c'),
     perm3('a != b or a != c or b != c'),
     perm3('a < b and b < c'),
     perm3('a != b')],
    [perm3('a != b and b != c and c != a'),
     'def permutations3(L):\n    P = []\n    for a in range(3):\n        for b in range(3):\n'
     '            if b != a:\n                c = 3 - a - b\n'
     '                P.append([L[a], L[b], L[c]])\n    return P'],
    ['Les trois positions doivent être deux à deux différentes : `a != b`, `a != c` ET'
     ' `b != c` (les trois conditions, avec `and`).',
     'Sur les $3 \\times 3 \\times 3 = 27$ triplets de positions, il en reste $3! = 6$.'],
    'Une permutation utilise chaque position une fois et une seule : quelles conditions sur `a`,'
    ' `b` et `c` ?')

# ---------------------------------------------------------------------------
# 3. TSPE-325 : parties à 2 ou 3 éléments
# ---------------------------------------------------------------------------

def paires(debut_j, ajout='[L[a], L[b]]'):
    return ('def paires(L):\n    P = []\n    for a in range(len(L)):\n'
            '        for b in range(' + debut_j + ', len(L)):\n'
            '            P.append(' + ajout + ')\n    return P')


V325_PAIRES = variation(
    'Les éléments de la liste `L` sont deux à deux différents. Une partie à $2$ éléments de'
    ' `L` s\'écrit `[L[a], L[b]]` avec `a < b`.\n\n'
    'Écris la fonction `paires(L)` qui renvoie la liste de toutes les parties à $2$ éléments de'
    ' `L`, chacune une seule fois, avec deux boucles `for` : `a` de $0$ à `len(L) - 1`, puis'
    ' `b` de `a + 1` à `len(L) - 1`. Par exemple, `paires([1, 2, 3])` renvoie'
    ' `[[1, 2], [1, 3], [2, 3]]`.',
    [],
    'paires',
    'def paires(L):\n    P = []\n    for a in range(len(L)):\n        for b in range(...):\n'
    '            ...\n    return P',
    paires('a + 1'),
    ['paires([1, 2])', 'paires([1, 2, 3])', 'paires(["a", "b", "c", "d"])',
     'paires([5, 8, 13, 21, 34])'],
    [paires('a'),
     paires('0'),
     paires('a + 1', '[a, b]'),
     'def paires(L):\n    P = []\n    for a in range(len(L)):\n        for b in range(len(L)):\n'
     '            if a != b:\n                P.append([L[a], L[b]])\n    return P'],
    ['def paires(L):\n    P = []\n    for a in range(len(L) - 1):\n'
     '        for b in range(a + 1, len(L)):\n            P.append([L[a], L[b]])\n    return P',
     'def paires(L):\n    P = []\n    for a in range(len(L)):\n        for b in range(len(L)):\n'
     '            if a < b:\n                P.append([L[a], L[b]])\n    return P'],
    ['Pour ne prendre chaque partie qu\'une fois, la deuxième position `b` commence juste après'
     ' la première : `range(a + 1, len(L))`.',
     'Avec $n$ éléments, on obtient $\\dbinom{n}{2} = \\dfrac{n(n-1)}{2}$ parties.'],
    '`[1, 2]` et `[2, 1]` sont la même partie : comment éviter de la prendre deux fois ?')


def triplets(cond_b, cond_c):
    return ('def triplets(L):\n    T = []\n    n = len(L)\n    for a in range(n):\n'
            '        for b in range(' + cond_b + ', n):\n'
            '            for c in range(' + cond_c + ', n):\n'
            '                T.append([L[a], L[b], L[c]])\n    return T')


V325_TRIPLETS = variation(
    'Les éléments de la liste `L` sont deux à deux différents. Une partie à $3$ éléments de'
    ' `L` s\'écrit `[L[a], L[b], L[c]]` avec `a < b < c`.\n\n'
    'Écris la fonction `triplets(L)` qui renvoie la liste de toutes les parties à $3$ éléments'
    ' de `L`, chacune une seule fois, avec trois boucles `for` imbriquées sur `a`, `b`, `c`.'
    ' Par exemple, `triplets([1, 2, 3, 4])` renvoie'
    ' `[[1, 2, 3], [1, 2, 4], [1, 3, 4], [2, 3, 4]]`.',
    [],
    'triplets',
    'def triplets(L):\n    T = []\n    n = len(L)\n    for a in range(n):\n        ...\n    return T',
    triplets('a + 1', 'b + 1'),
    ['triplets([1, 2, 3])', 'triplets([1, 2, 3, 4])', 'triplets(["a", "b", "c", "d", "e"])',
     'triplets([2, 3, 5, 7, 11, 13])'],
    [triplets('a + 1', 'a + 1'),
     triplets('a', 'b'),
     triplets('a + 1', 'a + 2'),
     triplets('0', '0')],
    [triplets('a + 1', 'b + 1').replace('range(n):', 'range(n - 2):', 1),
     'def triplets(L):\n    T = []\n    n = len(L)\n    for a in range(n):\n'
     '        for b in range(n):\n            for c in range(n):\n'
     '                if a < b < c:\n                    T.append([L[a], L[b], L[c]])\n'
     '    return T'],
    ['Pour avoir `a < b < c`, `b` commence juste après `a` et `c` juste après `b` :'
     ' `range(a + 1, n)` puis `range(b + 1, n)`.',
     'Avec $n$ éléments, on obtient $\\dbinom{n}{3}$ parties.'],
    'Même idée que pour les paires, avec une boucle de plus : chaque position commence juste'
    ' après la précédente.')


def somme(cond):
    return ('def paires_somme(n, s):\n    P = []\n    for a in range(1, n + 1):\n'
            '        for b in range(a + 1, n + 1):\n            if ' + cond + ':\n'
            '                P.append([a, b])\n    return P')


V325_SOMME = variation(
    'Une partie à $2$ éléments de $\\{1, 2, \\ldots, n\\}$ s\'écrit `[a, b]` avec $a < b$.\n\n'
    'Écris la fonction `paires_somme(n, s)` qui renvoie la liste des parties à $2$ éléments de'
    ' $\\{1, 2, \\ldots, n\\}$ dont la somme des deux éléments vaut `s`, rangées par `a`'
    ' croissant. Par exemple, `paires_somme(5, 6)` renvoie `[[1, 5], [2, 4]]`. Utilise deux'
    ' boucles `for`.',
    [],
    'paires_somme',
    'def paires_somme(n, s):\n    P = []\n    for a in range(...):\n        ...\n    return P',
    somme('a + b == s'),
    ['paires_somme(5, 6)', 'paires_somme(4, 10)', 'paires_somme(10, 11)', 'paires_somme(8, 9)'],
    [somme('a + b == s').replace('range(a + 1, n + 1)', 'range(1, n + 1)'),
     somme('a + b == s').replace('range(a + 1, n + 1)', 'range(a, n + 1)'),
     somme('a + b == s').replace('range(1, n + 1)', 'range(1, n)').replace(
         'range(a + 1, n + 1)', 'range(a + 1, n)'),
     somme('a + b <= s')],
    ['def paires_somme(n, s):\n    P = []\n    for a in range(1, n + 1):\n'
     '        b = s - a\n        if a < b and b <= n:\n            P.append([a, b])\n    return P',
     'def paires_somme(n, s):\n    P = []\n    for a in range(1, n + 1):\n'
     '        for b in range(1, n + 1):\n            if a < b and a + b == s:\n'
     '                P.append([a, b])\n    return P'],
    ['On parcourt les parties à $2$ éléments : `a` de $1$ à $n$ (`range(1, n + 1)`), puis `b`'
     ' de `a + 1` à $n$, et on garde celles où `a + b == s`.',
     'Attention aux bornes : `range(1, n + 1)` va jusqu\'à $n$ compris.'],
    'Fais comme pour lister toutes les paires `[a, b]` avec $a < b$, et garde seulement les'
    ' bonnes.')

MODELES = [
    modele('01-triangle-pascal', {'noeud': 'Dénombrement > Combinaisons > triangle de Pascal',
                                  'point': 'TSPE-323'},
           'Construire le triangle de Pascal en Python',
           'Écrire en Python la relation de Pascal : ligne suivante d\'une ligne, ligne n à partir'
           ' de [1], liste des lignes 0 à n',
           4, [V323_SUIVANTE, V323_LIGNE, V323_TRIANGLE]),
    modele('02-permutations', {'noeud': 'Dénombrement > Arrangements et permutations > permutations',
                               'point': 'TSPE-324'},
           'Programmer des permutations en Python',
           'Écrire en Python le tirage au hasard d\'une permutation (sans remise, par échanges)'
           ' et la liste des permutations de 3 éléments',
           5, [V324_SANS_REMISE, V324_ECHANGES, V324_TROIS]),
    modele('03-parties', {'noeud': 'Dénombrement > Combinaisons > combinaisons',
                          'point': 'TSPE-325'},
           'Écrire les parties à 2 ou 3 éléments d\'une liste en Python',
           'Écrire en Python la liste des paires, des triplets d\'une liste, des paires de'
           ' {1, …, n} de somme donnée',
           3, [V325_PAIRES, V325_TRIPLETS, V325_SOMME]),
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
