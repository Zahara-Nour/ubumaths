"""Écrit les 6 modèles du lot 1 « programmes Python à écrire : listes » de la 1re spé
dans scripts/questions/1spe-programmes-1/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-1spe-programmes » (journal docs/archive/wip/questions-1spe-programmes-progress.md),
décisions D1 (tri) et D2 (forme, rangement, accès) de David (2026-11-29) : un modèle par point,
rangé sur le nœud du point ; énoncé en mots, début de fonction fourni (`depart:`), 3 variations ;
boucle exigée quand le point est une boucle (209, 210, 367) ; niveau au-dessus des « lire un
programme » du même nœud (relevé prod du 2026-11-29).

| # | Point    | Titre                                                | Niv. | Nœud (Algorithmique > Listes > …) |
| 1 | 1SPE-206 | Écrire une liste en extension en Python              | 3    | créer une liste (niv. 1, 2)       |
| 2 | 1SPE-207 | Écrire une liste en compréhension en Python          | 2    | liste en compréhension (niv. 1)   |
| 3 | 1SPE-208 | Modifier les éléments d'une liste en Python          | 2    | éléments et indices (niv. 1)      |
| 4 | 1SPE-209 | Parcourir une liste par ses indices en Python        | 3    | parcourir une liste (niv. 1, 2)   |
| 5 | 1SPE-210 | Itérer sur les éléments d'une liste en Python        | 3    | parcourir une liste (niv. 1, 2)   |
| 6 | 1SPE-367 | Construire une liste par ajouts successifs en Python | 3    | créer une liste (niv. 1, 2)       |

Bornes (1spe.json) : « seule notion nouvelle : la liste, sans aucun autre type de collection ».
`exiger: boucle` ne reconnaît que `for` / `while` (pas une liste en compréhension) : la consigne
des variations qui l'exigent dit « avec une boucle `for` ». La case compare SANS tolérance
(`judge-python-case.ts`, pas de `tolerance`) : aucun résultat flottant qui dépende de l'ordre
des calculs (pas de moyenne). Variables : jamais `i` ni `e` (nombres du moteur, imaginaire et Euler). Suite de 367 : u0 ≥ 5 > r, jamais constante (u0 = r/(q − 1) laisserait passer « u jamais mis à jour »). Gabarit et vérification repris du lot 1 de seconde
(docs/archive/wip/questions-2de-programmes/lot-2de-programmes-1.py).

    python3 docs/archive/wip/questions-1spe-programmes/lot-1spe-programmes-1.py scripts/questions/1spe-programmes-1
"""
import itertools
import json
import os
import re
import signal
import sys

DOSSIER = sys.argv[1]

# ---------------------------------------------------------------------------
# Gabarit
# ---------------------------------------------------------------------------

def modele(nom, rangement, title, description, level, variations):
    return nom, {'rangement': rangement, 'title': title, 'description': description,
                 'grades': ['1_SPE'], 'level': level, 'delay': 180, 'status': 'draft',
                 'variations': [v['json'] for v in variations]}, variations


def var(nom, expression):
    return {'name': nom, 'expression': expression}


def bloc(fonction, depart, solution, essais, exiger=None):
    def litteral(code):
        return '|\n' + '\n'.join('  ' + l if l else '' for l in code.strip('\n').split('\n'))
    lignes = ['```python-a-ecrire', 'fonction: ' + fonction,
              'depart: ' + litteral(depart), 'solution: ' + litteral(solution),
              'essais: ' + ' ; '.join(essais)]
    if exiger:
        lignes.append('exiger: ' + exiger)
    return '\n'.join(lignes) + '\n```'


def variation(consigne, variables, fonction, depart, solution, essais, erreurs, steps, hint,
              exiger=None):
    """`erreurs` : programmes faux typiques (pour la vérification seulement)."""
    statement = consigne + '\n\n' + bloc(fonction, depart, solution, essais, exiger)
    return {'json': {'statement': statement, 'variables': variables,
                     'correction': {'steps': steps}, 'hint': hint},
            'check': {'fonction': fonction, 'depart': depart, 'solution': solution,
                      'essais': essais, 'erreurs': erreurs, 'variables': variables,
                      'exiger': exiger}}


# ---------------------------------------------------------------------------
# 1. 1SPE-206 : générer une liste en extension
# ---------------------------------------------------------------------------

V206_MULTIPLES = variation(
    'Écris la fonction `multiples(n)` qui renvoie la liste des $4$ premiers multiples non'
    ' nuls de `n`, écrite en extension (élément par élément, entre crochets).\n\n'
    'Par exemple, pour $n = 2$, la liste commence par `[2, 4, …]`.',
    [],
    'multiples',
    'def multiples(n):\n    return [...]',
    'def multiples(n):\n    return [n, 2 * n, 3 * n, 4 * n]',
    ['multiples(2)', 'multiples(7)', 'multiples(-3)'],
    ['def multiples(n):\n    return [0, n, 2 * n, 3 * n]',
     'def multiples(n):\n    return [n, n + 1, n + 2, n + 3]',
     'def multiples(n):\n    return [n, 2 * n, 3 * n]'],
    ['Les $4$ premiers multiples non nuls de `n` sont `n`, `2 * n`, `3 * n` et `4 * n`.'
     ' En extension, on les écrit tous entre crochets : `[n, 2 * n, 3 * n, 4 * n]`.'],
    'Le premier multiple non nul de `n` est `n` lui-même, pas $0$.')

V206_MILIEU = variation(
    'Dans un repère, $A$ a pour coordonnées $(x_A\\,;\\,y_A)$ et $B$ a pour coordonnées'
    ' $(x_B\\,;\\,y_B)$.\n\n'
    'Écris la fonction `milieu(xA, yA, xB, yB)` qui renvoie la liste `[x, y]` des coordonnées'
    ' du milieu du segment $[AB]$.',
    [],
    'milieu',
    'def milieu(xA, yA, xB, yB):\n    return [..., ...]',
    'def milieu(xA, yA, xB, yB):\n    return [(xA + xB) / 2, (yA + yB) / 2]',
    ['milieu(0, 0, 4, 6)', 'milieu(1, 5, 3, -1)', 'milieu(-2, 3, 7, 3)'],
    ['def milieu(xA, yA, xB, yB):\n    return [xA + xB, yA + yB]',
     'def milieu(xA, yA, xB, yB):\n    return [(xA + yA) / 2, (xB + yB) / 2]',
     'def milieu(xA, yA, xB, yB):\n    return [xA + xB / 2, yA + yB / 2]'],
    ['Le milieu a pour coordonnées $\\left(\\dfrac{x_A+x_B}{2}\\,;\\,\\dfrac{y_A+y_B}{2}\\right)$ :'
     ' la liste est `[(xA + xB) / 2, (yA + yB) / 2]`.',
     'Les parenthèses sont nécessaires : `xA + xB / 2` ne diviserait que `xB` par $2$.'],
    'Abscisse du milieu : la moyenne des abscisses ; ordonnée : la moyenne des ordonnées.')

V206_PUISSANCES = variation(
    'Écris la fonction `puissances(x)` qui renvoie la liste `[1, x, x², x³]` des puissances'
    ' de `x` d\'exposant $0$ à $3$, écrite en extension.',
    [],
    'puissances',
    'def puissances(x):\n    return [...]',
    'def puissances(x):\n    return [1, x, x**2, x**3]',
    ['puissances(2)', 'puissances(-3)', 'puissances(10)'],
    ['def puissances(x):\n    return [x, x**2, x**3, x**4]',
     'def puissances(x):\n    return [1, x, x * 2, x * 3]',
     'def puissances(x):\n    return [0, x, x**2, x**3]'],
    ['$x^0 = 1$ : la liste commence par `1`. En Python, la puissance s\'écrit `**` :'
     ' `[1, x, x**2, x**3]`.'],
    'Que vaut $x^0$ ? Et attention : en Python, $x^2$ s\'écrit `x**2`, pas `x * 2`.')

# ---------------------------------------------------------------------------
# 2. 1SPE-207 : générer une liste en compréhension
# ---------------------------------------------------------------------------

V207_DIVISEURS = variation(
    'Écris la fonction `diviseurs(n)` qui renvoie la liste des diviseurs positifs de l\'entier'
    ' `n` (de $1$ à `n` compris), construite en compréhension.\n\n'
    'Rappel : `d` divise `n` quand `n % d == 0`.',
    [],
    'diviseurs',
    'def diviseurs(n):\n    return [d for d in range(...) if ...]',
    'def diviseurs(n):\n    return [d for d in range(1, n + 1) if n % d == 0]',
    ['diviseurs(1)', 'diviseurs(12)', 'diviseurs(13)', 'diviseurs(36)'],
    ['def diviseurs(n):\n    return [d for d in range(1, n) if n % d == 0]',
     'def diviseurs(n):\n    return [d for d in range(2, n + 1) if n % d == 0]',
     'def diviseurs(n):\n    return [d for d in range(1, n + 1) if d % n == 0]'],
    ['`range(1, n + 1)` parcourt les entiers de $1$ à `n` : la borne de droite est exclue,'
     ' d\'où le `+ 1`. On garde `d` quand `n % d == 0` :'
     ' `[d for d in range(1, n + 1) if n % d == 0]`.'],
    '`n` est un diviseur de lui-même : `range` doit aller jusqu\'à `n` compris.')

V207_CARRES = variation(
    'Écris la fonction `carres(n)` qui renvoie la liste des carrés des entiers de $0$ à `n`'
    ' (compris), construite en compréhension.\n\n'
    'Par exemple, `carres(3)` renvoie `[0, 1, 4, 9]`.',
    [],
    'carres',
    'def carres(n):\n    return [... for k in range(...)]',
    'def carres(n):\n    return [k**2 for k in range(n + 1)]',
    ['carres(0)', 'carres(3)', 'carres(6)'],
    ['def carres(n):\n    return [k**2 for k in range(n)]',
     'def carres(n):\n    return [k * 2 for k in range(n + 1)]',
     'def carres(n):\n    return [k**2 for k in range(1, n + 1)]'],
    ['`range(n + 1)` parcourt $0, 1, \\ldots, n$. Pour chaque `k`, on met `k**2` dans la liste :'
     ' `[k**2 for k in range(n + 1)]`.'],
    '`range(n)` s\'arrête à `n - 1` : pour aller jusqu\'à `n`, il faut `range(n + 1)`.')

V207_GEOMETRIQUE = variation(
    'La suite $(u_k)$ est définie par $u_k = {{a}} \\times {{q}}^k$.\n\n'
    'Écris la fonction `termes(n)` qui renvoie la liste $[u_0, u_1, \\ldots, u_n]$, construite'
    ' en compréhension.',
    [var('a', '2..5'), var('q', '2|3')],
    'termes',
    'def termes(n):\n    return [... for k in range(...)]',
    'def termes(n):\n    return [{{a}} * {{q}}**k for k in range(n + 1)]',
    ['termes(0)', 'termes(2)', 'termes(5)'],
    ['def termes(n):\n    return [{{a}} * {{q}}**k for k in range(n)]',
     'def termes(n):\n    return [({{a}} * {{q}})**k for k in range(n + 1)]',
     'def termes(n):\n    return [{{a}} * k**{{q}} for k in range(n + 1)]'],
    ['Le terme de rang `k` est `{{a}} * {{q}}**k`. Les rangs vont de $0$ à `n`, donc'
     ' `range(n + 1)` : `[{{a}} * {{q}}**k for k in range(n + 1)]`.',
     'En Python, `**` passe avant `*` : `{{a}} * {{q}}**k` calcule bien ${{a}} \\times {{q}}^k$.'],
    'La liste a `n + 1` termes, de $u_0$ à $u_n$.')

# ---------------------------------------------------------------------------
# 3. 1SPE-208 : manipuler les éléments d'une liste et leurs indices
# ---------------------------------------------------------------------------

V208_ECHANGE = variation(
    'Écris la fonction `echange(L)` qui échange les deux premiers éléments de la liste `L`'
    ' (elle en a au moins deux), puis renvoie `L`.\n\n'
    'Par exemple, `echange([3, 8, 5])` renvoie `[8, 3, 5]`.',
    [],
    'echange',
    'def echange(L):\n    ...\n    return L',
    'def echange(L):\n    L[0], L[1] = L[1], L[0]\n    return L',
    ['echange([3, 8, 5])', 'echange([1, 2])', 'echange([6, 4, 9, 2])'],
    ['def echange(L):\n    L[0] = L[1]\n    L[1] = L[0]\n    return L',
     'def echange(L):\n    L[1], L[2] = L[2], L[1]\n    return L',
     'def echange(L):\n    L[0] = L[1]\n    return L'],
    ['Le premier élément est `L[0]`, le deuxième `L[1]` : les indices commencent à $0$.',
     '`L[0], L[1] = L[1], L[0]` échange les deux d\'un coup. Écrire `L[0] = L[1]` puis'
     ' `L[1] = L[0]` perdrait l\'ancienne valeur de `L[0]` ; sinon, il faut une variable'
     ' de plus : `t = L[0]`, `L[0] = L[1]`, `L[1] = t`.'],
    'Le premier élément d\'une liste a l\'indice $0$. Attention à ne pas écraser une valeur'
    ' avant de l\'avoir recopiée.')

V208_DERNIER = variation(
    'Écris la fonction `remplace_dernier(L)` qui remplace le dernier élément de la liste `L`'
    ' par ${{a}}$, puis renvoie `L`.',
    [var('a', '0..9')],
    'remplace_dernier',
    'def remplace_dernier(L):\n    ...\n    return L',
    'def remplace_dernier(L):\n    L[len(L) - 1] = {{a}}\n    return L',
    ['remplace_dernier([12, 15, 31])', 'remplace_dernier([40])',
     'remplace_dernier([25, 13, 18, 27, 11])'],
    ['def remplace_dernier(L):\n    L.append({{a}})\n    return L',
     'def remplace_dernier(L):\n    L[0] = {{a}}\n    return L',
     'def remplace_dernier(L):\n    L[len(L) - 2] = {{a}}\n    return L'],
    ['Une liste de `len(L)` éléments a des indices de $0$ à `len(L) - 1` : le dernier élément'
     ' est `L[len(L) - 1]` (ou `L[-1]`). On écrit `L[len(L) - 1] = {{a}}`.',
     '`L[len(L)]` n\'existe pas : Python signale une erreur d\'indice.'],
    'Quel est l\'indice du dernier élément d\'une liste de `len(L)` éléments ?')

V208_RETIRER = variation(
    'Écris la fonction `retire(L)` qui supprime de la liste `L` l\'élément d\'indice ${{c}}$'
    ' (la liste en a au moins quatre), puis renvoie `L`.',
    [var('c', '1|2'), var('m', 'eval:c+1'), var('g', 'eval:c-1')],
    'retire',
    'def retire(L):\n    ...\n    return L',
    'def retire(L):\n    del L[{{c}}]\n    return L',
    ['retire([10, 20, 30, 40])', 'retire([5, 8, 13, 21, 34])', 'retire([9, 4, 7, 1, 6])'],
    ['def retire(L):\n    del L[{{g}}]\n    return L',
     'def retire(L):\n    del L[{{m}}]\n    return L',
     'def retire(L):\n    L.pop()\n    return L'],
    ['`del L[{{c}}]` (ou `L.pop({{c}})`) supprime l\'élément d\'indice ${{c}}$. Les indices'
     ' commencent à $0$ : c\'est le ${{m}}$e élément de la liste.'],
    'L\'élément d\'indice $0$ est le premier : l\'indice ${{c}}$ désigne le ${{m}}$e.')

# ---------------------------------------------------------------------------
# 4. 1SPE-209 : parcourir une liste (par ses indices)
# ---------------------------------------------------------------------------

V209_MAXIMUM = variation(
    'Écris la fonction `maximum(L)` qui renvoie le plus grand élément d\'une liste `L` non vide,'
    ' sans utiliser `max`. Parcours la liste par ses indices avec une boucle `for`.',
    [],
    'maximum',
    'def maximum(L):\n    m = L[0]\n    for i in range(...):\n        ...\n    return m',
    'def maximum(L):\n    m = L[0]\n    for i in range(len(L)):\n        if L[i] > m:\n'
    '            m = L[i]\n    return m',
    ['maximum([3, 8, 1])', 'maximum([-5, -2, -9])', 'maximum([4, 1, 7, 10])', 'maximum([6])'],
    ['def maximum(L):\n    m = 0\n    for i in range(len(L)):\n        if L[i] > m:\n'
     '            m = L[i]\n    return m',
     'def maximum(L):\n    m = L[0]\n    for i in range(len(L)):\n        if L[i] < m:\n'
     '            m = L[i]\n    return m',
     'def maximum(L):\n    m = L[0]\n    for i in range(len(L) - 1):\n        if L[i] > m:\n'
     '            m = L[i]\n    return m'],
    ['`m` garde le plus grand élément vu jusque-là ; on part de `L[0]`. `range(len(L))`'
     ' parcourt tous les indices, de $0$ à `len(L) - 1` : si `L[i] > m`, on remplace `m`'
     ' par `L[i]`.',
     'Partir de `m = 0` serait faux pour une liste de nombres tous négatifs.'],
    'Les indices d\'une liste vont de $0$ à `len(L) - 1` : c\'est exactement `range(len(L))`.',
    exiger='boucle')

V209_POSITION = variation(
    'Écris la fonction `position(L, x)` qui renvoie l\'indice de la première apparition de `x`'
    ' dans la liste `L`, et $-1$ si `x` n\'y est pas. N\'utilise pas `index` : parcours la liste'
    ' par ses indices avec une boucle `for`.',
    [],
    'position',
    'def position(L, x):\n    for i in range(...):\n        ...\n    return ...',
    'def position(L, x):\n    for i in range(len(L)):\n        if L[i] == x:\n            return i\n'
    '    return -1',
    ['position([4, 7, 2, 7], 7)', 'position([5, 3], 8)', 'position([1, 2, 3], 1)',
     'position([6, 0, 9], 9)'],
    ['def position(L, x):\n    p = -1\n    for i in range(len(L)):\n        if L[i] == x:\n'
     '            p = i\n    return p',
     'def position(L, x):\n    for i in range(len(L)):\n        if L[i] == x:\n'
     '            return i + 1\n    return -1',
     'def position(L, x):\n    for i in range(len(L)):\n        if L[i] == x:\n            return i'],
    ['On parcourt les indices `i` de $0$ à `len(L) - 1`. Dès que `L[i] == x`, `return i` arrête'
     ' la fonction : c\'est la première apparition. Si la boucle se termine sans trouver `x`,'
     ' on renvoie `-1` après la boucle.'],
    'Un `return` dans la boucle arrête la fonction dès la première apparition ; le `return -1`'
    ' va après la boucle.',
    exiger='boucle')

V209_ECARTS = variation(
    'Écris la fonction `ecarts(L)` qui renvoie la liste des différences entre deux éléments'
    ' consécutifs de `L` : `[L[1] - L[0], L[2] - L[1], …]`. Parcours la liste par ses indices'
    ' avec une boucle `for`.\n\n'
    'Par exemple, `ecarts([2, 5, 11])` renvoie `[3, 6]`.',
    [],
    'ecarts',
    'def ecarts(L):\n    E = []\n    for i in range(...):\n        ...\n    return E',
    'def ecarts(L):\n    E = []\n    for i in range(len(L) - 1):\n        E.append(L[i + 1] - L[i])\n'
    '    return E',
    ['ecarts([2, 5, 11])', 'ecarts([10, 7, 7, 1])', 'ecarts([4])'],
    ['def ecarts(L):\n    E = []\n    for i in range(len(L) - 1):\n        E.append(L[i] - L[i + 1])\n'
     '    return E',
     'def ecarts(L):\n    E = []\n    for i in range(1, len(L) - 1):\n'
     '        E.append(L[i + 1] - L[i])\n    return E',
     'def ecarts(L):\n    E = []\n    for i in range(len(L)):\n        E.append(L[i + 1] - L[i])\n'
     '    return E'],
    ['Une liste de `len(L)` éléments a `len(L) - 1` écarts. Pour `i` de $0$ à `len(L) - 2`,'
     ' c\'est-à-dire `range(len(L) - 1)`, on ajoute `L[i + 1] - L[i]`.',
     'Avec `range(len(L))`, le dernier `i` donnerait `L[len(L)]`, qui n\'existe pas.'],
    'Combien y a-t-il d\'écarts dans une liste de `len(L)` éléments ? Le dernier indice `i`'
    ' doit laisser `L[i + 1]` dans la liste.',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 5. 1SPE-210 : itérer sur les éléments d'une liste
# ---------------------------------------------------------------------------

V210_SOMME = variation(
    'Écris la fonction `somme(L)` qui renvoie la somme des éléments de la liste `L`, sans'
    ' utiliser `sum`. Itère directement sur les éléments avec `for x in L`.',
    [],
    'somme',
    'def somme(L):\n    s = 0\n    for x in L:\n        ...\n    return s',
    'def somme(L):\n    s = 0\n    for x in L:\n        s = s + x\n    return s',
    ['somme([3, 8, 1])', 'somme([])', 'somme([-4, 10, 6, 5])'],
    ['def somme(L):\n    s = 0\n    for x in L:\n        s = s + 1\n    return s',
     'def somme(L):\n    s = 0\n    for x in L:\n        s = x\n    return s',
     'def somme(L):\n    s = 0\n    for x in L:\n        s = s + x\n        return s'],
    ['`for x in L` donne à `x` chaque élément de la liste, l\'un après l\'autre. On les ajoute'
     ' un à un : `s = s + x`. Le `return s` va après la boucle, sans retrait.'],
    'Le `return` se place après la boucle : dans la boucle, il arrêterait la fonction dès le'
    ' premier élément.',
    exiger='boucle')

V210_COMPTE = variation(
    'Écris la fonction `nb_superieurs(L, a)` qui renvoie le nombre d\'éléments de la liste `L`'
    ' strictement supérieurs à `a`. Itère sur les éléments avec `for x in L`.',
    [],
    'nb_superieurs',
    'def nb_superieurs(L, a):\n    n = 0\n    for x in L:\n        ...\n    return n',
    'def nb_superieurs(L, a):\n    n = 0\n    for x in L:\n        if x > a:\n            n = n + 1\n'
    '    return n',
    ['nb_superieurs([3, 8, 5, 10], 5)', 'nb_superieurs([1, 2], 4)',
     'nb_superieurs([7, 7, 9, 2, 12], 7)'],
    ['def nb_superieurs(L, a):\n    n = 0\n    for x in L:\n        if x >= a:\n'
     '            n = n + 1\n    return n',
     'def nb_superieurs(L, a):\n    n = 0\n    for x in L:\n        if x > a:\n'
     '            n = n + x\n    return n',
     'def nb_superieurs(L, a):\n    n = 0\n    for x in L:\n        n = n + 1\n    return n'],
    ['Pour chaque élément `x` de `L`, si `x > a`, on ajoute $1$ au compteur : `n = n + 1`.',
     '« Strictement supérieur » s\'écrit `>` : un élément égal à `a` ne compte pas.'],
    'Un compteur part de $0$ et augmente de $1$ à chaque élément qui convient.',
    exiger='boucle')

V210_PRODUIT = variation(
    'Écris la fonction `produit(L)` qui renvoie le produit des éléments de la liste `L`.'
    ' Itère sur les éléments avec `for x in L`.',
    [],
    'produit',
    'def produit(L):\n    p = ...\n    for x in L:\n        ...\n    return p',
    'def produit(L):\n    p = 1\n    for x in L:\n        p = p * x\n    return p',
    ['produit([2, 3, 4])', 'produit([5])', 'produit([-1, 6, 2, 3])', 'produit([])'],
    ['def produit(L):\n    p = 0\n    for x in L:\n        p = p * x\n    return p',
     'def produit(L):\n    p = 1\n    for x in L:\n        p = p + x\n    return p',
     'def produit(L):\n    p = 1\n    for x in L:\n        p = x * x\n    return p'],
    ['On part de `p = 1` (multiplier par $1$ ne change rien), puis on multiplie par chaque'
     ' élément : `p = p * x`.',
     'Partir de `p = 0` donnerait toujours $0$.'],
    'Par quelle valeur faut-il commencer un produit ? Pas par $0$.',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 6. 1SPE-367 : générer une liste par ajouts successifs
# ---------------------------------------------------------------------------

V367_SUITE = variation(
    'La suite $(u_k)$ est définie par $u_0 = {{u0}}$ et $u_{k+1} = {{q}}\\,u_k - {{r}}$.\n\n'
    'Écris la fonction `termes(n)` qui renvoie la liste $[u_0, u_1, \\ldots, u_n]$, construite'
    ' par ajouts successifs avec `append`.',
    [var('u0', '5..9'), var('q', '2|3'), var('r', '1..4')],
    'termes',
    'def termes(n):\n    u = {{u0}}\n    L = [u]\n    for k in range(...):\n        ...\n    return L',
    'def termes(n):\n    u = {{u0}}\n    L = [u]\n    for k in range(n):\n        u = {{q}} * u - {{r}}\n'
    '        L.append(u)\n    return L',
    ['termes(0)', 'termes(1)', 'termes(4)'],
    ['def termes(n):\n    u = {{u0}}\n    L = [u]\n    for k in range(n + 1):\n'
     '        u = {{q}} * u - {{r}}\n        L.append(u)\n    return L',
     'def termes(n):\n    u = {{u0}}\n    L = []\n    for k in range(n):\n'
     '        u = {{q}} * u - {{r}}\n        L.append(u)\n    return L',
     'def termes(n):\n    u = {{u0}}\n    L = [u]\n    for k in range(n):\n'
     '        L.append({{q}} * u - {{r}})\n    return L'],
    ['La liste part de `[u]` avec `u = {{u0}}`. À chaque tour, on calcule le terme suivant'
     ' `u = {{q}} * u - {{r}}` et on l\'ajoute : `L.append(u)`. Il faut `n` tours pour aller'
     ' de $u_0$ à $u_n$ : `range(n)`.',
     'Sans `u = …`, `u` resterait égal à $u_0$ et la liste répéterait $u_1$.'],
    'La liste contient déjà $u_0$ : combien de termes reste-t-il à ajouter pour aller jusqu\'à'
    ' $u_n$ ?',
    exiger='boucle')

V367_CUMULS = variation(
    'Écris la fonction `cumuls(L)` qui renvoie la liste des sommes cumulées de `L` :'
    ' `[L[0], L[0] + L[1], L[0] + L[1] + L[2], …]`, construite par ajouts successifs avec'
    ' `append`.\n\n'
    'Par exemple, `cumuls([3, 1, 4])` renvoie `[3, 4, 8]`.',
    [],
    'cumuls',
    'def cumuls(L):\n    C = []\n    s = 0\n    for x in L:\n        ...\n    return C',
    'def cumuls(L):\n    C = []\n    s = 0\n    for x in L:\n        s = s + x\n        C.append(s)\n'
    '    return C',
    ['cumuls([3, 1, 4])', 'cumuls([5])', 'cumuls([2, -6, 10, 1])'],
    ['def cumuls(L):\n    C = []\n    s = 0\n    for x in L:\n        s = s + x\n        C.append(x)\n'
     '    return C',
     'def cumuls(L):\n    C = []\n    s = 0\n    for x in L:\n        C.append(s)\n        s = s + x\n'
     '    return C',
     'def cumuls(L):\n    C = []\n    s = 0\n    for x in L:\n        s = s + x\n    C.append(s)\n'
     '    return C'],
    ['`s` garde la somme des éléments déjà vus. Pour chaque `x`, on l\'ajoute d\'abord à `s`'
     ' (`s = s + x`), puis on met `s` au bout de la liste (`C.append(s)`).'],
    'L\'ordre compte : mets à jour la somme avant de l\'ajouter à la liste.',
    exiger='boucle')

V367_POSITIFS = variation(
    'Écris la fonction `positifs(L)` qui renvoie la liste des éléments de `L` strictement'
    ' positifs, dans l\'ordre, construite par ajouts successifs avec `append`.',
    [],
    'positifs',
    'def positifs(L):\n    P = []\n    for x in L:\n        ...\n    return P',
    'def positifs(L):\n    P = []\n    for x in L:\n        if x > 0:\n            P.append(x)\n'
    '    return P',
    ['positifs([3, -1, 0, 8])', 'positifs([-2, -5])', 'positifs([7, 0, -4, 2, 9])'],
    ['def positifs(L):\n    P = []\n    for x in L:\n        if x >= 0:\n            P.append(x)\n'
     '    return P',
     'def positifs(L):\n    P = []\n    for x in L:\n        if x < 0:\n            P.append(x)\n'
     '    return P',
     'def positifs(L):\n    P = []\n    for x in L:\n        P.append(x)\n    return P'],
    ['On part d\'une liste vide `P = []`. Pour chaque élément `x`, si `x > 0`, on l\'ajoute au'
     ' bout : `P.append(x)`.',
     '« Strictement positif » s\'écrit `x > 0` : $0$ n\'est pas gardé.'],
    '`append` ajoute un élément à la fin d\'une liste ; un `if` dans la boucle choisit les'
    ' éléments à garder.',
    exiger='boucle')

MODELES = [
    modele('01-liste-en-extension', {'noeud': 'Algorithmique > Listes > créer une liste',
                                     'point': '1SPE-206'},
           'Écrire une liste en extension en Python',
           'Écrire en Python une fonction qui renvoie une liste écrite en extension : premiers'
           ' multiples d\'un nombre, coordonnées d\'un milieu, puissances de x',
           3, [V206_MULTIPLES, V206_MILIEU, V206_PUISSANCES]),
    modele('02-liste-en-comprehension', {'noeud': 'Algorithmique > Listes > liste en'
                                                  ' compréhension', 'point': '1SPE-207'},
           'Écrire une liste en compréhension en Python',
           'Écrire en Python une liste en compréhension : diviseurs d\'un entier, carrés des'
           ' entiers, termes d\'une suite géométrique',
           2, [V207_DIVISEURS, V207_CARRES, V207_GEOMETRIQUE]),
    modele('03-elements-et-indices', {'noeud': 'Algorithmique > Listes > éléments et indices',
                                      'point': '1SPE-208'},
           'Modifier les éléments d\'une liste en Python',
           'Écrire en Python une fonction qui modifie une liste par ses indices : échanger les'
           ' deux premiers éléments, remplacer le dernier, supprimer un élément',
           2, [V208_ECHANGE, V208_DERNIER, V208_RETIRER]),
    modele('04-parcourir-une-liste', {'noeud': 'Algorithmique > Listes > parcourir une liste',
                                      'point': '1SPE-209'},
           'Parcourir une liste par ses indices en Python',
           'Écrire en Python une fonction qui parcourt une liste par ses indices : plus grand'
           ' élément, position d\'une valeur, écarts entre éléments consécutifs',
           3, [V209_MAXIMUM, V209_POSITION, V209_ECARTS]),
    modele('05-iterer-sur-les-elements', {'noeud': 'Algorithmique > Listes > parcourir une'
                                                   ' liste', 'point': '1SPE-210'},
           'Itérer sur les éléments d\'une liste en Python',
           'Écrire en Python une fonction qui itère sur les éléments d\'une liste : somme,'
           ' nombre d\'éléments supérieurs à un seuil, produit',
           3, [V210_SOMME, V210_COMPTE, V210_PRODUIT]),
    modele('06-ajouts-successifs', {'noeud': 'Algorithmique > Listes > créer une liste',
                                    'point': '1SPE-367'},
           'Construire une liste par ajouts successifs en Python',
           'Écrire en Python une fonction qui construit une liste avec append : termes d\'une'
           ' suite, sommes cumulées, éléments positifs',
           3, [V367_SUITE, V367_CUMULS, V367_POSITIFS]),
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
            t[nom] = str(eval(expr, {}, {k: int(v) for k, v in t.items()}))
        yield t


def resoudre(texte, t):
    return re.sub(r'\{\{(\w+)\}\}', lambda m: t[m.group(1)], texte)


def resultats(code, fonction, essais):
    ns = {}
    try:
        exec(code, ns)
        f = ns[fonction]
    except Exception as erreur:  # le code ne se charge pas : tout essai rate
        return [('erreur', repr(erreur))] * len(essais)
    out = []
    for essai in essais:
        signal.setitimer(signal.ITIMER_REAL, 0.5)  # un départ `while ...:` ne s'arrête jamais
        try:
            out.append(('ok', eval(essai, {fonction: f})))
        except Exception as erreur:
            out.append(('erreur', repr(erreur)))
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
    return out


class TropLong(Exception):
    pass


def _trop_long(signum, frame):
    raise TropLong('ne s\'arrête pas')


signal.signal(signal.SIGALRM, _trop_long)


def egaux(r1, r2):
    (k1, a), (k2, b) = r1, r2
    if k1 != 'ok' or k2 != 'ok':
        return False
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= max(1e-9, 1e-9 * max(abs(a), abs(b)))
    return a == b


def verifier(nom, variations):
    problemes = []
    for vi, v in enumerate(variations):
        c = v['check']
        n = 0
        for t in tirages(c['variables']):
            n += 1
            essais = [resoudre(e, t) for e in c['essais']]
            attendu = resultats(resoudre(c['solution'], t), c['fonction'], essais)
            for k, r in enumerate(attendu):
                if r[0] != 'ok':
                    problemes.append(f'{nom} v{vi} {t} : la solution plante sur {essais[k]} {r[1]}')
            if 'def ' + c['fonction'] + '(' not in c['solution']:
                problemes.append(f'{nom} v{vi} : solution sans def {c["fonction"]}(')
            for faux in [c['depart']] + c['erreurs']:
                obtenu = resultats(resoudre(faux, t), c['fonction'], essais)
                if all(egaux(a, b) for a, b in zip(obtenu, attendu)):
                    problemes.append(f'{nom} v{vi} {t} : erreur non détectée :\n{resoudre(faux, t)}')
            if c['exiger'] == 'boucle' and not re.search(r'\b(for|while)\b', c['solution']):
                problemes.append(f'{nom} v{vi} : solution sans boucle')
        print(f'  {nom} v{vi} : {n} tirage(s), {len(c["erreurs"])} erreur(s) typique(s)')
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
