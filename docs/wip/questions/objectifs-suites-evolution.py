"""Écrit les 6 modèles neufs des objectifs « Modéliser une évolution » (27, 28 et 30) des suites de 1re spé.

Paquets validés par David le 2026-12-28 : docs/archive/wip/objectifs-1spe-suites-progress.md, « Étape 2 ».
Bloc `associer` : la réponse attendue est la place AFFICHÉE de l'étiquette, fixe pour un même énoncé
résolu (PLACE, PLACE2), relevée par `question:specs --apercu`.

Usage : python3 docs/wip/questions/objectifs-suites-evolution.py scripts/questions/1spe-objectifs-suites-evolution
"""
import sys

from objectifs_suites_commun import case, choix, err, groupe, qcm, spec, var, variation

EV = 'Suites > Modèles d\'évolution'
modele = groupe(sys.argv[1], EV)
A, G, NI = 'arithmétique', 'géométrique', 'ni l\'une ni l\'autre'
PLACE = {A: '2', G: '0', NI: '1'}
PLACE2 = {A: '1', G: '2', NI: '0'}


def associer(situations, variables, etapes):
    return variation('Associe chaque situation au type de suite qui la modélise.\n\n```associer\ngeste: étiquettes\n'
                     + ''.join(f'- {s} -> {t}\n' for s, t in situations) + '```', variables, [], etapes,
                     'Ajoute-t-on toujours le même nombre ? Multiplie-t-on toujours par le même nombre ?')


S1 = [('Un loyer augmente de ${{m}}~\\unit{€}$ chaque année.', A), ('Une voiture perd ${{t}}\\,\\%$ de sa valeur chaque année.', G),
      ('Chaque année, un lac perd ${{t}}\\,\\%$ de ses poissons, puis on en ajoute ${{v}}$.', NI), ('On lit ${{m}}$ pages d\'un livre par jour ; on compte les pages qui restent.', A)]
S2 = [('Toutes les heures, la moitié d\'un médicament disparaît.', G), ('Le côté d\'un carré augmente de $1~\\unit{cm}$ par jour ; on note son aire.', NI),
      ('Le prix d\'un abonnement augmente de ${{t}}\\,\\%$ par an.', G), ('Une plante grandit de ${{m}}~\\unit{mm}$ par jour.', A)]
V27 = [var('m', '5..20'), var('t', '3..15'), var('v', '50|100|200')]
modele('O27a-situations', 'Reconnaître le type de suite de quatre situations', 'Arithmétique, géométrique, ni l\'une ni l\'autre.', '1SPE-230',
       [associer(S1, V27, ['Loyer et livre : on ajoute ou on retire toujours le même nombre, la suite est arithmétique.', 'Voiture : perdre ${{t}}\\,\\%$, c\'est multiplier toujours par le même nombre, la suite est géométrique.', 'Lac : on multiplie, puis on ajoute, donc ni l\'une ni l\'autre.']),
        associer(S2, V27[:2], ['Médicament et abonnement : on multiplie toujours par le même nombre, la suite est géométrique.', 'Plante : on ajoute toujours ${{m}}~\\unit{mm}$, la suite est arithmétique.', 'Aire du carré : $1$, $4$, $9$, $16$… ni l\'une ni l\'autre.'])],
       [{'m': 10, 't': 5, 'v': 100}, {'m': 10, 't': 5}],
       [spec('juste', 0, [PLACE[t] for _, t in S1], 'correct', {'m': 10, 't': 5, 'v': 100}), spec('lac pris pour une suite géométrique', 0, [PLACE[t] for t in (A, G, G, A)], 'incorrect', {'m': 10, 't': 5, 'v': 100}),
        spec('juste', 1, [PLACE2[t] for _, t in S2], 'correct', {'m': 10, 't': 5}), spec('aire prise pour une suite arithmétique', 1, [PLACE2[t] for t in (G, A, G, A)], 'incorrect', {'m': 10, 't': 5})], delay=60)

Q27 = '\n\nLa suite de ces valeurs peut être :'
O27 = [A, G, 'ni arithmétique, ni géométrique']
M27 = {0: ('Arithmétique', 'Calcule les trois écarts : ils ne sont pas égaux.'), 1: ('Géométrique', 'Calcule les trois quotients : ils ne sont pas égaux.'), 2: ('Ni l\'une ni l\'autre', 'Calcule les trois écarts, puis les trois quotients.')}


def releves(quoi, ligne, valeurs, juste, variables, etapes, conditions=None):
    t = f'{quoi}\n\n| Année | 2022 | 2023 | 2024 | 2025 |\n| --- | --- | --- | --- | --- |\n| {ligne} | ' + ' | '.join(f'${v}$' for v in valeurs) + ' |'
    return qcm(t + Q27, O27, juste, {i: e for i, e in M27.items() if i != juste}, variables, etapes, 'Compare les écarts entre deux années, puis les quotients.', conditions)


K = var('k', '1..6')
modele('O27b-releves', 'Reconnaître le type de suite d\'un tableau de relevés', 'Arithmétique, géométrique ou ni l\'une ni l\'autre.', '1SPE-230',
       [releves('On a relevé le nombre d\'adhérents d\'un club.', 'Adhérents', ['{{a}}', '{{eval:a+r}}', '{{eval:a+2*r}}', '{{eval:a+3*r}}'], 0, [var('a', '80..200'), var('r', '6..20')], ['Les trois écarts valent ${{r}}$ : la suite peut être arithmétique.']),
        releves('On a relevé la population d\'un village.', 'Habitants', ['{{eval:1000*k}}', '{{eval:1100*k}}', '{{eval:1210*k}}', '{{eval:1331*k}}'], 1, [K], ['Les trois quotients valent $1{,}1$ : la suite peut être géométrique.']),
        releves('On a relevé le nombre d\'arbres d\'un verger.', 'Arbres', ['{{eval:1000*k}}', '{{eval:800*k}}', '{{eval:640*k}}', '{{eval:512*k}}'], 1, [K], ['Les trois quotients valent $0{,}8$ : la suite peut être géométrique.']),
        releves('On a relevé le nombre de visiteurs d\'un musée.', 'Visiteurs', ['{{eval:100*a}}', '{{eval:110*a}}', '{{eval:130*a}}', '{{eval:160*a}}'], 2, [var('a', '10..40')], ['Écarts : ${{eval:10*a}}$, ${{eval:20*a}}$, ${{eval:30*a}}$. Ils ne sont pas égaux.', 'Quotients : $\\dfrac{110}{100}=1{,}1$ et $\\dfrac{130}{110}\\approx1{,}18$. Ils ne sont pas égaux non plus.'])],
       [{'a': 120, 'r': 15}, {'k': 2}, {'k': 2}, {'a': 20}], delay=60)

# --- Objectif 28 ------------------------------------------------------------------------------------------
RAIS = '\n\nLa suite de ses valeurs est géométrique de raison $?$.'
TX = var('t', '2|3|5|8|12|15|20|25|30|1.5|2.5|4.5')
M_TAUX = 'C\'est la part qui change : la raison donne ce que devient la valeur entière.'


def vers_raison(phrase, signe, autre):
    s, o = ('+', '-') if signe > 0 else ('-', '+')
    return variation(phrase + RAIS, [TX], [case('{{eval:1%st/100;d}}' % s, [err('{{eval:t/100;d}}', 'Taux seul', M_TAUX), err('{{eval:1%st/100;d}}' % o, autre[0], autre[1]), err('{{eval:1%st/10;d}}' % s, 'Dixième au lieu de centième', 'Un pour cent, c\'est un centième.')], acceptDecimal=True)],
                     ['On multiplie chaque année par $1%s\\dfrac{ {{t;d}} }{100}={{eval:1%st/100;d}}$.' % (s, s)], 'Que devient une valeur de $100$ après cette évolution ?')


H28, B28 = ('Baisse au lieu d\'une hausse', 'C\'est une hausse : la raison est plus grande que $1$.'), ('Hausse au lieu d\'une baisse', 'C\'est une baisse : la raison est plus petite que $1$.')
modele('O28a-hausse-vers-raison', 'Passer d\'un pourcentage à une raison : cas 1', 'Hausse.', '1SPE-230',
       [vers_raison('Un loyer augmente de ${{t;d}}\\,\\%$ par an.', 1, H28), vers_raison('La population d\'une ville augmente de ${{t;d}}\\,\\%$ par an.', 1, H28)], [[{'t': 5}, {'t': 2.5}], {'t': 12}], delay=30)
modele('O28b-baisse-vers-raison', 'Passer d\'un pourcentage à une raison : cas 2', 'Baisse.', '1SPE-230',
       [vers_raison('Une machine perd ${{t;d}}\\,\\%$ de sa valeur chaque année.', -1, B28), vers_raison('La population d\'un village baisse de ${{t;d}}\\,\\%$ par an.', -1, B28)], [[{'t': 5}, {'t': 2.5}], {'t': 12}], delay=30)


def vers_taux(signe):
    s = '+' if signe > 0 else '-'
    juste = 0 if signe > 0 else 1
    return variation('La population d\'une ville est modélisée par une suite géométrique de raison ${{q;d}}$.\n\nChaque année, cette population :\n\n' + choix(['augmente', 'diminue'], melanger=False) + '\n\nde $?\\,\\%$.',
                     [TX, var('q', 'eval:1%st/100' % s)],
                     [case(str(juste), [err(str(1 - juste), 'Sens', 'Compare la raison à $1$.')]),
                      case('{{t;d}}', [err('{{eval:100%st;d}}' % s, 'Raison en pourcentage', 'C\'est ce que devient la population : quelle part a été ajoutée ou retirée ?'), err('{{eval:t/100;d}}', 'Écriture décimale', 'Écris ce nombre en pourcentage.')], acceptDecimal=True)],
                     ['${{q;d}}=1%s{{eval:t/100;d}}$, et ${{eval:t/100;d}}={{t;d}}\\,\\%%$ : la population %s de ${{t;d}}\\,\\%%$ par an.' % (s, 'augmente' if signe > 0 else 'diminue')], 'Compare la raison à $1$ : quel est l\'écart ?')


modele('O28c-raison-vers-pourcentage', 'Passer d\'une raison à un pourcentage', 'Hausse ou baisse à trouver.', '1SPE-230', [vers_taux(1), vers_taux(-1)], [[{'t': 5}, {'t': 2.5}], {'t': 12}], delay=45)

# --- Objectif 30 ------------------------------------------------------------------------------------------

# Un élève qui arrondit la quantité de chaque mois trouve un total décalé de quelques unités.
ARR = {'type': 'tolerance', 'mode': 'absolute', 'tolerance': 3}


def total(phrase, signe, variables):
    q = '(1%st/100)' % ('+' if signe > 0 else '-')
    somme = lambda k: '{{eval:round(a*(%s^(%s)-1)/(%s-1))}}' % (q, k, q)
    return variation(phrase, variables,
                     [case(somme('m'), [err(somme('m-1'), 'Un terme oublié', 'Compte les termes : il y en a ${{m}}$.'), err('{{eval:round(a*%s^(m-1))}}' % q, 'Dernier terme seul', 'C\'est la dernière quantité seule : il faut tout additionner.'),
                                        err('{{eval:a*m}}', 'Quantités égales', 'La quantité change à chaque fois.')], precision=ARR)],
                     ['Les quantités forment une suite géométrique de premier terme ${{a}}$ et de raison ${{eval:1%st/100;d}}$.' % ('+' if signe > 0 else '-'),
                      'La somme des ${{m}}$ termes est ${{a}}\\times\\dfrac{1-{{eval:%s;d}}^{ {{m}} }}{1-{{eval:%s;d}}}\\approx%s$.' % (q, q, somme('m'))],
                     'Quelle est la raison de la suite ? Combien de termes faut-il additionner ?')


modele('O30a-total-pourcentage', 'Calculer un total avec une évolution en pourcentage', 'Somme de termes d\'une suite géométrique, à la calculatrice.', '1SPE-230',
       [total('Un site reçoit ${{a}}$ visiteurs le premier mois. Ce nombre augmente de ${{t}}\\,\\%$ chaque mois.\n\nEn ${{m}}$ mois, le site reçoit en tout environ $?$ visiteurs (arrondis à l\'unité).', 1, [var('a', '200|300|400|500'), var('t', '2|3|4|5|10'), var('m', '6..12')]),
        total('Une mine produit ${{a}}$ tonnes de minerai la première année. Sa production baisse de ${{t}}\\,\\%$ chaque année.\n\nEn ${{m}}$ ans, la mine produit en tout environ $?$ tonnes (arrondis à l\'unité).', -1, [var('a', '400|500|600|800'), var('t', '3|4|5|10|15'), var('m', '6..12')])],
       [{'a': 300, 't': 5, 'm': 10}, {'a': 500, 't': 10, 'm': 8}], delay=150, level=2)
