"""Écrit les 4 modèles neufs du groupe « Moyenne et médiane d'une série en classes » (objectifs 15 à 18), 2de.

Usage : python3 docs/wip/questions/objectifs-2de-statistiques/g4.py scripts/questions/2de-objectifs-statistiques-classes-moyenne-mediane
"""
import sys

from commun import G, MEDIANE, MOYENNE, borne, case, choix, classes, distinctes, err, figure, groupe, intervalle, tableau, var, variation

modele = groupe(sys.argv[1], MOYENNE, G)

M15 = '(n*a+p*b)/(n+p)'
H15 = 'Les deux groupes n\'ont pas le même effectif : retrouve la somme des valeurs de chacun.'


def deux_groupes(texte, n, p, a, b):
    return variation(texte, [var('n', n), var('p', p), var('a', a), var('b', b)],
                     [case('{{eval:%s;d}}' % M15, [err('{{eval:(a+b)/2;d}}', 'Moyenne des moyennes', 'Tu as fait la moyenne des deux moyennes : le groupe le plus nombreux doit compter davantage.'), err('{{eval:(n*b+p*a)/(n+p);d}}', 'Effectifs échangés', 'Tu as échangé les effectifs : multiplie chaque moyenne par l\'effectif de son groupe.'),
                                                   err('{{eval:(n*a+p*b)/2}}', 'Divisé par 2', 'Tu as divisé par le nombre de groupes : divise par l\'effectif total.')])],
                     ['Sommes : ${{n}}\\times{{a}}={{eval:n*a}}$ et ${{p}}\\times{{b}}={{eval:p*b}}$.', '$\\dfrac{ {{eval:n*a}}+{{eval:p*b}} }{ {{eval:n+p}} }={{eval:%s;d}}$.' % M15], H15,
                     ['n != p', 'a != b', 'mod(10*(n*a+p*b),n+p) == 0', 'mod(10*(n*b+p*a),n+p) == 0'] + distinctes(M15, '(a+b)/2', '(n*b+p*a)/(n+p)'))


modele('O15b-deux-groupes', 'Calculer la moyenne de deux groupes réunis', 'Deux groupes d\'effectifs différents. Seulement pour s\'entraîner.', '2-380',
       [deux_groupes('À un même devoir, les ${{n}}$ élèves d\'une classe ont ${{a}}$ de moyenne, et les ${{p}}$ élèves d\'une autre ont ${{b}}$ de moyenne.\n\nLa moyenne des deux classes réunies est $?$.', '18|20|24|30|32', '10|12|16|20|28|30', '8..15', '8..15'),
        deux_groupes('Dans un atelier, ${{n}}$ salariés travaillent en moyenne ${{a}}$ heures par semaine, et les ${{p}}$ autres ${{b}}$ heures en moyenne.\n\nEn moyenne, un salarié de l\'atelier travaille $?$ heures par semaine.', '10|15|20|30', '5|10|20|30', '30..39', '15..29')],
       [{'n': 20, 'p': 10, 'a': 11, 'b': 14}, {'n': 15, 'p': 5, 'a': 35, 'b': 25}], delay=90)

# --- Objectif 16 ----------------------------------------------------------------------------------------------------
X = [var('x0', '0|10|20'), var('h', '10|20')]
N4 = [w for i in range(1, 5) for w in (var(f's{i}', '1..6'), var(f'n{i}', f'eval:2*s{i}'))] + [var('N', 'eval:n1+n2+n3+n4'), var('S', 'eval:n2+2*n3+3*n4')]
M16 = '(x0+h/2+h*S/N)'
HISTO = figure('histogramme', 'Durée (min) ; Effectif', classes(['{{n%d}}' % i for i in range(1, 5)]), 'Histogramme de quatre classes de même amplitude.')


def histogramme(texte, fin):
    return variation(texte + '\n\n' + HISTO + '\n\nDans chaque classe, on suppose que les durées sont réparties uniformément.\n\n' + fin, X + N4,
                     [case('{{eval:%s;d}}' % M16, [err('{{eval:x0+2*h}}', 'Effectifs oubliés', 'Tu as oublié les effectifs : chaque centre de classe compte autant de fois que l\'effectif de sa classe.'), err('{{eval:%s-h/2;d}}' % M16, 'Bornes de gauche', 'Tu as pris les bornes de gauche : dans une classe, la moyenne est au centre.'), err('{{eval:%s+h/2;d}}' % M16, 'Bornes de droite', 'Tu as pris les bornes de droite : dans une classe, la moyenne est au centre.')])],
                     ['Centres des classes : ' + ' ; '.join('${{eval:x0+%d*h/2}}$' % (2 * i + 1) for i in range(4)) + '. Effectifs lus : ${{n1}}$ ; ${{n2}}$ ; ${{n3}}$ ; ${{n4}}$, soit ${{N}}$ au total.',
                      'Somme : ${{n1}}\\times{{eval:x0+h/2}}+{{n2}}\\times{{eval:x0+3*h/2}}$ $+\\ {{n3}}\\times{{eval:x0+5*h/2}}+{{n4}}\\times{{eval:x0+7*h/2}}={{eval:N*(x0+h/2)+h*S}}$.', '$\\dfrac{ {{eval:N*(x0+h/2)+h*S}} }{ {{N}} }={{eval:%s;d}}$.' % M16],
                     'Lis l\'effectif de chaque classe, et remplace chaque classe par son centre.', ['mod(10*h*S,N) == 0', '2*S - 3*N != 0'] + distinctes(M16, 'x0+2*h', M16 + '-h/2', M16 + '+h/2'))


modele('O16b-histogramme', 'Calculer la moyenne d\'une série donnée par un histogramme', 'Répartition uniforme dans chaque classe.', '2-481',
       [histogramme('Voici la durée des appels reçus par un service d\'aide.', 'La durée moyenne d\'un appel est de $?~\\unit{min}$.'), histogramme('Voici la durée des visites d\'une exposition.', 'Une visite dure en moyenne $?~\\unit{min}$.')],
       [{'x0': 0, 'h': 10, 's1': 2, 's2': 4, 's3': 3, 's4': 1}, {'x0': 10, 'h': 20, 's1': 1, 's2': 2, 's3': 4, 's4': 3}], delay=150)

# --- Objectif 17 : la classe médiane n'est ni celle du plus grand effectif, ni celle du milieu -----------------------
CINQ = [intervalle(i) for i in range(5)]


def mediane17(texte, k, bornes):
    c = [var(f'n{i}', b) for i, b in enumerate(bornes, 1)] + [var('N', 'eval:n1+n2+n3+n4+n5')]
    avant, avec = ('n1', 'n1+n2') if k == 2 else ('n1+n2+n3', 'n1+n2+n3+n4')
    return variation(texte + '\n\n' + tableau(['Classe', 'Effectif'], [[CINQ[i], '${{n%d}}$' % (i + 1)] for i in range(5)]) + '\n\nLa classe médiane est :\n\n' + choix(CINQ, melanger=False), X + c,
                     [case(str(k - 1), [err('0' if k == 2 else '4', 'Plus grand effectif', 'C\'est la classe du plus grand effectif : la classe médiane est celle où l\'on atteint la moitié de l\'effectif total.'), err('2', 'Classe du milieu', 'C\'est la classe du milieu du tableau : tiens compte des effectifs.')])],
                     ['L\'effectif total est ${{N}}$, dont la moitié est ${{eval:N/2;d}}$.', 'Effectifs cumulés : ${{eval:%s}}$ avant cette classe, ${{eval:%s}}$ avec elle.' % (avant, avec), 'La moitié est atteinte dans la classe %s.' % CINQ[k - 1]],
                     'Calcule la moitié de l\'effectif total, puis cumule les effectifs depuis la première classe.', [f'2*({avant}) < N', f'2*({avec}) > N'])


modele('O17b-classe-mediane', 'Trouver la classe médiane d\'une série en classes', 'Ni la classe du plus grand effectif, ni celle du milieu.', '2-381',
       [mediane17('Voici la distance, en kilomètres, parcourue par des cyclistes.', 2, ['9..14', '5..8', '2..4', '1..4', '1..4']), mediane17('Voici la durée, en minutes, des trajets d\'un chauffeur.', 4, ['1..4', '1..4', '2..4', '5..8', '9..14'])],
       [{'x0': 10, 'h': 10, 'n1': 10, 'n2': 7, 'n3': 3, 'n4': 2, 'n5': 1}, {'x0': 0, 'h': 10, 'n1': 1, 'n2': 2, 'n3': 3, 'n4': 7, 'n5': 10}], noeud=MEDIANE, delay=75)

# --- Objectif 18 : estimer la médiane, classe médiane à trouver -----------------------------------------------------


def mediane18(texte, fin, k):
    avant = '+'.join(f'n{i}' for i in range(1, k))
    a = f'(x0+{k - 1}*h)'
    juste = f'{a}+h*(N/2-A)/n{k}'
    return variation(texte + '\n\n' + tableau(['Classe', 'Effectif'], [[intervalle(i), '${{n%d}}$' % (i + 1)] for i in range(4)]) + '\n\nDans chaque classe, on suppose que les valeurs sont réparties uniformément.\n\n' + fin, X + [var(f'n{i}', '10..20' if i == k else '2..12') for i in range(1, 5)] + [var('N', 'eval:n1+n2+n3+n4'), var('A', 'eval:' + avant)],
                     [case('{{eval:%s;d}}' % juste, [err('{{eval:%s+h/2}}' % a, 'Centre de la classe', 'C\'est le centre de la classe médiane : calcule plutôt à quelle fraction de la classe on atteint la moitié de l\'effectif.'), err('{{eval:%s+N/2-A;d}}' % a, 'Amplitude oubliée', 'Tu as ajouté un nombre d\'individus à une borne : transforme-le d\'abord en une part de l\'amplitude de la classe.'),
                                                     err('{{eval:%s-h*(N/2-A)/n%d;d}}' % (f'(x0+{k}*h)', k), 'Compté depuis la droite', 'Tu es parti de la borne de droite : les effectifs se cumulent depuis la gauche.')])],
                     ['L\'effectif total est ${{N}}$ : la médiane est atteinte après ${{eval:N/2}}$ valeurs.', 'Il y a ${{A}}$ valeurs avant la classe %s, et ${{eval:A+n%d}}$ avec elle : c\'est la classe médiane.' % (intervalle(k - 1), k), 'Il manque ${{eval:N/2}}-{{A}}={{eval:N/2-A}}$ valeurs sur les ${{n%d}}$ de cette classe.' % k,
                      '${{eval:%s}}+\\dfrac{ {{eval:N/2-A}} }{ {{n%d}} }\\times{{h}}={{eval:%s;d}}$.' % (a, k, juste)],
                     'Cherche d\'abord dans quelle classe on atteint la moitié de l\'effectif, puis à quelle fraction de cette classe.', ['mod(N,2) == 0', 'A < N/2', f'A+n{k} > N/2', f'mod(10*h*(N/2-A),n{k}) == 0'] + distinctes(juste, f'{a}+h/2', f'{a}+N/2-A', f'(x0+{k}*h)-h*(N/2-A)/n{k}'))


modele('O18c-classe-mediane-a-trouver', 'Estimer la médiane d\'une série en classes', 'La classe médiane est à trouver d\'abord.', '2-482',
       [mediane18('Voici la durée, en minutes, des consultations d\'un médecin.', 'La médiane des durées est estimée à $?~\\unit{min}$.', 2), mediane18('Voici la masse, en kilogrammes, des colis d\'un entrepôt.', 'La masse médiane est estimée à $?~\\unit{kg}$.', 3)],
       [{'x0': 0, 'h': 10, 'n1': 11, 'n2': 20, 'n3': 7, 'n4': 8}, {'x0': 10, 'h': 20, 'n1': 4, 'n2': 8, 'n3': 16, 'n4': 8}], noeud=MEDIANE, delay=150)
