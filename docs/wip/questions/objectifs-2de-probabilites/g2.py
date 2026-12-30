"""Écrit les 14 modèles neufs du groupe « Fréquences et simulations » (objectifs 6 à 12), 2de.

Lignes Python courtes : une ligne d'une quarantaine de caractères est coupée sur téléphone.
Usage : python3 docs/wip/questions/objectifs-2de-probabilites/g2.py scripts/questions/2de-objectifs-probabilites-simulations
"""
import sys

from commun import DECIMAL, FORME, case, distinctes, dossier, err, programme, python, qcm, tableau, var, variation

modele = dossier(sys.argv[1])
FLUCTUATION = 'Statistiques > Échantillonnage > fluctuation'
SIMULATION = 'Statistiques > Échantillonnage > simulation'

# --- Objectif 6 : estimer une probabilité ----------------------------------------------------------------------------
H6 = 'Sur un grand nombre d\'essais, la fréquence observée est proche de la probabilité.'
NOMBRE = 'C\'est un nombre de fois : une probabilité s\'estime par une fréquence, entre 0 et 1.'
MOITIE = 'Les deux issues n\'ont pas forcément la même chance : sers-toi des résultats observés.'
modele('O6a-frequence-a-calculer', 'Estimer une probabilité à partir de résultats observés : cas 1', 'Les effectifs sont donnés, la fréquence est à calculer.', FLUCTUATION, '2-389',
       [variation('Une punaise lancée ${{N}}$ fois est tombée ${{k}}$ fois pointe en haut. ' + DECIMAL + '\n\nUne estimation de la probabilité qu\'elle tombe pointe en haut est $?$.', [var('N', '1000|2000|5000'), var('m', '31..69'), var('k', 'eval:N*m/100')],
                  [case('{{eval:m/100;d}}', [err('{{k}}', 'Effectif donné', NOMBRE), err('1/2', 'Une chance sur deux', MOITIE), err('{{eval:1-m/100;d}}', 'Pointe en bas', 'C\'est l\'estimation pour « pointe en bas ».')])],
                  ['On calcule la fréquence de « pointe en haut ».', '$\\dfrac{ {{k}} }{ {{N}} }={{eval:m/100;d}}$.'], H6, ['m != 50']),
        variation('Un basketteur s\'entraîne aux lancers francs : il a réussi ${{r}}$ tirs et en a manqué ${{q}}$ autres. ' + DECIMAL + '\n\nUne estimation de la probabilité qu\'il réussisse un lancer franc est $?$.', [var('N', '400|500|800'), var('m', '55..90'), var('r', 'eval:N*m/100'), var('q', 'eval:N-r')],
                  [case('{{eval:m/100;d}}', [err('{{eval:1-m/100;d}}', 'Lancers manqués', 'C\'est la fréquence des lancers manqués.'), err('1/2', 'Une chance sur deux', MOITIE), err('{{r}}', 'Effectif donné', NOMBRE)])],
                  ['Il a tiré ${{r}}+{{q}}={{N}}$ fois.', 'Fréquence des lancers réussis : $\\dfrac{ {{r}} }{ {{N}} }={{eval:m/100;d}}$.'], H6),
        variation('On a lancé de nombreuses fois un dé truqué à quatre faces. Voici les résultats.\n\n' + tableau(['Face', 'Effectif'], [['$1$', '${{a}}$'], ['$2$', '${{b}}$'], ['$3$', '${{c}}$'], ['$4$', '${{d}}$']]) + '\n\n' + DECIMAL + '\n\nUne estimation de la probabilité d\'obtenir $4$ est $?$.',
                  [var('m', '30..48'), var('d', 'eval:10*m'), var('a', '150..210'), var('b', '120..180'), var('c', 'eval:1000-a-b-d')],
                  [case('{{eval:m/100;d}}', [err('1/4', 'Dé équilibré', 'Le dé est truqué : ses faces n\'ont pas la même chance.'), err('{{d}}', 'Effectif donné', NOMBRE), err('{{eval:1-m/100;d}}', 'Évènement contraire', 'C\'est l\'estimation pour les trois autres faces.')])],
                  ['On a fait ${{a}}+{{b}}+{{c}}+{{d}}=1\\,000$ lancers.', 'Fréquence de la face $4$ : $\\dfrac{ {{d}} }{1\\,000}={{eval:m/100;d}}$.'], H6 + ' Commence par compter les lancers.')],
       [{'N': 2000, 'm': 62}, {'N': 500, 'm': 78}, {'m': 36, 'a': 190, 'b': 150}], delay=60)

H6B = 'Quelle fréquence est la plus fiable : celle de quelques essais, ou celle d\'un grand nombre d\'essais ?'
COURTE = 'Cette série est trop courte : sa fréquence peut être loin de la probabilité.'
modele('O6b-plusieurs-series', 'Estimer une probabilité à partir de résultats observés : cas 2', 'Plusieurs séries d\'essais : choisir la plus longue.', FLUCTUATION, '2-389',
       [variation('Trois élèves ont lancé la même punaise. Voici leurs résultats.\n\n' + tableau(['Élève', 'Lancers', 'Pointe en haut'], [['A', '$20$', '${{a}}$'], ['B', '$2\\,000$', '${{eval:20*m}}$'], ['C', '$100$', '${{c}}$']]) + '\n\nOn veut estimer la probabilité que la punaise tombe pointe en haut. On garde la fréquence la plus fiable des trois. ' + DECIMAL + '\n\nCette fréquence est $?$.',
                  [var('m', '56..74'), var('a', '7..17'), var('c', '45..80')],
                  [case('{{eval:m/100;d}}', [err('{{eval:a/20;d}}', 'Série A', COURTE), err('{{eval:c/100;d}}', 'Série C', COURTE), err('{{eval:20*m}}', 'Effectif donné', NOMBRE)])],
                  ['La série la plus longue est celle de B : $2\\,000$ lancers.', '$\\dfrac{ {{eval:20*m}} }{2\\,000}={{eval:m/100;d}}$.'], H6B, distinctes('m', '5*a', 'c')),
        variation('Plusieurs personnes ont fait tourner une même roue truquée. Voici la fréquence du rouge dans chaque série.\n\n' + tableau(['Nombre de tours', 'Fréquence du rouge'], [['$5\\,000$', '${{eval:m/1000;d}}$'], ['$50$', '${{eval:a/100;d}}$'], ['$400$', '${{eval:b/1000;d}}$']]) + '\n\nLa fréquence qui donne l\'estimation la plus fiable de la probabilité du rouge est $?$.',
                  [var('m', '211..389'), var('a', '12..48'), var('b', '201..399')],
                  [case('{{eval:m/1000;d}}', [err('{{eval:a/100;d}}', 'Série la plus courte', COURTE), err('{{eval:b/1000;d}}', 'Série intermédiaire', 'Une autre série est plus longue, donc plus fiable.'), err('5000', 'Nombre de tours', 'C\'est le nombre de tours : on demande la fréquence du rouge.')])],
                  ['La fréquence la plus fiable est celle de la série la plus longue : $5\\,000$ tours.', 'On retient ${{eval:m/1000;d}}$.'], H6B, distinctes('m', '10*a', 'b') + ['mod(m,10) != 0', 'mod(b,10) != 0'])],
       [{'m': 63, 'a': 9, 'c': 58}, {'m': 287, 'a': 36, 'b': 304}], delay=60)

# --- Objectif 7 : prévoir un nombre de fois ----------------------------------------------------------------------------
H7 = 'Sur un grand nombre d\'essais, la fréquence est proche de la probabilité : quelle part des essais cela fait-il ?'
modele('O7a-probabilite-calculee', 'Prévoir combien de fois un évènement se produira : cas 1', 'La probabilité se calcule : dé, urne, pièces.', FLUCTUATION, '2-389',
       [variation('On lance ${{N}}$ fois un dé équilibré à six faces.\n\nOn peut s\'attendre à obtenir un nombre strictement supérieur à ${{m}}$ environ $?$ fois.', [var('u', '1..9'), var('N', 'eval:600*u'), var('m', '1|2|4')],
                  [case('{{eval:N*(6-m)/6}}', [err('{{eval:N/6}}', 'Une seule face', 'C\'est le nombre de fois où une face précise sort : plusieurs faces conviennent.'), err('{{eval:N*m/6}}', 'Évènement contraire', 'Tu as compté les faces qui ne conviennent pas.'), err('{{eval:N/2}}', 'Une chance sur deux', 'Compte les faces qui conviennent : ce n\'est pas la moitié des faces.')])],
                  ['${{eval:6-m}}$ faces sur $6$ conviennent : la probabilité est $\\dfrac{ {{eval:6-m}} }{6}$.', '${{N}}\\times\\dfrac{ {{eval:6-m}} }{6}={{eval:N*(6-m)/6}}$.'], H7),
        variation('Une urne contient ${{r}}$ boules rouges et ${{v}}$ boules vertes. On tire une boule au hasard, on la remet dans l\'urne, et on recommence : ${{N}}$ tirages en tout.\n\nOn peut s\'attendre à tirer une boule rouge environ $?$ fois.', [var('r', '1..9'), var('v', '1..9'), var('u', '2..9'), var('N', 'eval:100*u*(r+v)')],
                  [case('{{eval:100*u*r}}', [err('{{eval:100*u*v}}', 'Boules vertes', 'C\'est le nombre de boules vertes attendu.'), err('{{eval:N/2}}', 'Une chance sur deux', 'Les deux couleurs n\'ont pas la même chance : compte les boules.'), err('{{eval:100*u}}', 'Une seule boule', 'C\'est ce qu\'on attend pour une boule précise : il y a plusieurs boules rouges.')])],
                  ['${{r}}$ boules sur ${{eval:r+v}}$ sont rouges : la probabilité est $\\dfrac{ {{r}} }{ {{eval:r+v}} }$.', '${{N}}\\times\\dfrac{ {{r}} }{ {{eval:r+v}} }={{eval:100*u*r}}$.'], H7, ['r != v', 'r > 1', 'v > 1', 'r+v < 13', '2*r != 2']),
        variation('On lance deux pièces équilibrées en même temps, et on recommence : ${{N}}$ lancers en tout.\n\nOn peut s\'attendre à obtenir deux Pile environ $?$ fois.', [var('u', '1..9'), var('N', 'eval:1200*u')],
                  [case('{{eval:N/4}}', [err('{{eval:N/3}}', 'Trois résultats de même chance', 'Deux Pile, deux Face, un de chaque : ces trois résultats n\'ont pas la même chance.'), err('{{eval:N/2}}', 'Une seule pièce', 'C\'est ce qu\'on attend pour une seule pièce : ici, les deux doivent donner Pile.'), err('{{eval:3*N/4}}', 'Au moins un Pile', 'C\'est ce qu\'on attend pour « au moins un Pile ».')])],
                  ['Il y a quatre issues de même chance : PP, PF, FP et FF. La probabilité de deux Pile est $\\dfrac14$.', '${{N}}\\times\\dfrac14={{eval:N/4}}$.'], H7)],
       [{'u': 2, 'm': 4}, {'r': 3, 'v': 5, 'u': 4}, {'u': 2}], delay=60)

H7B = 'Estime d\'abord la probabilité par la fréquence observée.'
modele('O7b-probabilite-estimee', 'Prévoir combien de fois un évènement se produira : cas 2', 'La probabilité s\'estime d\'abord par une fréquence.', FLUCTUATION, '2-389',
       [variation('Une usine a contrôlé $2\\,000$ pièces : ${{eval:20*m}}$ avaient un défaut. Elle en fabrique maintenant ${{M}}$ autres.\n\nElle peut s\'attendre à environ $?$ pièces avec un défaut.', [var('m', '2..9'), var('u', '3..9'), var('M', 'eval:1000*u')],
                  [case('{{eval:M*m/100}}', [err('{{eval:20*m}}', 'Effectif recopié', 'C\'est le nombre de défauts sur les pièces contrôlées : le nombre de pièces a changé.'), err('{{eval:M-M*m/100}}', 'Pièces sans défaut', 'C\'est le nombre de pièces sans défaut attendu.'), err('{{eval:20*m+M-2000}}', 'Différence ajoutée', 'Les pièces en plus ne sont pas toutes défectueuses : utilise la fréquence des défauts.')])],
                  ['Fréquence des défauts : $\\dfrac{ {{eval:20*m}} }{2\\,000}={{eval:m/100;d}}$.', '${{M}}\\times{{eval:m/100;d}}={{eval:M*m/100}}$.'], H7B),
        variation('Un archer a tiré $200$ flèches : ${{eval:2*m}}$ ont atteint le centre de la cible. Il en tire ${{M}}$ autres dans les mêmes conditions.\n\nOn peut s\'attendre à ce qu\'environ $?$ flèches atteignent le centre.', [var('m', '15..45'), var('u', '3..9'), var('M', 'eval:100*u')],
                  [case('{{eval:u*m}}', [err('{{eval:2*m}}', 'Effectif recopié', 'C\'est le résultat de la première série : le nombre de flèches a changé.'), err('{{eval:M/2}}', 'Une chance sur deux', MOITIE), err('{{eval:M-u*m}}', 'Flèches manquées', 'C\'est le nombre de flèches qui n\'atteindraient pas le centre.')])],
                  ['Fréquence des flèches au centre : $\\dfrac{ {{eval:2*m}} }{200}={{eval:m/100;d}}$.', '${{M}}\\times{{eval:m/100;d}}={{eval:u*m}}$.'], H7B),
        variation('Un restaurant a servi ${{N}}$ clients : ${{k}}$ ont pris un dessert. La semaine prochaine, il attend ${{M}}$ clients.\n\nIl peut prévoir environ $?$ desserts.', [var('N', '400|500'), var('m', '30..75'), var('k', 'eval:N*m/100'), var('u', '6..12'), var('M', 'eval:100*u')],
                  [case('{{eval:u*m}}', [err('{{k}}', 'Effectif recopié', 'C\'est le nombre de desserts déjà servis : le nombre de clients a changé.'), err('{{eval:k+M-N}}', 'Différence ajoutée', 'Les clients en plus ne prendront pas tous un dessert : utilise la fréquence.'), err('{{eval:M-u*m}}', 'Clients sans dessert', 'C\'est le nombre de clients sans dessert attendu.')])],
                  ['Fréquence des desserts : $\\dfrac{ {{k}} }{ {{N}} }={{eval:m/100;d}}$.', '${{M}}\\times{{eval:m/100;d}}={{eval:u*m}}$.'], H7B, ['m != 50'])],
       [{'m': 3, 'u': 5}, {'m': 32, 'u': 6}, {'N': 400, 'm': 45, 'u': 9}], delay=75)

# --- Objectif 8 : ce qu'on peut prévoir ----------------------------------------------------------------------------------
H8 = 'Plus les essais sont nombreux, plus la fréquence est, en général, proche de la probabilité.'
LOIN = 'Cette fréquence est plus éloignée de la probabilité : elle vient plutôt d\'une série courte.'
modele('O8a-la-plus-longue-serie', 'Dire ce qu\'on peut prévoir quand on répète une expérience : cas 1', 'Relier une fréquence au nombre d\'essais.', FLUCTUATION, '2-389',
       [qcm('Trois élèves ont lancé une pièce équilibrée : l\'un $20$ fois, un autre $200$ fois, le dernier $20\\,000$ fois. Ils ont mélangé leurs fréquences de Pile.\n\nLaquelle vient, selon toute vraisemblance, des $20\\,000$ lancers ?', ['$0{,}50{{a}}$', '$0{,}5{{b}}$', '$0{,}{{c}}$'], 0, {1: LOIN, 2: LOIN},
            ['La probabilité d\'obtenir Pile est $0{,}5$.', 'La fréquence la plus proche de $0{,}5$ est $0{,}50{{a}}$ : elle vient sans doute de la série la plus longue.'], H8, [var('a', '1..4'), var('b', '4..7'), var('c', '30|35|65|70')], melanger=True),
        qcm('Une urne contient $3$ boules rouges et $7$ boules vertes. On tire une boule, on la remet, et on recommence. Trois séries ont été faites : $10$, $300$ et $30\\,000$ tirages.\n\nQuelle fréquence du rouge vient, selon toute vraisemblance, de la série de $30\\,000$ ?', ['$0{,}30{{a}}$', '$0{,}3{{b}}$', '$0{,}{{c}}$'], 0, {1: LOIN, 2: LOIN},
            ['La probabilité de tirer une boule rouge est $\\dfrac{3}{10}=0{,}3$.', 'La fréquence la plus proche de $0{,}3$ est $0{,}30{{a}}$ : elle vient sans doute de la série la plus longue.'], H8, [var('a', '1..4'), var('b', '4..6'), var('c', '1|5|6')], melanger=True),
        qcm('On a lancé une pièce équilibrée un certain nombre de fois. La fréquence de Pile est ${{eval:f/10;d}}$.\n\nQuel nombre de lancers est le plus vraisemblable ?', ['$10$', '$1\\,000$', '$100\\,000$'], 0,
            {1: 'Sur mille lancers, une fréquence aussi éloignée de la moitié serait très surprenante.', 2: 'Sur cent mille lancers, une fréquence aussi éloignée de la moitié serait très surprenante.'},
            ['${{eval:f/10;d}}$ est loin de la probabilité, $0{,}5$.', 'Un tel écart est courant sur $10$ lancers, et presque impossible sur un grand nombre de lancers.'], 'La fréquence donnée est-elle proche de $0{,}5$ ? Que peut-on en conclure ?', [var('f', '2|3|7|8')])],
       [{'a': 2, 'b': 5, 'c': 35}, {'a': 2, 'b': 5, 'c': 5}, {'f': 7}], delay=45)

modele('O8b-affirmation-juste', 'Dire ce qu\'on peut prévoir quand on répète une expérience : cas 2', 'Choisir l\'affirmation juste.', FLUCTUATION, '2-389',
       [qcm('Une pièce équilibrée vient de tomber ${{k}}$ fois de suite sur Pile. On la lance encore une fois.\n\nQuelle affirmation est juste ?', ['Pile et Face ont la même probabilité.', 'Face est plus probable, pour rattraper le retard.', 'Pile est plus probable, car la série continue.', 'On obtiendra Face à coup sûr.'], 0,
            {1: 'La pièce n\'a pas de mémoire : elle ne rattrape rien.', 2: 'Les lancers passés ne changent pas les chances du lancer suivant.', 3: 'Aucun résultat n\'est certain : Pile peut encore sortir.'},
            ['La pièce n\'a pas de mémoire : à chaque lancer, Pile et Face ont la probabilité $\\dfrac12$.'], 'Les lancers passés changent-ils la pièce ?', [var('k', '5..9')], melanger=True),
        qcm('On va lancer $10\\,000$ fois un dé équilibré à six faces. On s\'intéresse à la fréquence du $6$.\n\nQuelle affirmation est juste ?', ['Elle sera, sauf exception, proche de $\\dfrac16$.', 'Elle sera exactement égale à $\\dfrac16$.', 'On ne peut rien dire : c\'est le hasard.', 'Elle sera proche de $\\dfrac12$ : le $6$ sort ou ne sort pas.'], 0,
            {1: 'Proche ne veut pas dire égale : la fréquence varie un peu d\'une série à l\'autre.', 2: 'Un seul lancer est imprévisible, mais pas la fréquence sur un très grand nombre de lancers.', 3: 'Il y a bien deux cas, mais ils n\'ont pas la même chance : une face sur six convient.'},
            ['La probabilité d\'obtenir $6$ est $\\dfrac16$.', 'Sur un grand nombre de lancers, la fréquence est, sauf exception, proche de la probabilité, sans lui être forcément égale.'], H8, melanger=True),
        qcm('On lance ${{N}}$ fois une pièce et on obtient ${{k}}$ fois Pile.\n\nQuelle affirmation est juste ?', ['On ne peut pas conclure : la série est trop courte.', 'La pièce est truquée, car on n\'a pas eu autant de Pile que de Face.', 'La pièce est équilibrée, c\'est certain.', 'La probabilité d\'obtenir Pile est exactement ${{eval:k/N;d}}$.'], 0,
            {1: 'Même une pièce équilibrée donne rarement autant de Pile que de Face.', 2: 'Quelques lancers ne suffisent pas pour être certain que la pièce est équilibrée.', 3: 'C\'est la fréquence observée sur quelques lancers, pas la probabilité.'},
            ['Sur ${{N}}$ lancers, la fréquence varie beaucoup, même avec une pièce équilibrée.', 'Il faut un grand nombre de lancers pour conclure.'], 'Le nombre de lancers est-il assez grand pour que la fréquence soit proche de la probabilité ?', [var('N', '10|20'), var('k', 'eval:6*N/10')], melanger=True),
        qcm('On ne connaît pas la probabilité qu\'une punaise tombe pointe en haut.\n\nQuelle affirmation est juste ?', ['On peut l\'estimer en lançant la punaise un grand nombre de fois.', 'Elle est égale à $\\dfrac12$, car il y a deux issues.', 'On peut la trouver exactement avec $10$ lancers.', 'On ne pourra jamais en avoir une idée.'], 0,
            {1: 'Deux issues n\'ont pas toujours la même chance : la punaise n\'est pas symétrique.', 2: 'Dix lancers donnent une fréquence peu fiable, et jamais une valeur exacte.', 3: 'La fréquence sur un grand nombre de lancers en donne une bonne idée.'},
            ['Sur un grand nombre de lancers, la fréquence de « pointe en haut » est, sauf exception, proche de la probabilité.'], H8, melanger=True)],
       [{'k': 6}, {}, {'N': 10}, {}], delay=45)

# --- Objectif 9 : quelle expérience simule une fonction Python --------------------------------------------------------------
RANDINT = '`randint(a, b)` renvoie un entier au hasard entre `a` et `b`, bornes comprises.'
RANDOM = '`random()` renvoie un nombre au hasard entre $0$ et $1$.'
H9 = 'Combien de tirages au hasard la fonction fait-elle ? Que fait-elle ensuite des résultats ?'


def simule(code, options, erreurs, etapes, variables=()):
    return qcm(RANDINT + '\n\n' + python(code) + '\n\nQue simule cette fonction ?', options, 0, erreurs, etapes, H9, variables, melanger=True)


modele('O9a-choisir-l-experience', 'Dire quelle expérience simule une fonction Python : cas 1', 'Choisir l\'expérience simulée.', SIMULATION, '2-230',
       [simule('def essai():\n    a = randint(1, 6)\n    b = randint(1, 6)\n    return a + b', ['la somme de deux dés', 'le double du résultat d\'un dé', 'un dé à douze faces', 'le plus grand de deux dés'],
               {1: 'La fonction lance deux dés différents : les deux résultats ne sont pas forcément égaux.', 2: 'Un dé à douze faces peut donner un, et ses faces ont toutes la même chance.', 3: 'La fonction additionne les deux résultats : elle ne les compare pas.'},
               ['La fonction lance deux dés, `a` et `b`, puis renvoie leur somme.']),
        simule('def essai():\n    a = randint(1, 6)\n    return 2 * a', ['le double du résultat d\'un dé', 'la somme de deux dés', 'un dé à douze faces', 'le nombre de lancers pour avoir un double'],
               {1: 'Il n\'y a qu\'un seul tirage au hasard, donc un seul dé.', 2: 'La fonction ne renvoie que des nombres pairs : un dé à douze faces donne aussi des nombres impairs.', 3: 'La fonction ne compte pas de lancers : elle en fait un seul.'},
               ['La fonction lance un seul dé, `a`, puis renvoie son double.']),
        simule('def essai():\n    x = randint(1, {{eval:r+v}})\n    if x <= {{r}}:\n        return "rouge"\n    else:\n        return "vert"',
               ['un tirage dans une urne de ${{r}}$ boules rouges et ${{v}}$ vertes', 'un tirage dans une urne de ${{v}}$ boules rouges et ${{r}}$ vertes', 'un tirage dans une urne de ${{r}}$ boules rouges et ${{eval:r+v}}$ vertes', 'un tirage dans une urne avec autant de rouges que de vertes'],
               {1: 'Compte les valeurs de `x` qui donnent « rouge » : tu as échangé les deux couleurs.', 2: 'Le nombre total de boules est celui des valeurs possibles de `x`, pas celui des vertes.', 3: 'Les deux couleurs ne correspondent pas au même nombre de valeurs de `x`.'},
               ['`x` a ${{eval:r+v}}$ valeurs possibles, une par boule.', '${{r}}$ valeurs donnent « rouge » et les ${{v}}$ autres donnent « vert ».'], [var('r', '2..4'), var('v', '5..8')]),
        simule('def essai():\n    a = randint(0, 1)\n    b = randint(0, 1)\n    return a + b', ['le nombre de Pile en lançant deux pièces', 'le résultat d\'une seule pièce', 'un tirage au hasard entre $0$, $1$ et $2$, de même chance', 'le nombre de lancers pour avoir Pile'],
               {1: 'La fonction fait deux tirages au hasard : il y a deux pièces.', 2: 'Le résultat un s\'obtient de deux façons : il a plus de chances que les autres.', 3: 'La fonction fait toujours deux lancers : elle ne s\'arrête pas quand elle obtient Pile.'},
               ['`randint(0, 1)` simule une pièce : $1$ pour Pile, $0$ pour Face.', 'La somme de deux pièces est le nombre de Pile.'])],
       [{}, {}, {'r': 3, 'v': 5}, {}], delay=60)

H9B = 'Combien de résultats du tirage donnent cette valeur, et sur combien en tout ?'
modele('O9b-probabilite-renvoyee', 'Dire quelle expérience simule une fonction Python : cas 2', 'Probabilité que la fonction renvoie une valeur.', SIMULATION, '2-230',
       [variation(RANDINT + '\n\n' + python('def jeu():\n    x = randint(1, {{n}})\n    if x <= {{m}}:\n        return 1\n    else:\n        return 0') + '\n\n' + FORME + '\n\nLa probabilité que `jeu()` renvoie $1$ est $?$.', [var('n', '5..12'), var('m', '2..9')],
                  [case('{{eval:m/n}}', [err('1/2', 'Deux valeurs possibles', 'La fonction renvoie zéro ou un, mais ces deux valeurs n\'ont pas la même chance.'), err('{{eval:1-m/n}}', 'Évènement contraire', 'C\'est la probabilité que la fonction renvoie zéro.'), err('{{eval:(m-1)/n}}', 'Borne oubliée', 'Le signe `<=` veut dire « inférieur ou égal » : la borne convient aussi.')])],
                  ['`x` a ${{n}}$ valeurs de même chance, et ${{m}}$ d\'entre elles vérifient `x <= {{m}}`.', 'La probabilité est $\\dfrac{ {{m}} }{ {{n}} }{{if:gcd(m,n)>1|={{eval:m/n}}|}}$.'], H9B, ['m < n-1', '2*m != n', '2*m != n+1', '2*m != n+2']),
        variation(RANDOM + '\n\n' + python('def jeu():\n    if random() < {{eval:p/100;d}}:\n        return "gagné"\n    else:\n        return "perdu"').replace('{{eval:p/100;d}}', '0.{{p}}') + '\n\n' + DECIMAL + '\n\nLa probabilité que `jeu()` renvoie « perdu » est $?$.', [var('p', '11..89')],
                  [case('{{eval:1-p/100;d}}', [err('{{eval:p/100;d}}', 'Évènement contraire', 'C\'est la probabilité que la fonction renvoie « gagné ».'), err('1/2', 'Deux réponses possibles', 'Les deux réponses n\'ont pas la même chance : regarde le nombre écrit dans la condition.'), err('{{eval:100-p}}', 'Pourcentage', 'Une probabilité ne dépasse pas 1 : écris ce pourcentage sous forme décimale.')])],
                  ['`random()` est inférieur à $0{,}{{p}}$ avec la probabilité $0{,}{{p}}$ : c\'est celle de « gagné ».', 'Pour « perdu » : $1-0{,}{{p}}={{eval:1-p/100;d}}$.'], 'Quelle est la probabilité que `random()` soit plus petit que le nombre écrit dans la condition ?', ['p != 50', 'mod(p,10) != 0']),
        variation(RANDINT + '\n\n' + python('def jeu():\n    x = randint(0, {{n}})\n    return x') + '\n\n' + FORME + '\n\nLa probabilité que `jeu()` renvoie $0$ est $?$.', [var('n', '4..12')],
                  [case('{{eval:1/(n+1)}}', [err('{{eval:1/n}}', 'Zéro oublié', 'Zéro est aussi une valeur possible : compte-les toutes.'), err('0', 'Zéro impossible', 'Les deux bornes sont comprises : zéro peut sortir.'), err('{{eval:n/(n+1)}}', 'Évènement contraire', 'C\'est la probabilité de ne pas obtenir zéro.')])],
                  ['Les valeurs possibles vont de $0$ à ${{n}}$ : il y en a ${{eval:n+1}}$, de même chance.', 'La probabilité est $\\dfrac{1}{ {{eval:n+1}} }$.'], 'Compte toutes les valeurs possibles, bornes comprises.')],
       [{'n': 10, 'm': 4}, {'p': 35}, {'n': 9}], delay=60)

# --- Objectifs 10 et 11 : programmes à compléter ------------------------------------------------------------------------------
GARDE = 'Garde la ligne qui tire au hasard : ton programme est essayé avec les mêmes tirages que la solution.'
# Le juge repart de la même graine à CHAQUE essai : un dé lancé une seule fois donne toujours le même résultat. Ce qui
# décide du cas (le seuil, le nombre de faces, la probabilité) est donc un paramètre, que les essais font varier.
modele('O10a-randint', 'Écrire une fonction Python qui simule une expérience : cas 1', 'Avec randint et une condition.', SIMULATION, '2-234',
       [programme('On choisit un nombre `m`, puis on lance un dé à six faces. Si le résultat est supérieur ou égal à `m`, on gagne ${{g}}$ euros ; sinon, on perd $1$ euro.\n\nComplète la fonction `gain(m)` : elle renvoie `{{g}}` ou `-1`. ' + GARDE, 'gain',
                  'from random import randint\n\ndef gain(m):\n    de = randint(1, 6)\n    ...', 'from random import randint\n\ndef gain(m):\n    de = randint(1, 6)\n    if de >= m:\n        return {{g}}\n    else:\n        return -1',
                  ['gain(%d)' % i for i in range(1, 7)], ['On compare le résultat du dé à `m` : `if de >= m:`.', 'Si c\'est vrai, `return {{g}}` ; sinon (`else:`), `return -1`.'], 'Il y a deux cas : écris un `if … else`, avec un `return` dans chacun.', [var('g', '2..5')]),
        programme('Une urne contient `r` boules rouges et `v` boules vertes. On numérote les boules, les rouges d\'abord, et on tire un numéro `x`.\n\nComplète la fonction `tirage(r, v)` : elle renvoie $1$ si la boule est rouge, $0$ si elle est verte. ' + GARDE, 'tirage',
                  'from random import randint\n\ndef tirage(r, v):\n    x = randint(1, r + v)\n    ...', 'from random import randint\n\ndef tirage(r, v):\n    x = randint(1, r + v)\n    if x <= r:\n        return 1\n    else:\n        return 0',
                  ['tirage(%d, %d)' % (r, n - r) for n in (6, 9) for r in range(1, n)],
                  ['Les boules rouges portent les numéros de $1$ à `r`.', 'La boule est rouge quand `x <= r` : `return 1` ; sinon, `return 0`.'], 'Quels numéros portent les boules rouges ?'),
        programme('On lance deux dés à `f` faces. On marque ${{p}}$ points si les deux dés donnent le même nombre, et $0$ point sinon.\n\nComplète la fonction `points(f)`. ' + GARDE.replace('la ligne qui tire', 'les lignes qui tirent'), 'points',
                  'from random import randint\n\ndef points(f):\n    a = randint(1, f)\n    b = randint(1, f)\n    ...', 'from random import randint\n\ndef points(f):\n    a = randint(1, f)\n    b = randint(1, f)\n    if a == b:\n        return {{p}}\n    else:\n        return 0',
                  ['points(%d)' % i for i in range(2, 21)], ['Les deux dés donnent le même nombre quand `a == b`.', 'Dans ce cas, `return {{p}}` ; sinon, `return 0`.'], 'Quelle condition dit que les deux dés sont égaux ?', [var('p', '5|10|20')])],
       [{'g': 3}, {}, {'p': 10}], delay=150)

PETIT = 'Le succès correspond aux petites valeurs de `u`.'
PROBAS = ('0.05', '0.1', '0.2', '0.3', '0.4', '0.5', '0.6', '0.7', '0.8', '0.84', '0.85', '0.9', '0.95')
modele('O10b-random', 'Écrire une fonction Python qui simule une expérience : cas 2', 'Avec random et une probabilité donnée.', SIMULATION, '2-234',
       [programme(RANDOM + '\n\nUne expérience réussit avec la probabilité `p`. Complète la fonction `essai(p)` : elle renvoie $1$ en cas de succès, $0$ sinon. ' + PETIT + ' ' + GARDE, 'essai',
                  'from random import random\n\ndef essai(p):\n    u = random()\n    ...', 'from random import random\n\ndef essai(p):\n    u = random()\n    if u < p:\n        return 1\n    else:\n        return 0',
                  ['essai(%s)' % p for p in PROBAS], ['`u` est plus petit que `p` avec la probabilité `p`.', 'Donc `if u < p:`, `return 1` ; sinon, `return 0`.'], 'Quelle condition sur `u` est vraie avec la probabilité `p` ?'),
        programme(RANDOM + '\n\nUne basketteuse réussit un tir avec la probabilité `p`. Un tir réussi rapporte `m` points, un tir manqué $0$ point.\n\nComplète la fonction `tir(p, m)`, qui renvoie le nombre de points. ' + PETIT.replace('Le succès', 'Un tir réussi') + ' ' + GARDE, 'tir',
                  'from random import random\n\ndef tir(p, m):\n    u = random()\n    ...', 'from random import random\n\ndef tir(p, m):\n    u = random()\n    if u < p:\n        return m\n    else:\n        return 0',
                  ['tir(%s, %d)' % (p, 2 + i % 2) for i, p in enumerate(PROBAS)], ['`u` est plus petit que `p` avec la probabilité `p`.', 'Donc `if u < p:`, `return m` ; sinon, `return 0`.'], 'Quelle condition sur `u` est vraie avec la probabilité `p` ?')],
       [{}, {}], delay=150)

H11 = 'Compte les succès dans la boucle. Que faut-il diviser à la fin ?'
modele('O11a-experience-dans-la-boucle', 'Écrire une fonction Python qui renvoie une fréquence : cas 1', 'L\'expérience est écrite dans la boucle.', SIMULATION, '2-234',
       [programme('On lance `n` fois un dé équilibré à six faces.\n\nComplète la fonction `frequence(n)` : elle renvoie la fréquence des résultats supérieurs ou égaux à ${{m}}$. ' + GARDE, 'frequence',
                  'from random import randint\n\ndef frequence(n):\n    s = 0\n    for k in range(n):\n        de = randint(1, 6)\n        ...\n    return ...', 'from random import randint\n\ndef frequence(n):\n    s = 0\n    for k in range(n):\n        de = randint(1, 6)\n        if de >= {{m}}:\n            s = s + 1\n    return s / n',
                  ['frequence(10)', 'frequence(100)', 'frequence(1000)'], ['Dans la boucle, on compte les succès : `if de >= {{m}}:`, puis `s = s + 1`.', 'La fréquence est le nombre de succès divisé par le nombre de lancers : `return s / n`.'], H11, [var('m', '3|4|5')], exiger='boucle'),
        programme('On lance `n` fois deux pièces équilibrées ; `randint(0, 1)` donne $1$ pour Pile et $0$ pour Face.\n\nComplète la fonction `deux_pile(n)` : elle renvoie la fréquence des lancers où les deux pièces donnent Pile. ' + GARDE.replace('la ligne qui tire', 'les lignes qui tirent'), 'deux_pile',
                  'from random import randint\n\ndef deux_pile(n):\n    s = 0\n    for k in range(n):\n        a = randint(0, 1)\n        b = randint(0, 1)\n        ...\n    return ...', 'from random import randint\n\ndef deux_pile(n):\n    s = 0\n    for k in range(n):\n        a = randint(0, 1)\n        b = randint(0, 1)\n        if a + b == 2:\n            s = s + 1\n    return s / n',
                  ['deux_pile(10)', 'deux_pile(100)', 'deux_pile(1000)'], ['Les deux pièces donnent Pile quand `a + b == 2` (ou `a == 1 and b == 1`) : on ajoute alors $1$ à `s`.', 'La fréquence est `s / n`.'], H11, exiger='boucle')],
       [{'m': 5}, {}], delay=180)

modele('O11b-fonction-a-appeler', 'Écrire une fonction Python qui renvoie une fréquence : cas 2', 'L\'expérience est dans une autre fonction, à appeler.', SIMULATION, '2-234',
       [programme('La fonction `somme()` lance deux dés et renvoie leur somme.\n\nComplète la fonction `frequence(n)` : elle appelle `n` fois `somme()` et renvoie la fréquence du résultat ${{s}}$. Ne change pas la fonction `somme`.', 'frequence',
                  'from random import randint\n\ndef somme():\n    a = randint(1, 6)\n    b = randint(1, 6)\n    return a + b\n\ndef frequence(n):\n    e = 0\n    for k in range(n):\n        ...\n    return ...',
                  'from random import randint\n\ndef somme():\n    a = randint(1, 6)\n    b = randint(1, 6)\n    return a + b\n\ndef frequence(n):\n    e = 0\n    for k in range(n):\n        if somme() == {{s}}:\n            e = e + 1\n    return e / n',
                  ['frequence(10)', 'frequence(100)', 'frequence(1000)'], ['À chaque tour, `somme()` lance deux nouveaux dés : `if somme() == {{s}}:`, puis `e = e + 1`.', 'La fréquence est `e / n`.'], H11 + ' N\'oublie pas les parenthèses pour appeler `somme()`.', [var('s', '6|7|8')], exiger='boucle'),
        programme('La fonction `tir()` renvoie $1$ si le tir est réussi, $0$ sinon.\n\nComplète la fonction `frequence(n)` : elle appelle `n` fois `tir()` et renvoie la fréquence des tirs réussis. Ne change pas la fonction `tir`.', 'frequence',
                  'from random import random\n\ndef tir():\n    if random() < 0.{{p}}:\n        return 1\n    else:\n        return 0\n\ndef frequence(n):\n    s = 0\n    for k in range(n):\n        ...\n    return ...',
                  'from random import random\n\ndef tir():\n    if random() < 0.{{p}}:\n        return 1\n    else:\n        return 0\n\ndef frequence(n):\n    s = 0\n    for k in range(n):\n        s = s + tir()\n    return s / n',
                  ['frequence(10)', 'frequence(100)', 'frequence(1000)'], ['`tir()` vaut $1$ quand le tir est réussi : `s = s + tir()` compte les tirs réussis.', 'La fréquence est `s / n`.'], H11, [var('p', '3|4|6|7')], exiger='boucle')],
       [{'s': 7}, {'p': 6}], delay=180)

# --- Objectif 12 : de quel nombre s'approche la fréquence ------------------------------------------------------------------------
PROCHE = '\n\nQuand `n` est très grand, `f(n)` renvoie, sauf exception, un nombre proche de $?$.'
H12 = 'La fonction compte des succès et divise par `n` : quelle est la probabilité d\'un succès ?'
COMPTE = 'La fonction renvoie une fréquence, pas un nombre de succès : elle divise par `n`.'


def boucle(tirages, condition):
    return python('def f(n):\n    s = 0\n    for k in range(n):\n' + ''.join('        %s\n' % t for t in tirages) + '        if %s:\n            s = s + 1\n    return s / n' % condition)


modele('O12a-un-tirage-par-tour', 'Trouver de quel nombre s\'approche la fréquence d\'une simulation : cas 1', 'Un seul tirage à chaque tour.', SIMULATION, '2-392',
       [variation(RANDINT + '\n\n' + boucle(['x = randint(1, {{n}})'], 'x > {{m}}') + '\n\n' + FORME + PROCHE, [var('n', '6|8|10|12'), var('m', '2..9')],
                  [case('{{eval:(n-m)/n}}', [err('{{eval:m/n}}', 'Évènement contraire', 'Tu as compté les valeurs qui ne vérifient pas la condition.'), err('{{eval:(n-m+1)/n}}', 'Borne comptée', 'Le signe `>` est strict : la borne ne convient pas.'), err('1/2', 'Une chance sur deux', 'La condition est vraie ou fausse, mais ces deux cas n\'ont pas la même chance.')])],
                  ['Un succès a lieu quand `x > {{m}}` : ${{eval:n-m}}$ valeurs sur ${{n}}$.', '`f(n)` est une fréquence, proche de la probabilité : $\\dfrac{ {{eval:n-m}} }{ {{n}} }{{if:gcd(m,n)>1|={{eval:(n-m)/n}}|}}$.'], H12, ['m < n-1', '2*m != n', '2*m != n+1', '2*m != n+2']),
        variation(RANDOM + '\n\n' + boucle(['u = random()'], 'u < 0.{{p}}') + '\n\n' + DECIMAL + PROCHE, [var('p', '15|25|35|45|65|75|85')],
                  [case('{{eval:p/100;d}}', [err('{{eval:1-p/100;d}}', 'Évènement contraire', 'C\'est la probabilité que la condition soit fausse.'), err('1/2', 'Une chance sur deux', 'La condition est vraie ou fausse, mais ces deux cas n\'ont pas la même chance.'), err('{{p}}', 'Nombre de succès', COMPTE)])],
                  ['Un succès a lieu quand `u < 0.{{p}}`, avec la probabilité $0{,}{{p}}$.', '`f(n)` est une fréquence, proche de cette probabilité.'], H12),
        variation(RANDINT + '\n\n' + boucle(['x = randint(1, 6)'], 'x != {{m}}') + '\n\n' + FORME + PROCHE, [var('m', '1..6')],
                  [case('{{eval:5/6}}', [err('{{eval:1/6}}', 'Égal au lieu de différent', 'Le signe `!=` veut dire « différent de ».'), err('1/2', 'Une chance sur deux', 'Une face est exclue, les cinq autres conviennent.'), err('5', 'Nombre de faces', COMPTE)])],
                  ['Un succès a lieu quand le dé ne donne pas ${{m}}$. Cela fait $5$ faces sur $6$.', '`f(n)` est une fréquence, proche de la probabilité $\\dfrac56$.'], H12)],
       [{'n': 10, 'm': 4}, {'p': 35}, {'m': 4}], delay=75)

modele('O12b-deux-tirages-par-tour', 'Trouver de quel nombre s\'approche la fréquence d\'une simulation : cas 2', 'Deux tirages à chaque tour : deux dés, deux pièces.', SIMULATION, '2-392',
       [variation(RANDINT + '\n\n' + boucle(['a = randint(1, 6)', 'b = randint(1, 6)'], 'a + b == {{s}}') + '\n\n' + FORME + PROCHE, [var('s', '3|4|5|9|10|11'), var('c', 'eval:6-abs(s-7)')],
                  [case('{{eval:c/36}}', [err('{{eval:1/11}}', 'Sommes de même chance', 'Les onze sommes possibles n\'ont pas la même chance : compte les couples de dés.'), err('{{eval:1/36}}', 'Un seul couple', 'Plusieurs couples de dés donnent cette somme.'), err('{{eval:c/12}}', 'Douze issues', 'Avec deux dés, il y a six fois six couples possibles, pas douze.')])],
                  ['Avec deux dés, il y a $6\\times6=36$ couples de même chance. La somme ${{s}}$ s\'obtient avec ${{c}}$ couples.', '`f(n)` est proche de $\\dfrac{ {{c}} }{36}={{eval:c/36}}$.'], H12 + ' Compte les couples de dés.'),
        variation('`randint(0, 1)` simule une pièce équilibrée : $1$ pour Pile, $0$ pour Face.\n\n' + boucle(['a = randint(0, 1)', 'b = randint(0, 1)'], 'a + b == {{t}}') + '\n\n' + FORME + PROCHE, [var('t', '0|2')],
                  [case('{{eval:1/4}}', [err('1/3', 'Trois résultats de même chance', 'Les sommes zéro, un et deux n\'ont pas la même chance : compte les couples de pièces.'), err('1/2', 'Une seule pièce', 'La condition porte sur les deux pièces à la fois.'), err('3/4', 'Évènement contraire', 'C\'est la probabilité que la condition soit fausse.')])],
                  ['Il y a quatre issues de même chance : PP, PF, FP et FF. La somme vaut ${{t}}$ dans un seul cas, {{if:t==2|PP|FF}}.', '`f(n)` est proche de $\\dfrac14$.'], H12 + ' Écris les quatre issues.'),
        variation(RANDINT + '\n\n' + boucle(['a = randint(1, {{n}})', 'b = randint(1, {{n}})'], 'a == b') + '\n\n' + FORME + PROCHE, [var('n', '4|5|6|8|10')],
                  [case('{{eval:1/n}}', [err('{{eval:1/n^2}}', 'Un seul couple', 'Plusieurs couples ont deux nombres égaux : compte-les tous.'), err('1/2', 'Égaux ou non', 'Les deux nombres sont égaux ou non, mais ces deux cas n\'ont pas la même chance.'), err('{{eval:(n-1)/n}}', 'Évènement contraire', 'C\'est la probabilité que les deux nombres soient différents.')])],
                  ['Il y a ${{n}}\\times{{n}}={{eval:n^2}}$ couples de même chance, et ${{n}}$ couples de nombres égaux.', '`f(n)` est proche de $\\dfrac{ {{n}} }{ {{eval:n^2}} }=\\dfrac{1}{ {{n}} }$.'], H12 + ' Compte les couples de deux nombres égaux.')],
       [{'s': 5}, {'t': 2}, {'n': 6}], delay=90)
