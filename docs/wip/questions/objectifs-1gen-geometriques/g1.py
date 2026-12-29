"""Écrit les 16 modèles neufs du groupe « Suites géométriques » (objectifs 1 à 7), 1re générale.

Usage : python3 docs/wip/questions/objectifs-1gen-geometriques/g1.py scripts/questions/1gen-objectifs-geometriques-suites
"""
import sys

from commun import (DEF, G, GE, GRAPHE, N, SENS3, TERME, case, cocher, courbe, dec, distinctes, err, groupe, qcm, recurrence, spec, suite,
                    var, variation)

modele = groupe(sys.argv[1], GE, G)
LA = 'La suite $u$ est géométrique'

# --- Objectif 1 : reconnaître -------------------------------------------------------------------------
C1 = 'Coche les suites géométriques.'
H1 = 'Une suite est géométrique quand on multiplie toujours par le même nombre pour passer d\'un terme au suivant.'
T1 = 'Repérer les suites géométriques : cas %d'
A, B, C = var('a', '2..9'), var('b', '7|9'), var('c', '2|4|5')
modele('O1a-reconnaitre-formules', T1 % 1, 'Formules explicites, notation u(n).', '1GEN-028',
       [cocher(C1, ['$u(n)={{a}}\\times{{c}}^n$', '$u(n)=\\dfrac{ {{a}} }{ {{b}}^n}$', '$u(n)={{c}}^n+{{a}}$', '$u(n)={{a}}n^2$', '$u(n)={{a}}+{{b}}n$'],
               [('Ajout après la puissance', 'Le nombre ajouté change tout : calcule trois termes.'), ('n sous la puissance', 'Le rang $n$ doit être en exposant.'),
                ('Suite arithmétique', 'Ici, on ajoute toujours le même nombre.')], [A, B, C],
               ['$u(n)={{a}}\\times{{c}}^n$ : on multiplie par ${{c}}$ à chaque rang. $u(n)=\\dfrac{ {{a}} }{ {{b}}^n}$ : on divise par ${{b}}$, c\'est-à-dire qu\'on multiplie par $\\dfrac{1}{ {{b}} }$.',
                'Pour les autres, on ne multiplie pas toujours par le même nombre.'], H1),
        cocher(C1, ['$u(n)=0{,}{{c}}^n$', '$u(n)=\\dfrac{ {{c}}^n}{ {{b}} }$', '$u(n)=n\\times{{c}}^n$', '$u(n)={{c}}^n+n$', '$u(n)=\\dfrac{ {{a}} }{n+1}$'],
               [('Facteur n', 'Le facteur $n$ change à chaque rang : calcule trois termes.'), ('Rang ajouté', 'On ajoute $n$ : calcule trois termes.'),
                ('n au dénominateur', 'Ce n\'est pas une puissance : calcule trois termes.')], [A, B, C],
               ['$u(n)=0{,}{{c}}^n$ : on multiplie par $0{,}{{c}}$ à chaque rang. $u(n)=\\dfrac{ {{c}}^n}{ {{b}} }$ : on multiplie par ${{c}}$.',
                'Pour les autres, on ne multiplie pas toujours par le même nombre.'], H1)],
       [{'a': 5, 'b': 7, 'c': 2}] * 2, noeud=DEF, delay=60)
modele('O1b-reconnaitre-recurrences', T1 % 2, 'Relations de récurrence, notation u(n).', '1GEN-028',
       [cocher(C1, ['$u(0)={{a}}$ et $u(n+1)={{c}}\\times u(n)$', '$u(0)={{b}}$ et $u(n+1)=\\dfrac{u(n)}{ {{c}} }$', '$u(0)={{a}}$ et $u(n+1)={{c}}\\times u(n)+{{b}}$',
                    '$u(0)={{b}}$ et $u(n+1)=u(n)+{{c}}$', '$u(0)={{a}}$ et $u(n+1)=(n+1)\\times u(n)$'],
               [('Multiplication et ajout', 'On ajoute aussi un nombre : le quotient de deux termes change.'), ('Suite arithmétique', 'Ici, on ajoute toujours le même nombre.'),
                ('Facteur variable', 'On multiplie par $1$, puis par $2$, puis par $3$ : le facteur change.')], [A, B, C],
               ['$u(n+1)={{c}}\\times u(n)$ : raison ${{c}}$. $u(n+1)=\\dfrac{u(n)}{ {{c}} }$ : raison $\\dfrac{1}{ {{c}} }$.', 'Dans les autres, le quotient de deux termes qui se suivent change.'], H1),
        cocher(C1, ['$u(0)={{a}}$ et $u(n+1)=u(n)+0{,}{{c}}\\times u(n)$', '$u(0)={{b}}$ et $u(n+1)=\\dfrac{ {{c}} }{ {{b}} }\\times u(n)$', '$u(0)={{b}}$ et $u(n+1)=u(n)\\times u(n)$',
                    '$u(0)={{a}}$ et $u(n+1)=\\dfrac{u(n)}{ {{c}} }+{{b}}$', '$u(0)={{a}}$ et $u(n+1)=u(n)+0{,}{{c}}$'],
               [('Carré', 'On multiplie par le terme lui-même, qui change à chaque étape.'), ('Division et ajout', 'On ajoute aussi un nombre : calcule trois termes.'),
                ('Suite arithmétique', 'Ici, on ajoute toujours le même nombre.')], [A, B, C],
               ['$u(n)+0{,}{{c}}\\times u(n)=1{,}{{c}}\\times u(n)$ : raison $1{,}{{c}}$.', '$u(n+1)=\\dfrac{ {{c}} }{ {{b}} }\\times u(n)$ : raison $\\dfrac{ {{c}} }{ {{b}} }$.',
                'Dans les autres, le quotient de deux termes qui se suivent change.'], H1, ['a*(c-1) != b*c'])],
       [{'a': 5, 'b': 7, 'c': 2}] * 2, noeud=DEF, delay=60)


def liste(*termes):
    return ' ; '.join(f'${t}$' for t in termes)


def fois(lettre, *facteurs):
    return liste(*['{{eval:%d*%s}}' % (f, lettre) for f in facteurs])


Q1 = 'Voici les quatre premiers termes de cinq suites. Coche celles qui peuvent être géométriques.'
AB1 = [var('a', '2..6'), var('b', '2..6')]
modele('O1c-reconnaitre-listes', T1 % 3, 'Listes de premiers termes.', '1GEN-028',
       [cocher(Q1, [liste('{{a}}', '{{eval:a*q}}', '{{eval:a*q^2}}', '{{eval:a*q^3}}'), fois('b', 8, 4, 2, 1), fois('a', 1, 2, 3, 4), fois('b', 1, 2, 6, 24), fois('a', 1, 4, 9, 16)],
               [('Suite arithmétique', 'On ajoute toujours le même nombre.'), ('Facteurs qui changent', 'Calcule tous les quotients, pas seulement le premier.'), ('Carrés', 'Calcule tous les quotients : ils changent.')],
               AB1 + [var('q', '3|4|5')], ['De ${{a}}$ à ${{eval:a*q^3}}$, on multiplie par ${{q}}$ à chaque fois. De ${{eval:8*b}}$ à ${{b}}$, on multiplie par $0{,}5$ à chaque fois.', 'Dans les autres, le quotient de deux termes qui se suivent change.'],
               'Calcule les trois quotients de chaque liste.'),
        cocher(Q1, [fois('b', 8, 12, 18, 27), fois('a', 1000, 900, 810, 729), fois('a', 100, 90, 80, 70), fois('b', 5, 10, 20, 50), fois('b', 2, 4, 7, 11)],
               [('Suite arithmétique', 'On retire toujours le même nombre.'), ('Dernier facteur différent', 'Calcule tous les quotients, jusqu\'au dernier.'), ('Écarts qui grandissent', 'L\'écart grandit, mais le quotient change aussi.')],
               AB1, ['De ${{eval:8*b}}$ à ${{eval:27*b}}$, on multiplie par $1{,}5$ à chaque fois. De ${{eval:1000*a}}$ à ${{eval:729*a}}$, on multiplie par $0{,}9$ à chaque fois.', 'Dans les autres, le quotient de deux termes qui se suivent change.'],
               'Calcule les trois quotients de chaque liste.')],
       [{'a': 5, 'b': 3, 'q': 3}, {'a': 5, 'b': 3}], noeud=DEF, delay=90)

# --- Objectif 2 : raison --------------------------------------------------------------------------------
RAISON = '\n\nSa raison est $?$.'
T2 = 'Calculer la raison d\'une suite géométrique : cas %d'


def deux_termes(raisons, erreurs):
    return variation(LA + ', avec $u({{p}})={{c}}$ et $u({{eval:p+1}})={{f;d}}$.' + RAISON, [var('q', raisons), var('p', '0..9'), var('m', '1..20'), var('c', 'eval:20*m'), var('f', 'eval:c*q')],
                     [dec('{{q;d}}', [err('{{eval:1/q}}', 'Quotient inversé', 'Divise un terme par celui qui le précède, pas l\'inverse.'), err('{{eval:f-c;d}}', 'Écart', 'C\'est l\'écart entre les deux termes : cherche par combien on multiplie.')] + erreurs)],
                     ['La raison est le quotient d\'un terme par celui qui le précède : $\\dfrac{ {{f;d}} }{ {{c}} }={{q;d}}$.'], 'Par combien multiplie-t-on le premier de ces deux termes pour obtenir le second ?')


modele('O2a-raison-deux-termes', T2 % 1, 'Deux termes qui se suivent, raison décimale.', '1GEN-028',
       [deux_termes('1.2|1.25|1.4|1.5|2.5', [err('{{eval:q-1;d}}', 'Taux de hausse', 'C\'est la part ajoutée : la raison donne le terme entier.')]),
        deux_termes('0.2|0.4|0.6|0.75|0.8', [err('{{eval:1-q;d}}', 'Taux de baisse', 'C\'est la part retirée : la raison donne ce qui reste.')])],
       [{'q': '1.5', 'p': 3, 'm': 2}, {'q': '0.8', 'p': 3, 'm': 2}], noeud=DEF, delay=60)
FACTEUR = 'C\'est un nombre fixe, pas la raison : cherche ce qui est élevé à la puissance $n$.'
H2 = 'Que devient $u(n)$ quand $n$ augmente de $1$ ?'
modele('O2b-raison-formule', T2 % 2, 'Par la formule explicite.', '1GEN-028',
       [variation(suite('{{a}}\\times{{q;d}}^n') + RAISON, [var('a', '2..9'), var('q', '0.3|0.8|1.1|1.5')],
                  [dec('{{q;d}}', [err('{{a}}', 'Premier terme', FACTEUR), err('{{eval:a*q;d}}', 'Terme de rang 1', 'C\'est le terme de rang $1$, pas la raison.'), err('{{eval:1/q}}', 'Inverse', 'À chaque rang, on multiplie par la raison, on ne divise pas.')])],
                  ['Quand $n$ augmente de $1$, on multiplie une fois de plus par ${{q;d}}$ : la raison est ${{q;d}}$.'], H2),
        variation(suite('\\dfrac{ {{a}} }{ {{q}}^n}') + RAISON, [var('a', '2..9'), var('q', '2|4|5|10')],
                  [dec('{{eval:1/q}}', [err('{{q}}', 'Inverse', 'La puissance est au dénominateur : à chaque rang, on divise par ${{q}}$.'), err('{{a}}', 'Premier terme', FACTEUR), err('{{eval:a/q}}', 'Terme de rang 1', 'C\'est le terme de rang $1$, pas la raison.')])],
                  ['Quand $n$ augmente de $1$, on divise par ${{q}}$, c\'est-à-dire qu\'on multiplie par $\\dfrac{1}{ {{q}} }$.', 'La raison est $\\dfrac{1}{ {{q}} }={{eval:1/q;d}}$.'], H2, ['a != q', 'a != q^2']),
        variation(suite('\\dfrac{ {{q}}^n}{ {{a}} }') + RAISON, [var('a', '2..9'), var('q', '3..9')],
                  [case('{{q}}', [err('{{a}}', 'Dénominateur', FACTEUR), err('{{eval:q/a}}', 'Terme de rang 1', 'C\'est le terme de rang $1$, pas la raison.'), err('{{eval:1/a}}', 'Premier terme', 'C\'est le terme de rang $0$, pas la raison.')])],
                  ['Quand $n$ augmente de $1$, on multiplie une fois de plus par ${{q}}$ : la raison est ${{q}}$.'], H2, ['a != q', 'q != a^2'])],
       [{'a': 5, 'q': '0.8'}, {'a': 3, 'q': 4}, {'a': 5, 'q': 3}], noeud=DEF, delay=45)

# --- Objectif 3 : terme général ----------------------------------------------------------------------------
V = 'Vérifie ta formule avec le premier terme donné.'
T3 = 'Exprimer une suite géométrique en fonction de n : cas %d'
ARITH = 'On multiplie par la raison, on ne l\'ajoute pas.'


def depuis_recurrence(premier, raison):
    return variation(recurrence('{{a}}', '{{q;d}}\\times u(n)') + N, [premier, raison],
                     [case('{{a}}\\times{{q;d}}^n', [err('{{a}}+{{q;d}}n', 'Suite arithmétique', ARITH), err('{{eval:a*q;d}}^n', 'Produit élevé à la puissance', 'Seule la raison est élevée à la puissance, pas le premier terme.'),
                                                     err('{{a}}\\times{{q;d}}^{n+1}', 'Rang décalé', V)])],
                     ['La suite est géométrique, de premier terme $u(0)={{a}}$ et de raison ${{q;d}}$.', 'De $u(0)$ à $u(n)$, on multiplie $n$ fois par ${{q;d}}$ : $u(n)={{a}}\\times{{q;d}}^n$.'],
                     'De $u(0)$ à $u(n)$, combien de fois multiplie-t-on par la raison ?', ['a != q'])


modele('O3a-terme-general-recurrence', T3 % 1, 'Premier terme u(0) et relation de récurrence.', '1GEN-029',
       [depuis_recurrence(var('a', '2..9'), var('q', '2..9')), depuis_recurrence(var('a', '10..90'), var('q', '0.5|0.8|1.2|1.5'))],
       [{'a': 5, 'q': 3}, {'a': 20, 'q': '0.8'}], noeud=TERME, delay=45)


def depuis_un(premier, raison):
    return variation(LA + ', de premier terme $u(1)={{c}}$ et de raison ${{q;d}}$.' + N, [premier, raison],
                     [case('{{c}}\\times{{q;d}}^{n-1}', [err('{{c}}\\times{{q;d}}^n', 'Départ au rang 0', 'Le premier terme est de rang $1$ : vérifie ta formule avec lui.'), err('{{c}}\\times{{q;d}}^{n+1}', 'Signe du décalage', V),
                                                         err('{{c}}+{{q;d}}(n-1)', 'Suite arithmétique', ARITH)])],
                     ['De $u(1)$ à $u(n)$, on multiplie $n-1$ fois par ${{q;d}}$.', '$u(n)={{c}}\\times{{q;d}}^{n-1}$.'], 'De $u(1)$ à $u(n)$, combien de fois multiplie-t-on par la raison ?', ['c != q'])


modele('O3b-terme-general-rang-un', T3 % 2, 'Premier terme u(1) et raison.', '1GEN-029',
       [depuis_un(var('c', '2..9'), var('q', '2..9')), depuis_un(var('c', '10..90'), var('q', '0.4|0.9|1.1|1.5'))],
       [{'c': 5, 'q': 3}, {'c': 20, 'q': '0.9'}], noeud=TERME, delay=45)


def depuis_deux(premier, raison, calcul, conditions=()):
    return variation(LA + ', avec $u(0)={{c}}$ et $u(1)={{f}}$.' + N, [raison] + premier + [var('f', 'eval:c*q')],
                     [case('{{c}}\\times{{q;d}}^n', [err('{{f}}\\times{{q;d}}^n', 'Mauvais terme de départ', V), err('{{c}}{{eval:f-c;+}}n', 'Suite arithmétique', 'La suite est géométrique : cherche par combien on multiplie.'),
                                                     err('{{c}}\\times({{eval:1/q}})^n', 'Quotient inversé', 'Pour trouver la raison, divise un terme par celui qui le précède.')])],
                     ['La raison est $\\dfrac{ {{f}} }{ {{c}} }={{q;d}}$.', '$u(n)={{c}}\\times{{q;d}}^n$.'], 'Trouve d\'abord la raison.', list(conditions))


modele('O3c-terme-general-deux-termes', T3 % 3, 'Deux premiers termes, sans la raison.', '1GEN-029',
       [depuis_deux([var('c', '2..9')], var('q', '2..9'), None), depuis_deux([var('m', '1..9'), var('c', 'eval:20*m')], var('q', '0.4|0.6|0.75|1.2|1.5'), None),
        variation(LA + ', avec $u(1)={{c}}$ et $u(2)={{f}}$.' + N, [var('q', '2..9'), var('c', '2..9'), var('f', 'eval:c*q')],
                  [case('{{c}}\\times{{q}}^{n-1}', [err('{{c}}\\times{{q}}^n', 'Départ au rang 0', 'Le premier terme donné est de rang $1$ : vérifie ta formule avec lui.'), err('{{c}}\\times{{q}}^{n+1}', 'Signe du décalage', V),
                                                    err('{{c}}{{eval:f-c;+}}(n-1)', 'Suite arithmétique', 'La suite est géométrique : cherche par combien on multiplie.')])],
                  ['La raison est $\\dfrac{ {{f}} }{ {{c}} }={{q}}$.', 'De $u(1)$ à $u(n)$, on multiplie $n-1$ fois par ${{q}}$ : $u(n)={{c}}\\times{{q}}^{n-1}$.'], 'Trouve d\'abord la raison, puis regarde le rang du premier terme donné.')],
       [{'q': 3, 'c': 5}, {'q': '0.6', 'm': 2}, {'q': 3, 'c': 5}], noeud=TERME, delay=60)

# --- Objectif 4 : n'importe quel terme --------------------------------------------------------------------------
T4 = 'Calculer un terme d\'une suite géométrique à termes positifs : cas %d'
PAS = 'Compte les étapes : c\'est la différence des deux rangs.'


def eloigne(rang, pas, moins, plus, k):
    r = {x: 'round(a*q^(%s))' % x for x in (pas, moins, plus)}
    return variation(recurrence('{{a}}', '{{q;d}}\\times u(n)', rang) + '\n\nArrondi à l\'unité : $u({{k}})\\approx ?$', [var('m', '4..18'), var('a', 'eval:50*m'), var('q', '0.85|0.9|1.05|1.1|1.15|1.2'), var('k', k)],
                     [case('{{eval:%s}}' % r[pas], [err('{{eval:round(a*q*(%s))}}' % pas, 'Produit au lieu d\'une puissance', 'Multiplier plusieurs fois par la raison, c\'est une puissance.'),
                                                    err('{{eval:%s}}' % r[moins], 'Une étape oubliée', PAS), err('{{eval:%s}}' % r[plus], 'Une étape de trop', PAS)])],
                     ['De $u(%d)$ à $u({{k}})$, on multiplie ${{eval:%s}}$ fois par ${{q;d}}$.' % (rang, pas), '$u({{k}})={{a}}\\times{{q;d}}^{ {{eval:%s}} }\\approx{{eval:%s}}$.' % (pas, r[pas])],
                     'Combien de fois multiplie-t-on par la raison ? Utilise la touche puissance de la calculatrice.', distinctes(r[pas], 'round(a*q*(%s))' % pas, r[moins], r[plus]))


modele('O4a-terme-recurrence-rang-eloigne', T4 % 1, 'Relation de récurrence, rang éloigné, à la calculatrice.', '1GEN-057',
       [eloigne(0, 'k', 'k-1', 'k+1', '8..15'), eloigne(1, 'k-1', 'k-2', 'k', '9..16')], [{'m': 4, 'q': '1.1', 'k': 10}, {'m': 10, 'q': '0.9', 'k': 12}], delay=75)
modele('O4b-terme-rang-plus-petit', T4 % 2, 'Rang plus petit que celui du terme donné.', '1GEN-057',
       [variation(LA + ' de raison ${{q}}$, et $u({{eval:p+d}})={{f}}$.\n\n$u({{p}})=?$', [var('q', '2|3|5'), var('p', '1..9'), var('d', '3..4'), var('c', '2..9'), var('f', 'eval:c*q^d')],
                  [case('{{c}}', [err('{{eval:c*q}}', 'Une étape oubliée', PAS), err('{{eval:c*q^(d-1)}}', 'Une seule étape', 'Il y a plusieurs étapes entre les deux rangs.'), err('{{eval:f*q^d}}', 'Mauvais sens', 'Le rang diminue : on ne multiplie pas par la raison, on divise.')])],
                  ['De $u({{p}})$ à $u({{eval:p+d}})$, on multiplie ${{d}}$ fois par ${{q}}$. Dans l\'autre sens, on divise.', '$u({{p}})=\\dfrac{ {{f}} }{ {{q}}^{ {{d}} }}={{c}}$.'], 'Le rang diminue : que fait-on à chaque étape ?'),
        variation(LA + ' de raison $0{,}5$, et $u({{eval:p+d}})={{f}}$.\n\n$u({{p}})=?$', [var('p', '1..9'), var('d', '3..4'), var('f', '3..19')],
                  [case('{{eval:f*2^d}}', [err('{{eval:f/2^d}}', 'Mauvais sens', 'Le rang diminue : on ne multiplie pas par la raison, on divise.'), err('{{eval:f*2^(d-1)}}', 'Une étape oubliée', PAS), err('{{eval:2*f}}', 'Une seule étape', 'Il y a plusieurs étapes entre les deux rangs.')])],
                  ['De $u({{p}})$ à $u({{eval:p+d}})$, on multiplie ${{d}}$ fois par $0{,}5$. Dans l\'autre sens, on divise par $0{,}5$, c\'est-à-dire qu\'on multiplie par $2$.', '$u({{p}})={{f}}\\times2^{ {{d}} }={{eval:f*2^d}}$.'],
                  'Le rang diminue : que fait-on à chaque étape ?')],
       [{'q': 3, 'p': 4, 'd': 3, 'c': 5}, {'p': 4, 'd': 3, 'f': 7}], delay=60)


def sans_raison(raison, premier):
    return variation(LA + ', avec $u({{p}})={{c}}$ et $u({{eval:p+1}})={{f}}$.\n\n$u({{eval:p+1+d}})=?$', [raison, var('p', '1..9'), var('d', '2..3')] + premier + [var('f', 'eval:c*q')],
                     [case('{{eval:f*q^d}}', [err('{{eval:f+d*(f-c)}}', 'Suite arithmétique', 'La suite est géométrique : cherche par combien on multiplie.'), err('{{eval:f*q^(d-1)}}', 'Une étape oubliée', PAS), err('{{eval:f*q^(d+1)}}', 'Une étape de trop', PAS)])],
                     ['La raison est $\\dfrac{ {{f}} }{ {{c}} }={{q;d}}$.', '$u({{eval:p+1+d}})={{f}}\\times{{q;d}}^{ {{d}} }={{eval:f*q^d}}$.'], 'Trouve d\'abord la raison.', distinctes('f*q^d', 'f+d*(f-c)', 'f*q^(d-1)', 'f*q^(d+1)'))


modele('O4c-terme-sans-la-raison', T4 % 3, 'Deux termes donnés, sans la raison.', '1GEN-057',
       [sans_raison(var('q', '2|3'), [var('c', '2..9')]), sans_raison(var('q', '0.5|1.5'), [var('m', '1..6'), var('c', 'eval:32*m')])],
       [{'q': 3, 'p': 4, 'd': 2, 'c': 5}, {'q': '1.5', 'p': 4, 'd': 2, 'm': 1}], delay=75)

# --- Objectif 5 : sens de variation ---------------------------------------------------------------------------------
H5 = 'Par quel nombre multiplie-t-on pour passer d\'un terme au suivant ?'
COMPARE = 'Calcule les deux premiers termes, puis compare-les.'
NI = 'Tous les termes sont positifs et on multiplie toujours par le même nombre : le sens ne change pas.'


def sens(definition, juste, message, variables, etape):
    noms = {0: 'Croissante', 1: 'Décroissante'}
    return qcm(definition + '\n\nLa suite $u$ est :', SENS3, juste, {1 - juste: (noms[1 - juste], message), 2: ('Ni l\'une ni l\'autre', NI)}, variables, [etape], H5)


modele('O5a-sens-formule-ou-recurrence', 'Trouver le sens de variation d\'une suite géométrique à termes positifs', 'Division, premier terme plus petit que 1, pourcentage.', '1GEN-030',
       [sens(suite('\\dfrac{ {{a}} }{ {{q}}^n}'), 1, 'On divise par ${{q}}$ à chaque rang.', [var('a', '2..90'), var('q', '2..9')], 'On divise par ${{q}}$ à chaque rang : la raison $\\dfrac{1}{ {{q}} }$ est plus petite que $1$, la suite est décroissante.'),
        sens(suite('0{,}{{a}}\\times{{q}}^n'), 0, 'C\'est la raison qu\'on compare à $1$, pas le premier terme.', [var('a', '1..9'), var('q', '2..5')], 'La raison ${{q}}$ est plus grande que $1$ et les termes sont positifs : la suite est croissante.'),
        sens(recurrence('{{eval:10*a}}', 'u(n)+0{,}0{{t}}\\times u(n)'), 0, COMPARE, [var('a', '10..90'), var('t', '1..9')], '$u(n+1)=1{,}0{{t}}\\times u(n)$ : la raison est plus grande que $1$ et les termes sont positifs, la suite est croissante.'),
        sens(recurrence('{{eval:10*a}}', 'u(n)-0{,}{{t}}\\times u(n)'), 1, COMPARE, [var('a', '10..90'), var('t', '1..9')], '$u(n+1)={{eval:1-t/10;d}}\\times u(n)$ : la raison est plus petite que $1$ et les termes sont positifs, la suite est décroissante.')],
       [{'a': 50, 'q': 3}, {'a': 5, 'q': 3}, {'a': 50, 't': 4}, {'a': 50, 't': 4}], delay=45)

# --- Objectif 6 : placer ------------------------------------------------------------------------------------------------
LETTRES = 'ABCD'
MONTE, DESCEND = (1, 2, 4, 8), (8, 4, 2, 1)
PASY = var('t', '1|2|3|5|10')


def placer(definition, facteurs, etape, depart=0, conditions=()):
    rangs = [depart + i for i in range(4)]
    noms = ' ; '.join('%s=(%d ; {{y%d}})' % (LETTRES[i], n, i) for i, n in enumerate(rangs))
    return variation(
        definition + '\n\nPlace les points $A$, $B$, $C$ et $D$ qui représentent $u(%d)$, $u(%d)$, $u(%d)$ et $u(%d)$.\n\n' % tuple(rangs)
        + courbe('-1 ; 5', '{{eval:-t}} ; {{eval:9*t}}', '{{t}}', 'placer: ' + noms, 'Repère : le rang en abscisse, de −1 à 5, de 1 en 1 ; le terme en ordonnée, gradué de {{t}} en {{t}}.'),
        [PASY] + [var('y%d' % i, 'eval:%d*t' % f) for i, f in enumerate(facteurs)], [],
        [etape + ' : ' + ', '.join('$u(%d)={{y%d}}$' % (n, i) for i, n in enumerate(rangs)) + '.',
         'Le point d\'abscisse $n$ a pour ordonnée $u(n)$ : ' + ', '.join('$%s(%d\\,;{{y%d}})$' % (LETTRES[i], n, i) for i, n in enumerate(rangs)) + '.'],
        'Calcule d\'abord les quatre termes. Le rang se lit en abscisse, le terme en ordonnée.', list(conditions))


def specs6(vi, t, facteurs, depart=0):
    y = [t * f for f in facteurs]
    v = {'t': t, **{'y%d' % i: x for i, x in enumerate(y)}}
    p = ['%d;%d' % (depart + i, x) for i, x in enumerate(y)]
    q = 2 if facteurs is MONTE else 0.5
    return [spec('juste', vi, p, 'correct', v), spec('décalage d\'un rang', vi, ['%d;%g' % (depart + i, x * q) for i, x in enumerate(y)], 'incorrect', v),
            spec('suite arithmétique', vi, ['%d;%g' % (depart + i, y[0] + i * (y[1] - y[0])) for i in range(4)], 'incorrect', v)]


T6 = 'Représenter quatre termes d\'une suite géométrique : cas %d'
REMPLACE = 'On remplace $n$ par $0$, $1$, $2$, puis $3$'
modele('O6a-placer-formule', T6 % 1, 'Formule explicite.', '1GEN-041',
       [placer(suite('{{t}}\\times2^n'), MONTE, REMPLACE, conditions=['t != 1']), placer(suite('{{eval:8*t}}\\times0{,}5^n'), DESCEND, REMPLACE), placer(suite('\\dfrac{ {{eval:8*t}} }{2^n}'), DESCEND, REMPLACE)],
       [{'t': 5}, {'t': 2}, {'t': 3}], specs6(0, 5, MONTE) + specs6(1, 2, DESCEND) + specs6(2, 3, DESCEND), noeud=GRAPHE, delay=90)
modele('O6b-placer-recurrence', T6 % 2, 'Relation de récurrence.', '1GEN-041',
       [placer(recurrence('{{t}}', '2\\times u(n)'), MONTE, 'On multiplie par $2$ à chaque fois'), placer(recurrence('{{eval:8*t}}', '0{,}5\\times u(n)'), DESCEND, 'On multiplie par $0{,}5$ à chaque fois'),
        placer(recurrence('{{eval:8*t}}', '\\dfrac{u(n)}{2}', 1), DESCEND, 'On divise par $2$ à chaque fois', 1)],
       [{'t': 5}, {'t': 2}, {'t': 3}], specs6(0, 5, MONTE) + specs6(1, 2, DESCEND) + specs6(2, 3, DESCEND, 1), noeud=GRAPHE, delay=90)

# --- Objectif 7 : du nuage à la suite ------------------------------------------------------------------------------------
LIS = 'Le premier point est sur l\'axe des ordonnées : son abscisse est $0$.'


def nuage(formule, de, a, termes):
    return courbe('-1 ; 5', '{{eval:-t}} ; {{eval:%d*t}}' % (max(termes) + 1), '{{t}}', f'u(n) = {formule} pour n de {de} à {a}   bleu',
                  'Nuage de points : ' + ', '.join('(%d ; {{eval:%d*t}})' % (de + i, f) for i, f in enumerate(termes)) + '.')


def lire(formule, q, termes, plage, conditions=()):
    dernier = len(termes) - 1
    return variation('La suite géométrique $u$ est représentée par ce nuage de points : le point d\'abscisse $n$ a pour ordonnée $u(n)$.\n\n' + nuage(formule, 0, dernier, termes) + '\n\n$u(0)=?$ et la raison est $?$.', [plage],
                     [case('{{eval:%d*t}}' % termes[0], [err('{{eval:%d*t}}' % termes[1], 'Terme de rang 1', LIS), err('{{eval:%d*t}}' % termes[dernier], 'Dernier terme', LIS)]),
                      dec(q, [err('{{eval:%d*t}}' % (termes[1] - termes[0]), 'Écart', 'C\'est l\'écart entre deux termes : cherche par combien on multiplie.'), err('{{eval:%d/%d}}' % (termes[0], termes[1]), 'Quotient inversé', 'Divise un terme par celui qui le précède, pas l\'inverse.')])],
                     ['Le point d\'abscisse $0$ a pour ordonnée ${{eval:%d*t}}$ : $u(0)={{eval:%d*t}}$.' % (termes[0], termes[0]), 'Le point suivant donne $u(1)={{eval:%d*t}}$ : la raison est $\\dfrac{ {{eval:%d*t}} }{ {{eval:%d*t}} }=%s$.' % (termes[1], termes[1], termes[0], q.replace('.', '{,}'))],
                     'Lis les ordonnées des deux premiers points, puis cherche par combien on multiplie.', list(conditions))


modele('O7a-nuage-vers-terme-et-raison', 'Trouver le premier terme et la raison d\'un nuage de points', 'Nuage croissant ou décroissant.', '1GEN-058',
       [lire('{{t}}*2^n', '2', MONTE, PASY, ['t != 2']), lire('{{eval:8*t}}*0.5^n', '0.5', DESCEND, PASY), lire('{{eval:4*t}}*1.5^n', '1.5', (4, 6, 9), PASY)],
       [{'t': 5}, {'t': 3}, {'t': 5}], noeud=GRAPHE, delay=60)


def ecrire(formule, premier, q, termes, erreurs, conditions=()):
    qt = q.replace('.', '{,}')
    return variation('La suite géométrique $u$ commence au rang $1$. Voici ses premiers termes : le point d\'abscisse $n$ a pour ordonnée $u(n)$.\n\n' + nuage(formule, 1, 4, termes) + N, [PASY],
                     [case(premier + '\\times' + q + '^{n-1}', [err(premier + '\\times' + q + '^n', 'u(1) pris pour u(0)', 'Le premier point a pour abscisse $1$, pas $0$ : vérifie ta formule avec lui.')] + erreurs)],
                     ['On lit $u(1)=%s$ et $u(2)={{eval:%d*t}}$ : la raison est $%s$.' % (premier, termes[1], qt), 'De $u(1)$ à $u(n)$, on multiplie $n-1$ fois par $%s$ : $u(n)=%s\\times%s^{n-1}$.' % (qt, premier, qt)],
                     'Lis les deux premiers termes, trouve la raison, puis vérifie ta formule sur le premier point.', list(conditions))


modele('O7b-nuage-vers-formule', 'Écrire la formule d\'une suite géométrique à partir de son nuage de points', 'Nuage qui commence au rang 1.', '1GEN-058',
       [ecrire('{{t}}*2^(n-1)', '{{t}}', '2', MONTE, [err('{{t}}\\times0.5^{n-1}', 'Quotient inversé', 'Les points montent : la raison est plus grande que $1$.'), err('{{t}}n', 'Suite arithmétique', 'Les points ne sont pas alignés : on n\'ajoute pas toujours le même nombre.')], ['t != 1']),
        ecrire('{{eval:8*t}}*0.5^(n-1)', '{{eval:8*t}}', '0.5', DESCEND, [err('{{eval:8*t}}\\times2^{n-1}', 'Quotient inversé', 'Les points descendent : la raison est plus petite que $1$.'), err('{{eval:8*t}}-{{eval:4*t}}(n-1)', 'Suite arithmétique', 'Les points ne sont pas alignés : on ne retire pas toujours le même nombre.')])],
       [{'t': 5}, {'t': 3}], [spec('avec u(0) calculé', 1, ['48\\times0.5^n'], 'correct', {'t': 3})], noeud=GRAPHE, delay=75)
