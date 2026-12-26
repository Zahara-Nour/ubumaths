"""Écrit les 5 modèles du lot 2 « programmes Python à écrire : suites » de la 1re spé
dans scripts/questions/1spe-programmes-2/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-1spe-programmes » (journal docs/archive/wip/questions-1spe-programmes-progress.md),
décisions D1 (tri) et D2 (forme, rangement, accès) de David (2026-11-29) : un modèle par point,
rangé sur le nœud du point ; énoncé en mots, début de fonction fourni (`depart:`), 3 variations ;
boucle exigée (tous les points du lot sont des boucles) ; niveau au-dessus du modèle « lire un
programme » du même point (relevé prod du 2026-11-30).

| # | Point    | Titre                                                       | Niv. | Nœud                                         |
| 1 | 1SPE-236 | Calculer un terme d'une suite en Python                     | 2    | Suites > Généralités (lire : 1)              |
| 2 | 1SPE-237 | Écrire un algorithme de seuil en Python                     | 3    | Suites > Modèles d'évolution > seuil (2)     |
| 3 | 1SPE-238 | Écrire le calcul d'une factorielle en Python                | 2    | Dénombrement > … > factorielle (1)           |
| 4 | 1SPE-239 | Écrire les premiers termes de Syracuse ou de Fibonacci en … | 5    | Suites > Généralités (4)                     |
| 5 | 1SPE-380 | Écrire le calcul d'une somme de termes en Python            | 4    | Suites > Généralités (3)                     |

Pièges (lot 1) : la case compare SANS tolérance (seul flottant : la baisse en % de 237, dont le
résultat est un entier, essais loin des égalités) ; jamais `i` ni `e` en variable du moteur ;
`\\ldots`, pas `\\dots` ; suites jamais constantes (point fixe hors des tirages). `eval:` du moteur
écrit la puissance `^` (traduite en `**` pour la vérification).

    python3 docs/archive/wip/questions-1spe-programmes/lot-1spe-programmes-2.py scripts/questions/1spe-programmes-2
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
# 1. 1SPE-236 : calcul de termes d'une suite
# ---------------------------------------------------------------------------

V236_AFFINE = variation(
    'La suite $(u_n)$ est définie par $u_0 = {{a}}$ et $u_{n+1} = {{b}}\\,u_n + {{c}}$.\n\n'
    'Écris la fonction `terme(n)` qui renvoie $u_n$, calculé avec une boucle `for`.',
    [var('a', '1..5'), var('b', '2|3'), var('c', '1..4')],
    'terme',
    'def terme(n):\n    u = ...\n    for k in range(...):\n        ...\n    return u',
    'def terme(n):\n    u = {{a}}\n    for k in range(n):\n        u = {{b}} * u + {{c}}\n    return u',
    ['terme(0)', 'terme(1)', 'terme(5)'],
    ['def terme(n):\n    u = {{a}}\n    for k in range(n + 1):\n        u = {{b}} * u + {{c}}\n'
     '    return u',
     'def terme(n):\n    u = 0\n    for k in range(n):\n        u = {{b}} * u + {{c}}\n    return u',
     'def terme(n):\n    u = {{a}}\n    for k in range(n):\n        u = {{b}} * k + {{c}}\n    return u'],
    ['On part de `u = {{a}}`, c\'est $u_0$. Chaque tour de boucle remplace $u_k$ par'
     ' $u_{k+1}$ : `u = {{b}} * u + {{c}}`. Pour aller de $u_0$ à $u_n$, il faut `n` tours :'
     ' `range(n)`.'],
    'Combien de fois faut-il appliquer la relation de récurrence pour passer de $u_0$ à $u_n$ ?',
    exiger='boucle')

V236_RANG = variation(
    'La suite $(u_n)$ est définie par $u_0 = {{a}}$ et $u_{n+1} = u_n + {{b}}\\,n + {{c}}$.\n\n'
    'Écris la fonction `terme(n)` qui renvoie $u_n$, calculé avec une boucle `for`.',
    [var('a', '0..5'), var('b', '2..4'), var('c', '1..3')],
    'terme',
    'def terme(n):\n    u = {{a}}\n    for k in range(...):\n        ...\n    return u',
    'def terme(n):\n    u = {{a}}\n    for k in range(n):\n        u = u + {{b}} * k + {{c}}\n'
    '    return u',
    ['terme(0)', 'terme(1)', 'terme(2)', 'terme(6)'],
    ['def terme(n):\n    u = {{a}}\n    for k in range(n):\n        u = u + {{b}} * (k + 1) + {{c}}\n'
     '    return u',
     'def terme(n):\n    u = {{a}}\n    for k in range(1, n):\n        u = u + {{b}} * k + {{c}}\n'
     '    return u',
     'def terme(n):\n    u = {{a}}\n    for k in range(n):\n        u = u + {{b}} * n + {{c}}\n'
     '    return u'],
    ['Au tour où `k` vaut $0, 1, \\ldots, n - 1$, on passe de $u_k$ à $u_{k+1}$ :'
     ' `u = u + {{b}} * k + {{c}}`. C\'est `k`, le rang du terme qu\'on vient de lire, qui entre'
     ' dans le calcul, pas `n`.'],
    'Dans $u_{k+1} = u_k + {{b}}\\,k + {{c}}$, le rang `k` change à chaque tour : utilise la'
    ' variable de la boucle.',
    exiger='boucle')

V236_CARRE = variation(
    'La suite $(u_n)$ est définie par $u_0 = {{b}}$ et $u_{n+1} = u_n^2 - {{a}}$.\n\n'
    'Écris la fonction `terme(n)` qui renvoie $u_n$, calculé avec une boucle `for`.',
    [var('a', '1|3'), var('b', '2|3')],
    'terme',
    'def terme(n):\n    u = {{b}}\n    for k in range(...):\n        ...\n    return u',
    'def terme(n):\n    u = {{b}}\n    for k in range(n):\n        u = u**2 - {{a}}\n    return u',
    ['terme(0)', 'terme(1)', 'terme(3)'],
    ['def terme(n):\n    u = {{b}}\n    for k in range(n):\n        u = u * 2 - {{a}}\n    return u',
     'def terme(n):\n    u = {{b}}\n    for k in range(n):\n        u = k**2 - {{a}}\n    return u',
     'def terme(n):\n    u = {{b}}\n    for k in range(n - 1):\n        u = u**2 - {{a}}\n    return u'],
    ['On part de `u = {{b}}` et on applique `n` fois la relation : `u = u**2 - {{a}}`.',
     'En Python, $u^2$ s\'écrit `u**2` (ou `u * u`) ; `u * 2` est le double de `u`.'],
    'En Python, le carré de `u` s\'écrit `u**2`, pas `u * 2`.',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 2. 1SPE-237 : calcul de seuil
# ---------------------------------------------------------------------------

V237_GEOMETRIQUE = variation(
    'La suite $(u_n)$ est définie par $u_0 = {{a}}$ et $u_{n+1} = {{q}}\\,u_n$.\n\n'
    'Écris la fonction `seuil(M)` qui renvoie le plus petit entier $n$ tel que $u_n > M$.'
    ' Utilise une boucle `while`.',
    [var('a', '2..5'), var('q', '2|3'), var('m', 'eval:a*q^3')],
    'seuil',
    'def seuil(M):\n    n = 0\n    u = {{a}}\n    while ...:\n        ...\n    return n',
    'def seuil(M):\n    n = 0\n    u = {{a}}\n    while u <= M:\n        u = {{q}} * u\n        n = n + 1\n'
    '    return n',
    ['seuil(1)', 'seuil(100)', 'seuil({{m}})', 'seuil(5000)'],
    ['def seuil(M):\n    n = 0\n    u = {{a}}\n    while u < M:\n        u = {{q}} * u\n'
     '        n = n + 1\n    return n',
     'def seuil(M):\n    n = 0\n    u = {{a}}\n    while u > M:\n        u = {{q}} * u\n'
     '        n = n + 1\n    return n',
     'def seuil(M):\n    n = 0\n    u = {{a}}\n    while u <= M:\n        u = {{q}} * u\n'
     '    return n',
     'def seuil(M):\n    n = 1\n    u = {{a}}\n    while u <= M:\n        u = {{q}} * u\n'
     '        n = n + 1\n    return n'],
    ['Tant que $u_n \\leqslant M$ (`while u <= M`), le seuil n\'est pas atteint : on calcule le'
     ' terme suivant (`u = {{q}} * u`) et on augmente le rang (`n = n + 1`). La boucle s\'arrête'
     ' au premier rang où $u_n > M$.',
     'Avec `while u < M`, un terme égal à $M$ arrêterait la boucle trop tôt : on veut $u_n > M$.'],
    'La boucle tourne tant que la condition est fausse : c\'est le contraire de $u_n > M$.',
    exiger='boucle')

V237_MEDICAMENT = variation(
    'On injecte $100$ mg d\'un médicament. Chaque heure, la quantité dans le sang baisse de'
    ' ${{p}}\\,\\%$ : $u_0 = 100$ et $u_{n+1} = 0{,}{{d}}\\,u_n$.\n\n'
    'Écris la fonction `heures(S)` qui renvoie le nombre d\'heures $n$ au bout duquel la quantité'
    ' devient strictement inférieure à `S` mg. Utilise une boucle `while`.',
    [var('d', '7|8|9'), var('p', 'eval:100-10*d')],
    'heures',
    'def heures(S):\n    n = 0\n    u = 100\n    while ...:\n        ...\n    return n',
    'def heures(S):\n    n = 0\n    u = 100\n    while u >= S:\n        u = 0.{{d}} * u\n        n = n + 1\n'
    '    return n',
    ['heures(150)', 'heures(50)', 'heures(7)', 'heures(1)'],
    ['def heures(S):\n    n = 0\n    u = 100\n    while u >= S:\n        u = u - {{p}}\n'
     '        n = n + 1\n    return n',
     'def heures(S):\n    n = 0\n    u = 100\n    while u >= S:\n        u = {{p}} / 100 * u\n'
     '        n = n + 1\n    return n',
     'def heures(S):\n    n = 0\n    u = 100\n    while u < S:\n        u = 0.{{d}} * u\n'
     '        n = n + 1\n    return n'],
    ['Baisser de ${{p}}\\,\\%$, c\'est multiplier par $1 - \\dfrac{ {{p}} }{100} = 0{,}{{d}}$ :'
     ' `u = 0.{{d}} * u`. Tant que `u >= S`, on passe à l\'heure suivante (`n = n + 1`).'],
    'Baisser de ${{p}}\\,\\%$ ne veut pas dire retirer ${{p}}$ mg : par quel nombre multiplie-t-on'
    ' la quantité ?',
    exiger='boucle')

V237_SOMME = variation(
    'Écris la fonction `seuil(M)` qui renvoie le plus petit entier $n$ tel que'
    ' $1 + 2 + \\cdots + n > M$. Utilise une boucle `while`.\n\n'
    'Par exemple, `seuil(5)` renvoie $3$, car $1 + 2 = 3 \\leqslant 5$ et $1 + 2 + 3 = 6 > 5$.',
    [],
    'seuil',
    'def seuil(M):\n    n = 0\n    s = 0\n    while ...:\n        ...\n    return n',
    'def seuil(M):\n    n = 0\n    s = 0\n    while s <= M:\n        n = n + 1\n        s = s + n\n'
    '    return n',
    ['seuil(5)', 'seuil(10)', 'seuil(0)', 'seuil(100)'],
    ['def seuil(M):\n    n = 0\n    s = 0\n    while s < M:\n        n = n + 1\n        s = s + n\n'
     '    return n',
     'def seuil(M):\n    n = 0\n    s = 0\n    while s <= M:\n        s = s + n\n        n = n + 1\n'
     '    return n',
     'def seuil(M):\n    n = 0\n    s = 0\n    while s <= M:\n        n = n + 1\n        s = s + 1\n'
     '    return n'],
    ['`s` garde la somme $1 + 2 + \\cdots + n$. Tant que `s <= M`, on passe à l\'entier suivant'
     ' (`n = n + 1`) puis on l\'ajoute (`s = s + n`). À la sortie, `s > M` pour la première fois.',
     'L\'ordre compte : augmenter `n` d\'abord, puis l\'ajouter à `s`.'],
    'Tant que la somme ne dépasse pas `M`, ajoute l\'entier suivant. Dans quel ordre mettre à jour'
    ' `n` et `s` ?',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 3. 1SPE-238 : calcul de factorielle
# ---------------------------------------------------------------------------

V238_FOR = variation(
    'Écris la fonction `factorielle(n)` qui renvoie $n! = 1 \\times 2 \\times \\cdots \\times n$'
    ' (avec $0! = 1$), sans utiliser `math`. Utilise une boucle `for`.',
    [],
    'factorielle',
    'def factorielle(n):\n    p = ...\n    for k in range(...):\n        ...\n    return p',
    'def factorielle(n):\n    p = 1\n    for k in range(1, n + 1):\n        p = p * k\n    return p',
    ['factorielle(0)', 'factorielle(1)', 'factorielle(5)', 'factorielle(7)'],
    ['def factorielle(n):\n    p = 1\n    for k in range(n):\n        p = p * k\n    return p',
     'def factorielle(n):\n    p = 1\n    for k in range(1, n):\n        p = p * k\n    return p',
     'def factorielle(n):\n    p = 0\n    for k in range(1, n + 1):\n        p = p * k\n    return p',
     'def factorielle(n):\n    p = 1\n    for k in range(1, n + 1):\n        p = p + k\n    return p'],
    ['On part de `p = 1`, puis on multiplie par chaque entier de $1$ à $n$ :'
     ' `range(1, n + 1)`, car la borne de droite est exclue.',
     'Avec `range(n)`, le premier `k` vaut $0$ et le produit resterait nul.'],
    '`range(n)` commence à $0$ : multiplier par $0$ annule tout.',
    exiger='boucle')

V238_SEUIL = variation(
    'Écris la fonction `seuil(M)` qui renvoie le plus petit entier $n$ tel que $n! > M$.'
    ' Utilise une boucle `while`.\n\n'
    'Par exemple, `seuil(10)` renvoie $4$, car $3! = 6$ et $4! = 24$.',
    [],
    'seuil',
    'def seuil(M):\n    n = 0\n    f = 1\n    while ...:\n        ...\n    return n',
    'def seuil(M):\n    n = 0\n    f = 1\n    while f <= M:\n        n = n + 1\n        f = f * n\n'
    '    return n',
    ['seuil(10)', 'seuil(24)', 'seuil(0)', 'seuil(1000)'],
    ['def seuil(M):\n    n = 0\n    f = 1\n    while f < M:\n        n = n + 1\n        f = f * n\n'
     '    return n',
     'def seuil(M):\n    n = 0\n    f = 1\n    while f <= M:\n        f = f * n\n        n = n + 1\n'
     '    return n',
     'def seuil(M):\n    n = 0\n    f = 1\n    while f <= M:\n        n = n + 1\n        f = f * 2\n'
     '    return n'],
    ['`f` garde $n!$, en partant de $0! = 1$. Tant que `f <= M`, on passe à `n + 1` et on'
     ' multiplie : `f = f * n`, car $(n+1)! = n! \\times (n+1)$.',
     'Si on multiplie avant d\'augmenter `n`, le premier tour multiplie par $0$.'],
    '$(n+1)! = n! \\times (n+1)$ : augmente `n`, puis multiplie `f` par le nouveau `n`.',
    exiger='boucle')

V238_LISTE = variation(
    'Écris la fonction `factorielles(n)` qui renvoie la liste $[0!, 1!, 2!, \\ldots, n!]$,'
    ' construite avec une boucle `for` et `append`.\n\n'
    'Par exemple, `factorielles(3)` renvoie `[1, 1, 2, 6]`.',
    [],
    'factorielles',
    'def factorielles(n):\n    f = 1\n    L = [f]\n    for k in range(...):\n        ...\n    return L',
    'def factorielles(n):\n    f = 1\n    L = [f]\n    for k in range(1, n + 1):\n        f = f * k\n'
    '        L.append(f)\n    return L',
    ['factorielles(0)', 'factorielles(3)', 'factorielles(6)'],
    ['def factorielles(n):\n    f = 1\n    L = [f]\n    for k in range(1, n):\n        f = f * k\n'
     '        L.append(f)\n    return L',
     'def factorielles(n):\n    f = 1\n    L = [f]\n    for k in range(1, n + 1):\n        f = f * k\n'
     '    L.append(f)\n    return L',
     'def factorielles(n):\n    f = 1\n    L = [f]\n    for k in range(1, n + 1):\n'
     '        L.append(f * k)\n    return L'],
    ['La liste part de `[1]`, c\'est $0!$. Pour `k` de $1$ à $n$, on calcule $k! = (k-1)! \\times k$'
     ' (`f = f * k`) puis on l\'ajoute (`L.append(f)`), dans la boucle.'],
    'Garde la dernière factorielle dans `f` : chaque nouvelle s\'obtient en multipliant la'
    ' précédente.',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 4. 1SPE-239 : liste des premiers termes (Syracuse, Fibonacci)
# ---------------------------------------------------------------------------

V239_SYRACUSE = variation(
    'La suite de Syracuse de départ $a$ est définie par $u_0 = a$ et :\n\n'
    '- $u_{n+1} = \\dfrac{u_n}{2}$ si $u_n$ est pair ;\n'
    '- $u_{n+1} = 3\\,u_n + 1$ si $u_n$ est impair.\n\n'
    'Écris la fonction `syracuse(a, n)` qui renvoie la liste $[u_0, u_1, \\ldots, u_n]$.'
    ' Utilise une boucle `for`.',
    [],
    'syracuse',
    'def syracuse(a, n):\n    u = a\n    L = [u]\n    for k in range(...):\n        ...\n    return L',
    'def syracuse(a, n):\n    u = a\n    L = [u]\n    for k in range(n):\n        if u % 2 == 0:\n'
    '            u = u // 2\n        else:\n            u = 3 * u + 1\n        L.append(u)\n'
    '    return L',
    ['syracuse(6, 0)', 'syracuse(6, 8)', 'syracuse(7, 5)', 'syracuse(1, 3)'],
    ['def syracuse(a, n):\n    u = a\n    L = [u]\n    for k in range(n):\n        if u % 2 == 1:\n'
     '            u = u // 2\n        else:\n            u = 3 * u + 1\n        L.append(u)\n'
     '    return L',
     'def syracuse(a, n):\n    u = a\n    L = [u]\n    for k in range(n + 1):\n        if u % 2 == 0:\n'
     '            u = u // 2\n        else:\n            u = 3 * u + 1\n        L.append(u)\n'
     '    return L',
     'def syracuse(a, n):\n    u = a\n    L = [u]\n    for k in range(n):\n        if u % 2 == 0:\n'
     '            u = u // 2\n        else:\n            u = 3 * u - 1\n        L.append(u)\n'
     '    return L',
     'def syracuse(a, n):\n    u = a\n    L = []\n    for k in range(n):\n        if u % 2 == 0:\n'
     '            u = u // 2\n        else:\n            u = 3 * u + 1\n        L.append(u)\n'
     '    return L'],
    ['`u` est pair quand `u % 2 == 0` : on le divise par $2$ (`u // 2` garde un entier) ; sinon'
     ' `u = 3 * u + 1`. La liste contient déjà $u_0$ : il reste `n` termes à ajouter, d\'où'
     ' `range(n)`.'],
    'Un entier `u` est pair quand le reste `u % 2` vaut $0$.',
    exiger='boucle')

V239_FIBONACCI = variation(
    'La suite de Fibonacci est définie par $u_0 = 1$, $u_1 = 1$ et'
    ' $u_{n+2} = u_{n+1} + u_n$ : chaque terme est la somme des deux précédents.\n\n'
    'Écris la fonction `fibonacci(n)` (avec $n \\geqslant 1$) qui renvoie la liste'
    ' $[u_0, u_1, \\ldots, u_n]$. Utilise une boucle `for` et `append`.',
    [],
    'fibonacci',
    'def fibonacci(n):\n    L = [1, 1]\n    for k in range(...):\n        ...\n    return L',
    'def fibonacci(n):\n    L = [1, 1]\n    for k in range(n - 1):\n'
    '        L.append(L[len(L) - 1] + L[len(L) - 2])\n    return L',
    ['fibonacci(1)', 'fibonacci(2)', 'fibonacci(7)'],
    ['def fibonacci(n):\n    L = [1, 1]\n    for k in range(n):\n'
     '        L.append(L[len(L) - 1] + L[len(L) - 2])\n    return L',
     'def fibonacci(n):\n    L = [1, 1]\n    for k in range(n - 1):\n'
     '        L.append(L[len(L) - 1] + 1)\n    return L',
     'def fibonacci(n):\n    L = [1, 1]\n    for k in range(n - 1):\n'
     '        L.append(2 * L[len(L) - 1])\n    return L'],
    ['Les deux derniers éléments de `L` sont `L[len(L) - 1]` et `L[len(L) - 2]` (ou `L[-1]` et'
     ' `L[-2]`) : on ajoute leur somme. La liste a déjà $u_0$ et $u_1$ ; pour finir à $u_n$, il'
     ' reste $n - 1$ termes : `range(n - 1)`.'],
    'La liste contient déjà deux termes : combien en faut-il en tout pour aller jusqu\'à $u_n$ ?',
    exiger='boucle')

V239_DEUX_VARIABLES = variation(
    'La suite $(u_n)$ est définie par $u_0 = {{a}}$, $u_1 = {{b}}$ et'
    ' $u_{n+2} = u_{n+1} + u_n$ (comme la suite de Fibonacci).\n\n'
    'Écris la fonction `terme(n)` qui renvoie $u_n$, sans liste : deux variables `x` et `y`'
    ' gardent deux termes consécutifs. Utilise une boucle `for`.',
    [var('a', '1..3'), var('b', '2..5')],
    'terme',
    'def terme(n):\n    x = {{a}}\n    y = {{b}}\n    for k in range(...):\n        ...\n    return x',
    'def terme(n):\n    x = {{a}}\n    y = {{b}}\n    for k in range(n):\n        x, y = y, x + y\n'
    '    return x',
    ['terme(0)', 'terme(1)', 'terme(2)', 'terme(8)'],
    ['def terme(n):\n    x = {{a}}\n    y = {{b}}\n    for k in range(n):\n        x = y\n'
     '        y = x + y\n    return x',
     'def terme(n):\n    x = {{a}}\n    y = {{b}}\n    for k in range(n):\n        x, y = y, x + y\n'
     '    return y',
     'def terme(n):\n    x = {{a}}\n    y = {{b}}\n    for k in range(n - 1):\n        x, y = y, x + y\n'
     '    return x'],
    ['Au départ, `x` vaut $u_0$ et `y` vaut $u_1$. À chaque tour, le couple $(u_k, u_{k+1})$'
     ' devient $(u_{k+1}, u_{k+2})$ : `x, y = y, x + y`. Après `n` tours, `x` vaut $u_n$.',
     'Écrire `x = y` puis `y = x + y` perdrait l\'ancienne valeur de `x` ; sinon, il faut une'
     ' variable de plus : `t = x`, `x = y`, `y = t + y`.'],
    'Mets à jour `x` et `y` en même temps : `x, y = …, …`.',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 5. 1SPE-380 : calcul de sommes de termes
# ---------------------------------------------------------------------------

V380_GEOMETRIQUE = variation(
    'La suite $(u_k)$ est définie par $u_k = {{a}} \\times {{q}}^k$.\n\n'
    'Écris la fonction `somme(n)` qui renvoie $u_0 + u_1 + \\cdots + u_n$, sans utiliser `sum`.'
    ' Utilise une boucle `for`.',
    [var('a', '1..4'), var('q', '2|3')],
    'somme',
    'def somme(n):\n    s = 0\n    for k in range(...):\n        ...\n    return s',
    'def somme(n):\n    s = 0\n    for k in range(n + 1):\n        s = s + {{a}} * {{q}}**k\n    return s',
    ['somme(0)', 'somme(1)', 'somme(5)'],
    ['def somme(n):\n    s = 0\n    for k in range(n):\n        s = s + {{a}} * {{q}}**k\n    return s',
     'def somme(n):\n    s = 0\n    for k in range(n + 1):\n        s = s + {{a}} * {{q}} * k\n'
     '    return s',
     'def somme(n):\n    s = 0\n    for k in range(n + 1):\n        s = {{a}} * {{q}}**k\n    return s',
     'def somme(n):\n    s = 0\n    for k in range(n + 1):\n        s = s + {{a}} * {{q}}**n\n'
     '    return s'],
    ['La somme a `n + 1` termes, de $u_0$ à $u_n$ : `range(n + 1)`. À chaque tour, on ajoute'
     ' $u_k$ : `s = s + {{a}} * {{q}}**k`.'],
    'De $u_0$ à $u_n$, il y a `n + 1` termes.',
    exiger='boucle')

V380_RECURRENCE = variation(
    'La suite $(u_k)$ est définie par $u_0 = {{a}}$ et $u_{k+1} = {{q}}\\,u_k - {{r}}$.\n\n'
    'Écris la fonction `somme(n)` qui renvoie $u_0 + u_1 + \\cdots + u_n$. Utilise une boucle'
    ' `for` : à chaque tour, ajoute le terme puis calcule le suivant.',
    [var('a', '5..9'), var('q', '2|3'), var('r', '1..4')],
    'somme',
    'def somme(n):\n    u = {{a}}\n    s = 0\n    for k in range(...):\n        ...\n    return s',
    'def somme(n):\n    u = {{a}}\n    s = 0\n    for k in range(n + 1):\n        s = s + u\n'
    '        u = {{q}} * u - {{r}}\n    return s',
    ['somme(0)', 'somme(1)', 'somme(4)'],
    ['def somme(n):\n    u = {{a}}\n    s = 0\n    for k in range(n + 1):\n'
     '        u = {{q}} * u - {{r}}\n        s = s + u\n    return s',
     'def somme(n):\n    u = {{a}}\n    s = 0\n    for k in range(n):\n        s = s + u\n'
     '        u = {{q}} * u - {{r}}\n    return s',
     'def somme(n):\n    u = {{a}}\n    s = 0\n    for k in range(n + 1):\n        s = s + k\n'
     '        u = {{q}} * u - {{r}}\n    return s'],
    ['`u` part de $u_0 = {{a}}$. À chaque tour, on ajoute le terme courant (`s = s + u`), puis'
     ' on calcule le suivant (`u = {{q}} * u - {{r}}`). Il y a `n + 1` termes : `range(n + 1)`.',
     'Calculer le terme suivant avant de l\'ajouter oublierait $u_0$.'],
    'L\'ordre compte : ajoute $u_k$ à la somme avant de calculer $u_{k+1}$.',
    exiger='boucle')

V380_IMPAIRS = variation(
    'Écris la fonction `somme_impairs(n)` qui renvoie la somme des `n` premiers entiers'
    ' impairs : $1 + 3 + 5 + \\cdots + (2n - 1)$. Utilise une boucle `for`.',
    [],
    'somme_impairs',
    'def somme_impairs(n):\n    s = 0\n    for k in range(...):\n        ...\n    return s',
    'def somme_impairs(n):\n    s = 0\n    for k in range(n):\n        s = s + 2 * k + 1\n    return s',
    ['somme_impairs(1)', 'somme_impairs(3)', 'somme_impairs(10)', 'somme_impairs(0)'],
    ['def somme_impairs(n):\n    s = 0\n    for k in range(n):\n        s = s + 2 * k - 1\n'
     '    return s',
     'def somme_impairs(n):\n    s = 0\n    for k in range(n):\n        s = s + 2 * k\n    return s',
     'def somme_impairs(n):\n    s = 0\n    for k in range(1, n):\n        s = s + 2 * k + 1\n'
     '    return s',
     'def somme_impairs(n):\n    s = 0\n    for k in range(n):\n        s = s + k + 1\n    return s'],
    ['Pour `k` de $0$ à $n - 1$ (`range(n)`), `2 * k + 1` parcourt $1, 3, 5, \\ldots, 2n - 1$ :'
     ' on les ajoute un à un.',
     'Le résultat vaut $n^2$ : $1 + 3 = 4$, $1 + 3 + 5 = 9$…'],
    'Le `k`-ième impair (en comptant à partir de $k = 0$) est $2k + 1$.',
    exiger='boucle')

MODELES = [
    modele('01-terme-d-une-suite', {'noeud': 'Suites > Généralités sur les suites',
                                    'point': '1SPE-236'},
           'Calculer un terme d\'une suite en Python',
           'Écrire en Python une fonction qui renvoie le terme de rang n d\'une suite définie par'
           ' récurrence, avec une boucle for',
           2, [V236_AFFINE, V236_RANG, V236_CARRE]),
    modele('02-seuil', {'noeud': 'Suites > Modèles d\'évolution > seuil', 'point': '1SPE-237'},
           'Écrire un algorithme de seuil en Python',
           'Écrire en Python une fonction de seuil avec une boucle while : suite géométrique,'
           ' baisse en pourcentage, somme des premiers entiers',
           3, [V237_GEOMETRIQUE, V237_MEDICAMENT, V237_SOMME]),
    modele('03-factorielle', {'noeud': 'Dénombrement > Arrangements et permutations > factorielle',
                              'point': '1SPE-238'},
           'Écrire le calcul d\'une factorielle en Python',
           'Écrire en Python une fonction qui calcule n!, le premier n tel que n! dépasse un'
           ' nombre, la liste des factorielles',
           2, [V238_FOR, V238_SEUIL, V238_LISTE]),
    modele('04-syracuse-fibonacci', {'noeud': 'Suites > Généralités sur les suites',
                                     'point': '1SPE-239'},
           'Écrire les premiers termes de Syracuse ou de Fibonacci en Python',
           'Écrire en Python la liste des premiers termes d\'une suite de Syracuse ou de'
           ' Fibonacci, ou un terme de type Fibonacci avec deux variables',
           5, [V239_SYRACUSE, V239_FIBONACCI, V239_DEUX_VARIABLES]),
    modele('05-somme-de-termes', {'noeud': 'Suites > Généralités sur les suites',
                                  'point': '1SPE-380'},
           'Écrire le calcul d\'une somme de termes en Python',
           'Écrire en Python une fonction qui renvoie la somme des termes d\'une suite : forme'
           ' explicite, récurrence, entiers impairs',
           4, [V380_GEOMETRIQUE, V380_RECURRENCE, V380_IMPAIRS]),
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
