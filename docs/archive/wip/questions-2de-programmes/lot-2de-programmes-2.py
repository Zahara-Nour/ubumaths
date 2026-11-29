"""Écrit les 3 modèles du lot 2 « programmes Python à écrire, avec hasard » de la seconde
dans scripts/questions/2de-programmes-2/, puis VÉRIFIE chaque variation en vrai Python.

Chantier « questions-2de-programmes » (journal docs/archive/wip/questions-2de-programmes-progress.md),
décisions D1 et D2 de David (2026-11-29) : un modèle par point, rangé sur le nœud du point ;
énoncé en mots, début de fonction fourni (`depart:`), 3 variations ; la ligne qui tire au hasard
est DONNÉE dans le départ et l'énoncé demande de la garder (D2, case retouchée par #3390).

| # | Point | Titre                                                  | Niv. | Nœud du modèle                                 |
| 1 | 2-230 | Répéter en Python une fonction qui renvoie un nombre…  | 4    | Statistiques > Échantillonnage > simulation    |
| 2 | 2-234 | Programmer en Python une expérience aléatoire          | 4    | Statistiques > Échantillonnage > simulation    |
| 3 | 2-392 | Observer la loi des grands nombres en Python           | 4    | Statistiques > Échantillonnage > simulation    |

Niveau 4 : le nœud porte déjà 6 modèles publiés de niveaux 1 à 3 (relevé prod du 2026-11-29).
Bornes (2de.json) : « Aucune connaissance sur les listes n'est exigée » → ni liste ni tuple.

Hasard (docs/systeme/ubumark.md § « Programme Python exécuté ») : à chaque essai, la case refixe
la graine (0, `judge-python-case.ts`) juste avant la solution et juste avant le programme de
l'élève. Tous les essais partent donc de la MÊME graine : un essai sans argument donne toujours
le même tirage. Les essais varient leurs arguments (nombre de répétitions, seuil, valeur
cherchée) pour passer par toutes les branches. La vérification joue la graine 0, celle de la
case : la solution répond, le départ et chaque erreur typique ratent au moins un essai ; elle
compte aussi, pour information, les graines 1 à 29 où une erreur passerait.

    python3 docs/archive/wip/questions-2de-programmes/lot-2de-programmes-2.py scripts/questions/2de-programmes-2
"""
import itertools
import json
import os
import random
import re
import signal
import sys

DOSSIER = sys.argv[1]
GRAINE_CASE = 0  # judge-python-case.ts : `seed: 0`


# ---------------------------------------------------------------------------
# Gabarit
# ---------------------------------------------------------------------------

def modele(nom, rangement, title, description, level, variations):
    return nom, {'rangement': rangement, 'title': title, 'description': description,
                 'grades': ['2'], 'level': level, 'delay': 180, 'status': 'draft',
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


def euros(x):
    return '$' + x + '~\\unit{€}$'


GARDER = 'Garde telle quelle la ligne qui tire au hasard : ton programme est essayé avec les' \
         ' mêmes tirages que la solution.'

# ---------------------------------------------------------------------------
# 1. 2-230 : fonction renvoyant un nombre aléatoire ; série par répétition de son appel
# ---------------------------------------------------------------------------

V230_MOYENNE = variation(
    'La fonction `lancer()` renvoie le résultat d\'un lancer de dé à six faces.\n\n'
    'Écris la fonction `moyenne(n)` qui appelle `n` fois la fonction `lancer()` et renvoie la'
    ' moyenne des `n` résultats obtenus. Ne change pas la fonction `lancer`.',
    [],
    'moyenne',
    'from random import randint\n\ndef lancer():\n    return randint(1, 6)\n\n'
    'def moyenne(n):\n    s = 0\n    for k in range(n):\n        ...\n    return ...',
    'from random import randint\n\ndef lancer():\n    return randint(1, 6)\n\n'
    'def moyenne(n):\n    s = 0\n    for k in range(n):\n        s = s + lancer()\n    return s / n',
    ['moyenne(1)', 'moyenne(10)', 'moyenne(1000)'],
    ['from random import randint\n\ndef lancer():\n    return randint(1, 6)\n\n'
     'def moyenne(n):\n    s = 0\n    for k in range(n):\n        s = s + lancer()\n    return s',
     'from random import randint\n\ndef lancer():\n    return randint(1, 6)\n\n'
     'def moyenne(n):\n    s = 0\n    for k in range(n):\n        s = lancer()\n    return s / n',
     'from random import randint\n\ndef lancer():\n    return randint(1, 6)\n\n'
     'def moyenne(n):\n    s = 0\n    for k in range(n):\n        s = s + k\n    return s / n'],
    ['À chaque tour de boucle, `s = s + lancer()` ajoute un nouveau résultat à la somme : après'
     ' la boucle, `s` est la somme des `n` résultats.',
     'La moyenne est cette somme divisée par le nombre de résultats : la fonction renvoie'
     ' `s / n`.'],
    'Additionne les résultats dans `s`, un appel de `lancer()` à chaque tour, puis divise.',
    exiger='boucle')

V230_EFFECTIF = variation(
    'La fonction `somme_des()` lance deux dés à six faces et renvoie la somme des deux'
    ' résultats.\n\n'
    'Écris la fonction `effectif(n, v)` qui appelle `n` fois la fonction `somme_des()` et'
    ' renvoie le nombre de fois où la somme obtenue est égale à `v`. Ne change pas la fonction'
    ' `somme_des`.',
    [],
    'effectif',
    'from random import randint\n\ndef somme_des():\n    return randint(1, 6) + randint(1, 6)\n\n'
    'def effectif(n, v):\n    e = 0\n    for k in range(n):\n        ...\n    return e',
    'from random import randint\n\ndef somme_des():\n    return randint(1, 6) + randint(1, 6)\n\n'
    'def effectif(n, v):\n    e = 0\n    for k in range(n):\n        if somme_des() == v:\n'
    '            e = e + 1\n    return e',
    ['effectif(10, 7)', 'effectif(100, 7)', 'effectif(100, 2)', 'effectif(1000, 12)'],
    ['from random import randint\n\ndef somme_des():\n    return randint(1, 6) + randint(1, 6)\n\n'
     'def effectif(n, v):\n    e = 0\n    s = somme_des()\n    for k in range(n):\n'
     '        if s == v:\n            e = e + 1\n    return e',
     'from random import randint\n\ndef somme_des():\n    return randint(1, 6) + randint(1, 6)\n\n'
     'def effectif(n, v):\n    e = 0\n    for k in range(n):\n        if somme_des() >= v:\n'
     '            e = e + 1\n    return e',
     'from random import randint\n\ndef somme_des():\n    return randint(1, 6) + randint(1, 6)\n\n'
     'def effectif(n, v):\n    e = 0\n    for k in range(n):\n        if somme_des() == v:\n'
     '            e = e + v\n    return e'],
    ['Chaque tour de boucle fait un nouvel appel `somme_des()` : on obtient une série de `n`'
     ' sommes.',
     'Quand la somme vaut `v` (`if somme_des() == v:`), le compteur augmente de $1$'
     ' (`e = e + 1`). La fonction renvoie `e`, l\'effectif de la valeur `v` dans la série.'],
    'Un compteur `e` augmente de $1$ à chaque fois que la somme tirée vaut `v` ; il faut un'
    ' nouvel appel de `somme_des()` à chaque tour.',
    exiger='boucle')

V230_MAXIMUM = variation(
    'La fonction `tirage()` renvoie un nombre entier choisi au hasard entre $1$ et ${{m}}$.\n\n'
    'Écris la fonction `maximum(n)` qui appelle `n` fois la fonction `tirage()` et renvoie le'
    ' plus grand des `n` nombres obtenus (sans utiliser `max`). ' + GARDER,
    [var('m', '10|20|50|100')],
    'maximum',
    'from random import randint\n\ndef tirage():\n    return randint(1, {{m}})\n\n'
    'def maximum(n):\n    grand = 0\n    for k in range(n):\n        x = tirage()\n        ...\n'
    '    return grand',
    'from random import randint\n\ndef tirage():\n    return randint(1, {{m}})\n\n'
    'def maximum(n):\n    grand = 0\n    for k in range(n):\n        x = tirage()\n'
    '        if x > grand:\n            grand = x\n    return grand',
    ['maximum(1)', 'maximum(5)', 'maximum(50)'],
    ['from random import randint\n\ndef tirage():\n    return randint(1, {{m}})\n\n'
     'def maximum(n):\n    grand = 0\n    for k in range(n):\n        x = tirage()\n'
     '        grand = x\n    return grand',
     'from random import randint\n\ndef tirage():\n    return randint(1, {{m}})\n\n'
     'def maximum(n):\n    grand = 0\n    for k in range(n):\n        x = tirage()\n'
     '        if x < grand:\n            grand = x\n    return grand',
     'from random import randint\n\ndef tirage():\n    return randint(1, {{m}})\n\n'
     'def maximum(n):\n    grand = 0\n    for k in range(n):\n        x = tirage()\n'
     '        if x > grand:\n            grand = grand + 1\n    return grand'],
    ['`grand` garde le plus grand nombre vu jusque-là. À chaque tour, on compare le nouveau'
     ' nombre `x` à `grand` : s\'il est plus grand (`if x > grand:`), il le remplace'
     ' (`grand = x`).',
     'Les nombres tirés valent au moins $1$ : partir de `grand = 0` garantit que le premier'
     ' nombre tiré le remplace.'],
    'À chaque tour, le nombre `x` remplace `grand` seulement s\'il est plus grand.',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 2. 2-234 : fonctions renvoyant le résultat numérique d'une expérience aléatoire,
#    d'une répétition d'expériences aléatoires indépendantes
# ---------------------------------------------------------------------------

V234_POINTS = variation(
    'On lance deux dés à six faces. Si la somme des deux dés est supérieure ou égale à `s`, on'
    ' marque autant de points que cette somme ; sinon, on marque $0$ point.\n\n'
    'Complète la fonction `points(s)` qui renvoie le nombre de points marqués. ' + GARDER,
    [],
    'points',
    'from random import randint\n\ndef points(s):\n    de1 = randint(1, 6)\n'
    '    de2 = randint(1, 6)\n    ...',
    'from random import randint\n\ndef points(s):\n    de1 = randint(1, 6)\n'
    '    de2 = randint(1, 6)\n    if de1 + de2 >= s:\n        return de1 + de2\n    else:\n'
    '        return 0',
    ['points(2)', 'points(8)', 'points(9)', 'points(12)'],
    ['from random import randint\n\ndef points(s):\n    de1 = randint(1, 6)\n'
     '    de2 = randint(1, 6)\n    if de1 + de2 > s:\n        return de1 + de2\n    else:\n'
     '        return 0',
     'from random import randint\n\ndef points(s):\n    de1 = randint(1, 6)\n'
     '    de2 = randint(1, 6)\n    if de1 + de2 >= s:\n        return s\n    else:\n'
     '        return 0',
     'from random import randint\n\ndef points(s):\n    de1 = randint(1, 6)\n'
     '    de2 = randint(1, 6)\n    if de1 + de2 >= s:\n        return de1 + de2'],
    ['La somme des deux dés est `de1 + de2`. « Supérieure ou égale » s\'écrit `>=` :'
     ' `if de1 + de2 >= s:`.',
     'Si la condition est vraie, la fonction renvoie la somme ; sinon (`else`), elle renvoie'
     ' `0`.'],
    'Compare `de1 + de2` à `s` avec un `if … else` : que renvoyer dans chaque cas ?')

V234_GAIN = variation(
    'À un jeu, on lance un dé à six faces : si on obtient $6$, on gagne ' + euros('{{g}}')
    + ' ; sinon, on perd ' + euros('{{p}}') + '.\n\n'
    'Complète la fonction `gain_total(n)` qui joue `n` parties et renvoie le gain total (négatif'
    ' si on a perdu de l\'argent). ' + GARDER,
    [var('g', '3..10'), var('p', '1..2')],
    'gain_total',
    'from random import randint\n\ndef gain_total(n):\n    total = 0\n    for k in range(n):\n'
    '        de = randint(1, 6)\n        ...\n    return total',
    'from random import randint\n\ndef gain_total(n):\n    total = 0\n    for k in range(n):\n'
    '        de = randint(1, 6)\n        if de == 6:\n            total = total + {{g}}\n'
    '        else:\n            total = total - {{p}}\n    return total',
    ['gain_total(1)', 'gain_total(10)', 'gain_total(100)'],
    ['from random import randint\n\ndef gain_total(n):\n    total = 0\n    for k in range(n):\n'
     '        de = randint(1, 6)\n        if de == 6:\n            total = total + {{g}}\n'
     '    return total',
     'from random import randint\n\ndef gain_total(n):\n    total = 0\n    for k in range(n):\n'
     '        de = randint(1, 6)\n        if de == 6:\n            total = {{g}}\n'
     '        else:\n            total = - {{p}}\n    return total',
     'from random import randint\n\ndef gain_total(n):\n    total = 0\n    for k in range(n):\n'
     '        de = randint(1, 6)\n        if de == 6:\n            total = total + {{g}}\n'
     '        else:\n            total = total + {{p}}\n    return total'],
    ['À chaque partie, on lance le dé. S\'il donne $6$ (`if de == 6:`), le total augmente de'
     ' ${{g}}$ ; sinon (`else`), il diminue de ${{p}}$.',
     '`total = total + {{g}}` et `total = total - {{p}}` ajoutent le résultat de chaque partie'
     ' à ceux des parties précédentes.'],
    'Dans la boucle, un `if … else` sur la valeur du dé : ajoute le gain, ou retire la perte.',
    exiger='boucle')

V234_ATTENTE = variation(
    'On lance un dé à six faces jusqu\'à obtenir le nombre `k`.\n\n'
    'Complète la fonction `attente(k)` qui renvoie le nombre de lancers effectués, le dernier'
    ' compris. Dans la boucle, relance le dé avec la même ligne `de = randint(1, 6)`. '
    'Utilise une boucle `while`.',
    [],
    'attente',
    'from random import randint\n\ndef attente(k):\n    de = randint(1, 6)\n    n = 1\n'
    '    while ...:\n        ...\n    return n',
    'from random import randint\n\ndef attente(k):\n    de = randint(1, 6)\n    n = 1\n'
    '    while de != k:\n        de = randint(1, 6)\n        n = n + 1\n    return n',
    ['attente(4)', 'attente(1)', 'attente(5)', 'attente(2)', 'attente(6)'],
    ['from random import randint\n\ndef attente(k):\n    de = randint(1, 6)\n    n = 0\n'
     '    while de != k:\n        de = randint(1, 6)\n        n = n + 1\n    return n',
     'from random import randint\n\ndef attente(k):\n    de = randint(1, 6)\n    n = 1\n'
     '    while de == k:\n        de = randint(1, 6)\n        n = n + 1\n    return n',
     'from random import randint\n\ndef attente(k):\n    de = randint(1, 6)\n    n = 1\n'
     '    while de != k:\n        n = n + 1\n    return n'],
    ['Le premier lancer est déjà fait, d\'où `n = 1`. Tant que le dé ne donne pas `k`'
     ' (`while de != k:`), on relance le dé et on compte un lancer de plus.',
     'Il faut relancer le dé dans la boucle : sinon `de` ne change jamais et la boucle ne'
     ' s\'arrête pas.'],
    'La boucle continue tant que le dé ne donne pas `k` : en Python, « différent de »'
    ' s\'écrit `!=`.',
    exiger='boucle')

# ---------------------------------------------------------------------------
# 3. 2-392 : observer par simulation la loi des grands nombres
# ---------------------------------------------------------------------------

V392_DE = variation(
    'On lance `n` fois un dé à six faces bien équilibré.\n\n'
    'Complète la fonction `frequence(n)` qui renvoie la fréquence d\'apparition du ${{k}}$ au'
    ' cours des `n` lancers. ' + GARDER,
    [var('k', '1..6')],
    'frequence',
    'from random import randint\n\ndef frequence(n):\n    succes = 0\n    for i in range(n):\n'
    '        de = randint(1, 6)\n        ...\n    return ...',
    'from random import randint\n\ndef frequence(n):\n    succes = 0\n    for i in range(n):\n'
    '        de = randint(1, 6)\n        if de == {{k}}:\n            succes = succes + 1\n'
    '    return succes / n',
    ['frequence(10)', 'frequence(100)', 'frequence(10000)'],
    ['from random import randint\n\ndef frequence(n):\n    succes = 0\n    for i in range(n):\n'
     '        de = randint(1, 6)\n        if de == {{k}}:\n            succes = succes + 1\n'
     '    return succes',
     'from random import randint\n\ndef frequence(n):\n    succes = 0\n    for i in range(n):\n'
     '        de = randint(1, 6)\n        if de == {{k}}:\n            succes = succes + 1\n'
     '    return succes / 6',
     'from random import randint\n\ndef frequence(n):\n    succes = 0\n    for i in range(n):\n'
     '        de = randint(1, 6)\n        if de == {{k}}:\n            succes = succes + 1\n'
     '    return 1 / 6'],
    ['On compte les lancers qui donnent ${{k}}$ (`succes = succes + 1`), puis on divise par'
     ' le nombre de lancers : la fréquence est `succes / n`.',
     'Avec `frequence(10000)`, on obtient un nombre proche de $\\dfrac{1}{6}\\approx 0{,}167$ :'
     ' lorsque $n$ est grand, la fréquence observée est proche de la probabilité (loi des grands'
     ' nombres).'],
    'Une fréquence, c\'est un effectif divisé par l\'effectif total : ici le nombre de ${{k}}$'
    ' obtenus divisé par `n`.',
    exiger='boucle')

V392_SEPT = variation(
    'On lance `n` fois deux dés à six faces bien équilibrés. La probabilité que la somme des'
    ' deux dés soit égale à $7$ est $\\dfrac{6}{36}=\\dfrac{1}{6}$.\n\n'
    'Complète la fonction `frequence_sept(n)` qui renvoie la fréquence des lancers dont la'
    ' somme vaut $7$ au cours des `n` lancers. ' + GARDER,
    [],
    'frequence_sept',
    'from random import randint\n\ndef frequence_sept(n):\n    succes = 0\n'
    '    for i in range(n):\n        somme = randint(1, 6) + randint(1, 6)\n        ...\n'
    '    return ...',
    'from random import randint\n\ndef frequence_sept(n):\n    succes = 0\n'
    '    for i in range(n):\n        somme = randint(1, 6) + randint(1, 6)\n'
    '        if somme == 7:\n            succes = succes + 1\n    return succes / n',
    ['frequence_sept(10)', 'frequence_sept(100)', 'frequence_sept(10000)'],
    ['from random import randint\n\ndef frequence_sept(n):\n    succes = 0\n'
     '    for i in range(n):\n        somme = randint(1, 6) + randint(1, 6)\n'
     '        if somme == 7:\n            succes = succes + 1\n    return succes',
     'from random import randint\n\ndef frequence_sept(n):\n    succes = 0\n'
     '    for i in range(n):\n        somme = randint(1, 6) + randint(1, 6)\n'
     '        if somme >= 7:\n            succes = succes + 1\n    return succes / n',
     'from random import randint\n\ndef frequence_sept(n):\n    succes = 0\n'
     '    for i in range(n):\n        somme = randint(1, 6) + randint(1, 6)\n'
     '        if somme == 7:\n            succes = succes + 1\n    return succes / 36'],
    ['On compte les lancers dont la somme vaut $7$ (`if somme == 7:`), puis on divise par le'
     ' nombre de lancers : `succes / n`.',
     'Avec `frequence_sept(10000)`, on obtient un nombre proche de $\\dfrac{1}{6}$ : lorsque'
     ' $n$ est grand, la fréquence observée est proche de la probabilité.'],
    'Compte les lancers dont la somme vaut $7$, puis divise par le nombre total de lancers.',
    exiger='boucle')

V392_ECART = variation(
    'On lance `n` fois une pièce bien équilibrée ; `randint(0, 1)` donne $1$ pour « pile » et'
    ' $0$ pour « face ». La probabilité d\'obtenir « pile » est $0{,}5$.\n\n'
    'Complète la fonction `ecart(n)` qui renvoie la distance entre la fréquence de « pile »'
    ' au cours des `n` lancers et la probabilité $0{,}5$, c\'est-à-dire la valeur absolue'
    ' $|f-0{,}5|$ (en Python, `abs(f - 0.5)`). ' + GARDER,
    [],
    'ecart',
    'from random import randint\n\ndef ecart(n):\n    piles = 0\n    for i in range(n):\n'
    '        piece = randint(0, 1)\n        ...\n    f = ...\n    return ...',
    'from random import randint\n\ndef ecart(n):\n    piles = 0\n    for i in range(n):\n'
    '        piece = randint(0, 1)\n        if piece == 1:\n            piles = piles + 1\n'
    '    f = piles / n\n    return abs(f - 0.5)',
    ['ecart(10)', 'ecart(100)', 'ecart(10000)'],
    ['from random import randint\n\ndef ecart(n):\n    piles = 0\n    for i in range(n):\n'
     '        piece = randint(0, 1)\n        if piece == 1:\n            piles = piles + 1\n'
     '    f = piles / n\n    return f - 0.5',
     'from random import randint\n\ndef ecart(n):\n    piles = 0\n    for i in range(n):\n'
     '        piece = randint(0, 1)\n        if piece == 1:\n            piles = piles + 1\n'
     '    f = piles / n\n    return f',
     'from random import randint\n\ndef ecart(n):\n    piles = 0\n    for i in range(n):\n'
     '        piece = randint(0, 1)\n        if piece == 1:\n            piles = piles + 1\n'
     '    f = piles\n    return abs(f - 0.5)'],
    ['On compte les « pile » (`piles = piles + 1` quand `piece == 1`), la fréquence est'
     ' `f = piles / n`, et la fonction renvoie `abs(f - 0.5)`.',
     'Plus $n$ est grand, plus cet écart est petit en général : `ecart(10000)` est bien plus'
     ' petit que `ecart(10)`. C\'est la loi des grands nombres.'],
    'Calcule d\'abord la fréquence de « pile », puis sa distance à $0{,}5$ avec `abs`.',
    exiger='boucle')

MODELES = [
    modele('01-nombre-aleatoire-serie', {'noeud': 'Statistiques > Échantillonnage > simulation',
                                         'point': '2-230'},
           'Répéter en Python une fonction qui renvoie un nombre aléatoire',
           'Écrire en Python une fonction qui appelle n fois une fonction donnée renvoyant un'
           ' nombre aléatoire : moyenne des résultats, effectif d\'une valeur, plus grande valeur',
           4, [V230_MOYENNE, V230_EFFECTIF, V230_MAXIMUM]),
    modele('02-experience-aleatoire', {'noeud': 'Statistiques > Échantillonnage > simulation',
                                       'point': '2-234'},
           'Programmer en Python une expérience aléatoire',
           'Compléter en Python une fonction qui renvoie le résultat numérique d\'une expérience'
           ' aléatoire ou d\'une répétition : points marqués avec deux dés, gain total sur n'
           ' parties, nombre de lancers pour obtenir un nombre',
           4, [V234_POINTS, V234_GAIN, V234_ATTENTE]),
    modele('03-loi-grands-nombres', {'noeud': 'Statistiques > Échantillonnage > simulation',
                                     'point': '2-392'},
           'Observer la loi des grands nombres en Python',
           'Compléter en Python une simulation qui renvoie une fréquence sur n lancers (dé, somme'
           ' de deux dés) ou son écart à la probabilité (pièce), pour observer la loi des grands'
           ' nombres',
           4, [V392_DE, V392_SEPT, V392_ECART]),
]


# ---------------------------------------------------------------------------
# Vérification en vrai Python (graine refixée avant chaque appel, comme la case)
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


class TropLong(Exception):
    pass


def _trop_long(signum, frame):
    raise TropLong('ne s\'arrête pas')


signal.signal(signal.SIGALRM, _trop_long)


def resultats(code, fonction, essais, graine):
    ns = {}
    try:
        exec(code, ns)
        f = ns[fonction]
    except Exception as erreur:  # le code ne se charge pas : tout essai rate
        return [('erreur', repr(erreur))] * len(essais)
    out = []
    for essai in essais:
        random.seed(graine)  # comme runOneGeneratorRefCase, avant chaque appel
        signal.setitimer(signal.ITIMER_REAL, 0.5)  # départ `while ...:`, dé jamais relancé
        try:
            out.append(('ok', eval(essai, {fonction: f})))
        except Exception as erreur:
            out.append(('erreur', repr(erreur)))
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
    return out


def egaux(r1, r2):
    (k1, a), (k2, b) = r1, r2
    if k1 != 'ok' or k2 != 'ok':
        return False
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= max(1e-9, 1e-9 * max(abs(a), abs(b)))
    return a == b


def passe(faux, solution, c, t, graine):
    essais = [resoudre(e, t) for e in c['essais']]
    attendu = resultats(resoudre(solution, t), c['fonction'], essais, graine)
    obtenu = resultats(resoudre(faux, t), c['fonction'], essais, graine)
    return all(egaux(a, b) for a, b in zip(obtenu, attendu))


def verifier(nom, variations):
    problemes = []
    for vi, v in enumerate(variations):
        c = v['check']
        n = 0
        fragiles = 0
        for t in tirages(c['variables']):
            n += 1
            essais = [resoudre(e, t) for e in c['essais']]
            attendu = resultats(resoudre(c['solution'], t), c['fonction'], essais, GRAINE_CASE)
            for k, r in enumerate(attendu):
                if r[0] != 'ok':
                    problemes.append(f'{nom} v{vi} {t} : la solution plante sur {essais[k]} {r[1]}')
            if 'def ' + c['fonction'] + '(' not in c['solution']:
                problemes.append(f'{nom} v{vi} : solution sans def {c["fonction"]}(')
            for faux in [c['depart']] + c['erreurs']:
                if passe(faux, c['solution'], c, t, GRAINE_CASE):
                    problemes.append(f'{nom} v{vi} {t} : erreur non détectée :\n{resoudre(faux, t)}')
                fragiles += sum(passe(faux, c['solution'], c, t, g) for g in range(1, 30))
            if c['exiger'] == 'boucle' and not re.search(r'\b(for|while)\b', c['solution']):
                problemes.append(f'{nom} v{vi} : solution sans boucle')
        print(f'  {nom} v{vi} : {n} tirage(s), {len(c["erreurs"])} erreur(s) typique(s),'
              f' {fragiles} passage(s) d\'une erreur sur les graines 1-29')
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
