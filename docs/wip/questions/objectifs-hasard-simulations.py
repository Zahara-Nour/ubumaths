"""Écrit les modèles neufs des objectifs 30 à 33 (« Simulations avec Python ») de « Quantifier le hasard », 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-quantifier-le-hasard-progress.md.

- Chaque essai d'un `python-a-ecrire` part de la même graine : une fonction `X()` sans argument serait toujours jugée sur
  le même tirage. L'élève complète donc `echantillon(n)`, où `u = random()` est déjà écrit.
- L'énoncé dit dans quel ordre prendre les valeurs quand `u` grandit, pas les seuils : c'est ce qu'on cherche à voir.
- Objectif 33, fonction : tailles d'échantillon où aucune moyenne ne tombe pile sur la borne (arrondis des flottants).

Usage : python3 docs/wip/questions/objectifs-hasard-simulations.py scripts/questions/1spe-objectifs-hasard-simulations
"""
import sys

from objectifs_hasard_commun import FORME, case, dossier, err, programme, var, variation

SIM = 'Statistiques > Échantillonnage > simulation'
FLU = 'Statistiques > Échantillonnage > fluctuation'
ALGO = {'intent': 'algorithm'}
ecrire = dossier(sys.argv[1])
RANDOM = '`random()` renvoie un nombre au hasard dans $[0\\,;\\,1[$. '
GARDE = 'Garde telles quelles les lignes qui tirent au hasard : ton programme est essayé avec les mêmes tirages que la solution.'

# --- Objectif 30 : simuler une variable aléatoire -----------------------------------------------
DEBUT30 = 'from random import random\n\ndef echantillon(n):\n    L = []\n    for k in range(n):\n        u = random()\n'
ESSAIS30 = ['echantillon(1)', 'echantillon(5)', 'echantillon(20)', 'echantillon(200)']
ecrire('O30a-simuler-1', 'Simuler une variable aléatoire en Python : cas 1', 'Deux valeurs.', SIM, '1SPE-362',
       [programme(
           'Une variable aléatoire $X$ prend la valeur ${{a}}$ avec la probabilité $0{,}{{p}}$ et la valeur $-{{b}}$ sinon. ' + RANDOM
           + '\n\nComplète la fonction `echantillon(n)`, qui simule $n$ fois $X$ et renvoie la liste des valeurs. Donne la valeur '
           '${{a}}$ quand `u` est petit, $-{{b}}$ quand `u` est grand. ' + GARDE,
           'echantillon', DEBUT30 + '        ...\n    return L',
           DEBUT30 + '        if u < 0.{{p}}:\n            L.append({{a}})\n        else:\n            L.append(-{{b}})\n    return L',
           ESSAIS30,
           ['`u` est inférieur à $0{,}{{p}}$ avec la probabilité $0{,}{{p}}$ : `if u < 0.{{p}}:` puis `L.append({{a}})`.',
            'Sinon : `else:` puis `L.append(-{{b}})`.'],
           'Avec quelle probabilité `u` est-il inférieur à un nombre donné entre $0$ et $1$ ?',
           [var('a', '2..9'), var('b', '1..5'), var('p', '2|3|4|6|7|8')])],
       [{}], level=2, delay=180, options=ALGO)

ecrire('O30b-simuler-2', 'Simuler une variable aléatoire en Python : cas 2', 'Trois valeurs, seuils cumulés.', SIM, '1SPE-362',
       [programme(
           'La loi d\'une variable aléatoire $X$ est donnée dans le tableau.\n\n| $x$ | $-{{a}}$ | $0$ | ${{b}}$ |\n|---|---|---|---|\n'
           '| $P(X=x)$ | $0{,}{{p}}$ | $0{,}{{q}}$ | $0{,}{{r}}$ |\n\n' + RANDOM
           + '\n\nComplète la fonction `echantillon(n)`, qui simule $n$ fois $X$ et renvoie la liste des valeurs. Quand `u` grandit, '
           'donne les valeurs dans l\'ordre du tableau : $-{{a}}$, puis $0$, puis ${{b}}$. ' + GARDE,
           'echantillon', DEBUT30 + '        ...\n    return L',
           DEBUT30 + '        if u < 0.{{p}}:\n            L.append(-{{a}})\n        elif u < 0.{{s}}:\n            L.append(0)\n'
           '        else:\n            L.append({{b}})\n    return L',
           ESSAIS30,
           ['`u < 0.{{p}}` a la probabilité $0{,}{{p}}$ : valeur $-{{a}}$.',
            'Pour $0$, `u` va de $0{,}{{p}}$ à $0{,}{{p}}+0{,}{{q}}=0{,}{{s}}$ : `elif u < 0.{{s}}:`. Sinon, c\'est ${{b}}$.'],
           'Partage $[0\\,;\\,1[$ en trois intervalles, l\'un après l\'autre, de longueurs égales aux probabilités.',
           [var('a', '1..5'), var('b', '2..9'), var('p', '1..4'), var('q', '2..4'), var('s', 'eval:p+q'), var('r', 'eval:10-p-q')])],
       [{}], level=3, delay=240, options=ALGO)

# --- Objectif 31 : moyenne d'un échantillon -----------------------------------------------------
X31 = 'from random import random\n\ndef X():\n    u = random()\n    if u < 0.{{p}}:\n        return {{a}}\n    return -{{b}}\n\n'
ecrire('O31-ecrire-la-moyenne', 'Écrire en Python la moyenne d\'un échantillon', '`X()` est donnée, écrire `moyenne(n)`.', SIM,
       '1SPE-363',
       [programme(
           'La fonction `X()` ci-dessous simule une variable aléatoire $X$.\n\nÉcris la fonction `moyenne(n)`, qui simule un échantillon '
           'de taille $n$ de $X$ et renvoie sa moyenne. Utilise une boucle `for`. ' + GARDE,
           'moyenne', X31 + 'def moyenne(n):\n    ...',
           X31 + 'def moyenne(n):\n    S = 0\n    for k in range(n):\n        S = S + X()\n    return S / n',
           ['moyenne(1)', 'moyenne(4)', 'moyenne(30)', 'moyenne(1000)'],
           ['On additionne $n$ valeurs simulées : `S = 0`, puis `for k in range(n):` et `S = S + X()`.',
            'Après la boucle, on divise par la taille : `return S / n`.'],
           'Additionne les valeurs une à une, puis divise par leur nombre.',
           [var('a', '2..9'), var('b', '1..5'), var('p', '2|3|4|6|7|8')])],
       [{}], level=2, delay=240, options=ALGO)

# --- Objectif 32 : écart entre la moyenne d'un échantillon et l'espérance -----------------------
ecrire('O32a-ecart-moyenne-donnee', 'Écart entre moyenne et espérance : cas 1', 'La loi et la moyenne sont données.', FLU,
       '1SPE-364',
       [variation(
           'La loi d\'une variable aléatoire $X$ est donnée dans le tableau.\n\n| $x$ | $0$ | ${{a}}$ | ${{b}}$ |\n|---|---|---|---|\n'
           '| $P(X=x)$ | ${{eval:(10-p-q)/10;d}}$ | ${{eval:p/10;d}}$ | ${{eval:q/10;d}}$ |\n\nUn échantillon simulé de taille '
           '${{n}}$ a pour moyenne $m={{eval:(10*(a*p+b*q)+t)/100;d}}$. ' + FORME + '\n\n$E(X)=?$\n\nL\'écart entre $m$ et $E(X)$ est $?$.',
           [var('a', '1..4'), var('b', '5..9'), var('p', '2..5'), var('q', '1..4'), var('t', '-29..29'), var('n', '100|200|500')],
           [case('{{eval:(a*p+b*q)/10}}', [
               err('{{eval:(a+b)/3}}', 'Moyenne des valeurs', 'Chaque valeur doit être multipliée par sa probabilité.'),
               err('{{eval:a*p+b*q}}', 'Virgule mal placée', 'Les probabilités sont des dixièmes : vérifie la place de la virgule.'),
               err('{{eval:(10*(a*p+b*q)+t)/100}}', 'Moyenne recopiée',
                   'C\'est la moyenne de l\'échantillon : l\'espérance se calcule avec la loi.')]),
            case('{{eval:abs(t)/100}}', [
                err('{{eval:-abs(t)/100}}', 'Écart négatif', 'Un écart est toujours positif.'),
                err('{{eval:(20*(a*p+b*q)+t)/100}}', 'Somme', 'Un écart se calcule par une différence.')])],
           ['$E(X)=0\\times{{eval:(10-p-q)/10;d}}+{{a}}\\times{{eval:p/10;d}}+{{b}}\\times{{eval:q/10;d}}={{eval:(a*p+b*q)/10;d}}$.',
            'L\'écart entre ${{eval:(10*(a*p+b*q)+t)/100;d}}$ et ${{eval:(a*p+b*q)/10;d}}$ est ${{eval:abs(t)/100;d}}$.'],
           'Calcule d\'abord l\'espérance avec la loi.', ['mod(t,10) != 0'])],
       [{'a': 2, 'b': 5, 'p': 3, 'q': 4, 't': -13, 'n': 200}], level=2, delay=120)

SOMME5 = 'v1+v2+v3+v4+v5'
ecrire('O32b-ecart-valeurs-donnees', 'Écart entre moyenne et espérance : cas 2', 'Les valeurs de l\'échantillon sont données.', FLU,
       '1SPE-364',
       [variation(
           'On lance un dé équilibré à six faces ; $X$ est le numéro obtenu et $E(X)=3{,}5$. Un échantillon simulé de taille $5$ '
           'donne : ${{v1}}$ ; ${{v2}}$ ; ${{v3}}$ ; ${{v4}}$ ; ${{v5}}$. ' + FORME
           + '\n\nLa moyenne de l\'échantillon est $m=?$.\n\nL\'écart entre $m$ et $E(X)$ est $?$.',
           [var('v%d' % i, '1..6') for i in range(1, 6)],
           [case('{{eval:(%s)/5}}' % SOMME5, [
               err('{{eval:%s}}' % SOMME5, 'Division oubliée', 'C\'est la somme des valeurs : divise par la taille de l\'échantillon.'),
               err('{{eval:(%s)/6}}' % SOMME5, 'Division par six', 'Divise par le nombre de valeurs, pas par le nombre de faces.')]),
            case('{{eval:abs(2*(%s)-35)/10}}' % SOMME5, [
                err('{{eval:-abs(2*(%s)-35)/10}}' % SOMME5, 'Écart négatif', 'Un écart est toujours positif.'),
                err('{{eval:(2*(%s)+35)/10}}' % SOMME5, 'Somme', 'Un écart se calcule par une différence.')])],
           ['$m=\\dfrac{ {{v1}}+{{v2}}+{{v3}}+{{v4}}+{{v5}} }{5}=\\dfrac{ {{eval:%s}} }{5}={{eval:(%s)/5;d}}$.' % (SOMME5, SOMME5),
            'L\'écart entre ${{eval:(%s)/5;d}}$ et $3{,}5$ est ${{eval:abs(2*(%s)-35)/10;d}}$.' % (SOMME5, SOMME5)],
           'Calcule la moyenne des valeurs, puis compare-la à l\'espérance.')],
       [{'v1': 2, 'v2': 6, 'v3': 1, 'v4': 4, 'v5': 3}], level=2, delay=90)

# --- Objectif 33 : proportion d'échantillons proches de l'espérance -----------------------------
RANGS = range(1, 11)
COMPTE = '+'.join('min(max(20*c+1-abs(t%d),0),1)' % i for i in RANGS)
MOYENNES = ' ; '.join('${{eval:(100*u+t%d)/100;d}}$' % i for i in RANGS)
TIRAGE33 = dict(zip(['t%d' % i for i in RANGS], [12, -35, 41, 5, -52, 27, -8, 39, -44, 18]), u=7, c=2, r=10, s=2, k=7)
ecrire('O33a-proportion-a-la-main', 'Proportion de moyennes proches de l\'espérance', 'Dix moyennes données.', FLU, '1SPE-365',
       [variation(
           'Une variable aléatoire a pour espérance $\\mu={{u}}$ et pour écart type $\\sigma={{eval:c*r/10;d}}$. On simule $10$ échantillons '
           'de taille $n={{eval:r*r}}$. Voici leurs moyennes :\n\n' + MOYENNES + '\n\n' + FORME
           + '\n\n$\\dfrac{2\\sigma}{\\sqrt{n}}=?$\n\nLa proportion des échantillons dont la moyenne est à une distance de $\\mu$ inférieure ou '
           'égale à $\\dfrac{2\\sigma}{\\sqrt{n}}$ est $?$.',
           [var('u', '5..12'), var('c', '2|3'), var('r', '5|10|20')] + [var('t%d' % i, '-79..79') for i in RANGS]
           + [var('k', 'eval:' + COMPTE)],
           [case('{{eval:c/5}}', [
               err('{{eval:c/10}}', 'Facteur 2 oublié', 'Il manque le facteur 2 du numérateur.'),
               err('{{eval:c/(5*r)}}', 'Racine oubliée', 'Tu as divisé par n : il faut diviser par sa racine carrée.')]),
            case('{{eval:k/10}}', [
                err('{{k}}', 'Nombre au lieu de la proportion', 'C\'est un nombre d\'échantillons : divise par leur nombre total.'),
                err('{{eval:(10-k)/10}}', 'Contraire', 'C\'est la proportion des moyennes trop éloignées.')])],
           ['$\\dfrac{2\\sigma}{\\sqrt{n}}=\\dfrac{2\\times{{eval:c*r/10;d}}}{ {{r}} }={{eval:c/5;d}}$.',
            'On compte les moyennes entre ${{eval:u-c/5;d}}$ et ${{eval:u+c/5;d}}$ : il y en a ${{k}}$ sur $10$, soit ${{eval:k/10;d}}$.'],
           'Calcule la distance maximale, puis les deux nombres entre lesquels la moyenne doit se trouver.',
           ['k >= 5', 'k <= 9', 'mod(k,5) != 0'] + ['mod(t%d,10) != 0' % i for i in RANGS])],
       [{**{x: y for x, y in TIRAGE33.items() if x != 's'}, 'k': 7}], level=3, delay=180)

X33 = ('from random import random\nfrom math import sqrt\n\ndef moyenne(n):\n    S = 0\n    for k in range(n):\n'
       '        if random() < 0.5:\n            S = S + 1\n    return S / n\n\n')
ecrire('O33b-proportion-en-python', 'Écrire en Python la proportion de moyennes proches de l\'espérance',
       '`moyenne(n)` est donnée, écrire `proportion(N, n)`.', FLU, '1SPE-365',
       [programme(
           'Une variable aléatoire $X$ vaut $1$ avec la probabilité $0{,}5$ et $0$ sinon : son espérance est $\\mu=0{,}5$ et son écart '
           'type $\\sigma=0{,}5$. La fonction `moyenne(n)` ci-dessous simule un échantillon de taille $n$ de $X$ et renvoie sa '
           'moyenne $m$.\n\nÉcris la fonction `proportion(N, n)`, qui simule $N$ échantillons de taille $n$ et renvoie la proportion de ceux '
           'pour lesquels $|m-\\mu|\\leqslant\\dfrac{2\\sigma}{\\sqrt{n}}$. Appelle `moyenne(n)` une seule fois par échantillon. ' + GARDE,
           'proportion', X33 + 'def proportion(N, n):\n    ...',
           X33 + 'def proportion(N, n):\n    c = 0\n    for j in range(N):\n        m = moyenne(n)\n'
           '        if abs(m - 0.5) <= 2 * 0.5 / sqrt(n):\n            c = c + 1\n    return c / N',
           ['proportion(1, 10)', 'proportion(20, 10)', 'proportion(100, 30)', 'proportion(300, 50)'],
           ['On compte les échantillons qui conviennent : `c = 0`, puis `for j in range(N):` et `m = moyenne(n)`.',
            'La condition s\'écrit `abs(m - 0.5) <= 2 * 0.5 / sqrt(n)` : on ajoute alors $1$ à `c`.',
            'À la fin, la proportion est `c / N`.'],
           'Utilise un compteur ; `abs` donne la valeur absolue et `sqrt` la racine carrée.')],
       [{}], level=4, delay=300, options=ALGO)
