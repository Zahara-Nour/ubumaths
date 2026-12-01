"""Écrit les 7 modèles du lot 4 « programmes Python à écrire : probabilités » de la Tle spé
dans scripts/questions/tspe-programmes-4/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-tspe-programmes » (journal docs/archive/wip/questions-tspe-programmes-progress.md),
décisions D1 (tri), D2 (forme, rangement, accès) et D3 (nœud du modèle « lire ») de David
(2026-12-01) : un modèle par point, rangé sur le nœud du modèle « lire un programme » du même
point ; énoncé en mots, début de fonction fourni (`depart:`), 3 variations ; boucle exigée ;
niveau au-dessus du modèle « lire » (relevé prod du 2026-12-01 : 513 → 4, 514 → 3, 515 → 4,
534 → 3, 624 → 4, 535 → 5, 536 → 2). 536 découpé (Q2) : une étape par variation.

| # | Point    | Titre                                                                  | Niv. | Nœud (Probabilités >)                                         |
| 1 | TSPE-513 | Programmer la planche de Galton en Python                              | 5    | Loi binomiale > schéma de Bernoulli                           |
| 2 | TSPE-514 | Programmer le problème de la surréservation en Python                  | 4    | Loi binomiale > intervalle de fluctuation                     |
| 3 | TSPE-515 | Programmer la simulation d'un échantillon en Python                    | 5    | Sommes et concentration > échantillons                        |
| 4 | TSPE-534 | Programmer la probabilité d'un écart à np en Python                    | 4    | Sommes et concentration > Bienaymé-Tchebychev                 |
| 5 | TSPE-624 | Programmer la comparaison avec Bienaymé-Tchebychev en Python           | 5    | Sommes et concentration > Bienaymé-Tchebychev                 |
| 6 | TSPE-535 | Programmer une marche aléatoire en Python                              | 6    | Probabilités conditionnelles > épreuves indépendantes successives |
| 7 | TSPE-536 | Programmer les moyennes d'échantillons et leur écart type en Python    | 3    | Sommes et concentration > loi des grands nombres              |

Résultats décimaux : chaque bloc porte `tolérance: 1e-9`. Hasard (513, 515, 535, 536) : les
lignes qui tirent au hasard sont DONNÉES dans le départ (ou dictées mot pour mot par la
consigne) ; la case refixe la graine 0 avant chaque appel ; la vérification essaie aussi chaque
erreur sur les graines 1 à 29. Comparaisons `>` / `>=` : soit aucun cas d'égalité possible
(√n irrationnel, n non carré), soit des valeurs dyadiques exactes (p = 0,5, 0,25, 0,75, écarts
entiers) pour que l'égalité tombe juste en flottants ; les variantes justes le contrôlent.

Pièges (lots précédents) : jamais `i` ni `e` en variable du moteur ; `\\ldots`, pas `\\dots` ;
`{{…}}` collé tel quel dans le code (entiers seulement) ; `exiger: boucle` refuse une liste en
compréhension seule ; un départ `while ...:` boucle sans fin (2 s par essai) : lancer en fond.

    python3 docs/archive/wip/questions-tspe-programmes/lot-tspe-programmes-4.py scripts/questions/tspe-programmes-4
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

RANDOM = '`random()` renvoie un nombre au hasard dans $[0\\,;\\,1[$.'

COMB = 'En Python, $\\dbinom{n}{k}$ s\'écrit `comb(n, k)` (module `math`).'

# ---------------------------------------------------------------------------
# 1. TSPE-513 : planche de Galton
# ---------------------------------------------------------------------------

GALTON = ('Dans une planche de Galton à $n$ rangées de clous, une bille rebondit sur un clou de'
          ' chaque rangée et part à droite ou à gauche, indépendamment des autres rangées. Elle'
          ' tombe dans la case numéro $x$, où $x$ est le nombre de fois où elle est partie à'
          ' droite (de $0$ à $n$).')

GALTON_DONNE = ('from random import random\n\ndef galton(n):\n    x = 0\n    for k in range(n):\n'
                '        if random() < 0.5:\n            x = x + 1\n    return x\n\n')


def effectifs(bornes='range(N)', corps='        c = galton(n)\n        L[c] = L[c] + 1',
              debut='    L = [0] * (n + 1)'):
    return (GALTON_DONNE + 'def effectifs(n, N):\n' + debut + '\n    for j in ' + bornes + ':\n'
            + corps + '\n    return L')


V513_EFF = variation(
    GALTON + ' La bille part à droite avec la probabilité $\\dfrac{1}{2}$ : la fonction'
    ' `galton(n)` ci-dessous simule sa chute et renvoie le numéro de sa case. ' + RANDOM
    + '\n\nÉcris la fonction `effectifs(n, N)` qui lâche $N$ billes et renvoie la liste des'
    ' $n + 1$ effectifs : l\'élément d\'indice $k$ est le nombre de billes tombées dans la case'
    ' $k$. Utilise une boucle `for`. ' + GARDER,
    [],
    'effectifs',
    GALTON_DONNE + 'def effectifs(n, N):\n    L = [0] * (n + 1)\n    for j in range(...):\n'
    '        ...\n    return L',
    effectifs(),
    ['effectifs(1, 10)', 'effectifs(4, 100)', 'effectifs(6, 1000)', 'effectifs(10, 500)'],
    [effectifs('range(n)'),
     effectifs(corps='        L[galton(n)] = L[galton(n)] + 1'),
     effectifs(corps='        c = galton(n)\n        L[c] = 1'),
     effectifs(corps='        c = galton(n)\n        L[c - 1] = L[c - 1] + 1'),
     effectifs(debut='    L = [0] * n', corps='        c = galton(n)\n        if c < n:\n'
               '            L[c] = L[c] + 1')],
    [effectifs(corps='        L[galton(n)] += 1'),
     GALTON_DONNE + 'def effectifs(n, N):\n    L = []\n    for k in range(n + 1):\n'
     '        L.append(0)\n    j = 0\n    while j < N:\n        c = galton(n)\n'
     '        L[c] = L[c] + 1\n        j = j + 1\n    return L'],
    ['La boucle lâche $N$ billes : `for j in range(N):`.',
     'Pour chaque bille, on range sa case dans `c = galton(n)`, puis on ajoute $1$ à l\'effectif'
     ' de cette case : `L[c] = L[c] + 1`.',
     'Écrire `L[galton(n)] = L[galton(n)] + 1` lâcherait deux billes au lieu d\'une.'],
    'Chaque appel à `galton(n)` lâche une nouvelle bille : un seul appel par tour.')


def loi(bornes='range(n + 1)', terme='comb(n, k) / 2**n'):
    return ('from math import comb\n\ndef loi(n):\n    L = []\n    for k in ' + bornes + ':\n'
            '        L.append(' + terme + ')\n    return L')


V513_LOI = variation(
    GALTON + ' La bille part à droite avec la probabilité $\\dfrac{1}{2}$ : le numéro $X$ de sa'
    ' case suit la loi binomiale $\\mathcal{B}\\left(n\\,;\\,\\dfrac{1}{2}\\right)$, donc'
    ' $P(X = k) = \\dbinom{n}{k} \\times \\dfrac{1}{2^n}$.\n\n'
    'Écris la fonction `loi(n)` qui renvoie la liste des probabilités $P(X = k)$ pour $k$ allant'
    ' de $0$ à $n$. ' + COMB + ' En Python, $2^n$ s\'écrit `2**n`. Utilise une boucle `for`.',
    [],
    'loi',
    'from math import comb\n\ndef loi(n):\n    L = []\n    for k in range(...):\n        ...\n'
    '    return L',
    loi(),
    ['loi(1)', 'loi(4)', 'loi(10)', 'loi(25)'],
    [loi('range(n)'),
     loi(terme='comb(n, k) / n'),
     loi(terme='comb(n, k) / 2**k'),
     loi(terme='comb(n, k) * 0.5'),
     loi(terme='1 / 2**n')],
    [loi(terme='comb(n, k) * 0.5**n'),
     'from math import comb\n\ndef loi(n):\n    L = []\n    k = 0\n    while k <= n:\n'
     '        L = L + [comb(n, k) / 2**n]\n        k = k + 1\n    return L'],
    ['$k$ va de $0$ à $n$ : `for k in range(n + 1):`.',
     'À chaque tour, on ajoute $P(X = k)$ à la liste : `L.append(comb(n, k) / 2**n)`.'],
    'La liste doit contenir $n + 1$ nombres, et leur somme vaut $1$.')


def penchee(test='random() < p', corps='            x = x + 1', bornes='range(n)', fin='x'):
    return ('from random import random\n\ndef galton(n, p):\n    x = 0\n    for k in ' + bornes
            + ':\n        if ' + test + ':\n' + corps + '\n    return ' + fin)


V513_PENCHEE = variation(
    GALTON + ' La planche est penchée : à chaque rangée, la bille part à droite avec la'
    ' probabilité $p$. ' + RANDOM + ' Le test `random() < p` est vrai avec la probabilité $p$.'
    '\n\nComplète la fonction `galton(n, p)` pour qu\'elle simule la chute d\'une bille et'
    ' renvoie le numéro de sa case. À chaque rangée, tire un seul nombre au hasard, avec le test'
    ' `random() < p` : ton programme est essayé avec les mêmes tirages que la solution.',
    [],
    'galton',
    'from random import random\n\ndef galton(n, p):\n    x = 0\n    for k in range(...):\n'
    '        ...\n    return x',
    penchee(),
    ['galton(1, 0.5)', 'galton(3, 0.999)', 'galton(5, 0.3)', 'galton(20, 0.7)', 'galton(50, 0.2)',
     'galton(80, 0.6)'],
    [penchee('random() < 0.5'),
     penchee('random() > p'),
     penchee('random() < 1 - p'),
     penchee(bornes='range(n - 1)'),
     penchee(fin='k')],
    [penchee('p > random()', '            x += 1'),
     'from random import random\n\ndef galton(n, p):\n    x = 0\n    for k in range(n):\n'
     '        u = random()\n        if u < p:\n            x = x + 1\n    return x'],
    ['Une rangée par tour : `for k in range(n):`.',
     'La bille part à droite avec la probabilité $p$ : `if random() < p:`, et alors on ajoute $1$'
     ' au numéro de la case : `x = x + 1`.'],
    'Le numéro de la case compte les rebonds vers la droite.')

# ---------------------------------------------------------------------------
# 2. TSPE-514 : surréservation
# ---------------------------------------------------------------------------

SURRESA = ('Une compagnie aérienne vend $n$ billets pour un vol. Chaque passager se présente à'
           ' l\'embarquement avec la probabilité $p$, indépendamment des autres : le nombre $X$ de'
           ' passagers qui se présentent suit la loi binomiale $\\mathcal{B}(n\\,;\\,p)$.')

F_DONNEE = ('from math import comb\n\ndef F(n, p, k):\n    s = 0\n    for j in range(k + 1):\n'
            '        s = s + comb(n, j) * p**j * (1 - p)**(n - j)\n    return s\n\n')


def repartition(bornes='range(k + 1)', terme='comb(n, j) * p**j * (1 - p)**(n - j)'):
    return ('from math import comb\n\ndef F(n, p, k):\n    s = 0\n    for j in ' + bornes + ':\n'
            '        s = s + ' + terme + '\n    return s')


V514_F = variation(
    SURRESA + '\n\nÉcris la fonction `F(n, p, k)` qui renvoie $P(X \\leqslant k)$, somme des'
    ' $P(X = j) = \\dbinom{n}{j} p^j (1 - p)^{n - j}$ pour $j$ allant de $0$ à $k$. ' + COMB
    + ' Utilise une boucle `for`.',
    [],
    'F',
    'from math import comb\n\ndef F(n, p, k):\n    s = 0\n    for j in range(...):\n        ...\n'
    '    return s',
    repartition(),
    ['F(10, 0.5, 3)', 'F(80, 0.9, 75)', 'F(20, 0.3, 0)', 'F(50, 0.95, 47)', 'F(12, 0.4, 12)'],
    [repartition('range(k)'),
     repartition(terme='comb(n, j) * p**j'),
     repartition(terme='comb(n, j) * p**j * (1 - p)**j'),
     repartition(terme='comb(n, j) * p**j * (1 - p)**(n - k)'),
     repartition(terme='comb(n, k) * p**k * (1 - p)**(n - k)')],
    [repartition(terme='comb(n, j) * (1 - p)**(n - j) * p**j'),
     'from math import comb\n\ndef F(n, p, k):\n    s = 0\n    j = 0\n    while j <= k:\n'
     '        s += comb(n, j) * p**j * (1 - p)**(n - j)\n        j += 1\n    return s'],
    ['$j$ va de $0$ à $k$ : `for j in range(k + 1):`.',
     'À chaque tour, on ajoute $P(X = j)$ à `s` : `s = s + comb(n, j) * p**j * (1 - p)**(n - j)`.'],
    'L\'indice de la somme est `j`, pas `k` : `k` est la borne.')


def seuil514(condition='1 - F(n, p, k) > alpha', fin='k'):
    return (F_DONNEE + 'def seuil(n, p, alpha):\n    k = 0\n    while ' + condition + ':\n'
            '        k = k + 1\n    return ' + fin)


V514_SEUIL = variation(
    SURRESA + ' La fonction `F(n, p, k)` ci-dessous renvoie $P(X \\leqslant k)$.\n\n'
    'Écris la fonction `seuil(n, p, alpha)` qui renvoie le plus petit entier $k$ tel que'
    ' $P(X > k) \\leqslant \\alpha$ : avec $k$ places, la compagnie est en surréservation avec une'
    ' probabilité au plus $\\alpha$. Utilise une boucle `while`.',
    [],
    'seuil',
    F_DONNEE + 'def seuil(n, p, alpha):\n    k = 0\n    while ...:\n        ...\n    return k',
    seuil514(),
    ['seuil(80, 0.9, 0.05)', 'seuil(80, 0.9, 0.01)', 'seuil(200, 0.8, 0.05)',
     'seuil(30, 0.5, 0.1)', 'seuil(5, 0.5, 0.2)'],
    [seuil514('F(n, p, k) > alpha'),
     seuil514('1 - F(n, p, k) < alpha'),
     seuil514(fin='k - 1'),
     seuil514('F(n, p, k) < alpha'),
     seuil514('1 - F(n, p, k) > 1 - alpha')],
    [seuil514('F(n, p, k) < 1 - alpha'),
     F_DONNEE + 'def seuil(n, p, alpha):\n    for k in range(n + 1):\n'
     '        if 1 - F(n, p, k) <= alpha:\n            return k'],
    ['$P(X > k) = 1 - P(X \\leqslant k)$ s\'écrit `1 - F(n, p, k)`.',
     'On augmente $k$ tant que cette probabilité dépasse $\\alpha$ :'
     ' `while 1 - F(n, p, k) > alpha:` puis `k = k + 1`. À la sortie, $k$ est le premier entier'
     ' qui convient.'],
    'La condition du `while` est le contraire de ce que l\'on cherche.')


def billets(condition='1 - F(n + 1, p, s) <= alpha', fin='n'):
    return (F_DONNEE + 'def billets(s, p, alpha):\n    n = s\n    while ' + condition + ':\n'
            '        n = n + 1\n    return ' + fin)


V514_BILLETS = variation(
    SURRESA + ' L\'avion a $s$ places ; la compagnie vend $n \\geqslant s$ billets et veut que'
    ' la probabilité de surréservation $P(X > s)$ reste au plus $\\alpha$. Cette probabilité'
    ' augmente avec $n$. La fonction `F(n, p, k)` ci-dessous renvoie $P(X \\leqslant k)$.\n\n'
    'Écris la fonction `billets(s, p, alpha)` qui renvoie le plus grand nombre $n$ de billets'
    ' tel que $P(X > s) \\leqslant \\alpha$. Utilise une boucle `while`.',
    [],
    'billets',
    F_DONNEE + 'def billets(s, p, alpha):\n    n = s\n    while ...:\n        ...\n    return n',
    billets(),
    ['billets(70, 0.9, 0.05)', 'billets(100, 0.85, 0.01)', 'billets(10, 0.5, 0.1)',
     'billets(150, 0.95, 0.05)', 'billets(3, 0.2, 0.3)'],
    [billets('1 - F(n, p, s) <= alpha'),
     billets('1 - F(n + 1, p, n) <= alpha'),
     billets('F(n + 1, p, s) <= alpha'),
     billets(fin='n + 1'),
     billets('1 - F(n + 1, p, s) >= alpha')],
    [billets('1 - F(n, p, s) <= alpha', 'n - 1'),
     billets('F(n + 1, p, s) >= 1 - alpha')],
    ['Avec $n$ billets, $P(X > s)$ s\'écrit `1 - F(n, p, s)` : c\'est le nombre de places $s$'
     ' qui est la borne, pas $n$.',
     'Tant qu\'un billet de plus reste acceptable (`1 - F(n + 1, p, s) <= alpha`), on le vend :'
     ' `n = n + 1`. À la sortie, $n$ est le plus grand nombre qui convient.'],
    'Avec $n = s$ billets, la surréservation est impossible : c\'est le point de départ.')

# ---------------------------------------------------------------------------
# 3. TSPE-515 : échantillon
# ---------------------------------------------------------------------------

X_DONNE = ('from random import random\n\ndef X():\n    if random() < 0.3:\n        return 2\n'
           '    return -1\n\n')

X_TEXTE = ('Une variable aléatoire $X$ prend la valeur $2$ avec la probabilité $0{,}3$, et la'
           ' valeur $-1$ sinon ; la fonction `X()` ci-dessous la simule. ' + RANDOM)


def echantillon(bornes='range(n)', corps='        L.append(X())'):
    return X_DONNE + 'def echantillon(n):\n    L = []\n    for k in ' + bornes + ':\n' + corps + '\n    return L'


V515_LISTE = variation(
    X_TEXTE + '\n\nÉcris la fonction `echantillon(n)` qui renvoie la liste des valeurs d\'un'
    ' échantillon de taille $n$ de $X$. Utilise une boucle `for`. ' + GARDER,
    [],
    'echantillon',
    X_DONNE + 'def echantillon(n):\n    L = []\n    ...\n    return L',
    echantillon(),
    ['echantillon(1)', 'echantillon(5)', 'echantillon(20)', 'echantillon(100)'],
    [echantillon('range(n - 1)'),
     echantillon(corps='        L = [X()]'),
     echantillon(corps='        L.append(random())'),
     echantillon(corps='        L.append(2)'),
     echantillon(corps='        x = X()\n        L.append(X())\n        L.append(x)')],
    [echantillon(corps='        L = L + [X()]'),
     X_DONNE + 'def echantillon(n):\n    L = []\n    while len(L) < n:\n        x = X()\n'
     '        L.append(x)\n    return L'],
    ['Un tour de boucle par valeur : `for k in range(n):`.',
     'À chaque tour, on simule $X$ et on ajoute la valeur obtenue à la liste :'
     ' `L.append(X())`.'],
    'Chaque appel `X()` donne une nouvelle valeur de $X$.')


DE_DONNE = 'from random import randint\n\ndef X():\n    return randint(1, 6)\n\n'


def moyenne(bornes='range(n)', corps='        S = S + X()', fin='S / n'):
    return DE_DONNE + 'def moyenne(n):\n    S = 0\n    for k in ' + bornes + ':\n' + corps + '\n    return ' + fin


V515_MOYENNE = variation(
    'On lance un dé équilibré à six faces ; $X$ est le numéro obtenu. La fonction `X()`'
    ' ci-dessous le simule : `randint(1, 6)` renvoie un entier au hasard entre $1$ et $6$.\n\n'
    'Écris la fonction `moyenne(n)` qui simule un échantillon de taille $n$ de $X$ et renvoie la'
    ' moyenne des $n$ valeurs. Utilise une boucle `for`. ' + GARDER,
    [],
    'moyenne',
    DE_DONNE + 'def moyenne(n):\n    S = 0\n    for k in range(...):\n        ...\n    return ...',
    moyenne(),
    ['moyenne(1)', 'moyenne(4)', 'moyenne(30)', 'moyenne(1000)'],
    [moyenne(fin='S'),
     moyenne(fin='S / (n - 1)'),
     moyenne(corps='        S = X()'),
     moyenne('range(n - 1)'),
     moyenne(corps='        S = S + randint(1, 6) / 6')],
    [moyenne(corps='        S += X()'),
     DE_DONNE + 'def moyenne(n):\n    L = []\n    for k in range(n):\n        L.append(X())\n'
     '    return sum(L) / len(L)'],
    ['On additionne les $n$ valeurs dans `S` : `for k in range(n):` puis `S = S + X()`.',
     'La moyenne est la somme divisée par l\'effectif : `return S / n`.'],
    'Garde la somme des valeurs au fil de la boucle.')


def simule(corps):
    return ('from random import random\n\ndef echantillon(n):\n    L = []\n    for k in range(n):\n'
            '        u = random()\n' + corps + '\n    return L')


SIMULE_SOL = ('        if u < 0.2:\n            L.append(1)\n        elif u < 0.7:\n'
              '            L.append(2)\n        else:\n            L.append(5)')

V515_SIMULE = variation(
    'Une variable aléatoire $X$ prend la valeur $1$ avec la probabilité $0{,}2$, la valeur $2$'
    ' avec la probabilité $0{,}5$ et la valeur $5$ avec la probabilité $0{,}3$. ' + RANDOM
    + ' Un nombre $u$ tiré ainsi tombe dans $[0\\,;\\,0{,}2[$ avec la probabilité $0{,}2$.\n\n'
    'Complète la fonction `echantillon(n)` pour qu\'elle renvoie la liste des valeurs d\'un'
    ' échantillon de taille $n$ de $X$ : à chaque tour, la valeur de $X$ se lit sur le seul'
    ' nombre `u` tiré au hasard, en découpant $[0\\,;\\,1[$ dans l\'ordre des valeurs : d\'abord'
    ' l\'intervalle de la valeur $1$, puis celui de $2$, puis celui de $5$. ' + GARDER,
    [],
    'echantillon',
    simule('        ...'),
    simule(SIMULE_SOL),
    ['echantillon(1)', 'echantillon(10)', 'echantillon(50)', 'echantillon(200)'],
    [simule(SIMULE_SOL.replace('u < 0.7', 'u < 0.5')),
     simule(SIMULE_SOL.replace('L.append(5)', 'L.append(3)')),
     simule('        if u < 0.2:\n            L.append(1)\n        elif u < 0.5:\n'
            '            L.append(5)\n        else:\n            L.append(2)'),
     simule('        if u < 0.2:\n            L.append(1)\n        if u < 0.7:\n'
            '            L.append(2)\n        else:\n            L.append(5)'),
     simule('        if u < 0.2:\n            L.append(1)\n        elif random() < 0.7:\n'
            '            L.append(2)\n        else:\n            L.append(5)')],
    [simule('        if u >= 0.7:\n            x = 5\n        elif u >= 0.2:\n            x = 2\n'
            '        else:\n            x = 1\n        L.append(x)'),
     simule('        if u < 0.2:\n            L.append(1)\n        if 0.2 <= u < 0.7:\n'
            '            L.append(2)\n        if u >= 0.7:\n            L.append(5)')],
    ['On découpe $[0\\,;\\,1[$ en $[0\\,;\\,0{,}2[$ (valeur $1$), $[0{,}2\\,;\\,0{,}7[$'
     ' (valeur $2$, longueur $0{,}5$) et $[0{,}7\\,;\\,1[$ (valeur $5$, longueur $0{,}3$).',
     'D\'où `if u < 0.2:` → `L.append(1)`, `elif u < 0.7:` → `L.append(2)`, `else:` →'
     ' `L.append(5)`.'],
    'Les seuils se cumulent : le deuxième intervalle commence à $0{,}2$ et a pour longueur'
    ' $0{,}5$.')

# ---------------------------------------------------------------------------
# 4. TSPE-534 : P(|Sₙ − pn| > √n)
# ---------------------------------------------------------------------------

SN = 'On note $S_n$ une variable aléatoire qui suit la loi binomiale $\\mathcal{B}(n\\,;\\,p)$.'


def p_ecart(test='abs(k - n * p) > sqrt(n)', terme='comb(n, k) * p**k * (1 - p)**(n - k)',
            bornes='range(n + 1)'):
    return ('from math import comb, sqrt\n\ndef P_ecart(n, p):\n    s = 0\n    for k in ' + bornes
            + ':\n        if ' + test + ':\n            s = s + ' + terme + '\n    return s')


V534_ECART = variation(
    SN + '\n\nÉcris la fonction `P_ecart(n, p)` qui renvoie $P(|S_n - np| > \\sqrt{n})$ : la'
    ' somme des $P(S_n = k) = \\dbinom{n}{k} p^k (1 - p)^{n - k}$ pour les entiers $k$ de $0$ à $n$'
    ' tels que $|k - np| > \\sqrt{n}$. ' + COMB + ' ' + ABS + ' Utilise une boucle `for`.',
    [],
    'P_ecart',
    'from math import comb, sqrt\n\ndef P_ecart(n, p):\n    s = 0\n    for k in range(...):\n'
    '        ...\n    return s',
    p_ecart(),
    ['P_ecart(10, 0.5)', 'P_ecart(20, 0.3)', 'P_ecart(50, 0.5)', 'P_ecart(99, 0.2)',
     'P_ecart(3, 0.9)'],
    [p_ecart(bornes='range(n)'),
     p_ecart('k - n * p > sqrt(n)'),
     p_ecart('abs(k - n * p) > n'),
     p_ecart('abs(k - n * p) <= sqrt(n)'),
     p_ecart(terme='comb(n, k) * p**k')],
    [p_ecart('abs(k / n - p) > 1 / sqrt(n)'),
     'from math import comb, sqrt\n\ndef P_ecart(n, p):\n    s = 0\n    for k in range(n + 1):\n'
     '        if k < n * p - sqrt(n) or k > n * p + sqrt(n):\n'
     '            s += comb(n, k) * (1 - p)**(n - k) * p**k\n    return s'],
    ['$k$ parcourt les valeurs de $S_n$ : `for k in range(n + 1):`.',
     'On n\'ajoute $P(S_n = k)$ que si $k$ est loin de $np$ : `if abs(k - n * p) > sqrt(n):`'
     ' puis `s = s + comb(n, k) * p**k * (1 - p)**(n - k)`.'],
    'Un `if` dans la boucle trie les valeurs de $k$ à garder.')


def p_ecart_d(test='abs(k - n * p) >= d', terme='comb(n, k) * p**k * (1 - p)**(n - k)'):
    return ('from math import comb\n\ndef P_ecart(n, p, d):\n    s = 0\n    for k in range(n + 1):\n'
            '        if ' + test + ':\n            s = s + ' + terme + '\n    return s')


V534_DELTA = variation(
    SN + '\n\nÉcris la fonction `P_ecart(n, p, d)` qui renvoie $P(|S_n - np| \\geqslant d)$ : la'
    ' somme des $P(S_n = k) = \\dbinom{n}{k} p^k (1 - p)^{n - k}$ pour les entiers $k$ de $0$ à $n$'
    ' tels que $|k - np| \\geqslant d$. ' + COMB + ' ' + ABS + ' Utilise une boucle `for`.',
    [],
    'P_ecart',
    'from math import comb\n\ndef P_ecart(n, p, d):\n    s = 0\n    for k in range(...):\n'
    '        ...\n    return s',
    p_ecart_d(),
    ['P_ecart(10, 0.5, 2)', 'P_ecart(20, 0.25, 3)', 'P_ecart(40, 0.75, 5)', 'P_ecart(16, 0.5, 4)',
     'P_ecart(8, 0.5, 9)'],
    [p_ecart_d('abs(k - n * p) > d'),
     p_ecart_d('k - n * p >= d'),
     p_ecart_d('abs(k - p) >= d'),
     p_ecart_d('abs(k - n * p) < d'),
     p_ecart_d(terme='comb(n, k) * p**k * (1 - p)**k')],
    [p_ecart_d('k <= n * p - d or k >= n * p + d'),
     'from math import comb\n\ndef P_ecart(n, p, d):\n    s = 0\n    for k in range(n + 1):\n'
     '        if abs(k - n * p) < d:\n            s = s + comb(n, k) * p**k * (1 - p)**(n - k)\n'
     '    return 1 - s'],
    ['`for k in range(n + 1):` parcourt les valeurs de $S_n$.',
     'On garde $k$ si `abs(k - n * p) >= d` (au sens large : l\'égalité compte), et on ajoute'
     ' alors `comb(n, k) * p**k * (1 - p)**(n - k)` à `s`.'],
    'L\'inégalité est large : $\\geqslant$ s\'écrit `>=`.')


def variance(terme='(k - n * p)**2 * comb(n, k) * p**k * (1 - p)**(n - k)',
             bornes='range(n + 1)', fin='v'):
    return ('from math import comb\n\ndef variance(n, p):\n    v = 0\n    for k in ' + bornes + ':\n'
            '        v = v + ' + terme + '\n    return ' + fin)


V534_VAR = variation(
    SN + ' Sa variance est $V(S_n) = \\displaystyle\\sum_{k=0}^{n} (k - np)^2\\,P(S_n = k)$,'
    ' avec $P(S_n = k) = \\dbinom{n}{k} p^k (1 - p)^{n - k}$.\n\n'
    'Écris la fonction `variance(n, p)` qui calcule cette somme, pour la comparer à $np(1 - p)$.'
    ' ' + COMB + ' Utilise une boucle `for`.',
    [],
    'variance',
    'from math import comb\n\ndef variance(n, p):\n    v = 0\n    for k in range(...):\n'
    '        ...\n    return v',
    variance(),
    ['variance(1, 0.5)', 'variance(10, 0.3)', 'variance(50, 0.9)', 'variance(100, 0.5)'],
    [variance('(k - n * p) * comb(n, k) * p**k * (1 - p)**(n - k)'),
     variance('(k - n * p)**2'),
     variance(bornes='range(n)'),
     variance(fin='v**0.5'),
     variance('(k - p)**2 * comb(n, k) * p**k * (1 - p)**(n - k)')],
    ['from math import comb\n\ndef variance(n, p):\n    m = n * p\n    v = 0\n'
     '    for k in range(n + 1):\n        v += comb(n, k) * p**k * (1 - p)**(n - k) * (k - m)**2\n'
     '    return v',
     'from math import comb\n\ndef variance(n, p):\n    t = 0\n    for k in range(n + 1):\n'
     '        t = t + k**2 * comb(n, k) * p**k * (1 - p)**(n - k)\n    return t - (n * p)**2'],
    ['`for k in range(n + 1):` parcourt les valeurs de $S_n$.',
     'À chaque tour, on ajoute $(k - np)^2 P(S_n = k)$ :'
     ' `v = v + (k - n * p)**2 * comb(n, k) * p**k * (1 - p)**(n - k)`.'],
    'Le carré s\'écrit `**2`, et il porte sur l\'écart $k - np$ seulement.')

# ---------------------------------------------------------------------------
# 5. TSPE-624 : Bienaymé-Tchebychev
# ---------------------------------------------------------------------------

BT = ('D\'après l\'inégalité de Bienaymé-Tchebychev, pour tout réel $\\delta > 0$,'
      ' $P(|S_n - np| \\geqslant \\delta) \\leqslant \\dfrac{V(S_n)}{\\delta^2}$, avec'
      ' $V(S_n) = np(1 - p)$.')


def comparer(test='abs(k - n * p) >= sqrt(n)', borne='p * (1 - p)'):
    return ('from math import comb, sqrt\n\ndef comparer(n, p):\n    s = 0\n    for k in range(n + 1):\n'
            '        if ' + test + ':\n            s = s + comb(n, k) * p**k * (1 - p)**(n - k)\n'
            '    borne = ' + borne + '\n    return [s, borne]')


V624_COMPARER = variation(
    SN + ' ' + BT + ' Pour $\\delta = \\sqrt{n}$, la majoration vaut'
    ' $\\dfrac{np(1 - p)}{n} = p(1 - p)$.\n\n'
    'Écris la fonction `comparer(n, p)` qui renvoie la liste `[s, borne]`, où `s` est la'
    ' probabilité $P(|S_n - np| \\geqslant \\sqrt{n})$, calculée comme la somme des'
    ' $P(S_n = k) = \\dbinom{n}{k} p^k (1 - p)^{n - k}$ pour les $k$ qui conviennent, et `borne`'
    ' la majoration. ' + COMB + ' ' + ABS + ' Utilise une boucle `for`.',
    [],
    'comparer',
    'from math import comb, sqrt\n\ndef comparer(n, p):\n    s = 0\n    for k in range(...):\n'
    '        ...\n    borne = ...\n    return [s, borne]',
    comparer(),
    ['comparer(10, 0.5)', 'comparer(20, 0.3)', 'comparer(50, 0.1)', 'comparer(200, 0.5)'],
    [comparer(borne='n * p * (1 - p)'),
     comparer(borne='n * p * (1 - p) / sqrt(n)'),
     comparer('k - n * p >= sqrt(n)'),
     comparer('abs(k - n * p) >= n'),
     comparer('abs(k - n * p) < sqrt(n)')],
    [comparer('abs(k / n - p) >= 1 / sqrt(n)', 'n * p * (1 - p) / sqrt(n)**2'),
     comparer(borne='p - p**2')],
    ['La boucle ajoute $P(S_n = k)$ quand `abs(k - n * p) >= sqrt(n)`.',
     'La majoration vaut $\\dfrac{np(1 - p)}{(\\sqrt{n})^2} = p(1 - p)$ : `borne = p * (1 - p)`.'],
    'Avec $\\delta = \\sqrt{n}$, $\\delta^2 = n$ se simplifie avec le $n$ de la variance.')


def n_min(condition='p * (1 - p) / (n * d**2) > alpha', fin='n'):
    return ('def n_min(p, d, alpha):\n    n = 1\n    while ' + condition + ':\n        n = n + 1\n'
            '    return ' + fin)


V624_NMIN = variation(
    SN + ' Appliquée à la fréquence $F_n = \\dfrac{S_n}{n}$, l\'inégalité de Bienaymé-Tchebychev'
    ' donne, pour tout réel $\\delta > 0$ :'
    ' $P(|F_n - p| \\geqslant \\delta) \\leqslant \\dfrac{p(1 - p)}{n\\delta^2}$.\n\n'
    'Écris la fonction `n_min(p, d, alpha)` qui renvoie le plus petit entier $n \\geqslant 1$ tel'
    ' que $\\dfrac{p(1 - p)}{n\\delta^2} \\leqslant \\alpha$, où `d` est $\\delta$. Utilise une'
    ' boucle `while`.',
    [],
    'n_min',
    'def n_min(p, d, alpha):\n    n = 1\n    while ...:\n        ...\n    return n',
    n_min(),
    ['n_min(0.5, 0.1, 0.07)', 'n_min(0.5, 0.05, 0.03)', 'n_min(0.2, 0.1, 0.07)',
     'n_min(0.4, 0.02, 0.09)', 'n_min(0.5, 0.9, 0.9)'],
    [n_min('p * (1 - p) / (n * d) > alpha'),
     n_min(fin='n - 1'),
     n_min('p * (1 - p) / (n * d**2) < alpha'),
     n_min('n * p * (1 - p) / d**2 > alpha'),
     n_min('p / (n * d**2) > alpha')],
    [n_min('p * (1 - p) > alpha * n * d**2'),
     'def n_min(p, d, alpha):\n    n = 1\n    borne = p * (1 - p) / d**2\n'
     '    while borne / n > alpha:\n        n += 1\n    return n'],
    ['La majoration $\\dfrac{p(1 - p)}{n\\delta^2}$ s\'écrit `p * (1 - p) / (n * d**2)`.',
     'On augmente $n$ tant qu\'elle dépasse $\\alpha$ : `while p * (1 - p) / (n * d**2) > alpha:`'
     ' puis `n = n + 1`.'],
    'La majoration diminue quand $n$ augmente : on avance tant qu\'elle est trop grande.')


def ecart624(test='abs(k - n * p) >= d', borne='n * p * (1 - p) / d**2', fin='borne - s'):
    return ('from math import comb\n\ndef ecart(n, p, d):\n    s = 0\n    for k in range(n + 1):\n'
            '        if ' + test + ':\n            s = s + comb(n, k) * p**k * (1 - p)**(n - k)\n'
            '    borne = ' + borne + '\n    return ' + fin)


V624_ECART = variation(
    SN + ' ' + BT + '\n\nÉcris la fonction `ecart(n, p, d)` qui renvoie l\'écart entre la'
    ' majoration $\\dfrac{np(1 - p)}{\\delta^2}$ et la probabilité $P(|S_n - np| \\geqslant \\delta)$'
    ' (majoration moins probabilité), où `d` est $\\delta$. La probabilité est la somme des'
    ' $P(S_n = k) = \\dbinom{n}{k} p^k (1 - p)^{n - k}$ pour les $k$ qui conviennent. ' + COMB
    + ' ' + ABS + ' Utilise une boucle `for`.',
    [],
    'ecart',
    'from math import comb\n\ndef ecart(n, p, d):\n    s = 0\n    for k in range(...):\n'
    '        ...\n    borne = ...\n    return borne - s',
    ecart624(),
    ['ecart(10, 0.5, 2)', 'ecart(20, 0.25, 3)', 'ecart(40, 0.75, 4)', 'ecart(100, 0.5, 10)'],
    [ecart624(test='abs(k - n * p) > d'),
     ecart624(borne='p * (1 - p) / d**2'),
     ecart624(borne='n * p * (1 - p) / d'),
     ecart624(fin='s - borne'),
     ecart624(test='k - n * p >= d')],
    [ecart624(test='k <= n * p - d or k >= n * p + d'),
     'from math import comb\n\ndef ecart(n, p, d):\n    s = 0\n    for k in range(n + 1):\n'
     '        if abs(k - n * p) < d:\n            s += comb(n, k) * p**k * (1 - p)**(n - k)\n'
     '    return n * p * (1 - p) / d**2 - (1 - s)'],
    ['La boucle ajoute $P(S_n = k)$ quand `abs(k - n * p) >= d` (l\'égalité compte).',
     'La majoration s\'écrit `borne = n * p * (1 - p) / d**2`, et on renvoie `borne - s`.'],
    'L\'inégalité de Bienaymé-Tchebychev assure que cet écart est positif ou nul.')

# ---------------------------------------------------------------------------
# 6. TSPE-535 : marche aléatoire
# ---------------------------------------------------------------------------

MARCHE = ('Un pion part de l\'origine d\'une droite graduée. À chaque étape, il avance d\'une unité'
          ' (pas $+1$) avec la probabilité $0{,}5$, ou recule d\'une unité (pas $-1$) sinon,'
          ' indépendamment des étapes précédentes. La fonction `pas()` ci-dessous renvoie le pas'
          ' d\'une étape. ' + RANDOM)

PAS_DONNE = ('from random import random\n\ndef pas():\n    if random() < 0.5:\n        return 1\n'
             '    return -1\n\n')


def retours(corps='        x = x + pas()\n        if x == 0:\n            c = c + 1', bornes='range(n)'):
    return (PAS_DONNE + 'def retours(n):\n    x = 0\n    c = 0\n    for k in ' + bornes + ':\n'
            + corps + '\n    return c')


V535_RETOURS = variation(
    MARCHE + '\n\nÉcris la fonction `retours(n)` qui simule $n$ étapes et renvoie le nombre de'
    ' fois où le pion revient à l\'origine (sa position vaut $0$ après une étape). Utilise une'
    ' boucle `for`. ' + GARDER,
    [],
    'retours',
    PAS_DONNE + 'def retours(n):\n    x = 0\n    c = 0\n    for k in range(...):\n        ...\n'
    '    return c',
    retours(),
    ['retours(2)', 'retours(4)', 'retours(6)', 'retours(8)', 'retours(10)', 'retours(14)',
     'retours(20)', 'retours(100)', 'retours(1000)', 'retours(5000)'],
    [retours('        x = pas()\n        if x == 0:\n            c = c + 1'),
     retours('        if x == 0:\n            c = c + 1\n        x = x + pas()'),
     retours('        x = x + pas()\n        if x != 0:\n            c = c + 1'),
     retours(bornes='range(n - 1)'),
     retours('        x = x + pas()\n        if x == 0:\n            c = 1')],
    [retours('        x += pas()\n        c = c + (x == 0)'),
     PAS_DONNE + 'def retours(n):\n    x = 0\n    c = 0\n    k = 0\n    while k < n:\n'
     '        x += pas()\n        k += 1\n        if x == 0:\n            c += 1\n    return c'],
    ['À chaque étape, la position change du pas tiré : `x = x + pas()`.',
     'Juste après, on compte un retour si `x == 0` : `c = c + 1`.'],
    'La position `x` s\'accumule : chaque pas s\'ajoute aux précédents.')


def maximum(corps='        x = x + pas()\n        if x > m:\n            m = x', fin='m'):
    return (PAS_DONNE + 'def maximum(n):\n    x = 0\n    m = 0\n    for k in range(n):\n' + corps
            + '\n    return ' + fin)


V535_MAX = variation(
    MARCHE + '\n\nÉcris la fonction `maximum(n)` qui simule $n$ étapes et renvoie la plus grande'
    ' position atteinte par le pion, l\'origine comprise (le résultat vaut au moins $0$).'
    ' Utilise une boucle `for`. ' + GARDER,
    [],
    'maximum',
    PAS_DONNE + 'def maximum(n):\n    x = 0\n    m = 0\n    for k in range(...):\n        ...\n'
    '    return m',
    maximum(),
    ['maximum(1)', 'maximum(5)', 'maximum(10)', 'maximum(30)', 'maximum(100)', 'maximum(1000)'],
    [maximum(fin='x'),
     maximum('        x = x + pas()\n        m = x'),
     maximum('        x = x + pas()\n        if x < m:\n            m = x'),
     maximum('        x = x + pas()\n        if abs(x) > m:\n            m = abs(x)'),
     maximum('        x = pas()\n        if x > m:\n            m = x')],
    [maximum('        x += pas()\n        m = max(m, x)'),
     PAS_DONNE + 'def maximum(n):\n    x = 0\n    L = [0]\n    for k in range(n):\n'
     '        x = x + pas()\n        L.append(x)\n    return max(L)'],
    ['À chaque étape : `x = x + pas()`.',
     'On garde dans `m` la plus grande position vue : `if x > m:` puis `m = x`.'],
    'Garde le record dans `m`, et ne le change que s\'il est battu.')


def sortie(condition='abs(x) < a', fin='t'):
    return (PAS_DONNE + 'def sortie(a):\n    x = 0\n    t = 0\n    while ' + condition + ':\n'
            '        x = x + pas()\n        t = t + 1\n    return ' + fin)


V535_SORTIE = variation(
    MARCHE + '\n\nÉcris la fonction `sortie(a)` qui simule la marche jusqu\'à ce que le pion'
    ' atteigne la position $a$ ou la position $-a$, et renvoie le nombre d\'étapes nécessaires.'
    ' ' + ABS + ' Utilise une boucle `while`. ' + GARDER,
    [],
    'sortie',
    PAS_DONNE + 'def sortie(a):\n    x = 0\n    t = 0\n    while ...:\n        ...\n    return t',
    sortie(),
    ['sortie(1)', 'sortie(2)', 'sortie(3)', 'sortie(5)', 'sortie(10)', 'sortie(20)'],
    [sortie('x < a'),
     sortie('abs(x) <= a'),
     sortie(fin='x'),
     sortie(fin='t - 1')],
    [sortie('-a < x < a'),
     sortie('x != a and x != -a')],
    ['On continue tant que le pion est strictement entre $-a$ et $a$ : `while abs(x) < a:`.',
     'À chaque tour : `x = x + pas()` et on compte l\'étape : `t = t + 1`.'],
    'Le pion peut sortir d\'un côté comme de l\'autre.')

# ---------------------------------------------------------------------------
# 7. TSPE-536 : N échantillons, découpé en trois étapes (Q2)
# ---------------------------------------------------------------------------

ECHANTILLONS = ('Une variable aléatoire $X$ prend les valeurs $7$ et $13$ avec la probabilité'
                ' $\\dfrac{1}{2}$ chacune : son espérance est $\\mu = 10$ et son écart type'
                ' $\\sigma = 3$. On étudie les moyennes de $N$ échantillons de taille $n$ de $X$.')

X536_DONNE = ('from random import random\n\ndef X():\n    if random() < 0.5:\n        return 7\n'
              '    return 13\n\n')


def moyennes(corps='        S = 0\n        for k in range(n):\n            S = S + X()\n'
             '        M.append(S / n)', bornes='range(N)'):
    return (X536_DONNE + 'def moyennes(N, n):\n    M = []\n    for j in ' + bornes + ':\n' + corps
            + '\n    return M')


V536_MOYENNES = variation(
    ECHANTILLONS + ' La fonction `X()` ci-dessous simule $X$. ' + RANDOM + '\n\n'
    'Écris la fonction `moyennes(N, n)` qui simule $N$ échantillons de taille $n$ de $X$ et'
    ' renvoie la liste de leurs $N$ moyennes. Utilise deux boucles `for` imbriquées. ' + GARDER,
    [],
    'moyennes',
    X536_DONNE + 'def moyennes(N, n):\n    M = []\n    for j in range(...):\n        ...\n'
    '    return M',
    moyennes(),
    ['moyennes(1, 1)', 'moyennes(5, 10)', 'moyennes(20, 4)', 'moyennes(100, 25)'],
    [moyennes('        S = 0\n        for k in range(n):\n            S = S + X()\n'
              '        M.append(S / N)'),
     moyennes('        S = 0\n        for k in range(n):\n            S = S + X()\n'
              '        M.append(S)'),
     moyennes('        S = 0\n        for k in range(n):\n            S = X()\n'
              '        M.append(S / n)'),
     X536_DONNE + 'def moyennes(N, n):\n    M = []\n    S = 0\n    for j in range(N):\n'
     '        for k in range(n):\n            S = S + X()\n        M.append(S / n)\n    return M',
     moyennes('        S = 0\n        for k in range(n):\n            S = S + X()\n'
              '        M.append(S / n)', 'range(n)')],
    [moyennes('        M.append(sum([X() for k in range(n)]) / n)'),
     moyennes('        L = []\n        for k in range(n):\n            L.append(X())\n'
              '        M.append(sum(L) / len(L))')],
    ['La boucle extérieure fabrique les $N$ échantillons : `for j in range(N):`.',
     'Pour chacun, on remet la somme à zéro (`S = 0`), on additionne $n$ valeurs de $X$'
     ' (`for k in range(n):` puis `S = S + X()`), et on range la moyenne : `M.append(S / n)`.'],
    'La somme doit repartir de $0$ à chaque nouvel échantillon.')


def ecart_type(corps='        v = v + (x - m)**2', fin='sqrt(v / N)'):
    return ('from math import sqrt\n\ndef ecart_type(M):\n    N = len(M)\n    m = sum(M) / N\n'
            '    v = 0\n    for x in M:\n' + corps + '\n    return ' + fin)


V536_ECART = variation(
    ECHANTILLONS + ' La liste `M` contient les $N$ moyennes obtenues ; on note $\\overline{m}$'
    ' leur moyenne. Leur écart type est'
    ' $s = \\sqrt{\\dfrac{1}{N}\\displaystyle\\sum (m - \\overline{m})^2}$, la somme portant sur'
    ' les $N$ moyennes $m$ de la liste.\n\n'
    'Écris la fonction `ecart_type(M)` qui renvoie $s$. En Python, $\\sqrt{x}$ s\'écrit'
    ' `sqrt(x)` (module `math`). Utilise une boucle `for`.',
    [],
    'ecart_type',
    'from math import sqrt\n\ndef ecart_type(M):\n    N = len(M)\n    m = sum(M) / N\n    v = 0\n'
    '    for x in M:\n        ...\n    return ...',
    ecart_type(),
    ['ecart_type([10])', 'ecart_type([7, 13])', 'ecart_type([9.5, 10, 11.25, 8])',
     'ecart_type([10.6, 9.4, 10.2, 9.8, 10.0])', 'ecart_type([11, 11, 9])'],
    [ecart_type(fin='sqrt(v / (N - 1)) if N > 1 else 0'),
     ecart_type(fin='v / N'),
     ecart_type('        v = v + x**2'),
     ecart_type('        v = v + abs(x - m)'),
     ecart_type(fin='sqrt(v) / N')],
    [ecart_type('        v += (m - x)**2', 'sqrt(v) / sqrt(N)'),
     'from math import sqrt\n\ndef ecart_type(M):\n    N = len(M)\n    t = 0\n    m = 0\n'
     '    for x in M:\n        m = m + x / N\n        t = t + x**2 / N\n    return sqrt(t - m**2)'],
    ['La boucle ajoute à `v` le carré de l\'écart de chaque moyenne à $\\overline{m}$ :'
     ' `v = v + (x - m)**2`.',
     'On divise par $N$, puis on prend la racine carrée : `return sqrt(v / N)`.'],
    'On divise par $N$, pas par $N - 1$.')


def proportion(test='abs(m - mu) <= k * s', fin='c / len(M)'):
    return ('def proportion(M, mu, s, k):\n    c = 0\n    for m in M:\n        if ' + test + ':\n'
            '            c = c + 1\n    return ' + fin)


V536_PROPORTION = variation(
    ECHANTILLONS + ' La liste `M` contient les $N$ moyennes obtenues, et `s` leur écart type.'
    ' La loi des grands nombres se voit sur la proportion de moyennes proches de $\\mu$.\n\n'
    'Écris la fonction `proportion(M, mu, s, k)` qui renvoie la proportion des moyennes $m$ de la'
    ' liste `M` telles que $|m - \\mu| \\leqslant k s$. ' + ABS + ' Utilise une boucle `for`.',
    [],
    'proportion',
    'def proportion(M, mu, s, k):\n    c = 0\n    for m in M:\n        ...\n    return ...',
    proportion(),
    ['proportion([10, 11, 9.25, 12.5], 10, 0.5, 2)', 'proportion([8, 10.5, 9, 13, 11.75], 10, 1, 1)',
     'proportion([9.5, 10.5, 10, 8.5, 11.5, 12], 10, 0.75, 2)', 'proportion([10], 10, 1, 1)',
     'proportion([7, 13, 7, 7], 10, 1.5, 2)'],
    [proportion('abs(m - mu) < k * s'),
     proportion('m - mu <= k * s'),
     proportion(fin='c'),
     proportion('abs(m - mu) <= s'),
     proportion('abs(m - mu) <= k / s')],
    [proportion('mu - k * s <= m <= mu + k * s'),
     'def proportion(M, mu, s, k):\n    c = 0\n    n = 0\n    for m in M:\n        n += 1\n'
     '        if not abs(m - mu) > k * s:\n            c += 1\n    return c / n'],
    ['On compte dans `c` les moyennes assez proches de $\\mu$ :'
     ' `if abs(m - mu) <= k * s:` puis `c = c + 1` (l\'égalité compte).',
     'La proportion est `c / len(M)`.'],
    'Une proportion est un effectif divisé par l\'effectif total.')


MODELES = [
    modele('01-galton', {'noeud': 'Probabilités > Loi binomiale > schéma de Bernoulli',
                         'point': 'TSPE-513'},
           'Programmer la planche de Galton en Python',
           'Écrire en Python les effectifs des cases, la loi de la case et une planche penchée',
           5, [V513_EFF, V513_LOI, V513_PENCHEE]),
    modele('02-surreservation', {'noeud': 'Probabilités > Loi binomiale > intervalle de fluctuation',
                                 'point': 'TSPE-514'},
           'Programmer le problème de la surréservation en Python',
           'Écrire en Python la fonction de répartition d\'une loi binomiale, un seuil et le nombre'
           ' de billets à vendre',
           4, [V514_F, V514_SEUIL, V514_BILLETS]),
    modele('03-echantillon', {'noeud': 'Probabilités > Sommes et concentration > échantillons',
                              'point': 'TSPE-515'},
           'Programmer la simulation d\'un échantillon en Python',
           'Écrire en Python un échantillon d\'une variable aléatoire, sa moyenne et la simulation'
           ' d\'une loi à trois valeurs',
           5, [V515_LISTE, V515_MOYENNE, V515_SIMULE]),
    modele('04-ecart', {'noeud': 'Probabilités > Sommes et concentration > Bienaymé-Tchebychev',
                        'point': 'TSPE-534'},
           'Programmer la probabilité d\'un écart à np en Python',
           'Écrire en Python la probabilité d\'un écart entre une variable binomiale et np, et sa'
           ' variance',
           4, [V534_ECART, V534_DELTA, V534_VAR]),
    modele('05-bienayme', {'noeud': 'Probabilités > Sommes et concentration > Bienaymé-Tchebychev',
                           'point': 'TSPE-624'},
           'Programmer la comparaison avec Bienaymé-Tchebychev en Python',
           'Écrire en Python une probabilité d\'écart et la majoration de Bienaymé-Tchebychev, et'
           ' la taille d\'échantillon qui suffit',
           5, [V624_COMPARER, V624_NMIN, V624_ECART]),
    modele('06-marche', {'noeud': 'Probabilités > Probabilités conditionnelles > épreuves'
                                  ' indépendantes successives',
                         'point': 'TSPE-535'},
           'Programmer une marche aléatoire en Python',
           'Écrire en Python le nombre de retours à l\'origine, la position maximale et le temps de'
           ' sortie d\'une marche aléatoire',
           6, [V535_RETOURS, V535_MAX, V535_SORTIE]),
    modele('07-moyennes', {'noeud': 'Probabilités > Sommes et concentration > loi des grands nombres',
                           'point': 'TSPE-536'},
           'Programmer les moyennes d\'échantillons et leur écart type en Python',
           'Écrire en Python les moyennes de N échantillons, leur écart type et la proportion de'
           ' moyennes proches de l\'espérance',
           3, [V536_MOYENNES, V536_ECART, V536_PROPORTION]),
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
