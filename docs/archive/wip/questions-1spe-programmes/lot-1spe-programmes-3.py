"""Écrit les 4 modèles du lot 3 « programmes Python à écrire : analyse » de la 1re spé
dans scripts/questions/1spe-programmes-3/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-1spe-programmes » (journal docs/archive/wip/questions-1spe-programmes-progress.md),
décisions D1 (tri) et D2 (forme, rangement, accès) de David (2026-11-29) : un modèle par point,
rangé sur le nœud du point ; énoncé en mots, début de fonction fourni (`depart:`), 3 variations ;
boucle exigée ; niveau au-dessus du modèle « lire un programme » du même point (relevé prod du
2026-11-30 : 279 → 5, 288 → 5, 298 → 2, 299 → 8).

| # | Point    | Titre                                                   | Niv. | Nœud                                        |
| 1 | 1SPE-279 | Écrire la liste des pentes des sécantes en Python       | 6    | Fonctions > Dérivation > taux de variation  |
| 2 | 1SPE-288 | Programmer la méthode de Newton en Python               | 6    | Fonctions > Dérivation > tangente           |
| 3 | 1SPE-298 | Programmer la méthode d'Euler pour l'exponentielle …    | 3    | Fonctions > Fonction exponentielle          |
| 4 | 1SPE-299 | Approcher e avec la suite (1 + 1/n)^n en Python         | 9    | Fonctions > Fonction exponentielle          |

Résultats décimaux : chaque bloc porte `tolérance: 1e-9` (§ 3 sexies du journal) ; la
vérification compare avec la même règle (écart absolu ou relatif ≤ 1e-9) et rejoue, en plus des
erreurs typiques (qui doivent rater), des VARIANTES JUSTES écrites autrement (qui doivent passer).

Pièges (lots 1 et 2) : jamais `i` ni `e` en variable du moteur ; `\\ldots`, pas `\\dots` ;
`{{…}}` collé tel quel dans le code (entiers seulement) ; `eval:` écrit la puissance `^`.

    python3 docs/archive/wip/questions-1spe-programmes/lot-1spe-programmes-3.py scripts/questions/1spe-programmes-3
"""
import itertools
import json
import os
import re
import signal
import sys

DOSSIER = sys.argv[1]
TOLERANCE = 1e-9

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


# ---------------------------------------------------------------------------
# 1. 1SPE-279 : coefficients directeurs des sécantes
# ---------------------------------------------------------------------------

F279_CARRE = 'def f(x):\n    return x**2 + {{c}} * x\n'

V279_LISTE = variation(
    'On note $f(x) = x^2 + {{c}}\\,x$. Pour un pas $h \\neq 0$, la sécante à la courbe de $f$'
    ' entre les points d\'abscisses $a$ et $a + h$ a pour coefficient directeur'
    ' $\\dfrac{f(a + h) - f(a)}{h}$.\n\n'
    'Écris la fonction `secantes(a, pas)` qui renvoie la liste de ces coefficients directeurs,'
    ' un pour chaque pas $h$ de la liste `pas`, dans l\'ordre. Utilise une boucle `for`.',
    [var('c', '1..5')],
    'secantes',
    F279_CARRE + '\ndef secantes(a, pas):\n    L = []\n    for h in pas:\n        ...\n    return L',
    F279_CARRE + '\ndef secantes(a, pas):\n    L = []\n    for h in pas:\n'
    '        L.append((f(a + h) - f(a)) / h)\n    return L',
    ['secantes(1, [1, 0.5, 0.1])', 'secantes(-2, [0.1, 0.01, 0.001])', 'secantes(3, [2])'],
    [F279_CARRE + '\ndef secantes(a, pas):\n    L = []\n    for h in pas:\n'
     '        L.append(f(a + h) - f(a))\n    return L',
     F279_CARRE + '\ndef secantes(a, pas):\n    L = []\n    for h in pas:\n'
     '        L.append((f(a + h) - f(h)) / h)\n    return L',
     F279_CARRE + '\ndef secantes(a, pas):\n    L = []\n    for h in pas:\n'
     '        L.append(f(a + h) - f(a) / h)\n    return L',
     F279_CARRE + '\ndef secantes(a, pas):\n    L = []\n    for h in pas:\n'
     '        L = [(f(a + h) - f(a)) / h]\n    return L'],
    [F279_CARRE + '\ndef secantes(a, pas):\n    L = []\n    for h in pas:\n'
     '        t = (a + h)**2 + {{c}} * (a + h) - a**2 - {{c}} * a\n        L.append(t / h)\n'
     '    return L',
     F279_CARRE + '\ndef secantes(a, pas):\n    L = []\n    for k in range(len(pas)):\n'
     '        L = L + [(f(a + pas[k]) - f(a)) / pas[k]]\n    return L'],
    ['Pour chaque pas `h` de la liste, on calcule le coefficient directeur'
     ' `(f(a + h) - f(a)) / h` et on l\'ajoute à la liste : `L.append(...)`.',
     'Les parenthèses comptent : sans elles, seul `f(a)` serait divisé par `h`.'],
    'Le coefficient directeur entre $(a\\,;f(a))$ et $(a+h\\,;f(a+h))$ est'
    ' $\\dfrac{f(a + h) - f(a)}{h}$ : traduis-le en Python, avec ses parenthèses.')

F279_CUBE = 'def f(x):\n    return x**3\n'

V279_PUISSANCES = variation(
    'On note $f(x) = x^3$. Écris la fonction `pentes(a, n)` qui renvoie la liste des coefficients'
    ' directeurs $\\dfrac{f(a + h) - f(a)}{h}$ des sécantes pour les pas'
    ' $h = 1$, $0{,}1$, $0{,}01$, $\\ldots$, $10^{-n}$ (soit $n + 1$ pas). Utilise une boucle `for`.',
    [],
    'pentes',
    F279_CUBE + '\ndef pentes(a, n):\n    L = []\n    for k in range(...):\n        h = ...\n'
    '        ...\n    return L',
    F279_CUBE + '\ndef pentes(a, n):\n    L = []\n    for k in range(n + 1):\n        h = 10**(-k)\n'
    '        L.append((f(a + h) - f(a)) / h)\n    return L',
    ['pentes(1, 0)', 'pentes(1, 3)', 'pentes(2, 4)', 'pentes(-1, 2)'],
    [F279_CUBE + '\ndef pentes(a, n):\n    L = []\n    for k in range(n):\n        h = 10**(-k)\n'
     '        L.append((f(a + h) - f(a)) / h)\n    return L',
     F279_CUBE + '\ndef pentes(a, n):\n    L = []\n    for k in range(n + 1):\n        h = 10**k\n'
     '        L.append((f(a + h) - f(a)) / h)\n    return L',
     F279_CUBE + '\ndef pentes(a, n):\n    L = []\n    for k in range(n + 1):\n        h = 0.1 * k\n'
     '        L.append((f(a + h) - f(a)) / h)\n    return L',
     F279_CUBE + '\ndef pentes(a, n):\n    L = []\n    for k in range(1, n + 2):\n'
     '        h = 10**(-k)\n        L.append((f(a + h) - f(a)) / h)\n    return L'],
    [F279_CUBE + '\ndef pentes(a, n):\n    L = []\n    h = 1\n    for k in range(n + 1):\n'
     '        L.append((f(a + h) - f(a)) / h)\n        h = h / 10\n    return L',
     F279_CUBE + '\ndef pentes(a, n):\n    L = []\n    for k in range(n + 1):\n        h = 0.1**k\n'
     '        L.append((f(a + h) - f(a)) / h)\n    return L'],
    ['Pour `k` de $0$ à $n$ (`range(n + 1)`, il y a $n + 1$ pas), le pas vaut $10^{-k}$ :'
     ' `h = 10**(-k)`. On ajoute `(f(a + h) - f(a)) / h` à la liste.',
     'On peut aussi partir de `h = 1` et diviser `h` par $10$ à chaque tour.'],
    'Le $k$-ième pas, en comptant à partir de $k = 0$, est $10^{-k}$ : en Python, `10**(-k)`.')

V279_MOITIES = variation(
    'On note $f(x) = x^2 + {{c}}\\,x$. Écris la fonction `pentes(a, n)` qui renvoie la liste des'
    ' $n$ coefficients directeurs $\\dfrac{f(a + h) - f(a)}{h}$ des sécantes obtenus en partant'
    ' de $h = 1$ et en divisant le pas par $2$ à chaque fois ($h = 1$, $0{,}5$, $0{,}25$,'
    ' $\\ldots$). Utilise une boucle `for`.',
    [var('c', '1..5')],
    'pentes',
    F279_CARRE + '\ndef pentes(a, n):\n    L = []\n    h = 1\n    for k in range(...):\n        ...\n'
    '    return L',
    F279_CARRE + '\ndef pentes(a, n):\n    L = []\n    h = 1\n    for k in range(n):\n'
    '        L.append((f(a + h) - f(a)) / h)\n        h = h / 2\n    return L',
    ['pentes(1, 1)', 'pentes(0, 4)', 'pentes(3, 6)', 'pentes(-2, 3)'],
    [F279_CARRE + '\ndef pentes(a, n):\n    L = []\n    h = 1\n    for k in range(n):\n'
     '        h = h / 2\n        L.append((f(a + h) - f(a)) / h)\n    return L',
     F279_CARRE + '\ndef pentes(a, n):\n    L = []\n    h = 1\n    for k in range(n):\n'
     '        L.append((f(a + h) - f(a)) / h)\n        h = h - 0.5\n    return L',
     F279_CARRE + '\ndef pentes(a, n):\n    L = []\n    h = 1\n    for k in range(n - 1):\n'
     '        L.append((f(a + h) - f(a)) / h)\n        h = h / 2\n    return L'],
    [F279_CARRE + '\ndef pentes(a, n):\n    L = []\n    for k in range(n):\n        h = 0.5**k\n'
     '        L.append((f(a + h) - f(a)) / h)\n    return L',
     F279_CARRE + '\ndef pentes(a, n):\n    L = []\n    h = 1\n    for k in range(n):\n'
     '        L.append((f(a + h) - f(a)) / h)\n        h = 0.5 * h\n    return L'],
    ['À chaque tour : on ajoute la pente pour le pas courant, puis on divise le pas par $2$'
     ' (`h = h / 2`). Le premier pas est $1$ : il faut l\'utiliser avant de le diviser.',
     'Il y a $n$ pentes : `range(n)`.'],
    'L\'ordre compte : la première pente se calcule avec $h = 1$.')

# ---------------------------------------------------------------------------
# 2. 1SPE-288 : méthode de Newton
# ---------------------------------------------------------------------------

F288_CARRE = 'def f(x):\n    return x**2 - {{c}}\n\ndef fp(x):\n    return 2 * x\n'

V288_ITERATIONS = variation(
    'On cherche une valeur approchée de $\\sqrt{ {{c}} }$, solution positive de $f(x) = 0$ avec'
    ' $f(x) = x^2 - {{c}}$. La méthode de Newton part d\'une valeur $x$ et la remplace $n$ fois'
    ' par $x - \\dfrac{f(x)}{f\'(x)}$. Dans le programme, `fp` est la fonction dérivée $f\'$.\n\n'
    'Écris la fonction `newton(x, n)` qui renvoie la valeur obtenue après $n$ étapes. Utilise une'
    ' boucle `for`.',
    [var('c', '2|3|5|7|10')],
    'newton',
    F288_CARRE + '\ndef newton(x, n):\n    for k in range(...):\n        ...\n    return x',
    F288_CARRE + '\ndef newton(x, n):\n    for k in range(n):\n        x = x - f(x) / fp(x)\n'
    '    return x',
    ['newton(1, 1)', 'newton(2, 3)', 'newton(1, 6)', 'newton(5, 4)'],
    [F288_CARRE + '\ndef newton(x, n):\n    for k in range(n):\n        x = x + f(x) / fp(x)\n'
     '    return x',
     F288_CARRE + '\ndef newton(x, n):\n    for k in range(n):\n        x = x - fp(x) / f(x)\n'
     '    return x',
     F288_CARRE + '\ndef newton(x, n):\n    for k in range(n):\n        x = x - f(x) / fp(x)\n'
     '        return x',
     F288_CARRE + '\ndef newton(x, n):\n    for k in range(n):\n        y = x - f(x) / fp(x)\n'
     '    return x'],
    [F288_CARRE + '\ndef newton(x, n):\n    for k in range(n):\n        x = (x + {{c}} / x) / 2\n'
     '    return x',
     F288_CARRE + '\ndef newton(x, n):\n    for k in range(n):\n'
     '        x = x - (x**2 - {{c}}) / (2 * x)\n    return x'],
    ['Chaque étape remplace `x` par `x - f(x) / fp(x)` : on l\'écrit dans la boucle, qui tourne'
     ' `n` fois (`range(n)`). Le `return` est après la boucle, sans retrait.',
     'Pour $f(x) = x^2 - {{c}}$, cela revient à $x \\leftarrow \\dfrac{1}{2}\\left(x +'
     ' \\dfrac{ {{c}} }{x}\\right)$.'],
    'La tangente au point d\'abscisse $x$ coupe l\'axe des abscisses en $x - \\dfrac{f(x)}{f\'(x)}$.')

F288_CUBE_DEPART = 'def f(x):\n    return x**3 - {{c}}\n\ndef fp(x):\n    return ...\n'
F288_CUBE = 'def f(x):\n    return x**3 - {{c}}\n\ndef fp(x):\n    return 3 * x**2\n'


def f288_cube(derivee):
    return 'def f(x):\n    return x**3 - {{c}}\n\ndef fp(x):\n    return ' + derivee + '\n'


V288_DERIVEE = variation(
    'On cherche une valeur approchée de la racine cubique de ${{c}}$, solution de $f(x) = 0$ avec'
    ' $f(x) = x^3 - {{c}}$, par la méthode de Newton : partant de $x$, on remplace $n$ fois $x$ par'
    ' $x - \\dfrac{f(x)}{f\'(x)}$.\n\n'
    'Complète la fonction `fp`, dérivée de $f$, puis écris la fonction `newton(x, n)` qui renvoie'
    ' la valeur obtenue après $n$ étapes. Utilise une boucle `for`.',
    [var('c', '2|3|5|10|20')],
    'newton',
    F288_CUBE_DEPART + '\ndef newton(x, n):\n    for k in range(...):\n        ...\n    return x',
    F288_CUBE + '\ndef newton(x, n):\n    for k in range(n):\n        x = x - f(x) / fp(x)\n'
    '    return x',
    ['newton(1, 1)', 'newton(2, 2)', 'newton(2, 8)', 'newton(3, 5)'],
    [f288_cube('3 * x') + '\ndef newton(x, n):\n    for k in range(n):\n'
     '        x = x - f(x) / fp(x)\n    return x',
     f288_cube('3 * x**3') + '\ndef newton(x, n):\n    for k in range(n):\n'
     '        x = x - f(x) / fp(x)\n    return x',
     f288_cube('x**2') + '\ndef newton(x, n):\n    for k in range(n):\n'
     '        x = x - f(x) / fp(x)\n    return x',
     F288_CUBE + '\ndef newton(x, n):\n    for k in range(n):\n        x = f(x) / fp(x)\n'
     '    return x'],
    [f288_cube('3 * x * x') + '\ndef newton(x, n):\n    for k in range(n):\n'
     '        x = x - f(x) / fp(x)\n    return x',
     F288_CUBE + '\ndef newton(x, n):\n    for k in range(n):\n'
     '        x = (2 * x**3 + {{c}}) / (3 * x**2)\n    return x'],
    ['La dérivée de $x^3 - {{c}}$ est $3x^2$ : `return 3 * x**2`.',
     'Chaque étape remplace `x` par `x - f(x) / fp(x)`, `n` fois : `range(n)`.'],
    'La dérivée de $x^3$ est $3x^2$ ; en Python, $x^2$ s\'écrit `x**2`.')

V288_ARRET = variation(
    'Méthode de Newton pour $f(x) = x^2 - {{c}}$ (où `fp` est la dérivée) : partant de $x$, on'
    ' remplace $x$ par $x - \\dfrac{f(x)}{f\'(x)}$ tant que $|f(x)| \\geqslant$ `eps`.\n\n'
    'Écris la fonction `racine(x, eps)` qui renvoie la première valeur de $x$ telle que'
    ' $|f(x)| <$ `eps` (en Python, $|y|$ s\'écrit `abs(y)`). Utilise une boucle `while`.',
    [var('c', '2|3|5|7|10')],
    'racine',
    F288_CARRE + '\ndef racine(x, eps):\n    while ...:\n        ...\n    return x',
    F288_CARRE + '\ndef racine(x, eps):\n    while abs(f(x)) >= eps:\n'
    '        x = x - f(x) / fp(x)\n    return x',
    ['racine(1, 0.5)', 'racine(3, 0.01)', 'racine(1, 0.000001)', 'racine(4, 100)'],
    [F288_CARRE + '\ndef racine(x, eps):\n    while abs(f(x)) < eps:\n'
     '        x = x - f(x) / fp(x)\n    return x',
     F288_CARRE + '\ndef racine(x, eps):\n    while f(x) >= eps:\n'
     '        x = x - f(x) / fp(x)\n    return x',
     F288_CARRE + '\ndef racine(x, eps):\n    x = x - f(x) / fp(x)\n'
     '    while abs(f(x)) >= eps:\n        x = x - f(x) / fp(x)\n    return x'],
    [F288_CARRE + '\ndef racine(x, eps):\n    while abs(x**2 - {{c}}) >= eps:\n'
     '        x = (x + {{c}} / x) / 2\n    return x',
     F288_CARRE + '\ndef racine(x, eps):\n    while not abs(f(x)) < eps:\n'
     '        x = x - f(x) / fp(x)\n    return x'],
    ['La boucle tourne tant que la précision n\'est pas atteinte : `while abs(f(x)) >= eps`.'
     ' Si $|f(x)|$ est déjà plus petit que `eps` au départ, on renvoie `x` sans rien changer.',
     'Avec `f(x)` sans `abs`, une valeur trop petite (où $f(x) < 0$) arrêterait la boucle.'],
    'La boucle `while` continue tant que la condition d\'arrêt est fausse : le contraire de'
    ' $|f(x)| <$ `eps`.',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 3. 1SPE-298 : méthode d'Euler pour l'exponentielle
# ---------------------------------------------------------------------------

V298_VALEUR = variation(
    'La fonction exponentielle vérifie $\\exp\' = \\exp$ et $\\exp(0) = 1$ ; pour $h$ petit,'
    ' $\\exp(x + h) \\approx \\exp(x) + h\\,\\exp(x)$. La méthode d\'Euler part de $y = 1$ (en'
    ' $x = 0$) et remplace $n$ fois $y$ par $y + h\\,y$.\n\n'
    'Écris la fonction `euler(h, n)` qui renvoie la valeur de $y$ obtenue, valeur approchée de'
    ' $\\exp(n h)$. Utilise une boucle `for`.',
    [],
    'euler',
    'def euler(h, n):\n    y = 1\n    for k in range(...):\n        ...\n    return y',
    'def euler(h, n):\n    y = 1\n    for k in range(n):\n        y = y + h * y\n    return y',
    ['euler(0.5, 1)', 'euler(0.1, 10)', 'euler(0.01, 100)', 'euler(-0.2, 5)'],
    ['def euler(h, n):\n    y = 1\n    for k in range(n):\n        y = y + h\n    return y',
     'def euler(h, n):\n    y = 1\n    for k in range(n):\n        y = h * y\n    return y',
     'def euler(h, n):\n    y = 1\n    for k in range(n + 1):\n        y = y + h * y\n    return y',
     'def euler(h, n):\n    y = 0\n    for k in range(n):\n        y = y + h * y\n    return y'],
    ['def euler(h, n):\n    y = 1\n    for k in range(n):\n        y = y * (1 + h)\n    return y',
     'def euler(h, n):\n    x = 0\n    y = 1\n    for k in range(n):\n        y = y + h * y\n'
     '        x = x + h\n    return y'],
    ['On part de `y = 1`, c\'est $\\exp(0)$. Chaque étape avance de $h$ :'
     ' $\\exp(x + h) \\approx y + h\\,y$, d\'où `y = y + h * y`, répété `n` fois.',
     '`y + h * y` revient à multiplier `y` par $1 + h$.'],
    'Comme $\\exp\' = \\exp$, la pente en $x$ vaut $y$ lui-même : $y$ augmente de $h \\times y$.')

V298_LISTE = variation(
    'Méthode d\'Euler pour l\'exponentielle : on part de $y_0 = 1$ et $y_{k+1} = y_k + h\\,y_k$,'
    ' où $y_k$ est une valeur approchée de $\\exp(k h)$.\n\n'
    'Écris la fonction `euler(h, n)` qui renvoie la liste $[y_0, y_1, \\ldots, y_n]$. Utilise une'
    ' boucle `for` et `append`.',
    [],
    'euler',
    'def euler(h, n):\n    y = 1\n    L = [y]\n    for k in range(...):\n        ...\n    return L',
    'def euler(h, n):\n    y = 1\n    L = [y]\n    for k in range(n):\n        y = y + h * y\n'
    '        L.append(y)\n    return L',
    ['euler(0.5, 0)', 'euler(0.5, 3)', 'euler(0.1, 10)', 'euler(-0.25, 4)'],
    ['def euler(h, n):\n    y = 1\n    L = [y]\n    for k in range(n):\n        L.append(y)\n'
     '        y = y + h * y\n    return L',
     'def euler(h, n):\n    y = 1\n    L = []\n    for k in range(n):\n        y = y + h * y\n'
     '        L.append(y)\n    return L',
     'def euler(h, n):\n    y = 1\n    L = [y]\n    for k in range(n):\n        y = y + h\n'
     '        L.append(y)\n    return L'],
    ['def euler(h, n):\n    L = [1]\n    for k in range(n):\n'
     '        L.append(L[len(L) - 1] * (1 + h))\n    return L',
     'def euler(h, n):\n    y = 1\n    L = [y]\n    for k in range(n):\n        y = (1 + h) * y\n'
     '        L = L + [y]\n    return L'],
    ['La liste contient déjà $y_0 = 1$. À chaque tour, on calcule le terme suivant'
     ' (`y = y + h * y`) puis on l\'ajoute (`L.append(y)`) : $n$ tours pour finir à $y_n$.'],
    'Calcule le nouveau `y` avant de l\'ajouter : la liste commence déjà par $y_0$.')

V298_APPROCHE = variation(
    'Pour approcher $\\exp(x)$ par la méthode d\'Euler en $n$ étapes, on prend le pas'
    ' $h = \\dfrac{x}{n}$, on part de $y = 1$ et on remplace $n$ fois $y$ par $y + h\\,y$.\n\n'
    'Écris la fonction `approche(x, n)` qui renvoie la valeur de $y$ obtenue. Utilise une boucle'
    ' `for`.',
    [],
    'approche',
    'def approche(x, n):\n    h = ...\n    y = 1\n    for k in range(...):\n        ...\n    return y',
    'def approche(x, n):\n    h = x / n\n    y = 1\n    for k in range(n):\n        y = y + h * y\n'
    '    return y',
    ['approche(1, 1)', 'approche(1, 10)', 'approche(2, 4)', 'approche(-1, 1000)'],
    ['def approche(x, n):\n    h = 1 / n\n    y = 1\n    for k in range(n):\n        y = y + h * y\n'
     '    return y',
     'def approche(x, n):\n    h = n / x\n    y = 1\n    for k in range(n):\n        y = y + h * y\n'
     '    return y',
     'def approche(x, n):\n    h = x / n\n    y = 1\n    for k in range(n):\n        y = y + h * x\n'
     '    return y'],
    ['def approche(x, n):\n    y = 1\n    for k in range(n):\n        y = y * (1 + x / n)\n'
     '    return y',
     'def approche(x, n):\n    h = x / n\n    y = 1\n    t = 0\n    for k in range(n):\n'
     '        y = y + h * y\n        t = t + h\n    return y'],
    ['Pour aller de $0$ à $x$ en $n$ pas égaux, le pas vaut $h = \\dfrac{x}{n}$ : `h = x / n`.',
     'Puis $n$ étapes d\'Euler : `y = y + h * y`.'],
    'Combien mesure chacun des $n$ pas pour aller de $0$ à $x$ ?')

# ---------------------------------------------------------------------------
# 4. 1SPE-299 : valeur approchée de e par (1 + 1/n)^n
# ---------------------------------------------------------------------------

V299_TERME = variation(
    'La suite $u_n = \\left(1 + \\dfrac{1}{n}\\right)^n$ (pour $n \\geqslant 1$) donne des valeurs'
    ' approchées du nombre $\\mathrm{e}$.\n\n'
    'Écris la fonction `u(n)` qui calcule $u_n$ SANS l\'opérateur `**` : en multipliant $n$ fois'
    ' par $1 + \\dfrac{1}{n}$. Utilise une boucle `for`.',
    [],
    'u',
    'def u(n):\n    p = ...\n    for k in range(...):\n        ...\n    return p',
    'def u(n):\n    p = 1\n    for k in range(n):\n        p = p * (1 + 1 / n)\n    return p',
    ['u(1)', 'u(2)', 'u(10)', 'u(1000)'],
    ['def u(n):\n    p = 1\n    for k in range(n):\n        p = p * (1 + 1 / k)\n    return p',
     'def u(n):\n    p = 1\n    for k in range(n):\n        p = p * 1 + 1 / n\n    return p',
     'def u(n):\n    p = 1\n    for k in range(n + 1):\n        p = p * (1 + 1 / n)\n    return p',
     'def u(n):\n    p = 0\n    for k in range(n):\n        p = p * (1 + 1 / n)\n    return p'],
    ['def u(n):\n    q = 1 + 1 / n\n    p = 1\n    for k in range(n):\n        p = q * p\n'
     '    return p',
     'def u(n):\n    p = 1\n    for k in range(1, n + 1):\n        p = p * ((n + 1) / n)\n'
     '    return p'],
    ['On part de `p = 1` et on multiplie `n` fois par $1 + \\dfrac{1}{n}$ :'
     ' `p = p * (1 + 1 / n)`. Le facteur ne change pas d\'un tour à l\'autre : c\'est `n`, pas'
     ' `k`, qui y figure.',
     'Les parenthèses comptent : `p * 1 + 1 / n` ajoute $\\dfrac{1}{n}$ au lieu de multiplier.'],
    'Une puissance $n$-ième, c\'est $n$ multiplications par le même nombre.')

V299_SEUIL = variation(
    'La suite $u_n = \\left(1 + \\dfrac{1}{n}\\right)^n$ est croissante et tend vers'
    ' $\\mathrm{e} \\approx 2{,}718$ ; le programme importe la valeur de $\\mathrm{e}$ (`e`).\n\n'
    'Écris la fonction `rang(eps)` qui renvoie le plus petit entier $n \\geqslant 1$ tel que'
    ' $\\mathrm{e} - u_n <$ `eps`. Utilise une boucle `while`.',
    [],
    'rang',
    'from math import e\n\ndef rang(eps):\n    n = 1\n    while ...:\n        ...\n    return n',
    'from math import e\n\ndef rang(eps):\n    n = 1\n    while e - (1 + 1 / n)**n >= eps:\n'
    '        n = n + 1\n    return n',
    ['rang(1)', 'rang(0.5)', 'rang(0.1)', 'rang(0.01)', 'rang(0.001)'],
    ['from math import e\n\ndef rang(eps):\n    n = 1\n    while e - (1 + 1 / n)**n < eps:\n'
     '        n = n + 1\n    return n',
     'from math import e\n\ndef rang(eps):\n    n = 1\n    while (1 + 1 / n)**n >= eps:\n'
     '        n = n + 1\n    return n',
     'from math import e\n\ndef rang(eps):\n    n = 1\n    while e - (1 + 1 / n)**n >= eps:\n'
     '        n = n + 1\n    return n - 1',
     'from math import e\n\ndef rang(eps):\n    n = 1\n    while e - (1 + n)**(1 / n) >= eps:\n'
     '        n = n + 1\n    return n'],
    ['from math import e\n\ndef rang(eps):\n    n = 1\n    u = 2\n    while e - u >= eps:\n'
     '        n = n + 1\n        u = (1 + 1 / n)**n\n    return n',
     'from math import exp\n\ndef rang(eps):\n    n = 1\n    while exp(1) - (1 + 1 / n)**n >= eps:\n'
     '        n = n + 1\n    return n'],
    ['Tant que l\'écart $\\mathrm{e} - u_n$ est au moins `eps`, on passe au rang suivant :'
     ' `while e - (1 + 1 / n)**n >= eps: n = n + 1`. La boucle s\'arrête au premier $n$ où'
     ' l\'écart passe sous `eps`.',
     'Comme $u_n < \\mathrm{e}$, l\'écart $\\mathrm{e} - u_n$ est positif : pas besoin de `abs`.'],
    'La boucle tourne tant que la précision n\'est PAS atteinte.')

V299_LISTE = variation(
    'La suite $u_n = \\left(1 + \\dfrac{1}{n}\\right)^n$ donne des valeurs approchées de'
    ' $\\mathrm{e}$.\n\n'
    'Écris la fonction `approximations(p)` qui renvoie la liste'
    ' $[u_1, u_{10}, u_{100}, \\ldots, u_{10^p}]$ ($p + 1$ termes). Utilise une boucle `for`.',
    [],
    'approximations',
    'def approximations(p):\n    L = []\n    for k in range(...):\n        n = ...\n        ...\n'
    '    return L',
    'def approximations(p):\n    L = []\n    for k in range(p + 1):\n        n = 10**k\n'
    '        L.append((1 + 1 / n)**n)\n    return L',
    ['approximations(0)', 'approximations(2)', 'approximations(5)'],
    ['def approximations(p):\n    L = []\n    for k in range(p):\n        n = 10**k\n'
     '        L.append((1 + 1 / n)**n)\n    return L',
     'def approximations(p):\n    L = []\n    for k in range(1, p + 1):\n        n = 10 * k\n'
     '        L.append((1 + 1 / n)**n)\n    return L',
     'def approximations(p):\n    L = []\n    for k in range(p + 1):\n        n = 10**k\n'
     '        L.append(1 + (1 / n)**n)\n    return L'],
    ['def approximations(p):\n    L = []\n    n = 1\n    for k in range(p + 1):\n'
     '        L.append((1 + 1 / n)**n)\n        n = 10 * n\n    return L',
     'def approximations(p):\n    L = []\n    for k in range(p + 1):\n'
     '        L.append((1 + 10**(-k))**(10**k))\n    return L'],
    ['Pour `k` de $0$ à $p$ (`range(p + 1)`), le rang vaut $n = 10^k$ : `n = 10**k`. On ajoute'
     ' $u_n$ : `(1 + 1 / n)**n`, avec ses parenthèses.'],
    'Les rangs $1, 10, 100, \\ldots$ sont les puissances $10^k$ pour $k = 0, 1, \\ldots, p$.')

MODELES = [
    modele('01-secantes', {'noeud': 'Fonctions > Dérivation > taux de variation',
                           'point': '1SPE-279'},
           'Écrire la liste des pentes des sécantes en Python',
           'Écrire en Python la liste des coefficients directeurs des sécantes pour une liste de'
           ' pas, pour les pas 1, 0,1, 0,01…, ou pour un pas divisé par 2',
           6, [V279_LISTE, V279_PUISSANCES, V279_MOITIES]),
    modele('02-newton', {'noeud': 'Fonctions > Dérivation > tangente', 'point': '1SPE-288'},
           'Programmer la méthode de Newton en Python',
           'Écrire en Python la méthode de Newton : n étapes, dérivée à écrire, arrêt quand'
           ' |f(x)| est assez petit',
           6, [V288_ITERATIONS, V288_DERIVEE, V288_ARRET]),
    modele('03-euler-exponentielle', {'noeud': 'Fonctions > Fonction exponentielle',
                                      'point': '1SPE-298'},
           'Programmer la méthode d\'Euler pour l\'exponentielle en Python',
           'Écrire en Python la méthode d\'Euler pour l\'exponentielle : valeur après n pas,'
           ' liste des valeurs, approximation de exp(x) en n pas',
           3, [V298_VALEUR, V298_LISTE, V298_APPROCHE]),
    modele('04-approcher-e', {'noeud': 'Fonctions > Fonction exponentielle', 'point': '1SPE-299'},
           'Approcher e avec la suite (1 + 1/n)^n en Python',
           'Écrire en Python le terme (1 + 1/n)^n par des multiplications, le premier rang où il'
           ' approche e à eps près, la liste des termes de rang 1, 10, 100…',
           9, [V299_TERME, V299_SEUIL, V299_LISTE]),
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


def resultats(code, fonction, essais):
    ns = {}
    try:
        exec(code, ns)
        f = ns[fonction]
    except Exception as erreur:  # le code ne se charge pas : tout essai rate
        return [('erreur', repr(erreur))] * len(essais)
    out = []
    for essai in essais:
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
            for juste in c['justes']:
                obtenu = resultats(resoudre(juste, t), c['fonction'], essais)
                rates = [essais[k] for k, (a, b) in enumerate(zip(obtenu, attendu)) if not egaux(a, b)]
                if rates:
                    problemes.append(f'{nom} v{vi} {t} : variante juste refusée sur {rates} :\n'
                                     f'{resoudre(juste, t)}')
            if c['exiger'] == 'boucle' and not re.search(r'\b(for|while)\b', c['solution']):
                problemes.append(f'{nom} v{vi} : solution sans boucle')
        print(f'  {nom} v{vi} : {n} tirage(s), {len(c["erreurs"])} erreur(s) typique(s),'
              f' {len(c["justes"])} variante(s) juste(s)')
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
