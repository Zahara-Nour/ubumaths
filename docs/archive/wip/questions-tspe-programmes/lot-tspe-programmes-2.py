"""Écrit les 5 modèles du lot 2 « programmes Python à écrire : approximations » de la Tle spé
dans scripts/questions/tspe-programmes-2/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-tspe-programmes » (journal docs/archive/wip/questions-tspe-programmes-progress.md),
décisions D1 (tri) et D2 (forme, rangement, accès) de David (2026-12-01) : un modèle par point,
rangé sur le nœud du point ; énoncé en mots, début de fonction fourni (`depart:`), 3 variations ;
boucle exigée ; niveau au-dessus du modèle « lire un programme » du même point (relevé prod du
2026-12-01 : 392 → 2, 393 → 4, 433 → 4, 434 → 5, 592 → 6). 392 : modèle neuf de Tle (suite
convergente, écart à la limite), le seuil de 1re n'est pas tagué (Q4).

| # | Point    | Titre                                                          | Niv. | Nœud                                                 |
| 1 | TSPE-392 | Programmer un seuil pour une suite convergente en Python       | 3    | Suites > Modèles d'évolution > seuil                 |
| 2 | TSPE-393 | Calculer des valeurs approchées de e, du nombre d'or, de ln 2… | 5    | Suites > Limites de suites                           |
| 3 | TSPE-433 | Programmer la méthode de dichotomie en Python                  | 5    | Fonctions > Continuité > encadrement d'une solution  |
| 4 | TSPE-434 | Programmer la méthode de Newton avec un test d'arrêt en Python | 6    | Fonctions > Continuité > encadrement d'une solution  |
| 5 | TSPE-592 | Programmer la méthode de la sécante en Python                  | 7    | Fonctions > Continuité > encadrement d'une solution  |

Résultats décimaux : chaque bloc porte `tolérance: 1e-9` (comme le lot 3 de la 1re spé) ; la
vérification compare avec la même règle (écart absolu ou relatif ≤ 1e-9). Les seuils `eps` des
essais ne sont jamais dyadiques (0,1, 0,001…) : une longueur d'intervalle ou un écart ne tombe
jamais pile sur `eps`, `>` et `>=` donnent le même résultat. Les fonctions de la dichotomie ont
une solution irrationnelle : `f(m)` n'est jamais nul.

Pièges (lots précédents) : jamais `i` ni `e` en variable du moteur ; `\\ldots`, pas `\\dots` ;
`{{…}}` collé tel quel dans le code (entiers seulement) ; `exiger: boucle` refuse une liste en
compréhension seule ; un départ `while ...:` boucle sans fin (2 s par essai) : lancer en fond.

    python3 docs/archive/wip/questions-tspe-programmes/lot-tspe-programmes-2.py scripts/questions/tspe-programmes-2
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
GRAINE_CASE = 0  # judge-python-case.ts : `seed: 0` (aucun hasard dans ce lot)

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

# ---------------------------------------------------------------------------
# 1. TSPE-392 : seuil d'une suite convergente
# ---------------------------------------------------------------------------

def seuil_ag(condition, corps='        u = 0.5 * u + 3\n        n = n + 1', fin='    return n'):
    return ('def seuil(p):\n    n = 0\n    u = {{u}}\n    while ' + condition + ':\n' + corps
            + '\n' + fin)


V392_AG = variation(
    'La suite $(u_n)$ est définie par $u_0 = {{u}}$ et, pour tout entier naturel $n$,'
    ' $u_{n+1} = 0{,}5\\,u_n + 3$. Elle converge vers $6$.\n\n'
    'Écris la fonction `seuil(p)` qui renvoie le premier rang $n$ tel que'
    ' $|u_n - 6| < 10^{-p}$. ' + ABS + ' $10^{-p}$ s\'écrit `10**(-p)`. Utilise une boucle'
    ' `while`.',
    [var('u', '0|1|2|3|4')],
    'seuil',
    'def seuil(p):\n    n = 0\n    u = {{u}}\n    while ...:\n        ...\n    return n',
    seuil_ag('abs(u - 6) >= 10**(-p)'),
    ['seuil(0)', 'seuil(1)', 'seuil(3)', 'seuil(8)'],
    [seuil_ag('abs(u - 6) < 10**(-p)'),
     seuil_ag('u - 6 >= 10**(-p)'),
     seuil_ag('abs(u - 6) >= 10**(-p)', fin='    return u'),
     seuil_ag('abs(u - 6) >= 10**(-p)', corps='        u = 0.5 * u + 3\n    n = n + 1')],
    [seuil_ag('6 - u >= 10**(-p)'),
     seuil_ag('not abs(u - 6) < 1 / 10**p')],
    ['La boucle tourne tant que l\'écart à la limite n\'est pas assez petit :'
     ' `while abs(u - 6) >= 10**(-p)`. À chaque tour, on calcule le terme suivant'
     ' (`u = 0.5 * u + 3`) et on augmente le rang (`n = n + 1`).',
     'Quand la boucle s\'arrête, $|u_n - 6| < 10^{-p}$ pour la première fois : on renvoie `n`.'],
    'La condition du `while` est le contraire de la condition d\'arrêt $|u_n - 6| < 10^{-p}$.')


def seuil_rac(condition, corps='        u = sqrt(u + 2)\n        n = n + 1', fin='    return n'):
    return ('from math import sqrt\n\ndef seuil(eps):\n    n = 0\n    u = {{u}}\n    while '
            + condition + ':\n' + corps + '\n' + fin)


V392_RACINE = variation(
    'La suite $(u_n)$ est définie par $u_0 = {{u}}$ et, pour tout entier naturel $n$,'
    ' $u_{n+1} = \\sqrt{u_n + 2}$. Elle converge vers $2$.\n\n'
    'Écris la fonction `seuil(eps)` qui renvoie le premier rang $n$ tel que'
    ' $|u_n - 2| <$ `eps`. ' + ABS + ' Utilise une boucle `while`.',
    [var('u', '-2|-1|0|1')],
    'seuil',
    'from math import sqrt\n\ndef seuil(eps):\n    n = 0\n    u = {{u}}\n    while ...:\n'
    '        ...\n    return n',
    seuil_rac('abs(u - 2) >= eps'),
    ['seuil(0.5)', 'seuil(0.01)', 'seuil(0.000001)', 'seuil(0.0000000001)'],
    [seuil_rac('abs(u - 2) < eps'),
     seuil_rac('u - 2 >= eps'),
     seuil_rac('abs(u - 2) >= eps', fin='    return u'),
     seuil_rac('abs(u - 2) >= eps', corps='        u = sqrt(u + 2)\n    n = n + 1')],
    [seuil_rac('2 - u >= eps'),
     seuil_rac('abs(u - 2) >= eps', corps='        n = n + 1\n        u = (u + 2) ** 0.5')],
    ['On répète le calcul du terme suivant, `u = sqrt(u + 2)`, et on augmente le rang, tant que'
     ' `abs(u - 2) >= eps`.',
     'La boucle s\'arrête au premier rang où $|u_n - 2| <$ `eps` : on renvoie `n`.'],
    'Écris d\'abord la condition d\'arrêt $|u_n - 2| <$ `eps`, puis son contraire pour le'
    ' `while`.')


def seuil_geo(condition, corps='        n = n + 1\n        t = t / {{d}}\n        s = s + t'):
    return ('def seuil(p):\n    l = {{d}} / {{dm}}\n    n = 0\n    t = 1\n    s = 1\n'
            '    while ' + condition + ':\n' + corps + '\n    return n')


V392_GEO = variation(
    'Pour tout entier naturel $n$, on pose'
    ' $S_n = 1 + \\dfrac{1}{ {{d}} } + \\left(\\dfrac{1}{ {{d}} }\\right)^2 + \\ldots +'
    ' \\left(\\dfrac{1}{ {{d}} }\\right)^n$. La suite $(S_n)$ est croissante et converge vers'
    ' $\\ell = \\dfrac{ {{d}} }{ {{dm}} }$.\n\n'
    'Complète la fonction `seuil(p)` pour qu\'elle renvoie le premier rang $n$ tel que'
    ' $\\ell - S_n < 10^{-p}$. Dans le programme, `t` est le dernier terme ajouté'
    ' $\\left(\\dfrac{1}{ {{d}} }\\right)^n$ et `s` la somme $S_n$. Utilise une boucle `while`.',
    [var('d', '3|4|5|6|10'), var('dm', 'eval:d-1')],
    'seuil',
    'def seuil(p):\n    l = {{d}} / {{dm}}\n    n = 0\n    t = 1\n    s = 1\n    while ...:\n'
    '        ...\n    return n',
    seuil_geo('l - s >= 10**(-p)'),
    ['seuil(0)', 'seuil(1)', 'seuil(3)', 'seuil(6)'],
    [seuil_geo('l - s < 10**(-p)'),
     seuil_geo('l - s >= 10**(-p)', '        n = n + 1\n        t = t * {{d}}\n        s = s + t'),
     seuil_geo('l - s >= 10**(-p)', '        n = n + 1\n        s = s + t\n        t = t / {{d}}'),
     seuil_geo('l - s >= 10**(-p)', '        t = t / {{d}}\n        s = s + t')],
    [seuil_geo('abs(l - s) >= 10**(-p)'),
     seuil_geo('l - s >= 10**(-p)', '        n = n + 1\n        s = s + (1 / {{d}}) ** n')],
    ['À chaque tour, on passe au rang suivant (`n = n + 1`), on calcule le nouveau terme'
     ' (`t = t / {{d}}`) et on l\'ajoute à la somme (`s = s + t`).',
     'La boucle tourne tant que `l - s >= 10**(-p)` ; $S_n$ reste sous $\\ell$ car la suite est'
     ' croissante, donc la valeur absolue n\'est pas nécessaire.'],
    'Pour passer de $\\left(\\dfrac{1}{ {{d}} }\\right)^n$ au terme suivant, on divise par'
    ' ${{d}}$.')

# ---------------------------------------------------------------------------
# 2. TSPE-393 : valeurs approchées de e, du nombre d'or, de ln 2
# ---------------------------------------------------------------------------

def somme_e(bornes='range(1, n + 1)', corps='        t = t / k\n        s = s + t', fin='s'):
    return ('def approx_e(n):\n    s = 1\n    t = 1\n    for k in ' + bornes + ':\n' + corps
            + '\n    return ' + fin)


V393_E = variation(
    'Le nombre $\\text{e}$ est la limite de la suite'
    ' $S_n = \\dfrac{1}{0!} + \\dfrac{1}{1!} + \\dfrac{1}{2!} + \\ldots + \\dfrac{1}{n!}$.\n\n'
    'Écris la fonction `approx_e(n)` qui renvoie $S_n$. Pour ne pas recalculer chaque'
    ' factorielle, la variable `t` contient le dernier terme ajouté : on passe de'
    ' $\\dfrac{1}{(k-1)!}$ à $\\dfrac{1}{k!}$ en divisant par $k$. Utilise une boucle `for`.',
    [],
    'approx_e',
    'def approx_e(n):\n    s = 1\n    t = 1\n    for k in range(...):\n        ...\n    return s',
    somme_e(),
    ['approx_e(0)', 'approx_e(1)', 'approx_e(4)', 'approx_e(15)'],
    [somme_e('range(1, n)'),
     somme_e('range(n)'),
     somme_e(corps='        t = t * k\n        s = s + t'),
     somme_e(corps='        s = s + t\n        t = t / k'),
     somme_e(fin='t')],
    ['from math import factorial\n\ndef approx_e(n):\n    s = 0\n    for k in range(n + 1):\n'
     '        s = s + 1 / factorial(k)\n    return s',
     'def approx_e(n):\n    s = 1\n    t = 1\n    k = 1\n    while k <= n:\n        t = t / k\n'
     '        s = s + t\n        k = k + 1\n    return s'],
    ['`k` va de $1$ à $n$ : `range(1, n + 1)`. À chaque tour, `t = t / k` donne $\\dfrac{1}{k!}$,'
     ' qu\'on ajoute à la somme : `s = s + t`.',
     'Le terme $\\dfrac{1}{0!} = 1$ est déjà dans `s` au départ.'],
    '$\\dfrac{1}{k!} = \\dfrac{1}{(k-1)!} \\times \\dfrac{1}{k}$.')


def phi(bornes='range(n)', calcul='u = 1 + 1 / u'):
    return 'def phi(n):\n    u = 1\n    for k in ' + bornes + ':\n        ' + calcul + '\n    return u'


V393_PHI = variation(
    'La suite $(u_n)$ définie par $u_0 = 1$ et $u_{n+1} = 1 + \\dfrac{1}{u_n}$ converge vers le'
    ' nombre d\'or $\\varphi = \\dfrac{1 + \\sqrt{5}}{2}$.\n\n'
    'Écris la fonction `phi(n)` qui renvoie $u_n$. Utilise une boucle `for`.',
    [],
    'phi',
    'def phi(n):\n    u = 1\n    for k in range(...):\n        ...\n    return u',
    phi(),
    ['phi(0)', 'phi(1)', 'phi(5)', 'phi(40)'],
    [phi('range(n - 1)'),
     phi('range(n + 1)'),
     phi(calcul='u = 1 / (1 + u)'),
     phi(calcul='u = (1 + 1) / u')],
    [phi(calcul='u = (u + 1) / u'),
     'def phi(n):\n    u = 1\n    k = 0\n    while k < n:\n        u = 1 + 1 / u\n'
     '        k = k + 1\n    return u'],
    ['On part de $u_0 = 1$ et on applique $n$ fois `u = 1 + 1 / u` : `range(n)`.',
     'Par exemple $u_1 = 2$, $u_2 = 1{,}5$, $u_3 = \\dfrac{5}{3}$.'],
    'Combien de fois faut-il appliquer la relation de récurrence pour aller de $u_0$ à $u_n$ ?')


def ln2(bornes='range(1, n + 1)', terme='(-1)**(k + 1) / k'):
    return 'def ln2(n):\n    s = 0\n    for k in ' + bornes + ':\n        s = s + ' + terme + '\n    return s'


V393_LN2 = variation(
    'La suite $S_n = 1 - \\dfrac{1}{2} + \\dfrac{1}{3} - \\dfrac{1}{4} + \\ldots +'
    ' \\dfrac{(-1)^{n+1}}{n}$ converge vers $\\ln 2$.\n\n'
    'Écris la fonction `ln2(n)` qui renvoie $S_n = \\displaystyle\\sum_{k=1}^{n}'
    ' \\dfrac{(-1)^{k+1}}{k}$ (pour $n \\geqslant 1$). Utilise une boucle `for`.',
    [],
    'ln2',
    'def ln2(n):\n    s = 0\n    for k in range(...):\n        ...\n    return s',
    ln2(),
    ['ln2(1)', 'ln2(2)', 'ln2(5)', 'ln2(100)'],
    [ln2(terme='(-1)**k / k'),
     ln2('range(1, n)'),
     ln2(terme='1 / k'),
     ln2(terme='-1**(k + 1) / k')],
    ['def ln2(n):\n    s = 0\n    signe = 1\n    for k in range(1, n + 1):\n'
     '        s = s + signe / k\n        signe = -signe\n    return s',
     'def ln2(n):\n    s = 0\n    for k in range(1, n + 1):\n        if k % 2 == 1:\n'
     '            s = s + 1 / k\n        else:\n            s = s - 1 / k\n    return s'],
    ['`k` va de $1$ à $n$ : `range(1, n + 1)`. On ajoute à chaque tour `(-1)**(k + 1) / k`.',
     'Les parenthèses de `(-1)` sont indispensables : en Python, `-1**(k + 1)` vaut toujours'
     ' $-1$.'],
    'Le terme d\'indice $k$ est positif quand $k$ est impair, négatif quand $k$ est pair.')

# ---------------------------------------------------------------------------
# 3. TSPE-433 : dichotomie
# ---------------------------------------------------------------------------

F433 = 'def f(x):\n    return x**3 + x - {{c}}\n'
DICHO_CORPS = ('        if f(a) * f(m) <= 0:\n            b = m\n        else:\n'
               '            a = m')


def dicho(f, condition='b - a >= eps', corps=DICHO_CORPS, milieu='(a + b) / 2'):
    return (f + '\ndef dichotomie(a, b, eps):\n    while ' + condition + ':\n        m = '
            + milieu + '\n' + corps + '\n    return [a, b]')


DICHO_DEPART = '\ndef dichotomie(a, b, eps):\n    while ...:\n        m = (a + b) / 2\n        ...\n    return [a, b]'

DICHO_ERREURS = [
    dict(corps='        if f(a) * f(m) <= 0:\n            a = m\n        else:\n            b = m'),
    dict(condition='b - a < eps'),
    dict(corps='        if f(m) * f(b) <= 0:\n            b = m\n        else:\n            a = m'),
    dict(corps='        if f(a) * f(m) <= 0:\n            b = m'),
]

DICHO_STEPS = [
    'La boucle tourne tant que l\'intervalle est trop long : `while b - a >= eps`. On calcule le'
    ' milieu `m`, puis on garde la moitié où $f$ change de signe.',
    'Si $f(a)$ et $f(m)$ sont de signes contraires (`f(a) * f(m) <= 0`), la solution est dans'
    ' $[a\\,;\\,m]$ : `b = m` ; sinon elle est dans $[m\\,;\\,b]$ : `a = m`.']

V433_CROISSANTE = variation(
    'La fonction $f : x \\mapsto x^3 + x - {{c}}$ est continue et strictement croissante sur'
    ' $\\mathbb{R}$ ; l\'équation $f(x) = 0$ a une unique solution $\\alpha$.\n\n'
    'Écris la fonction `dichotomie(a, b, eps)`, où $f(a) < 0 < f(b)$ : tant que $b - a \\geqslant$'
    ' `eps`, on calcule le milieu $m$ de $[a\\,;\\,b]$ ; si $f(a) \\times f(m) \\leqslant 0$, on'
    ' remplace $b$ par $m$, sinon on remplace $a$ par $m$. La fonction renvoie la liste'
    ' `[a, b]` des bornes du dernier intervalle. Utilise une boucle `while`.',
    [var('c', '3|5|7|11')],
    'dichotomie',
    F433 + DICHO_DEPART,
    dicho(F433),
    ['dichotomie(0, 3, 0.1)', 'dichotomie(1, 3, 0.001)', 'dichotomie(-1, 3, 0.000001)',
     'dichotomie(0, 4, 0.01)'],
    [dicho(F433, **e) for e in DICHO_ERREURS],
    [dicho(F433, corps='        if f(m) > 0:\n            b = m\n        else:\n            a = m'),
     dicho(F433, condition='b - a > eps')],
    DICHO_STEPS,
    'À chaque tour, l\'intervalle $[a\\,;\\,b]$ est coupé en deux : laquelle des deux moitiés'
    ' contient la solution ?')


def etapes(condition='L >= eps', corps='        L = L / 2\n        n = n + 1', debut='    n = 0',
           fin='    return n'):
    return ('def etapes(a, b, eps):\n    L = b - a\n' + debut + '\n    while ' + condition + ':\n'
            + corps + '\n' + fin)


V433_ETAPES = variation(
    'À chaque étape de la méthode de dichotomie, la longueur de l\'intervalle est divisée par'
    ' $2$.\n\n'
    'Écris la fonction `etapes(a, b, eps)` qui renvoie le nombre d\'étapes nécessaires pour passer'
    ' de l\'intervalle $[a\\,;\\,b]$ à un intervalle de longueur strictement inférieure à `eps`.'
    ' Par exemple, `etapes(0, 1, 0.1)` renvoie $4$ (longueurs $0{,}5$ ; $0{,}25$ ; $0{,}125$ ;'
    ' $0{,}0625$). Utilise une boucle `while`.',
    [],
    'etapes',
    'def etapes(a, b, eps):\n    L = b - a\n    n = 0\n    while ...:\n        ...\n    return n',
    etapes(),
    ['etapes(0, 1, 0.1)', 'etapes(2, 3, 0.001)', 'etapes(0, 5, 0.01)',
     'etapes(-1, 1, 0.000001)'],
    [etapes('L < eps'),
     etapes(fin='    return L'),
     etapes(debut='    n = 1'),
     etapes(corps='        L = L / 10\n        n = n + 1')],
    ['def etapes(a, b, eps):\n    n = 0\n    while b - a >= eps:\n        b = (a + b) / 2\n'
     '        n = n + 1\n    return n',
     etapes('not L < eps')],
    ['Tant que la longueur `L` est trop grande (`while L >= eps`), on la divise par $2$ et on'
     ' compte une étape de plus.',
     'Pour `etapes(0, 1, 0.1)` : $1 \\to 0{,}5 \\to 0{,}25 \\to 0{,}125 \\to 0{,}0625$, soit'
     ' $4$ étapes.'],
    'Il suffit de suivre la longueur de l\'intervalle : la fonction $f$ n\'intervient pas.')

F433_DEC = 'from math import exp\n\ndef f(x):\n    return exp(-x) - x / {{c}}\n'

V433_DECROISSANTE = variation(
    'La fonction $f : x \\mapsto \\text{e}^{-x} - \\dfrac{x}{ {{c}} }$ est continue et'
    ' strictement **décroissante** sur $\\mathbb{R}$ ; l\'équation $f(x) = 0$ a une unique'
    ' solution.\n\n'
    'Écris la fonction `dichotomie(a, b, eps)`, où $f(a)$ et $f(b)$ sont de signes contraires :'
    ' tant que $b - a \\geqslant$ `eps`, on calcule le milieu $m$ de $[a\\,;\\,b]$ et on garde'
    ' la moitié où $f$ change de signe (teste le signe de $f(a) \\times f(m)$). La fonction'
    ' renvoie la liste `[a, b]`. Utilise une boucle `while`.',
    [var('c', '2|3|4|5')],
    'dichotomie',
    F433_DEC + DICHO_DEPART,
    dicho(F433_DEC),
    ['dichotomie(0, 2, 0.1)', 'dichotomie(0, 4, 0.001)', 'dichotomie(-1, 3, 0.000001)',
     'dichotomie(0, 2, 0.01)'],
    [dicho(F433_DEC, corps='        if f(m) > 0:\n            b = m\n        else:\n'
           '            a = m')] + [dicho(F433_DEC, **e) for e in DICHO_ERREURS[:3]],
    [dicho(F433_DEC, corps='        if f(m) < 0:\n            b = m\n        else:\n'
           '            a = m'),
     dicho(F433_DEC, corps='        if f(m) * f(b) > 0:\n            b = m\n        else:\n'
           '            a = m')],
    DICHO_STEPS + ['Ici $f$ est décroissante : le test « $f(m) > 0$ donc `b = m` » d\'une'
                   ' fonction croissante se tromperait de moitié ; le produit marche dans tous'
                   ' les cas.'],
    'Le produit $f(a) \\times f(m)$ est négatif quand $f(a)$ et $f(m)$ sont de signes'
    ' contraires.')

# ---------------------------------------------------------------------------
# 4. TSPE-434 : Newton avec test d'arrêt
# ---------------------------------------------------------------------------

F434_EXP = ('from math import exp\n\ndef f(x):\n    return exp(x) - {{c}}\n\ndef fp(x):\n'
            '    return exp(x)\n')
NEWTON_CORPS = '        x = y\n        y = x - f(x) / fp(x)'


def newton(f, condition='abs(y - x) >= eps', corps=NEWTON_CORPS, fin='    return y'):
    return (f + '\ndef newton(x, eps):\n    y = x - f(x) / fp(x)\n    while ' + condition
            + ':\n' + corps + '\n' + fin)


NEWTON_DEPART = '\ndef newton(x, eps):\n    y = x - f(x) / fp(x)\n    while ...:\n        ...\n    return y'

NEWTON_STEPS = [
    'Dans la boucle, `x` est le terme $x_n$ et `y` le terme suivant $x_{n+1}$. Tant que'
    ' `abs(y - x) >= eps`, on avance d\'un rang : `x = y`, puis `y = x - f(x) / fp(x)`.',
    'L\'ordre compte : il faut d\'abord ranger `y` dans `x`, puis calculer le nouveau `y`.']

V434_EXP = variation(
    'On cherche une valeur approchée de $\\ln {{c}}$, solution de $f(x) = 0$ avec'
    ' $f(x) = \\text{e}^x - {{c}}$, par la méthode de Newton : $x_{n+1} = x_n -'
    ' \\dfrac{f(x_n)}{f\'(x_n)}$ ; `fp` est la fonction dérivée $f\'$.\n\n'
    'Écris la fonction `newton(x, eps)` qui part de $x_0 =$ `x` et renvoie le premier terme'
    ' $x_{n+1}$ tel que $|x_{n+1} - x_n| <$ `eps`. ' + ABS + ' Utilise une boucle `while`.',
    [var('c', '2|3|5|10')],
    'newton',
    F434_EXP + NEWTON_DEPART,
    newton(F434_EXP),
    ['newton(0, 0.1)', 'newton(1, 0.001)', 'newton(3, 0.0000001)', 'newton(2, 10)'],
    [newton(F434_EXP, 'abs(y - x) < eps'),
     newton(F434_EXP, corps='        y = x - f(x) / fp(x)\n        x = y'),
     newton(F434_EXP, fin='    return x'),
     newton(F434_EXP, 'y - x >= eps')],
    [F434_EXP + '\ndef newton(x, eps):\n    while True:\n        y = x - f(x) / fp(x)\n'
     '        if abs(y - x) < eps:\n            return y\n        x = y',
     newton(F434_EXP, corps='        x, y = y, y - f(y) / fp(y)')],
    NEWTON_STEPS,
    'Il faut garder deux termes consécutifs pour mesurer leur écart : `x` et `y`.')


def f434_ln(derivee):
    return ('from math import log\n\ndef f(x):\n    return log(x) + x - {{c}}\n\ndef fp(x):\n'
            '    return ' + derivee + '\n')


V434_LN = variation(
    'On cherche la solution de $f(x) = 0$ avec $f(x) = \\ln x + x - {{c}}$ sur $]0\\,;+\\infty[$,'
    ' par la méthode de Newton : $x_{n+1} = x_n - \\dfrac{f(x_n)}{f\'(x_n)}$. En Python,'
    ' $\\ln x$ s\'écrit `log(x)`.\n\n'
    'Complète la fonction `fp`, dérivée de $f$, puis la fonction `newton(x, eps)` qui part de'
    ' $x_0 =$ `x` et renvoie le premier terme $x_{n+1}$ tel que $|x_{n+1} - x_n| <$ `eps`.'
    ' Utilise une boucle `while`.',
    [var('c', '2|3|5')],
    'newton',
    f434_ln('...') + NEWTON_DEPART,
    newton(f434_ln('1 / x + 1')),
    ['newton(1, 0.1)', 'newton(2, 0.001)', 'newton(1, 0.0000001)', 'newton(4, 0.01)'],
    [newton(f434_ln('1 / x')),
     newton(f434_ln('log(x) + 1')),
     newton(f434_ln('1 / x + x')),
     newton(f434_ln('1 / x + 1'), 'abs(y - x) < eps')],
    [newton(f434_ln('(1 + x) / x')),
     newton(f434_ln('1 + 1 / x'), corps='        x, y = y, y - f(y) / fp(y)')],
    ['La dérivée de $\\ln x$ est $\\dfrac{1}{x}$, celle de $x - {{c}}$ est $1$ :'
     ' `return 1 / x + 1`.'] + NEWTON_STEPS,
    '$(\\ln x)\' = \\dfrac{1}{x}$.')

F434_N = ('from math import exp\n\ndef f(x):\n    return x + exp(x) - {{c}}\n\ndef fp(x):\n'
          '    return 1 + exp(x)\n')


def etapes_newton(condition='abs(y - x) >= eps',
                  corps='        x = y\n        y = x - f(x) / fp(x)\n        n = n + 1',
                  debut='    n = 1', fin='    return n'):
    return (F434_N + '\ndef etapes(x, eps):\n    y = x - f(x) / fp(x)\n' + debut
            + '\n    while ' + condition + ':\n' + corps + '\n' + fin)


V434_ETAPES = variation(
    'Méthode de Newton pour $f(x) = x + \\text{e}^x - {{c}}$ (`fp` est la dérivée) :'
    ' $x_{n+1} = x_n - \\dfrac{f(x_n)}{f\'(x_n)}$.\n\n'
    'Complète la fonction `etapes(x, eps)` : partant de $x_0 =$ `x`, elle renvoie le premier'
    ' rang $n \\geqslant 1$ tel que $|x_n - x_{n-1}| <$ `eps`, c\'est-à-dire le nombre de termes'
    ' calculés. Utilise une boucle `while`.',
    [var('c', '2|3|5|10')],
    'etapes',
    F434_N + '\ndef etapes(x, eps):\n    y = x - f(x) / fp(x)\n    n = 1\n    while ...:\n'
    '        ...\n    return n',
    etapes_newton(),
    ['etapes(0, 0.1)', 'etapes(3, 0.001)', 'etapes(-2, 0.000001)', 'etapes(1, 10)'],
    [etapes_newton(debut='    n = 0'),
     etapes_newton(corps='        x = y\n        y = x - f(x) / fp(x)\n    n = n + 1'),
     etapes_newton('abs(y - x) < eps'),
     etapes_newton(fin='    return y')],
    [etapes_newton(corps='        n = n + 1\n        x, y = y, y - f(y) / fp(y)'),
     F434_N + '\ndef etapes(x, eps):\n    n = 0\n    while True:\n        y = x - f(x) / fp(x)\n'
     '        n = n + 1\n        if abs(y - x) < eps:\n            return n\n        x = y'],
    ['À chaque tour de boucle, on calcule un terme de plus (`x = y`, `y = x - f(x) / fp(x)`) et'
     ' on l\'ajoute au compte : `n = n + 1`.',
     'Au départ, un terme ($x_1$, dans `y`) est déjà calculé : `n = 1`.'],
    'Que vaut `n` quand $|x_1 - x_0| <$ `eps` dès le départ ?')

# ---------------------------------------------------------------------------
# 5. TSPE-592 : sécante
# ---------------------------------------------------------------------------

SECANTE = ('La droite passant par les points $(a\\,;\\,f(a))$ et $(b\\,;\\,f(b))$ coupe l\'axe'
           ' des abscisses en $x = b - f(b) \\times \\dfrac{b - a}{f(b) - f(a)}$. La méthode de'
           ' la sécante remplace alors $a$ par $b$, puis $b$ par $x$.')
SEC_X = '        x = b - f(b) * (b - a) / (f(b) - f(a))'
SEC_MAJ = '\n        a = b\n        b = x'
F592 = 'def f(x):\n    return x**2 - {{c}}\n'


def secante_n(bornes='range(n)', corps=SEC_X + SEC_MAJ):
    return F592 + '\ndef secante(a, b, n):\n    for k in ' + bornes + ':\n' + corps + '\n    return b'


V592_N = variation(
    SECANTE + '\n\nAvec $f(x) = x^2 - {{c}}$, écris la fonction `secante(a, b, n)` qui applique'
    ' $n$ fois la méthode et renvoie la dernière valeur de $b$. Utilise une boucle `for`.',
    [var('c', '2|3|5|7')],
    'secante',
    F592 + '\ndef secante(a, b, n):\n    for k in range(...):\n        ...\n    return b',
    secante_n(),
    ['secante(1, 3, 1)', 'secante(1, 2, 3)', 'secante(0, 4, 5)', 'secante(2, 3, 4)'],
    [secante_n(corps=SEC_X + '\n        b = x'),
     secante_n(corps=SEC_X + '\n        b = x\n        a = b'),
     secante_n(corps='        x = b - f(b) / (f(b) - f(a))' + SEC_MAJ),
     secante_n('range(n - 1)'),
     secante_n(corps='        x = b + f(b) * (b - a) / (f(b) - f(a))' + SEC_MAJ)],
    [secante_n(corps='        a, b = b, b - f(b) * (b - a) / (f(b) - f(a))'),
     secante_n(corps='        x = (a * f(b) - b * f(a)) / (f(b) - f(a))' + SEC_MAJ)],
    ['Dans la boucle, on calcule `x = b - f(b) * (b - a) / (f(b) - f(a))`, puis `a = b` et'
     ' `b = x`, dans cet ordre.',
     'Écrire `b = x` avant `a = b` donnerait `a` égal à `b` : la division suivante serait par'
     ' $0$.'],
    'Trois lignes dans la boucle : le calcul de $x$, puis les deux remplacements.')

F592_EXP = 'from math import exp\n\ndef f(x):\n    return exp(x) - {{c}}\n'


def secante_eps(condition='abs(b - a) >= eps', corps=SEC_X + SEC_MAJ):
    return (F592_EXP + '\ndef secante(a, b, eps):\n    while ' + condition + ':\n' + corps
            + '\n    return b')


V592_EPS = variation(
    SECANTE + '\n\nAvec $f(x) = \\text{e}^x - {{c}}$, écris la fonction `secante(a, b, eps)` qui'
    ' applique la méthode tant que $|b - a| \\geqslant$ `eps` et renvoie la dernière valeur de'
    ' $b$. ' + ABS + ' Utilise une boucle `while`.',
    [var('c', '2|3|5|10')],
    'secante',
    F592_EXP + '\ndef secante(a, b, eps):\n    while ...:\n        ...\n    return b',
    secante_eps(),
    ['secante(0, 1, 0.1)', 'secante(0, 2, 0.001)', 'secante(1, 3, 0.0000001)',
     'secante(-1, 1, 0.01)'],
    [secante_eps('abs(b - a) < eps'),
     secante_eps('b - a >= eps'),
     secante_eps(corps=SEC_X + '\n        b = x'),
     secante_eps(corps='        x = b - f(b) / (f(b) - f(a))' + SEC_MAJ)],
    [secante_eps('not abs(b - a) < eps'),
     secante_eps(corps='        a, b = b, b - f(b) * (b - a) / (f(b) - f(a))')],
    ['La boucle tourne tant que les deux dernières valeurs sont trop éloignées :'
     ' `while abs(b - a) >= eps`.',
     'Dans la boucle : `x = b - f(b) * (b - a) / (f(b) - f(a))`, puis `a = b` et `b = x`.'],
    'Sans `abs`, la boucle s\'arrête dès que $b < a$.')

F592_CUBE = 'def f(x):\n    return x**3 - {{c}}\n'


def valeurs(bornes='range(n)', corps=SEC_X + SEC_MAJ + '\n        L.append(b)'):
    return (F592_CUBE + '\ndef valeurs(a, b, n):\n    L = []\n    for k in ' + bornes + ':\n'
            + corps + '\n    return L')


V592_LISTE = variation(
    SECANTE + '\n\nAvec $f(x) = x^3 - {{c}}$, écris la fonction `valeurs(a, b, n)` qui applique'
    ' $n$ fois la méthode et renvoie la liste des $n$ valeurs successives de $x$, dans l\'ordre'
    ' où elles sont calculées. Utilise une boucle `for`.',
    [var('c', '2|3|5|10')],
    'valeurs',
    F592_CUBE + '\ndef valeurs(a, b, n):\n    L = []\n    for k in range(...):\n        ...\n'
    '    return L',
    valeurs(),
    ['valeurs(1, 2, 1)', 'valeurs(1, 2, 4)', 'valeurs(1, 3, 5)', 'valeurs(2, 3, 3)'],
    [valeurs(corps=SEC_X + SEC_MAJ + '\n        L.append(a)'),
     valeurs(corps=SEC_X + '\n        L.append(x)\n        b = x'),
     valeurs('range(n + 1)'),
     valeurs(corps='        L.append(b)\n' + SEC_X + SEC_MAJ)],
    [valeurs(corps=SEC_X + '\n        L.append(x)' + SEC_MAJ),
     valeurs(corps='        a, b = b, b - f(b) * (b - a) / (f(b) - f(a))\n        L = L + [b]')],
    ['À chaque tour : calcul de `x`, puis `a = b` et `b = x`, puis on range la nouvelle valeur'
     ' dans la liste : `L.append(b)` (ou `L.append(x)`).',
     'La boucle tourne $n$ fois : `range(n)`, et la liste a $n$ éléments.'],
    'La liste ne contient pas les valeurs de départ $a$ et $b$, seulement les valeurs calculées.')

MODELES = [
    modele('01-seuil', {'noeud': 'Suites > Modèles d\'évolution > seuil', 'point': 'TSPE-392'},
           'Programmer un seuil pour une suite convergente en Python',
           'Écrire en Python le premier rang où une suite convergente est proche de sa limite'
           ' à 10^(-p) ou eps près',
           3, [V392_AG, V392_RACINE, V392_GEO]),
    modele('02-valeurs-approchees', {'noeud': 'Suites > Limites de suites', 'point': 'TSPE-393'},
           'Calculer des valeurs approchées de e, du nombre d\'or et de ln 2 en Python',
           'Écrire en Python une somme ou une suite récurrente qui approche e, le nombre d\'or'
           ' ou ln 2',
           5, [V393_E, V393_PHI, V393_LN2]),
    modele('03-dichotomie', {'noeud': 'Fonctions > Continuité > encadrement d\'une solution',
                             'point': 'TSPE-433'},
           'Programmer la méthode de dichotomie en Python',
           'Écrire en Python la dichotomie jusqu\'à une précision eps, et le nombre d\'étapes'
           ' nécessaires',
           5, [V433_CROISSANTE, V433_ETAPES, V433_DECROISSANTE]),
    modele('04-newton', {'noeud': 'Fonctions > Continuité > encadrement d\'une solution',
                         'point': 'TSPE-434'},
           'Programmer la méthode de Newton avec un test d\'arrêt en Python',
           'Écrire en Python la méthode de Newton arrêtée quand deux termes consécutifs sont'
           ' proches, avec exp ou ln',
           6, [V434_EXP, V434_LN, V434_ETAPES]),
    modele('05-secante', {'noeud': 'Fonctions > Continuité > encadrement d\'une solution',
                          'point': 'TSPE-592'},
           'Programmer la méthode de la sécante en Python',
           'Écrire en Python la méthode de la sécante : n étapes, test d\'arrêt, liste des'
           ' valeurs',
           7, [V592_N, V592_EPS, V592_LISTE]),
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
